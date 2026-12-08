// Production store: PostgreSQL (Supabase or any managed Postgres). Schema in db/schema.sql.
import postgres from 'postgres';
import type {
  Store, User, LoginCode, ModuleProgress, QuizAttempt, Completion, Certificate, ModuleOverride, AnswerRecord, Role, LearnerReportRow,
} from './types';

type Row = Record<string, any>;
const iso = (d: unknown) => (d instanceof Date ? d.toISOString() : d == null ? null : String(d));

const toUser = (r: Row): User => ({ id: r.id, email: r.email, name: r.name, role: r.role, createdAt: iso(r.created_at)! });
const toAttempt = (r: Row): QuizAttempt => ({
  id: r.id, userId: r.user_id, moduleId: r.module_id, startedAt: iso(r.started_at)!, finishedAt: iso(r.finished_at),
  questionIds: r.question_ids ?? [], answers: r.answers ?? {}, score: r.score, passed: r.passed,
});
const toCert = (r: Row): Certificate => ({
  id: r.id, userId: r.user_id, courseId: r.course_id, courseTitle: r.course_title, learnerName: r.learner_name, issuedAt: iso(r.issued_at)!,
});

export class PostgresStore implements Store {
  private sql: postgres.Sql;
  constructor(url: string) {
    // prepare:false keeps this compatible with Supabase's transaction pooler (port 6543).
    this.sql = postgres(url, { max: 5, prepare: false, ssl: url.includes('localhost') ? false : 'require' });
  }

  async getUserByEmail(email: string) { const [r] = await this.sql`select * from users where email = ${email}`; return r ? toUser(r) : null; }
  async getUserById(id: string) { const [r] = await this.sql`select * from users where id = ${id}`; return r ? toUser(r) : null; }
  async createUser(i: { email: string; name: string; role: Role }) {
    const [r] = await this.sql`insert into users (email, name, role) values (${i.email}, ${i.name}, ${i.role}) returning *`;
    return toUser(r);
  }
  async updateUser(id: string, i: { name?: string; role?: Role }) {
    if (i.name !== undefined) await this.sql`update users set name = ${i.name} where id = ${id}`;
    if (i.role !== undefined) await this.sql`update users set role = ${i.role} where id = ${id}`;
  }
  async deleteUser(id: string) {
    const [u] = await this.sql`delete from users where id = ${id} returning email`;
    if (u) await this.sql`delete from login_codes where email = ${u.email}`;
  }

  async saveLoginCode(c: LoginCode) {
    await this.sql`insert into login_codes (email, code_hash, token_hash, pending_name, expires_at, attempts, sent_at)
      values (${c.email}, ${c.codeHash}, ${c.tokenHash}, ${c.pendingName}, ${c.expiresAt}, 0, ${c.sentAt})
      on conflict (email) do update set code_hash = excluded.code_hash, token_hash = excluded.token_hash, pending_name = excluded.pending_name,
        expires_at = excluded.expires_at, attempts = 0, sent_at = excluded.sent_at`;
  }
  async getLoginCode(email: string) {
    const [r] = await this.sql`select * from login_codes where email = ${email}`;
    return r ? { email: r.email, codeHash: r.code_hash, tokenHash: r.token_hash, pendingName: r.pending_name, expiresAt: iso(r.expires_at)!, attempts: r.attempts, sentAt: iso(r.sent_at)! } : null;
  }
  async bumpLoginAttempts(email: string) { await this.sql`update login_codes set attempts = attempts + 1 where email = ${email}`; }
  async deleteLoginCode(email: string) { await this.sql`delete from login_codes where email = ${email}`; }

  async listProgress(userId: string): Promise<ModuleProgress[]> {
    const rows = await this.sql`select * from progress where user_id = ${userId}`;
    return rows.map(r => ({ moduleId: r.module_id, sectionsViewed: r.sections_viewed ?? [], lastSection: r.last_section, updatedAt: iso(r.updated_at)! }));
  }
  async markSection(userId: string, moduleId: string, sectionId: string) {
    await this.sql`insert into progress (user_id, module_id, sections_viewed, last_section)
      values (${userId}, ${moduleId}, ${[sectionId]}, ${sectionId})
      on conflict (user_id, module_id) do update set
        sections_viewed = case when ${sectionId} = any(progress.sections_viewed) then progress.sections_viewed
                               else array_append(progress.sections_viewed, ${sectionId}) end,
        last_section = ${sectionId}, updated_at = now()`;
  }

  async createAttempt(userId: string, moduleId: string, questionIds: string[]) {
    const [r] = await this.sql`insert into quiz_attempts (user_id, module_id, question_ids) values (${userId}, ${moduleId}, ${questionIds}) returning *`;
    return toAttempt(r);
  }
  async getAttempt(id: string) {
    if (!/^[0-9a-f-]{36}$/i.test(id)) return null;
    const [r] = await this.sql`select * from quiz_attempts where id = ${id}`; return r ? toAttempt(r) : null;
  }
  async recordAnswer(attemptId: string, questionId: string, a: AnswerRecord) {
    // First answer wins: an answer cannot be changed after the explanation has been shown.
    await this.sql`update quiz_attempts set answers = answers || ${this.sql.json({ [questionId]: a } as any)}
      where id = ${attemptId} and not (answers ? ${questionId})`;
  }
  async finishAttempt(attemptId: string, score: number, passed: boolean) {
    await this.sql`update quiz_attempts set finished_at = now(), score = ${score}, passed = ${passed} where id = ${attemptId}`;
  }
  async listAttempts(userId: string, moduleId?: string) {
    const rows = moduleId
      ? await this.sql`select * from quiz_attempts where user_id = ${userId} and module_id = ${moduleId} order by started_at desc`
      : await this.sql`select * from quiz_attempts where user_id = ${userId} order by started_at desc`;
    return rows.map(toAttempt);
  }

  async listCompletions(userId: string): Promise<Completion[]> {
    const rows = await this.sql`select * from completions where user_id = ${userId}`;
    return rows.map(r => ({ moduleId: r.module_id, bestScore: r.best_score, passedAt: iso(r.passed_at)! }));
  }
  async upsertCompletion(userId: string, moduleId: string, score: number) {
    await this.sql`insert into completions (user_id, module_id, best_score) values (${userId}, ${moduleId}, ${score})
      on conflict (user_id, module_id) do update set best_score = greatest(completions.best_score, excluded.best_score)`;
  }

  async getCertificateForUser(userId: string, courseId: string) {
    const [r] = await this.sql`select * from certificates where user_id = ${userId} and course_id = ${courseId}`; return r ? toCert(r) : null;
  }
  async createCertificate(c: Certificate) {
    await this.sql`insert into certificates (id, user_id, course_id, course_title, learner_name, issued_at)
      values (${c.id}, ${c.userId}, ${c.courseId}, ${c.courseTitle}, ${c.learnerName}, ${c.issuedAt}) on conflict do nothing`;
  }
  async getCertificate(id: string) { const [r] = await this.sql`select * from certificates where id = ${id}`; return r ? toCert(r) : null; }

  async getOverride(moduleId: string): Promise<ModuleOverride | null> {
    const [r] = await this.sql`select * from module_overrides where module_id = ${moduleId}`;
    return r ? { moduleId: r.module_id, source: r.source, updatedAt: iso(r.updated_at)!, updatedBy: r.updated_by } : null;
  }
  async saveOverride(o: ModuleOverride) {
    await this.sql`insert into module_overrides (module_id, source, updated_by) values (${o.moduleId}, ${o.source}, ${o.updatedBy})
      on conflict (module_id) do update set source = excluded.source, updated_by = excluded.updated_by, updated_at = now()`;
  }
  async deleteOverride(moduleId: string) { await this.sql`delete from module_overrides where module_id = ${moduleId}`; }

  async learnerReport(): Promise<LearnerReportRow[]> {
    const users = (await this.sql`select * from users order by created_at desc`).map(toUser);
    const comps = await this.sql`select * from completions`;
    const atts = await this.sql`select user_id, count(*)::int as n from quiz_attempts group by user_id`;
    const certs = await this.sql`select id, user_id from certificates`;
    return users.map(user => ({
      user,
      completions: comps.filter(c => c.user_id === user.id).map(r => ({ moduleId: r.module_id, bestScore: r.best_score, passedAt: iso(r.passed_at)! })),
      attempts: atts.find(a => a.user_id === user.id)?.n ?? 0,
      certificateIds: certs.filter(c => c.user_id === user.id).map(c => c.id as string),
    }));
  }
}
