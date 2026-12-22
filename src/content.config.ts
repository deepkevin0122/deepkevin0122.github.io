import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const blog = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/blog' }),
  schema: z.object({
    title: z.string(),
    date: z.string(),
    datetime: z.string().optional(),
    summary: z.string().default(''),
    era: z.enum(['research', 'algorithms', 'oi-archive']).default('research'),
    tags: z.array(z.string()).default([]),
    originalUrl: z.string().optional(),
    draft: z.boolean().default(false),
  }),
});

export const collections = { blog };
