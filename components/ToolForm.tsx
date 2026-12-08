'use client';
import { useMemo, useState } from 'react';
import { engines } from '@/lib/tools';

type Input = { id: string; label: string; type: 'number' | 'select'; min?: number; max?: number; step?: number; default: number | string; unit?: string; help?: string; options?: { value: string; label: string }[] };
type Output = { id: string; label: string; decimals: number; unit?: string };

export default function ToolForm({ engine, inputs, outputs }: { engine: string; inputs: Input[]; outputs: Output[] }) {
  const [values, setValues] = useState<Record<string, string>>(() => Object.fromEntries(inputs.map(i => [i.id, String(i.default)])));
  const errors = useMemo(() => {
    const e: Record<string, string> = {};
    for (const i of inputs) {
      if (i.type !== 'number') continue;
      const v = parseFloat(values[i.id]);
      if (Number.isNaN(v)) e[i.id] = 'Enter a number.';
      else if (i.min != null && v < i.min) e[i.id] = `Must be at least ${i.min}.`;
      else if (i.max != null && v > i.max) e[i.id] = `Must be at most ${i.max}.`;
    }
    return e;
  }, [values, inputs]);
  const fn = engines[engine];
  const result = useMemo(() => {
    if (!fn || Object.keys(errors).length) return null;
    try {
      const r = fn(Object.fromEntries(Object.entries(values).map(([k, v]) => [k, isNaN(Number(v)) ? v : Number(v)])));
      return Object.values(r).every(x => Number.isFinite(x)) ? r : null;
    } catch { return null; }
  }, [fn, values, errors]);

  if (!fn) return <p className="error">This tool's engine ("{engine}") is not registered in lib/tools.ts.</p>;
  return (
    <div className="grid two" style={{ alignItems: 'start' }}>
      <form onSubmit={e => e.preventDefault()} aria-label="Inputs">
        {inputs.map(i => (
          <div className="field" key={i.id}>
            <label htmlFor={`in-${i.id}`}>{i.label}{i.unit ? ` (${i.unit})` : ''}</label>
            {i.type === 'select' ? (
              <select id={`in-${i.id}`} value={values[i.id]} onChange={e => setValues({ ...values, [i.id]: e.target.value })}>
                {i.options?.map(o => <option key={o.value} value={o.value}>{o.label}</option>)}
              </select>
            ) : (
              <input id={`in-${i.id}`} type="number" inputMode="decimal" min={i.min} max={i.max} step={i.step ?? 'any'} value={values[i.id]}
                onChange={e => setValues({ ...values, [i.id]: e.target.value })}
                aria-invalid={!!errors[i.id]} aria-describedby={[i.help ? `h-${i.id}` : '', errors[i.id] ? `e-${i.id}` : ''].filter(Boolean).join(' ') || undefined} />
            )}
            {i.help && <p className="hint" id={`h-${i.id}`}>{i.help}</p>}
            {errors[i.id] && <p className="hint" id={`e-${i.id}`} style={{ color: 'var(--bad)', fontWeight: 700 }}>{errors[i.id]}</p>}
          </div>
        ))}
      </form>
      <section className="card a-mint" aria-labelledby="out-h" aria-live="polite">
        <h2 id="out-h" style={{ fontSize: 24, margin: 0 }}>Result</h2>
        {result ? (
          <dl style={{ margin: 0 }}>
            {outputs.map(o => (
              <div key={o.id} style={{ display: 'flex', justifyContent: 'space-between', gap: 12, borderBottom: '1px solid var(--divider)', padding: '8px 0' }}>
                <dt>{o.label}</dt><dd style={{ margin: 0, fontWeight: 700 }}>{result[o.id]?.toFixed(o.decimals)}{o.unit ? ` ${o.unit}` : ''}</dd>
              </div>
            ))}
          </dl>
        ) : <p>Check the highlighted inputs; for proportions, the two rates must differ.</p>}
      </section>
    </div>
  );
}
