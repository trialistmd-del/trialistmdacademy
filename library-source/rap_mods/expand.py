"""Expanded introductions, evidence bases and key takeaways for all ten modules.
Every figure is sourced in the module's evidence table or reference list."""
import sys; sys.path.insert(0, './lib')
from tmd_rap import *

def concepts(rows):
    return '<h3>Key concepts</h3>' + facts(rows)

def take(items):
    return '<div class="callout"><b>Key takeaways</b><ul style="margin:8px 0 0 18px;padding:0">' + ''.join(f'<li style="margin:4px 0">{t}</li>' for t in items) + '</ul></div>'

def srcs(items):
    return '<p class="fnote"><b>Sources:</b> ' + '; '.join(items) + '.</p>'

EXP = {}

# ------------------------------------------------------------------ Module 1
EXP[1] = dict(
intro=col(
 'Modern drug regulation rests on a single legal idea introduced in the United States by the 1962 Kefauver–Harris amendments: a new drug must be shown to be effective through <b>substantial evidence</b> from <b>adequate and well-controlled investigations</b>, and its benefits must outweigh its risks. Every other major regulator — the EMA, the MHRA, Japan’s PMDA, China’s NMPA, Australia’s TGA, India’s CDSCO and Brazil’s ANVISA — applies an equivalent benefit–risk test, even though their laws, procedures and vocabularies differ.',
 'The test is deliberately not a fixed number of trials or a fixed p-value. Regulators adjust the amount and type of evidence they accept to the context: how serious the disease is, whether patients have any effective treatment, how large and consistent the effect is, how well the endpoint reflects how patients feel, function or survive, and how much uncertainty about safety remains. A drug for a fatal cancer with no options can be approved on a single-arm trial with a large response rate; a fifth drug for high blood pressure needs large randomised trials with hard outcomes or validated surrogates.',
 'Over three decades, regulators built a toolkit to bring promising drugs to patients sooner without abandoning that standard. In the US, <b>priority review</b> and <b>accelerated approval</b> arrived in 1992, <b>fast track</b> in 1997 (FDA Modernization Act) and <b>breakthrough therapy designation</b> in July 2012 (FDA Safety and Innovation Act). The EU introduced <b>conditional marketing authorisation</b> in 2006 and <b>PRIME</b> in 2016; Japan created <b>SAKIGAKE</b>; China introduced priority review, breakthrough therapy and conditional approval in its 2017–2020 reforms; India codified accelerated approval in the New Drugs and Clinical Trials Rules 2019.',
 'These tools do very different things, and confusing them is the most common error in development planning. This module separates them into three levers — the <b>process</b> of development and review, the <b>clock</b> of the review, and the <b>evidence</b> accepted at approval — and explains which agency offers which lever, under what conditions, and with what obligations afterwards.') +
 concepts([('Substantial evidence', 'Evidence from adequate and well-controlled investigations by qualified experts; traditionally two trials, or one trial plus confirmatory evidence (Module 10)'),
  ('Serious condition', 'A disease with substantial impact on day-to-day functioning or survival; the entry criterion for every FDA expedited programme'),
  ('Unmet medical need', 'No adequate therapy exists, or the new drug offers a meaningful advantage over what is available'),
  ('Clinical endpoint', 'Directly measures how a patient feels, functions or survives (e.g. overall survival, exacerbations, pain)'),
  ('Surrogate endpoint', 'A marker (tumour response, amyloid, haemoglobin) expected to predict clinical benefit; “validated” surrogates support full approval, “reasonably likely” surrogates support accelerated approval'),
  ('Intermediate clinical endpoint', 'A clinical outcome measured earlier than the final outcome (e.g. birth before 37 weeks for neonatal outcomes)'),
  ('Benefit–risk', 'The overall judgement that expected benefits outweigh known and potential risks for the intended population')]),
evidence=col('How much are these tools used? In CDER’s 2025 report, nearly three-quarters of novel approvals used at least one expedited programme, and half carried orphan designation.') +
 bars('FDA CDER novel approvals in 2025 (n = 46): share using each programme', [(None, [
   ('At least one expedited programme', 72, 1, None, '33 of 46'), ('Orphan designation', 50, 3, None, '23'), ('Priority review', 46, 1, None, '21'),
   ('First-in-class', 43, 3, None, '20'), ('Fast track', 39, 1, None, '18'), ('Breakthrough therapy', 33, 1, None, '15'), ('Accelerated approval', 24, 2, None, '11')])],
   xmax=100, unit='%', step=25, label_w=240, note='CDER, Advancing Health Through Innovation: New Drug Therapy Approvals 2025.') +
 table(['Indicator', 'Value', 'Source'], [
   ['CDER novel approvals', '2021: 50 · 2022: 37 · 2023: 55 · 2024: 50 · 2025: 46', 'CDER annual reports (via RAPS)'],
   ['2025 approvals on first review cycle', '39 of 46 (85%)', 'CDER 2025 report'],
   ['2025 approvals first in the world in the US', '32 of 46 (70%)', 'CDER 2025 report'],
   ['2025 PDUFA goal dates met', '44 of 46 (96%)', 'CDER 2025 report'],
   ['CDER approvals of breakthrough-designated drugs (cumulative)', '337 (to 31 Dec 2025)', 'FDA BTD approvals list'],
   ['Non-oncology BTD requests granted, CDER 2017–2019', '93 of 240 (39%)', 'Ther Innov Regul Sci 2024;58:214–21'],
   ['CBER BTD requests, FY2024', '21 received, 6 granted', 'FDA CBER BTD report'],
   ['EU conditional MAs, 2006–Jun 2016', '30 granted; 11 converted; none revoked or suspended; ~4 years to convert', 'EMA 10-year CMA report']]) +
 col('Two lessons follow. First, expedited programmes are now the norm for innovative drugs, not the exception, so a sponsor who does not seek them is at a competitive disadvantage. Second, breakthrough designation is selective: well under half of requests are granted, because FDA requires <i>clinical</i> evidence of substantial improvement over available therapy, not just a plausible mechanism.') +
 srcs(['CDER New Drug Therapy Approvals 2025 (FDA)', 'RAPS, 2025 novel approvals', 'FDA CDER BTD approvals list (Dec 2025)', 'Ther Innov Regul Sci 2024;58:214–21, doi:10.1007/s43441-023-00589-z', 'FDA CBER BTD requests report', 'EMA, Conditional marketing authorisation: report on ten years of experience (2017)']),
takeaways=['One legal standard — substantial evidence plus favourable benefit–risk — underlies every pathway; only accelerated or conditional mechanisms change the type of evidence accepted at approval.',
 'Breakthrough therapy and fast track change the process; priority review, vouchers and accelerated assessment change the clock; accelerated or conditional approval changes the evidence.',
 'About 72% of FDA novel approvals in 2025 used at least one expedited programme; half were orphan drugs.',
 'Breakthrough designation needs preliminary clinical evidence of substantial improvement; about 39% of CDER non-oncology requests were granted in 2017–2019.',
 'Conditional EU authorisations took about four years to convert in their first decade; none was revoked in that period.'])

# ------------------------------------------------------------------ Module 2
EXP[2] = dict(
intro=col(
 'The review clock is where development strategy meets calendar reality. Launch planning, manufacturing scale-up, health-technology assessment and supply decisions all depend on a predictable approval date. Agencies make that possible by publishing performance goals: FDA under the <b>Prescription Drug User Fee Act</b> (PDUFA), which has been reauthorised every five years since 1992 in return for industry user fees; the EMA through a fixed procedural timetable; and Japan, China, Australia, India and Brazil through targets written into regulations or laws.',
 'FDA’s system works as follows. When an NDA or BLA arrives, FDA has 60 days to decide whether it is complete enough to review (the <b>filing</b> decision). By day 74 it tells the sponsor of any substantive problems found during filing review. For new molecular entities and original biologics, PDUFA VII’s goal clock then runs for 10 months (standard) or 6 months (priority) from the filing date — so roughly 12 or 8 months from submission. A major amendment submitted late in the review can extend the goal by three months, and a resubmission after a complete response letter starts a shorter Class 1 (2-month) or Class 2 (6-month) clock.',
 'Two distinctions are worth holding on to. The first is between the <b>goal date</b> (a performance commitment) and the <b>approval date</b> (the outcome): its goal date for 96% of 2025 novel approvals, but a goal date can end in a complete response letter rather than an approval. The second is between programmes that <b>shorten the clock</b> (priority review, vouchers) and programmes that <b>start the clock earlier or run the review more efficiently</b> (rolling review under fast track or breakthrough, RTOR, Assessment Aid). The second group often delivers faster approvals in practice, but never changes the formal goal.',
 'Outside the US the arithmetic differs. EMA counts only active assessment days and stops the clock while companies answer questions, and its CHMP opinion is followed by a European Commission decision. China counts working days. Japan sets total review-time targets in months. India and Brazil set statutory maxima. The calculator in this module applies each agency’s rule to a date you choose.') +
 concepts([('Filing date', 'Day 60 after submission; FDA decides whether the application is complete enough to review'),
  ('Day-74 letter', 'FDA’s notice of substantive review issues identified during filing review'),
  ('PDUFA goal date', 'The date by which FDA commits (for 90% of applications) to take action'),
  ('First-cycle approval', 'Approval at the first goal date, without a complete response letter'),
  ('Complete response letter (CRL)', 'FDA’s decision that the application cannot be approved in its current form'),
  ('Clock stop', 'A pause in an agency’s timetable while the applicant responds (EMA, MHRA, NMPA, TGA)'),
  ('Rolling review', 'Submission of completed modules before the whole application is ready (fast track, breakthrough)')]),
evidence=col('How fast are agencies in practice? The independent CIRS benchmark compares median approval times for new active substances across six regulators. In 2024, Japan’s PMDA was fastest and Swissmedic slowest, a spread of 154 days.') +
 bars('Median approval time for new active substances, 2024 (days)', [(None, [
   ('Japan PMDA', 290, 3, None, ''), ('US FDA', 356, 1, None, ''), ('Health Canada', 363, 1, None, ''), ('Australia TGA', 369, 1, None, ''), ('EMA', 430, 1, None, ''), ('Swissmedic', 444, 2, None, '')])],
   xmax=500, unit=' d', step=100, label_w=170, note='CIRS R&D Briefing 101 (2015–2024), as reported by RAPS. Time from submission to approval, including company time; EMA includes the Commission decision.') +
 table(['Measure', 'Value', 'Source'], [
   ['FDA goal dates met, 2025', '96% (44 of 46 novel approvals)', 'CDER 2025 report'],
   ['FDA first-cycle approvals, 2025', '85%', 'CDER 2025 report'],
   ['RTOR, Feb 2018 – Apr 2020', '20 applications (2 NMEs, 18 supplements); all priority; 45% breakthrough', 'de Claro, Clin Cancer Res 2021'],
   ['RTOR pre-submission lead time', 'Median 5.7 weeks before full submission (1.7–16.2)', 'de Claro 2021'],
   ['RTOR submission to approval', 'Median 3.3 months (0.4–5.9)', 'de Claro 2021'],
   ['FDA oncology approvals Jan 2017 – Sep 2023', '96 NMEs and 261 new indications; average review ~6 months', 'FDA OCE presentation, Nov 2023'],
   ['Swissmedic throughput time, 2025', '413 days overall; 321 days for Project Orbis; 395 days for Access Consortium', 'Swissmedic / CIRS R&D Briefing 106'],
   ['China NMPA oncology review, 2018–2021', 'Median 304 days (IQR 253–376), 137 approvals', 'Zhu & Liu, Front Pharmacol 2023']]) +
 col('The RTOR data illustrate the point about clocks: every RTOR application was already on priority review, and about half had breakthrough designation, so FDA’s own analysts note that the separate effect of RTOR is hard to isolate. What RTOR clearly does is let FDA start reading data about six weeks before the formal submission.') +
 srcs(['RAPS report on CIRS R&D Briefing 101', 'Swissmedic press release on CIRS R&D Briefing 106 (Jul 2026)', 'de Claro RA, et al. Clin Cancer Res 2021;27:11–14, doi:10.1158/1078-0432.CCR-20-2220', 'Gao YG, et al. Ther Innov Regul Sci 2022;56:212–19, doi:10.1007/s43441-021-00371-z', 'FDA OCE, Project Orbis update (Nov 2023)', 'Zhu X, Liu B. Front Pharmacol 2023, doi:10.3389/fphar.2023.1151784']),
takeaways=['For an NME, standard FDA review is about 12 months from submission and priority review about 8 months, because the goal clock starts at the 60-day filing date.',
 'Only priority review or a voucher shortens the goal; breakthrough, fast track, RTOR and Orbis change how and when the review starts.',
 'A major amendment late in review adds three months; plan data cut-offs to avoid it.',
 'In 2024 median approval times ranged from 290 days (PMDA) to 444 days (Swissmedic); the FDA median was 356 days.',
 'Agency clocks count different things (calendar days, working days, active days, months) — compare like with like.'])

# ------------------------------------------------------------------ Module 3
EXP[3] = dict(
intro=col(
 'Formal meetings are the most powerful tool a sponsor has for reducing regulatory risk. A single well-prepared End-of-Phase 2 meeting can settle the dose, the comparator, the primary endpoint, the statistical analysis and the size of the safety database for a registrational programme worth hundreds of millions of dollars. A poorly prepared one — vague questions, missing data, no proposed answer — wastes the opportunity and can delay a Phase 3 start by months.',
 'FDA classifies meetings by purpose and urgency. <b>Type A</b> meetings unblock stalled programmes (clinical holds, disputes, post-action discussions). <b>Type B</b> meetings mark milestones: pre-IND, pre-NDA/BLA, and the breakthrough programme. <b>Type B (End-of-Phase)</b> meetings — End-of-Phase 1 for some expedited programmes and End-of-Phase 2 for most — get a longer, more structured timeline because they decide registrational design. <b>Type C</b> covers anything else, including early consultation on a novel surrogate endpoint; <b>Type D</b> covers a narrow issue; and <b>INTERACT</b> lets developers of genuinely novel products talk to FDA before a pre-IND meeting.',
 'Every request starts a clock: FDA must grant or deny within 14 or 21 days, hold the meeting (or send written responses only) within 30 to 75 days, send preliminary responses a few days beforehand, and issue minutes within 30 days. The sponsor’s obligations run in parallel: the briefing package is due 30, 47 or 50 days before the meeting for Type B, C and EOP meetings, and with the request for Type A, D and INTERACT. Since the August 2026 final guidance, sponsors also have a formal 20-day window to ask follow-up clarification questions after the minutes.',
 'Other agencies offer similar but less standardised interactions. EMA provides scientific advice and protocol assistance through its Scientific Advice Working Party and, for PRIME products, early dialogue with an appointed rapporteur. The MHRA, PMDA, CDE (China), CDSCO and TGA all offer pre-submission and scientific-advice meetings, often for a fee. Their timelines are published less precisely, and this module flags where no clock could be verified.') +
 concepts([('Briefing package', 'The document the sponsor sends before a meeting: background, data, specific questions and the sponsor’s proposed answers'),
  ('Written response only (WRO)', 'FDA answers the questions in writing instead of holding a meeting'),
  ('Preliminary responses', 'FDA’s draft answers, sent days before the meeting so discussion can focus on disagreements'),
  ('End-of-Phase 2 meeting', 'The meeting that agrees the design of the registrational programme'),
  ('Scientific advice (EMA)', 'Non-binding advice on development questions; protocol assistance for orphan drugs'),
  ('Pre-submission meeting', 'A meeting before filing to agree the content and format of the application')]),
evidence=col('The clocks translate into planning lead times. The table below works backwards from the meeting date to show when each step must happen; it is calculated directly from the August 2026 FDA guidance.') +
 table(['Meeting', 'Request → meeting', 'Package due (days after request)', 'Earliest realistic decision point', 'Typical use in a programme'], [
   ['Pre-IND (Type B)', '60 days', 'Day 30', '~3 months from request to minutes', 'Before first-in-human: nonclinical package, starting dose, Phase 1 design'],
   ['End-of-Phase 1 / 2 (Type B EOP)', '70 days', 'Day 20', '~3.3 months to minutes', 'Dose, comparator, endpoints, sample size for Phase 3'],
   ['Type C (surrogate endpoint)', '75 days', 'With request', '~3.5 months to minutes', 'Acceptability of a new surrogate before committing'],
   ['Pre-NDA/BLA (Type B)', '60 days', 'Day 30', '~3 months to minutes', 'Content of the application; RTOR, rolling review'],
   ['Type A', '30 days', 'With request', '~2 months to minutes', 'Clinical hold, dispute, post-action'],
   ['Type D', '50 days', 'With request', '~2.6 months to minutes', 'One or two narrow questions']]) +
 col('Two practical consequences follow. A sponsor who wants agreed Phase 3 design before a planned first-patient date must request the End-of-Phase 2 meeting at least four to five months ahead, allowing for package preparation. And because the package for most meetings is due with or soon after the request, the data and proposed answers must be ready before the request is sent — not after FDA grants the meeting.') +
 srcs(['FDA final guidance on formal meetings between FDA and sponsors (Aug 2026; FR 2026-16452)', 'Calculated lead times: this module']),
takeaways=['Choose the meeting type by purpose: Type B for milestones, Type B (EOP) for registrational design, Type C for anything else including new surrogates.',
 'Package deadlines are early: 50 days before an EOP meeting, 30 before other Type B meetings, 47 before Type C.',
 'Ask specific questions with proposed answers; keep to 10 questions or fewer.',
 'Use the 20-day clarification window after minutes for anything still ambiguous.',
 'Outside the US, timelines are less precise; budget for fees (e.g. CDSCO, PMDA) and longer waits.'])

# ------------------------------------------------------------------ Module 4
EXP[4] = dict(
intro=col(
 'Regulators differ in structure as much as in speed. The <b>FDA</b> reviews and decides within one agency. In the <b>EU</b>, the EMA’s Committee for Medicinal Products for Human Use (CHMP) issues a scientific opinion and the European Commission grants the authorisation, valid in every member state. The <b>UK</b> MHRA has run its own national system since 2021 and relies heavily on reference regulators through its International Recognition Procedure. In <b>Japan</b>, the PMDA reviews and the Ministry of Health, Labour and Welfare approves. <b>China</b>’s Center for Drug Evaluation reviews for the NMPA. <b>India</b>’s CDSCO is advised by Subject Expert Committees. <b>Australia</b>’s TGA and <b>Brazil</b>’s ANVISA run national reviews with growing use of reliance.',
 'Three trends have reshaped this landscape. First, <b>expedited and facilitated pathways</b> have become routine everywhere, so headline “standard” clocks increasingly describe a minority of innovative approvals. Second, <b>reliance and work-sharing</b> — Project Orbis for oncology, the Access Consortium, the MHRA IRP, India’s Rule 101 waiver and ANVISA’s IN 289/2024 — let one regulator use another’s assessment, shortening reviews and the gap between first and later approvals. Third, <b>submission sequencing</b> has become strategic: the order and timing of filings now matter as much as review speed.',
 'Comparing agencies therefore needs care. Published clocks measure the agency’s own review time; benchmarking studies such as CIRS measure the full time from submission to approval, including company response time and clock stops; and the patient’s experience depends also on the submission gap — how long after the first approval the company files in that country — and on reimbursement afterwards.') +
 concepts([('Facilitated regulatory pathway', 'Any expedited, priority, conditional or reliance route that shortens or simplifies review'),
  ('Reliance', 'A regulator takes into account another regulator’s assessment while keeping its own decision'),
  ('Work-sharing', 'Agencies divide the assessment of one application (Access Consortium)'),
  ('Submission gap', 'Time between the first submission anywhere and submission to a given agency'),
  ('Approval time (CIRS)', 'Submission to approval, including agency and company time')]),
evidence=col('Benchmarks show how far practice departs from published clocks, and how much reliance helps.') +
 table(['Measure', 'Value', 'Source'], [
   ['Median approval time, 2024', 'PMDA 290 · FDA 356 · Health Canada 363 · TGA 369 · EMA 430 · Swissmedic 444 days', 'CIRS R&D Briefing 101 (via RAPS)'],
   ['Share of NAS approvals using a facilitated pathway (CIRS, 2020–2024)', 'FDA 75% · TGA 63% · Health Canada 53%', 'CIRS via Swissmedic/BAG release'],
   ['FDA median submission gap', '0 days — at least half of new active substances are filed in the US first', 'CIRS via RAPS'],
   ['Project Orbis, first year (Jun 2019 – Jun 2020)', '60 applications, 38 approvals; FDA–partner submission gap 0.6 months', 'Orbis partnership report (via JD Supra)'],
   ['Project Orbis share of FDA cancer approvals, May 2019 – Nov 2023', '81 of 244 (33%)', 'LSE study (eScholarship)'],
   ['Project Orbis approvals, 2024', '23 (5 new products, 18 new indications)', 'FDA OCE Annual Report 2024'],
   ['Swissmedic throughput, 2025', 'Orbis 321 days vs ~413 days overall; Access Consortium 395 days', 'Swissmedic / CIRS R&D Briefing 106']]) +
 bars('Median approval time vs published standard clock (months)', [
   ('Japan PMDA', [('CIRS median 2024', 9.5, 1, None, '290 d'), ('Standard target', 12, 3, None, '12 mo')]),
   ('US FDA', [('CIRS median 2024', 11.7, 1, None, '356 d'), ('Standard (NME)', 12, 3, None, '~12 mo')]),
   ('Australia TGA', [('CIRS median 2024', 12.1, 1, None, '369 d'), ('Standard (255 wd)', 11.7, 3, None, '')]),
   ('EMA', [('CIRS median 2024', 14.1, 1, None, '430 d'), ('Active clock', 6.9, 3, None, '210 d')])],
   xmax=16, unit=' mo', step=4, label_w=170, note='The EMA gap shows the effect of clock stops and the Commission decision. Medians mix standard and expedited reviews.') +
 srcs(['RAPS report on CIRS R&D Briefing 101', 'Swissmedic/BAG release on R&D Briefing 101 (Aug 2025) and 106 (Jul 2026)', 'FDA OCE Annual Report 2024', 'Project Orbis first-year report (via JD Supra)', 'LSE study of Project Orbis (eScholarship)']),
takeaways=['Published clocks are not approval times: EMA’s 210 active days became a 430-day median in 2024 once clock stops and the Commission decision were included.',
 'Facilitated pathways are now the majority route at FDA (75% of new active substances in CIRS data) and common elsewhere.',
 'Reliance shortens reviews: Swissmedic’s Orbis applications took about 100 days less than average in 2025.',
 'The US is usually first: FDA’s median submission gap is zero.',
 'Plan submission sequence and reliance routes together, not agency by agency.'])

# ------------------------------------------------------------------ Module 5
EXP[5] = dict(
intro=col(
 'Drugs do not always behave the same way in every population. Body size, diet, co-medications, medical practice and — most importantly — genetic differences in drug-metabolising enzymes and transporters can change exposure, and therefore both efficacy and toxicity. The International Council for Harmonisation addressed this in <b>ICH E5</b> (ethnic factors in the acceptability of foreign clinical data) and later in <b>ICH E17</b> (planning and design of multiregional clinical trials). Together they set out when foreign data can be extrapolated, when a <b>bridging study</b> is needed, and how to design one global trial that satisfies several regulators.',
 'For many years China and Japan applied these principles conservatively. Japan generally expected a Japanese Phase 1 before Japanese patients joined a global trial, and China required imported drugs to have Chinese PK data and a local confirmatory trial. The result was <b>drug lag</b> (later approval than in the US or EU) and, in Japan, <b>drug loss</b> (drugs never developed there at all). Both countries have since reformed: China through its 2015–2020 regulatory overhaul and acceptance of overseas data, Japan through its December 2023 notification that a Japanese Phase 1 is no longer required by default.',
 'The requirements that remain are scientific rather than bureaucratic. Regulators want to know, before many local patients are exposed, that the drug is not unexpectedly toxic or over-exposed in their population — hence Chinese PK studies, ethnobridging studies and <b>safety run-ins</b> — and, at approval, that the effect in local patients is consistent with the overall result — hence <b>consistency cohorts</b>. India and Brazil take a different route, relying increasingly on approvals by reference regulators.',
 'This module explains what each country asks for, why, and how sponsors meet those requests efficiently, with a calculator for sizing the local cohort of a multiregional trial.') +
 concepts([('Ethnic sensitivity', 'Likelihood that a drug’s PK, PD, efficacy or safety differs between populations (ICH E5)'),
  ('Bridging study', 'A study in the new region that allows foreign data to be extrapolated'),
  ('Ethnobridging Phase 1', 'A Phase 1 in volunteers of a given ancestry, often run at a Western site'),
  ('Safety run-in', 'An initial cohort of local patients treated and reviewed for safety and PK before wider local enrolment'),
  ('Consistency (Method 1)', 'Japanese criterion that the local effect is at least half of the overall effect with ≥80% probability'),
  ('Drug lag / drug loss', 'Delay in local approval / failure to develop the drug locally at all'),
  ('MRCT', 'Multiregional clinical trial run under one protocol in several regions (ICH E17)')]),
evidence=col('The reforms have narrowed the gap but not closed it.') +
 bars('Median launch delay in China for FDA-approved oncology drugs (years)', [(None, [('2010–2015', 5.4, 2, None, ''), ('2016–2021', 2.7, 1, None, '')])], xmax=6, unit=' y', step=1, label_w=170,
      note='Lythgoe et al. 2023, cited in Zhu & Liu, Front Pharmacol 2023. Fewer than half of FDA oncology drugs approved in 2010–2021 were marketed in China.') +
 table(['Measure', 'Value', 'Source'], [
   ['China: drug lag for imported drugs', 'Shortened by more than 70% in 2016–2020 vs 2006–2010', 'Acta Pharm Sin B 2022;12:4365–77'],
   ['China: oncology approvals 2018–2021', '137; 55.5% first licensed in the US; median launch delay 2.71 years; median NMPA review 304 days', 'Zhu & Liu 2023'],
   ['China: pivotal evidence for those approvals', 'Surrogate primary endpoints 73.7%; controlled trials 65.7%; median enrolment 361', 'Zhu & Liu 2023'],
   ['China: NDA approval time 2017–2021', 'Median 15.4 months; 24.4% of imported drugs approved within 3 years of first foreign approval', 'Ther Innov Regul Sci 2022'],
   ['Japan: drug loss (Mar 2023)', '143 drugs approved in US/EU unapproved in Japan; 86 not under development there', 'PMDA'],
   ['Japan: approvals Apr 2019 – Mar 2024', '159 drugs; almost all packages included Japanese PK and efficacy/safety data', 'Clin Pharmacol Ther 2025']]) +
 col('The Chinese data also show why Chinese consistency matters to CDE: three in four oncology approvals in 2018–2021 rested on surrogate endpoints, so regulators placed weight on whether the effect in Chinese patients matched the global result.') +
 srcs(['Acta Pharm Sin B 2022;12:4365–77, doi:10.1016/j.apsb.2022.08.004', 'Zhu X, Liu B. Front Pharmacol 2023, doi:10.3389/fphar.2023.1151784', 'Ther Innov Regul Sci 2022, doi:10.1007/s43441-022-00472-3', 'PMDA drug lag/loss survey (2023)', 'Clin Pharmacol Ther 2025, doi:10.1002/cpt.3456']),
takeaways=['China and Japan still want early local safety and PK data, but the default requirement for a separate local Phase 1 has gone in Japan and is negotiable in China.',
 'A Chinese safety run-in is a common CDE request for novel or high-risk drugs, not a universal legal rule — ask at a pre-IND meeting.',
 'Size local MRCT cohorts for consistency: about 23% Japanese patients for Method 1 at 90% power.',
 'China’s launch delay for US-approved cancer drugs halved from 5.4 to 2.7 years after reform.',
 'India and Brazil reward sequencing: a reference approval unlocks Rule 101 waivers and ANVISA reliance.'])

# ------------------------------------------------------------------ Module 6
EXP[6] = dict(
intro=col(
 'For half a century oncology dose-finding followed a simple rule inherited from cytotoxic chemotherapy: escalate the dose in small cohorts (classically the 3+3 design) until dose-limiting toxicity appears, call the highest tolerable dose the <b>maximum tolerated dose</b> (MTD), and take it forward. The rule made sense when more drug meant more tumour kill and toxicity set the only ceiling.',
 'Targeted drugs and antibodies broke the rule. Their exposure–response curves often <b>plateau</b>: once the target is saturated, more drug adds toxicity but little extra efficacy. Patients on long-term oral therapy experience chronic low-grade toxicity that a 21-day DLT window never captures, leading to dose interruptions, reductions and discontinuations that can themselves reduce benefit. FDA reviewers repeatedly found approved doses being reduced in practice, and increasingly used post-marketing requirements to study lower doses after approval.',
 'In 2021 FDA’s Oncology Center of Excellence launched <b>Project Optimus</b> to move that work before approval, and in August 2024 it issued final guidance. The guidance asks sponsors to identify a dose that maximises benefit and tolerability rather than the MTD, using randomised comparisons of at least two doses, exposure–response modelling, pharmacodynamic and biomarker data, longer-term tolerability and patient-reported outcomes. It changes early development design, the content of End-of-Phase 1 and End-of-Phase 2 meetings, and the size and cost of Phase 1–2 programmes.',
 'This module traces the problem and the remedy through two drugs: ponatinib, approved at 45 mg, suspended for arterial events and re-dosed after a randomised dose trial; and sotorasib, approved at 960 mg with a required post-approval comparison against 240 mg.') +
 concepts([('MTD', 'Highest dose with acceptable dose-limiting toxicity in escalation'),
  ('Optimal / recommended dose', 'The dose that best balances efficacy and tolerability over the intended treatment duration'),
  ('Exposure–response (E–R)', 'Relationship between drug exposure (AUC, Cmin) and efficacy or toxicity'),
  ('Randomised dose comparison', 'Patients randomised between two or more doses to compare activity and tolerability'),
  ('Backfill / expansion cohorts', 'Additional patients treated at doses already cleared, to gather PK, PD and activity'),
  ('Dose-related PMR', 'A post-marketing requirement to study an alternative dose or schedule')]),
evidence=col('The evidence that dosing needed fixing is largely FDA’s own.') +
 table(['Finding', 'Data', 'Source'], [
   ['Use of dose-related PMRs', '132 novel oncology drugs approved 2012–2022; 376 PMRs for 112 drugs; more than half of PMRs addressed dosing', 'Collins et al. (via RAPS, Dec 2023)'],
   ['Targeted agents', 'Non-linear exposure–response: efficacy plateaus earlier while toxicity may keep rising', 'Ther Innov Regul Sci 2024, doi:10.1007/s43441-023-00606-1'],
   ['Small molecules approved since Mar 2017', '54 compounds; higher grade ≥3 AEs and dose modifications when label dose = MTD; dose-optimisation PMR for 7 (3 at MTD)', 'Cancer Chemother Pharmacol 2025, doi:10.1007/s00280-024-04721-0'],
   ['Risk factors for a dose PMR', 'MTD as labelled dose; higher rate of adverse events leading to modification', 'PMC12439010 (logistic regression study)'],
   ['Ponatinib exposure–safety', 'Arterial occlusive events HR 2.05 per 15 mg (1.43–2.93); thrombocytopenia HR 1.31', 'Hanley et al. Clin Pharmacol Ther 2023'],
   ['Ponatinib: PACE vs OPTIC 45-mg cohort', '≤1% BCR::ABL1 at 24 months 46% vs 57%; serious arterial events 18% vs 4%', 'Kantarjian et al. Am J Hematol 2022']]) +
 col('Read together, these data explain the guidance: when the labelled dose is the MTD, patients have more severe adverse events and more dose modifications, and FDA has had to ask for dose studies after approval in a large share of cases. Ponatinib shows that a lower maintenance dose can keep efficacy while cutting serious arterial events by roughly three-quarters.') +
 srcs(['RAPS, Study: FDA using PMRs for oncology drugs more often to assess dose optimization (Dec 2023)', 'Ther Innov Regul Sci 2024', 'Cancer Chemother Pharmacol 2025;95:17', 'PMC12439010', 'Hanley MJ, et al. 2023', 'Kantarjian HM, et al. 2022']),
takeaways=['For targeted drugs, the MTD is often above the dose needed for full efficacy; aim for the optimal dose.',
 'FDA now expects at least two doses compared — ideally randomised — before registration (final guidance, Aug 2024).',
 'More than half of dose-related PMRs show how often the question was left until after approval.',
 'Labelled dose = MTD is a risk factor for more severe toxicity and a dose PMR.',
 'Response-based dose reduction (ponatinib) is one design option that preserves efficacy and reduces toxicity.'])

# ------------------------------------------------------------------ Module 7
EXP[7] = dict(
intro=col(
 'Accelerated approval was created in December 1992, at the height of the AIDS epidemic, to let FDA approve drugs for serious diseases on a surrogate endpoint before clinical benefit could be shown. Over the following decades oncology became its dominant user, because tumour response is easy to measure, appears quickly, and — in refractory cancers with no effective therapy — is rarely seen without an active drug.',
 'The bargain is explicit. FDA accepts more uncertainty at approval; in exchange the sponsor must run <b>confirmatory trials</b> that verify the predicted benefit, and FDA can withdraw the approval if they fail. For most of the programme’s history the second half of the bargain was weak: confirmatory trials often started late, used the same surrogate as the original approval, or were never completed, and withdrawal required a lengthy formal hearing. The 2022 <b>Food and Drug Omnibus Reform Act (FDORA)</b> addressed both problems, letting FDA require confirmatory trials to be under way before approval and creating expedited withdrawal procedures.',
 'The cases in this module were chosen to show each way the bargain can end: a surrogate (PFS) that never translated into survival (bevacizumab); a small randomised Phase 2 that overstated the effect (olaratumab); a single agent that failed and a combination that later succeeded (belantamab); a positive PFS trial with a survival warning (melflufen); a safety signal from a different disease (umbralisib); a positive Phase 3 that could not substitute for the required one (copanlisib); a statistically positive but uninterpretable trial (sotorasib); and the model conversion (osimertinib). For each, the story is told in plain words first, then supported with the trial data.') +
 concepts([('Accelerated approval (AA)', 'Approval on a surrogate or intermediate endpoint reasonably likely to predict clinical benefit, for a serious condition with meaningful advantage over available therapy'),
  ('Confirmatory trial', 'Post-approval study required to verify clinical benefit'),
  ('Conversion', 'Change from accelerated to regular (traditional) approval after benefit is verified'),
  ('“Dangling” approval', 'An AA whose confirmatory trial has failed or been delayed but which remains on the market'),
  ('FDORA (2022)', 'Gave FDA authority to require trials to be under way at approval and to withdraw faster'),
  ('ODAC', 'FDA’s Oncologic Drugs Advisory Committee')]),
evidence=col('Three independent analyses describe how oncology accelerated approval has performed.') +
 bars('FDA’s 25-year review: 93 oncology AA indications, 1992–2017', [(None, [
   ('AA based on response rate', 87, 1, None, '81 of 93'), ('Data from single-arm trials', 72, 1, None, '67'), ('Benefit verified (median 3.4 years)', 55, 3, None, '51'),
   ('Confirmation still pending', 40, 1, None, '37'), ('Withdrawn', 5, 2, None, '5')])], xmax=100, unit='%', step=25, label_w=240,
   note='Beaver JA, et al. JAMA Oncol 2018;4:849–56, doi:10.1001/jamaoncol.2017.5618.') +
 bars('How benefit was confirmed for those 93 indications', [(None, [
   ('Improved overall survival', 20, 3, None, '19'), ('Same surrogate as at approval', 20, 1, None, '19'), ('Different surrogate', 21, 1, None, '20')])], xmax=50, unit='%', step=10, label_w=240,
   note='Gyawali B, et al. JAMA Intern Med 2019;179:906–13, doi:10.1001/jamainternmed.2019.0462.') +
 table(['Measure', 'Value', 'Source'], [
   ['All CDER accelerated approvals, 1992–2021', '278; 70 of them in 2020–2021', 'HHS OIG, Sep 2022'],
   ['Incomplete confirmatory trials', '104 of 278 (37%); 35 past their planned completion date, by 20 months on average', 'HHS OIG 2022'],
   ['Time to complete confirmatory trials', 'Average 48 months for the 139 completed', 'HHS OIG 2022'],
   ['Medicare/Medicaid spending on overdue AA drugs, 2018–2021', 'More than $18 billion for 18 drugs', 'HHS OIG 2022'],
   ['Oncology AA outcomes by Aug 2024', '167 indications: 61% converted, 19% withdrawn', 'eClinicalMedicine 2025'],
   ['Novel drugs with AA, 2025', '11 of 46 CDER novel approvals (24%)', 'CDER 2025 report']]) +
 col('The numbers support two views at once. FDA’s 2018 review emphasised that only 5% of oncology AAs had been withdrawn. Independent researchers pointed out that only one in five confirmations showed longer survival, and the Inspector General found a third of all AAs still unconfirmed. The more recent figure of 19% withdrawn is higher, in line with FDA’s post-2021 review of “dangling” approvals and the FDORA reforms.') +
 srcs(['Beaver JA, et al. JAMA Oncol 2018', 'Gyawali B, et al. JAMA Intern Med 2019', 'HHS OIG, Delays in confirmatory trials for drug applications granted FDA’s accelerated approval raise concerns (OEI-01-21-00401, 2022)', 'eClinicalMedicine 2025', 'CDER 2025 report']),
takeaways=['Oncology accelerated approval mostly rests on response rate (87%) from single-arm trials (72%).',
 'Historically about half of oncology AAs were verified, at a median of 3.4 years; only one in five showed longer survival.',
 'A third of all AAs had incomplete confirmatory trials in 2022; FDORA now lets FDA require trials under way and withdraw faster.',
 'Failures follow recognisable patterns: surrogate not translating, small-trial overestimation, hidden harm, mismatched confirmatory setting, uninterpretable conduct.',
 'Success looks like osimertinib: large effect, clear biology, confirmatory trial already running.'])

# ------------------------------------------------------------------ Module 8
EXP[8] = dict(
intro=col(
 'Accelerated approval began outside oncology — its first uses were for HIV, where viral load and CD4 counts were accepted as surrogates — and it remains available for any serious disease. But in non-oncology settings it is used less often and is harder to get right. Diseases such as Alzheimer’s, sickle cell disease or preterm birth have long natural histories, heterogeneous populations and endpoints that take years to read out, so the gap between a biomarker and a meaningful outcome is wider.',
 'Surrogates outside cancer are often biomarkers that sit on a plausible but unproven causal path (amyloid plaque, haemoglobin level) or intermediate clinical endpoints measured earlier than the outcome that matters (birth before 37 weeks rather than neonatal death or disability). When the biomarker is not truly on the causal path, or when the drug has off-target effects the biomarker cannot capture, the confirmatory trial can be null or even show harm.',
 'Europe’s equivalent, the <b>conditional marketing authorisation</b>, has a different track record: in its first ten years 30 CMAs were granted, 11 converted to standard authorisations after an average of four years, and none was revoked or suspended. The EU tends to require more comprehensive data at the outset, which partly explains both its slower access and its lower failure rate — and why, for aducanumab, the EU refused what the US approved.',
 'The four cases here cover an intermediate endpoint that did not replicate (Makena), a biomarker approval after conflicting Phase 3 trials (aducanumab), harm that emerged after a biomarker approval (voxelotor), and a successful conversion in the same class (lecanemab).') +
 concepts([('Biomarker surrogate', 'A laboratory or imaging measure (amyloid, haemoglobin) used in place of a clinical outcome'),
  ('Intermediate clinical endpoint', 'A clinical event measured earlier than the outcome of ultimate interest'),
  ('Replication', 'Confirmation of an effect in an independent trial, ideally in the target population'),
  ('Conditional MA (EU)', 'Authorisation on less comprehensive data, renewed annually, with specific obligations'),
  ('Article 20 referral (EU)', 'A formal EMA review of a marketed medicine’s benefit–risk')]),
evidence=table(['Measure', 'Value', 'Source'], [
   ['All CDER accelerated approvals, 1992–2021', '278; 104 (37%) with incomplete confirmatory trials', 'HHS OIG 2022'],
   ['EU conditional MAs, 2006–Jun 2016', '30 granted (14 orphan); 11 converted; average ~4 years to convert; none revoked or suspended', 'EMA 10-year report (2017)'],
   ['Makena: Meis vs PROLONG', 'RR 0.66 (n = 463) vs 0.95 (n = 1,708); placebo preterm rate 54.9% (<37 wk) vs 11.5% (<35 wk)', 'NEJM 2003; Am J Perinatol 2020'],
   ['Makena: time from failed confirmation to withdrawal', 'PROLONG published 2019/2020; withdrawal 6 Apr 2023', 'FDA'],
   ['Aducanumab: EMERGE vs ENGAGE', 'CDR-SB difference −0.39 vs +0.03 at high dose', 'J Prev Alzheimers Dis 2022'],
   ['Voxelotor: HOPE vs post-marketing', 'Hb response 51% vs 7%; later 8 vs 2 deaths in a 236-person study', 'NEJM 2019; Reuters'],
   ['Lecanemab: AA to traditional approval', '6 months (Jan → Jul 2023)', 'FDA']]) +
 col('Across these examples the surrogate itself was reproducible — amyloid fell, haemoglobin rose, early births fell in one trial — but in three of four cases the clinical consequence was absent, inconsistent or adverse. The one success combined a biomarker approval with a clinical-outcome trial that was already complete.') +
 srcs(['HHS OIG 2022', 'EMA, CMA report on ten years of experience', 'References listed with each case']),
takeaways=['Non-oncology accelerated approvals rely on biomarkers or intermediate endpoints whose link to outcomes is often less certain than tumour response.',
 'Replication in the target population is essential: Makena’s single strong trial did not survive a larger trial with lower baseline risk.',
 'Conflicting replicate trials (aducanumab) are a warning, and regulators may diverge on them.',
 'Short surrogate trials can miss harm (voxelotor); plan outcome and safety follow-up from the start.',
 'EU conditional authorisations have been slower but have rarely failed; none was revoked in their first decade.'])

# ------------------------------------------------------------------ Module 9
EXP[9] = dict(
intro=col(
 'Oncology occupies a special place in drug regulation. The diseases are serious and often fatal; many patients exhaust standard options; tumour shrinkage is objective and rarely spontaneous; and molecular profiling now divides “one” cancer into many small, biomarker-defined diseases. These features have led regulators to accept evidence in oncology that would not suffice elsewhere — above all, single-arm trials with response rate as the basis for accelerated approval.',
 'The FDA created a dedicated <b>Oncology Center of Excellence</b> (OCE) in January 2017 under the 21st Century Cures Act to coordinate cancer reviews across drugs, biologics and devices. The OCE has since launched programmes that exist only for oncology: Real-Time Oncology Review (2018), Assessment Aid (2018), Project Orbis (2019), Project Optimus (2021) and several others. In 2024 alone it facilitated 89 oncology approvals.',
 'Yet the evidence ladder still runs from early, uncontrolled signals to randomised confirmation. A typical programme moves from dose escalation and dose optimisation, through single-arm or randomised Phase 2 trials that may support accelerated approval, to randomised Phase 3 trials with progression-free or overall survival that support full approval. The key regulatory judgements at each step — is the population refractory, is the effect large enough to rule out chance, is a randomised comparison feasible, is the dose justified — are explained in this module, with an exact-binomial calculator for sizing single-arm trials.') +
 concepts([('Objective response rate (ORR)', 'Proportion of patients with tumour shrinkage meeting RECIST or disease-specific criteria'),
  ('Duration of response (DOR)', 'How long responses last; regulators weigh ORR and DOR together'),
  ('Blinded independent central review (BICR)', 'Assessment of response or progression by reviewers unaware of treatment'),
  ('Tissue-agnostic approval', 'Approval for a biomarker across tumour types (e.g. MSI-H/dMMR, NTRK)'),
  ('PFS / OS', 'Progression-free survival / overall survival — the usual Phase 3 endpoints'),
  ('Refractory population', 'Patients who have exhausted available effective therapies')]),
evidence=table(['Measure', 'Value', 'Source'], [
   ['Oncology AAs based on response rate, 1992–2017', '87% (81 of 93)', 'Beaver, JAMA Oncol 2018'],
   ['Oncology AAs supported by single-arm trials', '72% (67 of 93)', 'Beaver 2018'],
   ['FDA oncology approvals, Jan 2017 – Sep 2023', '96 NMEs, 261 new indications; average review ~6 months', 'FDA OCE (Nov 2023)'],
   ['OCE-facilitated approvals, 2024', '89', 'FDA OCE Annual Report 2024'],
   ['Project Orbis approvals, 2024', '23 (5 new products, 18 new indications)', 'FDA OCE Annual Report 2024'],
   ['China oncology approvals 2018–2021 resting on surrogate endpoints', '73.7%', 'Zhu & Liu 2023'],
   ['Oncology AA outcomes by Aug 2024', '61% converted, 19% withdrawn (167 indications)', 'eClinicalMedicine 2025']]) +
 col('The single-arm design calculator in Part one shows why response-based approvals usually involve 50–150 patients: excluding an uninteresting rate of 15% with 90% power when the true rate is 35% needs about 48 patients and 13 responders, and narrower differences need many more.') +
 srcs(['Beaver JA, et al. JAMA Oncol 2018', 'FDA OCE presentation (Nov 2023)', 'FDA OCE Annual Report 2024', 'Zhu & Liu 2023', 'eClinicalMedicine 2025']),
takeaways=['Single-arm ORR trials are acceptable in oncology mainly where patients are refractory and the effect is large and durable.',
 'Most oncology accelerated approvals (87%) rest on response rate; confirmation needs randomised PFS or OS.',
 'The OCE’s programmes (RTOR, Orbis, Optimus) are oncology-specific and widely used — 89 OCE-facilitated approvals in 2024.',
 'Dose must now be justified with randomised comparisons (Module 6).',
 'Plan the confirmatory trial before accelerated approval; FDORA allows FDA to require it to be under way.'])

# ------------------------------------------------------------------ Module 10
EXP[10] = dict(
intro=col(
 'Outside oncology, the default evidence standard is stricter and more traditional. Since the 1962 amendments, FDA has generally read “substantial evidence” as requiring <b>at least two adequate and well-controlled trials</b>, each convincing on its own. The logic is replication: a second independent positive trial protects against chance findings, site or population quirks, and design flaws. The 1997 FDA Modernization Act made explicit that one adequate and well-controlled trial plus <b>confirmatory evidence</b> can also suffice, and FDA’s 1998 effectiveness guidance described when.',
 'FDA has since expanded that flexibility. Draft guidance in 2019 described the factors that determine how much evidence is needed, and a September 2023 draft guidance listed seven kinds of confirmatory evidence that can support a single trial, including evidence from a closely related indication and mechanistic or pharmacodynamic evidence. A revised draft issued in 2026 consolidates this thinking and, when final, will replace the 1998 guidance.',
 'Non-oncology development therefore has a characteristic shape: Phase 1 in healthy volunteers to define PK and safety; Phase 2 dose-ranging in patients to pick the Phase 3 dose; and replicate Phase 3 trials with clinical endpoints or validated scales. Expedited programmes still apply, and breakthrough therapy is granted for non-oncology drugs — for example dupilumab in atopic dermatitis — but the evidence package at approval usually remains randomised and replicated. Rare diseases are the major exception, where single trials, natural-history comparisons and accelerated approval are more common.') +
 concepts([('Adequate and well-controlled', 'Clear objectives, valid control, randomisation, blinding where possible, defined endpoints and analysis (21 CFR 314.126)'),
  ('Replication', 'Two independent positive trials; protects against chance and trial-specific bias'),
  ('Confirmatory evidence', 'Supporting data that, with one trial, can establish substantial evidence (2023 draft guidance)'),
  ('Validated scale', 'An outcome measure shown to be reliable and meaningful to patients (e.g. EASI, ACR20)'),
  ('Orphan drug', 'Drug for a disease affecting fewer than 200,000 people in the US')]),
evidence=table(['Measure', 'Value', 'Source'], [
   ['FDA guidance on one trial + confirmatory evidence', 'Draft Sep 2023 (seven types of confirmatory evidence); revised draft on substantial evidence 2026', 'FDA; Federal Register 2026-12622'],
   ['Non-oncology BTD requests, CDER 2017–2019', '240 decided; 93 granted (39%), 147 denied', 'Ther Innov Regul Sci 2024'],
   ['Orphan share of CDER novel approvals, 2025', '23 of 46 (50%)', 'CDER 2025 report'],
   ['Dupilumab pivotal programme', 'SOLO 1, SOLO 2 (1,379 patients) and CHRONOS (740); BTD and priority review; approved 28 Mar 2017', 'FDA Drug Trials Snapshot'],
   ['EU conditional MAs 2006–2016', '30 granted, 14 orphan', 'EMA 10-year report']]) +
 col('The two-trial calculator in Part one quantifies the trade-off: with one-sided α of 0.025 per trial, two positive trials limit the false-positive risk to 0.000625, but at 90% power each the chance both succeed is only 81%. A single trial would need about 1.9 times the size of one of the pair to give the same protection against a false positive.') +
 srcs(['FDA draft guidance (Sep 2023) and revised draft (2026)', 'Ther Innov Regul Sci 2024;58:214–21', 'CDER 2025 report', 'FDA Drug Trials Snapshot: Dupixent', 'EMA CMA report']),
takeaways=['The default outside oncology is two adequate and well-controlled trials; one trial plus confirmatory evidence is accepted when justified.',
 'FDA’s 2023 draft guidance lists the kinds of confirmatory evidence that can support a single trial.',
 'Breakthrough therapy is granted outside oncology, but only about four in ten non-oncology requests succeed.',
 'Half of FDA’s novel approvals are now orphan drugs, where single trials and natural-history data are more often accepted.',
 'Plan Phase 2 dose-ranging carefully: the End-of-Phase 2 meeting is where the Phase 3 design is agreed.'])

def install():
    import tmd_rap
    for k, v in EXP.items():
        v['takeaways_html'] = take(v['takeaways'])
    tmd_rap.EXPAND.update(EXP)
