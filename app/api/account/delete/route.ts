import { withUser, json, fail } from '@/lib/api';
import { signOut } from '@/lib/auth';
import { db } from '@/lib/store';

export async function POST(req: Request) {
  return withUser(req, async (u, b) => {
    if (String(b.confirm ?? '').trim().toLowerCase() !== u.email) return fail('Type your email address exactly to confirm.');
    await db().deleteUser(u.id);
    await signOut();
    return json({ ok: true });
  });
}
