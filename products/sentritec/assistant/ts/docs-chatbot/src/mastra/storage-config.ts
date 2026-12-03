import { existsSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

function findProjectRoot(): string {
  for (const start of [process.cwd(), path.dirname(fileURLToPath(import.meta.url))]) {
    let directory = path.resolve(start);
    while (true) {
      if (existsSync(path.join(directory, 'package.json')) && existsSync(path.join(directory, 'src', 'mastra', 'index.ts'))) return directory;
      const parent = path.dirname(directory);
      if (parent === directory) break;
      directory = parent;
    }
  }
  throw new Error('Cannot locate the OTUS project directory for persistent storage.');
}

export function memoryDatabaseUrl(configuredUrl = process.env.TURSO_DATABASE_URL, projectRoot = findProjectRoot()): string {
  if (configuredUrl && !configuredUrl.startsWith('file:')) return configuredUrl;
  if (configuredUrl === 'file::memory:') return configuredUrl;
  if (configuredUrl) {
    const filename = configuredUrl.startsWith('file://') ? fileURLToPath(configuredUrl) : configuredUrl.slice(5);
    return pathToFileURL(path.resolve(projectRoot, filename)).href;
  }
  // Adopt the existing dev database in place so upgrades preserve active chats.
  const legacyDatabase = path.join(projectRoot, 'src', 'mastra', 'public', 'mastra.db');
  return pathToFileURL(existsSync(legacyDatabase) ? legacyDatabase : path.join(projectRoot, 'mastra.db')).href;
}
