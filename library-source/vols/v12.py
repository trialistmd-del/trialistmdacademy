import sys; sys.path.insert(0, './lib')
from tmd import *
from infocus import section as _infocus
import math
from scipy.stats import norm

def ni_events(M, hrt=1.0, a=0.025, pw=0.9, p=0.5):
    return (norm.ppf(1 - a) + norm.ppf(pw)) ** 2 / (p * (1 - p) * (math.log(M) - math.log(hrt)) ** 2)

def build(ready):
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>Proving "not worse" is harder than proving "better"</h2><div style="margin-top:16px"></div>' + col(
        'A non-inferiority (NI) trial asks whether a new strategy is not unacceptably worse than an effective standard, because it offers something else: less toxicity, shorter treatment, lower cost, less surgery. The investigators pre-specify a <b>margin</b> (Δ, or M on the hazard-ratio scale): the largest loss of efficacy that would still be acceptable for that benefit. Non-inferiority is shown if the upper confidence bound for the difference (or hazard ratio) lies below the margin.',
        'Three things make NI trials harder than superiority trials. <b>The margin is a judgement</b> that must be justified twice: statistically (the standard\'s effect over no treatment, M<sub>1</sub>, must be preserved) and clinically (M<sub>2</sub>, the loss patients and doctors would accept, usually smaller). <b>Sloppiness helps the new arm.</b> Poor adherence, crossover or misclassification make two arms look alike, so intention-to-treat is no longer conservative; per-protocol analyses must agree. <b>Sample sizes are large,</b> because the difference to be excluded is small and the true difference is assumed to be about zero.',
        'This volume reads three NI trials: PERSEPHONE (shorter trastuzumab), IDEA (shorter oxaliplatin, a prospectively pooled analysis of six trials) and ACOSOG Z0011 (omitting axillary dissection). Each is a de-escalation question, which is where NI designs matter most.')
    primer += schem('The generic non-inferiority structure', [
        [B('Population where a standard therapy is effective', c='key')],
        [B('Standard (active control)', 'proven effective vs placebo historically', c='a2'), B('New strategy', 'shorter, less toxic, less invasive', c='a1')],
        [B('Pre-specified margin M (HR) or Δ (absolute)', 'justified by M₁ (preserve effect) and M₂ (clinical)', c='note')],
        [B('Upper CI bound < margin → non-inferior', 'one-sided α 0.025 (95% CI) or 0.05 (90% CI)', c='a3'), B('Upper bound ≥ margin → not shown', c='a2')],
        [B('ITT and per-protocol must agree', c='end')],
    ])
    primer += '<h3>Setting the margin and sizing the trial</h3>' + col(
        'The tool converts an absolute margin at a landmark time into a hazard-ratio margin (M = ln(S<sub>c</sub> − Δ) ÷ ln(S<sub>c</sub>), assuming proportional hazards), checks it against the fraction of the standard\'s historical effect you want to preserve, and computes the events and patients needed. Note how sharply the event count rises as the margin narrows.')
    primer += '''
  <form class="calc tool" id="t12" onsubmit="return false" aria-label="Non-inferiority planner">
    <p class="cgroup">1 · Margin</p>
    <div><label for="t12-sc">Control event-free rate at landmark (S꜀)</label><input id="t12-sc" type="number" min="0.3" max="0.99" step="0.01" value="0.80"></div>
    <div><label for="t12-d">Absolute margin Δ (e.g. 0.03 = 3%)</label><input id="t12-d" type="number" min="0.005" max="0.2" step="0.005" value="0.03"></div>
    <div><label for="t12-hh">Historical HR, standard vs no treatment (upper 95% bound)</label><input id="t12-hh" type="number" min="0.2" max="0.99" step="0.01" value="0.76"></div>
    <div><label for="t12-f">Fraction of that effect to preserve</label><input id="t12-f" type="number" min="0" max="0.9" step="0.05" value="0.5"></div>
    <div class="out full" id="t12-o1" aria-live="polite"></div>
    <p class="cgroup">2 · Sample size</p>
    <div><label for="t12-ht">Assumed true HR (new vs standard)</label><input id="t12-ht" type="number" min="0.7" max="1.1" step="0.01" value="1.00"></div>
    <div><label for="t12-a">One-sided α</label><select id="t12-a"><option value="0.025" selected>0.025 (95% CI)</option><option value="0.05">0.05 (90% CI)</option></select></div>
    <div><label for="t12-pw">Power</label><select id="t12-pw"><option value="0.8">80%</option><option value="0.85">85%</option><option value="0.9" selected>90%</option></select></div>
    <div><label for="t12-dr">Dropout (%)</label><input id="t12-dr" type="number" min="0" max="40" step="1" value="5"></div>
    <div class="out full" id="t12-o2" aria-live="polite"></div>
  </form>
  <p class="fnote">Events: (z₁₋α + z₁₋β)² ÷ [0.25 · (ln M − ln HR<sub>true</sub>)²] for 1:1 allocation. Patients ≈ events ÷ (1 − average event-free rate at the landmark) ÷ (1 − dropout), assuming everyone is followed to the landmark; real trials model accrual and follow-up (see the Volume 10 calculator). The preserved-effect margin is M = HR<sub>hist</sub>^−(1 − f).</p>'''
    primer += '<h3>Designing a non-inferiority trial, step by step</h3>' + steplist([
        ('Confirm the standard\'s effect is known and stable.', 'Constancy assumption: the standard must work in this trial as well as it did historically, or a "non-inferior" new arm could be equally ineffective.'),
        ('Derive M₁ from historical data.', 'Use the conservative (upper) bound of the standard-vs-placebo effect from meta-analysis.'),
        ('Choose M₂ with clinicians and patients.', 'How much efficacy loss is worth the gain in toxicity, time or cost? Usually preserve 50% or more of M₁; often defined on an absolute scale (PERSEPHONE: 3% at 4 years).'),
        ('Size the trial with the tool.', 'Assume the true difference is zero (or slightly favourable to the standard for robustness).'),
        ('Plan ITT and per-protocol analyses as co-primary.', 'Both must show non-inferiority.'),
        ('Protect the event rate.', 'If events are much rarer than planned (Z0011), power collapses; plan monitoring of the blinded pooled event rate.'),
    ])
    tool_js = r'''
  (function(){ if(!$('t12')) return;
    function run(){
      var sc=num('t12-sc'), d=num('t12-d'), hh=num('t12-hh'), fr=num('t12-f'), o1=$('t12-o1'), o2=$('t12-o2');
      if(!(sc>0&&sc<1&&d>0&&sc-d>0&&hh>0&&hh<1&&fr>=0&&fr<1)){ o1.innerHTML='<p>Need 0 < Δ < S꜀ < 1, historical HR between 0 and 1.</p>'; o2.innerHTML=''; return; }
      var Mabs=Math.log(sc-d)/Math.log(sc), Mpres=Math.pow(hh,-(1-fr)), M=Math.min(Mabs,Mpres);
      o1.innerHTML='<div><b>'+f(Mabs,3)+'</b><span>HR margin from Δ = '+pct(d,1)+' at S꜀ = '+pct(sc,0)+'</span></div><div><b>'+f(Mpres,3)+'</b><span>HR margin preserving '+pct(fr,0)+' of the historical effect</span></div><div><b>'+f(M,3)+'</b><span>binding (smaller) margin</span></div>';
      var ht=num('t12-ht'), a=num('t12-a'), pw=num('t12-pw'), dr=num('t12-dr')/100;
      if(!(ht>0&&ht<M)){ o2.innerHTML='<p>The assumed true HR must be below the margin ('+f(M,3)+').</p>'; return; }
      var D=Math.pow(zq(1-a)+zq(pw),2)/(0.25*Math.pow(Math.log(M)-Math.log(ht),2));
      var se=Math.pow(sc,ht), pe=1-(sc+se)/2, N=Math.ceil(D/pe/(1-dr)/2)*2;
      var Dsup=Math.pow(zq(1-a)+zq(pw),2)/(0.25*Math.pow(Math.log(1/M),2));
      o2.innerHTML='<div><b>'+fi(Math.ceil(D))+'</b><span>events needed</span></div><div><b>'+fi(N)+'</b><span>patients (≈, event probability '+pct(pe,1)+')</span></div><div><b>'+f(Math.exp(Math.log(ht)+(zq(1-a))*2/Math.sqrt(D)),3)+'</b><span>expected upper CI bound if true HR = '+ht+'</span></div><div><b>'+fi(Math.ceil(Dsup))+'</b><span>events a superiority trial would need to detect HR '+f(1/M,3)+'</span></div>';
    }
    bindTool('t12', run);
  })();
'''
    # ---------------- ch34 PERSEPHONE
    c34 = chapter('persephone', 34, 'Phase III · Non-inferiority · Treatment de-escalation · Duration',
        'PERSEPHONE · Six versus twelve months of adjuvant trastuzumab',
        'Earl HM, Hiller L, Vallier AL, et al. Lancet 2019;393:2599–612 · ISRCTN52968807',
        [('Randomized', '4,089', '152 UK centres'), ('4-yr DFS', '89.4% vs 89.8%', '6 vs 12 months'), ('Margin', '3%', 'absolute, 4-year DFS'),
         ('HR (90% CI)', '1.07 (0.93–1.24)', 'NI P = 0.011'), ('Cardiac stops', '3% vs 8%', 'early discontinuation')],
        schem('PERSEPHONE: patient flow and decision points', [
            [B('HER2-positive early breast cancer', 'requiring (neo)adjuvant chemotherapy')],
            [B('Randomized 1:1 · non-inferiority', 'margin: 3% absolute in 4-year DFS', c='key')],
            [B('Trastuzumab 6 months (9 cycles)', c='a1'), B('Trastuzumab 12 months (18 cycles)', 'standard', c='a2')],
            [B('Primary: 4-year DFS · one-sided α 0.05 (90% CI)', 'ITT and per-protocol', c='end')],
            [B('Non-inferiority shown in both analyses', c='a3')],
        ]),
        [('Indication', 'HER2-positive early breast cancer receiving chemotherapy and trastuzumab'),
         ('Phase / design', 'Phase III, open-label, randomized, non-inferiority'),
         ('Sample size', '4,089 women; 152 UK centres'),
         ('Interventions', 'Trastuzumab for 6 months vs 12 months, with chemotherapy'),
         ('Primary endpoint', 'Disease-free survival at 4 years'),
         ('Margin', '3% absolute difference in 4-year DFS; one-sided α 0.05'),
         ('Outcome', '4-year DFS 89.4% vs 89.8%; HR 1.07 (90% CI 0.93–1.24); non-inferior in ITT and per-protocol')],
        bars('4-year disease-free survival', [(None, [('6 months', 89.4, 1, None, ''), ('12 months', 89.8, 2, None, '')])], xmax=100,
             note='The observed difference (0.4%) was far inside the 3% margin. The question is the upper confidence bound, not the point estimate.')
        + forest('DFS hazard ratio, 6 vs 12 months (90% CI)', [('Disease-free survival', '6 vs 12 months, ITT', 1.07, 0.93, 1.24, 1)], left='Favours 6 months', right='Favours 12 months', lo=0.7, hi=1.5, ticks=[0.8, 1, 1.2, 1.4],
                 note='Non-inferiority was defined on the absolute 4-year DFS scale; the HR\'s upper 90% bound (1.24) illustrates how close the trial came to the region of possible harm.'),
        bars('Safety: why shorter treatment was worth testing', [(None, [('Severe adverse events, 6 months', 19, 1, None, ''), ('Severe adverse events, 12 months', 24, 2, None, ''), ('Stopped early for cardiotoxicity, 6 months', 3, 1, None, ''), ('Stopped early for cardiotoxicity, 12 months', 8, 2, None, '')])],
             xmax=30, step=10, label_w=300, note='Half the duration of a cardiotoxic, expensive antibody, with fewer severe adverse events and far fewer cardiac discontinuations.'),
        [('Why a non-inferiority design fit.', 'The question was never "is 6 months better?" It was whether less of a cardiotoxic, costly and burdensome drug could be given without meaningfully losing cures. Only a large, margin-defined RCT with ITT and per-protocol agreement could support that de-escalation.'),
         ('Why the margin was absolute.', 'Clinicians and patients think in percentages of women cured. A 3% absolute loss at 4 years was judged the most anyone would trade for halving treatment.')],
        ('the upper bound.', 'The upper confidence bound sat close to the margin, and the highest-risk patients (node-positive, ER-negative) were under-represented. Most guidelines still recommend 12 months, reserving 6 months for cardiac risk or logistics.'),
        levers('PERSEPHONE', 'Non-inferiority trials expose levers that superiority trials hide.', [
            ['Margin', '3% absolute at 4 years', 'Relative HR margin', 'Clinically intuitive; translation to HR depends on event rate.'],
            ['α', 'One-sided 0.05 (90% CI)', 'One-sided 0.025 (95% CI)', 'Smaller trial; less stringent than many NI standards.'],
            ['Analysis', 'ITT and per-protocol co-primary', 'ITT only', 'Protects against dilution bias.'],
            ['Blinding', 'Open-label', 'Placebo for months 7–12', 'Feasible; possible bias in management.'],
            ['Population', 'Broad HER2-positive', 'Risk-stratified', 'Generalizable; under-represents high risk.'],
        ]),
        proscons(['Large, pragmatic, practice-relevant de-escalation.', 'Both ITT and per-protocol support non-inferiority.', 'Clear toxicity and cost benefit.', 'Absolute margin easy to communicate.'],
                 ['Upper bound close to margin.', 'One-sided α 0.05.', 'High-risk subgroups under-represented.', 'Guidelines remain cautious.']),
        ['Earl HM, Hiller L, Vallier AL, et al. 6 versus 12 months of adjuvant trastuzumab for HER2-positive early breast cancer (PERSEPHONE): 4-year disease-free survival results of a randomised phase 3 non-inferiority trial. Lancet 2019;393:2599–612.',
         'US FDA. Non-inferiority clinical trials to establish effectiveness. Guidance for industry, 2016.'])

    # ---------------- ch35 IDEA
    c35 = chapter('idea', 35, 'Phase III · Non-inferiority · Prospective pooled analysis of six trials',
        'IDEA · Three versus six months of adjuvant oxaliplatin',
        'Grothey A, Sobrero AF, Shields AF, et al. N Engl J Med 2018;378:1177–88 · International Duration Evaluation of Adjuvant Chemotherapy',
        [('Patients', '12,834', 'six trials, pooled'), ('Margin', 'HR 1.12', 'upper 95% CI'), ('Overall', 'HR 1.07', '95% CI 1.00–1.15: not met'),
         ('CAPOX', 'HR 0.95', 'non-inferior'), ('Neuropathy ≥ G2', '~15% vs ~46%', '3 vs 6 months')],
        schem('IDEA: six trials, one pre-planned analysis', [
            [B('Resected stage III colon cancer')],
            [B('TOSCA', c='a3'), B('SCOT', c='a3'), B('IDEA France', c='a3'), B('CALGB/SWOG 80702', c='a3'), B('HORG', c='a3'), B('ACHIEVE', c='a3')],
            [B('Each: 3 vs 6 months of FOLFOX or CAPOX (regimen by physician)', c='key')],
            [B('Pooled primary analysis: 3-year DFS', 'NI if upper 95% CI of HR < 1.12', c='end')],
            [B('Overall: not met', c='a2'), B('CAPOX: 3 months NI', c='a3'), B('FOLFOX: 6 months better', c='a2'), B('Low risk: 3 months; high risk: 6 months', c='note')],
        ]),
        [('Indication', 'Resected stage III colon cancer'),
         ('Phase / design', 'Prospectively planned pooled analysis of six concurrent randomized Phase III trials; non-inferiority'),
         ('Sample size', '12,834 patients'),
         ('Interventions', '3 vs 6 months of FOLFOX or CAPOX (regimen chosen by physician)'),
         ('Primary endpoint', '3-year disease-free survival'),
         ('Margin', 'HR 1.12 (upper bound of two-sided 95% CI)'),
         ('Outcome', 'Overall NI not shown (HR 1.07, 1.00–1.15); 3 months NI for CAPOX; 6 months better for FOLFOX; risk-adapted recommendation')],
        forest('3-year DFS hazard ratio, 3 vs 6 months, against the 1.12 margin', [
            ('Overall', 'n = 12,834', 1.07, 1.00, 1.15, 2), ('CAPOX', '', 0.95, 0.85, 1.06, 1), ('FOLFOX', '', 1.16, 1.06, 1.26, 2),
            ('Low risk (T1–3 N1)', '', 1.01, 0.90, 1.12, 3), ('High risk (T4 and/or N2)', '', 1.12, 1.03, 1.23, 2)],
            left='Favours 3 months', right='Favours 6 months', lo=0.75, hi=1.4, ticks=[0.8, 1, 1.2], marks=[(1.12, 'NI margin 1.12')],
            note='Non-inferiority requires the whole interval to lie left of the dashed margin. Only CAPOX clears it convincingly; the low-risk interval touches it. In high-risk disease 6 months was superior (3-year DFS 64.4% vs 62.7%).')
        + bars('3-year DFS by risk group', [('Low risk (T1–3 N1)', [('3 months', 83.1, 1, None, ''), ('6 months', 83.3, 2, None, '')]), ('High risk (T4 and/or N2)', [('3 months', 62.7, 1, None, ''), ('6 months', 64.4, 2, None, '')])],
               note='The clinically important result is a matrix, not a single verdict.'),
        bars('Grade ≥ 2 neurotoxicity: what 3 months saves', [('FOLFOX', [('3 months', 16.6, 1, None, ''), ('6 months', 47.7, 2, None, '')]), ('CAPOX', [('3 months', 14.2, 1, None, ''), ('6 months', 44.9, 2, None, '')])],
             note='Oxaliplatin neuropathy is cumulative and can be permanent. Cutting duration in half reduced grade ≥ 2 neurotoxicity by roughly two-thirds, the benefit that justified the non-inferiority question.'),
        [('Why a pooled non-inferiority design fit.', 'The plausible DFS difference between 3 and 6 months of an effective regimen was small, so excluding a loss larger than HR 1.12 needed more than 10,000 patients. No single trial could reach that; six national trials, harmonized prospectively with a pre-specified pooled analysis, could.'),
         ('Why the regimen interaction matters.', 'Regimen was not randomized; physicians chose FOLFOX or CAPOX. The pre-specified analysis by regimen still revealed a clinically decisive difference: shorter CAPOX was acceptable, shorter FOLFOX was not.')],
        ('the headline vs the matrix.', 'The primary pooled verdict (not non-inferior) masks a regimen-by-duration interaction and a risk-group pattern. The usable answer, CAPOX for 3 months in low-risk disease and 6 months for high-risk disease or FOLFOX, is a decision matrix built partly on non-randomized regimen comparisons.'),
        levers('IDEA', 'IDEA\'s levers include how six trials were combined, which is unique among the trials in this library.', [
            ['Data source', 'Six harmonized trials, pre-planned pooling', 'One mega-trial', 'Feasible across countries; heterogeneous conduct.'],
            ['Margin', 'HR 1.12 (≈ 2.7% absolute at 3 years)', 'Wider margin', 'Strict standard; overall result missed it narrowly.'],
            ['Regimen', 'Physician choice (not randomized)', 'Randomized regimen', 'Practical; regimen comparisons non-randomized.'],
            ['Endpoint', '3-year DFS', 'OS', 'Validated surrogate in adjuvant colon cancer; faster.'],
            ['Subgroups', 'Pre-specified regimen and risk', 'None', 'Turned a negative headline into usable guidance.'],
        ]),
        proscons(['Power no single trial could reach.', 'Pre-specified pooling and subgroups.', 'Large toxicity reduction documented.', 'Changed global practice (risk-adapted duration).'],
                 ['Overall NI not shown.', 'Regimen not randomized.', 'Heterogeneity across six trials.', 'Answer is a matrix, harder to implement.']),
        ['Grothey A, Sobrero AF, Shields AF, et al. Duration of adjuvant chemotherapy for stage III colon cancer. N Engl J Med 2018;378:1177–88.',
         'André T, Meyerhardt J, Iveson T, et al. Effect of duration of adjuvant chemotherapy for patients with stage III colon cancer (IDEA collaboration): final results from a prospective, pooled analysis of six randomised, phase 3 trials. Lancet Oncol 2020;21:1620–9.'])

    # ---------------- ch36 Z0011
    c36 = chapter('z0011', 36, 'Phase III · Non-inferiority · Surgical de-escalation · Closed early',
        'ACOSOG Z0011 · Omitting axillary dissection',
        'Giuliano AE, Hunt KK, Ballman KV, et al. JAMA 2011;305:569–75 · 10-year: Giuliano AE, et al. JAMA 2017;318:918–26 · NCT00003855',
        [('Randomized', '891', 'of 1,900 planned'), ('Margin', 'HR 1.3', 'OS, one-sided'), ('5-yr OS', '92.5% vs 91.8%', 'SLND alone vs ALND'),
         ('10-yr OS', '86.3% vs 83.6%', 'HR 0.85'), ('Surgical morbidity', '25% vs 70%', 'SLND alone vs ALND')],
        schem('Z0011: patient flow and decision points', [
            [B('cT1–T2, clinically node-negative breast cancer', 'breast-conserving surgery + whole-breast irradiation planned')],
            [B('Sentinel node biopsy: 1–2 positive nodes', c='key')],
            [B('Completion axillary dissection (ALND)', 'n = 445', c='a2'), B('No further axillary surgery (SLND alone)', 'n = 446', c='a1')],
            [B('Primary: overall survival · NI margin HR 1.3', 'systemic therapy per physician', c='end')],
            [B('Closed early: slow accrual, low event rate', c='note')],
        ]),
        [('Indication', 'Clinical T1–T2 N0 breast cancer with 1–2 positive sentinel nodes, treated with lumpectomy and whole-breast irradiation'),
         ('Phase / design', 'Phase III, randomized, non-inferiority; surgical de-escalation'),
         ('Sample size', '891 randomized (445 ALND, 446 SLND alone); 1,900 planned'),
         ('Primary endpoint', 'Overall survival; non-inferiority margin HR 1.3 (one-sided)'),
         ('Secondary endpoints', 'Disease-free survival, locoregional recurrence, surgical morbidity'),
         ('Outcome', 'No survival or locoregional disadvantage without ALND at 6.3 and 10 years; ALND omitted in practice for this population')],
        forest('Overall survival, SLND alone vs ALND', [('5-year analysis (2011)', 'HR, 90% CI', 0.79, 0.56, 1.11, 1), ('10-year analysis (2017)', 'HR, one-sided 95% upper bound 1.16', 0.85, None, None, 1)],
               left='Favours SLND alone', right='Favours ALND', lo=0.4, hi=1.6, ticks=[0.5, 1, 1.5], marks=[(1.3, 'NI margin 1.3')],
               note='Both upper bounds (1.11 and 1.16) lie below the 1.3 margin. But with far fewer deaths than planned, the trial cannot exclude a modest survival difference with the precision originally intended.')
        + bars('Overall survival', [('5 years', [('SLND alone', 92.5, 1, None, ''), ('ALND', 91.8, 2, None, '')]), ('10 years', [('SLND alone', 86.3, 1, None, ''), ('ALND', 83.6, 2, None, '')])]),
        bars('Surgical morbidity: what omitting ALND saves', [(None, [('Any adverse surgical effect, ALND', 70, 2, None, ''), ('Any adverse surgical effect, SLND alone', 25, 1, None, ''), ('Lymphoedema, ALND', 13, 2, None, 'self-reported at 1 year'), ('Lymphoedema, SLND alone', 2, 1, None, '')])],
             label_w=300, note='Wound infection, seroma, paraesthesia and lymphoedema were all more common after ALND (Lucci 2007). This morbidity is the "benefit" the non-inferiority question traded against.'),
        [('Why a non-inferiority design fit.', 'The question was whether a morbid staging operation could be omitted without harming survival, given that whole-breast irradiation (with high tangents) and systemic therapy already treat microscopic axillary disease. That is a "not worse" question by nature.'),
         ('Why OS with a wide margin.', 'Survival is the outcome that matters, and a hazard-ratio margin of 1.3 was judged acceptable given the large morbidity reduction. In a population with excellent prognosis, though, OS events are rare, which became the trial\'s problem.')],
        ('underpowered by success.', 'Accrual was slow and deaths were far fewer than projected, so the trial closed at 891 of 1,900 patients with much less information than planned. Its conclusion has been widely extended (mastectomy, larger tumours, no radiotherapy) beyond the population and statistical power of the trial; later trials (AMAROS, SINODAR-ONE, SENOMAC) addressed some of those extensions.'),
        levers('Z0011', 'Surgical non-inferiority trials have their own levers, notably the margin and the co-interventions that make omission safe.', [
            ['Margin', 'HR 1.3 on OS', 'Narrower (e.g. 1.15)', 'Feasible sample; tolerates a larger possible loss.'],
            ['Endpoint', 'Overall survival', 'Locoregional recurrence', 'Patient-relevant; very few events.'],
            ['Co-interventions', 'Whole-breast RT; systemic therapy', 'Protocolized RT fields', 'Pragmatic; RT fields varied (high tangents).'],
            ['Population', '1–2 positive SLNs, lumpectomy + RT', 'Any node-positive', 'Clean question; narrow applicability.'],
            ['Monitoring', 'Closed early for accrual and low events', 'Extend accrual', 'Saved resources; left precision short.'],
        ]),
        proscons(['Answered a major surgical de-escalation question.', 'Large morbidity reduction for many women.', '10-year follow-up confirmed the 5-year result.', 'Changed practice worldwide.'],
                 ['Closed at under half the planned size.', 'Few events; wide intervals.', 'Results over-generalized beyond the trial population.', 'Radiotherapy fields not standardized.']),
        ['Giuliano AE, Hunt KK, Ballman KV, et al. Axillary dissection vs no axillary dissection in women with invasive breast cancer and sentinel node metastasis. JAMA 2011;305:569–75.',
         'Giuliano AE, Ballman KV, McCall L, et al. Effect of axillary dissection vs no axillary dissection on 10-year overall survival among women with invasive breast cancer and sentinel node metastasis. JAMA 2017;318:918–26.',
         'Lucci A, McCall LM, Beitsch PD, et al. Surgical complications associated with sentinel lymph node dissection (SLND) plus axillary lymph node dissection compared with SLND alone (ACOSOG Z0011). J Clin Oncol 2007;25:3657–63.'])

    # ---------------- compare: margin economics
    grp = []; rows = []
    for M in (1.10, 1.15, 1.20, 1.30):
        d025 = ni_events(M, 1.0, 0.025, 0.9); d05 = ni_events(M, 1.0, 0.05, 0.8)
        grp.append((f'Margin HR {M:.2f}', [('Events, α 0.025, 90% power', round(d025), 1, None, ''), ('Events, α 0.05, 80% power', round(d05), 3, None, '')]))
        rows.append([f'{M:.2f}', f'{round(d025):,}', f'{round(d05):,}'])
    mabs = math.log(0.80 - 0.03) / math.log(0.80)
    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Three de-escalation questions, three non-inferiority verdicts</h2><div style="margin-top:16px"></div>' + col(
        'PERSEPHONE showed non-inferiority, though with an upper bound uncomfortably close to its margin. IDEA missed overall non-inferiority but produced a risk- and regimen-specific answer that changed practice. Z0011 met its margin with far fewer events than planned. All three asked whether less treatment is enough, which is the question non-inferiority designs exist to answer.')
    comp += '<h3>At a glance</h3>' + table(['', 'PERSEPHONE', 'IDEA', 'ACOSOG Z0011'], [
        ['De-escalation', 'Trastuzumab 6 vs 12 months', 'Oxaliplatin 3 vs 6 months', 'Omit axillary dissection'],
        ['N', '4,089', '12,834 (six trials)', '891 (of 1,900 planned)'],
        ['Primary endpoint', '4-year DFS', '3-year DFS', 'Overall survival'],
        ['Margin', '3% absolute', 'HR 1.12', 'HR 1.3'],
        ['α / CI', 'One-sided 0.05 (90% CI)', 'Two-sided 95% CI', 'One-sided (90% CI reported)'],
        ['Result', 'HR 1.07 (0.93–1.24): NI shown', 'HR 1.07 (1.00–1.15): NI not shown overall', 'HR 0.79 (90% CI 0.56–1.11): NI shown'],
        ['What it saved', 'Cardiotoxicity, cost, 6 months of treatment', 'Neuropathy (≈ ⅔ less)', 'Surgical morbidity (70% → 25%)'],
        ['Main caveat', 'Upper bound near margin', 'Answer depends on regimen and risk', 'Underpowered; over-generalized'],
    ])
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'PERSEPHONE', 'IDEA', 'Z0011', 'Why move it', 'What it costs'], [
        ['Margin scale (HR)', '!Absolute %', 'Default', 'Default', 'Clinical intuition', 'Depends on event rate'],
        ['α (one-sided 0.025)', '!0.05', 'Default', '!0.05-equivalent (90% CI)', 'Smaller trials', 'Weaker evidence'],
        ['Data source (one trial)', 'Default', '!Six pooled', 'Default', 'Power', 'Heterogeneity'],
        ['Endpoint (DFS/EFS)', 'Default', 'Default', '!OS', 'Patient-relevant', 'Very few events'],
        ['Completion (as planned)', 'Default', 'Default', '!Closed early', '—', 'Precision lost'],
    ])
    comp += '<h3>Why the field needs non-inferiority designs</h3>' + col(
        '<b>Oncology has over-treated by default.</b> Durations (12 months of trastuzumab, 6 months of oxaliplatin) and operations (axillary dissection) were set by early trials that tested more versus less, never less versus enough. NI trials are how de-escalation gets proven.',
        '<b>Patients value toxicity and time.</b> Neuropathy, cardiotoxicity and lymphoedema are permanent for some patients; a small, bounded efficacy loss can be worth avoiding them.',
        '<b>Health systems value cost.</b> PERSEPHONE alone implies large savings per patient. NI evidence lets payers and guidelines act.')
    comp += '<h3>Pros and cons side by side</h3>' + table(['', 'Single large NI trial (PERSEPHONE)', 'Pooled NI (IDEA)', 'Surgical NI (Z0011)'], [
        ['Strength', 'Direct, pragmatic answer', 'Enormous power; subgroup detail', 'Answers a question drug trials cannot'],
        ['Weakness', 'Needs > 4,000 patients for a 3% margin', 'Heterogeneous trials; non-randomized regimen', 'Rare events; generalization risk'],
        ['Bias risk', 'Open-label; dilution', 'Varied conduct across trials', 'Co-interventions (RT fields) uncontrolled'],
        ['Best for', 'Duration questions in one health system', 'Global questions needing > 10,000 patients', 'Omission of procedures'],
    ])
    comp += '<h3>What the margin costs</h3>' + col(f'Using the primer tool (1:1, true HR 1.0), the events needed rise steeply as the margin narrows. For reference, PERSEPHONE\'s 3% absolute margin at an 80% event-free rate corresponds to an HR margin of about {mabs:.2f}.') + bars(
        'Events needed to show non-inferiority by margin', grp, xmax=4000, unit='', step=1000, legend=[('s1', 'α 0.025, 90% power'), ('s3', 'α 0.05, 80% power')],
        note='Halving the log-margin quadruples the events. That is why IDEA needed six trials for a margin of 1.12, and why Z0011, with a margin of 1.3 but far fewer deaths than planned, ended up with less information than intended.') + dtable(['HR margin', 'Events (α 0.025, 90%)', 'Events (α 0.05, 80%)'], rows)
    comp += '<h3>Overall impact</h3>' + table(['', 'PERSEPHONE', 'IDEA', 'Z0011'], [
        ['On practice', '6 months acceptable for selected patients; 12 months remains default in most guidelines', 'Risk-adapted duration: CAPOX 3 months for low-risk', 'ALND omitted for 1–2 positive SLNs with breast-conserving therapy'],
        ['On methodology', 'Absolute-margin NI with ITT and PP co-primary', 'Prospectively pooled NI across trials', 'Surgical NI with OS endpoint'],
        ['Lasting lesson', 'Watch the upper bound, not the point estimate', 'Pre-specify subgroups that might interact', 'Plan for low event rates'],
    ])
    comp += '<h3>Choosing a non-inferiority design · a short guide</h3>' + steplist([
        ('Write the trade-off explicitly:', 'what is gained (toxicity, time, cost, surgery) and what loss is acceptable.'),
        ('Justify the margin with M₁ and M₂', 'using the tool, and state it on the scale patients understand.'),
        ('Choose α and power realistically:', 'one-sided 0.025 is the regulatory norm; 0.05 is common in academic de-escalation trials.'),
        ('Plan for low event rates', 'with blinded pooled monitoring and accrual contingencies.'),
        ('Pre-specify subgroups that could interact', '(regimen, risk) and require ITT/per-protocol agreement.'),
    ]) + '</section>\n'

    _ifh, _ift = _infocus(12)
    body = primer + '</section>\n' + _ifh + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c34 + c35 + c36 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'Margins, ITT vs per-protocol and a non-inferiority planner'),
           ('infocus', 'IN FOCUS', _ift[0], _ift[1]),
           ('persephone', 'CHAPTER 34', 'PERSEPHONE', '6 vs 12 months trastuzumab'),
           ('idea', 'CHAPTER 35', 'IDEA', '3 vs 6 months oxaliplatin'),
           ('z0011', 'CHAPTER 36', 'ACOSOG Z0011', 'Omitting axillary dissection'),
           ('compare', 'PART THREE', 'Across the volume', 'Variability, margin economics and impact')]
    return page(12, 'Non-Inferiority', 'VOLUME 12 OF 13 · CONFIRMATION', 'Phase III · Non-Inferiority Designs',
                'Proving that less is enough, read through PERSEPHONE (shorter trastuzumab), IDEA (shorter oxaliplatin, six trials pooled) and ACOSOG Z0011 (no axillary dissection).',
                [('s1', 'De-escalated arm'), ('s3', 'Subgroup / second measure'), ('s2', 'Standard arm / not met')], toc, body, tool_js, ready)
