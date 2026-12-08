'use client';
import { useEffect, useState } from 'react';

/**
 * Glossary tooltips (tap, click, hover or keyboard focus; Escape closes) and reading progress
 * (a section counts as read once it has been on screen; saved for signed-in learners).
 */
export default function ReaderEnhancer({ moduleId, signedIn, initiallyViewed }: { moduleId: string; signedIn: boolean; initiallyViewed: string[] }) {
  const [viewed, setViewed] = useState<string[]>(initiallyViewed);

  // glossary
  useEffect(() => {
    const wraps = Array.from(document.querySelectorAll<HTMLElement>('.term-wrap'));
    const closeAll = (except?: HTMLElement) => wraps.forEach(w => {
      if (w !== except) { w.classList.remove('open'); w.querySelector('.term')?.setAttribute('aria-expanded', 'false'); }
    });
    const cleanups = wraps.map(w => {
      const btn = w.querySelector<HTMLButtonElement>('.term')!;
      const open = () => { closeAll(w); w.classList.add('open'); btn.setAttribute('aria-expanded', 'true'); };
      const toggle = () => (w.classList.contains('open') ? closeAll() : open());
      const blur = () => setTimeout(() => { if (!w.contains(document.activeElement)) { w.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); } }, 0);
      btn.addEventListener('click', toggle); btn.addEventListener('focus', open); btn.addEventListener('blur', blur);
      return () => { btn.removeEventListener('click', toggle); btn.removeEventListener('focus', open); btn.removeEventListener('blur', blur); };
    });
    const onKey = (e: KeyboardEvent) => { if (e.key === 'Escape') closeAll(); };
    const onDoc = (e: MouseEvent) => { if (!(e.target as HTMLElement).closest('.term-wrap')) closeAll(); };
    document.addEventListener('keydown', onKey); document.addEventListener('click', onDoc);
    return () => { cleanups.forEach(c => c()); document.removeEventListener('keydown', onKey); document.removeEventListener('click', onDoc); };
  }, []);

  // reading progress
  useEffect(() => {
    if (!signedIn) return;
    const sent = new Set(initiallyViewed);
    const io = new IntersectionObserver(entries => {
      for (const e of entries) {
        const id = (e.target as HTMLElement).id;
        if (e.isIntersecting && id && !sent.has(id)) {
          sent.add(id);
          fetch('/api/progress', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ moduleId, sectionId: id }) })
            .then(r => { if (r.ok) setViewed(v => (v.includes(id) ? v : [...v, id])); })
            .catch(() => sent.delete(id));
        }
      }
    }, { rootMargin: '0px 0px -55% 0px', threshold: 0 });
    document.querySelectorAll('.article section[id]').forEach(s => io.observe(s));
    return () => io.disconnect();
  }, [moduleId, signedIn, initiallyViewed]);

  // mark sections in the table of contents
  useEffect(() => {
    document.querySelectorAll<HTMLElement>('.toc a[data-section]').forEach(a => {
      const done = viewed.includes(a.dataset.section!);
      const tick = a.querySelector('.tick');
      if (tick) tick.textContent = done ? '✓' : '';
      const sr = a.querySelector('.visually-hidden');
      if (sr) sr.textContent = done ? ' (read)' : '';
    });
    const total = document.querySelectorAll('.toc a[data-section]').length;
    const bar = document.querySelector<HTMLElement>('[data-reading-bar]');
    if (bar && total) {
      const pct = Math.round((viewed.length / total) * 100);
      bar.setAttribute('aria-valuenow', String(pct));
      bar.setAttribute('aria-valuetext', `${viewed.length} of ${total} sections read`);
      const fill = bar.querySelector<HTMLElement>('span'); if (fill) fill.style.width = `${pct}%`;
      const label = document.querySelector('[data-reading-label]'); if (label) label.textContent = `${viewed.length} of ${total}`;
    }
  }, [viewed]);

  return null;
}
