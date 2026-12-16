import { notFound } from 'next/navigation';
import Link from 'next/link';
import { getTool, getToolMenu } from '@/lib/content';
import ToolForm from '@/components/ToolForm';

export async function generateMetadata({ params }: { params: Promise<{ id: string }> }) {
  return { title: getTool((await params).id)?.title ?? 'Tool' };
}

export default async function ToolPage({ params }: { params: Promise<{ id: string }> }) {
  const tool = getTool((await params).id);
  if (!tool) notFound();
  const group = getToolMenu().find(g => g.id === tool.group);
  const related = group?.items.filter(i => i.href !== `/tools/${tool.id}`) ?? [];
  return (
    <div className="wrap" style={{ paddingTop: 28 }}>
      <div className="panel">
        <p className="kicker"><Link href="/tools">Tools</Link>{group ? <> · <Link href={`/tools#${group.id}`}>{group.label}</Link></> : null}{tool.status === 'preview' ? ' · preview' : ''}</p>
        <h1 style={{ fontSize: 'clamp(30px,4vw,44px)' }}>{tool.title}</h1>
        <p className="lede">{tool.summary}</p>
        <p className="disclaimer" role="note"><strong>Educational content; not regulatory or clinical advice.</strong> Use a qualified statistician for real trial planning.</p>
        <ToolForm engine={tool.engine} inputs={tool.inputs as any} outputs={tool.outputs} />
        {tool.notes.length > 0 && <><h2 style={{ fontSize: 24 }}>Notes</h2><ul>{tool.notes.map(n => <li key={n}>{n}</li>)}</ul></>}
        {tool.references.length > 0 && <><h2 style={{ fontSize: 24 }}>{tool.references.length > 1 ? 'References' : 'Reference'}</h2><ul className="refs">{tool.references.map(n => <li key={n}>{n}</li>)}</ul></>}
        {related.length > 0 && <><h2 style={{ fontSize: 24 }}>More in {group!.label}</h2><ul>{related.map(r => <li key={r.href}>{r.href.startsWith('/library/') ? <a href={r.href}>{r.title}</a> : <Link href={r.href}>{r.title}</Link>}</li>)}</ul></>}
      </div>
    </div>
  );
}
