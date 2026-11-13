import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { existsSync } from 'node:fs';
import { mkdtemp, mkdir, readFile, realpath, rm, symlink, writeFile } from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import test from 'node:test';

const assistant = fileURLToPath(new URL('../../../', import.meta.url));
const bash = process.platform === 'win32' && existsSync('C:/Program Files/Git/bin/bash.exe')
  ? 'C:/Program Files/Git/bin/bash.exe' : 'bash';
const bashAvailable = spawnSync(bash, ['--version'], { windowsHide: true }).status === 0;
const pythonCandidates = [process.env.PYTHON, 'python3', 'python'].filter(Boolean);
const uvPython = spawnSync('uv', ['python', 'find'], { encoding: 'utf8', windowsHide: true });
if (uvPython.status === 0) pythonCandidates.push(uvPython.stdout.trim());
const python = pythonCandidates.find((candidate) => spawnSync(candidate, ['--version'], { windowsHide: true }).status === 0);
const posix = (filename) => process.platform === 'win32'
  ? filename.replace(/\\/g, '/').replace(/^([A-Za-z]):/, (_, drive) => '/' + drive.toLowerCase()) : filename;
const quote = (text) => "'" + text.replace(/'/g, "'\\''") + "'";

async function fixture(mode = 'valid') {
  const temporary = await mkdtemp(path.join(os.tmpdir(), 'otus-deploy-test-'));
  const root = path.join(temporary, 'deployment');
  const bin = path.join(temporary, 'bin');
  await mkdir(path.join(root, 'shared'), { recursive: true });
  await mkdir(path.join(root, 'releases'));
  await mkdir(bin);
  await writeFile(path.join(root, 'shared', '.env'), 'OPENAI_API_KEY=otus-test-placeholder\nPORT=4111\n');
  await writeFile(path.join(root, 'shared', 'node-path'), posix(path.join(bin, 'node')) + '\n');
  await writeFile(path.join(root, 'shared', 'history.db'), 'existing-history');
  const log = path.join(temporary, 'commands.log');
  const shims = {
    node: 'exec ' + quote(posix(process.execPath)) + ' "$@"',
    flock: 'exit 0',
    npm: 'printf "npm %s\\n" "$*" >> "$OTUS_TEST_LOG"; exit "${OTUS_TEST_NPM_STATUS:-0}"',
    sudo: 'printf "sudo %s\\n" "$*" >> "$OTUS_TEST_LOG"; exit 0',
    curl: 'printf "curl %s\\n" "$*" >> "$OTUS_TEST_LOG"; exit "${OTUS_TEST_CURL_STATUS:-0}"',
    sleep: 'exit 0',
    python3: 'exec ' + quote(posix(python)) + ' "$@"',
  };
  for (const [name, body] of Object.entries(shims)) await writeFile(path.join(bin, name), '#!/usr/bin/env bash\n' + body + '\n', { mode: 0o755 });
  const archive = path.join(temporary, 'release.tar.gz');
  const archiveResult = spawnSync(python, ['-c', `
import io, sys, tarfile
files = {
 'docs/README.md': 'deployment documentation evidence',
 'docs/assistant/ts/docs-chatbot/package.json': '{"name":"otus-deployment-fixture","version":"1.0.0","private":true}',
 'docs/assistant/ts/docs-chatbot/package-lock.json': '{"name":"otus-deployment-fixture","lockfileVersion":3,"packages":{}}',
 'docs/assistant/ts/docs-chatbot/src/mastra/index.ts': 'export const fixture = true;',
 'docs/assistant/ts/docs-chatbot/.mastra/output/index.mjs': 'console.log("fixture");',
}
with tarfile.open(sys.argv[1], 'w:gz') as archive:
 for name, content in files.items():
  entry=tarfile.TarInfo(name); data=content.encode(); entry.size=len(data); archive.addfile(entry,io.BytesIO(data))
 if sys.argv[2] == 'traversal':
  entry=tarfile.TarInfo('../outside.txt'); data=b'escape'; entry.size=len(data); archive.addfile(entry,io.BytesIO(data))
 if sys.argv[2] == 'symlink':
  entry=tarfile.TarInfo('docs/unsafe-link'); entry.type=tarfile.SYMTYPE; entry.linkname='/etc/passwd'; archive.addfile(entry)
`, archive, mode], { encoding: 'utf8', windowsHide: true });
  assert.equal(archiveResult.status, 0, archiveResult.stderr);
  return {
    root, temporary, log,
    run(overrides = {}) {
      return spawnSync(bash, [posix(path.join(assistant, 'deploy.sh')), posix(archive)], {
        encoding: 'utf8', windowsHide: true, timeout: 30_000,
        env: { ...process.env, PATH: posix(bin) + ':' + posix(path.dirname(process.execPath)) + ':/usr/bin:/mingw64/bin:' + process.env.PATH,
          OTUS_ROOT: posix(root), OTUS_TEST_LOG: posix(log), OTUS_HEALTH_ATTEMPTS: '1', ...overrides },
      });
    },
    async cleanup() { await rm(temporary, { recursive: true, force: true, maxRetries: 3, retryDelay: 100 }); },
  };
}

test('deployment and installer scripts parse as Bash', { skip: !bashAvailable }, () => {
  for (const filename of ['install.sh', 'deploy.sh']) {
    const result = spawnSync(bash, ['-n', posix(path.join(assistant, filename))], { encoding: 'utf8', windowsHide: true });
    assert.equal(result.status, 0, result.stderr);
  }
});

for (const mode of ['traversal', 'symlink']) test('deployment rejects unsafe archive ' + mode, { skip: !bashAvailable || !python }, async () => {
  const f = await fixture(mode);
  try {
    const result = f.run();
    assert.notEqual(result.status, 0, 'unsafe archives must fail');
    assert.match(result.stderr, /Unsafe release archive entry/, result.stdout + result.stderr);
    assert.equal(existsSync(path.join(f.temporary, 'outside.txt')), false);
    assert.equal(existsSync(path.join(f.root, 'current')), false);
    assert.equal(existsSync(f.log), false, 'validation must fail before installing dependencies or restarting services');
    assert.equal(await readFile(path.join(f.root, 'shared', 'history.db'), 'utf8'), 'existing-history');
  } finally { await f.cleanup(); }
});

test('dependency failure preserves shared data and never promotes a release', { skip: !bashAvailable || !python }, async () => {
  const f = await fixture();
  try {
    const result = f.run({ OTUS_TEST_NPM_STATUS: '19' });
    assert.notEqual(result.status, 0);
    const log = await readFile(f.log, 'utf8');
    assert.match(log, /npm ci/);
    assert.doesNotMatch(log, /sudo .*restart/);
    assert.equal(existsSync(path.join(f.root, 'current')), false);
    assert.equal(await readFile(path.join(f.root, 'shared', 'history.db'), 'utf8'), 'existing-history');
    assert.equal(await readFile(path.join(f.root, 'shared', '.env'), 'utf8'), 'OPENAI_API_KEY=otus-test-placeholder\nPORT=4111\n');
  } finally { await f.cleanup(); }
});

const skipPromotion = !bashAvailable || !python || process.platform === 'win32';
test('healthy deployment promotes a release with a searchable Git snapshot', { skip: skipPromotion }, async () => {
  const f = await fixture();
  try {
    const result = f.run();
    assert.equal(result.status, 0, result.stdout + result.stderr);
    const release = await realpath(path.join(f.root, 'current'));
    assert.equal(path.dirname(release), path.join(f.root, 'releases'));
    const git = spawnSync('git', ['ls-files', 'docs/README.md'], { cwd: release, encoding: 'utf8' });
    assert.equal(git.stdout.trim(), 'docs/README.md');
    assert.match(await readFile(f.log, 'utf8'), /sudo -n systemctl restart otus-assistant.service/);
  } finally { await f.cleanup(); }
});

test('failed health check restores the previous release without changing shared history', { skip: skipPromotion }, async () => {
  const f = await fixture();
  try {
    const previous = path.join(f.root, 'releases', 'previous');
    await mkdir(previous, { recursive: true });
    await symlink(previous, path.join(f.root, 'current'));
    const result = f.run({ OTUS_TEST_CURL_STATUS: '22' });
    assert.notEqual(result.status, 0);
    assert.equal(await realpath(path.join(f.root, 'current')), previous);
    const log = await readFile(f.log, 'utf8');
    assert.equal((log.match(/systemctl restart otus-assistant.service/g) || []).length, 2);
    assert.equal(await readFile(path.join(f.root, 'shared', 'history.db'), 'utf8'), 'existing-history');
  } finally { await f.cleanup(); }
});

test('an unhealthy first deployment removes current and stops the service', { skip: skipPromotion }, async () => {
  const f = await fixture();
  try {
    const result = f.run({ OTUS_TEST_CURL_STATUS: '22' });
    assert.notEqual(result.status, 0);
    assert.equal(existsSync(path.join(f.root, 'current')), false);
    assert.match(await readFile(f.log, 'utf8'), /systemctl stop otus-assistant.service/);
    assert.equal(await readFile(path.join(f.root, 'shared', 'history.db'), 'utf8'), 'existing-history');
  } finally { await f.cleanup(); }
});
