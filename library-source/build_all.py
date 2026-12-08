import sys, importlib, os, re
sys.path.insert(0,'./lib'); sys.path.insert(0,'./vols')
from tmd import VOLS
import mkindex
avail = sorted(int(f[1:3]) for f in os.listdir('./vols') if re.match(r'v\d\d\.py$', f))
ready = set(avail) | {10}
for v in avail:
    m = importlib.import_module(f'v{v:02d}')
    open(f'./out/{VOLS[v][1]}', 'w').write(m.build(ready))
open('./out/index.html','w').write(mkindex.build(ready))
# vol 10: add prev/next nav
t = open('./lib/vol10_base.html').read()
def vl(v, side):
    lab = f'Vol. {v} · {VOLS[v][0]}'; txt = f'← {lab}' if side=='p' else f'{lab} →'
    return f'<a href="{VOLS[v][1]}">{txt}</a>' if v in ready else f'<span style="color:var(--muted)">{txt} · in preparation</span>'
nav = '<nav class="vnav" style="display:flex;justify-content:space-between;gap:12px;margin-top:56px;padding-top:16px;border-top:1px solid var(--rule);font-size:.9rem">' + vl(9,'p') + vl(11,'n') + '</nav>'
t = t.replace('Data checked November 2026.</p>\n</div>', 'Data checked November 2026.</p>\n' + nav + '\n</div>', 1)
from infocus import section as _sec, QA_CSS
_h, _t = _sec(10)
_mk = '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two'
assert t.count(_mk) == 1
t = t.replace(_mk, QA_CSS + _h + _mk, 1)
_li = '<span class="d">Randomization, events, and a full sample-size calculator for 2–4 arms</span></a></li>'
assert t.count(_li) == 1
t = t.replace(_li, _li + f'<li><a href="#infocus"><span class="n">IN FOCUS</span><span class="t">{_t[0]}</span><span class="d">{_t[1]}</span></a></li>', 1)
open('./out/vol-10.html','w').write(t)
# calculator anchor + TOC link in every volume
import glob
for fp in sorted(glob.glob('./out/vol-*.html')):
    h = open(fp).read()
    if 'id="calculator"' in h: continue
    i = h.find('<form class="calc')
    if i < 0: continue
    lab = re.search(r'aria-label="([^"]*)"', h[i:i+400]).group(1)
    h = h[:i] + f'<h3 id="calculator" style="scroll-margin-top:72px">Interactive calculator · {lab}</h3>' + h[i:]
    m = re.search(r'<li><a href="#primer">.*?</li>', h)
    li = f'<li><a href="#calculator"><span class="n">TOOL</span><span class="t">Calculator</span><span class="d">{lab}: enter your own numbers</span></a></li>'
    h = h[:m.end()] + li + h[m.end():]
    open(fp,'w').write(h)
print('built', avail, 'ready', sorted(ready), 'nav ok' if 'class="vnav"' in t else 'NAV MISSING')
