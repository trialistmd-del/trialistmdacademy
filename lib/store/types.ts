// Storage contract. Two implementations: Postgres (production) and a local JSON file (development).

export type Role = 'learner' | 'admin';

export interface User {
  id: string;
  email: string;
  name: string;
  role: Role;
  createdAt: string;
}

export interface LoginCode {
  email: string;
  codeHash: string;
  tokenHash: string;
  pendingName: string | null;
  expiresAt: string;
  attempts: number;
  sentAt: string;
}

export interface ModuleProgress {
  moduleId: string;
  sectionsViewed: string[];
  lastSection: string | null;
  updatedAt: string;
}

export interface AnswerRecord {
  choice: number;
  correct: boolean;
}

export interface QuizAttempt {
  id: string;
  userId: string;
  moduleId: string;
  startedAt: string;
  finishedAt: string | null;
  questionIds: string[];
  answers: Record<string, AnswerRecord>;
  score: number | null;
  passed: boolean | null;
}

export interface Completion {
  moduleId: string;
  bestScore: number;
  passedAt: string;
}

export interface Certificate {
  id: string;
  userId: string;
  courseId: string;
  courseTitle: string;
  learnerName: string;
  issuedAt: string;
}

export interface ModuleOverride {
  moduleId: string;
  source: string;
  updatedAt: string;
  updatedBy: string;
}

export interface LearnerReportRow {
  user: User;
  completions: Completion[];
  attempts: number;
  certificateIds: string[];
}

export interface Store {
  // users
  getUserByEmail(email: string): Promise<User | null>;
  getUserById(id: string): Promise<User | null>;
  createUser(input: { email: string; name: string; role: Role }): Promise<User>;
  updateUser(id: string, input: { name?: string; role?: Role }): Promise<void>;
  deleteUser(id: string): Promise<void>;

  // sign-in codes
  saveLoginCode(code: LoginCode): Promise<void>;
  getLoginCode(email: string): Promise<LoginCode | null>;
  bumpLoginAttempts(email: string): Promise<void>;
  deleteLoginCode(email: string): Promise<void>;

  // progress
  listProgress(userId: string): Promise<ModuleProgress[]>;
  markSection(userId: string, moduleId: string, sectionId: string): Promise<void>;

  // quizzes
  createAttempt(userId: string, moduleId: string, questionIds: string[]): Promise<QuizAttempt>;
  getAttempt(id: string): Promise<QuizAttempt | null>;
  recordAnswer(attemptId: string, questionId: string, answer: AnswerRecord): Promise<void>;
  finishAttempt(attemptId: string, score: number, passed: boolean): Promise<void>;
  listAttempts(userId: string, moduleId?: string): Promise<QuizAttempt[]>;

  // completions
  listCompletions(userId: string): Promise<Completion[]>;
  upsertCompletion(userId: string, moduleId: string, score: number): Promise<void>;

  // certificates
  getCertificateForUser(userId: string, courseId: string): Promise<Certificate | null>;
  createCertificate(cert: Certificate): Promise<void>;
  getCertificate(id: string): Promise<Certificate | null>;

  // admin
  getOverride(moduleId: string): Promise<ModuleOverride | null>;
  saveOverride(o: ModuleOverride): Promise<void>;
  deleteOverride(moduleId: string): Promise<void>;
  learnerReport(): Promise<LearnerReportRow[]>;
}
