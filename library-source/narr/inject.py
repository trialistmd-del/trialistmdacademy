"""Insert 'The trial in full' narratives into built non-oncology volumes."""
import importlib, re, sys, html as H
sys.path.insert(0, './narr')
CSS = ('<style>.tif{border-left:3px solid var(--accent);padding:2px 0 2px 18px;margin:10px 0 6px}'
       '.tif p{margin:0 0 12px;max-width:74ch}.tif .sh{font-family:var(--f-mono);font-size:.72rem;letter-spacing:.1em;'
       'text-transform:uppercase;color:var(--accent);margin:16px 0 4px}</style>')
def block(parts):
    return ('<h3>The trial in full</h3><div class="col tif">' +
            ''.join(f'<p class="sh">{H.escape(h)}</p><p>{t}</p>' for h, t in parts) + '</div>\n  ')
def inject(h, v):
    try: N = importlib.import_module(f't{v:02d}').N
    except ModuleNotFoundError: return h, 0
    n = 0
    def rep(m):
        nonlocal n
        sec = m.group(0); a = m.group(1)
        if a not in N: return sec
        k = sec.find('<h3>Trial schematic</h3>')
        if k < 0: k = sec.find('<h3>')
        n += 1
        return sec[:k] + block(N[a]) + sec[k:]
    h = re.sub(r'<section class="chapter" id="([^"]+)">.*?</section>', rep, h, flags=re.S)
    if n: h = h.replace('</head>', CSS + '</head>', 1)
    return h, n
