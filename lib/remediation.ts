// Where to send a learner who got a quiz question wrong: the module section that teaches it.
// Library modules carry a precomputed `section` on each question (library-source/lib/quiz_sections.py).
// Lesson modules are matched here at request time with the same word-overlap method.
import type { Question } from './content-schema';

export interface ReviewLink { href: string; title: string }
interface SectionLike { id: string; title: string; html: string }

const STOP = new Set(`about above after again against also among another because been before being below between
both cannot could does doing down during each either every from further have having here into itself
just more most much must neither other over own same should since some such than that their them then
there these they this those through under until upon very what when where which while whom whose will
with within without would your trial trials study studies patients design designs data shows used using
true false following best`.split(/\s+/));
const WEAK = new Set(['takeaways', 'summary', 'key-takeaways', 'references', 'refs', 'sources']);

function words(s: string): string[] {
  const plain = s.replace(/<(script|style)[^>]*>[\s\S]*?<\/\1>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/&[a-z#0-9]+;/g, ' ').toLowerCase();
  return (plain.match(/[a-z][a-z0-9-]{3,}/g) ?? []).filter(w => !STOP.has(w));
}

function counts(ws: string[]): Map<string, number> {
  const m = new Map<string, number>();
  for (const w of ws) m.set(w, (m.get(w) ?? 0) + 1);
  return m;
}

function questionText(q: Question): string {
  const correct = q.type === 'mcq' ? (q.options[q.answer] ?? '') : '';
  return `${q.prompt} ${q.explanation} ${correct}`;
}

/** Best-matching section id for a question, or null when nothing matches well. */
export function bestSection(q: Question, sections: SectionLike[]): string | null {
  const qw = new Set(words(questionText(q)));
  const texts = sections.filter(s => s.html).map(s => ({ id: s.id, c: counts(words(`${s.title} ${s.html}`)) }));
  if (!qw.size || !texts.length) return null;
  const df = new Map<string, number>();
  for (const t of texts) for (const w of t.c.keys()) df.set(w, (df.get(w) ?? 0) + 1);
  let best: string | null = null, top = 0;
  for (const t of texts) {
    let score = 0;
    for (const w of qw) {
      const n = t.c.get(w);
      if (n) score += Math.log(1 + texts.length / (df.get(w) ?? 1)) * (1 + Math.log(n));
    }
    if (WEAK.has(t.id)) score *= 0.5;
    if (score > top) { top = score; best = t.id; }
  }
  return top >= 2 ? best : null;
}

/** Link to the section that teaches this question, for a module read at `moduleHref`. */
export function reviewLink(q: Question, sections: SectionLike[], moduleHref: string): ReviewLink | null {
  const id = q.section && sections.some(s => s.id === q.section) ? q.section : bestSection(q, sections);
  const sec = id ? sections.find(s => s.id === id) : undefined;
  return sec ? { href: `${moduleHref}#${sec.id}`, title: sec.title } : null;
}
