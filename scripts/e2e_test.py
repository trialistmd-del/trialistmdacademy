"""End-to-end test of the learner journey against a running dev/demo server (JSON store, emails in .data/outbox).
Run: python3 scripts/e2e_test.py  (server on http://localhost:3000 with ALLOW_DEV_STORE=1 and ADMIN_EMAILS=admin@example.com)"""
import glob, json, os, re, sys, time, yaml
from playwright.sync_api import sync_playwright

BASE = 'http://localhost:3000'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AXE = open(os.path.join(ROOT, 'node_modules/axe-core/axe.min.js')).read()
SHOTS = '/tmp/academy-shots'; os.makedirs(SHOTS, exist_ok=True)
results = []

def check(name, cond, detail=''):
    results.append((name, bool(cond), detail)); print(('PASS ' if cond else 'FAIL ') + name + (f' — {detail}' if detail else ''))

def answers(mod_id):
    lib = os.path.join(ROOT, 'content/library', f'{mod_id}.json')
    if os.path.exists(lib):
        quiz = json.load(open(lib))['quiz']
    else:
        src = open(os.path.join(ROOT, 'content/modules', f'{mod_id}.md')).read()
        quiz = yaml.safe_load(src.split('---')[1])['quiz']
    return [(q['answer'] if q['type'] == 'mcq' else (0 if q['answer'] else 1)) for q in quiz]

def last_email(to):
    files = sorted(glob.glob(os.path.join(ROOT, '.data/outbox/*.json')), key=os.path.getmtime)
    for f in reversed(files):
        m = json.load(open(f))
        if m['to'] == to: return m
    return None

def sign_in(page, email, name=''):
    page.goto(f'{BASE}/signin')
    page.fill('#email', email)
    if name: page.fill('#name', name)
    page.click('button[type=submit]')
    page.wait_for_selector('#code')
    code = re.search(r'code is (\d{6})', last_email(email)['text']).group(1)
    page.fill('#code', code)
    page.click('button:has-text("Sign in")')
    page.wait_for_url(re.compile(r'/dashboard'))

def axe(page, label):
    page.add_script_tag(content=AXE)
    r = page.evaluate("async () => { const r = await axe.run(document, { runOnly: ['wcag2a','wcag2aa','wcag21a','wcag21aa'] }); return r.violations.map(v => ({id: v.id, n: v.nodes.length, impact: v.impact, sample: v.nodes[0].target.join(' ')})); }")
    check(f'axe WCAG A/AA: {label}', not r, json.dumps(r)[:400])

def take_quiz(page, mod_id, wrong_first=0):
    ans = answers(mod_id)
    page.goto(f'{BASE}/modules/{mod_id}/quiz')
    page.wait_for_selector('legend')
    page.wait_for_function("() => !document.querySelector('fieldset').disabled")
    for i, a in enumerate(ans):
        choice = (a + 1) % 2 if i < wrong_first else a
        page.locator('.option input').nth(choice).check()
        page.click('button:has-text("Check answer")')
        page.wait_for_selector('.feedback')
        txt = page.inner_text('.feedback')
        if i == 0: check(f'{mod_id}: explanation shown after answer', len(txt) > 20, txt[:80])
        page.click('.feedback button')
        if i < len(ans) - 1: page.wait_for_function(f"() => document.body.innerText.includes('Question {i+2} of')")
    page.wait_for_selector('.score')
    return page.inner_text('.score')

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    ctx = b.new_context(viewport={'width': 1280, 'height': 900}, accept_downloads=True)
    page = ctx.new_page(); errors = []
    page.on('response', lambda r: errors.append(f'{r.status} {r.url}') if r.status >= 400 and 'localhost' in r.url and '/certificate/' not in r.url else None)
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('console', lambda m: errors.append(m.text) if m.type == 'error' and 'ERR_TUNNEL' not in m.text and 'fonts.googleapis' not in m.text and m.text != 'Failed to load resource: net::ERR_FAILED' else None)

    page.goto(BASE); page.screenshot(path=f'{SHOTS}/01-home.png', full_page=True)
    check('home renders four course cards', page.locator('a.card[href^="/modules#"]').count() == 4)
    axe(page, 'home')

    # Anonymous visitor: can read, cannot take quiz
    page.goto(f'{BASE}/modules/non-oncology-designs')
    check('module shows disclaimer', page.locator('text=Educational content; not regulatory or clinical advice').first.is_visible())
    check('module has 8 sections', page.locator('.article section[id] h2').count() >= 8)
    axe(page, 'module page (signed out)')
    page.goto(f'{BASE}/modules/non-oncology-designs/quiz')
    check('quiz requires sign-in', '/signin' in page.url)

    # Glossary: keyboard focus opens definition, Escape closes
    page.goto(f'{BASE}/modules/non-oncology-designs')
    term = page.locator('.term').first
    term.focus()
    check('glossary opens on keyboard focus', page.locator('.term-wrap.open .term-tip').first.is_visible())
    page.keyboard.press('Escape')
    check('glossary closes on Escape', page.locator('.term-wrap.open').count() == 0)
    term.click(); check('glossary opens on tap/click', page.locator('.term-wrap.open').count() == 1)

    # Sign up
    sign_in(page, 'learner@example.com', 'Asha Rao')
    check('new learner lands on dashboard', 'Welcome, Asha Rao' in page.inner_text('main'))
    axe(page, 'dashboard')

    # Read module 1 partly, then check resume
    page.goto(f'{BASE}/modules/non-oncology-designs')
    page.wait_for_timeout(500)
    for sid in ['why-design', 'first-in-human', 'dose-finding']:
        page.locator(f'#{sid}').scroll_into_view_if_needed(); page.wait_for_timeout(700)
    page.wait_for_timeout(800)
    page.screenshot(path=f'{SHOTS}/02-module.png')

    # Module 1: fail first, then pass
    score = take_quiz(page, 'non-oncology-designs', wrong_first=4)
    check('failing attempt shows Not passed', 'Not passed yet' in page.inner_text('main'), score)
    axe(page, 'quiz result')
    page.screenshot(path=f'{SHOTS}/03-quiz-fail.png', full_page=True)
    score = take_quiz(page, 'non-oncology-designs')
    check('retake passes with 100%', score.strip() == '100%', score)

    # Sign out and back in: progress survives
    page.goto(f'{BASE}/dashboard'); page.click('button:has-text("Sign out")'); page.wait_for_url(BASE + '/')
    page.goto(f'{BASE}/dashboard'); check('signed out after sign-out', '/signin' in page.url)
    time.sleep(61)  # resend limit is 60 s per email
    sign_in(page, 'learner@example.com')
    dash = page.inner_text('main')
    check('progress survives sign-out/sign-in', '1 of 3 quizzes passed' in dash and 'Passed · 100%' in dash, dash[:300])
    page.goto(f'{BASE}/modules/non-oncology-designs')
    check('resume link offered or module passed', page.locator('text=You passed this module').count() == 1)

    # ---- Library modules: Academy design, progress, quizzes, a second certificate ----
    page.goto(f'{BASE}/modules')
    check('modules page lists 4 courses', page.locator('section.course').count() == 4)
    check('modules page lists 42 module cards', page.locator('section.course article.card').count() == 42, str(page.locator('section.course article.card').count()))
    axe(page, 'modules (4 courses)')
    page.goto(f'{BASE}/modules/reg-01')
    check('library module URL redirects to its page', page.url.endswith('/library/regulatory/rap-01.html'), page.url)
    page.wait_for_selector('.ac-nav')
    bg = page.evaluate("getComputedStyle(document.body).backgroundColor")
    check('library page uses Academy theme', bg == 'rgb(252, 224, 208)', bg)
    check('library page has cover illustration', page.evaluate("(() => { const i = document.querySelector('.ac-cover img'); return !!i && i.naturalWidth > 0; })()"))
    check('library page has quiz panel', page.locator('.ac-quiz a[href="/modules/reg-01/quiz"]').count() == 1)
    page.wait_for_function("() => document.querySelector('.ac-who').textContent === 'My learning'")
    check('library header knows the learner is signed in', True)
    page.screenshot(path=f'{SHOTS}/06-library-page.png')
    for i in range(14):
        page.mouse.wheel(0, 900); page.wait_for_timeout(120)
    page.wait_for_timeout(800)
    st = page.evaluate("fetch('/api/progress?moduleId=reg-01').then(r => r.json())")
    check('reading progress saved from library page', len(st.get('viewed', [])) >= 3, json.dumps(st)[:160])
    check('library page progress bar shown', 'sections read' in page.inner_text('.ac-progress'))
    axe(page, 'library page')
    for n in range(1, 11):
        sc = take_quiz(page, f'reg-{n:02d}')
        if n == 1: check('library quiz passes with all correct answers', sc.strip() == '100%', sc)
    body = page.inner_text('main')
    check('regulatory course certificate issued after 10 quizzes', 'You have completed Regulatory Approval Pathways' in body, body[:200])
    page.goto(f'{BASE}/library/regulatory/rap-10.html')
    page.wait_for_function("() => document.querySelector('[data-ac-status]').innerText.includes('Passed')")
    check('library page shows passed status', True)
    page.goto(f'{BASE}/dashboard')
    dash = page.inner_text('main')
    check('dashboard shows regulatory certificate', 'Regulatory Approval Pathways: Eight Regulators, Real Drugs' in dash and '1 of 4 course certificates earned' in dash, dash[:400])
    page.goto(f'{BASE}/library'); page.click('text=Open the series >> nth=0'); page.wait_for_load_state('load'); page.wait_for_selector('.ac-nav')
    check('series index page restyled', page.evaluate("getComputedStyle(document.body).backgroundColor") == 'rgb(252, 224, 208)')

    # Modules 2 and 3 -> certificate
    take_quiz(page, 'oncology-designs')
    take_quiz(page, 'regulatory-artifacts')
    body = page.inner_text('main')
    m = re.search(r'TMD-[A-Z0-9]{4}-[A-Z0-9]{4}-[A-Z0-9]{2}', body)
    check('foundations certificate issued after all modules passed', bool(m), body[:200])
    cert_id = m.group(0) if m else ''
    page.screenshot(path=f'{SHOTS}/04-certificate.png', full_page=True)
    mail = last_email('learner@example.com')
    check('certificate emailed with PDF attachment', mail and 'certificate' in mail['subject'].lower() and mail.get('attachments'), mail and mail['subject'])

    with page.expect_download() as dl:
        page.click('a:has-text("Download certificate")')
    path = dl.value.path(); data = open(path, 'rb').read()
    check('certificate PDF downloads', data[:4] == b'%PDF' and len(data) > 2000, f'{len(data)} bytes')
    os.system(f'cp {path} {SHOTS}/certificate.pdf')

    # Public verification (fresh context, signed out)
    anon = b.new_context().new_page()
    anon.goto(f'{BASE}/verify?id={cert_id.lower()}')
    t = anon.inner_text('main')
    check('verify page validates ID (case-insensitive)', 'Valid certificate' in t and 'Asha Rao' in t and 'learner@example.com' not in t)
    axe(anon, 'verify page')
    anon.goto(f'{BASE}/verify?id=TMD-AAAA-BBBB-CC')
    check('verify page rejects unknown ID', 'No valid certificate' in anon.inner_text('main'))
    anon.goto(f'{BASE}/certificate/{cert_id}')
    check('PDF not downloadable when signed out', 'sign in' in anon.inner_text('body').lower())
    anon.goto(f'{BASE}/admin'); check('admin redirects anonymous users to sign-in', '/signin' in anon.url)

    # Learner cannot open admin
    page.goto(f'{BASE}/admin'); check('learner denied admin', 'denied=1' in page.url)

    # Magic link sign-in (admin)
    adm = b.new_context().new_page()
    adm.goto(f'{BASE}/signin'); adm.fill('#email', 'admin@example.com'); adm.fill('#name', 'Course Admin'); adm.click('button[type=submit]'); adm.wait_for_selector('#code')
    link = re.search(r'(http://\S+/api/auth/callback\S+)', last_email('admin@example.com')['text']).group(1)
    adm.goto(link); adm.click('button[type=submit]'); adm.wait_for_url(re.compile('/dashboard'))
    check('magic link signs in', 'Welcome, Course Admin' in adm.inner_text('main'))
    adm.goto(f'{BASE}/admin'); t = adm.inner_text('main')
    check('admin sees learner report', 'Asha Rao' in t and cert_id in t)
    axe(adm, 'admin')
    adm.screenshot(path=f'{SHOTS}/05-admin.png', full_page=True)
    r = adm.request.get(f'{BASE}/api/admin/report'); check('admin CSV export', r.ok and 'learner@example.com' in r.text())

    # Admin edit: invalid then valid change
    adm.goto(f'{BASE}/admin/modules/oncology-designs')
    src = adm.input_value('#src')
    adm.fill('#src', src.replace('passMark: 70', 'passMark: 170')); adm.click('button:has-text("Check")'); adm.wait_for_selector('.error')
    check('editor rejects invalid pass mark', 'passMark' in adm.inner_text('.error'))
    adm.fill('#src', src.replace('title: Oncology trial designs', 'title: Oncology trial designs (edited)')); adm.click('button:has-text("Save and publish")'); adm.wait_for_selector('.success')
    adm.goto(f'{BASE}/modules/oncology-designs'); check('edited module goes live', '(edited)' in adm.inner_text('h1'))
    adm.goto(f'{BASE}/admin/modules/oncology-designs'); adm.once('dialog', lambda d: d.accept()); adm.click('button:has-text("Revert")'); adm.wait_for_selector('.success')
    adm.goto(f'{BASE}/modules/oncology-designs'); check('revert restores file version', '(edited)' not in adm.inner_text('h1'))

    # Tool page
    page.goto(f'{BASE}/tools/sample-size-two-proportions')
    t = page.inner_text('main'); check('sample size 50% vs 65%, 80% power → 170/arm (340) before dropout', '340 patients' in t, t[t.find('Result'):t.find('Result')+300])
    axe(page, 'tool page')

    # Mobile layout
    mob = b.new_context(viewport={'width': 390, 'height': 844}).new_page()
    mob.goto(f'{BASE}/modules/regulatory-artifacts'); mob.screenshot(path=f'{SHOTS}/06-mobile-module.png')
    w = mob.evaluate('document.documentElement.scrollWidth')
    check('no horizontal scroll on mobile', w <= 392, str(w))

    # Deletion
    uid = next(u['id'] for u in json.load(open(os.path.join(ROOT, '.data/dev-db.json')))['users'] if u['email'] == 'learner@example.com')
    page.goto(f'{BASE}/account'); page.fill('#cf', 'learner@example.com'); page.click('button:has-text("Delete my account")'); page.wait_for_url(re.compile(r'/\?deleted=1'))
    anon.goto(f'{BASE}/verify?id={cert_id}')
    check('deleted account: certificate no longer verifies', 'No valid certificate' in anon.inner_text('main'))
    db = json.load(open(os.path.join(ROOT, '.data/dev-db.json')))
    left = [k for k in ('users', 'progress', 'attempts', 'completions', 'certificates') for r in db[k] if r.get('id' if k == 'users' else 'userId') == uid]
    check('deleted account: no learner data left', not left, str(left))

    check('no JavaScript errors', not errors, '; '.join(errors[:3]))
    b.close()

failed = [r for r in results if not r[1]]
print(f'\n{len(results) - len(failed)}/{len(results)} checks passed')
sys.exit(1 if failed else 0)
