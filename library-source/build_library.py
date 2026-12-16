"""Rebuild the TrialistMD reference libraries and publish them into the Academy website.

Run from this folder (library-source):   python build_library.py
First time only:                         pip install -r requirements.txt   (numpy, scipy)

  out/      Oncology Design Library (13 volumes)        sources: vols/, lib/tmd.py
  out_no/   Non-oncology Design Library (16 volumes)    sources: vols_no/, narr/ (narratives), lib/tmd_no.py
  rap2/     Regulatory Approval Pathways (10 modules)   sources: rap_mods/, lib/tmd_rap.py
  charts_out/ Reading Trial Charts (14 modules)         sources: charts/, lib/tmd_ch.py (simulated-data figures)
  designs_out/ More Trial Designs (12 modules)          sources: designs/, lib/tmd_md.py (real-trial results)
  quizzes/  One quiz per volume (<id>.json), 5–10 questions each
  covers.py The cover illustration for each volume

out/, out_no/ and rap2/ are the pages the Claude artifacts publish. For the website this script also:
  - copies them to ../public/library/{oncology,non-oncology,regulatory}/ in the Academy design
    (theme, Academy header, cover, reading progress and a quiz panel; private Claude links removed);
  - writes ../public/library/covers/<id>.svg and ../public/library/academy-theme.css, academy.js;
  - writes ../content/library/<id>.json (title, sections, quiz) and lists every volume as a module
    in ../content/manifest.json under its series course, so quizzes and certificates work.
"""
import html
import json
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
os.chdir(HERE)
sys.path.insert(0, HERE)
from covers import cover_svg  # noqa: E402
from lib.quiz_sections import map_quiz  # noqa: E402

# Shown on every library page. Change here and rebuild to update all pages.
REVIEWER = 'Dr Mahanjit, physician and clinical pharmacologist'
REVIEWED = 'December 2026'
REGISTRY = {k: v for k, v in json.load(open(os.path.join(HERE, 'registry.json'), encoding='utf-8')).items() if not k.startswith('_')}
CTGOV = 'https://clinicaltrials.gov/study/'


def link_registry(h):
    """Make bare NCT numbers into registry links and add the NCT link after each cited DOI we have checked."""
    def bare(m):
        return f'<a class="ac-nct" href="{CTGOV}{m.group(0)}" rel="noopener">{m.group(0)}</a>'
    # only text outside tags and not already inside a link
    parts = re.split(r'(<a\b[^>]*>.*?</a>|<[^>]+>)', h, flags=re.S)
    for i, part in enumerate(parts):
        if part and not part.startswith('<'):
            parts[i] = re.sub(r'\bNCT\d{8}\b', bare, part)
    h = ''.join(parts)
    for doi, nct in REGISTRY.items():
        anchor = f'<a href="https://doi.org/{doi}">doi:{doi}</a>'
        if anchor in h and f'{anchor} · <a class="ac-nct"' not in h:
            h = h.replace(anchor, f'{anchor} · <a class="ac-nct" href="{CTGOV}{nct}" rel="noopener">{nct}</a>')
    return h

SERIES = [
    # prefix, build dir, site dir, page prefix, course id, category, series label, unit
    ('onc', 'out', 'oncology', 'vol-', 'oncology-design-library', 'oncology', 'Oncology Design Library', 'Vol.'),
    ('non', 'out_no', 'non-oncology', 'vol-', 'non-oncology-design-library', 'trial-design', 'Non-oncology Design Library', 'Vol.'),
    ('reg', 'rap2', 'regulatory', 'rap-', 'regulatory-approval-pathways', 'regulatory', 'Regulatory Approval Pathways', 'Module'),
    ('chr', 'charts_out', 'charts', 'chart-', 'reading-trial-charts', 'chart-reading', 'Reading Trial Charts', 'Module'),
    ('mtd', 'designs_out', 'designs', 'design-', 'more-trial-designs', 'trial-design', 'More Trial Designs', 'Module'),
]
COURSES = {
    'oncology-design-library': dict(title='Oncology Trial Designs', short='Cancer trial designs', accent='rose',
        certificateTitle='Oncology Trial Designs: the 13-Volume Design Library',
        description='Thirteen volumes, from Phase 0 microdosing to Phase IV registries, each read through three trials that defined the design.'),
    'non-oncology-design-library': dict(title='Non-oncology Trial Designs', short='Designs across therapy areas', accent='lav',
        certificateTitle='Non-oncology Trial Designs: the 16-Volume Design Library',
        description='Sixteen volumes from microdosing to approval and post-marketing, including antibodies, paediatrics, rare diseases and topicals.'),
    'regulatory-approval-pathways': dict(title='Regulatory Approval Pathways', short='From trial to approval', accent='teal',
        certificateTitle='Regulatory Approval Pathways: Eight Regulators, Real Drugs',
        description='Ten modules on approval standards, review clocks, meetings, regional rules, dose justification and accelerated-approval case histories.'),
    'reading-trial-charts': dict(title='Reading Trial Charts', short='Reading trial results', accent='gold',
        certificateTitle='Reading Trial Charts: Survival, Response, PK, Safety and Design Graphics',
        description='Fourteen modules on reading the figures in trial papers: Kaplan-Meier and forest plots, waterfall, swimmer and spider plots, PK and exposure-response curves, safety graphics, CONSORT diagrams and interim boundaries.'),
    'more-trial-designs': dict(title='More Trial Designs', short='Specialised designs: crossover to cluster', accent='sage',
        certificateTitle='More Trial Designs: Randomisation, Crossover, Bioequivalence, Biosimilar, Adaptive and Cluster Designs',
        description='Twelve modules on designs beyond the standard parallel trial: randomisation and stratification, preference, factorial, crossover and N-of-1 trials, bioequivalence, biosimilars and switching, drop-the-arm, randomised withdrawal, delayed-start, cluster and stepped-wedge trials, each with real trial results.'),
}
TEXT_EDITION = 'https://claude.ai/artifact/6rVNvBnhaBd5da1Qqy3j5B'
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?'
         'family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Newsreader:opsz,wght@6..72,500;6..72,600&display=swap" rel="stylesheet">')


def text(s):
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s))).strip()


def esc(s):
    return html.escape(s, quote=True)


def build_sources():
    for d in ('out', 'out_no', 'rap2', 'charts_out', 'designs_out'):
        os.makedirs(d, exist_ok=True)
    for script in ('build_all.py', 'build_no.py', 'build_rap.py', 'build_charts.py', 'build_designs.py'):
        print('running', script)
        subprocess.run([sys.executable, script], check=True, stdout=subprocess.DEVNULL)


def page_info(h):
    title = text(re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S).group(1))
    m = re.search(r'<p class="lede"[^>]*>(.*?)</p>', h, re.S)
    lede = text(m.group(1)) if m else title
    secs = []
    for sm in re.finditer(r'<section([^>]*)\bid="([^"]+)"[^>]*>(.*?)(?=<section|\Z)', h, re.S):
        hm = re.search(r'<h2[^>]*>(.*?)</h2>', sm.group(3), re.S)
        secs.append({'id': sm.group(2), 'title': text(hm.group(1)) if hm else sm.group(2)})
    body = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', h, flags=re.S)
    minutes = max(10, round(len(text(body).split()) / 180 / 5) * 5)   # ~180 words a minute for dense material
    return title, lede, secs, minutes


def academy_header(current):
    links = [('/', 'Home'), ('/modules', 'Modules'), ('/library', 'Library'), ('/tools', 'Tools'), ('/verify', 'Verify')]
    lis = ''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a></li>' for h, t in links)
    return (f'<div class="ac-navwrap"><nav class="ac-nav" aria-label="Academy"><a class="ac-logo" href="/">TrialistMD <span>Academy</span></a>'
            f'<ul>{lis}</ul><a class="ac-who" href="/signin">Sign in</a></nav></div>')


def restyle(h, mod=None, prefix=None, label=None, quiz_n=0, pass_mark=70, course_title=''):
    """Turn a library page into an Academy page. mod is None for a series index page."""
    h = h.replace(f'<a href="{TEXT_EDITION}">Text edition</a>', '')
    h = h.replace(f' A text-only edition of all 39 chapters is in the <a href="{TEXT_EDITION}">reference doc</a>.', '')
    h = h.replace('<nav class="topnav">', '<nav class="topnav"><a href="/library">&larr; Academy library</a>', 1)
    h = re.sub(r'<html\b', '<html data-theme="light"', h, count=1)
    h = h.replace('</head>', FONTS + '<link rel="icon" href="/icon.svg" type="image/svg+xml">'
                  '<link rel="stylesheet" href="/library/academy-theme.css"></head>', 1)
    body_attr = f' data-academy-module="{mod["id"]}"' if mod else ''
    h = re.sub(r'<body([^>]*)>', lambda m: f'<body{m.group(1)}{body_attr}>' + academy_header('/library'), h, count=1)
    if mod:
        strip = (f'<div class="ac-cover"><img src="/library/covers/{mod["id"]}.svg" alt="" width="720" height="220"></div>'
                 f'<div class="ac-meta"><span class="ac-tag {prefix}">{esc(label)}</span><span>{mod["minutes"]} min read</span>'
                 f'<span>{len(mod["sections"])} sections</span><span>{quiz_n}-question quiz</span>'
                 f'<span class="ac-progress" aria-live="polite"><span class="ac-track"><span></span></span><span data-ac-count></span></span></div>'
                 f'<p class="ac-byline">Prepared and reviewed by {esc(REVIEWER)} · Last reviewed {REVIEWED} · '
                 f'Trial figures checked against the primary publications; registry numbers link to ClinicalTrials.gov. '
                 f'Educational content, not clinical or regulatory advice.</p>')
        assert h.count('<div class="vhero"') == 1, mod['id']
        h = h.replace('<div class="vhero"', strip + '<div class="vhero"', 1)
        panel = (f'<section class="ac-quiz" aria-labelledby="ac-quiz-h"><h2 id="ac-quiz-h">Check your understanding</h2>'
                 f'<p>{quiz_n} questions · pass mark {pass_mark}% · counts toward the <strong>{esc(course_title)}</strong> certificate.</p>'
                 f'<p data-ac-status>Sign in with your email to save your progress and earn the certificate.</p>'
                 f'<div class="ac-row"><a class="ac-btn primary" href="/modules/{mod["id"]}/quiz">Start the quiz</a>'
                 f'<a class="ac-btn quiet" href="/library">All library modules</a></div></section>')
        assert h.count('<nav class="vnav"') == 1, mod['id']
        h = h.replace('<nav class="vnav"', panel + '<nav class="vnav"', 1)
    h = link_registry(h)
    h = h.replace('</body>', '<script src="/library/academy.js" defer></script></body>', 1)
    return h


def main():
    build_sources()
    site = os.path.join(ROOT, 'public', 'library')
    content = os.path.join(ROOT, 'content', 'library')
    covers = os.path.join(site, 'covers')
    for d in (site, content, covers):
        os.makedirs(d, exist_ok=True)
    for f in ('academy-theme.css', 'academy.js'):
        shutil.copyfile(os.path.join('site', f), os.path.join(site, f))

    manifest_path = os.path.join(ROOT, 'content', 'manifest.json')
    manifest = json.load(open(manifest_path, encoding='utf-8'))
    manifest['modules'] = [m for m in manifest['modules'] if m.get('kind', 'lesson') != 'library']
    have = {c['id'] for c in manifest['courses']}
    for cid, c in COURSES.items():
        if cid not in have:
            manifest['courses'].append({'id': cid, **c})

    for prefix, src, dst, pat, course, category, series, unit in SERIES:
        target = os.path.join(site, dst)
        os.makedirs(target, exist_ok=True)
        course_title = COURSES[course]['title']
        items = []
        for name in sorted(os.listdir(src)):
            if not name.endswith('.html'):
                continue
            h = open(os.path.join(src, name), encoding='utf-8').read()
            if not name.startswith(pat):
                open(os.path.join(target, name), 'w', encoding='utf-8').write(restyle(h))
                continue
            n = int(re.search(r'(\d+)', name).group(1))
            mid = f'{prefix}-{n:02d}'
            title, lede, secs, minutes = page_info(h)
            qpath = os.path.join('quizzes', f'{mid}.json')
            if not os.path.exists(qpath):
                sys.exit(f'Missing quiz: library-source/{qpath}')
            quiz = map_quiz(h, secs, json.load(open(qpath, encoding='utf-8')))
            label = f'{series} · {unit} {n}'
            mod = {'id': mid, 'title': title, 'category': category, 'series': label, 'minutes': minutes, 'summary': lede,
                   'page': f'/library/{dst}/{name}', 'cover': f'/library/covers/{mid}.svg', 'sections': secs,
                   'passMark': 70, 'references': [], 'quiz': quiz}
            json.dump(mod, open(os.path.join(content, f'{mid}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            open(os.path.join(covers, f'{mid}.svg'), 'w', encoding='utf-8').write(cover_svg(mid, title))
            open(os.path.join(target, name), 'w', encoding='utf-8').write(
                restyle(h, mod, prefix, label, len(quiz), 70, course_title))
            manifest['modules'].append({'id': mid, 'file': f'library/{mid}.json', 'course': course, 'kind': 'library'})
            items.append(mid)
        print(f'{dst}: {len(items)} modules -> public/library/{dst}/')

    json.dump(manifest, open(manifest_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(f'manifest: {len(manifest["modules"])} modules in {len(manifest["courses"])} courses')


if __name__ == '__main__':
    main()
