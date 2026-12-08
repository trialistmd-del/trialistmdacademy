import { notFound } from 'next/navigation';
import { requireUser } from '@/lib/auth';
import { getModule, getManifest, getCourse, moduleHref, publicQuestions } from '@/lib/content';
import Quiz from '@/components/Quiz';

export const dynamic = 'force-dynamic';
export async function generateMetadata({ params }: { params: Promise<{ id: string }> }) {
  const mod = await getModule((await params).id);
  return { title: mod ? `Quiz: ${mod.title}` : 'Quiz' };
}

export default async function QuizPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  await requireUser(`/modules/${id}/quiz`);
  const mod = await getModule(id);
  const manifest = getManifest();
  if (!mod || manifest.modules.find(m => m.id === id)?.status !== 'published') notFound();
  const published = manifest.modules.filter(m => m.status === 'published' && m.course === mod.course);
  const idx = published.findIndex(m => m.id === id);
  const nextId = published[idx + 1]?.id;
  const next = nextId ? await getModule(nextId) : null;

  return (
    <div className="wrap narrow" style={{ paddingTop: 28 }}>
      <div className="panel">
        <p className="kicker"><a href={moduleHref(mod)}>{mod.title}</a></p>
        <h1 style={{ fontSize: 'clamp(30px,4vw,42px)' }}>Module quiz</h1>
        <p className="disclaimer" role="note"><strong>Educational content; not regulatory or clinical advice.</strong></p>
        <Quiz moduleId={id} moduleTitle={mod.title} moduleHref={moduleHref(mod)} courseTitle={getCourse(mod.course)?.title ?? 'the course'}
          questions={publicQuestions(mod)} passMark={mod.passMark}
          nextModule={next ? { id: next.id, title: next.title, href: moduleHref(next) } : null} />
      </div>
    </div>
  );
}
