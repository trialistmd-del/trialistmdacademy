"""Browser test for every calculator embedded in the library pages (the toolLinks in content/manifest.json).

For each calculator it checks that the page loads without script errors, that the calculator shows a
result with its default inputs, that the result has no NaN/undefined/Infinity, and that changing an
input changes the result.

Run:  python3 scripts/e2e_embedded_calcs.py            (serves public/ itself on a free port)
"""
import json, os, socket, threading, functools, http.server, sys
from playwright.sync_api import sync_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
M = json.load(open(f'{ROOT}/content/manifest.json'))

def serve():
    s = socket.socket(); s.bind(('127.0.0.1', 0)); port = s.getsockname()[1]; s.close()
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    handler = functools.partial(Quiet, directory=f'{ROOT}/public')
    httpd = http.server.ThreadingHTTPServer(('127.0.0.1', port), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{port}', httpd

# Text of the calculator: its own element, or for a section-style tool the section that holds it.
READ = """(id) => { const el = document.getElementById(id); if (!el) return null;
  const box = el.matches('form, .calc') ? el : (el.querySelector('form.calc, .calc') || el);
  const outs = [...box.querySelectorAll('.out, output, [aria-live]')];
  const svg = [...box.querySelectorAll('svg, canvas')].map(g => g.tagName === 'CANVAS' ? g.toDataURL().length : g.innerHTML).join('');
  return { text: (outs.length ? outs.map(o => o.innerText).join(' | ') : box.innerText).trim(), all: box.innerText + svg, outs: outs.length,
           inputs: box.querySelectorAll('input, select').length }; }"""

# All the inputs of a calculator, then change one the way a user would and restore it afterwards.
LIST = """(id) => { const el = document.getElementById(id);
  const box = el.matches('form, .calc') ? el : (el.querySelector('form.calc, .calc') || el);
  return [...box.querySelectorAll('input, select')].map((x, i) => i); }"""
NUDGE = """([id, k, restore]) => { const el = document.getElementById(id);
  const box = el.matches('form, .calc') ? el : (el.querySelector('form.calc, .calc') || el);
  const x = [...box.querySelectorAll('input, select')][k];
  const fire = () => { x.dispatchEvent(new Event('input', { bubbles: true })); x.dispatchEvent(new Event('change', { bubbles: true })); };
  const label = (x.labels && x.labels[0] ? x.labels[0].innerText : x.id || x.name || x.type).trim().replace(/\\s+/g, ' ');
  if (restore) { if (x.type === 'checkbox' || x.type === 'radio') x.checked = restore.checked; else x.value = restore.value; fire(); return null; }
  const saved = { value: x.value, checked: x.checked };
  if (x.disabled || x.type === 'hidden') return { label, saved, skip: 'disabled' };
  if (x.tagName === 'SELECT') { if (x.options.length < 2) return { label, saved, skip: 'one option' }; x.selectedIndex = (x.selectedIndex + 1) % x.options.length; }
  else if (x.type === 'checkbox') x.checked = !x.checked;
  else if (x.type === 'radio') { if (x.checked) return { label, saved, skip: 'already chosen' }; x.checked = true; }
  else if (x.type === 'date') { const d = new Date(x.value || '2026-01-01'); d.setDate(d.getDate() + 30); x.value = d.toISOString().slice(0, 10); }
  else { const v = parseFloat(x.value); if (!isFinite(v)) return { label, saved, skip: 'not a number' };
    const max = x.max !== '' ? parseFloat(x.max) : Infinity, min = x.min !== '' ? parseFloat(x.min) : -Infinity;
    const step = x.step && x.step !== 'any' ? parseFloat(x.step) : 0;
    let nv = v === 0 ? Math.max(step, 1) : v * 1.25; if (nv > max) nv = v * 0.8; if (nv < min) nv = min;
    if (step >= 1) { nv = Math.round(nv); if (nv === v) nv = v + step <= max ? v + step : v - step; }
    else nv = +nv.toPrecision(4);
    if (nv === v) return { label, saved, skip: 'no room' }; x.value = String(nv); }
  fire(); return { label, saved }; }"""

import re
# Inputs that only matter in another mode or past a threshold, so changing them alone at the defaults
# rightly leaves the result as it is. Anything not listed here must change the result.
CONDITIONAL = {
    ('vol-01.html', 'Molecular weight (g/mol)'): 'used only for proteins (30 nmol cap); default is a small molecule',
    ('vol-09.html', 'Lower 95% limit'): 'decides "Inferior" only when it is above 1',
    ('vol-02.html', 'Target DLT rate (defines the "correct" MTD)'): 'changes the answer only when it crosses a dose-level DLT rate',
    ('rap-02.html', 'Pathway'): 'pathway list for the comparison agency; the FDA timeline is set by the designations',
    ('vol-05.html', 'Search up to n ='): 'an upper bound on the search; the design is found well below it',
    ('vol-10.html', 'Custom ratio, control last'): 'used only when the allocation is set to Custom',
}
BAD = re.compile(r'\bNaN\b|\bundefined\b|\bInfinity\b')
ok = []
def check(name, cond, detail=''):
    ok.append(bool(cond)); print(('PASS ' if cond else 'FAIL ') + name + (f' — {detail}' if detail and not cond else ''))

base, httpd = serve()
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1280, 'height': 900})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    current = None
    for link in M['toolLinks']:
        path, anchor = link['href'].split('#')
        name = f"{link['title']} ({path.split('/library/')[1]}#{anchor})"
        if path != current:
            errs.clear(); pg.goto(base + path); pg.wait_for_load_state('load'); pg.wait_for_timeout(250); current = path
            check(f'page loads without script errors: {path}', not errs, '; '.join(errs)[:200])
        info = pg.evaluate(READ, anchor)
        if info is None: check(name + ': calculator found', False, 'no element with that id'); continue
        if info['inputs'] == 0:
            # Reference tools without inputs (for example a lookup table): they must still show content.
            check(name + ': shows content', len(info['text']) > 40, info['text'][:80]); continue
        before = info['text']
        check(name + ': result with defaults', len(before) > 3 and not BAD.search(before), before[:120])
        dead = []; before_all = info['all']
        for k in pg.evaluate(LIST, anchor):
            r = pg.evaluate(NUDGE, [anchor, k, None]); pg.wait_for_timeout(60)
            if r.get('skip'): continue
            after = pg.evaluate(READ, anchor)['text']
            if BAD.search(after): check(name + f': no NaN after changing "{r["label"]}"', False, after[:120])
            if pg.evaluate(READ, anchor)['all'] == before_all: dead.append(r['label'])
            pg.evaluate(NUDGE, [anchor, k, r['saved']]); pg.wait_for_timeout(40)
        # Radio groups: one choice is already selected, so only the others are tried; ignore duplicates.
        page = path.rsplit('/', 1)[1]
        dead = [d for d in dead if (page, d) not in CONDITIONAL]
        check(name + ': every input changes the result', not dead, 'no effect: ' + '; '.join(dead))
    b.close()
httpd.shutdown()
n = sum(ok); print(f'\n{n}/{len(ok)} passed across {len(M["toolLinks"])} embedded calculators')
sys.exit(0 if all(ok) else 1)
