import { createTool } from '@mastra/core/tools';
import { z } from 'zod';
import { DOCS_INDEX_NAME, docsVector, embedTexts } from '../knowledge/indexer.ts';
import { withSourceSurface } from '../ui/source-surface.ts';

export const docsSearchTool = createTool({
  id: 'search_product_docs',
  description:
    'Search indexed Sentritec documentation for a user question, paraphrase, acronym, product term, or described problem. Expand acronyms such as SRS to their full meaning and include the specific topic in the query. Use for factual questions about product behavior, requirements, workflows, email examples, and UI. Cite returned sources. If results do not answer the question, retry with a focused alternate query before saying coverage was not found.',
  inputSchema: z.object({
    query: z.string().min(2).describe('The documentation question or key terms to search for.'),
  }),
  execute: async ({ query }) => {
    const indexes = await docsVector.listIndexes();
    if (!indexes.includes(DOCS_INDEX_NAME)) {
      throw new Error('Otus documentation is not indexed yet. Set OPENAI_API_KEY and run npm run ingest:docs.');
    }

    const [queryVector] = await embedTexts([query]);
    const matches = await docsVector.query({
      indexName: DOCS_INDEX_NAME,
      queryVector,
      topK: 6,
      minScore: 0.15,
    });

    const sources = matches.map((match) => ({
        text: match.metadata?.text ?? '',
        title: match.metadata?.title ?? 'Sentritec documentation',
        section: match.metadata?.section ?? '',
        source: match.metadata?.source ?? '',
        url: match.metadata?.url ?? '',
        score: match.score,
      }));
    return withSourceSurface({ sources }, sources.map((source) => ({
      title: String(source.section || source.title),
      path: String(source.source),
      url: String(source.url),
      excerpt: String(source.text),
    })));
  },
});
