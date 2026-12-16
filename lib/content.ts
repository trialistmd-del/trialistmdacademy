import 'server-only';
import fs from 'node:fs';
import path from 'node:path';
import { cache } from 'react';
import matter from 'gray-matter';
import { Marked } from 'marked';
import {
  ManifestSchema, ModuleFrontMatterSchema, ToolSchema, LibraryModuleSchema,
  type Manifest, type ModuleFrontMatter, type ToolDef, type Question, type Course,
} from './content-schema';
import { db } from './store';

const ROOT = path.join(process.cwd(), 'content');
const read = (rel: string) => fs.readFileSync(path.join(ROOT, rel), 'utf8');

export interface Section { id: string; title: string; html: string }
export interface Module extends ModuleFrontMatter {
  sections: Section[];
  source: 'file' | 'admin';
  file: string;
  required: boolean;
  kind: 'lesson' | 'library';
  course: string;
  page?: string;      // library modules: the static page that holds the reading
  cover?: string;     // library modules: cover image path
  series?: string;    // library modules: "Oncology Design Library · Vol. 2"
}
export interface GlossaryEntry { term: string; definition: string }

// ---------- manifest, glossary, figures ----------

export const getManifest = cache((): Manifest => ManifestSchema.parse(JSON.parse(read('manifest.json'))));

export const getGlossary = cache((): Record<string, GlossaryEntry> => {
  const raw = JSON.parse(read('glossary.json')) as Record<string, string>;
  const out: Record<string, GlossaryEntry> = {};
  for (const [term, definition] of Object.entries(raw)) out[term.toLowerCase()] = { term, definition };
  return out;
});

export function figureExists(id: string) { return /^[a-z0-9-]+$/.test(id) && fs.existsSync(path.join(ROOT, 'figures', `${id}.svg`)); }
export function readFigure(id: string) { return figureExists(id) ? read(`figures/${id}.svg`) : null; }

let figureInstance = 0;
/** Inlines a figure with unique element ids, so the same figure can appear more than once on a page. */
export function figureHtml(id: string, caption?: string) {
  const svg = readFigure(id);
  if (!svg) return null;
  const n = ++figureInstance;
  const unique = svg
    .replace(/\sid="([^"]+)"/g, (_m, v: string) => ` id="f${n}-${v}"`)
    .replace(/aria-labelledby="([^"]+)"/g, (_m, v: string) => `aria-labelledby="${v.split(/\s+/).map(x => `f${n}-${x}`).join(' ')}"`);
  return `<figure class="fig" data-figure="${id}">${unique}${caption ? `<figcaption>${esc(caption)}</figcaption>` : ''}</figure>`;
}

// ---------- module parsing (used for files and for admin-edited text) ----------

const slug = (s: string) => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

export interface ParseResult { module?: Omit<Module, 'source' | 'file' | 'required' | 'kind' | 'course'>; errors: string[] }

export function parseModule(source: string): ParseResult {
  const errors: string[] = [];
  let fm: ReturnType<typeof matter>;
  try { fm = matter(source); } catch (e) { return { errors: [`Front matter could not be read: ${(e as Error).message}`] }; }

  const parsed = ModuleFrontMatterSchema.safeParse(fm.data);
  if (!parsed.success) return { errors: parsed.error.issues.map(i => `${i.path.join('.') || 'front matter'}: ${i.message}`) };
  const meta = parsed.data;

  // Quiz checks the schema cannot express.
  const seen = new Set<string>();
  meta.quiz.forEach((q: Question) => {
    if (seen.has(q.id)) errors.push(`quiz: duplicate question id "${q.id}"`);
    seen.add(q.id);
    if (q.type === 'mcq' && q.answer >= q.options.length) errors.push(`quiz.${q.id}: answer index ${q.answer} is outside the options`);
  });
  if (meta.illustration && !figureExists(meta.illustration)) errors.push(`illustration: figure "${meta.illustration}" not found in content/figures`);

  const glossary = getGlossary();
  let tipN = 0;
  const render = (md: string, sectionId: string) => {
    // :::callout Title ... :::
    md = md.replace(/^:::callout\s*(.*)\n([\s\S]*?)\n:::\s*$/gm, (_m, title: string, body: string) =>
      `<div class="callout">${title ? `<strong>${esc(title)}</strong>` : ''}\n\n${body}\n\n</div>`);
    // {{figure:id|caption}}
    md = md.replace(/^\{\{figure:([a-z0-9-]+)(?:\|([^}]*))?\}\}\s*$/gm, (_m, id: string, caption?: string) => {
      const html = figureHtml(id, caption);
      if (!html) { errors.push(`section "${sectionId}": figure "${id}" not found`); return ''; }
      return html;
    });
    // [[term]] or [[shown text|term]]
    md = md.replace(/\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g, (_m, a: string, b?: string) => {
      const label = a.trim(); const key = (b ?? a).trim().toLowerCase();
      const entry = glossary[key];
      if (!entry) { errors.push(`section "${sectionId}": glossary term "${key}" is not in content/glossary.json`); return esc(label); }
      const tid = `tip-${sectionId}-${++tipN}`;
      return `<span class="term-wrap"><button type="button" class="term" aria-describedby="${tid}" aria-expanded="false">${esc(label)}</button>` +
        `<span role="tooltip" id="${tid}" class="term-tip"><strong>${esc(entry.term)}:</strong> ${esc(entry.definition)}</span></span>`;
    });
    const marked = new Marked({ gfm: true });
    return marked.parse(md, { async: false }) as string;
  };

  // Sections: each "## Heading {#optional-id}" starts a section.
  const sections: Section[] = [];
  const parts = fm.content.split(/^## /m);
  if (parts[0].trim()) errors.push('Text before the first "## " heading is not shown; start the body with a section heading.');
  for (const part of parts.slice(1)) {
    const nl = part.indexOf('\n');
    const headLine = (nl === -1 ? part : part.slice(0, nl)).trim();
    const body = nl === -1 ? '' : part.slice(nl + 1);
    const m = headLine.match(/^(.*?)\s*\{#([a-z0-9-]+)\}$/);
    const title = (m ? m[1] : headLine).trim();
    const id = m ? m[2] : slug(title);
    if (sections.some(s => s.id === id)) errors.push(`duplicate section id "${id}"`);
    sections.push({ id, title, html: render(body, id) });
  }
  if (!sections.length) errors.push('A module needs at least one "## " section.');

  return errors.length ? { errors } : { module: { ...meta, sections }, errors };
}

// ---------- module and tool access ----------

async function overrideSource(id: string) {
  try { return (await db().getOverride(id))?.source ?? null; } catch { return null; }
}

export const getModule = cache(async (id: string): Promise<Module | null> => {
  const entry = getManifest().modules.find(m => m.id === id);
  if (!entry) return null;
  const base = { file: entry.file, required: entry.required, course: entry.course };
  if (entry.kind === 'library') {
    const r = LibraryModuleSchema.safeParse(JSON.parse(read(entry.file)));
    if (!r.success) throw new Error(`Content error in ${entry.file}:\n- ${r.error.issues.map(i => `${i.path.join('.')}: ${i.message}`).join('\n- ')}`);
    const d = r.data;
    if (d.id !== id) throw new Error(`${entry.file}: id "${d.id}" does not match manifest id "${id}"`);
    return {
      id: d.id, title: d.title, category: d.category, minutes: d.minutes, summary: d.summary, objectives: [],
      passMark: d.passMark, references: d.references, quiz: d.quiz,
      sections: d.sections.map(x => ({ ...x, html: '' })),
      source: 'file', kind: 'library', page: d.page, cover: d.cover, series: d.series, ...base,
    };
  }
  const override = await overrideSource(id);
  if (override) {
    const r = parseModule(override);
    if (r.module) return { ...r.module, source: 'admin', kind: 'lesson', ...base };
    console.error(`Admin version of ${id} is invalid; falling back to file.`, r.errors);
  }
  const r = parseModule(read(entry.file));
  if (!r.module) throw new Error(`Content error in ${entry.file}:\n- ${r.errors.join('\n- ')}`);
  if (r.module.id !== id) throw new Error(`${entry.file}: front-matter id "${r.module.id}" does not match manifest id "${id}"`);
  return { ...r.module, source: 'file', kind: 'lesson', ...base };
});

export const getPublishedModules = cache(async (): Promise<Module[]> => {
  const out: Module[] = [];
  for (const m of getManifest().modules) if (m.status === 'published') { const mod = await getModule(m.id); if (mod) out.push(mod); }
  return out;
});

export function getCourses(): Course[] { return getManifest().courses; }
export function getCourse(id: string) { return getManifest().courses.find(c => c.id === id) ?? null; }
/** Where a module is read: its own page for lessons, the static library page for library modules. */
export function moduleHref(m: Pick<Module, 'id' | 'kind' | 'page'>) { return m.kind === 'library' && m.page ? m.page : `/modules/${m.id}`; }

export function getFileSource(id: string) {
  const entry = getManifest().modules.find(m => m.id === id);
  return entry ? read(entry.file) : null;
}

export const getTools = cache((): (ToolDef & { status: string })[] =>
  getManifest().tools.filter(t => t.status !== 'draft').map(t => ({ ...ToolSchema.parse(JSON.parse(read(t.file))), status: t.status })));

export function getTool(id: string) { return getTools().find(t => t.id === id) ?? null; }

export type ToolMenuGroup = { id: string; label: string; blurb: string; items: { title: string; href: string; preview?: boolean }[] };
/** Tools and library calculator links arranged by group, in manifest order: used by the Tools menu and page. */
export function getToolMenu(): ToolMenuGroup[] {
  const m = getManifest(), tools = getTools();
  return m.toolGroups.map(g => ({
    ...g,
    items: [
      ...tools.filter(t => t.group === g.id).map(t => ({ title: t.title, href: `/tools/${t.id}`, preview: t.status === 'preview' })),
      ...m.toolLinks.filter(l => l.group === g.id).map(l => ({ title: l.title, href: l.href })),
    ],
  })).filter(g => g.items.length > 0);
}

export function categoryOf(id: string) {
  return getManifest().categories.find(c => c.id === id) ?? { id, label: id, accent: 'mint' as const };
}

/** Quiz questions without answers, safe to send to the browser. */
export function publicQuestions(mod: Module) {
  return mod.quiz.map(q => q.type === 'mcq'
    ? { id: q.id, type: q.type, prompt: q.prompt, options: q.options }
    : { id: q.id, type: q.type, prompt: q.prompt, options: ['True', 'False'] });
}

/** Normalised correct option index (true/false questions: True = 0, False = 1). */
export function correctIndex(q: Question) { return q.type === 'mcq' ? q.answer : (q.answer ? 0 : 1); }

// ---------- guest sample quiz ----------

export interface SampleQuiz { title: string; note: string; questions: { id: string; prompt: string; options: string[]; answer: number; explanation: string; review: { href: string; title: string } }[] }
export const getSampleQuiz = cache((): SampleQuiz => JSON.parse(read('sample-quiz.json')));
