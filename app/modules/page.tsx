import Link from 'next/link';
import { currentUser } from '@/lib/auth';
import { courseStatuses } from '@/lib/learning';
import { db } from '@/lib/store';
import ModuleCard from '@/components/ModuleCard';
import Progress from '@/components/Progress';

export const dynamic = 'force-dynamic';
export const metadata = { title: 'Modules' };

const SERIES_INDEX: Record<string, string> = {
  'oncology-design-library': '/library/oncology/index.html',
  'non-oncology-design-library': '/library/non-oncology/index.html',
  'regulatory-approval-pathways': '/library/regulatory/index.html',
  'reading-trial-charts': '/library/charts/index.html',
  'more-trial-designs': '/library/designs/index.html',
};

export default async function ModulesPage() {
  const user = await currentUser();
  const courses = await courseStatuses(user?.id ?? null);
  const certs = user ? await Promise.all(courses.map(c => db().getCertificateForUser(user.id, c.course.id))) : [];
  const total = courses.reduce((n, c) => n + c.modules.length, 0);
  return (
    <div className="wrap" style={{ paddingTop: 28 }}>
      <div className="panel">
        <p className="kicker">Courses</p>
        <h1>Learn trial design and regulatory approval</h1>
        <p className="lede">{courses.length} courses, {total} modules. Each module ends with a quiz; pass every quiz in a course to earn that course&apos;s certificate.</p>
        <nav className="course-jump" aria-label="Courses">
          {courses.map(c => <a key={c.course.id} className={`btn soft a-${c.course.accent}`} href={`#${c.course.id}`}>{c.course.short} · {c.modules.length}</a>)}
        </nav>
      </div>

      {courses.map((c, ci) => (
        <section key={c.course.id} id={c.course.id} className="course" aria-labelledby={`h-${c.course.id}`}>
          <div className={`panel course-head a-${c.course.accent}`}>
            <p className="kicker">Course {ci + 1}</p>
            <h2 id={`h-${c.course.id}`} style={{ margin: 0 }}>{c.course.title}</h2>
            <p className="lede" style={{ margin: 0 }}>{c.course.description}</p>
            <div className="course-meta"><span>{c.modules.length} modules</span><span>{c.modules.reduce((n, s) => n + s.module.minutes, 0)} min of reading</span><span>Certificate on completion</span></div>
            {user && <div style={{ maxWidth: 480 }}><Progress label="Course progress" percent={c.progress.percent} detail={`${c.progress.passed} of ${c.progress.total} quizzes passed`} /></div>}
            <div className="row">
              {certs[ci] && <Link className="btn primary" href={`/verify?id=${certs[ci]!.id}`}>Certificate earned · {certs[ci]!.id}</Link>}
              {SERIES_INDEX[c.course.id] && <a className="btn quiet" href={SERIES_INDEX[c.course.id]}>Read as a series</a>}
            </div>
          </div>
          <div className="grid" style={{ marginTop: 16 }}>
            {c.modules.map((s, i) => <ModuleCard key={s.module.id} s={s} index={i} signedIn={!!user} />)}
          </div>
        </section>
      ))}
    </div>
  );
}
