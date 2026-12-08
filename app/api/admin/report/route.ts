import { withUser } from '@/lib/api';
import { db } from '@/lib/store';
import { getPublishedModules } from '@/lib/content';

// CSV export of learner progress for admins.
export async function GET(req: Request) {
  return withUser(req, async () => {
    const [rows, modules] = await Promise.all([db().learnerReport(), getPublishedModules()]);
    const cell = (v: unknown) => `"${String(v ?? '').replace(/"/g, '""')}"`;
    const head = ['name', 'email', 'joined', 'quiz_attempts', ...modules.map(m => `${m.id}_best_score`), 'certificate_ids'];
    const lines = rows.map(r => [r.user.name, r.user.email, r.user.createdAt.slice(0, 10), r.attempts,
      ...modules.map(m => r.completions.find(c => c.moduleId === m.id)?.bestScore ?? ''), r.certificateIds.join(';')].map(cell).join(','));
    return new Response([head.join(','), ...lines].join('\n'), {
      headers: { 'content-type': 'text/csv; charset=utf-8', 'content-disposition': 'attachment; filename="learner-progress.csv"', 'cache-control': 'no-store' },
    });
  }, { admin: true });
}
