import { randomUUID } from 'node:crypto';

export type SourceCard = {
  title: string;
  path: string;
  url: string;
  startLine?: number;
  endLine?: number;
  excerpt?: string;
};

function sourceCards(sources: SourceCard[]) {
  return sources.slice(0, 8).map((source) => ({
    ...source,
    title: source.title.slice(0, 300),
    path: source.path.slice(0, 500),
    excerpt: source.excerpt?.slice(0, 800),
  }));
}

// Surfaces contain only this application's trusted declarative components.
export function withSourceSurface<T>(result: T, sources: SourceCard[]) {
  const cards = sourceCards(sources);
  return {
    ...result,
    a2ui: cards.length ? [{
      version: '1.0' as const,
      createSurface: {
        surfaceId: randomUUID(),
        catalogId: 'sentritec:otus-sources-v1',
        components: [{ id: 'root', component: 'SourceList', sources: cards }],
      },
    }] : [],
  };
}

export function createAnswerSurface(input: {
  title: string;
  sections: Array<{ heading?: string; body: string }>;
  sources?: SourceCard[];
}) {
  const children = ['answer-title'];
  const components: Array<Record<string, unknown>> = [
    { id: 'root', component: 'Column', children },
    { id: 'answer-title', component: 'Text', text: input.title, variant: 'h2' },
  ];
  input.sections.forEach((section, index) => {
    const id = `section-${index}`;
    const content = section.heading ? [`${id}-heading`, `${id}-body`] : [`${id}-body`];
    children.push(id);
    components.push({ id, component: 'Card', child: `${id}-content` },
      { id: `${id}-content`, component: 'Column', children: content });
    if (section.heading) components.push({ id: `${id}-heading`, component: 'Text', text: section.heading, variant: 'h3' });
    components.push({ id: `${id}-body`, component: 'Text', text: section.body, variant: 'body' });
  });
  const cards = sourceCards(input.sources || []);
  if (cards.length) {
    children.push('answer-sources');
    components.push({ id: 'answer-sources', component: 'SourceList', sources: cards });
  }
  return { a2ui: [{ version: '1.0', createSurface: {
    surfaceId: randomUUID(), catalogId: 'sentritec:otus-sources-v1', components,
  } }] };
}
