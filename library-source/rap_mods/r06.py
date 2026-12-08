import sys; sys.path.insert(0, './lib')
from tmd_rap import *

S = lambda doi, pmid: f' · doi:<a href="https://doi.org/{doi}">{doi}</a> · PMID {pmid}'

def build():
    primer = col(
        'For cytotoxic chemotherapy the maximum tolerated dose (MTD) made sense: more drug killed more tumour, and toxicity set the ceiling. Targeted agents and antibodies often saturate their target well below the MTD, so dosing at the MTD adds toxicity, dose reductions and discontinuations without adding benefit. FDA’s Oncology Center of Excellence started <b>Project Optimus</b> in 2021 to change this.',
        'FDA’s final guidance on dosage optimisation for oncology drugs (8 August 2024, replacing the January 2023 draft) expects sponsors to compare more than one dose — ideally in a randomised comparison — before or during registrational trials, and to justify the chosen dose with exposure–response, safety, tolerability and patient-reported data. Dose questions should be raised at end-of-phase 1 or end-of-phase 2 meetings (see <a href="rap-03.html">Module 3</a>).')
    primer += schem('From MTD to an optimised dose', [
        [B('Dose escalation', 'find the MTD or maximum administered dose', c='a1')],
        [B('Backfill / expansion at several doses', 'PK, PD, early activity', c='note')],
        [B('Randomised dose comparison', 'e.g. two doses, 40–100 patients', c='key')],
        [B('Exposure–response modelling', 'efficacy and toxicity', c='note')],
        [B('Registrational dose', 'justified, not just tolerated', c='end')]])
    primer += '<h3>How much does a lower dose reduce risk?</h3>' + col(
        'In the OPTIC exposure–safety model, each 15 mg increase in ponatinib dose raised the hazard of arterial occlusive events by a factor of 2.05 (95% CI 1.43–2.93). If the log-hazard is linear in dose, the relative hazard between two doses is 2.05<sup>(Δdose/15)</sup>. The calculator applies that relation to any dose pair and hazard ratio.')
    primer += '''
  <form class="calc tool" id="t6r" onsubmit="return false" aria-label="Exposure-scaled hazard">
    <p class="cgroup">Exposure–safety relationship</p>
    <div><label for="t6r-hr">Hazard ratio per dose step</label><input id="t6r-hr" type="number" min="0.1" step="0.01" value="2.05"></div>
    <div><label for="t6r-st">Dose step (mg)</label><input id="t6r-st" type="number" min="0.1" step="0.1" value="15"></div>
    <div><label for="t6r-hi">Higher dose (mg)</label><input id="t6r-hi" type="number" min="0" step="1" value="45"></div>
    <div><label for="t6r-lo">Lower dose (mg)</label><input id="t6r-lo" type="number" min="0" step="1" value="15"></div>
    <div class="out full" id="t6r-o" aria-live="polite"></div>
    <p class="note">Default: ponatinib arterial occlusive events, OPTIC model (Hanley et al. 2023). Assumes log-linear dose–hazard; illustrative outside the studied range.</p>
  </form>'''
    tool_js = r'''
  (function(){ if(!$('t6r')) return;
    function run(){ var hr=num('t6r-hr'), st=num('t6r-st'), hi=num('t6r-hi'), lo=num('t6r-lo'), o=$('t6r-o');
      if(!(hr>0&&st>0&&hi>=lo&&lo>=0)){ o.innerHTML='<p>Enter a positive HR and step, and higher ≥ lower dose.</p>'; return; }
      var r=Math.pow(hr,(hi-lo)/st);
      o.innerHTML='<div><b>'+f(r,2)+'×</b><span>hazard at '+hi+' vs '+lo+' mg</span></div><div><b>'+pct(1-1/r,0)+'</b><span>hazard reduction by dosing at '+lo+' mg</span></div>';
    }
    bindTool('t6r', run);
  })();'''

    yt = lambda a, b: [(y, str(y)) for y in range(a, b + 1)]
    c1 = case('ponatinib', 1, 'AA at 45 mg → arterial events → marketing suspended → randomised dose trial → response-based dosing', 'Ponatinib (Iclusig) · dose revisited after approval',
        'OPTIC model: Hanley MJ, et al. Clin Pharmacol Ther 2023;114:413–22' + S('10.1002/cpt.2956', 37219378) + ' · PACE vs OPTIC: Kantarjian HM, et al. Am J Hematol 2022;97:1419–26' + S('10.1002/ajh.26686', 36054756),
        [('US AA', '14 Dec 2012', '45 mg daily (PACE)'), ('Suspension', '31 Oct 2013', 'resumed with REMS 20 Dec 2013'), ('OPTIC design', '45 / 30 / 15 mg', 'reduce to 15 mg at ≤1% BCR::ABL1'), ('Serious AOE', '18% → 4%', 'PACE vs OPTIC 45-mg cohort')],
        schem('Ponatinib: the dose was the problem', [
            [B('PACE (single-arm Phase 2), 45 mg', 'MCyR 54% in CP-CML', c='a1')],
            [B('AA 14 Dec 2012', 'boxed warning: arterial occlusion', c='key')],
            [B('Higher arterial-event rates with follow-up', c='a2')],
            [B('Marketing suspended 31 Oct 2013 → resumed with REMS 20 Dec 2013', c='note')],
            [B('OPTIC (randomised dose trial)', '45 / 30 / 15 mg starting doses', c='a3')],
            [B('Label: 45 mg, reduce to 15 mg once BCR::ABL1 ≤1% (Dec 2020)', c='end')]]),
        gantt('Ponatinib: key dates', [
            ('Accelerated approval', '14 Dec 2012', 2012.95, 2012.95, 3, 'AA, 45 mg'),
            ('Marketing suspended', '31 Oct 2013', 2013.83, 2013.83, 2, 'suspended'),
            ('Marketing resumed', '20 Dec 2013', 2013.97, 2013.97, 3, 'REMS'),
            ('Full approval', '12 Dec 2016', 2016.95, 2016.95, 3, 'full'),
            ('Label with response-based dosing', '18 Dec 2020', 2020.96, 2020.96, 3, '45 → 15 mg')], 2012, 2021.6, yt(2012, 2021)),
        [('Indication', 'CML and Ph+ ALL resistant or intolerant to prior TKIs, including T315I'), ('Original dose', '45 mg once daily'), ('Dose trial', 'OPTIC (NCT02467270): randomised starting doses with response-based reduction'),
         ('Current CP-CML label', '45 mg, reduced to 15 mg on achieving ≤1% BCR::ABL1 (18 Dec 2020)')],
        col('PACE gave ponatinib 45 mg daily to patients resistant or intolerant to dasatinib or nilotinib, or with T315I. AA in December 2012 rested on a 54% major cytogenetic response rate in CP-CML, with a boxed warning for arterial occlusion (about 8% at the time). With longer follow-up the rate of arterial events rose, and FDA asked the sponsor to suspend marketing on 31 October 2013. Sales resumed on 20 December 2013 with a REMS, a narrower indication and a requirement to study dose.'),
        col('OPTIC randomised patients with CP-CML (resistant to ≥2 TKIs or with T315I) to starting doses of 45, 30 or 15 mg, with reduction to 15 mg once BCR::ABL1 fell to ≤1%. Exposure–response modelling found higher exposure raised the chance of molecular response but also the hazard of arterial occlusive events (HR 2.05 per 15 mg). Simulated ≥MR2 at 12 months was 40.4%, 34% and 25.2% for the three starting doses.') +
        bars('PACE (fixed 45 mg) vs OPTIC 45-mg cohort (response-based), 24 months', [('≤1% BCR::ABL1', [('PACE (n = 257)', 46, 2, None, ''), ('OPTIC (n = 93)', 57, 1, None, '')]),
            ('Serious arterial occlusive events', [('PACE', 18, 2, None, ''), ('OPTIC', 4, 1, None, '')])], xmax=75, unit='%', step=25, note='Cross-trial comparison (Kantarjian et al. 2022); populations limited to patients with prior second-generation TKI.'),
        col('FDA granted full approval on 12 December 2016, and the 18 December 2020 label adopted response-based dosing for CP-CML: start at 45 mg and reduce to 15 mg on reaching ≤1% BCR::ABL1.'),
        [('Approving at the MTD can store up trouble.', 'Toxicity emerged with longer exposure at 45 mg.'),
         ('A randomised dose trial resolved it.', 'OPTIC is the template Project Optimus now asks for before approval.'),
         ('Response-based de-escalation is a design option.', 'High dose to induce response, lower dose to maintain it.')],
        ('Cross-trial comparison', 'PACE vs OPTIC rates are not from a randomised comparison; follow-up and populations differed.'),
        ['Hanley MJ, et al. Clin Pharmacol Ther 2023;114:413–22. doi:10.1002/cpt.2956', 'Kantarjian HM, et al. Am J Hematol 2022;97:1419–26. doi:10.1002/ajh.26686', 'FDA Drug Safety Communications on Iclusig (Oct–Dec 2013).'],
        h_basis='Phase 2 (PACE) and the safety problem', h_conf='The randomised dose trial (OPTIC)')

    c2 = case('soto-dose', 2, 'AA at 960 mg → required randomised comparison with 240 mg → dose kept', 'Sotorasib (Lumakras) · a post-marketing dose comparison',
        'CodeBreaK 100: Skoulidis F, et al. N Engl J Med 2021' + S('10.1056/NEJMoa2103695', 34096690) + ' · FDA ODAC materials and CRL coverage (2023–24)',
        [('AA dose', '960 mg daily', '28 May 2021'), ('PMR', '960 vs 240 mg', 'randomised comparison'), ('Outcome', 'PMR fulfilled', '960 mg remains'), ('ORR at approval', '36%', 'BICR, n = 124')],
        schem('Sotorasib: dose question deferred to after approval', [
            [B('Phase 1 escalation; 960 mg chosen', c='a1')],
            [B('AA 28 May 2021 at 960 mg', 'PMR: randomised 960 vs 240 mg', c='key')],
            [B('Dose-comparison study', c='a3')],
            [B('FDA confirms dose PMR fulfilled; 960 mg remains', c='end')]]),
        gantt('Sotorasib dose: key dates', [('Accelerated approval', '28 May 2021', 2021.41, 2021.41, 3, 'AA'), ('CRL coverage confirming dose PMR', 'Jan 2024', 2024.0, 2024.0, 'n', 'PMR fulfilled')], 2021, 2024.5, yt(2021, 2024)),
        [('Approved dose', '960 mg once daily'), ('Post-marketing requirement', 'Randomised comparison of 960 mg and 240 mg'), ('Result', 'FDA review confirmed the dose-comparison PMR; dose unchanged ' + tv('240 mg arm figures not checked'))],
        col('Sotorasib was approved on response data at 960 mg. Because a lower dose might work as well with less toxicity, FDA required a randomised comparison of 960 mg vs 240 mg after approval.'),
        col('FDA’s review in the 2023–24 confirmatory cycle confirmed the dose-comparison post-marketing requirement; 960 mg remained the labelled dose.'),
        col('The dose question was settled; the separate question of clinical benefit (CodeBreaK 200) is covered in <a href="rap-07.html#sotorasib">Module 7, Case 7</a>.'),
        [('Deferring the dose question is possible but risky.', 'Under the 2024 guidance FDA prefers dose comparison before registration.'),
         ('A lower dose does not always win.', 'Here the higher dose was retained.')],
        ('Data detail', 'The efficacy and safety figures of the 240 mg arm were not checked for this page.'),
        ['Skoulidis F, et al. N Engl J Med 2021;384:2371–81. doi:10.1056/NEJMoa2103695', 'FDA. Optimizing the dosage of human prescription drugs and biological products for the treatment of oncologic diseases (Aug 2024).'],
        h_basis='The approval dose', h_conf='The dose comparison')

    comp = part('compare', 'Part three · Applying Optimus', 'Dose-justification checklist',
        table(['Question', 'Ponatinib', 'Sotorasib', 'Belantamab (Module 7)'], [
            ['Doses compared before approval?', 'No (45 mg only)', 'No (960 mg)', 'Yes: 2.5 vs 3.4 mg/kg randomised in DREAMM-2'],
            ['Post-approval dose work', 'OPTIC randomised', 'PMR 960 vs 240 mg', '—'],
            ['Result', 'Response-based reduction to 15 mg', 'Dose unchanged', 'Lower dose (2.5 mg/kg) chosen']]) +
        '<h3>What to bring to an end-of-phase meeting</h3>' + steplist([
            ('Exposure–response for efficacy and toxicity.', 'Across all doses tested.'), ('At least two doses with clinical data.', 'Ideally randomised.'),
            ('Tolerability over time.', 'Dose reductions, interruptions and discontinuations.'), ('Patient-reported outcomes.', 'Low-grade chronic toxicity matters.'), ('A rationale for the registrational dose.', 'Not only “the MTD”.')]))

    body = part('primer', 'Part one · Primer', 'Why the maximum tolerated dose is no longer enough', primer) + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · Doses revisited</p></div>\n' + c1 + c2 + comp
    toc = [('primer', 'PART ONE', 'Primer', 'Guidance and an exposure–hazard calculator'), ('ponatinib', 'CASE 1', 'Ponatinib', 'Suspension, then OPTIC'), ('soto-dose', 'CASE 2', 'Sotorasib', '960 vs 240 mg'), ('compare', 'PART THREE', 'Checklist', 'Dose justification')]
    return page(6, 'Project Optimus', 'MODULE 6 OF 10 · DOSE JUSTIFICATION', 'Dose Justification and Project Optimus',
                'Why regulators now ask for randomised dose comparisons in oncology, told through ponatinib (approved at 45 mg, suspended, then re-dosed after the OPTIC trial) and sotorasib (a required post-approval comparison of 960 and 240 mg).',
                [('s1', 'Optimised / lower dose'), ('s2', 'Original / higher dose'), ('s3', 'Approved')], toc, body, tool_js)
