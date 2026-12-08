import Link from 'next/link';
import Progress from './Progress';
import type { ModuleStatus } from '@/lib/learning';
import { categoryOf, moduleHref } from '@/lib/content';

/** One module as a card. Library modules link to their static page (a plain <a>, not client routing). */
export default function ModuleCard({ s, signedIn, index }: { s: ModuleStatus; signedIn: boolean; index: number }) {
  const m = s.module;
  const cat = categoryOf(m.category);
  const resume = s.lastSection && !s.passed ? `#${s.lastSection}` : '';
  const href = moduleHref(m) + resume;
  const action = s.passed ? 'Review' : s.sectionsViewed > 0 ? 'Resume' : 'Start';
  const label = m.kind === 'library' ? (m.series?.split(' · ').pop() ?? `Module ${index + 1}`) : `Module ${index + 1}`;
  return (
    <article className={`card a-${cat.accent}${m.cover ? ' has-cover' : ''}`}>
      {m.cover && <img className="cover" src={m.cover} alt="" width={720} height={220} loading="lazy" />}
      <span className="tag">{label} · {cat.label}</span>
      <h3><a href={href}>{m.title}</a></h3>
      <p>{m.summary}</p>
      <p className="small">{m.minutes} min · {s.totalSections} sections · {m.quiz.length}-question quiz</p>
      {signedIn && (
        <>
          <Progress label="Module progress" percent={s.percent} />
          <p className="small">
            {s.passed
              ? <span className="status done">Passed{s.bestScore != null ? ` · best ${s.bestScore}%` : ''}</span>
              : <span className="status todo">{s.attempts ? `Quiz not passed yet · ${s.attempts} attempt${s.attempts > 1 ? 's' : ''}` : 'Not completed'}</span>}
          </p>
        </>
      )}
      <div className="foot">
        <a className="btn primary" href={href} aria-label={`${action}: ${m.title}`}>{action}</a>
        <Link className="btn quiet" href={`/modules/${m.id}/quiz`} aria-label={`Quiz: ${m.title}`}>Quiz</Link>
      </div>
    </article>
  );
}
