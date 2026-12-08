"""TrialistMD Design Library page generator. Mirrors Vol. 10 markup and CSS classes."""
import json, math, html, os
from scipy.stats import beta as _beta

HERE = os.path.dirname(__file__)
BASE_CSS = open(os.path.join(HERE, 'base.css')).read()
BASE_JS = open(os.path.join(HERE, 'base.js')).read()
E = lambda s: html.escape(html.unescape(str(s)), quote=True)

EXTRA_CSS = '''
.tool .out div{min-width:120px}
.tool .full{grid-column:1/-1}
.tool textarea{width:100%; font:inherit; font-family:var(--f-mono); font-size:.85rem; padding:7px 9px; border:1px solid var(--rule); border-radius:8px; background:var(--bg); color:var(--ink); min-height:40px}
.ttab{border-collapse:collapse; font-size:.84rem; font-variant-numeric:tabular-nums; margin-top:6px}
.ttab th,.ttab td{padding:5px 9px; border-bottom:1px solid var(--rule); text-align:center}
.ttab th{color:var(--muted); font-weight:600}
.ttab td.e{color:var(--s3); font-weight:600} .ttab td.d{color:var(--s2); font-weight:600} .ttab td.x{background:var(--warn-soft); color:var(--warn); font-weight:600}
.pill{display:inline-block; font-family:var(--f-mono); font-size:.72rem; padding:2px 7px; border-radius:999px; background:var(--accent-soft); color:var(--accent)}
.vnav{display:flex; justify-content:space-between; gap:12px; margin-top:56px; padding-top:16px; border-top:1px solid var(--rule); font-size:.9rem}
.vnav a{text-decoration:none}
'''

VOLS = {
 1: ('Phase 0 · Microdosing', 'vol-01.html'),
 2: ('First-in-human · SAD and MAD', 'vol-02.html'),
 3: ('Cardiac safety · QT/QTc', 'vol-03.html'),
 4: ('Clinical pharmacology · Impairment, DDI, food', 'vol-04.html'),
 5: ('Proof of concept · Phase IIa', 'vol-05.html'),
 6: ('Dose-ranging · Phase IIb', 'vol-06.html'),
 7: ('Adaptive designs', 'vol-07.html'),
 8: ('Platform trials', 'vol-08.html'),
 9: ('Pivotal Phase 3', 'vol-09.html'),
 10: ('Cardiovascular and safety-outcome trials', 'vol-10.html'),
 11: ('Phase 3b', 'vol-11.html'),
 12: ('Rare diseases', 'vol-12.html'),
 13: ('Paediatrics', 'vol-13.html'),
 14: ('Approval pathways', 'vol-14.html'),
 15: ('Post-marketing and pharmacovigilance', 'vol-15.html'),
 16: ('Topical drug development', 'vol-16.html'),
}
NVOL = 16
TEXT_ED = 'https://claude.ai/artifact/6rVNvBnhaBd5da1Qqy3j5B'

_ids = [0]
def uid(p='x'):
    _ids[0] += 1
    return f'{p}{_ids[0]}'

# ---------------------------------------------------------------- page
def page(vol, short, volno_line, h1, lede, legend, toc, body, tool_js='', ready=None):
    ready = ready or set()
    prev_ = vol - 1 if vol > 1 else None
    next_ = vol + 1 if vol < NVOL else None
    nav = '<a href="index.html">Library</a>'
    nav += f'<a href="{VOLS[vol][1]}" aria-current=page>Vol. {vol} · {E(short)}</a>'
    leg = ''.join(f'<span><i class="{c}"></i>{E(n)}</span>' for c, n in legend)
    tocs = ''.join(f'<li><a href="#{a}"><span class="n">{E(n)}</span><span class="t">{E(t)}</span><span class="d">{E(d)}</span></a></li>' for a, n, t, d in toc)
    def vlink(v, side):
        if v is None: return '<span></span>'
        lab = f'Vol. {v} · {E(VOLS[v][0])}'
        txt = f'← {lab}' if side == 'p' else f'{lab} →'
        return f'<a href="{VOLS[v][1]}">{txt}</a>' if v in ready else f'<span style="color:var(--muted)">{txt} · in preparation</span>'
    vnav = f'<nav class="vnav">{vlink(prev_, "p")}{vlink(next_, "n")}</nav>'
    head = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
            f'<meta name="claude:viewport-fit-sides" content="cover"><title>Vol. {vol} · {E(short)}</title>'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&family=Newsreader:opsz,wght@6..72,500;6..72,600&display=swap">'
            f'<style>{BASE_CSS}{EXTRA_CSS}</style></head><body>\n<div class="wrap">\n')
    top = f'<header class="topbar"><a class="brand" href="index.html">TrialistMD <span>Design Library · Non-oncology</span></a><nav class="topnav">{nav}</nav></header>\n'
    hero = (f'<div class="vhero">\n  <p class="volno">{E(volno_line)}</p>\n  <h1>{E(h1)}</h1>\n  <p class="lede">{lede}</p>\n'
            f'  <div class="legend" aria-label="Series colours used in this volume">{leg}</div>\n</div>\n<ul class="toc">{tocs}</ul>\n')
    foot = ('<p class="fnote" style="margin-top:48px">Educational reference for trialistmd.com. Figures are taken from the cited publications; '
            'derived values (ratios, fold-steps) are calculated from published numbers and labelled as such. Verify against primary sources before clinical '
            'or regulatory use. Data checked December 2026.</p>\n' + vnav + '\n</div>\n')
    js = '<script>' + BASE_JS + TOOLKIT_JS + tool_js + '\n})();\n</script>'
    return head + top + hero + body + foot + js + '</body></html>'

# ---------------------------------------------------------------- shared JS math
TOOLKIT_JS = r'''
  // shared math toolkit
  function zq(p){ var a=[-39.6968302866538,220.946098424521,-275.928510446969,138.357751867269,-30.6647980661472,2.50662827745924],b=[-54.4760987982241,161.585836858041,-155.698979859887,66.8013118877197,-13.2806815528857],c=[-0.00778489400243029,-0.322396458041136,-2.40075827716184,-2.54973253934373,4.37466414146497,2.93816398269878],dd=[0.00778469570904146,0.32246712907004,2.445134137143,3.75440866190742],q,r;
    if(p<0.02425){q=Math.sqrt(-2*Math.log(p));return (((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5])/((((dd[0]*q+dd[1])*q+dd[2])*q+dd[3])*q+1);}
    if(p>1-0.02425){q=Math.sqrt(-2*Math.log(1-p));return -(((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5])/((((dd[0]*q+dd[1])*q+dd[2])*q+dd[3])*q+1);}
    q=p-0.5;r=q*q;return (((((a[0]*r+a[1])*r+a[2])*r+a[3])*r+a[4])*r+a[5])*q/(((((b[0]*r+b[1])*r+b[2])*r+b[3])*r+b[4])*r+1); }
  function Phi(x){ var zz=Math.abs(x)/Math.SQRT2,t=1/(1+0.5*zz); var r=t*Math.exp(-zz*zz-1.26551223+t*(1.00002368+t*(0.37409196+t*(0.09678418+t*(-0.18628806+t*(0.27886807+t*(-1.13520398+t*(1.48851587+t*(-0.82215223+t*0.17087277)))))))));return x>=0?1-r/2:r/2; }
  function lgam(x){ var c=[76.18009172947146,-86.50532032941677,24.01409824083091,-1.231739572450155,0.1208650973866179e-2,-0.5395239384953e-5],y=x,tmp=x+5.5,s=1.000000000190015; tmp-=(x+0.5)*Math.log(tmp); for(var j=0;j<6;j++){y++;s+=c[j]/y;} return -tmp+Math.log(2.5066282746310005*s/x); }
  function lchoose(n,k){ return lgam(n+1)-lgam(k+1)-lgam(n-k+1); }
  function dbinom(k,n,p){ if(k<0||k>n) return 0; if(p<=0) return k===0?1:0; if(p>=1) return k===n?1:0; return Math.exp(lchoose(n,k)+k*Math.log(p)+(n-k)*Math.log(1-p)); }
  function pbinom(k,n,p){ var s=0; for(var i=0;i<=k&&i<=n;i++) s+=dbinom(i,n,p); return Math.min(1,s); }  // P(X<=k)
  function betacf(a,b,x){ var m,qab=a+b,qap=a+1,qam=a-1,c=1,d=1-qab*x/qap,h,aa,del; if(Math.abs(d)<1e-30)d=1e-30; d=1/d; h=d;
    for(m=1;m<=200;m++){ var m2=2*m; aa=m*(b-m)*x/((qam+m2)*(a+m2)); d=1+aa*d; if(Math.abs(d)<1e-30)d=1e-30; c=1+aa/c; if(Math.abs(c)<1e-30)c=1e-30; d=1/d; h*=d*c;
      aa=-(a+m)*(qab+m)*x/((a+m2)*(qap+m2)); d=1+aa*d; if(Math.abs(d)<1e-30)d=1e-30; c=1+aa/c; if(Math.abs(c)<1e-30)c=1e-30; d=1/d; del=d*c; h*=del; if(Math.abs(del-1)<3e-12) break; } return h; }
  function pbeta(x,a,b){ if(x<=0) return 0; if(x>=1) return 1; var bt=Math.exp(lgam(a+b)-lgam(a)-lgam(b)+a*Math.log(x)+b*Math.log(1-x)); return x<(a+1)/(a+b+2)? bt*betacf(a,b,x)/a : 1-bt*betacf(b,a,1-x)/b; }
  function qbeta(p,a,b){ var lo=0,hi=1; for(var i=0;i<80;i++){ var m=(lo+hi)/2; if(pbeta(m,a,b)<p) lo=m; else hi=m; } return (lo+hi)/2; }
  function cp(x,n,conf){ var al=1-(conf||0.95); return [x===0?0:qbeta(al/2,x,n-x+1), x===n?1:qbeta(1-al/2,x+1,n-x)]; }
  function rng(seed){ var s=seed>>>0||1; return function(){ s^=s<<13; s>>>=0; s^=s>>>17; s^=s<<5; s>>>=0; return s/4294967296; }; }
  function rnorm(u){ var a=u(),b=u(); return Math.sqrt(-2*Math.log(a+1e-300))*Math.cos(2*Math.PI*b); }
  function rgamma(k,u){ if(k<1){ return rgamma(k+1,u)*Math.pow(u(),1/k); } var d=k-1/3,c=1/Math.sqrt(9*d); for(;;){ var x=rnorm(u),v=1+c*x; if(v<=0) continue; v=v*v*v; var w=u(); if(w<1-0.0331*x*x*x*x) return d*v; if(Math.log(w)<0.5*x*x+d*(1-v+Math.log(v))) return d*v; } }
  function rbeta(a,b,u){ var x=rgamma(a,u),y=rgamma(b,u); return x/(x+y); }
  function f(x,n){ return Number(x).toFixed(n); }
  function fi(x){ return Math.round(x).toLocaleString('en-US'); }
  function pct(x,n){ return (x*100).toFixed(n===undefined?1:n)+'%'; }
  function $(id){ return document.getElementById(id); }
  function num(id){ return parseFloat($(id).value); }
  function bindTool(id, run){ var el=$(id); if(!el) return; el.addEventListener('input', run); el.addEventListener('change', run); run(); }
'''

# ---------------------------------------------------------------- small blocks
def glance(items):
    return '<div class="glance">' + ''.join(f'<div><div class="k">{E(k)}</div><div class="v">{v}</div><div class="s">{s}</div></div>' for k, v, s in items) + '</div>'

def facts(rows):
    return '<table class="facts">' + ''.join(f'<tr><th>{E(k)}</th><td>{v}</td></tr>' for k, v in rows) + '</table>'

def dtable(head, rows, cls='dt', summary='Data table', details=True):
    t = f'<div class="scroll"><table class="{cls}"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>' + \
        ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table></div>'
    return f'<details class="dtw"><summary>{summary}</summary>{t}</details>' if details else t

def table(head, rows, cls='dt cmp'):
    return dtable(head, rows, cls=cls, details=False)

def mxtable(head, rows):
    """rows: cells; a cell starting with '!' is shaded (moved from default)."""
    body = ''
    for r in rows:
        body += '<tr>' + ''.join((f'<td class="on">{c[1:]}</td>' if isinstance(c, str) and c.startswith('!') else f'<td>{c}</td>') for c in r) + '</tr>'
    return '<div class="scroll"><table class="dt mx"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + f'</tr></thead><tbody>{body}</tbody></table></div>'

def levers(name, intro, rows):
    return (f'\n  <h3>Design variability · the levers {E(name)} pulled</h3>\n  <div class="col"><p>{intro}</p></div>\n'
            + table(['Design lever', f'What {E(name)} chose', 'The alternative', 'Consequence'], rows, cls='dt lev'))

def proscons(pros, cons, ptitle='Strengths of this variant', ctitle='Weaknesses of this variant'):
    return ('<div class="pc"><div class="pro"><p class="pch">' + ptitle + '</p><ul>' + ''.join(f'<li>{x}</li>' for x in pros) + '</ul></div>'
            '<div class="con"><p class="pch">' + ctitle + '</p><ul>' + ''.join(f'<li>{x}</li>' for x in cons) + '</ul></div></div>')

def callout(text, caveat=False):
    return f'<div class="callout{" caveat" if caveat else ""}">{text}</div>'

def steplist(items, alt=False):
    return f'<ol class="steplist{" alt" if alt else ""}">' + ''.join(f'<li><b>{a}</b> {b}</li>' for a, b in items) + '</ol>'

def col(*paras):
    raw = ('<div', '<ul', '<ol', '<p', '<table', '<figure', '<details', '<span class="formula')
    return '<div class="col">' + ''.join(p if p.startswith(raw) and not p.startswith('<p>') or p.startswith('<p ') else (p if p.startswith('<p>') else f'<p>{p}</p>') for p in paras) + '</div>'

def refs(items):
    return '<h3>Key references</h3><ol class="refs">' + ''.join(f'<li>{x}</li>' for x in items) + '</ol>'

def fig(title, svg, note='', legend=None, cls='fig'):
    lg = ''
    if legend:
        lg = '<p class="legend">' + ''.join(f'<span><i class="{c}"></i>{E(n)}</span>' for c, n in legend) + '</p>'
    return (f'<figure class="{cls}"><figcaption><span class="ft">{E(title)}</span>{lg}</figcaption><div class="scroll">{svg}</div>'
            + (f'<p class="fnote">{note}</p>' if note else '') + '</figure>')

# ---------------------------------------------------------------- schematic
def _tw(s, size=13):
    return len(s) * (7.0 if size >= 13 else 6.4)

def schem(title, rows, aria=None, note=''):
    """rows: list of lists of boxes. box = dict(l=[bold, normal, small...], c='key'|'a1'|'a2'|'a3'|'end'|'note'|'', w=None)
    or a dict row {'boxes':[...], 'label':'text on arrows'}"""
    W = 720; gap = 18; y = 12; out = []; prev = None; vgap = 34
    rects = []
    for ri, row in enumerate(rows):
        lab = None
        if isinstance(row, dict):
            lab = row.get('label'); row = row['boxes']
        n = len(row)
        avail = (W - 24 - (n - 1) * gap) / n
        widths = []
        for b in row:
            need = max(_tw(t, 13 if i < 2 else 11.5) for i, t in enumerate(b['l'])) + 26
            widths.append(min(avail, max(need, b.get('w', 0), 120 if n > 1 else 220)))
        wrapped = []
        for b, w in zip(row, widths):
            out_lines = []
            for i, t in enumerate(b['l']):
                cls = 'b' if i == 0 else ('n' if i == 1 else 's')
                cw = 7.0 if i < 2 else 6.4
                maxc = max(8, int((w - 18) / cw))
                words = t.split(' '); cur = ''
                for wd in words:
                    if cur and len(cur) + 1 + len(wd) > maxc:
                        out_lines.append((cls, cur)); cur = wd
                    else:
                        cur = (cur + ' ' + wd) if cur else wd
                if cur: out_lines.append((cls, cur))
            wrapped.append(out_lines)
        nlines = max(len(x) for x in wrapped)
        hgt = 18 + 16 * nlines
        tot = sum(widths) + (n - 1) * gap
        x = (W - tot) / 2
        boxes = []
        for b, w, wl in zip(row, widths, wrapped):
            cx = x + w / 2
            out.append(f'<rect class="sb {b.get("c", "")}" x="{x:.1f}" y="{y}" width="{w:.1f}" height="{hgt}" rx="8"/>')
            ty = y + 20.5 + (nlines - len(wl)) * 8
            for cls, t in wl:
                c2 = 'st b' if cls == 'b' else ('st' if cls == 'n' else 'st s')
                out.append(f'<text class="{c2}" x="{cx:.1f}" y="{ty:.1f}">{E(t)}</text>')
                ty += 16
            boxes.append((x, y, w, hgt))
            x += w + gap
        if prev:
            out.append(_connect(prev, boxes, lab))
        prev = boxes
        y += hgt + vgap
    H = y - vgap + 12
    svg = (f'<svg class="schem" viewBox="0 0 {W} {H}" role="img" aria-label="{E(aria or title)}"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" '
           'markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="ahp"/></marker></defs>' + ''.join(out) + '</svg>')
    return fig(title, svg, note, cls='fig schemfig')

def _connect(up, dn, lab):
    o = []
    if len(up) == len(dn):
        for (x1, y1, w1, h1), (x2, y2, w2, h2) in zip(up, dn):
            a, b = x1 + w1 / 2, x2 + w2 / 2
            if abs(a - b) < 2:
                o.append(f'<path class="sa" d="M{a:.1f},{y1 + h1} L{b:.1f},{y2}" marker-end="url(#ah)"/>')
            else:
                my = (y1 + h1 + y2) / 2
                o.append(f'<path class="sa" d="M{a:.1f},{y1 + h1} L{a:.1f},{my:.1f} L{b:.1f},{my:.1f} L{b:.1f},{y2}" marker-end="url(#ah)"/>')
    elif len(up) == 1:
        x1, y1, w1, h1 = up[0]
        n = len(dn)
        for i, (x2, y2, w2, h2) in enumerate(dn):
            sx = x1 + w1 * (0.2 + 0.6 * (i + 0.5) / n) if n > 1 else x1 + w1 / 2
            o.append(f'<path class="sa" d="M{sx:.1f},{y1 + h1} L{x2 + w2 / 2:.1f},{y2}" marker-end="url(#ah)"/>')
    else:
        by = (up[0][1] + up[0][3] + dn[0][1]) / 2
        xs = [x + w / 2 for x, y, w, h in up] + [x + w / 2 for x, y, w, h in dn]
        for x, y, w, h in up:
            o.append(f'<path class="sa" d="M{x + w / 2:.1f},{y + h} L{x + w / 2:.1f},{by:.1f}"/>')
        o.append(f'<path class="sa" d="M{min(xs):.1f},{by:.1f} L{max(xs):.1f},{by:.1f}"/>')
        for x, y, w, h in dn:
            o.append(f'<path class="sa" d="M{x + w / 2:.1f},{by:.1f} L{x + w / 2:.1f},{y}" marker-end="url(#ah)"/>')
    if lab:
        x1, y1, w1, h1 = up[-1]
        o.append(f'<text class="st s" x="{x1 + w1 / 2 + 8:.1f}" y="{y1 + h1 + 21:.1f}" style="text-anchor:start">{E(lab)}</text>')
    return ''.join(o)

def B(*lines, c='', w=0):
    import html as _h
    return dict(l=[_h.unescape(x) if isinstance(x, str) else x for x in lines], c=c, w=w)

# ---------------------------------------------------------------- KM (modeled)
def _solve_cure(m, t1, s1):
    # S(t)=pi+(1-pi)exp(-lam t), S(m)=0.5, S(t1)=s1
    if t1 is None:
        return 0.0, math.log(2) / m
    lo, hi = 0.0, min(s1, 0.5) - 1e-6
    def g(pi):
        lam = -math.log((0.5 - pi) / (1 - pi)) / m
        return pi + (1 - pi) * math.exp(-lam * t1) - s1
    if g(0) >= 0:  # exponential already at/above landmark -> use exponential fit through landmark only if needed
        return 0.0, math.log(2) / m
    for _ in range(100):
        mid = (lo + hi) / 2
        if g(mid) < 0: lo = mid
        else: hi = mid
    pi = (lo + hi) / 2
    return pi, -math.log((0.5 - pi) / (1 - pi)) / m

def km(title, xmax, series, xlabel='Months since randomization', note='', ylabel='', xticks=None):
    """series: list of dict(name, slot, median, land=(t,S) or None, endlab='')"""
    x0, pw, T, ph = 52, 478, 18, 268
    W, H = 680, 330
    o = []
    for k in range(5):
        yy = T + ph - ph * k / 4
        o.append(f'<line class="grid" x1="{x0}" x2="{x0 + pw}" y1="{yy:.1f}" y2="{yy:.1f}"/><text class="tick" x="44" y="{yy + 4:.1f}" text-anchor="end">{25 * k}%</text>')
    xticks = xticks or [round(xmax * i / 5, 1) for i in range(6)]
    for xt in xticks:
        xx = x0 + pw * xt / xmax
        o.append(f'<line class="tickl" x1="{xx:.1f}" x2="{xx:.1f}" y1="{T + ph}" y2="{T + ph + 5}"/><text class="tick" x="{xx:.1f}" y="{T + ph + 19}" text-anchor="middle">{xt:g}</text>')
    o.append(f'<text class="axt" x="{x0 + pw / 2}" y="{H - 4}" text-anchor="middle">{E(xlabel)}</text>')
    data = []
    ends = []
    for s in series:
        if 'curve' in s:
            fn = s['curve']
        else:
            pi, lam = _solve_cure(s['median'], *(s.get('land') or (None, None)))
            fn = (lambda pi, lam: (lambda t: pi + (1 - pi) * math.exp(-lam * t)))(pi, lam)
        v = [round(100 * fn(xmax * i / 120), 1) for i in range(121)]
        data.append(dict(name=s['name'], slot=s['slot'], v=v))
        pts = ' '.join(('M' if i == 0 else 'L') + f'{x0 + pw * i / 120:.1f},{T + ph - ph * v[i] / 100:.1f}' for i in range(121))
        o.append(f'<path class="kmline s{s["slot"]}" d="{pts}"/>')
        if s.get('median') and s['median'] <= xmax and not s.get('nomed'):
            mx = x0 + pw * s['median'] / xmax; my = T + ph / 2
            o.append(f'<line class="mguide s{s["slot"]}" x1="{mx:.1f}" x2="{mx:.1f}" y1="{my}" y2="{T + ph}"/><circle class="mdot s{s["slot"]}" cx="{mx:.1f}" cy="{my}" r="4"/>')
        ends.append([T + ph - ph * v[-1] / 100, s])
    # median labels staggered
    for i, s in enumerate(series):
        if s.get('median') and s['median'] <= xmax and not s.get('nomed'):
            mx = x0 + pw * s['median'] / xmax
            o.append(f'<text class="mlab" text-anchor="start" x="{mx + 4:.1f}" y="{T + ph - 8 - 13 * i}">{s["median"]:g} mo</text>')
    ends.sort(key=lambda e: e[0])
    for i in range(1, len(ends)):
        if ends[i][0] - ends[i - 1][0] < 30: ends[i][0] = ends[i - 1][0] + 30
    for yy, s in ends:
        ry = T + ph - ph * data[[d['name'] for d in data].index(s['name'])]['v'][-1] / 100
        o.append(f'<path class="leader" d="M{x0 + pw + 3},{ry:.1f} L{x0 + pw + 12},{yy:.1f}"/><circle class="mdot s{s["slot"]}" cx="{x0 + pw}" cy="{ry:.1f}" r="3.5"/>'
                 f'<text class="dl" x="{x0 + pw + 16}" y="{yy - 2:.1f}">{E(s["name"])}</text><text class="dls" x="{x0 + pw + 16}" y="{yy + 12:.1f}">{E(s.get("endlab", ""))}</text>')
    o.append(f'<g class="hover"><line class="xh" x1="0" x2="0" y1="{T}" y2="{T + ph}"/></g>')
    dk = json.dumps(dict(x0=x0, pw=pw, T=T, ph=ph, xmax=xmax, series=data))
    svg = f'<svg class="chart km" id="{uid("km")}" data-km=\'{dk}\' viewBox="0 0 {W} {H}" role="img" aria-label="{E(title)}">' + ''.join(o) + '</svg>'
    base = ('Modeled curve, not digitized trial data: each line is a smooth survival function fitted to the published median '
            '(and, where given, a landmark rate using a cure-fraction model). It reproduces those anchor points; the shape between them is approximate. Hover for month-by-month values.')
    return fig(title, svg, base + (' ' + note if note else ''))

# ---------------------------------------------------------------- forest (log HR or linear)
def forest(title, rows, left='Favours experimental', right='Favours control', log=True, lo=0.2, hi=2.0, ref=1.0, note='', fmt='{:.2f}', ticks=None, axlab='Hazard ratio (log scale)', marks=None, esthead='Estimate (95% CI)'):
    """rows: (label, sublabel, est, lo, hi, slot) ; slot 1..3"""
    W = 680; xL, xR = 250, 560; top = 34; rh = 34
    def _vlen(r):
        _, _, est, l, h, _ = r
        v = (fmt.format(est) if est is not None else 'range')
        if l is not None: v += f' ({fmt.format(l)} to {fmt.format(h)})' if min(l, h) < 0 else f' ({fmt.format(l)}–{fmt.format(h)})'
        elif h is not None: v += f' (upper {fmt.format(h)})'
        return len(v)
    xR = min(560, max(440, int(W - 8 - 8.4 * max(_vlen(r) for r in rows) - 14)))
    H = top + rh * len(rows) + 46
    def X(v):
        if log: return xL + (xR - xL) * (math.log(v) - math.log(lo)) / (math.log(hi) - math.log(lo))
        return xL + (xR - xL) * (v - lo) / (hi - lo)
    o = [f'<text class="axt" x="{xL}" y="16">{E(axlab)}</text><text class="axt" x="{W - 8}" y="16" text-anchor="end">{E(esthead)}</text>']
    ticks = ticks or ([0.25, 0.5, 1, 2] if log else [lo + (hi - lo) * i / 4 for i in range(5)])
    yb = top + rh * len(rows)
    for t in ticks:
        if t < lo or t > hi: continue
        cls = 'ref' if (ref is not None and abs(t - ref) < 1e-9) else 'grid'
        o.append(f'<line class="{cls}" x1="{X(t):.1f}" x2="{X(t):.1f}" y1="{top - 6}" y2="{yb}"/><text class="tick" x="{X(t):.1f}" y="{yb + 16}" text-anchor="middle">{t:g}</text>')
    if ref is not None and ref not in ticks:
        o.append(f'<line class="ref" x1="{X(ref):.1f}" x2="{X(ref):.1f}" y1="{top - 6}" y2="{yb}"/>')
    if ref is not None:
        o.append(f'<text class="tick" x="{X(ref) - 8:.1f}" y="{yb + 34}" text-anchor="end">← {E(left)}</text><text class="tick" x="{X(ref) + 8:.1f}" y="{yb + 34}">{E(right)} →</text>')
    for mv, ml in (marks or []):
        o.append(f'<line x1="{X(mv):.1f}" x2="{X(mv):.1f}" y1="{top - 6}" y2="{yb}" style="stroke:var(--s2);stroke-width:1.5;stroke-dasharray:5 3"/><text class="tick" x="{X(mv) + 4:.1f}" y="{top - 10}" style="fill:var(--s2)">{E(ml)}</text>')
    for i, (lab, sub, est, l, h, slot) in enumerate(rows):
        y = top + i * rh
        if i % 2 == 0: o.append(f'<rect class="band" x="0" y="{y}" width="{W}" height="{rh}"/>')
        o.append(f'<text class="rl" x="8" y="{y + 15}">{E(lab)}</text><text class="rls" x="8" y="{y + 29}">{E(sub)}</text>')
        cy = y + rh / 2
        tip = f'{lab}: ' + (fmt.format(est) if est is not None else 'range') + (f' ({fmt.format(l)}{" to " if min(l, h) < 0 else "–"}{fmt.format(h)})' if l is not None else '')
        g = f'<g class="tipt" tabindex="0" data-tip="{E(tip)}">'
        if l is not None:
            g += f'<line class="ci s{slot}" x1="{X(max(l, lo)):.1f}" x2="{X(min(h, hi)):.1f}" y1="{cy}" y2="{cy}"/>'
        elif h is not None and est is not None:
            g += f'<line class="ci s{slot}" x1="{X(est):.1f}" x2="{X(min(h, hi)):.1f}" y1="{cy}" y2="{cy}" style="stroke-dasharray:4 2"/>'
        if est is not None:
            g += f'<rect class="pt s{slot}" x="{X(est) - 6:.1f}" y="{cy - 6}" width="12" height="12" rx="2"/>'
        g += '</g>'
        o.append(g)
        val = (fmt.format(est) if est is not None else 'range') + (f' ({fmt.format(l)}{" to " if min(l, h) < 0 else "–"}{fmt.format(h)})' if l is not None else '')
        if l is None and h is not None: val += f' (upper {fmt.format(h)})'
        o.append(f'<text class="rv" x="{W - 8}" y="{cy + 4}" text-anchor="end">{val}</text>')
    svg = f'<svg class="chart forest" viewBox="0 0 {W} {H}" role="img" aria-label="{E(title)}">' + ''.join(o) + '</svg>'
    return fig(title, svg, note)

# ---------------------------------------------------------------- bars
def bars(title, groups, xmax=100, unit='%', note='', legend=None, step=None, label_w=200):
    """groups: list of (group_label, [ (name, value, slot, solid_or_None, tip_extra) ])
    if group_label is None, bars are standalone rows labelled by name at left."""
    W = 680; x0 = label_w; pw = 410; o = []; y = 26 if legend else 10
    if legend:
        lx = x0
        for c, n in legend:
            o.append(f'<rect class="sw {c}" x="{lx}" y="6" width="12" height="12" rx="3"/><text class="tick" x="{lx + 18}" y="16">{E(n)}</text>')
            lx += 34 + len(n) * 7.0
    rows = []
    for g, items in groups:
        if g is not None:
            rows.append(('g', g));
        for it in items: rows.append(('b', it, g is not None))
    H = y + sum(30 if r[0] == 'g' else 22 for r in rows) + 8 + 30
    ytop = y
    step = step or (25 if xmax == 100 else None)
    if step is None:
        step = xmax / 4
    t = 0
    yb = H - 30
    while t <= xmax + 1e-9:
        xx = x0 + pw * t / xmax
        o.append(f'<line class="grid" x1="{xx:.1f}" x2="{xx:.1f}" y1="{ytop}" y2="{yb}"/><text class="tick" x="{xx:.1f}" y="{yb + 16}" text-anchor="middle">{t:g}{unit}</text>')
        t += step
    for r in rows:
        if r[0] == 'g':
            o.append(f'<text class="rl" x="8" y="{y + 20}">{E(r[1])}</text>'); y += 30; continue
        (name, val, slot, solid, extra), grouped = r[1], r[2]
        w = pw * min(val, xmax) / xmax
        tip = f'{name}: {val:g}{unit}' + (f'; {extra}' if extra else '')
        g = f'<g class="tipt" tabindex="0" data-tip="{E(tip)}">'
        if solid is not None:
            g += f'<rect class="bar s{slot} lite" x="{x0}" y="{y + 2}" width="{w:.1f}" height="18" rx="3"/><rect class="bar s{slot}" x="{x0}" y="{y + 2}" width="{pw * min(solid, xmax) / xmax:.1f}" height="18" rx="3"/>'
        else:
            g += f'<rect class="bar s{slot}" x="{x0}" y="{y + 2}" width="{w:.1f}" height="18" rx="3"/>'
        o.append(g + '</g>')
        o.append(f'<text class="tick" x="{x0 - 8}" y="{y + 15}" text-anchor="end">{E(name)}</text><text class="bv" x="{x0 + w + 6:.1f}" y="{y + 15}">{val:g}{unit}</text>')
        y += 22
    svg = f'<svg class="chart bars" viewBox="0 0 {W} {H}" role="img" aria-label="{E(title)}">' + ''.join(o) + '</svg>'
    return fig(title, svg, note)

# ---------------------------------------------------------------- response rate with exact CI (linear forest)
def cp(x, n, conf=0.95):
    a = 1 - conf
    lo = 0.0 if x == 0 else _beta.ppf(a / 2, x, n - x + 1)
    hi = 1.0 if x == n else _beta.ppf(1 - a / 2, x + 1, n - x)
    return lo, hi

def orr_plot(title, rows, note='', ref=None, reflab=None):
    """rows: (label, sublabel, x, n, slot) -> ORR % with Clopper-Pearson 95% CI"""
    fr = []
    for lab, sub, x, n, slot in rows:
        lo, hi = cp(x, n)
        fr.append((lab, f'{sub} · {x}/{n}' if sub else f'{x}/{n}', 100 * x / n, 100 * lo, 100 * hi, slot))
    note = (note + ' ' if note else '') + 'Squares are observed response rates; lines are exact (Clopper–Pearson) 95% confidence intervals computed from the published counts.'
    return forest(title, fr, log=False, lo=0, hi=100, ref=ref, left=reflab or '', right='', note=note, fmt='{:.0f}%' if False else '{:.0f}', ticks=[0, 25, 50, 75, 100], axlab='Objective response rate, % (exact 95% CI)')

# ---------------------------------------------------------------- dose ladder (phase I)
def ladder(title, levels, note='', unit=''):
    """levels: list (label, n, dlt, sub) bottom->top displayed top = highest dose"""
    W = 680; rh = 34; top = 30; o = []
    H = top + rh * len(levels) + 20
    o.append('<rect class="sw s1" x="200" y="6" width="12" height="12" rx="3"/><text class="tick" x="218" y="16">Patient, no DLT</text>'
             '<rect class="sw s2" x="330" y="6" width="12" height="12" rx="3"/><text class="tick" x="348" y="16">Patient with DLT</text>')
    for i, (lab, n, d, sub) in enumerate(reversed(levels)):
        y = top + i * rh
        if i % 2 == 0: o.append(f'<rect class="band" x="0" y="{y}" width="{W}" height="{rh}"/>')
        o.append(f'<text class="rl" x="8" y="{y + 15}">{E(lab)}</text><text class="rls" x="8" y="{y + 29}">{E(sub)}</text>')
        for k in range(n):
            cls = 's2' if k < d else 's1'
            x = 200 + k * 17
            if x > 640: break
            o.append(f'<rect class="bar {cls}" x="{x}" y="{y + 9}" width="13" height="16" rx="2"><title>{"DLT" if k < d else "no DLT"}</title></rect>')
        o.append(f'<text class="bv" x="{min(200 + n * 17 + 6, 652)}" y="{y + 22}">{d}/{n}</text>')
    svg = f'<svg class="chart bars" viewBox="0 0 {W} {H}" role="img" aria-label="{E(title)}">' + ''.join(o) + '</svg>'
    return fig(title, svg, note)

# ---------------------------------------------------------------- funnel (screening)
def funnel(title, stages, note='', slot=1):
    """stages: (label, n, sub)"""
    mx = max(s[1] for s in stages)
    g = [(None, [(lab + (f' · {sub}' if sub else ''), n, slot, None, '') for lab, n, sub in stages])]
    W = 680; x0 = 250; pw = 360; y = 10; o = []
    for lab, n, sub in stages:
        w = pw * n / mx
        o.append(f'<g class="tipt" tabindex="0" data-tip="{E(lab)}: {n:,}"><rect class="bar s{slot}" x="{x0 + (pw - w) / 2:.1f}" y="{y}" width="{max(w, 2):.1f}" height="26" rx="3"/></g>')
        o.append(f'<text class="rl" x="8" y="{y + 13}">{E(lab)}</text><text class="rls" x="8" y="{y + 26}">{E(sub)}</text><text class="bv" x="{x0 + (pw + w) / 2 + 6:.1f}" y="{y + 18}">{n:,}</text>')
        y += 38
    svg = f'<svg class="chart bars" viewBox="0 0 {W} {y + 4}" role="img" aria-label="{E(title)}">' + ''.join(o) + '</svg>'
    return fig(title, svg, note)

# ---------------------------------------------------------------- chapter assembly
def chapter(anchor, chn, tag, h2, cite, glance_items, schematic, fact_rows, efficacy, safety, lessons, caveat, lev, pc, ref_items, extra='', heff='Efficacy', hsaf='Safety', timeline=''):
    return (f'\n<section class="chapter" id="{anchor}">\n  <div class="strip"><span class="chn">CHAPTER {chn}</span><span class="tag">{E(tag)}</span></div>\n'
            f'  <h2>{E(h2)}</h2>\n  <p class="cite">{cite}</p>\n  {glance(glance_items)}\n  <h3>Trial schematic</h3>\n  {schematic}\n' + (f'  <h3>Study design and timeline</h3>\n  {timeline}\n' if timeline else '') +
            f'  <h3>Fact sheet</h3>\n  {facts(fact_rows)}\n  <h3>{heff}</h3>{efficacy}\n  <h3>{hsaf}</h3>{safety}\n'
            f'  <h3>Design lessons</h3>\n  <div class="col">\n' + ''.join(f'<p><b>{a}</b> {b}</p>' for a, b in lessons) +
            f'\n<div class="callout caveat"><b>Caveat · {caveat[0]}</b> {caveat[1]}</div></div>\n  {extra}{lev}\n  {pc}\n  {refs(ref_items)}\n</section>\n')


# ---------------------------------------------------------------- gantt timeline
def gantt(title, rows, xmin, xmax, ticks, note='', label_w=230):
    """rows: (label, sub, start, end, slot, text) ; slot 1..3 or 'n' (neutral); end==start -> point marker"""
    W = 680; x0 = label_w; pw = W - x0 - 14; top = 10; rh = 32
    H = top + rh * len(rows) + 30
    X = lambda v: x0 + pw * (v - xmin) / (xmax - xmin)
    o = []
    for v, lab in ticks:
        o.append(f'<line class="grid" x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{top}" y2="{top + rh * len(rows)}"/><text class="tick" x="{X(v):.1f}" y="{top + rh * len(rows) + 16}" text-anchor="middle">{E(lab)}</text>')
    for i, (lab, sub, a, b, slot, txt) in enumerate(rows):
        y = top + i * rh
        if i % 2 == 0: o.append(f'<rect class="band" x="0" y="{y}" width="{W}" height="{rh}"/>')
        o.append(f'<text class="rl" x="8" y="{y + 14}">{E(lab)}</text><text class="rls" x="8" y="{y + 27}">{E(sub)}</text>')
        tip = f'{lab}: {txt}'
        if b - a < (xmax - xmin) * 0.006:
            o.append(f'<g class="tipt" tabindex="0" data-tip="{E(tip)}"><rect class="bar s{slot}" x="{X(a) - 4:.1f}" y="{y + 8}" width="8" height="16" rx="2"/></g>')
            tx = X(a) + 8
        else:
            o.append(f'<g class="tipt" tabindex="0" data-tip="{E(tip)}"><rect class="bar s{slot}" x="{X(a):.1f}" y="{y + 8}" width="{max(X(b) - X(a), 4):.1f}" height="16" rx="3"/></g>')
            tx = X(b) + 6
        anchor = 'start'; sty = ''
        tw = len(txt) * 7.2
        if tx + tw > W - 4:
            if X(b) - X(a) > tw + 14: tx = X(a) + 7; sty = ' style="fill:#fff"'
            else: tx = X(a) - 6; anchor = 'end'
        o.append(f'<text class="bv" x="{tx:.1f}" y="{y + 21}" text-anchor="{anchor}"{sty}>{E(txt)}</text>')
    svg = f'<svg class="chart bars" viewBox="0 0 {W} {H}" role="img" aria-label="{E(title)}">' + ''.join(o) + '</svg>'
    return fig(title, svg, note)
