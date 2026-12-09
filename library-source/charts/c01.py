from tmd_ch import *  # noqa


def fig_anatomy():
    rng = np.random.default_rng(101)
    wk = [0, 4, 8, 12, 16, 20, 24]
    a = Ax(H=360, xlim=(-1, 25.5), ylim=(-14, 4), b=58)
    a.axes(xticks=wk, yticks=range(-14, 5, 2), xlabel='Weeks since randomisation', ylabel='Mean change from baseline (points)')
    a.hline(0, cls='ref')
    arms = [('Drug', -0.45, C1, -0.25), ('Placebo', -0.18, C2, 0.25)]
    for name, slope, c, off in arms:
        m = [0] + [slope * w * (1 - w / 70) * 1.4 + rng.normal(0, 0.25) for w in wk[1:]]
        se = [0] + [0.55 + 0.02 * w for w in wk[1:]]
        xs = [w + off for w in wk]
        a.path(xs, m, color=c)
        for x, mm, s in zip(xs, m, se):
            if s:
                a.add(f'<line x1="{f1(a.X(x))}" x2="{f1(a.X(x))}" y1="{f1(a.Y(mm - 1.96 * s))}" y2="{f1(a.Y(mm + 1.96 * s))}" stroke="{c}" stroke-width="1.6"/>')
            a.dot(x, mm, color=c, r=4, shape='sq' if name == 'Drug' else 'circle')
    a.legend([(C1, 'Drug (n=120)', 'line'), (C2, 'Placebo (n=118)', 'line')], x=a.l + 14, y=a.Y(-11.6))
    ns = [(120, 118), (117, 116), (114, 112), (110, 109), (106, 104), (103, 99), (99, 95)]
    yb = a.t + a.ph + 64
    a.add(f'<text class="lbl b" x="8" y="{yb}">n analysed</text>')
    for w, (n1, n2) in zip(wk, ns):
        a.add(f'<text class="tick" x="{f1(a.X(w))}" y="{yb + 15}" text-anchor="middle" style="fill:var(--s1)">{n1}</text>'
              f'<text class="tick" x="{f1(a.X(w))}" y="{yb + 29}" text-anchor="middle" style="fill:var(--s2)">{n2}</text>')
    a.mark(a.l + 150, a.Y(-11.6), 1, data=False)
    a.mark(a.l + a.pw / 2 - 110, a.t + a.ph + 32, 2, data=False)
    a.mark(24.2, -10.6, 3)
    a.mark(2.2, 1.6, 4)
    a.mark(20, -4.0, 5)
    a.mark(98, yb - 4, 6, data=False)
    return a.svg('Annotated example: mean change from baseline over 24 weeks', extra_h=50)


def fig_scale():
    rows = [('Subgroup A', 0.50, 0.35, 0.71), ('Subgroup B', 1.00, 0.70, 1.43), ('Subgroup C', 2.00, 1.40, 2.86)]
    out = ''
    for log in (False, True):
        a = Ax(W=330, H=200, l=88, r=14, t=24, b=40, xlim=(0.25, 3.2) if log else (0, 3.2), xlog=log, ylim=(0, 3))
        tick = [0.25, 0.5, 1, 2] if log else [0, 1, 2, 3]
        a.axes(xticks=tick, yticks=[], xlabel='Hazard ratio, ' + ('log scale' if log else 'linear scale'), ygrid=False)
        a.vline(1, cls='ref')
        for i, (lab, e, lo, hi) in enumerate(rows):
            y = 2.5 - i
            a.add(f'<line x1="{f1(a.X(lo))}" x2="{f1(a.X(hi))}" y1="{f1(a.Y(y))}" y2="{f1(a.Y(y))}" stroke="var(--s1)" stroke-width="2.2"/>')
            a.dot(e, y, color=C1, r=5, shape='sq')
            a.text(4, a.Y(y) + 4, lab, data=False)
        a.text(a.l, 14, 'Linear: 0.5 looks smaller than 2' if not log else 'Log: 0.5 and 2 sit equally far from 1', cls='lbl b', data=False)
        out += a.svg('Same hazard ratios on a ' + ('log' if log else 'linear') + ' axis')
    return f'<div class="twocol">{out}</div>'


def fig_errorbars():
    rng = np.random.default_rng(7)
    groups = [rng.normal(m, 6, 40) for m in (20, 24, 27)]
    a = Ax(H=300, xlim=(0, 9.6), ylim=(0, 40), b=58)
    a.axes(xticks=[], yticks=range(0, 41, 10), ylabel='Outcome (units)')
    labels = ['± 1 SD', '± 1 SE', '95% CI']
    for p, lab in enumerate(labels):
        for g, d in enumerate(groups):
            x = 0.8 + p * 3.2 + g * 0.8
            m, sd = d.mean(), d.std(ddof=1)
            se = sd / math.sqrt(len(d))
            half = [sd, se, 1.96 * se][p]
            c = [C1, C2, C3][g]
            a.add(f'<line x1="{f1(a.X(x))}" x2="{f1(a.X(x))}" y1="{f1(a.Y(m - half))}" y2="{f1(a.Y(m + half))}" stroke="{c}" stroke-width="2"/>'
                  f'<line x1="{f1(a.X(x) - 6)}" x2="{f1(a.X(x) + 6)}" y1="{f1(a.Y(m - half))}" y2="{f1(a.Y(m - half))}" stroke="{c}" stroke-width="2"/>'
                  f'<line x1="{f1(a.X(x) - 6)}" x2="{f1(a.X(x) + 6)}" y1="{f1(a.Y(m + half))}" y2="{f1(a.Y(m + half))}" stroke="{c}" stroke-width="2"/>')
            a.dot(x, m, color=c, r=4.5)
        a.add(f'<text class="lbl b" x="{f1(a.X(1.6 + p * 3.2))}" y="{a.t + a.ph + 22}" text-anchor="middle">{lab}</text>')
        a.add(f'<text class="lbl s" x="{f1(a.X(1.6 + p * 3.2))}" y="{a.t + a.ph + 38}" text-anchor="middle">same 3 groups, n=40 each</text>')
    return a.svg('Same means, three different error bars')


def fig_truncated():
    out = ''
    for full in (False, True):
        a = Ax(W=330, H=230, l=46, r=12, t=28, b=40, xlim=(0, 2), ylim=(0, 70) if full else (60, 70))
        a.axes(xticks=[], yticks=range(0, 71, 10) if full else range(60, 71, 2), yfmt=lambda v: f'{v:g}%')
        for i, (v, c, n) in enumerate([(64, C2, 'Control'), (67, C1, 'Drug')]):
            a.rect(0.3 + i, a.ylim[0], 0.9 + i, v, color=c)
            a.text(0.6 + i, v + (0.4 if not full else 2), f'{v}%', anchor='middle', cls='lbl b')
            a.add(f'<text class="lbl" x="{f1(a.X(0.6 + i))}" y="{a.t + a.ph + 18}" text-anchor="middle">{n}</text>')
        a.text(a.l, 16, 'Axis starts at 60%: looks huge' if not full else 'Axis starts at 0%: 3 points', cls='lbl b', data=False)
        out += a.svg('Response rate bars, axis ' + ('from 0' if full else 'truncated at 60%'))
    return f'<div class="twocol">{out}</div>'


def build():
    toc = [('why', '01', 'What a chart is for', 'Four questions first'),
           ('anatomy', '02', 'Anatomy of a trial figure', 'An annotated example'),
           ('scales', '03', 'Linear and log scales', 'Why ratios live on log axes'),
           ('bars', '04', 'Error bars', 'SD, SE and confidence intervals'),
           ('tricks', '05', 'Axes, baselines and risk', 'Truncation, relative vs absolute'),
           ('checklist', '06', 'A ten-question checklist', 'Use it on any figure')]
    body = part('why', 'Start here', 'What a trial chart is for',
        col('<p>A trial figure compresses hundreds of patients and thousands of measurements into one picture. That is its strength and its danger: the picture shows what the authors chose to plot, on the scale they chose, in the patients they chose to include. Before judging the result, read the chart\'s <b>construction</b>.</p>',
            '<p>Four questions come first, whatever the chart type:</p>'),
        steplist([('What is plotted?', 'The outcome, its unit, and whether it is a raw value, a change from baseline, a percentage or a ratio.'),
                  ('Against what?', 'Time, dose, exposure, subgroup or patient. The x-axis decides what kind of story the chart can tell.'),
                  ('In whom?', 'The analysis set (intention-to-treat, per-protocol, safety, evaluable-for-response) and how many patients each point represents.'),
                  ('With what uncertainty?', 'Confidence intervals, standard errors, the number at risk, or nothing at all. A chart with no uncertainty shown invites over-reading.')]),
        callout('<b>Rule of thumb.</b> Read the caption, axis titles and footnotes before the data. Most misreadings come from the parts people skip.'))
    body += part('anatomy', 'Annotated example', 'Anatomy of a trial figure',
        figure('Mean change from baseline over 24 weeks, drug versus placebo', fig_anatomy()),
        keyed([('Title, population and n.', 'Says who is in the chart. "n=120" at baseline may shrink later as patients drop out.'),
               ('The x-axis.', 'Here, scheduled weeks since randomisation. Visits are discrete: lines between them are a drawing convenience, not data.'),
               ('The y-axis and its unit.', 'Change from baseline in points. Negative is better here, so check the direction before you read "up" as "good".'),
               ('The reference line at zero.', 'Anchors the eye to "no change". Placebo arms usually improve a little too (placebo response and regression to the mean).'),
               ('Error bars.', 'These are 95% confidence intervals for each mean. Arms are nudged sideways so the bars do not overlap; the offset has no meaning.'),
               ('The n under each visit.', 'How many patients contribute at each time point. A falling n means later means describe a smaller, possibly healthier, group.')]))
    body += part('scales', 'Scales', 'Linear and log scales',
        col('<p>Ratios (hazard ratios, odds ratios, risk ratios, fold-changes, drug concentrations) are multiplicative. A halving (0.5) and a doubling (2.0) are effects of the same size in opposite directions. On a <b>log axis</b> they sit the same distance from 1; on a linear axis the benefit looks squeezed and the harm stretched.</p>'),
        figure('The same three hazard ratios with 95% CIs, drawn on linear and log axes', fig_scale(), 'Confidence intervals for ratios are symmetric only on the log scale, which is why forest plots use it.'),
        col('<p>Log axes appear in forest plots, pharmacokinetic concentration-time curves (semi-log), dose-proportionality plots and eDISH liver plots. Spot them by tick labels that multiply (0.25, 0.5, 1, 2 or 1, 10, 100) instead of adding.</p>'),
        traps(['Reading distances on a log axis as differences: the gap from 1 to 2 equals the gap from 10 to 20.',
               'Missing that a y-axis is logarithmic, so a straight falling line (exponential decay) is mistaken for something linear.']))
    body += part('bars', 'Uncertainty', 'Error bars: SD, SE and confidence intervals',
        figure('Three groups, n=40 each, plotted three ways', fig_errorbars()),
        col('<p><b>Standard deviation (SD)</b> describes spread between patients. It does not shrink with sample size. <b>Standard error (SE)</b> describes uncertainty about the mean: SD divided by √n. A <b>95% confidence interval</b> is roughly mean ± 1.96 × SE for large samples.</p>',
            '<p>The same data can look "clearly different" with SE bars and "overlapping" with SD bars. Always find out which one is drawn. If the figure does not say, treat it as uninformative about precision.</p>'),
        worked('Do overlapping 95% CIs mean "no difference"?', [
            'No. Two 95% CIs can overlap by up to about a quarter of their length while the difference between the groups is still statistically significant at p≈0.05. The right test is the confidence interval of the <i>difference</i>, not whether the two group intervals touch.',
            'Conversely, non-overlapping intervals do imply p&lt;0.05, but a clinically trivial difference can still be "significant" in a large trial.']))
    body += part('tricks', 'Framing', 'Axes, baselines and absolute versus relative risk',
        figure('A 3-point difference in response rate, plotted two ways', fig_truncated()),
        col('<p>Bar charts encode values by bar <b>length</b>, so their axis must start at zero. Line charts encode values by <b>position</b> and may start elsewhere, but the scale should be stated.</p>',
            '<p>Relative effects sound larger than absolute ones. A risk falling from 2% to 1% is a 50% relative reduction, but a 1 percentage-point absolute reduction: 100 patients treated for one to benefit (number needed to treat, NNT = 1 / 0.01).</p>'),
        worked('Converting relative to absolute', ['Control event rate 8%, relative risk 0.75. Treated rate = 8% × 0.75 = 6%. Absolute risk reduction = 2 points; NNT = 1 / 0.02 = 50.',
                                                    'Same relative risk in a low-risk population with a 1% control rate: absolute reduction 0.25 points, NNT 400.']))
    body += part('checklist', 'Use it everywhere', 'A ten-question checklist for any trial figure',
        checklist(['Which analysis set is plotted, and how many patients?', 'What exactly is on each axis, with units and direction (is down good)?',
                   'Linear or log scale? Does the y-axis start at zero, and should it?', 'Is uncertainty shown, and is it SD, SE or a CI?',
                   'Is the comparison randomised, or are groups defined after treatment (responders, exposure quartiles)?',
                   'How many patients contribute at the right-hand end?', 'Were missing data imputed, and how?',
                   'Is this the pre-specified primary analysis or an exploratory one?', 'Would the absolute numbers change your view?',
                   'Is anything cropped: time window, outliers, patients without post-baseline data?']),
        refs(['Hopewell S, et al. CONSORT 2025 statement: updated guideline for reporting randomised trials. <i>BMJ</i> 2025;389:e081123.',
              'Cumming G, Fidler F, Vaux DL. Error bars in experimental biology. <i>J Cell Biol</i> 2007;177:7–11.',
              'Schriger DL, Cooper RJ. Achieving graphical excellence: suggestions and methods for creating high-quality visual displays of experimental data. <i>Ann Emerg Med</i> 2001;37:75–87.',
              'Pocock SJ, et al. Statistical problems in the reporting of clinical trials. <i>N Engl J Med</i> 1987;317:426–432.']))
    return page(1, 'Before You Read Any Chart: Scales, Error Bars and the Analysis Set',
                'Four questions to ask of any trial figure, an annotated example, why ratios belong on log axes, what SD, SE and confidence intervals each tell you, and how axis choices and relative risks can exaggerate an effect.',
                toc, body)
