import Link from 'next/link';
import { getTools, getManifest, categoryOf } from '@/lib/content';

export const metadata = { title: 'Tools' };

export default function Tools() {
  const tools = getTools();
  const soon = getManifest().comingSoon.filter(c => c.kind === 'tool');
  return (
    <div className="wrap" style={{ paddingTop: 28 }}>
      <div className="panel"><p className="kicker">Tools</p><h1 style={{ fontSize: 'clamp(30px,4vw,44px)' }}>Calculators</h1><p className="lede">Interactive tools for planning and teaching. They are not part of the certificate.</p></div>
      <div className="grid" style={{ marginTop: 20 }}>
        {tools.map(t => (
          <article key={t.id} className={`card a-${categoryOf(t.category).accent}`}>
            <span className="tag">Tool{t.status === 'preview' ? ' · preview' : ''}</span>
            <h3><Link href={`/tools/${t.id}`}>{t.title}</Link></h3>
            <p>{t.summary}</p>
          </article>
        ))}
        {soon.map(c => <article key={c.title} className="card soon"><span className="tag">Coming soon</span><h3>{c.title}</h3><p>{c.blurb}</p></article>)}
      </div>
    </div>
  );
}
