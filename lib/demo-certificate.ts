import type { Certificate } from './store';

/**
 * A sample record so visitors can see what verification shows. The ID can never be issued to a learner:
 * real IDs use only 23456789ABCDEFGHJKMNPQRSTUVWXYZ, and "DEMO" contains an O.
 */
export const DEMO_CERT_ID = 'TMD-DEMO-2026-AB';

export function demoCertificate(courseTitle: string): Certificate {
  return { id: DEMO_CERT_ID, userId: 'demo', courseId: 'demo', courseTitle, learnerName: 'Sample Learner', issuedAt: '2026-12-01T06:30:00.000Z' };
}
