from tmd_ch import *  # noqa


def sim_arms(seed=202, n=160, med_c=8.0, hr=0.68, accrual=18, cutoff=36, drop=0.01):
    rng = np.random.default_rng(seed)
    arms = []
    for lam in (math.log(2) / med_c * hr, math.log(2) / med_c):
        t_ev = rng.exponential(1 / lam, n)
        entry = rng.uniform(0, accrual, n)
        admin = cutoff - entry
        t_drop = rng.exponential(1 / drop, n)
        t = np.minimum.reduce([t_ev, admin, t_drop])
        e = (t_ev <= np.minimum(admin, t_drop)).astype(int)
        arms.append((np.round(t, 2), e, np.round(admin, 2)))
    return arms


ARMS = sim_arms()
GRID = list(range(0, 37, 6))


def median_ci(xs, lo, hi):
    lo_m = next((x for x, y in zip(xs, lo) if y <= 0.5), None)
    hi_m = next((x for x, y in zip(xs, hi) if y <= 0.5), None)
    return lo_m, hi_m


def fig_main():
    (te, ee, _), (tc, ec, _) = ARMS
    a = Ax(H=400, xlim=(0, 37), ylim=(0, 100), b=46, l=70)
    a.axes(xticks=GRID, yticks=range(0, 101, 20), yfmt=lambda v: f'{v:g}%', xlabel='Months since randomisation', ylabel='Progression-free survival')
    rows = km_panel(a, [('Drug', te, ee, C1), ('Control', tc, ec, C2)], GRID)
    meds = [median_from(r[3], r[4]) for r in rows]
    a.hline(50, cls='guide')
    for m_, c in zip(meds, (C1, C2)):
        a.add(f'<line class="guide" x1="{f1(a.X(m_))}" x2="{f1(a.X(m_))}" y1="{f1(a.Y(50))}" y2="{f1(a.Y(0))}" style="stroke:{c}"/>')
    s12 = [surv_at(r[3], r[4], 12) for r in rows]
    a.add(f'<line x1="{f1(a.X(12))}" x2="{f1(a.X(12))}" y1="{f1(a.Y(100 * s12[0]))}" y2="{f1(a.Y(100 * s12[1]))}" stroke="var(--ink)" stroke-width="2"/>')
    a.legend([(C1, 'Drug', 'line'), (C2, 'Control', 'line')], x=a.l + a.pw - 120, y=a.t + 16)
    a.mark(0.9, 96, 1)
    # first visible step of control
    xs, ys = rows[1][3], rows[1][4]
    k = next(i for i, x in enumerate(xs) if x > 2.5)
    a.mark(xs[k] - 0.6, 100 * ys[k] - 6, 2)
    cens_t = sorted(t for t, e in zip(te, ee) if e == 0 and 14 < t < 22)[0]
    a.mark(cens_t, 100 * surv_at(rows[0][3], rows[0][4], cens_t) + 8, 3)
    a.mark(meds[1] - 1.4, 50 + 6, 4)
    a.mark(12.8, 100 * (s12[0] + s12[1]) / 2, 5)
    a.mark(33.5, 100 * rows[0][4][-1] + 9, 6)
    a.mark(a.X(36) + 30, a.t + a.ph + 62, 7, data=False)
    return a.svg('Annotated Kaplan-Meier plot of progression-free survival', extra_h=56), rows, meds, s12


def fig_ci(rows):
    a = Ax(H=330, xlim=(0, 37), ylim=(0, 100), l=70)
    a.axes(xticks=GRID, yticks=range(0, 101, 20), yfmt=lambda v: f'{v:g}%', xlabel='Months since randomisation', ylabel='Progression-free survival')
    for (name, nr, c, xs, ys, lo, hi) in rows[:1]:
        xe, ye = clip(xs, ys, 36)
        k = len(xe) - 1
        a.area(xe, [100 * v for v in lo[:k] + [lo[k - 1]]], [100 * v for v in hi[:k] + [hi[k - 1]]], color=c, op=0.2, step=True)
        a.path(xe, [100 * v for v in ye], color=c, step=True)
    a.text(20, 78, 'The band widens as fewer patients remain at risk', cls='lbl')
    return a.svg('Drug arm with pointwise 95% confidence band')


def fig_followup():
    a = Ax(H=300, xlim=(0, 37), ylim=(0, 100), l=70)
    a.axes(xticks=GRID, yticks=range(0, 101, 20), yfmt=lambda v: f'{v:g}%', xlabel='Months since randomisation', ylabel='Still being followed')
    allt = np.concatenate([ARMS[0][0], ARMS[1][0]])
    alle = np.concatenate([ARMS[0][1], ARMS[1][1]])
    xs, ys, *_ = km_est(allt, 1 - alle)
    xc, yc = clip(xs, ys, 36)
    a.path(xc, [100 * v for v in yc], color=C3, step=True)
    mf = median_from(xs, ys)
    a.hline(50, cls='guide')
    a.add(f'<line class="guide" x1="{f1(a.X(mf))}" x2="{f1(a.X(mf))}" y1="{f1(a.Y(50))}" y2="{f1(a.Y(0))}"/>')
    a.text(mf - 0.8, 54, f'median follow-up ≈ {mf:.1f} months', cls='lbl b', anchor='end')
    return a.svg('Reverse Kaplan-Meier: censoring treated as the event'), mf


def build():
    svg, rows, meds, s12 = fig_main()
    ci_svg = fig_ci(rows)
    fu_svg, mf = fig_followup()
    mlo, mhi = median_ci(rows[0][3], rows[0][5], rows[0][6])
    ev = [int(ARMS[0][1].sum()), int(ARMS[1][1].sum())]
    toc = [('idea', '01', 'What the curve estimates', 'Survival probability over time'),
           ('read', '02', 'Read it step by step', 'An annotated example'),
           ('numbers', '03', 'Getting numbers off the curve', 'Medians, landmarks and their CIs'),
           ('followup', '04', 'Follow-up and maturity', 'Reverse KM, events, the tail'),
           ('traps', '05', 'Traps and checklist', 'What experienced readers miss')]
    body = part('idea', 'Concept', 'What a Kaplan-Meier curve estimates',
        col('<p>A Kaplan-Meier (KM) curve estimates the probability of remaining <b>event-free</b> (alive, or alive without progression) at each point in time. It handles the central problem of trial data: patients are followed for different lengths of time, and many have not had the event when the data are cut. Those patients are <b>censored</b>: we know they were event-free up to their last contact, and nothing after.</p>',
            '<p>The curve only moves when an event happens. At each event time it drops by the fraction of patients still <b>at risk</b> who had the event. Censored patients leave the risk set without causing a drop. So late drops are larger, because the same single event is divided by fewer patients.</p>'),
        worked('The arithmetic of one step', ['Suppose 80 patients are still at risk at month 10 and 2 progress at that time. The curve is multiplied by (1 − 2/80) = 0.975. If it stood at 60%, it falls to 58.5%.',
                                               'With only 8 patients at risk, the same 2 events multiply the curve by 0.75: from 60% to 45%. This is why the right-hand end of a KM curve jumps in big, unreliable steps.']))
    body += part('read', 'Annotated example', 'Read it step by step',
        figure('Progression-free survival, drug versus control (160 patients per arm)', svg),
        keyed([('Every curve starts at 100%.', 'At randomisation everyone is event-free. The y-axis should run from 0 to 100% so drops are seen in proportion.'),
               ('Each vertical drop is one or more events.', 'The height of a drop depends on how many patients were at risk at that moment.'),
               ('Tick marks are censored patients.', 'Small vertical ticks show patients whose follow-up ended event-free. Clusters of ticks often reflect the data cut-off, not drop-out.'),
               ('Median: where the curve crosses 50%.', f'Read across from 50% and down to the x-axis. Here: drug {meds[0]:.1f} months, control {meds[1]:.1f} months.'),
               ('Landmark: the vertical gap at a fixed time.', f'At 12 months, {100 * s12[0]:.0f}% of the drug arm and {100 * s12[1]:.0f}% of the control arm are progression-free: a {100 * (s12[0] - s12[1]):.0f}-point absolute difference.'),
               ('The tail.', 'Few patients remain, so each event moves the curve a lot and the estimate is imprecise. A flat tail is not proof of cure.'),
               ('The number-at-risk table.', 'Patients still followed and event-free at each time. Always read it with the curve: it tells you where the curve is worth reading.')]))
    body += part('numbers', 'Extracting numbers', 'Getting numbers off the curve',
        figure('Uncertainty around the drug-arm curve', ci_svg),
        col(f'<p><b>Median and its confidence interval.</b> The median is the first time the curve reaches 50% or below. Its 95% CI is read where the lower and upper confidence limits cross 50%: here about {mlo:.1f} to {mhi:.1f} months for the drug arm. If the curve never reaches 50%, the median is "not reached" (NR); that means fewer than half had the event, not that the drug cures.</p>' if mlo and mhi else '<p><b>Median and its confidence interval.</b> Read where the confidence limits cross 50%.</p>',
            '<p><b>Landmark (milestone) rates</b> are the curve height at a pre-chosen time, such as 12-month PFS or 2-year OS. They are easy to explain to patients but describe one moment only, and were ideally chosen in advance.</p>',
            f'<p><b>Events, not patients, carry the information.</b> This simulated trial had {ev[0]} events in the drug arm and {ev[1]} in the control arm. A trial with 300 patients and 40 events is far less mature than its size suggests.</p>'),
        callout('<b>A median is one point on the curve.</b> Two curves can share the same median and differ greatly elsewhere, or have very different medians with little difference in mean survival time. Look at the whole shape.'))
    body += part('followup', 'Maturity', 'Follow-up, maturity and the tail',
        figure('How long were patients followed?', fu_svg),
        col(f'<p><b>Median follow-up</b> is best estimated by the <b>reverse Kaplan-Meier</b> method: flip the roles, so being censored is the "event" and having the outcome counts as censoring. The curve shows how many patients are still under observation. Here the median follow-up is about {mf:.1f} months. Simply taking the median time on study understates it, because patients who had events early stop contributing.</p>',
            '<p><b>Maturity.</b> Survival data are mature when enough events have occurred for medians and the hazard ratio to be stable. Ask how many events were seen against how many the trial planned. Interim overall survival analyses with few deaths often change later.</p>',
            '<p><b>Where to stop reading.</b> Many statisticians curtail the plotted curve when fewer than about 10–20% of patients, or a few dozen, remain at risk. If the curve runs to the edge with 3 patients at risk, discount the last stretch.</p>'))
    body += part('traps', 'Pitfalls', 'Traps and a checklist',
        traps(['Reading a flat tail as a plateau or "cure" when only a handful remain at risk.',
               'Comparing medians across trials with different populations, assessment schedules and follow-up.',
               'Calling a difference in medians the treatment effect: the hazard ratio or the difference in restricted mean survival summarises the whole curve.',
               'Ignoring heavy censoring early on, which can mean informative drop-out (sicker patients leaving), breaking the KM assumption that censoring is unrelated to prognosis.',
               'A y-axis that starts at 40% or 50%, which exaggerates the gap between curves.',
               'Assuming PFS events were assessed equally often in both arms: different scan schedules shift progression dates.']),
        h3('Questions to ask of any published KM plot'),
        checklist(['Is there a number-at-risk table, and how many remain at the right-hand end?', 'How many events, and what was the median follow-up (reverse KM)?',
                   'Are the median and landmark rates given with confidence intervals?', 'Was the endpoint assessed blinded, by independent central review?',
                   'Is the analysis intention-to-treat, and were censoring rules (new therapy, missed scans) pre-specified?', 'Do the curves separate early, late, or cross? (See Module 3.)']),
        refs(['Kaplan EL, Meier P. Nonparametric estimation from incomplete observations. <i>J Am Stat Assoc</i> 1958;53:457–481.',
              'Pocock SJ, Clayton TC, Altman DG. Survival plots of time-to-event outcomes in clinical trials: good practice and pitfalls. <i>Lancet</i> 2002;359:1686–1689.',
              'Schemper M, Smith TL. A note on quantifying follow-up in studies of failure time. <i>Control Clin Trials</i> 1996;17:343–346.',
              'Morris TP, et al. Proposals on Kaplan-Meier plots in medical research and a survey of stakeholder views: KMunicate. <i>BMJ Open</i> 2019;9:e030215.']))
    return page(2, 'Kaplan-Meier Curves: Steps, Censoring, Medians and the Number at Risk',
                'How the curve is built, how to read medians and landmark rates with their uncertainty, how to judge follow-up and maturity, and why the right-hand tail is the least trustworthy part of the plot.',
                toc, body)
