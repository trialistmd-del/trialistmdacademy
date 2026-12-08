import sys; sys.path.insert(0, './lib'); sys.path.insert(0, './vols')
from tmd_no import *
from infocus import infocus, QA_CSS

def build(ready):
    S = lambda doi, pmid: f' · doi:{doi} · PMID {pmid}'
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>Who else will take the drug, and what else will they take?</h2>\n  <div style="margin-top:16px"></div>' + col(
        'Pivotal trials exclude many of the people who will receive a drug: those with kidney or liver disease, those on interacting medicines, those who take tablets with food. <b>Clinical pharmacology studies</b> fill these gaps with small, focused PK studies, usually single doses, that measure how much exposure (AUC, C<sub>max</sub>) changes and whether the dose must change.',
        'The main types are: <b>renal impairment</b> (parallel groups by creatinine clearance or eGFR, often including dialysis), <b>hepatic impairment</b> (Child–Pugh classes A, B, C), <b>drug–drug interaction (DDI)</b> (usually crossover with a strong index inhibitor or inducer), <b>food effect</b> (fed vs fasted crossover) and, for biologics, <b>cytokine-mediated interactions</b> in patients. A "reduced" design studies only the worst group first and expands only if exposure changes.',
        'The read-out is a geometric mean ratio (GMR) with a 90% confidence interval. If the 90% CI lies within 80–125%, there is "no clinically relevant change"; otherwise the size of the change, the drug\'s therapeutic window and the exposure–response relation decide the label.')
    primer += schem('The four classic clinical pharmacology designs', [
        [B('Renal impairment', 'parallel: normal, mild, moderate, severe, ± ESRD', 'single dose', c='a1'), B('Hepatic impairment', 'parallel: normal vs Child–Pugh A/B/C', 'often B first (reduced design)', c='a1')],
        [B('DDI', 'crossover: victim alone vs with inhibitor or inducer', c='a2'), B('Food effect', 'crossover: fasted vs high-fat meal or meal timing', c='a3')],
        [B('Read-out', 'GMR (90% CI) for AUC and Cmax; 80–125% = no relevant change', c='end')],
    ])
    primer += '<h3>The arithmetic: classifying kidneys and reading a ratio</h3>' + col(
        'Cockcroft–Gault creatinine clearance (mL/min) = (140 − age) × weight (kg) ÷ (72 × serum creatinine, mg/dL), × 0.85 for women. FDA bands used in dabigatran (Chapter 1): normal > 80, mild > 50–80, moderate > 30–50, severe ≤ 30 mL/min. A 70-year-old 70 kg man with creatinine 1.2 mg/dL has 56.7 mL/min: mild impairment.',
        'If exposure rises by an AUC ratio R and the exposure–response relation is flat enough, the dose that matches normal exposure is the usual dose ÷ R. Dabigatran in severe renal impairment (R = 6.3) shows why: 150 mg would give the exposure of about 945 mg in a healthy person; matching would need about 24 mg, so the label changes dose or interval, or says do not use.')
    primer += '''
  <form class="calc tool" id="t4" onsubmit="return false" aria-label="Clinical pharmacology dose adjustment">
    <p class="cgroup">1 · Renal function (Cockcroft–Gault)</p>
    <div><label for="t4-age">Age (years)</label><input id="t4-age" type="number" min="18" max="100" value="70"></div>
    <div><label for="t4-wt">Weight (kg)</label><input id="t4-wt" type="number" min="30" max="200" value="70"></div>
    <div><label for="t4-cr">Serum creatinine (mg/dL)</label><input id="t4-cr" type="number" min="0.2" max="15" step="0.1" value="1.2"></div>
    <div><label for="t4-sex">Sex</label><select id="t4-sex"><option value="m" selected>Male</option><option value="f">Female</option></select></div>
    <div class="out full" id="t4-o1" aria-live="polite"></div>
    <p class="cgroup">2 · Exposure change and equivalent dose</p>
    <div><label for="t4-r">AUC ratio (impaired or with interacting drug ÷ reference)</label><input id="t4-r" type="number" min="0.01" step="0.1" value="3.2"></div>
    <div><label for="t4-lo">Lower 90% CI of ratio</label><input id="t4-lo" type="number" min="0.01" step="0.01" value="2.6"></div>
    <div><label for="t4-hi">Upper 90% CI of ratio</label><input id="t4-hi" type="number" min="0.01" step="0.01" value="3.9"></div>
    <div><label for="t4-d">Usual dose (mg)</label><input id="t4-d" type="number" min="0" step="any" value="150"></div>
    <div class="out full" id="t4-o2" aria-live="polite"></div>
  </form>
  <p class="fnote">Cockcroft–Gault as above; bands: normal > 80, mild > 50–80, moderate > 30–50, severe ≤ 30 mL/min. Part 2 assumes linear PK and that matching exposure is the goal; real labels also weigh the therapeutic window, Cmax and practicality. Default ratio 3.2 is the dabigatran moderate-renal AUC ratio; the CI values are illustrative.</p>'''
    primer += '<h3>Planning a clinical pharmacology study, step by step</h3>' + steplist([
        ('Know the elimination route.', 'Mass balance and in-vitro data show whether kidneys, liver, CYP enzymes or transporters matter.'),
        ('Pick the design.', 'Full or reduced renal study; hepatic by Child–Pugh; DDI with an index perpetrator; food effect with a standard meal.'),
        ('Size it for a ratio.', 'Usually 6–12 per group; crossover where possible to remove between-person variability.'),
        ('Pre-specify no-effect bounds.', 'Default 80–125% for the 90% CI of the GMR, or wider bounds justified by exposure–response.'),
        ('Translate into the label.', 'Dose reduction, interval change, contraindication, or instructions about food.'),
    ])
    tool_js = r'''
  (function(){ if(!$('t4')) return;
    function run(){
      var a=num('t4-age'), w=num('t4-wt'), cr=num('t4-cr'), s=$('t4-sex').value, o1=$('t4-o1');
      if(a>0&&w>0&&cr>0){ var c=(140-a)*w/(72*cr)*(s==='f'?0.85:1); var band=c>80?'Normal (> 80)':c>50?'Mild (> 50–80)':c>30?'Moderate (> 30–50)':'Severe (≤ 30)';
        o1.innerHTML='<div><b>'+f(c,1)+' mL/min</b><span>creatinine clearance</span></div><div><b>'+band+'</b><span>renal band</span></div>'; } else o1.innerHTML='<p>Enter age, weight and creatinine.</p>';
      var r=num('t4-r'), lo=num('t4-lo'), hi=num('t4-hi'), d=num('t4-d'), o2=$('t4-o2');
      if(r>0&&lo>0&&hi>=lo&&d>=0){ var inb=(lo>=0.8&&hi<=1.25);
        o2.innerHTML='<div><b>'+(inb?'Within 80–125%':'Outside 80–125%')+'</b><span>90% CI '+f(lo*100,0)+'–'+f(hi*100,0)+'%</span></div><div><b>'+f(d*r,0)+' mg</b><span>exposure equivalent of the usual dose in a normal subject</span></div><div><b>'+f(d/r,1)+' mg</b><span>dose matching normal exposure (usual ÷ ratio)</span></div>'; }
      else o2.innerHTML='<p>Enter a ratio, a CI with lower ≤ upper, and a dose.</p>';
    }
    bindTool('t4', run);
  })();
'''

    c1 = chapter('dabi-renal', 1, 'Renal impairment · Full parallel-group design · Single dose',
        'Dabigatran in renal impairment · A full renal design',
        'Stangier J, Rathgen K, Stähle H, Mazur D. Clin Pharmacokinet 2010;49:259–68' + S('10.2165/11318170-000000000-00000', 20214409),
        [('Groups', '5', 'normal, mild, moderate, severe, ESRD'), ('Enrolled', '35', '23 impaired, 6 ESRD, 6 healthy'), ('AUC ratio', '1.5 · 3.2 · 6.3', 'mild · moderate · severe'),
         ('Half-life, severe', '28 vs 14 h', 'doubled'), ('Haemodialysis', '62–68%', 'of the dose removed')],
        schem('Dabigatran renal study: open-label, parallel groups', [
            [B('Single oral dose of dabigatran etexilate')],
            [B('Healthy', 'CrCl > 80 · n = 6', c='a1'), B('Mild', '> 50–80', c='a2'), B('Moderate', '> 30–50', c='a2'), B('Severe', '≤ 30', c='a2'), B('ESRD on dialysis', 'n = 6 · 50 mg', c='a3')],
            [B('150 mg for healthy and renal-impairment groups (23 impaired in total)', c='note')],
            [B('PK and PD (aPTT, ECT) up to 96 h', c='end')],
        ]),
        [('Design', 'Open-label, parallel-group, single-centre, single dose'),
         ('Groups', 'Mild (CrCl > 50 to ≤ 80), moderate (> 30 to ≤ 50), severe (≤ 30 mL/min) renal impairment (23 in total), 6 ESRD on haemodialysis, 6 healthy'),
         ('Dose', '150 mg (renal impairment and healthy); 50 mg (ESRD)'),
         ('Sampling', 'Blood and urine to 96 h; aPTT and ecarin clotting time'),
         ('Result', 'AUC 1.5-, 3.2- and 6.3-fold higher in mild, moderate and severe impairment; Cmax changed modestly; tmax unchanged; ESRD dose-normalized AUC about twice control; dialysis removed 62–68%')],
        bars('Dabigatran exposure relative to healthy subjects (AUC ratio)', [(None, [
            ('Mild (CrCl > 50–80)', 1.5, 1, None, '×'), ('Moderate (> 30–50)', 3.2, 3, None, '×'), ('Severe (≤ 30)', 6.3, 2, None, '×'), ('ESRD (dose-normalized)', 2, 2, None, 'approximately ×2')])],
            xmax=7, unit='×', step=1, label_w=220, note='Ratios from the abstract. ESRD received 50 mg, so its AUC is dose-normalized; dialysis removed 62–68% of the dose.'),
        col('Dabigatran etexilate was well tolerated in all groups. Anticoagulant effect (aPTT and ECT AUC) rose in line with exposure, so the PK change translates directly into more anticoagulation.'),
        [('Why a full design.', 'Dabigatran is mainly cleared by the kidneys, so a graded study across all bands was needed to describe the exposure–renal function relation and set dose rules.'),
         ('Why PD alongside PK.', 'Measuring clotting times showed the extra exposure was pharmacologically active, which supports dose or interval reduction.')],
        ('single dose, small groups.', 'Six to eight per band and a single dose; steady-state accumulation in severe impairment is inferred from the doubled half-life.'),
        levers('the dabigatran renal study', 'A renally cleared drug gets the full design.', [
            ['Design', 'Full (all bands + ESRD)', 'Reduced (severe only first)', 'Complete relation, more participants.'],
            ['Dose in ESRD', '50 mg', '150 mg', 'Safer; requires dose normalization.'],
            ['PD', 'aPTT and ECT', 'PK only', 'Links exposure to effect.'],
        ]),
        proscons(['Graded effect across bands.', 'Dialysis clearance measured.', 'PD confirms relevance.'],
                 ['Single dose.', 'Small groups.', 'Single centre.']),
        ['Stangier J, Rathgen K, Stähle H, Mazur D. Influence of renal impairment on the pharmacokinetics and pharmacodynamics of oral dabigatran etexilate: an open-label, parallel-group, single-centre study. Clin Pharmacokinet 2010;49:259–68. doi:10.2165/11318170-000000000-00000'],
        heff='Results', hsaf='Safety and pharmacodynamics')

    c2 = chapter('dabi-hepatic', 2, 'Hepatic impairment · Reduced design (Child–Pugh B) · Single dose',
        'Dabigatran in hepatic impairment · One class may be enough',
        'Stangier J, Stähle H, Rathgen K, et al. J Clin Pharmacol 2008;48:1411–9' + S('10.1177/0091270008324179', 18827075),
        [('Groups', '2', 'Child–Pugh B vs healthy'), ('n', '12 + 12', 'parallel'), ('Dose', '150 mg', 'single oral'),
         ('AUC', 'Comparable', 'between groups'), ('Dose adjustment', 'None', 'needed in moderate impairment')],
        schem('Dabigatran hepatic study: reduced parallel design', [
            [B('Single oral dose dabigatran etexilate 150 mg')],
            [B('Healthy volunteers', 'n = 12', c='a1'), B('Moderate hepatic impairment (Child–Pugh B)', 'n = 12', c='a2')],
            [B('PK (AUC, t½, CLR, BIBR1087 conversion, glucuronidation) and PD (aPTT, ECT, TT)', c='end')],
        ]),
        [('Design', 'Open, parallel-group, single dose'), ('Groups', 'Healthy volunteers (n = 12) and Child–Pugh B hepatic impairment (n = 12)'),
         ('Dose', 'Dabigatran etexilate 150 mg'), ('Endpoints', 'AUC, terminal half-life, renal clearance, prodrug conversion, glucuronidation; aPTT, ECT, thrombin time'),
         ('Result', 'AUC, half-life and renal clearance comparable; slower conversion of the intermediate BIBR1087 but total exposure similar; PD relations identical')],
        col('Total dabigatran exposure was comparable between groups. Conversion of the intermediate BIBR1087 to dabigatran was slower in hepatic impairment, showing the liver takes part in prodrug activation, but not enough to change total exposure. Glucuronidation was unchanged.'),
        col('Moderate hepatic impairment did not affect the safety profile; the authors concluded that no dose adjustment is needed in Child–Pugh B.'),
        [('Why a reduced design.', 'When the liver plays a minor role in elimination, studying the moderate class first can show "no effect" and spare patients with mild and severe disease from study.'),
         ('Why look at the intermediate.', 'For a prodrug, the liver may activate as well as clear the drug; measuring BIBR1087 showed which step was slowed.')],
        ('one class only.', 'Severe hepatic impairment (Child–Pugh C) was not studied, so the label cannot claim safety there.'),
        levers('the dabigatran hepatic study', 'The reduced design is efficient when the liver is a minor route.', [
            ['Classes', 'Child–Pugh B only', 'A, B and C', 'Fewer patients; no data in C.'],
            ['Controls', 'Healthy, matched', 'None', 'Direct comparison.'],
            ['Analytes', 'Parent, intermediate, glucuronides', 'Parent only', 'Explains the mechanism.'],
        ]),
        proscons(['Efficient: 24 participants.', 'Mechanism explained (prodrug conversion).', 'PD confirms no relevant change.'],
                 ['No Child–Pugh C data.', 'Single dose.', 'Small groups.']),
        ['Stangier J, Stähle H, Rathgen K, et al. Pharmacokinetics and pharmacodynamics of dabigatran etexilate, an oral direct thrombin inhibitor, are not affected by moderate hepatic impairment. J Clin Pharmacol 2008;48:1411–9. doi:10.1177/0091270008324179'],
        heff='Results', hsaf='Safety')

    c3 = chapter('gem-ceri', 3, 'DDI · Randomized double-blind crossover · Healthy volunteers',
        'Gemfibrozil and cerivastatin · An inhibitor study quantifies the worst case',
        'Backman JT, Kyrklund C, Neuvonen M, Neuvonen PJ. Clin Pharmacol Ther 2002;72:685–91' + S('10.1067/mcp.2002.128469', 12496749),
        [('Volunteers', '10', 'healthy'), ('Cerivastatin AUC', '559%', 'of placebo phase (range 138–995%)'), ('Cmax', '307%', 'range 138–809%'),
         ('Metabolite M-23', '22%', 'AUC, CYP2C8 pathway blocked'), ('Design', 'Crossover', 'double-blind, placebo')],
        schem('Gemfibrozil–cerivastatin: two-phase crossover', [
            [B('10 healthy volunteers, randomized order')],
            [B('Phase A', 'gemfibrozil 600 mg twice daily × 3 days', c='a2'), B('Phase B (crossover)', 'placebo twice daily × 3 days', c='a1')],
            [B('Day 3 of each phase: cerivastatin 0.3 mg single dose', c='key')],
            [B('Plasma cerivastatin, lactone, M-1, M-23 to 24 h', c='end')],
        ]),
        [('Design', 'Randomized, double-blind, placebo-controlled crossover'), ('Population', '10 healthy volunteers'),
         ('Perpetrator', 'Gemfibrozil 600 mg or placebo twice daily for 3 days'), ('Victim', 'Cerivastatin 0.3 mg single dose on day 3'),
         ('Result', 'Cerivastatin AUC 559% and Cmax 307% of placebo; lactone AUC 440%; M-1 435%; M-23 22%')],
        bars('Gemfibrozil effect on cerivastatin and metabolites (% of placebo phase)', [(None, [
            ('Cerivastatin AUC', 559, 2, None, 'range 138–995%'), ('Cerivastatin Cmax', 307, 2, None, 'range 138–809%'), ('Cerivastatin lactone AUC', 440, 2, None, ''),
            ('Metabolite M-1 AUC', 435, 2, None, ''), ('Metabolite M-23 AUC', 22, 1, None, 'CYP2C8-dependent')])],
            xmax=600, unit='%', step=100, label_w=210, note='100% = no change. Values from the abstract.'),
        col('The study used a single low statin dose and reports no adverse events of concern; its point is mechanistic. The authors link the raised exposure to the high incidence of myopathy seen with the combination.'),
        [('Why a crossover with placebo.', 'Each person is his or her own control, so a 10-person study gives a precise ratio despite the wide range (138–995%).'),
         ('Why the metabolites matter.', 'M-23 fell to 22%, pointing to CYP2C8 inhibition as a mechanism; mechanistic DDI studies tell regulators which other drugs are likely to interact.')],
        ('wide individual range.', 'The mean of 559% hides a range from 138% to 995%; the most exposed patients are the ones at risk.'),
        levers('the gemfibrozil–cerivastatin study', 'A classic victim–perpetrator crossover.', [
            ['Perpetrator dosing', '3 days to steady inhibition', 'Single dose', 'Captures full inhibition.'],
            ['Blinding', 'Double-blind placebo', 'Open-label', 'Unbiased; rare in DDI studies.'],
            ['Analytes', 'Parent and three metabolites', 'Parent only', 'Identifies the pathway.'],
        ]),
        proscons(['Precise within-subject ratio.', 'Mechanism identified.', 'Explains a clinical safety problem.'],
                 ['10 volunteers.', 'Single statin dose.', 'Healthy volunteers.']),
        ['Backman JT, Kyrklund C, Neuvonen M, Neuvonen PJ. Gemfibrozil greatly increases plasma concentrations of cerivastatin. Clin Pharmacol Ther 2002;72:685–91. doi:10.1067/mcp.2002.128469'],
        heff='Results', hsaf='Safety')

    c4 = chapter('grapefruit', 4, 'Food–drug interaction · Within-subject comparison · Patients',
        'Grapefruit juice and felodipine · A serendipitous food interaction',
        'Bailey DG, Spence JD, Munoz C, Arnold JM. Lancet 1991;337:268–9' + S('10.1016/0140-6736(91)90872-m', 1671113),
        [('Participants', '6', 'men with borderline hypertension'), ('Felodipine', '5 mg', 'with water, grapefruit or orange juice'), ('Bioavailability', '284%', 'with grapefruit juice (range 164–469%)'),
         ('Orange juice', 'No effect', ''), ('Nifedipine', '134%', 'in 6 healthy men (range 108–169%)')],
        schem('Citrus juice study: each man took each drink', [
            [B('6 men with borderline hypertension')],
            [B('Felodipine 5 mg + water', c='a1'), B('Felodipine 5 mg + grapefruit juice', c='a2'), B('Felodipine 5 mg + orange juice', c='a3')],
            [B('Bioavailability, dehydrofelodipine ratio, BP, heart rate, side effects', c='end')],
            [B('Separate group: 6 healthy men, nifedipine 10 mg with water or grapefruit juice', c='note')],
        ]),
        [('Population', 'Six men with borderline hypertension (felodipine); six healthy men (nifedipine)'),
         ('Interventions', 'Felodipine 5 mg with water, grapefruit juice or orange juice; nifedipine 10 mg with water or grapefruit juice'),
         ('Endpoints', 'Bioavailability, dehydrofelodipine/felodipine AUC ratio, blood pressure, heart rate, side effects'),
         ('Result', 'Felodipine bioavailability 284% with grapefruit juice; lower metabolite ratio; lower diastolic BP, higher heart rate and more vasodilatory side effects; orange juice no effect; nifedipine 134%')],
        bars('Bioavailability with grapefruit juice (% of water)', [(None, [
            ('Felodipine 5 mg', 284, 2, None, 'range 164–469%'), ('Nifedipine 10 mg', 134, 2, None, 'range 108–169%'), ('Felodipine with orange juice', 100, 1, None, 'no effect')])],
            xmax=300, unit='%', step=50, label_w=210, note='100% = same as with water. The orange-juice bar shows "no effect" at 100% for scale; the abstract reports no numeric value.'),
        col('Vasodilatation-related side effects were more frequent with grapefruit juice, and diastolic blood pressure was lower: the exposure increase was clinically visible.'),
        [('Why a control juice.', 'Orange juice tested whether any juice, sugar or volume caused the effect. Its absence pointed to something specific in grapefruit.'),
         ('Why the metabolite ratio.', 'A lower dehydrofelodipine/felodipine ratio showed reduced first-pass metabolism, later traced to inhibition of intestinal CYP3A.')],
        ('tiny and patient-based.', 'Six men with borderline hypertension; the large range (164–469%) means individual effects vary greatly.'),
        levers('the citrus juice study', 'The template for food-effect thinking about first-pass metabolism.', [
            ['Control', 'Water and orange juice', 'Water only', 'Separated a specific effect from a juice effect.'],
            ['Population', 'Borderline hypertension', 'Healthy volunteers', 'BP effects observable.'],
            ['Second drug', 'Nifedipine', 'One drug', 'Showed the effect generalizes, with different size.'],
        ]),
        proscons(['Within-person comparison.', 'Control juice isolates the cause.', 'Clinical effects measured.'],
                 ['Six participants per drug.', 'Mechanism not proven in this study.', 'Juice dose not standardized as a meal would be.']),
        ['Bailey DG, Spence JD, Munoz C, Arnold JM. Interaction of citrus juices with felodipine and nifedipine. Lancet 1991;337:268–9. doi:10.1016/0140-6736(91)90872-m'],
        heff='Results', hsaf='Safety')

    c5 = chapter('abiraterone-food', 5, 'Food effect · Meal-timing crossover · Two ethnic groups',
        'Abiraterone · When meal timing changes exposure several-fold',
        'Inoue K, Shishido A, Vaccaro N, et al. Cancer Chemother Pharmacol 2015;75:49–58' + S('10.1007/s00280-014-2616-4', 25344090),
        [('Studies', '2', 'dose proportionality; food timing'), ('Food study', '22 + 23', 'Japanese + Caucasian healthy men'), ('Dose', '1000 mg', 'abiraterone acetate'),
         ('AUC rise', '57% · 595% · 649%', '1 h pre-meal · 2 h post-meal · between meals'), ('Ethnicity', 'No difference', 'clinically meaningful')],
        schem('Abiraterone food-timing study: four conditions per person', [
            [B('45 healthy men: 22 Japanese, 23 Caucasian', 'randomized order of conditions')],
            [B('Overnight fasted (reference)', c='a1'), B('1 h before a meal', c='a3'), B('2 h after a meal', c='a2'), B('Between two meals 4 h apart', c='a2')],
            [B('Single dose abiraterone acetate 1000 mg each time', c='key')],
            [B('AUC and Cmax ratios vs overnight fasting (90% CI)', c='end')],
        ]),
        [('Study 1', 'Dose proportionality: 30 Japanese healthy men, single doses 250, 500 and 1000 mg'),
         ('Study 2', 'Food timing: 22 Japanese and 23 Caucasian healthy men, 1000 mg under overnight fasting and three modified fasting conditions'),
         ('Result 1', 'Cmax and AUC rose with dose, but the 90% CI was outside the dose-proportionality criteria'),
         ('Result 2', 'AUC increased by 57% (1 h pre-meal), 595% (2 h post-meal) and 649% (between meals 4 h apart) vs overnight fasting'),
         ('Ethnicity', 'No clinically meaningful PK difference between Japanese and Caucasian men')],
        bars('Abiraterone AUC increase vs overnight fasting', [(None, [
            ('1 h before a meal', 57, 3, None, '+57%'), ('2 h after a meal', 595, 2, None, '+595%'), ('Between two meals (4 h apart)', 649, 2, None, '+649%')])],
            xmax=700, unit='%', step=100, label_w=230, note='Percentage increases as reported in the abstract (geometric mean ratios vs overnight fasting).'),
        col('Healthy men received single doses; the abstract reports no safety concerns. The size of the food effect is the safety issue: dosing near food could multiply exposure.'),
        [('Why test meal timing, not just "fed".', 'Patients do not take tablets only after a standard high-fat breakfast. Testing realistic timings showed that even 2 hours after a meal exposure rose sharply, which is why fasting instructions must be precise.'),
         ('Why two ethnic groups in one study.', 'Running Japanese and Caucasian men under identical conditions supports bridging data between regions.')],
        ('healthy men, single doses.', 'Patients take abiraterone daily with prednisone; steady-state food effects may differ.'),
        levers('the abiraterone food study', 'A food study designed around real meal patterns.', [
            ['Conditions', 'Four timing conditions', 'Fasted vs high-fat meal', 'Clinically realistic instructions.'],
            ['Population', 'Two ethnic groups', 'One group', 'Supports regional bridging.'],
            ['Dose', '1000 mg', 'Lower dose', 'Clinical dose tested.'],
        ]),
        proscons(['Realistic meal timings.', 'Two populations in one protocol.', 'Large effects precisely estimated.'],
                 ['Single doses.', 'Healthy men only.', 'Oncology drug used as a clinical pharmacology example.']),
        ['Inoue K, Shishido A, Vaccaro N, et al. Pharmacokinetics of abiraterone in healthy Japanese men: dose-proportionality and effect of food timing. Cancer Chemother Pharmacol 2015;75:49–58. doi:10.1007/s00280-014-2616-4'],
        heff='Results', hsaf='Safety')

    c6 = chapter('toci-simva', 6, 'Disease–drug–drug interaction · Biologic perpetrator · Patients',
        'Tocilizumab and simvastatin · A monoclonal antibody changes CYP3A4 activity',
        'Schmitt C, Kuhn B, Zhang X, Kivitz AJ, Grange S. Clin Pharmacol Ther 2011;89:735–40' + S('10.1038/clpt.2011.35', 21430660),
        [('Patients', '12', 'rheumatoid arthritis'), ('Week 1', '43%', 'simvastatin AUC vs baseline (90% CI 34–55%)'), ('Week 5', '61%', '90% CI 47–78%'),
         ('CRP', 'Normalized', 'within 1 week'), ('Mechanism', 'IL-6', 'suppresses CYP3A4; blockade reverses it')],
        schem('Tocilizumab–simvastatin: before and after in the same patients', [
            [B('12 patients with RA (raised IL-6)')],
            [B('Day 1', 'simvastatin PK (baseline)', c='a1')],
            [B('Tocilizumab infusion', c='a2')],
            [B('Day 15 (1 week after)', 'simvastatin PK', c='a3'), B('5 weeks after', 'simvastatin PK', c='a3')],
            [B('Effect ratios vs baseline; CRP time course', c='end')],
        ]),
        [('Population', '12 patients with rheumatoid arthritis'), ('Design', 'Simvastatin PK at baseline and 1 and 5 weeks after a tocilizumab infusion'),
         ('Hypothesis', 'IL-6 suppresses CYP3A4; blocking IL-6 restores activity and lowers exposure to CYP3A4 substrates'),
         ('Result', 'Simvastatin AUC 43% of baseline at week 1 and 61% at week 5; both below the 80–125% bioequivalence range; CRP normalized within 1 week')],
        bars('Simvastatin AUC after tocilizumab (% of baseline)', [(None, [
            ('1 week after infusion', 43, 2, None, '90% CI 34–55%'), ('5 weeks after infusion', 61, 2, None, '90% CI 47–78%'), ('No-effect boundary (lower)', 80, 1, None, '80%')])],
            xmax=100, unit='%', step=20, label_w=210, note='The 80% bar marks the lower bioequivalence bound for scale.'),
        col('The study was designed to measure exposure; the clinical message is that starting tocilizumab may reduce the effect of simvastatin and other CYP3A4 substrates.'),
        [('Why study patients, not volunteers.', 'Healthy people have low IL-6, so there is no suppressed CYP3A4 to restore. Only patients with inflammation can show this interaction.'),
         ('Why repeated sampling.', 'The effect was largest at week 1 and partly persisted at week 5, matching the CRP time course and the antibody\'s long half-life.')],
        ('no placebo arm.', 'Before–after comparisons can be affected by other changes over time; the parallel CRP time course supports the mechanism.'),
        levers('the tocilizumab–simvastatin study', 'Antibodies interact indirectly, through disease biology.', [
            ['Population', 'Patients with RA', 'Healthy volunteers', 'Only patients have the IL-6-driven suppression.'],
            ['Design', 'Before–after', 'Randomized crossover', 'Feasible with a long-acting antibody; less control.'],
            ['Sampling', 'Weeks 1 and 5', 'One time point', 'Shows onset and persistence.'],
        ]),
        proscons(['Shows mAbs can cause DDIs.', 'Mechanism supported by CRP.', 'Clinically relevant victim drug.'],
                 ['12 patients.', 'No control group.', 'One victim drug.']),
        ['Schmitt C, Kuhn B, Zhang X, Kivitz AJ, Grange S. Disease-drug-drug interaction involving tocilizumab and simvastatin in patients with rheumatoid arthritis. Clin Pharmacol Ther 2011;89:735–40. doi:10.1038/clpt.2011.35'],
        heff='Results', hsaf='Clinical relevance')

    foc = QA_CSS + infocus('infocus', 'Special populations', 'Organ impairment, drug interaction and food-effect studies',
        'These are small PK studies that measure how much a <b>patient factor</b> (kidney or liver function), a <b>second drug</b> or <b>food</b> changes exposure, expressed as a geometric mean ratio with a 90% CI. They decide dose adjustments and label warnings for people excluded from pivotal trials.',
        ('Study types compared', ['', 'Renal', 'Hepatic', 'DDI', 'Food'],
         [['Design', 'Parallel groups by CrCl/eGFR', 'Parallel groups by Child–Pugh', 'Crossover, victim ± perpetrator', 'Crossover, fed vs fasted'],
          ['Typical n', '6–8 per group', '6–12 per group', '10–20', '12–24'],
          ['Example', 'Dabigatran: AUC ×1.5/3.2/6.3', 'Dabigatran: no change in Child–Pugh B', 'Gemfibrozil: cerivastatin AUC 559%', 'Abiraterone: AUC +595–649%'],
          ['Reduced design', 'Severe only first', 'One class first', 'Strong index inhibitor first', 'High-fat meal first']]),
        ('Running these studies', [
            ('Mechanism first.', 'Mass balance and in-vitro data identify which organs, enzymes and transporters matter.'),
            ('Choose full or reduced design.', 'Start with the worst case; expand only if exposure changes.'),
            ('Use within-person designs.', 'Crossover for DDI and food; matched controls for organ impairment.'),
            ('Pre-specify bounds.', '80–125% for the 90% CI unless exposure–response justifies wider.'),
            ('Biologics.', 'Look for cytokine-mediated interactions in patients (tocilizumab).'),
        ]),
        ('Worked example (calculator defaults)', ['A 70-year-old 70 kg man with creatinine 1.2 mg/dL: CrCl 56.7 mL/min, mild impairment.',
            'AUC ratio 3.2 (dabigatran, moderate impairment): 150 mg gives the exposure of 480 mg in a normal subject; matching exposure needs 46.9 mg.']),
        [('Dabigatran renal', 'Full design; AUC ×1.5, 3.2, 6.3 by severity; dialysis removes 62–68%.'), ('Dabigatran hepatic', 'Reduced design; Child–Pugh B no change.'),
         ('Gemfibrozil–cerivastatin', 'Crossover; cerivastatin AUC 559%.'), ('Grapefruit–felodipine', 'Felodipine bioavailability 284%.'),
         ('Abiraterone', 'Meal timing raised AUC by 57–649%.'), ('Tocilizumab–simvastatin', 'Simvastatin AUC 43% of baseline at week 1.')],
        ['Small, fast, precise ratios', 'Directly change the label', 'Reduced designs save participants'],
        ['Single doses miss accumulation', 'Healthy volunteers miss disease effects (tocilizumab)', 'Means hide extreme individuals (cerivastatin range 138–995%)'],
        [('Read-out.', 'GMR with 90% CI; 80–125% = no relevant change.'), ('Renal.', 'Parallel bands by creatinine clearance.'), ('Hepatic.', 'Child–Pugh classes; reduced design common.'),
         ('DDI.', 'Crossover with a strong index perpetrator.'), ('Biologics.', 'Indirect, cytokine-mediated DDIs in patients.')],
        [('What is a reduced renal design?', 'Studying severe impairment (and controls) first, and adding milder groups only if exposure changes.'),
         ('Why is DDI usually crossover?', 'Each person is their own control, giving precise ratios with few participants.'),
         ('What does an AUC ratio of 3.2 mean?', 'Exposure is 3.2 times normal; matching exposure would need about a third of the dose if PK is linear.'),
         ('How can an antibody cause a DDI?', 'By reversing cytokine suppression of CYP enzymes, as tocilizumab does for CYP3A4 via IL-6.'),
         ('Why was orange juice included in the grapefruit study?', 'As a control, to show the effect was specific to grapefruit.')],
        ['FDA. Pharmacokinetics in patients with impaired renal function — study design, data analysis, and impact on dosing (guidance).', 'FDA. Clinical drug interaction studies (guidance).',
         'Stangier J, et al. Clin Pharmacokinet 2010;49:259–68.', 'Backman JT, et al. Clin Pharmacol Ther 2002;72:685–91.'])

    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Six exposure questions, six designs</h2><div style="margin-top:16px"></div>'
    comp += table(['', 'Dabigatran renal', 'Dabigatran hepatic', 'Gemfibrozil', 'Grapefruit', 'Abiraterone food', 'Tocilizumab'], [
        ['Question', 'Kidney function', 'Liver function', 'Enzyme inhibitor', 'Food (juice)', 'Meal timing', 'Cytokine blockade'],
        ['Design', 'Parallel, 5 groups', 'Parallel, 2 groups', 'Crossover, placebo', 'Within-person, 3 drinks', 'Crossover, 4 conditions', 'Before–after'],
        ['Population', 'Impaired + healthy', 'Child–Pugh B + healthy', '10 healthy', '6 men, borderline HT', '45 healthy men', '12 RA patients'],
        ['Main ratio', 'AUC ×6.3 (severe)', 'Comparable', '559%', '284%', '+649% (max)', '43%'],
        ['Label effect', 'Dose or interval change', 'No adjustment in B', 'Avoid combination', 'Avoid grapefruit', 'Strict fasting', 'Monitor CYP3A4 substrates']])
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'Renal', 'Hepatic', 'Gemfibrozil', 'Grapefruit', 'Abiraterone', 'Tocilizumab'], [
        ['Design (crossover)', '!Parallel', '!Parallel', 'Crossover', 'Within-person', 'Crossover', '!Before–after'],
        ['Population (healthy)', '!Patients + healthy', '!Patients + healthy', 'Healthy', '!Borderline HT', 'Healthy', '!Patients'],
        ['Perpetrator (small molecule)', '!Disease', '!Disease', 'Small molecule', '!Food', '!Food', '!Antibody']])
    comp += '<h3>Choosing a design · a short guide</h3>' + steplist([
        ('Renally cleared?', 'Full renal design with PD if relevant (Chapter 1).'), ('Minor hepatic role?', 'Reduced hepatic design (Chapter 2).'),
        ('Metabolized by an inhibitable enzyme?', 'Crossover with a strong index inhibitor (Chapter 3).'), ('High first-pass metabolism?', 'Food and juice studies (Chapters 4 and 5).'),
        ('Biologic in inflammatory disease?', 'Patient study of cytokine-mediated DDI (Chapter 6).')]) + '</section>\n'

    body = primer + '</section>\n' + foc + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c1 + c2 + c3 + c4 + c5 + c6 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'Renal, hepatic, DDI and food designs'), ('calculator', 'TOOL', 'Calculator', 'Creatinine clearance and dose adjustment'),
           ('infocus', 'IN FOCUS', 'Special populations', 'Ratios, bounds and reduced designs'), ('dabi-renal', 'CHAPTER 1', 'Dabigatran renal', 'Full renal design'),
           ('dabi-hepatic', 'CHAPTER 2', 'Dabigatran hepatic', 'Reduced design'), ('gem-ceri', 'CHAPTER 3', 'Gemfibrozil–cerivastatin', 'DDI crossover'),
           ('grapefruit', 'CHAPTER 4', 'Grapefruit–felodipine', 'Food–drug interaction'), ('abiraterone-food', 'CHAPTER 5', 'Abiraterone', 'Meal timing'),
           ('toci-simva', 'CHAPTER 6', 'Tocilizumab–simvastatin', 'Antibody-driven DDI'), ('compare', 'PART THREE', 'Across the volume', 'Variability and a guide')]
    return page(4, 'Clinical pharmacology', 'VOLUME 4 OF 16 · CLINICAL PHARMACOLOGY', 'Organ Impairment, Drug Interactions and Food Effect',
                'Six studies that measure how kidneys, liver, other drugs, food and disease change drug exposure, and how the ratio becomes a dose rule.',
                [('s1', 'Reference / normal'), ('s3', 'Moderate change'), ('s2', 'Large change')], toc, body, tool_js, ready)
