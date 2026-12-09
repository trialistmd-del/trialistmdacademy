"""Build the More Trial Designs series into designs_out/ (design-01.html … design-12.html and index.html).
Run from library-source:  python build_designs.py   (build_library.py runs it for you)."""
import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'lib'))
sys.path.insert(0, os.path.join(HERE, 'designs'))
from tmd_md import MODS, NMOD, BASE_CSS, EXTRA_CSS, CH_CSS, MD_CSS, E  # noqa: E402

OUT = os.path.join(HERE, 'designs_out')
os.makedirs(OUT, exist_ok=True)

BLURB = {
    1: 'Simple, block and stratified randomisation · minimisation · unequal allocation and the √k rule · TB-PRACTECAL, MAMS-TB',
    2: 'Comprehensive cohort and preference designs · Zelen randomised consent · SPORT',
    3: 'Two drugs in one trial · interaction · ISIS-2, HOPE-3, Physicians\' Health Study, VITAL',
    4: 'AB/BA design · carryover, period effects and washout · sample-size calculator · gabapentin plus nortriptyline',
    5: 'Multiple crossovers in one patient · series of N-of-1 trials · StatinWISE',
    6: '2×2 BE studies · 80–125% and the 90% CI · TOST calculator · replicate designs, ABEL, RSABE and NTI drugs',
    7: 'Totality of evidence · comparative PK and efficacy studies · PLANETRA, HERITAGE · FDA 2025 draft guidance',
    8: 'Single and multiple switches · interchangeability · NOR-SWITCH, VOLTAIRE-X, EGALITY',
    9: 'Shared control · interim arm dropping · seamless phase 2/3 · MAMS-TB, TB-PRACTECAL, RECOVERY',
    10: 'Randomised discontinuation · enriched enrolment randomised withdrawal · sorafenib RDT, FREEDOM',
    11: 'Separating symptomatic and disease-modifying effects · three hierarchical tests · ADAGIO',
    12: 'Cluster randomisation · ICC and the design effect calculator · Nepal chlorhexidine · stepped-wedge rollouts',
}


def index():
    groups = []
    for m, (t, f, g) in MODS.items():
        if not groups or groups[-1][0] != g:
            groups.append((g, []))
        groups[-1][1].append(m)
    shelf = ''
    for g, ms in groups:
        shelf += f'<p class="phase">{E(g)}</p>'
        for m in ms:
            shelf += (f'<a class="vol" href="{MODS[m][1]}"><span class="vn">{m}</span><span><span class="vt" style="display:block">{E(MODS[m][0])}</span>'
                      f'<span class="vc" style="display:block">{E(BLURB[m])}</span></span><span class="badge live">Module</span></a>')
    head = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            '<title>More Trial Designs · TrialistMD</title>'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&family=Newsreader:opsz,wght@6..72,500;6..72,600&display=swap">'
            f'<style>{BASE_CSS}{EXTRA_CSS}{CH_CSS}{MD_CSS}</style></head><body>')
    body = ('<div class="wrap"><header class="topbar"><a class="brand" href="index.html">TrialistMD <span>More Trial Designs</span></a>'
            '<nav class="topnav"><a href="index.html" aria-current=page>All modules</a></nav></header>'
            f'<div class="vhero"><p class="volno">A SERIES IN {NMOD} MODULES · ALLOCATION · EFFICIENT COMPARISONS · GENERICS AND BIOSIMILARS · ADAPTIVE SELECTION · GROUPS</p>'
            '<h1>More Trial Designs: Beyond the Standard Parallel-Group Trial</h1>'
            '<p class="lede">Randomisation and stratification, preference and Zelen designs, factorial, crossover and N-of-1 trials, bioequivalence, '
            'biosimilar and switching studies, drop-the-arm and multi-arm multi-stage designs, randomised withdrawal, delayed-start, cluster and stepped-wedge trials. '
            'Each module introduces the design, then reads it through real trials and their published results.</p>'
            '<p class="disc">Trial results are quoted from the cited primary publications. Diagrams and worked numbers that are not trial data are labelled.</p></div>'
            '<div class="callout"><b>How each module works.</b> A plain-language introduction and a design diagram come first, then when to use the design, real trials with their key numbers '
            'and a "design lesson", a calculator where one helps, the traps to watch for and a reading checklist.</div>'
            f'<div class="shelf">{shelf}</div>'
            '<p class="fnote" style="margin-top:32px">Educational reference for trialistmd.com. Checked December 2026.</p></div>')
    return head + body + '</body></html>'


def main():
    for m in MODS:
        try:
            mod = importlib.import_module(f'd{m:02d}')
        except ModuleNotFoundError:
            print('skip', m)
            continue
        h = mod.build()
        open(os.path.join(OUT, MODS[m][1]), 'w', encoding='utf-8').write(h)
        print(m, len(h))
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(index())
    print('index ok')


if __name__ == '__main__':
    main()
