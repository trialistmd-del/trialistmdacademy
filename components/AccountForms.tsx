'use client';
import { useState } from 'react';

async function post(url: string, body: unknown) {
  const r = await fetch(url, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(j.error || 'Something went wrong.');
  return j;
}

export default function AccountForms({ name: initialName, email }: { name: string; email: string }) {
  const [name, setName] = useState(initialName);
  const [msg, setMsg] = useState<{ ok: boolean; text: string } | null>(null);
  const [confirm, setConfirm] = useState('');
  const [delErr, setDelErr] = useState('');
  const [busy, setBusy] = useState(false);

  return (
    <>
      <form onSubmit={async e => { e.preventDefault(); setBusy(true); try { await post('/api/account/name', { name }); setMsg({ ok: true, text: 'Name updated.' }); } catch (err) { setMsg({ ok: false, text: (err as Error).message }); } setBusy(false); }}>
        <h2>Your name</h2>
        <div className="field">
          <label htmlFor="nm">Name on your certificate</label>
          <input id="nm" type="text" value={name} onChange={e => setName(e.target.value)} autoComplete="name" />
          <p className="hint">A certificate already issued keeps the name it was issued with.</p>
        </div>
        {msg && <p className={msg.ok ? 'success' : 'error'} role="status">{msg.text}</p>}
        <button className="btn primary" type="submit" disabled={busy}>Save name</button>
      </form>

      <form style={{ marginTop: 36 }} onSubmit={async e => {
        e.preventDefault(); setBusy(true); setDelErr('');
        try { await post('/api/account/delete', { confirm }); window.location.assign('/?deleted=1'); }
        catch (err) { setDelErr((err as Error).message); setBusy(false); }
      }}>
        <h2>Delete your account and data</h2>
        <p>This permanently deletes your account, progress, quiz results and certificate record. Your certificate will no longer verify on the public page. This cannot be undone.</p>
        <div className="field">
          <label htmlFor="cf">Type your email address (<span translate="no">{email}</span>) to confirm</label>
          <input id="cf" type="email" value={confirm} onChange={e => setConfirm(e.target.value)} autoComplete="off" aria-describedby={delErr ? 'del-err' : undefined} />
        </div>
        {delErr && <p className="error" role="alert" id="del-err">{delErr}</p>}
        <button className="btn danger" type="submit" disabled={busy || confirm.trim().toLowerCase() !== email}>Delete my account permanently</button>
      </form>
    </>
  );
}
