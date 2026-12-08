import { withUser, json, fail } from '@/lib/api';
import { answerQuestion } from '@/lib/learning';

export async function POST(req: Request) {
  return withUser(req, async (u, b) => {
    const choice = Number(b.choice);
    if (!Number.isInteger(choice) || choice < 0 || choice > 9) return fail('Choose an answer.');
    return json(await answerQuestion(u, String(b.attemptId ?? ''), String(b.questionId ?? ''), choice));
  });
}
