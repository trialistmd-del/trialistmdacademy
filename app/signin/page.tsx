import { redirect } from 'next/navigation';
import { currentUser, safeNext } from '@/lib/auth';
import SignInForm from '@/components/SignInForm';
import SampleQuiz from '@/components/SampleQuiz';
import { getSampleQuiz } from '@/lib/content';

export const dynamic = 'force-dynamic';
export const metadata = { title: 'Sign in' };

export default async function SignIn({ searchParams }: { searchParams: Promise<Record<string, string | undefined>> }) {
  const sp = await searchParams;
  const next = safeNext(sp.next);
  if (await currentUser()) redirect(next);
  return (
    <div className="wrap narrow" style={{ paddingTop: 28 }}>
      <div className="panel">
        <p className="kicker">Join or sign in</p>
        <h1 style={{ fontSize: 'clamp(30px,4vw,44px)' }}>Sign in with your email</h1>
        <p>We email you a one-time code. Your progress, quiz results and certificate are saved to your account.</p>
        <SignInForm next={next} initialError={sp.error} initialEmail={sp.email} />
        <details className="sample-box" open={next.includes('/quiz')}>
          <summary>Not ready to sign in? Try two sample quiz questions first</summary>
          <SampleQuiz {...getSampleQuiz()} headingLevel={2} />
        </details>
      </div>
    </div>
  );
}
