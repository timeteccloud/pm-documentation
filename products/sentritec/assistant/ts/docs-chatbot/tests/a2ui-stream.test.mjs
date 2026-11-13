import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { mkdir, mkdtemp, rm, writeFile } from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import test from 'node:test';
import vm from 'node:vm';
import { Agent } from '@mastra/core/agent';
import { Mastra } from '@mastra/core/mastra';
import { RequestContext } from '@mastra/core/request-context';
import { MastraLanguageModelV2Mock } from '@mastra/core/test-utils/llm-mock';
import { STREAM_GENERATE_ROUTE } from '@mastra/server/handlers/agents';
import { readSrsTool } from '../src/mastra/tools/repository-tools.ts';
import { renderAnswerUiTool } from '../src/mastra/tools/answer-ui.ts';

test('real SRS tool evidence survives the installed SSE route and renders trusted A2UI cards', async () => {
  const root = await mkdtemp(path.join(os.tmpdir(), 'otus-a2ui-stream-'));
  const originalRoot = process.env.OTUS_REPO_DIR;
  process.env.OTUS_REPO_DIR = root;
  try {
    execFileSync('git', ['init', '--quiet'], { cwd: root, windowsHide: true });
    await mkdir(path.join(root, 'docs', 'srs'), { recursive: true });
    await writeFile(path.join(root, 'docs', 'srs', 'users.html'), '<h1>Users &amp; Roles</h1>\n<p>Documented access conditions.</p>');
    let calls = 0;
    const model = new MastraLanguageModelV2Mock({
      doStream: async () => {
        const parts = calls++ === 0 ? [
          { type: 'tool-call', toolCallId: 'read-1', toolName: 'read_srs', input: JSON.stringify({ path: 'docs/srs/users.html', startLine: 1, startColumn: 1, endLine: 2 }) },
          { type: 'finish', finishReason: 'tool-calls', usage: { inputTokens: 1, outputTokens: 1 } },
        ] : [
          { type: 'text-start', id: 'answer-1' },
          { type: 'text-delta', id: 'answer-1', delta: 'Documented access conditions.' },
          { type: 'text-end', id: 'answer-1' },
          { type: 'finish', finishReason: 'stop', usage: { inputTokens: 1, outputTokens: 1 } },
        ];
        return { stream: new ReadableStream({ start(controller) {
          controller.enqueue({ type: 'stream-start', warnings: [] });
          for (const part of parts) controller.enqueue(part);
          controller.close();
        } }) };
      },
    });
    const agent = new Agent({
      id: 'otus', name: 'A2UI transport regression', instructions: 'Read the SRS, then explain it.', model,
      tools: { read_srs: readSrsTool }, defaultOptions: { maxSteps: 3 },
    });
    const stream = await STREAM_GENERATE_ROUTE.handler({
      mastra: new Mastra({ agents: { otus: agent } }), agentId: 'otus', requestContext: new RequestContext(),
      messages: [{ role: 'user', content: 'Explain Users and Roles.' }],
    });
    const events = [];
    for await (const chunk of stream) events.push(chunk);
    const source = readFileSync(new URL('../../../assistant_widget.py', import.meta.url), 'utf8');
    const helpers = source.slice(source.indexOf('  function escapeHtml('), source.indexOf('  // Where the agent lives.'));
    const renderer = vm.createContext({ DOCS_ROOT: '/' });
    vm.runInContext(helpers, renderer);
    const rendered = [];
    const parse = renderer.createSseParser((chunk) => {
      if (chunk.type === 'tool-result') rendered.push(renderer.a2uiSourcesHtml(chunk.payload.result.a2ui));
    });
    const wire = events.map((event) => 'data: ' + JSON.stringify(event) + '\n\n').join('') + 'data: [DONE]\n\n';
    for (const character of wire) parse(character, false);
    parse('', true);
    assert.equal(calls, 2);
    assert.equal(rendered.length, 1);
    assert.match(rendered[0], /class="ai-source-card"/);
    assert.match(rendered[0], /href="\/srs\/users.html"/);
    assert.match(rendered[0], /Users &amp; Roles/);
    assert.match(rendered[0], /Documented access conditions/);
    assert.match(rendered[0], /docs\/srs\/users.html:1–2/);
  } finally {
    if (originalRoot === undefined) delete process.env.OTUS_REPO_DIR;
    else process.env.OTUS_REPO_DIR = originalRoot;
    await rm(root, { recursive: true, force: true });
  }
});

test('an actual generated answer layout survives the native tool/SSE stream and renders sections', async () => {
  let calls = 0;
  const layout = {
    title: 'Why access was denied',
    sections: [{ heading: 'Documented checks', body: '1. Check the **credential**.\n2. Check the schedule.' }],
    sources: [{ title: 'Users SRS', path: 'docs/srs/users.html', url: '/srs/users.html' }],
  };
  const model = new MastraLanguageModelV2Mock({ doStream: async () => {
    const parts = calls++ === 0 ? [
      { type: 'tool-call', toolCallId: 'layout-1', toolName: 'render_answer_ui', input: JSON.stringify(layout) },
      { type: 'finish', finishReason: 'tool-calls', usage: { inputTokens: 1, outputTokens: 1 } },
    ] : [
      { type: 'text-start', id: 'answer-1' },
      { type: 'text-delta', id: 'answer-1', delta: 'Check the documented credential and schedule rules.' },
      { type: 'text-end', id: 'answer-1' },
      { type: 'finish', finishReason: 'stop', usage: { inputTokens: 1, outputTokens: 1 } },
    ];
    return { stream: new ReadableStream({ start(controller) {
      controller.enqueue({ type: 'stream-start', warnings: [] });
      for (const part of parts) controller.enqueue(part);
      controller.close();
    } }) };
  } });
  const agent = new Agent({
    id: 'otus', name: 'Generated A2UI transport regression', instructions: 'Present the documented checks.', model,
    tools: { render_answer_ui: renderAnswerUiTool }, defaultOptions: { maxSteps: 3 },
  });
  const stream = await STREAM_GENERATE_ROUTE.handler({
    mastra: new Mastra({ agents: { otus: agent } }), agentId: 'otus', requestContext: new RequestContext(),
    messages: [{ role: 'user', content: 'Show troubleshooting cards.' }],
  });
  const source = readFileSync(new URL('../../../assistant_widget.py', import.meta.url), 'utf8');
  const renderer = vm.createContext({ DOCS_ROOT: '/' });
  vm.runInContext(source.slice(source.indexOf('  function escapeHtml('), source.indexOf('  // Where the agent lives.')), renderer);
  const rendered = [];
  const parse = renderer.createSseParser((chunk) => {
    if (chunk.type === 'tool-result') rendered.push(renderer.a2uiSourcesHtml(chunk.payload.result.a2ui));
  });
  for await (const chunk of stream) {
    const frame = 'data: ' + JSON.stringify(chunk) + '\n\n';
    for (let index = 0; index < frame.length; index += 7) parse(frame.slice(index, index + 7), false);
  }
  parse('data: [DONE]\n\n', true);
  assert.equal(calls, 2);
  assert.equal(rendered.length, 1);
  assert.match(rendered[0], /<h2>Why access was denied<\/h2>/);
  assert.match(rendered[0], /<h3>Documented checks<\/h3>/);
  assert.match(rendered[0], /<strong>credential<\/strong>/);
  assert.match(rendered[0], /ai-ui-card/);
  assert.match(rendered[0], /href="\/srs\/users.html"/);
});
