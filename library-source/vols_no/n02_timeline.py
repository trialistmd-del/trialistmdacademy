import sys; sys.path.insert(0, './lib')
from tmd_no import *

ANSM = 'ANSM chronology of trial BIA-102474-101 (27 January 2016)'

def primer_patterns():
    s = '<h3 id="arrangements">How SAD and MAD are arranged in time</h3>' + col(
        'A SAD part and a MAD part can be run in four ways. The difference is <b>when the first multiple-dose cohort is allowed to start</b>, and that decision controls both speed and risk. The six trials in this volume use different arrangements; the table below says which, and what the evidence for the timing is.')
    s += gantt('Four ways to arrange SAD and MAD (schematic, not to scale)', [
        ('A · Separate studies', 'SAD study', 0, 30, 1, 'study 1'),
        ('', 'MAD study (new protocol)', 42, 72, 3, 'study 2'),
        ('B · One protocol, sequential', 'SAD part', 0, 30, 1, 'all SAD cohorts'),
        ('', 'MAD part', 31, 61, 3, 'starts when SAD ends'),
        ('C · One protocol, overlapping', 'SAD part', 0, 30, 1, 'continues upward'),
        ('', 'MAD part', 20, 50, 2, 'starts mid-SAD'),
        ('D · Same participants', 'single dose', 0, 6, 1, ''),
        ('', 'then repeated doses', 8, 38, 3, 'same people continue'),
    ], 0, 100, [], note='Each pair of bars is one arrangement: blue = single ascending dose, green or orange = multiple ascending dose. Pattern C (orange) is fastest but starts repeated dosing before the single-dose range is complete.', label_w=250)
    s += table(['Arrangement', 'What happens', 'Example in this volume', 'Evidence for the timing'], [
        ['A · Separate studies', 'Two protocols; MAD population can differ (e.g. patients)', 'Evolocumab: Phase 1a (56 healthy adults, single dose) and Phase 1b (57 statin-treated patients, multiple doses)', 'Two studies in one paper; Phase 1b registered as NCT01133522 (start June 2010). Phase 1a dates not available, so the gap or overlap cannot be stated'],
        ['B · One protocol, sequential', 'Single-dose stage completes, then multiple-dose stage', 'Inclisiran: single-dose phase (6 cohorts) followed by multiple-dose phase (6 cohorts)', 'Paper: "two stages — a single-dose phase … followed by a multiple-dose phase"'],
        ['C · One protocol, staggered overlap', 'MAD begins while the top SAD cohorts are still being dosed', 'BIA 10-2474: MAD cohort 1 (2.5 mg) dosed 6–15 Oct 2015, while SAD cohort 8 (100 mg) was dosed on 9 Oct', 'ANSM dated chronology'],
        ['Three parts in one protocol', 'SAD and MAD in volunteers, then a patient part', 'Tirzepatide: SAD and 4-week MAD in healthy subjects, followed by a 4-week Phase 1b in type 2 diabetes', 'Paper says the patient part followed; it does not say whether SAD and MAD overlapped'],
        ['SAD only', 'No MAD part', 'TGN1412 (one cohort dosed); nusinersen (four sequential single-dose groups, then an open-label extension)', 'Papers'],
    ])
    s += '<p class="fnote">Pattern D (same participants moving from single to repeated dosing) is not used by any of the six trials here; it appears in some peptide and rare-disease programmes. "Not reported" means the source does not say, not that it did not happen.</p>'
    return s

def tl_tgn():
    return col(
        '<b>Arrangement: one single-dose cohort, nothing else.</b> Only one cohort was ever dosed. On the trial day, eight healthy men were randomized double-blind: six received TGN1412 and two placebo, as a single intravenous dose. According to the lead author, doses were given about 10 minutes apart, so all eight had been dosed before the first reaction appeared within 90 minutes. There was no sentinel pair dosed a day ahead, and no MAD part was reached.',
        '<b>Order of events:</b> all eight dosed (same morning, about 10-minute intervals) → cytokine release in all six active participants within 90 minutes → critical illness at 12–16 hours → lymphocyte and monocyte depletion within 24 hours → intensive care; all six survived.') + callout(
        '<b>What sentinel dosing would have changed.</b> With one active and one placebo participant dosed first and watched for 24 hours or more, the reaction would have appeared in one person before anyone else was dosed.')

def tl_bia():
    rows = [
        ('SAD cohort 1 · 0.25 mg', 'sentinel 1+1, rest next day', 0, 1, 1, '9–10 Jul 2015'),
        ('SAD cohort 2 · 1.25 mg', '8 dosed together', 33, 33, 1, '11 Aug'),
        ('SAD cohort 3 · 2.5 mg', '', 41, 41, 1, '19 Aug'),
        ('SAD cohort 4 · 5 mg', '', 48, 48, 1, '26 Aug'),
        ('SAD cohort 5 · 10 mg', '', 56, 56, 1, '3 Sep'),
        ('SAD cohort 6 · 20 mg', '', 69, 69, 1, '16 Sep'),
        ('SAD cohort 7 · 40 mg', '', 83, 83, 1, '30 Sep'),
        ('SAD cohort 8 · 100 mg', '', 92, 92, 1, '9 Oct'),
        ('MAD cohort 1 · 2.5 mg/day', '10 days', 89, 98, 3, '6–15 Oct (overlaps SAD 8)'),
        ('Food part · 40 mg fasting', '12 volunteers', 104, 104, 'n' if False else 3, '21 Oct'),
        ('MAD cohort 2 · 5 mg/day', '10 days', 111, 120, 3, '28 Oct–6 Nov'),
        ('Food part · 40 mg fed', 'same 12', 124, 124, 3, '10 Nov'),
        ('MAD cohort 3 · 10 mg/day', '10 days', 131, 140, 3, '17–26 Nov'),
        ('MAD cohort 4 · 20 mg/day', '10 days', 153, 162, 3, '9–18 Dec'),
        ('MAD cohort 5 · 50 mg/day', 'started 6 Jan 2016', 181, 186, 2, 'symptoms 10 Jan; stopped 11 Jan'),
    ]
    g = gantt('BIA 10-2474: when each part was dosed (July 2015 to January 2016)', rows, -8, 192,
              [(-8, 'Jul'), (23, 'Aug'), (54, 'Sep'), (84, 'Oct'), (115, 'Nov'), (145, 'Dec'), (176, 'Jan 16')],
              note='Dates from the ' + ANSM + '. Blue: single ascending dose (8 cohorts of 8: 6 active, 2 placebo). Green: multiple ascending dose (8 per cohort: 6 active, 2 placebo, once daily for 10 days) and the food-interaction part (12 volunteers, 40 mg fasted then fed). Orange: the 50 mg cohort. Bars show dosing days only, not follow-up.', label_w=230)
    return col(
        '<b>Arrangement: one combined protocol with staggered overlap (pattern C).</b> The protocol was a "combined single and multiple ascending dose study including food interaction". The parts were not strictly sequential: the first MAD cohort (2.5 mg daily) began on 6 October 2015, three days <i>before</i> the last SAD cohort received 100 mg on 9 October. The food-interaction part (40 mg fasted on 21 October, fed on 10 November) ran between MAD cohorts 1 and 3. MAD cohorts then followed one after another, each 10 days of dosing, 2.5 → 5 → 10 → 20 mg.',
        '<b>Sentinels.</b> Only SAD cohort 1 used a sentinel pair: one active and one placebo participant on 9 July, the other six 24 hours later. According to ANSM, the next seven SAD cohorts were each dosed at the same time.',
        '<b>The final step.</b> The 50 mg MAD cohort started on 6 January 2016, 19 days after cohort 4 ended. The first participant developed symptoms on 10 January (day 5) and was hospitalised that evening; the trial was stopped on 11 January, and five more participants on the drug were hospitalised between 13 and 15 January.') + g + col(
        'Counting active participants before the 50 mg cohort: 48 in SAD (8 cohorts × 6), 12 in the food part and 24 in MAD cohorts 1–4 (4 × 6) = 84, which matches the 84 reported by Kerbrat and colleagues (calculated).')

def tl_evo():
    return col(
        '<b>Arrangement: two separate studies (pattern A).</b> The paper reports two randomized, double-blind, placebo-controlled studies, each with its own population. <b>Phase 1a</b> gave a single dose to 56 healthy adults in seven cohorts (five subcutaneous, two intravenous). <b>Phase 1b</b> gave repeated doses to 57 patients with hypercholesterolaemia on statins.',
        '<b>Order inside Phase 1b.</b> According to the registry entry (NCT01133522), patients on low-to-moderate statin doses were randomized 1:3 (placebo : evolocumab) and enrolled sequentially into five dose-escalation cohorts: 14 mg weekly ×6, 35 mg weekly ×6, 140 mg every 2 weeks ×3, 280 mg every 2 weeks ×3, then 420 mg every 4 weeks ×2. Two further cohorts tested 140 mg every 2 weeks ×3 in patients on high-dose statins (1:3) and in heterozygous FH (1:2). The registry gives a start of June 2010 and completion in September 2011.',
        '<b>What cannot be stated.</b> Phase 1a dates are not in the abstract or a registry entry found, so whether Phase 1b started after Phase 1a was complete, or overlapped it, cannot be confirmed from the accessible sources.') + schem('Evolocumab: two studies, two populations', [
        [B('Phase 1a · separate study', '56 healthy adults · single dose', '5 SC cohorts (7–420 mg) + 2 IV cohorts (21, 420 mg)', c='a1'),
         B('Phase 1b · separate study (NCT01133522)', '57 patients on statins · repeated SC doses', 'cohorts 1→5 escalated sequentially; cohorts 6–7 special populations', c='a3')],
        [B('Timing between the two studies not reported in accessible sources', c='note')],
    ])

def tl_inc():
    return col(
        '<b>Arrangement: one protocol, two stages in sequence (pattern B).</b> The paper describes "two stages — a single-dose phase (with ascending doses for sequential cohorts…), followed by a multiple-dose phase". The study was randomized, single-blind and placebo-controlled, with a prospectively defined adaptive design: a safety review committee could change dosing regimens, evaluation schedules and follow-up for later cohorts on the basis of the participants already enrolled.',
        '<b>Stage 1, single dose.</b> Six cohorts of four (randomized 3:1): 25, 100, 300, 500 and 800 mg, with two cohorts at 800 mg; 18 on inclisiran and 6 on placebo. Planned follow-up 56 days.',
        '<b>Stage 2, multiple doses.</b> Six cohorts of four to eight (3:1): 125 mg weekly ×4; 250 mg every 2 weeks for 4 weeks; 300 mg monthly ×2 (two cohorts, one on a statin); 500 mg monthly ×2 (two cohorts, one on a statin). Planned follow-up up to 84 days, with pharmacodynamics followed to day 196. No participant took part in more than one cohort.') + schem('Inclisiran: stage 1 then stage 2', [
        [B('Stage 1 · single ascending dose', '6 cohorts × 4 (3:1) · 25 → 100 → 300 → 500 → 800 mg (×2)', 'follow-up 56 days', c='a1')],
        [B('Safety review committee', 'adaptive changes to later cohorts', c='note')],
        [B('Stage 2 · multiple doses', '6 cohorts of 4–8 (3:1) · weekly, 2-weekly or monthly; ± statin', 'follow-up ≤ 84 days (PD to day 196)', c='a3')],
    ])

def tl_nus():
    return col(
        '<b>Arrangement: SAD only, in patients, strictly sequential.</b> Four dose levels (1, 3, 6 and 9 mg) were given as a single 5 ml intrathecal injection in sequential groups. Escalation to the next group depended on review by a data and safety monitoring board (DSMB) of safety data through day 8 of the preceding group. There was no MAD part in this study.',
        '<b>After the single dose.</b> Participants could join an open-label extension 9–14 months after their first dose to receive more drug; 24 of the 28 did. Repeat dosing was therefore studied later, in the extension, not in a MAD part.') + schem('Nusinersen: sequential single-dose groups', [
        [B('1 mg · n = 6', c='a1')], [B('DSMB review of safety to day 8', c='note')],
        [B('3 mg · n = 6', c='a1')], [B('DSMB review', c='note')],
        [B('6 mg · n = 6', c='a1')], [B('DSMB review', c='note')],
        [B('9 mg · n = 10', c='a1')],
        [B('Open-label extension at 9–14 months', '24 of 28 enrolled', c='a3')],
    ])

def tl_tirz():
    return col(
        '<b>Arrangement: one protocol, three parts; patient part last.</b> The study ran from 11 May 2016 to 26 June 2017 at two sites (USA and Singapore). It comprised a SAD part and a 4-week MAD part in healthy subjects, "followed by" a 4-week Phase 1b proof-of-concept part in type 2 diabetes. The paper does not state whether MAD cohorts began before all SAD cohorts had finished.',
        '<b>SAD.</b> Six cohorts, 0.25–8 mg, randomized 3:1 (drug : placebo); 56 participants dosed.',
        '<b>MAD.</b> Once-weekly doses on days 1, 8, 15 and 22; three fixed-dose arms (0.5 to 4.5 mg) and one titrated arm (5/5/8/10 mg), plus dulaglutide 1.5 mg as an active control; randomized 6:1:1 (drug : placebo : dulaglutide); 33 dosed.',
        '<b>Phase 1b in type 2 diabetes.</b> Fixed 0.5 and 5 mg, and titration to 10 mg (5/5/10/10) and 15 mg (5/5/10/15); randomized 4:1 (drug : placebo); 53 dosed. Dulaglutide was used only in the healthy-subject MAD.') + schem('Tirzepatide: three parts in one protocol', [
        [B('SAD · healthy', '6 cohorts, 0.25–8 mg · 3:1 · n = 56', c='a1'), B('MAD · healthy, 4 weeks', '0.5–4.5 mg fixed; 5/5/8/10 titrated · 6:1:1 with dulaglutide · n = 33', c='a1')],
        [B('Overlap between SAD and MAD not reported', c='note')],
        [B('Phase 1b · type 2 diabetes, 4 weeks (followed SAD/MAD)', '0.5 and 5 mg fixed; titration to 10 and 15 mg · 4:1 · n = 53', c='a3')],
    ])
