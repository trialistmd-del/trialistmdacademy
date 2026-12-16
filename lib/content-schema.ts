// Schemas for every content file. Shared by the site, the admin editor and scripts/check-content.mjs logic.
import { z } from 'zod';

export const QuestionSchema = z.discriminatedUnion('type', [
  z.object({
    id: z.string().min(1),
    type: z.literal('mcq'),
    prompt: z.string().min(1),
    options: z.array(z.coerce.string().min(1)).min(2).max(6),  // coerce: YAML reads 1.3 as a number
    answer: z.number().int().min(0),
    explanation: z.string().min(1),
    section: z.string().optional(),          // id of the module section that teaches this; wrong answers link there
  }),
  z.object({
    id: z.string().min(1),
    type: z.literal('tf'),
    prompt: z.string().min(1),
    answer: z.boolean(),
    explanation: z.string().min(1),
    section: z.string().optional(),
  }),
]);

export const ModuleFrontMatterSchema = z.object({
  id: z.string().regex(/^[a-z0-9-]+$/, 'id: lowercase letters, numbers and hyphens only'),
  title: z.string().min(1),
  category: z.string().min(1),
  minutes: z.number().int().positive(),
  summary: z.string().min(1),
  objectives: z.array(z.string().min(1)).min(1),
  passMark: z.number().int().min(1).max(100).default(70),
  illustration: z.string().optional(),      // figure id shown at the top of the module
  reviewedBy: z.string().optional(),
  updated: z.preprocess(v => (v instanceof Date ? v.toISOString().slice(0, 10) : v), z.string().optional()),
  references: z.array(z.string()).default([]),
  quiz: z.array(QuestionSchema).min(5, 'A quiz needs at least 5 questions').max(10, 'A quiz has at most 10 questions'),
});

export const ToolSchema = z.object({
  id: z.string().regex(/^[a-z0-9-]+$/),
  title: z.string(),
  category: z.string(),
  group: z.string().default('sample-size'),  // a toolGroups id in the manifest; sets the Tools menu section
  summary: z.string(),
  engine: z.string(),                        // must be registered in lib/tools.ts
  inputs: z.array(z.object({
    id: z.string(), label: z.string(), type: z.enum(['number', 'select']),
    min: z.number().optional(), max: z.number().optional(), step: z.number().optional(),
    default: z.union([z.number(), z.string()]),
    unit: z.string().optional(), help: z.string().optional(),
    options: z.array(z.object({ value: z.string(), label: z.string() })).optional(),
  })).min(1),
  outputs: z.array(z.object({ id: z.string(), label: z.string(), decimals: z.number().int().default(0), unit: z.string().optional() })).min(1),
  notes: z.array(z.string()).default([]),
  references: z.array(z.string()).default([]),
});

const Accent = z.enum(['lav', 'sage', 'gold', 'teal', 'grey', 'mint', 'rose', 'peach']);

export const CourseSchema = z.object({
  id: z.string().regex(/^[a-z0-9-]+$/),
  title: z.string(),
  short: z.string(),                         // short label for cards and menus
  certificateTitle: z.string(),
  description: z.string(),
  accent: Accent.default('mint'),
});

export const ManifestSchema = z.object({
  courses: z.array(CourseSchema).min(1),
  categories: z.array(z.object({ id: z.string(), label: z.string(), accent: Accent })),
  modules: z.array(z.object({
    id: z.string(),
    file: z.string(),
    course: z.string(),                        // course id; passing every required module in a course earns its certificate
    kind: z.enum(['lesson', 'library']).default('lesson'),
    status: z.enum(['published', 'draft']).default('published'),
    required: z.boolean().default(true),
  })),
  tools: z.array(z.object({ id: z.string(), file: z.string(), status: z.enum(['published', 'preview', 'draft']).default('published') })).default([]),
  comingSoon: z.array(z.object({ title: z.string(), category: z.string(), kind: z.enum(['module', 'tool']), blurb: z.string() })).default([]),
  toolGroups: z.array(z.object({ id: z.string().regex(/^[a-z0-9-]+$/), label: z.string(), blurb: z.string() })).default([]),
  toolLinks: z.array(z.object({ title: z.string(), href: z.string().regex(/^\/library\/[a-z-]+\/[a-z0-9-]+\.html#[A-Za-z0-9-]+$/), group: z.string() })).default([]),
});

/** A library volume shown as a module: the page itself is static HTML in public/library; this file holds its metadata and quiz. */
export const LibraryModuleSchema = z.object({
  id: z.string().regex(/^[a-z0-9-]+$/),
  title: z.string().min(1),
  category: z.string().min(1),
  series: z.string(),                        // e.g. "Oncology Design Library · Vol. 2"
  minutes: z.number().int().positive(),
  summary: z.string().min(1),
  page: z.string().regex(/^\/library\/[a-z-]+\/[a-z0-9-]+\.html$/),
  cover: z.string().optional(),              // /library/covers/<id>.svg
  sections: z.array(z.object({ id: z.string(), title: z.string() })).min(1),
  passMark: z.number().int().min(1).max(100).default(70),
  references: z.array(z.string()).default([]),
  quiz: z.array(QuestionSchema).min(5, 'A quiz needs at least 5 questions').max(10, 'A quiz has at most 10 questions'),
});

export type Question = z.infer<typeof QuestionSchema>;
export type ModuleFrontMatter = z.infer<typeof ModuleFrontMatterSchema>;
export type ToolDef = z.infer<typeof ToolSchema>;
export type Manifest = z.infer<typeof ManifestSchema>;
export type Course = z.infer<typeof CourseSchema>;
export type LibraryModuleDef = z.infer<typeof LibraryModuleSchema>;
