from tmd_ch import *  # noqa

BOR_C = {'CR': 'var(--s1)', 'PR': 'color-mix(in srgb,var(--s1) 55%,var(--surface))', 'SD': 'var(--s3)', 'PD': 'var(--s2)'}


def sim_waterfall(seed=606, n=56):
    rng = np.random.default_rng(seed)
    pts = []
    for i in range(n):
        u = rng.random()
        if u < 0.06:
            ch, bor = -100.0, 'CR'
        elif u < 0.36:
            ch, bor = rng.uniform(-85, -31), 'PR'
        elif u < 0.70:
            ch, bor = rng.uniform(-29, 19), 'SD'
        else:
            ch, bor = rng.uniform(21, 140), 'PD'
        pts.append([round(ch, 1), bor, ''])
    # teaching cases
    pts[3] = [-22.0, 'PD', 'new lesion']      # shrinkage but PD: new lesion
    pts[9] = [-12.0, 'PD', 'non-target PD']
    pts[14] = [-34.0, 'SD', 'unconfirmed']     # PR not confirmed
    pts[20] = [-41.0, 'SD', 'unconfirmed']
    return pts


PTS = sim_waterfall()


def fig_waterfall():
    d = sorted(PTS, key=lambda p: -p[0])
    n = len(d)
    a = Ax(H=380, xlim=(0, n), ylim=(-100, 100), l=64, b=40)
    a.axes(xticks=[], yticks=range(-100, 101, 20), yfmt=lambda v: f'{v:+g}%' if v else '0', ylabel='Best % change in sum of target lesions')
    a.hline(20, label='+20%: progression threshold (measured from nadir)', anchor='end', dy=-5)
    a.hline(-30, label='−30%: partial response threshold', anchor='start', dy=14)
    a.hline(0, cls='ref')
    for i, (ch, bor, note) in enumerate(d):
        v = min(ch, 100)
        a.rect(i + 0.12, 0, i + 0.88, v, color=BOR_C[bor], tip=f'Patient {i + 1}: {ch:+.0f}%, best response {bor}' + (f' ({note})' if note else ''), rx=1)
        if ch > 100:
            a.add(f'<path d="M{f1(a.X(i + 0.2))},{f1(a.Y(97))} l{f1((a.X(i + 0.8) - a.X(i + 0.2)) / 2)},-7 l{f1((a.X(i + 0.8) - a.X(i + 0.2)) / 2)},7" fill="none" stroke="var(--surface)" stroke-width="1.5"/>')
        if note:
            a.text(i + 0.5, v - 4 if v < 0 else v + 3, '*', anchor='middle', cls='lbl b')
    a.legend([(BOR_C['CR'], 'Complete response', 'box'), (BOR_C['PR'], 'Partial response (confirmed)', 'box'), (BOR_C['SD'], 'Stable disease', 'box'), (BOR_C['PD'], 'Progressive disease', 'box')], x=a.X(n * 0.62), y=a.Y(88))
    over = sum(1 for p in d if p[0] > 100)
    a.mark(1.2, 94, 1)
    a.mark(n * 0.5, -32, 2, dy=-14)
    i_new = next(i for i, p in enumerate(d) if p[2] == 'new lesion')
    a.mark(i_new + 0.5, d[i_new][0] - 16, 3)
    i_unc = next(i for i, p in enumerate(d) if p[2] == 'unconfirmed')
    a.mark(i_unc + 0.5, d[i_unc][0] - 16, 4)
    a.mark(n - 1.5, -88, 5)
    return a.svg('Annotated waterfall plot of best tumour change'), over


def fig_nadir():
    wk = [0, 8, 16, 24, 32, 40]
    s = [100, 72, 60, 61, 68, 74]
    a = Ax(H=300, xlim=(-2, 42), ylim=(40, 110), l=70)
    a.axes(xticks=wk, yticks=range(40, 111, 10), yfmt=lambda v: f'{v:g} mm', xlabel='Weeks on treatment', ylabel='Sum of target lesion diameters')
    a.path(wk, s, color=C1)
    for w, v in zip(wk, s):
        a.dot(w, v, color=C1, r=4.5)
        a.text(w, v + 4, f'{v}', anchor='middle', cls='lbl')
    a.hline(70, cls='thr')
    a.hline(72, cls='guide')
    a.text(41, 107, 'Dashed: PR line, 70 mm (baseline 100 mm − 30%)', anchor='end', cls='lbl s')
    a.text(41, 102, 'Dotted: PD line, 72 mm (nadir 60 mm + 20%)', anchor='end', cls='lbl s')
    a.mark(16, 52, 1)
    a.mark(40, 86, 2)
    return a.svg('One patient: progression is measured from the nadir, not from baseline')


TOOL_JS = r'''
  bindTool('recist', function(){
    var b=num('rc-b'), n=num('rc-n'), c=num('rc-c'); if(!(b>0&&n>0&&c>=0)){ $('rc-out').innerHTML=''; return; }
    var fb=(c-b)/b*100, fn=(c-n)/n*100, abs=c-n, cat;
    if(c===0) cat='CR (target lesions)'; else if(fn>=20&&abs>=5) cat='PD'; else if(fb<=-30) cat='PR'; else cat='SD';
    $('rc-out').innerHTML='<div><b>'+(fb>0?'+':'')+fb.toFixed(1)+'%</b><span>Change from baseline</span></div><div><b>'+(fn>0?'+':'')+fn.toFixed(1)+'%</b><span>Change from nadir ('+abs.toFixed(0)+' mm)</span></div><div class="hi"><b>'+cat+'</b><span>Target-lesion category</span></div>';
  });
'''


def build():
    wf, over = fig_waterfall()
    n = len(PTS)
    cnt = {k: sum(1 for p in PTS if p[1] == k) for k in ('CR', 'PR', 'SD', 'PD')}
    shrink30 = sum(1 for p in PTS if p[0] <= -30)
    orr = cnt['CR'] + cnt['PR']
    toc = [('what', '01', 'What a waterfall shows', 'One bar per patient'),
           ('read', '02', 'Read it step by step', 'An annotated example'),
           ('recist', '03', 'RECIST 1.1 in one page', 'Thresholds the lines come from'),
           ('nadir', '04', 'The nadir trap', 'Progression from the lowest point'),
           ('calc', '05', 'Calculator', 'Classify a target-lesion change'),
           ('traps', '06', 'What a waterfall hides', 'Traps and checklist')]
    body = part('what', 'Concept', 'What a waterfall plot shows',
        col('<p>A waterfall plot has <b>one vertical bar per patient</b>, showing the best (largest) percentage change from baseline in tumour size, usually the RECIST sum of target-lesion diameters. Bars are sorted from the largest increase on the left to the largest decrease on the right, so the chart "falls" like water.</p>',
            '<p>It is a compact picture of the <b>depth</b> of response across a single-arm cohort. It says nothing on its own about how long responses last, and it is not a randomised comparison.</p>'))
    body += part('read', 'Annotated example', 'Read it step by step',
        figure(f'Best change in target lesions, {n} evaluable patients', wf, 'Bars above +100% are capped (white chevron). * marks the teaching cases described below.'),
        keyed([('Left: tumour growth.', f'Bars above zero are patients whose tumours grew. {over} bar(s) exceed +100% and are capped so the chart stays readable.'),
               ('The reference lines.', 'Dashed lines at +20% and −30% echo RECIST 1.1. They are guides only: the +20% PD rule is measured from the nadir, and response needs confirmation and no new lesions.'),
               ('Colour is the best overall response, not the bar.', 'This patient\'s target lesions shrank 22%, but a new lesion appeared, so the response is progressive disease. Bars below zero can be PD.'),
               ('A deep bar that is not a response.', 'A −34% or −41% bar coloured "stable disease": the partial response was not confirmed on the next scan, which many protocols require.'),
               ('Right: deepest shrinkage.', f'−100% means all target lesions disappeared. Here {cnt["CR"]} patients had complete response, {cnt["PR"]} partial response: objective response rate {orr}/{n} = {100 * orr / n:.0f}%. Note {shrink30} bars pass −30%, which is not the same number.')]))
    body += part('recist', 'Background', 'RECIST 1.1 in one page',
        col('<p>Under RECIST 1.1 (Eisenhauer 2009), up to five target lesions (maximum two per organ) are measured; their longest diameters (short axis for lymph nodes) are summed.</p>'),
        table(['Category', 'Target lesions', 'Also required'], [
            ['Complete response (CR)', 'All target lesions disappear; nodes &lt;10 mm short axis', 'Non-target lesions gone; no new lesions'],
            ['Partial response (PR)', '≥30% decrease in the sum versus <b>baseline</b>', 'No progression of non-target lesions; no new lesions'],
            ['Progressive disease (PD)', '≥20% increase versus the <b>smallest sum on study</b> (nadir), and ≥5 mm absolute increase', 'Or unequivocal non-target progression, or any new lesion'],
            ['Stable disease (SD)', 'Neither PR nor PD', '—']]),
        col('<p>In single-arm trials, CR and PR usually need <b>confirmation</b> at a repeat scan at least 4 weeks later. Immunotherapy trials may use iRECIST, which adds "unconfirmed progression" (iUPD) to allow for pseudoprogression (Module 8).</p>'))
    body += part('nadir', 'A frequent error', 'The nadir trap',
        figure('Sum of target lesions in one patient', fig_nadir()),
        keyed([('Best change from baseline: −40%.', 'At week 16 the sum fell from 100 mm to 60 mm. This patient\'s waterfall bar would sit at −40%.'),
               ('Progression from nadir.', 'By week 40 the sum is 74 mm: still 26% below baseline, but 23% above the nadir of 60 mm and 14 mm larger. That meets the PD rule (≥20% and ≥5 mm from nadir).')]),
        col('<p>So a patient can be "progressing" while their tumour is still smaller than at baseline. The waterfall bar (best change) never shows this.</p>'))
    body += part('calc', 'Tool', 'Classify a target-lesion change',
        calc('recist', [('rc-b', 'Baseline sum (mm)', 100, 1), ('rc-n', 'Smallest sum so far, nadir (mm)', 60, 1), ('rc-c', 'Current sum (mm)', 74, 1)], 'rc-out',
             'Target lesions only. The overall response also depends on non-target lesions, new lesions and confirmation.'))
    body += part('traps', 'Pitfalls', 'What a waterfall hides: traps and checklist',
        traps(['Counting bars below −30% as responders: response needs confirmation, no new lesions and non-target non-progression.',
               'Ignoring who is missing: patients with no post-baseline scan (early death, rapid clinical progression) are often left out, making the plot look better.',
               'Reading depth as durability: a −60% response lasting 2 months and one lasting 3 years look identical. Pair with a swimmer plot or DoR curve.',
               'Comparing waterfalls across trials, or across arms of a randomised trial, without accounting for different scan schedules and populations.',
               'Capped or truncated y-axes, and colour legends that mix best response with other categories (dose, biomarker).',
               'The same chart style is used for other markers, e.g. PSA (PCWG3: ≥50% decline), with different thresholds; read the y-axis title.']),
        checklist(['How many patients were treated, and how many are plotted? Why are the others missing?', 'Is the bar the best change, the change at a fixed time, or the last value?',
                   'What do the colours mean, and is response confirmed?', 'Was response assessed by investigators or blinded independent central review?',
                   'Is there a companion swimmer plot or duration-of-response analysis?']),
        refs(['Eisenhauer EA, et al. New response evaluation criteria in solid tumours: revised RECIST guideline (version 1.1). <i>Eur J Cancer</i> 2009;45:228–247.',
              'Gillespie TW. Understanding waterfall plots. <i>J Adv Pract Oncol</i> 2012;3:106–111.',
              'Seymour L, et al. iRECIST: guidelines for response criteria for use in trials testing immunotherapeutics. <i>Lancet Oncol</i> 2017;18:e143–e152.',
              'Scher HI, et al. Trial design and objectives for castration-resistant prostate cancer: updated recommendations from the Prostate Cancer Clinical Trials Working Group 3. <i>J Clin Oncol</i> 2016;34:1402–1418.']))
    return page(6, 'Waterfall Plots: Depth of Response, Patient by Patient',
                'How to read a waterfall plot, where its reference lines come from in RECIST 1.1, why a bar below −30% is not automatically a response, the nadir rule for progression, and what the plot leaves out.',
                toc, body, TOOL_JS)
