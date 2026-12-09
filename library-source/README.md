# Library source

Source for the five reference series shown on the Academy website (Modules and Library pages)
and published as Claude artifacts. Each volume is also an Academy module with a quiz and counts
toward its series certificate.

| Series (course) | Built into | Edit these files |
|---|---|---|
| Oncology Trial Designs, 13 volumes | `out/` | `vols/v01.py` … `vols/v13.py` (Vol. 10: `lib/vol10_base.html`); shared look `lib/tmd.py`, `lib/base.css`, `lib/base.js` |
| Non-oncology Trial Designs, 16 volumes | `out_no/` | `vols_no/n01.py` … `n16.py`; trial narratives `narr/t01.py` … `t16.py`; shared look `lib/tmd_no.py` |
| Regulatory Approval Pathways, 10 modules | `rap2/` | `rap_mods/r01.py` … `r10.py`, case stories `rap_mods/stories.py`, `rap_mods/expand.py`; shared look `lib/tmd_rap.py` |
| Reading Trial Charts, 14 modules | `charts_out/` | `charts/c01.py` … `c14.py`; shared chart toolkit `lib/tmd_ch.py`. All figures are drawn from simulated data generated with fixed seeds |
| More Trial Designs, 12 modules | `designs_out/` | `designs/d01.py` … `d12.py`; helpers `lib/tmd_md.py` (trial fact cards, bar charts of published results); quizzes `quizzes/make_mtd.py`. Trial results are quoted from the cited primary publications |
| Quizzes (all 53) | — | `quizzes/onc-01.json` … `reg-10.json` (5–10 questions each; `answer` is the 0-based index of the right option). Chart quizzes: edit `quizzes/make_chr.py`, then run it to write `chr-01.json` … `chr-14.json` |
| Cover illustrations | — | `covers.py` (one motif per volume) |
| Academy look on library pages | — | `site/academy-theme.css`, `site/academy.js` |

## Rebuild

```
cd library-source
pip install -r requirements.txt     (first time only: numpy, scipy)
python build_library.py
cd ..
npm run check:content
```

`build_library.py` rebuilds the five series, restyles every page in the Academy design (header, cover,
reading progress, quiz panel), writes `../public/library/`, writes one module file per volume to
`../content/library/`, and lists every volume in `../content/manifest.json` under its course.
Commit the changed files; Vercel then publishes them. Easiest route: ask Claude to make the change.
