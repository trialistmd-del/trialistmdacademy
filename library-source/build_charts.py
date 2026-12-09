"""Build the Reading Trial Charts series into charts_out/ (chart-01.html … chart-14.html and index.html).
Run from library-source:  python build_charts.py   (build_library.py runs it for you)."""
import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'lib'))
sys.path.insert(0, os.path.join(HERE, 'charts'))
from tmd_ch import MODS, NMOD, BASE_CSS, EXTRA_CSS, CH_CSS, E  # noqa: E402

OUT = os.path.join(HERE, 'charts_out')
os.makedirs(OUT, exist_ok=True)

BLURB = {
    1: 'Analysis sets · linear vs log axes · SD, SE and 95% CI · truncated axes · relative vs absolute risk',
    2: 'Steps and censoring ticks · median and its CI · number at risk · follow-up · the unreliable tail',
    3: 'Log-rank and HR · proportional hazards · delayed separation and crossing curves · RMST and milestones',
    4: 'Subgroup forest plots · interaction tests · box size and weight · meta-analysis diamonds',
    5: '1 − KM versus cumulative incidence · competing risks · cumulative event curves',
    6: 'Best % change · RECIST 1.1 lines at −30% and +20% · colour by best response · what a waterfall hides',
    7: 'One lane per patient · response onset and duration · ongoing arrows · reasons for stopping',
    8: 'Tumour size over time per patient · pseudoprogression · duration of response among responders',
    9: 'Linear and semi-log concentration-time · Cmax, Tmax, AUC, half-life · dose proportionality · Emax curves',
    10: 'Exposure quartiles · logistic E-R curves · therapeutic window · confounding by clearance',
    11: 'AE dot plot with risk differences · butterfly bars · grade heat maps · eDISH and Hy\'s law',
    12: 'Enrolment, allocation, follow-up, analysis · CONSORT 2025 · reading drop-out and imbalance',
    13: 'Mean change with CIs · spaghetti plots · cumulative distribution (responder) curves',
    14: 'Group-sequential efficacy and futility boundaries · Bayesian posteriors · funnel plots',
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
            '<title>Reading Trial Charts · TrialistMD</title>'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&family=Newsreader:opsz,wght@6..72,500;6..72,600&display=swap">'
            f'<style>{BASE_CSS}{EXTRA_CSS}{CH_CSS}</style></head><body>')
    body = ('<div class="wrap"><header class="topbar"><a class="brand" href="index.html">TrialistMD <span>Reading Trial Charts</span></a>'
            '<nav class="topnav"><a href="index.html" aria-current=page>All modules</a></nav></header>'
            f'<div class="vhero"><p class="volno">A SERIES IN {NMOD} MODULES · SURVIVAL · ONCOLOGY RESPONSE · DOSE, PK AND SAFETY · DESIGN AND FLOW</p>'
            '<h1>Reading Trial Charts: How to Read the Figures in Trial Papers</h1>'
            '<p class="lede">Kaplan-Meier curves, forest plots, waterfall, swimmer and spider plots, concentration-time and exposure-response curves, '
            'safety graphics, CONSORT diagrams, interim boundaries and Bayesian plots. Each module has an annotated example, a step-by-step reading guide, '
            'worked numbers, common traps and a quiz.</p>'
            '<p class="disc">All figures use simulated data made for teaching; definitions follow the cited guidelines.</p></div>'
            '<div class="callout"><b>How each module works.</b> Numbered black markers on the main figure match a numbered reading guide underneath. '
            'Then come worked examples with real arithmetic, the traps that catch experienced readers, and a checklist of questions to ask of any published version of the chart.</div>'
            f'<div class="shelf">{shelf}</div>'
            '<p class="fnote" style="margin-top:32px">Educational reference for trialistmd.com. Checked December 2026.</p></div>')
    return head + body + '</body></html>'


def main():
    for m in MODS:
        try:
            mod = importlib.import_module(f'c{m:02d}')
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
