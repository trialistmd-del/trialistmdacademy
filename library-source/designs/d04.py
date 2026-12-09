from tmd_md import *  # noqa

TOOL_JS = r'''
  bindTool('xover', function(){
    var n=num('xo-n'), rho=num('xo-r');
    if(!(n>0&&rho>=0&&rho<1)){ $('xo-out').innerHTML=''; return; }
    var nx=Math.ceil(n*(1-rho)/2);
    $('xo-out').innerHTML='<div class="hi"><b>'+nx+'</b><span>Patients needed in a 2×2 crossover</span></div><div><b>'+n+'</b><span>Patients in the parallel trial (both arms)</span></div><div><b>'+(100*(1-nx/n)).toFixed(0)+'%</b><span>Fewer patients</span></div>';
  });
'''


def seq_svg():
    W, H = 640, 190
    o = []
    for r, (lab, a, b, ca, cb) in enumerate((('Sequence AB', 'Drug A', 'Drug B', 'var(--s1)', 'var(--s2)'), ('Sequence BA', 'Drug B', 'Drug A', 'var(--s2)', 'var(--s1)'))):
        y = 40 + r * 70
        o.append(f'<text class="lbl b" x="8" y="{y + 26}">{lab}</text>')
        o.append(f'<rect x="120" y="{y}" width="60" height="40" rx="8" fill="var(--band)" stroke="var(--muted)"/><text class="lbl s" x="150" y="{y + 25}" text-anchor="middle">Run-in</text>')
        o.append(f'<rect x="190" y="{y}" width="170" height="40" rx="8" fill="{ca}" opacity=".85"/><text class="lbl b" x="275" y="{y + 25}" text-anchor="middle" style="fill:var(--surface)">{a}</text>')
        o.append(f'<rect x="368" y="{y}" width="80" height="40" rx="8" fill="var(--band)" stroke="var(--muted)" stroke-dasharray="4 3"/><text class="lbl s" x="408" y="{y + 25}" text-anchor="middle">Washout</text>')
        o.append(f'<rect x="456" y="{y}" width="170" height="40" rx="8" fill="{cb}" opacity=".85"/><text class="lbl b" x="541" y="{y + 25}" text-anchor="middle" style="fill:var(--surface)">{b}</text>')
    o.append('<text class="lbl" x="275" y="28" text-anchor="middle">Period 1</text><text class="lbl" x="541" y="28" text-anchor="middle">Period 2</text>')
    o.append('<text class="lbl s" x="370" y="182" text-anchor="middle">Each patient is randomised to a sequence and receives both treatments; comparisons are within-patient.</text>')
    return f'<svg class="schem" viewBox="0 0 {W} {H}" role="img" aria-label="2 by 2 crossover design">' + ''.join(o) + '</svg>'


def build():
    toc = [('what', '01', 'Each patient is their own control', 'The AB/BA design'),
           ('when', '02', 'When crossover works', 'Stable, chronic, reversible'),
           ('carry', '03', 'Carryover, period and washout', 'The three hazards'),
           ('calc', '04', 'Calculator', 'How many fewer patients?'),
           ('gilron', '05', 'Real trial', 'Gabapentin, nortriptyline and the combination'),
           ('variants', '06', 'Variants', 'Latin squares, replicate and multi-period designs'),
           ('traps', '07', 'Traps and checklist', 'Analysing within-patient data')]
    body = part('what', 'Introduction', 'Each patient is their own control',
        col('<p>In a <b>crossover</b> trial, each patient receives two or more treatments in sequence, and the order is randomised. In the classic 2×2 (AB/BA) design, half the patients get A then B and half get B then A, usually with a washout period between. Treatments are compared <b>within</b> each patient, so the large differences between patients drop out of the comparison.</p>',
            '<p>The payoff is efficiency. If outcomes in the same patient are correlated (correlation ρ between periods), a crossover needs roughly (1 − ρ)/2 as many patients as a parallel trial with the same precision. With ρ = 0.6, that is a fifth of the patients.</p>'),
        figure('The 2×2 (AB/BA) crossover design', seq_svg(), 'Diagram, not data.', sim=False))
    body += part('when', 'Suitability', 'When crossover works',
        steplist([('Chronic, stable condition', 'The disease must be the same at the start of each period: chronic pain, hypertension, asthma, epilepsy, healthy-volunteer PK. Not acute illness, and not conditions that are cured or progress quickly.'),
                  ('Reversible, fairly rapid treatment effect', 'The effect must start within the period and disappear in the washout. Disease-modifying or curative treatments are unsuitable.'),
                  ('Outcome measured within each period', 'Symptom scores, blood pressure, PK parameters. Mortality and other one-off events cannot be compared within a patient.'),
                  ('Low drop-out', 'A patient who leaves after period 1 contributes no within-patient comparison, so attrition hurts more than in a parallel trial.')]))
    body += part('carry', 'Hazards', 'Carryover, period effects and washout',
        table(['Problem', 'What it is', 'How designs handle it'], [
            ['Carryover', 'The first treatment\'s effect persists into period 2 (drug still present, or lasting physiological change)', 'Washout of at least 5 half-lives of drug and of the effect; measure outcomes only at the end of each period'],
            ['Period effect', 'Outcomes differ between periods regardless of treatment (season, natural history, learning)', 'Randomising the order balances it; the analysis includes a period term'],
            ['Treatment × period interaction', 'The treatment effect differs by period, often a sign of carryover', 'Cannot be separated from carryover in a 2×2 design; prevent it by design rather than test for it']]),
        callout('<b>Do not use the two-stage "test for carryover first" approach.</b> Grizzle\'s 1965 procedure of testing carryover and then analysing period 1 only, as a parallel trial, inflates the type I error and has been discredited (Freeman 1989). Prevent carryover with adequate washout and say so in the protocol.', caveat=True))
    body += part('calc', 'Tool', 'How many fewer patients?',
        calc('xover', [('xo-n', 'Total patients a parallel trial would need', 120, 2), ('xo-r', 'Within-patient correlation ρ (0–0.95)', 0.6, 0.05)], 'xo-out',
             'Approximation for a continuous outcome with no carryover: n_crossover ≈ n_parallel × (1 − ρ) / 2.'))
    body += part('gilron', 'Real trial', 'Nortriptyline, gabapentin and their combination',
        trial('Gilron et al., Lancet 2009', 'Double-blind, double-dummy, three-period crossover · balanced Latin square · diabetic polyneuropathy or postherpetic neuralgia · single site in Canada', [
            ('Randomised', '56 patients, 1:1:1 to three treatment sequences; 6-week periods titrated to maximum tolerated dose'),
            ('Analysed', '47 who completed at least two periods (45 completed all three)'),
            ('Primary outcome', 'Mean daily pain (0–10) at maximum tolerated dose; baseline 5.4'),
            ('Results', 'Gabapentin 3.2, nortriptyline 2.9, combination 2.3. Combination vs gabapentin −0.9 (95% CI −1.4 to −0.3); vs nortriptyline −0.6 (−1.1 to −0.1)'),
            ('Safety', 'Dry mouth less frequent on gabapentin than on nortriptyline or the combination; no serious adverse events')],
            'Three active treatments were compared in every patient, so 56 patients were enough to show a modest combination benefit in a highly variable symptom.',
            f'Gilron I, et al. <i>Lancet</i> 2009;374:1252–1261. {doi("10.1016/S0140-6736(09)61081-3")}',
            extra=bars('Mean daily pain at maximum tolerated dose (published)', [('Gabapentin', [(3.2, C2, 'Pain score')]), ('Nortriptyline', [(2.9, C3, 'Pain score')]), ('Combination', [(2.3, C1, 'Pain score')])],
                       'Pain (0–10)', 6, fmt=lambda v: f'{v:g}', note='Baseline mean pain 5.4. Source: Gilron 2009.')))
    body += part('variants', 'Variants', 'Latin squares, replicate and multi-period designs',
        table(['Variant', 'Use'], [
            ['Williams / balanced Latin square (3+ treatments)', 'Each treatment appears once in each period and follows every other treatment equally often, balancing first-order carryover'],
            ['Replicate crossover (ABAB, ABBA, partial TRR/RTR)', 'Bioequivalence of highly variable drugs: estimates within-subject variability of the reference product (Module 6)'],
            ['Multiple crossovers in one patient', 'N-of-1 trials (Module 5)'],
            ['Thorough QT crossover', 'Drug, placebo and moxifloxacin positive control in healthy volunteers (non-oncology library, cardiac safety)']]))
    body += part('traps', 'Pitfalls', 'Traps and a checklist',
        traps(['Analysing a crossover as if it were parallel (ignoring pairing), which wastes the design\'s efficiency.', 'Washout shorter than 5 half-lives of the drug or of its pharmacodynamic effect.',
               'Dropping patients who did not complete both periods without a sensitivity analysis.', 'Using crossover for outcomes that change irreversibly (cure, death, disease progression).']),
        checklist(['Is the condition stable and the treatment effect reversible?', 'How long was the washout, relative to drug and effect half-lives?', 'Is the analysis within-patient (mixed model with period and sequence terms)?',
                   'How many completed all periods?', 'Is a CONSORT crossover-extension flow diagram reported?']),
        refs(['Senn S. <i>Cross-over Trials in Clinical Research</i>. 2nd ed. Wiley; 2002.',
              'Freeman PR. The performance of the two-stage analysis of two-treatment, two-period crossover trials. <i>Stat Med</i> 1989;8:1421–1432.',
              'Dwan K, et al. CONSORT 2010 statement: extension to randomised crossover trials. <i>BMJ</i> 2019;366:l4378.',
              'Wellek S, Blettner M. On the proper use of the crossover design in clinical trials. <i>Dtsch Arztebl Int</i> 2012;109:276–281.']))
    return page(4, 'Crossover Designs: Each Patient as Their Own Control',
                'How AB/BA and Latin-square crossover trials work, when they are suitable, how carryover, period effects and washout are handled, how many fewer patients they need, and a three-period trial of gabapentin, nortriptyline and their combination.',
                toc, body, TOOL_JS)
