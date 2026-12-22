import type { Metadata } from 'next';
import Link from 'next/link';
import './globals.css';
import { Analytics } from '@vercel/analytics/next';
import { currentUser } from '@/lib/auth';
import NavLinks from '@/components/NavLinks';
import { getToolMenu, getManifest } from '@/lib/content';

export const metadata: Metadata = {
  title: { default: 'TrialistMD Academy', template: '%s · TrialistMD Academy' },
  description: 'Clinical trial education: trial designs, oncology and regulatory approval, with quizzes and a certificate.',
};

export default async function RootLayout({ children }: { children: React.ReactNode }) {
  const user = await currentUser();
  const roadmap = getManifest().comingSoon;
  return (
    <html lang="en">
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="" />
        <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Newsreader:opsz,wght@6..72,500;6..72,600&display=swap" rel="stylesheet" />
      </head>
      <body>
        <a className="skip" href="#main">Skip to content</a>
        <div className="nav-wrap">
          <nav className="nav" aria-label="Main">
            <Link className="logo" href="/">TrialistMD <span>Academy</span></Link>
            <NavLinks isAdmin={user?.role === 'admin'} toolMenu={getToolMenu()} />
            <div className="who">
              {user ? (
                <Link className="pill" href="/dashboard">My learning</Link>
              ) : (
                <Link className="pill" href="/signin">Sign in</Link>
              )}
            </div>
          </nav>
        </div>
        <main id="main" tabIndex={-1}>{children}</main>
        <footer className="site">
          <div className="wrap">
            <div>
              <p className="logo" style={{ margin: 0 }}>TrialistMD <span style={{ color: 'var(--orange-ink)' }}>Academy</span></p>
              <p className="small">Educational content; not regulatory or clinical advice. Always check primary sources and current guidance before making decisions.</p>
            </div>
            <div>
              <h2>Learn</h2>
              <Link href="/modules">Modules</Link>
              <a href="/library">Library</a>
              <Link href="/tools">Tools</Link>
              <Link href="/search">Search</Link>
              <Link href="/verify">Verify a certificate</Link>
            </div>
            <div>
              <h2>About</h2>
              <Link href="/privacy">Privacy notice</Link>
              <Link href="/terms">Terms of use</Link>
              <Link href="/account">Your account and data</Link>
            </div>
          </div>
          {roadmap.length > 0 && (
            <p className="wrap small roadmap">On the roadmap: {roadmap.map(r => r.title).join(' · ')}.</p>
          )}
        </footer>
        <Analytics />
      </body>
    </html>
  );
}
