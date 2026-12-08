import sys; sys.path.insert(0, './lib'); sys.path.insert(0, './vols')
from tmd_no import *
from infocus import infocus, QA_CSS

def build(ready):
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>Does the drug lengthen the QT interval?</h2>\n  <div style="margin-top:16px"></div>' + col(
        'Drugs that block the cardiac hERG potassium channel delay ventricular repolarization, seen on the ECG as a longer QT interval. A long QT can trigger torsades de pointes, a ventricular arrhythmia that can be fatal. ICH E14 (May 2005) asks that almost every new non-antiarrhythmic drug be checked for this before large trials.',
        'The classic answer is the <b>thorough QT (TQT) study</b>: healthy volunteers, a therapeutic and a supratherapeutic dose, placebo, and a positive control (usually moxifloxacin 400 mg) to prove the study could detect a small effect. The study is "negative" when the upper bound of the one-sided 95% confidence interval for the placebo- and baseline-corrected QTc change (ΔΔQTc) is below 10 ms at every time point.',
        'Since the ICH E14 Q&A (R3) of 10 December 2015, <b>concentration–QTc (C-QTc) modelling</b> of intensive ECGs collected in early studies, often the SAD/MAD, can be used instead of a dedicated TQT. This volume covers the reasons for the guideline (terfenadine), the positive control (moxifloxacin), the evidence that changed the rules (IQ-CSRC), two drugs whose labels changed after QT studies (citalopram, ondansetron) and the special case of monoclonal antibodies.')
    primer += schem('The classic thorough QT study (crossover version)', [
        [B('Healthy volunteers', 'crossover or parallel; intensive, time-matched ECGs')],
        [B('Therapeutic dose', c='a1'), B('Supratherapeutic dose', 'covers worst-case exposure', c='a1'), B('Placebo', c='a2'), B('Moxifloxacin 400 mg', 'positive control', c='a3')],
        [B('Core ECG lab, blinded reading; QTcF or individual correction', c='key')],
        [B('Negative if upper one-sided 95% CI of ΔΔQTc < 10 ms at all times', 'assay sensitivity: moxifloxacin effect detected', c='end')],
    ])
    primer += '<h3>The arithmetic: correcting QT and reading the bound</h3>' + col(
        'QT shortens as heart rate rises, so it is corrected for the RR interval (RR = 60 ÷ heart rate, in seconds). Bazett: QTcB = QT ÷ √RR. Fridericia: QTcF = QT ÷ ∛RR. Bazett over-corrects at fast heart rates, so QTcF is usually preferred. For QT 400 ms at 75 beats/min (RR 0.8 s): QTcB = 447 ms and QTcF = 431 ms.',
        'The regulatory threshold applies to the <b>upper bound</b>, not the mean. With a mean ΔΔQTc of 6 ms and a standard error of 2 ms, the one-sided 95% upper bound is 6 + 1.645 × 2 = 9.3 ms: negative. With the same mean and a standard error of 3 ms, the bound is 10.9 ms: not negative. In C-QTc modelling the predicted ΔΔQTc at the highest clinically relevant concentration is judged the same way.')
    primer += '''
  <form class="calc tool" id="t3" onsubmit="return false" aria-label="QT correction and ΔΔQTc bound">
    <p class="cgroup">1 · Correct the QT interval</p>
    <div><label for="t3-qt">QT (ms)</label><input id="t3-qt" type="number" min="200" max="700" step="1" value="400"></div>
    <div><label for="t3-hr">Heart rate (beats/min)</label><input id="t3-hr" type="number" min="30" max="180" step="1" value="75"></div>
    <div class="out full" id="t3-o1" aria-live="polite"></div>
    <p class="cgroup">2 · Is the effect excluded? (ΔΔQTc)</p>
    <div><label for="t3-m">Mean ΔΔQTc (ms)</label><input id="t3-m" type="number" step="0.1" value="6"></div>
    <div><label for="t3-se">Standard error (ms)</label><input id="t3-se" type="number" min="0.01" step="0.1" value="2"></div>
    <div class="out full" id="t3-o2" aria-live="polite"></div>
    <p class="cgroup">3 · Concentration–QTc prediction</p>
    <div><label for="t3-b0">Intercept (ms)</label><input id="t3-b0" type="number" step="0.1" value="0"></div>
    <div><label for="t3-b1">Slope (ms per 1000 ng/mL)</label><input id="t3-b1" type="number" step="0.1" value="3.9"></div>
    <div><label for="t3-c">Cmax at highest clinical exposure (ng/mL)</label><input id="t3-c" type="number" min="0" step="1" value="2500"></div>
    <div class="out full" id="t3-o3" aria-live="polite"></div>
  </form>
  <p class="fnote">Bazett QTcB = QT/√RR; Fridericia QTcF = QT/∛RR; RR = 60/HR in seconds. Upper bound = mean + 1.645 × SE (one-sided 95%); "negative" if below 10 ms. Part 3 is a linear model ΔΔQTc = intercept + slope × concentration; the default slope of 3.9 ms per 1000 ng/mL is the moxifloxacin estimate from Bloomfield and colleagues (Chapter 2), and 2500 ng/mL is an illustrative concentration. A real C-QTc analysis also needs the confidence interval of the prediction.</p>'''
    primer += '<h3>Planning QT assessment, step by step</h3>' + steplist([
        ('Check the molecule.', 'Small molecules need QT assessment; for large targeted proteins and monoclonal antibodies a dedicated study is usually not needed (ICH E14 Q&A R2, 2014).'),
        ('Decide early or dedicated.', 'If SAD/MAD can reach high enough exposure, plan intensive ECGs there for C-QTc analysis (Q&A R3, 2015); otherwise plan a TQT study.'),
        ('Cover the worst case.', 'Include a supratherapeutic dose or concentration that covers drug interactions and organ impairment (terfenadine shows why).'),
        ('Prove the study can see an effect.', 'A positive control (moxifloxacin) or, in C-QTc, adequate exposure range and bias checks.'),
        ('Pre-specify the analysis.', 'Correction method, time points, model and the 10 ms decision rule.'),
        ('Plan the label consequence.', 'A positive result means ECG monitoring in later trials and possibly dose limits (citalopram, ondansetron).'),
    ])
    tool_js = r'''
  (function(){ if(!$('t3')) return;
    function run(){
      var qt=num('t3-qt'), hr=num('t3-hr'), o1=$('t3-o1');
      if(qt>0&&hr>0){ var rr=60/hr; o1.innerHTML='<div><b>'+f(rr,3)+' s</b><span>RR interval</span></div><div><b>'+f(qt/Math.sqrt(rr),0)+' ms</b><span>QTcB (Bazett)</span></div><div><b>'+f(qt/Math.cbrt(rr),0)+' ms</b><span>QTcF (Fridericia)</span></div>'; } else o1.innerHTML='<p>Enter QT and heart rate.</p>';
      var m=num('t3-m'), se=num('t3-se'), o2=$('t3-o2');
      if(isFinite(m)&&se>0){ var ub=m+1.645*se; o2.innerHTML='<div><b>'+f(ub,1)+' ms</b><span>upper one-sided 95% bound</span></div><div><b>'+(ub<10?'Negative':'Not excluded')+'</b><span>'+(ub<10?'bound below 10 ms':'bound at or above 10 ms')+'</span></div>'; } else o2.innerHTML='<p>Enter a mean and a positive standard error.</p>';
      var b0=num('t3-b0'), b1=num('t3-b1'), c=num('t3-c'), o3=$('t3-o3');
      if(isFinite(b0)&&isFinite(b1)&&c>=0){ var p=b0+b1*c/1000; o3.innerHTML='<div><b>'+f(p,1)+' ms</b><span>predicted ΔΔQTc at '+c+' ng/mL</span></div><div><b>'+(p<10?'Below 10 ms':'10 ms or more')+'</b><span>point estimate only; check the CI</span></div>'; } else o3.innerHTML='<p>Enter intercept, slope and concentration.</p>';
    }
    bindTool('t3', run);
  })();
'''
    S = lambda doi, pmid: f' · doi:{doi} · PMID {pmid}'

    c1 = chapter('terfenadine', 1, 'DDI with ECG · Healthy volunteers · Why ICH E14 exists',
        'Terfenadine and ketoconazole · The interaction that taught regulators about QT',
        'Honig PK, Wortham DC, Zamani K, et al. JAMA 1993;269:1513–8 · PMID 8445813',
        [('Volunteers', '6', '4 men, 2 women, aged 24–35'), ('Terfenadine', '60 mg', 'every 12 h for 7 days'), ('Ketoconazole', '200 mg', 'every 12 h, added'),
         ('Completed course', '2 of 6', 'others stopped early for ECG changes'), ('Parent drug', 'Detectable', 'in all six after ketoconazole')],
        schem('Terfenadine–ketoconazole: each person as own control', [
            [B('6 healthy volunteers, no other medicines')],
            [B('Terfenadine 60 mg every 12 h to steady state (7 days)', 'PK profile + ECG', c='a1')],
            [B('Add ketoconazole 200 mg every 12 h', 'second PK profile + ECG', c='a2')],
            [B('Readout', 'terfenadine and acid-metabolite levels; QTc', c='end')],
        ]),
        [('Design', 'Prospective study with each participant as his or her own control; outpatient clinic plus inpatient telemetry'),
         ('Population', '6 healthy volunteers (4 men, 2 women, 24–35 years) taking no other medicines'),
         ('Intervention', 'Terfenadine 60 mg every 12 h for 7 days, then ketoconazole 200 mg every 12 h added'),
         ('Measures', 'Serum terfenadine and acid metabolite; corrected QT interval'),
         ('Result', 'Unmetabolized terfenadine detectable in all six after ketoconazole, with QTc prolongation; 4 of 6 had ketoconazole shortened because of repolarization abnormalities')],
        bars('Terfenadine–ketoconazole: participants by outcome', [(None, [
            ('Unmetabolized terfenadine detected', 6, 2, None, 'all 6'), ('Ketoconazole stopped early (ECG)', 4, 2, None, '4 of 6'), ('Completed the full course', 2, 1, None, '2 of 6')])],
            xmax=6, unit='', step=1, label_w=270, note='Counts from the abstract. The abstract reports QTc prolongation without a mean value, so no QTc number is shown.'),
        col('No arrhythmia is reported, but the study had to stop the interacting drug early in most participants because of significant repolarization abnormalities: the safety finding was the result.'),
        [('Why this study mattered.', 'The parent drug is normally almost completely metabolized by CYP3A, so standard doses looked safe. Block that pathway and the parent, which affects cardiac repolarization, accumulates. Worst-case exposure, not usual exposure, defines cardiac risk.'),
         ('The design lesson for QT studies.', 'TQT studies include a supratherapeutic dose, and C-QTc analyses must cover the highest concentrations expected with interacting drugs or organ impairment.')],
        ('small and uncontrolled.', 'Six participants, no placebo, and ECGs at only a few time points. It shows the mechanism clearly but would not meet modern TQT standards.'),
        levers('the terfenadine–ketoconazole study', 'An interaction study with ECG endpoints, not a QT study by today\'s definition.', [
            ['Control', 'Each participant\'s own baseline', 'Placebo and positive control', 'Simple; no protection against time effects.'],
            ['Exposure', 'Steady state, then inhibited metabolism', 'Single therapeutic dose', 'Captured the worst case.'],
            ['ECG', 'Clinical ECGs plus telemetry', 'Intensive, time-matched, core-lab ECGs', 'Enough for safety; not for precise ΔΔQTc.'],
        ]),
        proscons(['Exposed the mechanism (CYP3A block → parent accumulation).', 'Each participant as own control.', 'Safety stopping applied in real time.'],
                 ['Six participants.', 'No placebo or positive control.', 'QTc reported without precise estimates in the abstract.']),
        ['Honig PK, Wortham DC, Zamani K, et al. Terfenadine-ketoconazole interaction. Pharmacokinetic and electrocardiographic consequences. JAMA 1993;269:1513–8.'],
        heff='Results', hsaf='Safety')

    c2 = chapter('moxifloxacin', 2, 'Positive control · Crossover · Healthy volunteers',
        'Moxifloxacin 400 mg · How large is the positive control?',
        'Bloomfield DM, Kost JT, Ghosh K, et al. Clin Pharmacol Ther 2008;84:475–80' + S('10.1038/clpt.2008.33', 19238652),
        [('Participants', '20', 'healthy'), ('Design', '2-period', 'placebo-controlled crossover'), ('ΔΔQTc', '7.5–12.5 ms', 'mean increase over time'),
         ('C-QTc slope', '3.9 ms', 'per 1000 ng/mL'), ('ECGs', 'Replicate', '12-lead Holter, manual core-lab reading')],
        schem('Moxifloxacin: two-period crossover', [
            [B('20 healthy participants, randomized sequence')],
            [B('Period 1', 'moxifloxacin 400 mg or placebo', c='a3'), B('Washout', c='note'), B('Period 2', 'the other treatment', c='a2')],
            [B('Replicate 12-lead Holter ECGs; core lab; manual reading by a cardiologist', c='key')],
            [B('Compare time-matched vs pre-dose baselines; PK–QTc model', c='end')],
        ]),
        [('Design', 'Randomized, placebo-controlled, two-period crossover'),
         ('Population', '20 healthy participants'),
         ('Treatments', 'Moxifloxacin 400 mg vs placebo'),
         ('ECG method', 'Replicate ECGs on a digital 12-lead Holter, extracted in a core laboratory and read manually by a cardiologist'),
         ('Questions', 'Size of the moxifloxacin effect; time-matched vs pre-dose baseline; concentration–QTc slope'),
         ('Result', 'Placebo- and baseline-corrected QTc rose 7.5–12.5 ms; slope 3.9 ms per 1000 ng/mL; similar effect with either baseline, slightly more variability with time-matched')],
        bars('Moxifloxacin 400 mg: size of the QTc effect', [(None, [
            ('Mean ΔΔQTc, lowest time point reported', 7.5, 3, None, 'ms'), ('Mean ΔΔQTc, highest time point reported', 12.5, 3, None, 'ms'), ('E14 threshold of concern', 10, 2, None, 'ms (upper bound)')])],
            xmax=15, unit=' ms', step=5, label_w=280, note='The 10 ms bar is the ICH E14 regulatory threshold, shown for scale; it is not a result of this study.'),
        col('A single 400 mg dose of moxifloxacin is a standard therapeutic dose; the study was designed to measure ECG effects, not to look for adverse events.'),
        [('Why a positive control.', 'A "negative" TQT result means little if the study could not have detected a small effect. Moxifloxacin reliably lengthens QTc by roughly the size of interest (around 10 ms), so detecting it proves assay sensitivity.'),
         ('Why the baseline question matters.', 'Time-matched baselines need a full extra day of ECGs. This study found they added variability without changing the effect, supporting the simpler pre-dose baseline.')],
        ('one dose, one population.', 'Twenty healthy participants and one dose; the slope estimate is a useful reference but not a universal constant.'),
        levers('the moxifloxacin study', 'A methods study that shaped how TQT studies are run.', [
            ['Baseline', 'Time-matched and pre-dose compared', 'One baseline only', 'Answered a costly design question.'],
            ['ECG reading', 'Manual, core lab, replicates', 'Automated machine reading', 'Lower noise; more cost.'],
            ['Analysis', 'By time point and PK–QTc model', 'Time point only', 'Gave a concentration slope for later use.'],
        ]),
        proscons(['Crossover reduces between-person variability.', 'Quantified the positive-control effect.', 'Tested a cost-saving baseline choice.'],
                 ['Small (n = 20).', 'Single dose only.', 'Healthy volunteers only.']),
        ['Bloomfield DM, Kost JT, Ghosh K, et al. The effect of moxifloxacin on QTc and implications for the design of thorough QT studies. Clin Pharmacol Ther 2008;84:475–80. doi:10.1038/clpt.2008.33'],
        heff='Results', hsaf='Safety')

    c3 = chapter('iqcsrc', 3, 'Concentration–QTc · SAD-like study · Six drugs',
        'IQ-CSRC study · Can early-phase data replace the TQT study?',
        'Darpo B, Benson C, Dota C, et al. Clin Pharmacol Ther 2015;97:326–35' + S('10.1002/cpt.60', 25670536),
        [('Drugs', '6', '5 QT-positive, 1 negative'), ('Per drug', '9', 'participants (6 for placebo)'), ('Doses', '2', 'per drug'),
         ('Positive slopes', '5 of 5', 'positive drugs detected'), ('Negative drug', '< 10 ms', 'excluded at 6× therapeutic dose')],
        schem('IQ-CSRC: a small, SAD-like study design', [
            [B('Healthy participants')],
            [B('Ondansetron', c='a2'), B('Quinine', c='a2'), B('Dolasetron', c='a2'), B('Moxifloxacin', c='a2'), B('Dofetilide', c='a2'), B('Levocetirizine (negative)', c='a1')],
            [B('9 per drug at 2 dose levels; 6 on placebo', c='key')],
            [B('Exposure–response (C-QTc) analysis for each drug', c='end')],
        ]),
        [('Sponsor', 'Consortium for Innovation and Quality in Pharmaceutical Development (IQ) and Cardiac Safety Research Consortium (CSRC), with FDA authors'),
         ('Design', 'Prospective, small study mimicking an early-phase SAD; two dose levels per drug'),
         ('Drugs', 'Positive: ondansetron, quinine, dolasetron, moxifloxacin, dofetilide (chosen to cause 10–12 ms and 15–20 ms QTcF prolongation). Negative: levocetirizine'),
         ('Sample', '9 participants per drug, 6 on placebo'),
         ('Analysis', 'Concentration vs ΔQTcF slope; predicted ΔΔQTcF with confidence interval'),
         ('Result', 'Significantly positive slopes for all five positive drugs; for levocetirizine an effect above 10 ms was excluded at 6-fold the therapeutic dose')],
        table(['Drug', 'Expected', 'C-QTc result'], [
            ['Ondansetron', 'Positive', 'Significant positive slope'], ['Quinine', 'Positive', 'Significant positive slope'], ['Dolasetron', 'Positive', 'Significant positive slope'],
            ['Moxifloxacin', 'Positive', 'Significant positive slope'], ['Dofetilide', 'Positive', 'Significant positive slope'], ['Levocetirizine', 'Negative', 'ΔΔQTcF > 10 ms excluded at 6× therapeutic dose']])
        + col('For the lower doses of the positive drugs, an effect above 10 ms could not be excluded (the upper confidence bound exceeded 10 ms), which is the correct answer for a drug that does prolong QT.'),
        col('All drugs were marketed medicines given in a controlled setting; the abstract reports no safety concerns.'),
        [('Why it changed regulation.', 'Nine people per drug detected every QT-positive drug and cleared the negative one. That evidence supported the ICH E14 Q&A (R3) of December 2015, which accepts C-QTc modelling of early-phase data as an alternative to a dedicated TQT.'),
         ('What it means for SAD/MAD design.', 'Intensive, high-quality ECGs and matched PK samples should be built into SAD/MAD cohorts, and the top dose should give enough exposure to cover the clinical worst case.')],
        ('one study, known drugs.', 'The drugs were chosen with known effects. For a new drug, C-QTc assumes a direct, linear concentration–effect relation without hysteresis, which must be checked.'),
        levers('the IQ-CSRC study', 'This design is now the default QT strategy for many small molecules.', [
            ['Setting', 'SAD-like cohorts', 'Dedicated TQT', 'No separate study; data come from Phase 1.'],
            ['Sample size', '9 per drug', 'Often 40 or more in a crossover TQT', 'Much smaller; relies on exposure range.'],
            ['Analysis', 'Concentration–response', 'By-time-point', 'Uses all ECG–PK pairs.'],
            ['Positive control', 'Not needed if exposure covers the range', 'Moxifloxacin', 'Assay sensitivity shown differently.'],
        ]),
        proscons(['Tested known positives and a negative.', 'Small, cheap, realistic Phase 1 sample.', 'Directly informed ICH policy.'],
                 ['Assumes a direct, linear C-QTc relation.', 'Needs high exposure in Phase 1.', 'Lower doses could not exclude 10 ms.']),
        ['Darpo B, Benson C, Dota C, et al. Results from the IQ-CSRC prospective study support replacement of the thorough QT study by QT assessment in the early clinical phase. Clin Pharmacol Ther 2015;97:326–35. doi:10.1002/cpt.60',
         'ICH E14 Questions & Answers (R3), 10 December 2015.'],
        heff='Results', hsaf='Safety')

    c4 = chapter('citalopram', 4, 'Thorough QT · Crossover · Label change',
        'Citalopram · A thorough QT study that capped the dose',
        'FDA Drug Safety Communication, 24 August 2011; revised 28 March 2012 (fda.gov). Study data also in HSA Singapore safety update, 20 April 2012',
        [('Participants', '119', 'healthy, non-depressed adults'), ('20 mg', '8.5 ms', 'max mean ΔΔQTc (90% CI 6.2–10.8)'), ('60 mg', '18.5 ms', 'max mean ΔΔQTc (90% CI 16.0–21.0)'),
         ('40 mg (estimated)', '12.6 ms', '90% CI 10.9–14.3'), ('New maximum', '40 mg/day', '20 mg/day if > 60 years')],
        schem('Citalopram TQT: randomized crossover', [
            [B('119 healthy adults')],
            [B('Citalopram 20 mg/day', c='a1'), B('Citalopram 60 mg/day', 'supratherapeutic', c='a1'), B('Placebo', c='a2'), B('Moxifloxacin 400 mg', 'positive control', c='a3')],
            [B('Individually corrected QTc; maximum mean difference from placebo', c='key')],
            [B('FDA review → dose limit and label change', c='end')],
        ]),
        [('Design', 'Randomized, multicentre, double-blind, placebo-controlled, active-controlled crossover thorough QT study (unpublished; reviewed by FDA)'),
         ('Population', '119 healthy, non-depressed adults'),
         ('Arms', 'Citalopram 20 and 60 mg/day, moxifloxacin 400 mg, placebo'),
         ('Result', 'Maximum mean prolongation of individually corrected QTc vs placebo: 8.5 ms (20 mg) and 18.5 ms (60 mg); 12.6 ms estimated for 40 mg'),
         ('Regulatory action', 'August 2011: no longer use doses above 40 mg/day. March 2012: maximum 20 mg/day if older than 60 years, hepatic impairment, CYP2C19 poor metabolizer or taking cimetidine')],
        forest('Citalopram: maximum mean QTc prolongation vs placebo', [
            ('20 mg/day', 'measured', 8.5, 6.2, 10.8, 1), ('40 mg/day', 'estimated', 12.6, 10.9, 14.3, 3), ('60 mg/day', 'measured', 18.5, 16.0, 21.0, 2)],
            left='Smaller', right='Larger prolongation', lo=0, hi=25, ticks=[0, 5, 10, 15, 20, 25], axlab='ms (90% CI)', esthead='ΔΔQTc (90% CI)', log=False, ref=10, fmt='{:.1f}',
            note='Values from FDA and HSA Singapore summaries of the unpublished study; the vertical line marks 10 ms. Even 20 mg had an upper bound above 10 ms.'),
        col('FDA also cited post-marketing reports of QT prolongation and torsades de pointes. Doses above 40 mg/day were judged to have too large an effect on the QT interval with no added benefit.'),
        [('Why the supratherapeutic dose decided the label.', '60 mg was then an allowed dose for some patients. The TQT showed it caused about 18.5 ms of prolongation, so the label maximum fell to 40 mg.'),
         ('Why special populations got lower limits.', 'Age, liver impairment, CYP2C19 poor metabolism and cimetidine all raise exposure, so they move patients up the concentration–QTc line, the same logic as terfenadine.')],
        ('unpublished data.', 'The study is known through regulators\' summaries, not a peer-reviewed paper, and the clinical consequences of the dose limit have been debated in observational studies.'),
        levers('the citalopram TQT', 'A post-approval TQT for an old drug.', [
            ['Timing', 'After approval, in response to reports', 'Before approval', 'Changed the label of a widely used drug.'],
            ['Doses', '20 and 60 mg', 'Therapeutic only', 'The supratherapeutic dose drove the decision.'],
            ['Correction', 'Individual', 'Fridericia', 'Fits each person\'s own QT–RR relation.'],
        ]),
        proscons(['Classic four-arm crossover with positive control.', 'Large sample (119).', 'Clear dose–response.'],
                 ['Not published as a full paper.', 'Healthy volunteers, not patients with depression.', 'The 40 mg value is an estimate.']),
        ['FDA Drug Safety Communication: Abnormal heart rhythms associated with high doses of Celexa (citalopram hydrobromide). 24 August 2011.',
         'FDA Drug Safety Communication: Revised recommendations for Celexa related to a potential risk of abnormal heart rhythms with high doses. 28 March 2012.',
         'Health Sciences Authority Singapore. Risk of dose-dependent QT prolongation with citalopram. 20 April 2012.'],
        heff='Results', hsaf='Safety and regulatory action')

    c5 = chapter('ondansetron', 5, 'Dedicated QT study · IV dose · Label change',
        'Ondansetron · A QT study that removed a dose',
        'FDA Drug Safety Communications, 29 June 2012 and 4 December 2012; MHRA Drug Safety Update, 2012 (gov.uk)',
        [('32 mg IV', '19.57 ms', 'max mean QTc prolongation (upper 90% CI 21.49)'), ('8 mg IV', '5.84 ms', 'upper 90% CI 7.76'), ('16 mg IV', '9.1 ms', 'predicted (upper 95% CI 11.2)'),
         ('Population', 'Healthy adults', 'IV over 15 minutes'), ('Action', '32 mg removed', 'max single IV dose 16 mg')],
        schem('Ondansetron QT study (as summarised by regulators)', [
            [B('Healthy adults')],
            [B('Ondansetron 8 mg IV over 15 min', c='a1'), B('Ondansetron 32 mg IV over 15 min', c='a2'), B('Placebo', c='note')],
            [B('Baseline- and placebo-corrected QTcF', c='key')],
            [B('June 2012: avoid 32 mg · December 2012: 32 mg removed and recalled', c='end')],
        ]),
        [('Population', 'Healthy adults'),
         ('Doses', 'Ondansetron 8 mg and 32 mg IV, each infused over 15 minutes'),
         ('Result', 'Maximum mean QTc prolongation 19.57 ms (upper 90% CI 21.49) at 32 mg and 5.84 ms (upper 90% CI 7.76) at 8 mg; 16 mg predicted 9.1 ms (upper 95% CI 11.2)'),
         ('FDA June 2012', '32 mg single IV dose should be avoided; no single IV dose above 16 mg'),
         ('FDA December 2012', '32 mg single IV dose removed from the label; 32 mg products voluntarily recalled'),
         ('Unchanged', 'Oral dosing and the lower IV dose for post-operative nausea')],
        bars('Ondansetron IV: maximum mean QTc prolongation', [(None, [
            ('8 mg IV', 5.84, 1, None, 'upper 90% CI 7.76'), ('16 mg IV (predicted)', 9.1, 3, None, 'upper 95% CI 11.2'), ('32 mg IV', 19.57, 2, None, 'upper 90% CI 21.49')])],
            xmax=25, unit=' ms', step=5, label_w=200, note='Values from the UK MHRA Drug Safety Update; FDA issued the corresponding communications in June and December 2012.'),
        col('The risk is QT prolongation leading to torsades de pointes. Regulators advised correcting hypokalaemia and hypomagnesaemia before infusion and caution in congenital long QT syndrome, heart failure, bradyarrhythmias and with other QT-prolonging drugs.'),
        [('Why a marketed dose was withdrawn.', 'The 32 mg dose produced about 20 ms of prolongation, far beyond the 10 ms threshold of concern, while the clinical need could be met by lower doses.'),
         ('Why prediction mattered.', 'The 16 mg dose was not tested; its effect was predicted from the concentration–effect relation and used to set the new maximum.')],
        ('regulatory summaries.', 'Full results are summarized by regulators; the exact design details (crossover or parallel, sample size) are not in the sources used here.'),
        levers('the ondansetron QT study', 'A post-approval QT study of an IV dose.', [
            ['Route', 'IV over 15 minutes', 'Oral', 'High peak concentration, the worst case for QT.'],
            ['Doses', '8 and 32 mg', 'One dose', 'Gave a dose–response and a prediction for 16 mg.'],
            ['Consequence', 'Dose removed, products recalled', 'Warning only', 'Strongest action short of withdrawal.'],
        ]),
        proscons(['Clear dose–response.', 'Prediction used to set a safe maximum.', 'Rapid regulatory action.'],
                 ['Design details not public in these sources.', 'Healthy adults, not cancer patients.', 'The 16 mg value is predicted, not measured.']),
        ['FDA Drug Safety Communication: New information regarding QT prolongation with ondansetron (Zofran). 29 June 2012.',
         'FDA Drug Safety Communication: Updated information on 32 mg intravenous ondansetron (Zofran) dose and pre-mixed ondansetron products. 4 December 2012.',
         'MHRA Drug Safety Update. Ondansetron (Zofran): important new intravenous dose restriction. 2012.'],
        heff='Results', hsaf='Safety and regulatory action')

    c6 = chapter('mab-qt', 6, 'Regulatory case · Monoclonal antibodies · No dedicated TQT',
        'Monoclonal antibodies · When a thorough QT study is not needed',
        'ICH E14 Questions & Answers (R2), 21 March 2014 (question on large targeted proteins and monoclonal antibodies); ICH E14/S7B Q&As, 21 February 2022',
        [('Guidance', 'ICH E14 Q&A R2', '21 March 2014'), ('Molecules', 'Large proteins, mAbs', 'low likelihood of direct ion-channel block'), ('Usual approach', 'No TQT', 'unless a specific signal'),
         ('Still needed', 'ECGs', 'in early and later trials'), ('Later update', 'E14/S7B Q&A', 'February 2022')],
        schem('QT assessment for a monoclonal antibody', [
            [B('Large targeted protein or mAb')],
            [B('Direct hERG block unlikely', 'size prevents channel access', c='a1')],
            [B('Any signal?', 'nonclinical, mechanism (e.g. targets cardiac ion channels), or ECG findings', c='key')],
            [B('No signal: no dedicated QT study; ECG monitoring in routine trials', c='a3'), B('Signal: dedicated assessment', c='a2')],
        ]),
        [('Source', 'ICH E14 Q&A (R2), 21 March 2014, question on large targeted proteins and monoclonal antibodies'),
         ('Principle', 'Large proteins and monoclonal antibodies have a low likelihood of direct ion-channel interactions'),
         ('Consequence', 'A thorough QT study is not usually necessary unless the mechanism or nonclinical/clinical data suggest a risk'),
         ('What remains', 'ECG safety monitoring in clinical trials'),
         ('Later development', 'ICH E14/S7B Q&As (February 2022) integrated nonclinical (S7B) data into the clinical QT decision')],
        col('This chapter describes a regulatory principle rather than one trial. The examples elsewhere in the library (evolocumab, dupilumab, secukinumab) followed this route: no dedicated TQT study is described in their Phase 1 reports used here.'),
        col('Exceptions arise when the antibody targets an ion channel or cardiac pathway, or when ECG changes appear in trials.'),
        [('Why size matters.', 'hERG block happens when small molecules enter the channel pore from inside the cell. Antibodies are far too large, so the mechanism that drives most drug-induced QT prolongation does not apply.'),
         ('What a sponsor must still do.', 'Justify the waiver in the development plan, collect ECGs in Phase 1–3, and reassess if signals appear.')],
        ('a principle, not proof.', 'Indirect effects (on heart rate, electrolytes or cardiac function) can still change the ECG; the waiver covers direct ion-channel effects.'),
        levers('the mAb QT approach', 'The question shifts from "how big is the effect?" to "is there any reason to expect one?"', [
            ['Dedicated study', 'Usually none', 'TQT', 'Saves a study and volunteers.'],
            ['Evidence', 'Mechanism + routine ECGs', 'Intensive ECG study', 'Relies on biology and monitoring.'],
            ['Trigger for more', 'Signal or cardiac target', 'Always', 'Targeted, not blanket, assessment.'],
        ]),
        proscons(['Avoids unnecessary studies.', 'Biologically grounded.', 'Keeps ECG monitoring in place.'],
                 ['Not a trial; no effect size.', 'Indirect effects remain possible.', 'Needs justification case by case.']),
        ['ICH E14 Questions & Answers (R2), 21 March 2014.', 'ICH E14/S7B Clinical and Nonclinical Evaluation of QT/QTc Interval Prolongation and Proarrhythmic Potential — Questions and Answers, 21 February 2022.'],
        heff='What the guidance says', hsaf='Exceptions')

    foc = QA_CSS + infocus('infocus', 'QT assessment', 'QT assessment: thorough QT study vs concentration–QTc modelling',
        'Every new small-molecule drug must be checked for its effect on the <b>QT interval</b>. The question is whether it prolongs heart-rate-corrected QT by about 5 ms or more; the decision uses the <b>upper bound of the one-sided 95% CI</b> of the placebo- and baseline-corrected change (ΔΔQTc), with 10 ms as the threshold.',
        ('Two ways to assess QT', ['', 'Thorough QT (TQT) study', 'Concentration–QTc (C-QTc) in early phase'],
         [['When', 'Dedicated study, usually after Phase 1', 'Within SAD/MAD'], ['Population', 'Healthy volunteers, often 40+ in crossover', 'SAD/MAD cohorts (e.g. 9 per drug in IQ-CSRC)'],
          ['Assay sensitivity', 'Moxifloxacin positive control', 'Adequate exposure range; model checks'], ['Analysis', 'By time point', 'Exposure–response model'],
          ['Basis', 'ICH E14 (2005)', 'ICH E14 Q&A R3 (2015)']]),
        ('Running a QT assessment', [
            ('Molecule type.', 'Small molecule: assess. mAb or large protein: usually justify no dedicated study.'),
            ('Choose the route.', 'C-QTc in Phase 1 if exposure covers the worst case; otherwise TQT.'),
            ('Worst-case exposure.', 'Supratherapeutic dose covering DDIs and organ impairment.'),
            ('ECG quality.', 'Replicate, time-matched ECGs, central reading, QTcF or individual correction.'),
            ('Decision.', 'Negative if the upper bound is below 10 ms; otherwise ECG monitoring in later trials and possible dose limits.'),
        ]),
        ('Worked example (calculator defaults)', [
            'QT 400 ms at 75 beats/min: RR 0.8 s, QTcB 447 ms, QTcF 431 ms.',
            'Mean ΔΔQTc 6 ms with SE 2 ms: upper bound 9.3 ms, negative. With SE 3 ms: 10.9 ms, not negative.',
            'Moxifloxacin slope 3.9 ms per 1000 ng/mL at 2500 ng/mL predicts 9.75 ms.']),
        [('Terfenadine', 'Ketoconazole blocked metabolism; parent drug accumulated and QTc lengthened in six volunteers.'),
         ('Moxifloxacin', 'Positive control: 7.5–12.5 ms ΔΔQTc in 20 volunteers.'),
         ('IQ-CSRC', 'Nine per drug detected five QT-positive drugs and cleared levocetirizine.'),
         ('Citalopram', 'TQT in 119: 8.5 ms (20 mg), 18.5 ms (60 mg); maximum dose set at 40 mg/day.'),
         ('Ondansetron', '32 mg IV: 19.57 ms; dose removed, maximum single IV dose 16 mg.'),
         ('Monoclonal antibodies', 'Usually no dedicated study (ICH E14 Q&A R2, 2014).')],
        ['Standardized, regulator-accepted decision rule', 'C-QTc uses data already being collected', 'Supratherapeutic exposure finds worst cases'],
        ['TQT is costly and uses many volunteers', 'C-QTc needs high Phase 1 exposure and model assumptions', 'Healthy volunteers may not reflect patients'],
        [('Threshold.', 'Upper one-sided 95% bound of ΔΔQTc below 10 ms.'), ('Positive control.', 'Moxifloxacin 400 mg, about 7.5–12.5 ms.'),
         ('Alternative.', 'C-QTc modelling of SAD/MAD data (ICH E14 Q&A R3, 2015).'), ('Antibodies.', 'Usually exempt from a TQT.'),
         ('Worst case.', 'Cover interactions and organ impairment.')],
        [('Why is moxifloxacin included in a TQT study?', 'To prove assay sensitivity: it reliably lengthens QTc by about 7.5–12.5 ms, so detecting it shows the study could detect a small effect.'),
         ('What makes a TQT "negative"?', 'The upper bound of the one-sided 95% CI for ΔΔQTc is below 10 ms at all time points.'),
         ('What did the IQ-CSRC study show?', 'Small SAD-like cohorts with C-QTc analysis detected five QT-positive drugs and excluded a 10 ms effect for a negative drug.'),
         ('Why was the citalopram dose limited to 40 mg/day?', 'The TQT showed 18.5 ms prolongation at 60 mg with no added benefit above 40 mg.'),
         ('Why do mAbs usually not need a TQT?', 'Their size makes direct hERG channel block very unlikely.')],
        ['ICH E14. The clinical evaluation of QT/QTc interval prolongation and proarrhythmic potential for non-antiarrhythmic drugs. May 2005.', 'ICH E14 Q&A (R2), 21 March 2014; (R3), 10 December 2015.',
         'Bloomfield DM, et al. Clin Pharmacol Ther 2008;84:475–80.', 'Darpo B, et al. Clin Pharmacol Ther 2015;97:326–35.'])

    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Six ways cardiac safety has been tested</h2><div style="margin-top:16px"></div>' + col('The six cases move from the problem (terfenadine), through the tools (moxifloxacin, C-QTc), to consequences (citalopram, ondansetron) and the exemption (antibodies).')
    comp += '<h3>At a glance</h3>' + table(['', 'Terfenadine', 'Moxifloxacin', 'IQ-CSRC', 'Citalopram', 'Ondansetron', 'mAbs'], [
        ['Type', 'DDI with ECG', 'Positive-control study', 'C-QTc study', 'Thorough QT', 'Dedicated QT study', 'Guideline principle'],
        ['Participants', '6', '20', '9 per drug', '119', 'Healthy adults', '—'],
        ['Control', 'Own baseline', 'Placebo (crossover)', 'Placebo', 'Placebo + moxifloxacin', 'Placebo', '—'],
        ['Main number', 'Parent drug detectable in 6/6', '7.5–12.5 ms', '5/5 positives detected', '18.5 ms at 60 mg', '19.57 ms at 32 mg', 'No TQT usually'],
        ['Consequence', 'Worst-case exposure principle', 'Assay sensitivity standard', 'ICH E14 Q&A R3', 'Max 40 mg/day', '32 mg IV removed', 'Waiver']])
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (TQT default)', 'Terfenadine', 'Moxifloxacin', 'IQ-CSRC', 'Citalopram', 'Ondansetron', 'mAbs'], [
        ['Dedicated study (yes)', '!DDI study', 'Yes', '!Phase 1-like', 'Yes', 'Yes', '!None'],
        ['Positive control (moxifloxacin)', '!None', '!Is the control', '!Not needed', 'Moxifloxacin', 'Not reported', '!—'],
        ['Analysis (by time point)', '!Clinical ECG', 'Both', '!C-QTc', 'By time point', 'By time point + prediction', '!—'],
        ['Timing (pre-approval)', '!Post-marketing', 'Methods study', 'Methods study', '!Post-approval', '!Post-approval', 'Development']])
    comp += '<h3>Choosing a QT strategy · a short guide</h3>' + steplist([
        ('Antibody or large protein?', 'Justify no dedicated study; keep ECG monitoring (Chapter 6).'),
        ('Small molecule with high Phase 1 exposure?', 'Build intensive ECGs into SAD/MAD and use C-QTc (Chapter 3).'),
        ('Exposure limited or relation not direct?', 'Run a TQT with moxifloxacin (Chapters 2 and 4).'),
        ('Metabolic interactions likely?', 'Make sure exposure covers inhibited metabolism (Chapter 1).'),
        ('IV or high-peak dosing?', 'Test the highest peak concentrations (Chapter 5).'),
    ]) + '</section>\n'

    body = primer + '</section>\n' + foc + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c1 + c2 + c3 + c4 + c5 + c6 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'TQT, correction formulas, the 10 ms rule'), ('calculator', 'TOOL', 'Calculator', 'QTc correction, ΔΔQTc bound, C-QTc prediction'),
           ('infocus', 'IN FOCUS', 'QT assessment', 'TQT vs concentration–QTc'), ('terfenadine', 'CHAPTER 1', 'Terfenadine', 'The interaction behind ICH E14'),
           ('moxifloxacin', 'CHAPTER 2', 'Moxifloxacin', 'The positive control'), ('iqcsrc', 'CHAPTER 3', 'IQ-CSRC', 'C-QTc can replace the TQT'),
           ('citalopram', 'CHAPTER 4', 'Citalopram', 'TQT that capped the dose'), ('ondansetron', 'CHAPTER 5', 'Ondansetron', 'QT study that removed a dose'),
           ('mab-qt', 'CHAPTER 6', 'Monoclonal antibodies', 'Why a TQT is usually not needed'), ('compare', 'PART THREE', 'Across the volume', 'Variability and a strategy guide')]
    return page(3, 'Cardiac safety', 'VOLUME 3 OF 16 · CLINICAL PHARMACOLOGY', 'Cardiac Safety: QT/QTc Assessment',
                'Six cases that define how drugs are tested for QT prolongation: the interaction that started it, the positive control, the study that allowed concentration–QTc modelling, two label changes and the antibody exemption.',
                [('s1', 'Drug / lower dose'), ('s3', 'Positive control / predicted'), ('s2', 'Higher dose / threshold')], toc, body, tool_js, ready)
