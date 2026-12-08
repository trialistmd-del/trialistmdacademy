import sys; sys.path.insert(0, './lib'); sys.path.insert(0, './vols')
from tmd_no import *
from infocus import infocus, QA_CSS

def build(ready):
    S = lambda doi, pmid: f' · doi:{doi} · PMID {pmid}'
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>Cardiovascular outcome and safety trials: ruling out harm</h2>\n  <div style="margin-top:16px"></div>' + col(
        'A <b>safety outcome trial</b> asks whether a drug increases the risk of a serious outcome, usually major adverse cardiovascular events (MACE). It is a <b>non-inferiority</b> trial on the hazard ratio: the upper confidence limit must fall below a pre-specified margin. If non-inferiority is shown, superiority can then be tested hierarchically.',
        'FDA’s December 2008 guidance for type 2 diabetes asked sponsors to rule out an HR of 1.8 before approval and 1.3 overall, which created the modern <b>CVOT</b>. In March 2020 FDA issued a draft guidance that replaced and withdrew the 2008 guidance and no longer recommended uniformly ruling out a specific degree of ischaemic risk, favouring broader safety evaluation. Similar trials are now required for other classes with CV concerns (NSAIDs, febuxostat, testosterone).',
        'This volume shows eight patterns: two placebo-controlled DPP-4 inhibitor trials (SAVOR-TIMI 53, EXAMINE), an active-controlled CVOT (CAROLINA), safety trials that found benefit (EMPA-REG OUTCOME, LEADER), an efficacy outcome trial (FOURIER), active-controlled post-marketing safety trials (PRECISION, CARES) and a placebo-controlled safety trial in a new population (TRAVERSE).')
    primer += schem('The generic CV safety trial', [
        [B('High-CV-risk population (to accrue events)')],
        [B('Drug + standard care', c='a1'), B('Placebo or active comparator + standard care', c='a2')],
        [B('Adjudicated MACE; event-driven', c='key')],
        [B('Step 1: HR upper limit < margin (non-inferior)', c='note')],
        [B('Step 2: upper limit < 1 (superior)', c='end')],
    ])
    tl_reg = gantt('From the 2008 guidance to the 2020 draft: CVOT results in calendar time', [
        ('FDA guidance (rule out 1.8 / 1.3)', 'Dec 2008', 2008.95, 2008.95, 2, 'Dec 2008'),
        ('SAVOR-TIMI 53 and EXAMINE', 'NEJM 2013', 2013.7, 2013.7, 'n', 'neutral; HF signal (SAVOR)'),
        ('EMPA-REG OUTCOME', 'NEJM 2015', 2015.7, 2015.7, 1, 'superiority'),
        ('LEADER', 'NEJM 2016', 2016.5, 2016.5, 1, 'superiority'),
        ('CAROLINA', 'JAMA 2019', 2019.7, 2019.7, 3, 'non-inferior to glimepiride'),
        ('FDA draft guidance replaces 2008', '9 Mar 2020', 2020.19, 2020.19, 2, 'broader safety approach')],
        2008, 2021, [(2008, '2008'), (2010, '2010'), (2012, '2012'), (2014, '2014'), (2016, '2016'), (2018, '2018'), (2020, '2020')],
        note='Points mark publication (trials) or issue dates (guidance), not trial conduct. Sources: FDA guidance pages and the trial papers in this volume.', label_w=250)
    primer += '<h3>Regulation and results in calendar time</h3>' + tl_reg
    primer += '<h3>The arithmetic: events needed to rule out a margin</h3>' + col(
        'For a time-to-event non-inferiority test, the number of events needed is about D = 4(z<sub>1−α</sub> + z<sub>1−β</sub>)² ÷ (ln M − ln HR<sub>true</sub>)², with 1:1 allocation. It depends on events, not patients, which is why CVOTs enrol high-risk populations.',
        'With one-sided α = 0.025, 90% power and a true HR of 1.0: ruling out 1.8 needs about 122 events; ruling out 1.3 needs about 611. Halving the margin in log terms roughly quadruples the events. The tool computes D for any margin, power and assumed true HR.')
    primer += '''
  <form class="calc tool" id="t10" onsubmit="return false" aria-label="Events to rule out a hazard-ratio margin">
    <p class="cgroup">Events needed for non-inferiority (1:1 allocation)</p>
    <div><label for="t10-m">Margin M (HR)</label><input id="t10-m" type="number" min="1.01" step="0.01" value="1.3"></div>
    <div><label for="t10-h">Assumed true HR</label><input id="t10-h" type="number" min="0.3" step="0.01" value="1.0"></div>
    <div><label for="t10-a">One-sided α</label><input id="t10-a" type="number" min="0.001" max="0.2" step="0.001" value="0.025"></div>
    <div><label for="t10-p">Power (%)</label><input id="t10-p" type="number" min="50" max="99" step="1" value="90"></div>
    <div><label for="t10-r">Expected event rate (%/year, pooled)</label><input id="t10-r" type="number" min="0.1" step="0.1" value="3"></div>
    <div class="out full" id="t10-o" aria-live="polite"></div>
  </form>
  <p class="fnote">Schoenfeld approximation: D = 4(z<sub>1−α</sub> + z<sub>1−β</sub>)² / [ln(M/HR)]². Patient-years ≈ D ÷ event rate. Ignores dropout and non-uniform accrual.</p>'''
    primer += '<h3>Planning a CV safety trial, step by step</h3>' + steplist([
        ('Set the margin.', 'Regulator-agreed (1.3 is common; TRAVERSE used 1.5).'),
        ('Choose the comparator.', 'Placebo on top of standard care, or the active drug the new one would replace.'),
        ('Enrich for events.', 'Established CVD or multiple risk factors.'),
        ('Adjudicate blinded.', 'Independent committee with standard definitions.'),
        ('Plan analyses.', 'ITT and on-treatment; NI then superiority.'),
        ('Expect discontinuation.', 'Long trials lose adherence; this biases NI trials toward similarity.'),
    ])
    tool_js = r'''
  (function(){ if(!$('t10')) return;
    function qn(p){ var a=[-39.69683028665376,220.9460984245205,-275.9285104469687,138.357751867269,-30.66479806614716,2.506628277459239],b=[-54.47609879822406,161.5858368580409,-155.6989798598866,66.80131188771972,-13.28068155288572],c=[-0.007784894002430293,-0.3223964580411365,-2.400758277161838,-2.549732539343734,4.374664141464968,2.938163982698783],d=[0.007784695709041462,0.3224671290700398,2.445134137142996,3.754408661907416];
      var q,r; if(p<0.02425){q=Math.sqrt(-2*Math.log(p));return (((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5])/((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1);}
      if(p>1-0.02425){q=Math.sqrt(-2*Math.log(1-p));return -(((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5])/((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1);}
      q=p-0.5;r=q*q;return (((((a[0]*r+a[1])*r+a[2])*r+a[3])*r+a[4])*r+a[5])*q/(((((b[0]*r+b[1])*r+b[2])*r+b[3])*r+b[4])*r+1); }
    function run(){
      var m=num('t10-m'), h=num('t10-h'), a=num('t10-a'), p=num('t10-p')/100, r=num('t10-r')/100, o=$('t10-o');
      if(!(m>h&&h>0&&a>0&&a<0.5&&p>0.5&&p<1)){ o.innerHTML='<p>Margin must exceed the assumed true HR; check α and power.</p>'; return; }
      var z=qn(1-a)+qn(p), D=Math.ceil(4*z*z/Math.pow(Math.log(m/h),2));
      o.innerHTML='<div><b>'+D+'</b><span>events needed</span></div><div><b>'+(r>0?Math.round(D/r).toLocaleString():'–')+'</b><span>patient-years at '+(r*100)+'%/year</span></div>';
    }
    bindTool('t10', run);
  })();
'''

    c1 = chapter('savor-examine', 1, 'Placebo-controlled CVOT · Non-inferiority · DPP-4 inhibitors',
        'SAVOR-TIMI 53 and EXAMINE · Neutral on MACE, with a heart-failure signal',
        'Scirica BM, et al. N Engl J Med 2013;369:1317–26 · NCT01107886' + S('10.1056/NEJMoa1307684', 23992601) + '; White WB, et al. N Engl J Med 2013;369:1327–35 · NCT00968708' + S('10.1056/NEJMoa1305889', 23992602),
        [('SAVOR randomized', '16,492', 'median 2.1 y'), ('SAVOR MACE HR', '1.00', '0.89–1.12'), ('SAVOR HF hosp.', 'HR 1.27', '3.5% vs 2.8%'),
         ('EXAMINE randomized', '5380', 'recent ACS; median 18 mo'), ('EXAMINE MACE HR', '0.96', 'upper bound 1.16; margin 1.3')],
        schem('Two DPP-4 inhibitor safety trials', [
            [B('SAVOR: T2D with CVD or risk factors', c='a3'), B('EXAMINE: T2D with ACS 15–90 days earlier', c='a3')],
            [B('Saxagliptin vs placebo', c='a1'), B('Alogliptin vs placebo', c='a1')],
            [B('Add-on to standard care; other glucose-lowering drugs adjustable', c='note')],
            [B('Primary: MACE; non-inferiority', c='end')],
        ]),
        [('SAVOR design', 'Randomized, placebo-controlled; primary CV death, MI or ischaemic stroke'), ('SAVOR result', '7.3% vs 7.2%; HR 1.00 (0.89–1.12); NI p &lt; 0.001; superiority p = 0.99'),
         ('SAVOR HF', 'Hospitalization for HF 3.5% vs 2.8%; HR 1.27 (1.07–1.51)'), ('EXAMINE design', 'Double-blind NI; margin 1.3; primary CV death, non-fatal MI or non-fatal stroke'),
         ('EXAMINE result', '11.3% vs 11.8%; HR 0.96; upper bound of one-sided repeated CI 1.16')],
        forest('DPP-4 inhibitor CVOTs vs placebo', [('SAVOR: MACE', '7.3% vs 7.2%', 1.00, 0.89, 1.12, 1), ('SAVOR: HF hospitalization', '3.5% vs 2.8%', 1.27, 1.07, 1.51, 2), ('EXAMINE: MACE', 'upper bound 1.16', 0.96, None, 1.16, 1)],
            left='Favours drug', right='Favours placebo', lo=0.6, hi=1.8, ticks=[0.6, 0.8, 1.0, 1.3, 1.8], marks=[(1.3, 'margin 1.3')]),
        col('SAVOR: pancreatitis rates similar. EXAMINE: hypoglycaemia, cancer, pancreatitis and dialysis similar; HbA1c −0.36 points. The EXAMINE abstract reports only the upper bound of a one-sided repeated CI, so no lower limit is drawn.'),
        [('What “neutral” means.', 'Ruling out harm on MACE does not rule out other harms: SAVOR found more HF hospitalizations, a secondary finding that later shaped labels.'),
         ('Population choice.', 'EXAMINE enrolled recent ACS patients to accrue events quickly; SAVOR a broader high-risk group.')],
        ('glycaemic imbalance.', 'Investigators could adjust other drugs, so differences in glucose control were small, by design.'),
        levers('the DPP-4 CVOTs', 'Placebo-controlled safety.', [['Population', 'Broad vs recent ACS', 'Low risk', 'Event accrual.'], ['Margin', '1.3', '1.8', 'Rule out modest harm.'], ['Background', 'Adjustable', 'Fixed', 'Glycaemic equipoise.']]),
        proscons(['Large and blinded.', 'NI met.', 'Secondary HF signal found.'], ['Short median follow-up.', 'No benefit.', 'HF not primary.']),
        ['Scirica BM, Bhatt DL, Braunwald E, et al. Saxagliptin and cardiovascular outcomes in patients with type 2 diabetes mellitus. N Engl J Med 2013;369:1317–26. doi:10.1056/NEJMoa1307684',
         'White WB, Cannon CP, Heller SR, et al. Alogliptin after acute coronary syndrome in patients with type 2 diabetes. N Engl J Med 2013;369:1327–35. doi:10.1056/NEJMoa1305889'])

    tl_car = gantt('CAROLINA: a long active-controlled trial (calendar years)', [
        ('Screening', 'Nov 2010 – Dec 2012', 2010.83, 2012.95, 3, '6042 randomized'), ('Follow-up', 'to Aug 2018', 2010.83, 2018.6, 1, 'median 6.3 y'), ('Publication', 'JAMA 2019', 2019.7, 2019.7, 'n', '2019')],
        2010.5, 2020.2, [(2011, '2011'), (2013, '2013'), (2015, '2015'), (2017, '2017'), (2019, '2019')], note='Dates from the abstract.', label_w=230)
    c2 = chapter('carolina', 2, 'Active-controlled CVOT · Non-inferiority · Long follow-up',
        'CAROLINA · Linagliptin against a sulfonylurea',
        'Rosenstock J, Kahn SE, Johansen OE, et al. JAMA 2019;322:1155–66 · NCT01243424' + S('10.1001/jama.2019.13772', 31536101),
        [('Randomized', '6042', '607 sites, 43 countries'), ('MACE', '11.8% vs 12.0%', 'HR 0.98 (0.84–1.14)'), ('Margin', '1.3', '95.47% CI'),
         ('Hypoglycaemia', '10.6% vs 37.7%', 'HR 0.23'), ('Follow-up', '6.3 years', 'median')],
        schem('CAROLINA', [
            [B('Relatively early T2D, HbA1c 6.5–8.5%, elevated CV risk')],
            [B('Linagliptin 5 mg', 'n = 3023', c='a1'), B('Glimepiride 1–4 mg', 'n = 3010', c='a3')],
            [B('Glycaemic intensification encouraged with other drugs', c='note')],
            [B('Primary: 3-point MACE; non-inferiority (upper 95.47% CI < 1.3)', c='end')],
        ]),
        [('Design', 'Randomized, double-blind, active-controlled, non-inferiority'), ('Population', 'Mean age 64.0; HbA1c 7.2%; diabetes 6.3 years; 42% macrovascular disease'),
         ('Primary', 'CV death, non-fatal MI or non-fatal stroke'), ('Result', '356/3023 vs 362/3010; HR 0.98 (95.47% CI 0.84–1.14); NI p &lt; 0.001; superiority p = 0.76'),
         ('Safety', 'Hypoglycaemia 10.6% vs 37.7% (HR 0.23, 0.21–0.26); acute pancreatitis 0.5% vs 0.5%')],
        forest('CAROLINA: linagliptin vs glimepiride', [('MACE', '11.8% vs 12.0%', 0.98, 0.84, 1.14, 1), ('Hypoglycaemia (any)', '10.6% vs 37.7%', 0.23, 0.21, 0.26, 3)],
            left='Favours linagliptin', right='Favours glimepiride', lo=0.15, hi=1.6, ticks=[0.2, 0.5, 1.0, 1.3], marks=[(1.3, 'margin')]),
        col('Adverse events 93.4% vs 94.9%.'),
        [('Why an active comparator.', 'It answers the practical question: is the new drug safer than the old one it would replace? Here MACE was similar and hypoglycaemia far lower.'),
         ('Why the odd CI (95.47%).', 'α was adjusted for interim analyses, so the final confidence level is slightly wider than 95%.')],
        ('long and early-disease.', 'Relatively early diabetes keeps event rates lower, needing 6.3 years median follow-up.'),
        levers('CAROLINA', 'Active-controlled CVOT.', [['Comparator', 'Glimepiride', 'Placebo', 'Practical comparison.'], ['Duration', '6.3 y', '2–3 y', 'Events in lower-risk group.'], ['CI', '95.47%', '95%', 'Interim α spent.']]),
        proscons(['Head-to-head.', 'Long follow-up.', 'Hypoglycaemia difference.'], ['Long and costly.', 'No superiority.', 'Early-disease population.']),
        ['Rosenstock J, Kahn SE, Johansen OE, et al. Effect of linagliptin vs glimepiride on major adverse cardiovascular outcomes in patients with type 2 diabetes: the CAROLINA randomized clinical trial. JAMA 2019;322:1155–66. doi:10.1001/jama.2019.13772'], timeline=tl_car)

    c3 = chapter('empa-reg', 3, 'Placebo-controlled CVOT · Superiority found · Pooled doses',
        'EMPA-REG OUTCOME · A safety trial that showed benefit',
        'Zinman B, Wanner C, Lachin JM, et al. N Engl J Med 2015;373:2117–28 · NCT01131676' + S('10.1056/NEJMoa1504720', 26378978),
        [('Treated', '7020', 'median 3.1 y'), ('MACE', '10.5% vs 12.1%', 'HR 0.86 (0.74–0.99)'), ('CV death', '3.7% vs 5.9%', '38% RRR'),
         ('HF hospitalization', '2.7% vs 4.1%', '35% RRR'), ('All-cause death', '5.7% vs 8.3%', '32% RRR')],
        schem('EMPA-REG OUTCOME', [
            [B('T2D at high CV risk')],
            [B('Empagliflozin 10 mg', c='a1'), B('Empagliflozin 25 mg', c='a1'), B('Placebo', c='a2')],
            [B('Primary analysis: pooled empagliflozin vs placebo', c='key')],
            [B('Primary: 3-point MACE', c='end')],
        ]),
        [('Design', 'Randomized, placebo-controlled; two doses pooled for the primary analysis'), ('Population', '7020 treated, T2D at high CV risk'),
         ('Primary', 'CV death, non-fatal MI or non-fatal stroke'), ('Result', '490/4687 vs 282/2333; HR 0.86 (95.02% CI 0.74–0.99); superiority p = 0.04'),
         ('Components', 'No difference in MI or stroke; CV death, HF hospitalization and all-cause death lower')],
        bars('EMPA-REG OUTCOME: event rates', [('3-point MACE', [('Empagliflozin', 10.5, 1, None, ''), ('Placebo', 12.1, 2, None, '')]), ('CV death', [('Empagliflozin', 3.7, 1, None, ''), ('Placebo', 5.9, 2, None, '')]),
            ('HF hospitalization', [('Empagliflozin', 2.7, 1, None, ''), ('Placebo', 4.1, 2, None, '')]), ('All-cause death', [('Empagliflozin', 5.7, 1, None, ''), ('Placebo', 8.3, 2, None, '')])], xmax=14, step=2),
        col('Increased genital infections with empagliflozin; no increase in other adverse events. Key secondary outcome (MACE + unstable angina) not significant (p = 0.08).'),
        [('Why a safety trial can show benefit.', 'NI first, then hierarchical superiority testing; when the drug truly helps, the safety trial becomes an efficacy trial.'),
         ('Why pool doses.', 'Pooling maximized events for the primary comparison; dose-specific claims are weaker.')],
        ('benefit driven by CV death.', 'MI and stroke were unchanged, pointing to a mechanism beyond atherosclerosis (later linked to heart failure).'),
        levers('EMPA-REG', 'Safety trial with superiority hierarchy.', [['Doses', 'Pooled', 'Separate tests', 'More power.'], ['Testing', 'NI → superiority', 'NI only', 'Benefit claim possible.'], ['Population', 'High risk', 'Broad', 'Events.']]),
        proscons(['Mortality benefit.', 'Changed practice.', 'Hierarchical testing.'], ['Pooled doses.', 'MACE p = 0.04 only.', 'Single trial.']),
        ['Zinman B, Wanner C, Lachin JM, et al. Empagliflozin, cardiovascular outcomes, and mortality in type 2 diabetes. N Engl J Med 2015;373:2117–28. doi:10.1056/NEJMoa1504720'])

    c4 = chapter('leader', 4, 'Placebo-controlled CVOT · NI margin 1.3 · Superiority',
        'LEADER · Liraglutide: non-inferior and superior',
        'Marso SP, Daniels GH, Brown-Frandsen K, et al. N Engl J Med 2016;375:311–22 · NCT01179048' + S('10.1056/NEJMoa1603827', 27295427),
        [('Randomized', '9340', 'median 3.8 y'), ('MACE', '13.0% vs 14.9%', 'HR 0.87 (0.78–0.97)'), ('CV death', 'HR 0.78', '4.7% vs 6.0%'),
         ('All-cause death', 'HR 0.85', '8.2% vs 9.6%'), ('Margin', '1.30', 'upper 95% CI')],
        schem('LEADER', [
            [B('T2D, high CV risk')],
            [B('Liraglutide', 'n = 4668', c='a1'), B('Placebo', 'n = 4672', c='a2')],
            [B('NI (margin 1.30), then superiority', c='key')],
            [B('Primary: 3-point MACE', c='end')],
        ]),
        [('Design', 'Double-blind, placebo-controlled'), ('Primary hypothesis', 'Non-inferiority, margin 1.30 for the upper 95% CI'), ('Result', '608 (13.0%) vs 694 (14.9%); HR 0.87 (0.78–0.97); NI p &lt; 0.001, superiority p = 0.01'),
         ('Mortality', 'CV death 219 vs 278 (HR 0.78, 0.66–0.93); all-cause 381 vs 447 (HR 0.85, 0.74–0.97)'), ('Other', 'Non-fatal MI, stroke and HF hospitalization non-significantly lower')],
        forest('LEADER: liraglutide vs placebo', [('3-point MACE', '13.0% vs 14.9%', 0.87, 0.78, 0.97, 1), ('CV death', '4.7% vs 6.0%', 0.78, 0.66, 0.93, 1), ('All-cause death', '8.2% vs 9.6%', 0.85, 0.74, 0.97, 1)],
            left='Favours liraglutide', right='Favours placebo', lo=0.5, hi=1.5, ticks=[0.5, 0.75, 1.0, 1.3], marks=[(1.3, 'margin')]),
        col('GI events were the most common cause of discontinuation; pancreatitis non-significantly lower with liraglutide.'),
        [('The hierarchy in action.', 'NI was the primary hypothesis; superiority followed without extra α.'),
         ('Exploratory outcomes.', 'No multiplicity adjustment for exploratory outcomes; treat them as hypothesis-generating.')],
        ('GI discontinuation.', 'Treatment-policy analysis includes those who stopped drug, diluting effects.'),
        levers('LEADER', 'Safety → superiority.', [['Margin', '1.30', '1.8', 'Strict.'], ['Duration', '3.8 y', 'Shorter', 'Events.'], ['Hierarchy', 'NI → sup', 'Sup only', 'Safety first.']]),
        proscons(['Mortality benefit.', 'Large.', 'Clear hierarchy.'], ['Single trial.', 'GI discontinuation.', 'Exploratory outcomes unadjusted.']),
        ['Marso SP, Daniels GH, Brown-Frandsen K, et al. Liraglutide and cardiovascular outcomes in type 2 diabetes. N Engl J Med 2016;375:311–22. doi:10.1056/NEJMoa1603827'])

    c5 = chapter('fourier', 5, 'Efficacy outcome trial · Placebo on statin · Two dosing regimens',
        'FOURIER · From LDL reduction to fewer events',
        'Sabatine MS, Giugliano RP, Keech AC, et al. N Engl J Med 2017;376:1713–22 · NCT01764633' + S('10.1056/NEJMoa1615664', 28304224),
        [('Randomized', '27,564', 'ASCVD on statin, LDL ≥ 70'), ('LDL', '−59%', '92 → 30 mg/dL'), ('Primary', '9.8% vs 11.3%', 'HR 0.85 (0.79–0.92)'),
         ('Key secondary', '5.9% vs 7.4%', 'HR 0.80 (0.73–0.88)'), ('Follow-up', '2.2 years', 'median')],
        schem('FOURIER', [
            [B('ASCVD, LDL ≥ 70 mg/dL on statin')],
            [B('Evolocumab 140 mg Q2W or 420 mg monthly', c='a1'), B('Matching placebo', c='a2')],
            [B('Primary: CV death, MI, stroke, UA hospitalization or coronary revascularization', c='end')],
        ]),
        [('Design', 'Randomized, double-blind, placebo-controlled efficacy outcome trial'), ('Population', '27,564 with ASCVD on statin'),
         ('Primary', '5-point composite'), ('Key secondary', 'CV death, MI or stroke'), ('Result', '1344 vs 1563; HR 0.85 (0.79–0.92); key secondary HR 0.80 (0.73–0.88)')],
        forest('FOURIER: evolocumab vs placebo', [('Primary (5-point)', '9.8% vs 11.3%', 0.85, 0.79, 0.92, 1), ('Key secondary (3-point)', '5.9% vs 7.4%', 0.80, 0.73, 0.88, 1)], left='Favours evolocumab', right='Favours placebo', lo=0.6, hi=1.2, ticks=[0.6, 0.8, 1.0, 1.2]),
        col('No significant difference in adverse events, including new-onset diabetes and neurocognitive events; injection-site reactions 2.1% vs 1.6%.'),
        [('Why include an efficacy outcome trial here.', 'For drugs approved on a surrogate (LDL), an outcome trial converts a biomarker effect into clinical benefit and long-term safety reassurance.'),
         ('Consistent across LDL.', 'Benefit held in the lowest baseline-LDL quartile (median 74 mg/dL).')],
        ('short follow-up.', 'Median 2.2 years; lipid benefits typically grow with time.'),
        levers('FOURIER', 'Outcome trial on a surrogate-approved drug.', [['Hypothesis', 'Superiority', 'NI', 'Benefit claim.'], ['Regimens', 'Two allowed', 'One', 'Practicality.'], ['Duration', '2.2 y', 'Longer', 'Early stop by events.']]),
        proscons(['Large.', 'Clear benefit.', 'Safety reassurance.'], ['Short.', 'No mortality effect shown.', 'Cost.']),
        ['Sabatine MS, Giugliano RP, Keech AC, et al. Evolocumab and clinical outcomes in patients with cardiovascular disease. N Engl J Med 2017;376:1713–22. doi:10.1056/NEJMoa1615664'])

    c6 = chapter('precision', 6, 'Active-controlled safety · Three arms · Non-inferiority · Post-marketing',
        'PRECISION · Celecoxib against two NSAIDs',
        'Nissen SE, Yeomans ND, Solomon DH, et al. N Engl J Med 2016;375:2519–29 · NCT00346216' + S('10.1056/NEJMoa1611593', 27959716),
        [('Randomized', '24,081', 'OA or RA, increased CV risk'), ('vs naproxen', 'HR 0.93', '0.76–1.13'), ('vs ibuprofen', 'HR 0.85', '0.70–1.04'),
         ('Stopped drug', '68.8%', '27.4% stopped follow-up'), ('Follow-up', '34.1 months', 'mean')],
        schem('PRECISION', [
            [B('OA or RA needing NSAIDs, increased CV risk')],
            [B('Celecoxib (mean 209 mg/d)', c='a1'), B('Naproxen (852 mg/d)', c='a3'), B('Ibuprofen (2045 mg/d)', c='a3')],
            [B('NI: HR ≤ 1.12 and upper 97.5% limit ≤ 1.33 (ITT), ≤ 1.40 (on-treatment)', c='key')],
            [B('Primary: CV death (incl. haemorrhagic), non-fatal MI or non-fatal stroke', c='end')],
        ]),
        [('Design', 'Randomized, active-controlled non-inferiority; GI and renal outcomes adjudicated'), ('NI criteria', 'HR ≤ 1.12 and upper 97.5% limit ≤ 1.33 (ITT) / ≤ 1.40 (on-treatment)'),
         ('Result (ITT)', '2.3%, 2.5%, 2.7%; NI p &lt; 0.001 for both comparisons'), ('Result (on-treatment)', 'HR 0.90 vs naproxen; 0.81 vs ibuprofen'), ('Other', 'GI events lower vs both; renal events lower vs ibuprofen')],
        forest('PRECISION: celecoxib vs comparators (ITT)', [('vs naproxen', '2.3% vs 2.5%', 0.93, 0.76, 1.13, 1), ('vs ibuprofen', '2.3% vs 2.7%', 0.85, 0.70, 1.04, 1)], left='Favours celecoxib', right='Favours comparator', lo=0.6, hi=1.5, ticks=[0.6, 0.8, 1.0, 1.33], marks=[(1.33, 'ITT limit')]),
        col('GI events significantly lower with celecoxib than naproxen (p = 0.01) or ibuprofen (p = 0.002); renal events lower vs ibuprofen (p = 0.004) but not naproxen (p = 0.19).'),
        [('Why NI is fragile with poor adherence.', 'When 69% stop study drug, arms become similar and NI is easier to show; on-treatment analyses help but are not randomized comparisons.'),
         ('Dose matters.', 'Celecoxib was used at moderate doses; conclusions apply to those doses.')],
        ('discontinuation.', '68.8% stopped drug and 27.4% stopped follow-up.'),
        levers('PRECISION', 'Active-controlled NI safety.', [['Comparators', 'Two NSAIDs', 'Placebo', 'Real choice; placebo unethical.'], ['NI rule', 'Point + limit', 'Limit only', 'Stricter.'], ['Analyses', 'ITT + on-treatment', 'ITT only', 'Both views.']]),
        proscons(['Three-arm head-to-head.', 'Large.', 'GI/renal data.'], ['High discontinuation.', 'Moderate celecoxib dose.', 'NI biased toward similarity.']),
        ['Nissen SE, Yeomans ND, Solomon DH, et al. Cardiovascular safety of celecoxib, naproxen, or ibuprofen for arthritis. N Engl J Med 2016;375:2519–29. doi:10.1056/NEJMoa1611593'])

    c7 = chapter('cares', 7, 'Active-controlled safety · NI met · Mortality signal · Regulatory action',
        'CARES · Non-inferior on MACE, worse on death',
        'White WB, Saag KG, Becker MA, et al. N Engl J Med 2018;378:1200–10 · NCT01101035' + S('10.1056/NEJMoa1710895', 29527974),
        [('Randomized', '6190', 'gout + CVD'), ('MACE', 'HR 1.03', 'upper 98.5% one-sided 1.23'), ('All-cause death', 'HR 1.22', '1.01–1.47'),
         ('CV death', 'HR 1.34', '1.03–1.73'), ('Discontinued', '56.6%', 'regimen; 45.0% follow-up')],
        schem('CARES', [
            [B('Gout with major CV disease; stratified by kidney function')],
            [B('Febuxostat', c='a1'), B('Allopurinol', c='a3')],
            [B('NI margin 1.3 on MACE', c='key')],
            [B('Primary: CV death, non-fatal MI, non-fatal stroke or UA with urgent revascularization', c='end')],
        ]),
        [('Design', 'Multicentre, double-blind, non-inferiority; margin 1.3'), ('Result', '10.8% vs 10.4%; HR 1.03; upper one-sided 98.5% limit 1.23; NI p = 0.002'),
         ('Mortality', 'All-cause HR 1.22 (1.01–1.47); CV death HR 1.34 (1.03–1.73)'), ('Follow-up', 'Median 32 months (max 85)'), ('Regulatory', 'FDA Drug Safety Communication, 21 Feb 2019: Boxed Warning for increased risk of death')],
        forest('CARES: febuxostat vs allopurinol', [('MACE', 'upper limit 1.23', 1.03, None, 1.23, 1), ('All-cause death', '', 1.22, 1.01, 1.47, 2), ('CV death', '', 1.34, 1.03, 1.73, 2)],
            left='Favours febuxostat', right='Favours allopurinol', lo=0.7, hi=2.0, ticks=[0.8, 1.0, 1.3, 1.8], marks=[(1.3, 'margin')]),
        col('Results were similar in on-treatment analyses. The MACE row shows the one-sided 98.5% upper limit only, as reported.'),
        [('NI on the primary is not the whole story.', 'A secondary mortality signal led to a Boxed Warning despite the primary NI result.'),
         ('Discontinuation again.', 'With 45% lost to follow-up, interpretation of both NI and mortality is uncertain.')],
        ('missing data.', 'Heavy discontinuation of drug and follow-up.'),
        levers('CARES', 'Active-controlled safety trial.', [['Comparator', 'Allopurinol', 'Placebo', 'Real alternative.'], ['Margin', '1.3', 'Wider', 'Strict.'], ['Secondaries', 'Mortality', 'MACE only', 'Signal found.']]),
        proscons(['Answered the regulatory question.', 'Found a mortality signal.', 'Head-to-head.'], ['Major dropout.', 'Signal is secondary.', 'Mechanism unclear.']),
        ['White WB, Saag KG, Becker MA, et al. Cardiovascular safety of febuxostat or allopurinol in patients with gout. N Engl J Med 2018;378:1200–10. doi:10.1056/NEJMoa1710895', 'FDA Drug Safety Communication, 21 February 2019 (febuxostat Boxed Warning).'])

    c8 = chapter('traverse', 8, 'Placebo-controlled safety · NI margin 1.5 · Topical gel',
        'TRAVERSE · Testosterone and MACE',
        'Lincoff AM, Bhasin S, Flevaris P, et al. N Engl J Med 2023;389:107–17 · NCT03518034' + S('10.1056/NEJMoa2215025', 37326322),
        [('Enrolled', '5246', 'men 45–80, hypogonadism'), ('MACE', '7.0% vs 7.3%', 'HR 0.96 (0.78–1.17)'), ('Margin', '1.5', 'upper 95% CI'),
         ('Treatment', '21.7 months', 'mean'), ('Follow-up', '33.0 months', 'mean')],
        schem('TRAVERSE', [
            [B('Men 45–80, CVD or high risk, symptoms + 2 testosterone levels < 300 ng/dL')],
            [B('1.62% testosterone gel daily', 'titrated to 350–750 ng/dL', c='a1'), B('Placebo gel', c='a2')],
            [B('Primary: 3-point MACE; NI margin 1.5', c='end')],
        ]),
        [('Design', 'Multicentre, randomized, double-blind, placebo-controlled non-inferiority'), ('Margin', 'Upper 95% limit &lt; 1.5 (patients receiving ≥ 1 dose)'),
         ('Result', '182 (7.0%) vs 190 (7.3%); HR 0.96 (0.78–1.17); NI p &lt; 0.001'), ('Sensitivity', 'Censoring at various times after discontinuation gave similar results'), ('Safety', 'More AF, acute kidney injury and pulmonary embolism with testosterone')],
        forest('TRAVERSE: testosterone vs placebo', [('3-point MACE', '7.0% vs 7.3%', 0.96, 0.78, 1.17, 1)], left='Favours testosterone', right='Favours placebo', lo=0.6, hi=1.7, ticks=[0.6, 0.8, 1.0, 1.5], marks=[(1.5, 'margin 1.5')]),
        col('Higher incidence of atrial fibrillation, acute kidney injury and pulmonary embolism in the testosterone group.'),
        [('Why margin 1.5.', 'A wider margin than diabetes CVOTs made the trial feasible; it rules out a 50% increase, not a 30% one.'),
         ('Sensitivity to discontinuation.', 'Censoring analyses addressed off-treatment dilution.')],
        ('wider margin.', 'A modest increase in MACE (up to about 17% by the CI) is not excluded.'),
        levers('TRAVERSE', 'Safety trial for a symptomatic therapy.', [['Margin', '1.5', '1.3', 'Feasibility.'], ['Control', 'Placebo gel', 'Active', 'Clean comparison.'], ['Dose', 'Titrated to level', 'Fixed', 'Physiological.']]),
        proscons(['Large, blinded.', 'Sensitivity analyses.', 'Answers a long debate.'], ['Wider margin.', 'Adherence.', 'Other safety signals.']),
        ['Lincoff AM, Bhasin S, Flevaris P, et al. Cardiovascular safety of testosterone-replacement therapy. N Engl J Med 2023;389:107–17. doi:10.1056/NEJMoa2215025'])

    foc = QA_CSS + infocus('infocus', 'CV safety trials', 'CV outcome trials: rule out harm first',
        'A <b>CV safety trial</b> is a non-inferiority trial on MACE with a pre-specified margin, often followed by a superiority test. The FDA 2008 guidance created the diabetes CVOT era; the March 2020 draft replaced it with a broader safety approach.',
        ('Patterns in this volume', ['Pattern', 'Example', 'Finding'],
         [['Placebo NI', 'SAVOR, EXAMINE', 'Neutral; HF signal'], ['Active NI', 'CAROLINA', 'NI; less hypoglycaemia'], ['NI → superiority', 'EMPA-REG, LEADER', 'Benefit'],
          ['Efficacy outcome', 'FOURIER', 'Benefit'], ['Active, post-marketing', 'PRECISION, CARES', 'NI; CARES mortality signal'], ['Wider margin', 'TRAVERSE', 'NI at 1.5']]),
        ('Key points', [('Margin.', '1.3 typical; 1.8 pre-approval in 2008.'), ('Events.', 'Drive size.'), ('Adherence.', 'Bias toward similarity.'), ('Secondaries.', 'Can change labels.')]),
        ('Worked example (calculator defaults)', ['Margin 1.3, true HR 1.0, α 0.025, 90% power: 611 events; about 20,367 patient-years at 3%/year.']),
        [('SAVOR', 'HR 1.00; HF 1.27.'), ('EXAMINE', 'HR 0.96; bound 1.16.'), ('CAROLINA', 'HR 0.98.'), ('EMPA-REG', 'HR 0.86.'), ('LEADER', 'HR 0.87.'), ('FOURIER', 'HR 0.85.'), ('PRECISION', '0.93 / 0.85.'), ('CARES', 'MACE 1.03; death 1.22.'), ('TRAVERSE', 'HR 0.96.')],
        ['Rules out clinically important harm', 'Can reveal benefit', 'Regulatory clarity'], ['Very large', 'Adherence dilutes NI', 'Secondary signals hard to interpret'],
        [('NI first.', 'Upper limit below margin.'), ('Superiority next.', 'Hierarchical.'), ('Events.', 'Not patients.'), ('Comparator.', 'Placebo or the drug replaced.'), ('Watch secondaries.', 'HF, mortality.')],
        [('What did the 2008 guidance require?', 'Rule out HR 1.8 pre-approval and 1.3 overall.'), ('Why does poor adherence favour NI?', 'Arms become alike.'),
         ('How did EMPA-REG claim benefit?', 'NI then superiority by hierarchy.'), ('What changed febuxostat’s label?', 'A mortality signal in CARES.'), ('Why did TRAVERSE use 1.5?', 'Feasibility; rules out a 50% increase.')],
        ['FDA. Diabetes Mellitus — Evaluating Cardiovascular Risk in New Antidiabetic Therapies to Treat Type 2 Diabetes. December 2008 (withdrawn 2020).', 'FDA. Type 2 Diabetes Mellitus: Evaluating the Safety of New Drugs for Improving Glycemic Control. Draft guidance, March 2020.', 'FDA Drug Safety Communication on febuxostat, 21 February 2019.'])

    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Nine safety and outcome trials side by side</h2><div style="margin-top:16px"></div>'
    comp += table(['', 'SAVOR', 'EXAMINE', 'CAROLINA', 'EMPA-REG', 'LEADER', 'FOURIER', 'PRECISION', 'CARES', 'TRAVERSE'], [
        ['Control', 'Placebo', 'Placebo', 'Glimepiride', 'Placebo', 'Placebo', 'Placebo', 'Naproxen, ibuprofen', 'Allopurinol', 'Placebo'],
        ['n', '16,492', '5380', '6042', '7020', '9340', '27,564', '24,081', '6190', '5246'],
        ['Primary HR', '1.00', '0.96', '0.98', '0.86', '0.87', '0.85', '0.93 / 0.85', '1.03', '0.96'],
        ['Margin', 'Not in abstract', '1.3', '1.3', 'Not in abstract', '1.30', 'Superiority', '1.12 / 1.33', '1.3', '1.5'],
        ['Conclusion', 'NI', 'NI', 'NI', 'Superior', 'Superior', 'Superior', 'NI', 'NI; ↑ death', 'NI']])
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'SAVOR', 'EXAMINE', 'CAROLINA', 'EMPA-REG', 'LEADER', 'FOURIER', 'PRECISION', 'CARES', 'TRAVERSE'], [
        ['Control (placebo)', 'Placebo', 'Placebo', '!Active', 'Placebo', 'Placebo', 'Placebo', '!Active ×2', '!Active', 'Placebo'],
        ['Margin (1.3)', '–', '1.3', '1.3', '–', '1.3', '!None', '!1.33', '1.3', '!1.5'],
        ['Population (high risk)', 'Broad', '!Recent ACS', '!Early T2D', 'High', 'High', 'ASCVD', 'Arthritis', 'Gout + CVD', 'Hypogonadism']])
    comp += '<h3>Choosing a safety-trial design · a short guide</h3>' + steplist([('Theoretical CV risk, no comparator in use?', 'Placebo NI (Chapters 1, 8).'), ('A drug it would replace?', 'Active NI (Chapters 2, 6, 7).'),
        ('Plausible benefit?', 'Plan NI → superiority (Chapters 3–4).'), ('Approved on surrogate?', 'Efficacy outcome trial (Chapter 5).'), ('Long trial?', 'Plan for discontinuation and on-treatment analyses (Chapters 6–8).')]) + '</section>\n'

    body = primer + '</section>\n' + foc + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c1 + c2 + c3 + c4 + c5 + c6 + c7 + c8 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'Ruling out harm'), ('calculator', 'TOOL', 'Calculator', 'Events for a margin'), ('infocus', 'IN FOCUS', 'CV safety trials', 'Six patterns'),
           ('savor-examine', 'CHAPTER 1', 'SAVOR and EXAMINE', 'Placebo NI'), ('carolina', 'CHAPTER 2', 'CAROLINA', 'Active NI'), ('empa-reg', 'CHAPTER 3', 'EMPA-REG', 'Benefit found'),
           ('leader', 'CHAPTER 4', 'LEADER', 'NI → superiority'), ('fourier', 'CHAPTER 5', 'FOURIER', 'Efficacy outcome'), ('precision', 'CHAPTER 6', 'PRECISION', 'Three-arm NI'),
           ('cares', 'CHAPTER 7', 'CARES', 'Mortality signal'), ('traverse', 'CHAPTER 8', 'TRAVERSE', 'Margin 1.5'), ('compare', 'PART THREE', 'Across the volume', 'Variability and a guide')]
    return page(10, 'CV outcome and safety trials', 'VOLUME 10 OF 16 · SAFETY OUTCOMES', 'Cardiovascular Outcome and Safety Trials',
                'Nine trials that set out to rule out harm: neutral results, a heart-failure signal, benefit found by hierarchy, an efficacy outcome trial, active-controlled post-marketing trials and a wider margin.',
                [('s1', 'Test drug'), ('s3', 'Active comparator'), ('s2', 'Placebo / harm signal')], toc, body, tool_js, ready)
