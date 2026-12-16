// Validates every content file without starting the site:  npm run check:content
import fs from 'node:fs';
import path from 'node:path';
import matter from 'gray-matter';
import { checkCounts } from './check-counts.ts';
import { ManifestSchema, ModuleFrontMatterSchema, ToolSchema, LibraryModuleSchema } from '../lib/content-schema.ts';

const ROOT = path.join(process.cwd(), 'content');
const errors: string[] = [];
const manifest = ManifestSchema.parse(JSON.parse(fs.readFileSync(path.join(ROOT, 'manifest.json'), 'utf8')));
const glossary = new Set(Object.keys(JSON.parse(fs.readFileSync(path.join(ROOT, 'glossary.json'), 'utf8'))).map(k => k.toLowerCase()));
const figure = (id: string) => fs.existsSync(path.join(ROOT, 'figures', `${id}.svg`));
const engines = fs.readFileSync(path.join(process.cwd(), 'lib', 'tools.ts'), 'utf8');

const ids = new Set<string>();
const courseIds = new Set(manifest.courses.map(c => c.id));
if (courseIds.size !== manifest.courses.length) errors.push('manifest: duplicate course id');
for (const entry of manifest.modules) {
  const where = `content/${entry.file}`;
  if (ids.has(entry.id)) errors.push(`manifest: duplicate module id ${entry.id}`);
  ids.add(entry.id);
  if (!courseIds.has(entry.course)) errors.push(`manifest: module ${entry.id} names unknown course "${entry.course}"`);
  if (!fs.existsSync(path.join(ROOT, entry.file))) { errors.push(`${where}: file not found`); continue; }
  if (entry.kind === 'library') {
    const r = LibraryModuleSchema.safeParse(JSON.parse(fs.readFileSync(path.join(ROOT, entry.file), 'utf8')));
    if (!r.success) { r.error.issues.forEach(i => errors.push(`${where}: ${i.path.join('.')}: ${i.message}`)); continue; }
    const m = r.data;
    if (m.id !== entry.id) errors.push(`${where}: id "${m.id}" does not match manifest "${entry.id}"`);
    if (!manifest.categories.some(c => c.id === m.category)) errors.push(`${where}: category "${m.category}" not in manifest`);
    const page = path.join(process.cwd(), 'public', m.page);
    if (!fs.existsSync(page)) errors.push(`${where}: page ${m.page} not found in public/`);
    else {
      const h = fs.readFileSync(page, 'utf8');
      for (const s of m.sections) if (!h.includes(`id="${s.id}"`)) errors.push(`${where}: section "${s.id}" not on the page`);
    }
    if (m.cover && !fs.existsSync(path.join(process.cwd(), 'public', m.cover))) errors.push(`${where}: cover ${m.cover} missing`);
    const qids = new Set<string>();
    m.quiz.forEach(q => { if (qids.has(q.id)) errors.push(`${where}: duplicate question ${q.id}`); qids.add(q.id);
      if (q.type === 'mcq' && q.answer >= q.options.length) errors.push(`${where}: ${q.id} answer out of range`);
      if (q.section && !m.sections.some(s => s.id === q.section)) errors.push(`${where}: ${q.id} section "${q.section}" is not a section of this module`); });
    continue;
  }
  const fm = matter(fs.readFileSync(path.join(ROOT, entry.file), 'utf8'));
  const r = ModuleFrontMatterSchema.safeParse(fm.data);
  if (!r.success) { r.error.issues.forEach(i => errors.push(`${where}: ${i.path.join('.')}: ${i.message}`)); continue; }
  const m = r.data;
  if (m.id !== entry.id) errors.push(`${where}: id "${m.id}" does not match manifest "${entry.id}"`);
  if (!manifest.categories.some(c => c.id === m.category)) errors.push(`${where}: category "${m.category}" is not listed in manifest categories`);
  if (m.illustration && !figure(m.illustration)) errors.push(`${where}: illustration "${m.illustration}" missing`);
  m.quiz.forEach(q => { if (q.type === 'mcq' && q.answer >= q.options.length) errors.push(`${where}: ${q.id} answer out of range`); });
  if (!/^## /m.test(fm.content)) errors.push(`${where}: no "## " sections`);
  for (const [, id] of fm.content.matchAll(/\{\{figure:([a-z0-9-]+)/g)) if (!figure(id)) errors.push(`${where}: figure "${id}" missing`);
  for (const [, a, b] of fm.content.matchAll(/\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g)) if (!glossary.has((b ?? a).trim().toLowerCase())) errors.push(`${where}: glossary term "${(b ?? a).trim()}" missing`);
}
for (const t of manifest.tools) {
  const where = `content/${t.file}`;
  try {
    const tool = ToolSchema.parse(JSON.parse(fs.readFileSync(path.join(ROOT, t.file), 'utf8')));
    if (!engines.includes(`'${tool.engine}'`)) errors.push(`${where}: engine "${tool.engine}" is not registered in lib/tools.ts`);
    if (!manifest.toolGroups.some(g => g.id === tool.group)) errors.push(`${where}: group "${tool.group}" is not in manifest toolGroups`);
  } catch (e) { errors.push(`${where}: ${(e as Error).message}`); }
}
for (const l of manifest.toolLinks) {
  const [file, anchor] = l.href.replace(/^\/library\//, '').split('#');
  const f = path.join(process.cwd(), 'public', 'library', file);
  if (!manifest.toolGroups.some(g => g.id === l.group)) errors.push(`toolLinks "${l.title}": group "${l.group}" is not in toolGroups`);
  if (!fs.existsSync(f)) errors.push(`toolLinks "${l.title}": ${file} does not exist`);
  else if (!fs.readFileSync(f, 'utf8').includes(`id="${anchor}"`)) errors.push(`toolLinks "${l.title}": no element with id="${anchor}" in ${file}`);
}
// Guest sample quiz: answer keys in range and review links that point at real sections.
{
  const sample = JSON.parse(fs.readFileSync(path.join(ROOT, 'sample-quiz.json'), 'utf8'));
  for (const q of sample.questions) {
    if (!(Number.isInteger(q.answer) && q.answer >= 0 && q.answer < q.options.length)) errors.push(`sample-quiz ${q.id}: answer out of range`);
    const [href, anchor] = String(q.review?.href ?? '').split('#');
    if (href.startsWith('/library/')) {
      const f = path.join(process.cwd(), 'public', href);
      if (!fs.existsSync(f) || (anchor && !fs.readFileSync(f, 'utf8').includes(`id="${anchor}"`))) errors.push(`sample-quiz ${q.id}: review link ${q.review.href} not found`);
    } else {
      const m = href.match(/^\/modules\/([a-z0-9-]+)$/);
      const entry = m && manifest.modules.find(x => x.id === m[1]);
      if (!entry || (anchor && !fs.readFileSync(path.join(ROOT, entry.file), 'utf8').includes(`{#${anchor}}`))) errors.push(`sample-quiz ${q.id}: review link ${q.review?.href} not found`);
    }
  }
}
errors.push(...checkCounts());
if (errors.length) { console.error(`Content check failed:\n- ${errors.join('\n- ')}`); process.exit(1); }
console.log(`Content OK: ${manifest.courses.length} courses, ${manifest.modules.length} modules, ${manifest.tools.length} tools.`);
