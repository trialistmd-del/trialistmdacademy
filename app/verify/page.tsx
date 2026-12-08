import { db } from '@/lib/store';
import { normaliseCertId } from '@/lib/learning';
import { formatDate } from '@/lib/certificate';

export const dynamic = 'force-dynamic';
export const metadata = { title: 'Verify a certificate' };

export default async function Verify({ searchParams }: { searchParams: Promise<{ id?: string }> }) {
  const raw = (await searchParams).id ?? '';
  const id = normaliseCertId(raw).slice(0, 40);
  const cert = id ? await db().getCertificate(id) : null;
  return (
    <div className="wrap narrow" style={{ paddingTop: 28 }}>
      <div className="panel">
        <p className="kicker">Public verification</p>
        <h1 style={{ fontSize: 'clamp(30px,4vw,44px)' }}>Verify a certificate</h1>
        <p>Enter the certificate ID printed on a TrialistMD Academy certificate. Only the learner's name, the course and the completion date are shown.</p>
        <form method="get" action="/verify" className="row" style={{ alignItems: 'flex-end' }}>
          <div style={{ flex: '1 1 260px' }}>
            <label htmlFor="cid">Certificate ID</label>
            <input id="cid" name="id" type="text" defaultValue={raw} placeholder="TMD-XXXX-XXXX-XX" autoComplete="off" spellCheck={false} />
          </div>
          <button className="btn primary" type="submit">Check</button>
        </form>
        <div aria-live="polite" style={{ marginTop: 20 }}>
          {id && (cert ? (
            <div className="success" style={{ padding: 18 }}>
              <p style={{ margin: 0 }}>Valid certificate <strong>{cert.id}</strong></p>
              <dl style={{ margin: '10px 0 0', fontWeight: 500, color: 'var(--choc)' }}>
                <dt style={{ fontWeight: 700 }}>Name</dt><dd style={{ margin: '0 0 6px' }}>{cert.learnerName}</dd>
                <dt style={{ fontWeight: 700 }}>Course</dt><dd style={{ margin: '0 0 6px' }}>{cert.courseTitle}</dd>
                <dt style={{ fontWeight: 700 }}>Completed</dt><dd style={{ margin: 0 }}>{formatDate(cert.issuedAt)}</dd>
              </dl>
            </div>
          ) : (
            <p className="error">No valid certificate has the ID {id}. Check the characters (the ID never uses 0, 1, I, L or O) or contact the holder.</p>
          ))}
        </div>
      </div>
    </div>
  );
}
