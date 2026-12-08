import sys; sys.path.insert(0, './lib'); sys.path.insert(0, './vols')
from tmd_no import *
from infocus import infocus, QA_CSS

def build(ready):
    S = lambda doi, pmid: f' · doi:{doi} · PMID {pmid}'
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>Adaptive designs: changing a trial by plan, not by improvisation</h2>\n  <div style="margin-top:16px"></div>' + col(
        'An <b>adaptive design</b> allows prospectively planned modifications to a trial based on accumulating data. The key word is <b>prospectively</b>: the rule for every change is written into the protocol and statistical analysis plan before anyone sees unblinded results. FDA guidance on adaptive designs was finalized in November 2019; the ICH E20 draft guideline was endorsed on 25 June 2025 and released for public consultation.',
        'Common adaptations: <b>group-sequential stopping</b> for benefit or futility (SPRINT, JUPITER), <b>seamless Phase II/III</b> with dose selection at an interim (INHANCE), <b>response-adaptive randomization</b> (ECMO, REMAP-CAP), <b>Bayesian adaptive dose allocation</b> (ASTIN), and sample-size re-estimation or enrichment (not shown here).',
        'Every adaptation needs three safeguards: control of the type I error (or, for Bayesian designs, simulated operating characteristics), protection of trial integrity (an independent data monitoring committee sees unblinded data; the sponsor does not), and a pre-specified decision rule.')
    primer += schem('The generic adaptive cycle', [
        [B('Pre-specified design and decision rules', 'protocol + SAP + simulations')],
        [B('Enrol and treat', c='a1')],
        [B('Interim analysis by independent statistician / DMC', 'sponsor stays blinded', c='key')],
        [B('Stop for benefit', c='end'), B('Stop for futility', c='a2'), B('Drop arms / change allocation', c='a3'), B('Continue unchanged', c='a1')],
        [B('Final analysis that accounts for the adaptation', c='end')],
    ])
    primer += '<h3>The arithmetic: spending α across interim looks</h3>' + col(
        'Testing the same accumulating data repeatedly at p &lt; 0.05 inflates the false-positive rate. A <b>group-sequential</b> design sets stricter boundaries at each look. With an <b>O’Brien–Fleming</b> boundary, the critical z at information fraction t is about C/√t: very strict early, close to 1.96 at the end. <b>Pocock</b> uses the same boundary at every look. The <b>Lan–DeMets</b> spending function (used in SPRINT) lets looks occur at unplanned times.',
        'With 4 equally spaced looks and two-sided α = 0.05, the O’Brien–Fleming constant is about 2.024: the boundaries are z = 4.05, 2.86, 2.34 and 2.02 (nominal p ≈ 0.00005, 0.004, 0.019, 0.043). The tool lists boundaries for 2–5 looks and shows the α spent by the Lan–DeMets O’Brien–Fleming-type function at any information fraction.')
    primer += '''
  <form class="calc tool" id="t7" onsubmit="return false" aria-label="Group-sequential boundaries">
    <p class="cgroup">Group-sequential boundaries (two-sided α = 0.05, equally spaced looks)</p>
    <div><label for="t7-k">Number of looks (2–5)</label><input id="t7-k" type="number" min="2" max="5" step="1" value="4"></div>
    <div><label for="t7-t">Information fraction for α-spending (0–1)</label><input id="t7-t" type="number" min="0.01" max="1" step="0.01" value="0.5"></div>
    <div class="out full" id="t7-o" aria-live="polite"></div>
    <details class="steps full" open><summary>Boundaries at each look</summary><div class="scroll" id="t7-tab"></div></details>
  </form>
  <p class="fnote">Constants (two-sided α 0.05): O’Brien–Fleming C = 1.977, 2.004, 2.024, 2.040 and Pocock C = 2.178, 2.289, 2.361, 2.413 for 2–5 looks (standard tables, Jennison and Turnbull). O’Brien–Fleming boundary at look k of K = C·√(K/k). Lan–DeMets O’Brien–Fleming-type spending: α(t) = 2 − 2Φ(1.96/√t). Nominal p is two-sided.</p>'''
    primer += '<h3>Planning an adaptive trial, step by step</h3>' + steplist([
        ('Name the adaptation.', 'Stopping, arm-dropping, allocation, sample size or population.'),
        ('Write the decision rule.', 'Boundaries, posterior thresholds, selection criteria.'),
        ('Simulate.', 'Show type I error, power and expected sample size across scenarios.'),
        ('Firewall the data.', 'Independent statistician and DMC; sponsor blinded.'),
        ('Plan the final analysis.', 'Combination tests, adjusted estimates or Bayesian model.'),
        ('Agree with regulators early.', 'Especially for confirmatory trials.'),
    ])
    tool_js = r'''
  (function(){ if(!$('t7')) return;
    function Phi(z){ var t=1/(1+0.2316419*Math.abs(z)), d=0.3989423*Math.exp(-z*z/2), p=d*t*(0.3193815+t*(-0.3565638+t*(1.781478+t*(-1.821256+t*1.330274)))); return z>0?1-p:p; }
    var OBF={2:1.977,3:2.004,4:2.024,5:2.040}, POC={2:2.178,3:2.289,4:2.361,5:2.413};
    function run(){
      var K=Math.round(num('t7-k')), t=num('t7-t'), o=$('t7-o');
      if(!(K>=2&&K<=5)){ o.innerHTML='<p>Choose 2 to 5 looks.</p>'; $('t7-tab').innerHTML=''; return; }
      var h='<table class="ttab"><thead><tr><th>Look</th><th>Information</th><th>O’Brien–Fleming z</th><th>nominal p</th><th>Pocock z</th><th>nominal p</th></tr></thead><tbody>';
      for(var k=1;k<=K;k++){ var z=OBF[K]*Math.sqrt(K/k), zp=POC[K];
        h+='<tr><td>'+k+'</td><td>'+f(k/K,2)+'</td><td>'+f(z,2)+'</td><td>'+(2*(1-Phi(z))).toPrecision(2)+'</td><td>'+f(zp,2)+'</td><td>'+(2*(1-Phi(zp))).toPrecision(2)+'</td></tr>'; }
      $('t7-tab').innerHTML=h+'</tbody></table>';
      if(t>0&&t<=1){ var a=2-2*Phi(1.96/Math.sqrt(t));
        o.innerHTML='<div><b>'+a.toPrecision(2)+'</b><span>α spent by information fraction '+t+' (Lan–DeMets, O’Brien–Fleming type)</span></div><div><b>'+f(OBF[K],3)+'</b><span>O’Brien–Fleming constant for '+K+' looks</span></div>';
      } else o.innerHTML='<p>Enter an information fraction between 0 and 1.</p>';
    }
    bindTool('t7', run);
  })();
'''

    tl_sprint = gantt('SPRINT: enrolment, intervention and the stop decision (calendar years)', [
        ('Enrolment', 'Nov 2010 – Mar 2013', 2010.83, 2013.2, 1, '9361 enrolled'),
        ('Blood-pressure intervention', 'until DSMB stop', 2010.83, 2015.63, 3, 'median 3.26 y'),
        ('DSMB recommendation accepted', '20 Aug 2015', 2015.63, 2015.63, 2, 'boundary crossed twice'),
        ('Planned average follow-up', '5 years (max 6)', 2010.83, 2016.9, 'n', 'planned')],
        2010.5, 2017, [(2011, '2011'), (2012, '2012'), (2013, '2013'), (2014, '2014'), (2015, '2015'), (2016, '2016')],
        note='From the full text: interim analyses at each DSMB meeting with Lan–DeMets O’Brien–Fleming-type boundaries; the primary outcome exceeded the boundary at two consecutive looks. The last bar marks the planned average follow-up from the end of 2010 for scale only; individual follow-up depended on entry date.', label_w=240)
    c1 = chapter('sprint', 1, 'Group-sequential · Stopped early for benefit · Strategy trial',
        'SPRINT · Stopping when the boundary is crossed',
        'SPRINT Research Group. N Engl J Med 2015;373:2103–16 · NCT01206062' + S('10.1056/NEJMoa1511939', 26551272),
        [('Randomized', '9361', 'high CV risk, no diabetes'), ('Targets', '&lt; 120 vs &lt; 140', 'mm Hg systolic'), ('Primary HR', '0.75', '0.64–0.89'),
         ('Death HR', '0.73', '0.60–0.90'), ('Stopped at', '3.26 y', 'median, of planned 5')],
        schem('SPRINT: two strategies, monitored at every DSMB meeting', [
            [B('SBP ≥ 130 mm Hg, increased CV risk, no diabetes')],
            [B('Intensive: target &lt; 120 mm Hg', c='a1'), B('Standard: target &lt; 140 mm Hg', c='a2')],
            [B('Interim looks: Lan–DeMets O’Brien–Fleming-type boundaries', c='key')],
            [B('Boundary exceeded twice → intervention stopped', c='end')],
        ]),
        [('Design', 'Open-label randomized strategy trial with blinded outcome adjudication; group-sequential monitoring'), ('Population', '9361 adults, SBP ≥ 130 mm Hg, increased CV risk, no diabetes'),
         ('Arms', 'Intensive (SBP &lt; 120) vs standard (SBP &lt; 140)'), ('Primary outcome', 'MI, other ACS, stroke, heart failure or CV death'),
         ('Planned size', '9250, 88.7% power for a 20% effect at 2.2%/year'), ('Result', '1.65% vs 2.19% per year; HR 0.75 (0.64–0.89); all-cause death HR 0.73 (0.60–0.90)')],
        forest('SPRINT: intensive vs standard', [('Primary composite', '1.65 vs 2.19 %/yr', 0.75, 0.64, 0.89, 1), ('All-cause death', '', 0.73, 0.60, 0.90, 1)], left='Favours intensive', right='Favours standard', lo=0.5, hi=1.2, ticks=[0.5, 0.75, 1.0]),
        col('Serious adverse events of hypotension, syncope, electrolyte abnormalities and acute kidney injury or failure were more frequent with intensive treatment; injurious falls were not.'),
        [('Why stop early.', 'Crossing an O’Brien–Fleming-type boundary at two consecutive looks meant the benefit was very unlikely to be chance; continuing would have withheld a beneficial strategy.'),
         ('Why the spending function.', 'DSMB meetings were not at fixed information fractions; Lan–DeMets spending lets the boundary adjust to when looks actually happen.')],
        ('effects from stopped trials may be inflated.', 'Trials stopped early for benefit tend to overestimate the effect size; the more events at the stop, the smaller the bias.'),
        levers('SPRINT', 'Classic frequentist group-sequential monitoring.', [['Boundary', 'O’Brien–Fleming type', 'Pocock', 'Hard to stop early.'], ['Timing', 'Lan–DeMets spending', 'Fixed looks', 'Flexible.'], ['Blinding', 'Open, adjudicated', 'Double-blind', 'Strategy trial.']]),
        proscons(['Large, robust stop.', 'Flexible monitoring.', 'Clear rule.'], ['Possible overestimation.', 'Open-label.', 'Higher AE rates with intensive.']),
        ['SPRINT Research Group. A randomized trial of intensive versus standard blood-pressure control. N Engl J Med 2015;373:2103–16. doi:10.1056/NEJMoa1511939'], timeline=tl_sprint)

    c2 = chapter('jupiter', 2, 'Event-driven · Stopped early for benefit · Biomarker-selected primary prevention',
        'JUPITER · An early stop and the debate it started',
        'Ridker PM, Danielson E, Fonseca FAH, et al. N Engl J Med 2008;359:2195–207 · NCT00239681' + S('10.1056/NEJMoa0807646', 18997196),
        [('Randomized', '17,802', 'LDL &lt; 130 mg/dL, hsCRP ≥ 2'), ('Drug', 'Rosuvastatin 20 mg', 'vs placebo'), ('Primary HR', '0.56', '0.46–0.69'),
         ('Stopped at', '1.9 y', 'median (max 5.0)'), ('Events/100 PY', '0.77 vs 1.36', 'rosuvastatin vs placebo')],
        schem('JUPITER: two arms, stopped at an interim', [
            [B('Apparently healthy adults: LDL &lt; 130 mg/dL and hsCRP ≥ 2 mg/L')],
            [B('Rosuvastatin 20 mg daily', c='a1'), B('Placebo', c='a2')],
            [B('Stopped after median 1.9 years', c='key')],
            [B('Primary: MI, stroke, revascularization, unstable angina or CV death', c='end')],
        ]),
        [('Design', 'Randomized, double-blind, placebo-controlled'), ('Population', '17,802 men and women, LDL &lt; 130 mg/dL, hsCRP ≥ 2.0 mg/L'),
         ('Primary end point', 'MI, stroke, arterial revascularization, hospitalization for unstable angina, or CV death'),
         ('Result', '0.77 vs 1.36 per 100 person-years; HR 0.56 (0.46–0.69); death from any cause HR 0.80 (0.67–0.97)'), ('Effect on markers', 'LDL −50%, hsCRP −37%')],
        forest('JUPITER: rosuvastatin vs placebo', [('Primary end point', '0.77 vs 1.36', 0.56, 0.46, 0.69, 1), ('Myocardial infarction', '', 0.46, 0.30, 0.70, 1), ('Stroke', '', 0.52, 0.34, 0.79, 1),
            ('Revasc. or unstable angina', '', 0.53, 0.40, 0.70, 1), ('MI, stroke or CV death', '', 0.53, 0.40, 0.69, 1), ('Death from any cause', '', 0.80, 0.67, 0.97, 1)], left='Favours rosuvastatin', right='Favours placebo', lo=0.2, hi=1.5, ticks=[0.25, 0.5, 1.0]),
        col('No significant increase in myopathy or cancer; higher incidence of physician-reported diabetes with rosuvastatin.'),
        [('Why it matters for adaptive design.', 'Early stopping answers the primary question quickly but leaves less information on long-term safety and on secondary outcomes; the diabetes signal emerged with limited follow-up.'),
         ('Interpreting large early effects.', 'A hazard ratio of 0.56 after 1.9 years is larger than many statin trials; truncated trials tend to overestimate benefit.')],
        ('limited long-term data.', 'Median 1.9 years of a planned longer follow-up; long-term risk–benefit was not observed in-trial.'),
        levers('JUPITER', 'A conventional trial with an interim stop.', [['Stop', 'Early for benefit', 'Run to completion', 'Faster answer, less safety data.'], ['Population', 'hsCRP-selected', 'LDL-selected', 'New population.'], ['Size', '17,802', 'Smaller', 'Event-driven power.']]),
        proscons(['Clear answer quickly.', 'Large and blinded.', 'All components consistent.'], ['Truncation bias possible.', 'Short follow-up.', 'Diabetes signal.']),
        ['Ridker PM, Danielson E, Fonseca FAH, et al. Rosuvastatin to prevent vascular events in men and women with elevated C-reactive protein. N Engl J Med 2008;359:2195–207. doi:10.1056/NEJMoa0807646'])

    tl_inh = gantt('INHANCE: two stages in one trial (weeks)', [
        ('Stage 1: 7 arms', 'indacaterol ×4, formoterol, placebo, tiotropium', 0, 2, 1, '14 days'),
        ('Interim dose selection', 'independent statistician + DMC', 2, 2, 2, 'select 2 doses'),
        ('Stage 2: continuing arms', 'indacaterol 150, 300, tiotropium, placebo', 2, 26, 3, '26 weeks of treatment'),
        ('Dropped after selection', '75 µg, 600 µg, formoterol', 2, 2, 'n', 'discontinued')],
        0, 27, [(0, '0'), (2, '2'), (12, '12'), (26, '26')],
        note='Barnes 2010: dose selection after 14 days of treatment; selected doses continued into a 26-week stage; non-selected doses and formoterol stopped. Donohue 2010 reports the 26-week results for 1683 patients in the four continuing arms (primary end point trough FEV₁ at week 12). Whether stage-1 patients in continuing arms count toward stage 2 is not stated in the abstracts.', label_w=250)
    c3 = chapter('inhance', 3, 'Adaptive seamless Phase II/III · Dose selection at interim · Inhaled',
        'INHANCE · Dose-finding and confirmation in one trial',
        'Barnes PJ, Pocock SJ, Magnussen H, et al. Pulm Pharmacol Ther 2010;23:165–71' + S('10.1016/j.pupt.2010.01.003', 20080201) + '; Donohue JF, et al. Am J Respir Crit Care Med 2010;182:155–62 · NCT00463567' + S('10.1164/rccm.200910-1500OC', 20463178),
        [('Stage 1', '801', 'patients evaluated'), ('Stage 1 arms', '7', 'four indacaterol doses + 3 controls'), ('Doses selected', '150 · 300 µg', '150 µg lowest effective'),
         ('Randomized (Donohue)', '1683', 'four continuing arms'), ('Trough FEV₁, wk 12', '+180 mL', 'both doses vs placebo; tiotropium +140')],
        schem('INHANCE: seamless design', [
            [B('Moderate-to-severe COPD')],
            [B('Indacaterol 75 · 150 · 300 · 600 µg', c='a1'), B('Formoterol 12 µg bid', c='a3'), B('Placebo', c='a2'), B('Tiotropium 18 µg (open)', c='a3')],
            [B('Day 14 interim: DMC selects 2 doses by pre-set criteria', 'sponsor, investigators, patients blinded', c='key')],
            [B('Indacaterol 150 · 300 µg', c='a1'), B('Placebo', c='a2'), B('Tiotropium', c='a3')],
            [B('26 weeks; primary: trough FEV₁ at week 12', c='end')],
        ]),
        [('Design', 'Two-stage adaptive seamless Phase IIb/III'), ('Selection rule', 'Dose must exceed clinical relevance thresholds (trough FEV₁ 140 mL; FEV₁ AUC₁₋₄ₕ 220 mL vs placebo) or beat the better of tiotropium/formoterol, plus all safety data'),
         ('Firewall', 'Independent statistician and DMC; sponsor, investigators and patients blinded to results'), ('Selection', '150 µg lowest effective dose; 150 and 300 µg continued'),
         ('Stage 2 result', 'Trough FEV₁ +180 mL with both doses, +140 mL tiotropium (all p &lt; 0.001 vs placebo)')],
        bars('INHANCE: trough FEV₁ vs placebo at week 12', [(None, [('Indacaterol 150 µg', 180, 1, None, ''), ('Indacaterol 300 µg', 180, 1, None, ''), ('Tiotropium 18 µg', 140, 3, None, '')])],
            xmax=200, unit=' mL', step=50, note='Donohue 2010. Selection thresholds in stage 1: 140 mL (trough) and 220 mL (FEV₁ AUC₁₋₄ₕ).'),
        col('No safety signal with any indacaterol dose in stage 1. Over 26 weeks, adverse events, low potassium, high glucose and prolonged QTc were similar across arms.'),
        [('Why seamless.', 'One protocol, one set of sites and no gap between Phase IIb and III saves time; stage-1 information informs the final analysis.'),
         ('Why the firewall.', 'Only the DMC saw unblinded stage-1 results, protecting the integrity of the confirmatory stage.')],
        ('two publications.', 'The design is described by Barnes; the confirmatory results by Donohue. Read both to understand the trial.'),
        levers('INHANCE', 'Seamless II/III with treatment selection.', [['Stages', 'Two in one', 'Separate trials', 'Faster.'], ['Selection', 'Pre-set thresholds', 'Sponsor judgement', 'Objective.'], ['Controls', 'Placebo + 2 actives', 'Placebo only', 'Benchmarks.']]),
        proscons(['Saves time.', 'Objective selection.', 'Strong firewall.'], ['Complex statistics.', 'Short stage-1 endpoint.', 'Open-label tiotropium.']),
        ['Barnes PJ, Pocock SJ, Magnussen H, et al. Integrating indacaterol dose selection in a clinical study in COPD using an adaptive seamless design. Pulm Pharmacol Ther 2010;23:165–71. doi:10.1016/j.pupt.2010.01.003',
         'Donohue JF, Fogarty C, Lötvall J, et al. Once-daily bronchodilators for COPD: indacaterol versus tiotropium. Am J Respir Crit Care Med 2010;182:155–62. doi:10.1164/rccm.200910-1500OC'], timeline=tl_inh)

    c4 = chapter('ecmo', 4, 'Response-adaptive randomization · Randomized play-the-winner · Neonatal',
        'ECMO in neonates · When adaptive randomization goes to the extreme',
        'Bartlett RH, Roloff DW, Cornell RG, et al. Pediatrics 1985;76:479–87 · PMID 3900904',
        [('Infants', '12', 'birth weight &gt; 2 kg, high mortality risk'), ('Conventional', '1', 'died'), ('ECMO', '11', 'all survived'),
         ('Method', 'Play-the-winner', 'allocation follows outcomes'), ('ICH', '1 of 11', 'intracerebral haemorrhage')],
        schem('Randomized play-the-winner: an urn that learns', [
            [B('Urn starts with one ball per treatment')],
            [B('Draw a ball → assign infant', c='a1')],
            [B('Success adds a ball of that treatment; failure adds a ball of the other', c='key')],
            [B('More successful treatment becomes more likely', c='end')],
        ]),
        [('Design', 'Prospective randomized, randomized play-the-winner allocation'), ('Population', 'Newborns with respiratory failure, birth weight &gt; 2 kg, objective high-mortality criteria'),
         ('Allocation', 'Chance of assignment influenced by outcome of each previous patient'), ('Result', 'Conventional 1 (died); ECMO 11 (all survived)'), ('Safety', 'Intracerebral haemorrhage in 1 of 11 survivors')],
        bars('ECMO trial: allocation and survival', [(None, [('ECMO: assigned', 11, 1, None, ''), ('ECMO: survived', 11, 1, None, ''), ('Conventional: assigned', 1, 2, None, ''), ('Conventional: survived', 0, 2, None, '')])],
            xmax=12, unit='', step=2),
        col('One of 11 survivors had an intracerebral haemorrhage.'),
        [('The ethical appeal.', 'Fewer patients are assigned to the apparently worse treatment.'),
         ('The statistical problem.', 'With one control patient, comparison rests on a single outcome; time trends and early luck drive allocation. The result was debated and further randomized ECMO trials followed.')],
        ('one control.', 'A comparison with n = 1 in one arm cannot convince sceptics, however striking.'),
        levers('the ECMO trial', 'Response-adaptive randomization at its most aggressive.', [['Allocation', 'Play-the-winner urn', 'Fixed 1:1', 'Fewer on inferior arm.'], ['Size', '12', 'Pre-specified larger', 'Weak inference.'], ['Endpoint', 'Survival (immediate)', 'Delayed', 'Needed quick outcomes.']]),
        proscons(['Ethically attractive.', 'Quick outcome suits urn.', 'Historic first.'], ['One control patient.', 'Vulnerable to drift.', 'Not persuasive.']),
        ['Bartlett RH, Roloff DW, Cornell RG, et al. Extracorporeal circulation in neonatal respiratory failure: a prospective randomized study. Pediatrics 1985;76:479–87. PMID 3900904'])

    c5 = chapter('astin', 5, 'Bayesian adaptive dose-allocation · Futility stop · Stroke',
        'ASTIN · Adaptive allocation as a design engine',
        'Krams M, Lees KR, Hacke W, et al. Stroke 2003;34:2543–8' + S('10.1161/01.STR.0000092527.33910.89', 14563972),
        [('Patients', '966', 'treated within 6 h'), ('Doses', '15 + placebo', '10–120 mg'), ('Futility', '0.89', 'posterior probability'),
         ('Target', '+3 SSS points', 'over placebo'), ('Decision', 'Early stop', 'futility')],
        schem('ASTIN: allocation updated in real time', [
            [B('Acute stroke &lt; 6 h')],
            [B('Real-time efficacy data → Bayesian dose–response model', c='key')],
            [B('Next patient allocated to the most informative dose or placebo', c='a1')],
            [B('Stop for efficacy or futility by pre-set posterior rules', c='end')],
        ]),
        [('Drug', 'UK-279,276 (neutrophil inhibitory factor)'), ('Design', 'Bayesian sequential, adaptive allocation, double-blind'), ('Doses', '15 doses (10–120 mg) + placebo'),
         ('Endpoint', 'Change in Scandinavian Stroke Scale to day 90'), ('Result', 'No effect; posterior probability of futility 0.89; stopped early')],
        bars('ASTIN population', [(None, [('Treated', 966, 1, None, ''), ('Ischaemic', 887, 1, None, ''), ('Co-treated with tPA', 204, 3, None, '')])], xmax=1000, unit='', step=200),
        col('Generally well tolerated, with no increase in infections.'),
        [('How this differs from Chapter 4.', 'ECMO used a simple urn with two arms. ASTIN used a model across 15 doses, allocating to learn the curve where it mattered.'),
         ('Cross-reference.', 'Vol. 6 Chapter 5 treats ASTIN as a dose-ranging trial; here the point is the adaptive engine.')],
        ('simulation burden.', 'Operating characteristics had to be established by simulation before the trial.'),
        levers('ASTIN', 'Bayesian adaptive dose-finding.', [['Allocation', 'Model-based', 'Urn', 'Uses the whole curve.'], ['Stopping', 'Posterior rules', 'Fixed size', 'Early futility.'], ['Doses', '15', 'Few', 'Fine resolution.']]),
        proscons(['Efficient futility.', 'Fine dose resolution.', 'Template for later trials.'], ['Infrastructure-heavy.', 'Complex to explain.', 'Negative drug.']),
        ['Krams M, Lees KR, Hacke W, et al. ASTIN: an adaptive dose-response study of UK-279,276 in acute ischemic stroke. Stroke 2003;34:2543–8. doi:10.1161/01.STR.0000092527.33910.89'])

    tl_remap = gantt('REMAP-CAP Immune Modulation domain in 2020 (months)', [
        ('First COVID-19 patient in platform', '9 Mar 2020', 3.26, 3.26, 'n', '9 Mar'),
        ('Tocilizumab vs control', 'from 19 Apr', 4.6, 11.6, 1, 'to 19 Nov'),
        ('Sarilumab available', 'from 20 Jun', 6.65, 11.6, 3, 'added'),
        ('Interim: tocilizumab efficacy', 'data to 28 Oct', 10.9, 10.9, 2, 'P 99.75%'),
        ('Control arm closed', '19 Nov 2020', 11.6, 11.6, 2, 'active arms continue')],
        3, 12.5, [(3, 'Mar'), (4, 'Apr'), (5, 'May'), (6, 'Jun'), (7, 'Jul'), (8, 'Aug'), (9, 'Sep'), (10, 'Oct'), (11, 'Nov'), (12, 'Dec')],
        note='Dates from the full text. Sarilumab later met efficacy criteria at a subsequent interim analysis. Other interventions in the domain (anakinra, interferon β-1a) were randomized at some sites.', label_w=250)
    c6 = chapter('remap-il6', 6, 'Bayesian adaptive platform · Response-adaptive randomization · Critical care',
        'REMAP-CAP IL-6 · Adaptive rules that end an arm, not the trial',
        'REMAP-CAP Investigators. N Engl J Med 2021;384:1491–502 · NCT02735707' + S('10.1056/NEJMoa2100433', 33631065),
        [('Domain randomized', '895', 'by 19 Nov 2020, 113 sites, 6 countries'), ('Analysed', '353 · 48 · 402', 'tocilizumab · sarilumab · control'), ('OR, tocilizumab', '1.64', '95% CrI 1.25–2.14'),
         ('OR, sarilumab', '1.76', '95% CrI 1.17–2.91'), ('90-day survival HR', '1.61', 'pooled, 1.25–2.08')],
        schem('REMAP-CAP: domains, interventions and Bayesian rules', [
            [B('ICU patients with COVID-19 on organ support (within 24 h)')],
            [B('Immune Modulation domain', 'one of several domains', c='key')],
            [B('Tocilizumab 8 mg/kg', c='a1'), B('Sarilumab 400 mg', c='a1'), B('Anakinra', c='a3'), B('Interferon β-1a', c='a3'), B('Control', c='a2')],
            [B('Regular interim analyses; response-adaptive randomization possible', c='note')],
            [B('Efficacy: P(OR &gt; 1) &gt; 99% · Futility: P(OR &gt; 1.2) &lt; 5%', c='end')],
        ]),
        [('Design', 'International, multifactorial, adaptive platform; Bayesian; no maximum sample size'), ('Population', 'Adults with COVID-19 within 24 h of ICU organ support'),
         ('Primary outcome', 'Organ support-free days to day 21 (death = −1); OR &gt; 1 favours intervention'),
         ('Decision rules', 'Efficacy P(OR &gt; 1) &gt; 99%; futility P(OR &gt; 1.2) &lt; 5%; superiority over all others &gt; 99%; equivalence P(0.83 &lt; OR &lt; 1.2) &gt; 90%'),
         ('Result', 'Median OSFD 10, 11 vs 0; posterior probability of superiority &gt; 99.9% (tocilizumab) and 99.5% (sarilumab)')],
        forest('REMAP-CAP: IL-6 receptor antagonists vs control', [('Tocilizumab: OSFD', 'cumulative OR', 1.64, 1.25, 2.14, 1), ('Sarilumab: OSFD', 'cumulative OR', 1.76, 1.17, 2.91, 1), ('Pooled: 90-day survival', 'HR', 1.61, 1.25, 2.08, 3)],
            left='Favours control', right='Favours IL-6RA', lo=0.5, hi=3.5, ticks=[0.5, 1.0, 2.0, 3.0], axlab='Odds ratio or hazard ratio (log scale); &gt; 1 favours treatment', esthead='Median (95% CrI)'),
        col('Secondary analyses supported efficacy. The trial is open-label to clinical staff; the steering committee is unaware of assignments and an independent DSMB monitors unblinded data.'),
        [('Why a platform suits adaptation.', 'With no maximum sample size, arms enter and leave by rule; control assignment closed once efficacy was declared, while randomization continued among active interventions.'),
         ('Why Bayesian.', 'Posterior probabilities give direct statements (e.g., 99.75% probability tocilizumab is better than control at the interim) and allow multiple domains to be modelled together.')],
        ('open-label and evolving standard of care.', 'Corticosteroid use changed during enrolment (the corticosteroid domain closed 17 June 2020); estimates depend on the model.'),
        levers('REMAP-CAP', 'Bayesian adaptive platform (see also Vol. 8).', [['Sample size', 'None maximum', 'Fixed', 'Runs until rules met.'], ['Allocation', 'Can be response-adaptive', 'Fixed', 'Favours promising arms.'], ['Rules', 'Posterior thresholds', 'p-values', 'Probability statements.']]),
        proscons(['Answers fast in a pandemic.', 'Multiple domains at once.', 'Pre-specified rules.'], ['Open-label.', 'Model-dependent.', 'Complex governance.']),
        ['REMAP-CAP Investigators. Interleukin-6 receptor antagonists in critically ill patients with Covid-19. N Engl J Med 2021;384:1491–502. doi:10.1056/NEJMoa2100433'], timeline=tl_remap)

    foc = QA_CSS + infocus('infocus', 'Adaptive designs', 'Adaptive designs: planned flexibility',
        'An <b>adaptive design</b> modifies a trial according to rules written before unblinded data are seen. The main families are group-sequential stopping, seamless Phase II/III with selection, response-adaptive randomization, Bayesian adaptive allocation and platform designs.',
        ('Families in this volume', ['Adaptation', 'Example', 'Key safeguard'],
         [['Group-sequential stop', 'SPRINT, JUPITER', 'α-spending boundaries'], ['Seamless II/III', 'INHANCE', 'Pre-set selection; DMC firewall'],
          ['Response-adaptive (urn)', 'ECMO', 'None adequate here: n = 1 control'], ['Bayesian adaptive allocation', 'ASTIN', 'Simulation'], ['Bayesian platform', 'REMAP-CAP', 'Posterior thresholds']]),
        ('Safeguards', [('Pre-specify.', 'Rules before data.'), ('Control error.', 'α-spending or simulation.'), ('Firewall.', 'Independent DMC.'), ('Adjust analysis.', 'Account for adaptation.')]),
        ('Worked example (calculator defaults)', ['4 looks, O’Brien–Fleming: z = 4.05, 2.86, 2.34, 2.02; α spent by t = 0.5 ≈ 0.0056.']),
        [('SPRINT', 'HR 0.75; stopped at 3.26 y.'), ('JUPITER', 'HR 0.56; stopped at 1.9 y.'), ('INHANCE', '150 and 300 µg selected; +180 mL.'), ('ECMO', '11/11 vs 0/1 survived.'),
         ('ASTIN', 'Futility 0.89.'), ('REMAP-CAP', 'OR 1.64 and 1.76.')],
        ['Efficiency', 'Ethical allocation', 'Faster decisions'], ['Complexity', 'Bias if poorly firewalled', 'Effect inflation after early stops'],
        [('Rules first.', 'Pre-specify.'), ('Boundaries.', 'Spend α.'), ('Seamless.', 'Select at interim.'), ('RAR.', 'Needs size and quick outcomes.'), ('Bayesian.', 'Simulate.')],
        [('Why did SPRINT use a spending function?', 'Looks occurred at DSMB meetings, not fixed fractions.'), ('Who selected the INHANCE doses?', 'An independent DMC using pre-set criteria.'),
         ('What is the main weakness of the ECMO trial?', 'One control patient.'), ('What ends an arm in REMAP-CAP?', 'Posterior probability thresholds for efficacy, futility or equivalence.'),
         ('Why may early-stopped trials overestimate benefit?', 'They stop at a random high in the accumulating estimate.')],
        ['FDA. Adaptive Designs for Clinical Trials of Drugs and Biologics. Guidance, November 2019.', 'ICH E20 Adaptive designs for clinical trials. Draft, endorsed 25 June 2025.', 'Jennison C, Turnbull BW. Group Sequential Methods with Applications to Clinical Trials. 2000.'])

    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Six adaptive designs side by side</h2><div style="margin-top:16px"></div>'
    comp += table(['', 'SPRINT', 'JUPITER', 'INHANCE', 'ECMO', 'ASTIN', 'REMAP-CAP'], [
        ['Adaptation', 'Stop (benefit)', 'Stop (benefit)', 'Select doses', 'Allocation (urn)', 'Allocation (model)', 'Arms by posterior rules'],
        ['Framework', 'Frequentist', 'Frequentist', 'Frequentist', 'Urn', 'Bayesian', 'Bayesian'],
        ['n', '9361', '17,802', '801 (stage 1); 1683', '12', '966', '895 in domain'],
        ['Outcome', 'Benefit', 'Benefit', '2 doses to Phase III', 'ECMO favoured', 'Futility', 'Efficacy ×2']])
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'SPRINT', 'JUPITER', 'INHANCE', 'ECMO', 'ASTIN', 'REMAP-CAP'], [
        ['Allocation (fixed)', 'Fixed', 'Fixed', 'Fixed', '!Urn', '!Model-based', '!Can adapt'], ['Max size (fixed)', 'Fixed', 'Fixed', 'Fixed', 'Small', 'Up to max', '!None'],
        ['Arms (fixed)', 'Fixed', 'Fixed', '!7 → 4', 'Fixed', '!16 doses', '!Enter/leave']])
    comp += '<h3>Choosing an adaptive design · a short guide</h3>' + steplist([('Long outcome trial?', 'Group-sequential monitoring (Chapters 1–2).'), ('Need dose then confirmation?', 'Seamless II/III (Chapter 3).'),
        ('Quick outcome and ethical pressure?', 'Response-adaptive randomization, with enough sample size (Chapter 4 lesson).'), ('Many doses?', 'Bayesian adaptive allocation (Chapter 5).'), ('Many treatments over time?', 'Platform (Chapter 6, Vol. 8).')]) + '</section>\n'

    body = primer + '</section>\n' + foc + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c1 + c2 + c3 + c4 + c5 + c6 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'Adaptive designs and α-spending'), ('calculator', 'TOOL', 'Calculator', 'Group-sequential boundaries'), ('infocus', 'IN FOCUS', 'Adaptive designs', 'Five families'),
           ('sprint', 'CHAPTER 1', 'SPRINT', 'Group-sequential stop'), ('jupiter', 'CHAPTER 2', 'JUPITER', 'Early stop'), ('inhance', 'CHAPTER 3', 'INHANCE', 'Seamless II/III'),
           ('ecmo', 'CHAPTER 4', 'ECMO', 'Play-the-winner'), ('astin', 'CHAPTER 5', 'ASTIN', 'Bayesian allocation'), ('remap-il6', 'CHAPTER 6', 'REMAP-CAP', 'Bayesian platform'), ('compare', 'PART THREE', 'Across the volume', 'Variability and a guide')]
    return page(7, 'Adaptive designs', 'VOLUME 7 OF 16 · ADAPTIVE', 'Adaptive Designs',
                'Six trials that changed course by plan: two group-sequential stops, a seamless Phase II/III, a play-the-winner urn, a Bayesian dose-allocation engine and a Bayesian platform.',
                [('s1', 'Experimental'), ('s3', 'Alternative / active'), ('s2', 'Control')], toc, body, tool_js, ready)
