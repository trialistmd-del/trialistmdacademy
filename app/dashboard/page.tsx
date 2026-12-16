import Link from 'next/link';
import { requireUser } from '@/lib/auth';
import { db } from '@/lib/store';
import { moduleHref } from '@/lib/content';
import { courseStatuses, maybeIssueCertificate } from '@/lib/learning';
import { formatDate } from '@/lib/certificate';
import Progress from '@/components/Progress';
import MissedTopics from '@/components/MissedTopics';

export const dynamic = 'force-dynamic';
export const metadata = { title: 'My learning' };

export default async function Dashboard({ searchParams }: { searchParams: Promise<{ denied?: string }> }) {
  const user = await requireUser('/dashboard');
  const sp = await searchParams;
  const courses = await courseStatuses(user.id);
  // Issue on view too, in case the email step failed or modules changed after the last quiz.
  const certs = await Promise.all(courses.map(c => c.progress.complete ? maybeIssueCertificate(user, c.course.id) : db().getCertificateForUser(user.id, c.course.id)));
  const attempts = (await db().listAttempts(user.id)).filter(a => a.finishedAt);
  const titles = Object.fromEntries(courses.flatMap(c => c.modules).map(s => [s.module.id, s.module.title]));
  const earned = certs.filter(Boolean).length;

  return (
    <div className="wrap" style={{ paddingTop: 28 }}>
      {sp.denied && <p className="error" role="alert">That page is for administrators.</p>}
      <div className="panel">
        <p className="kicker">My learning</p>
        <h1 style={{ fontSize: 'clamp(30px,4vw,44px)' }}>Welcome, {user.name}</h1>
        <p>{earned} of {courses.length} course certificates earned.</p>
        <div className="grid two" style={{ marginTop: 12 }}>
          {courses.map(c => <Progress key={c.course.id} label={c.course.title} percent={c.progress.percent} detail={`${c.progress.passed} of ${c.progress.total}`} />)}
        </div>
      </div>

      {certs.some(Boolean) && (
        <div className="panel" style={{ background: 'var(--mint)', marginTop: 20 }}>
          <h2 style={{ marginTop: 0 }}>Your certificates</h2>
          {certs.map((cert, i) => cert && (
            <div key={cert.id} className="row" style={{ marginTop: 10, alignItems: 'center' }}>
              <p style={{ margin: 0, flex: '1 1 320px' }}><strong>{cert.courseTitle}</strong><br /><span className="small">Completed {formatDate(cert.issuedAt)} · ID {cert.id}</span></p>
              <a className="btn primary" href={`/certificate/${cert.id}`}>Download PDF</a>
              <Link className="btn quiet" href={`/verify?id=${cert.id}`}>Verification page</Link>
            </div>
          ))}
        </div>
      )}

      <MissedTopics />

      {courses.map((c, ci) => {
        const started = c.modules.some(s => s.sectionsViewed > 0 || s.attempts > 0);
        return (
          <details key={c.course.id} className="panel" style={{ marginTop: 20 }} open={started || ci === 0}>
            <summary style={{ cursor: 'pointer' }}><h2 style={{ display: 'inline', fontSize: 'clamp(22px,3vw,28px)' }}>{c.course.title}</h2>
              <span className="small"> · {c.progress.passed} of {c.progress.total} quizzes passed{certs[ci] ? ' · certificate earned' : ''}</span></summary>
            <div className="table-wrap" style={{ marginTop: 14 }}>
              <table>
                <caption className="visually-hidden">Modules in {c.course.title}</caption>
                <thead><tr><th scope="col">Module</th><th scope="col">Reading</th><th scope="col">Quiz</th><th scope="col"><span className="visually-hidden">Actions</span></th></tr></thead>
                <tbody>
                  {c.modules.map(s => (
                    <tr key={s.module.id}>
                      <td><a href={moduleHref(s.module)}>{s.module.title}</a>{s.module.series && <><br /><span className="small">{s.module.series}</span></>}</td>
                      <td>{s.sectionsViewed} of {s.totalSections}</td>
                      <td>{s.passed ? <span className="status done">Passed · {s.bestScore}%</span> : <span className="status todo">{s.attempts ? `${s.attempts} attempt${s.attempts > 1 ? 's' : ''}` : 'Not taken'}</span>}</td>
                      <td style={{ whiteSpace: 'nowrap' }}>
                        <a className="btn soft" href={`${moduleHref(s.module)}${s.lastSection && !s.passed ? `#${s.lastSection}` : ''}`}>{s.passed ? 'Review' : s.sectionsViewed ? 'Resume' : 'Start'}</a>{' '}
                        <Link className="btn quiet" href={`/modules/${s.module.id}/quiz`}>{s.passed ? 'Retake' : 'Quiz'}</Link>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </details>
        );
      })}

      <h2 style={{ marginTop: 32 }}>Quiz history</h2>
      <div className="panel table-wrap">
        {attempts.length === 0 ? <p>No completed quizzes yet.</p> : (
          <table>
            <caption className="visually-hidden">Your completed quiz attempts</caption>
            <thead><tr><th scope="col">Date</th><th scope="col">Module</th><th scope="col">Score</th><th scope="col">Result</th></tr></thead>
            <tbody>
              {attempts.map(a => (
                <tr key={a.id}><td>{formatDate(a.finishedAt!)}</td><td>{titles[a.moduleId] ?? a.moduleId}</td><td>{a.score}%</td><td>{a.passed ? 'Passed' : 'Not passed'}</td></tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
      <div className="row" style={{ marginTop: 20 }}>
        <Link className="btn soft" href="/account">Account and data</Link>
        <form action="/api/auth/signout" method="post"><button className="btn quiet" type="submit">Sign out</button></form>
      </div>
    </div>
  );
}
