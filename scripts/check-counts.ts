// Checks that every count written in page copy matches the content data.
// Run as part of npm run check:content (and so before every build).
import fs from 'node:fs';
import path from 'node:path';
import { parseCount, COUNT_WORD } from '../lib/words.ts';

type Manifest = {
  courses: { id: string; title: string; description: string }[];
  modules: { id: string; course: string; file: string; kind?: string; status?: string }[];
  tools: { id: string; status: string }[];
  toolLinks: unknown[];
};
type Lib = { id: string; title: string; blurb: string; items: unknown[] }[];

const NOUNS = '(courses|modules|volumes|series|calculators|tools)';
// e.g. "Twelve modules", "13 volumes", "5 full reference series", "three short course modules"
const CLAIM = new RegExp(`\\b${COUNT_WORD}\\s+(?:(?:short|full|reference|course|interactive|standalone|embedded)\\s+)*${NOUNS}\\b`, 'gi');

function claims(text: string) {
  return [...text.matchAll(CLAIM)].map(m => ({ n: parseCount(m[1]), noun: m[2].toLowerCase(), text: m[0] }));
}

function walk(dir: string, ext: RegExp, out: string[] = []) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) walk(p, ext, out); else if (ext.test(e.name)) out.push(p);
  }
  return out;
}

export function checkCounts(root = process.cwd()): string[] {
  const errors: string[] = [];
  const read = (rel: string) => fs.readFileSync(path.join(root, rel), 'utf8');
  const manifest = JSON.parse(read('content/manifest.json')) as Manifest;
  const library = JSON.parse(read('content/library.json')) as Lib;
  const published = manifest.modules.filter(m => (m.status ?? 'published') === 'published');
  const inCourse = (id: string) => published.filter(m => m.course === id).length;
  const calculators = manifest.tools.filter(t => t.status !== 'draft').length + manifest.toolLinks.length;

  // 1. Each course description: "Twelve modules ..." must match that course.
  for (const c of manifest.courses) {
    for (const k of claims(c.description)) if ((k.noun === 'modules' || k.noun === 'volumes') && k.n !== inCourse(c.id))
      errors.push(`manifest course "${c.id}": description says "${k.text}" but the course has ${inCourse(c.id)} modules`);
  }

  // 2. Each library series: blurb and index page counts match its items and its course.
  for (const s of library) {
    for (const k of claims(s.blurb)) if ((k.noun === 'modules' || k.noun === 'volumes') && k.n !== s.items.length)
      errors.push(`content/library.json "${s.id}": blurb says "${k.text}" but the series lists ${s.items.length}`);
    const course = published.find(m => m.kind === 'library' && JSON.parse(read(`content/${m.file}`)).page?.startsWith(`/library/${s.id}/`))?.course;
    if (!course) errors.push(`content/library.json "${s.id}": no course has modules in /library/${s.id}/`);
    else if (inCourse(course) !== s.items.length) errors.push(`content/library.json "${s.id}": ${s.items.length} items but course "${course}" has ${inCourse(course)} modules`);
    const index = `public/library/${s.id}/index.html`;
    if (fs.existsSync(path.join(root, index))) {
      const html = read(index).replace(/<[^>]+>/g, ' ');
      for (const k of claims(html)) if ((k.noun === 'modules' || k.noun === 'volumes') && k.n !== s.items.length)
        errors.push(`${index}: says "${k.text}" but the series lists ${s.items.length}`);
    }
  }

  // 3. Site pages and components: counts must be computed, never typed.
  for (const f of [...walk(path.join(root, 'app'), /\.tsx$/), ...walk(path.join(root, 'components'), /\.tsx$/)]) {
    const src = fs.readFileSync(f, 'utf8');
    for (const k of claims(src))
      errors.push(`${path.relative(root, f)}: hard-coded count "${k.text}"; compute it from the content data instead`);
  }

  // 4. README: totals of courses and calculators.
  if (fs.existsSync(path.join(root, 'README.md'))) {
    for (const k of claims(read('README.md'))) {
      if (k.noun === 'courses' && k.n !== manifest.courses.length) errors.push(`README.md: says "${k.text}" but there are ${manifest.courses.length} courses`);
      if (k.noun === 'calculators' && k.n !== calculators) errors.push(`README.md: says "${k.text}" but there are ${calculators} calculators`);
    }
  }
  return errors;
}
