from tmd_ch import *  # noqa


def sim_cr(seed=505, n=500, h_rel=0.025, h_death=0.03, cutoff=60, accrual=24):
    rng = np.random.default_rng(seed)
    t1 = rng.exponential(1 / h_rel, n)
    t2 = rng.exponential(1 / h_death, n)
    adm = cutoff - rng.uniform(0, accrual, n)
    t = np.minimum.reduce([t1, t2, adm])
    cause = np.where(t == t1, 1, np.where(t == t2, 2, 0))
    return np.round(t, 2), cause


def aalen_johansen(t, cause, k):
    order = np.argsort(t, kind='stable')
    t, cause = t[order], cause[order]
    S, F, at = 1.0, 0.0, len(t)
    xs, ys = [0.0], [0.0]
    i = 0
    while i < len(t):
        tt = t[i]; j = i; dk = dall = c = 0
        while j < len(t) and t[j] == tt:
            dall += cause[j] > 0; dk += cause[j] == k; j += 1
        if dall:
            F += S * dk / at
            S *= 1 - dall / at
            xs.append(float(tt)); ys.append(F)
        at -= j - i
        i = j
    return xs, ys


T, CAUSE = sim_cr()


def fig_overestimate():
    a = Ax(H=330, xlim=(0, 60), ylim=(0, 80), l=70)
    a.axes(xticks=range(0, 61, 12), yticks=range(0, 81, 10), yfmt=lambda v: f'{v:g}%', xlabel='Months since diagnosis', ylabel='Cumulative incidence of relapse')
    xs, ys, *_ = km_est(T, (CAUSE == 1).astype(int))
    xk, yk = clip(xs, [1 - v for v in ys], 60)
    xa, ya = clip(*aalen_johansen(T, CAUSE, 1), 60)
    a.path(xk, [100 * v for v in yk], color=C2, step=True, dash='6 4')
    a.path(xa, [100 * v for v in ya], color=C1, step=True)
    k5 = surv_at(xk, yk, 48); a5 = surv_at(xa, ya, 48)
    a.add(f'<line x1="{f1(a.X(48))}" x2="{f1(a.X(48))}" y1="{f1(a.Y(100 * k5))}" y2="{f1(a.Y(100 * a5))}" stroke="var(--ink)" stroke-width="2"/>')
    a.legend([(C2, '1 − Kaplan-Meier (deaths censored)', 'dash'), (C1, 'Cumulative incidence (Aalen-Johansen)', 'line')], x=a.l + 14, y=a.t + 14)
    a.mark(30, 100 * surv_at(xk, yk, 30) + 7, 1)
    a.mark(30, 100 * surv_at(xa, ya, 30) - 7, 2)
    a.mark(50.5, 100 * (k5 + a5) / 2, 3)
    return a.svg('1 − KM overestimates relapse when death competes'), k5, a5


def fig_stacked():
    a = Ax(H=320, xlim=(0, 60), ylim=(0, 100), l=70)
    a.axes(xticks=range(0, 61, 12), yticks=range(0, 101, 20), yfmt=lambda v: f'{v:g}%', xlabel='Months since diagnosis', ylabel='Proportion of patients')
    g = np.linspace(0, 60, 241)
    x1, y1 = aalen_johansen(T, CAUSE, 1)
    x2, y2 = aalen_johansen(T, CAUSE, 2)
    f1_ = [100 * surv_at(x1, y1, v) for v in g]
    f2_ = [100 * surv_at(x2, y2, v) for v in g]
    a.area(g, [0] * len(g), f1_, color=C1, op=0.55)
    a.area(g, f1_, [p + q for p, q in zip(f1_, f2_)], color=C2, op=0.45)
    a.area(g, [p + q for p, q in zip(f1_, f2_)], [100] * len(g), color=C3, op=0.12)
    a.text(40, 12, 'Relapse', cls='lbl b'); a.text(40, 100 * 0.5 * (surv_at(x1, y1, 40) * 2 + surv_at(x2, y2, 40)), 'Death without relapse', cls='lbl b')
    a.text(6, 90, 'Alive, relapse-free', cls='lbl b')
    return a.svg('Stacked cumulative incidence: the three states add to 100%')


def fig_mace():
    rng = np.random.default_rng(55)
    out = []
    a = Ax(H=320, xlim=(0, 48), ylim=(0, 14), l=70)
    a.axes(xticks=range(0, 49, 6), yticks=range(0, 15, 2), yfmt=lambda v: f'{v:g}%', xlabel='Months since randomisation', ylabel='Cumulative incidence of MACE')
    for lam, c, name in ((0.0024 * 0.85, C1, 'Drug'), (0.0024, C2, 'Placebo')):
        n = 4000
        te = rng.exponential(1 / lam, n)
        adm = 48 - rng.uniform(0, 18, n)
        t = np.minimum(te, adm); e = (te <= adm).astype(int)
        xs, ys, lo, hi, _ = km_est(t, e)
        xs, yc = clip(xs, [1 - v for v in ys], 48)
        a.path(xs, [100 * v for v in yc], color=c, step=True)
        out.append((name, 100 * surv_at(xs, yc, 36)))
    a.legend([(C1, 'Drug', 'line'), (C2, 'Placebo', 'line')], x=a.l + 14, y=a.t + 14)
    a.text(47, 13, 'y-axis runs 0–14%: events are rare', anchor='end', cls='lbl s')
    return a.svg('Cumulative event curves in a large outcomes trial (4,000 per arm)'), out


def build():
    s1, k5, a5 = fig_overestimate()
    mace_svg, mace = fig_mace()
    nrel, ndeath = int((CAUSE == 1).sum()), int((CAUSE == 2).sum())
    toc = [('up', '01', 'Curves that go up', 'Cumulative incidence'),
           ('cr', '02', 'Competing risks', 'Why 1 − KM can mislead'),
           ('stack', '03', 'Stacked incidence plots', 'All outcomes at once'),
           ('mace', '04', 'Event curves in outcomes trials', 'Small numbers, long follow-up'),
           ('traps', '05', 'Traps and checklist', 'Cause-specific vs subdistribution')]
    body = part('up', 'Concept', 'Curves that go up: cumulative incidence',
        col('<p>Survival curves fall from 100%. <b>Cumulative incidence</b> curves rise from 0% and show the proportion of patients who have had the event by each time. Cardiovascular outcomes trials, infection, relapse and adverse-event analyses often use them because the event is uncommon and "rising risk" is easier to read than a curve hugging 100%.</p>',
            '<p>With a single kind of event and no competing events, cumulative incidence is simply 1 − Kaplan-Meier. The difficulty starts when another event can happen first and <b>prevents</b> the event of interest.</p>'))
    body += part('cr', 'Competing risks', 'Competing risks: why 1 − KM can mislead',
        col(f'<p>Consider relapse after treatment in older patients, many of whom die of other causes first. A patient who dies without relapse can never relapse. In this simulated cohort of 500 patients, {nrel} relapsed and {ndeath} died without relapse.</p>',
            '<p>If deaths are simply <b>censored</b> and 1 − KM is plotted, the method assumes those patients could still relapse later, as if they were merely lost to follow-up. That inflates the estimated relapse risk. The <b>Aalen-Johansen</b> estimator (the standard cumulative incidence function) treats death as a competing event and gives the actual proportion who relapse.</p>'),
        figure('Relapse risk estimated two ways in the same patients', s1),
        keyed([('1 − KM (dashed).', 'Censors deaths. It answers "what would relapse risk be if nobody could die of anything else?": a hypothetical world.'),
               ('Cumulative incidence (solid).', 'Counts deaths as a competing event. It answers "what proportion of these patients will actually relapse?"'),
               ('The gap.', f'At 4 years: {100 * k5:.0f}% by 1 − KM versus {100 * a5:.0f}% by cumulative incidence. The more common the competing event, the bigger the overestimate.')]))
    body += part('stack', 'All outcomes together', 'Stacked cumulative incidence plots',
        figure('Every patient is in exactly one state at each time', fig_stacked()),
        col('<p>Stacking the cumulative incidence of each event type shows the full picture: at any time the bands for relapse, death without relapse and "still event-free" add to 100%. A drug that lowers relapse may simply move patients into the "death" band if it causes harm, and a stacked plot makes that visible.</p>'))
    body += part('mace', 'Outcomes trials', 'Event curves in large outcomes trials',
        figure('Major adverse cardiovascular events (MACE), drug versus placebo', mace_svg),
        col(f'<p>Cardiovascular and safety-outcome trials follow thousands of patients to catch a few hundred events. Their curves rise slowly, so the y-axis is legitimately cut to the event range (here 0–14%). At 36 months the simulated cumulative incidence is {mace[0][1]:.1f}% on drug and {mace[1][1]:.1f}% on placebo, an absolute difference of about {mace[1][1] - mace[0][1]:.1f} points, even though the HR (about 0.85 by design) sounds impressive.</p>',
            '<p>Read these curves with the number at risk and the absolute difference at fixed times, and check whether the endpoint is a composite (for example cardiovascular death, myocardial infarction or stroke). A composite is only as convincing as its most important component.</p>'))
    body += part('traps', 'Pitfalls', 'Traps and a checklist',
        traps(['Plotting 1 − KM for an event that death (or transplant, or treatment switch) can pre-empt.',
               'Confusing the two hazard ratios: a <b>cause-specific</b> HR describes the event rate among those still alive and event-free (good for causal questions); the <b>Fine-Gray subdistribution</b> HR relates to the cumulative incidence (good for prediction). They can differ in size and even direction.',
               'Reading a cut-off y-axis (0–14%) as if it were 0–100%: the curves look further apart than they are in absolute terms.',
               'Ignoring which components drive a composite endpoint.']),
        checklist(['Is there a competing event (death, transplant, switch) that prevents the event of interest?', 'Is the curve 1 − KM or a cumulative incidence function?',
                   'Which HR is reported: cause-specific or subdistribution?', 'What is the absolute difference at clinically relevant times?', 'For composites, what does each component contribute?']),
        refs(['Austin PC, Lee DS, Fine JP. Introduction to the analysis of survival data in the presence of competing risks. <i>Circulation</i> 2016;133:601–609.',
              'Fine JP, Gray RJ. A proportional hazards model for the subdistribution of a competing risk. <i>J Am Stat Assoc</i> 1999;94:496–509.',
              'Pintilie M. Analysing and interpreting competing risk data. <i>Stat Med</i> 2007;26:1360–1367.',
              'Pocock SJ, Clayton TC, Altman DG. Survival plots of time-to-event outcomes in clinical trials: good practice and pitfalls. <i>Lancet</i> 2002;359:1686–1689.']))
    return page(5, 'Cumulative Incidence and Competing Risks',
                'Rising event curves, why 1 − Kaplan-Meier overstates risk when death or another event competes, stacked incidence plots, and how to read event curves from large cardiovascular outcomes trials.',
                toc, body)
