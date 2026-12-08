// Development store: a single JSON file under .data/. Not for production (no concurrency control across processes).
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import type {
  Store, User, LoginCode, ModuleProgress, QuizAttempt, Completion, Certificate, ModuleOverride, AnswerRecord, Role,
} from './types';

interface Db {
  users: User[];
  loginCodes: LoginCode[];
  progress: (ModuleProgress & { userId: string })[];
  attempts: QuizAttempt[];
  completions: (Completion & { userId: string })[];
  certificates: Certificate[];
  overrides: ModuleOverride[];
}

const FILE = path.join(process.cwd(), '.data', 'dev-db.json');
const empty = (): Db => ({ users: [], loginCodes: [], progress: [], attempts: [], completions: [], certificates: [], overrides: [] });

function load(): Db {
  try { return { ...empty(), ...JSON.parse(fs.readFileSync(FILE, 'utf8')) }; } catch { return empty(); }
}
function save(db: Db) {
  fs.mkdirSync(path.dirname(FILE), { recursive: true });
  const tmp = FILE + '.tmp';
  fs.writeFileSync(tmp, JSON.stringify(db, null, 2));
  fs.renameSync(tmp, FILE);
}
function tx<T>(fn: (db: Db) => T): T { const db = load(); const r = fn(db); save(db); return r; }
const now = () => new Date().toISOString();

export class JsonStore implements Store {
  async getUserByEmail(email: string) { return load().users.find(u => u.email === email) ?? null; }
  async getUserById(id: string) { return load().users.find(u => u.id === id) ?? null; }
  async createUser(input: { email: string; name: string; role: Role }) {
    return tx(db => { const u: User = { id: crypto.randomUUID(), createdAt: now(), ...input }; db.users.push(u); return u; });
  }
  async updateUser(id: string, input: { name?: string; role?: Role }) {
    tx(db => { const u = db.users.find(x => x.id === id); if (u) Object.assign(u, input); });
  }
  async deleteUser(id: string) {
    tx(db => {
      const email = db.users.find(u => u.id === id)?.email;
      db.users = db.users.filter(u => u.id !== id);
      db.progress = db.progress.filter(p => p.userId !== id);
      db.attempts = db.attempts.filter(a => a.userId !== id);
      db.completions = db.completions.filter(c => c.userId !== id);
      db.certificates = db.certificates.filter(c => c.userId !== id);
      if (email) db.loginCodes = db.loginCodes.filter(c => c.email !== email);
    });
  }

  async saveLoginCode(code: LoginCode) { tx(db => { db.loginCodes = db.loginCodes.filter(c => c.email !== code.email); db.loginCodes.push(code); }); }
  async getLoginCode(email: string) { return load().loginCodes.find(c => c.email === email) ?? null; }
  async bumpLoginAttempts(email: string) { tx(db => { const c = db.loginCodes.find(x => x.email === email); if (c) c.attempts++; }); }
  async deleteLoginCode(email: string) { tx(db => { db.loginCodes = db.loginCodes.filter(c => c.email !== email); }); }

  async listProgress(userId: string) {
    return load().progress.filter(p => p.userId === userId).map(({ userId: _u, ...p }) => p);
  }
  async markSection(userId: string, moduleId: string, sectionId: string) {
    tx(db => {
      let p = db.progress.find(x => x.userId === userId && x.moduleId === moduleId);
      if (!p) { p = { userId, moduleId, sectionsViewed: [], lastSection: null, updatedAt: now() }; db.progress.push(p); }
      if (!p.sectionsViewed.includes(sectionId)) p.sectionsViewed.push(sectionId);
      p.lastSection = sectionId; p.updatedAt = now();
    });
  }

  async createAttempt(userId: string, moduleId: string, questionIds: string[]) {
    return tx(db => {
      const a: QuizAttempt = { id: crypto.randomUUID(), userId, moduleId, startedAt: now(), finishedAt: null, questionIds, answers: {}, score: null, passed: null };
      db.attempts.push(a); return a;
    });
  }
  async getAttempt(id: string) { return load().attempts.find(a => a.id === id) ?? null; }
  async recordAnswer(attemptId: string, questionId: string, answer: AnswerRecord) {
    tx(db => { const a = db.attempts.find(x => x.id === attemptId); if (a && !a.answers[questionId]) a.answers[questionId] = answer; });
  }
  async finishAttempt(attemptId: string, score: number, passed: boolean) {
    tx(db => { const a = db.attempts.find(x => x.id === attemptId); if (a) { a.finishedAt = now(); a.score = score; a.passed = passed; } });
  }
  async listAttempts(userId: string, moduleId?: string) {
    return load().attempts.filter(a => a.userId === userId && (!moduleId || a.moduleId === moduleId))
      .sort((a, b) => b.startedAt.localeCompare(a.startedAt));
  }

  async listCompletions(userId: string) {
    return load().completions.filter(c => c.userId === userId).map(({ userId: _u, ...c }) => c);
  }
  async upsertCompletion(userId: string, moduleId: string, score: number) {
    tx(db => {
      const c = db.completions.find(x => x.userId === userId && x.moduleId === moduleId);
      if (c) c.bestScore = Math.max(c.bestScore, score);
      else db.completions.push({ userId, moduleId, bestScore: score, passedAt: now() });
    });
  }

  async getCertificateForUser(userId: string, courseId: string) {
    return load().certificates.find(c => c.userId === userId && c.courseId === courseId) ?? null;
  }
  async createCertificate(cert: Certificate) { tx(db => { db.certificates.push(cert); }); }
  async getCertificate(id: string) { return load().certificates.find(c => c.id === id) ?? null; }

  async getOverride(moduleId: string) { return load().overrides.find(o => o.moduleId === moduleId) ?? null; }
  async saveOverride(o: ModuleOverride) { tx(db => { db.overrides = db.overrides.filter(x => x.moduleId !== o.moduleId); db.overrides.push(o); }); }
  async deleteOverride(moduleId: string) { tx(db => { db.overrides = db.overrides.filter(x => x.moduleId !== moduleId); }); }

  async learnerReport() {
    const db = load();
    return db.users.map(user => ({
      user,
      completions: db.completions.filter(c => c.userId === user.id).map(({ userId: _u, ...c }) => c),
      attempts: db.attempts.filter(a => a.userId === user.id).length,
      certificateIds: db.certificates.filter(c => c.userId === user.id).map(c => c.id),
    }));
  }
}
