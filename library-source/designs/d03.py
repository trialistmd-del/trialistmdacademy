from tmd_md import *  # noqa


def grid_svg():
    W, H = 620, 250
    o = ['<text class="lbl b" x="300" y="22" text-anchor="middle">Factor B</text>',
         '<text class="lbl" x="220" y="44" text-anchor="middle">Placebo B</text><text class="lbl" x="400" y="44" text-anchor="middle">Active B</text>',
         '<text class="lbl b" transform="translate(30 150) rotate(-90)" text-anchor="middle">Factor A</text>',
         '<text class="lbl" x="110" y="104" text-anchor="end">Placebo A</text><text class="lbl" x="110" y="194" text-anchor="end">Active A</text>']
    cells = [((130, 60), 'Neither', '¼ of patients', 'var(--surface)'), ((310, 60), 'B only', '¼ of patients', 'color-mix(in srgb,var(--s2) 18%,var(--surface))'),
             ((130, 150), 'A only', '¼ of patients', 'color-mix(in srgb,var(--s1) 18%,var(--surface))'), ((310, 150), 'A + B', '¼ of patients', 'color-mix(in srgb,var(--s3) 25%,var(--surface))')]
    for (x, y), t, s, f in cells:
        o.append(f'<rect x="{x}" y="{y}" width="170" height="80" rx="10" fill="{f}" stroke="var(--muted)"/><text class="lbl b" x="{x + 85}" y="{y + 36}" text-anchor="middle">{t}</text><text class="lbl s" x="{x + 85}" y="{y + 56}" text-anchor="middle">{s}</text>')
    o.append('<path d="M484 70 v150" stroke="var(--s1)" stroke-width="3"/><text class="lbl" x="494" y="140" style="fill:var(--s1)">A effect: rows</text>')
    o.append('<path d="M130 236 h350" stroke="var(--s2)" stroke-width="3"/><text class="lbl" x="305" y="250" text-anchor="middle" style="fill:var(--s2)">B effect: columns</text>')
    return f'<svg class="schem" viewBox="0 0 {W} {H + 10}" role="img" aria-label="2 by 2 factorial grid">' + ''.join(o) + '</svg>'


def build():
    toc = [('what', '01', 'Two questions for the price of one', 'The 2×2 grid'),
           ('inter', '02', 'Interaction', 'The assumption that makes it work'),
           ('isis2', '03', 'ISIS-2', 'Streptokinase × aspirin'),
           ('hope3', '04', 'HOPE-3', 'Rosuvastatin × blood-pressure lowering'),
           ('more', '05', 'PHS and VITAL', 'Primary prevention factorials'),
           ('traps', '06', 'Traps and checklist', 'At the margins and inside the cells')]
    body = part('what', 'Introduction', 'Two questions for the price of one',
        col('<p>In a <b>2×2 factorial</b> trial, each patient is randomised twice, independently: once to A or its placebo and once to B or its placebo. That creates four groups: neither, A only, B only, and both. The effect of A is estimated by comparing all patients who got A with all who did not (the two rows), regardless of B. The effect of B uses the two columns. Each patient therefore contributes to <b>both</b> comparisons, and two questions are answered with roughly the sample size of one.</p>'),
        figure('Randomisation in a 2×2 factorial trial', grid_svg(), 'Diagram, not data.', sim=False),
        proscons(['Two (or more) treatments tested for about the cost of one trial.', 'Directly estimates whether the combination is better than each component.', 'Well suited to cheap, safe interventions in large simple trials (aspirin, vitamins, statins).'],
                 ['Relies on little or no interaction between A and B.', 'If an interaction exists, the main-effect ("margins") analysis can mislead and power to detect the interaction is low.', 'More complex consent, blinding (double-dummy) and adherence; harms of both drugs add up in the combination cell.'],
                 ptitle='Strengths', ctitle='Weaknesses'))
    body += part('inter', 'Key assumption', 'Interaction: the assumption that makes it work',
        col('<p>The "two for one" efficiency holds only if the effect of A is about the same whether or not B is given, on the scale analysed (usually ratios: HR, OR, RR). If the drugs are <b>additive on the ratio scale</b>, the combination effect equals the product of the separate effects. If B weakens A (negative or antagonistic interaction), the margin estimate of A averages a good effect without B with a poor one with B.</p>',
            '<p>Factorial trials are usually powered for main effects, so they have only about a quarter of the power to detect an interaction of the same size. "No significant interaction" is therefore weak reassurance. A factorial trial that wants to study the combination itself, rather than each drug, should be powered for the interaction or the "both versus neither" comparison.</p>'),
        worked('Checking additivity on the odds scale', ['ISIS-2 odds reductions for vascular death: streptokinase 25%, aspirin 23%. If additive on the odds scale, the combination should reduce odds by 1 − (0.75 × 0.77) ≈ 42%. The observed reduction for both versus neither was 42% (95% confidence limits 34–50%), exactly as predicted.']))
    body += part('isis2', 'Real trial', 'ISIS-2: streptokinase and aspirin in suspected myocardial infarction',
        trial('ISIS-2', '2×2 factorial, placebo-controlled · 17,187 patients · 417 hospitals · up to 24 h after symptom onset (median 5 h)', [
            ('Factors', '1-hour IV infusion of 1.5 MU streptokinase vs placebo infusion; 160 mg/day enteric-coated aspirin for 1 month vs placebo tablets'),
            ('Primary outcome', '5-week vascular mortality'),
            ('Streptokinase margin', '791/8,592 (9.2%) vs 1,029/8,595 (12.0%); odds reduction 25% (SD 4)'),
            ('Aspirin margin', '804/8,587 (9.4%) vs 1,016/8,600 (11.8%); odds reduction 23% (SD 4)'),
            ('Both vs neither', '343/4,292 (8.0%) vs 568/4,300 (13.2%); odds reduction 42% (95% CI 34–50%)')],
            'A factorial with additive effects: each drug was tested in over 17,000 patients, and the trial also showed the combination beat either alone. It changed practice for both drugs at once.',
            f'ISIS-2 Collaborative Group. <i>Lancet</i> 1988;2:349–360.',
            extra=bars('ISIS-2: 5-week vascular mortality by factorial cell and margin (published)', [
                ('Streptokinase margin', [(9.2, C1, 'Active'), (12.0, C2, 'Placebo')]),
                ('Aspirin margin', [(9.4, C1, 'Active'), (11.8, C2, 'Placebo')]),
                ('Both vs neither', [(8.0, C1, 'Active'), (13.2, C2, 'Placebo')])], 'Vascular deaths, 5 weeks', 15, fmt=lambda v: f'{v:g}%', vfmt=lambda v: f'{v:.1f}%', note='Published percentages; "Active" means both drugs in the last pair.')))
    body += part('hope3', 'Real trial', 'HOPE-3: one factor works, the other does not',
        trial('HOPE-3', '2×2 factorial, placebo-controlled · 12,705 intermediate-risk people without cardiovascular disease · 21 countries · median 5.6 years', [
            ('Factors', 'Rosuvastatin 10 mg/day vs placebo; candesartan 16 mg + hydrochlorothiazide 12.5 mg/day vs placebo'),
            ('First co-primary outcome', 'Cardiovascular death, non-fatal MI or non-fatal stroke'),
            ('Rosuvastatin margin', '235 (3.7%) vs 304 (4.8%); HR 0.76 (95% CI 0.64–0.91); LDL 26.5% lower'),
            ('BP-lowering margin', '260 (4.1%) vs 279 (4.4%); HR 0.93 (0.79–1.10); BP 6.0/3.0 mm Hg lower. Benefit only in the prespecified upper third of systolic BP (&gt;143.5 mm Hg)'),
            ('Combination vs dual placebo', '113 (3.6%) vs 157 (5.0%); HR 0.71 (0.56–0.90)')],
            'Two answers from one population: lowering LDL helped intermediate-risk people; lowering blood pressure that was not high did not. The combined result was driven mostly by the statin.',
            f'<i>N Engl J Med</i> 2016;374: Yusuf S, et al. 2021–2031 ({doi("10.1056/NEJMoa1600176")}); Lonn EM, et al. 2009–2020 ({doi("10.1056/NEJMoa1600175")}); Yusuf S, et al. 2032–2043 ({doi("10.1056/NEJMoa1600177")}).'))
    body += part('more', 'More examples', 'Primary-prevention factorials: PHS and VITAL',
        trial('Physicians\' Health Study', '2×2 factorial · 22,071 US male physicians · aspirin 325 mg every other day × beta carotene · average follow-up 60.2 months', [
            ('Aspirin result', '44% lower risk of myocardial infarction: RR 0.56 (95% CI 0.45–0.70); 254.8 vs 439.7 per 100,000 per year'),
            ('Other findings', 'No reduction in cardiovascular mortality (RR 0.96; 0.60–1.54); non-significant excess of haemorrhagic stroke (RR 2.14; 0.96–4.77)'),
            ('Design note', 'The aspirin arm stopped early on the data monitoring board\'s advice; the beta-carotene factor continued for years afterwards')],
            'Factors in a factorial can have different timelines: one question can be answered and closed while the other continues.',
            f'Steering Committee of the Physicians\' Health Study Research Group. <i>N Engl J Med</i> 1989;321:129–135. {doi("10.1056/NEJM198907203210301")}'),
        trial('VITAL', '2×2 factorial · 25,871 US adults (men ≥50, women ≥55) · vitamin D3 2,000 IU/day × marine omega-3 1 g/day · median 5.3 years', [
            ('Vitamin D margin: cancer', '793 vs 824 cases; HR 0.96 (95% CI 0.88–1.06)'),
            ('Vitamin D margin: major CV events', '396 vs 409; HR 0.97 (0.85–1.12)'),
            ('Design note', 'Each factor reported in its own paper; the factorial delivered two large null results that settled long-running observational questions')],
            'Null main effects are informative when the trial is large: the confidence intervals exclude the benefits suggested by observational studies.',
            f'Manson JE, et al. <i>N Engl J Med</i> 2019;380:33–44. {doi("10.1056/NEJMoa1809944")}'))
    body += part('traps', 'Pitfalls', 'Traps and a checklist',
        traps(['Reporting only the margins when the interaction is clinically plausible (two drugs on the same pathway).',
               'Treating "no significant interaction" as proof of additivity in a trial not powered for it.',
               'Comparing only "A only vs neither" (inside-the-table) without saying so: it uses a quarter of the data.',
               'Forgetting that adverse events in the combination cell add up.']),
        checklist(['Is the analysis "at the margins" (all A vs all not-A) or "inside the table"?', 'Was an interaction pre-specified, and on which scale?',
                   'Was the trial powered for the main effects, the interaction or the combination?', 'Did one factor stop early, and how did that affect the other?']),
        refs(['Montgomery AA, Peters TJ, Little P. Design, analysis and presentation of factorial randomised controlled trials. <i>BMC Med Res Methodol</i> 2003;3:26.',
              'McAlister FA, Straus SE, Sackett DL, Altman DG. Analysis and reporting of factorial trials: a systematic review. <i>JAMA</i> 2003;289:2545–2553.',
              'Kahan BC, et al. Reporting of factorial randomized trials: extension of the CONSORT 2010 statement. <i>JAMA</i> 2023;330:2106–2114.']))
    return page(3, 'Factorial Designs: Two Questions in One Trial',
                'How a 2×2 factorial trial answers two questions with one sample, why interaction is the key assumption, and what ISIS-2, HOPE-3, the Physicians\' Health Study and VITAL show about additive, mixed and null factors.',
                toc, body)
