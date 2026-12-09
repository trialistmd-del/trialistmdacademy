from tmd_ch import *  # noqa

WK = [0, 2, 4, 8, 12, 16, 24]


def sim_long(seed=1313, n=140):
    rng = np.random.default_rng(seed)
    arms = []
    for eff, drop in ((-9.0, 0.012), (-4.0, 0.02)):
        pts = []
        for _ in range(n):
            u = rng.normal(0, 3.5)
            slope = eff * rng.lognormal(0, 0.35) / 24
            traj = []
            for w in WK:
                traj.append(0 if w == 0 else slope * w * (1.6 - w / 40) + u * (w > 0) * 0.6 + rng.normal(0, 2.4))
            # monotone dropout
            last = len(WK)
            for k in range(1, len(WK)):
                if rng.random() < drop * (WK[k] - WK[k - 1]):
                    last = k
                    break
            pts.append((traj, last))
        arms.append(pts)
    return arms


ARMS = sim_long()


def fig_spaghetti():
    a = Ax(H=340, xlim=(-1, 25), ylim=(-26, 10), l=64)
    a.axes(xticks=WK, yticks=range(-25, 11, 5), xlabel='Weeks since randomisation', ylabel='Change from baseline (points)')
    a.hline(0, cls='ref')
    rng = np.random.default_rng(3)
    for arm, c in ((0, C1), (1, C2)):
        idx = rng.choice(len(ARMS[arm]), 18, replace=False)
        for i in idx:
            tr, last = ARMS[arm][i]
            a.path(WK[:last], tr[:last], color=c, w=1, op=0.35)
        means = []
        for k in range(len(WK)):
            vals = [tr[k] for tr, last in ARMS[arm] if k < last]
            means.append(sum(vals) / len(vals))
        a.path(WK, means, color=c, w=3)
    a.legend([(C1, 'Drug: 18 sample patients and observed mean', 'line'), (C2, 'Placebo: 18 sample patients and observed mean', 'line')], x=a.l + 14, y=a.Y(-21))
    return a.svg('Individual trajectories (spaghetti) with means')


def change24():
    out = []
    for arm in ARMS:
        out.append(np.array([tr[-1] for tr, last in arm if last == len(WK)]))
    return out


def fig_cdf():
    d, p = change24()
    a = Ax(H=340, xlim=(-30, 12), ylim=(0, 100), l=64)
    a.axes(xticks=range(-30, 13, 5), yticks=range(0, 101, 20), yfmt=lambda v: f'{v:g}%', xlabel='Change from baseline at week 24 (points); left = more improvement', ylabel='Cumulative % of patients')
    a.vline(-10, cls='thr')
    a.text(-10.5, 95, 'responder threshold: −10 points', anchor='end', cls='lbl s')
    res = []
    for arr, c in ((d, C1), (p, C2)):
        s = np.sort(arr)
        xs = [-30] + list(s) + [12]
        ys = [0] + [100 * (i + 1) / len(s) for i in range(len(s))] + [100]
        a.path(xs, ys, color=c, step=True)
        res.append(100 * (arr <= -10).mean())
    a.add(f'<line x1="{f1(a.X(-10))}" x2="{f1(a.X(-10))}" y1="{f1(a.Y(res[0]))}" y2="{f1(a.Y(res[1]))}" stroke="var(--ink)" stroke-width="2.5"/>')
    a.legend([(C1, f'Drug: {res[0]:.0f}% improve by ≥10 points', 'line'), (C2, f'Placebo: {res[1]:.0f}% improve by ≥10 points', 'line')], x=a.l + 14, y=a.Y(78))
    a.mark(-22, 22, 1)
    a.mark(-8.3, (res[0] + res[1]) / 2, 2)
    a.mark(5, 82, 3)
    return a.svg('Cumulative distribution of change (responder curves)'), res


def fig_estimand():
    a = Ax(H=300, xlim=(-1, 25), ylim=(-12, 1), l=64)
    a.axes(xticks=WK, yticks=range(-12, 1, 2), xlabel='Weeks since randomisation', ylabel='Mean change, drug arm (points)')
    a.hline(0, cls='ref')
    arm = ARMS[0]
    comp = [sum(tr[k] for tr, last in arm if last == len(WK)) / sum(1 for tr, last in arm if last == len(WK)) for k in range(len(WK))]
    obs = [sum(tr[k] for tr, last in arm if k < last) / sum(1 for tr, last in arm if k < last) for k in range(len(WK))]
    locf = []
    for k in range(len(WK)):
        vals = [tr[min(k, last - 1)] for tr, last in arm]
        locf.append(sum(vals) / len(vals))
    a.path(WK, comp, color=C1, w=2.2)
    a.path(WK, obs, color=C3, w=2.2, dash='6 4')
    a.path(WK, locf, color=C2, w=2.2, dash='2 3')
    a.legend([(C1, 'Completers only', 'line'), (C3, 'All observed data at each visit', 'dash'), (C2, 'Last observation carried forward (LOCF)', 'dash')], x=a.l + 14, y=a.Y(-8.5))
    return a.svg('Same arm, three ways of handling drop-out'), comp[-1], locf[-1]


def build():
    cdf, res = fig_cdf()
    est, comp24, locf24 = fig_estimand()
    nd = sum(1 for tr, last in ARMS[0] if last < len(WK))
    np_ = sum(1 for tr, last in ARMS[1] if last < len(WK))
    toc = [('means', '01', 'Mean change over time', 'Lines, error bars and LS means'),
           ('spag', '02', 'Spaghetti plots', 'Individual patients behind the mean'),
           ('cdf', '03', 'Cumulative distribution curves', 'Every responder threshold at once'),
           ('estimand', '04', 'Drop-out and estimands', 'Why the lines depend on the method'),
           ('traps', '05', 'Traps and checklist', 'Means hide distributions')]
    body = part('means', 'Concept', 'Mean change over time',
        col('<p>Trials with continuous outcomes (blood pressure, HbA1c, pain scores, lung function, depression scales) usually plot the <b>mean change from baseline</b> at each visit, by arm. Module 1 showed the basic anatomy. Two details matter most here.</p>',
            '<p><b>Observed means or model estimates?</b> Many trials plot least-squares (LS) means from a mixed model for repeated measures (MMRM), adjusted for baseline and stratification factors. These are model-based estimates under assumptions about missing data, not raw averages. The caption should say which.</p>',
            '<p><b>The treatment effect is the gap.</b> The difference between arms at the primary time point, with its 95% CI, is usually what the trial tested. Its clinical meaning depends on the minimal clinically important difference (MCID) for that scale.</p>'))
    body += part('spag', 'Individual data', 'Spaghetti plots: the patients behind the mean',
        figure('Change from baseline: individual lines and observed means', fig_spaghetti()),
        col('<p>Thin lines are individual patients; the thick line is the mean of those still being followed. Individual paths cross widely: some placebo patients improve more than the average drug patient. A smooth mean conceals this variability, and patients whose lines stop early (drop-outs) take their information with them.</p>'))
    body += part('cdf', 'Responders', 'Cumulative distribution curves: every threshold at once',
        figure('Proportion of patients reaching each level of improvement at week 24', cdf),
        keyed([('The y-axis is cumulative.', 'For any change on the x-axis, the curve gives the percentage of patients who improved at least that much (here, moving left means more improvement).'),
               ('Read the gap at a threshold.', f'At a responder threshold of −10 points, {res[0]:.0f}% on drug versus {res[1]:.0f}% on placebo: the vertical distance between the curves.'),
               ('The whole curve is shifted.', 'A drug that helps most patients a little shifts the whole curve; a drug that helps a subgroup a lot changes only part of it. The shape tells you which.')]),
        col('<p>FDA patient-focused drug development guidance encourages these empirical cumulative distribution function (eCDF) plots for clinical outcome assessments because they avoid choosing a single responder cut-off after the fact. If the curves cross, the benefit is not consistent across levels of change.</p>'))
    body += part('estimand', 'Missing data', 'Drop-out and estimands: why the lines depend on the method',
        figure('Drug-arm means under three missing-data approaches', est),
        col(f'<p>In this simulation {nd} drug and {np_} placebo patients stopped before week 24. The mean at week 24 is {comp24:.1f} points among completers but {locf24:.1f} with last observation carried forward. Completers are a selected group (those doing well stay); LOCF freezes patients at their last value, which is rarely realistic.</p>',
            '<p>ICH E9(R1) asks trials to define an <b>estimand</b>: the precise treatment effect of interest, including how <b>intercurrent events</b> (stopping treatment, rescue medication, death) are handled. A "treatment policy" estimand uses outcomes whatever happened; a "hypothetical" estimand asks what would have happened without the intercurrent event. Each needs a different analysis, and the plotted means should match the stated estimand.</p>'))
    body += part('traps', 'Pitfalls', 'Traps and a checklist',
        traps(['Reading LS means as raw averages, or raw means as adjusted estimates.', 'Ignoring a y-axis where "down is better".',
               'Comparing mean changes without a MCID: a statistically clear 1.5-point gain may not matter to patients.', 'Responder analyses with a threshold chosen after seeing the data.',
               'Plots of completers only, without saying so.']),
        checklist(['Observed means or model-based LS means, and with what error bars?', 'How many patients contribute at each visit?',
                   'What is the estimand, and how are intercurrent events and missing data handled?', 'Is there a cumulative distribution or responder analysis, with a pre-specified threshold?',
                   'What is the MCID, and does the CI for the difference include it?']),
        refs(['ICH E9(R1). Addendum on estimands and sensitivity analysis in clinical trials to the guideline on statistical principles for clinical trials. 2019.',
              'Mallinckrodt CH, et al. Recommendations for the primary analysis of continuous endpoints in longitudinal clinical trials. <i>Drug Inf J</i> 2008;42:303–319.',
              'US FDA. Patient-focused drug development: incorporating clinical outcome assessments into endpoints for regulatory decision-making. Guidance series, 2023.',
              'National Research Council. <i>The Prevention and Treatment of Missing Data in Clinical Trials</i>. National Academies Press; 2010.']))
    return page(13, 'Continuous Outcomes Over Time: Means, Spaghetti and Cumulative Distribution Plots',
                'How to read mean-change plots, individual-trajectory (spaghetti) plots and cumulative distribution (responder) curves, and why the way missing data and intercurrent events are handled changes the lines you see.',
                toc, body)
