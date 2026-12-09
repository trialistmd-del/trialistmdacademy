from tmd_ch import *  # noqa
from c06 import BOR_C


def sim_swim(seed=707, n=22):
    rng = np.random.default_rng(seed)
    pts = []
    for i in range(n):
        bor = rng.choice(['CR', 'PR', 'SD', 'PD'], p=[0.08, 0.32, 0.32, 0.28])
        if bor == 'PD':
            dur = rng.uniform(1.2, 3.5); resp = None; prog = dur; ongoing = False
        elif bor == 'SD':
            dur = rng.uniform(3, 14); resp = None; ongoing = rng.random() < 0.25; prog = None if ongoing else dur
        else:
            resp = rng.uniform(1.6, 4.2)
            dur = resp + rng.uniform(3, 26); ongoing = rng.random() < 0.5; prog = None if ongoing else dur
        red = round(rng.uniform(1.5, dur - 0.5), 1) if rng.random() < 0.3 and dur > 3 else None
        died = (not ongoing) and rng.random() < 0.2
        pts.append(dict(bor=bor, dur=round(dur, 1), resp=resp, prog=prog, ongoing=ongoing, red=red, died=died))
    return sorted(pts, key=lambda p: p['dur'])


PTS = sim_swim()


def fig_swim():
    n = len(PTS)
    a = Ax(H=26 * n + 70, xlim=(0, 32), ylim=(0, n), l=70, t=40, b=48)
    a.axes(xticks=range(0, 33, 4), yticks=[], xlabel='Months since first dose', ygrid=False, xgrid=True)
    for i, p in enumerate(PTS):
        y0, y1 = i + 0.2, i + 0.8
        a.rect(0, y0, p['dur'], y1, color=BOR_C[p['bor']], tip=f"Patient {i + 1}: {p['dur']} months, best response {p['bor']}" + (', ongoing' if p['ongoing'] else ''))
        a.text(a.l - 8, a.Y(i + 0.5) + 4, f'P{n - i:02d}', anchor='end', cls='lbl s', data=False)
        yc = i + 0.5
        if p['resp']:
            a.dot(p['resp'], yc, color='var(--ink)', r=4.5, shape='tri')
        if p['prog'] and not p['ongoing']:
            X, Y = a.X(p['prog']), a.Y(yc)
            a.add(f'<path d="M{f1(X - 5)},{f1(Y - 5)} l10,10 M{f1(X + 5)},{f1(Y - 5)} l-10,10" stroke="var(--warn)" stroke-width="2.4"/>')
        if p['ongoing']:
            X, Y = a.X(p['dur']), a.Y(yc)
            a.add(f'<path d="M{f1(X + 3)},{f1(Y)} h14 m-6,-6 l6,6 l-6,6" fill="none" stroke="var(--ink)" stroke-width="2"/>')
        if p['red']:
            a.dot(p['red'], yc, color='var(--ink)', r=4, open_=True)
        if p['died']:
            a.text(p['dur'] + 0.5, yc - 0.15, '†', cls='lbl b')
    items = [(BOR_C['CR'], 'CR', 'box'), (BOR_C['PR'], 'PR', 'box'), (BOR_C['SD'], 'SD', 'box'), (BOR_C['PD'], 'PD', 'box')]
    x = a.l
    for c, nm, _ in items:
        a.add(f'<rect x="{x}" y="10" width="12" height="12" rx="3" fill="{c}"/><text class="lbl" x="{x + 17}" y="20">{nm}</text>')
        x += 52
    a.add(f'<path d="M{x + 6},21 l5,-10 l5,10 z" fill="var(--ink)"/><text class="lbl" x="{x + 20}" y="20">first response</text>')
    x += 112
    a.add(f'<path d="M{x},11 l9,9 M{x + 9},11 l-9,9" stroke="var(--warn)" stroke-width="2.2"/><text class="lbl" x="{x + 15}" y="20">progression</text>')
    x += 96
    a.add(f'<circle cx="{x + 5}" cy="16" r="4" fill="var(--surface)" stroke="var(--ink)" stroke-width="1.5"/><text class="lbl" x="{x + 14}" y="20">dose reduced</text>')
    x += 104
    a.add(f'<path d="M{x},16 h14 m-6,-6 l6,6 l-6,6" fill="none" stroke="var(--ink)" stroke-width="2"/><text class="lbl" x="{x + 20}" y="20">ongoing</text>')
    top = PTS[-1]
    a.mark(top['dur'] + 2.6, n - 0.5, 1)
    i_r = next(i for i, p in enumerate(PTS) if p['resp'] and i > n // 2)
    a.mark(PTS[i_r]['resp'] - 1.4, i_r + 0.5, 2)
    i_pd = 1
    a.mark(PTS[i_pd]['dur'] + 2.2, i_pd + 0.5, 3)
    i_red = max(i for i, p in enumerate(PTS) if p['red'] and (p['resp'] is None or p['red'] - p['resp'] > 2.5))
    a.mark(PTS[i_red]['red'] + 1.6, i_red + 0.5, 4)
    i_on = next(i for i, p in enumerate(PTS) if p['ongoing'])
    a.mark(PTS[i_on]['dur'] + 3.2, i_on + 0.5, 5)
    return a.svg('Annotated swimmer plot, 22 patients')


def build():
    n = len(PTS)
    resp = [p for p in PTS if p['bor'] in ('CR', 'PR')]
    ongoing_resp = sum(1 for p in resp if p['ongoing'])
    dor = sorted(p['dur'] - p['resp'] for p in resp)
    toc = [('what', '01', 'What a swimmer plot shows', 'One lane per patient'),
           ('read', '02', 'Read it step by step', 'An annotated example'),
           ('pair', '03', 'Pairing with other charts', 'Waterfall, spider and DoR'),
           ('traps', '04', 'Traps and checklist', 'Lanes that look longer than they are')]
    body = part('what', 'Concept', 'What a swimmer plot shows',
        col('<p>A swimmer plot gives each patient a <b>horizontal lane</b>. The bar length is time on treatment or time on study; colour, symbols and arrows add events along the way: when a response began, when disease progressed, dose changes, and whether the patient is still on treatment at the data cut-off.</p>',
            '<p>Where a waterfall shows <b>how deep</b> each response was, a swimmer plot shows <b>how fast</b> it came and <b>how long</b> it lasted. It is most useful in small single-arm studies, such as Phase 1 expansion cohorts, rare tumours and tumour-agnostic baskets.</p>'))
    body += part('read', 'Annotated example', 'Read it step by step',
        figure('Time on treatment and key events, one lane per patient', fig_swim(), 'Patients sorted by time on treatment; † = died.'),
        keyed([('The longest lanes are at the top.', 'Sorting by duration makes durable benefit stand out. Note that the patient numbers are labels, not enrolment order.'),
               ('Triangles: when response started.', 'Most responses appear at the first or second scan (here, 2 to 4 months). The time to response depends on the scan schedule as much as on the drug.'),
               ('Crosses: progression.', 'Short lanes ending in a cross are primary progressors. Some lanes end without a cross: treatment stopped for toxicity, consent withdrawal or death.'),
               ('Open circles: dose reductions.', 'Shows tolerability over time. Benefit continuing after a reduction is a hint that a lower dose may work (Project Optimus).'),
               ('Arrows: still on treatment.', f'These lanes are <b>censored</b>, not finished: the true duration is longer. {ongoing_resp} of {len(resp)} responders were ongoing at the cut-off.')]),
        worked('Reading the numbers', [f'Responders: {len(resp)} of {n}. Their response durations so far range from {dor[0]:.1f} to {dor[-1]:.1f} months, but because many are ongoing, a median DoR cannot be read off the lanes. It needs a Kaplan-Meier estimate (Module 8).']))
    body += part('pair', 'Context', 'Pairing the swimmer plot with other charts',
        table(['Chart', 'Answers', 'Misses'], [
            ['Waterfall (Module 6)', 'How much did tumours shrink at best?', 'Timing and duration'],
            ['Swimmer (this module)', 'When did response start, how long did benefit last, why did treatment stop?', 'Depth of shrinkage'],
            ['Spider (Module 8)', 'How did tumour size change at each scan?', 'Events off the imaging schedule'],
            ['Duration-of-response KM (Module 8)', 'Median DoR with censoring handled correctly', 'Which patient is which']]),
        col('<p>Many papers show waterfall, swimmer and spider plots side by side for the same cohort, with the same colour code. Check that the number of patients matches across them.</p>'))
    body += part('traps', 'Pitfalls', 'Traps and a checklist',
        traps(['Treating arrows (ongoing) as finished durations, or reading a median from the lanes.',
               'Bars measured from different start points (first dose vs enrolment vs diagnosis) in the same chart.',
               'Only plotting responders, which hides how many patients progressed quickly.',
               'Comparing time-to-response across trials with different scan intervals (every 6 vs 9 weeks).',
               'Very long lanes in a few patients can dominate the visual impression of a small cohort.']),
        checklist(['What does the bar measure, from when to when?', 'Are all treated patients shown, or only responders?',
                   'What do each symbol and colour mean, and what is the data cut-off date?', 'How many lanes are still ongoing (censored)?',
                   'Is there a proper duration-of-response analysis with a KM curve?']),
        refs(['Eisenhauer EA, et al. New response evaluation criteria in solid tumours: revised RECIST guideline (version 1.1). <i>Eur J Cancer</i> 2009;45:228–247.',
              'US FDA. Clinical trial endpoints for the approval of cancer drugs and biologics: guidance for industry. December 2018.',
              'US FDA. Optimizing the dosage of human prescription drugs and biological products for the treatment of oncologic diseases: guidance for industry. August 2024.']))
    return page(7, 'Swimmer Plots: Timing and Duration of Benefit',
                'How to read a swimmer plot: one lane per patient, with response onset, progression, dose reductions and ongoing treatment marked, and why arrows mean the story is not finished.',
                toc, body)
