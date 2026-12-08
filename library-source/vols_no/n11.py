import sys; sys.path.insert(0, './lib'); sys.path.insert(0, './vols')
from tmd_no import *
from infocus import infocus, QA_CSS

def build(ready):
    S = lambda doi, pmid: f' · doi:{doi} · PMID {pmid}'
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>Phase 3b: questions the pivotal programme did not answer</h2>\n  <div style="margin-top:16px"></div>' + col(
        '<b>Phase 3b</b> trials run after the pivotal trials are complete (often after submission or approval) to answer questions the label and the market need: <b>head-to-head comparisons</b> against competitors, <b>maintenance and dose-interval</b> questions, <b>long-term safety</b> in open-label extensions, <b>device and usability</b> studies, and use in broader populations.',
        'The term is not defined in ICH guidelines; it is industry usage for studies that are not needed to establish efficacy but support labelling, market access and clinical practice. Some (SUSTAIN 7, SURMOUNT-5, JUNCTURE) are registered as Phase 3 or 3b; their significance lies in what they add after the core efficacy question is answered.',
        'This volume shows six patterns: <b>head-to-head superiority</b> between biologics (CLEAR), <b>dose-matched head-to-head</b> between peptides (SUSTAIN 7), <b>maximum-tolerated-dose head-to-head</b> (SURMOUNT-5), an <b>open-label extension</b> (LIBERTY AD OLE), a <b>randomized withdrawal of responders</b> to test maintenance intervals (SOLO-CONTINUE) and a <b>device (autoinjector) trial</b> (JUNCTURE).')
    primer += schem('Where Phase 3b sits', [
        [B('Pivotal Phase 3 (efficacy vs placebo)', c='a2')],
        [B('Submission / approval', c='key')],
        [B('Head-to-head', c='a1'), B('Maintenance / interval', c='a1'), B('Long-term OLE', c='a3'), B('Device / usability', c='a3')],
        [B('Label updates, guidelines, access', c='end')],
    ])
    primer += '<h3>The arithmetic: reading a head-to-head result</h3>' + col(
        'For a responder endpoint, the <b>absolute difference</b> (p₁ − p₂) gives the <b>number needed to treat</b>, NNT = 1 ÷ (p₁ − p₂): how many patients must receive the better drug instead of the comparator for one extra responder. The relative risk (p₁ ÷ p₂) usually sounds larger.',
        'CLEAR: PASI 90 at week 16 was 79.0% with secukinumab vs 57.6% with ustekinumab: difference 21.4 points, NNT ≈ 4.7, relative risk 1.37. The tool also gives a 95% confidence interval for the difference (Wald) when you enter group sizes.')
    primer += '''
  <form class="calc tool" id="t11" onsubmit="return false" aria-label="Head-to-head responder comparison">
    <p class="cgroup">Two active drugs, responder endpoint</p>
    <div><label for="t11-p1">Response, drug A (%)</label><input id="t11-p1" type="number" min="0" max="100" step="0.1" value="79.0"></div>
    <div><label for="t11-n1">n, drug A</label><input id="t11-n1" type="number" min="1" step="1" value="338"></div>
    <div><label for="t11-p2">Response, drug B (%)</label><input id="t11-p2" type="number" min="0" max="100" step="0.1" value="57.6"></div>
    <div><label for="t11-n2">n, drug B</label><input id="t11-n2" type="number" min="1" step="1" value="338"></div>
    <div class="out full" id="t11-o" aria-live="polite"></div>
  </form>
  <p class="fnote">Defaults: CLEAR PASI 90 at week 16; group sizes assume an even 1:1 split of 676 (the abstract gives only the total). Wald 95% CI for the difference; NNT = 1/difference.</p>'''
    primer += '<h3>Planning a Phase 3b study, step by step</h3>' + steplist([
        ('Name the gap.', 'Comparator, interval, long-term safety, device, population.'),
        ('Pick the comparator and dose fairly.', 'Label doses or maximum tolerated doses for both drugs.'),
        ('Choose blinding.', 'Double-blind if feasible; open-label needs objective endpoints.'),
        ('Pick the hypothesis.', 'Superiority, or non-inferiority then superiority (SUSTAIN 7).'),
        ('For maintenance.', 'Randomize responders to continued, reduced or withdrawn treatment.'),
        ('For extensions.', 'Plan exposure-adjusted safety reporting (events per 100 patient-years).'),
    ])
    tool_js = r'''
  (function(){ if(!$('t11')) return;
    function run(){
      var p1=num('t11-p1')/100, p2=num('t11-p2')/100, n1=num('t11-n1'), n2=num('t11-n2'), o=$('t11-o');
      if(!(p1>=0&&p1<=1&&p2>=0&&p2<=1&&n1>0&&n2>0)){ o.innerHTML='<p>Enter proportions 0–100 and positive n.</p>'; return; }
      var d=p1-p2, se=Math.sqrt(p1*(1-p1)/n1+p2*(1-p2)/n2), lo=d-1.96*se, hi=d+1.96*se;
      o.innerHTML='<div><b>'+f(100*d,1)+'</b><span>difference (points), 95% CI '+f(100*lo,1)+' to '+f(100*hi,1)+'</span></div><div><b>'+(d!==0?f(Math.abs(1/d),1):'∞')+'</b><span>NNT for one extra responder</span></div><div><b>'+(p2>0?f(p1/p2,2):'–')+'</b><span>relative risk</span></div>';
    }
    bindTool('t11', run);
  })();
'''

    c1 = chapter('clear', 1, 'Phase 3b head-to-head · Double-blind · Superiority · mAb',
        'CLEAR · Secukinumab versus ustekinumab',
        'Thaçi D, Blauvelt A, Reich K, et al. J Am Acad Dermatol 2015;73:400–9 · NCT02074982' + S('10.1016/j.jaad.2015.05.013', 26092291),
        [('Randomized', '676', '1:1'), ('PASI 90, wk 16', '79.0% vs 57.6%', 'p &lt; 0.0001'), ('PASI 100, wk 16', '44.3% vs 28.4%', ''),
         ('PASI 75, wk 4', '50.0% vs 20.6%', 'speed of onset'), ('Duration', '52 weeks', 'primary at week 16')],
        schem('CLEAR', [
            [B('Moderate-to-severe plaque psoriasis')],
            [B('Secukinumab 300 mg', c='a1'), B('Ustekinumab per label', c='a3')],
            [B('Double-blind (double-dummy for different schedules)', c='note')],
            [B('Primary: PASI 90 at week 16', c='end')],
        ]),
        [('Design', '52-week, double-blind, randomized 1:1 head-to-head'), ('Arms', 'Secukinumab 300 mg vs ustekinumab per label'), ('Primary', 'PASI 90 at week 16 (a higher bar than the pivotal PASI 75)'),
         ('Result', '79.0% vs 57.6%; PASI 100 44.3% vs 28.4%; DLQI 0/1 71.9% vs 57.4%'), ('Safety', 'Comparable; consistent with pivotal studies')],
        bars('CLEAR: secukinumab vs ustekinumab', [('PASI 90, wk 16', [('Secukinumab', 79.0, 1, None, ''), ('Ustekinumab', 57.6, 3, None, '')]), ('PASI 100, wk 16', [('Secukinumab', 44.3, 1, None, ''), ('Ustekinumab', 28.4, 3, None, '')]),
            ('PASI 75, wk 4', [('Secukinumab', 50.0, 1, None, ''), ('Ustekinumab', 20.6, 3, None, '')]), ('DLQI 0/1, wk 16', [('Secukinumab', 71.9, 1, None, ''), ('Ustekinumab', 57.4, 3, None, '')])], step=20),
        col('Safety comparable with ustekinumab. The authors list the absence of placebo and short-term duration (primary analysis) as limitations.'),
        [('Why PASI 90.', 'Once PASI 75 is common to both drugs, a stricter endpoint separates them.'),
         ('Why label doses.', 'Using each drug as labelled keeps the comparison fair and clinically relevant.')],
        ('sponsor’s own drug.', 'Head-to-head trials are usually run by the sponsor of the new drug; endpoint and timing choices can favour it.'),
        levers('CLEAR', 'Biologic head-to-head.', [['Endpoint', 'PASI 90', 'PASI 75', 'Separates effective drugs.'], ['Blinding', 'Double-blind', 'Open', 'Credibility.'], ['Dosing', 'Each per label', 'Matched exposure', 'Practical relevance.']]),
        proscons(['Double-blind.', 'Clinically relevant comparator.', 'Stringent endpoint.'], ['No placebo.', 'Sponsor-run.', '16-week primary.']),
        ['Thaçi D, Blauvelt A, Reich K, et al. Secukinumab is superior to ustekinumab in clearing skin of subjects with moderate to severe plaque psoriasis: CLEAR. J Am Acad Dermatol 2015;73:400–9. doi:10.1016/j.jaad.2015.05.013'])

    c2 = chapter('sustain7', 2, 'Phase 3b head-to-head · Open-label · Dose-matched · NI then superiority',
        'SUSTAIN 7 · Semaglutide versus dulaglutide at low and high doses',
        'Pratley RE, Aroda VR, Lingvay I, et al. Lancet Diabetes Endocrinol 2018;6:275–86 · NCT02648204' + S('10.1016/S2213-8587(18)30024-X', 29397376),
        [('Randomized', '1201', '6 Jan – 22 Jun 2016'), ('HbA1c, low dose', '−1.5 vs −1.1', 'ETD −0.40'), ('HbA1c, high dose', '−1.8 vs −1.4', 'ETD −0.41'),
         ('Weight, high dose', '−6.5 vs −3.0 kg', 'ETD −3.55'), ('Duration', '40 weeks', '')],
        schem('SUSTAIN 7: two dose-matched pairs', [
            [B('T2D, HbA1c 7.0–10.5% on metformin; 194 sites, 16 countries')],
            [B('Semaglutide 0.5 mg', c='a1'), B('Dulaglutide 0.75 mg', c='a3'), B('Semaglutide 1.0 mg', c='a1'), B('Dulaglutide 1.5 mg', c='a3')],
            [B('Open-label, 1:1:1:1, weekly SC', c='note')],
            [B('Primary: HbA1c (NI margin 0.4%, then superiority) · Confirmatory: weight', c='end')],
        ]),
        [('Design', 'Open-label, parallel-group Phase 3b; 1:1:1:1'), ('Comparisons', 'Low dose vs low dose; high dose vs high dose'),
         ('Hypothesis', 'Powered for HbA1c non-inferiority (margin 0.4%) and bodyweight superiority'), ('HbA1c', 'ETD −0.40 (−0.55 to −0.25) and −0.41 (−0.57 to −0.25)'),
         ('Weight', 'ETD −2.26 kg (−3.02 to −1.51) and −3.55 kg (−4.32 to −2.78)')],
        forest('SUSTAIN 7: semaglutide minus dulaglutide at week 40', [('HbA1c, low dose', '0.5 vs 0.75 mg', -0.40, -0.55, -0.25, 1), ('HbA1c, high dose', '1.0 vs 1.5 mg', -0.41, -0.57, -0.25, 1),
            ('Weight (kg), low dose', '', -2.26, -3.02, -1.51, 3), ('Weight (kg), high dose', '', -3.55, -4.32, -2.78, 3)],
            left='Favours semaglutide', right='Favours dulaglutide', log=False, lo=-5, hi=1, ref=0, ticks=[-4, -3, -2, -1, 0, 1], axlab='Estimated treatment difference (% points or kg)', esthead='ETD (95% CI)'),
        col('GI disorders 43% and 44% (semaglutide 0.5 and 1.0 mg) vs 33% and 48% (dulaglutide 0.75 and 1.5 mg); six deaths (one in each semaglutide group, two in each dulaglutide group).'),
        [('Why dose-matched pairs.', 'Comparing the low dose of each and the high dose of each avoids the criticism that one drug was underdosed.'),
         ('Why open-label is acceptable here.', 'HbA1c and weight are objective; blinding different pens would have been complex.')],
        ('estimand.', 'Primary analysis was on-treatment before rescue, which estimates the drug effect if taken as intended rather than a treatment-policy effect.'),
        levers('SUSTAIN 7', 'Dose-matched head-to-head.', [['Pairs', 'Low–low, high–high', 'One dose each', 'Fair dosing.'], ['Blinding', 'Open', 'Double-dummy', 'Feasibility.'], ['Testing', 'NI → superiority', 'Superiority only', 'Robust.']]),
        proscons(['Fair dose matching.', 'Objective endpoints.', 'Clear superiority.'], ['Open-label.', '40 weeks.', 'On-treatment estimand.']),
        ['Pratley RE, Aroda VR, Lingvay I, et al. Semaglutide versus dulaglutide once weekly in patients with type 2 diabetes (SUSTAIN 7). Lancet Diabetes Endocrinol 2018;6:275–86. doi:10.1016/S2213-8587(18)30024-X'])

    c3 = chapter('surmount5', 3, 'Phase 3b head-to-head · Open-label · Maximum tolerated dose · Peptides',
        'SURMOUNT-5 · Tirzepatide versus semaglutide in obesity',
        'Aronne LJ, Horn DB, le Roux CW, et al. N Engl J Med 2025;393:26–36 · NCT05822830' + S('10.1056/NEJMoa2416394', 40353578),
        [('Randomized', '751', '1:1'), ('Weight change', '−20.2% vs −13.7%', 'week 72'), ('Waist', '−18.4 vs −13.0 cm', ''),
         ('Dosing', 'MTD', 'tirz 10/15 mg; sema 1.7/2.4 mg'), ('Duration', '72 weeks', '')],
        schem('SURMOUNT-5', [
            [B('Adults with obesity, without T2D')],
            [B('Tirzepatide MTD (10 or 15 mg) weekly', c='a1'), B('Semaglutide MTD (1.7 or 2.4 mg) weekly', c='a3')],
            [B('Open-label; each titrated to maximum tolerated dose', c='note')],
            [B('Primary: % weight change at week 72', c='end')],
        ]),
        [('Design', 'Phase 3b, open-label, controlled, 1:1'), ('Dosing', 'Maximum tolerated dose of each drug'), ('Primary', '% weight change to week 72'),
         ('Key secondary', 'Weight reductions ≥ 10%, 15%, 20%, 25%; waist circumference'), ('Result', '−20.2% (−21.4 to −19.1) vs −13.7% (−14.9 to −12.6); p &lt; 0.001')],
        bars('SURMOUNT-5: change at week 72', [('Weight (%)', [('Tirzepatide', 20.2, 1, None, '−20.2%'), ('Semaglutide', 13.7, 3, None, '−13.7%')]), ('Waist (cm)', [('Tirzepatide', 18.4, 1, None, '−18.4 cm'), ('Semaglutide', 13.0, 3, None, '−13.0 cm')])],
            xmax=25, unit='', step=5, note='Bars show reductions (absolute values).'),
        col('GI events most common in both groups, mostly mild to moderate and mainly during dose escalation.'),
        [('Why maximum tolerated dose.', 'Each patient gets the most of each drug they can tolerate, mirroring practice and avoiding underdosing arguments.'),
         ('Why Phase 3b.', 'Both drugs were already approved for obesity; the trial answers the comparative question clinicians and payers ask.')],
        ('open-label and weight.', 'Weight is objective, but behaviour may differ when participants know their drug.'),
        levers('SURMOUNT-5', 'MTD head-to-head.', [['Dose', 'MTD', 'Fixed', 'Practice-like.'], ['Blinding', 'Open', 'Blinded', 'Pen differences.'], ['Duration', '72 weeks', 'Shorter', 'Plateau reached.']]),
        proscons(['Large difference.', 'Practice-like dosing.', 'Long.'], ['Open-label.', 'Sponsor-run.', 'No outcomes.']),
        ['Aronne LJ, Horn DB, le Roux CW, et al. Tirzepatide as compared with semaglutide for the treatment of obesity. N Engl J Med 2025;393:26–36. doi:10.1056/NEJMoa2416394'])

    c4 = chapter('liberty-ole', 4, 'Open-label extension · Long-term safety · Exposure-adjusted rates',
        'LIBERTY AD OLE · Long-term safety without a control arm',
        'Deleuran M, Thaçi D, Beck LA, et al. J Am Acad Dermatol 2020;82:377–88 · NCT01949311' + S('10.1016/j.jaad.2019.07.074', 31374300),
        [('Enrolled', '1491', '1042.9 patient-years'), ('On treatment', '92.9%', 'at cutoff (Apr 2016)'), ('AEs', '420.4', 'per 100 PY'),
         ('SAEs', '8.5', 'per 100 PY'), ('Exposure', 'up to 76 weeks', 'median 24')],
        schem('An open-label extension', [
            [B('Adults from dupilumab Phase 1–3 AD trials')],
            [B('Dupilumab 300 mg weekly, open-label', c='a1')],
            [B('Primary: safety; efficacy secondary', c='end')],
        ]),
        [('Design', 'Ongoing, multicentre, open-label extension'), ('Population', 'Adults who participated in earlier dupilumab AD trials'), ('Regimen', '300 mg weekly (not the approved every-2-week regimen)'),
         ('Primary', 'Safety'), ('Result', '420.4 AEs and 8.5 SAEs per 100 patient-years; no new safety signals; sustained efficacy')],
        bars('LIBERTY AD OLE: exposure-adjusted event rates', [(None, [('Adverse events', 420.4, 3, None, 'per 100 PY'), ('Serious adverse events', 8.5, 2, None, 'per 100 PY')])], xmax=450, unit='', step=100),
        col('Common adverse events: nasopharyngitis, conjunctivitis and injection-site reactions.'),
        [('Why exposure-adjusted rates.', 'Patients enter and leave at different times; events per 100 patient-years compare fairly across durations.'),
         ('What an OLE can and cannot show.', 'It shows long-term tolerability and persistence of response; it cannot show efficacy versus control.')],
        ('no control, selected population, off-label dose.', 'Authors list no control arm, limited exposure beyond 76 weeks (median 24) and a regimen different from the approved one.'),
        levers('the OLE', 'Long-term open-label.', [['Control', 'None', 'Randomized', 'Cannot attribute effects.'], ['Regimen', 'Weekly', 'Label (Q2W)', 'More exposure.'], ['Metric', 'Per 100 PY', 'Crude %', 'Fair across durations.']]),
        proscons(['Large exposure.', 'Long-term signals.', 'Sustained response.'], ['No control.', 'Selected patients.', 'Non-label dose.']),
        ['Deleuran M, Thaçi D, Beck LA, et al. Dupilumab shows long-term safety and efficacy in patients with moderate to severe atopic dermatitis enrolled in a phase 3 open-label extension study. J Am Acad Dermatol 2020;82:377–88. doi:10.1016/j.jaad.2019.07.074'])

    tl_sc = gantt('From SOLO to SOLO-CONTINUE: one patient’s path (weeks)', [
        ('SOLO 1 or 2', 'dupilumab QW or Q2W', 0, 16, 1, '16 weeks'),
        ('Responders re-randomized', 'IGA 0/1 or EASI-75', 16, 16, 2, '2:1:1:1'),
        ('SOLO-CONTINUE', 'QW/Q2W, Q4W, Q8W or placebo', 16, 52, 3, '36 weeks'),
        ('Then', 'follow-up up to 12 wk or OLE', 52, 64, 'n', 'up to 12 weeks')],
        0, 66, [(0, '0'), (16, '16'), (36, '36'), (52, '52'), (64, '64')],
        note='From the abstract: SOLO-CONTINUE ran 25 Mar 2015 – 18 Oct 2016 at 185 sites. Week numbers here count from the start of SOLO for one patient.', label_w=240)
    c5 = chapter('solo-continue', 5, 'Randomized withdrawal / interval reduction · Responders · Double-blind',
        'SOLO-CONTINUE · How often must you dose to keep a response?',
        'Worm M, Simpson EL, Thaçi D, et al. JAMA Dermatol 2020;156:131–43 · NCT02395133' + S('10.1001/jamadermatol.2019.3617', 31876900),
        [('Re-randomized', '422', 'SOLO responders'), ('EASI-75 kept', '71.6%', 'QW or Q2W'), ('Q4W · Q8W', '58.3% · 54.9%', ''),
         ('Placebo', '30.4%', ''), ('ADA', '1.2% → 11.7%', 'weekly → Q8W')],
        schem('SOLO-CONTINUE: randomized responders', [
            [B('SOLO 1/2 dupilumab responders at week 16')],
            [B('Continue QW or Q2W', '× 2', c='a1'), B('Q4W', c='a3'), B('Q8W', c='a3'), B('Placebo', c='a2')],
            [B('36 weeks, double-blind', c='note')],
            [B('Primary: % change in EASI; EASI-75 at week 36', c='end')],
        ]),
        [('Design', 'Randomized, double-blind Phase 3; 2:1:1:1'), ('Population', '422 SOLO responders (IGA 0/1 or EASI-75 at week 16)'),
         ('Arms', 'Continue QW or Q2W; Q4W; Q8W; placebo for 36 weeks'), ('Result', 'EASI change −0.06% (QW/Q2W), −3.84% (Q4W), −6.84% (Q8W), −21.67% (placebo)'),
         ('Immunogenicity', 'Treatment-emergent ADA: 11.3% placebo; 11.7% Q8W, 6.0% Q4W, 4.3% Q2W, 1.2% QW')],
        bars('SOLO-CONTINUE: EASI-75 maintained at week 36', [(None, [('QW or Q2W', 71.6, 1, None, '116/162'), ('Q4W', 58.3, 3, None, '49/84'), ('Q8W', 54.9, 3, None, '45/82'), ('Placebo', 30.4, 2, None, '24/79')])], step=20),
        col('AE incidence 70.7% (QW/Q2W), 73.6% (Q4W), 75.0% (Q8W), 81.7% (placebo); conjunctivitis similar across groups.'),
        [('Why randomize responders.', 'It asks the maintenance question directly: among those who respond, does reducing or stopping dosing lose the response?'),
         ('Immunogenicity matters.', 'Less frequent dosing raised anti-drug antibodies, a hidden cost of extending intervals.')],
        ('enriched population.', 'Only responders entered, so results apply to maintenance, not to initial treatment.'),
        levers('SOLO-CONTINUE', 'Randomized withdrawal and interval reduction.', [['Entry', 'Responders only', 'All', 'Maintenance question.'], ['Arms', 'Graded intervals + placebo', 'Stop vs continue', 'Dose–interval curve.'], ['Outcome', 'Loss of response', 'New response', 'Durability.']]),
        proscons(['Clear interval answer.', 'Double-blind.', 'Immunogenicity data.'], ['Enriched.', '36 weeks.', 'Placebo group lost response.']),
        ['Worm M, Simpson EL, Thaçi D, et al. Efficacy and safety of multiple dupilumab dose regimens after initial successful treatment in patients with atopic dermatitis: a randomized clinical trial. JAMA Dermatol 2020;156:131–43. doi:10.1001/jamadermatol.2019.3617'], timeline=tl_sc)

    c6 = chapter('juncture', 6, 'Device / usability trial · Placebo-controlled · Self-injection',
        'JUNCTURE · Proving the autoinjector works in patients’ hands',
        'Paul C, Lacour J-P, Tedremets L, et al. J Eur Acad Dermatol Venereol 2015;29:1082–90' + S('10.1111/jdv.12751', 25243910),
        [('Arms', '3', '300 mg, 150 mg, placebo'), ('PASI 75, 300 mg', '86.7%', 'vs 3.3% placebo'), ('IGA 0/1, 300 mg', '73.3%', 'vs 0%'),
         ('Self-injection', '100%', 'successful at week 1'), ('Hazards', 'None critical', 'use-related')],
        schem('JUNCTURE', [
            [B('Moderate-to-severe plaque psoriasis')],
            [B('Secukinumab 300 mg by autoinjector', c='a1'), B('Secukinumab 150 mg by autoinjector', c='a1'), B('Placebo by autoinjector', c='a2')],
            [B('Weekly to week 4, then every 4 weeks; self-injected', c='note')],
            [B('Coprimary: PASI 75 and IGA 0/1 at week 12 · Secondary: usability', c='end')],
        ]),
        [('Design', 'Phase 3, randomized, placebo-controlled'), ('Device endpoints', 'Successful, hazard-free self-injection; Self-Injection Assessment Questionnaire'),
         ('Efficacy', 'PASI 75 86.7% (300 mg), 71.7% (150 mg) vs 3.3%; IGA 0/1 73.3%, 53.3% vs 0%'), ('Usability', 'All subjects self-administered successfully at week 1; acceptability high through 12 weeks'),
         ('Safety', 'AEs 70.0%, 63.9% vs 54.1%, driven mainly by mild/moderate nasopharyngitis')],
        bars('JUNCTURE: week 12 coprimary endpoints', [('PASI 75', [('300 mg', 86.7, 1, None, ''), ('150 mg', 71.7, 1, None, ''), ('Placebo', 3.3, 2, None, '')]), ('IGA 0/1', [('300 mg', 73.3, 1, None, ''), ('150 mg', 53.3, 1, None, ''), ('Placebo', 0, 2, None, '')])], step=20),
        col('Adverse events higher with secukinumab, largely mild-to-moderate nasopharyngitis.'),
        [('Why a device trial.', 'A new presentation must show patients can use it safely and that efficacy is preserved; usability endpoints sit beside clinical ones.'),
         ('Why placebo.', 'Keeps the efficacy check interpretable within a small trial.')],
        ('small.', 'Arm sizes are small (about 60 each, implied by the percentages), so efficacy estimates are imprecise.'),
        levers('JUNCTURE', 'Device trial.', [['Endpoints', 'Clinical + usability', 'Clinical only', 'Device claim.'], ['Administration', 'Self', 'Nurse', 'Real use.'], ['Control', 'Placebo', 'Syringe', 'Efficacy check.']]),
        proscons(['Usability shown.', 'Efficacy preserved.', 'Hazard-free use.'], ['Small.', '12-week primary.', 'No syringe comparison.']),
        ['Paul C, Lacour J-P, Tedremets L, et al. Efficacy, safety and usability of secukinumab administration by autoinjector/pen in psoriasis: a randomized, controlled trial (JUNCTURE). J Eur Acad Dermatol Venereol 2015;29:1082–90. doi:10.1111/jdv.12751'])

    foc = QA_CSS + infocus('infocus', 'Phase 3b', 'Phase 3b: after efficacy is established',
        '<b>Phase 3b</b> trials answer the questions that follow approval or submission: which drug is better, how often to dose for maintenance, what happens over years, and whether a new device works in patients’ hands.',
        ('Patterns in this volume', ['Pattern', 'Example', 'Answer'],
         [['Head-to-head (label doses)', 'CLEAR', 'PASI 90 79.0% vs 57.6%'], ['Dose-matched head-to-head', 'SUSTAIN 7', 'HbA1c −0.40 / −0.41'], ['MTD head-to-head', 'SURMOUNT-5', '−20.2% vs −13.7%'],
          ['Open-label extension', 'LIBERTY AD OLE', '8.5 SAEs/100 PY'], ['Randomized withdrawal', 'SOLO-CONTINUE', 'Q2W keeps response'], ['Device', 'JUNCTURE', '100% successful self-injection']]),
        ('Design levers', [('Comparator dose.', 'Label, matched or MTD.'), ('Blinding.', 'Objective endpoints tolerate open-label.'), ('Entry.', 'All patients or responders.'), ('Metric.', 'Per 100 PY for extensions.')]),
        ('Worked example (calculator defaults)', ['79.0% vs 57.6% (n 338 each): difference 21.4 points (95% CI 14.6 to 28.2); NNT 4.7; RR 1.37.']),
        [('CLEAR', 'PASI 90 79.0% vs 57.6%.'), ('SUSTAIN 7', 'Weight −3.55 kg at high dose.'), ('SURMOUNT-5', '−20.2% vs −13.7%.'), ('OLE', '420.4 AEs/100 PY.'),
         ('SOLO-CONTINUE', '71.6% vs 30.4% kept EASI-75.'), ('JUNCTURE', 'PASI 75 86.7%.')],
        ['Answers practice questions', 'Supports label and access', 'Real-world dosing'], ['Often open-label', 'Sponsor-run comparisons', 'Extensions lack control'],
        [('Head-to-head.', 'Fair dosing.'), ('Maintenance.', 'Randomize responders.'), ('OLE.', 'Exposure-adjusted.'), ('Device.', 'Usability endpoints.'), ('Read NNT.', 'Absolute difference matters.')],
        [('Why use PASI 90 in CLEAR?', 'To separate two effective drugs.'), ('How did SUSTAIN 7 avoid underdosing criticism?', 'Dose-matched pairs.'),
         ('What did SOLO-CONTINUE test?', 'Maintenance interval in responders.'), ('Why report per 100 patient-years?', 'Unequal exposure.'), ('What does JUNCTURE add to the label?', 'Autoinjector use.')],
        ['Thaçi D, et al. J Am Acad Dermatol 2015;73:400–9.', 'Worm M, et al. JAMA Dermatol 2020;156:131–43.', 'Aronne LJ, et al. N Engl J Med 2025;393:26–36.'])

    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Six Phase 3b studies side by side</h2><div style="margin-top:16px"></div>'
    comp += table(['', 'CLEAR', 'SUSTAIN 7', 'SURMOUNT-5', 'LIBERTY OLE', 'SOLO-CONTINUE', 'JUNCTURE'], [
        ['Question', 'Which biologic?', 'Which GLP-1 RA?', 'Which incretin?', 'Long-term safety', 'Maintenance interval', 'Device'],
        ['Control', 'Ustekinumab', 'Dulaglutide', 'Semaglutide', 'None', 'Placebo + intervals', 'Placebo'], ['Blinding', 'Double', 'Open', 'Open', 'Open', 'Double', 'Double'],
        ['n', '676', '1201', '751', '1491', '422', '3 arms (n not in abstract)'], ['Duration', '52 wk (16 primary)', '40 wk', '72 wk', 'Up to 76 wk', '36 wk', '12 wk primary']])
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'CLEAR', 'SUSTAIN 7', 'SURMOUNT-5', 'LIBERTY OLE', 'SOLO-CONTINUE', 'JUNCTURE'], [
        ['Control (placebo)', '!Active', '!Active', '!Active', '!None', 'Placebo + doses', 'Placebo'], ['Entry (all eligible)', 'All', 'All', 'All', '!Prior trial', '!Responders', 'All'],
        ['Blinding (double)', 'Double', '!Open', '!Open', '!Open', 'Double', 'Double']])
    comp += '<h3>Choosing a Phase 3b design · a short guide</h3>' + steplist([('Market has a leader?', 'Head-to-head at fair doses (Chapters 1–3).'), ('Need long-term safety?', 'OLE with exposure-adjusted rates (Chapter 4).'),
        ('Maintenance unclear?', 'Randomize responders (Chapter 5).'), ('New device?', 'Usability plus efficacy (Chapter 6).')]) + '</section>\n'

    body = primer + '</section>\n' + foc + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c1 + c2 + c3 + c4 + c5 + c6 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'After efficacy'), ('calculator', 'TOOL', 'Calculator', 'Head-to-head NNT'), ('infocus', 'IN FOCUS', 'Phase 3b', 'Six patterns'),
           ('clear', 'CHAPTER 1', 'CLEAR', 'Biologic head-to-head'), ('sustain7', 'CHAPTER 2', 'SUSTAIN 7', 'Dose-matched'), ('surmount5', 'CHAPTER 3', 'SURMOUNT-5', 'MTD head-to-head'),
           ('liberty-ole', 'CHAPTER 4', 'LIBERTY AD OLE', 'Open-label extension'), ('solo-continue', 'CHAPTER 5', 'SOLO-CONTINUE', 'Randomized withdrawal'), ('juncture', 'CHAPTER 6', 'JUNCTURE', 'Device'),
           ('compare', 'PART THREE', 'Across the volume', 'Variability and a guide')]
    return page(11, 'Phase 3b', 'VOLUME 11 OF 16 · PHASE 3b', 'Phase 3b Studies',
                'Six studies run after efficacy is established: three head-to-head comparisons, an open-label extension, a randomized withdrawal of responders and a device trial.',
                [('s1', 'Index drug'), ('s3', 'Comparator / alternative regimen'), ('s2', 'Placebo')], toc, body, tool_js, ready)
