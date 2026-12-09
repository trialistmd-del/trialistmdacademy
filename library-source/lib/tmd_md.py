"""More Trial Designs: page template and helpers. Real-trial numbers are taken from the cited primary publications
(checked against PubMed abstracts, December 2026). Illustrative figures that are not real data say so in their notes."""
from tmd_ch import (E, Ax, C1, C2, C3, INK, MUT, f1, keyed, checklist, traps, worked, part, h3, calc, BASE_CSS, EXTRA_CSS, CH_CSS,  # noqa: F401
                    BASE_JS, TOOLKIT_JS, glance, facts, table, callout, steplist, col, refs, proscons, figure)
from tmd_no import schem, B  # noqa: F401

MODS = {
    1: ('Randomisation methods', 'design-01.html', 'Allocation'),
    2: ('Patient-preference and Zelen designs', 'design-02.html', 'Allocation'),
    3: ('Factorial designs', 'design-03.html', 'Efficient comparisons'),
    4: ('Crossover designs', 'design-04.html', 'Efficient comparisons'),
    5: ('N-of-1 trials', 'design-05.html', 'Efficient comparisons'),
    6: ('Bioequivalence and replicate designs', 'design-06.html', 'Generics and biosimilars'),
    7: ('Biosimilar development programmes', 'design-07.html', 'Generics and biosimilars'),
    8: ('Switching and interchangeability studies', 'design-08.html', 'Generics and biosimilars'),
    9: ('Drop-the-arm and multi-arm multi-stage designs', 'design-09.html', 'Adaptive selection'),
    10: ('Randomised withdrawal and enrichment', 'design-10.html', 'Adaptive selection'),
    11: ('Delayed-start designs', 'design-11.html', 'Disease modification'),
    12: ('Cluster and stepped-wedge trials', 'design-12.html', 'Groups, not individuals'),
}
NMOD = len(MODS)

MD_CSS = '''
.trial{border:1px solid var(--rule);border-radius:14px;padding:6px 18px 14px;margin:22px 0;background:var(--surface)}
.trial h3{margin:12px 0 4px}
.trial .cite{font-size:.85rem;color:var(--muted);margin:8px 0 0}
.trial .facts{margin-top:10px}
.lesson{background:var(--accent-soft);border-radius:10px;padding:10px 14px;margin:12px 0 0}
'''


def trial(name, subtitle, rows, lesson, cite, extra=''):
    """A real-trial fact card: name, one-line subtitle, fact rows, the design lesson, citation with DOI."""
    return (f'<div class="trial"><h3>{E(name)}</h3><p style="margin:0;color:var(--muted)">{subtitle}</p>{facts(rows)}{extra}'
            f'<div class="lesson"><b>Design lesson.</b> {lesson}</div><p class="cite">{cite}</p></div>')


def doi(d):
    return f'<a href="https://doi.org/{d}">doi:{d}</a>'


def page(mod, h1, lede, toc, body, tool_js=''):
    short, fname, group = MODS[mod]
    prev_ = mod - 1 if mod > 1 else None
    next_ = mod + 1 if mod < NMOD else None
    nav = f'<a href="index.html">All modules</a><a href="{fname}" aria-current=page>Module {mod} · {E(short)}</a>'
    tocs = ''.join(f'<li><a href="#{a}"><span class="n">{E(n)}</span><span class="t">{E(t)}</span><span class="d">{E(d)}</span></a></li>'
                   for a, n, t, d in toc)

    def ml(v, side):
        if v is None:
            return '<span></span>'
        lab = f'Module {v} · {E(MODS[v][0])}'
        return f'<a href="{MODS[v][1]}">{"← " + lab if side == "p" else lab + " →"}</a>'

    head = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
            f'<title>Module {mod} · {E(short)} · More Trial Designs</title>'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&family=Newsreader:opsz,wght@6..72,500;6..72,600&display=swap">'
            f'<style>{BASE_CSS}{EXTRA_CSS}{CH_CSS}{MD_CSS}</style></head><body>\n<div class="wrap">\n')
    top = f'<header class="topbar"><a class="brand" href="index.html">TrialistMD <span>More Trial Designs</span></a><nav class="topnav">{nav}</nav></header>\n'
    hero = (f'<div class="vhero">\n  <p class="volno">MODULE {mod} OF {NMOD} · {E(group.upper())}</p>\n  <h1>{E(h1)}</h1>\n  <p class="lede">{lede}</p>\n'
            f'</div>\n<ul class="toc">{tocs}</ul>\n')
    foot = ('<p class="fnote" style="margin-top:48px">Educational reference for trialistmd.com. Trial results are quoted from the cited primary publications '
            '(abstracts checked December 2026); illustrative diagrams and simulated examples are labelled as such.</p>\n'
            f'<nav class="vnav">{ml(prev_, "p")}{ml(next_, "n")}</nav>\n</div>\n')
    js = '<script>' + BASE_JS + TOOLKIT_JS + tool_js + '\n})();\n</script>'
    return head + top + hero + body + foot + js + '</body></html>'


def bars(title, groups, ylabel, ymax, fmt=lambda v: f'{v:g}%', note='', H=280, vfmt=None):
    vfmt = vfmt or fmt
    """Grouped bars of real published results. groups: [(label, [(value, colour, series_name), ...])]."""
    n = len(groups)
    k = max(len(g[1]) for g in groups)
    seen = []
    for _, vals in groups:
        for v, c, s in vals:
            if s not in [x[1] for x in seen]:
                seen.append((c, s, 'box'))
    top = 24 + 20 * len(seen) if len(seen) > 1 else 22
    a = Ax(H=H + top - 20, t=top, xlim=(0, n), ylim=(0, ymax), l=64, b=44)
    step = [v for v in (1, 2, 5, 10, 20, 25, 50) if ymax / v <= 6][0]
    a.axes(xticks=[], yticks=range(0, int(ymax) + 1, step), yfmt=fmt, ylabel=ylabel)
    bw = 0.7 / k
    for i, (lab, vals) in enumerate(groups):
        for j, (v, c, s) in enumerate(vals):
            x0 = i + 0.15 + j * bw
            a.rect(x0, 0, x0 + bw * 0.9, v, color=c, tip=f'{lab}, {s}: {vfmt(v)}')
            a.text(x0 + bw * 0.45, v + ymax * 0.025, vfmt(v), anchor='middle', cls='lbl b')
        a.add(f'<text class="lbl" x="{f1(a.X(i + 0.5))}" y="{a.t + a.ph + 20}" text-anchor="middle">{E(lab)}</text>')
    if len(seen) > 1:
        a.legend(seen, x=a.l + 4, y=14)
    return figure(title, a.svg(title), note, sim=False)
