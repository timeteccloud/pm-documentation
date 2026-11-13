import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';
import test from 'node:test';

const source = readFileSync(new URL('./assistant_widget.py', import.meta.url), 'utf8');
const helpers = source.slice(source.indexOf('  function escapeHtml('), source.indexOf('  // Where the agent lives.'));
const context = vm.createContext({ DOCS_ROOT: '/docs/' });
vm.runInContext(helpers, context);

test('SSE survives every split, CRLF, comments, multiline JSON and DONE', () => {
  const wire = ': connected\r\n\r\ndata: {"type":"text-delta",\r\ndata: "payload":{"text":"Hello 🦉"}}\r\n\r\ndata: [DONE]\r\n\r\n';
  for (let split = 0; split <= wire.length; split++) {
    const chunks = [];
    const push = context.createSseParser(chunk => chunks.push(chunk));
    push(wire.slice(0, split), false);
    push(wire.slice(split), true);
    assert.equal(chunks.length, 1);
    assert.equal(chunks[0].payload.text, 'Hello 🦉');
  }
});

test('SSE decodes fragmented UTF-8 bytes without corrupting answer text', () => {
  const chunks = [];
  const push = context.createSseParser(chunk => chunks.push(chunk));
  const decoder = new TextDecoder();
  const bytes = new TextEncoder().encode('data: {"type":"text-delta","payload":{"text":"🦉"}}\n\n');
  for (const byte of bytes) push(decoder.decode(Uint8Array.of(byte), { stream: true }), false);
  push(decoder.decode(), true);
  assert.equal(chunks[0].payload.text, '🦉');
});

test('SSE rejects malformed JSON and incomplete frames', () => {
  assert.throws(() => context.createSseParser(() => {})('data: bad\n\n', false));
  assert.throws(() => context.createSseParser(() => {})('data: {"type":"finish"}', true), /inside an event/);
});

test('technical Markdown renders fences, tables and rebased citations safely', () => {
  const html = context.answerHtml('# Details\n\n```js\nconst x = "<script>";\nconst path = "\\\\host";\n```\n\n| Field | Value |\n| --- | --- |\n| **Role** | Admin |\n\n[Source](srs/users.html#roles)');
  assert.match(html, /<pre><code>const x = &quot;&lt;script&gt;&quot;/);
  assert.match(html, /const path = &quot;\\\\host&quot;/);
  assert.match(html, /<th>Field<\/th>/);
  assert.match(html, /<td><strong>Role<\/strong><\/td>/);
  assert.doesNotMatch(html, /<td>---/);
  assert.match(html, /href="\/docs\/srs\/users.html#roles"/);
});

test('streamed incomplete Markdown and hostile HTML cannot create executable markup', () => {
  for (const input of ['<img src=x onerror=alert(1)>', '[click](javascript:alert)', '[x](data:text/html,evil)', '```html\n<script>alert(1)</script>', '| x | y |\n| --- | --- |\n| <svg onload=evil> | test |']) {
    const html = context.answerHtml(input);
    assert.doesNotMatch(html, /<(script|img|svg)\b|href="(?:javascript|data):/i);
  }
});

test('entire embedded script parses', () => {
  const script = source.slice(source.indexOf('<script>') + 8, source.lastIndexOf('</script>'));
  new vm.Script(script);
});

const surface = sources => [{version: '1.0', createSurface: {
  surfaceId: 'test-surface', catalogId: 'sentritec:otus-sources-v1',
  components: [{id: 'root', component: 'SourceList', sources}],
}}];

test('A2UI trusted SourceList renders escaped source cards and line references', () => {
  const html = context.a2uiSourcesHtml(surface([{title: '<Users>', path: 'docs/srs/users.html',
    url: 'srs/users.html', startLine: 10, endLine: 20, excerpt: '<script>evil</script>'}]));
  assert.match(html, /href="\/docs\/srs\/users.html"/);
  assert.match(html, /&lt;Users&gt;/);
  assert.match(html, /docs\/srs\/users.html:10–20/);
  assert.doesNotMatch(html, /<script>/);
});

test('A2UI rejects unknown catalogs/components and never links dangerous URLs', () => {
  for (const url of ['javascript:alert(1)', 'data:text/html,evil', '//evil.example', '/\\evil.example', '/\nevil']) {
    const html = context.a2uiSourcesHtml(surface([{title: 'Source', path: 'docs/file', url}]));
    assert.doesNotMatch(html, /href=/);
  }
  const unknown = surface([]);
  unknown[0].createSurface.catalogId = 'evil:catalog';
  assert.equal(context.a2uiSourcesHtml(unknown), '');
  const component = surface([]);
  component[0].createSurface.components[0].component = 'Script';
  assert.equal(context.a2uiSourcesHtml(component), '');
  assert.equal(context.a2uiSourcesHtml(surface([null])), '');
  assert.equal(context.a2uiSourcesHtml(surface(Array(9).fill({}))), '');
  for (const props of [{startLine: '1'}, {endLine: -1}, {unknown: 'x'}, {title: 'x'.repeat(301)}, {excerpt: 'x'.repeat(801)}]) {
    assert.equal(context.a2uiSourcesHtml(surface([{title: 'Source', path: 'docs/file', url: '/file', ...props}])), '');
  }
});

function requestHarness(chunks) {
  class Element {
    constructor() { this.children = []; this.nodes = {}; this.dataset = {}; this.style = {}; this.texts = []; this.classList = {remove() {}, add() {}}; }
    set textContent(value) { this.content = value; this.texts.push(value); }
    get textContent() { return this.content; }
    querySelector(selector) { return this.nodes[selector] ||= new Element(); }
    appendChild(child) { this.children.push(child); }
    insertAdjacentHTML() {}
    focus() {}
    remove() { this.removed = true; }
  }
  const records = [];
  const log = new Element();
  let request;
  const env = vm.createContext({
    DOCS_ROOT: '/docs/', busy: false, send: new Element(), input: new Element(), log,
    fab: new Element(), document: {body: new Element(), createElement: () => new Element()},
    apiBase: 'http://localhost:4111', session: {thread: 'thread-1'}, resourceId: 'resource-1',
    activeRequest: null, AbortController, TextDecoder,
    requestAnimationFrame: callback => setImmediate(callback), cancelAnimationFrame: clearImmediate,
    unStale() {}, me() {}, down() {}, thinking() {}, stamp: () => '',
    record: (...args) => records.push(args), console: {error() {}},
    fetch: async (url, options) => {
      request = {url, options};
      const wire = chunks.map(chunk => 'data: ' + JSON.stringify(chunk) + '\n\n').join('') + 'data: [DONE]\n\n';
      return new Response(wire, {headers: {'content-type': 'text/event-stream'}});
    },
  });
  vm.runInContext(helpers + source.slice(source.indexOf('  function ask(text){'), source.indexOf('  // The panel opens straight onto')), env);
  env.ask('What do the docs say?');
  return {env, records, log, get request() { return request; }};
}

async function settled(harness) {
  for (let i = 0; harness.env.busy && i < 20; i++) await new Promise(resolve => setImmediate(resolve));
  assert.equal(harness.env.busy, false);
}

test('retrieval keeps memory and internal lifecycle while presenting only safe answer UI', async () => {
  const harness = requestHarness([
    {type: 'tool-call', payload: {toolCallId: 'a', toolName: 'search_repository', args: {query: '<users>'}}},
    {type: 'tool-result', payload: {toolCallId: 'a', toolName: 'search_repository', result: {matches: []}}},
    {type: 'text-delta', payload: {text: '**Answer**'}},
    {type: 'finish', payload: {stepResult: {reason: 'stop'}}},
    {type: 'text-delta', payload: {text: ' duplicate answer'}},
  ]);
  await settled(harness);
  assert.match(harness.request.url, /\/otus\/stream$/);
  assert.deepEqual(JSON.parse(harness.request.options.body).memory, {resource: 'resource-1', thread: {id: 'thread-1'}});
  const turn = harness.log.children[0];
  const card = turn.nodes['.ai-tools'].children[0];
  assert.equal(card.dataset.state, 'completed');
  assert.equal(card.children[0].textContent, 'Completed · search_repository · <users>');
  assert.match(turn.nodes['.ai-answer'].innerHTML, /<strong>Answer<\/strong>/);
  assert.doesNotMatch(turn.nodes['.ai-answer'].innerHTML, /duplicate answer/);
  assert.match(turn.nodes['.ai-answer-ui'].innerHTML, /<strong>Answer<\/strong>/);
  assert.ok(turn.nodes['.ai-stream-status'].texts.every(text => !/search_repository|Using /.test(text)));
  assert.match(source, /\.ai-turn\.bot \.ai-tools,\.ai-turn\.bot \.ai-answer\{display:none!important\}/);
  assert.equal(turn.nodes['.ai-stream-status'].removed, true);
  assert.equal(harness.records.length, 1);
});

test('premature EOF keeps partial answer and interrupts pending tool', async () => {
  const harness = requestHarness([
    {type: 'tool-call', payload: {toolCallId: 'a', toolName: 'read_repository_file', args: {path: 'docs/readme.md'}}},
    {type: 'text-delta', payload: {text: 'Partial answer'}},
  ]);
  await settled(harness);
  const turn = harness.log.children[0];
  assert.equal(turn.nodes['.ai-tools'].children[0].dataset.state, 'interrupted');
  assert.match(turn.nodes['.ai-answer'].innerHTML, /Partial answer/);
  assert.match(turn.nodes['.ai-stream-status'].textContent, /before this answer was complete/);
  assert.equal(harness.records.length, 1);
});

test('generated answer UI is visible outside tool details and invalid layouts report failure', async () => {
  for (const valid of [true, false]) {
    const a2ui = [{version: '1.0', createSurface: {
      surfaceId: 'answer-ui', catalogId: 'sentritec:otus-sources-v1',
      components: valid ? [
        {id: 'root', component: 'Column', children: ['title']},
        {id: 'title', component: 'Text', text: 'Documented workflow', variant: 'h2'},
      ] : [{id: 'root', component: 'Script', text: 'evil'}],
    }}];
    const harness = requestHarness([
      {type: 'tool-call', payload: {toolCallId: 'layout', toolName: 'render_answer_ui', args: {title: 'Documented workflow'}}},
      {type: 'tool-result', payload: {toolCallId: 'layout', toolName: 'render_answer_ui', result: {a2ui}}},
      {type: 'text-delta', payload: {text: 'Complete written explanation.'}},
      {type: 'finish', payload: {stepResult: {reason: 'stop'}}},
    ]);
    await settled(harness);
    const turn = harness.log.children[0];
    const card = turn.nodes['.ai-tools'].children[0];
    if (valid) {
      assert.match(turn.nodes['.ai-answer-ui'].innerHTML, /<h2>Documented workflow<\/h2>/);
      assert.equal(card.dataset.state, 'completed');
    } else {
      assert.match(turn.nodes['.ai-answer-ui'].innerHTML, /Complete written explanation/);
      assert.equal(card.dataset.state, 'failed');
    }
    assert.match(turn.nodes['.ai-answer'].innerHTML, /Complete written explanation/);
  }
});

test('a valid generated UI-only stream succeeds without a duplicate text answer', async () => {
  const a2ui = [{version: '1.0', createSurface: {
    surfaceId: 'ui-only', catalogId: 'sentritec:otus-sources-v1',
    components: [{id: 'root', component: 'Text', text: 'The complete documented answer.'}],
  }}];
  const harness = requestHarness([
    {type: 'tool-call', payload: {toolCallId: 'ui', toolName: 'render_answer_ui'}},
    {type: 'tool-result', payload: {toolCallId: 'ui', toolName: 'render_answer_ui', result: {a2ui}}},
    {type: 'finish', payload: {stepResult: {reason: 'stop'}}},
  ]);
  await settled(harness);
  const turn = harness.log.children[0];
  assert.match(turn.nodes['.ai-answer-ui'].innerHTML, /The complete documented answer/);
  assert.equal(turn.nodes['.ai-answer'].innerHTML, '');
  assert.equal(turn.nodes['.ai-stream-status'].removed, true);
  assert.ok(turn.nodes['.ai-stream-status'].texts.every(text => !/render_answer_ui/.test(text)));
  assert.equal(harness.records.length, 1);
});

test('text-only fallback uses validated A2UI surfaces without truncating long answers', async () => {
  const text = 'A'.repeat(35000) + '\n\nFinal detail with <script>unsafe</script>.';
  const harness = requestHarness([
    {type: 'text-delta', payload: {text}},
    {type: 'finish', payload: {stepResult: {reason: 'stop'}}},
  ]);
  await settled(harness);
  const html = harness.log.children[0].nodes['.ai-answer-ui'].innerHTML;
  assert.equal((html.match(/A/g) || []).length, 35000);
  assert.match(html, /Final detail with &lt;script&gt;unsafe&lt;\/script&gt;/);
  assert.doesNotMatch(html, /<script>/);
  assert.equal((html.match(/ai-ui-card/g) || []).length, 9);
  assert.match(context.textAnswerUiHtml('A'.repeat(3999) + '🦉' + 'End'), /🦉End/);
});

test('response limits remain visible and tool failures remain failed', async () => {
  const harness = requestHarness([
    {type: 'tool-call', payload: {toolCallId: 'a', toolName: 'search_repository'}},
    {type: 'tool-result', payload: {toolCallId: 'a', toolName: 'search_repository', isError: true, result: {error: 'failed'}}},
    {type: 'text-delta', payload: {text: 'Some detail'}},
    {type: 'finish', payload: {stepResult: {reason: 'length'}}},
  ]);
  await settled(harness);
  const turn = harness.log.children[0];
  assert.equal(turn.nodes['.ai-tools'].children[0].dataset.state, 'failed');
  assert.match(turn.nodes['.ai-stream-status'].textContent, /reached its limit/);
});

test('an aborted old request never writes into the next conversation', async () => {
  const harness = requestHarness([
    {type: 'text-delta', payload: {text: 'Old answer'}},
    {type: 'finish', payload: {stepResult: {reason: 'stop'}}},
  ]);
  harness.env.activeRequest.abort();
  harness.env.busy = false;
  await new Promise(resolve => setTimeout(resolve, 10));
  assert.equal(harness.records.length, 0);
  assert.equal(harness.env.activeRequest, null);
  assert.equal(harness.log.children[0].nodes['.ai-answer'].innerHTML, undefined);
});
