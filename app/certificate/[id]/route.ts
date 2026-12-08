import { currentUser } from '@/lib/auth';
import { db } from '@/lib/store';
import { renderCertificatePdf } from '@/lib/certificate';
import { normaliseCertId } from '@/lib/learning';

// The PDF is available to its owner (and admins). Anyone can check validity on /verify.
export async function GET(_req: Request, { params }: { params: Promise<{ id: string }> }) {
  const id = normaliseCertId((await params).id);
  const user = await currentUser();
  if (!user) return new Response('Please sign in to download your certificate.', { status: 401 });
  const cert = await db().getCertificate(id);
  if (!cert || (cert.userId !== user.id && user.role !== 'admin')) return new Response('Certificate not found.', { status: 404 });
  const pdf = await renderCertificatePdf(cert);
  return new Response(Buffer.from(pdf), {
    headers: {
      'content-type': 'application/pdf',
      'content-disposition': `attachment; filename="TrialistMD-Academy-certificate-${cert.id}.pdf"`,
      'cache-control': 'private, no-store',
    },
  });
}
