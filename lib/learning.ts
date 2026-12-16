import 'server-only';
import crypto from 'node:crypto';
import { db, type User, type Certificate } from './store';
import { getCourse, getCourses, getModule, getPublishedModules, correctIndex, moduleHref, type Module } from './content';
import { reviewLink } from './remediation';
import { renderCertificatePdf } from './certificate';
import { sendCertificateEmail } from './email';
import { siteUrl } from './auth';

export interface ModuleStatus {
  module: Module;
  sectionsViewed: number;
  totalSections: number;
  lastSection: string | null;
  passed: boolean;
  bestScore: number | null;
  attempts: number;
  percent: number; // reading + quiz, 0-100
}

/** Status of every published module, or of one course's modules when courseId is given. */
export async function moduleStatuses(userId: string | null, courseId?: string): Promise<ModuleStatus[]> {
  const modules = (await getPublishedModules()).filter(m => !courseId || m.course === courseId);
  const [progress, completions, attempts] = userId
    ? await Promise.all([db().listProgress(userId), db().listCompletions(userId), db().listAttempts(userId)])
    : [[], [], []];
  return modules.map(module => {
    const p = progress.find(x => x.moduleId === module.id);
    const c = completions.find(x => x.moduleId === module.id);
    const valid = new Set(module.sections.map(s => s.id));
    const viewed = (p?.sectionsViewed ?? []).filter(s => valid.has(s)).length;
    const total = module.sections.length;
    const passed = !!c;
    return {
      module, sectionsViewed: viewed, totalSections: total, lastSection: p?.lastSection ?? null,
      passed, bestScore: c?.bestScore ?? null,
      attempts: attempts.filter(a => a.moduleId === module.id && a.finishedAt).length,
      percent: Math.round(((viewed + (passed ? 1 : 0)) / (total + 1)) * 100),
    };
  });
}

export function courseProgress(statuses: ModuleStatus[]) {
  const required = statuses.filter(s => s.module.required);
  const passed = required.filter(s => s.passed).length;
  return { passed, total: required.length, percent: required.length ? Math.round((passed / required.length) * 100) : 0, complete: required.length > 0 && passed === required.length };
}

// ---------- quiz ----------

export async function startAttempt(user: User, moduleId: string) {
  const mod = await getModule(moduleId);
  if (!mod) throw new Error('Module not found');
  return db().createAttempt(user.id, moduleId, mod.quiz.map(q => q.id));
}

export async function answerQuestion(user: User, attemptId: string, questionId: string, choice: number) {
  const attempt = await db().getAttempt(attemptId);
  if (!attempt || attempt.userId !== user.id || attempt.finishedAt) throw new Error('This attempt is not open.');
  const mod = await getModule(attempt.moduleId);
  const q = mod?.quiz.find(x => x.id === questionId);
  if (!mod || !q || !attempt.questionIds.includes(questionId)) throw new Error('Question not found.');
  const right = correctIndex(q);
  const prior = attempt.answers[questionId];
  const record = prior ?? { choice, correct: choice === right };
  if (!prior) await db().recordAnswer(attemptId, questionId, record);
  const review = record.correct ? null : reviewLink(q, mod.sections, moduleHref(mod));
  return { correct: record.correct, choice: record.choice, answer: right, explanation: q.explanation, review };
}

export async function finishAttempt(user: User, attemptId: string) {
  const attempt = await db().getAttempt(attemptId);
  if (!attempt || attempt.userId !== user.id) throw new Error('Attempt not found.');
  const mod = await getModule(attempt.moduleId);
  if (!mod) throw new Error('Module not found.');
  if (attempt.finishedAt) return { score: attempt.score!, passed: !!attempt.passed, passMark: mod.passMark, certificate: null };
  const total = attempt.questionIds.length;
  const right = attempt.questionIds.filter(id => attempt.answers[id]?.correct).length;
  const score = total ? Math.round((right / total) * 100) : 0;
  const passed = score >= mod.passMark;
  await db().finishAttempt(attemptId, score, passed);
  if (passed) await db().upsertCompletion(user.id, mod.id, score);
  const certificate = passed ? await maybeIssueCertificate(user, mod.course) : null;
  return { score, passed, passMark: mod.passMark, right, total, certificate };
}

// ---------- certificate ----------

const ALPHABET = '23456789ABCDEFGHJKMNPQRSTUVWXYZ'; // no 0/O, 1/I/L
function newCertificateId() {
  const bytes = crypto.randomBytes(10);
  const chars = [...bytes].map(b => ALPHABET[b % ALPHABET.length]).join('');
  return `TMD-${chars.slice(0, 4)}-${chars.slice(4, 8)}-${chars.slice(8)}`;
}
export const normaliseCertId = (s: string) => s.trim().toUpperCase().replace(/\s+/g, '');

export async function maybeIssueCertificate(user: User, courseId: string): Promise<Certificate | null> {
  const course = getCourse(courseId);
  if (!course) return null;
  const existing = await db().getCertificateForUser(user.id, course.id);
  if (existing) return existing;
  const statuses = await moduleStatuses(user.id, course.id);
  if (!courseProgress(statuses).complete) return null;
  const cert: Certificate = {
    id: newCertificateId(), userId: user.id, courseId: course.id, courseTitle: course.certificateTitle,
    learnerName: user.name, issuedAt: new Date().toISOString(),
  };
  await db().createCertificate(cert);
  const saved = (await db().getCertificateForUser(user.id, course.id)) ?? cert; // another request may have issued first
  if (saved.id === cert.id) {
    try {
      const pdf = await renderCertificatePdf(saved);
      await sendCertificateEmail(user.email, user.name, saved.id, `${siteUrl()}/verify?id=${saved.id}`, Buffer.from(pdf));
    } catch (e) { console.error('Certificate email failed', e); } // the learner can still download it from the dashboard
  }
  return saved;
}

export interface CourseStatus {
  course: ReturnType<typeof getCourses>[number];
  modules: ModuleStatus[];
  progress: ReturnType<typeof courseProgress>;
}

/** Every course with its modules and progress, in manifest order. */
export async function courseStatuses(userId: string | null): Promise<CourseStatus[]> {
  const all = await moduleStatuses(userId);
  return getCourses().map(course => {
    const modules = all.filter(s => s.module.course === course.id);
    return { course, modules, progress: courseProgress(modules) };
  }).filter(c => c.modules.length > 0);
}
