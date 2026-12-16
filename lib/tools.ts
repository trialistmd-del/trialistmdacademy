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

/** Rounds up, ignoring floating-point noise (200 x 1.95 = 390.00000000000006 must give 390, not 391). */
const ceilSafe = (x: number) => Math.ceil(x - 1e-9);

function inflate(nPerArm: number, dropoutPct: number, ratio: number) {
  const n1 = ceilSafe(nPerArm / (1 - dropoutPct / 100));
  const n2 = ceilSafe(n1 * ratio);
  return { n1, n2 };
}

/** Standard normal CDF (Abramowitz–Stegun 7.1.26 via erf; |error| < 1.5e-7). */
export function pnorm(x: number): number {
  const t = 1 / (1 + 0.3275911 * Math.abs(x) / Math.SQRT2);
  const y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x / 2);
  return x >= 0 ? 0.5 * (1 + y) : 0.5 * (1 - y);
}

/** Student t quantile by Cornish–Fisher expansion around the normal quantile (adequate for df >= 4). */
export function qt(p: number, df: number): number {
  const z = qnorm(p), z3 = z ** 3, z5 = z ** 5, z7 = z ** 7, z9 = z ** 9;
  return z + (z3 + z) / (4 * df) + (5 * z5 + 16 * z3 + 3 * z) / (96 * df ** 2)
    + (3 * z7 + 19 * z5 + 17 * z3 - 15 * z) / (384 * df ** 3) + (79 * z9 + 776 * z7 + 1482 * z5 - 1920 * z3 - 945 * z) / (92160 * df ** 4);
}

const lgam = (x: number): number => {
  const c = [76.18009172947146, -86.50532032941677, 24.01409824083091, -1.231739572450155, 0.1208650973866179e-2, -0.5395239384953e-5];
  let y = x, t = x + 5.5; t -= (x + 0.5) * Math.log(t); let s = 1.000000000190015;
  for (const v of c) s += v / ++y;
  return -t + Math.log(2.5066282746310005 * s / x);
};
function betacf(a: number, b: number, x: number): number {
  let c = 1, d = 1 - (a + b) * x / (a + 1); if (Math.abs(d) < 1e-30) d = 1e-30; d = 1 / d; let h = d;
  for (let m = 1; m <= 300; m++) {
    const m2 = 2 * m; let aa = m * (b - m) * x / ((a - 1 + m2) * (a + m2));
    d = 1 + aa * d; if (Math.abs(d) < 1e-30) d = 1e-30; c = 1 + aa / c; if (Math.abs(c) < 1e-30) c = 1e-30; d = 1 / d; h *= d * c;
    aa = -(a + m) * (a + b + m) * x / ((a + m2) * (a + 1 + m2));
    d = 1 + aa * d; if (Math.abs(d) < 1e-30) d = 1e-30; c = 1 + aa / c; if (Math.abs(c) < 1e-30) c = 1e-30; d = 1 / d;
    const del = d * c; h *= del; if (Math.abs(del - 1) < 3e-14) break;
  }
  return h;
}
function ibeta(a: number, b: number, x: number): number {
  if (x <= 0) return 0; if (x >= 1) return 1;
  const bt = Math.exp(lgam(a + b) - lgam(a) - lgam(b) + a * Math.log(x) + b * Math.log(1 - x));
  return x < (a + 1) / (a + b + 2) ? bt * betacf(a, b, x) / a : 1 - bt * betacf(b, a, 1 - x) / b;
}
/** Student t quantile by bisection on pt (exact to 1e-10). */
export function qtExact(p: number, df: number): number {
  let lo = -50, hi = 50;
  for (let i = 0; i < 100; i++) { const m = (lo + hi) / 2; if (pt(m, df) < p) lo = m; else hi = m; }
  return (lo + hi) / 2;
}
/** Student t CDF. */
export function pt(t: number, df: number): number {
  const p = 0.5 * ibeta(df / 2, 0.5, df / (df + t * t));
  return t > 0 ? 1 - p : p;
}
const lchoose = (n: number, k: number) => lgam(n + 1) - lgam(k + 1) - lgam(n - k + 1);
/** Binomial probability mass. */
export function dbinom(k: number, n: number, p: number): number {
  if (k < 0 || k > n) return 0;
  if (p <= 0) return k === 0 ? 1 : 0;
  if (p >= 1) return k === n ? 1 : 0;
  return Math.exp(lchoose(n, k) + k * Math.log(p) + (n - k) * Math.log(1 - p));
}
/** P(X <= k) for X ~ Bin(n, p). */
export function pbinom(k: number, n: number, p: number): number {
  if (k < 0) return 0;
  if (k >= n) return 1;
  let s = 0;
  for (let i = 0; i <= k; i++) s += dbinom(i, n, p);
  return Math.min(1, s);
}
/** Binomial tail table: tail[k] = P(X >= k). */
function upperTails(n: number, p: number): number[] {
  const pm = Array.from({ length: n + 1 }, (_, k) => dbinom(k, n, p));
  const tail = new Array(n + 2).fill(0);
  for (let k = n; k >= 0; k--) tail[k] = tail[k + 1] + pm[k];
  return tail;
}

/** Clopper–Pearson exact limits by bisection on the binomial CDF. */
function clopperPearson(x: number, n: number, conf: number): [number, number] {
  const a = (1 - conf) / 2;
  const solve = (f: (p: number) => number) => { let lo = 0, hi = 1; for (let i = 0; i < 80; i++) { const m = (lo + hi) / 2; if (f(m) > 0) lo = m; else hi = m; } return (lo + hi) / 2; };
  const lower = x === 0 ? 0 : solve(p => a - (1 - pbinom(x - 1, n, p)));      // P(X >= x | p) = a
  const upper = x === n ? 1 : solve(p => pbinom(x, n, p) - a);               // P(X <= x | p) = a
  return [lower, upper];
}

/** Simon (1989) two-stage design search: optimal (min EN under p0) or minimax (min n). */
export function simonTwoStage(p0: number, p1: number, alpha: number, beta: number, kind: 'optimal' | 'minimax', nmax = 100) {
  let best: null | { r1: number; n1: number; r: number; n: number; en0: number; pet0: number; a: number; pw: number } = null;
  const T0: number[][] = [], T1: number[][] = [], P0: number[][] = [], P1: number[][] = [];
  for (let m = 0; m <= nmax; m++) { T0[m] = upperTails(m, p0); T1[m] = upperTails(m, p1); P0[m] = Array.from({ length: m + 1 }, (_, k) => dbinom(k, m, p0)); P1[m] = Array.from({ length: m + 1 }, (_, k) => dbinom(k, m, p1)); }
  const tail = (T: number[][], m: number, k: number) => (k <= 0 ? 1 : k > m ? 0 : T[m][k]);
  // single-stage n gives a lower bound for the search
  let nStart = 2;
  for (let n = 2; n <= nmax; n++) { let ok = false; for (let r = 0; r <= n; r++) { if (tail(T0, n, r + 1) <= alpha) { ok = tail(T1, n, r + 1) >= 1 - beta; break; } } if (ok) { nStart = Math.max(2, n - 15); break; } }
  for (let n = nStart; n <= nmax; n++) {
    for (let n1 = 1; n1 < n; n1++) {
      const n2 = n - n1;
      for (let r1 = 0; r1 < n1; r1++) {
        const pet0 = 1 - tail(T0, n1, r1 + 1);
        if (pet0 < 0.05 && r1 > 0) continue;
        const rej = (P: number[][], T: number[][], r: number) => { let s = 0; for (let x1 = r1 + 1; x1 <= n1; x1++) s += P[n1][x1] * tail(T, n2, r - x1 + 1); return s; };
        let lo = r1, hi = n;
        if (rej(P0, T0, hi) > alpha) continue;
        while (lo < hi) { const mid = (lo + hi) >> 1; if (rej(P0, T0, mid) <= alpha) hi = mid; else lo = mid + 1; }
        const r = lo, a = rej(P0, T0, r), pw = rej(P1, T1, r);
        if (pw < 1 - beta) continue;
        const en0 = n1 + (1 - pet0) * n2;
        const better = !best || (kind === 'optimal' ? en0 < best.en0 - 1e-9 : (n < best.n || (n === best.n && en0 < best.en0 - 1e-9)));
        if (better) best = { r1, n1, r, n, en0, pet0, a, pw };
      }
    }
    if (kind === 'minimax' && best) break;
    if (kind === 'optimal' && best && n > best.n + 25) break;
  }
  return best;
}

const KM: Record<string, number> = { mouse: 3, hamster: 5, rat: 6, ferret: 7, guineapig: 8, rabbit: 12, dog: 20, monkey: 12, marmoset: 6, squirrel: 7, baboon: 20, micropig: 27, minipig: 35 };
const OBF: Record<number, number> = { 2: 1.977, 3: 2.004, 4: 2.024, 5: 2.040 };
const POCOCK: Record<number, number> = { 2: 2.178, 3: 2.289, 4: 2.361, 5: 2.413 };

/** Expected events by calendar time T with uniform accrual over A months and exponential event times (rate lam). */
function eventsBy(T: number, A: number, lam: number): number {
  if (T <= 0) return 0;
  if (T <= A) return (T - (1 - Math.exp(-lam * T)) / lam) / A;
  return (A - (Math.exp(-lam * (T - A)) - Math.exp(-lam * T)) / lam) / A;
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

  /** Time-to-event: Schoenfeld events; patients from exponential survival with uniform accrual then fixed follow-up. */
  'survival-events': (i) => {
    const hr = num(i.hr), k = num(i.ratio), za = zAlpha(num(i.alpha) / 100, i.sides), zb = qnorm(num(i.power) / 100);
    const D = Math.ceil(Math.pow(za + zb, 2) * Math.pow(1 + k, 2) / (k * Math.pow(Math.log(hr), 2)));
    const A = num(i.accrual), F = num(i.followup), lc = Math.LN2 / num(i.medC), lt = lc * hr;
    const pe = (l: number) => 1 - (Math.exp(-l * F) - Math.exp(-l * (A + F))) / (l * A);
    const pbar = (pe(lc) + k * pe(lt)) / (1 + k);
    const total = ceilSafe(D / pbar / (1 - num(i.dropout) / 100));
    const nC = Math.ceil(total / (1 + k));
    return { events: D, total: nC + Math.ceil(nC * k), nControl: nC, nTreatment: Math.ceil(nC * k), medT: num(i.medC) / hr, pEvent: pbar * 100 };
  },
  /** Non-inferiority for two proportions (success rates, higher is better), one-sided alpha. */
  'ni-proportions': (i) => {
    const pc = num(i.pc) / 100, pt = num(i.pt) / 100, M = num(i.margin) / 100, k = num(i.ratio);
    const za = qnorm(1 - num(i.alpha) / 100), zb = qnorm(num(i.power) / 100);
    const d = pt - pc + M;
    if (d <= 0) return { nControl: NaN, nTreatment: NaN, total: NaN, nBeforeDropout: NaN };
    const raw = Math.ceil(Math.pow(za + zb, 2) * (pc * (1 - pc) + pt * (1 - pt) / k) / (d * d));
    const { n1, n2 } = inflate(raw, num(i.dropout), k);
    return { nControl: n1, nTreatment: n2, total: n1 + n2, nBeforeDropout: raw + Math.ceil(raw * k) };
  },
  /** Non-inferiority or equivalence (TOST) for two means. */
  'ni-means': (i) => {
    const delta = num(i.delta), sd = num(i.sd), M = num(i.margin), k = num(i.ratio);
    const a = num(i.alpha) / 100, pw = num(i.power) / 100, za = qnorm(1 - a);
    let n: number;
    if (i.kind === 'eq') {
      const room = M - Math.abs(delta);
      if (room <= 0) return { nControl: NaN, nTreatment: NaN, total: NaN, nBeforeDropout: NaN };
      const zb = delta === 0 ? qnorm(1 - (1 - pw) / 2) : qnorm(pw);
      n = (1 + 1 / k) * Math.pow((za + zb) * sd / room, 2);
    } else {
      if (delta + M <= 0) return { nControl: NaN, nTreatment: NaN, total: NaN, nBeforeDropout: NaN };
      n = (1 + 1 / k) * Math.pow((za + qnorm(pw)) * sd / (delta + M), 2);
    }
    const raw = Math.ceil(n);
    const { n1, n2 } = inflate(raw, num(i.dropout), k);
    return { nControl: n1, nTreatment: n2, total: n1 + n2, nBeforeDropout: raw + Math.ceil(raw * k) };
  },
  /** Single-arm, single-stage exact binomial design (A'Hern): smallest n meeting alpha and power. */
  'single-arm-exact': (i) => {
    const p0 = num(i.p0) / 100, p1 = num(i.p1) / 100, a = num(i.alpha) / 100, pw = num(i.power) / 100;
    if (!(p1 > p0)) return { n: NaN, r: NaN, alpha: NaN, power: NaN };
    for (let n = 2; n <= 500; n++) {
      const t0 = upperTails(n, p0);
      let r = 0; while (r <= n && t0[r] > a) r++;
      if (r > n) continue;
      const t1 = upperTails(n, p1);
      if (t1[r] >= pw) return { n, r, alpha: t0[r] * 100, power: t1[r] * 100 };
    }
    return { n: NaN, r: NaN, alpha: NaN, power: NaN };
  },
  /** Cluster randomisation: design effect 1 + (m - 1) ICC. */
  'cluster': (i) => {
    const n = num(i.n), m = num(i.m), icc = num(i.icc);
    const de = 1 + (m - 1) * icc, N = ceilSafe(n * de);
    return { de, total: N, clusters: ceilSafe(N / m), perArm: Math.ceil(ceilSafe(N / m) / 2) };
  },
  /** 2x2 crossover vs parallel: n_crossover = n_parallel x (1 - rho) / 2. */
  'crossover': (i) => {
    const n = num(i.n), rho = num(i.rho);
    const nx = ceilSafe(n * (1 - rho) / 2);
    return { nCross: nx, nPar: n, saving: 100 * (1 - nx / n) };
  },
  /** FDA 2005: human equivalent dose by body surface area, then the maximum recommended starting dose. */
  'hed-mrsd': (i) => {
    const km = KM[String(i.species)], noael = num(i.noael), sf = num(i.sf), w = num(i.weight);
    const hed = noael * km / 37;
    return { hed, hedM2: hed * 37, mrsd: hed / sf, mrsdMg: hed / sf * w, factor: 37 / km };
  },
  /** Minimal anticipated biological effect level: concentration for a target receptor occupancy, dosed into plasma volume. */
  'mabel-ro': (i) => {
    const kd = num(i.kd), ro = num(i.ro) / 100, mw = num(i.mw), vp = num(i.vp) / 1000 * num(i.weight);
    const c = kd * ro / (1 - ro);                       // nmol/L
    const mg = c * vp * mw * 1e-3;                     // nmol/L x L x kDa
    return { conc: c, concNgMl: c * mw, dose: mg, doseUgKg: mg * 1000 / num(i.weight) };
  },
  /** 3+3 operating characteristics at one dose level for a true DLT probability. */
  'three-plus-three': (i) => {
    const p = num(i.p) / 100, q = 1 - p;
    const p0 = q ** 3, p1 = 3 * p * q * q;
    const esc = p0 + p1 * q ** 3;
    return { escalate: esc * 100, stop: (1 - esc) * 100, expand: p1 * 100, expectedN: 3 + 3 * p1 };
  },
  /** Body surface area (Mosteller and DuBois) and absolute dose from mg/m2. */
  'bsa-dose': (i) => {
    const h = num(i.height), w = num(i.weight);
    const most = Math.sqrt(h * w / 3600), dub = 0.007184 * Math.pow(h, 0.725) * Math.pow(w, 0.425);
    return { mosteller: most, dubois: dub, dose: most * num(i.dose), doseKg: num(i.dose) * most / w };
  },
  /** Half-life from two concentrations in the elimination phase; accumulation and time to steady state. */
  'half-life': (i) => {
    const k = Math.log(num(i.c1) / num(i.c2)) / (num(i.t2) - num(i.t1));
    if (!(k > 0)) return { thalf: NaN, k: NaN, rac: NaN, t90: NaN, t97: NaN };
    const th = Math.LN2 / k;
    return { thalf: th, k, rac: 1 / (1 - Math.exp(-k * num(i.tau))), t90: 3.32 * th, t97: 5 * th };
  },
  /** Loading and maintenance doses for a target average steady-state concentration. */
  'loading-maintenance': (i) => {
    const css = num(i.css), cl = num(i.cl), vd = num(i.vd), f = num(i.f) / 100, tau = num(i.tau);
    return { maint: css * cl * tau / f, load: css * vd / f, thalf: Math.LN2 * vd / cl, rate: css * cl / f };
  },
  /** Cockcroft-Gault creatinine clearance and CKD-EPI 2021 eGFR (race-free). */
  'renal-function': (i) => {
    const age = num(i.age), w = num(i.weight), scr = num(i.scr), fem = i.sex === 'f';
    const cg = (140 - age) * w / (72 * scr) * (fem ? 0.85 : 1);
    const kap = fem ? 0.7 : 0.9, al = fem ? -0.241 : -0.302;
    const egfr = 142 * Math.pow(Math.min(scr / kap, 1), al) * Math.pow(Math.max(scr / kap, 1), -1.2) * Math.pow(0.9938, age) * (fem ? 1.012 : 1);
    return { cg, egfr, scrUmol: scr * 88.4 };
  },
  /** Bioequivalence 2x2 crossover sample size (TOST), t-based approximation. */
  'be-sample-size': (i) => {
    const cv = num(i.cv) / 100, theta = num(i.gmr) / 100, a = num(i.alpha) / 100, pw = num(i.power) / 100;
    const upper = i.limits === 'nti' ? 1.1111 : 1.25;
    const s2 = Math.log(1 + cv * cv), room = Math.log(upper) - Math.abs(Math.log(theta));
    if (room <= 0) return { evaluable: NaN, total: NaN, sw: NaN };
    // smallest even n whose TOST power (shifted central t approximation) reaches the target
    const lt = Math.abs(Math.log(theta)), D = Math.log(upper);
    const power = (n: number) => { const df = n - 2, se = Math.sqrt(2 * s2 / n), tc = qtExact(1 - a, df);
      return Math.max(0, pt((D - lt) / se - tc, df) + pt((D + lt) / se - tc, df) - 1); };
    let n = 4;
    while (n < 2000 && power(n) < pw) n += 2;
    const total = Math.ceil(n / (1 - num(i.dropout) / 100) / 2) * 2;
    return { evaluable: n, total, sw: Math.sqrt(s2) };
  },
  /** Simon two-stage design. */
  'simon': (i) => {
    const d = simonTwoStage(num(i.p0) / 100, num(i.p1) / 100, num(i.alpha) / 100, 1 - num(i.power) / 100, i.kind === 'minimax' ? 'minimax' : 'optimal');
    if (!d) return { r1: NaN, n1: NaN, r: NaN, n: NaN, en0: NaN, pet0: NaN, alpha: NaN, power: NaN };
    return { r1: d.r1, n1: d.n1, r: d.r, n: d.n, en0: d.en0, pet0: d.pet0 * 100, alpha: d.a * 100, power: d.pw * 100 };
  },
  /** Exact (Clopper-Pearson) confidence interval for a response rate. */
  'binomial-ci': (i) => {
    const x = Math.round(num(i.x)), n = Math.round(num(i.n));
    if (x > n) return { p: NaN, lo: NaN, hi: NaN, width: NaN };
    const [lo, hi] = clopperPearson(x, n, num(i.conf) / 100);
    return { p: 100 * x / n, lo: 100 * lo, hi: 100 * hi, width: 100 * (hi - lo) };
  },
  /** Chance of seeing a rare adverse event, and the rule of three. */
  'ae-detection': (i) => {
    const p = num(i.p) / 100, n = num(i.n), c = num(i.conf) / 100;
    return { prob: 100 * (1 - Math.pow(1 - p, n)), nNeeded: Math.ceil(Math.log(1 - c) / Math.log(1 - p)), upper0: 100 * (1 - Math.pow(1 - c, 1 / n)), rule3: 300 / n };
  },
  /** Risk difference, relative risk, odds ratio and NNT from two-arm event counts. */
  'risk-measures': (i) => {
    const ec = num(i.ec), nc = num(i.nc), et = num(i.et), nt = num(i.nt);
    if (ec > nc || et > nt) return { rc: NaN, rt: NaN, arr: NaN, arrLo: NaN, arrHi: NaN, rr: NaN, rrLo: NaN, rrHi: NaN, rrr: NaN, or: NaN, nnt: NaN };
    const rc = ec / nc, rt = et / nt, arr = rc - rt, se = Math.sqrt(rc * (1 - rc) / nc + rt * (1 - rt) / nt);
    const rr = rt / rc, sl = Math.sqrt(1 / et - 1 / nt + 1 / ec - 1 / nc);
    const or = (et / (nt - et)) / (ec / (nc - ec));
    return { rc: 100 * rc, rt: 100 * rt, arr: 100 * arr, arrLo: 100 * (arr - 1.96 * se), arrHi: 100 * (arr + 1.96 * se), rr, rrLo: rr * Math.exp(-1.96 * sl), rrHi: rr * Math.exp(1.96 * sl), rrr: 100 * (1 - rr), or, nnt: arr === 0 ? NaN : Math.ceil(1 / Math.abs(arr)) };
  },
  /** Hazard ratio to medians and landmark survival under exponential survival. */
  'hr-median': (i) => {
    const mc = num(i.medC), hr = num(i.hr), t = num(i.t), lc = Math.LN2 / mc;
    const sc = Math.exp(-lc * t), st = Math.pow(sc, hr);
    return { medT: mc / hr, gain: mc / hr - mc, sc: 100 * sc, st: 100 * st, diff: 100 * (st - sc) };
  },
  /** Classical group-sequential boundaries, equally spaced looks, two-sided alpha 5%. */
  'group-sequential': (i) => {
    const K = Math.round(num(i.looks)), poc = i.method === 'pocock';
    const C = (poc ? POCOCK : OBF)[K];
    const out: Outputs = {};
    for (let k = 1; k <= 5; k++) {
      const z = k > K ? NaN : poc ? C : C * Math.sqrt(K / k);
      out[`z${k}`] = z; out[`p${k}`] = k > K ? NaN : 2 * (1 - pnorm(z));
    }
    return out;
  },
  /** Holm and Hochberg adjusted p-values for up to five hypotheses. */
  'multiplicity': (i) => {
    const m = Math.round(num(i.m)), a = num(i.alpha) / 100;
    const ps = [i.p1, i.p2, i.p3, i.p4, i.p5].slice(0, m).map(num);
    const ord = ps.map((p, j) => [p, j]).sort((x, y) => x[0] - y[0]);
    const holm = new Array(m).fill(0), hoch = new Array(m).fill(0);
    let run = 0;
    ord.forEach(([p, j], r) => { run = Math.max(run, Math.min(1, (m - r) * p)); holm[j] = run; });
    let runH = 1;
    for (let r = m - 1; r >= 0; r--) { const [p, j] = ord[r]; runH = Math.min(runH, (m - r) * p); hoch[j] = Math.min(1, runH); }
    const out: Outputs = { bonf: a / m, nBonf: ps.filter(p => p <= a / m).length, nHolm: holm.filter(p => p <= a).length, nHoch: hoch.filter(p => p <= a).length };
    for (let j = 0; j < 5; j++) { out[`holm${j + 1}`] = j < m ? holm[j] : NaN; out[`hoch${j + 1}`] = j < m ? hoch[j] : NaN; }
    return out;
  },
  /** Recruitment: linear site activation over R months, then a constant rate per site. */
  'recruitment': (i) => {
    const N = num(i.n), S = num(i.sites), rate = num(i.rate), R = num(i.ramp), sf = num(i.sf) / 100;
    const full = S * rate, atRamp = full * R / 2;
    const T = N <= atRamp ? Math.sqrt(2 * N * R / full) : R + (N - atRamp) / full;
    return { months: T, screened: Math.ceil(N / (1 - sf)), perMonth: full, perSite: N / S };
  },
  /** Sites needed for a target enrolment period. */
  'sites-needed': (i) => {
    const N = num(i.n), T = num(i.months), rate = num(i.rate), R = Math.min(num(i.ramp), num(i.months));
    const S = ceilSafe(N / (rate * (T - R / 2)));
    return { sites: S, withBuffer: ceilSafe(S * (1 + num(i.buffer) / 100)), perSite: N / S };
  },
  /** Screening funnel from the number of completers required. */
  'screening-funnel': (i) => {
    const comp = num(i.completers), drop = num(i.dropout) / 100, sf = num(i.sf) / 100, pre = num(i.prescreen) / 100;
    const rand = ceilSafe(comp / (1 - drop)), scr = ceilSafe(rand / (1 - sf)), prescr = ceilSafe(scr / (1 - pre));
    return { randomised: rand, screened: scr, prescreened: prescr, failures: scr - rand };
  },
  /** Months to reach a target number of events, uniform accrual and exponential survival. */
  'event-projection': (i) => {
    const N = num(i.n), A = num(i.accrual), k = num(i.ratio), lc = Math.LN2 / num(i.medC), lt = lc * num(i.hr), D = num(i.events);
    const nc = N / (1 + k), ntr = N - nc;
    const E = (T: number) => nc * eventsBy(T, A, lc) + ntr * eventsBy(T, A, lt);
    if (E(600) < D) return { months: NaN, atAccrual: E(A), afterAccrual: NaN, maxEvents: E(600) };
    let lo = 0, hi = 600;
    for (let it = 0; it < 80; it++) { const m = (lo + hi) / 2; if (E(m) < D) lo = m; else hi = m; }
    return { months: hi, atAccrual: E(A), afterAccrual: Math.max(0, hi - A), maxEvents: E(600) };
  },
  /** Key study milestones in months from first patient in. */
  'study-timeline': (i) => {
    const lpi = num(i.enrol), lplv = lpi + num(i.treat) + num(i.fu), dbl = lplv + num(i.dbl), csr = dbl + num(i.csr);
    return { lpi, lplv, dbl, topline: dbl + num(i.tlr), csr };
  },
  /** Investigational product kits for a parallel trial. */
  'drug-supply': (i) => {
    const visits = ceilSafe(num(i.weeks) / num(i.interval));
    const patientKits = num(i.n) * visits * num(i.kits);
    const total = ceilSafe(patientKits * (1 + num(i.overage) / 100) + num(i.sites) * num(i.buffer));
    return { visits, patientKits, total, perSite: total / num(i.sites) };
  },
  /** Visit windows in study days (Day 1 = first dose). */
  'visit-window': (i) => {
    const unit = i.unit === 'd' ? 1 : 7, target = 1 + num(i.when) * unit, w = num(i.window);
    return { target, earliest: target - w, latest: target + w };
  },
};
