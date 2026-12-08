import { withUser, json, fail } from '@/lib/api';
import { currentUser } from '@/lib/auth';
import { getModule } from '@/lib/content';
import { db } from '@/lib/store';

/** Reading and quiz status for one module; used by the static library pages. Signed-out visitors get { signedIn: false }. */
export async function GET(req: Request) {
  const u = await currentUser();
  if (!u) return json({ signedIn: false });
  const mod = await getModule(new URL(req.url).searchParams.get('moduleId') ?? '');
  if (!mod) return json({ signedIn: true });
  const [progress, completions, attempts] = await Promise.all([db().listProgress(u.id), db().listCompletions(u.id), db().listAttempts(u.id, mod.id)]);
  const valid = new Set(mod.sections.map(s => s.id));
  const c = completions.find(x => x.moduleId === mod.id);
  return json({
    signedIn: true,
    viewed: (progress.find(p => p.moduleId === mod.id)?.sectionsViewed ?? []).filter(s => valid.has(s)),
    passed: !!c, bestScore: c?.bestScore ?? null, passMark: mod.passMark,
    attempts: attempts.filter(a => a.finishedAt).length,
  });
}

export async function POST(req: Request) {
  return withUser(req, async (u, b) => {
    const mod = await getModule(String(b.moduleId ?? ''));
    if (!mod || !mod.sections.some(s => s.id === b.sectionId)) return fail('Unknown section.');
    await db().markSection(u.id, mod.id, b.sectionId);
    return json({ ok: true });
  });
}
