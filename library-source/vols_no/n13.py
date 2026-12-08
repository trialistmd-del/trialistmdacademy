import sys; sys.path.insert(0, './lib'); sys.path.insert(0, './vols')
from tmd_no import *
from infocus import infocus, QA_CSS

def build(ready):
    S = lambda doi, pmid: f' · doi:{doi} · PMID {pmid}'
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>Paediatric trials: children are not small adults</h2>\n  <div style="margin-top:16px"></div>' + col(
        'Paediatric development is required by law in the US (PREA; incentivized by BPCA) and the EU (Paediatric Regulation, with a Paediatric Investigation Plan, PIP). ICH E11(R1) (2017) sets principles, including <b>extrapolation</b> of efficacy from adults when disease and response are similar, so that paediatric trials can focus on dose, PK and safety.',
        'Design choices: <b>age-appropriate endpoints</b> (BMI SD score rather than weight), <b>weight-based or weight-band dosing</b> derived from PK, <b>randomized withdrawal</b> to minimize placebo exposure, <b>PK-bridging single-arm studies</b>, and <b>age-staged</b> programmes moving from adolescents to infants.',
        'This volume shows six patterns: an <b>adolescent placebo-controlled trial with off-treatment follow-up</b> (liraglutide), a <b>weight-tiered dosing trial</b> (dupilumab 6–11), a <b>randomized withdrawal</b> (tofacitinib JIA), a <b>two-part PK/safety single-arm study</b> (KIWI), an <b>infant open-label PK/safety study</b> (CrisADe CARE 1), and the <b>sham-controlled infant trial</b> already covered in Vol. 12 (ENDEAR), cross-referenced here.')
    primer += schem('A staged paediatric programme', [
        [B('Adult efficacy established')],
        [B('Is disease and response similar in children?', c='key')],
        [B('Yes: extrapolate efficacy; study PK, dose, safety', c='a1'), B('Partly: smaller efficacy trial', c='a3'), B('No: full efficacy trials', c='a2')],
        [B('Adolescents → school-age → young children → infants', c='note')],
        [B('Label by age band and weight', c='end')],
    ])
    primer += '<h3>The arithmetic: scaling dose from adults</h3>' + col(
        'Clearance scales with body size roughly as weight<sup>0.75</sup> (allometry), so the dose giving adult-like exposure is about adult dose × (W/70)<sup>0.75</sup>, not × W/70. Linear scaling underdoses small children. Maturation of enzymes and kidneys adds further corrections in infants, which is why PK studies are still needed.',
        'For a 20 kg child and an adult dose of 300 mg: linear scaling gives 86 mg; allometric scaling gives 117 mg (39% of the adult dose). The tool also shows the body-surface-area (Mosteller) estimate if height is entered.')
    primer += '''
  <form class="calc tool" id="t13" onsubmit="return false" aria-label="Paediatric dose scaling">
    <p class="cgroup">Scale an adult dose to a child</p>
    <div><label for="t13-d">Adult dose (mg)</label><input id="t13-d" type="number" min="0" step="any" value="300"></div>
    <div><label for="t13-w">Child weight (kg)</label><input id="t13-w" type="number" min="0.5" step="0.1" value="20"></div>
    <div><label for="t13-h">Child height (cm, optional)</label><input id="t13-h" type="number" min="30" step="1" value="115"></div>
    <div class="out full" id="t13-o" aria-live="polite"></div>
  </form>
  <p class="fnote">Allometric: D × (W/70)^0.75. Linear: D × W/70. BSA (Mosteller) = √(height × weight / 3600); BSA dose = D × BSA/1.73. Teaching tool only: actual paediatric doses come from PK studies and the label, and maturation effects in infants are not captured.</p>'''
    primer += '<h3>Planning a paediatric study, step by step</h3>' + steplist([
        ('Agree the plan early.', 'PIP (EU) or initial paediatric study plan (US).'),
        ('Decide on extrapolation.', 'Full, partial or none, with justification.'),
        ('Model the dose.', 'Population PK from adults, then confirm in children.'),
        ('Choose age-appropriate endpoints.', 'Growth-adjusted measures, observer-reported outcomes.'),
        ('Minimize placebo exposure.', 'Randomized withdrawal, add-on, or short placebo periods.'),
        ('Plan long-term safety.', 'Growth, development, extension studies.'),
    ])
    tool_js = r'''
  (function(){ if(!$('t13')) return;
    function run(){
      var d=num('t13-d'), w=num('t13-w'), h=num('t13-h'), o=$('t13-o');
      if(!(d>0&&w>0)){ o.innerHTML='<p>Enter an adult dose and the child’s weight.</p>'; return; }
      var al=d*Math.pow(w/70,0.75), li=d*w/70, s='<div><b>'+f(al,0)+' mg</b><span>allometric ('+f(100*al/d,0)+'% of adult)</span></div><div><b>'+f(li,0)+' mg</b><span>linear by weight</span></div>';
      if(h>0){ var bsa=Math.sqrt(h*w/3600); s+='<div><b>'+f(d*bsa/1.73,0)+' mg</b><span>by BSA ('+f(bsa,2)+' m²)</span></div>'; }
      o.innerHTML=s;
    }
    bindTool('t13', run);
  })();
'''

    tl_kel = gantt('Liraglutide in adolescents: on drug, then off drug (weeks)', [
        ('Treatment', 'liraglutide 3.0 mg or placebo + lifestyle', 0, 56, 1, '56 weeks'),
        ('Primary assessment', 'BMI SD score', 56, 56, 2, 'week 56'),
        ('Off-treatment follow-up', 'lifestyle only', 56, 82, 3, '26 weeks')],
        0, 84, [(0, '0'), (28, '28'), (56, '56'), (82, '82')],
        note='From the abstract: 56-week treatment period and 26-week follow-up; after discontinuation BMI SD score rose more with liraglutide (difference 0.15).', label_w=240)
    c1 = chapter('lira-adol', 1, 'Paediatric Phase 3 · Placebo-controlled · Age-appropriate endpoint · Off-drug follow-up',
        'Liraglutide in adolescents · BMI SD score as the endpoint',
        'Kelly AS, Auerbach P, Barrientos-Perez M, et al. N Engl J Med 2020;382:2117–28 · NCT02918279' + S('10.1056/NEJMoa1916038', 32233338),
        [('Randomized', '251', '125 vs 126; age 12–<18'), ('BMI SD score', '−0.22', '95% CI −0.37 to −0.08'), ('≥ 5% BMI reduction', '43.3% vs 18.7%', ''),
         ('GI AEs', '64.8% vs 36.5%', ''), ('After stopping', '+0.15', 'BMI SD score rebound vs placebo')],
        schem('Liraglutide in adolescents', [
            [B('Adolescents 12 to < 18 with obesity, poor response to lifestyle alone')],
            [B('Liraglutide 3.0 mg daily + lifestyle', c='a1'), B('Placebo + lifestyle', c='a2')],
            [B('Primary: change in BMI SD score at week 56', c='end')],
        ]),
        [('Design', 'Randomized, double-blind; 56-week treatment + 26-week follow-up'), ('Primary', 'BMI standard-deviation score (accounts for age and sex during growth)'),
         ('Result', 'Difference −0.22 (−0.37 to −0.08); BMI −4.64 points; weight −4.50 kg (−5.01%)'), ('Responders', '≥ 5% BMI reduction 43.3% vs 18.7%; ≥ 10% 26.1% vs 8.1%'),
         ('Safety', 'GI AEs 64.8% vs 36.5%; discontinuation for AEs 10.4% vs 0; SAEs 2.4% vs 4.0%; one suicide judged unlikely related')],
        bars('Liraglutide in adolescents: BMI responders at week 56', [('≥ 5% BMI reduction', [('Liraglutide', 43.3, 1, None, ''), ('Placebo', 18.7, 2, None, '')]), ('≥ 10% BMI reduction', [('Liraglutide', 26.1, 1, None, ''), ('Placebo', 8.1, 2, None, '')])], xmax=50, step=10),
        col('GI adverse events 81/125 vs 46/126; AEs leading to discontinuation 13 vs 0.'),
        [('Why BMI SD score.', 'Children grow; BMI naturally changes with age, so a score standardized for age and sex is the right paediatric endpoint.'),
         ('Why off-drug follow-up.', 'It shows what happens after stopping: here, partial regain, informing the need for continued therapy.')],
        ('adolescents only.', 'Results do not extend to younger children.'),
        levers('the adolescent trial', 'Efficacy trial in children.', [['Endpoint', 'BMI SD score', 'Weight (kg)', 'Growth-adjusted.'], ['Follow-up', '26 weeks off drug', 'None', 'Shows rebound.'], ['Background', 'Lifestyle', 'None', 'Standard care.']]),
        proscons(['Growth-adjusted endpoint.', 'Off-drug data.', 'Randomized, blinded.'], ['GI tolerability.', 'Modest effect.', 'Adolescents only.']),
        ['Kelly AS, Auerbach P, Barrientos-Perez M, et al. A randomized, controlled trial of liraglutide for adolescents with obesity. N Engl J Med 2020;382:2117–28. doi:10.1056/NEJMoa1916038'], timeline=tl_kel)

    c2 = chapter('dupi-6-11', 2, 'Paediatric Phase 3 · Weight-tiered regimens · Add-on to topical steroid',
        'Dupilumab in children 6–11 · Finding the right regimen by weight',
        'Paller AS, Siegfried EC, Thaçi D, et al. J Am Acad Dermatol 2020;83:1282–93 · NCT03345914' + S('10.1016/j.jaad.2020.06.054', 32574587),
        [('Randomized', '367', '1:1:1'), ('IGA 0/1', '32.8% · 29.5%', 'vs 11.4% placebo'), ('EASI-75', '69.7% · 67.2%', 'vs 26.8%'),
         ('Itch ≥ 4 points', '50.8% · 58.3%', 'vs 12.3%'), ('Duration', '16 weeks', 'severe AD only')],
        schem('Two weight-informed regimens', [
            [B('Children 6–11, severe AD, inadequate topical control; all on medium-potency TCS')],
            [B('300 mg Q4W', c='a1'), B('Q2W by weight', '100 mg if < 30 kg; 200 mg if ≥ 30 kg', c='a1'), B('Placebo', c='a2')],
            [B('Primary: IGA 0/1 (and EASI-75) at week 16', c='end')],
        ]),
        [('Design', 'Double-blind, 16-week Phase 3; 1:1:1; concomitant TCS'), ('Regimens', '300 mg every 4 weeks; weight-based every 2 weeks (100 mg < 30 kg, 200 mg ≥ 30 kg)'),
         ('Result', 'IGA 0/1 32.8%, 29.5% vs 11.4%; EASI-75 69.7%, 67.2% vs 26.8%'), ('Weight finding', 'Optimal: 300 mg Q4W if < 30 kg; 200 mg Q2W if ≥ 30 kg'), ('Safety', 'More conjunctivitis and injection-site reactions with dupilumab')],
        bars('Dupilumab 6–11: week 16', [('IGA 0/1', [('300 mg Q4W', 32.8, 1, None, ''), ('Q2W by weight', 29.5, 1, None, ''), ('Placebo', 11.4, 2, None, '')]), ('EASI-75', [('300 mg Q4W', 69.7, 1, None, ''), ('Q2W by weight', 67.2, 1, None, ''), ('Placebo', 26.8, 2, None, '')]),
            ('Itch ≥ 4 points', [('300 mg Q4W', 50.8, 1, None, ''), ('Q2W by weight', 58.3, 1, None, ''), ('Placebo', 12.3, 2, None, '')])], step=20),
        col('Conjunctivitis and injection-site reactions were more common with dupilumab + TCS.'),
        [('Why two regimens.', 'Exposure depends on weight; testing a fixed less-frequent dose and a weight-based dose let the data choose by weight band.'),
         ('Why background TCS.', 'Matches practice in severe childhood AD and reduces placebo-only exposure.')],
        ('16 weeks; severe only.', 'The authors note short duration and restriction to severe AD.'),
        levers('the 6–11 trial', 'Weight-informed dosing.', [['Dosing', 'Two regimens', 'One', 'Weight-band label.'], ['Background', 'TCS', 'None', 'Ethical, practical.'], ['Severity', 'Severe', 'Moderate–severe', 'Highest need.']]),
        proscons(['Weight-band answer.', 'Large effects.', 'Randomized.'], ['Short.', 'Severe only.', 'Conjunctivitis.']),
        ['Paller AS, Siegfried EC, Thaçi D, et al. Efficacy and safety of dupilumab with concomitant topical corticosteroids in children 6 to 11 years old with severe atopic dermatitis. J Am Acad Dermatol 2020;83:1282–93. doi:10.1016/j.jaad.2020.06.054'])

    tl_jia = gantt('Tofacitinib in JIA: open-label run-in, then randomized withdrawal (weeks)', [
        ('Part 1: open-label tofacitinib', 'weight-based, all patients', 0, 18, 1, '18 weeks'),
        ('Responders (JIA ACR30) randomized', '1:1', 18, 18, 2, 'week 18'),
        ('Part 2: tofacitinib or placebo', 'double-blind', 18, 44, 3, '26 weeks; flare by week 44')],
        0, 46, [(0, '0'), (18, '18'), (44, '44')],
        note='From the abstract. Enrolment 10 Jun 2016 – 16 May 2019 at 64 PRINTO/PRCSG centres in 14 countries.', label_w=250)
    c3 = chapter('tofa-jia', 3, 'Randomized withdrawal · Paediatric · Oral JAK inhibitor',
        'Tofacitinib in JIA · Withdrawal design minimizes placebo exposure',
        'Ruperto N, Brunner HI, Synoverska O, et al. Lancet 2021;398:1984–96 · NCT02592434' + S('10.1016/S0140-6736(21)01255-1', 34767764),
        [('Enrolled', '225', '184 polyarticular course'), ('Randomized (part 2)', '142', '72 vs 70'), ('Flare by wk 44', '29% vs 53%', 'HR 0.46 (0.27–0.79)'),
         ('Infections', '48%', 'whole tofacitinib exposure'), ('Deaths', '0', '')],
        schem('Randomized withdrawal', [
            [B('Polyarticular-course JIA, age 2 to < 18')],
            [B('Part 1: open-label tofacitinib for all (18 weeks)', c='a1')],
            [B('Responders (≥ JIA/ACR30) randomized 1:1', c='key')],
            [B('Continue tofacitinib', c='a1'), B('Switch to placebo', c='a2')],
            [B('Primary: JIA flare by week 44', c='end')],
        ]),
        [('Design', 'Double-blind, withdrawal Phase 3'), ('Part 1', 'Open-label weight-based tofacitinib (≤ 5 mg twice daily) for 18 weeks'), ('Part 2', 'Responders randomized to continue or placebo for 26 weeks'),
         ('Result', 'Flare 21/72 (29%) vs 37/70 (53%); HR 0.46 (0.27–0.79); p = 0.0031'), ('Safety', 'Part 2 AEs 77% vs 74%; SAEs 1% vs 2%; no deaths')],
        forest('Tofacitinib JIA: flare by week 44', [('Flare', '29% vs 53%', 0.46, 0.27, 0.79, 1)], left='Favours tofacitinib', right='Favours placebo', lo=0.2, hi=1.5, ticks=[0.25, 0.5, 1.0]),
        col('147 of 225 (65%) received concomitant methotrexate. Infections or infestations in 107 (48%) over the whole exposure period.'),
        [('Why randomized withdrawal.', 'Every child receives active drug first; only responders are randomized and placebo exposure is limited, with flare as an early-escape endpoint.'),
         ('What it estimates.', 'Maintenance of response in responders, not the response rate in all children.')],
        ('enrichment.', 'Only responders entered part 2; effect sizes are not comparable to parallel-group trials.'),
        levers('the JIA trial', 'Randomized withdrawal for children.', [['Design', 'Withdrawal', 'Parallel placebo', 'Less placebo exposure.'], ['Endpoint', 'Flare', 'Response', 'Early escape.'], ['Formulation', 'Oral, weight-based', 'Injection', 'Child-friendly.']]),
        proscons(['Ethical design.', 'Oral therapy.', 'Large networks.'], ['Enriched.', 'Infection rate.', 'Short randomized phase.']),
        ['Ruperto N, Brunner HI, Synoverska O, et al. Tofacitinib in juvenile idiopathic arthritis: a double-blind, placebo-controlled, withdrawal phase 3 randomised trial. Lancet 2021;398:1984–96. doi:10.1016/S0140-6736(21)01255-1'], timeline=tl_jia)

    tl_kiwi = gantt('KIWI: two parts (calendar 2013 and beyond)', [
        ('Part A enrolment', '8 Jan – 1 Mar 2013', 2013.02, 2013.16, 3, '9 children; 4-day dosing'),
        ('Part B enrolment', '28 Jun – 26 Sep 2013', 2013.49, 2013.74, 1, '34 children'),
        ('Part B treatment', '24 weeks each', 2013.49, 2014.2, 1, 'to about early 2014')],
        2012.9, 2014.4, [(2013, '2013'), (2013.5, 'Jul 2013'), (2014, '2014')],
        note='Enrolment dates from the abstract; the end of part B is inferred from 24 weeks of treatment after the last enrolment and is approximate. Eight part A children also entered part B.', label_w=230)
    c4 = chapter('kiwi', 4, 'Two-part single-arm · PK and safety · Weight-band dosing · Young children',
        'KIWI · Ivacaftor in children aged 2–5',
        'Davies JC, Cunningham S, Harris WT, et al. Lancet Respir Med 2016;4:107–15 · NCT01705145' + S('10.1016/S2213-2600(15)00545-7', 26803277),
        [('Part A', '9', '4-day dosing'), ('Part B', '34', '24 weeks'), ('Doses', '50 · 75 mg', '< 14 kg · ≥ 14 kg, q12h'),
         ('Sweat chloride', '−46.9 mmol/L', 'week 24'), ('LFT > 8× ULN', '5 (15%)', '')],
        schem('KIWI', [
            [B('CF, age 2–5, ≥ 8 kg, gating mutation; 15 hospitals (US, UK, Canada)')],
            [B('Part A: 4 days (short-term safety of doses)', c='a3')],
            [B('Part B: 24 weeks (safety and pharmacodynamics)', c='a1')],
            [B('Primary: PK and safety · Secondary: sweat chloride, growth', c='end')],
        ]),
        [('Design', 'Open-label, single-arm, two-part'), ('Dosing', '50 mg if < 14 kg, 75 mg if ≥ 14 kg, every 12 h'), ('PK', 'Exposure similar to adults (median AUC 9840 and 10,200 ng·h/mL)'),
         ('PD', 'Sweat chloride −46.9 mmol/L; weight Z +0.2; BMI Z +0.4'), ('Safety', 'Cough 56%, vomiting 29%; LFT > 8× ULN in 5; one discontinuation')],
        bars('KIWI part B: common adverse events and LFT rises', [(None, [('Cough', 56, 3, None, '19/34'), ('Vomiting', 29, 3, None, '10/34'), ('LFT > 8× ULN', 15, 2, None, '5/34')])], xmax=60, step=10),
        col('Six (18%) of 34 had seven SAEs; raised transaminases was the only related SAE and the only cause of discontinuation.'),
        [('Why no control.', 'Efficacy in gating mutations was established in older patients; the young-child study confirmed matched exposure, safety and pharmacodynamics.'),
         ('Why weight bands.', 'Two strengths by a 14 kg cut-off gave adult-like exposure, simplifying the label.')],
        ('single-arm.', 'Efficacy conclusions rest on PD markers and similarity to older patients.'),
        levers('KIWI', 'PK-bridging study.', [['Control', 'None', 'Placebo', 'Feasible.'], ['Parts', 'Short then long', 'One', 'Safety first.'], ['Dosing', 'Weight bands', 'mg/kg', 'Practical.']]),
        proscons(['Matched exposure.', 'Biomarker effect.', 'Small and fast.'], ['No control.', 'LFT rises.', '24 weeks.']),
        ['Davies JC, Cunningham S, Harris WT, et al. Safety, pharmacokinetics, and pharmacodynamics of ivacaftor in patients aged 2–5 years with cystic fibrosis and a CFTR gating mutation (KIWI). Lancet Respir Med 2016;4:107–15. doi:10.1016/S2213-2600(15)00545-7'], timeline=tl_kiwi)

    c5 = chapter('crisade', 5, 'Phase 4 open-label · Infants 3–<24 months · PK cohort · Topical',
        'CrisADe CARE 1 · Bringing a topical to infants',
        'Schlessinger J, Shepard JS, Gower R, et al. Am J Clin Dermatol 2020;21:275–84 · NCT03356977' + S('10.1007/s40257-020-00510-6', 32212104),
        [('Infants', '137', 'mean age 13.6 months'), ('PK cohort', '21', 'moderate AD, BSA ≥ 35%'), ('TEAEs', '64.2%', '98.9% mild/moderate'),
         ('ISGA success', '30.2%', 'day 29'), ('EASI change', '−57.5%', 'day 29')],
        schem('CrisADe CARE 1', [
            [B('Infants 3 to < 24 months, mild or moderate AD, treatable BSA ≥ 5%')],
            [B('Crisaborole 2% twice daily, 28 days', c='a1')],
            [B('PK cohort: moderate AD with ≥ 35% BSA (maximal-use-like)', c='key')],
            [B('Primary: safety · Exploratory: efficacy and PK', c='end')],
        ]),
        [('Design', 'Phase 4, open-label, single-arm'), ('Population', '137 infants; PK cohort of 21 with extensive disease'), ('Safety', 'TEAEs 64.2%; treatment-related 16.1% (application-site pain 3.6%, discomfort 2.9%, erythema 2.9%)'),
         ('Efficacy', 'ISGA success 30.2%; EASI −57.5%; POEM −8.5'), ('PK', 'Systemic exposure comparable to patients ≥ 2 years (nonlinear regression)')],
        bars('CrisADe CARE 1 at day 29', [(None, [('TEAEs (any)', 64.2, 3, None, ''), ('Treatment-related TEAEs', 16.1, 2, None, ''), ('ISGA success', 30.2, 1, None, ''), ('EASI improvement', 57.5, 1, None, 'mean %')])], step=20),
        col('Most TEAEs were mild or moderate; application-site reactions were the most frequent related events.'),
        [('Why a PK cohort with extensive disease.', 'Infants have high surface-area-to-weight ratios; dosing large areas shows worst-case systemic exposure.'),
         ('Why Phase 4.', 'The drug was already approved from age 2 (Vol. 9); this study extended evidence to infants.')],
        ('uncontrolled.', 'Efficacy cannot be separated from emollient and natural fluctuation without a vehicle arm.'),
        levers('CrisADe CARE 1', 'Age extension by PK and safety.', [['Control', 'None', 'Vehicle', 'Feasible in infants.'], ['PK', 'Extensive-disease cohort', 'All', 'Worst case.'], ['Phase', '4', '3', 'Post-approval extension.']]),
        proscons(['Infant safety data.', 'Worst-case PK.', 'Supports label extension.'], ['No control.', '28 days.', 'Mild–moderate only.']),
        ['Schlessinger J, Shepard JS, Gower R, et al. Safety, effectiveness, and pharmacokinetics of crisaborole in infants aged 3 to < 24 months with mild-to-moderate atopic dermatitis (CrisADe CARE 1). Am J Clin Dermatol 2020;21:275–84. doi:10.1007/s40257-020-00510-6'])

    c6 = chapter('endear-ref', 6, 'Cross-reference · Sham-controlled infant trial',
        'ENDEAR (see Vol. 12) · Randomized evidence in infants is possible',
        'Finkel RS, Mercuri E, Darras BT, et al. N Engl J Med 2017;377:1723–32 · NCT02193074' + S('10.1056/NEJMoa1702752', 29091570),
        [('Final analysis', '110', '73 vs 37'), ('Milestones', '51% vs 0%', ''), ('EFS', 'HR 0.53', ''), ('OS', 'HR 0.37', ''), ('Control', 'Sham', '')],
        schem('ENDEAR in one line', [[B('Infants with SMA')], [B('Nusinersen', c='a1'), B('Sham procedure', c='a2')], [B('Milestones and event-free survival', c='end')]]),
        [('Why it is here', 'It shows that a randomized, blinded efficacy trial is feasible in infants when the disease is severe and the endpoint objective'), ('Full chapter', 'Vol. 12, Chapter 1')],
        bars('ENDEAR final analysis', [(None, [('Nusinersen', 51, 1, None, '37/73'), ('Sham', 0, 2, None, '0/37')])], xmax=60, step=10),
        col('Adverse events similar between groups.'),
        [('Paediatric lesson.', 'Extrapolation was not possible (no adult disease), so infants needed their own efficacy trial.'),
         ('Ethics.', 'About 2:1 allocation and an interim analysis limited time on sham.')],
        ('see Vol. 12.', 'Detailed design and timeline are in the rare-disease volume.'),
        levers('ENDEAR (paediatric view)', 'When extrapolation is impossible.', [['Extrapolation', 'None', 'From adults', 'Disease is infantile.'], ['Control', 'Sham', 'Open', 'Blinding.'], ['Interim', 'Yes', 'No', 'Shorter exposure.']]),
        proscons(['Randomized infants.', 'Objective endpoints.', 'Early stop.'], ['Sham burden.', 'Small.', 'Early termination.']),
        ['Finkel RS, Mercuri E, Darras BT, et al. Nusinersen versus sham control in infantile-onset spinal muscular atrophy. N Engl J Med 2017;377:1723–32. doi:10.1056/NEJMoa1702752'])

    foc = QA_CSS + infocus('infocus', 'Paediatric trials', 'Paediatric development: dose, safety and the right endpoint',
        'Paediatric programmes are legally required (PREA/BPCA in the US; PIP in the EU). Under ICH E11(R1), efficacy may be extrapolated from adults when disease and response are similar, so studies focus on dose (PK), safety and age-appropriate endpoints.',
        ('Patterns in this volume', ['Pattern', 'Example', 'Lesson'],
         [['Adolescent efficacy RCT', 'Liraglutide', 'BMI SD score; rebound off drug'], ['Weight-tiered regimens', 'Dupilumab 6–11', 'Dose by 30 kg cut-off'], ['Randomized withdrawal', 'Tofacitinib JIA', 'Less placebo'],
          ['PK-bridging single arm', 'KIWI', 'Adult-like exposure'], ['Infant PK/safety', 'CrisADe CARE 1', 'Worst-case PK'], ['Infant efficacy RCT', 'ENDEAR', 'When extrapolation fails']]),
        ('Key ideas', [('Extrapolation.', 'Full, partial, none.'), ('Dose.', 'Allometry + PK.'), ('Endpoints.', 'Growth-adjusted.'), ('Ethics.', 'Minimize placebo.')]),
        ('Worked example (calculator defaults)', ['300 mg adult, 20 kg child: allometric 117 mg (39%); linear 86 mg; BSA (115 cm) 0.80 m² → 139 mg.']),
        [('Liraglutide', 'BMI SDS −0.22.'), ('Dupilumab 6–11', 'EASI-75 69.7%/67.2% vs 26.8%.'), ('Tofacitinib', 'Flare HR 0.46.'), ('KIWI', 'Sweat Cl −46.9.'), ('CrisADe', 'TEAEs 64.2%.'), ('ENDEAR', '51% vs 0%.')],
        ['Fewer children exposed to placebo', 'Dose matched to exposure', 'Label for all ages'], ['Small trials', 'Extrapolation assumptions', 'Long-term growth effects unknown'],
        [('Plan early.', 'PIP / PSP.'), ('Extrapolate.', 'When justified.'), ('Dose.', 'PK-guided weight bands.'), ('Endpoint.', 'Age-appropriate.'), ('Design.', 'Withdrawal, add-on.')],
        [('Why BMI SD score?', 'It adjusts for growth.'), ('Why randomized withdrawal in JIA?', 'All receive drug first; less placebo.'), ('Why weight bands?', 'Exposure depends on weight.'),
         ('When is a full paediatric efficacy trial needed?', 'When disease or response differs from adults.'), ('Why allometric scaling?', 'Clearance scales with weight^0.75.')],
        ['ICH E11(R1) Clinical investigation of medicinal products in the paediatric population. Addendum, 2017.', 'Regulation (EC) No 1901/2006 on medicinal products for paediatric use.', 'US Pediatric Research Equity Act (PREA) and Best Pharmaceuticals for Children Act (BPCA).'])

    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Six paediatric designs side by side</h2><div style="margin-top:16px"></div>'
    comp += table(['', 'Liraglutide', 'Dupilumab 6–11', 'Tofacitinib JIA', 'KIWI', 'CrisADe', 'ENDEAR'], [
        ['Age', '12–<18', '6–11', '2–<18', '2–5', '3–<24 mo', 'Infants'], ['Control', 'Placebo', 'Placebo + TCS', 'Placebo (withdrawal)', 'None', 'None', 'Sham'],
        ['Primary', 'BMI SDS', 'IGA/EASI', 'Flare', 'PK, safety', 'Safety', 'Milestones, EFS'], ['n', '251', '367', '225 (142 randomized)', '34 (part B)', '137', '110 (final)']])
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'Liraglutide', 'Dupilumab 6–11', 'Tofacitinib JIA', 'KIWI', 'CrisADe', 'ENDEAR'], [
        ['Design (parallel RCT)', 'Parallel', 'Parallel', '!Withdrawal', '!Single arm', '!Single arm', 'Parallel'], ['Dosing (fixed)', 'Fixed', '!By weight', '!By weight', '!Weight bands', 'Topical', 'Fixed'],
        ['Efficacy (own trial)', 'Own', 'Own', 'Own', '!Extrapolated', '!Extrapolated', 'Own']])
    comp += '<h3>Choosing a paediatric design · a short guide</h3>' + steplist([('Same disease and response?', 'PK/safety bridging (Chapters 4–5).'), ('Exposure varies with weight?', 'Weight-tiered regimens (Chapter 2).'),
        ('Chronic disease, placebo concerns?', 'Randomized withdrawal (Chapter 3).'), ('Growth affects the endpoint?', 'Age-standardized measures (Chapter 1).'), ('No adult equivalent?', 'Full paediatric RCT (Chapter 6).')]) + '</section>\n'

    body = primer + '</section>\n' + foc + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c1 + c2 + c3 + c4 + c5 + c6 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'Children are not small adults'), ('calculator', 'TOOL', 'Calculator', 'Dose scaling'), ('infocus', 'IN FOCUS', 'Paediatric trials', 'Six patterns'),
           ('lira-adol', 'CHAPTER 1', 'Liraglutide', 'Adolescent RCT'), ('dupi-6-11', 'CHAPTER 2', 'Dupilumab 6–11', 'Weight tiers'), ('tofa-jia', 'CHAPTER 3', 'Tofacitinib JIA', 'Withdrawal'),
           ('kiwi', 'CHAPTER 4', 'KIWI', 'PK bridging'), ('crisade', 'CHAPTER 5', 'CrisADe CARE 1', 'Infants'), ('endear-ref', 'CHAPTER 6', 'ENDEAR', 'Cross-reference'), ('compare', 'PART THREE', 'Across the volume', 'Variability and a guide')]
    return page(13, 'Paediatric trials', 'VOLUME 13 OF 16 · PAEDIATRICS', 'Paediatric Trials',
                'Six ways to generate paediatric evidence: an adolescent RCT with off-drug follow-up, weight-tiered regimens, a randomized withdrawal, PK bridging in young children, an infant topical study and a sham-controlled infant trial.',
                [('s1', 'Treatment'), ('s3', 'Alternative / part'), ('s2', 'Control')], toc, body, tool_js, ready)
