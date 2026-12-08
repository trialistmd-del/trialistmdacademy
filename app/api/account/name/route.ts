import { withUser, json, fail } from '@/lib/api';
import { db } from '@/lib/store';

export async function POST(req: Request) {
  return withUser(req, async (u, b) => {
    const name = String(b.name ?? '').trim().slice(0, 120);
    if (name.length < 2) return fail('Enter your name as it should appear on your certificate.');
    await db().updateUser(u.id, { name });
    return json({ ok: true });
  });
}
