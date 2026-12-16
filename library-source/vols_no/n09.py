import sys; sys.path.insert(0, './lib'); sys.path.insert(0, './vols')
from tmd_no import *
from infocus import infocus, QA_CSS

def build(ready):
    S = lambda doi, pmid: f' · doi:{doi} · PMID {pmid}'
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>Pivotal trials: the evidence a regulator approves on</h2>\n  <div style="margin-top:16px"></div>' + col(
        'A <b>pivotal (confirmatory) trial</b> tests a pre-specified hypothesis with control of the type I error, in the population and at the dose intended for the label. In the US, substantial evidence of effectiveness has traditionally meant <b>two adequate and well-controlled trials</b>, though one trial plus confirmatory evidence can suffice. ICH E9 sets the statistical principles; its addendum E9(R1) introduced the <b>estimand</b>.',
        'Key choices: control (placebo, active, or both), hypothesis (superiority or non-inferiority), endpoint (clinical outcome, validated scale or responder definition), multiplicity (coprimary or hierarchical endpoints), estimand (how to handle discontinuation and rescue) and size (events for outcome trials).',
        'This volume shows seven patterns: <b>twin identical trials</b> (SOLO 1/2, crisaborole AD-301/302), <b>twin trials with an active comparator in one</b> (ERASURE/FIXTURE), a <b>treatment-policy estimand</b> (STEP 1), an <b>event-driven active-controlled superiority trial stopped early</b> (PARADIGM-HF), a <b>single large trial on a clinical scale</b> (CLARITY AD) and a <b>non-inferiority trial with partial blinding</b> (RE-LY).')
    primer += schem('The generic pivotal trial', [
        [B('Population matching the intended label')],
        [B('Randomize (often 1:1 or 2:1)', c='key')],
        [B('Test drug at intended dose(s)', c='a1'), B('Placebo or active comparator', c='a2')],
        [B('Pre-specified primary endpoint, estimand and multiplicity strategy', c='note')],
        [B('Superiority or non-inferiority conclusion', c='end')],
    ])
    primer += '<h3>The arithmetic: non-inferiority and replication</h3>' + col(
        'In a <b>non-inferiority</b> trial on a ratio scale (where &lt; 1 favours the new drug), the new drug is non-inferior if the <b>upper</b> confidence limit of the ratio is below the margin M; it is superior if the upper limit is also below 1. The margin is chosen to preserve a fraction of the comparator’s effect versus placebo.',
        'For <b>replication</b>, if each of two independent trials has 90% power, the chance both succeed is 0.9 × 0.9 = 81%; at 80% power it falls to 64%. Example: RE-LY dabigatran 150 mg, RR 0.66 (0.53–0.82): upper limit &lt; 1, so superior and, with any margin above 1, non-inferior.')
    primer += '''
  <form class="calc tool" id="t9" onsubmit="return false" aria-label="Non-inferiority and replication">
    <p class="cgroup">Non-inferiority check (ratio, &lt; 1 favours new drug)</p>
    <div><label for="t9-e">Estimate (HR / RR)</label><input id="t9-e" type="number" step="0.01" value="0.91"></div>
    <div><label for="t9-l">Lower 95% limit</label><input id="t9-l" type="number" step="0.01" value="0.74"></div>
    <div><label for="t9-u">Upper 95% limit</label><input id="t9-u" type="number" step="0.01" value="1.11"></div>
    <div><label for="t9-m">Non-inferiority margin</label><input id="t9-m" type="number" step="0.01" value="1.3"></div>
    <p class="cgroup">Two pivotal trials</p>
    <div><label for="t9-p">Power of each trial (%)</label><input id="t9-p" type="number" min="1" max="99.9" step="0.1" value="90"></div>
    <div class="out full" id="t9-o" aria-live="polite"></div>
  </form>
  <p class="fnote">Default ratio values are RE-LY dabigatran 110 mg vs warfarin (RR 0.91, 0.74–1.11). The margin of 1.3 is an illustrative value, not the RE-LY margin. Replication probability assumes independent trials with true effect equal to the design effect.</p>'''
    primer += '<h3>Planning pivotal evidence, step by step</h3>' + steplist([
        ('Fix the label claim.', 'Population, dose and endpoint the label will state.'),
        ('Choose the control.', 'Placebo where ethical; active comparator for positioning or when placebo is not acceptable.'),
        ('Define the estimand.', 'Treatment policy, hypothetical or composite handling of intercurrent events.'),
        ('Control multiplicity.', 'Coprimary endpoints, hierarchical testing or α-splitting across doses.'),
        ('Size for the effect that matters.', 'Events for outcome trials; responders for scales.'),
        ('Plan replication.', 'Twin trials or one trial plus confirmatory evidence.'),
    ])
    tool_js = r'''
  (function(){ if(!$('t9')) return;
    function run(){
      var e=num('t9-e'), l=num('t9-l'), u=num('t9-u'), m=num('t9-m'), p=num('t9-p'), o=$('t9-o');
      var ni = u<m ? 'Non-inferior' : 'Not shown non-inferior', sup = u<1 ? 'Superior' : (l>1 ? 'Inferior' : 'Not superior');
      var pp=(p>0&&p<100)? Math.pow(p/100,2)*100 : NaN;
      var ok=l<=e&&e<=u, est='<div><b>'+e+' ('+l+' to '+u+')</b><span>'+(ok?'estimate with 95% CI':'check: the estimate should lie between the limits')+'</span></div>';
      o.innerHTML=est+'<div><b>'+ni+'</b><span>upper limit '+u+' vs margin '+m+'</span></div><div><b>'+sup+'</b><span>upper limit vs 1.0</span></div><div><b>'+(isFinite(pp)?f(pp,1)+'%':'–')+'</b><span>probability both of two trials succeed</span></div>';
    }
    bindTool('t9', run);
  })();
'''

    tl_solo = gantt('SOLO 1 and SOLO 2: twin trials run in parallel (weeks)', [
        ('SOLO 1', '671 patients', 0, 16, 1, '16 weeks'), ('SOLO 2', '708 patients', 0, 16, 1, '16 weeks'),
        ('Primary assessment', 'IGA 0/1 + ≥ 2-point improvement', 16, 16, 2, 'week 16')],
        0, 18, [(0, '0'), (4, '4'), (8, '8'), (12, '12'), (16, '16')],
        note='Identical design; bars aligned at week 0. Responders could continue into SOLO-CONTINUE (Vol. 11). Calendar dates are not given in the abstract.', label_w=240)
    c1 = chapter('solo', 1, 'Twin identical Phase 3 · Placebo · Two regimens · mAb',
        'SOLO 1 and SOLO 2 · Replication by design',
        'Simpson EL, Bieber T, Guttman-Yassky E, et al. N Engl J Med 2016;375:2335–48 · NCT02277743, NCT02277769' + S('10.1056/NEJMoa1610020', 27690741),
        [('Enrolled', '671 + 708', 'SOLO 1 + SOLO 2'), ('Allocation', '1:1:1', 'Q2W, QW, placebo'), ('IGA success, SOLO 1', '38% · 37%', 'vs 10% placebo'),
         ('IGA success, SOLO 2', '36% · 36%', 'vs 8% placebo'), ('Duration', '16 weeks', '')],
        schem('SOLO 1 = SOLO 2', [
            [B('Adults, moderate-to-severe AD, inadequate response to topicals')],
            [B('Dupilumab 300 mg Q2W', '(alternating with placebo)', c='a1'), B('Dupilumab 300 mg QW', c='a1'), B('Placebo QW', c='a2')],
            [B('Primary: IGA 0/1 and ≥ 2-point reduction at week 16', c='end')],
        ]),
        [('Design', 'Two randomized, placebo-controlled Phase 3 trials of identical design'), ('Arms', 'Dupilumab 300 mg weekly; 300 mg every other week alternating with placebo; placebo'),
         ('Primary', 'IGA 0/1 with ≥ 2-point reduction at week 16'), ('Key secondary', 'EASI-75; pruritus; anxiety/depression; quality of life'),
         ('Result', 'SOLO 1: 38%, 37% vs 10%; SOLO 2: 36%, 36% vs 8% (all p &lt; 0.001)')],
        bars('IGA success at week 16', [('SOLO 1', [('Q2W', 38, 1, None, ''), ('QW', 37, 1, None, ''), ('Placebo', 10, 2, None, '')]), ('SOLO 2', [('Q2W', 36, 1, None, ''), ('QW', 36, 1, None, ''), ('Placebo', 8, 2, None, '')])], xmax=50, step=10),
        col('Injection-site reactions and conjunctivitis were more frequent with dupilumab than placebo.'),
        [('Why twins.', 'Two identical trials provide independent replication, the classic basis for approval.'),
         ('Why both regimens.', 'Weekly added nothing over every other week, supporting the less frequent label dose.')],
        ('16 weeks only.', 'Longer-term maintenance and safety came from CHRONOS and extension studies.'),
        levers('SOLO', 'Twin pivotal trials.', [['Replication', 'Two identical trials', 'One large', 'Regulatory standard.'], ['Regimens', 'QW + Q2W', 'One', 'Confirms interval.'], ['Endpoint', 'IGA responder', 'Continuous EASI', 'Clinically interpretable.']]),
        proscons(['Robust replication.', 'Consistent results.', 'Interval confirmed.'], ['Short duration.', 'Placebo only.', 'Adults only.']),
        ['Simpson EL, Bieber T, Guttman-Yassky E, et al. Two phase 3 trials of dupilumab versus placebo in atopic dermatitis. N Engl J Med 2016;375:2335–48. doi:10.1056/NEJMoa1610020'], timeline=tl_solo)

    tl_sec = gantt('ERASURE / FIXTURE: dosing schedules (weeks)', [
        ('Secukinumab loading', 'weekly × 5', 0, 4, 1, 'weeks 0–4'), ('Secukinumab maintenance', 'every 4 weeks', 4, 52, 1, 'to week 52'),
        ('Etanercept (FIXTURE)', '50 mg twice weekly', 0, 12, 3, '× 12 weeks'), ('Etanercept (FIXTURE)', 'then once weekly', 12, 52, 3, 'to week 52'),
        ('Coprimary assessment', 'PASI 75 + IGA 0/1', 12, 12, 2, 'week 12')],
        0, 54, [(0, '0'), (4, '4'), (12, '12'), (24, '24'), (36, '36'), (52, '52')],
        note='From the abstract: secukinumab once weekly for 5 weeks (doses at weeks 0–4), then every 4 weeks; etanercept twice weekly for 12 weeks then weekly. Both trials ran 52 weeks; placebo handling after week 12 is not described in the abstract.', label_w=230)
    c2 = chapter('erasure-fixture', 2, 'Twin Phase 3 · Placebo + active (one trial) · Coprimary endpoints · mAb',
        'ERASURE and FIXTURE · Beating placebo and the standard of care',
        'Langley RG, Elewski BE, Lebwohl M, et al. N Engl J Med 2014;371:326–38 · NCT01365455, NCT01358578' + S('10.1056/NEJMoa1314258', 25007392),
        [('Randomized', '738 + 1306', 'ERASURE + FIXTURE'), ('PASI 75, 300 mg', '81.6% · 77.1%', 'ERASURE · FIXTURE'), ('Etanercept', '44.0%', 'PASI 75, FIXTURE'),
         ('Placebo', '4.5% · 4.9%', 'PASI 75'), ('Duration', '52 weeks', 'primary at week 12')],
        schem('Twin trials, one with an active comparator', [
            [B('Moderate-to-severe plaque psoriasis')],
            [B('Secukinumab 300 mg', c='a1'), B('Secukinumab 150 mg', c='a1'), B('Placebo', c='a2'), B('Etanercept 50 mg (FIXTURE only)', c='a3')],
            [B('Coprimary: PASI 75 and IGA 0/1 at week 12', c='end')],
        ]),
        [('Design', 'Two Phase 3, double-blind, 52-week trials'), ('Arms', 'Secukinumab 300 or 150 mg; placebo; etanercept in FIXTURE only'), ('Coprimary', 'PASI 75 and modified IGA 0/1 at week 12 (both must succeed)'),
         ('PASI 75', 'ERASURE 81.6%, 71.6% vs 4.5%; FIXTURE 77.1%, 67.0% vs 44.0% etanercept and 4.9% placebo'), ('IGA 0/1', 'ERASURE 65.3%, 51.2% vs 2.4%; FIXTURE 62.5%, 51.1% vs 27.2% and 2.8%')],
        bars('PASI 75 at week 12', [('ERASURE', [('300 mg', 81.6, 1, None, ''), ('150 mg', 71.6, 1, None, ''), ('Placebo', 4.5, 2, None, '')]),
            ('FIXTURE', [('300 mg', 77.1, 1, None, ''), ('150 mg', 67.0, 1, None, ''), ('Etanercept', 44.0, 3, None, ''), ('Placebo', 4.9, 2, None, '')])], step=20),
        col('Infection rates were higher with secukinumab than placebo and similar to etanercept.'),
        [('Why an active comparator.', 'Superiority over etanercept positioned secukinumab against the standard of care, not just placebo.'),
         ('Why coprimary.', 'Both PASI 75 and IGA had to succeed: a stricter requirement than either alone.')],
        ('double-dummy burden.', 'Comparing injectables on different schedules requires matching placebo injections.'),
        levers('ERASURE/FIXTURE', 'Placebo plus active.', [['Comparator', 'Etanercept in one trial', 'Placebo only', 'Positioning.'], ['Endpoints', 'Coprimary', 'Single', 'Stricter.'], ['Doses', '150 + 300', 'One', 'Label flexibility.']]),
        proscons(['Placebo + active.', 'Replicated.', '52-week data.'], ['Double-dummy complexity.', 'Etanercept is an older comparator.', 'Primary at 12 weeks.']),
        ['Langley RG, Elewski BE, Lebwohl M, et al. Secukinumab in plaque psoriasis — results of two phase 3 trials. N Engl J Med 2014;371:326–38. doi:10.1056/NEJMoa1314258'], timeline=tl_sec)

    c3 = chapter('step1', 3, 'Phase 3 · 2:1 placebo · Coprimary · Treatment-policy estimand · Peptide',
        'STEP 1 · Defining the question with an estimand',
        'Wilding JPH, Batterham RL, Calanna S, et al. N Engl J Med 2021;384:989–1002 · NCT03548935' + S('10.1056/NEJMoa2032183', 33567185),
        [('Randomized', '1961', '2:1'), ('Weight change', '−14.9% vs −2.4%', 'difference −12.4 points'), ('≥ 5% loss', '86.4% vs 31.5%', ''),
         ('≥ 15% loss', '50.5% vs 4.9%', ''), ('Duration', '68 weeks', 'plus lifestyle intervention')],
        schem('STEP 1', [
            [B('BMI ≥ 30, or ≥ 27 with a weight-related condition; no diabetes')],
            [B('Semaglutide 2.4 mg weekly + lifestyle', c='a1'), B('Placebo + lifestyle', c='a2')],
            [B('Estimand: effect regardless of discontinuation or rescue (treatment policy)', c='key')],
            [B('Coprimary: % weight change; ≥ 5% weight loss at week 68', c='end')],
        ]),
        [('Design', 'Double-blind, randomized 2:1, 68 weeks'), ('Coprimary', '% change in body weight; ≥ 5% reduction'), ('Primary estimand', 'Effects regardless of treatment discontinuation or rescue interventions'),
         ('Result', '−14.9% vs −2.4%; difference −12.4 (−13.4 to −11.5)'), ('Weight in kg', '−15.3 vs −2.6 kg; difference −12.7 kg')],
        bars('STEP 1: participants reaching weight-loss thresholds', [('≥ 5%', [('Semaglutide', 86.4, 1, None, ''), ('Placebo', 31.5, 2, None, '')]), ('≥ 10%', [('Semaglutide', 69.1, 1, None, ''), ('Placebo', 12.0, 2, None, '')]),
            ('≥ 15%', [('Semaglutide', 50.5, 1, None, ''), ('Placebo', 4.9, 2, None, '')])], step=20),
        col('Nausea and diarrhoea were most common, typically transient and mild-to-moderate. Discontinuation for GI events 4.5% vs 0.8%.'),
        [('What the estimand does.', 'It states exactly which effect is estimated: here the effect of being assigned semaglutide, whatever happens after (treatment policy). This is usually smaller than the effect “if everyone stayed on drug”.'),
         ('Why 2:1.', 'More participants on active drug enlarges the safety database while keeping the blinded comparison.')],
        ('lifestyle backdrop.', 'Both arms received lifestyle intervention; the effect is incremental to it.'),
        levers('STEP 1', 'A pivotal trial framed by ICH E9(R1).', [['Estimand', 'Treatment policy', 'Hypothetical (on drug)', 'Conservative, realistic.'], ['Allocation', '2:1', '1:1', 'Safety data.'], ['Endpoints', 'Coprimary', 'Single', 'Continuous + responder.']]),
        proscons(['Clear estimand.', 'Large effect.', '68 weeks.'], ['No hard outcomes.', 'GI tolerability.', 'Weight regain after stopping not tested here.']),
        ['Wilding JPH, Batterham RL, Calanna S, et al. Once-weekly semaglutide in adults with overweight or obesity. N Engl J Med 2021;384:989–1002. doi:10.1056/NEJMoa2032183'])

    c4 = chapter('paradigm', 4, 'Event-driven · Active comparator · Superiority · Stopped early',
        'PARADIGM-HF · Beating an active drug on mortality',
        'McMurray JJV, Packer M, Desai AS, et al. N Engl J Med 2014;371:993–1004 · NCT01035255' + S('10.1056/NEJMoa1409077', 25176015),
        [('Randomized', '8442', 'NYHA II–IV, EF ≤ 40%'), ('Primary', '21.8% vs 26.5%', 'HR 0.80 (0.73–0.87)'), ('CV death', 'HR 0.80', '0.71–0.89'),
         ('All-cause death', 'HR 0.84', '0.76–0.93'), ('Stopped', '27 months', 'median, overwhelming benefit')],
        schem('PARADIGM-HF', [
            [B('HFrEF, NYHA II–IV, EF ≤ 40%, on recommended therapy')],
            [B('LCZ696 (sacubitril/valsartan) 200 mg bid', c='a1'), B('Enalapril 10 mg bid', c='a3')],
            [B('Powered for CV death; stopped at boundary for overwhelming benefit', c='key')],
            [B('Primary: CV death or HF hospitalization', c='end')],
        ]),
        [('Design', 'Double-blind, randomized, active-controlled superiority trial'), ('Population', '8442 patients, NYHA II–IV, EF ≤ 40%'),
         ('Primary', 'CV death or HF hospitalization; trial designed to detect a difference in CV death'), ('Stop', 'Pre-specified boundary for overwhelming benefit crossed; median follow-up 27 months'),
         ('Result', 'Primary 914 (21.8%) vs 1117 (26.5%); HF hospitalization −21%')],
        forest('PARADIGM-HF: LCZ696 vs enalapril', [('CV death or HF hospitalization', '21.8% vs 26.5%', 0.80, 0.73, 0.87, 1), ('CV death', '13.3% vs 16.5%', 0.80, 0.71, 0.89, 1), ('Death from any cause', '17.0% vs 19.8%', 0.84, 0.76, 0.93, 1)],
            left='Favours LCZ696', right='Favours enalapril', lo=0.6, hi=1.2, ticks=[0.6, 0.8, 1.0, 1.2]),
        col('More hypotension and non-serious angioedema with LCZ696; less renal impairment, hyperkalaemia and cough.'),
        [('Why an active comparator.', 'Placebo was unethical in HFrEF; superiority over an ACE inhibitor with proven mortality benefit is a strong claim.'),
         ('Why power on CV death.', 'Designing for the harder endpoint made the trial large enough to show a mortality effect.')],
        ('comparator dose and early stop.', 'Interpretation depends on enalapril being dosed adequately, and early stopping may inflate the effect estimate.'),
        levers('PARADIGM-HF', 'Active-controlled outcome trial.', [['Control', 'Enalapril', 'Placebo', 'Ethical, stronger claim.'], ['Powering', 'CV death', 'Composite only', 'Mortality answer.'], ['Monitoring', 'Boundary for benefit', 'None', 'Early stop.']]),
        proscons(['Mortality benefit.', 'Active control.', 'Large.'], ['Possible overestimation.', 'Hypotension.', 'Single trial.']),
        ['McMurray JJV, Packer M, Desai AS, et al. Angiotensin–neprilysin inhibition versus enalapril in heart failure. N Engl J Med 2014;371:993–1004. doi:10.1056/NEJMoa1409077'])

    c5 = chapter('clarity-ad', 5, 'Single pivotal trial · Clinical scale · Biomarker-confirmed population · mAb',
        'CLARITY AD · One trial, a small but significant difference',
        'van Dyck CH, Swanson CJ, Aisen P, et al. N Engl J Med 2023;388:9–21 · NCT03887455' + S('10.1056/NEJMoa2212948', 36449413),
        [('Randomized', '1795', '898 lecanemab, 897 placebo'), ('CDR-SB change', '1.21 vs 1.66', 'difference −0.45'), ('Amyloid', '−59.1 CL', 'substudy, 698'),
         ('ARIA-E', '12.6%', 'oedema or effusion'), ('Infusion reactions', '26.4%', '')],
        schem('CLARITY AD', [
            [B('Age 50–90, MCI or mild dementia due to AD, amyloid on PET or CSF')],
            [B('Lecanemab 10 mg/kg IV every 2 weeks', c='a1'), B('Placebo', c='a2')],
            [B('Primary: change in CDR-SB at 18 months', c='end')],
        ]),
        [('Design', '18-month, multicentre, double-blind Phase 3; 1:1'), ('Population', 'Early AD with confirmed amyloid'), ('Primary', 'CDR-SB change (0–18; higher worse)'),
         ('Result', '1.21 vs 1.66; difference −0.45 (−0.67 to −0.23)'), ('Key secondary', 'ADAS-cog14 −1.44; ADCOMS −0.050; ADCS-MCI-ADL +2.0; amyloid −59.1 centiloids')],
        forest('CLARITY AD: lecanemab minus placebo at 18 months', [('CDR-SB', 'baseline ~3.2', -0.45, -0.67, -0.23, 1), ('ADAS-cog14', '', -1.44, -2.27, -0.61, 1)],
            left='Favours lecanemab', right='Favours placebo', log=False, lo=-2.5, hi=0.5, ref=0, ticks=[-2, -1, 0], axlab='Difference in change from baseline (points)', fmt='{:.2f}', esthead='Difference (95% CI)'),
        col('Infusion-related reactions 26.4%; amyloid-related imaging abnormalities with oedema or effusions 12.6%.'),
        [('Why one trial was enough.', 'A single large, robust trial with consistent secondary endpoints and biomarkers formed the confirmatory evidence; FDA converted lecanemab to traditional approval in July 2023 (Vol. 14).'),
         ('Clinical meaning.', 'A 0.45-point difference on an 18-point scale is statistically clear; its clinical importance is debated.')],
        ('functional unblinding.', 'ARIA and infusion reactions could reveal assignment, a known risk for subjective scales.'),
        levers('CLARITY AD', 'Single pivotal trial.', [['Replication', 'One trial', 'Two', 'Feasibility; supported by biomarkers.'], ['Population', 'Amyloid-confirmed', 'Clinical diagnosis', 'Target engagement.'], ['Endpoint', 'CDR-SB', 'Cognitive only', 'Cognition + function.']]),
        proscons(['Large.', 'Consistent secondaries.', 'Biomarker-confirmed.'], ['Modest effect.', 'ARIA.', 'Functional unblinding risk.']),
        ['van Dyck CH, Swanson CJ, Aisen P, et al. Lecanemab in early Alzheimer’s disease. N Engl J Med 2023;388:9–21. doi:10.1056/NEJMoa2212948'])

    c6 = chapter('crisaborole', 6, 'Twin Phase 3 · Vehicle-controlled · 2:1 · Topical',
        'Crisaborole AD-301 and AD-302 · Pivotal trials for a topical',
        'Paller AS, Tom WL, Lebwohl MG, et al. J Am Acad Dermatol 2016;75:494–503 · NCT02118766, NCT02118792' + S('10.1016/j.jaad.2016.05.046', 27417017),
        [('Design', '2 identical', 'vehicle-controlled'), ('Allocation', '2:1', 'crisaborole : vehicle'), ('ISGA success, 301', '32.8% vs 25.4%', 'p = 0.038'),
         ('ISGA success, 302', '31.4% vs 18.0%', 'p &lt; 0.001'), ('Duration', '28 days', 'age ≥ 2 years')],
        schem('AD-301 = AD-302', [
            [B('Age ≥ 2 years, mild or moderate AD (ISGA)')],
            [B('Crisaborole 2% twice daily', c='a1'), B('Vehicle twice daily', c='a2')],
            [B('Primary: ISGA 0/1 with ≥ 2-grade improvement at day 29', c='end')],
        ]),
        [('Design', 'Two identical, vehicle-controlled, double-blind studies; 2:1'), ('Population', 'Children and adults ≥ 2 years with mild-to-moderate AD'),
         ('Primary', 'ISGA clear/almost clear with ≥ 2-grade improvement at day 29'), ('Result', '32.8% vs 25.4% (301); 31.4% vs 18.0% (302)'), ('Clear/almost clear', '51.7% vs 40.6%; 48.5% vs 29.7%')],
        bars('ISGA success at day 29', [('AD-301', [('Crisaborole', 32.8, 1, None, ''), ('Vehicle', 25.4, 2, None, '')]), ('AD-302', [('Crisaborole', 31.4, 1, None, ''), ('Vehicle', 18.0, 2, None, '')])], xmax=40, step=10),
        col('Treatment-related adverse events were infrequent and mild to moderate.'),
        [('Why vehicle response is high.', 'Emollient vehicles improve AD themselves; the drug effect is the difference over an active-looking vehicle.'),
         ('Why paediatric inclusion.', 'Including children from age 2 in pivotal trials supported a broad label at approval.')],
        ('short duration.', '28 days; the authors note this as a limitation.'),
        levers('crisaborole Phase 3', 'Topical twin trials.', [['Control', 'Vehicle', 'Active topical', 'Isolates drug effect.'], ['Ages', '≥ 2 years', 'Adults only', 'Broad label.'], ['Duration', '28 days', 'Longer', 'Short-term claim.']]),
        proscons(['Replicated.', 'Children included.', 'Simple design.'], ['High vehicle response.', 'Short.', 'Modest differences.']),
        ['Paller AS, Tom WL, Lebwohl MG, et al. Efficacy and safety of crisaborole ointment, a novel, nonsteroidal PDE4 inhibitor, for the topical treatment of atopic dermatitis. J Am Acad Dermatol 2016;75:494–503. doi:10.1016/j.jaad.2016.05.046'])

    c7 = chapter('re-ly', 7, 'Non-inferiority · Blinded doses, open-label warfarin · Event-driven',
        'RE-LY · Non-inferiority with a superiority bonus',
        'Connolly SJ, Ezekowitz MD, Yusuf S, et al. N Engl J Med 2009;361:1139–51 · NCT00262600' + S('10.1056/NEJMoa0905561', 19717844),
        [('Randomized', '18,113', 'AF with stroke risk'), ('110 mg', 'RR 0.91', 'non-inferior'), ('150 mg', 'RR 0.66', 'superior'),
         ('Major bleeding', '2.71 · 3.11 vs 3.36', '%/yr'), ('Follow-up', '2.0 years', 'median')],
        schem('RE-LY: two blinded doses, one open comparator', [
            [B('Atrial fibrillation with stroke risk')],
            [B('Dabigatran 110 mg bid', 'blinded', c='a1'), B('Dabigatran 150 mg bid', 'blinded', c='a1'), B('Warfarin, adjusted dose', 'open-label', c='a3')],
            [B('Primary: stroke or systemic embolism (non-inferiority, then superiority)', c='end')],
        ]),
        [('Design', 'Non-inferiority, randomized; dabigatran doses blinded, warfarin open-label'), ('Population', '18,113 with AF and stroke risk'),
         ('Primary', 'Stroke or systemic embolism'), ('Result', '1.69%/yr warfarin vs 1.53% (110 mg; RR 0.91, 0.74–1.11) and 1.11% (150 mg; RR 0.66, 0.53–0.82)'),
         ('Bleeding', 'Major 3.36 vs 2.71 (p = 0.003) and 3.11 (p = 0.31) %/yr; haemorrhagic stroke 0.38 vs 0.12 and 0.10')],
        forest('RE-LY: dabigatran vs warfarin, stroke or systemic embolism', [('Dabigatran 110 mg', '1.53 vs 1.69 %/yr', 0.91, 0.74, 1.11, 1), ('Dabigatran 150 mg', '1.11 vs 1.69 %/yr', 0.66, 0.53, 0.82, 1)],
            left='Favours dabigatran', right='Favours warfarin', lo=0.4, hi=1.6, ticks=[0.5, 0.75, 1.0, 1.25, 1.5], axlab='Relative risk (log scale)'),
        col('Mortality 4.13%/yr warfarin vs 3.75% (110 mg; p = 0.13) and 3.64% (150 mg; p = 0.051).'),
        [('Why non-inferiority.', 'Warfarin works; the question was whether a simpler drug is not unacceptably worse, with possible gains in bleeding.'),
         ('Hierarchical testing.', 'Non-inferiority is tested first; superiority can then be claimed without extra α, as with 150 mg.')],
        ('open-label warfarin.', 'Knowledge of warfarin assignment could influence outcome reporting; blinded adjudication mitigates this.'),
        levers('RE-LY', 'Non-inferiority with two doses.', [['Hypothesis', 'NI then superiority', 'Superiority only', 'Two chances.'], ['Blinding', 'Partial (PROBE-like)', 'Double-dummy', 'Practical with INR.'], ['Doses', 'Two', 'One', 'Benefit–bleeding choice.']]),
        proscons(['Large and event-driven.', 'Two dose options.', 'Clear hierarchy.'], ['Open-label warfarin.', 'Margin depends on warfarin effect.', 'Dose-dependent bleeding.']),
        ['Connolly SJ, Ezekowitz MD, Yusuf S, et al. Dabigatran versus warfarin in patients with atrial fibrillation. N Engl J Med 2009;361:1139–51. doi:10.1056/NEJMoa0905561'])

    foc = QA_CSS + infocus('infocus', 'Pivotal trials', 'Pivotal trials: the confirmatory standard',
        'A <b>pivotal trial</b> confirms efficacy and safety for the label with controlled type I error. Replication (two trials) is the traditional standard; one robust trial with confirmatory evidence can suffice. The estimand states exactly what effect is estimated.',
        ('Patterns in this volume', ['Pattern', 'Example', 'Lesson'],
         [['Twin identical', 'SOLO, crisaborole', 'Replication'], ['Placebo + active', 'ERASURE/FIXTURE', 'Positioning'], ['Estimand', 'STEP 1', 'Treatment policy'],
          ['Active-controlled outcome', 'PARADIGM-HF', 'Superiority on mortality'], ['Single trial', 'CLARITY AD', 'Confirmatory evidence'], ['Non-inferiority', 'RE-LY', 'NI then superiority']]),
        ('Design elements', [('Control.', 'Placebo, active or both.'), ('Hypothesis.', 'Superiority or NI.'), ('Estimand.', 'Intercurrent events.'), ('Multiplicity.', 'Coprimary or hierarchy.')]),
        ('Worked example (calculator defaults)', ['RR 0.91 (0.74–1.11), margin 1.3: non-inferior, not superior; two trials at 90% power both succeed 81%.']),
        [('SOLO', '36–38% vs 8–10%.'), ('ERASURE/FIXTURE', 'PASI 75 up to 81.6% vs etanercept 44.0%.'), ('STEP 1', '−14.9% vs −2.4%.'), ('PARADIGM-HF', 'HR 0.80.'),
         ('CLARITY AD', 'CDR-SB −0.45.'), ('Crisaborole', '32.8/31.4% vs 25.4/18.0%.'), ('RE-LY', 'RR 0.91 and 0.66.')],
        ['Regulatory standard', 'Controlled error', 'Label-defining'], ['Large and costly', 'Short duration for chronic disease', 'Comparator choice shapes the claim'],
        [('Replication.', 'Two trials or one + evidence.'), ('Estimand.', 'Say what you estimate.'), ('Active control.', 'Stronger claim.'), ('NI.', 'Upper limit below margin.'), ('Coprimary.', 'Both must win.')],
        [('Why run twin trials?', 'Independent replication.'), ('What does STEP 1’s estimand mean?', 'Effect regardless of discontinuation or rescue.'), ('How is non-inferiority shown?', 'Upper CI limit below the margin.'),
         ('Why did PARADIGM-HF use enalapril?', 'Placebo unethical; stronger claim.'), ('What is the risk with subjective scales and ARIA?', 'Functional unblinding.')],
        ['ICH E9 Statistical principles for clinical trials (1998); E9(R1) addendum on estimands (2019).', 'ICH E10 Choice of control group (2000).', 'Connolly SJ, et al. N Engl J Med 2009;361:1139–51.'])

    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Seven pivotal programmes side by side</h2><div style="margin-top:16px"></div>'
    comp += table(['', 'SOLO', 'ERASURE/FIXTURE', 'STEP 1', 'PARADIGM-HF', 'CLARITY AD', 'Crisaborole', 'RE-LY'], [
        ['Trials', '2', '2', '1', '1', '1', '2', '1'], ['Control', 'Placebo', 'Placebo (+ etanercept)', 'Placebo', 'Enalapril', 'Placebo', 'Vehicle', 'Warfarin'],
        ['Hypothesis', 'Superiority', 'Superiority', 'Superiority', 'Superiority', 'Superiority', 'Superiority', 'NI → superiority'], ['n', '1379', '2044', '1961', '8442', '1795', '2 trials (n not in abstract)', '18,113'],
        ['Duration', '16 wk', '52 wk', '68 wk', 'Event-driven', '18 mo', '28 d', 'Event-driven']])
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'SOLO', 'ERASURE/FIXTURE', 'STEP 1', 'PARADIGM-HF', 'CLARITY AD', 'Crisaborole', 'RE-LY'], [
        ['Allocation (1:1)', '1:1:1', '1:1:1(:1)', '!2:1', '1:1', '1:1', '!2:1', '1:1:1'], ['Control (placebo)', 'Placebo', '!+ Active', 'Placebo', '!Active', 'Placebo', 'Vehicle', '!Active, open'],
        ['Replication (two trials)', 'Two', 'Two', '!One', '!One', '!One', 'Two', '!One']])
    comp += '<h3>Choosing a pivotal design · a short guide</h3>' + steplist([('Chronic symptomatic disease?', 'Twin placebo-controlled trials (Chapters 1, 6).'), ('Need positioning?', 'Add an active arm (Chapter 2).'),
        ('Discontinuation likely?', 'Define the estimand (Chapter 3).'), ('Proven therapy exists?', 'Active-controlled superiority or NI (Chapters 4, 7).'), ('Large outcome trial?', 'One trial with confirmatory evidence (Chapter 5).')]) + '</section>\n'

    body = primer + '</section>\n' + foc + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c1 + c2 + c3 + c4 + c5 + c6 + c7 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'Confirmatory evidence'), ('calculator', 'TOOL', 'Calculator', 'NI and replication'), ('infocus', 'IN FOCUS', 'Pivotal trials', 'Seven patterns'),
           ('solo', 'CHAPTER 1', 'SOLO 1/2', 'Twin trials'), ('erasure-fixture', 'CHAPTER 2', 'ERASURE/FIXTURE', 'Placebo + active'), ('step1', 'CHAPTER 3', 'STEP 1', 'Estimand'),
           ('paradigm', 'CHAPTER 4', 'PARADIGM-HF', 'Active-controlled outcome'), ('clarity-ad', 'CHAPTER 5', 'CLARITY AD', 'Single trial'), ('crisaborole', 'CHAPTER 6', 'Crisaborole', 'Topical twins'),
           ('re-ly', 'CHAPTER 7', 'RE-LY', 'Non-inferiority'), ('compare', 'PART THREE', 'Across the volume', 'Variability and a guide')]
    return page(9, 'Pivotal trials', 'VOLUME 9 OF 16 · PHASE III', 'Pivotal Trials: Phase III',
                'Seven confirmatory programmes: twin trials, an active comparator, an estimand, an active-controlled outcome trial, a single pivotal trial, topical twins and a non-inferiority trial.',
                [('s1', 'Test drug'), ('s3', 'Active comparator'), ('s2', 'Placebo / vehicle')], toc, body, tool_js, ready)
