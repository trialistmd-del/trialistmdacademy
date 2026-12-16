import { getSearchIndex } from '@/lib/search-index';
import SearchClient, { type SearchState } from '@/components/SearchClient';

export const metadata = { title: 'Search' };

export default async function SearchPage({ searchParams }: { searchParams: Promise<Record<string, string | undefined>> }) {
  const sp = await searchParams;
  const items = await getSearchIndex();
  const modules = items.filter(i => i.type === 'module').length;
  const s = (k: string) => (sp[k] ?? '').slice(0, 120);
  const type = s('type');
  const initial: SearchState = {
    q: s('q'), type: type === 'module' || type === 'calculator' ? type : '', section: s('section'),
    area: s('area'), phase: s('phase'), agency: s('agency'), design: s('design'),
  };
  return (
    <div className="wrap" style={{ paddingTop: 28 }}>
      <div className="panel">
        <p className="kicker">Search</p>
        <h1 style={{ fontSize: 'clamp(30px,4vw,44px)' }}>Find a module or calculator</h1>
        <p className="lede">Search {modules} modules and {items.length - modules} calculators by topic, formula, trial name or regulator, and narrow by therapeutic area, phase, regulator or study design.</p>
        <SearchClient items={items} initial={initial} />
      </div>
    </div>
  );
}
