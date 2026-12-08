import { requestSignIn } from '@/lib/auth';
import { json, fail, sameOrigin } from '@/lib/api';

export async function POST(req: Request) {
  if (!sameOrigin(req)) return fail('Cross-site request refused.', 403);
  const { email = '', name = '', next = '/dashboard' } = await req.json().catch(() => ({}));
  try {
    const r = await requestSignIn(String(email), String(name), String(next));
    return r.ok ? json({ ok: true }) : fail(r.error, 400);
  } catch (e) {
    console.error(e);
    return fail('We could not send the email just now. Please try again in a few minutes.', 500);
  }
}
