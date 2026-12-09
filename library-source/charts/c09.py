from tmd_ch import *  # noqa

KA, KE, V, F, DOSE = 1.2, math.log(2) / 8, 40.0, 0.8, 200.0   # 1/h, 1/h (t1/2 8 h), L, -, mg
TIMES = [0.25, 0.5, 1, 1.5, 2, 3, 4, 6, 8, 12, 16, 24, 36, 48]


def conc(t, dose=DOSE, ka=KA, ke=KE, v=V):
    return F * dose * ka / (v * (ka - ke)) * (math.exp(-ke * t) - math.exp(-ka * t)) if t > 0 else 0.0


def subjects(n=12, seed=909):
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n):
        ka, ke, v = KA * math.exp(rng.normal(0, .3)), KE * math.exp(rng.normal(0, .25)), V * math.exp(rng.normal(0, .2))
        out.append([conc(t, ka=ka, ke=ke, v=v) * math.exp(rng.normal(0, .08)) for t in TIMES])
    return np.array(out)


S = subjects()
GM = np.exp(np.log(S).mean(0))
GSD = np.exp(np.log(S).std(0, ddof=1))


def nca(c, t=TIMES):
    tt, cc = [0.0] + list(t), [0.0] + list(c)
    auc = sum((tt[i + 1] - tt[i]) * (cc[i] + cc[i + 1]) / 2 for i in range(len(tt) - 1))
    k = len(tt) - 4
    lx, ly = np.array(tt[k:]), np.log(np.array(cc[k:]))
    lz = -np.polyfit(lx, ly, 1)[0]
    i = int(np.argmax(cc))
    return dict(cmax=cc[i], tmax=tt[i], auc_t=auc, lz=lz, thalf=math.log(2) / lz, auc_inf=auc + cc[-1] / lz)


def fig_ct():
    N = nca(GM)
    out = ''
    for log in (False, True):
        a = Ax(W=330, H=260, l=50, r=12, t=30, b=46, xlim=(0, 48), ylim=(0.1, 6) if log else (0, 5), ylog=log)
        a.axes(xticks=[0, 12, 24, 36, 48], yticks=[0.1, 0.3, 1, 3] if log else [0, 1, 2, 3, 4, 5], xlabel='Hours after dose')
        if not log:
            a.area([0] + TIMES, [0] * (len(TIMES) + 1), [0] + list(GM), color=C1, op=0.15)
        for row in S:
            a.path(TIMES, list(row), color=C3, w=1, op=0.35)
        a.path(TIMES, list(GM), color=C1, w=2.6)
        for tt, g in zip(TIMES, GM):
            a.dot(tt, g, color=C1, r=3)
        if not log:
            a.mark(N['tmax'] + 3, N['cmax'] + 0.25, 1)
            a.mark(N['tmax'], 0.35, 2)
            a.mark(14, 0.7, 3)
        else:
            a.path([16, 48], [conc(16) * 1.25, conc(16) * 1.25 * math.exp(-N['lz'] * 32)], color=C2, w=2, dash='5 4')
            a.mark(34, 0.9, 4)
        a.text(a.l, 16, 'Linear scale' if not log else 'Semi-log scale', cls='lbl b', data=False)
        out += a.svg('Concentration-time, ' + ('semi-log' if log else 'linear'))
    return f'<div class="twocol">{out}</div>', N


def fig_multiple(tau=12, n=8):
    t = np.linspace(0, tau * n, 600)
    c = [sum(conc(x - k * tau) for k in range(n) if x - k * tau > 0) for x in t]
    a = Ax(H=280, xlim=(0, tau * n), ylim=(0, 8), l=60)
    a.axes(xticks=range(0, tau * n + 1, 24), yticks=range(0, 9, 2), xlabel='Hours (200 mg every 12 hours)', ylabel='Concentration (mg/L)')
    a.path(list(t), c, color=C1)
    css = [x for x, tt in zip(c, t) if tt > tau * (n - 1)]
    cmax_ss, cmin_ss = max(css), min(x for x, tt in zip(c, t) if tt > tau * (n - 1) + 0.5)
    a.hline(cmax_ss, cls='guide', label=f'Cmax,ss ≈ {cmax_ss:.1f}', anchor='start', dy=-5)
    a.hline(cmin_ss, cls='guide', label=f'Ctrough,ss ≈ {cmin_ss:.1f}', anchor='start', dy=14)
    R = 1 / (1 - math.exp(-KE * tau))
    a.text(tau * n - 2, 0.7, f'accumulation ratio 1/(1 − e^(−k·τ)) = {R:.2f}', anchor='end', cls='lbl')
    return a.svg('Repeated dosing to steady state'), R


def fig_prop(seed=919):
    rng = np.random.default_rng(seed)
    doses = [25, 50, 100, 200, 400]
    pts = []
    for d in doses:
        for _ in range(6):
            pts.append((d, 30 * (d / 100) ** 0.9 * math.exp(rng.normal(0, .25))))
    x, y = np.log([p[0] for p in pts]), np.log([p[1] for p in pts])
    b, a0 = np.polyfit(x, y, 1)
    res = y - (a0 + b * x)
    se = math.sqrt((res ** 2).sum() / (len(x) - 2) / ((x - x.mean()) ** 2).sum())
    a = Ax(H=300, xlim=(18, 560), ylim=(3, 150), xlog=True, ylog=True, l=64)
    a.axes(xticks=doses, yticks=[3, 10, 30, 100], xlabel='Dose (mg), log scale', ylabel='AUC (mg·h/L), log scale')
    for d, v in pts:
        a.dot(d, v, color=C1, r=3.2, open_=True)
    xs = [20, 500]
    a.path(xs, [math.exp(a0 + b * math.log(v)) for v in xs], color=C1, w=2.2)
    ref = math.exp(a0 + b * math.log(100))
    a.path(xs, [ref * v / 100 for v in xs], color=C2, w=1.8, dash='6 4')
    a.legend([(C1, f'Fitted power model, slope β = {b:.2f} (95% CI {b - 2.05 * se:.2f}–{b + 2.05 * se:.2f})', 'line'), (C2, 'Exact proportionality, slope 1', 'dash')], x=a.l + 14, y=a.t + 14)
    return a.svg('Dose proportionality on log-log axes'), b, b - 2.05 * se, b + 2.05 * se


def fig_emax(seed=929):
    rng = np.random.default_rng(seed)
    E0, Emax, ED50, h = 2.0, 14.0, 40.0, 1.2
    doses = [0, 10, 25, 50, 100, 200]
    a = Ax(H=300, xlim=(3, 300), ylim=(0, 18), xlog=True, l=64)
    a.axes(xticks=[5, 10, 25, 50, 100, 200], yticks=range(0, 19, 3), xlabel='Dose (mg), log scale; placebo plotted at the left edge', ylabel='Mean improvement (points)')
    xs = np.exp(np.linspace(math.log(3), math.log(300), 120))
    a.path(list(xs), [E0 + Emax * v ** h / (ED50 ** h + v ** h) for v in xs], color=C1)
    for d in doses:
        m = E0 + Emax * d ** h / (ED50 ** h + d ** h) + rng.normal(0, 0.8)
        se = 1.1
        xd = d if d else 4
        a.add(f'<line x1="{f1(a.X(xd))}" x2="{f1(a.X(xd))}" y1="{f1(a.Y(m - 1.96 * se))}" y2="{f1(a.Y(m + 1.96 * se))}" stroke="var(--ink)" stroke-width="1.6"/>')
        a.dot(xd, m, color='var(--ink)', r=4.5, shape='sq' if d else 'circle')
    a.hline(E0 + Emax, cls='guide', label='E0 + Emax (plateau)', anchor='start', dy=-5)
    a.hline(E0 + Emax / 2, cls='guide')
    a.vline(ED50, cls='guide', label='ED50 = 40 mg', dy=14)
    a.mark(4, E0 + 3.2, 1)
    a.mark(ED50 * 1.25, E0 + Emax / 2 - 2.2, 2)
    a.mark(200, E0 + Emax - 2.2, 3)
    return a.svg('Dose-response with an Emax model')


TOOL_JS = r'''
  bindTool('pkcalc', function(){
    var c1=num('pk-c1'), t1=num('pk-t1'), c2=num('pk-c2'), t2=num('pk-t2'), tau=num('pk-tau');
    if(!(c1>0&&c2>0&&t2>t1&&c2<c1&&tau>0)){ $('pk-out').innerHTML='<div><b>–</b><span>Enter two falling concentrations, later time second</span></div>'; return; }
    var k=Math.log(c1/c2)/(t2-t1), th=Math.log(2)/k, R=1/(1-Math.exp(-k*tau));
    $('pk-out').innerHTML='<div><b>'+k.toFixed(3)+' /h</b><span>Elimination rate constant</span></div><div class="hi"><b>'+th.toFixed(1)+' h</b><span>Half-life</span></div><div><b>'+(4*th).toFixed(0)+'–'+(5*th).toFixed(0)+' h</b><span>Time to ~steady state (4–5 half-lives)</span></div><div><b>'+R.toFixed(2)+'</b><span>Accumulation ratio at this interval</span></div>';
  });
'''


def build():
    ct, N = fig_ct()
    mul, R = fig_multiple()
    prop, b, blo, bhi = fig_prop()
    toc = [('ct', '01', 'Concentration-time curves', 'Linear and semi-log'),
           ('params', '02', 'Reading PK parameters', 'Cmax, Tmax, AUC, half-life'),
           ('ss', '03', 'Repeated dosing', 'Accumulation and steady state'),
           ('prop', '04', 'Dose proportionality', 'Log-log power plots'),
           ('emax', '05', 'Dose-response curves', 'The Emax model'),
           ('calc', '06', 'Calculator', 'Half-life and accumulation'),
           ('traps', '07', 'Traps and checklist', 'Means, scales and variability')]
    body = part('ct', 'Pharmacokinetics', 'Concentration-time curves',
        col('<p>A concentration-time curve plots drug concentration in plasma against time after a dose. Phase 1, food-effect, drug-interaction, bioequivalence and organ-impairment studies all report them. They are almost always shown twice: on a <b>linear</b> y-axis, which shows the peak and the area, and on a <b>semi-log</b> y-axis, where first-order elimination becomes a straight line.</p>'),
        ct,
        '<p class="fnote">' + SIM + ' One-compartment oral model, 200 mg, 12 subjects (thin lines) and the geometric mean (bold).</p>',
        keyed([('Cmax.', f'The highest observed concentration: here about {N["cmax"]:.2f} mg/L in the mean profile. Linked to peak-related effects and toxicity.'),
               ('Tmax.', f'Time of Cmax (here {N["tmax"]:g} h). It is a sampled time, so it can only take the scheduled values, and it is reported as a median and range.'),
               ('AUC, the shaded area.', f'Total exposure. AUC to the last sample ≈ {N["auc_t"]:.0f} mg·h/L; extrapolated to infinity ≈ {N["auc_inf"]:.0f}. Calculated with the trapezoidal rule.'),
               ('The terminal slope on the semi-log plot.', f'A straight line means first-order elimination. Its slope is −λz; half-life = ln 2 / λz ≈ {N["thalf"]:.1f} h here.')]))
    body += part('params', 'Parameters', 'Reading PK parameters and their summaries',
        table(['Parameter', 'Meaning', 'Usual summary'], [
            ['Cmax', 'Peak concentration', 'Geometric mean (CV%)'],
            ['Tmax', 'Time to peak', 'Median (min–max)'],
            ['AUC<sub>0–t</sub>, AUC<sub>0–∞</sub>', 'Exposure to last sample, or extrapolated', 'Geometric mean (CV%)'],
            ['t½', 'Terminal half-life', 'Arithmetic or geometric mean'],
            ['CL/F, V/F', 'Apparent clearance and volume after oral dosing', 'Geometric mean'],
            ['Ctrough', 'Concentration just before the next dose', 'Geometric mean; key for many targeted drugs']]),
        col('<p>PK parameters are skewed, so they are summarised with <b>geometric</b> means and compared as <b>ratios</b> (test/reference) with 90% confidence intervals. In bioequivalence and many drug-interaction studies, "no effect" means the 90% CI of the geometric mean ratio lies within 80–125%.</p>'))
    body += part('ss', 'Multiple dosing', 'Repeated dosing: accumulation and steady state',
        figure('Concentrations with 200 mg every 12 hours', mul),
        col(f'<p>With repeated doses, each new dose arrives before the last has gone, so levels build up until intake equals elimination: <b>steady state</b>, reached after about 4–5 half-lives whatever the dose. The <b>accumulation ratio</b> depends on half-life and dosing interval: here {R:.2f}. Look for the peak-to-trough swing at steady state: a large swing may argue for more frequent dosing or a modified-release form.</p>'))
    body += part('prop', 'Dose linearity', 'Dose proportionality',
        figure('AUC across five dose levels, 6 subjects each', prop),
        col(f'<p>If exposure is proportional to dose, AUC doubles when dose doubles. On log-log axes, the <b>power model</b> AUC = α·dose<sup>β</sup> is a straight line with slope β; β = 1 is exact proportionality. Here β = {b:.2f} (95% CI {blo:.2f}–{bhi:.2f}). Slopes below 1 suggest saturable absorption; above 1, saturable clearance. Judge β against a pre-set acceptance range rather than "CI includes 1".</p>'))
    body += part('emax', 'Pharmacodynamics', 'Dose-response curves and the Emax model',
        figure('Mean response by dose, placebo and five doses', fig_emax()),
        keyed([('Placebo response (E0).', 'The response at zero dose. The drug effect is the rise above this level, not the absolute value.'),
               ('ED50.', 'The dose giving half the maximum drug effect. On a log-dose axis the Emax curve is S-shaped and ED50 sits at its steepest point.'),
               ('The plateau.', 'Above roughly 4–5 × ED50 extra dose adds little effect but usually adds toxicity. Phase 2b dose-ranging aims to find where the curve flattens.')]),
        col('<p>MCP-Mod and similar methods fit several candidate dose-response shapes (Emax, sigmoid, linear, exponential) and test for any dose-response before estimating the dose to take forward.</p>'))
    body += part('calc', 'Tool', 'Half-life and accumulation from two concentrations',
        calc('pkcalc', [('pk-c1', 'Concentration 1 (mg/L)', 2.0, 0.1), ('pk-t1', 'Time 1 (h)', 12, 1), ('pk-c2', 'Concentration 2 (mg/L)', 0.7, 0.1), ('pk-t2', 'Time 2 (h)', 24, 1), ('pk-tau', 'Dosing interval τ (h)', 12, 1)], 'pk-out',
             'Both samples must be in the terminal (log-linear) phase. Assumes first-order elimination.'))
    body += part('traps', 'Pitfalls', 'Traps and a checklist',
        traps(['Reading a linear-scale curve as if it were semi-log, or vice versa.', 'Arithmetic means of skewed PK data, which one high subject can inflate.',
               'Reading a mean curve as a typical patient: individual profiles may differ widely (see the thin lines).', 'Tmax "differences" that are one sampling slot apart.',
               'Half-lives estimated from too few terminal points or from a short sampling window.', 'Assuming a dose-response plateau from a study whose doses never went high enough to see one.']),
        checklist(['Linear or log y-axis?', 'Geometric or arithmetic means, and is variability (CV%, SD, individual lines) shown?', 'Which analytes: parent, active metabolites?',
                   'Fasted or fed, single or multiple dose, healthy volunteers or patients?', 'For comparisons: geometric mean ratio with 90% CI?']),
        refs(['Rowland M, Tozer TN. <i>Clinical Pharmacokinetics and Pharmacodynamics: Concepts and Applications</i>. 4th ed. Lippincott Williams &amp; Wilkins; 2011.',
              'Smith BP, et al. Confidence interval criteria for assessment of dose proportionality. <i>Pharm Res</i> 2000;17:1278–1283.',
              'Bretz F, Pinheiro JC, Branson M. Combining multiple comparisons and modeling techniques in dose-response studies. <i>Biometrics</i> 2005;61:738–748.',
              'US FDA. Bioavailability studies submitted in NDAs or INDs: general considerations. Guidance for industry, 2022.',
              'ICH E4. Dose-response information to support drug registration. 1994.']))
    return page(9, 'Concentration-Time and Dose-Response Curves',
                'How to read pharmacokinetic curves on linear and semi-log axes, what Cmax, Tmax, AUC and half-life mean, how drugs accumulate to steady state, how dose proportionality is judged, and how Emax dose-response curves are built.',
                toc, body, TOOL_JS)
