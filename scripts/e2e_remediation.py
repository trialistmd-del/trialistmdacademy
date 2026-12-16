"""Browser test: wrong quiz answers link back to the teaching section, the missed-topics list, and registry links.
Run with the demo server on http://localhost:3000 (ALLOW_DEV_STORE=1):  python3 scripts/e2e_remediation.py"""
import json, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright

BASE = 'http://localhost:3000'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AXE = open(os.path.join(ROOT, 'node_modules/axe-core/axe.min.js')).read()
results = []

def check(name, cond, detail=''):
    results.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name + (f' — {detail}' if detail else ''))

def load_e2e():
    import importlib.util
    spec = importlib.util.spec_from_file_location('e2e', os.path.join(ROOT, 'scripts/e2e_test.py'))
    src = open(spec.origin).read().split('with sync_playwright() as p:')[0]
    ns = {'__file__': spec.origin}; exec(compile(src, spec.origin, 'exec'), ns); return ns

e = load_e2e()
answers, sign_in = e['answers'], e['sign_in']

def run_quiz(page, mod_id, wrong):
    """Answer questions in `wrong` (indices) wrongly; return the review links shown after wrong answers."""
    ans = answers(mod_id); links = []
    page.goto(f'{BASE}/modules/{mod_id}/quiz')
    page.wait_for_selector('legend')
    page.wait_for_function("() => !document.querySelector('fieldset').disabled")
    for i, a in enumerate(ans):
        page.locator('.option input').nth((a + 1) % 2 if i in wrong else a).check()
        page.click('button:has-text("Check answer")')
        page.wait_for_selector('.feedback')
        if i in wrong:
            l = page.locator('.review-link a')
            links.append((l.get_attribute('href'), l.inner_text(), l.get_attribute('target')))
        else:
            check(f'{mod_id} q{i+1}: no review link after a right answer', page.locator('.review-link').count() == 0)
        page.click('.feedback button')
        if i < len(ans) - 1: page.wait_for_function(f"() => document.body.innerText.includes('Question {i+2} of')")
    page.wait_for_selector('.score')
    return links

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    page = b.new_context(viewport={'width': 1280, 'height': 900}).new_page()
    sign_in(page, f'remed{int(time.time())}@example.com', 'Remediation Tester')

    # Library module: links point to the static page section precomputed in the JSON
    lib = json.load(open(os.path.join(ROOT, 'content/library/mtd-09.json')))
    secs = {s['id']: s['title'] for s in lib['sections']}
    links = run_quiz(page, 'mtd-09', {0, 1})
    for k, (href, text, target) in enumerate(links):
        want = lib['quiz'][k].get('section')
        check(f'mtd-09 wrong q{k+1}: links to its section', href == f"{lib['page']}#{want}", href)
        check(f'mtd-09 wrong q{k+1}: link names the section', secs[want] in text, text)
        check(f'mtd-09 wrong q{k+1}: opens in a new tab so the quiz is kept', target == '_blank')
    body = page.inner_text('main')
    check('results list topics to review', 'Topics to review' in body and page.locator('.review-list li').count() == 2)

    # The section anchor exists on the page it links to
    page.goto(BASE + links[0][0])
    sid = links[0][0].split('#')[1]
    check('linked section exists on the library page', page.locator(f'[id="{sid}"]').count() == 1)

    # Lesson module: matched at request time
    lesson_links = run_quiz(page, 'oncology-designs', {0})
    href = lesson_links[0][0] or ''
    check('lesson wrong answer links into the lesson', href.startswith('/modules/oncology-designs'), href)
    if '#' in href:
        page.goto(BASE + href)
        check('lesson anchor exists', page.locator(f'[id="{href.split("#")[1]}"]').count() == 1)

    # Dashboard list
    page.goto(f'{BASE}/dashboard'); page.wait_for_selector('#missed')
    m = page.inner_text('#missed')
    check('dashboard shows missed topics', '3 questions to revisit' in m, m[:160])
    page.add_script_tag(content=AXE)
    v = page.evaluate("async () => (await axe.run('#missed', {runOnly:['wcag2a','wcag2aa']})).violations.map(x => x.id)")
    check('axe: missed topics panel', not v, str(v))

    # Answering correctly later clears them; Remove clears one
    run_quiz(page, 'mtd-09', set())
    page.goto(f'{BASE}/dashboard'); page.wait_for_selector('#missed')
    m = page.inner_text('#missed')
    check('correct retake clears that module\'s topics', '1 question to revisit' in m, m[:120])
    page.locator('#missed button.linklike').first.click()
    check('Remove clears a topic', 'Nothing to review' in page.inner_text('#missed'))

    # Registry links and byline on library pages
    page.goto(f'{BASE}/library/designs/design-08.html')
    ncts = page.locator('a.ac-nct')
    check('design-08: registry links added after DOIs', ncts.count() >= 3, str(ncts.count()))
    check('registry link goes to ClinicalTrials.gov', (ncts.first.get_attribute('href') or '').startswith('https://clinicaltrials.gov/study/NCT'))
    check('byline shown', 'Prepared and reviewed by' in page.inner_text('.ac-byline'))
    page.goto(f'{BASE}/library/oncology/vol-03.html')
    check('bare NCT numbers in oncology pages are links', page.locator('a.ac-nct').count() >= 1)
    page.add_script_tag(content=AXE)
    v = page.evaluate("async () => (await axe.run('.ac-byline', {runOnly:['wcag2a','wcag2aa']})).violations.map(x => x.id)")
    check('axe: byline', not v, str(v))

    # Mobile
    mp = b.new_context(viewport={'width': 390, 'height': 844}).new_page()
    mp.goto(f'{BASE}/library/designs/design-08.html')
    check('mobile: no horizontal scroll on library page', mp.evaluate('document.documentElement.scrollWidth <= window.innerWidth + 1'))
    b.close()

bad = [n for n, ok in results if not ok]
print(f'\n{len(results) - len(bad)}/{len(results)} passed')
sys.exit(1 if bad else 0)
