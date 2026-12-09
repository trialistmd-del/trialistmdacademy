"""Reading Trial Charts: page template and SVG chart toolkit.

Every figure in this series is drawn from SIMULATED data generated here with a fixed random seed, so the pages
rebuild identically. Nothing is digitised from a real trial. Shared look: lib/base.css (via tmd_no) + CH_CSS below.
"""
import html
import math
import numpy as np
from tmd_no import BASE_CSS, EXTRA_CSS, BASE_JS, TOOLKIT_JS, glance, facts, table, callout, steplist, col, refs, proscons  # noqa: F401

E = lambda s: html.escape(html.unescape(str(s)), quote=True)

MODS = {
    1: ('Before you read any chart', 'chart-01.html', 'Foundations'),
    2: ('Kaplan-Meier curves', 'chart-02.html', 'Survival and time-to-event'),
    3: ('Hazard ratios, crossing curves and RMST', 'chart-03.html', 'Survival and time-to-event'),
    4: ('Forest plots', 'chart-04.html', 'Survival and time-to-event'),
    5: ('Cumulative incidence and competing risks', 'chart-05.html', 'Survival and time-to-event'),
    6: ('Waterfall plots', 'chart-06.html', 'Oncology response'),
    7: ('Swimmer plots', 'chart-07.html', 'Oncology response'),
    8: ('Spider plots and duration of response', 'chart-08.html', 'Oncology response'),
    9: ('Concentration-time and dose-response curves', 'chart-09.html', 'Dose, PK and safety'),
    10: ('Exposure-response plots', 'chart-10.html', 'Dose, PK and safety'),
    11: ('Safety graphics', 'chart-11.html', 'Dose, PK and safety'),
    12: ('The CONSORT flow diagram', 'chart-12.html', 'Design and flow'),
    13: ('Continuous outcomes over time', 'chart-13.html', 'Design and flow'),
    14: ('Interim boundaries, Bayesian and funnel plots', 'chart-14.html', 'Design and flow'),
}
NMOD = len(MODS)
SIM = ('Simulated data, drawn for teaching. The numbers come from a random-number generator with a fixed seed, '
       'not from any real trial.')

CH_CSS = '''
.disc{background:var(--warn-soft);color:var(--warn);font-size:.85rem;padding:7px 12px;border-radius:8px;margin:10px 0 0}
.mk circle{fill:var(--ink)} .mk text{fill:var(--surface);font-size:12px;font-weight:700;text-anchor:middle;font-family:var(--f-body)}
.keyed{list-style:none;padding:0;margin:14px 0 4px;display:grid;gap:8px;max-width:80ch}
.keyed li{position:relative;padding-left:36px;line-height:1.55}
.keyed li b.k{position:absolute;left:0;top:1px;width:24px;height:24px;border-radius:50%;background:var(--ink);color:var(--surface);display:grid;place-items:center;font-size:12px}
.lbl{fill:var(--ink);font-size:12px} .lbl.s{fill:var(--muted);font-size:11px} .lbl.b{font-weight:700}
.thr{stroke:var(--ink);stroke-width:1.25;stroke-dasharray:6 4}
.cens{stroke-width:1.6}
.zone{opacity:.13}
.twocol{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:14px}
.twocol .fig{margin:10px 0}
.twocol > svg.chart{min-width:0}
.qa{background:var(--surface);border:1px solid var(--rule);border-radius:12px;padding:12px 18px;margin:16px 0}
.qa p{margin:6px 0}
.chk{list-style:none;padding:0;display:grid;gap:8px;max-width:78ch}
.chk li{padding-left:30px;position:relative}
.chk li::before{content:"?";position:absolute;left:0;top:0;width:20px;height:20px;border-radius:6px;background:var(--accent-soft);color:var(--accent);font-weight:700;display:grid;place-items:center;font-size:.8rem}
.calc .out .hi b{color:var(--accent)}
'''


# ------------------------------------------------------------------ page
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
            f'<title>Module {mod} · {E(short)} · Reading Trial Charts</title>'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&family=Newsreader:opsz,wght@6..72,500;6..72,600&display=swap">'
            f'<style>{BASE_CSS}{EXTRA_CSS}{CH_CSS}</style></head><body>\n<div class="wrap">\n')
    top = f'<header class="topbar"><a class="brand" href="index.html">TrialistMD <span>Reading Trial Charts</span></a><nav class="topnav">{nav}</nav></header>\n'
    hero = (f'<div class="vhero">\n  <p class="volno">MODULE {mod} OF {NMOD} · {E(group.upper())}</p>\n  <h1>{E(h1)}</h1>\n  <p class="lede">{lede}</p>\n'
            '  <p class="disc">Every chart in this module is drawn from simulated data, made for teaching. The reading rules apply to real trial figures.</p>\n'
            f'</div>\n<ul class="toc">{tocs}</ul>\n')
    foot = ('<p class="fnote" style="margin-top:48px">Educational reference for trialistmd.com. Charts use simulated data generated for this module; '
            'definitions and thresholds follow the cited guidelines and methods papers. Checked December 2026.</p>\n'
            f'<nav class="vnav">{ml(prev_, "p")}{ml(next_, "n")}</nav>\n</div>\n')
    js = '<script>' + BASE_JS + TOOLKIT_JS + tool_js + '\n})();\n</script>'
    return head + top + hero + body + foot + js + '</body></html>'


def part(pid, eyebrow, h2, *inner):
    return f'<section id="{pid}" class="part">\n  <p class="eyebrow">{E(eyebrow)}</p>\n  <h2>{E(h2)}</h2>\n  <div style="margin-top:14px"></div>' + ''.join(inner) + '</section>\n'


def h3(t):
    return f'<h3 style="margin-top:28px">{E(t)}</h3>'


def keyed(items):
    """Numbered reading guide matching the black numbered markers placed on a figure."""
    return '<ol class="keyed">' + ''.join(f'<li><b class="k">{i + 1}</b><b>{a}</b> {b}</li>' for i, (a, b) in enumerate(items)) + '</ol>'


def checklist(items):
    return '<ul class="chk">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'


def traps(items):
    return '<div class="callout caveat"><b>Common traps</b><ul style="margin:8px 0 0;padding-left:1.2rem">' + ''.join(f'<li style="margin-bottom:6px">{x}</li>' for x in items) + '</ul></div>'


def worked(title, paras):
    return f'<div class="qa"><p style="font-weight:600;margin-top:2px">{E(title)}</p>' + ''.join(f'<p>{p}</p>' for p in paras) + '</div>'


def figure(title, svg, note='', legend=None, sim=True):
    lg = ''
    if legend:
        lg = '<p class="legend">' + ''.join(f'<span><i style="background:{c}"></i>{E(n)}</span>' for c, n in legend) + '</p>'
    n = (SIM + ' ' if sim else '') + note
    return (f'<figure class="fig"><figcaption><span class="ft">{E(title)}</span>{lg}</figcaption><div class="scroll">{svg}</div>'
            + (f'<p class="fnote">{n}</p>' if n.strip() else '') + '</figure>')


C1, C2, C3, INK, MUT, RULE, WARN = 'var(--s1)', 'var(--s2)', 'var(--s3)', 'var(--ink)', 'var(--muted)', 'var(--rule)', 'var(--warn)'


def f1(v):
    return f'{v:.1f}'


# ------------------------------------------------------------------ axes
class Ax:
    def __init__(self, W=680, H=340, l=62, r=24, t=20, b=48, xlim=(0, 1), ylim=(0, 1), xlog=False, ylog=False):
        self.W, self.H, self.l, self.r, self.t, self.b = W, H, l, r, t, b
        self.xlim, self.ylim, self.xlog, self.ylog = xlim, ylim, xlog, ylog
        self.o = []
        self.pw, self.ph = W - l - r, H - t - b

    def X(self, v):
        a, b = self.xlim
        if self.xlog:
            return self.l + self.pw * (math.log10(v) - math.log10(a)) / (math.log10(b) - math.log10(a))
        return self.l + self.pw * (v - a) / (b - a)

    def Y(self, v):
        a, b = self.ylim
        if self.ylog:
            return self.t + self.ph - self.ph * (math.log10(v) - math.log10(a)) / (math.log10(b) - math.log10(a))
        return self.t + self.ph - self.ph * (v - a) / (b - a)

    def add(self, s):
        self.o.append(s)
        return self

    def axes(self, xticks=(), yticks=(), xfmt=lambda v: f'{v:g}', yfmt=lambda v: f'{v:g}', xlabel='', ylabel='', ygrid=True, xgrid=False, box=False):
        yb = self.t + self.ph
        for v in yticks:
            y = self.Y(v)
            if ygrid:
                self.o.append(f'<line class="grid" x1="{self.l}" x2="{self.l + self.pw}" y1="{f1(y)}" y2="{f1(y)}"/>')
            self.o.append(f'<text class="tick" x="{self.l - 8}" y="{f1(y + 4)}" text-anchor="end">{yfmt(v)}</text>')
        for v in xticks:
            x = self.X(v)
            if xgrid:
                self.o.append(f'<line class="grid" x1="{f1(x)}" x2="{f1(x)}" y1="{self.t}" y2="{yb}"/>')
            self.o.append(f'<line class="tickl" x1="{f1(x)}" x2="{f1(x)}" y1="{yb}" y2="{yb + 5}"/><text class="tick" x="{f1(x)}" y="{yb + 19}" text-anchor="middle">{xfmt(v)}</text>')
        self.o.append(f'<line class="axis" x1="{self.l}" x2="{self.l + self.pw}" y1="{yb}" y2="{yb}"/><line class="axis" x1="{self.l}" x2="{self.l}" y1="{self.t}" y2="{yb}"/>')
        if xlabel:
            self.o.append(f'<text class="axt" x="{self.l + self.pw / 2:.1f}" y="{yb + 36}" text-anchor="middle">{E(xlabel)}</text>')
        if ylabel:
            cy = self.t + self.ph / 2
            self.o.append(f'<text class="axt" transform="translate(14 {cy:.1f}) rotate(-90)" text-anchor="middle">{E(ylabel)}</text>')
        return self

    def path(self, xs, ys, color=C1, w=2.25, dash='', step=False, fill='none', op=1):
        pts = []
        for i, (x, y) in enumerate(zip(xs, ys)):
            X, Y = self.X(x), self.Y(y)
            if i == 0:
                pts.append(f'M{f1(X)},{f1(Y)}')
            elif step:
                pts.append(f'H{f1(X)}V{f1(Y)}')
            else:
                pts.append(f'L{f1(X)},{f1(Y)}')
        da = f' stroke-dasharray="{dash}"' if dash else ''
        self.o.append(f'<path d="{"".join(pts)}" fill="{fill}" stroke="{color}" stroke-width="{w}"{da} stroke-linejoin="round" opacity="{op}"/>')
        return self

    def area(self, xs, ylo, yhi, color=C1, op=0.18, step=False):
        up, dn = [], []
        for i, (x, y) in enumerate(zip(xs, yhi)):
            up.append(f'{"M" if i == 0 else "L"}{f1(self.X(x))},{f1(self.Y(y))}')
            if step and i + 1 < len(xs):
                up.append(f'L{f1(self.X(xs[i + 1]))},{f1(self.Y(y))}')
        for i in range(len(xs) - 1, -1, -1):
            if step and i + 1 < len(xs):
                dn.append(f'L{f1(self.X(xs[i + 1]))},{f1(self.Y(ylo[i]))}')
            dn.append(f'L{f1(self.X(xs[i]))},{f1(self.Y(ylo[i]))}')
        self.o.append(f'<path d="{"".join(up + dn)}Z" fill="{color}" opacity="{op}" stroke="none"/>')
        return self

    def hline(self, v, cls='thr', label='', anchor='end', dy=-5, color=None):
        y = self.Y(v)
        st = f' style="stroke:{color}"' if color else ''
        self.o.append(f'<line class="{cls}" x1="{self.l}" x2="{self.l + self.pw}" y1="{f1(y)}" y2="{f1(y)}"{st}/>')
        if label:
            x = self.l + self.pw - 4 if anchor == 'end' else self.l + 6
            self.o.append(f'<text class="lbl s" x="{f1(x)}" y="{f1(y + dy)}" text-anchor="{anchor}">{E(label)}</text>')
        return self

    def vline(self, v, cls='thr', label='', dy=12, color=None, y0=None, y1=None):
        x = self.X(v)
        st = f' style="stroke:{color}"' if color else ''
        a = self.t if y0 is None else self.Y(y0)
        b = self.t + self.ph if y1 is None else self.Y(y1)
        self.o.append(f'<line class="{cls}" x1="{f1(x)}" x2="{f1(x)}" y1="{f1(a)}" y2="{f1(b)}"{st}/>')
        if label:
            self.o.append(f'<text class="lbl s" x="{f1(x + 5)}" y="{f1(self.t + dy)}">{E(label)}</text>')
        return self

    def text(self, x, y, s, cls='lbl', anchor='start', color=None, data=True):
        X, Y = (self.X(x), self.Y(y)) if data else (x, y)
        st = f' style="fill:{color}"' if color else ''
        self.o.append(f'<text class="{cls}" x="{f1(X)}" y="{f1(Y)}" text-anchor="{anchor}"{st}>{E(s)}</text>')
        return self

    def mark(self, x, y, n, data=True, dx=0, dy=0):
        X, Y = (self.X(x), self.Y(y)) if data else (x, y)
        X, Y = X + dx, Y + dy
        self.o.append(f'<g class="mk"><circle cx="{f1(X)}" cy="{f1(Y)}" r="11"/><text x="{f1(X)}" y="{f1(Y + 4)}">{n}</text></g>')
        return self

    def dot(self, x, y, color=C1, r=3.5, tip='', shape='circle', open_=False):
        X, Y = self.X(x), self.Y(y)
        fill = 'var(--surface)' if open_ else color
        t = f' class="tipt" tabindex="0" data-tip="{E(tip)}"' if tip else ''
        if shape == 'tri':
            s = f'<path{t} d="M{f1(X)},{f1(Y - r - 1)} L{f1(X + r + 1)},{f1(Y + r)} L{f1(X - r - 1)},{f1(Y + r)} Z" fill="{fill}" stroke="{color}" stroke-width="1.5"/>'
        elif shape == 'sq':
            s = f'<rect{t} x="{f1(X - r)}" y="{f1(Y - r)}" width="{f1(2 * r)}" height="{f1(2 * r)}" fill="{fill}" stroke="{color}" stroke-width="1.5"/>'
        else:
            s = f'<circle{t} cx="{f1(X)}" cy="{f1(Y)}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="1.5"/>'
        self.o.append(s)
        return self

    def rect(self, x0, y0, x1, y1, color=C1, op=1, tip='', rx=2, stroke='none'):
        X0, X1 = sorted((self.X(x0), self.X(x1)))
        Y0, Y1 = sorted((self.Y(y0), self.Y(y1)))
        t = f' class="tipt" tabindex="0" data-tip="{E(tip)}"' if tip else ''
        self.o.append(f'<rect{t} x="{f1(X0)}" y="{f1(Y0)}" width="{f1(max(X1 - X0, 0.8))}" height="{f1(max(Y1 - Y0, 0.8))}" rx="{rx}" fill="{color}" opacity="{op}" stroke="{stroke}"/>')
        return self

    def legend(self, items, x=None, y=None, data=False):
        x = self.l + 10 if x is None else x
        y = self.t + 10 if y is None else y
        for i, (c, n, kind) in enumerate(items):
            yy = y + i * 18
            if kind == 'line':
                self.o.append(f'<line x1="{x}" x2="{x + 22}" y1="{yy}" y2="{yy}" stroke="{c}" stroke-width="2.5"/>')
            elif kind == 'dash':
                self.o.append(f'<line x1="{x}" x2="{x + 22}" y1="{yy}" y2="{yy}" stroke="{c}" stroke-width="2.2" stroke-dasharray="5 4"/>')
            else:
                self.o.append(f'<rect x="{x + 5}" y="{yy - 6}" width="12" height="12" rx="3" fill="{c}"/>')
            self.o.append(f'<text class="lbl" x="{x + 30}" y="{yy + 4}">{E(n)}</text>')
        return self

    def svg(self, title, extra_h=0):
        return (f'<svg class="chart" viewBox="0 0 {self.W} {self.H + extra_h}" role="img" aria-label="{E(title)}">' + ''.join(self.o) + '</svg>')


# ------------------------------------------------------------------ statistics on simulated data
def km_est(times, events):
    """Kaplan-Meier estimate with Greenwood 95% CI (log-log). Returns step arrays and censor times."""
    order = np.argsort(times, kind='stable')
    t, d = np.asarray(times)[order], np.asarray(events)[order]
    n = len(t)
    xs, ys, lo, hi = [0.0], [1.0], [1.0], [1.0]
    S, gw, at = 1.0, 0.0, n
    cens = []
    i = 0
    while i < n:
        tt = t[i]
        j = i
        dd = 0
        cc = 0
        while j < n and t[j] == tt:
            dd += d[j]
            cc += 1 - d[j]
            j += 1
        if dd > 0:
            S *= 1 - dd / at
            if at - dd > 0:
                gw += dd / (at * (at - dd))
            xs.append(float(tt))
            ys.append(S)
            if S > 0 and S < 1 and gw > 0:
                se = math.sqrt(gw) / abs(math.log(S))
                lo.append(S ** math.exp(1.96 * se))
                hi.append(S ** math.exp(-1.96 * se))
            else:
                lo.append(S)
                hi.append(S)
        if cc:
            cens += [(float(tt), S)] * cc
        at -= dd + cc
        i = j
    return xs, ys, lo, hi, cens


def at_risk(times, grid):
    t = np.asarray(times)
    return [int((t >= g).sum()) for g in grid]


def median_from(xs, ys):
    for x, y in zip(xs, ys):
        if y <= 0.5:
            return x
    return None


def surv_at(xs, ys, t):
    s = 1.0
    for x, y in zip(xs, ys):
        if x <= t:
            s = y
    return s


def km_panel(ax, arms, grid, risk_label='Number at risk'):
    """Draw KM curves for arms [(name, times, events, color)] and a number-at-risk table under the axes."""
    rows = []
    for name, tm, ev, c in arms:
        xs, ys, lo, hi, cens = km_est(tm, ev)
        xs2, ys2 = clip(xs, ys, min(float(max(tm)), ax.xlim[1]))
        ax.path(xs2, [100 * y for y in ys2], color=c, step=True)
        for (ct, cs) in [cc for cc in cens if cc[0] <= ax.xlim[1]]:
            X, Y = ax.X(ct), ax.Y(100 * cs)
            ax.add(f'<line class="cens" x1="{f1(X)}" x2="{f1(X)}" y1="{f1(Y - 4)}" y2="{f1(Y + 4)}" stroke="{c}"/>')
        rows.append((name, at_risk(tm, grid), c, xs, ys, lo, hi))
    yb = ax.t + ax.ph + 62
    ax.add(f'<text class="lbl b" x="8" y="{yb}">{E(risk_label)}</text>')
    for k, (name, nr, c, *_r) in enumerate(rows):
        y = yb + 18 * (k + 1)
        ax.add(f'<text class="lbl" x="8" y="{y}" style="fill:{c};font-weight:600">{E(name)}</text>')
        for g, v in zip(grid, nr):
            ax.add(f'<text class="tick" x="{f1(ax.X(g))}" y="{y}" text-anchor="middle">{v}</text>')
    return rows


def calc(cid, fields, out_id, note=''):
    """fields: (id, label, value, step) numeric inputs."""
    inner = ''.join(f'<div><label for="{i}">{E(l)}</label><input id="{i}" type="number" value="{v}" step="{s}"></div>' for i, l, v, s in fields)
    return (f'<div class="calc" id="{cid}">{inner}<div class="out" id="{out_id}" aria-live="polite"></div>'
            + (f'<p class="note" style="grid-column:1/-1;font-size:.86rem;color:var(--muted);margin:0">{note}</p>' if note else '') + '</div>')


def clip(xs, ys, xmax):
    """Step-curve points truncated at xmax, extended flat to xmax."""
    px, py = [], []
    for x, y in zip(xs, ys):
        if x > xmax:
            break
        px.append(x)
        py.append(y)
    return px + [xmax], py + [py[-1]]
