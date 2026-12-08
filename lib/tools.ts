// Calculation engines for tool modules. A tool file in content/tools names one engine; inputs and outputs are
// declared in the file. To add a calculator that needs new maths, add one function here and register it.

export type Inputs = Record<string, number | string>;
export type Outputs = Record<string, number>;

/** Inverse standard normal CDF (Acklam's rational approximation; |error| < 1.2e-9). */
export function qnorm(p: number): number {
  if (!(p > 0 && p < 1)) return NaN;
  const a = [-3.969683028665376e1, 2.209460984245205e2, -2.759285104469687e2, 1.38357751867269e2, -3.066479806614716e1, 2.506628277459239];
  const b = [-5.447609879822406e1, 1.615858368580409e2, -1.556989798598866e2, 6.680131188771972e1, -1.328068155288572e1];
  const c = [-7.784894002430293e-3, -3.223964580411365e-1, -2.400758277161838, -2.549732539343734, 4.374664141464968, 2.938163982698783];
  const d = [7.784695709041462e-3, 3.224671290700398e-1, 2.445134137142996, 3.754408661907416];
  const lo = 0.02425, hi = 1 - lo;
  if (p < lo) { const q = Math.sqrt(-2 * Math.log(p)); return (((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / ((((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1); }
  if (p > hi) { const q = Math.sqrt(-2 * Math.log(1 - p)); return -(((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / ((((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1); }
  const q = p - 0.5, r = q * q;
  return (((((a[0] * r + a[1]) * r + a[2]) * r + a[3]) * r + a[4]) * r + a[5]) * q / (((((b[0] * r + b[1]) * r + b[2]) * r + b[3]) * r + b[4]) * r + 1);
}

const num = (v: number | string) => (typeof v === 'number' ? v : parseFloat(v));
const zAlpha = (alpha: number, sides: number | string) => qnorm(1 - alpha / (num(sides) === 1 ? 1 : 2));

function inflate(nPerArm: number, dropoutPct: number, ratio: number) {
  const n1 = Math.ceil(nPerArm / (1 - dropoutPct / 100));
  const n2 = Math.ceil(n1 * ratio);
  return { n1, n2 };
}

export const engines: Record<string, (i: Inputs) => Outputs> = {
  /** Two independent proportions, normal approximation (unpooled variance under H1, pooled under H0). */
  'two-proportions': (i) => {
    const p1 = num(i.p1) / 100, p2 = num(i.p2) / 100, alpha = num(i.alpha) / 100, power = num(i.power) / 100, k = num(i.ratio);
    const za = zAlpha(alpha, i.sides), zb = qnorm(power);
    const pbar = (p1 + k * p2) / (1 + k);
    const n = Math.pow(za * Math.sqrt(pbar * (1 - pbar) * (1 + 1 / k)) + zb * Math.sqrt(p1 * (1 - p1) + p2 * (1 - p2) / k), 2) / Math.pow(p1 - p2, 2);
    const raw = Math.ceil(n);
    const { n1, n2 } = inflate(raw, num(i.dropout), k);
    return { nControl: n1, nTreatment: n2, total: n1 + n2, nBeforeDropout: raw + Math.ceil(raw * k) };
  },
  /** Two independent means with common SD, normal approximation. */
  'two-means': (i) => {
    const delta = Math.abs(num(i.delta)), sd = num(i.sd), alpha = num(i.alpha) / 100, power = num(i.power) / 100, k = num(i.ratio);
    const za = zAlpha(alpha, i.sides), zb = qnorm(power);
    const n = (1 + 1 / k) * Math.pow((za + zb) * sd / delta, 2);
    const raw = Math.ceil(n);
    const { n1, n2 } = inflate(raw, num(i.dropout), k);
    return { nControl: n1, nTreatment: n2, total: n1 + n2, nBeforeDropout: raw + Math.ceil(raw * k) };
  },
};
