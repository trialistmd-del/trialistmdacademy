'use client';
import { useEffect, useState } from 'react';
import Link from 'next/link';
import { readMissed, removeMissed, clearMissed, MISSED_EVENT, type MissedTopic } from '@/lib/missed';

/** Quiz questions answered wrongly on this device, grouped by module, each linking to the section that teaches it. */
export default function MissedTopics() {
  const [items, setItems] = useState<MissedTopic[] | null>(null);
  useEffect(() => {
    const load = () => setItems(readMissed());
    load();
    window.addEventListener(MISSED_EVENT, load);
    window.addEventListener('storage', load);
    return () => { window.removeEventListener(MISSED_EVENT, load); window.removeEventListener('storage', load); };
  }, []);

  if (items === null) return null; // not yet read from this browser
  const groups = new Map<string, { title: string; list: MissedTopic[] }>();
  for (const t of items) {
    const g = groups.get(t.moduleId) ?? { title: t.moduleTitle, list: [] };
    g.list.push(t); groups.set(t.moduleId, g);
  }

  return (
    <section id="missed" className="panel" style={{ marginTop: 20 }} aria-labelledby="missed-h">
      <h2 id="missed-h" style={{ marginTop: 0 }}>Review missed topics</h2>
      {items.length === 0 ? (
        <p>Nothing to review. Questions you answer wrongly in a quiz appear here, with a link to the section that teaches them.</p>
      ) : (
        <>
          <p className="small">{items.length} question{items.length > 1 ? 's' : ''} to revisit. Saved on this device only. A topic clears when you answer it correctly in a later quiz.</p>
          {[...groups.entries()].map(([moduleId, g]) => (
            <div key={moduleId} style={{ marginTop: 14 }}>
              <h3 style={{ fontSize: 18, margin: '0 0 6px' }}>{g.title}</h3>
              <ul className="review-list">
                {g.list.map(t => (
                  <li key={t.questionId}>
                    <a href={t.href}>{t.sectionTitle}</a>
                    <span className="small"> · {t.prompt}</span>{' '}
                    <button type="button" className="linklike small" onClick={() => removeMissed(t.moduleId, t.questionId)}
                      aria-label={`Remove "${t.prompt}" from the review list`}>Remove</button>
                  </li>
                ))}
              </ul>
              <Link className="btn quiet" href={`/modules/${moduleId}/quiz`} style={{ marginTop: 6 }}>Retake this quiz</Link>
            </div>
          ))}
          <p style={{ marginTop: 16 }}><button type="button" className="btn soft" onClick={clearMissed}>Clear the list</button></p>
        </>
      )}
    </section>
  );
}
