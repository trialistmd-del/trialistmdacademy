from tmd_md import *  # noqa


def periods_svg():
    seq = ['S', 'P', 'P', 'S', 'S', 'P', 'P', 'S', 'S', 'P', 'P', 'S']
    W, H = 660, 150
    o = ['<text class="lbl b" x="8" y="62">One patient</text>']
    for i, s in enumerate(seq):
        x = 110 + i * 44
        c = 'var(--s1)' if s == 'S' else 'var(--s3)'
        o.append(f'<rect x="{x}" y="40" width="40" height="36" rx="6" fill="{c}" opacity=".85"/><text class="lbl b" x="{x + 20}" y="63" text-anchor="middle" style="fill:var(--surface)">{s}</text>')
        if i % 2 == 0:
            o.append(f'<path d="M{x} 88 h84" stroke="var(--ink)"/><text class="lbl s" x="{x + 42}" y="104" text-anchor="middle">pair {i // 2 + 1}</text>')
    o.append('<text class="lbl s" x="8" y="132">S = statin period, P = placebo period, order randomised within each pair; symptoms scored in every period.</text>')
    return f'<svg class="schem" viewBox="0 0 {W} {H}" role="img" aria-label="N-of-1 trial periods">' + ''.join(o) + '</svg>'


def build():
    toc = [('what', '01', 'A trial in one patient', 'Randomised, blinded, repeated'),
           ('when', '02', 'When N-of-1 trials help', 'Personal decisions and rare diseases'),
           ('series', '03', 'Series of N-of-1 trials', 'From one patient to a population answer'),
           ('statin', '04', 'Real trial: StatinWISE', 'Statins and muscle symptoms'),
           ('traps', '05', 'Traps and checklist', 'Carryover, blinding and analysis')]
    body = part('what', 'Introduction', 'A randomised trial in one patient',
        col('<p>An <b>N-of-1 trial</b> is a multiple crossover in a single patient. The patient receives the treatment and a comparator (often placebo) in several pairs of periods, with the order randomised within each pair and, ideally, both patient and clinician blinded. The outcome that matters to the patient, such as pain, muscle aches or sleep, is measured in every period. The question is personal: <b>does this drug help this person?</b></p>'),
        figure('Six randomised pairs of statin and placebo periods in one patient', periods_svg(), 'Diagram, not data.', sim=False),
        col('<p>Evidence hierarchies (for example the Oxford CEBM levels for treatment decisions) rank a well-conducted N-of-1 trial highly for decisions about the individual patient, because it tests the treatment in exactly the person who will take it.</p>'))
    body += part('when', 'Suitability', 'When N-of-1 trials help',
        steplist([('Chronic, stable conditions with rapid, reversible effects', 'The same requirements as any crossover (Module 4): symptoms that return when treatment stops.'),
                  ('Genuine uncertainty for this patient', 'Population trials show a drug works on average, but responses vary; or the patient attributes symptoms to a drug the trials say is well tolerated.'),
                  ('Rare diseases and personalised therapies', 'When too few patients exist for a parallel trial, a series of N-of-1 trials can be combined. Individualised antisense therapies (the non-oncology library\'s rare-disease module covers milasen) raise the same question at the extreme.'),
                  ('Practical constraints', 'Pharmacy support for matching placebo, and a patient willing to keep a diary for months.')]))
    body += part('series', 'Aggregation', 'From one patient to a population answer',
        col('<p>A <b>series of N-of-1 trials</b> runs the same protocol in many patients. Each patient gets their own answer, and a hierarchical (mixed or Bayesian) model combines them into a population estimate and an estimate of how much the effect varies between patients. This makes N-of-1 series a practical tool for testing <b>heterogeneity of treatment effect</b>, which parallel trials cannot measure directly.</p>'))
    body += part('statin', 'Real trial', 'StatinWISE: are the muscle symptoms caused by the statin?',
        trial('StatinWISE', 'Series of randomised, double-blind, placebo-controlled N-of-1 trials · UK primary care · patients who had stopped or considered stopping statins because of muscle symptoms', [
            ('Design', 'Each patient: six 2-month periods (atorvastatin 20 mg or placebo, order randomised within pairs); muscle symptoms rated 0–10 at the end of each period'),
            ('Analysed', '151 participants with at least one statin and one placebo period'),
            ('Primary result', 'No difference in muscle symptom scores: statin minus placebo −0.11 (95% CI −0.36 to 0.14)'),
            ('Withdrawals for intolerable muscle symptoms', '18 (9%) during a statin period vs 13 (7%) during a placebo period'),
            ('What patients did', 'Two thirds of those completing the trial reported restarting long-term statin treatment')],
            'The same symptoms appeared on placebo. The design answered both a population question (statins do not cause most of these symptoms) and each patient\'s own question, which changed their behaviour.',
            f'Herrett E, et al. <i>BMJ</i> 2021;372:n135. {doi("10.1136/bmj.n135")}'))
    body += part('traps', 'Pitfalls', 'Traps and a checklist',
        traps(['Unblinded "try it and see": the nocebo and placebo effects that StatinWISE exposed go unchecked.', 'Too few pairs to separate drug effect from day-to-day variation.',
               'Washout too short, or outcomes measured too early in a period.', 'Pooling a series with simple averages instead of a model that respects patient-level data.']),
        checklist(['Is the order randomised within each pair, and are patient and clinician blinded?', 'How many pairs, and what washout?', 'Is the outcome patient-chosen and measured every period?',
                   'For a series: how were results combined, and is between-patient variation reported?']),
        refs(['Guyatt G, et al. Determining optimal therapy: randomized trials in individual patients. <i>N Engl J Med</i> 1986;314:889–892.',
              'Vohra S, et al. CONSORT extension for reporting N-of-1 trials (CENT) 2015 statement. <i>BMJ</i> 2015;350:h1738.',
              'Herrett E, et al. Statin treatment and muscle symptoms: series of randomised, placebo controlled n-of-1 trials. <i>BMJ</i> 2021;372:n135.']))
    return page(5, 'N-of-1 Trials: Randomised Trials in a Single Patient',
                'How a multiple-crossover trial in one patient works, when it is the right design, how series of N-of-1 trials give population answers, and what StatinWISE found about statins and muscle symptoms.',
                toc, body)
