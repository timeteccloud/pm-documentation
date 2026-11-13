import assert from 'node:assert/strict';
import test from 'node:test';
import { Agent } from '@mastra/core/agent';
import { Mastra } from '@mastra/core/mastra';
import { RequestContext } from '@mastra/core/request-context';
import { MastraLanguageModelV2Mock } from '@mastra/core/test-utils/llm-mock';
import { createTool } from '@mastra/core/tools';
import { STREAM_GENERATE_ROUTE } from '@mastra/server/handlers/agents';
import { z } from 'zod';

test('the installed stream route emits real tool activity followed by streamed text', async () => {
  let calls = 0;
  const source = { path: 'docs/example.md', line: 3, text: 'Documented behavior' };
  const model = new MastraLanguageModelV2Mock({
    doStream: async (options) => {
      assert.equal(options.maxOutputTokens, 1234);
      const parts = calls++ === 0
        ? [
          { type: 'tool-call', toolCallId: 'search-1', toolName: 'search_repository', input: '{"query":"behavior"}' },
          { type: 'finish', finishReason: 'tool-calls', usage: { inputTokens: 1, outputTokens: 1 } },
        ]
        : [
          { type: 'text-start', id: 'answer-1' },
          { type: 'text-delta', id: 'answer-1', delta: 'Documented ' },
          { type: 'text-delta', id: 'answer-1', delta: 'behavior' },
          { type: 'text-end', id: 'answer-1' },
          { type: 'finish', finishReason: 'stop', usage: { inputTokens: 1, outputTokens: 2 } },
        ];
      return {
        stream: new ReadableStream({
          start(controller) {
            controller.enqueue({ type: 'stream-start', warnings: [] });
            for (const part of parts) controller.enqueue(part);
            controller.close();
          },
        }),
      };
    },
  });
  const search = createTool({
    id: 'search_repository',
    description: 'Search repository documentation',
    inputSchema: z.object({ query: z.string() }),
    execute: async ({ query }) => {
      assert.equal(query, 'behavior');
      return { matches: [source] };
    },
  });
  const agent = new Agent({
    id: 'otus', name: 'Otus stream regression', instructions: 'Search before answering.', model,
    tools: { search_repository: search },
    defaultOptions: { maxSteps: 3, modelSettings: { maxOutputTokens: 1234 } },
  });
  const mastra = new Mastra({ agents: { otus: agent } });
  const stream = await STREAM_GENERATE_ROUTE.handler({
    mastra, agentId: 'otus', requestContext: new RequestContext(),
    messages: [{ role: 'user', content: 'Find documented behavior.' }],
  });
  const chunks = [];
  for await (const chunk of stream) chunks.push(chunk);
  assert.equal(calls, 2, 'agent defaults must permit a tool round trip');
  const toolCall = chunks.find((chunk) => chunk.type === 'tool-call');
  assert.equal(toolCall.payload.toolName, 'search_repository');
  assert.equal(toolCall.payload.toolCallId, 'search-1');
  assert.deepEqual(toolCall.payload.args, { query: 'behavior' });
  const toolResult = chunks.find((chunk) => chunk.type === 'tool-result');
  assert.deepEqual(toolResult.payload.result, { matches: [source] });
  assert.ok(chunks.indexOf(toolCall) < chunks.indexOf(toolResult));
  assert.equal(chunks.filter((chunk) => chunk.type === 'text-delta').map((chunk) => chunk.payload.text).join(''), 'Documented behavior');
  assert.equal(chunks.at(-1).type, 'finish');
  assert.equal(chunks.at(-1).payload.stepResult.reason, 'stop');
  assert.ok(!chunks.some((chunk) => chunk.type === 'error' || chunk.type === 'tool-error'));
});
