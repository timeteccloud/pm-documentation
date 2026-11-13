import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { existsSync, readFileSync } from 'node:fs';
import { mkdtemp, mkdir, readFile, readdir, rm, writeFile } from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import { parseEnv } from 'node:util';
import test from 'node:test';

const installer = readFileSync(new URL('../../../install.sh', import.meta.url), 'utf8');
const migration = installer.match(/^runuser[^\n]*<<'JS'\r?\n([\s\S]*?)^JS\r?$/m)?.[1];
assert.ok(migration, 'test must execute the exact installer migration, not a duplicate implementation');

async function fixture(env = 'OPENAI_API_KEY=otus-test-placeholder\nOTUS_VECTOR_DATABASE_URL=file:vectors.db\n') {
  const temporary = await mkdtemp(path.join(os.tmpdir(), 'otus-install-migration-'));
  const legacy = path.join(temporary, 'legacy');
  const root = path.join(temporary, 'installation');
  const shared = path.join(root, 'shared');
  await mkdir(path.join(legacy, 'src', 'mastra', 'public'), { recursive: true });
  await mkdir(shared, { recursive: true });
  await writeFile(path.join(legacy, '.env'), env);
  return {
    legacy, root, shared, temporary,
    run(memory) {
      return spawnSync(process.execPath, ['--input-type=module', '-', legacy, root, ...(memory ? [memory] : [])], {
        input: migration, encoding: 'utf8', windowsHide: true, timeout: 10_000,
      });
    },
    async cleanup() { await rm(temporary, { recursive: true, force: true }); },
  };
}

test('installer migrates database recovery files and parses dotenv without executing shell text', async () => {
  const f = await fixture();
  try {
    const marker = path.join(f.temporary, 'must-not-exist');
    const literal = '$(touch ' + marker + ')';
    await writeFile(path.join(f.legacy, '.env'), 'OPENAI_API_KEY=otus-test-placeholder\nOTUS_VECTOR_DATABASE_URL=file:vectors.db\nSHELL_LITERAL=' + literal + '\n');
    const files = new Map([
      ['src/mastra/public/mastra.db', 'memory'], ['src/mastra/public/mastra.db-wal', 'memory-wal'],
      ['src/mastra/public/mastra.db-shm', 'memory-shm'], ['vectors.db', 'vectors'],
      ['vectors.db-wal', 'vectors-wal'], ['vectors.db-shm', 'vectors-shm'],
      ['mastra.duckdb', 'observability'], ['mastra.duckdb.wal', 'observability-wal'],
    ]);
    for (const [filename, data] of files) await writeFile(path.join(f.legacy, filename), data);
    const result = f.run();
    assert.equal(result.status, 0, result.stderr);
    assert.equal(existsSync(marker), false);
    for (const [filename, data] of files) assert.equal(await readFile(path.join(f.legacy, filename), 'utf8'), data, 'legacy originals must remain unchanged');
    const copies = {
      'mastra.db': 'memory', 'mastra.db-wal': 'memory-wal', 'mastra.db-shm': 'memory-shm',
      'docs.db': 'vectors', 'docs.db-wal': 'vectors-wal', 'docs.db-shm': 'vectors-shm',
      'mastra.duckdb': 'observability', 'mastra.duckdb.wal': 'observability-wal',
    };
    for (const [filename, data] of Object.entries(copies)) assert.equal(await readFile(path.join(f.shared, filename), 'utf8'), data);
    const env = parseEnv(await readFile(path.join(f.shared, '.env'), 'utf8'));
    assert.equal(env.SHELL_LITERAL, literal);
    assert.equal(env.OPENAI_API_KEY, 'otus-test-placeholder');
    const native = (value) => process.platform === 'win32' ? value.replace(/\\\\/g, '\\') : value;
    assert.equal(native(env.TURSO_DATABASE_URL), 'file:' + path.join(f.shared, 'mastra.db'));
    assert.equal(native(env.OTUS_VECTOR_DATABASE_URL), 'file:' + path.join(f.shared, 'docs.db'));
    assert.equal(native(env.OTUS_REPO_DIR), path.join(f.root, 'current'));
    assert.equal(native(env.OTUS_DOCS_DIR), path.join(f.root, 'current', 'docs'));
    assert.equal(env.MASTRA_HOST, '127.0.0.1');
    assert.equal(env.PORT, '4111');
    assert.ok(!(await readdir(f.shared)).some((filename) => filename.startsWith('.migration-')));
  } finally { await f.cleanup(); }
});

test('installer reruns preserve shared database bytes and the existing server environment', async () => {
  const f = await fixture();
  try {
    await writeFile(path.join(f.legacy, 'mastra.db'), 'legacy-copy');
    assert.equal(f.run().status, 0);
    await writeFile(path.join(f.shared, 'mastra.db'), 'active-server-history');
    await writeFile(path.join(f.shared, 'mastra.db-wal'), 'active-wal');
    await writeFile(path.join(f.shared, 'docs.db'), 'active-vector-index');
    await writeFile(path.join(f.legacy, '.env'), 'OPENAI_API_KEY=must-not-replace-current-key\n');
    const before = await readFile(path.join(f.shared, '.env'), 'utf8');
    const rerun = f.run();
    assert.equal(rerun.status, 0, rerun.stderr);
    assert.equal(await readFile(path.join(f.shared, 'mastra.db'), 'utf8'), 'active-server-history');
    assert.equal(await readFile(path.join(f.shared, 'mastra.db-wal'), 'utf8'), 'active-wal');
    assert.equal(await readFile(path.join(f.shared, 'docs.db'), 'utf8'), 'active-vector-index');
    const after = await readFile(path.join(f.shared, '.env'), 'utf8');
    const normalized = (text) => Object.fromEntries(Object.entries(parseEnv(text)).map(([key, value]) => [
      key, process.platform === 'win32' ? value.replace(/\\\\/g, '\\') : value,
    ]));
    assert.deepEqual(normalized(after), normalized(before));
    if (process.platform !== 'win32') assert.equal(after, before, 'Linux reruns should not append duplicate settings');
  } finally { await f.cleanup(); }
});

test('installer retains remote Turso configuration and refuses a conflicting local override', async () => {
  const f = await fixture('OPENAI_API_KEY=otus-test-placeholder\nTURSO_DATABASE_URL=libsql://memory.example\nTURSO_AUTH_TOKEN=test-token\n');
  try {
    await writeFile(path.join(f.legacy, 'mastra.db'), 'local-data');
    const result = f.run();
    assert.equal(result.status, 0, result.stderr);
    const env = parseEnv(await readFile(path.join(f.shared, '.env'), 'utf8'));
    assert.equal(env.TURSO_DATABASE_URL, 'libsql://memory.example');
    assert.equal(env.TURSO_AUTH_TOKEN, 'test-token');
    assert.equal(existsSync(path.join(f.shared, 'mastra.db')), false);
    assert.equal(existsSync(path.join(f.shared, 'docs.db')), false);
    const conflicting = f.run('mastra.db');
    assert.notEqual(conflicting.status, 0);
    assert.match(conflicting.stderr, /remote TURSO_DATABASE_URL/);
  } finally { await f.cleanup(); }
});

test('installer refuses ambiguous legacy databases until the actual memory file is selected', async () => {
  const f = await fixture();
  try {
    await writeFile(path.join(f.legacy, 'mastra.db'), 'root-memory');
    await writeFile(path.join(f.legacy, 'src', 'mastra', 'public', 'mastra.db'), 'dev-memory');
    const ambiguous = f.run();
    assert.notEqual(ambiguous.status, 0);
    assert.match(ambiguous.stderr, /Two legacy memory databases exist/);
    assert.equal(existsSync(path.join(f.shared, 'mastra.db')), false);
    const selected = f.run('src/mastra/public/mastra.db');
    assert.equal(selected.status, 0, selected.stderr);
    assert.equal(await readFile(path.join(f.shared, 'mastra.db'), 'utf8'), 'dev-memory');
    assert.equal(await readFile(path.join(f.legacy, 'mastra.db'), 'utf8'), 'root-memory');
  } finally { await f.cleanup(); }
});

test('installer rejects a missing explicit memory database before publishing shared data', async () => {
  const f = await fixture();
  try {
    const result = f.run('missing.db');
    assert.notEqual(result.status, 0);
    assert.match(result.stderr, /specified legacy memory database does not exist/);
    assert.equal(existsSync(path.join(f.shared, 'mastra.db')), false);
    assert.equal(existsSync(path.join(f.shared, 'docs.db')), false);
  } finally { await f.cleanup(); }
});
