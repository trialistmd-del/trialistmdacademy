from tmd_ch import *  # noqa
from scipy.stats import norm
from c03 import cox2


def sim_trial(seed=404, n=900):
    """Randomised trial with covariates. True HR 0.70 everywhere except biomarker-negative (true HR 0.95)."""
    rng = np.random.default_rng(seed)
    age = rng.normal(63, 9, n)
    male = rng.random(n) < 0.58
    region = rng.choice(['Asia', 'Europe', 'North America', 'Rest of world'], n, p=[0.35, 0.35, 0.2, 0.1])
    ecog1 = rng.random(n) < 0.45
    bmk = rng.random(n) < 0.6
    arm = rng.permutation(np.r_[np.ones(n // 2), np.zeros(n - n // 2)])
    base = 0.05 * np.exp(0.35 * ecog1 + 0.012 * (age - 63))
    hr = np.where(bmk, 0.62, 0.95)
    lam = base * np.where(arm == 1, hr, 1.0)
    t_ev = rng.exponential(1 / lam)
    admin = 36 - rng.uniform(0, 18, n)
    t = np.minimum(t_ev, admin)
    e = (t_ev <= admin).astype(int)
    return dict(t=t, e=e, arm=arm, age=age, male=male, region=region, ecog1=ecog1, bmk=bmk)


D = sim_trial()


def hr_in(mask):
    t, e, a = D['t'][mask], D['e'][mask], D['arm'][mask]
    hr, lo, hi, p = cox2(t[a == 1], e[a == 1], t[a == 0], e[a == 0])
    return hr, lo, hi, int(mask.sum()), int(e[a == 1].sum()), int(e[a == 0].sum())


def interaction(r1, r2):
    b1, b2 = math.log(r1[0]), math.log(r2[0])
    s1, s2 = (math.log(r1[2]) - math.log(r1[1])) / 3.92, (math.log(r2[2]) - math.log(r2[1])) / 3.92
    z = (b1 - b2) / math.sqrt(s1 ** 2 + s2 ** 2)
    return 2 * norm.sf(abs(z))


def subgroup_rows():
    allm = np.ones(len(D['t']), bool)
    rows = [('All patients', None, hr_in(allm), None)]
    defs = [('Age', [('&lt;65 years', D['age'] < 65), ('≥65 years', D['age'] >= 65)]),
            ('Sex', [('Male', D['male']), ('Female', ~D['male'])]),
            ('ECOG performance status', [('0', ~D['ecog1']), ('1', D['ecog1'])]),
            ('Region', [(r, D['region'] == r) for r in ['Asia', 'Europe', 'North America', 'Rest of world']]),
            ('Biomarker status', [('Positive', D['bmk']), ('Negative', ~D['bmk'])])]
    for g, items in defs:
        res = [hr_in(m) for _, m in items]
        if len(res) == 2:
            pint = interaction(res[0], res[1])
        else:  # heterogeneity across k groups (Cochran Q on log HR)
            bs = [math.log(r[0]) for r in res]
            ws = [1 / ((math.log(r[2]) - math.log(r[1])) / 3.92) ** 2 for r in res]
            bb = sum(w * b for w, b in zip(ws, bs)) / sum(ws)
            Q = sum(w * (b - bb) ** 2 for w, b in zip(ws, bs))
            from scipy.stats import chi2
            pint = chi2.sf(Q, len(res) - 1)
        rows.append((g, 'head', None, pint))
        for (lab, _), r in zip(items, res):
            rows.append((lab, 'sub', r, None))
    return rows


def forest_svg(rows, title, lo=0.25, hi=2.0, marks=True):
    W, top, rh = 680, 52, 24
    xL, xR = 300, 520
    H = top + rh * len(rows) + 56
    lx = lambda v: xL + (xR - xL) * (math.log(v) - math.log(lo)) / (math.log(hi) - math.log(lo))
    o = [f'<text class="axt" x="8" y="18">Subgroup</text><text class="axt" x="190" y="18" text-anchor="middle">Patients</text>'
         f'<text class="axt" x="252" y="18" text-anchor="middle">Events</text><text class="axt" x="252" y="32" text-anchor="middle">drug/ctrl</text><text class="axt" x="{(xL + xR) / 2}" y="18" text-anchor="middle">Hazard ratio (95% CI)</text>'
         f'<text class="axt" x="{W - 8}" y="18" text-anchor="end">p interaction</text>']
    yb = top + rh * len(rows)
    for tk in (0.25, 0.5, 1, 2):
        cls = 'ref' if tk == 1 else 'grid'
        o.append(f'<line class="{cls}" x1="{lx(tk):.1f}" x2="{lx(tk):.1f}" y1="{top - 8}" y2="{yb}"/><text class="tick" x="{lx(tk):.1f}" y="{yb + 16}" text-anchor="middle">{tk:g}</text>')
    o.append(f'<text class="tick" x="{lx(1) - 8:.1f}" y="{yb + 34}" text-anchor="end">← Favours drug</text><text class="tick" x="{lx(1) + 8:.1f}" y="{yb + 34}">Favours control →</text>')
    maxev = max((r[2][4] + r[2][5]) for r in rows if r[2] and r[1] == 'sub')
    for i, (lab, kind, r, pint) in enumerate(rows):
        y = top + i * rh
        cy = y + rh / 2
        if i % 2 == 0:
            o.append(f'<rect class="band" x="0" y="{y}" width="{W}" height="{rh}"/>')
        if kind == 'head':
            o.append(f'<text class="rl" x="8" y="{cy + 4}">{lab}</text><text class="rv" x="{W - 8}" y="{cy + 4}" text-anchor="end">{pint:.2f}</text>')
            continue
        indent = 22 if kind == 'sub' else 8
        weight = 'font-weight:700' if kind is None else ''
        hr, l, h, n, e1, e0 = r
        o.append(f'<text class="lbl" x="{indent}" y="{cy + 4}" style="{weight}">{lab}</text><text class="rv" x="190" y="{cy + 4}" text-anchor="middle">{n}</text>'
                 f'<text class="rv" x="252" y="{cy + 4}" text-anchor="middle">{e1}/{e0}</text>')
        tip = f'{html.unescape(lab)}: HR {hr:.2f} ({l:.2f}–{h:.2f})'
        if kind is None:
            o.append(f'<g class="tipt" tabindex="0" data-tip="{E(tip)}"><path d="M{lx(l):.1f},{cy} L{lx(hr):.1f},{cy - 8} L{lx(h):.1f},{cy} L{lx(hr):.1f},{cy + 8} Z" fill="var(--ink)"/></g>')
            o.append(f'<line class="guide" x1="{lx(hr):.1f}" x2="{lx(hr):.1f}" y1="{cy + 8}" y2="{yb}"/>')
        else:
            s = 3 + 7 * math.sqrt((e1 + e0) / maxev)
            o.append(f'<g class="tipt" tabindex="0" data-tip="{E(tip)}"><line x1="{lx(max(l, lo)):.1f}" x2="{lx(min(h, hi)):.1f}" y1="{cy}" y2="{cy}" stroke="var(--s1)" stroke-width="2"/>'
                     f'<rect x="{lx(hr) - s:.1f}" y="{cy - s:.1f}" width="{2 * s:.1f}" height="{2 * s:.1f}" fill="var(--s1)"/></g>')
            if h > hi:
                o.append(f'<path d="M{lx(hi) - 6:.1f},{cy - 4} L{lx(hi):.1f},{cy} L{lx(hi) - 6:.1f},{cy + 4}" fill="none" stroke="var(--s1)" stroke-width="2"/>')
        o.append(f'<text class="rv" x="{xR + 8}" y="{cy + 4}" style="font-size:11.5px">{hr:.2f} ({l:.2f}–{h:.2f})</text>')
    if marks:
        def mk(x, y, n):
            o.append(f'<g class="mk"><circle cx="{x}" cy="{y}" r="11"/><text x="{x}" y="{y + 4}">{n}</text></g>')
        mk(150, top + rh / 2, 1)
        mk(lx(1) + 16, top - 12, 2)
        bi = next(i for i, r in enumerate(rows) if r[0] == 'Biomarker status')
        mk(W - 70, top + bi * rh + rh / 2, 3)
        ri = next(i for i, r in enumerate(rows) if r[0] == 'Rest of world')
        mk(152, top + ri * rh + rh / 2, 4)
        pi = next(i for i, r in enumerate(rows) if r[0] == 'Positive')
        mk(lx(0.6) - 34, top + pi * rh + rh / 2, 5)
    return f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-label="{E(title)}">' + ''.join(o) + '</svg>'


def meta():
    rng = np.random.default_rng(44)
    studies = []
    for i, (n, name, yr) in enumerate([(220, 'Study A', 2009), (480, 'Study B', 2011), (150, 'Study C', 2013), (900, 'Study D', 2016), (300, 'Study E', 2019), (650, 'Study F', 2022)]):
        p0 = 0.22
        true_lor = math.log(0.75) + rng.normal(0, 0.12)
        p1 = 1 / (1 + math.exp(-(math.log(p0 / (1 - p0)) + true_lor)))
        a1 = rng.binomial(n // 2, p1); a0 = rng.binomial(n // 2, p0)
        b1, b0 = n // 2 - a1, n // 2 - a0
        lor = math.log((a1 + .5) * (b0 + .5) / ((b1 + .5) * (a0 + .5)))
        se = math.sqrt(1 / (a1 + .5) + 1 / (b1 + .5) + 1 / (a0 + .5) + 1 / (b0 + .5))
        studies.append((f'{name} ({yr})', a1, n // 2, a0, n // 2, lor, se))
    w = [1 / s[6] ** 2 for s in studies]
    pooled = sum(wi * s[5] for wi, s in zip(w, studies)) / sum(w)
    pse = 1 / math.sqrt(sum(w))
    Q = sum(wi * (s[5] - pooled) ** 2 for wi, s in zip(w, studies))
    I2 = max(0.0, (Q - (len(studies) - 1)) / Q) * 100 if Q > 0 else 0
    W_, top, rh, xL, xR, lo, hi = 680, 36, 28, 330, 540, 0.3, 2.0
    lx = lambda v: xL + (xR - xL) * (math.log(v) - math.log(lo)) / (math.log(hi) - math.log(lo))
    n = len(studies) + 1
    H = top + rh * n + 60
    yb = top + rh * n
    o = ['<text class="axt" x="8" y="18">Study</text><text class="axt" x="170" y="18" text-anchor="middle">Drug</text><text class="axt" x="235" y="18" text-anchor="middle">Control</text>'
         f'<text class="axt" x="290" y="18" text-anchor="middle">Weight</text><text class="axt" x="{(xL + xR) / 2}" y="18" text-anchor="middle">Odds ratio (95% CI)</text>']
    for tk in (0.5, 1, 2):
        o.append(f'<line class="{"ref" if tk == 1 else "grid"}" x1="{lx(tk):.1f}" x2="{lx(tk):.1f}" y1="{top - 6}" y2="{yb}"/><text class="tick" x="{lx(tk):.1f}" y="{yb + 16}" text-anchor="middle">{tk:g}</text>')
    o.append(f'<text class="tick" x="{lx(1) - 8:.1f}" y="{yb + 34}" text-anchor="end">← Fewer events on drug</text><text class="tick" x="{lx(1) + 8:.1f}" y="{yb + 34}">More events on drug →</text>')
    for i, (s, wi) in enumerate(zip(studies, w)):
        y = top + i * rh + rh / 2
        orr, l, h = math.exp(s[5]), math.exp(s[5] - 1.96 * s[6]), math.exp(s[5] + 1.96 * s[6])
        sz = 3 + 8 * math.sqrt(wi / max(w))
        o.append(f'<text class="lbl" x="8" y="{y + 4}">{s[0]}</text><text class="rv" x="170" y="{y + 4}" text-anchor="middle">{s[1]}/{s[2]}</text><text class="rv" x="235" y="{y + 4}" text-anchor="middle">{s[3]}/{s[4]}</text>'
                 f'<text class="rv" x="290" y="{y + 4}" text-anchor="middle">{100 * wi / sum(w):.0f}%</text>'
                 f'<line x1="{lx(max(l, lo)):.1f}" x2="{lx(min(h, hi)):.1f}" y1="{y}" y2="{y}" stroke="var(--s1)" stroke-width="2"/><rect x="{lx(orr) - sz:.1f}" y="{y - sz:.1f}" width="{2 * sz:.1f}" height="{2 * sz:.1f}" fill="var(--s1)"/>'
                 f'<text class="rv" x="{xR + 10}" y="{y + 4}" style="font-size:11.5px">{orr:.2f} ({l:.2f}–{h:.2f})</text>')
    y = top + len(studies) * rh + rh / 2
    po, pl, ph = math.exp(pooled), math.exp(pooled - 1.96 * pse), math.exp(pooled + 1.96 * pse)
    o.append(f'<text class="lbl b" x="8" y="{y + 4}">Pooled (fixed effect)</text><text class="lbl s" x="8" y="{y + 18}">I² = {I2:.0f}%</text>'
             f'<path d="M{lx(pl):.1f},{y} L{lx(po):.1f},{y - 8} L{lx(ph):.1f},{y} L{lx(po):.1f},{y + 8} Z" fill="var(--s2)"/>'
             f'<text class="rv" x="{xR + 10}" y="{y + 4}" style="font-size:11.5px;font-weight:700">{po:.2f} ({pl:.2f}–{ph:.2f})</text>')
    for x, yy, k in ((lx(math.exp(studies[2][5])) + 30, top + 2 * rh + rh / 2 - 14, 1), (318, top + 2 * rh + rh / 2, 2), (lx(pl) - 20, y, 3), (120, y + 14, 4)):
        o.append(f'<g class="mk"><circle cx="{x:.1f}" cy="{yy:.1f}" r="11"/><text x="{x:.1f}" y="{yy + 4:.1f}">{k}</text></g>')
    return f'<svg class="chart" viewBox="0 0 {W_} {H}" role="img" aria-label="Meta-analysis forest plot">' + ''.join(o) + '</svg>', (po, pl, ph, I2)


def build():
    rows = subgroup_rows()
    sg = forest_svg(rows, 'Subgroup forest plot')
    overall = rows[0][2]
    bpos = next(r for r in rows if r[0] == 'Positive')[2]
    bneg = next(r for r in rows if r[0] == 'Negative')[2]
    pint_b = next(r for r in rows if r[0] == 'Biomarker status')[3]
    row_w = next(r for r in rows if r[0] == 'Rest of world')[2]
    ma, (po, pl, ph, I2) = meta()
    toc = [('what', '01', 'What a forest plot shows', 'One row per estimate'),
           ('sub', '02', 'Subgroup forest plots', 'An annotated example'),
           ('inter', '03', 'Interaction, not significance', 'The right question for subgroups'),
           ('meta', '04', 'Meta-analysis forest plots', 'Weights, the diamond and I²'),
           ('traps', '05', 'Traps and checklist', 'Before you believe a subgroup')]
    body = part('what', 'Concept', 'What a forest plot shows',
        col('<p>A forest plot lists several estimates of the same kind of effect, one per row, each as a <b>point estimate</b> (a square) with a <b>horizontal confidence interval</b>. A vertical line marks no effect: 1 for ratios (HR, OR, RR), 0 for differences. Ratios are plotted on a log axis, so 0.5 and 2 sit equally far from 1.</p>',
            '<p>Two kinds appear in trial papers. A <b>subgroup forest plot</b> splits one trial\'s patients by baseline characteristics. A <b>meta-analysis forest plot</b> lists separate trials and pools them into a summary diamond. They look alike but answer different questions.</p>'))
    body += part('sub', 'Annotated example', 'Subgroup forest plot from one trial',
        figure('Progression-free survival by baseline subgroup (900 patients)', sg, 'HRs from Cox models fitted within each subgroup; interaction p-values from comparing log HRs between subgroups (Cochran Q for region).'),
        keyed([('The overall result comes first.', f'All patients: HR {overall[0]:.2f} ({overall[1]:.2f}–{overall[2]:.2f}), drawn as a diamond with a dotted vertical guide. Every subgroup should be judged against this line, not against 1.'),
               ('The line of no effect.', 'Left of 1 favours the drug. Check the labels: some papers put "favours control" on the left.'),
               ('The interaction p-value.', f'Tests whether the effect differs between levels of the factor. Biomarker: positive HR {bpos[0]:.2f}, negative HR {bneg[0]:.2f}, interaction p = {pint_b:.3f}. This simulated trial was built with a real difference here.'),
               ('Small subgroups have wide intervals.', f'"Rest of world" has {row_w[3]} patients: HR {row_w[0]:.2f} with a CI from {row_w[1]:.2f} to {row_w[2]:.2f}. Its interval crossing 1 is expected from its size, not evidence that the drug fails there.'),
               ('Box size reflects information.', 'Larger squares mean more events. The eye is drawn to extreme small boxes; the big boxes near the overall line carry the weight.')]))
    body += part('inter', 'The key idea', 'Interaction, not within-subgroup significance',
        col('<p>The commonest error is to compare p-values: "significant in men, not significant in women, so it only works in men". A subgroup with fewer patients will often have a CI crossing 1 by chance. The correct question is whether the <b>effects differ</b> between subgroups: the test for interaction (heterogeneity).</p>',
            '<p>Interaction tests have low power, so even real differences are often missed, and with many subgroups some will show apparent differences by chance. If 20 independent subgroup factors are tested at p&lt;0.05, about one is expected to be "significant" even when the drug works equally in everyone.</p>'),
        worked('The ISIS-2 star signs', ['In the ISIS-2 trial of aspirin after myocardial infarction (Lancet 1988), the authors deliberately showed that patients born under Gemini or Libra appeared not to benefit, while everyone else did. The point: an apparent subgroup effect without biological rationale is usually chance.']),
        h3('When a subgroup finding is more credible'),
        checklist(['It was pre-specified, with a stated direction, and few subgroups were tested.', 'The interaction test is convincing, not just within-subgroup p-values.',
                   'There is a strong biological reason (a biomarker the drug targets).', 'It is consistent across related outcomes and replicated in other trials.',
                   'The factor was measured at baseline, not after randomisation.']))
    body += part('meta', 'Pooling trials', 'Meta-analysis forest plots',
        figure('Six simulated trials of the same drug, pooled', ma),
        keyed([('Each row is a separate trial.', 'Raw counts (events/patients) in each arm are often shown; check them against the original papers.'),
               ('Weight.', 'With inverse-variance weighting, larger, more precise trials get more weight and a bigger square.'),
               ('The diamond is the pooled estimate.', f'Its centre is the summary OR ({po:.2f}), its width the 95% CI ({pl:.2f}–{ph:.2f}).'),
               ('Heterogeneity, I².', f'The share of variation between trials beyond chance. Here I² = {I2:.0f}%. Roughly, 25%, 50% and 75% are often called low, moderate and high. High I² means "one number" may hide real differences, and a random-effects model or an explanation is needed.')]))
    body += part('traps', 'Pitfalls', 'Traps and a checklist',
        traps(['Comparing subgroup p-values instead of testing interaction.', 'Taking a post hoc subgroup as a new indication without replication.',
               'Forgetting that subgroup HRs are less precise: some will cross 1 by chance alone.', 'Subgroups defined by post-randomisation events (responders, patients who completed treatment) are not randomised comparisons.',
               'Misreading the axis direction, or missing that it is linear rather than log.', 'In meta-analyses: pooling trials with different populations, doses or endpoints, or ignoring a high I².']),
        refs(['Wang R, Lagakos SW, Ware JH, Hunter DJ, Drazen JM. Statistics in medicine: reporting of subgroup analyses in clinical trials. <i>N Engl J Med</i> 2007;357:2189–2194.',
              'ISIS-2 Collaborative Group. Randomised trial of intravenous streptokinase, oral aspirin, both, or neither among 17,187 cases of suspected acute myocardial infarction: ISIS-2. <i>Lancet</i> 1988;2:349–360.',
              'Schandelmaier S, et al. Development of the Instrument to assess the Credibility of Effect Modification Analyses (ICEMAN) in randomized controlled trials and meta-analyses. <i>CMAJ</i> 2020;192:E901–E906.',
              'Higgins JPT, Thompson SG, Deeks JJ, Altman DG. Measuring inconsistency in meta-analyses. <i>BMJ</i> 2003;327:557–560.',
              'Lewis S, Clarke M. Forest plots: trying to see the wood and the trees. <i>BMJ</i> 2001;322:1479–1480.']))
    return page(4, 'Forest Plots: Subgroups, Interaction and Meta-analysis',
                'How to read a subgroup forest plot from a single trial and a pooled forest plot from a meta-analysis: point estimates, confidence intervals, box size, interaction tests, the summary diamond and heterogeneity.',
                toc, body)
