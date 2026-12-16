import Link from 'next/link';
import { notFound, redirect } from 'next/navigation';
import { currentUser } from '@/lib/auth';
import { getModule, categoryOf, figureHtml, getManifest } from '@/lib/content';
import { db } from '@/lib/store';
import ReaderEnhancer from '@/components/ReaderEnhancer';

export const dynamic = 'force-dynamic';

export async function generateMetadata({ params }: { params: Promise<{ id: string }> }) {
  const mod = await getModule((await params).id);
  return { title: mod?.title ?? 'Module' };
}

export default async function ModulePage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const mod = await getModule(id);
  const entry = getManifest().modules.find(m => m.id === id);
  if (!mod || entry?.status !== 'published') notFound();
  if (mod.kind === 'library' && mod.page) redirect(mod.page);
  const user = await currentUser();
  const progress = user ? (await db().listProgress(user.id)).find(p => p.moduleId === id) : undefined;
  const completion = user ? (await db().listCompletions(user.id)).find(c => c.moduleId === id) : undefined;
  const valid = new Set(mod.sections.map(s => s.id));
  const viewed = (progress?.sectionsViewed ?? []).filter(s => valid.has(s));
  const cat = categoryOf(mod.category);
  const illustration = mod.illustration ? figureHtml(mod.illustration) : null;
  const pct = Math.round((viewed.length / mod.sections.length) * 100);

  return (
    <div className="wrap">
      <div className="reader">
        <article className="article" aria-labelledby="module-title">
          {illustration && <div className="illustration" dangerouslySetInnerHTML={{ __html: illustration.replace(/^<figure[^>]*>|<\/figure>$/g, '') }} />}
          <div className="meta">
            <span className={`tag a-${cat.accent}`}>{cat.label}</span>
            <span>{mod.minutes} min read</span>
            <span>{mod.sections.length} sections</span>
            {mod.updated && <span>Updated {mod.updated}</span>}
          </div>
          <h1 id="module-title">{mod.title}</h1>
          <p className="lede">{mod.summary}</p>
          <p className="disclaimer" role="note"><strong>Educational content; not regulatory or clinical advice.</strong> Figures are drawn from the cited publications and regulatory sources; check current guidance before acting on them.</p>
          {!user && <p className="disclaimer" role="note" style={{ background: 'var(--mint)' }}><Link href={`/signin?next=/modules/${id}`}>Sign in with your email</Link> to save your place, take the quiz and earn the certificate. Not ready yet? <Link href="/#try">Try two sample questions</Link>.</p>}
          {progress?.lastSection && valid.has(progress.lastSection) && !completion && (
            <p><Link className="btn soft" href={`#${progress.lastSection}`}>Resume where you stopped</Link></p>
          )}
          <div className="objectives">
            <h2>By the end of this module you should be able to</h2>
            <ul>{mod.objectives.map(o => <li key={o}>{o}</li>)}</ul>
          </div>

          {mod.sections.map((s, i) => (
            <section key={s.id} id={s.id} aria-labelledby={`h-${s.id}`}>
              <h2 id={`h-${s.id}`}>{i + 1}. {s.title}</h2>
              <div dangerouslySetInnerHTML={{ __html: s.html }} />
            </section>
          ))}

          <section id="module-end" aria-labelledby="h-end" className="panel" style={{ background: '#FBEBC0', marginTop: 32 }}>
            <h2 id="h-end" style={{ marginTop: 0 }}>Check your understanding</h2>
            <p>{mod.quiz.length} questions · pass mark {mod.passMark}% · you can retake the quiz.</p>
            {completion ? <p className="success">You passed this module with {completion.bestScore}%.</p> : null}
            <div className="row">
              <Link className="btn primary" href={`/modules/${id}/quiz`}>{completion ? 'Retake the quiz' : user ? 'Start the quiz' : 'Sign in and start the quiz'}</Link>
              {!user && <Link className="btn quiet" href="/#try">Try a 2-question sample first</Link>}
            </div>
          </section>

          {mod.references.length > 0 && (
            <section aria-labelledby="h-refs" className="refs">
              <h2 id="h-refs">Sources</h2>
              <ol>{mod.references.map(r => <li key={r}>{r}</li>)}</ol>
            </section>
          )}
        </article>

        <aside className="toc" aria-label="In this module">
          <strong>In this module</strong>
          {user && (
            <div className="progress">
              <div className="label"><span>Sections read</span><span data-reading-label>{viewed.length} of {mod.sections.length}</span></div>
              <div className="bar" data-reading-bar role="progressbar" aria-label="Sections read" aria-valuemin={0} aria-valuemax={100} aria-valuenow={pct} aria-valuetext={`${viewed.length} of ${mod.sections.length} sections read`}><span style={{ width: `${pct}%` }} /></div>
            </div>
          )}
          <ol>
            {mod.sections.map((s, i) => (
              <li key={s.id}><a href={`#${s.id}`} data-section={s.id}><span className="tick" aria-hidden="true">{viewed.includes(s.id) ? '✓' : ''}</span>{i + 1}. {s.title}<span className="visually-hidden">{viewed.includes(s.id) ? ' (read)' : ''}</span></a></li>
            ))}
            <li><a href="#module-end"><span className="tick" aria-hidden="true">{completion ? '✓' : ''}</span>Quiz</a></li>
          </ol>
        </aside>
      </div>
      <ReaderEnhancer moduleId={id} signedIn={!!user} initiallyViewed={viewed} />
    </div>
  );
}
