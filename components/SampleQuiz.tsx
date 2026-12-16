'use client';
import { useRef, useState } from 'react';
import Link from 'next/link';

export type SampleQuestion = {
  id: string; prompt: string; options: string[]; answer: number; explanation: string;
  review: { href: string; title: string };
};

/** A two-question taster of the module quiz, graded in the browser. Nothing is saved and no sign-in is needed. */
export default function SampleQuiz({ title, note, questions, signInHref, headingLevel = 2 }: {
  title: string; note: string; questions: SampleQuestion[]; signInHref?: string; headingLevel?: 2 | 3;
}) {
  const [i, setI] = useState(0);
  const [choice, setChoice] = useState<number | null>(null);
  const [checked, setChecked] = useState(false);
  const [right, setRight] = useState(0);
  const [done, setDone] = useState(false);
  const fbRef = useRef<HTMLDivElement>(null);
  const qRef = useRef<HTMLSpanElement>(null);
  const H = `h${headingLevel}` as 'h2' | 'h3';
  const q = questions[i];

  const check = (e: React.FormEvent) => {
    e.preventDefault();
    if (choice == null || checked) return;
    setChecked(true);
    if (choice === q.answer) setRight(n => n + 1);
    setTimeout(() => fbRef.current?.focus(), 0);
  };
  const next = () => {
    if (i < questions.length - 1) { setI(i + 1); setChoice(null); setChecked(false); setTimeout(() => qRef.current?.focus(), 0); }
    else setDone(true);
  };
  const restart = () => { setI(0); setChoice(null); setChecked(false); setRight(0); setDone(false); };

  return (
    <div className="quiz sample-quiz" data-sample-quiz>
      <H style={{ marginTop: 0 }}>{title}</H>
      <p className="small">{note}</p>
      {done ? (
        <div role="status">
          <p className="score" aria-label={`${right} of ${questions.length} correct`}>{right} / {questions.length}</p>
          <p>That is the format of every module quiz. Sign in with your email to take the real quizzes, keep your progress and earn a certificate for each course.</p>
          <div className="row">
            {signInHref && <Link className="btn primary" href={signInHref}>Join free with your email</Link>}
            <button type="button" className="btn quiet" onClick={restart}>Try the sample again</button>
          </div>
        </div>
      ) : (
        <>
          <p className="small" aria-live="polite">Sample question {i + 1} of {questions.length}</p>
          <form onSubmit={check}>
            <fieldset disabled={checked}>
              <legend><span ref={qRef} tabIndex={-1}>{q.prompt}</span></legend>
              {q.options.map((opt, k) => {
                const cls = checked ? (k === q.answer ? 'correct' : k === choice ? 'wrong' : '') : '';
                return (
                  <label key={k} className={`option ${cls}`}>
                    <input type="radio" name={`sample-${q.id}`} value={k} checked={choice === k} onChange={() => setChoice(k)} />
                    <span>{opt}{checked && k === q.answer ? <strong> (correct answer)</strong> : null}{checked && k === choice && k !== q.answer ? <strong> (your answer)</strong> : null}</span>
                  </label>
                );
              })}
            </fieldset>
            {!checked && <div className="row" style={{ marginTop: 16 }}><button className="btn primary" type="submit" disabled={choice == null}>Check answer</button></div>}
          </form>
          {checked && (
            <div ref={fbRef} tabIndex={-1} className={`feedback ${choice === q.answer ? 'ok' : 'no'}`} role="status">
              <strong>{choice === q.answer ? 'Correct.' : 'Not quite.'}</strong> {q.explanation}
              <p className="review-link" style={{ margin: '10px 0 0' }}>Where this is taught: <a href={q.review.href}>{q.review.title}</a></p>
              <div className="row" style={{ marginTop: 12 }}>
                <button type="button" className="btn primary" onClick={next}>{i < questions.length - 1 ? 'Next question' : 'See your score'}</button>
              </div>
            </div>
          )}
        </>
      )}
    </div>
  );
}
