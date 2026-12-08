import { requireUser } from '@/lib/auth';
import AccountForms from '@/components/AccountForms';

export const dynamic = 'force-dynamic';
export const metadata = { title: 'Your account and data' };

export default async function Account() {
  const user = await requireUser('/account');
  return (
    <div className="wrap narrow" style={{ paddingTop: 28 }}>
      <div className="panel">
        <p className="kicker">Account</p>
        <h1 style={{ fontSize: 'clamp(30px,4vw,44px)' }}>Your account and data</h1>
        <p>Signed in as <strong>{user.email}</strong>. We hold only your name, email address, reading progress, quiz results and certificate record.</p>
        <AccountForms name={user.name} email={user.email} />
      </div>
    </div>
  );
}
