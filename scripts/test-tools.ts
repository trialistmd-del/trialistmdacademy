// Checks each calculator engine against published or hand-computed reference values.
// Run:  node --experimental-strip-types --no-warnings scripts/test-tools.ts
import fs from 'node:fs';
import path from 'node:path';
import { engines, simonTwoStage, qt, pnorm } from '../lib/tools.ts';

let fails = 0;
const near = (name: string, got: number, want: number, tol: number) => {
  const ok = Math.abs(got - want) <= tol;
  if (!ok) fails++;
  console.log(`${ok ? 'PASS' : 'FAIL'} ${name}: got ${got.toFixed(4)}, want ${want} ± ${tol}`);
};
// Records which engines have a reference check, so a new engine without one fails the run.
const tested = new Set<string>();
const e = new Proxy(engines, { get(t, k: string) { tested.add(k); return t[k]; } });

near('qt(0.95, 22)', qt(0.95, 22), 1.7171, 0.001);
near('qt(0.975, 10)', qt(0.975, 10), 2.2281, 0.002);
near('pnorm(1.96)', pnorm(1.96), 0.975, 0.0002);

// Schoenfeld: HR 0.7, 2-sided 5%, 80% power, 1:1 -> 247 events
let r = e['survival-events']({ hr: 0.7, ratio: 1, alpha: 5, sides: '2', power: 80, medC: 12, accrual: 24, followup: 12, dropout: 0 });
near('Schoenfeld events HR 0.7', r.events, 247, 0);
// NI proportions: 80% both arms, margin 10, one-sided 2.5%, 90% power -> 337 per arm
r = e['ni-proportions']({ pc: 80, pt: 80, margin: 10, alpha: 2.5, power: 90, ratio: 1, dropout: 0 });
near('NI proportions per arm', r.nControl, 337, 0);
// Simon 1989: p0 .2 p1 .4 a .05 b .2 optimal 3/13, 12/43, EN0 20.6 ; minimax 4/18, 10/33, EN0 22.3
let d = simonTwoStage(0.2, 0.4, 0.05, 0.2, 'optimal')!;
near('Simon optimal r1', d.r1, 3, 0); near('Simon optimal n1', d.n1, 13, 0); near('Simon optimal r', d.r, 12, 0); near('Simon optimal n', d.n, 43, 0); near('Simon optimal EN0', d.en0, 20.6, 0.05);
d = simonTwoStage(0.2, 0.4, 0.05, 0.2, 'minimax')!;
near('Simon minimax r1', d.r1, 4, 0); near('Simon minimax n1', d.n1, 18, 0); near('Simon minimax r', d.r, 10, 0); near('Simon minimax n', d.n, 33, 0); near('Simon minimax EN0', d.en0, 22.3, 0.05);
// Simon 1989 p0 .1 p1 .3 a .05 b .2 optimal 1/10, 5/29 ; minimax 1/15, 5/25
d = simonTwoStage(0.1, 0.3, 0.05, 0.2, 'optimal')!;
near('Simon(0.1,0.3) optimal n1', d.n1, 10, 0); near('Simon(0.1,0.3) optimal n', d.n, 29, 0); near('Simon(0.1,0.3) optimal r', d.r, 5, 0);
d = simonTwoStage(0.1, 0.3, 0.05, 0.2, 'minimax')!;
near('Simon(0.1,0.3) minimax n1', d.n1, 15, 0); near('Simon(0.1,0.3) minimax n', d.n, 25, 0); near('Simon(0.1,0.3) minimax r', d.r, 5, 0);
// 3+3 at 20% DLT -> escalate 0.709
r = e['three-plus-three']({ p: 20 }); near('3+3 escalate at 20%', r.escalate, 70.9, 0.1);
// HED rat NOAEL 50 mg/kg -> 8.11 mg/kg (Km 6/37); MRSD /10 x 60 kg = 48.6 mg
r = e['hed-mrsd']({ species: 'rat', noael: 50, sf: 10, weight: 60 }); near('HED rat 50', r.hed, 8.108, 0.01); near('MRSD mg', r.mrsdMg, 48.65, 0.1);
// CKD-EPI 2021: 60 y man, Scr 1.0 -> 86 ; CG 70 kg -> 77.8
r = e['renal-function']({ age: 60, sex: 'm', weight: 70, scr: 1.0 }); near('CKD-EPI 2021', r.egfr, 86.2, 0.5); near('Cockcroft-Gault', r.cg, 77.8, 0.1);
// Mosteller 170 cm 70 kg = 1.818
r = e['bsa-dose']({ height: 170, weight: 70, dose: 100 }); near('Mosteller BSA', r.mosteller, 1.818, 0.002); near('DuBois BSA', r.dubois, 1.810, 0.005);
// BE: CV 25%, GMR 0.95, 80% power -> 28 (PowerTOST sampleN.TOST)
r = e['be-sample-size']({ cv: 25, gmr: 95, power: 80, alpha: 5, limits: 'std', dropout: 0 }); near('BE n CV25 GMR0.95 80%', r.evaluable, 28, 0);
r = e['be-sample-size']({ cv: 30, gmr: 95, power: 80, alpha: 5, limits: 'std', dropout: 0 }); near('BE n CV30 GMR0.95 80%', r.evaluable, 40, 0);
r = e['be-sample-size']({ cv: 20, gmr: 95, power: 90, alpha: 5, limits: 'std', dropout: 0 }); near('BE n CV20 GMR0.95 90%', r.evaluable, 26, 0);
r = e['be-sample-size']({ cv: 30, gmr: 90, power: 80, alpha: 5, limits: 'std', dropout: 0 }); near('BE n CV30 GMR0.90 80% (exact 78; approximation within 2)', r.evaluable, 78, 2);
// Clopper-Pearson 7/20: 15.4% to 59.2%
r = e['binomial-ci']({ x: 7, n: 20, conf: 95 }); near('CP lower 7/20', r.lo, 15.39, 0.05); near('CP upper 7/20', r.hi, 59.22, 0.05);
// Exact single-arm p0 .2 p1 .4 a .05 power .8: n 35, at least 12 responses (checked by direct binomial sums)
r = e['single-arm-exact']({ p0: 20, p1: 40, alpha: 5, power: 80 }); near("A'Hern n", r.n, 35, 0); near("A'Hern r", r.r, 12, 0);
// OBF K=3: 3.471, 2.454, 2.004
r = e['group-sequential']({ method: 'obf', looks: 3 }); near('OBF z1', r.z1, 3.471, 0.003); near('OBF z3', r.z3, 2.004, 0.001);
// Holm: p = .01, .04, .03 -> adj .03, .06, .06 ; Hochberg -> .03, .04, .04
r = e['multiplicity']({ m: 3, alpha: 5, p1: 0.01, p2: 0.04, p3: 0.03, p4: 1, p5: 1 });
near('Holm H1', r.holm1, 0.03, 1e-9); near('Holm H2', r.holm2, 0.06, 1e-9); near('Holm H3', r.holm3, 0.06, 1e-9);
near('Hochberg H2', r.hoch2, 0.04, 1e-9); near('Hochberg H3', r.hoch3, 0.04, 1e-9);
// Recruitment: 300 pts, 30 sites, 0.5/site/mo, 6 mo ramp -> ramp yields 45, then 15/mo: 6 + 255/15 = 23 mo
r = e['recruitment']({ n: 300, sites: 30, rate: 0.5, ramp: 6, sf: 20 }); near('Recruitment months', r.months, 23, 1e-9); near('Screened', r.screened, 375, 0);
r = e['sites-needed']({ n: 300, months: 23, rate: 0.5, ramp: 6, buffer: 0 }); near('Sites needed', r.sites, 30, 0);
// Event projection sanity: with no censoring, all events eventually occur
r = e['event-projection']({ n: 400, accrual: 24, ratio: 1, medC: 12, hr: 0.7, events: 300 }); near('Max events -> N', r.maxEvents, 400, 0.5);
// Risk measures: 20/100 vs 10/100 -> ARR 10, RR 0.5, NNT 10
r = e['risk-measures']({ ec: 20, nc: 100, et: 10, nt: 100 }); near('ARR', r.arr, 10, 1e-9); near('RR', r.rr, 0.5, 1e-9); near('NNT', r.nnt, 10, 0);
// Half-life: 100 -> 50 over 6 h -> 6 h
r = e['half-life']({ c1: 100, t1: 2, c2: 50, t2: 8, tau: 12 }); near('Half-life', r.thalf, 6, 1e-9); near('Accumulation tau 12', r.rac, 4 / 3, 1e-9);
// Rule of three: 0 in 100 -> 3%
r = e['ae-detection']({ p: 1, n: 300, conf: 95 }); near('P(>=1) 1% in 300', r.prob, 95.10, 0.05); near('n for 95% at 1%', r.nNeeded, 299, 0);
// MABEL: Kd 1 nM, RO 10%, 150 kDa, 40 mL/kg, 70 kg -> 0.0467 mg
r = e['mabel-ro']({ kd: 1, ro: 10, mw: 150, vp: 40, weight: 70 }); near('MABEL dose mg', r.dose, 0.04667, 0.0001);

// --- reference values for the remaining engines (hand-computed from the textbook formulas) ---
// Two means: delta 5, SD 10, 2-sided 5%, 80% power, 1:1 -> 2(1.96+0.8416)^2 x 4 = 62.8 -> 63 per arm
r = e['two-means']({ delta: 5, sd: 10, alpha: 5, sides: '2', power: 80, ratio: 1, dropout: 0 }); near('Two means per arm', r.nControl, 63, 0);
// Two proportions: 60% vs 40%, 2-sided 5%, 80% power -> 97 per arm (Fleiss, no continuity correction)
r = e['two-proportions']({ p1: 60, p2: 40, alpha: 5, sides: '2', power: 80, ratio: 1, dropout: 0 }); near('Two proportions per arm', r.nControl, 97, 0);
// NI means: true diff 0, SD 10, margin 5, 1-sided 2.5%, 90% power -> 2(1.96+1.2816)^2 x 4 = 84.1 -> 85
r = e['ni-means']({ kind: 'ni', delta: 0, sd: 10, margin: 5, alpha: 2.5, power: 90, ratio: 1, dropout: 0 }); near('NI means per arm', r.nControl, 85, 0);
// Equivalence (TOST): diff 0, SD 10, margin 5, 5%, 80% power -> 2(1.645+1.2816)^2 x 4 = 68.5 -> 69
r = e['ni-means']({ kind: 'eq', delta: 0, sd: 10, margin: 5, alpha: 5, power: 80, ratio: 1, dropout: 0 }); near('Equivalence per arm', r.nControl, 69, 0);
// Cluster: 200 patients, 20 per cluster, ICC 0.05 -> DE 1.95, 390 patients, 20 clusters
r = e['cluster']({ n: 200, m: 20, icc: 0.05 }); near('Design effect', r.de, 1.95, 1e-9); near('Cluster total', r.total, 390, 0); near('Clusters', r.clusters, 20, 0);
// Crossover: 100 parallel, within-subject correlation 0.6 -> 100 x 0.4 / 2 = 20
r = e['crossover']({ n: 100, rho: 0.6 }); near('Crossover n', r.nCross, 20, 0); near('Crossover saving %', r.saving, 80, 1e-9);
// Loading/maintenance: Css 10 mg/L, CL 5 L/h, Vd 50 L, F 100%, tau 12 h -> 600 mg q12h, 500 mg load, t1/2 6.93 h
r = e['loading-maintenance']({ css: 10, cl: 5, vd: 50, f: 100, tau: 12 }); near('Maintenance dose', r.maint, 600, 1e-9); near('Loading dose', r.load, 500, 1e-9); near('t1/2 from CL and Vd', r.thalf, 6.931, 0.001);
// Simon engine wrapper (inputs in %): same as Simon 1989 optimal 3/13, 12/43
r = e['simon']({ p0: 20, p1: 40, alpha: 5, power: 80, kind: 'optimal' }); near('Simon engine n1', r.n1, 13, 0); near('Simon engine n', r.n, 43, 0);
// HR to medians: control 12 mo, HR 0.75 -> 16 mo; 12-mo survival 50% vs 0.5^0.75 = 59.46%
r = e['hr-median']({ medC: 12, hr: 0.75, t: 12 }); near('Median on treatment', r.medT, 16, 1e-9); near('12-mo survival treated', r.st, 59.46, 0.01);
// Screening funnel: 100 completers, 20% dropout, 30% screen failure, 50% pre-screen loss -> 125, 179, 358
r = e['screening-funnel']({ completers: 100, dropout: 20, sf: 30, prescreen: 50 }); near('Randomised', r.randomised, 125, 0); near('Screened', r.screened, 179, 0); near('Pre-screened', r.prescreened, 358, 0);
// Timeline: enrol 18, treat 12, follow-up 6, lock 2, topline 1, CSR 4 -> LPLV 36, DBL 38, topline 39, CSR 42
r = e['study-timeline']({ enrol: 18, treat: 12, fu: 6, dbl: 2, tlr: 1, csr: 4 }); near('LPLV', r.lplv, 36, 0); near('Topline', r.topline, 39, 0); near('CSR', r.csr, 42, 0);
// Drug supply: 100 patients, 24 weeks, dispensing every 4 weeks, 1 kit, 20% overage, 10 sites x 5 buffer -> 770
r = e['drug-supply']({ n: 100, weeks: 24, interval: 4, kits: 1, overage: 20, sites: 10, buffer: 5 }); near('Kits total', r.total, 770, 0);
// Visit window: week 4 +/- 3 days -> Day 29 (26 to 32)
r = e['visit-window']({ unit: 'w', when: 4, window: 3 }); near('Visit target day', r.target, 29, 0); near('Earliest', r.earliest, 26, 0); near('Latest', r.latest, 32, 0);

// Dropout inflation must not round 100.00000000000001 up: 90 evaluable, 10% dropout -> 100
r = e['two-means']({ delta: 1, sd: 1, alpha: 5, sides: '2', power: 80, ratio: 1, dropout: 10 }); near('Dropout inflation (16 -> 18)', r.nControl, 18, 0);

// --- every published tool: default inputs give finite numbers for every output it shows ---
const ROOT = path.join(process.cwd(), 'content');
const manifest = JSON.parse(fs.readFileSync(path.join(ROOT, 'manifest.json'), 'utf8'));
let toolCount = 0;
for (const t of manifest.tools.filter((x: { status: string }) => x.status !== 'draft')) {
  const def = JSON.parse(fs.readFileSync(path.join(ROOT, t.file), 'utf8'));
  const inputs = Object.fromEntries(def.inputs.map((x: { id: string; default: number | string }) => [x.id, x.default]));
  let out: Record<string, number> = {};
  try { out = engines[def.engine](inputs); } catch (err) { fails++; console.log(`FAIL ${def.id}: engine threw ${(err as Error).message}`); continue; }
  const bad = def.outputs.filter((o: { id: string }) => !Number.isFinite(out[o.id])).map((o: { id: string }) => o.id);
  // Optional slots (looks 4-5, hypotheses 4-5) are blank by design when not used.
  const optional = bad.filter((id: string) => /^(z|p|holm|hoch)[1-5]$/.test(id));
  const real = bad.filter((id: string) => !optional.includes(id));
  toolCount++;
  if (real.length) { fails++; console.log(`FAIL ${def.id}: non-finite outputs at defaults: ${real.join(', ')}`); }
  // Every input at its min and max: the engine must not throw.
  for (const inp of def.inputs.filter((x: { type: string; min?: number; max?: number }) => x.type === 'number')) {
    for (const v of [inp.min, inp.max]) if (v !== undefined) {
      try { engines[def.engine]({ ...inputs, [inp.id]: v }); } catch (err) { fails++; console.log(`FAIL ${def.id}: ${inp.id}=${v} threw ${(err as Error).message}`); }
    }
  }
}
console.log(`Checked defaults and input limits for ${toolCount} tools`);

// --- coverage: every registered engine has at least one reference check above ---
const untested = Object.keys(engines).filter(k => !tested.has(k));
if (untested.length) { fails++; console.log(`FAIL engines without a reference check: ${untested.join(', ')}`); }
else console.log(`All ${Object.keys(engines).length} engines have reference checks`);
console.log(fails ? `${fails} FAILED` : 'All engine checks passed');
process.exit(fails ? 1 : 0);
