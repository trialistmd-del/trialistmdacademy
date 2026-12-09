from tmd_ch import *  # noqa

AES = [('Diarrhoea', 38, 14), ('Nausea', 29, 18), ('Fatigue', 33, 25), ('Rash', 27, 6), ('Decreased appetite', 21, 11), ('Hypertension', 18, 7),
       ('Stomatitis', 16, 3), ('ALT increased', 14, 5), ('Neutropenia', 12, 4), ('Headache', 11, 12), ('Vomiting', 13, 8), ('Constipation', 9, 14)]
N1, N0 = 250, 248


def fig_dot():
    rows = []
    for name, p1, p0 in AES:
        a1, a0 = round(p1 * N1 / 100), round(p0 * N0 / 100)
        r1, r0 = a1 / N1, a0 / N0
        rd = r1 - r0
        se = math.sqrt(r1 * (1 - r1) / N1 + r0 * (1 - r0) / N0)
        rows.append((name, r1, r0, rd, rd - 1.96 * se, rd + 1.96 * se))
    rows.sort(key=lambda r: r[3])
    W, top, rh = 680, 40, 24
    H = top + rh * len(rows) + 50
    L0, L1 = 150, 330
    R0, R1 = 390, 650
    lx = lambda v: L0 + (L1 - L0) * v / 0.45
    rx = lambda v: R0 + (R1 - R0) * (v + 0.15) / 0.45
    o = [f'<text class="axt" x="{(L0 + L1) / 2}" y="16" text-anchor="middle">Incidence (%)</text><text class="axt" x="{(R0 + R1) / 2}" y="16" text-anchor="middle">Risk difference, drug − placebo (95% CI)</text>']
    yb = top + rh * len(rows)
    for v in (0, .1, .2, .3, .4):
        o.append(f'<line class="grid" x1="{lx(v):.1f}" x2="{lx(v):.1f}" y1="{top - 6}" y2="{yb}"/><text class="tick" x="{lx(v):.1f}" y="{yb + 16}" text-anchor="middle">{int(v * 100)}</text>')
    for v in (-.1, 0, .1, .2, .3):
        o.append(f'<line class="{"ref" if v == 0 else "grid"}" x1="{rx(v):.1f}" x2="{rx(v):.1f}" y1="{top - 6}" y2="{yb}"/><text class="tick" x="{rx(v):.1f}" y="{yb + 16}" text-anchor="middle">{"0" if v == 0 else f"{v * 100:+.0f}"}</text>')
    for i, (name, r1, r0, rd, lo, hi) in enumerate(rows):
        y = top + i * rh + rh / 2
        if i % 2 == 0:
            o.append(f'<rect class="band" x="0" y="{y - rh / 2}" width="{W}" height="{rh}"/>')
        o.append(f'<text class="lbl" x="8" y="{y + 4}">{name}</text>'
                 f'<circle cx="{lx(r0):.1f}" cy="{y}" r="5" fill="var(--s2)"/><path d="M{lx(r1) - 5:.1f},{y + 5} L{lx(r1):.1f},{y - 5} L{lx(r1) + 5:.1f},{y + 5} Z" fill="var(--s1)"/>'
                 f'<line x1="{rx(lo):.1f}" x2="{rx(hi):.1f}" y1="{y}" y2="{y}" stroke="var(--ink)" stroke-width="2"/><rect x="{rx(rd) - 4:.1f}" y="{y - 4}" width="8" height="8" fill="var(--ink)"/>')
    o.append(f'<path d="M{L0},{H - 18} l5,-10 l5,10 z" fill="var(--s1)"/><text class="lbl" x="{L0 + 16}" y="{H - 9}">Drug (n={N1})</text><circle cx="{L0 + 120}" cy="{H - 13}" r="5" fill="var(--s2)"/><text class="lbl" x="{L0 + 130}" y="{H - 9}">Placebo (n={N0})</text>')
    fi = next(i for i, r in enumerate(rows) if r[0] == 'Fatigue')
    for x, yy, k in ((L1 - 6, top + 3, 1), (rx(0) + 16, yb + 34, 2), (R1 - 8, top + rh * (len(rows) - 1) + rh / 2 - 14, 3), (lx(0.33) + 26, top + rh * fi + rh / 2, 4)):
        o.append(f'<g class="mk"><circle cx="{x:.1f}" cy="{yy:.1f}" r="11"/><text x="{x:.1f}" y="{yy + 4:.1f}">{k}</text></g>')
    return f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-label="Adverse event dot plot">' + ''.join(o) + '</svg>', rows


def fig_butterfly():
    data = [('Diarrhoea', 38, 9, 14, 1), ('Rash', 27, 5, 6, 0.4), ('Fatigue', 33, 4, 25, 2), ('Hypertension', 18, 6, 7, 2), ('Neutropenia', 12, 6, 4, 1.2), ('Stomatitis', 16, 3, 3, 0)]
    W, top, rh, mid = 680, 36, 30, 340
    H = top + rh * len(data) + 44
    sc = 260 / 45
    o = [f'<text class="lbl b" x="{mid - 70}" y="18" text-anchor="end">← Drug</text><text class="lbl b" x="{mid + 70}" y="18">Placebo →</text>']
    for v in (0, 10, 20, 30, 40):
        for s in (-1, 1):
            x = mid + s * (70 + v * sc)
            o.append(f'<line class="grid" x1="{x:.1f}" x2="{x:.1f}" y1="{top - 4}" y2="{top + rh * len(data)}"/><text class="tick" x="{x:.1f}" y="{top + rh * len(data) + 16}" text-anchor="middle">{v}%</text>')
    for i, (n, a1, g1, a0, g0) in enumerate(data):
        y = top + i * rh + 5
        o.append(f'<text class="lbl" x="{mid}" y="{y + 14}" text-anchor="middle">{n}</text>'
                 f'<rect x="{mid - 70 - a1 * sc:.1f}" y="{y}" width="{a1 * sc:.1f}" height="20" fill="var(--s1)" opacity=".35"/><rect x="{mid - 70 - g1 * sc:.1f}" y="{y}" width="{g1 * sc:.1f}" height="20" fill="var(--s1)"/>'
                 f'<rect x="{mid + 70}" y="{y}" width="{a0 * sc:.1f}" height="20" fill="var(--s2)" opacity=".35"/><rect x="{mid + 70}" y="{y}" width="{g0 * sc:.1f}" height="20" fill="var(--s2)"/>')
    o.append(f'<rect x="20" y="{H - 20}" width="12" height="12" fill="var(--ink)" opacity=".35"/><text class="lbl" x="38" y="{H - 10}">Any grade</text><rect x="120" y="{H - 20}" width="12" height="12" fill="var(--ink)"/><text class="lbl" x="138" y="{H - 10}">Grade ≥3</text>')
    return f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-label="Butterfly chart of adverse events">' + ''.join(o) + '</svg>'


def fig_heat():
    aes = ['Diarrhoea', 'Rash', 'Fatigue', 'Hypertension', 'Stomatitis', 'ALT increased']
    cycles = ['C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7–12']
    rng = np.random.default_rng(1111)
    prof = {'Diarrhoea': [30, 24, 18, 15, 12, 10, 8], 'Rash': [22, 14, 8, 5, 4, 3, 2], 'Fatigue': [10, 14, 17, 19, 20, 21, 22],
            'Hypertension': [4, 8, 12, 13, 14, 14, 13], 'Stomatitis': [12, 9, 6, 5, 4, 4, 3], 'ALT increased': [3, 9, 6, 3, 2, 2, 1]}
    W, top, rh, cw, x0 = 680, 30, 30, 66, 150
    H = top + rh * len(aes) + 50
    o = []
    for j, c in enumerate(cycles):
        o.append(f'<text class="axt" x="{x0 + j * cw + cw / 2}" y="20" text-anchor="middle">{c}</text>')
    for i, a in enumerate(aes):
        y = top + i * rh
        o.append(f'<text class="lbl" x="8" y="{y + 19}">{a}</text>')
        for j, v in enumerate(prof[a]):
            v = max(0, v + int(rng.integers(-1, 2)))
            op = min(1, v / 30)
            o.append(f'<rect class="tipt" tabindex="0" data-tip="{a}, {cycles[j]}: {v}% of patients" x="{x0 + j * cw + 2}" y="{y + 2}" width="{cw - 4}" height="{rh - 4}" rx="4" fill="var(--s2)" opacity="{0.08 + 0.92 * op:.2f}"/>'
                     f'<text class="lbl" x="{x0 + j * cw + cw / 2}" y="{y + 19}" text-anchor="middle" style="fill:{"var(--surface)" if op > .55 else "var(--ink)"}">{v}</text>')
    o.append(f'<text class="lbl s" x="{x0}" y="{H - 12}">Cell = % of patients on treatment with the event in that cycle (any grade)</text>')
    return f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-label="Heat map of adverse events by cycle">' + ''.join(o) + '</svg>'


def fig_edish(seed=1112):
    rng = np.random.default_rng(seed)
    a = Ax(H=380, xlim=(0.1, 40), ylim=(0.1, 10), xlog=True, ylog=True, l=64, t=40)
    a.axes(xticks=[0.1, 0.3, 1, 3, 10, 30], yticks=[0.1, 0.3, 1, 2, 5, 10], xfmt=lambda v: f'{v:g}×', yfmt=lambda v: f'{v:g}×', xlabel='Peak ALT (× ULN), log scale', ylabel='Peak total bilirubin (× ULN)')
    a.rect(3, 2, 40, 10, color=C2, op=0.10, rx=0)
    a.vline(3, cls='thr')
    a.hline(2, cls='thr')
    for arm, n, c, shape in (('placebo', 160, C2, 'circle'), ('drug', 320, C1, 'tri')):
        alt = np.exp(rng.normal(math.log(0.75), 0.45, n))
        tb = np.exp(rng.normal(math.log(0.55), 0.35, n))
        if arm == 'drug':
            alt[:12] = np.exp(rng.uniform(math.log(3.2), math.log(14), 12))
            tb[12:15] = np.exp(rng.uniform(math.log(2.2), math.log(3.5), 3))
            alt[0], tb[0] = 9.5, 3.4
        for x, y in zip(alt, tb):
            a.dot(float(x), float(y), color=c, r=3.2, shape=shape, open_=True)
    a.text(25, 7.0, "Potential Hy's law", anchor='end', cls='lbl b')
    a.text(25, 0.14, "Temple's corollary", anchor='end', cls='lbl b')
    a.text(0.12, 7.0, 'Hyperbilirubinaemia / cholestasis', cls='lbl b')
    a.text(0.12, 0.14, 'Normal or near-normal', cls='lbl b')
    a.add(f'<path d="M{a.l + 4},20 l5,-10 l5,10 z" fill="none" stroke="var(--s1)" stroke-width="1.5"/><text class="lbl" x="{a.l + 20}" y="20">Drug (n=320)</text>'
          f'<circle cx="{a.l + 130}" cy="15" r="4" fill="none" stroke="var(--s2)" stroke-width="1.5"/><text class="lbl" x="{a.l + 140}" y="20">Placebo (n=160)</text>')
    a.mark(9.5, 4.6, 1)
    a.mark(6.5, 0.32, 2)
    return a.svg('eDISH plot of peak liver tests')


def build():
    dot, rows = fig_dot()
    top = rows[-1]
    toc = [('why', '01', 'Why safety needs its own charts', 'Many events, many comparisons'),
           ('dot', '02', 'The AE dot plot', 'Incidence and risk difference side by side'),
           ('fly', '03', 'Butterfly charts', 'Any grade and severe, mirrored'),
           ('heat', '04', 'Heat maps over time', 'When toxicity happens'),
           ('edish', '05', 'eDISH and Hy\'s law', 'Liver safety at a glance'),
           ('traps', '06', 'Traps and checklist', 'Reading harms fairly')]
    body = part('why', 'Concept', 'Why safety needs its own charts',
        col('<p>Efficacy has one primary endpoint; safety has hundreds of possible adverse events (AEs), graded by CTCAE (grades 1–5) or by intensity. Long tables of percentages hide patterns. Safety graphics put the arms side by side, show the size and uncertainty of differences, and show <b>when</b> and <b>how severe</b> the harms are.</p>',
            '<p>Most safety comparisons are not pre-specified hypothesis tests. With dozens of AEs, some differences will look "significant" by chance, and real but rare harms will look non-significant. The charts help you see signals; they do not settle them.</p>'))
    body += part('dot', 'Annotated example', 'The AE dot plot',
        figure('Most common adverse events: incidence (left) and risk difference (right)', dot),
        keyed([('Left panel: how often.', 'Incidence in each arm for each AE. Rows are sorted so the AEs with the biggest excess on drug are at the bottom.'),
               ('Right panel: the difference.', 'Risk difference (drug minus placebo) with a 95% CI, on a linear axis around 0. Some versions show relative risk on a log axis instead.'),
               ('The biggest excess.', f'{top[0]}: {100 * top[1]:.0f}% versus {100 * top[2]:.0f}%, a difference of {100 * top[3]:.0f} points (95% CI {100 * top[4]:.0f} to {100 * top[5]:.0f}).'),
               ('Events also common on placebo.', 'Fatigue, nausea or headache are often frequent in both arms. The difference, not the drug-arm incidence, is what the drug adds.')]),
        col('<p>This layout comes from Amit, Heiberger and Lane (2008). It answers the two key questions together: is the event common, and is it more common on drug?</p>'))
    body += part('fly', 'Severity', 'Butterfly charts: any grade and severe, mirrored',
        figure('Selected adverse events by severity', fig_butterfly()),
        col('<p>Each arm grows outward from the centre. Pale bars are any grade; dark bars inside them are grade ≥3. Read the dark bars first: a drug with frequent mild diarrhoea and a drug with frequent severe diarrhoea look similar in an "any grade" table but very different here.</p>'))
    body += part('heat', 'Timing', 'Heat maps over time',
        figure('Adverse events by treatment cycle (drug arm)', fig_heat()),
        col('<p>Darker cells mean more patients affected. Here diarrhoea, rash and stomatitis peak in the first cycles and fade, while fatigue and hypertension build up. Timing guides monitoring and prophylaxis, and tells you whether early dose reductions are likely. Denominators shrink over time as patients stop treatment, so late cycles reflect a selected, more tolerant group.</p>'))
    body += part('edish', 'Liver safety', 'eDISH and Hy\'s law',
        figure("eDISH: each patient's highest ALT against highest bilirubin", fig_edish()),
        col('<p>The eDISH plot (evaluation of Drug-Induced Serious Hepatotoxicity) places each patient by peak on-treatment ALT and peak total bilirubin, both as multiples of the upper limit of normal (ULN), on log axes. Reference lines at <b>ALT 3 × ULN</b> and <b>bilirubin 2 × ULN</b> split it into four quadrants.</p>'),
        keyed([("Upper right: potential Hy's law.", "Hepatocellular injury with jaundice. True Hy's law cases (ALT &gt;3 × ULN and bilirubin &gt;2 × ULN, without marked alkaline phosphatase rise and without another explanation) carry roughly a 10% risk of death or transplant, so even one or two in a development programme are a serious signal."),
               ("Lower right: Temple's corollary.", 'Transaminase rises without jaundice. More of these on drug than on placebo suggests the drug can injure the liver, which is a reason to watch closely.')]),
        callout('<b>Peaks are not simultaneous.</b> The eDISH plot uses each patient\'s highest ALT and highest bilirubin, which may have occurred weeks apart. Every point in the upper-right quadrant needs a case review with timelines.', caveat=True))
    body += part('traps', 'Pitfalls', 'Traps and a checklist',
        traps(['Looking only at drug-arm incidence without the placebo or comparator rate.', 'Treating multiple unadjusted p-values for AEs as confirmatory.',
               'Ignoring exposure time: if patients stay on drug three times longer, they have three times longer to report AEs. Exposure-adjusted incidence rates (per 100 patient-years) correct for this.',
               'Grouping: "rash" may be split across several preferred terms (rash, rash maculopapular, dermatitis acneiform), diluting a real signal.',
               'Severe but rare events disappear from "most common AE" charts: check serious AEs, deaths and discontinuations separately.']),
        checklist(['Are both arms shown, with differences and CIs?', 'Any grade and grade ≥3 separately?', 'Is incidence adjusted for different exposure time?',
                   'Are related terms grouped sensibly?', 'For the liver: is there an eDISH plot, and are upper-right cases described?']),
        refs(['Amit O, Heiberger RM, Lane PW. Graphical approaches to the analysis of safety data from clinical trials. <i>Pharm Stat</i> 2008;7:20–35.',
              'US FDA. Drug-induced liver injury: premarketing clinical evaluation. Guidance for industry, 2009.',
              'Watkins PB, Desai M, Berkowitz SD, et al. Evaluation of drug-induced serious hepatotoxicity (eDISH): application of this data organization approach to phase III clinical trials of rivaroxaban after total hip or knee replacement surgery. <i>Drug Saf</i> 2011;34:243–252.',
              'National Cancer Institute. Common Terminology Criteria for Adverse Events (CTCAE) version 5.0. 2017.',
              'Junqueira DR, et al. CONSORT Harms 2022 statement, explanation, and elaboration. <i>BMJ</i> 2023;381:e073725.']))
    return page(11, "Safety Graphics: AE Dot Plots, Butterfly Charts, Heat Maps and eDISH",
                "How to read the charts used for adverse events: incidence and risk differences together, severity by grade, timing over treatment cycles, and liver safety on the eDISH plot with Hy's law.",
                toc, body)
