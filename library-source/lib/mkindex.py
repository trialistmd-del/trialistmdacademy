import re, sys
sys.path.insert(0,'./lib')
from tmd import VOLS
def build(ready):
    t = open('./lib/index_base.html').read()
    def rep(m):
        n = int(m.group(1))
        if n not in ready: return m.group(0)
        inner = m.group(0)
        inner = inner.replace('<div class="vol soon">', f'<a class="vol" href="{VOLS[n][1]}">',1)
        inner = inner.replace('<span class="badge">In preparation</span></div>', '<span class="badge live">Available</span></a>')
        return inner
    t = re.sub(r'<div class="vol soon"><span class="vn">(\d+)</span>.*?<span class="badge">In preparation</span></div>', rep, t, flags=re.S)
    k = len(ready)
    _prep = ' Volumes marked "In preparation" follow the same template.' if k < 13 else ''
    t = re.sub(r'<div class="callout"><b>Pilot edition\.</b>.*?</div>',
        f'<div class="callout"><b>{k} of 13 volumes available.</b> Each volume has a design primer with an interactive planning tool, three trial chapters (schematic, fact sheet, efficacy and safety charts, design levers, pros and cons) and a closing comparison.{_prep} A text-only edition of all 39 chapters is in the <a href="https://claude.ai/artifact/6rVNvBnhaBd5da1Qqy3j5B">reference doc</a>.</div>', t, flags=re.S)
    return t
