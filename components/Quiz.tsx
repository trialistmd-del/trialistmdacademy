'use client';
import { useEffect, useRef, useState } from 'react';
import Link from 'next/link';
import { addMissed, removeMissed } from '@/lib/missed';

type Q = { id: string; type: 'mcq' | 'tf'; prompt: string; options: string[] };
type Review = { href: string; title: string };
type Feedback = { correct: boolean; choice: number; answer: number; explanation: string; review: Review | null };
type Missed = { questionId: string; prompt: string; review: Review | null };
type Result = { score: number; passed: boolean; passMark: number; right: number; total: number; certificate: { id: string } | null };

async function post<T>(url: string, body: unknown): Promise<T> {
  const r = await fetch(url, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(j.error || 'Something went wrong. Please try again.');
  return j as T;
}

export default function Quiz({ moduleId, moduleTitle, moduleHref, courseTitle, questions, passMark, nextModule }: {
  moduleId: string; moduleTitle: string; moduleHref: string; courseTitle: string; questions: Q[]; passMark: number;
  nextModule: { id: string; title: string; href: string } | null;
}) {
  const [attemptId, setAttemptId] = useState<string | null>(null);
  const [i, setI] = useState(0);
  const [choice, setChoice] = useState<number | null>(null);
  const [fb, setFb] = useState<Feedback | null>(null);
  const [right, setRight] = useState(0);
  const [result, setResult] = useState<Result | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [missed, setMissed] = useState<Missed[]>([]);
  const headingRef = useRef<HTMLHeadingElement>(null);
  const fbRef = useRef<HTMLDivElement>(null);

  const start = async () => {
    setError(null); setBusy(true);
    try {
      const r = await post<{ attemptId: string }>('/api/quiz/start', { moduleId });
      setAttemptId(r.attemptId); setI(0); setChoice(null); setFb(null); setRight(0); setResult(null); setMissed([]);
    } catch (e) { setError((e as Error).message); } finally { setBusy(false); }
  };
  useEffect(() => { start(); /* eslint-disable-next-line react-hooks/exhaustive-deps */ }, []);
  useEffect(() => { headingRef.current?.focus(); }, [i, result]);

  const q = questions[i];
  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (choice == null || !attemptId || fb) return;
    setBusy(true); setError(null);
    try {
      const r = await post<Feedback>('/api/quiz/answer', { attemptId, questionId: q.id, choice });
      setFb(r);
      if (r.correct) { setRight(n => n + 1); removeMissed(moduleId, q.id); }
      else {
        setMissed(m => [...m, { questionId: q.id, prompt: q.prompt, review: r.review }]);
        addMissed({ moduleId, moduleTitle, questionId: q.id, prompt: q.prompt,
          sectionTitle: r.review?.title ?? moduleTitle, href: r.review?.href ?? moduleHref, missedAt: new Date().toISOString() });
      }
      setTimeout(() => fbRef.current?.focus(), 0);
    } catch (e) { setError((e as Error).message); } finally { setBusy(false); }
  };
  const next = async () => {
    if (i < questions.length - 1) { setI(i + 1); setChoice(null); setFb(null); return; }
    setBusy(true); setError(null);
    try { setResult(await post<Result>('/api/quiz/finish', { attemptId })); }
    catch (e) { setError((e as Error).message); } finally { setBusy(false); }
  };

  if (result) {
    return (
      <div className="quiz">
        <h2 ref={headingRef} tabIndex={-1}>{result.passed ? 'You passed' : 'Not passed yet'}</h2>
        <p className="score" aria-label={`Score ${result.score} percent`}>{result.score}%</p>
        <p>{result.right} of {result.total} correct · pass mark {result.passMark}%</p>
        {result.passed
          ? <p className="success" role="status">{moduleTitle} is complete.</p>
          : <p className="error" role="status">Review the module and try again; there is no limit on attempts.</p>}
        {missed.length > 0 && (
          <div className="panel" style={{ margin: '16px 0' }}>
            <h3 style={{ marginTop: 0 }}>Topics to review</h3>
            <ul className="review-list">
              {missed.map(m => (
                <li key={m.questionId}>
                  <a href={m.review?.href ?? moduleHref}>{m.review?.title ?? moduleTitle}</a>
                  <span className="small"> · {m.prompt}</span>
                </li>
              ))}
            </ul>
            <p className="small">These are also saved on this device under <Link href="/dashboard#missed">My learning → Review missed topics</Link>.</p>
          </div>
        )}
        {result.certificate && (
          <div className="panel" style={{ background: 'var(--mint)', margin: '16px 0' }}>
            <h3>You have completed {courseTitle}</h3>
            <p>Your certificate ID is <strong>{result.certificate.id}</strong>. We have emailed you a copy.</p>
            <a className="btn primary" href={`/certificate/${result.certificate.id}`}>Download certificate (PDF)</a>
          </div>
        )}
        <div className="row" style={{ marginTop: 12 }}>
          {!result.passed && <button className="btn primary" onClick={start} disabled={busy}>Retake the quiz</button>}
          {!result.passed && <a className="btn quiet" href={moduleHref}>Review the module</a>}
          {result.passed && nextModule && <a className="btn primary" href={nextModule.href}>Next: {nextModule.title}</a>}
          {result.passed && <button className="btn quiet" onClick={start} disabled={busy}>Retake for a higher score</button>}
          <Link className="btn soft" href="/dashboard">My learning</Link>
        </div>
      </div>
    );
  }

  return (
    <div className="quiz">
      <p className="small" aria-live="polite">Question {i + 1} of {questions.length} · {right} correct so far · pass mark {passMark}%</p>
      <div className="bar" role="progressbar" aria-label="Quiz progress" aria-valuemin={0} aria-valuemax={questions.length} aria-valuenow={i + (fb ? 1 : 0)} style={{ marginBottom: 18 }}>
        <span style={{ width: `${((i + (fb ? 1 : 0)) / questions.length) * 100}%` }} />
      </div>
      {error && <p className="error" role="alert">{error}</p>}
      <form onSubmit={submit}>
        <fieldset disabled={!!fb || !attemptId}>
          <legend><span ref={headingRef} tabIndex={-1}>{q.prompt}</span></legend>
          {q.options.map((opt, k) => {
            const cls = fb ? (k === fb.answer ? 'correct' : k === fb.choice ? 'wrong' : '') : '';
            return (
              <label key={k} className={`option ${cls}`}>
                <input type="radio" name={`q-${q.id}`} value={k} checked={choice === k} onChange={() => setChoice(k)} />
                <span>{opt}{fb && k === fb.answer ? <strong> (correct answer)</strong> : null}{fb && k === fb.choice && !fb.correct ? <strong> (your answer)</strong> : null}</span>
              </label>
            );
          })}
        </fieldset>
        {!fb && <div className="row" style={{ marginTop: 16 }}><button className="btn primary" type="submit" disabled={choice == null || busy || !attemptId}>Check answer</button></div>}
      </form>
      {fb && (
        <div ref={fbRef} tabIndex={-1} className={`feedback ${fb.correct ? 'ok' : 'no'}`} role="status">
          <strong>{fb.correct ? 'Correct.' : 'Not quite.'}</strong> {fb.explanation}
          {!fb.correct && (
            <p className="review-link" style={{ margin: '10px 0 0' }}>
              Review this in the module: <a href={fb.review?.href ?? moduleHref} target="_blank" rel="noopener">
                {fb.review?.title ?? moduleTitle}<span className="visually-hidden"> (opens in a new tab)</span></a>
              <span aria-hidden="true"> ↗</span>
            </p>
          )}
          <div className="row" style={{ marginTop: 12 }}>
            <button className="btn primary" onClick={next} disabled={busy}>{i < questions.length - 1 ? 'Next question' : 'See your result'}</button>
          </div>
        </div>
      )}
    </div>
  );
}
