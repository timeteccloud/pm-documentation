import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';
import test from 'node:test';

const source = readFileSync(new URL('./assistant_widget.py', import.meta.url), 'utf8');
const historyCode = source.slice(source.indexOf('  // ---------------- the session ----------------'), source.indexOf('  // Replay the kept turns'));
const resetCode = source.slice(source.indexOf('  function reset(){'), source.indexOf('  // Maximize —'));
const openCode = source.slice(source.indexOf('  function openLog(){'), source.indexOf('  // ---------------- demo hook'));
const HISTORY_KEY = 'otus.conversations.v1';
const currentKey = 'srs.ai.session:/index.html';
const turn = (text, ts = 1) => ({role: 'me', html: text, ts});
const chat = (thread, text, last = 1) => ({thread, turns: [turn(text, last)], last});

class Element {
  constructor() { this.children = []; this.listeners = {}; this.attrs = {}; this.style = {}; this.hidden = false; this.classList = {remove() {}, add() {}}; }
  set innerHTML(value) { this.html = value; this.children = []; }
  get innerHTML() { return this.html || ''; }
  appendChild(child) { this.children.push(child); }
  querySelector() { return this.children.find(child => child.type === 'button'); }
  setAttribute(key, value) { this.attrs[key] = value; }
  addEventListener(key, value) { this.listeners[key] = value; }
  focus() { this.focused = true; }
}

let harnessId = 0;
function harness(entries = {}, failSave = false) {
  const values = entries instanceof Map ? entries : new Map(Object.entries(entries).map(([key, value]) => [key, typeof value === 'string' ? value : JSON.stringify(value)]));
  const tabId = ++harnessId;
  const nodes = new Map();
  const listeners = {};
  const node = id => { if (!nodes.has(id)) nodes.set(id, new Element()); return nodes.get(id); };
  const document = {getElementById: node, createElement: () => new Element(), body: new Element()};
  let id = 0;
  const env = vm.createContext({
    location: {pathname: '/index.html'}, document,
    window: {addEventListener: (type, listener) => { listeners[type] = listener; }},
    localStorage: {
      get length() { return values.size; }, key: index => [...values.keys()][index],
      getItem: key => values.get(key) ?? null,
      setItem: (key, value) => { if (failSave) throw new Error('QuotaExceededError'); values.set(key, value); },
    },
    makeId: () => 'tab-' + tabId + '-new-' + ++id, setTimeout: () => 1, clearTimeout() {},
    log: new Element(), form: new Element(), send: new Element(), input: new Element(), fab: new Element(),
    activeRequest: null, busy: false, thinking() {}, greetBubble() {}, down() {},
    restoreTurns() { env.restored = env.session.thread; },
  });
  vm.runInContext(historyCode + resetCode + openCode, env);
  return {env, node, values, listeners, saved: () => JSON.parse(values.get(HISTORY_KEY) || '[]')};
}

test('migrates legacy sessions across pages without deleting or changing memory threads', () => {
  const a = chat('current-thread', 'Users', 3), b = chat('other-thread', 'Doors', 2);
  const h = harness({[currentKey]: a, 'srs.ai.session:/srs/doors.html': b});
  assert.equal(h.env.session.thread, 'current-thread');
  assert.deepEqual(h.saved().map(value => value.thread).sort(), ['current-thread', 'other-thread']);
  assert.equal(h.values.has('srs.ai.session:/srs/doors.html'), true);
  h.env.openConversation('other-thread');
  assert.equal(h.env.session.thread, 'other-thread');
  assert.equal(h.env.restored, 'other-thread');
  assert.equal(JSON.parse(h.values.get(currentKey)).thread, 'other-thread');
});

test('New chat preserves transcript, including more than 40 turns, and reload can reopen it', () => {
  const old = {...chat('old-thread', 'First question'), turns: Array.from({length: 55}, (_, i) => turn('message ' + i, i))};
  const h = harness({[currentKey]: old});
  h.env.reset();
  assert.notEqual(h.env.session.thread, 'old-thread');
  assert.equal(h.saved()[0].turns.length, 55);
  const reload = harness(Object.fromEntries(h.values));
  reload.env.openConversation('old-thread');
  assert.equal(reload.env.session.thread, 'old-thread');
  assert.equal(reload.env.session.turns.length, 55);
});

test('stale conversations move into History instead of being deleted', () => {
  const h = harness({[currentKey]: chat('stale-thread', 'Yesterday', 1)});
  h.env.openLog();
  assert.notEqual(h.env.session.thread, 'stale-thread');
  assert.equal(h.saved()[0].thread, 'stale-thread');
});

test('history lists safe titles and reopens conversations through accessible buttons', () => {
  const h = harness({[currentKey]: chat('thread', '&lt;img src=x onerror=evil&gt;', 1)});
  h.env.showHistory(true);
  const button = h.node('ai-history-list').children[0];
  assert.equal(button.textContent, '<img src=x onerror=evil>');
  assert.equal(button.innerHTML, '');
  assert.equal(h.node('ai-history-button').attrs['aria-expanded'], 'true');
  assert.equal(button.attrs['aria-current'], 'true');
  button.listeners.click();
  assert.equal(h.node('ai-history').hidden, true);
  assert.equal(h.env.session.thread, 'thread');
});

test('storage failure warns and preserves old chats in memory after New chat', () => {
  const h = harness({[currentKey]: chat('kept', 'Keep this')}, true);
  h.env.reset();
  assert.equal(h.node('ai-history-warning').hidden, false);
  assert.match(h.node('ai-history-warning').textContent, /until you reload/);
  h.env.openConversation('kept');
  assert.equal(h.env.session.thread, 'kept');
  assert.equal(h.env.session.turns[0].html, 'Keep this');
});

test('switching saves and aborts an active reply before reopening the same thread', () => {
  const h = harness({[currentKey]: chat('kept', 'Original')});
  let preserved = false, aborted = false;
  h.env.activeRequest = {preserve() { preserved = true; h.env.record('bot', '<p>Partial reply</p>'); }, abort() { aborted = true; }};
  h.env.openConversation('kept');
  assert.equal(preserved, true);
  assert.equal(aborted, true);
  assert.equal(h.env.activeRequest, null);
  assert.equal(h.env.session.turns.length, 2);
});

test('does not impose a silent conversation eviction limit', () => {
  const chats = Array.from({length: 35}, (_, i) => chat('thread-' + i, 'Question ' + i, i + 1));
  const h = harness({[HISTORY_KEY]: chats});
  h.env.record('me', 'Newest question');
  assert.equal(h.saved().length, 36);
});

test('leaving or reloading the page saves an active partial answer once', () => {
  const h = harness({[currentKey]: chat('kept', 'Original')});
  let aborted = 0;
  h.env.activeRequest = {
    preserve() { h.env.record('bot', '<p>Partial answer with source cards</p>'); },
    abort() { aborted++; },
  };
  h.listeners.pagehide();
  h.listeners.pagehide();
  assert.equal(aborted, 1);
  const saved = h.saved().find(chat => chat.thread === 'kept');
  assert.equal(saved.turns.length, 2);
  assert.match(saved.turns[1].html, /Partial answer with source cards/);
  assert.equal(h.env.activeRequest, null);
});

test('a corrupted archive does not prevent recovery of legacy page sessions', () => {
  const h = harness({[HISTORY_KEY]: 'bad JSON', [currentKey]: chat('legacy', 'Still available')});
  assert.equal(h.env.session.thread, 'legacy');
  assert.equal(h.saved()[0].thread, 'legacy');
});

test('two tabs with stale snapshots merge all divergent turns without duplicates', () => {
  const a = harness({[currentKey]: chat('shared', 'Original question')});
  const b = harness(a.values);
  a.env.record('me', 'Question in tab A');
  a.env.record('bot', '<p>Answer in tab A</p>');
  b.env.record('me', 'Question in tab B');
  b.env.record('bot', '<p>Answer in tab B</p>');
  a.env.saveSession();
  b.env.saveSession();
  const archived = b.saved().find(chat => chat.thread === 'shared');
  assert.equal(archived.turns.length, 5);
  assert.deepEqual(new Set(archived.turns.map(turn => turn.html)), new Set([
    'Original question', 'Question in tab A', '<p>Answer in tab A</p>', 'Question in tab B', '<p>Answer in tab B</p>',
  ]));
  assert.equal(new Set(archived.turns.slice(1).map(turn => turn.id)).size, 4);
  assert.deepEqual(archived.turns.map(turn => turn.ts), archived.turns.map(turn => turn.ts).sort((a, b) => a - b));
  const reload = harness(a.values);
  reload.env.openConversation('shared');
  assert.equal(reload.env.session.turns.length, 5);
});

test('legacy turns deduplicate by role/time/content while different same-time turns survive', () => {
  const first = {thread: 'legacy', last: 3, turns: [turn('Original', 1), turn('Tab A', 2)]};
  const stale = {thread: 'legacy', last: 3, turns: [turn('Original', 1), turn('Tab B', 2)]};
  const h = harness({[HISTORY_KEY]: [first], [currentKey]: stale});
  h.env.saveSession();
  assert.deepEqual(h.saved()[0].turns.map(turn => turn.html), ['Original', 'Tab A', 'Tab B']);
  assert.equal(h.env.session.turns.length, 3);
});
