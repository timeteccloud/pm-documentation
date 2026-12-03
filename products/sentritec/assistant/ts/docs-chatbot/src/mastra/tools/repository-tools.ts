import { execFile } from 'node:child_process';
import { existsSync } from 'node:fs';
import { readFile, realpath, stat } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { promisify } from 'node:util';
import { createTool } from '@mastra/core/tools';
import { z } from 'zod';
import { withSourceSurface } from '../ui/source-surface.ts';

const execFileAsync = promisify(execFile);
const MAX_FILE_BYTES = 8 * 1024 * 1024;
const MAX_SEARCH_BYTES = 64 * 1024 * 1024;
const MAX_OUTPUT_CHARS = 24_000;
const TEXT_EXTENSIONS = new Set(['.md', '.mdx', '.txt', '.html', '.htm', '.ts', '.tsx', '.js', '.jsx', '.mjs', '.cjs', '.json', '.css', '.scss', '.py', '.yaml', '.yml', '.toml', '.sql', '.csv', '.xml', '.sh', '.ps1']);
const EXCLUDED_DIRECTORIES = new Set(['node_modules', 'dist', 'build', 'coverage', '__pycache__', 'vendor']);
const GITHUB_SOURCE = 'https://github.com/timeteccloud/prototype-sentritec/blob/HEAD/';

const findSchema = z.object({
  pattern: z.string().min(1).max(200).default('docs/**/*').describe('Repository-relative glob, e.g. docs/**/*.md or frontend/**/*Users*.tsx.'),
  limit: z.number().int().min(1).max(100).default(40),
});
const searchSchema = z.object({
  query: z.string().trim().min(1).max(200).describe('Literal text to find, case-insensitive. Use a short term or requirement ID, not a whole question.'),
  path: z.string().max(300).default('docs').describe('Repository-relative directory or file. Empty string searches the whole repository.'),
  limit: z.number().int().min(1).max(50).default(20),
});
const readSchema = z.object({
  path: z.string().min(1).max(300).describe('Exact repository-relative path returned by a search or file discovery.'),
  startLine: z.number().int().min(1).default(1),
  startColumn: z.number().int().min(1).default(1).describe('For a continued long line, use the returned nextColumn. Columns refer to displayed text.'),
  endLine: z.number().int().min(1).optional().describe('Inclusive ending line, at most 200 lines per read. Continue with another range when truncated.'),
});
const srsSearchSchema = searchSchema.omit({ path: true });
const srsReadSchema = readSchema.extend({
  path: readSchema.shape.path.refine((filename) => isSrsFile(relativePath(filename)), 'Use an HTML file within docs/srs/.'),
});

function isSrsFile(filename: string): boolean {
  return filename.startsWith('docs/srs/') && /\.html?$/i.test(filename);
}

function relativePath(value: string): string {
  const normalized = value.replace(/\\/g, '/').replace(/\/$/, '');
  if (normalized.includes('\0') || path.posix.isAbsolute(normalized) || /^[a-z]:/i.test(normalized) || normalized.split('/').includes('..')) {
    throw new Error('Use a repository-relative path without parent traversal.');
  }
  return normalized.replace(/^\.\//, '');
}

function eligible(filename: string): boolean {
  const parts = filename.toLowerCase().split('/');
  const basename = parts.at(-1)!;
  return !parts.some((part) => part.startsWith('.') || EXCLUDED_DIRECTORIES.has(part) || part.endsWith('_files'))
    && TEXT_EXTENSIONS.has(path.posix.extname(basename))
    && !/^(package-lock|yarn\.lock|pnpm-lock|secrets?)([._-]|$)/.test(basename)
    && !(/^(credentials|passwords?|tokens?)([._-]|$)/.test(basename) && /\.(json|txt|yaml|yml|toml|csv|xml)$/i.test(basename))
    && !basename.endsWith('.min.js') && !basename.endsWith('.min.css');
}

async function repositoryRoot(): Promise<string> {
  if (process.env.OTUS_REPO_DIR) {
    try { return await realpath(path.resolve(process.env.OTUS_REPO_DIR)); }
    catch { throw new Error('OTUS_REPO_DIR does not point to an accessible repository checkout.'); }
  }
  for (const start of [path.dirname(fileURLToPath(import.meta.url)), process.cwd()]) {
    let directory = start;
    while (true) {
      if (existsSync(path.join(directory, '.git'))) return realpath(directory);
      const parent = path.dirname(directory);
      if (parent === directory) break;
      directory = parent;
    }
  }
  throw new Error('Repository checkout unavailable. Set OTUS_REPO_DIR to the checkout root.');
}

async function repositoryFiles() {
  const root = await repositoryRoot();
  try {
    const { stdout } = await execFileAsync('git', ['ls-files', '--cached', '--others', '--exclude-standard', '-z'], {
      cwd: root, encoding: 'utf8', maxBuffer: 16 * 1024 * 1024, timeout: 10_000, windowsHide: true,
    });
    const files = [...new Set(stdout.split('\0').filter((file) => file && eligible(file)))];
    files.sort((a, b) => Number(!a.startsWith('docs/')) - Number(!b.startsWith('docs/')) || a.localeCompare(b));
    return { root, files };
  } catch {
    throw new Error('Repository files unavailable. Ensure Git is installed and OTUS_REPO_DIR points to a Git checkout.');
  }
}

async function safeFile(root: string, filename: string, srsOnly = false) {
  const target = await realpath(path.join(root, filename));
  const relative = path.relative(root, target).replace(/\\/g, '/');
  if (!relative || relative.startsWith('../') || path.isAbsolute(relative) || !eligible(relative)) {
    throw new Error('File is outside the allowed repository sources.');
  }
  if (srsOnly && (!isSrsFile(filename) || !isSrsFile(relative))) {
    throw new Error('File is outside the allowed SRS HTML documents.');
  }
  const info = await stat(target);
  if (!info.isFile() || info.size > MAX_FILE_BYTES) throw new Error('File is not text or exceeds the 8 MiB read limit.');
  return { target, bytes: info.size };
}

function sourceUrl(filename: string, startLine?: number, endLine?: number): string {
  const encoded = filename.split('/').map(encodeURIComponent).join('/');
  if (filename.startsWith('docs/') && /\.html?$/i.test(filename)) return '/' + encoded.slice(5);
  return GITHUB_SOURCE + encoded + (startLine ? `#L${startLine}${endLine && endLine !== startLine ? `-L${endLine}` : ''}` : '');
}

function documentLines(filename: string, text: string): string[] {
  if (text.includes('\0')) throw new Error('Binary files cannot be read.');
  if (/\.html?$/i.test(filename)) {
    // Keep original newlines so citations still point to the source file's lines.
    const blank = (value: string) => value.replace(/[^\r\n]/g, '');
    text = text.replace(/<!--[^]*?-->/g, blank)
      .replace(/<(script|style|svg|noscript|nav)\b[^>]*>[^]*?<\/\1\s*>/gi, blank)
      .replace(/<(?:div class="ai-greet"|button class="ai-fab")[^]*(?=<\/body>)/i, blank)
      .replace(/<[^>]*>/g, (tag) => ' ' + blank(tag))
      .replace(/&(amp|lt|gt|quot|apos|nbsp|mdash|ndash|rarr|lsquo|rsquo|ldquo|rdquo|hellip);/g,
        (_, name: string) => ({ amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: ' ', mdash: '—', ndash: '–', rarr: '→', lsquo: '‘', rsquo: '’', ldquo: '“', rdquo: '”', hellip: '…' })[name]!);
    return text.split(/\r?\n/).map((line) => line.replace(/[\t ]+/g, ' ').trim());
  }
  return text.split(/\r?\n/);
}

function lineExcerpt(line: string, matchIndex = 0): string {
  if (line.length <= 600) return line;
  const start = Math.max(0, matchIndex - 200);
  return (start ? '… ' : '') + line.slice(start, start + 600) + (start + 600 < line.length ? ' … [line truncated]' : '');
}

export async function findRepositoryFiles(input: z.input<typeof findSchema>) {
  const { pattern, limit } = findSchema.parse(input);
  const { root, files } = await repositoryFiles();
  const matches: Array<{ path: string; citationUrl: string }> = [];
  let truncated = false;
  for (const filename of files) {
    if (!path.posix.matchesGlob(filename, pattern)) continue;
    try { await safeFile(root, filename); } catch { continue; }
    if (matches.length === limit) { truncated = true; break; }
    matches.push({ path: filename, citationUrl: sourceUrl(filename) });
  }
  return { files: matches, truncated, note: 'Read-only checkout sources; hidden, ignored, secret and dependency files and known binary formats are excluded. GitHub links for untracked files become available after publishing them.' };
}

export async function searchRepository(input: z.input<typeof searchSchema>) {
  return searchFiles(input, false);
}

async function searchFiles(input: z.input<typeof searchSchema>, srsOnly: boolean) {
  const { query, path: scope, limit } = searchSchema.parse(input);
  const prefix = relativePath(scope);
  const { root, files } = await repositoryFiles();
  const matches: Array<{ path: string; line: number; text: string; context: string; citationUrl: string }> = [];
  const needle = query.toLowerCase();
  let scannedBytes = 0, scannedFiles = 0, skippedFiles = 0, outputChars = 0, truncated = false;
  search: for (const filename of files) {
    if (prefix && filename !== prefix && !filename.startsWith(prefix + '/')) continue;
    if (srsOnly && !isSrsFile(filename)) continue;
    try {
      const { target, bytes } = await safeFile(root, filename, srsOnly);
      if (scannedBytes + bytes > MAX_SEARCH_BYTES || scannedFiles >= 1_000) { truncated = true; break; }
      scannedBytes += bytes;
      scannedFiles += 1;
      const lines = documentLines(filename, await readFile(target, 'utf8'));
      for (let i = 0; i < lines.length; i += 1) {
        const matchIndex = lines[i].toLowerCase().indexOf(needle);
        if (matchIndex === -1) continue;
        const context = lines.slice(Math.max(0, i - 2), i + 3).map((line, j) => `${Math.max(0, i - 2) + j + 1}: ${lineExcerpt(line, Math.max(0, i - 2) + j === i ? matchIndex : 0)}`).join('\n');
        const text = lineExcerpt(lines[i], matchIndex);
        if (matches.length === limit || outputChars + context.length + text.length > MAX_OUTPUT_CHARS) { truncated = true; break search; }
        outputChars += context.length + text.length;
        matches.push({ path: filename, line: i + 1, text, context, citationUrl: sourceUrl(filename, i + 1) });
      }
    } catch { skippedFiles += 1; }
  }
  return { query, path: prefix, matches, scannedFiles, skippedFiles, truncated, note: 'Literal case-insensitive search of current checkout; HTML scripts, styles and injected chat widget are omitted. Narrow the path or query if truncated. Untracked sources may not yet exist at their GitHub URLs.' };
}

export async function readRepositoryFile(input: z.input<typeof readSchema>) {
  return readFileRange(input, false);
}

async function readFileRange(input: z.input<typeof readSchema>, srsOnly: boolean) {
  const { path: requested, startLine, startColumn, endLine } = readSchema.parse(input);
  const filename = relativePath(requested);
  if (endLine !== undefined && endLine < startLine) throw new Error('endLine must be at least startLine.');
  const { root, files } = await repositoryFiles();
  if (!files.includes(filename)) throw new Error('File not found among the allowed repository sources. Discover its exact path first.');
  let lines: string[];
  try {
    const { target } = await safeFile(root, filename, srsOnly);
    lines = documentLines(filename, await readFile(target, 'utf8'));
  } catch { throw new Error('File cannot be read: it may be unavailable, outside allowed sources, binary, or larger than 8 MiB.'); }
  if (startLine > lines.length) throw new Error(`startLine exceeds the file's ${lines.length} lines.`);
  if (startColumn > lines[startLine - 1].length + 1) throw new Error('startColumn exceeds the displayed line length.');
  const requestedEnd = Math.min(endLine ?? startLine + 159, lines.length);
  const cappedEnd = Math.min(requestedEnd, startLine + 199);
  const selected: string[] = [];
  let outputChars = 0, partialLine = false, endColumn = 0;
  for (let i = startLine - 1; i < cappedEnd; i += 1) {
    const prefix = `${i + 1}: `;
    const available = MAX_OUTPUT_CHARS - outputChars - prefix.length - 1;
    if (available <= 0) break;
    const offset = i === startLine - 1 ? startColumn - 1 : 0;
    const excerpt = lines[i].slice(offset, offset + available);
    partialLine = offset + excerpt.length < lines[i].length;
    endColumn = offset + excerpt.length;
    selected.push(prefix + excerpt);
    outputChars += prefix.length + excerpt.length + 1;
    if (partialLine) break;
  }
  const actualEnd = startLine + selected.length - 1;
  return {
    path: filename, startLine, startColumn, endLine: actualEnd, endColumn, totalLines: lines.length,
    content: selected.join('\n'), citationUrl: sourceUrl(filename, startLine, actualEnd),
    truncated: actualEnd < requestedEnd || partialLine,
    nextLine: partialLine ? actualEnd : actualEnd < lines.length ? actualEnd + 1 : null,
    nextColumn: partialLine ? endColumn + 1 : null,
    note: 'Original source line numbers; HTML is shown as text with scripts/styles/widget omitted. Continue with nextLine and nextColumn (or 1) when present. Untracked files may not yet exist on GitHub.',
  };
}

export async function searchSrs(input: z.input<typeof srsSearchSchema>) {
  const { query, limit } = srsSearchSchema.parse(input);
  return searchFiles({ query, limit, path: 'docs/srs' }, true);
}

export async function readSrs(input: z.input<typeof srsReadSchema>) {
  return readFileRange(srsReadSchema.parse(input), true);
}

export const findRepositoryFilesTool = createTool({
  id: 'find_repository_files', title: 'Find repository files',
  description: 'Find current repository source and documentation paths by glob, like Glob. Start here to locate a feature, requirements document or code file; then search its contents or read it. Includes untracked non-ignored sources.',
  inputSchema: findSchema,
  execute: async (input) => {
    const result = await findRepositoryFiles(input);
    return withSourceSurface(result, result.files.map((file) => ({ title: file.path, path: file.path, url: file.citationUrl })));
  },
});
export const searchRepositoryTool = createTool({
  id: 'search_repository', title: 'Search repository',
  description: 'Search current repository files for literal text, like Grep. Defaults to docs; use path="" for the whole repo or a narrower path to inspect code. Returns matching lines with context and citations. Use short terms and retry alternate spellings or synonyms; read surrounding lines before answering.',
  inputSchema: searchSchema,
  execute: async (input) => {
    const result = await searchRepository(input);
    return withSourceSurface(result, result.matches.map((match) => ({ title: match.path, path: match.path, url: match.citationUrl, startLine: match.line, excerpt: match.text })));
  },
});
export const readRepositoryFileTool = createTool({
  id: 'read_repository_file', title: 'Read repository file',
  description: 'Read a bounded line range from an exact path found by repository tools, like Read. Check original context, neighboring requirements and exceptions before giving a detailed cited answer. HTML is converted to text preserving source line numbers. Continue with nextLine and startColumn=nextColumn (or 1) for long files or lines.',
  inputSchema: readSchema,
  execute: async (input) => {
    const result = await readRepositoryFile(input);
    return withSourceSurface(result, [{ title: result.path, path: result.path, url: result.citationUrl, startLine: result.startLine, endLine: result.endLine, excerpt: result.content }]);
  },
});

export const searchSrsTool = createTool({
  id: 'search_srs', title: 'Search SRS documents',
  description: 'Search the current rendered Software Requirements Specifications in docs/srs/ for literal terms or requirement IDs. Searches only HTML documents, never generators, code or other documentation. Returns readable evidence with original line numbers and exact source citations. Use read_srs for surrounding requirements, conditions and exceptions.',
  inputSchema: srsSearchSchema,
  execute: async (input) => {
    const result = await searchSrs(input);
    return withSourceSurface(result, result.matches.map((match) => ({ title: match.path, path: match.path, url: match.citationUrl, startLine: match.line, excerpt: match.text })));
  },
});

export const readSrsTool = createTool({
  id: 'read_srs', title: 'Read SRS document',
  description: 'Read current rendered SRS HTML evidence from an exact docs/srs/ path. Includes original line numbers, citations and bounded continuation; scripts, styles and chat widget are omitted. Continue using nextLine and startColumn=nextColumn (or 1) to read the full requirement. Rejects all non-SRS documents and aliases to other repository areas.',
  inputSchema: srsReadSchema,
  execute: async (input) => {
    const result = await readSrs(input);
    return withSourceSurface(result, [{ title: result.path, path: result.path, url: result.citationUrl, startLine: result.startLine, endLine: result.endLine, excerpt: result.content }]);
  },
});
