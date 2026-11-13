import { createTool } from '@mastra/core/tools';
import { z } from 'zod';
import { createAnswerSurface } from '../ui/source-surface.ts';

export const answerUiSchema = z.object({
  title: z.string().trim().min(1).max(200),
  sections: z.array(z.object({
    heading: z.string().trim().min(1).max(200).optional(),
    body: z.string().trim().min(1).max(4_000).describe('Detailed explanation, steps or comparison in Markdown. Include documented exceptions and citations; no HTML or executable code.'),
  }).strict()).min(1).max(8),
  sources: z.array(z.object({
    title: z.string().min(1).max(300),
    path: z.string().min(1).max(500),
    url: z.string().min(1).max(2_000).refine((url) => !/[\\\x00-\x20]/.test(url)
      && (/^https?:\/\//i.test(url) || /^(?!\/\/)(?:\/|[A-Za-z0-9_-]+\/)/.test(url)), 'Use a safe retrieved source URL.'),
    startLine: z.number().int().min(1).optional(),
    endLine: z.number().int().min(1).optional(),
    excerpt: z.string().max(800).optional(),
  }).strict()).max(8).optional().describe('Only exact source paths, URLs and evidence returned by search/read tools.'),
}).strict().refine((input) => input.title.length + input.sections.reduce((sum, section) => sum + (section.heading?.length || 0) + section.body.length, 0) <= 24_000,
  'Keep the answer layout within 24,000 text characters.');

export const renderAnswerUiTool = createTool({
  id: 'render_answer_ui', title: 'Render answer layout',
  description: 'Present the complete response as native A2UI cards. The interface hides tool activity and plain chat text, so use this for every answer, greeting, acknowledgement or clarifying question. Supply a clear title and sections containing the full explanation, ordered steps, exceptions and citations; optionally attach exact retrieved sources. Research factual questions first. Do not duplicate the answer as plain text afterward, output A2UI JSON in chat, or claim the tool changes the product.',
  inputSchema: answerUiSchema,
  execute: async (input) => createAnswerSurface(answerUiSchema.parse(input)),
});
