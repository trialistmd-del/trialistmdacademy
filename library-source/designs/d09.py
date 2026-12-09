from tmd_md import *  # noqa


def build():
    toc = [('what', '01', 'Why drop arms?', 'Many candidates, one control'),
           ('mams', '02', 'How MAMS designs work', 'Stages, intermediate outcomes, stopping rules'),
           ('tb', '03', 'Real trials in tuberculosis', 'MAMS-TB and TB-PRACTECAL'),
           ('recovery', '04', 'Real trial: RECOVERY', 'A platform that dropped and added arms'),
           ('error', '05', 'Error control and bias', 'What regulators look for'),
           ('traps', '06', 'Traps and checklist', 'Reading a drop-the-arm trial')]
    body = part('what', 'Introduction', 'Why drop arms?',
        col('<p>When several candidate treatments exist, testing each in its own two-arm trial is slow and wastes patients on separate control groups. A <b>multi-arm</b> trial compares several experimental arms with one shared control. A <b>multi-arm multi-stage (MAMS)</b> or <b>drop-the-arm</b> design adds planned interim analyses at which arms that are not showing enough promise are closed, so later patients go only to arms still in contention. The oncology library\'s STAMPEDE module covers the best-known cancer example; this module shows the design outside oncology.</p>'),
        schem('A two-stage drop-the-arm (MAMS) design', [
            [B('Stage 1', 'randomise to control + 4 experimental arms', 'then interim: intermediate outcome vs a pre-set threshold', c='key')],
            {'boxes': [B('Control', 'continues', c='a2'), B('Arm A', 'dropped', c='note'), B('Arm B', 'continues', c='a1'), B('Arm C', 'dropped', c='note'), B('Arm D', 'continues', c='a1')]},
            [B('Stage 2', 'control + arms B and D, recruitment continues', c='key')],
            [B('Final analysis', 'definitive outcome; family-wise error controlled', c='end')]]))
    body += part('mams', 'Mechanics', 'How MAMS designs work',
        steplist([('Pre-specified stages and thresholds', 'Each interim compares every arm with control on an intermediate outcome (for example culture conversion, or failure-free survival when the final outcome is survival). An arm continues only if its hazard ratio or difference passes a pre-set bar, often lenient early (p&lt;0.5) and stricter later.'),
                  ('Shared control', 'Control patients are compared only with patients randomised to each arm at the same time (concurrent controls), because practice and case mix drift over time.'),
                  ('Seamless phase 2/3', 'Stage 1 can act as phase 2 (select) and stage 2 as phase 3 (confirm) within one protocol, with stage 1 patients counted in the final analysis if pre-specified.'),
                  ('Adding arms', 'A platform keeps the protocol open and adds new arms as candidates appear, which RECOVERY and STAMPEDE both did.')]),
        callout('<b>Dropping is for futility, not efficacy.</b> Most MAMS designs stop arms that look unpromising. Stopping an arm early because it looks very effective is also possible, but needs its own boundaries.'))
    body += part('tb', 'Real trials', 'Tuberculosis: MAMS-TB and TB-PRACTECAL',
        col('<p>Module 1 used these trials to show allocation ratios and stratification. Here the point is arm selection.</p>'),
        trial('MAMS-TB', 'Open-label, multi-arm multi-stage · newly diagnosed drug-sensitive pulmonary TB · South Africa and Tanzania', [
            ('Arms', 'Control (standard HRZE) vs four 12-week experimental regimens: rifampicin 35 mg/kg; rifampicin 20 mg/kg + moxifloxacin; rifampicin 20 mg/kg + SQ109; rifampicin 10 mg/kg + SQ109; ratio 1:1:1:1:2 with the larger control'),
            ('Randomised', '365 patients'),
            ('Interim analysis', 'Recruitment stopped in both SQ109 arms because prespecified efficacy thresholds were not met'),
            ('Final result', 'Rifampicin 35 mg/kg: faster stable culture conversion in liquid media (median 48 vs 62 days; adjusted HR 1.78, 95% CI 1.22–2.58); other arms not faster')],
            'Two of four candidates were removed early, saving patients, and the high-dose rifampicin signal was carried forward into later phase 3 trials.',
            f'Boeree MJ, et al. <i>Lancet Infect Dis</i> 2017;17:39–49. {doi("10.1016/S1473-3099(16)30274-2")}'),
        trial('TB-PRACTECAL', 'Open-label, seamless phase 2b/3, multi-arm · rifampicin-resistant pulmonary TB · Uzbekistan, Belarus, South Africa', [
            ('Stage 1', 'Four arms: standard care vs 24-week BPaL, BPaL + clofazimine (BPaLC), BPaL + moxifloxacin (BPaLM)'),
            ('Selection', 'BPaLM proceeded to stage 2 against standard care'),
            ('Stage 2 primary outcome', 'Unfavourable outcome at 72 weeks; non-inferiority margin 12 points'),
            ('Result (2022 report, mITT)', '11% BPaLM vs 48% standard care; risk difference −37 points (96.6% CI −53 to −22). Grade ≥3 or serious AEs 19% vs 59%'),
            ('Final report (2024, mITT)', '12% vs 41%; risk difference −29.2 points')],
            'Selection and confirmation in one protocol shortened the route from four candidate regimens to a WHO-endorsed 6-month regimen. Recruitment stopped early after the data safety monitoring board review, which made the confidence interval wide.',
            f'Nyang\'wa BT, et al. <i>N Engl J Med</i> 2022;387:2331–2343 ({doi("10.1056/NEJMoa2117166")}); <i>Lancet Respir Med</i> 2024;12:117–128 ({doi("10.1016/S2213-2600(23)00389-2")}).'))
    body += part('recovery', 'Real trial', 'RECOVERY: a platform that dropped and added arms',
        trial('RECOVERY', 'Randomised, open-label, adaptive platform · patients hospitalised with COVID-19 · UK and international sites · from March 2020', [
            ('Design', 'Usual care vs several treatments at once (dexamethasone, hydroxychloroquine, lopinavir-ritonavir, azithromycin, later tocilizumab and others); simple eligibility, one primary outcome (28-day mortality), data collection on one web form'),
            ('Dropped arm: hydroxychloroquine', '1561 vs 3155; enrolment closed in June 2020 after interim analysis showed lack of efficacy; 28-day death 27.0% vs 25.0% (rate ratio 1.09, 95% CI 0.97–1.23)'),
            ('Winning arm: dexamethasone 6 mg', '2104 vs 4321; 28-day death 22.9% vs 25.7% (age-adjusted rate ratio 0.83, 95% CI 0.75–0.93)'),
            ('By respiratory support', 'Ventilated 29.3% vs 41.4% (RR 0.64); oxygen only 23.3% vs 26.2% (RR 0.82); no oxygen 17.8% vs 14.0% (RR 1.19, 0.92–1.55)')],
            'A shared protocol let a cheap steroid be confirmed and an ineffective drug be dropped within about 100 days. The subgroup pattern, pre-specified by respiratory support, changed practice: dexamethasone for patients needing oxygen, not for those who do not.',
            f'RECOVERY Collaborative Group. <i>N Engl J Med</i> 2021;384:693–704 ({doi("10.1056/NEJMoa2021436")}); <i>N Engl J Med</i> 2020;383:2030–2040 ({doi("10.1056/NEJMoa2022926")}).',
            extra=bars('RECOVERY: 28-day mortality with dexamethasone, by respiratory support at randomisation (published)', [
                ('Invasive ventilation', [(29.3, C1, 'Dexamethasone'), (41.4, C2, 'Usual care')]),
                ('Oxygen only', [(23.3, C1, 'Dexamethasone'), (26.2, C2, 'Usual care')]),
                ('No oxygen', [(17.8, C1, 'Dexamethasone'), (14.0, C2, 'Usual care')])], '28-day mortality', 50, vfmt=lambda v: f'{v:.1f}%',
                note='Source: RECOVERY Collaborative Group, N Engl J Med 2021.')))
    body += part('error', 'Statistics', 'Error control and bias',
        table(['Issue', 'Why it matters', 'How good trials handle it'], [
            ['Multiplicity', 'Several arms and several looks raise the chance of a false positive', 'Pre-specified, simulated operating characteristics; family-wise error control where the arms are alternative options for the same claim (FDA 2019 adaptive design guidance)'],
            ['Selection bias in the winner', 'The arm chosen because it looked best is likely to overestimate its effect', 'Confirm in stage 2 with new patients, or use bias-adjusted estimates'],
            ['Time trends', 'Care and case mix change over a long platform', 'Compare only with concurrent controls; adjust for calendar period'],
            ['Intermediate outcome', 'A bad surrogate drops good arms or keeps bad ones', 'Use an outcome shown to correlate with the final outcome, with a lenient early threshold']]))
    body += part('traps', 'Pitfalls', 'Traps and a checklist',
        traps(['Reading a "continued to stage 2" decision as proof of efficacy: it is only a screening decision.', 'Pooling non-concurrent control patients with later arms.',
               'Ignoring that a stopped arm\'s point estimate is unreliable and often biased downward.', 'Treating the winner\'s stage 1 effect size as the expected effect in practice.']),
        checklist(['How many arms and stages, with what thresholds at each interim?', 'Intermediate and final outcomes, and how well they are linked?', 'Are comparisons with concurrent controls only?',
                   'How was type I error controlled, and were operating characteristics simulated?', 'Were dropped arms reported in full?']),
        refs(['Royston P, Parmar MKB, Qian W. Novel designs for multi-arm clinical trials with survival outcomes with an application in ovarian cancer. <i>Stat Med</i> 2003;22:2239–2256.',
              'Parmar MKB, et al. More multiarm randomised trials of superiority are needed. <i>Lancet</i> 2014;384:283–284.',
              'US FDA. Adaptive designs for clinical trials of drugs and biologics. Guidance for industry, 2019. US FDA. Master protocols for drug and biological product development. Draft guidance, 2023.',
              'Boeree MJ, et al. MAMS-TB. <i>Lancet Infect Dis</i> 2017;17:39–49.', 'RECOVERY Collaborative Group. <i>N Engl J Med</i> 2021;384:693–704.']))
    return page(9, 'Drop-the-Arm and Multi-Arm Multi-Stage Designs',
                'How multi-arm trials share a control and drop unpromising arms at planned interim analyses, with real examples from tuberculosis (MAMS-TB, TB-PRACTECAL) and COVID-19 (RECOVERY), and what to check about error control and bias.',
                toc, body)
