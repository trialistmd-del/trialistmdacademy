'use client';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { useEffect, useRef, useState } from 'react';
import type { ToolMenuGroup } from '@/lib/content';

const SERIES: Record<string, string> = { oncology: 'Oncology designs', 'non-oncology': 'Non-oncology designs', regulatory: 'Regulatory pathways', charts: 'Reading trial charts', designs: 'More trial designs' };
type Item = ToolMenuGroup['items'][number];
/** Library links are split by series; tool groups stay as one list. */
function sections(items: Item[]): [string, Item[]][] {
  if (!items.every(i => i.href.startsWith('/library/'))) return [['', items]];
  const out: [string, Item[]][] = [];
  for (const it of items) {
    const label = SERIES[it.href.split('/')[2]] ?? 'Library';
    const sec = out.find(s => s[0] === label);
    if (sec) sec[1].push(it); else out.push([label, [it]]);
  }
  return out;
}

/** "Tools" entry in the main menu: a two-level dropdown, tool groups on the left and that group's calculators on the right. */
export default function ToolsMenu({ groups, active }: { groups: ToolMenuGroup[]; active: boolean }) {
  const [open, setOpen] = useState(false);
  const [sel, setSel] = useState(groups[0]?.id ?? '');
  const ref = useRef<HTMLLIElement>(null);
  const path = usePathname();
  useEffect(() => { setOpen(false); }, [path]);
  useEffect(() => {
    if (!open) return;
    const onDown = (e: MouseEvent) => { if (ref.current && !ref.current.contains(e.target as Node)) setOpen(false); };
    const onKey = (e: KeyboardEvent) => { if (e.key === 'Escape') { setOpen(false); (ref.current?.querySelector('button.tools-btn') as HTMLButtonElement | null)?.focus(); } };
    document.addEventListener('mousedown', onDown); document.addEventListener('keydown', onKey);
    return () => { document.removeEventListener('mousedown', onDown); document.removeEventListener('keydown', onKey); };
  }, [open]);
  const g = groups.find(x => x.id === sel) ?? groups[0];
  return (
    <li ref={ref} className="tools-li">
      <button type="button" className="tools-btn" aria-expanded={open} aria-controls="tools-panel" aria-current={active ? 'page' : undefined}
        onClick={() => setOpen(o => !o)}>Tools <span aria-hidden="true">▾</span></button>
      {open && (
        <div id="tools-panel" className="tools-panel">
          <div className="tools-groups" role="group" aria-label="Tool categories">
            {groups.map(x => (
              <button key={x.id} type="button" className="tools-group" aria-pressed={x.id === g?.id}
                onClick={() => setSel(x.id)} onMouseEnter={() => setSel(x.id)}>
                <span>{x.label}</span><span className="n">{x.items.length}</span>
              </button>
            ))}
            <Link className="tools-all" href="/tools">See all tools →</Link>
          </div>
          {g && (
            <div className="tools-items" aria-label={g.label}>
              <p className="tools-blurb"><strong>{g.label}.</strong> {g.blurb}</p>
              {sections(g.items).map(([label, items]) => (
                <div key={label || 'all'}>
                  {label && <p className="tools-sub">{label}</p>}
                  <ul>
                    {items.map(it => (
                      <li key={it.href}>
                        {it.href.startsWith('/library/') ? <a href={it.href}>{it.title}</a> : <Link href={it.href}>{it.title}{it.preview ? ' (preview)' : ''}</Link>}
                      </li>
                    ))}
                  </ul>
                </div>
              ))}
            </div>
          )}
        </div>
      )}
    </li>
  );
}
