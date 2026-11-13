import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { mkdtemp, mkdir, writeFile, rm, symlink } from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import { after, before, test } from 'node:test';
import { findRepositoryFiles, searchRepository, readRepositoryFile, searchRepositoryTool, searchSrs, readSrs, searchSrsTool, readSrsTool } from './repository-tools.ts';

let root;
let outside;
let symlinksAvailable = false;
const originalRoot = process.env.OTUS_REPO_DIR;

before(async () => {
  root = await mkdtemp(path.join(os.tmpdir(), 'otus-repository-'));
  outside = await mkdtemp(path.join(os.tmpdir(), 'otus-outside-'));
  process.env.OTUS_REPO_DIR = root;
  execFileSync('git', ['init', '--quiet'], { cwd: root, windowsHide: true });
  await mkdir(path.join(root, 'docs', 'requirements'), { recursive: true });
  await mkdir(path.join(root, 'docs', 'srs', 'nested'), { recursive: true });
  await mkdir(path.join(root, 'docs', 'non-srs-fixture'), { recursive: true });
  await writeFile(path.join(root, 'docs', 'srs', 'access.html'), '<h1>Current SRS</h1>\n<p>SRS-only-canary &amp; documented exception.</p>\n<script>srs-script-canary</script>');
  await writeFile(path.join(root, 'docs', 'srs', 'nested', 'other.htm'), '<p>SRS-only-canary nested specification.</p>');
  await writeFile(path.join(root, 'docs', 'srs', 'generator.py'), 'SRS-only-canary generator-source-only');
  await writeFile(path.join(root, 'docs', 'srs', 'notes.md'), 'SRS-only-canary source-notes-only');
  await writeFile(path.join(root, 'docs', 'srs', 'long.html'), '<p>' + 'SRS detail. '.repeat(2500) + 'srs-final-exception</p>');
  await writeFile(path.join(root, 'docs', 'non-srs-fixture', 'outside.html'), '<p>SRS-only-canary non-srs-canonical-canary</p>');
  await symlink(path.join(root, 'docs', 'non-srs-fixture'), path.join(root, 'docs', 'srs', 'alias-directory'), 'junction');
  await mkdir(path.join(root, 'frontend'), { recursive: true });
  await writeFile(path.join(root, 'frontend', 'credentials.ts'), 'export const credentialKinds = [];');
  await writeFile(path.join(root, 'docs', 'password-verified.html'), '<p>Password verification documentation</p>');
  await mkdir(path.join(root, 'node_modules'), { recursive: true });
  await writeFile(path.join(root, '.gitignore'), 'ignored.md\n');
  await writeFile(path.join(root, 'docs', 'requirements', 'access.md'), '# Access requirements\nA Badge grants entry.\nSchedules constrain access.\n');
  await writeFile(path.join(root, 'docs', 'flow.html'), '<html>\n<style>secretstyle</style>\n<script>secretscript</script>\n<h1>Door flow</h1>\n<p>A &amp; B enter.</p>\n<div class="ai-greet">widgetspam</div>\n</body></html>');
  await writeFile(path.join(root, 'frontend', 'access.ts'), 'export const access = "Badge";\n');
  await writeFile(path.join(root, 'docs', 'long.md'), Array.from({ length: 300 }, (_, i) => `Requirement ${i + 1}`).join('\n'));
  await writeFile(path.join(root, 'docs', 'long-line.html'), '<p>' + 'Documented detail. '.repeat(1800) + '<strong>late-line-keyword</strong> followed by an exception.</p>');
  await writeFile(path.join(root, 'frontend', 'token-helper.ts'), 'export const normalSource = true;');
  for (const file of ['.env', 'ignored.md', 'node_modules/secret.md', 'docs/secrets.json', 'docs/credentials-production.json', 'docs/secrets_backup.json', 'docs/tokens-prod.txt']) {
    await writeFile(path.join(root, file), 'private-canary');
  }
  await writeFile(path.join(root, 'docs', 'binary.txt'), Buffer.from([0, 1, 2]));
  await writeFile(path.join(outside, 'outside.md'), 'outside-canary');
  await symlink(outside, path.join(root, 'docs', 'outside-directory'), 'junction');
  await symlink(path.join(root, 'node_modules'), path.join(root, 'docs', 'dependency-directory'), 'junction');
  try {
    await symlink(path.join(outside, 'outside.md'), path.join(root, 'docs', 'escape.md'), 'file');
    await symlink(path.join(root, '.env'), path.join(root, 'docs', 'alias.md'), 'file');
    symlinksAvailable = true;
  } catch (error) {
    if (error.code !== 'EPERM') throw error;
  }
});

after(async () => {
  if (originalRoot === undefined) delete process.env.OTUS_REPO_DIR;
  else process.env.OTUS_REPO_DIR = originalRoot;
  await rm(root, { recursive: true, force: true });
  await rm(outside, { recursive: true, force: true });
});

test('finds fresh untracked docs by glob and reports bounded results', async () => {
  const result = await findRepositoryFiles({ pattern: 'docs/requirements/**/*.md' });
  assert.deepEqual(result.files.map((file) => file.path), ['docs/requirements/access.md']);
  assert.match(result.files[0].citationUrl, /github\.com\/timeteccloud\/prototype-sentritec\/blob\/HEAD\/docs\/requirements\/access.md$/);
  assert.equal(result.truncated, false);
  assert.equal((await findRepositoryFiles({ pattern: '**/*.md', limit: 1 })).truncated, true);
});

test('searches literal text case-insensitively with exact source lines, scope and citations', async () => {
  const docs = await searchRepository({ query: 'badge' });
  assert.equal(docs.matches.length, 1);
  assert.equal(docs.matches[0].path, 'docs/requirements/access.md');
  assert.equal(docs.matches[0].line, 2);
  assert.match(docs.matches[0].context, /3: Schedules constrain access/);
  assert.match(docs.matches[0].citationUrl, /#L2$/);
  assert.equal((await searchRepository({ query: 'badge', path: '' })).matches.length, 2);
  assert.equal((await searchRepository({ query: 'absent-term' })).matches.length, 0);
  assert.equal((await searchRepository({ query: 'Requirement', limit: 2 })).truncated, true);
});

test('HTML reads preserve source line numbers and omit scripts, styles, tags and widget', async () => {
  const result = await readRepositoryFile({ path: 'docs/flow.html', startLine: 4, endLine: 7 });
  assert.match(result.content, /4: Door flow\n5: A & B enter\./);
  assert.equal(result.citationUrl, '/flow.html');
  assert.doesNotMatch(result.content, /widgetspam|<p>/);
  for (const query of ['secretstyle', 'secretscript', 'widgetspam']) {
    assert.equal((await searchRepository({ query })).matches.length, 0);
  }
});

test('caps long reads and validates ranges and paths', async () => {
  const result = await readRepositoryFile({ path: 'docs/long.md', endLine: 300 });
  assert.equal(result.endLine, 200);
  assert.equal(result.nextLine, 201);
  assert.equal(result.truncated, true);
  assert.match((await readRepositoryFile({ path: 'docs/long.md', startLine: result.nextLine })).content, /^201: Requirement 201/);
  for (const file of ['../outside.md', '/etc/passwd', 'C:\\secrets.txt', '.env', 'ignored.md', 'docs/secrets.json', 'docs/credentials-production.json', 'docs/secrets_backup.json', 'docs/tokens-prod.txt', 'node_modules/secret.md', 'docs/binary.txt']) {
    await assert.rejects(readRepositoryFile({ path: file }));
  }
  await assert.rejects(readRepositoryFile({ path: 'docs/long.md', startLine: 999 }));
  await assert.rejects(readRepositoryFile({ path: 'docs/long.md', startLine: 10, endLine: 2 }));
  await assert.rejects(searchRepository({ query: 'a', path: '..' }));
});

test('never searches excluded secret, ignored or dependency files', async () => {
  assert.equal((await searchRepository({ query: 'private-canary', path: '' })).matches.length, 0);
  const files = (await findRepositoryFiles({ pattern: '**/*', limit: 100 })).files.map((file) => file.path);
  assert(!files.some((file) => file.includes('secrets.json') || file.includes('ignored.md') || file.includes('node_modules')));
  for (const excluded of ['docs/credentials-production.json', 'docs/secrets_backup.json', 'docs/tokens-prod.txt']) assert(!files.includes(excluded));
  assert(files.includes('frontend/token-helper.ts'));
  assert(files.includes('frontend/credentials.ts'));
  assert(files.includes('docs/password-verified.html'));
});

test('keeps late long-line search hits visible and permits complete continued reads', async () => {
  const search = await searchRepository({ query: 'late-line-keyword' });
  assert.equal(search.matches.length, 1);
  assert.match(search.matches[0].text, /late-line-keyword/);
  assert.match(search.matches[0].context, /late-line-keyword/);
  const first = await readRepositoryFile({ path: 'docs/long-line.html' });
  assert(first.content.length > 20_000);
  assert(first.content.length <= 24_000);
  assert.equal(first.truncated, true);
  assert.equal(first.nextLine, 1);
  const rest = await readRepositoryFile({ path: 'docs/long-line.html', startLine: first.nextLine, startColumn: first.nextColumn });
  assert.match(rest.content, /late-line-keyword followed by an exception/);
  assert.equal(rest.nextLine, null);
  assert.equal(rest.truncated, false);
});

test('tool execution preserves evidence and emits the supported A2UI source catalog', async () => {
  const result = await searchRepositoryTool.execute({ query: 'Badge', path: 'docs', limit: 2 });
  assert.equal(result.matches[0].path, 'docs/requirements/access.md');
  assert.equal(result.a2ui[0].version, '1.0');
  const surface = result.a2ui[0].createSurface;
  assert.equal(surface.catalogId, 'sentritec:otus-sources-v1');
  assert.equal(surface.components[0].component, 'SourceList');
  assert.equal(surface.components[0].sources[0].startLine, 2);
});

test('rejects symlinks escaping the checkout or pointing at excluded files', async (t) => {
  if (!symlinksAvailable) return t.skip('Windows symlink privilege unavailable.');
  for (const file of ['docs/escape.md', 'docs/alias.md']) await assert.rejects(readRepositoryFile({ path: file }));
  assert.equal((await searchRepository({ query: 'outside-canary' })).matches.length, 0);
  assert.equal((await findRepositoryFiles({ pattern: 'docs/escape.md' })).files.length, 0);
});

test('rejects directory junctions to outside or excluded sources without Windows symlink privileges', async () => {
  for (const file of ['docs/outside-directory/outside.md', 'docs/dependency-directory/secret.md']) {
    await assert.rejects(readRepositoryFile({ path: file }));
  }
  const discovered = await findRepositoryFiles({ pattern: 'docs/**/*', limit: 100 });
  assert(!discovered.files.some((file) => /outside-directory|dependency-directory/.test(file.path)));
  assert.equal((await searchRepository({ query: 'outside-canary' })).matches.length, 0);
});

test('SRS search includes only rendered HTML specifications with source lines and A2UI evidence', async () => {
  const result = await searchSrs({ query: 'srs-only-canary' });
  assert.deepEqual(result.matches.map((match) => match.path), ['docs/srs/access.html', 'docs/srs/nested/other.htm']);
  assert.equal(result.matches[0].line, 2);
  assert.equal(result.matches[0].citationUrl, '/srs/access.html');
  assert.match(result.matches[0].text, /& documented exception/);
  assert.equal((await searchSrs({ query: 'srs-script-canary' })).matches.length, 0);
  assert.equal((await searchSrs({ query: 'source-notes-only' })).matches.length, 0);
  assert.equal((await searchSrs({ query: 'generator-source-only' })).matches.length, 0);
  assert.equal((await searchSrs({ query: 'non-srs-canonical-canary' })).matches.length, 0);
  assert.equal((await searchSrs({ query: 'srs-only-canary', limit: 1 })).truncated, true);
  assert.equal((await searchRepository({ query: 'generator-source-only', path: 'docs/srs' })).matches.length, 1);
  const toolResult = await searchSrsTool.execute({ query: 'srs-only-canary', limit: 2 });
  assert.equal(toolResult.a2ui[0].createSurface.components[0].sources[0].url, '/srs/access.html');
});

test('SRS reads retain line/column continuation while enforcing canonical SRS HTML containment', async () => {
  const result = await readSrs({ path: 'docs/srs/access.html', startLine: 2, endLine: 2 });
  assert.equal(result.content, '2: SRS-only-canary & documented exception.');
  assert.equal(result.citationUrl, '/srs/access.html');
  assert.match((await readSrs({ path: 'docs/srs/nested/other.htm' })).content, /nested specification/);
  assert.match((await readRepositoryFile({ path: 'docs/srs/alias-directory/outside.html' })).content, /non-srs-canonical-canary/);
  for (const file of ['docs/flow.html', 'docs/non-srs-fixture/outside.html', 'docs/srs/generator.py', 'docs/srs/notes.md', 'docs/srs/alias-directory/outside.html', 'docs/srs/../flow.html']) {
    await assert.rejects(readSrs({ path: file }));
  }
  const first = await readSrs({ path: 'docs/srs/long.html' });
  assert.equal(first.truncated, true);
  assert.equal(first.nextLine, 1);
  const rest = await readSrs({ path: first.path, startLine: first.nextLine, startColumn: first.nextColumn });
  assert.match(rest.content, /srs-final-exception/);
  assert.equal(rest.nextLine, null);
  const toolResult = await readSrsTool.execute({ path: 'docs/srs/access.html', startLine: 2, startColumn: 1, endLine: 2 });
  assert.equal(toolResult.a2ui[0].createSurface.components[0].sources[0].startLine, 2);
});
