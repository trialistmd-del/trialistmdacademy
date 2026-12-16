// Checks every quiz answer key in every module, lesson and library.
// Run:  npm run test:quiz
import fs from 'node:fs';
import path from 'node:path';
import matter from 'gray-matter';

type Q = { id: string; type: 'mcq' | 'tf'; prompt: string; options?: string[]; answer: number | boolean; explanation?: string; section?: string };
const ROOT = path.join(process.cwd(), 'content');
const manifest = JSON.parse(fs.readFileSync(path.join(ROOT, 'manifest.json'), 'utf8'));
const fails: string[] = [];
let questions = 0;
const allPrompts = new Map<string, string>();

for (const entry of manifest.modules) {
  const raw = fs.readFileSync(path.join(ROOT, entry.file), 'utf8');
  let quiz: Q[], passMark: number, sections: string[];
  if (entry.kind === 'library') {
    const d = JSON.parse(raw); quiz = d.quiz; passMark = d.passMark; sections = d.sections.map((s: { id: string }) => s.id);
  } else {
    const fm = matter(raw); quiz = fm.data.quiz; passMark = fm.data.passMark ?? 70;
    sections = [...fm.content.matchAll(/^## (.*)$/gm)].map(m => { const t = m[1].match(/\{#([a-z0-9-]+)\}\s*$/); return t ? t[1] : m[1].toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''); });
  }
  const where = entry.id;
  if (!Array.isArray(quiz) || quiz.length < 5) fails.push(`${where}: needs at least 5 questions (has ${quiz?.length ?? 0})`);
  if (!(passMark >= 50 && passMark <= 100)) fails.push(`${where}: pass mark ${passMark} is outside 50-100`);
  // The pass mark must be reachable with whole questions and not equal to a perfect score unless intended.
  const needed = Math.ceil(quiz.length * passMark / 100 - 1e-9);
  if (needed > quiz.length) fails.push(`${where}: pass mark needs ${needed} of ${quiz.length}`);
  const ids = new Set<string>();
  const positions: number[] = [];
  for (const q of quiz) {
    questions++;
    const at = `${where}/${q.id}`;
    if (ids.has(q.id)) fails.push(`${at}: duplicate question id`);
    ids.add(q.id);
    if (!q.prompt?.trim()) fails.push(`${at}: empty prompt`);
    if (!q.explanation?.trim()) fails.push(`${at}: no explanation shown after answering`);
    if (q.type === 'mcq') {
      const opts = q.options ?? [];
      if (opts.length < 2) fails.push(`${at}: fewer than 2 options`);
      if (!Number.isInteger(q.answer) || (q.answer as number) < 0 || (q.answer as number) >= opts.length) fails.push(`${at}: answer ${q.answer} is not an option index`);
      if (opts.some(o => !String(o).trim())) fails.push(`${at}: empty option`);
      const norm = opts.map(o => String(o).trim().toLowerCase());
      if (new Set(norm).size !== norm.length) fails.push(`${at}: two options have the same text`);
      positions.push(q.answer as number);
    } else if (q.type === 'tf') {
      if (typeof q.answer !== 'boolean') fails.push(`${at}: true/false answer must be true or false`);
    } else fails.push(`${at}: unknown question type ${q.type}`);
    if (q.section && !sections.includes(q.section)) fails.push(`${at}: review section "${q.section}" is not in the module`);
    const key = q.prompt.trim().toLowerCase();
    if (allPrompts.has(key)) fails.push(`${at}: same prompt as ${allPrompts.get(key)}`);
    allPrompts.set(key, at);
  }
  // A key where every multiple-choice answer is the same option is almost certainly a mistake.
  if (positions.length >= 4 && new Set(positions).size === 1) fails.push(`${where}: every multiple-choice answer is option ${positions[0] + 1}`);
}

// The guest sample quiz on the home and sign-in pages.
const samplePath = path.join(ROOT, 'sample-quiz.json');
if (fs.existsSync(samplePath)) {
  const sample = JSON.parse(fs.readFileSync(samplePath, 'utf8'));
  for (const q of sample.questions as Q[]) {
    questions++;
    if (!Number.isInteger(q.answer) || (q.answer as number) < 0 || (q.answer as number) >= (q.options?.length ?? 0)) fails.push(`sample/${q.id}: answer is not an option index`);
    if (!q.explanation?.trim()) fails.push(`sample/${q.id}: no explanation`);
    const key = q.prompt.trim().toLowerCase();
    if (allPrompts.has(key)) fails.push(`sample/${q.id}: copies graded question ${allPrompts.get(key)}; the sample must not reveal a real answer`);
  }
}

if (fails.length) { console.error(`Quiz key check failed (${fails.length}):\n- ${fails.join('\n- ')}`); process.exit(1); }
console.log(`Quiz keys OK: ${questions} questions in ${manifest.modules.length} modules${fs.existsSync(samplePath) ? ' plus the sample quiz' : ''}.`);
