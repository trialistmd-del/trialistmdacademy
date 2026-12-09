from tmd_md import *  # noqa


def concept_svg():
    a = Ax(W=740, H=320, xlim=(0, 72), ylim=(0, 6), l=60, r=210, b=48)
    a.axes(xticks=[0, 12, 24, 36, 48, 60, 72], yticks=[0, 1, 2, 3, 4, 5, 6], xlabel='Weeks', ylabel='Worsening of disease score')
    a.vline(36, cls='ref', label='Delayed-start group begins drug', dy=14)
    a.path([0, 36, 72], [0, 3.0, 4.5], color=C3, dash='6 4', w=2)
    a.path([0, 36, 72], [0, 3.0, 3.0], color=C2, dash='6 4', w=0)
    a.path([36, 42, 72], [3.0, 2.2, 3.5], color=C2, dash='6 4', w=2)
    a.path([0, 36, 72], [0, 2.0, 3.5], color=C1, w=2.5)
    a.legend([(C1, 'Early start', 'line'), (C2, 'Delayed: symptomatic drug', 'dash'), (C3, 'Delayed: disease-modifying', 'dash')], x=a.l + a.pw + 8, y=a.t + 10)
    a.text(a.l + a.pw + 8, a.t + 80, 'Gap persists', cls='lbl s', data=False)
    a.text(a.l + a.pw + 8, a.t + 96, 'only if the drug', cls='lbl s', data=False)
    a.text(a.l + a.pw + 8, a.t + 112, 'modifies disease', cls='lbl s', data=False)
    return a.svg('Delayed-start design: symptomatic vs disease-modifying patterns')


def build():
    toc = [('what', '01', 'The disease-modification problem', 'Symptoms vs course'),
           ('design', '02', 'How a delayed-start trial works', 'Two phases, three tests'),
           ('adagio', '03', 'Real trial: ADAGIO', 'Rasagiline in early Parkinson\'s disease'),
           ('limits', '04', 'Limits and later uses', 'What can go wrong'),
           ('traps', '05', 'Traps and checklist', 'Reading a delayed-start result')]
    body = part('what', 'Introduction', 'The disease-modification problem',
        col('<p>In slowly progressive diseases such as Parkinson\'s or Alzheimer\'s disease, a drug that improves symptoms and a drug that slows the underlying disease both make patients score better than placebo. A standard parallel trial cannot tell them apart. The <b>delayed-start</b> (randomised start) design tries to.</p>'),
        figure('Expected patterns in a delayed-start trial', concept_svg(), 'Illustrative curves, not trial data. Higher = worse.', sim=False))
    body += part('design', 'Design', 'How a delayed-start trial works',
        schem('Delayed-start design', [
            [B('Randomise', 'early start vs delayed start', c='key')],
            [B('Early start, phase 1', 'active drug', c='a1'), B('Delayed start, phase 1', 'placebo-controlled', c='a2')],
            [B('Early start, phase 2', 'active drug continues', c='a1'), B('Delayed start, phase 2', 'switches to active drug', c='a1')],
            [B('Does the early-start advantage persist?', 'if yes, the effect is consistent with disease modification', c='end')]]),
        steplist([('Phase 1 test', 'Early start is better than placebo (slope of worsening) — shows the drug does something.'),
                  ('End-of-study test', 'At the end of phase 2, early start is still better than delayed start — the delayed group has not caught up.'),
                  ('Slope non-inferiority test', 'In late phase 2, the two groups worsen in parallel — the gap is stable, not closing, so it is not just a lag.')]),
        callout('<b>Why a symptomatic drug fails the test.</b> Once the delayed-start group receives a purely symptomatic drug, it gains the same symptom benefit and catches up. A persistent gap means the time on drug changed the disease course.'))
    body += part('adagio', 'Real trial', 'ADAGIO: rasagiline in early Parkinson\'s disease',
        trial('ADAGIO', 'Double-blind, placebo-controlled, delayed-start · 1176 untreated patients with early Parkinson\'s disease · 72 weeks', [
            ('Design', 'Rasagiline 1 mg or 2 mg/day for 72 weeks (early start) vs placebo for 36 weeks then rasagiline 1 mg or 2 mg for 36 weeks (delayed start)'),
            ('Endpoints', 'Three hierarchical UPDRS tests, as above; all three had to be met'),
            ('1 mg: phase 1 slope', '0.09 vs 0.14 points/week (P=0.01)'),
            ('1 mg: week 72', 'Worsening 2.82 vs 4.52 points, early vs delayed start (P=0.02)'),
            ('1 mg: late slopes', '0.085 vs 0.085 points/week, non-inferior (P&lt;0.001)'),
            ('2 mg', 'Failed: week-72 change 3.47 vs 3.11 points (P=0.60)')],
            'The 1 mg dose met all three tests but the 2 mg dose did not, and the 1.7-point difference on a 176-point scale is of uncertain clinical importance. Regulators did not grant a disease-modification claim. A positive design does not overcome inconsistent dose findings.',
            f'Olanow CW, et al. <i>N Engl J Med</i> 2009;361:1268–1278. {doi("10.1056/NEJMoa0809335")}',
            extra=bars('ADAGIO: UPDRS worsening from baseline to week 72 (published)', [
                ('Rasagiline 1 mg', [(2.82, C1, 'Early start'), (4.52, C2, 'Delayed start')]),
                ('Rasagiline 2 mg', [(3.47, C1, 'Early start'), (3.11, C2, 'Delayed start')])], 'UPDRS points (higher = worse)', 6,
                fmt=lambda v: f'{v:g}', note='Source: Olanow 2009.')))
    body += part('limits', 'Limits', 'Limits and later uses',
        table(['Limitation', 'Why it matters'], [
            ['Drop-out before phase 2', 'Patients who worsen on placebo leave or start rescue therapy; the delayed-start group that remains is healthier, which narrows the gap. Pre-specified handling of missing data is essential.'],
            ['Unblinding at the switch', 'If side effects reveal assignment, behaviour and ratings change.'],
            ['Phase 2 too short', 'A slow symptomatic catch-up may be mistaken for a persistent gap.'],
            ['Clinical relevance', 'A small but persistent difference may not matter to patients.']]),
        col('<p>Delayed-start analyses have since been used in Alzheimer\'s disease (open-label extensions of amyloid antibody trials, where placebo patients start drug later) and in amyotrophic lateral sclerosis. These extensions are open-label, so they are weaker than a planned double-blind delayed-start phase.</p>'))
    body += part('traps', 'Pitfalls', 'Traps and a checklist',
        traps(['Reading any early-start advantage as "disease modification" without the slope test.', 'Ignoring differential drop-out in phase 1.',
               'Comparing open-label extension data as if they were randomised.', 'Overlooking dose inconsistency, as in ADAGIO.']),
        checklist(['Were the hierarchical tests pre-specified?', 'How long were phase 1 and phase 2, relative to the expected symptomatic onset?', 'How was missing data handled?',
                   'Was the switch blinded?', 'Is the size of the persistent difference clinically meaningful?']),
        refs(['Leber P. Observations and suggestions on antidementia drug development. <i>Alzheimer Dis Assoc Disord</i> 1996;10(suppl 1):31–35.',
              'D\'Agostino RB Sr. The delayed-start study design. <i>N Engl J Med</i> 2009;361:1304–1306.',
              'Olanow CW, et al. ADAGIO. <i>N Engl J Med</i> 2009;361:1268–1278.',
              'Clarke CE. Are delayed-start design trials to show neuroprotection in Parkinson\'s disease fundamentally flawed? <i>Mov Disord</i> 2008;23:784–789.']))
    return page(11, 'Delayed-Start Designs: Testing for Disease Modification',
                'How the delayed-start (randomised start) design separates symptomatic benefit from disease modification, the three hierarchical tests, what ADAGIO found with rasagiline, and why its result was not accepted as proof.',
                toc, body)
