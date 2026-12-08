export const metadata = { title: 'Terms of use' };

export default function Terms() {
  return (
    <div className="wrap narrow" style={{ paddingTop: 28 }}>
      <article className="article">
        <p className="kicker">Terms of use</p>
        <h1 style={{ fontSize: 'clamp(30px,4vw,44px)' }}>Terms of use</h1>
        <p className="small">Last updated 8 December 2026. These terms should be reviewed by a qualified adviser before launch.</p>
        <h2>Educational purpose</h2>
        <p><strong>All content on TrialistMD Academy is educational. It is not regulatory, legal or clinical advice</strong>, and it is not a substitute for current guidance from regulators, your institution or a qualified professional. Regulatory timelines and requirements change; check primary sources before relying on them.</p>
        <h2>Accuracy</h2>
        <p>Content is written from published trials and regulatory sources and reviewed before publication, but errors are possible. Please report anything that looks wrong.</p>
        <h2>Your account</h2>
        <p>Use your own email address and real name. Keep sign-in emails private. Certificates confirm that the named person passed the course quizzes; they are not a professional qualification or licence.</p>
        <h2>Acceptable use</h2>
        <p>Do not attempt to access other learners' data, disrupt the service or share answers in a way that undermines the assessments.</p>
        <h2>Content ownership</h2>
        <p>Course text, diagrams and quizzes belong to TrialistMD. You may use them for your own learning. Please ask before reproducing them elsewhere.</p>
        <h2>Price</h2>
        <p>The course is currently free. If paid features are introduced, they will be described before you are asked to pay.</p>
      </article>
    </div>
  );
}
