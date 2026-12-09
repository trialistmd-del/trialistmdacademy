from tmd_ch import *  # noqa
from scipy.stats import chi2, norm


def sim_piecewise(seed, n, cuts, rates, accrual=12, cutoff=42):
    """Piecewise-exponential event times: rates[i] applies on [cuts[i], cuts[i+1])."""
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n):
        t, k = 0.0, 0
        while True:
            end = cuts[k + 1] if k + 1 < len(cuts) else math.inf
            w = rng.exponential(1 / rates[k])
            if t + w < end:
                t += w
                break
            t, k = end, k + 1
        out.append(t)
    t_ev = np.array(out)
    admin = cutoff - rng.uniform(0, accrual, n)
    tt = np.minimum(t_ev, admin)
    return np.round(tt, 2), (t_ev <= admin).astype(int)


def cox2(t1, e1, t0, e0):
    """Cox model with one binary covariate (Breslow ties): returns HR, 95% CI; plus the log-rank p-value."""
    t = np.concatenate([t1, t0]); e = np.concatenate([e1, e0]); g = np.concatenate([np.ones(len(t1)), np.zeros(len(t0))])
    times = np.unique(t[e == 1])
    b = 0.0
    for _ in range(30):
        U = I = 0.0
        for s in times:
            risk = t >= s
            d = e[(t == s)].sum()
            d1 = (e * g)[(t == s)].sum()
            n1, n0 = (g * risk).sum(), ((1 - g) * risk).sum()
            w = n1 * math.exp(b)
            p = w / (w + n0)
            U += d1 - d * p
            I += d * p * (1 - p)
        b += U / I
        if abs(U) < 1e-9:
            break
    se = 1 / math.sqrt(I)
    # log-rank (score test at b=0)
    O = Ex = V = 0.0
    for s in times:
        risk = t >= s
        d = e[t == s].sum(); d1 = (e * g)[t == s].sum()
        n1, n = (g * risk).sum(), risk.sum()
        O += d1; Ex += d * n1 / n
        if n > 1:
            V += d * (n1 / n) * (1 - n1 / n) * (n - d) / (n - 1)
    p = chi2.sf((O - Ex) ** 2 / V, 1)
    return math.exp(b), math.exp(b - 1.96 * se), math.exp(b + 1.96 * se), p


def rmst(xs, ys, tau):
    area, last_x, last_y = 0.0, 0.0, 1.0
    for x, y in zip(xs, ys):
        if x > tau:
            break
        area += (x - last_x) * last_y
        last_x, last_y = x, y
    return area + (tau - last_x) * last_y


SCEN = [
    ('Proportional hazards', [0], [0.06 * 0.65], [0], [0.06]),
    ('Delayed separation', [0, 4], [0.06, 0.06 * 0.5], [0, 4], [0.06, 0.06]),
    ('Crossing curves', [0, 5], [0.06 * 1.8, 0.06 * 0.45], [0, 5], [0.06, 0.06]),
]


def scenario(k, n=300):
    name, c1, r1, c0, r0 = SCEN[k]
    t1, e1 = sim_piecewise(300 + k, n, c1, r1)
    t0, e0 = sim_piecewise(400 + k, n, c0, r0)
    return t1, e1, t0, e0


def small_km(k):
    t1, e1, t0, e0 = scenario(k)
    hr, lo, hi, p = cox2(t1, e1, t0, e0)
    a = Ax(W=330, H=250, l=46, r=12, t=30, b=46, xlim=(0, 36), ylim=(0, 100))
    a.axes(xticks=[0, 12, 24, 36], yticks=[0, 50, 100], yfmt=lambda v: f'{v:g}%', xlabel='Months')
    for t, e, c in ((t1, e1, C1), (t0, e0, C2)):
        xs, ys, *_ = km_est(t, e)
        xs, ys = clip(xs, ys, 36)
        a.path(xs, [100 * v for v in ys], color=c, step=True)
    a.text(a.l, 16, SCEN[k][0], cls='lbl b', data=False)
    a.text(35, 92, f'HR {hr:.2f} ({lo:.2f}–{hi:.2f})', anchor='end', cls='lbl')
    a.text(35, 83, f'log-rank p = {p:.3f}' if p >= 0.001 else 'log-rank p < 0.001', anchor='end', cls='lbl s')
    return a.svg(SCEN[k][0]), (hr, lo, hi, p)


def fig_rmst(tau=24):
    t1, e1, t0, e0 = scenario(1)
    a = Ax(H=330, xlim=(0, 36), ylim=(0, 100), l=70)
    a.axes(xticks=range(0, 37, 6), yticks=range(0, 101, 20), yfmt=lambda v: f'{v:g}%', xlabel='Months since randomisation', ylabel='Overall survival')
    r = []
    curves = []
    for t, e, c in ((t1, e1, C1), (t0, e0, C2)):
        xs, ys, *_ = km_est(t, e)
        curves.append((xs, ys, c))
        r.append(rmst(xs, ys, tau))
    # shade area between curves up to tau
    grid = np.linspace(0, tau, 241)
    s1 = [surv_at(curves[0][0], curves[0][1], g) * 100 for g in grid]
    s0 = [surv_at(curves[1][0], curves[1][1], g) * 100 for g in grid]
    a.area(grid, [min(x, y) for x, y in zip(s1, s0)], [max(x, y) for x, y in zip(s1, s0)], color=C3, op=0.35)
    a.area(grid, [0] * len(grid), s0, color=C2, op=0.08)
    for xs, ys, c in curves:
        xs, ys = clip(xs, ys, 36)
        a.path(xs, [100 * v for v in ys], color=c, step=True)
    a.vline(tau, cls='thr', label=f'τ = {tau} months', dy=14)
    a.legend([(C1, f'Drug: RMST {r[0]:.1f} months', 'line'), (C2, f'Control: RMST {r[1]:.1f} months', 'line'), (C3, f'Difference {r[0] - r[1]:.1f} months', 'box')], x=a.X(25.5), y=a.Y(88))
    a.mark(3, 70, 1)
    a.mark(25.4, 58, 2)
    a.mark(18.5, (s1[185] + s0[185]) / 2, 3)
    return a.svg('Restricted mean survival time up to 24 months'), r


def fig_loglog():
    out = ''
    for k in (0, 2):
        t1, e1, t0, e0 = scenario(k)
        a = Ax(W=330, H=240, l=50, r=12, t=30, b=46, xlim=(0.5, 40), xlog=True, ylim=(-4.5, 1))
        a.axes(xticks=[0.5, 1, 2, 5, 10, 20, 40], yticks=[-4, -3, -2, -1, 0, 1], xlabel='Months (log scale)')
        for t, e, c in ((t1, e1, C1), (t0, e0, C2)):
            xs, ys, *_ = km_est(t, e)
            px, py = [], []
            for x, y in zip(xs, ys):
                if 0.5 <= x <= 40 and 0 < y < 1:
                    px.append(x); py.append(math.log(-math.log(y)))
            a.path(px, py, color=c, step=True)
        a.text(a.l, 16, ('Parallel lines: hazards proportional' if k == 0 else 'Lines cross: hazards not proportional'), cls='lbl b', data=False)
        out += a.svg('log(−log S) plot, ' + SCEN[k][0])
    return f'<div class="twocol">{out}</div>'


TOOL_JS = r'''
  bindTool('hrcalc', function(){
    var m=num('hr-med'), hr=num('hr-hr'), t=num('hr-t');
    if(!(m>0&&hr>0&&t>=0)){ $('hr-out').innerHTML=''; return; }
    var lam=Math.log(2)/m, sc=Math.exp(-lam*t), sd=Math.pow(sc,hr), md=m/hr;
    $('hr-out').innerHTML = outCells([['Drug median (months)', f(md,1), true], ['Control '+t+'-month survival', pct(sc,0)], ['Drug '+t+'-month survival', pct(sd,0), true], ['Absolute gain at '+t+' months', f((sd-sc)*100,0)+' points']]);
  });
  function outCells(cells){ return cells.map(function(c){ return '<div'+(c[2]?' class="hi"':'')+'><b>'+c[1]+'</b><span>'+c[0]+'</span></div>'; }).join(''); }
'''


def build():
    kms = [small_km(k) for k in range(3)]
    rm_svg, r = fig_rmst()
    hr0 = kms[0][1]
    toc = [('hr', '01', 'What a hazard ratio means', 'And what it does not'),
           ('ph', '02', 'Proportional hazards', 'Three curve shapes'),
           ('check', '03', 'Checking the assumption', 'log(−log) plots'),
           ('rmst', '04', 'RMST and milestones', 'Summaries that survive crossing curves'),
           ('calc', '05', 'Calculator', 'From HR to medians and landmark rates'),
           ('traps', '06', 'Traps and checklist', 'Before you quote an HR')]
    body = part('hr', 'Concept', 'What a hazard ratio means, and what it does not',
        col('<p>The <b>hazard</b> is the instantaneous event rate among patients still event-free: roughly, the chance of the event in the next short interval, given survival so far. The <b>hazard ratio (HR)</b> compares that rate between arms. It usually comes from a Cox proportional-hazards model, and is reported with a 95% confidence interval and a log-rank p-value.</p>',
            f'<p>In the first simulated trial below, HR = {hr0[0]:.2f} (95% CI {hr0[1]:.2f}–{hr0[2]:.2f}). The correct reading is: at any moment during follow-up, a patient on the drug who is still progression-free has about {100 * (1 - hr0[0]):.0f}% lower risk of progressing than a comparable patient on control.</p>'),
        h3('Three common misreadings'),
        steplist([('"32% fewer patients progressed."', 'Not necessarily. The proportion with an event depends on follow-up; the HR is a ratio of rates.'),
                  ('"Patients live 32% longer."', 'No. Under a constant hazard, the median ratio is 1/HR (e.g. HR 0.68 → medians about 1.47-fold apart), but real curves are rarely that simple.'),
                  ('"p&lt;0.05, so the effect is large."', 'The p-value says the curves differ; the HR and its CI say by how much. A narrow CI near 1 in a huge trial can be significant and trivial.')]))
    body += part('ph', 'Assumption', 'Proportional hazards: three curve shapes',
        col('<p>A single HR summarises the whole follow-up only if the ratio of hazards is roughly <b>constant over time</b> (proportional hazards). Many modern trials break this: immunotherapy curves often overlap for months before separating, and surgery or intensive regimens can cause early harm followed by later benefit.</p>'),
        f'<div class="twocol">{kms[0][0]}{kms[1][0]}{kms[2][0]}</div>',
        '<p class="fnote">' + SIM + ' 300 patients per arm in each scenario; teal = drug, orange = control. HR from a Cox model, p from the log-rank test, both computed on the simulated data.</p>',
        keyed([('Proportional hazards.', 'Curves separate early and the gap grows steadily. One HR is a fair summary.'),
               ('Delayed separation.', 'Identical for the first months, then the drug curve flattens. The single HR averages "no effect" with "large effect", so it depends on how long patients were followed, and the log-rank test loses power.'),
               ('Crossing curves.', 'Early harm, later benefit. The HR may sit near 1 and the log-rank p may be unimpressive while the long-term picture differs sharply. The HR alone would mislead.')]))
    body += part('check', 'Diagnostics', 'Checking the assumption',
        fig_loglog(),
        '<p class="fnote">' + SIM + '</p>',
        col('<p>Plotting log(−log S(t)) against log time is the classic check: under proportional hazards the two arms give roughly <b>parallel</b> lines. Converging or crossing lines signal non-proportional hazards. Papers may instead report a test of Schoenfeld residuals, or a time-varying HR.</p>',
            '<p>When hazards are not proportional, look for pre-specified alternatives: restricted mean survival time, milestone rates, weighted log-rank tests (for example Fleming-Harrington weights that emphasise late differences) or a combination test such as MaxCombo. A method chosen after seeing the curves is far less convincing.</p>'))
    body += part('rmst', 'Alternatives', 'RMST and milestone rates',
        figure('The area between the curves, up to a chosen time τ', rm_svg),
        keyed([('Area under each curve = mean event-free time.', 'The restricted mean survival time (RMST) is the area under the KM curve from 0 to τ: the average number of months alive (or event-free) within that window.'),
               ('Choose τ in advance.', 'τ should be a time with enough patients still at risk in both arms, and named in the protocol or SAP.'),
               ('The shaded gap is the effect.', f'Here the drug adds {r[0] - r[1]:.1f} months on average over the first 24 months ({r[0]:.1f} vs {r[1]:.1f}). That is an absolute, clinically readable number that stays valid when hazards are not proportional.')]),
        col('<p><b>Milestone rates</b> (12-month or 24-month survival) are the curve heights at fixed times. Report them with confidence intervals, and only at times chosen in advance, otherwise the most flattering time point can be cherry-picked.</p>'))
    body += part('calc', 'Tool', 'From a hazard ratio to medians and landmark rates',
        col('<p>If both arms have a constant hazard (exponential survival), the drug median equals the control median divided by the HR, and drug survival at time t equals control survival raised to the power HR: S<sub>drug</sub>(t) = S<sub>control</sub>(t)<sup>HR</sup>. The second rule holds under any proportional-hazards model, not just exponential.</p>'),
        calc('hrcalc', [('hr-med', 'Control median (months)', 8, 0.5), ('hr-hr', 'Hazard ratio', 0.68, 0.01), ('hr-t', 'Landmark time (months)', 12, 1)], 'hr-out',
             'Assumes proportional hazards (and, for the median, exponential survival). Real trials rarely match this exactly.'))
    body += part('traps', 'Pitfalls', 'Traps and a checklist',
        traps(['Quoting an HR without its confidence interval or without checking whether the curves cross.',
               'Treating "HR 0.70" in a trial with 18 months\' follow-up as equal to "HR 0.70" with 5 years: under non-proportional hazards the average HR shifts with follow-up.',
               'Comparing HRs across trials with different control arms: an HR is relative to its own comparator.',
               'Reading an HR as a ratio of medians, a proportion of patients helped, or a gain in life expectancy.',
               'Ignoring crossover: if control patients switch to the drug at progression, the overall survival HR is diluted toward 1.']),
        checklist(['Is the HR from a stratified Cox model, and were the stratification factors pre-specified?', 'Do the KM curves cross, or overlap early?',
                   'Was proportional hazards checked, and what was the pre-specified plan if it failed?', 'Are RMST or milestone rates given, at pre-specified times?',
                   'How many events, and was this the final or an interim analysis?', 'What absolute difference does the HR imply at clinically meaningful times?']),
        refs(['Cox DR. Regression models and life-tables. <i>J R Stat Soc B</i> 1972;34:187–220.',
              'Royston P, Parmar MKB. Restricted mean survival time: an alternative to the hazard ratio for the design and analysis of randomized trials with a time-to-event outcome. <i>BMC Med Res Methodol</i> 2013;13:152.',
              'Uno H, et al. Moving beyond the hazard ratio in quantifying the between-group difference in survival analysis. <i>J Clin Oncol</i> 2014;32:2380–2385.',
              'Lin RS, et al. Alternative analysis methods for time to event endpoints under nonproportional hazards: a comparative analysis. <i>Stat Biopharm Res</i> 2020;12:187–198.',
              'ICH E9(R1). Addendum on estimands and sensitivity analysis in clinical trials. 2019.']))
    return page(3, 'Hazard Ratios, Crossing Curves and Restricted Mean Survival Time',
                'What a hazard ratio does and does not say, why proportional hazards matter, how delayed separation and crossing curves change the picture, and how RMST and milestone rates give absolute, interpretable effects.',
                toc, body, TOOL_JS)
