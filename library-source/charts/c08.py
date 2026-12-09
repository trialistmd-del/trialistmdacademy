from tmd_ch import *  # noqa
from c06 import BOR_C


def sim_spider(seed=808, n=24):
    rng = np.random.default_rng(seed)
    wk = list(range(0, 49, 8))
    lines = []
    for i in range(n):
        kind = rng.choice(['resp', 'sd', 'pd'], p=[0.4, 0.3, 0.3])
        v = [0.0]
        if kind == 'resp':
            depth = rng.uniform(-90, -35)
            for k in range(1, len(wk)):
                v.append(depth * min(1, k / 2) + rng.normal(0, 4))
            stop = rng.integers(4, len(wk) + 1)
            if stop < len(wk):
                v[stop - 1] = v[stop - 2] + abs(rng.normal(25, 6))
            v = v[:stop]
            bor = 'CR' if depth < -85 else 'PR'
        elif kind == 'sd':
            for k in range(1, len(wk)):
                v.append(rng.uniform(-25, 15))
            v = v[:rng.integers(3, len(wk) + 1)]
            bor = 'SD'
        else:
            v.append(rng.uniform(22, 50))
            if rng.random() < 0.5:
                v.append(v[-1] + rng.uniform(5, 30))
            bor = 'PD'
        lines.append((wk[:len(v)], [round(x, 1) for x in v], bor))
    # pseudoprogression teaching case
    lines.append(([0, 8, 16, 24, 32, 40], [0, 28, 6, -32, -48, -52], 'PR*'))
    return lines


LINES = sim_spider()


def fig_spider():
    a = Ax(H=360, xlim=(0, 50), ylim=(-100, 80), l=64)
    a.axes(xticks=range(0, 49, 8), yticks=range(-100, 81, 20), yfmt=lambda v: f'{v:+g}%' if v else '0', xlabel='Weeks since first dose', ylabel='% change from baseline, target lesions')
    a.hline(20, label='+20%', anchor='end')
    a.hline(-30, label='−30%', anchor='end', dy=14)
    a.hline(0, cls='ref')
    for xs, ys, bor in LINES:
        c = BOR_C.get(bor.rstrip('*'), C1)
        w = 3.2 if bor == 'PR*' else 1.7
        a.path(xs, ys, color=c if bor != 'PR*' else 'var(--ink)', w=w, op=1 if bor == 'PR*' else 0.85)
        a.dot(xs[-1], ys[-1], color=c if bor != 'PR*' else 'var(--ink)', r=2.6)
    a.legend([(BOR_C['PR'], 'Responder (CR/PR)', 'line'), (BOR_C['SD'], 'Stable disease', 'line'), (BOR_C['PD'], 'Progressive disease', 'line'), ('var(--ink)', 'Pseudoprogression case', 'line')], x=a.l + 14, y=a.Y(-62))
    a.mark(8.6, 40, 1)
    a.mark(17.5, -78, 2)
    a.mark(26.5, -2, 3)
    a.mark(12.5, 25, 4)
    return a.svg('Annotated spider plot of tumour size over time')


def sim_dor(seed=818, n=34):
    rng = np.random.default_rng(seed)
    t_ev = rng.exponential(14 / math.log(2), n)
    admin = rng.uniform(4, 30, n)
    t = np.minimum(t_ev, admin)
    return np.round(t, 2), (t_ev <= admin).astype(int)


def fig_dor():
    t, e = sim_dor()
    grid = list(range(0, 31, 6))
    a = Ax(H=330, xlim=(0, 30), ylim=(0, 100), l=104)
    a.axes(xticks=grid, yticks=range(0, 101, 20), yfmt=lambda v: f'{v:g}%', xlabel='Months since first documented response', ylabel='Still in response')
    rows = km_panel(a, [('Responders', t, e, C1)], grid)
    xs, ys, lo, hi = rows[0][3], rows[0][4], rows[0][5], rows[0][6]
    med = median_from(xs, ys)
    a.hline(50, cls='guide')
    if med:
        a.add(f'<line class="guide" x1="{f1(a.X(med))}" x2="{f1(a.X(med))}" y1="{f1(a.Y(50))}" y2="{f1(a.Y(0))}"/>')
        a.text(med + 0.6, 54, f'median DoR {med:.1f} months', cls='lbl b')
    s12 = surv_at(xs, ys, 12)
    return a.svg('Duration of response, Kaplan-Meier', extra_h=36), med, s12, int(e.sum()), len(t)


def build():
    dsvg, med, s12, nev, nresp = fig_dor()
    toc = [('what', '01', 'What a spider plot shows', 'Every scan, every patient'),
           ('read', '02', 'Read it step by step', 'An annotated example'),
           ('pseudo', '03', 'Pseudoprogression and iRECIST', 'When growth is not failure'),
           ('dor', '04', 'Duration of response', 'A KM curve among responders'),
           ('traps', '05', 'Traps and checklist', 'Biases unique to responders')]
    body = part('what', 'Concept', 'What a spider plot shows',
        col('<p>A spider plot draws one line per patient: <b>percentage change from baseline</b> in tumour size at every scan, against time. All lines start at zero, and the fan of lines, some diving and some climbing, gives the chart its name.</p>',
            '<p>It combines the depth of a waterfall with the timing of a swimmer plot, and shows the <b>shape</b> of response: rapid deep shrinkage, slow steady shrinkage, early growth then shrinkage, or a response that is later lost.</p>'))
    body += part('read', 'Annotated example', 'Read it step by step',
        figure('Percentage change in target lesions at each scan (25 patients)', fig_spider()),
        keyed([('Lines that climb straight away.', 'Primary progression: growth above +20% at the first scan, with treatment stopping soon after. Lines end where scanning stopped.'),
               ('Deep, sustained dives.', 'Responders who cross −30% within one or two scans and stay there. The lowest point of each line is that patient\'s waterfall bar.'),
               ('A line that turns back up.', 'Acquired resistance: progression after an initial response. The +20% rule is measured from that line\'s own lowest point, not from zero.'),
               ('The bold line.', 'Grows 28% at week 8, then shrinks deeply. Under standard RECIST 1.1 this patient would already be "progressive disease"; see pseudoprogression below.')]))
    body += part('pseudo', 'Immunotherapy', 'Pseudoprogression and iRECIST',
        col('<p>With immune checkpoint inhibitors, tumours occasionally appear to grow, or new lesions appear, before shrinking. This <b>pseudoprogression</b> reflects immune-cell infiltration or delayed effect. It is uncommon (reported in a small minority of patients, varying by tumour type), but it changes how charts are read.</p>',
            '<p><b>iRECIST</b> (Seymour 2017) labels first progression as <b>unconfirmed (iUPD)</b>. If the patient is clinically stable, treatment may continue, and progression is <b>confirmed (iCPD)</b> only if the next scan, 4–8 weeks later, shows further growth. A spider plot is the clearest way to see these patients, and papers should state whether "treatment beyond progression" was allowed.</p>'),
        callout('<b>Caution.</b> Hoping for pseudoprogression is not a reason to ignore true progression. Most patients whose tumours grow on immunotherapy are truly progressing.', caveat=True))
    body += part('dor', 'Durability', 'Duration of response: a KM curve among responders',
        figure('Duration of response in the responders of a single-arm cohort', dsvg),
        col(f'<p><b>Duration of response (DoR)</b> runs from the first documented response to progression or death, and is estimated with a Kaplan-Meier curve because many responses are still ongoing. In this simulated cohort, {nresp} responders had {nev} progression events; median DoR is {med:.1f} months and {100 * s12:.0f}% were still in response at 12 months.</p>' if med else '<p>Median DoR not reached.</p>',
            '<p>DoR is a key supporting endpoint for accelerated approval based on response rate: a high ORR with short responses is far less convincing than a moderate ORR with durable ones.</p>'),
        callout('<b>DoR is not a randomised comparison.</b> It is measured only in patients who responded, a group selected by the outcome itself. Comparing DoR between two arms of a trial compares different kinds of patients, so treat any such comparison as descriptive.', caveat=True))
    body += part('traps', 'Pitfalls', 'Traps and a checklist',
        traps(['Reading the spaghetti visually: a few dramatic lines dominate the eye. Count patients in each pattern.',
               'Lines that stop early: was the patient progressing, dying, or simply not scanned?',
               'Computing a "median DoR" from responders who have not progressed yet without KM methods.',
               'Comparing DoR between arms, or across trials with different response rates.',
               'Assuming any early growth on immunotherapy is pseudoprogression.']),
        checklist(['How many patients are plotted, and how many were treated?', 'Is the y-axis change from baseline, and are thresholds drawn?',
                   'Was iRECIST or treatment beyond progression used?', 'Is DoR estimated by KM, with the number of events and censored responses?',
                   'Who assessed response: investigators or blinded central review?']),
        refs(['Seymour L, et al. iRECIST: guidelines for response criteria for use in trials testing immunotherapeutics. <i>Lancet Oncol</i> 2017;18:e143–e152.',
              'Eisenhauer EA, et al. New response evaluation criteria in solid tumours: revised RECIST guideline (version 1.1). <i>Eur J Cancer</i> 2009;45:228–247.',
              'Wolchok JD, et al. Guidelines for the evaluation of immune therapy activity in solid tumors: immune-related response criteria. <i>Clin Cancer Res</i> 2009;15:7412–7420.',
              'US FDA. Clinical trial endpoints for the approval of cancer drugs and biologics: guidance for industry. December 2018.']))
    return page(8, 'Spider Plots and Duration of Response',
                'How to read a spider plot of tumour size over time, how pseudoprogression and iRECIST change the picture, and how duration of response is estimated, with the selection bias built into it.',
                toc, body)
