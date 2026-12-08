'use client';
import { useEffect, useRef, useState } from 'react';

export default function SignInForm({ next, initialError, initialEmail }: { next: string; initialError?: string; initialEmail?: string }) {
  const [step, setStep] = useState<'email' | 'code'>('email');
  const [email, setEmail] = useState(initialEmail ?? '');
  const [name, setName] = useState('');
  const [code, setCode] = useState('');
  const [error, setError] = useState(initialError ?? '');
  const [busy, setBusy] = useState(false);
  const codeRef = useRef<HTMLInputElement>(null);
  useEffect(() => { if (step === 'code') codeRef.current?.focus(); }, [step]);

  const send = async (e?: React.FormEvent) => {
    e?.preventDefault(); setBusy(true); setError('');
    const r = await fetch('/api/auth/request', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ email, name, next }) });
    const j = await r.json().catch(() => ({}));
    setBusy(false);
    if (!r.ok) { setError(j.error || 'Something went wrong.'); return; }
    setStep('code');
  };
  const verify = async (e: React.FormEvent) => {
    e.preventDefault(); setBusy(true); setError('');
    const r = await fetch('/api/auth/verify', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ email, code }) });
    const j = await r.json().catch(() => ({}));
    if (!r.ok) { setBusy(false); setError(j.error || 'Something went wrong.'); return; }
    window.location.assign(next);
  };

  if (step === 'code') {
    return (
      <form onSubmit={verify} noValidate>
        <p role="status">We sent a 6-digit code and a sign-in link to <strong>{email}</strong>. It expires in 15 minutes.</p>
        {error && <p className="error" role="alert" id="err">{error}</p>}
        <div className="field">
          <label htmlFor="code">Sign-in code</label>
          <input ref={codeRef} id="code" type="text" inputMode="numeric" autoComplete="one-time-code" pattern="\d{6}" maxLength={6}
            value={code} onChange={e => setCode(e.target.value.replace(/\D/g, ''))} aria-describedby={error ? 'err' : undefined} required />
        </div>
        <div className="row">
          <button className="btn primary" type="submit" disabled={busy || code.length !== 6}>Sign in</button>
          <button className="btn quiet" type="button" onClick={() => { setStep('email'); setCode(''); setError(''); }}>Use a different email</button>
          <button className="btn soft" type="button" onClick={() => send()} disabled={busy}>Send a new code</button>
        </div>
      </form>
    );
  }
  return (
    <form onSubmit={send} noValidate>
      {error && <p className="error" role="alert" id="err">{error}</p>}
      <div className="field">
        <label htmlFor="email">Email address</label>
        <input id="email" type="email" autoComplete="email" value={email} onChange={e => setEmail(e.target.value)} required aria-describedby={error ? 'err' : undefined} />
      </div>
      <div className="field">
        <label htmlFor="name">Your name <span className="muted">(new learners)</span></label>
        <input id="name" type="text" autoComplete="name" value={name} onChange={e => setName(e.target.value)} aria-describedby="name-hint" />
        <p className="hint" id="name-hint">As it should appear on your certificate. Leave blank if you already have an account.</p>
      </div>
      <button className="btn primary" type="submit" disabled={busy || !email}>{busy ? 'Sending…' : 'Email me a sign-in code'}</button>
      <p className="small" style={{ marginTop: 14 }}>No password needed. By continuing you agree to the <a href="/terms">terms</a> and confirm you have read the <a href="/privacy">privacy notice</a>.</p>
    </form>
  );
}
