import assert from 'node:assert/strict';
import { mkdtemp, mkdir, rm, writeFile } from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import test from 'node:test';
import { memoryDatabaseUrl } from '../src/mastra/storage-config.ts';

test('memory storage adopts existing dev chats and stays outside generated output', async () => {
  const root = await mkdtemp(path.join(os.tmpdir(), 'otus-storage-config-'));
  try {
    assert.equal(fileURLToPath(memoryDatabaseUrl(undefined, root)), path.join(root, 'mastra.db'));
    const legacy = path.join(root, 'src', 'mastra', 'public', 'mastra.db');
    await mkdir(path.dirname(legacy), { recursive: true });
    await writeFile(legacy, 'existing history placeholder');
    assert.equal(fileURLToPath(memoryDatabaseUrl(undefined, root)), legacy);
    assert.equal(fileURLToPath(memoryDatabaseUrl('file:custom.db', root)), path.join(root, 'custom.db'));
    assert.equal(memoryDatabaseUrl(pathToFileURL(legacy).href, root), pathToFileURL(legacy).href);
    assert.equal(memoryDatabaseUrl('libsql://example.turso.io', root), 'libsql://example.turso.io');
    assert.equal(memoryDatabaseUrl('file::memory:', root), 'file::memory:');
  } finally {
    await rm(root, { recursive: true, force: true });
  }
});

test('default memory path does not change with the runtime working directory', async () => {
  const originalDirectory = process.cwd();
  const temporary = await mkdtemp(path.join(os.tmpdir(), 'otus-storage-cwd-'));
  const originalUrl = process.env.TURSO_DATABASE_URL;
  delete process.env.TURSO_DATABASE_URL;
  try {
    const before = memoryDatabaseUrl();
    process.chdir(temporary);
    assert.equal(memoryDatabaseUrl(), before);
    assert.ok(path.isAbsolute(fileURLToPath(before)));
  } finally {
    process.chdir(originalDirectory);
    if (originalUrl === undefined) delete process.env.TURSO_DATABASE_URL;
    else process.env.TURSO_DATABASE_URL = originalUrl;
    await rm(temporary, { recursive: true, force: true });
  }
});
