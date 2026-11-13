import assert from 'node:assert/strict';
import test from 'node:test';
import { readFileSync } from 'node:fs';
import { withSourceSurface } from '../src/mastra/ui/source-surface.ts';

test('source surfaces preserve evidence and bound the trusted catalog payload', () => {
  const evidence = { matches: [{ path: 'docs/test.md', line: 4 }] };
  const sources = Array.from({ length: 10 }, () => ({
    title: 'T'.repeat(400), path: 'P'.repeat(600), url: '/srs/test.html',
    startLine: 4, excerpt: 'X'.repeat(1000),
  }));
  const output = withSourceSurface(evidence, sources);
  assert.equal(output.matches, evidence.matches);
  const message = output.a2ui[0];
  assert.equal(message.version, '1.0');
  assert.equal(message.createSurface.catalogId, 'sentritec:otus-sources-v1');
  const component = message.createSurface.components[0];
  assert.equal(component.id, 'root');
  assert.equal(component.component, 'SourceList');
  assert.equal(component.sources.length, 8);
  assert.equal(component.sources[0].title.length, 300);
  assert.equal(component.sources[0].path.length, 500);
  assert.equal(component.sources[0].excerpt.length, 800);
  assert.notEqual(message.createSurface.surfaceId, withSourceSurface({}, sources).a2ui[0].createSurface.surfaceId);
  assert.deepEqual(withSourceSurface(evidence, []).a2ui, []);
  const catalog = JSON.parse(readFileSync(new URL('../../../a2ui-catalog.json', import.meta.url)));
  assert.equal(catalog.catalogId, message.createSurface.catalogId);
  assert.equal(catalog.protocolVersion, message.version);
  assert.equal(catalog.components.SourceList.properties.component.const, component.component);
  assert.equal(catalog.components.SourceList.properties.sources.maxItems, component.sources.length);
});
