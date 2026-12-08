import Link from 'next/link';
export default function NotFound() {
  return (
    <div className="wrap narrow" style={{ paddingTop: 28 }}>
      <div className="panel"><h1 style={{ fontSize: 40 }}>Page not found</h1><p>That page does not exist or has moved.</p><Link className="btn primary" href="/modules">Browse modules</Link></div>
    </div>
  );
}
