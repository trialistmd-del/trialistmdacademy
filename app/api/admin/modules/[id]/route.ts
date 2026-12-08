import { withUser, json, fail } from '@/lib/api';
import { getManifest, parseModule } from '@/lib/content';
import { db } from '@/lib/store';

type Ctx = { params: Promise<{ id: string }> };

// Save an edited version of a module (stored in the database; it replaces the file version on the site).
export async function POST(req: Request, ctx: Ctx) {
  const { id } = await ctx.params;
  return withUser(req, async (u, b) => {
    if (!getManifest().modules.some(m => m.id === id && m.kind === 'lesson')) return fail('Only lesson modules can be edited here. Library modules are rebuilt from library-source/.');
    const source = String(b.source ?? '');
    const r = parseModule(source);
    if (!r.module) return json({ ok: false, errors: r.errors }, 422);
    if (r.module.id !== id) return json({ ok: false, errors: [`The id in the front matter ("${r.module.id}") must stay "${id}".`] }, 422);
    await db().saveOverride({ moduleId: id, source, updatedAt: new Date().toISOString(), updatedBy: u.email });
    return json({ ok: true });
  }, { admin: true });
}

// Discard the edited version and go back to the file in /content.
export async function DELETE(req: Request, ctx: Ctx) {
  const { id } = await ctx.params;
  return withUser(req, async () => { await db().deleteOverride(id); return json({ ok: true }); }, { admin: true });
}
