"""Browser checks for the library intro, guest sample quiz, demo certificate, search and homepage tools section.
Run:  python3 scripts/e2e_features.py   (server on http://localhost:3000 with ALLOW_DEV_STORE=1)"""
import json, os, re, sys
from playwright.sync_api import sync_playwright

BASE = os.environ.get('BASE', 'http://localhost:3000')
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
AXE = open(f'{ROOT}/node_modules/axe-core/axe.min.js').read()
M = json.load(open(f'{ROOT}/content/manifest.json'))
LIB = json.load(open(f'{ROOT}/content/library.json'))
SAMPLE = json.load(open(f'{ROOT}/content/sample-quiz.json'))
SHOTS = '/tmp/feature-shots'; os.makedirs(SHOTS, exist_ok=True)
N_MODULES = len([m for m in M['modules'] if m.get('status', 'published') == 'published'])
N_CALCS = len([t for t in M['tools'] if t['status'] != 'draft']) + len(M['toolLinks'])
ok = []
def check(name, cond, detail=''):
    ok.append(bool(cond)); print(('PASS ' if cond else 'FAIL ') + name + (f' — {detail}' if detail and not cond else ''))
def axe(pg, name):
    r = pg.evaluate(AXE + ";axe.run({runOnly:['wcag2a','wcag2aa']}).then(r=>r.violations.map(v=>v.id+':'+v.nodes.length))")
    check(f'axe: {name}', not r, str(r))

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1280, 'height': 900})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))

    # 1. Library intro uses the real counts
    pg.goto(BASE + '/library'); t = pg.inner_text('main')
    check('library intro: course and module totals', f'{len(M["courses"])} courses and {N_MODULES} modules' in t, t[:400])
    check('library intro: series total', f'{sum(len(x["items"]) for x in LIB)} modules in all' in t)
    check('library intro: no stale "three short course modules"', 'three short course modules' not in t.lower())

    # 2. Guest sample quiz on the home page
    pg.goto(BASE + '/'); box = pg.locator('[data-sample-quiz]')
    check('home: sample quiz shown to visitors', box.count() == 1)
    q = SAMPLE['questions']
    box.locator('label.option').nth(q[0]['answer']).click(); box.locator('button:has-text("Check answer")').click()
    fb = box.locator('.feedback').inner_text()
    check('sample Q1: correct answer marked correct', fb.startswith('Correct.'), fb[:80])
    check('sample Q1: links to the teaching section', box.locator(f'.feedback a[href="{q[0]["review"]["href"]}"]').count() == 1)
    box.locator('button:has-text("Next question")').click()
    wrong = (q[1]['answer'] + 1) % len(q[1]['options'])
    box.locator('label.option').nth(wrong).click(); box.locator('button:has-text("Check answer")').click()
    check('sample Q2: wrong answer marked and correct one shown', box.locator('.feedback.no').count() == 1 and box.locator('.option.correct').count() == 1)
    box.locator('button:has-text("See your score")').click()
    end = box.inner_text()
    check('sample: score 1 / 2 and a sign-in button', '1 / 2' in end and box.locator('a[href="/signin"]').count() == 1, end[:200])
    pg.screenshot(path=f'{SHOTS}/home-sample.png', full_page=True)
    axe(pg, 'home page (visitor)')

    # 5. Homepage: tools by group, no preview tags, no Coming soon cards, roadmap in footer
    t = pg.inner_text('main')
    check('home: calculators heading uses the total', f'{N_CALCS} calculators' in t, t[t.find('Tools'):t.find('Tools') + 120])
    check('home: no "preview" tags', 'preview' not in t.lower())
    check('home: no Coming soon cards', 'coming soon' not in t.lower())
    roadmap = pg.inner_text('footer .roadmap') if pg.locator('footer .roadmap').count() else ''
    check('footer: roadmap line lists planned items', all(c['title'] in roadmap for c in M['comingSoon']), roadmap)
    pg.goto(BASE + '/tools'); t = pg.inner_text('main')
    check('tools page: no preview or Coming soon labels', 'preview' not in t.lower() and 'coming soon' not in t.lower())

    # 2b. Sign-in page and module page offer the sample
    pg.goto(BASE + '/signin?next=/modules/non-oncology-designs/quiz')
    check('sign-in (from a quiz): sample open by default', pg.locator('details.sample-box[open] [data-sample-quiz]').count() == 1)
    axe(pg, 'sign-in page with sample')
    pg.goto(BASE + '/modules/non-oncology-designs')
    check('module page: "Try a 2-question sample first" link', pg.locator('a[href="/#try"]').count() >= 1)

    # 3. Verify: one-click sample ID
    pg.goto(BASE + '/verify'); pg.click('text=Try a sample ID'); pg.wait_for_url('**/verify?id=*')
    t = pg.inner_text('main')
    check('verify: sample ID shows a result', 'Sample certificate' in t and 'Sample Learner' in t, t[:300])
    check('verify: labelled as a demo record', 'Demo record' in t)
    check('verify: ID filled into the box', pg.input_value('#cid') == 'TMD-DEMO-2026-AB')
    axe(pg, 'verify with sample')
    pg.goto(BASE + '/verify?id=TMD-ABCD-EFGH-JK')
    check('verify: unknown ID still says not found', 'No valid certificate' in pg.inner_text('main'))

    # 4. Search
    pg.goto(BASE + '/search'); count = lambda: pg.inner_text('[data-result-count]')
    check('search: all modules and calculators listed with no query', f'{N_MODULES} modules, {N_CALCS} calculators' in count(), count())
    axe(pg, 'search page')
    pg.fill('#sq', 'non-inferiority'); pg.wait_for_timeout(200)
    titles = pg.locator('.search-results h2').all_inner_texts()
    check('search "non-inferiority": modules and calculators found', len(titles) >= 4 and any('Non-inferiority' in x or 'non-inferiority' in x for x in titles), str(titles[:6]))
    check('search: address updated', 'q=non-inferiority' in pg.url, pg.url)
    pg.fill('#sq', ''); pg.select_option('#f-type', 'calculator'); pg.select_option('#f-phase', 'Phase 1'); pg.wait_for_timeout(200)
    titles = pg.locator('.search-results h2').all_inner_texts()
    check('filter: Phase 1 calculators include the MRSD and MABEL tools', any('MRSD' in x or 'human equivalent' in x.lower() for x in titles) and any('MABEL' in x for x in titles), str(titles))
    check('filter: only calculators shown', all(x.lower().startswith('calculator') for x in pg.locator('.search-results .tag').all_inner_texts()))
    pg.select_option('#f-type', ''); pg.select_option('#f-phase', ''); pg.select_option('#f-agency', 'PMDA (Japan)'); pg.wait_for_timeout(200)
    titles = pg.locator('.search-results h2').all_inner_texts()
    check('filter: PMDA finds regulatory modules', len(titles) >= 3, str(titles))
    pg.select_option('#f-agency', ''); pg.select_option('#f-design', 'Crossover'); pg.wait_for_timeout(200)
    titles = pg.locator('.search-results h2').all_inner_texts()
    check('filter: crossover design finds the crossover calculator', any('crossover' in x.lower() for x in titles), str(titles))
    pg.goto(BASE + '/search?q=simon&type=calculator')
    titles = pg.locator('.search-results h2').all_inner_texts()
    check('search link with query opens filtered results', any('Simon' in x for x in titles) and pg.input_value('#sq') == 'simon', str(titles))
    pg.goto(BASE + '/search?q=zzzznothing'); check('search: no-match message', 'Nothing matches' in pg.inner_text('main'))
    check('nav has a Search link', pg.locator('nav.nav a[href="/search"]').count() == 1)

    # Phone width
    m = b.new_page(viewport={'width': 390, 'height': 844})
    for path in ('/', '/search?q=bioequivalence', '/verify?id=TMD-DEMO-2026-AB'):
        m.goto(BASE + path)
        wide = m.evaluate('document.documentElement.scrollWidth > window.innerWidth + 1')
        check(f'phone width: no sideways scroll on {path}', not wide)
        m.screenshot(path=f'{SHOTS}/phone{path.replace("/", "_").replace("?", "_")}.png', full_page=True)
    check('no script errors', not errs, '; '.join(errs)[:300])
    b.close()

print(f'\n{sum(ok)}/{len(ok)} passed'); sys.exit(0 if all(ok) else 1)
