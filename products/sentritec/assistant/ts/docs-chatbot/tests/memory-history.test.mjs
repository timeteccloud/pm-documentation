import assert from 'node:assert/strict';
import { randomUUID } from 'node:crypto';
import { mkdtemp, rm } from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import test from 'node:test';
import { Agent } from '@mastra/core/agent';
import { Mastra } from '@mastra/core/mastra';
import { RequestContext } from '@mastra/core/request-context';
import { createMockModel } from '@mastra/core/test-utils/llm-mock';
import { LibSQLStore } from '@mastra/libsql';
import { Memory } from '@mastra/memory';
import { STREAM_GENERATE_ROUTE } from '@mastra/server/handlers/agents';
import { otusAgent } from '../src/mastra/agents/otus.ts';

test('OTUS memory persists streamed conversations and reloads history after reopening storage', async () => {
  const temporary = await mkdtemp(path.join(os.tmpdir(), 'otus-memory-history-'));
  const url = 'file:' + path.join(temporary, 'history.db').replace(/\\/g, '/');
  const resource = randomUUID();
  const thread = randomUUID();
  const prompts = [];
  const options = (await otusAgent.getMemory()).getMergedThreadConfig();
  const stores = [];
  function createRuntime() {
    const storage = new LibSQLStore({ id: randomUUID(), url });
    stores.push(storage);
    // Title generation is a separate background task; this test covers message recall.
    const memory = new Memory({ options: { ...options, generateTitle: false } });
    const agent = new Agent({
      id: 'otus', name: 'Otus memory regression', instructions: 'Remember the user context.',
      model: createMockModel({ mockText: 'I have recorded the project name.', version: 'v2', spyStream: (call) => prompts.push(call.prompt) }),
      memory,
    });
    return { mastra: new Mastra({ storage, agents: { otus: agent } }), memory, storage };
  }
  async function send(runtime, text, threadId = thread) {
    const stream = await STREAM_GENERATE_ROUTE.handler({
      mastra: runtime.mastra, agentId: 'otus', requestContext: new RequestContext(),
      messages: [{ role: 'user', content: text }], memory: { resource, thread: { id: threadId } },
    });
    const chunks = [];
    for await (const chunk of stream) chunks.push(chunk);
    assert.equal(chunks.at(-1).type, 'finish');
    assert.ok(!chunks.some((chunk) => chunk.type === 'error'));
    await runtime.memory.settled();
  }
  try {
    const first = createRuntime();
    await send(first, 'My project is called Cedar-Copper-731.');
    const saved = await first.memory.getThreadById({ threadId: thread, resourceId: resource });
    assert.equal(saved.resourceId, resource);
    const savedMessages = await first.memory.recall({ threadId: thread, resourceId: resource });
    assert.equal(savedMessages.messages.length, 2, 'both user and assistant turns must be stored');
    await first.mastra.shutdown();
    await first.storage.close();

    const restarted = createRuntime();
    await send(restarted, 'What was the project name I just told you?');
    assert.match(JSON.stringify(prompts.at(-1)), /Cedar-Copper-731/);
    assert.match(JSON.stringify(prompts.at(-1)), /I have recorded the project name/);
    const continued = await restarted.memory.recall({ threadId: thread, resourceId: resource });
    assert.equal(continued.messages.length, 4);

    await send(restarted, 'This is a new conversation.', randomUUID());
    assert.doesNotMatch(JSON.stringify(prompts.at(-1)), /Cedar-Copper-731/);
    await restarted.mastra.shutdown();
  } finally {
    await Promise.all(stores.map((store) => store.close()));
    await rm(temporary, { recursive: true, force: true, maxRetries: 5, retryDelay: 100 });
  }
});
