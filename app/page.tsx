import Link from 'next/link';
import { currentUser } from '@/lib/auth';
import { getToolMenu, getSampleQuiz, moduleHref } from '@/lib/content';
import SampleQuiz from '@/components/SampleQuiz';
import { courseStatuses } from '@/lib/learning';
import Progress from '@/components/Progress';

export const dynamic = 'force-dynamic';

function HeroArt() {
  return (
    <svg viewBox="0 0 480 360" role="img" aria-label="Illustration: a randomisation diagram splitting participants into two arms, a survival curve and a checklist">
      <rect x="10" y="10" width="460" height="340" rx="28" fill="#FCE0D0" />
      <g stroke="#493426" strokeWidth="2">
        <circle cx="90" cy="180" r="34" fill="#F3D17C" />
        <path d="M76 180h28M90 166v28" strokeWidth="3" />
        <path d="M124 180 C160 180 160 110 196 110" fill="none" />
        <path d="M124 180 C160 180 160 250 196 250" fill="none" />
        <rect x="196" y="88" width="96" height="44" rx="12" fill="#E4DEFA" />
        <rect x="196" y="228" width="96" height="44" rx="12" fill="#D7EEE0" />
        <rect x="316" y="60" width="140" height="120" rx="16" fill="#FFF8F5" />
        <path d="M332 76 V162 H446" fill="none" />
        <path d="M332 82 H360 V98 H390 V116 H420 V130 H446" stroke="#286D70" strokeWidth="3" fill="none" />
        <path d="M332 82 H350 V112 H378 V138 H410 V150 H446" stroke="#E97832" strokeWidth="3" fill="none" />
        <rect x="316" y="200" width="140" height="120" rx="16" fill="#FFF8F5" />
        <path d="M334 228 l8 8 l14 -16 M334 262 l8 8 l14 -16 M334 296 l8 8 l14 -16" stroke="#286D70" strokeWidth="3" fill="none" />
        <path d="M368 232h70M368 266h70M368 300h50" stroke="#8299A6" strokeWidth="4" strokeLinecap="round" />
      </g>
      <g fontFamily="inherit" fontSize="14" fill="#493426" fontWeight="700">
        <text x="214" y="115">Drug</text><text x="208" y="255">Control</text>
      </g>
    </svg>
  );
}

export default async function Home() {
  const user = await currentUser();
  const courses = await courseStatuses(user?.id ?? null);
  const statuses = courses.flatMap(c => c.modules);
  const passed = statuses.filter(s => s.passed).length;
  const totalModules = statuses.length;
  const toolMenu = getToolMenu();
  const calcCount = toolMenu.reduce((n, g) => n + g.items.length, 0);
  const sample = getSampleQuiz();
  const resume = user ? statuses.find(s => !s.passed && s.sectionsViewed > 0) ?? statuses.find(s => !s.passed) : null;

  return (
    <>
      <section className="hero">
        <div className="wrap">
          <div className="hero-panel">
            <div>
              <p className="kicker">Clinical trial education</p>
              <h1>Understand how trials are designed and how medicines get approved.</h1>
              <p className="lede">Illustrated modules built on real trials, written for doctors, pharmacists and anyone working in clinical development. Each module ends with a quiz, and each course ends with a verifiable certificate.</p>
              <div className="row">
                {user && resume ? (
                  <a className="btn primary" href={`${moduleHref(resume.module)}${resume.lastSection ? `#${resume.lastSection}` : ''}`}>Continue: {resume.module.title}</a>
                ) : user ? (
                  <Link className="btn primary" href="/dashboard">View your certificates</Link>
                ) : (
                  <Link className="btn primary" href="/signin">Join free with your email</Link>
                )}
                <Link className="btn quiet" href="/modules">Browse modules</Link>
              </div>
              {user && <div style={{ marginTop: 22, maxWidth: 420 }}><Progress label="Your progress" percent={totalModules ? (passed / totalModules) * 100 : 0} detail={`${passed} of ${totalModules} quizzes passed`} /></div>}
            </div>
            <HeroArt />
          </div>
        </div>
      </section>

      <section className="block" aria-labelledby="course-h">
        <div className="wrap">
          <p className="kicker">Courses</p>
          <h2 id="course-h">{['One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven'][courses.length - 1] ?? courses.length} courses, {totalModules} modules</h2>
          <p className="lede">Start with the short foundations course, then go deep with the reference series. Every module has a quiz; every course has its own certificate.</p>
          <div className="grid two">
            {courses.map(c => (
              <a key={c.course.id} className={`card a-${c.course.accent}`} href={`/modules#${c.course.id}`} style={{ textDecoration: 'none' }}>
                <span className="tag">{c.modules.length} modules · {c.modules.reduce((n, s) => n + s.module.minutes, 0)} min</span>
                <h3>{c.course.title}</h3>
                <p>{c.course.description}</p>
                {user && <Progress label="Course progress" percent={c.progress.percent} detail={`${c.progress.passed} of ${c.progress.total} passed`} />}
              </a>
            ))}
          </div>
        </div>
      </section>

      <section className="block" aria-labelledby="how-h">
        <div className="wrap">
          <p className="kicker">How it works</p>
          <h2 id="how-h">Read, check, certify</h2>
          <div className="grid">
            <div className="card a-mint"><h3>1. Read</h3><p>Short sections with diagrams and real trial examples. Tap any dotted term for a plain-language definition. Your place is saved as you go.</p></div>
            <div className="card a-gold"><h3>2. Check</h3><p>Each module ends with 5 to 10 questions. You see the answer and a one-line explanation after each one. Pass mark 70%; retake as often as you like.</p></div>
            <div className="card a-sage"><h3>3. Certify</h3><p>Pass every module to receive a PDF certificate by email, with a unique ID anyone can check on the verification page.</p></div>
          </div>
        </div>
      </section>

      {!user && (
        <section className="block" id="try" aria-label="Sample quiz">
          <div className="wrap narrow">
            <div className="panel" style={{ background: '#FBEBC0' }}>
              <SampleQuiz title={sample.title} note={sample.note} questions={sample.questions} signInHref="/signin" />
            </div>
          </div>
        </section>
      )}

      <section className="block" aria-labelledby="tools-h">
        <div className="wrap">
          <p className="kicker">Tools</p>
          <h2 id="tools-h">{calcCount} calculators for planning and reading trials</h2>
          <p className="lede">Sample size, first-in-human dosing, pharmacokinetics, phase 2 designs, safety, effect sizes, interim analyses and trial operations. Each one shows its formula and sources.</p>
          <div className="grid">
            {toolMenu.map(g => (
              <a key={g.id} className={`card ${g.id === 'library' ? 'a-lav' : 'a-mint'}`} href={`/tools#${g.id}`} style={{ textDecoration: 'none' }}>
                <span className="tag">{g.items.length} {g.items.length === 1 ? 'calculator' : 'calculators'}</span>
                <h3>{g.label}</h3>
                <p>{g.blurb}</p>
              </a>
            ))}
          </div>
          <div className="row" style={{ marginTop: 18 }}>
            <Link className="btn primary" href="/tools">All calculators</Link>
            <Link className="btn quiet" href="/search">Search modules and calculators</Link>
          </div>
        </div>
      </section>
    </>
  );
}
