from tmd_md import *  # noqa


def build():
    toc = [('what', '01', 'Switching and interchangeability', 'Two different questions'),
           ('designs', '02', 'Switching designs', 'Single switch, multiple switch'),
           ('norswitch', '03', 'NOR-SWITCH', 'One switch, six diseases'),
           ('voltaire', '04', 'VOLTAIRE-X and EGALITY', 'Multiple switches and PK'),
           ('reg', '05', 'Regulation', 'Interchangeable status in the US, Europe and elsewhere'),
           ('traps', '06', 'Traps and checklist', 'Nocebo, open-label switches and margins')]
    body = part('what', 'Introduction', 'Switching and interchangeability: two different questions',
        col('<p>Once a biosimilar is approved, two practical questions follow. <b>Switching</b>: can a patient who is stable on the reference product be moved to the biosimilar (once, by the prescriber) without loss of effect or new safety problems? <b>Interchangeability</b>: can a pharmacist substitute the biosimilar for the reference, possibly back and forth, without asking the prescriber? In the US, interchangeability was a separate legal designation that historically required evidence that alternating between products several times carried no greater risk than staying on the reference.</p>'))
    body += part('designs', 'Designs', 'Switching study designs',
        schem('Multiple-switch interchangeability design (e.g. VOLTAIRE-X)', [
            [B('Patients stabilised on reference product', 'lead-in', c='key')],
            [B('Continuous arm', 'reference throughout', c='a2'), B('Switching arm', 'reference → biosimilar → reference → biosimilar', c='a1')],
            [B('Primary endpoint after the last switch', 'steady-state AUCτ and Cmax ratio, 90% CI within 80–125%', c='end')]]),
        table(['Design', 'Question', 'Typical primary endpoint'], [
            ['Single switch (e.g. NOR-SWITCH)', 'Is one non-medical switch non-inferior to staying on the reference?', 'Disease worsening or remission; non-inferiority margin'],
            ['Multiple alternating switches (e.g. VOLTAIRE-X)', 'Does alternating change exposure, immunogenicity or safety?', 'PK after the final switch (AUC, Cmax), plus safety and immunogenicity'],
            ['Switch embedded in an equivalence trial (e.g. EGALITY extension)', 'Does repeated switching change efficacy or immunogenicity?', 'Efficacy and ADA in switched vs continued patients']]),
        callout('<b>Why PK, not efficacy?</b> Exposure is the most sensitive and fastest-changing signal of immunogenicity-driven differences. Efficacy in stable patients changes slowly and noisily.'))
    body += part('norswitch', 'Real trial', 'NOR-SWITCH: one switch across six diseases',
        trial('NOR-SWITCH', 'Phase 4, randomised, double-blind, non-inferiority · 40 Norwegian centres · 52 weeks · funded by the Norwegian government', [
            ('Population', 'Adults stable on originator infliximab for ≥6 months: Crohn\'s disease 32%, ulcerative colitis 19%, spondyloarthritis 19%, rheumatoid arthritis 16%, psoriatic arthritis 6%, plaque psoriasis 7%'),
            ('Randomised', '482 patients, 1:1 to continue originator or switch to CT-P13 at the same dose; per-protocol set 408'),
            ('Primary endpoint', 'Disease worsening over 52 weeks; non-inferiority margin 15 percentage points'),
            ('Result', 'Worsening 53/202 (26%) originator vs 61/206 (30%) CT-P13; adjusted difference −4.4% (95% CI −12.7 to 3.9), within the margin'),
            ('Safety', 'Serious AEs 10% vs 9%; AEs leading to discontinuation 4% vs 3%')],
            'A single non-medical switch was non-inferior, which supported large national switching programmes. The trial was not powered for each disease separately, so disease-level conclusions are limited.',
            f'Jørgensen KK, et al. <i>Lancet</i> 2017;389:2304–2316. {doi("10.1016/S0140-6736(17)30068-5")}',
            extra=bars('NOR-SWITCH: disease worsening at 52 weeks (per-protocol, published)', [('Disease worsening', [(26, C2, 'Originator infliximab'), (30, C1, 'Switched to CT-P13')])],
                       'Patients with worsening', 40, note='Adjusted difference −4.4% (95% CI −12.7 to 3.9); margin 15 points. Source: Jørgensen 2017.')))
    body += part('voltaire', 'Real trials', 'VOLTAIRE-X and EGALITY: multiple switches',
        trial('VOLTAIRE-X (adalimumab-adbm, BI 695501)', 'Randomised, double-blind interchangeability study · chronic plaque psoriasis', [
            ('Design', 'After a lead-in on reference adalimumab, patients either continued it or switched three times between reference and adalimumab-adbm'),
            ('Treated', '238 patients: switching 118, continuous 120'),
            ('Primary endpoint', 'PK after the last switch (weeks 30–32)'),
            ('Result', 'AUCτ ratio 105.2% (90.2% CI 96.6–114.6); Cmax ratio 101.1% (93.3–109.7), both within 80–125%. PASI scores, safety and immunogenicity similar'),
            ('Outcome', 'Supported the first FDA interchangeable designation for an adalimumab biosimilar (Cyltezo)')],
            'For interchangeability, the regulator asked about exposure after repeated alternation, the scenario that pharmacy-level substitution creates.',
            f'Menter A, et al. <i>Am J Clin Dermatol</i> 2022;23:719–728. {doi("10.1007/s40257-022-00708-w")}'),
        trial('EGALITY (GP2015, etanercept biosimilar)', 'Randomised, double-blind equivalence trial with a multiple-switch period · moderate-to-severe plaque psoriasis', [
            ('Switching period', 'Responders re-randomised to continue their product or to undergo repeated switches between GP2015 and originator etanercept'),
            ('Result', 'PASI 50/75/90 responses and percentage change in PASI similar in switched and continued groups at all time points'),
            ('Safety', 'Treatment-emergent AEs 36.7% switched vs 34.9% continued; no binding anti-drug antibodies in either group in the switching period')],
            'A switching period can be built into the original equivalence trial, giving early evidence without a separate study.',
            f'Gerdes S, et al. <i>J Eur Acad Dermatol Venereol</i> 2018;32:420–427. {doi("10.1111/jdv.14605")}'))
    body += part('reg', 'Regulation', 'Interchangeable status today',
        col('<p>In <b>June 2024</b> FDA issued draft guidance stating that switching studies are generally no longer needed to support an interchangeability designation, because analytical and PK data are more sensitive and accumulated switching data have shown no safety signal. FDA\'s October 2025 announcements went further, describing all US biosimilars as candidates for interchangeability. Pharmacy substitution remains governed by individual US states.</p>',
            '<p>In the EU, EMA and the Heads of Medicines Agencies stated in 2022 that EU-approved biosimilars are interchangeable with their reference product and with each other. Pharmacy-level automatic substitution remains a national decision. Other regulators, including India\'s CDSCO under its similar-biologics guidelines, follow their own rules, so check local requirements.</p>'))
    body += part('traps', 'Pitfalls', 'Traps and a checklist',
        traps(['Open-label switches: patients who know they were switched report more symptoms (a nocebo effect), and some switch back. Blinded trials like NOR-SWITCH avoid this.',
               'Reading non-inferiority with a 15-point margin as "identical": the interval allowed up to 12.7 points more worsening in NOR-SWITCH.',
               'Assuming results in one disease apply to every disease in a pooled trial.', 'Confusing a prescriber-led single switch with pharmacy-level alternation.']),
        checklist(['Single or multiple switches, blinded or open?', 'Primary endpoint: PK, efficacy or both?', 'Margin and its justification?', 'Immunogenicity after switching?', 'Which regulatory framework applies where the product will be used?']),
        refs(['Jørgensen KK, et al. NOR-SWITCH. <i>Lancet</i> 2017;389:2304–2316.', 'Menter A, et al. VOLTAIRE-X. <i>Am J Clin Dermatol</i> 2022;23:719–728.',
              'Gerdes S, et al. EGALITY switching. <i>J Eur Acad Dermatol Venereol</i> 2018;32:420–427.',
              'US FDA. Considerations in demonstrating interchangeability with a reference product: update. Draft guidance, June 2024.',
              'EMA and HMA. Statement on the scientific rationale supporting interchangeability of biosimilar medicines in the EU. September 2022.']))
    return page(8, 'Switching and Interchangeability Studies',
                'How single-switch and multiple-switch studies are designed, what NOR-SWITCH, VOLTAIRE-X and EGALITY showed, and how US, EU and other regulators now treat biosimilar switching and interchangeability.',
                toc, body)
