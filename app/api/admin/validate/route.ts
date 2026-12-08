import { withUser, json } from '@/lib/api';
import { parseModule } from '@/lib/content';

export async function POST(req: Request) {
  return withUser(req, async (_u, b) => {
    const r = parseModule(String(b.source ?? ''));
    return json(r.module
      ? { ok: true, summary: { id: r.module.id, title: r.module.title, sections: r.module.sections.map(s => s.title), questions: r.module.quiz.length, passMark: r.module.passMark } }
      : { ok: false, errors: r.errors });
  }, { admin: true });
}
