# Library source

Source for the three reference series shown on the Academy website (Modules and Library pages)
and published as Claude artifacts. Each volume is also an Academy module with a quiz and counts
toward its series certificate.

| Series (course) | Built into | Edit these files |
|---|---|---|
| Oncology Trial Designs, 13 volumes | `out/` | `vols/v01.py` … `vols/v13.py` (Vol. 10: `lib/vol10_base.html`); shared look `lib/tmd.py`, `lib/base.css`, `lib/base.js` |
| Non-oncology Trial Designs, 16 volumes | `out_no/` | `vols_no/n01.py` … `n16.py`; trial narratives `narr/t01.py` … `t16.py`; shared look `lib/tmd_no.py` |
| Regulatory Approval Pathways, 10 modules | `rap2/` | `rap_mods/r01.py` … `r10.py`, case stories `rap_mods/stories.py`, `rap_mods/expand.py`; shared look `lib/tmd_rap.py` |
| Quizzes (all 39) | — | `quizzes/onc-01.json` … `reg-10.json` (5–10 questions each; `answer` is the 0-based index of the right option) |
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

`build_library.py` rebuilds the three series, restyles every page in the Academy design (header, cover,
reading progress, quiz panel), writes `../public/library/`, writes one module file per volume to
`../content/library/`, and lists every volume in `../content/manifest.json` under its course.
Commit the changed files; Vercel then publishes them. Easiest route: ask Claude to make the change.
