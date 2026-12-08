import sys; sys.path.insert(0, './lib'); sys.path.insert(0, './vols')
from tmd_no import *
from infocus import infocus, QA_CSS

def build(ready):
    S = lambda doi, pmid: f' · doi:{doi} · PMID {pmid}'
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>Topical development: the skin is the target and the barrier</h2>\n  <div style="margin-top:16px"></div>' + col(
        'Topical drugs follow the same phases as systemic drugs, with extra studies driven by the route: <b>local tolerance</b> (cumulative irritation, sensitization by repeat insult patch testing, phototoxicity and photoallergy), a <b>maximal use pharmacokinetic trial</b> (MUsT) to measure the highest systemic exposure under worst-case use, and for generic topical corticosteroids a <b>vasoconstrictor (skin-blanching) bioequivalence</b> study.',
        'Pivotal trials are usually <b>vehicle-controlled</b> (the vehicle itself is an emollient with its own effect), often <b>2:1</b> drug:vehicle, with a static global assessment as the primary endpoint and twin replication. Dose for a topical is <b>strength × frequency × area</b> (Vol. 6, tapinarof Phase II).',
        'This volume covers seven items: the <b>local-tolerance package</b>, two <b>maximal use trials</b> (ruxolitinib cream, tapinarof cream), the <b>vasoconstrictor assay</b> under FDA’s July 2026 final guidance, and three <b>twin vehicle-controlled pivotal programmes</b> (PSOARING 1/2, DERMIS-1/2, TRuE-AD1/2).')
    primer += schem('A topical programme', [
        [B('Formulation and nonclinical package')],
        [B('Local tolerance in healthy volunteers', 'irritation · sensitization · photosafety', c='a3')],
        [B('Phase 2 dose-finding', 'strength × frequency', c='a1'), B('Maximal use PK trial', 'worst-case exposure', c='a3')],
        [B('Twin vehicle-controlled Phase 3', c='key')],
        [B('Long-term safety; paediatric extension (Vol. 13)', c='end')],
    ])
    primer += '<h3>The arithmetic: systemic exposure margin</h3>' + col(
        'A maximal use trial reports systemic concentrations under extensive, frequent application. The <b>exposure margin</b> = concentration associated with a systemic effect ÷ observed concentration. A margin well above 1 means systemic effects are unlikely even under worst-case use.',
        'Ruxolitinib cream MUsT: mean steady-state plasma concentration 104 nM during days 1–28 versus 281 nM, the half-maximal inhibitory concentration for JAK-mediated myelosuppression: margin about 2.7 on the mean. The large SD (309 nM) and higher values in patients with very high BSA show why individual, not only mean, exposures matter.')
    primer += '''
  <form class="calc tool" id="t16" onsubmit="return false" aria-label="Topical exposure margin">
    <p class="cgroup">Exposure margin under maximal use</p>
    <div><label for="t16-t">Systemic-effect threshold (e.g. IC50), any unit</label><input id="t16-t" type="number" min="0" step="any" value="281"></div>
    <div><label for="t16-c">Observed mean concentration (same unit)</label><input id="t16-c" type="number" min="0" step="any" value="104"></div>
    <div><label for="t16-sd">SD of concentration (optional)</label><input id="t16-sd" type="number" min="0" step="any" value="309"></div>
    <div class="out full" id="t16-o" aria-live="polite"></div>
  </form>
  <p class="fnote">Margin = threshold ÷ concentration. The “mean + 2 SD” line is a crude upper reference only; concentrations from topical use are often skewed, so the paper’s individual data should be examined. Defaults: ruxolitinib cream MUsT (Bissonnette 2022).</p>'''
    primer += '<h3>Planning a topical programme, step by step</h3>' + steplist([
        ('Characterize local tolerance early.', 'Cumulative irritation, sensitization, photosafety (ICH S10).'),
        ('Find strength and frequency.', 'Factorial Phase 2 with matched vehicles (Vol. 6).'),
        ('Measure worst-case exposure.', 'Maximal use PK: largest BSA, highest strength and frequency, sensitive assay.'),
        ('Use vehicle controls in Phase 3.', 'Expect a vehicle effect; 2:1 allocation is common.'),
        ('Replicate.', 'Twin trials; then long-term safety and paediatric studies.'),
        ('For generics of corticosteroids.', 'Vasoconstrictor pilot dose-duration and pivotal BE studies.'),
    ])
    tool_js = r'''
  (function(){ if(!$('t16')) return;
    function run(){
      var t=num('t16-t'), c=num('t16-c'), sd=num('t16-sd'), o=$('t16-o');
      if(!(t>0&&c>0)){ o.innerHTML='<p>Enter a positive threshold and concentration.</p>'; return; }
      var s='<div><b>'+f(t/c,1)+'×</b><span>margin on the mean</span></div>';
      if(sd>0){ var u=c+2*sd; s+='<div><b>'+f(u,0)+'</b><span>mean + 2 SD (crude upper reference); margin '+f(t/u,2)+'×</span></div>'; }
      o.innerHTML=s;
    }
    bindTool('t16', run);
  })();
'''

    c1 = chapter('local-tolerance', 1, 'Healthy-volunteer dermal safety · Irritation · Sensitization · Photosafety',
        'The local-tolerance package · What every topical must show',
        'ICH S10 Photosafety evaluation of pharmaceuticals (2014); standard dermal safety study designs',
        [('Irritation', 'Cumulative', 'repeated occluded patches'), ('Sensitization', 'HRIPT', 'induction, rest, challenge'), ('Phototoxicity', 'UV after application', ''),
         ('Photoallergy', 'Induction + UV challenge', ''), ('Population', 'Healthy volunteers', 'often 30–200+')],
        schem('Repeat insult patch test (HRIPT): three phases', [
            [B('Induction: repeated patches at the same site over about 3 weeks', c='a3')],
            [B('Rest: about 2 weeks without exposure', c='note')],
            [B('Challenge: patch at a naïve site; read for allergic reaction', c='key')],
            [B('Re-challenge if equivocal', c='end')],
        ]),
        [('Cumulative irritation', 'Test product, vehicle and controls applied repeatedly under occlusion to small sites; daily scoring of erythema and other signs'), ('Sensitization (HRIPT)', 'Induction, rest and challenge phases to detect delayed-type contact allergy'),
         ('Phototoxicity', 'Product applied and irradiated (UVA ± visible light); compared with non-irradiated and vehicle sites'), ('Photoallergy', 'Induction with irradiation, rest, then irradiated challenge'),
         ('When required', 'Photosafety testing is guided by ICH S10 (light absorption 290–700 nm, distribution to skin, prior data)')],
        bars('Typical study durations (approximate, by design)', [(None, [('HRIPT induction', 3, 3, None, 'weeks'), ('HRIPT rest', 2, 2, None, 'weeks'), ('Challenge', 0.5, 1, None, 'days 1–4'), ('Cumulative irritation', 3, 3, None, 'about 21 days')])],
            xmax=4, unit=' wk', step=1, note='Illustrative durations of commonly used designs; individual protocols vary.'),
        col('These are design templates rather than a single published trial; actual protocols differ by sponsor and product.'),
        [('Why vehicle and positive/negative controls.', 'Separate irritation from the active ingredient and from the vehicle; calibrate the scoring.'),
         ('Why healthy volunteers.', 'Normal skin allows standardized reading and is ethically acceptable for low-risk exposure.')],
        ('not a trial publication.', 'This chapter describes the standard package; specific numeric results belong to each product’s label and review.'),
        levers('local tolerance', 'Route-specific safety.', [['Occlusion', 'Yes (exaggerated)', 'Open', 'Sensitive.'], ['Controls', 'Vehicle + positive/negative', 'Product only', 'Interpretable.'], ['Light', 'Irradiated sites', 'Dark only', 'Photosafety.']]),
        proscons(['Standardized.', 'Detects allergy early.', 'Cheap and quick.'], ['Healthy skin ≠ diseased skin.', 'Occlusion exaggerates.', 'Rare reactions missed.']),
        ['ICH S10. Photosafety evaluation of pharmaceuticals. 2014.'])

    c2 = chapter('rux-must', 2, 'Maximal use PK trial · Open-label · Adolescents and adults',
        'Ruxolitinib cream MUsT · Worst-case exposure in extensive AD',
        'Bissonnette R, et al. Am J Clin Dermatol 2022;23:355–64 · NCT03920852' + S('10.1007/s40257-022-00690-3', 35368221),
        [('Enrolled', '41', 'median age 17'), ('BSA', '≥ 25%', 'IGA ≥ 2'), ('Css, days 1–28', '104 nM', 'SD 309'),
         ('Threshold', '281 nM', 'IC50, JAK myelosuppression'), ('TEAEs', '31.7%', 'related 9.8%')],
        schem('Ruxolitinib cream maximal use', [
            [B('Age 12–65, AD with IGA ≥ 2 and ≥ 25% BSA; USA and Canada')],
            [B('1.5% cream twice daily to all baseline lesions, days 1–28', c='a1')],
            [B('Extension: active lesions only, days 29–56', c='a3')],
            [B('Primary: safety · Secondary: PK · Exploratory: efficacy', c='end')],
        ]),
        [('Design', 'Open-label, maximum-use Phase 1'), ('Conditions', 'Highest strength (1.5%), twice daily, large BSA'), ('PK', 'Mean Css 104 nM (SD 309) days 1–28; lower in extension; higher in a few with very high BSA'),
         ('Safety', 'TEAEs 31.7%; related 9.8%'), ('Efficacy', 'EASI-75 at day 56: 94.6%')],
        bars('Ruxolitinib cream: exposure vs threshold (nM)', [(None, [('Mean Css (days 1–28)', 104, 1, None, ''), ('IC50 for JAK-mediated myelosuppression', 281, 2, None, '')])], xmax=320, unit=' nM', step=50),
        col('37 of 41 (90.2%) entered the extension and completed the study.'),
        [('Why maximal use.', 'It defines the upper bound of systemic exposure that labels and safety monitoring must cover.'),
         ('Why look beyond the mean.', 'A large SD and higher values with very extensive disease mean labels may limit BSA.')],
        ('open-label, small.', 'No control; efficacy is exploratory.'),
        levers('the ruxolitinib MUsT', 'Worst-case PK.', [['BSA', '≥ 25%', 'Typical', 'Upper bound.'], ['Frequency', 'Twice daily', 'Once', 'Worst case.'], ['Population', 'Includes adolescents', 'Adults', 'Label age range.']]),
        proscons(['Defines exposure ceiling.', 'Includes adolescents.', 'Extension data.'], ['Small.', 'Skewed PK.', 'No control.']),
        ['Bissonnette R, et al. A maximum-use trial of ruxolitinib cream in adolescents and adults with atopic dermatitis. Am J Clin Dermatol 2022;23:355–64. doi:10.1007/s40257-022-00690-3'])

    c3 = chapter('tap-must', 3, 'Maximal use PK trial · Extensive psoriasis · Low exposure',
        'Tapinarof cream MUsT · When most concentrations are undetectable',
        'Jett JE, et al. Am J Clin Dermatol 2022;23:83–91 · NCT04042103' + S('10.1007/s40257-021-00641-4', 34713415),
        [('Enrolled', '21', 'PGA ≥ 3, BSA ≥ 20%'), ('Regimen', '1% once daily', '29 days'), ('PK', 'Mostly below detection', ''),
         ('PGA ≥ 1-grade', '73.7%', '14 patients'), ('Treatment success', '21.1%', '4 patients')],
        schem('Tapinarof maximal use', [
            [B('Adults, extensive plaque psoriasis (BSA ≥ 20%)')],
            [B('Tapinarof 1% once daily × 29 days', c='a1')],
            [B('Safety, tolerability, PK (non-compartmental), efficacy', c='end')],
        ]),
        [('Design', 'Multicentre, open-label maximal use'), ('Conditions', 'Phase 3 strength and frequency on extensive disease'), ('PK', 'Low plasma exposure; most concentrations below the limit of detection'),
         ('Safety', 'Folliculitis, headache, back pain, pruritus; none led to discontinuation'), ('Efficacy', 'PGA ≥ 1-grade 73.7%; ≥ 2-grade 31.6%; success 21.1% at day 29')],
        bars('Tapinarof MUsT at day 29', [(None, [('≥ 1-grade PGA improvement', 73.7, 1, None, ''), ('≥ 2-grade PGA improvement', 31.6, 1, None, ''), ('Treatment success', 21.1, 1, None, '')])], step=20),
        col('Common AEs: folliculitis, headache, back pain and pruritus.'),
        [('Comparison with Chapter 2.', 'Different molecules, different exposure profiles: tapinarof largely undetectable, ruxolitinib measurable with a defined threshold.'),
         ('Using the Phase 3 regimen.', 'Testing the regimen chosen in Phase 2 (Vol. 6) on maximal BSA links dose-finding to label safety.')],
        ('small, short.', '21 patients for 29 days.'),
        levers('the tapinarof MUsT', 'Worst-case PK.', [['BSA', '≥ 20%', 'Typical', 'Upper bound.'], ['Regimen', 'Phase 3 (1% QD)', 'Higher', 'Label-relevant.'], ['Duration', '29 days', 'Longer', 'Steady state.']]),
        proscons(['Very low exposure.', 'Label regimen.', 'Efficacy signal.'], ['Small.', 'Short.', 'Open-label.']),
        ['Jett JE, et al. Tapinarof cream 1% for extensive plaque psoriasis: a maximal use trial on safety, tolerability, and pharmacokinetics. Am J Clin Dermatol 2022;23:83–91. doi:10.1007/s40257-021-00641-4'])

    tl_vca = gantt('FDA guidance on topical corticosteroid bioequivalence', [
        ('Original guidance', 'June 1995', 1995.45, 1995.45, 3, 'Jun 1995'),
        ('Revised draft', 'October 2022', 2022.79, 2022.79, 3, 'Oct 2022'),
        ('Final guidance', '13 July 2026', 2026.53, 2026.53, 1, 'replaces 1995')],
        1994, 2027.5, [(1995, '1995'), (2005, '2005'), (2015, '2015'), (2025, '2025')],
        note='From the FDA announcement of 13 July 2026 and the Federal Register notice: the final guidance finalizes the October 2022 draft and replaces the June 1995 guidance.', label_w=200)
    c4 = chapter('vca', 4, 'Pharmacodynamic bioequivalence · Skin blanching · Generic corticosteroids',
        'The vasoconstrictor assay · Bioequivalence measured by skin blanching',
        'FDA. Topical Dermatologic Corticosteroids: In Vivo Bioequivalence. Final guidance, July 2026 (replaces June 1995)',
        [('Endpoint', 'Skin blanching', 'pharmacodynamic'), ('Studies', 'Pilot + pivotal', ''), ('Pilot', 'Dose-duration', 'response curve'),
         ('Use', 'ANDAs', 'all potency groups'), ('Final guidance', '13 Jul 2026', '')],
        schem('Two-step vasoconstrictor approach', [
            [B('Healthy volunteers; product applied to forearm sites for varying durations', c='a3')],
            [B('Pilot dose-duration study: fit the blanching response vs application duration', c='key')],
            [B('Pivotal BE study: test vs reference at the selected duration(s)', c='a1')],
            [B('Bioequivalence conclusion on the pharmacodynamic response', c='end')],
        ]),
        [('Purpose', 'Show bioequivalence of generic topical corticosteroids without a clinical endpoint trial'), ('Pilot study', 'Dose-duration vasoconstrictor response study to characterize the response curve'),
         ('Pivotal study', 'Vasoconstrictor BE study comparing test and reference; guidance discusses estimating key parameters and sample size'), ('Scope', 'Topical dermatologic corticosteroids of all potency groups'),
         ('Regulatory history', 'June 1995 guidance → October 2022 draft → final guidance 13 July 2026')],
        bars('Years between guidance versions', [(None, [('1995 guidance → 2022 draft', 27, 3, None, 'years'), ('2022 draft → 2026 final', 4, 1, None, 'years')])], xmax=30, unit=' y', step=5),
        col('The final guidance includes a worked example for the pivotal study (as listed in its contents).'),
        [('Why a pharmacodynamic endpoint.', 'Corticosteroid vasoconstriction correlates with potency and is measurable quickly in healthy skin, avoiding large clinical BE trials.'),
         ('Why a pilot first.', 'The dose-duration curve identifies the sensitive part of the response where differences between products can be detected.')],
        ('scope.', 'Applies to corticosteroids; other topical classes need other BE approaches.'),
        levers('the vasoconstrictor approach', 'PD bioequivalence.', [['Endpoint', 'Blanching', 'Clinical response', 'Fast, sensitive.'], ['Population', 'Healthy volunteers', 'Patients', 'Standardized.'], ['Design', 'Pilot + pivotal', 'Single study', 'Calibrated.']]),
        proscons(['Fast and cheap.', 'Sensitive to formulation.', 'Updated guidance.'], ['Corticosteroids only.', 'Surrogate of clinical effect.', 'Assessment variability.']),
        ['FDA. Topical Dermatologic Corticosteroids: In Vivo Bioequivalence. Guidance for Industry. July 2026 (final); October 2022 (draft); June 1995.'], timeline=tl_vca)

    c5 = chapter('psoaring', 5, 'Twin Phase 3 · Vehicle-controlled · 2:1 · Once-daily cream',
        'PSOARING 1 and 2 · Tapinarof cream in psoriasis',
        'Lebwohl MG, et al. N Engl J Med 2021;385:2219–29 · NCT03956355, NCT03983980' + S('10.1056/NEJMoa2103629', 34879448),
        [('Enrolled', '510 + 515', 'trials 1 + 2'), ('Allocation', '2:1', 'tapinarof : vehicle'), ('PGA response, trial 1', '35.4% vs 6.0%', ''),
         ('PGA response, trial 2', '40.2% vs 6.3%', ''), ('Duration', '12 weeks', 'BSA 3–20%')],
        schem('PSOARING 1 = PSOARING 2', [
            [B('Adults, plaque psoriasis, PGA 2–4, BSA 3–20%')],
            [B('Tapinarof 1% cream once daily', c='a1'), B('Vehicle cream once daily', c='a2')],
            [B('Primary: PGA 0/1 with ≥ 2-point decrease at week 12', c='end')],
        ]),
        [('Design', 'Two identical Phase 3 randomized trials; 2:1'), ('Primary', 'PGA response at week 12'), ('Secondary', 'PASI 75, PGA 0/1, BSA change, PASI 90; patient-reported itch and DLQI'),
         ('Result', '35.4% vs 6.0%; 40.2% vs 6.3% (p &lt; 0.001)'), ('Safety', 'Folliculitis, nasopharyngitis, contact dermatitis, headache, URTI, pruritus')],
        bars('PSOARING: PGA response at week 12', [('Trial 1', [('Tapinarof', 35.4, 1, None, ''), ('Vehicle', 6.0, 2, None, '')]), ('Trial 2', [('Tapinarof', 40.2, 1, None, ''), ('Vehicle', 6.3, 2, None, '')])], xmax=50, step=10),
        col('Local adverse events and headache; the authors call for longer trials against existing treatments.'),
        [('From Phase 2 to Phase 3.', 'The 1% once-daily regimen chosen in Phase 2 (Vol. 6) was taken forward and confirmed twice.'),
         ('Why 2:1.', 'More patients on drug for safety data, while keeping a vehicle comparison.')],
        ('vehicle only, 12 weeks.', 'No active comparator; durability from extension studies.'),
        levers('PSOARING', 'Topical twin trials.', [['Control', 'Vehicle', 'Active', 'Isolates drug.'], ['Allocation', '2:1', '1:1', 'Safety data.'], ['Frequency', 'Once daily', 'Twice', 'Adherence.']]),
        proscons(['Replicated.', 'Simple regimen.', 'Large vehicle difference.'], ['No active comparator.', 'Folliculitis.', '12 weeks.']),
        ['Lebwohl MG, Stein Gold L, Strober B, et al. Phase 3 trials of tapinarof cream for plaque psoriasis. N Engl J Med 2021;385:2219–29. doi:10.1056/NEJMoa2103629'])

    tl_der = gantt('DERMIS-1 and DERMIS-2: run in parallel (calendar)', [
        ('DERMIS-1', '40 centres', 2019.94, 2020.89, 1, '9 Dec 2019 – 20 Nov 2020'),
        ('DERMIS-2', '39 centres', 2019.94, 2020.9, 1, '9 Dec 2019 – 23 Nov 2020'),
        ('Treatment per patient', '8 weeks', 2019.94, 2020.1, 3, '8 weeks')],
        2019.8, 2021.1, [(2020, '2020'), (2020.5, 'Jul 2020'), (2021, '2021')],
        note='Dates from the abstract (enrolment start to final follow-up). The bottom bar shows one patient’s 8-week treatment for scale.', label_w=230)
    c6 = chapter('dermis', 6, 'Twin Phase 3 · Vehicle-controlled · 2:1 · Includes intertriginous areas and age ≥ 2',
        'DERMIS-1 and DERMIS-2 · Roflumilast cream in psoriasis',
        'Lebwohl MG, et al. JAMA 2022;328:1073–84 · NCT04211363, NCT04211389' + S('10.1001/jama.2022.15632', 36125472),
        [('Randomized', '439 + 442', 'trials 1 + 2'), ('IGA success, wk 8', '42.4% vs 6.1%', 'trial 1'), ('IGA success, wk 8', '37.5% vs 6.9%', 'trial 2'),
         ('Intertriginous IGA', '71.2% vs 13.8%', 'trial 1'), ('Age', '≥ 2 years', 'BSA 2–20%')],
        schem('DERMIS-1 = DERMIS-2', [
            [B('Age ≥ 2, plaque psoriasis, BSA 2–20%; US and Canada')],
            [B('Roflumilast 0.3% cream once daily', c='a1'), B('Vehicle cream once daily', c='a2')],
            [B('Stratified by site, baseline IGA and intertriginous involvement', c='note')],
            [B('Primary: IGA success at week 8', c='end')],
        ]),
        [('Design', 'Two Phase 3, randomized, double-blind, controlled, multicentre trials; 2:1'), ('Primary', 'IGA success (clear/almost clear + ≥ 2-grade improvement) at week 8'),
         ('Result', '42.4% vs 6.1% (difference 39.6%); 37.5% vs 6.9% (28.9%); p &lt; 0.001'), ('Secondary', 'Intertriginous IGA 71.2% vs 13.8% and 68.1% vs 18.5%; PASI-75 41.6% vs 7.6% and 39.0% vs 5.3%; itch success 67.5% vs 26.8% and 69.4% vs 35.6%'),
         ('Safety', 'TEAEs 25.2% vs 23.5% and 25.9% vs 18.4%; SAEs ≤ 0.7%')],
        bars('DERMIS: IGA success at week 8', [('DERMIS-1', [('Roflumilast', 42.4, 1, None, ''), ('Vehicle', 6.1, 2, None, '')]), ('DERMIS-2', [('Roflumilast', 37.5, 1, None, ''), ('Vehicle', 6.9, 2, None, '')])], xmax=50, step=10),
        col('8 of 9 secondary end points significant in trial 1 and 9 of 9 in trial 2.'),
        [('Why stratify by intertriginous involvement.', 'Skin folds are sensitive to irritation and atrophy; a pre-specified subgroup supports use there.'),
         ('Why include age ≥ 2.', 'Including children in pivotal trials supports a broad label from approval.')],
        ('8 weeks, vehicle only.', 'Authors call for active comparisons and longer data.'),
        levers('DERMIS', 'Topical twins with sensitive-site stratification.', [['Stratification', 'Intertriginous', 'None', 'Site-specific claim.'], ['Age', '≥ 2', 'Adults', 'Broad label.'], ['Duration', '8 weeks', '12 weeks', 'Faster.']]),
        proscons(['Replicated.', 'Sensitive sites tested.', 'Children included.'], ['8 weeks.', 'Vehicle only.', 'No active comparator.']),
        ['Lebwohl MG, Kircik LH, Moore AY, et al. Effect of roflumilast cream vs vehicle cream on chronic plaque psoriasis: the DERMIS-1 and DERMIS-2 randomized clinical trials. JAMA 2022;328:1073–84. doi:10.1001/jama.2022.15632'], timeline=tl_der)

    c7 = chapter('true-ad', 7, 'Twin Phase 3 · Two strengths + vehicle · 2:2:1 · Twice daily',
        'TRuE-AD1 and TRuE-AD2 · Ruxolitinib cream in atopic dermatitis',
        'Papp K, et al. J Am Acad Dermatol 2021;85:863–72 · NCT03745638, NCT03745651' + S('10.1016/j.jaad.2021.04.085', 33957195),
        [('Randomized', '631 + 618', 'TRuE-AD1 + 2'), ('Allocation', '2:2:1', '0.75%, 1.5%, vehicle'), ('IGA success, 1.5%', '53.8% · 51.3%', 'vs 15.1% · 7.6%'),
         ('IGA success, 0.75%', '50.0% · 39.0%', ''), ('Itch onset', '< 12 hours', '1.5% vs vehicle')],
        schem('TRuE-AD1 = TRuE-AD2', [
            [B('Age ≥ 12, AD ≥ 2 years, IGA 2/3, BSA 3–20%')],
            [B('Ruxolitinib 0.75% bid', c='a1'), B('Ruxolitinib 1.5% bid', c='a1'), B('Vehicle bid', c='a2')],
            [B('Primary: IGA treatment success at week 8', c='end')],
        ]),
        [('Design', 'Two Phase 3, randomized, double-blind; 2:2:1'), ('Arms', '0.75% or 1.5% cream twice daily, or vehicle, for 8 weeks'),
         ('Result', 'IGA success 50.0%/39.0% (0.75%) and 53.8%/51.3% (1.5%) vs 15.1%/7.6% (p &lt; 0.0001)'), ('Itch', 'Significant reduction within 12 hours of first 1.5% application'), ('Safety', 'Application-site reactions < 1%, lower than vehicle')],
        bars('TRuE-AD: IGA success at week 8', [('TRuE-AD1', [('1.5%', 53.8, 1, None, ''), ('0.75%', 50.0, 1, None, ''), ('Vehicle', 15.1, 2, None, '')]), ('TRuE-AD2', [('1.5%', 51.3, 1, None, ''), ('0.75%', 39.0, 1, None, ''), ('Vehicle', 7.6, 2, None, '')])], xmax=60, step=10),
        col('631 and 577 patients were analyzed for efficacy. Longer-term safety data were not yet available at publication.'),
        [('Why two strengths in Phase 3.', 'It confirms dose–response in the pivotal setting and supports choosing the higher strength for the label.'),
         ('Link to Chapter 2.', 'The 1.5% strength was the one tested under maximal use.')],
        ('8 weeks.', 'Long-term safety from extension periods and later studies.'),
        levers('TRuE-AD', 'Dose-confirming twins.', [['Strengths', 'Two', 'One', 'Dose–response confirmed.'], ['Allocation', '2:2:1', '2:1', 'Less vehicle.'], ['Frequency', 'Twice daily', 'Once', 'Molecule-specific.']]),
        proscons(['Replicated.', 'Rapid itch relief.', 'Dose–response.'], ['8 weeks.', 'Vehicle only.', 'Long-term safety pending at publication.']),
        ['Papp K, Szepietowski JC, Kircik L, et al. Efficacy and safety of ruxolitinib cream for the treatment of atopic dermatitis: results from 2 phase 3, randomized, double-blind studies. J Am Acad Dermatol 2021;85:863–72. doi:10.1016/j.jaad.2021.04.085'])

    foc = QA_CSS + infocus('infocus', 'Topical development', 'Topical drugs: local safety, worst-case exposure, vehicle controls',
        'Topical programmes add local-tolerance studies, a maximal use PK trial and (for generic corticosteroids) vasoconstrictor bioequivalence to the usual phases. Pivotal trials are vehicle-controlled, often 2:1, replicated, with static global assessments as primary endpoints.',
        ('Items in this volume', ['Item', 'Example', 'Key result'],
         [['Local tolerance', 'Irritation, HRIPT, photosafety', 'Design templates'], ['Maximal use', 'Ruxolitinib cream', 'Css 104 vs 281 nM'], ['Maximal use', 'Tapinarof cream', 'Mostly undetectable'],
          ['PD bioequivalence', 'Vasoconstrictor assay', 'Final guidance Jul 2026'], ['Twin pivotal', 'PSOARING', '35–40% vs 6%'], ['Twin pivotal', 'DERMIS', '37–42% vs 6–7%'], ['Twin pivotal, two strengths', 'TRuE-AD', '51–54% vs 8–15%']]),
        ('Key ideas', [('Vehicle effect.', 'Active control for emollient.'), ('Maximal use.', 'Worst-case exposure.'), ('Dose.', 'Strength × frequency × area.'), ('BE.', 'Blanching for corticosteroids.')]),
        ('Worked example (calculator defaults)', ['Threshold 281 nM, mean 104 nM: margin 2.7×; mean + 2 SD = 722 nM (margin 0.39×), a reminder to examine individual values.']),
        [('Ruxolitinib MUsT', 'EASI-75 94.6% (open-label).'), ('Tapinarof MUsT', 'Success 21.1%.'), ('PSOARING', '35.4% / 40.2%.'), ('DERMIS', '42.4% / 37.5%.'), ('TRuE-AD', '53.8% / 51.3% (1.5%).'), ('VCA guidance', 'Final 13 Jul 2026.')],
        ['Low systemic exposure', 'Local targeting', 'Simple twin designs'], ['Vehicle response', 'Local reactions', 'Short pivotal trials'],
        [('Tolerance first.', 'Irritation, HRIPT, photosafety.'), ('Exposure.', 'Maximal use PK.'), ('Pivotal.', 'Vehicle, 2:1, twins.'), ('Generics.', 'Vasoconstrictor BE.'), ('Children.', 'Include early.')],
        [('What does HRIPT detect?', 'Delayed contact sensitization.'), ('Why a maximal use trial?', 'Worst-case systemic exposure.'), ('Why vehicle control?', 'Vehicles improve skin themselves.'),
         ('What does the vasoconstrictor assay measure?', 'Skin blanching as a PD BE endpoint.'), ('Why stratify DERMIS by intertriginous involvement?', 'Sensitive skin sites.')],
        ['ICH S10. Photosafety evaluation of pharmaceuticals. 2014.', 'FDA. Topical Dermatologic Corticosteroids: In Vivo Bioequivalence. Final guidance, July 2026.', 'Bissonnette R, et al. Am J Clin Dermatol 2022;23:355–64.'])

    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Topical studies side by side</h2><div style="margin-top:16px"></div>'
    comp += table(['', 'Local tolerance', 'Rux MUsT', 'Tap MUsT', 'VCA', 'PSOARING', 'DERMIS', 'TRuE-AD'], [
        ['Population', 'Healthy', 'AD ≥ 25% BSA', 'Psoriasis ≥ 20% BSA', 'Healthy', 'Psoriasis 3–20%', 'Psoriasis 2–20%, ≥ 2 y', 'AD 3–20%, ≥ 12 y'],
        ['Control', 'Vehicle + controls', 'None', 'None', 'Reference product', 'Vehicle', 'Vehicle', 'Vehicle'], ['Primary', 'Irritation / allergy', 'Safety, PK', 'Safety, PK', 'Blanching BE', 'PGA', 'IGA', 'IGA'],
        ['Duration', 'Weeks', '28 + 28 d', '29 d', 'Hours', '12 wk', '8 wk', '8 wk']])
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'Local tolerance', 'Rux MUsT', 'Tap MUsT', 'VCA', 'PSOARING', 'DERMIS', 'TRuE-AD'], [
        ['Subjects (patients)', '!Healthy', 'Patients', 'Patients', '!Healthy', 'Patients', 'Patients', 'Patients'], ['Control (vehicle)', 'Vehicle', '!None', '!None', '!Reference', 'Vehicle', 'Vehicle', 'Vehicle'],
        ['Allocation (2:1)', '–', '–', '–', '–', '2:1', '2:1', '!2:2:1']])
    comp += '<h3>Choosing topical studies · a short guide</h3>' + steplist([('Any new topical?', 'Local-tolerance package (Chapter 1).'), ('Possible systemic effect?', 'Maximal use PK (Chapters 2–3).'),
        ('Generic corticosteroid?', 'Vasoconstrictor BE (Chapter 4).'), ('Pivotal efficacy?', 'Twin vehicle-controlled trials (Chapters 5–7).'), ('Sensitive sites or children?', 'Stratify and include early (Chapter 6).')]) + '</section>\n'

    body = primer + '</section>\n' + foc + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The studies</p></div>\n' + c1 + c2 + c3 + c4 + c5 + c6 + c7 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'Skin as target and barrier'), ('calculator', 'TOOL', 'Calculator', 'Exposure margin'), ('infocus', 'IN FOCUS', 'Topicals', 'Seven items'),
           ('local-tolerance', 'CHAPTER 1', 'Local tolerance', 'Irritation, HRIPT, photosafety'), ('rux-must', 'CHAPTER 2', 'Ruxolitinib MUsT', 'Maximal use'), ('tap-must', 'CHAPTER 3', 'Tapinarof MUsT', 'Maximal use'),
           ('vca', 'CHAPTER 4', 'Vasoconstrictor assay', 'PD bioequivalence'), ('psoaring', 'CHAPTER 5', 'PSOARING', 'Twin pivotal'), ('dermis', 'CHAPTER 6', 'DERMIS', 'Twin pivotal'), ('true-ad', 'CHAPTER 7', 'TRuE-AD', 'Two strengths'),
           ('compare', 'PART THREE', 'Across the volume', 'Variability and a guide')]
    return page(16, 'Topical development', 'VOLUME 16 OF 16 · TOPICALS', 'Topical Drug Development',
                'The route-specific studies of a topical programme: local tolerance, maximal use PK, vasoconstrictor bioequivalence and three twin vehicle-controlled pivotal programmes.',
                [('s1', 'Active'), ('s3', 'Study phase / other'), ('s2', 'Vehicle / threshold')], toc, body, tool_js, ready)
