import sys, importlib
sys.path.insert(0, './lib'); sys.path.insert(0, './rap_mods')
from tmd_rap import MODS
import expand; expand.install()
OUT = './rap2/'
for m in MODS:
    h = importlib.import_module(f'r{m:02d}').build()
    open(OUT + MODS[m][1], 'w').write(h); print(m, len(h))

t = open('./lib/index_base.html').read()
head = t[:t.find('<div class="wrap">')].replace('<title>TrialistMD Design Library</title>', '<title>Regulatory Approval Pathways · TrialistMD</title>')
shelf = [('Foundations', [(1, 'Approval standards and expedited programmes', 'Full, accelerated and conditional approval · BTD, fast track, priority, PRIME, SAKIGAKE · programme screen')]),
         ('Timelines', [(2, 'Review clocks · submission to approval', 'PDUFA goal dates · priority, voucher, BTD, RTOR, Orbis, major amendment · calculator for 8 agencies'),
                        (3, 'Sponsor meetings · FDA and other agencies', 'Type A, B, B-EOP, C, D, INTERACT · EMA, MHRA, PMDA, NMPA, CDSCO, TGA, ANVISA · date calculators'),
                        (4, 'Eight agencies compared', 'Clocks, fees, accelerated mechanisms, reliance (Orbis, Access, IRP, Rule 101, AREE)')]),
         ('Global development', [(5, 'Regional requirements for global trials', 'China: Chinese PK, safety run-in, consistency cohort, HGR · Japan: Japanese Phase 1 before Phase 3 · India · Brazil · UK')]),
         ('Dose', [(6, 'Dose justification · Project Optimus', 'Ponatinib: suspension and OPTIC · Sotorasib 960 vs 240 mg')]),
         ('Accelerated approval: full case histories', [(7, 'Oncology', 'Bevacizumab · Olaratumab · Belantamab · Melflufen · Umbralisib · Copanlisib · Sotorasib · Osimertinib'),
                                                        (8, 'Outside oncology', 'Makena · Aducanumab · Voxelotor · Lecanemab')]),
         ('Tracks', [(9, 'Oncology track · evidence by phase', 'Single-arm ORR, tissue-agnostic, RTOR, Orbis · exact binomial design calculator'),
                     (10, 'Non-oncology track · evidence by phase', 'Replicate Phase 3, dupilumab, rare disease · two-trial calculator')])]
s = ''
for ph, mods in shelf:
    s += f'<p class="phase">{ph}</p>'
    for n, ti, tr in mods:
        s += (f'<a class="vol" href="rap-{n:02d}.html"><span class="vn">{n}</span><span><span class="vt" style="display:block">{ti}</span>'
              f'<span class="vc" style="display:block">{tr}</span></span><span class="badge live">Module</span></a>')
gloss = [('AA', 'Accelerated approval (FDA): approval on a surrogate or intermediate endpoint; confirmatory trial required.'), ('Access Consortium', 'TGA, Health Canada, HSA, Swissmedic and MHRA work-sharing.'),
         ('AREE', 'ANVISA’s equivalent foreign regulatory authority (IN 289/2024).'), ('BTD', 'Breakthrough therapy designation.'), ('CMA', 'EU conditional marketing authorisation; valid one year, renewable.'),
         ('Consistency (Method 1)', 'Japanese check that the local effect is at least half the overall effect with ≥80% probability.'), ('CRL', 'Complete response letter.'),
         ('Day-74 letter', 'FDA letter on filing-review issues.'), ('Ethnobridging', 'Phase 1 in, e.g., Chinese- or Japanese-born volunteers at a Western site.'), ('FDORA', 'Food and Drug Omnibus Reform Act 2022.'),
         ('HGR', 'Human genetic resources (China).'), ('ILAP / IRP', 'MHRA Innovative Licensing and Access Pathway / International Recognition Procedure.'), ('J-Ph1', 'Phase 1 study in Japanese participants.'),
         ('MRCT', 'Multiregional clinical trial (ICH E17).'), ('PRIME', 'EMA PRIority MEdicines.'), ('PRV', 'Priority review voucher.'), ('RTOR', 'Real-Time Oncology Review.'),
         ('Safety run-in', 'A first cohort of patients (e.g., Chinese or Japanese) treated and reviewed for safety and PK before further enrolment.'), ('WRO', 'Written response only.')]
gl = '<dl style="margin-top:12px">' + ''.join(f'<dt style="font-weight:600;margin-top:8px">{a}</dt><dd style="margin:2px 0 0;color:var(--muted)">{b}</dd>' for a, b in gloss) + '</dl>'
nxt = ('<ul><li><b>PDUFA VIII.</b> PDUFA VII covers FY2023–2027; the PDUFA VIII commitment letter was released in August 2026 (public meeting 16 Sep 2026). Goal dates may change from October 2027.</li>'
       '<li><b>Accelerated approval guidance.</b> The December 2024 and January 2025 drafts may be finalised.</li><li><b>China HGR.</b> NHC consultation draft of 8 May 2026.</li>'
       '<li><b>Brazil.</b> ANVISA reliance amendment of 6 May 2026.</li><li><b>Sotorasib.</b> New confirmatory requirement due February 2028.</li></ul>')
body = ('<div class="wrap"><header class="topbar"><a class="brand" href="index.html">TrialistMD <span>Regulatory Approval Pathways</span></a><nav class="topnav"><a href="index.html" aria-current=page>All modules</a></nav></header>'
        '<div class="vhero"><p class="volno">A SERIES IN 10 MODULES · ONCOLOGY AND NON-ONCOLOGY</p><h1>Regulatory Approval Pathways, Explained Through Real Drugs</h1>'
        '<p class="lede">How a drug moves from submission to approval at eight regulators (FDA, EMA, MHRA, PMDA, NMPA, TGA, CDSCO, ANVISA): review clocks and meeting timelines with calculators, regional requirements for China and Japan, dose justification, and the full Phase 2 → Phase 3 story of every major accelerated approval that failed or succeeded.</p>'
        '<p style="background:var(--warn-soft);color:var(--warn);font-size:.85rem;padding:7px 12px;border-radius:8px">Educational reference only; not regulatory advice; verify against current agency guidance.</p></div>'
        '<div class="callout"><b>Each module</b> has a primer, an interactive calculator, chapters or case histories with schematics, timelines, fact sheets and charts, and references. Trial figures are checked against PubMed abstracts (DOIs given) and regulatory facts against agency pages, December 2026.</div>'
        f'<div class="shelf">{s}</div><section class="part"><p class="eyebrow">Reference</p><h2>Glossary</h2>{gl}</section>'
        f'<section class="part"><p class="eyebrow">Horizon</p><h2>What changes next</h2>{nxt}</section>'
        '<p class="fnote" style="margin-top:32px">Educational reference for trialistmd.com. Data checked 2 December 2026.</p></div>')
open(OUT + 'index.html', 'w').write(head + body + '</body></html>'); print('index ok')
