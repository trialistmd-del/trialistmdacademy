import Link from 'next/link';
import { notFound } from 'next/navigation';
import { requireAdmin } from '@/lib/auth';
import { db } from '@/lib/store';
import { getFileSource, getModule } from '@/lib/content';
import ModuleEditor from '@/components/ModuleEditor';

export const dynamic = 'force-dynamic';
export const metadata = { title: 'Edit module' };

export default async function EditModule({ params }: { params: Promise<{ id: string }> }) {
  await requireAdmin();
  const { id } = await params;
  const mod = await getModule(id);
  const file = getFileSource(id);
  if (!mod || file == null || mod.kind !== 'lesson') notFound();
  const override = await db().getOverride(id);
  return (
    <div className="wrap" style={{ paddingTop: 28 }}>
      <div className="panel">
        <p className="kicker"><Link href="/admin">Admin</Link></p>
        <h1 style={{ fontSize: 'clamp(28px,4vw,40px)' }}>Edit: {mod.title}</h1>
        <p>{override ? `Live version edited by ${override.updatedBy} on ${override.updatedAt.slice(0, 10)}. The file in /content is kept unchanged as the fallback.` : 'Live version comes from the file in /content. Saving here stores an edited version in the database that replaces it on the site.'}</p>
        <p className="disclaimer" role="note">Edits go live immediately after a successful check. Copy important changes back into the repository file so they are version-controlled.</p>
        <ModuleEditor id={id} initial={override?.source ?? file} hasOverride={!!override} fileSource={file} />
      </div>
    </div>
  );
}
