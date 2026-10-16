import { createHash } from 'node:crypto';
import { existsSync } from 'node:fs';
import { readdir, readFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { LibSQLVector } from '@mastra/libsql';
import { MDocument } from '@mastra/rag';

export const DOCS_INDEX_NAME = 'otus_docs';
export const EMBEDDING_MODEL = 'text-embedding-3-small';
export const EMBEDDING_DIMENSIONS = 1536;

function findProjectRoot(): string {
  const starts = [process.cwd(), path.dirname(fileURLToPath(import.meta.url))];
  for (const start of starts) {
    let directory = path.resolve(start);
    for (let depth = 0; depth < 10; depth += 1) {
      if (
        existsSync(path.join(directory, 'package.json')) &&
        existsSync(path.join(directory, 'src', 'mastra', 'index.ts'))
      ) {
        return directory;
      }
      const parent = path.dirname(directory);
      if (parent === directory) break;
      directory = parent;
    }
  }
  return process.cwd();
}

const projectRoot = findProjectRoot();
const configuredDocsDir = process.env.OTUS_DOCS_DIR || '../../../../docs';
const docsRoot = path.resolve(
  path.isAbsolute(configuredDocsDir) ? configuredDocsDir : path.join(projectRoot, configuredDocsDir),
);
const configuredDatabaseUrl = process.env.OTUS_VECTOR_DATABASE_URL || process.env.TURSO_DATABASE_URL || 'file:mastra.db';
const databaseUrl = configuredDatabaseUrl.startsWith('file:')
  ? `file:${path.resolve(projectRoot, configuredDatabaseUrl.slice('file:'.length))}`
  : configuredDatabaseUrl;

export const docsVector = new LibSQLVector({
  id: 'otus-docs-vector',
  url: databaseUrl,
  authToken: process.env.TURSO_AUTH_TOKEN || undefined,
});

type DocChunk = {
  id: string;
  text: string;
  metadata: {
    title: string;
    section: string;
    source: string;
    url: string;
  };
};

function decodeEntities(value: string): string {
  const named: Record<string, string> = {
    amp: '&',
    apos: "'",
    gt: '>',
    lt: '<',
    nbsp: ' ',
    quot: '"',
    mdash: '—',
    ndash: '–',
    sect: '§',
    rarr: '→',
    middot: '·',
    copy: '©',
    reg: '®',
    trade: '™',
    times: '×',
    lsquo: '‘',
    rsquo: '’',
    ldquo: '“',
    rdquo: '”',
    hellip: '…',
    bull: '•',
  };

  return value.replace(/&(#x[\da-f]+|#\d+|[a-z]+);/gi, (entity, code: string) => {
    if (code[0] === '#') {
      const number = code[1]?.toLowerCase() === 'x'
        ? Number.parseInt(code.slice(2), 16)
        : Number.parseInt(code.slice(1), 10);
      return Number.isFinite(number) ? String.fromCodePoint(number) : entity;
    }
    return named[code.toLowerCase()] ?? entity;
  });
}

function removeNonContent(value: string): string {
  return value
    .replace(/<!--([\s\S]*?)-->/g, ' ')
    .replace(/<(script|style|svg|noscript|iframe|template)\b[^>]*>[\s\S]*?<\/\1\s*>/gi, ' ')
    .replace(/<(nav|header|footer|aside)\b[^>]*>[\s\S]*?<\/\1\s*>/gi, ' ');
}

function htmlToText(value: string): string {
  return decodeEntities(
    removeNonContent(value)
      .replace(/<br\s*\/?\s*>/gi, '\n')
      .replace(/<\/(p|div|li|tr|table|section|article|main|h[1-6])\s*>/gi, '\n')
      .replace(/<[^>]*>/g, ' '),
  )
    .replace(/[\t\f\v ]+/g, ' ')
    .replace(/ *\n */g, '\n')
    .replace(/\n{3,}/g, '\n\n')
    .trim();
}

function makeSections(html: string, filename: string): Array<{ section: string; anchor: string; text: string }> {
  const title = path.basename(filename, path.extname(filename)).replace(/[-_]+/g, ' ');
  const headings = /<h([1-6])\b([^>]*)>([\s\S]*?)<\/h\1\s*>/gi;
  const contentHtml = removeNonContent(html);
  const sections: Array<{ section: string; anchor: string; text: string }> = [];
  const hierarchy: string[] = [];
  let activeAnchor = '';
  let activeSection = title;
  let cursor = 0;
  let match: RegExpExecArray | null;

  while ((match = headings.exec(contentHtml))) {
    const body = htmlToText(contentHtml.slice(cursor, match.index));
    if (body) sections.push({ section: activeSection, anchor: activeAnchor, text: body });

    const level = Number(match[1]);
    const heading = htmlToText(match[3]);
    const id = match[2].match(/\bid\s*=\s*["']([^"']+)["']/i)?.[1] || '';
    hierarchy.length = level - 1;
    hierarchy[level - 1] = heading;
    activeSection = hierarchy.filter(Boolean).join(' › ') || title;
    activeAnchor = id;
    cursor = headings.lastIndex;
  }

  const tail = htmlToText(contentHtml.slice(cursor));
  if (tail) sections.push({ section: activeSection, anchor: activeAnchor, text: tail });
  return sections.length ? sections : [{ section: title, anchor: '', text: htmlToText(html) }];
}

async function listDocs(directory: string): Promise<string[]> {
  const files: string[] = [];
  const entries = await readdir(directory, { withFileTypes: true });
  for (const entry of entries) {
    if (entry.name.startsWith('.') || entry.name === '_template' || entry.name === 'ui' || entry.name === 'Claude outputs') continue;
    const absolute = path.join(directory, entry.name);
    if (entry.isDirectory()) {
      files.push(...await listDocs(absolute));
    } else if (/\.(html?|md|txt)$/i.test(entry.name)) {
      files.push(absolute);
    }
  }
  return files;
}

async function createChunks(): Promise<DocChunk[]> {
  const roots = ['srs', 'pages', 'others', 'flows'];
  const files: string[] = [];
  for (const root of roots) {
    const directory = path.join(docsRoot, root);
    try {
      files.push(...await listDocs(directory));
    } catch (error) {
      if ((error as NodeJS.ErrnoException).code !== 'ENOENT') throw error;
    }
  }

  const chunks: DocChunk[] = [];
  for (const file of files) {
    const source = path.relative(docsRoot, file).split(path.sep).join('/');
    const title = path.basename(file, path.extname(file)).replace(/[-_]+/g, ' ');
    const content = await readFile(file, 'utf8');
    const sections = /\.html?$/i.test(file)
      ? makeSections(content, file)
      : [{ section: title, anchor: '', text: content }];

    for (const section of sections) {
      const document = MDocument.fromText(section.text);
      const sectionChunks = await document.chunk({
        strategy: 'recursive',
        maxSize: 512,
        overlap: 50,
        separators: ['\n\n', '\n', ' '],
      });

      for (const [part, chunk] of sectionChunks.entries()) {
        const text = chunk.text;
        const body = `Document: ${title}\nSection: ${section.section}\n\n${text}`;
        const identity = `${source}\0${section.anchor}\0${section.section}\0${part}`;
        chunks.push({
          id: createHash('sha256').update(identity).digest('hex').slice(0, 40),
          text: body,
          metadata: {
            title,
            section: section.section,
            source,
            url: `${source.split('/').map(encodeURIComponent).join('/')}${section.anchor ? `#${encodeURIComponent(section.anchor)}` : ''}`,
          },
        });
      }
    }
  }
  return chunks;
}

export async function embedTexts(values: string[]): Promise<number[][]> {
  const apiKey = process.env.OPENAI_API_KEY;
  if (!apiKey) throw new Error('OPENAI_API_KEY is required to embed Otus documentation.');

  const embeddings: number[][] = [];
  for (let offset = 0; offset < values.length; offset += 64) {
    const response = await fetch('https://api.openai.com/v1/embeddings', {
      method: 'POST',
      headers: {
        authorization: `Bearer ${apiKey}`,
        'content-type': 'application/json',
      },
      body: JSON.stringify({ model: EMBEDDING_MODEL, input: values.slice(offset, offset + 64) }),
    });
    if (!response.ok) {
      throw new Error(`Embedding request failed (${response.status}): ${await response.text()}`);
    }
    const result = await response.json() as { data: Array<{ index: number; embedding: number[] }> };
    embeddings.push(...result.data.sort((left, right) => left.index - right.index).map((item) => item.embedding));
  }
  return embeddings;
}

export async function ingestDocs(): Promise<void> {
  const chunks = await createChunks();
  if (!chunks.length) throw new Error(`No documentation files found under ${docsRoot}.`);

  console.log(`Embedding ${chunks.length} Otus documentation chunks from ${docsRoot}`);
  const embeddings = await embedTexts(chunks.map((chunk) => chunk.text));
  const indexes = await docsVector.listIndexes();
  if (indexes.includes(DOCS_INDEX_NAME)) await docsVector.deleteIndex({ indexName: DOCS_INDEX_NAME });
  await docsVector.createIndex({ indexName: DOCS_INDEX_NAME, dimension: EMBEDDING_DIMENSIONS });
  await docsVector.upsert({
    indexName: DOCS_INDEX_NAME,
    ids: chunks.map((chunk) => chunk.id),
    vectors: embeddings,
    metadata: chunks.map((chunk) => ({ ...chunk.metadata, text: chunk.text })),
  });
  console.log(`Indexed ${chunks.length} chunks across ${new Set(chunks.map((chunk) => chunk.metadata.source)).size} documents.`);
}

if (process.argv[1] && pathToFileURL(path.resolve(process.argv[1])).href === import.meta.url) {
  const operation = process.argv.includes('--dry-run')
    ? createChunks().then((chunks) => {
      console.log(`${chunks.length} chunks across ${new Set(chunks.map((chunk) => chunk.metadata.source)).size} documents under ${docsRoot}.`);
    })
    : ingestDocs();
  operation.catch((error: unknown) => {
    console.error(error);
    process.exitCode = 1;
  });
}
