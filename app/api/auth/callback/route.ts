import { NextResponse } from 'next/server';
import { completeSignIn, safeNext, siteUrl } from '@/lib/auth';

// Magic-link target. Email scanners sometimes prefetch links, so the link opens a confirm page first (GET),
// and the token is only used when the learner presses the button (POST).
export async function GET(req: Request) {
  const u = new URL(req.url);
  const email = u.searchParams.get('email') ?? '';
  const token = u.searchParams.get('token') ?? '';
  const next = safeNext(u.searchParams.get('next'));
  const esc = (s: string) => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]!));
  const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Sign in · TrialistMD Academy</title>
<style>body{margin:0;background:#FCE0D0;color:#493426;font:17px/1.6 system-ui,sans-serif}main{max-width:460px;margin:12vh auto;background:#FFF8F5;border-radius:24px;padding:32px}
button{font:700 16px system-ui;background:#E97832;color:#2B1C12;border:0;border-radius:14px;padding:14px 20px;cursor:pointer}button:focus-visible{outline:3px solid #286D70;outline-offset:3px}</style></head>
<body><main><h1 style="font-family:Georgia,serif;font-weight:600">Finish signing in</h1><p>Signing in as <strong>${esc(email)}</strong>.</p>
<form method="post"><input type="hidden" name="email" value="${esc(email)}"><input type="hidden" name="token" value="${esc(token)}"><input type="hidden" name="next" value="${esc(next)}">
<button type="submit" autofocus>Sign in to TrialistMD Academy</button></form></main></body></html>`;
  return new NextResponse(html, { headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store', 'referrer-policy': 'no-referrer' } });
}

export async function POST(req: Request) {
  const f = await req.formData();
  const email = String(f.get('email') ?? '');
  const token = String(f.get('token') ?? '');
  const next = safeNext(String(f.get('next') ?? ''));
  const r = token ? await completeSignIn({ email, token }) : { ok: false as const, error: 'Missing token' };
  const target = r.ok ? next : `/signin?error=${encodeURIComponent(r.error)}&email=${encodeURIComponent(email)}`;
  return NextResponse.redirect(new URL(target, siteUrl()), 303);
}
