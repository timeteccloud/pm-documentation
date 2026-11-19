import { Mastra } from '@mastra/core/mastra';
import { LibSQLStore } from '@mastra/libsql';
import { DuckDBStore } from '@mastra/duckdb';
import { MastraCompositeStore } from '@mastra/core/storage';
import {
  MastraStorageExporter,
  MastraPlatformExporter,
  Observability,
  SensitiveDataFilter,
} from '@mastra/observability';
import { agent } from './agents/agent';
import { otusAgent } from './agents/otus';
import { startScheduleTool, stopScheduleTool } from './tools/schedule-tools';
import { docsSearchTool } from './tools/docs-search';
import { findRepositoryFilesTool, searchRepositoryTool, readRepositoryFileTool, searchSrsTool, readSrsTool } from './tools/repository-tools';
import { docsVector } from './knowledge/indexer';
import { renderAnswerUiTool } from './tools/answer-ui';
import { memoryDatabaseUrl } from './storage-config';

export const mastra = new Mastra({
  bundler: {
    externals: ['@duckdb/node-bindings'],
  },
  agents: { agent, otus: otusAgent },
  tools: { startScheduleTool, stopScheduleTool, docsSearchTool, findRepositoryFilesTool, searchRepositoryTool, readRepositoryFileTool, searchSrsTool, readSrsTool, renderAnswerUiTool },
  vectors: { otusDocs: docsVector },
  server: {
    cors: {
      origin: process.env.OTUS_CORS_ORIGIN?.split(',').map((origin) => origin.trim()) || [
        'http://localhost:8000',
        'http://127.0.0.1:8000',
      ],
    },
  },
  storage: new MastraCompositeStore({
    id: 'composite-storage',
    default: new LibSQLStore({
      id: 'mastra-storage',
      url: memoryDatabaseUrl(),
      authToken: process.env.TURSO_AUTH_TOKEN || undefined,
    }),
    domains: {
      observability: await new DuckDBStore().getStore('observability'),
    },
  }),
  observability: new Observability({
    configs: {
      default: {
        serviceName: 'mastra',
        exporters: [new MastraStorageExporter(), new MastraPlatformExporter()],
        spanOutputProcessors: [new SensitiveDataFilter()],
      },
    },
  }),
});
