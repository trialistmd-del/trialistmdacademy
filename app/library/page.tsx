import fs from 'node:fs';
import path from 'node:path';
import Link from 'next/link';
import { getManifest } from '@/lib/content';
import { numberWord } from '@/lib/words';

export const metadata = { title: 'Library' };

interface LibItem { n: number; title: string; covers: string; href: string }
interface Lib { id: string; title: string; accent: string; kind: string; blurb: string; index: string; unit: string; items: LibItem[] }

// Full reference libraries. The pages themselves are static files in public/library/<id>/.
function getLibrary(): Lib[] {
  return JSON.parse(fs.readFileSync(path.join(process.cwd(), 'content', 'library.json'), 'utf8'));
}

export default function LibraryPage() {
  const libs = getLibrary();
  const manifest = getManifest();
  const published = manifest.modules.filter(m => m.status === 'published');
  const inSeries = libs.reduce((n, l) => n + l.items.length, 0);
  const lessonCourses = manifest.courses.filter(c => published.some(m => m.course === c.id && m.kind === 'lesson'));
  const lessonModules = published.filter(m => m.kind === 'lesson').length;
  return (
    <div className="wrap">
      <section className="block" aria-labelledby="lib-h">
        <p className="kicker">Reference library</p>
        <h1 id="lib-h">Trial designs, regulatory pathways and trial charts, explained</h1>
        <p className="lede">{numberWord(libs.length, true)} reference series, {inSeries} modules in all, with interactive calculators, trial schematics, real-trial fact sheets and annotated charts. Free to read; no sign-in needed.</p>
        <p>Each series is also a course. Together with {lessonCourses.length === 1 ? `the ${lessonCourses[0].title} course (${lessonModules} modules)` : `${lessonCourses.length} short courses (${lessonModules} modules)`}, that makes {manifest.courses.length} courses and {published.length} modules. Every module has a quiz and every course has a certificate; sign in and take them from <Link href="/modules">Modules</Link>.</p>
        <p className="disclaimer" role="note"><strong>Educational content; not regulatory or clinical advice.</strong> Figures were checked against primary publications and regulator pages in December 2026; check current guidance before acting on them.</p>
        <nav aria-label="Series" className="row" style={{ marginTop: 8 }}>
          {libs.map(l => <a key={l.id} className="btn quiet" href={`#${l.id}`}>{l.title}</a>)}
        </nav>
      </section>

      {libs.map(l => (
        <section key={l.id} id={l.id} className="block" aria-labelledby={`h-${l.id}`}>
          <div className={`card a-${l.accent}`} style={{ padding: 28 }}>
            <span className="tag">{l.kind} · {l.items.length} {l.unit.toLowerCase()}s</span>
            <h2 id={`h-${l.id}`} style={{ margin: '4px 0 0' }}>{l.title}</h2>
            <p style={{ fontSize: 16, maxWidth: '70ch' }}>{l.blurb}</p>
            <div className="foot"><a className="btn primary" href={l.index}>Open the series</a></div>
            <ol className="lib-list">
              {l.items.map(it => (
                <li key={it.href}>
                  <a href={it.href}>
                    <span className="n" aria-hidden="true">{it.n}</span>
                    <span><strong>{it.title}</strong><span className="covers">{it.covers}</span></span>
                  </a>
                </li>
              ))}
            </ol>
          </div>
        </section>
      ))}
    </div>
  );
}
