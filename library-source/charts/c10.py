from tmd_ch import *  # noqa


def logistic(x, b0, b1):
    return 1 / (1 + math.exp(-(b0 + b1 * x)))


def sim_er(seed=1001, n=600):
    rng = np.random.default_rng(seed)
    dose = rng.choice([100, 200], n)
    auc = dose * 0.5 * np.exp(rng.normal(0, 0.45, n))
    p_eff = [logistic(math.log(a), -6.2, 1.55) for a in auc]
    p_tox = [logistic(math.log(a), -11.0, 2.0) for a in auc]
    eff = rng.random(n) < p_eff
    tox = rng.random(n) < p_tox
    return dose, auc, eff, tox


DOSE, AUC, EFF, TOX = sim_er()


def quartiles(y):
    q = np.quantile(AUC, [0, .25, .5, .75, 1])
    out = []
    for i in range(4):
        m = (AUC >= q[i]) & (AUC <= q[i + 1])
        p = y[m].mean(); nn = m.sum()
        se = math.sqrt(p * (1 - p) / nn)
        out.append((float(np.exp(np.log(AUC[m]).mean())), p, max(0, p - 1.96 * se), min(1, p + 1.96 * se)))
    return out


def fig_er():
    a = Ax(H=400, xlim=(20, 400), ylim=(0, 100), xlog=True, l=64, t=80)
    a.axes(xticks=[25, 50, 100, 200, 400], yticks=range(0, 101, 20), yfmt=lambda v: f'{v:g}%', xlabel='Steady-state AUC (mg·h/L), log scale', ylabel='Probability')
    xs = np.exp(np.linspace(math.log(20), math.log(400), 150))
    pe = [100 * logistic(math.log(v), -6.2, 1.55) for v in xs]
    pt = [100 * logistic(math.log(v), -11.0, 2.0) for v in xs]
    lo, hi = np.quantile(AUC[DOSE == 100], [.05, .95]), np.quantile(AUC[DOSE == 200], [.05, .95])
    a.rect(lo[0], 0, lo[1], 100, color=C3, op=0.08, rx=0)
    a.rect(hi[0], 0, hi[1], 100, color=C3, op=0.08, rx=0)
    a.add(f'<rect x="{f1(a.X(lo[0]))}" y="{a.t + a.ph + 2}" width="{f1(a.X(lo[1]) - a.X(lo[0]))}" height="5" fill="var(--s3)" opacity=".7"/><rect x="{f1(a.X(hi[0]))}" y="{a.t + a.ph + 8}" width="{f1(a.X(hi[1]) - a.X(hi[0]))}" height="5" fill="var(--s3)" opacity=".4"/>')
    a.path(list(xs), pe, color=C1)
    a.path(list(xs), pt, color=C2)
    for y, c in ((EFF, C1), (TOX, C2)):
        for g, p, l, h in quartiles(y):
            a.add(f'<line x1="{f1(a.X(g))}" x2="{f1(a.X(g))}" y1="{f1(a.Y(100 * l))}" y2="{f1(a.Y(100 * h))}" stroke="{c}" stroke-width="1.8"/>')
            a.dot(g, 100 * p, color=c, r=4.5, shape='sq')
    a.legend([(C1, 'Response (model and quartile means ± 95% CI)', 'line'), (C2, 'Grade ≥3 toxicity', 'line'), (C3, '5th–95th percentile exposure, 100 mg and 200 mg', 'box')], x=a.l + 4, y=14)
    a.mark(32, 30, 1)
    a.mark(110, logistic(math.log(110), -6.2, 1.55) * 100 + 9, 2)
    a.mark(260, logistic(math.log(260), -11.0, 2.0) * 100 - 9, 3)
    a.mark(70, 92, 4)
    return a.svg('Exposure-response for efficacy and safety')


def sim_confounded(seed=1010, n=800):
    """Exposure has NO causal effect on survival here. Sicker patients clear the drug faster (lower AUC) and die sooner."""
    rng = np.random.default_rng(seed)
    frail = rng.normal(0, 1, n)
    auc = 100 * np.exp(-0.35 * frail + rng.normal(0, 0.25, n))
    lam = 0.05 * np.exp(0.55 * frail)
    te = rng.exponential(1 / lam)
    adm = 30 - rng.uniform(0, 12, n)
    t = np.minimum(te, adm); e = (te <= adm).astype(int)
    return auc, np.round(t, 2), e


def fig_confounded():
    auc, t, e = sim_confounded()
    q = np.quantile(auc, [0, .25, .5, .75, 1])
    a = Ax(H=320, xlim=(0, 30), ylim=(0, 100), l=70)
    a.axes(xticks=range(0, 31, 6), yticks=range(0, 101, 20), yfmt=lambda v: f'{v:g}%', xlabel='Months', ylabel='Overall survival')
    cols = ['color-mix(in srgb,var(--s2) 100%,var(--surface))', 'color-mix(in srgb,var(--s2) 55%,var(--surface))', 'color-mix(in srgb,var(--s1) 55%,var(--surface))', 'var(--s1)']
    meds = []
    for i in range(4):
        m = (auc >= q[i]) & (auc <= q[i + 1])
        xs, ys, *_ = km_est(t[m], e[m])
        xs, ys = clip(xs, ys, 30)
        a.path(xs, [100 * v for v in ys], color=cols[i], step=True)
        meds.append(surv_at(xs, ys, 24))
    a.legend([(cols[3], 'Exposure Q4 (highest)', 'line'), (cols[2], 'Q3', 'line'), (cols[1], 'Q2', 'line'), (cols[0], 'Q1 (lowest)', 'line')], x=a.X(21), y=a.Y(94))
    a.text(1, 8, 'No causal effect of exposure was built into this simulation', cls='lbl b')
    return a.svg('Survival by exposure quartile, all patients on the same dose'), meds


def build():
    cf, meds = fig_confounded()
    toc = [('what', '01', 'From dose to exposure', 'Why E-R plots exist'),
           ('read', '02', 'Read an E-R plot', 'Efficacy and safety together'),
           ('window', '03', 'The therapeutic window', 'Choosing a dose from the curves'),
           ('conf', '04', 'Confounding', 'When exposure tracks prognosis'),
           ('traps', '05', 'Traps and checklist', 'What regulators look for')]
    body = part('what', 'Concept', 'From dose to exposure',
        col('<p>Patients given the same dose reach very different drug levels because absorption, clearance and body size vary. <b>Exposure-response (E-R)</b> analysis plots outcomes against each patient\'s measured or model-predicted exposure (AUC, Cmin, Cmax) instead of against the assigned dose. It uses the natural spread in exposure to ask whether more drug gives more effect, more toxicity, or both.</p>',
            '<p>E-R analyses support dose selection, label language for special populations and, in oncology, the dose-optimisation work that FDA\'s Project Optimus expects before or alongside registration trials.</p>'))
    body += part('read', 'Annotated example', 'Read an exposure-response plot',
        figure('Probability of response and of grade ≥3 toxicity against exposure (600 patients, two doses)', fig_er()),
        keyed([('Model curves and observed points.', 'Smooth lines come from a logistic regression on log exposure; squares are the observed rates in each exposure quartile with 95% CIs. The model should pass through the points.'),
               ('Efficacy flattens.', 'Response rises steeply at low exposure, then levels off: extra exposure buys little more benefit.'),
               ('Toxicity keeps rising.', 'Grade ≥3 events climb steeply at high exposure. The gap between the two curves is the room for dosing.'),
               ('Exposure ranges of each dose.', 'Shaded bands (and bars under the axis) show where 90% of patients on 100 mg and on 200 mg actually sit. The ranges overlap heavily, which is typical.')]))
    body += part('window', 'Dose choice', 'The therapeutic window',
        col('<p>Read the two curves together. The dose to prefer puts most patients on the <b>flat part of the efficacy curve</b> and the <b>low part of the toxicity curve</b>. In the example, moving from 100 mg to 200 mg shifts patients right: response improves a little while severe toxicity rises clearly.</p>',
            '<p>Because exposure ranges overlap, an E-R curve can suggest that a lower dose would retain most of the benefit. Randomised comparison of two doses is still the best confirmation, which is why dose-optimisation trials randomise between doses.</p>'))
    body += part('conf', 'The big trap', 'Confounding: when exposure tracks prognosis',
        figure('Overall survival by quartile of drug exposure', cf),
        col(f'<p>In this simulation every patient received the same dose and exposure has <b>no effect</b> on survival. Yet at 24 months {100 * meds[3]:.0f}% of the highest-exposure quartile are alive against {100 * meds[0]:.0f}% of the lowest. Why? Frail, inflamed or cachectic patients clear antibodies faster, so they have lower exposure, and they also have worse prognosis.</p>',
            '<p>This pattern has been described for monoclonal antibodies such as pembrolizumab, where baseline clearance was associated with survival independent of dose (Turner et al., 2018). An E-R survival curve is <b>not a randomised comparison</b>: patients choose their own exposure through their biology.</p>'),
        h3('How analysts deal with it'),
        steplist([('Use early or baseline exposure', 'Exposure after the first dose, or predicted from baseline covariates, is less affected by disease progression than steady-state values.'),
                  ('Adjust for prognostic factors', 'Albumin, tumour burden, performance status and weight in a Cox or logistic model, or case-matching on them.'),
                  ('Compare with randomised dose arms', 'If two doses were randomised and show similar outcomes, a steep E-R curve is likely confounded.')]))
    body += part('traps', 'Pitfalls', 'Traps and a checklist',
        traps(['Reading an E-R curve as causal without asking about confounding.', 'Exposure from a model fitted to sparse samples: check how many samples per patient.',
               'Quartile plots that hide within-quartile spread or use too few patients per quartile.', 'Ignoring that only one or two doses were studied, so the curve is extrapolated outside the observed range.',
               'Using the wrong exposure metric (Cmax for a toxicity driven by trough, or vice versa).']),
        checklist(['Which exposure metric, measured or model-predicted, and when?', 'How many dose levels contribute, and how much do their exposure ranges overlap?',
                   'Are observed data (quartiles) shown with the model?', 'Was confounding by clearance or disease burden addressed?', 'Are efficacy and safety shown on the same exposure axis?']),
        refs(['US FDA. Exposure-response relationships: study design, data analysis, and regulatory applications. Guidance for industry, 2003.',
              'Turner DC, et al. Pembrolizumab exposure-response assessments challenged by association of cancer cachexia and catabolic clearance. <i>Clin Cancer Res</i> 2018;24:5841–5849.',
              'Dai HI, Vugmeyster Y, Mangal N. Characterizing exposure-response relationship for therapeutic monoclonal antibodies in immuno-oncology and beyond: challenges, perspectives, and prospects. <i>Clin Pharmacol Ther</i> 2020;108:1156–1170.',
              'US FDA. Optimizing the dosage of human prescription drugs and biological products for the treatment of oncologic diseases. Guidance for industry, August 2024.']))
    return page(10, 'Exposure-Response Plots: Efficacy, Toxicity and Confounding',
                'How to read exposure-response curves for benefit and harm on the same axis, how they inform the therapeutic window and dose choice, and why survival by exposure quartile is so often confounded by clearance.',
                toc, body)
