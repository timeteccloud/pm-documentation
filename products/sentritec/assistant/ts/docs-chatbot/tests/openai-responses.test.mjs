import assert from 'node:assert/strict';
import test from 'node:test';

test('the actual OTUS model sends GPT-6 Luna to the OpenAI Responses API', async () => {
  const originalFetch = globalThis.fetch;
  const originalKey = process.env.OPENAI_API_KEY;
  const requests = [];
  process.env.OPENAI_API_KEY = 'otus-test-placeholder';
  globalThis.fetch = async (input, init) => {
    const request = new Request(input, init);
    requests.push({ url: request.url, body: await request.json() });
    return new Response(JSON.stringify({ error: { message: 'OTUS test intercepted request', type: 'invalid_request_error' } }), {
      status: 400, headers: { 'content-type': 'application/json' },
    });
  };
  try {
    const { otusAgent } = await import('../src/mastra/agents/otus.ts');
    const model = await otusAgent.getModel();
    await assert.rejects(model.doStream({
      prompt: [{ role: 'user', content: [{ type: 'text', text: 'Test the configured transport.' }] }],
      maxOutputTokens: 32,
    }), /OTUS test intercepted request/);
    assert.equal(requests.length, 1);
    assert.match(new URL(requests[0].url).pathname, /\/responses$/);
    assert.equal(requests[0].body.model, 'gpt-6-luna');
    assert.equal(requests[0].body.stream, true);
    assert.ok(Array.isArray(requests[0].body.input), 'Responses API must receive an input array');
  } finally {
    globalThis.fetch = originalFetch;
    if (originalKey === undefined) delete process.env.OPENAI_API_KEY;
    else process.env.OPENAI_API_KEY = originalKey;
  }
});
