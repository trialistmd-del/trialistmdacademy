from tmd_ch import *  # noqa


def box(x, y, w, h, lines, cls='sb', bold_first=True):
    o = f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="8"/>'
    for i, t in enumerate(lines):
        c = 'st b' if (i == 0 and bold_first) else ('st s' if t.startswith('·') else 'st')
        o += f'<text class="{c}" x="{x + w / 2}" y="{y + 18 + i * 15}">{E(t)}</text>'
    return o


def arrow(x1, y1, x2, y2):
    return (f'<path class="sa" d="M{x1},{y1} L{x2},{y2}"/>'
            f'<path class="ahp" d="M{x2 - 4},{y2 - 7} L{x2},{y2} L{x2 + 4},{y2 - 7} Z"/>' if x1 == x2 else
            f'<path class="sa" d="M{x1},{y1} L{x2},{y2}"/><path class="ahp" d="M{x2 - 7},{y2 - 4} L{x2},{y2} L{x2 - 7},{y2 + 4} Z"/>')


def stage(y, label):
    return (f'<rect x="4" y="{y}" width="22" height="104" rx="6" fill="var(--accent-soft)"/>'
            f'<text class="st b" transform="translate(19 {y + 52}) rotate(-90)" style="fill:var(--accent);font-size:11px">{label}</text>')


def fig_consort():
    W, H = 680, 640
    o = []
    o.append(stage(14, 'ENROLMENT'))
    o.append(box(220, 14, 240, 40, ['Assessed for eligibility (n = 812)'], cls='sb key'))
    o.append(f'<path class="sa" d="M340,54 V112"/>')
    o.append(f'<path class="sa" d="M340,80 H470"/><path class="ahp" d="M463,76 L470,80 L463,84 Z"/>')
    o.append(box(470, 58, 202, 78, ['Excluded (n = 292)', '· Did not meet criteria (n = 210)', '· Declined to take part (n = 54)', '· Other reasons (n = 28)'], cls='sb note'))
    o.append(box(250, 112, 180, 34, ['Randomised (n = 520)'], cls='sb end'))
    o.append(stage(150, 'ALLOCATION'))
    o.append('<path class="sa" d="M340,146 V168 H170 V180 M340,168 H510 V180"/>')
    o.append(box(40, 180, 260, 70, ['Allocated to drug (n = 261)', '· Received drug (n = 258)', '· Did not receive it (n = 3: withdrew consent)'], cls='sb a1'))
    o.append(box(380, 180, 260, 70, ['Allocated to placebo (n = 259)', '· Received placebo (n = 259)', ''], cls='sb a2'))
    o.append(stage(286, 'FOLLOW-UP'))
    o.append('<path class="sa" d="M170,250 V286 M510,250 V286"/>')
    o.append(box(40, 286, 260, 104, ['Discontinued treatment (n = 41)', '· Adverse event (n = 22)', '· Lack of efficacy (n = 6)', '· Withdrew consent (n = 9)', '· Lost to follow-up (n = 4)'], cls='sb a1'))
    o.append(box(380, 286, 260, 104, ['Discontinued treatment (n = 25)', '· Adverse event (n = 6)', '· Lack of efficacy (n = 11)', '· Withdrew consent (n = 5)', '· Lost to follow-up (n = 3)'], cls='sb a2'))
    o.append(stage(430, 'ANALYSIS'))
    o.append('<path class="sa" d="M170,390 V430 M510,390 V430"/>')
    o.append(box(40, 430, 260, 88, ['Analysed, primary ITT (n = 261)', '· Per-protocol set (n = 214)', '· Safety set, any dose (n = 258)', '· Primary outcome missing (n = 13)'], cls='sb a1'))
    o.append(box(380, 430, 260, 88, ['Analysed, primary ITT (n = 259)', '· Per-protocol set (n = 231)', '· Safety set, any dose (n = 259)', '· Primary outcome missing (n = 8)'], cls='sb a2'))
    for x, y, k in ((205, 34, 1), (478, 46, 2), (232, 129, 3), (312, 204, 4), (312, 320, 5), (312, 474, 6)):
        o.append(f'<g class="mk"><circle cx="{x}" cy="{y}" r="11"/><text x="{x}" y="{y + 4}">{k}</text></g>')
    return f'<svg class="chart schem" viewBox="0 0 {W} 540" role="img" aria-label="CONSORT flow diagram">' + ''.join(o) + '</svg>'


def fig_attrition():
    wk = [0, 4, 8, 12, 16, 20, 24]
    d = [100, 96, 92, 89, 87, 85, 84.3]
    p = [100, 99, 97, 95, 93, 91, 90.3]
    a = Ax(H=300, xlim=(-1, 25), ylim=(70, 100), l=64)
    a.axes(xticks=wk, yticks=range(70, 101, 5), yfmt=lambda v: f'{v:g}%', xlabel='Weeks since randomisation', ylabel='Still on randomised treatment')
    a.path(wk, d, color=C1); a.path(wk, p, color=C2)
    for w, v1, v2 in zip(wk, d, p):
        a.dot(w, v1, color=C1, r=3.5); a.dot(w, v2, color=C2, r=3.5)
    a.legend([(C1, 'Drug', 'line'), (C2, 'Placebo', 'line')], x=a.l + 14, y=a.Y(76))
    a.text(24, 87.6, '6-point gap, mostly adverse events', anchor='end', cls='lbl')
    return a.svg('Treatment discontinuation over time')


def build():
    toc = [('what', '01', 'Why the flow diagram matters', 'Who entered, who stayed, who was analysed'),
           ('read', '02', 'Read it box by box', 'An annotated example'),
           ('flags', '03', 'Red flags', 'Imbalance, attrition and analysis sets'),
           ('consort25', '04', 'CONSORT 2025', 'What changed in the guideline'),
           ('traps', '05', 'Checklist', 'Questions for any flow diagram')]
    body = part('what', 'Concept', 'Why the flow diagram matters',
        col('<p>Every randomised trial report should include a <b>CONSORT flow diagram</b>: a box-and-arrow chart tracing participants from screening to the final analysis, arm by arm. It is often the least-read figure in a paper and one of the most revealing. It tells you how selected the population was, whether randomisation held, whether drop-out differed between arms, and how many patients each analysis actually used.</p>'))
    body += part('read', 'Annotated example', 'Read it box by box',
        figure('CONSORT flow diagram of a simulated 24-week placebo-controlled trial', fig_consort(), 'Simulated numbers, made for teaching.', sim=False),
        keyed([('Screened.', 'Everyone assessed for eligibility. A large gap between screened and randomised can mean a narrow, unrepresentative population.'),
               ('Excluded, with reasons.', '292 of 812 (36%) were not randomised, mostly because they failed eligibility criteria. Ask which criteria excluded most: they define who the result applies to.'),
               ('Randomised: the anchor number.', 'Every later number should add up back to 520. Intention-to-treat analysis keeps all of them in their assigned arm.'),
               ('Allocated versus received.', '3 patients in the drug arm never received a dose. They stay in the ITT analysis but leave the safety set.'),
               ('Discontinuations, by reason and arm.', '41 stopped drug versus 25 placebo. The reasons differ: 22 vs 6 for adverse events, 6 vs 11 for lack of efficacy. That pattern is informative (see below).'),
               ('Analysis sets.', 'ITT 261/259, per-protocol 214/231, safety 258/259. The primary analysis should be on the pre-specified set, and missing primary outcomes (13 vs 8) need a stated handling method.')]))
    body += part('flags', 'Interpretation', 'Red flags in a flow diagram',
        figure('Proportion still on randomised treatment, by visit', fig_attrition()),
        steplist([('Numbers that do not add up', 'Boxes should reconcile with the randomised total in each arm. Unexplained losses suggest sloppy reporting or hidden exclusions.'),
                  ('Differential drop-out', 'More adverse-event withdrawals on drug and more lack-of-efficacy withdrawals on placebo are expected, but they mean the patients remaining at week 24 differ between arms. Completer analyses are then biased.'),
                  ('Unblinding by side effects', 'If the drug causes noticeable effects (rash, dry mouth, diarrhoea), patients and investigators may guess the arm, which can bias subjective outcomes.'),
                  ('Per-protocol much smaller than ITT', 'Here 47 drug patients but only 28 placebo patients leave the per-protocol set: a per-protocol result can look very different and is no longer randomised.'),
                  ('Post-randomisation exclusions', '"Modified ITT" sets that drop patients after randomisation (no post-baseline assessment, protocol violations) can break the balance randomisation created.')]))
    body += part('consort25', 'Reporting standard', 'CONSORT 2025: what changed',
        col('<p>The CONSORT statement was first published in 1996 and updated in 2001, 2010 and, most recently, in <b>April 2025</b>, published simultaneously in several journals including the BMJ, Lancet, JAMA, PLOS Medicine and Nature Medicine. CONSORT 2025 has a <b>30-item checklist</b> plus the participant flow diagram. It added seven items, revised three, removed one, folded in content from the Harms, Outcomes and Non-pharmacological Treatment extensions, and added a new section on <b>open science</b> (registration, protocol and statistical analysis plan access, data sharing, funding and conflicts).</p>',
            '<p>For readers, the flow diagram\'s four stages (enrolment, allocation, follow-up, analysis) remain the backbone. Check that the paper follows the version in force when it was written; trials reported before 2025 will cite CONSORT 2010.</p>'))
    body += part('traps', 'Use it', 'A checklist for any flow diagram',
        checklist(['How many were screened, how many randomised, and why were the rest excluded?', 'Do the numbers in every box add up to the randomised total in each arm?',
                   'How many received the allocated treatment, and how many crossed over?', 'Are discontinuations given by reason and by arm, and do they differ?',
                   'Which analysis set is primary, and how many patients have missing primary outcome data?', 'Are post-randomisation exclusions explained and balanced?']),
        refs(['Hopewell S, et al. CONSORT 2025 statement: updated guideline for reporting randomised trials. <i>BMJ</i> 2025;389:e081123.',
              'Schulz KF, Altman DG, Moher D, for the CONSORT Group. CONSORT 2010 statement: updated guidelines for reporting parallel group randomised trials. <i>BMJ</i> 2010;340:c332.',
              'Hollis S, Campbell F. What is meant by intention to treat analysis? Survey of published randomised controlled trials. <i>BMJ</i> 1999;319:670–674.',
              'ICH E9(R1). Addendum on estimands and sensitivity analysis in clinical trials. 2019.']))
    return page(12, 'The CONSORT Flow Diagram: Following Every Patient',
                'How to read a CONSORT participant-flow diagram stage by stage, which red flags to look for (imbalance, differential drop-out, shrinking analysis sets), and what changed in the CONSORT 2025 statement.',
                toc, body)
