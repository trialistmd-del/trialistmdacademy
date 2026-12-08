import { notFound } from 'next/navigation';
import { getTool } from '@/lib/content';
import ToolForm from '@/components/ToolForm';

export async function generateMetadata({ params }: { params: Promise<{ id: string }> }) {
  return { title: getTool((await params).id)?.title ?? 'Tool' };
}

export default async function ToolPage({ params }: { params: Promise<{ id: string }> }) {
  const tool = getTool((await params).id);
  if (!tool) notFound();
  return (
    <div className="wrap" style={{ paddingTop: 28 }}>
      <div className="panel">
        <p className="kicker">Tool{tool.status === 'preview' ? ' · preview' : ''}</p>
        <h1 style={{ fontSize: 'clamp(30px,4vw,44px)' }}>{tool.title}</h1>
        <p className="lede">{tool.summary}</p>
        <p className="disclaimer" role="note"><strong>Educational content; not regulatory or clinical advice.</strong> Use a qualified statistician for real trial planning.</p>
        <ToolForm engine={tool.engine} inputs={tool.inputs as any} outputs={tool.outputs} />
        {tool.notes.length > 0 && <><h2 style={{ fontSize: 24 }}>Notes</h2><ul>{tool.notes.map(n => <li key={n}>{n}</li>)}</ul></>}
        {tool.references.length > 0 && <><h2 style={{ fontSize: 24 }}>Reference</h2><ul className="refs">{tool.references.map(n => <li key={n}>{n}</li>)}</ul></>}
      </div>
    </div>
  );
}
