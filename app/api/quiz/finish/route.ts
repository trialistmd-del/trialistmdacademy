import { withUser, json } from '@/lib/api';
import { finishAttempt } from '@/lib/learning';

export async function POST(req: Request) {
  return withUser(req, async (u, b) => {
    const r = await finishAttempt(u, String(b.attemptId ?? ''));
    return json({ ...r, certificate: r.certificate ? { id: r.certificate.id } : null });
  });
}
