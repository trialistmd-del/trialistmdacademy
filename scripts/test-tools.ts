// Checks each calculator engine against published or hand-computed reference values.
// Run:  node --experimental-strip-types --no-warnings scripts/test-tools.ts
import { engines, simonTwoStage, qt, pnorm } from '../lib/tools.ts';

let fails = 0;
const near = (name: string, got: number, want: number, tol: number) => {
  const ok = Math.abs(got - want) <= tol;
  if (!ok) fails++;
  console.log(`${ok ? 'PASS' : 'FAIL'} ${name}: got ${got.toFixed(4)}, want ${want} ± ${tol}`);
};
const e = engines;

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
console.log(fails ? `${fails} FAILED` : 'All engine checks passed');
process.exit(fails ? 1 : 0);
