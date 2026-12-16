import 'server-only';
import fs from 'node:fs';
import path from 'node:path';
import { cache } from 'react';
import { getPublishedModules, getManifest, getTools, getCourse, moduleHref, categoryOf } from './content';
import { allTags } from './search-tags';

export interface SearchItem {
  type: 'module' | 'calculator';
  title: string;
  summary: string;
  href: string;
  section: string;          // course (modules) or tool group (calculators)
  text: string;             // lower-case text that the search box matches
  tags: { area: string[]; phase: string[]; agency: string[]; design: string[] };
}

type LibItem = { title: string; covers: string; href: string };
type Lib = { id: string; title: string; items: LibItem[] }[];

/** Everything searchable: every published module and every calculator, standalone or embedded in a library page. */
export const getSearchIndex = cache(async (): Promise<SearchItem[]> => {
  const library = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'content', 'library.json'), 'utf8')) as Lib;
  const libItem = new Map<string, LibItem & { series: string }>();
  for (const s of library) for (const it of s.items) libItem.set(it.href.split('#')[0], { ...it, series: s.title });
  const manifest = getManifest();
  const groups = new Map(manifest.toolGroups.map(g => [g.id, g.label]));
  const items: SearchItem[] = [];

  const modules = await getPublishedModules();
  for (const m of modules) {
    const href = moduleHref(m);
    const li = libItem.get(href.split('#')[0]);
    const course = getCourse(m.course);
    const words = [m.title, m.summary, li?.covers ?? '', ...m.sections.map(s => s.title), ...(m.objectives ?? []), course?.title ?? '', categoryOf(m.category).label].join(' \n ');
    items.push({ type: 'module', title: m.title, summary: m.summary, href, section: course?.short ?? '', text: words.toLowerCase(), tags: allTags(words) });
  }

  for (const t of getTools()) {
    const words = [t.title, t.summary, ...t.notes].join(' \n ');
    items.push({ type: 'calculator', title: t.title, summary: t.summary, href: `/tools/${t.id}`, section: groups.get(t.group) ?? '', text: words.toLowerCase(), tags: allTags(words) });
  }

  const byPage = new Map(modules.filter(m => m.page).map(m => [m.page!.split('#')[0], m]));
  for (const l of manifest.toolLinks) {
    const page = l.href.split('#')[0];
    const host = byPage.get(page), li = libItem.get(page);
    const where = host ? `In ${li?.series ?? 'the library'}: ${host.title}` : 'In the library';
    const words = [l.title, host?.title ?? '', host?.summary ?? '', li?.series ?? ''].join(' \n ');
    items.push({ type: 'calculator', title: l.title, summary: where, href: l.href, section: groups.get(l.group) ?? 'In the library', text: words.toLowerCase(), tags: allTags(words) });
  }
  return items;
});
