import { completeSignIn } from '@/lib/auth';
import { json, fail, sameOrigin } from '@/lib/api';

export async function POST(req: Request) {
  if (!sameOrigin(req)) return fail('Cross-site request refused.', 403);
  const { email = '', code = '' } = await req.json().catch(() => ({}));
  if (!/^\d{6}$/.test(String(code).trim())) return fail('Enter the 6-digit code from the email.');
  const r = await completeSignIn({ email: String(email), code: String(code) });
  return r.ok ? json({ ok: true }) : fail(r.error, 400);
}
