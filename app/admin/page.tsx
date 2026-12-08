import Link from 'next/link';
import { requireAdmin } from '@/lib/auth';
import { db } from '@/lib/store';
import { getCourses, getPublishedModules, moduleHref } from '@/lib/content';
import { formatDate } from '@/lib/certificate';

export const dynamic = 'force-dynamic';
export const metadata = { title: 'Admin' };

export default async function Admin() {
  await requireAdmin();
  const [rows, modules] = await Promise.all([db().learnerReport(), getPublishedModules()]);
  const courses = getCourses().map(c => ({ ...c, modules: modules.filter(m => m.course === c.id) })).filter(c => c.modules.length);
  const certified = rows.filter(r => r.certificateIds.length).length;
  return (
    <div className="wrap" style={{ paddingTop: 28 }}>
      <div className="panel">
        <p className="kicker">Admin</p>
        <h1 style={{ fontSize: 'clamp(30px,4vw,44px)' }}>Course administration</h1>
        <p>{rows.length} learners · {certified} with at least one certificate · {courses.length} courses · {modules.length} published modules</p>
      </div>

      <h2 style={{ marginTop: 28 }}>Modules</h2>
      {courses.map(c => (
        <details key={c.id} className="panel table-wrap" style={{ marginTop: 12 }} open={c.modules.some(m => m.kind === 'lesson')}>
          <summary style={{ cursor: 'pointer', fontWeight: 700 }}>{c.title} · {c.modules.length} modules</summary>
          <table style={{ marginTop: 10 }}>
            <caption className="visually-hidden">Modules in {c.title}</caption>
            <thead><tr><th scope="col">Module</th><th scope="col">Sections</th><th scope="col">Questions</th><th scope="col">Pass mark</th><th scope="col">Source</th><th scope="col"><span className="visually-hidden">Actions</span></th></tr></thead>
            <tbody>
              {c.modules.map(m => (
                <tr key={m.id}>
                  <td><a href={moduleHref(m)}>{m.title}</a><br /><span className="small">{m.id}</span></td>
                  <td>{m.sections.length}</td><td>{m.quiz.length}</td><td>{m.passMark}%</td>
                  <td>{m.kind === 'library' ? <>Library page<br /><span className="small">quiz: library-source/quizzes/{m.id}.json</span></> : m.source === 'admin' ? 'Edited in admin' : `File: content/${m.file}`}</td>
                  <td>{m.kind === 'lesson' ? <Link className="btn soft" href={`/admin/modules/${m.id}`}>Edit</Link> : <span className="small">Edit via Claude</span>}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </details>
      ))}
      <p className="small" style={{ marginTop: 12 }}>Lessons (Markdown files in <code>content/modules/</code>) can be edited here. Library modules are built from <code>library-source/</code> with <code>python build_library.py</code>; see the README.</p>

      <h2 style={{ marginTop: 28 }}>Learner progress</h2>
      <div className="panel table-wrap">
        <p><a className="btn soft" href="/api/admin/report">Download CSV (every module)</a></p>
        {rows.length === 0 ? <p>No learners yet.</p> : (
          <table>
            <caption className="visually-hidden">Learner progress by course</caption>
            <thead><tr><th scope="col">Learner</th><th scope="col">Joined</th>{courses.map(c => <th scope="col" key={c.id}>{c.short}</th>)}<th scope="col">Attempts</th><th scope="col">Certificates</th></tr></thead>
            <tbody>
              {rows.map(r => (
                <tr key={r.user.id}>
                  <td>{r.user.name}<br /><span className="small">{r.user.email}{r.user.role === 'admin' ? ' · admin' : ''}</span></td>
                  <td>{formatDate(r.user.createdAt)}</td>
                  {courses.map(c => <td key={c.id}>{r.completions.filter(x => c.modules.some(m => m.id === x.moduleId)).length} / {c.modules.length}</td>)}
                  <td>{r.attempts}</td>
                  <td>{r.certificateIds.length ? r.certificateIds.map(id => <div key={id}><Link href={`/verify?id=${id}`}>{id}</Link></div>) : '—'}</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </div>
  );
}
