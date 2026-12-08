export const metadata = { title: 'Privacy notice' };

export default function Privacy() {
  const contact = process.env.NEXT_PUBLIC_CONTACT_EMAIL || 'privacy@trialistmd.com';
  return (
    <div className="wrap narrow" style={{ paddingTop: 28 }}>
      <article className="article">
        <p className="kicker">Privacy notice</p>
        <h1 style={{ fontSize: 'clamp(30px,4vw,44px)' }}>How TrialistMD Academy uses your data</h1>
        <p className="small">Last updated 8 December 2026. This notice should be reviewed by a qualified adviser before launch.</p>
        <h2>What we collect</h2>
        <ul>
          <li>Your <strong>name</strong>, to address you and print on your certificate.</li>
          <li>Your <strong>email address</strong>, to sign you in and send your certificate.</li>
          <li>Your <strong>reading progress</strong> (which sections you have viewed) and <strong>quiz results</strong> (answers, scores and dates).</li>
          <li>Your <strong>certificate record</strong>: name, course, completion date and certificate ID.</li>
        </ul>
        <p>We do not ask for, and you should not enter, any health information. We do not use advertising or tracking cookies. One essential cookie keeps you signed in.</p>
        <h2>Why we use it</h2>
        <p>To provide the course you signed up for: sign-in, saving your progress, scoring quizzes and issuing and verifying certificates. Our legal basis is performing the service you requested.</p>
        <h2>Who can see it</h2>
        <p>Course administrators can see learners' names, emails, progress and scores to run the course. Anyone who has your certificate ID can see your name, the course and the completion date on the verification page. Our hosting, database and email providers process data on our behalf. We do not sell your data.</p>
        <h2>How long we keep it</h2>
        <p>Until you delete your account. Unused sign-in codes expire after 15 minutes.</p>
        <h2>Your rights</h2>
        <p>You can see your progress on the dashboard, correct your name on the account page and delete your account and all associated data at any time from the <a href="/account">account page</a>. For any other request, including a copy of your data, write to <a href={`mailto:${contact}`}>{contact}</a>.</p>
      </article>
    </div>
  );
}
