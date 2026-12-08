import sys, importlib, re
sys.path.insert(0,'./narr')
from inject import inject
sys.path.insert(0,'./lib'); sys.path.insert(0,'./vols'); sys.path.insert(0,'./vols_no')
from tmd_no import VOLS
ready = set(range(1, 17))
for v in sorted(ready):
    m = importlib.import_module(f'n{v:02d}')
    h = m.build(ready)
    if 'id="calculator"' not in h:
        i = h.find('<form class="calc')
        lab = re.search(r'aria-label="([^"]*)"', h[i:i+400]).group(1)
        h = h[:i] + f'<h3 id="calculator" style="scroll-margin-top:72px">Interactive calculator · {lab}</h3>' + h[i:]
    h, nn = inject(h, v)
    open(f'./out_no/{VOLS[v][1]}', 'w').write(h)
    print(v, len(h), 'narratives', nn)
import mkindex_no
open('./out_no/index.html', 'w').write(mkindex_no.build(ready))
