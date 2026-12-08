'use client';
import { useState } from 'react';

type Summary = { id: string; title: string; sections: string[]; questions: number; passMark: number };

export default function ModuleEditor({ id, initial, hasOverride, fileSource }: { id: string; initial: string; hasOverride: boolean; fileSource: string }) {
  const [source, setSource] = useState(initial);
  const [errors, setErrors] = useState<string[]>([]);
  const [summary, setSummary] = useState<Summary | null>(null);
  const [msg, setMsg] = useState('');
  const [busy, setBusy] = useState(false);
  const call = async (url: string, method: string, body?: unknown) => {
    const r = await fetch(url, { method, headers: { 'content-type': 'application/json' }, body: body ? JSON.stringify(body) : undefined });
    return { ok: r.ok, j: await r.json().catch(() => ({})) };
  };
  const validate = async () => {
    setBusy(true); setMsg('');
    const { j } = await call('/api/admin/validate', 'POST', { source });
    setErrors(j.errors ?? []); setSummary(j.summary ?? null); setBusy(false);
    if (j.ok) setMsg('No problems found.');
  };
  const save = async () => {
    setBusy(true); setMsg('');
    const { ok, j } = await call(`/api/admin/modules/${id}`, 'POST', { source });
    setBusy(false);
    if (ok) { setErrors([]); setMsg('Saved. The live module now uses this version.'); } else setErrors(j.errors ?? [j.error ?? 'Could not save.']);
  };
  const revert = async () => {
    if (!confirm('Discard the edited version and go back to the file in /content?')) return;
    setBusy(true);
    await call(`/api/admin/modules/${id}`, 'DELETE');
    setSource(fileSource); setBusy(false); setMsg('Reverted to the file version.');
  };
  return (
    <div>
      <div className="field">
        <label htmlFor="src">Module source (front matter, sections and quiz)</label>
        <textarea id="src" rows={28} value={source} onChange={e => setSource(e.target.value)} spellCheck={false} aria-describedby="src-hint" />
        <p className="hint" id="src-hint">Sections start with "## Title {'{#id}'}". Glossary terms: [[term]]. Figures: {'{{figure:id|caption}}'}. Callouts: ":::callout Title" … ":::". Quiz: 5–10 questions, type mcq (answer = option index from 0) or tf (answer: true/false).</p>
      </div>
      <div aria-live="polite">
        {errors.length > 0 && <div className="error" role="alert"><p style={{ margin: '0 0 6px' }}>Fix these before saving:</p><ul style={{ margin: 0 }}>{errors.map(e => <li key={e}>{e}</li>)}</ul></div>}
        {msg && <p className="success">{msg}</p>}
        {summary && errors.length === 0 && <p className="small">{summary.title}: {summary.sections.length} sections, {summary.questions} questions, pass mark {summary.passMark}%.</p>}
      </div>
      <div className="row" style={{ marginTop: 12 }}>
        <button className="btn soft" onClick={validate} disabled={busy}>Check</button>
        <button className="btn primary" onClick={save} disabled={busy}>Save and publish</button>
        {hasOverride && <button className="btn quiet" onClick={revert} disabled={busy}>Revert to file version</button>}
      </div>
    </div>
  );
}
