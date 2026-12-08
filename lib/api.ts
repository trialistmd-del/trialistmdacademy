import 'server-only';
import { NextResponse } from 'next/server';
import { currentUser } from './auth';
import type { User } from './store';

export const json = (data: unknown, status = 200) => NextResponse.json(data, { status });
export const fail = (error: string, status = 400) => NextResponse.json({ error }, { status });

/** Rejects cross-site POSTs (defence in depth alongside SameSite=Lax cookies). */
export function sameOrigin(req: Request) {
  const origin = req.headers.get('origin');
  if (!origin) return true; // same-origin fetches from older browsers, and server-side tests
  try { return new URL(origin).host === req.headers.get('host'); } catch { return false; }
}

export async function withUser(req: Request, fn: (u: User, body: any) => Promise<Response>, opts: { admin?: boolean } = {}) {
  if (req.method !== 'GET' && !sameOrigin(req)) return fail('Cross-site request refused.', 403);
  const u = await currentUser();
  if (!u) return fail('Please sign in.', 401);
  if (opts.admin && u.role !== 'admin') return fail('Admins only.', 403);
  let body: any = {};
  if (req.method !== 'GET') { try { body = await req.json(); } catch { body = {}; } }
  try { return await fn(u, body); } catch (e) { return fail((e as Error).message || 'Unexpected error', 400); }
}
