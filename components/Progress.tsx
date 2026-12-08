export default function Progress({ label, percent, detail }: { label: string; percent: number; detail?: string }) {
  const p = Math.max(0, Math.min(100, Math.round(percent)));
  return (
    <div className="progress">
      <div className="label"><span>{label}</span><span>{detail ?? `${p}%`}</span></div>
      <div className="bar" role="progressbar" aria-label={label} aria-valuemin={0} aria-valuemax={100} aria-valuenow={p} aria-valuetext={detail ?? `${p}%`}>
        <span style={{ width: `${p}%` }} />
      </div>
    </div>
  );
}
