// "Review missed topics": quiz questions answered wrongly, kept in this browser only.
// A question leaves the list when it is later answered correctly or the learner removes it.

export interface MissedTopic {
  moduleId: string;
  moduleTitle: string;
  questionId: string;
  prompt: string;
  sectionTitle: string;
  href: string;
  missedAt: string; // ISO date
}

const KEY = 'tmd-missed-topics';
const MAX = 200;
export const MISSED_EVENT = 'tmd-missed-change';

function isTopic(x: unknown): x is MissedTopic {
  if (typeof x !== 'object' || x === null) return false;
  const o = x as Record<string, unknown>;
  return ['moduleId', 'moduleTitle', 'questionId', 'prompt', 'sectionTitle', 'href', 'missedAt'].every(k => typeof o[k] === 'string');
}

export function readMissed(): MissedTopic[] {
  try {
    const raw: unknown = JSON.parse(localStorage.getItem(KEY) ?? '[]');
    return Array.isArray(raw) ? raw.filter(isTopic) : [];
  } catch { return []; }
}

function write(list: MissedTopic[]) {
  try {
    localStorage.setItem(KEY, JSON.stringify(list.slice(0, MAX)));
    window.dispatchEvent(new Event(MISSED_EVENT));
  } catch { /* storage full or blocked: the list is a convenience only */ }
}

const same = (a: Pick<MissedTopic, 'moduleId' | 'questionId'>, b: Pick<MissedTopic, 'moduleId' | 'questionId'>) =>
  a.moduleId === b.moduleId && a.questionId === b.questionId;

export function addMissed(t: MissedTopic) { write([t, ...readMissed().filter(x => !same(x, t))]); }
export function removeMissed(moduleId: string, questionId: string) {
  const list = readMissed();
  const next = list.filter(x => !same(x, { moduleId, questionId }));
  if (next.length !== list.length) write(next);
}
export function clearMissed() { write([]); }
