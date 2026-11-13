import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import test from 'node:test';
import vm from 'node:vm';
import { answerUiSchema, renderAnswerUiTool } from '../src/mastra/tools/answer-ui.ts';

const widget = readFileSync(new URL('../../../assistant_widget.py', import.meta.url), 'utf8');
const helpers = widget.slice(widget.indexOf('  function escapeHtml('), widget.indexOf('  // Where the agent lives.'));
const renderer = vm.createContext({ DOCS_ROOT: '/' });
vm.runInContext(helpers, renderer);
const input = {
  title: 'Access assignment',
  sections: [
    { heading: 'Before you begin', body: 'Check the user’s **group** and access level.' },
    { heading: 'Steps', body: '1. Open the user.\n2. Check their credential.\n\n[Users SRS](/srs/users.html)' },
  ],
  sources: [{ title: 'Users SRS', path: 'docs/srs/users.html', url: '/srs/users.html', startLine: 10, endLine: 20 }],
};

test('agent-selected sections become trusted native A2UI layout components', async () => {
  const result = await renderAnswerUiTool.execute(input);
  const surface = result.a2ui[0].createSurface;
  assert.equal(result.a2ui[0].version, '1.0');
  assert.equal(surface.catalogId, 'sentritec:otus-sources-v1');
  assert.equal(surface.components[0].component, 'Column');
  assert.equal(surface.components.filter((component) => component.component === 'Card').length, 2);
  const html = renderer.a2uiSourcesHtml(JSON.parse(JSON.stringify(result.a2ui)));
  assert.match(html, /<h2>Access assignment<\/h2>/);
  assert.match(html, /<h3>Before you begin<\/h3>/);
  assert.match(html, /<strong>group<\/strong>/);
  assert.match(html, /<ol><li>Open the user/);
  assert.match(html, /href="\/srs\/users.html"/);
  assert.match(html, /docs\/srs\/users.html:10–20/);
});

test('answer tool validates sizes, trusted fields and source URLs', () => {
  for (const invalid of [
    { ...input, sections: [] },
    { ...input, sections: Array(9).fill(input.sections[0]) },
    { ...input, sections: [{ body: 'x'.repeat(4001) }] },
    { ...input, sections: Array(6).fill({ body: 'x'.repeat(4000) }) },
    { ...input, sections: [{ body: 'Text', onClick: 'evil()' }] },
    { ...input, sources: [{ ...input.sources[0], url: 'javascript:alert(1)' }] },
  ]) assert.equal(answerUiSchema.safeParse(invalid).success, false);
});

test('native renderer rejects malformed trees, unsupported components and executable content', async () => {
  const result = await renderAnswerUiTool.execute({ title: '<img src=x onerror=evil()>', sections: [{ body: '<script>evil()</script>\n\n[x](javascript:evil)' }] });
  const safe = renderer.a2uiSourcesHtml(result.a2ui);
  assert.match(safe, /&lt;img/);
  assert.doesNotMatch(safe, /<(?:img|script)\b|href="javascript:/i);
  const base = (components) => [{ version: '1.0', createSurface: { surfaceId: 'test', catalogId: 'sentritec:otus-sources-v1', components } }];
  for (const components of [
    [{ id: 'root', component: 'Column', children: ['root'] }],
    [{ id: 'root', component: 'Card', child: 'missing' }],
    [{ id: 'root', component: 'Script', text: 'evil()' }],
    [{ id: 'root', component: 'Text', text: { '@path': '/untrusted' } }],
    [{ id: 'root', component: 'Text', text: 'Text', action: { function: 'eval' } }],
    [{ id: 'root', component: 'Text', text: 'Text' }, { id: 'unused', component: 'Text', text: 'Unused' }],
    [{ id: 'root', component: 'Text', text: 'Text' }, { id: 'root', component: 'Text', text: 'Duplicate' }],
    Array.from({ length: 41 }, (_, index) => ({ id: index ? 'x' + index : 'root', component: 'Text', text: 'Text' })),
  ]) assert.equal(renderer.a2uiSourcesHtml(base(components)), '');
  const catalog = JSON.parse(readFileSync(new URL('../../../a2ui-catalog.json', import.meta.url)));
  for (const component of ['Column', 'Text', 'Card', 'SourceList']) assert(catalog.components[component]);
});
