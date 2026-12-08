import { withUser, json } from '@/lib/api';
import { startAttempt } from '@/lib/learning';

export async function POST(req: Request) {
  return withUser(req, async (u, b) => json({ attemptId: (await startAttempt(u, String(b.moduleId ?? ''))).id }));
}
