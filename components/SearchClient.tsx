'use client';
import { useEffect, useMemo, useRef, useState } from 'react';
import type { SearchItem } from '@/lib/search-index';

type Facet = 'area' | 'phase' | 'agency' | 'design';
const FACETS: { key: Facet; label: string }[] = [
  { key: 'area', label: 'Therapeutic area' },
  { key: 'phase', label: 'Trial phase' },
  { key: 'agency', label: 'Regulator' },
  { key: 'design', label: 'Study design' },
];
export type SearchState = { q: string; type: '' | 'module' | 'calculator'; section: string } & Record<Facet, string>;

const words = (q: string) => q.toLowerCase().split(/\s+/).filter(Boolean);

function score(it: SearchItem, terms: string[]) {
  if (!terms.length) return 1;
  const title = it.title.toLowerCase();
  let s = 0;
  for (const t of terms) {
    if (!it.text.includes(t)) return 0;      // every word must appear somewhere
    s += title.includes(t) ? 5 : 1;
  }
  return s + (title.startsWith(terms[0]) ? 3 : 0);
}

export default function SearchClient({ items, initial }: { items: SearchItem[]; initial: SearchState }) {
  const [st, setSt] = useState<SearchState>(initial);
  const inputRef = useRef<HTMLInputElement>(null);
  const set = (patch: Partial<SearchState>) => setSt(s => ({ ...s, ...patch }));

  // Keep the address in step, so a search can be bookmarked or shared.
  useEffect(() => {
    const p = new URLSearchParams();
    for (const [k, v] of Object.entries(st)) if (v) p.set(k, v);
    const qs = p.toString();
    window.history.replaceState(null, '', qs ? `/search?${qs}` : '/search');
  }, [st]);

  const terms = words(st.q);
  // Items matching everything except one filter: used to count the options of that filter.
  const passes = (it: SearchItem, skip?: string) =>
    (skip === 'type' || !st.type || it.type === st.type) &&
    (skip === 'section' || !st.section || it.section === st.section) &&
    FACETS.every(f => skip === f.key || !st[f.key] || it.tags[f.key].includes(st[f.key])) &&
    score(it, terms) > 0;

  const results = useMemo(() => items
    .filter(it => passes(it))
    .map(it => ({ it, s: score(it, terms) }))
    .sort((a, b) => b.s - a.s || (a.it.type === b.it.type ? 0 : a.it.type === 'module' ? -1 : 1))
    .map(x => x.it),
  // eslint-disable-next-line react-hooks/exhaustive-deps
  [items, st]);

  const options = (key: Facet | 'section') => {
    const counts = new Map<string, number>();
    for (const it of items) if (passes(it, key)) for (const v of key === 'section' ? [it.section] : it.tags[key]) if (v) counts.set(v, (counts.get(v) ?? 0) + 1);
    const all = new Set<string>(); for (const it of items) for (const v of key === 'section' ? [it.section] : it.tags[key]) if (v) all.add(v);
    return [...all].sort().map(v => ({ v, n: counts.get(v) ?? 0 }));
  };
  const nModules = results.filter(r => r.type === 'module').length, nCalcs = results.length - nModules;
  const active = !!(st.q || st.type || st.section || FACETS.some(f => st[f.key]));

  return (
    <div>
      <form role="search" onSubmit={e => e.preventDefault()} className="search-form">
        <label htmlFor="sq" className="visually-hidden">Search modules and calculators</label>
        <input id="sq" ref={inputRef} type="search" value={st.q} onChange={e => set({ q: e.target.value })}
          placeholder="Try: non-inferiority, Simon, PMDA, bioequivalence, Kaplan-Meier" autoComplete="off" autoFocus={!initial.q} />
        <div className="search-filters">
          <div>
            <label htmlFor="f-type">Show</label>
            <select id="f-type" value={st.type} onChange={e => set({ type: e.target.value as SearchState['type'] })}>
              <option value="">Modules and calculators</option>
              <option value="module">Modules only</option>
              <option value="calculator">Calculators only</option>
            </select>
          </div>
          <div>
            <label htmlFor="f-section">Course or tool group</label>
            <select id="f-section" value={st.section} onChange={e => set({ section: e.target.value })}>
              <option value="">Any</option>
              {options('section').map(o => <option key={o.v} value={o.v} disabled={!o.n && st.section !== o.v}>{o.v} ({o.n})</option>)}
            </select>
          </div>
          {FACETS.map(f => (
            <div key={f.key}>
              <label htmlFor={`f-${f.key}`}>{f.label}</label>
              <select id={`f-${f.key}`} value={st[f.key]} onChange={e => set({ [f.key]: e.target.value } as Partial<SearchState>)}>
                <option value="">Any</option>
                {options(f.key).map(o => <option key={o.v} value={o.v} disabled={!o.n && st[f.key] !== o.v}>{o.v} ({o.n})</option>)}
              </select>
            </div>
          ))}
        </div>
      </form>

      <div className="row" style={{ alignItems: 'center', margin: '18px 0 8px' }}>
        <p aria-live="polite" style={{ margin: 0 }} data-result-count>
          <strong>{results.length}</strong> {results.length === 1 ? 'result' : 'results'} · {nModules} {nModules === 1 ? 'module' : 'modules'}, {nCalcs} {nCalcs === 1 ? 'calculator' : 'calculators'}
        </p>
        {active && <button type="button" className="btn quiet" onClick={() => { setSt({ q: '', type: '', section: '', area: '', phase: '', agency: '', design: '' }); inputRef.current?.focus(); }}>Clear search and filters</button>}
      </div>

      {results.length === 0 ? (
        <p className="panel">Nothing matches. Try fewer words or clear a filter.</p>
      ) : (
        <ul className="search-results">
          {results.map(r => (
            <li key={r.type + r.href}>
              <span className={`tag ${r.type === 'module' ? 'a-lav' : 'a-mint'}`}>{r.type === 'module' ? 'Module' : 'Calculator'} · {r.section}</span>
              <h2><a href={r.href}>{r.title}</a></h2>
              <p>{r.summary}</p>
              {[...r.tags.phase, ...r.tags.agency, ...r.tags.design.slice(0, 3), ...r.tags.area.slice(0, 2)].length > 0 && (
                <p className="search-tags">{[...r.tags.area.slice(0, 2), ...r.tags.phase, ...r.tags.design.slice(0, 3), ...r.tags.agency].join(' · ')}</p>
              )}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
