import Link from 'next/link';
import { getToolMenu, getTools, getManifest } from '@/lib/content';

export const metadata = { title: 'Tools' };

export default function Tools() {
  const groups = getToolMenu();
  const summaries = Object.fromEntries(getTools().map(t => [`/tools/${t.id}`, t.summary]));
  const soon = getManifest().comingSoon.filter(c => c.kind === 'tool');
  const count = groups.reduce((n, g) => n + g.items.length, 0);
  return (
    <div className="wrap" style={{ paddingTop: 28 }}>
      <div className="panel">
        <p className="kicker">Tools</p>
        <h1 style={{ fontSize: 'clamp(30px,4vw,44px)' }}>Calculators</h1>
        <p className="lede">{count} calculators for planning, running and reading clinical trials, arranged by task. They are for planning and teaching, and are not part of the certificate.</p>
        <nav className="row" aria-label="Tool categories" style={{ marginTop: 12 }}>
          {groups.map(g => <a key={g.id} className="btn soft" href={`#${g.id}`}>{g.label} · {g.items.length}</a>)}
        </nav>
      </div>
      {groups.map(g => (
        <section key={g.id} id={g.id} className="block" aria-labelledby={`h-${g.id}`} style={{ marginTop: 28 }}>
          <h2 id={`h-${g.id}`}>{g.label}</h2>
          <p>{g.blurb}</p>
          <div className="grid" style={{ marginTop: 12 }}>
            {g.items.map(it => (
              <article key={it.href} className={`card ${g.id === 'library' ? 'a-lav' : 'a-mint'}`}>
                <span className="tag">{g.id === 'library' ? 'In the library' : `Tool${it.preview ? ' · preview' : ''}`}</span>
                <h3>{it.href.startsWith('/library/') ? <a href={it.href}>{it.title}</a> : <Link href={it.href}>{it.title}</Link>}</h3>
                {summaries[it.href] && <p>{summaries[it.href]}</p>}
              </article>
            ))}
          </div>
        </section>
      ))}
      {soon.length > 0 && <div className="grid" style={{ marginTop: 20 }}>{soon.map(c => <article key={c.title} className="card soon"><span className="tag">Coming soon</span><h3>{c.title}</h3><p>{c.blurb}</p></article>)}</div>}
    </div>
  );
}
