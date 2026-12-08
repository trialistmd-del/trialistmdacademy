import 'server-only';
import crypto from 'node:crypto';
import { cookies } from 'next/headers';
import { redirect } from 'next/navigation';
import { SignJWT, jwtVerify } from 'jose';
import { db, type User } from './store';
import { sendSignInEmail } from './email';

const COOKIE = 'tmd_session';
const SESSION_DAYS = 30;
const CODE_MINUTES = 15;
const RESEND_SECONDS = 60;
const MAX_ATTEMPTS = 5;

function secret() {
  const s = process.env.SESSION_SECRET;
  if (!s || s.length < 32) {
    if (process.env.NODE_ENV === 'production') throw new Error('SESSION_SECRET must be set (32+ characters).');
    return new TextEncoder().encode('dev-only-secret-change-me-dev-only-secret-change-me');
  }
  return new TextEncoder().encode(s);
}
const hash = (v: string) => crypto.createHmac('sha256', secret()).update(v).digest('hex');
export const normaliseEmail = (e: string) => e.trim().toLowerCase();
export const isEmail = (e: string) => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(e) && e.length <= 254;

export function siteUrl() { return (process.env.SITE_URL || 'http://localhost:3000').replace(/\/$/, ''); }

function adminEmails() {
  return (process.env.ADMIN_EMAILS || '').split(',').map(normaliseEmail).filter(Boolean);
}

export type CodeRequestResult = { ok: true } | { ok: false; error: string };

/** Creates (or refreshes) a one-time code and magic link and emails them. Name is required for new learners. */
export async function requestSignIn(rawEmail: string, rawName: string, next = '/dashboard'): Promise<CodeRequestResult> {
  const email = normaliseEmail(rawEmail);
  if (!isEmail(email)) return { ok: false, error: 'Enter a valid email address.' };
  const existing = await db().getUserByEmail(email);
  const name = rawName.trim().slice(0, 120);
  if (!existing && name.length < 2) return { ok: false, error: 'Enter your name as it should appear on your certificate.' };

  const prev = await db().getLoginCode(email);
  if (prev && Date.now() - new Date(prev.sentAt).getTime() < RESEND_SECONDS * 1000) {
    return { ok: false, error: 'A code was sent less than a minute ago. Check your inbox, or wait a moment and try again.' };
  }
  const code = String(crypto.randomInt(0, 1_000_000)).padStart(6, '0');
  const token = crypto.randomBytes(32).toString('base64url');
  await db().saveLoginCode({
    email, codeHash: hash(`${email}:${code}`), tokenHash: hash(`${email}:${token}`), pendingName: existing ? null : name,
    expiresAt: new Date(Date.now() + CODE_MINUTES * 60_000).toISOString(), attempts: 0, sentAt: new Date().toISOString(),
  });
  const params = new URLSearchParams({ email, token, next: safeNext(next) });
  await sendSignInEmail(email, code, `${siteUrl()}/api/auth/callback?${params}`, CODE_MINUTES);
  return { ok: true };
}

export function safeNext(next: string | null | undefined) {
  return next && next.startsWith('/') && !next.startsWith('//') ? next : '/dashboard';
}

/** Verifies a 6-digit code or a magic-link token; creates the account on first sign-in; sets the session cookie. */
export async function completeSignIn(opts: { email: string; code?: string; token?: string }): Promise<{ ok: true; user: User } | { ok: false; error: string }> {
  const email = normaliseEmail(opts.email);
  const rec = await db().getLoginCode(email);
  const fail = { ok: false as const, error: 'That code is not valid or has expired. Request a new one.' };
  if (!rec || new Date(rec.expiresAt).getTime() < Date.now() || rec.attempts >= MAX_ATTEMPTS) return fail;
  const good = opts.token
    ? crypto.timingSafeEqual(Buffer.from(hash(`${email}:${opts.token}`)), Buffer.from(rec.tokenHash))
    : !!opts.code && crypto.timingSafeEqual(Buffer.from(hash(`${email}:${opts.code.trim()}`)), Buffer.from(rec.codeHash));
  if (!good) { await db().bumpLoginAttempts(email); return fail; }
  await db().deleteLoginCode(email);

  let user = await db().getUserByEmail(email);
  const isAdmin = adminEmails().includes(email);
  if (!user) {
    const name = (rec.pendingName || '').trim();
    if (name.length < 2) return { ok: false, error: 'Start again and enter your name to create your account.' };
    user = await db().createUser({ email, name, role: isAdmin ? 'admin' : 'learner' });
  } else if (isAdmin && user.role !== 'admin') {
    await db().updateUser(user.id, { role: 'admin' }); user = { ...user, role: 'admin' };
  }
  await setSession(user.id);
  return { ok: true, user };
}

async function setSession(userId: string) {
  const jwt = await new SignJWT({ sub: userId }).setProtectedHeader({ alg: 'HS256' }).setIssuedAt().setExpirationTime(`${SESSION_DAYS}d`).sign(secret());
  (await cookies()).set(COOKIE, jwt, {
    httpOnly: true, sameSite: 'lax', secure: process.env.NODE_ENV === 'production', path: '/', maxAge: SESSION_DAYS * 86400,
  });
}

export async function signOut() { (await cookies()).delete(COOKIE); }

export async function currentUser(): Promise<User | null> {
  const jwt = (await cookies()).get(COOKIE)?.value;
  if (!jwt) return null;
  try {
    const { payload } = await jwtVerify(jwt, secret());
    return payload.sub ? await db().getUserById(payload.sub) : null;
  } catch { return null; }
}

export async function requireUser(next: string): Promise<User> {
  const u = await currentUser();
  if (!u) redirect(`/signin?next=${encodeURIComponent(next)}`);
  return u;
}

export async function requireAdmin(): Promise<User> {
  const u = await requireUser('/admin');
  if (u.role !== 'admin') redirect('/dashboard?denied=1');
  return u;
}
