import sys; sys.path.insert(0, './lib')
from tmd import *

def micro_note():
    s = '<section id="microdosing" class="part">\n  <p class="eyebrow">In focus · Microdosing</p>\n  <h2>Microdosing: definition, regulation, methods and the evidence behind it</h2>\n  <div style="margin-top:16px"></div>'
    s += callout('<b>Definition.</b> A microdose study gives humans <b>less than 1/100 of the dose expected to produce a pharmacological effect, up to a maximum of 100 µg</b> (≤ 30 nmol for proteins), to obtain early human pharmacokinetic or distribution data. It is one type of <b>Phase 0 (exploratory) trial</b>, done before Phase I, with no therapeutic or toxicological intent.')
    s += '<h3>1 · Microdose, other Phase 0 designs and Phase I compared</h3>' + table(
        ['', 'Microdose study (ICH Approaches 1–2)', 'Non-microdose Phase 0 (Approaches 3–5)', 'Classical Phase I'],
        [['Dose', '≤ 1/100 of active dose and ≤ 100 µg (Approach 2: 5 doses, ≤ 500 µg total)', 'Sub-therapeutic, rising into the anticipated therapeutic range, below NOAEL-based caps', 'Escalated to the maximum tolerated or recommended dose'],
         ['Main question', 'Human PK, metabolism, distribution', 'Target engagement / pharmacodynamics', 'Safety, tolerability, dose'],
         ['Preclinical package', 'Reduced: extended single-dose (Approach 1) or 7-day (Approach 2) toxicology, no genotoxicity', 'Larger: two species, Ames ± chromosomal test', 'Full IND package'],
         ['Participants', 'Usually healthy volunteers, ~6–12', 'Often patients (oncology), ~10–15', 'Volunteers or patients, 20–100'],
         ['Example in this volume', 'None of the three trials (see below)', 'Veliparib (10–50 mg), rucaparib', '—']])
    s += '<h3>2 · Regulatory framework</h3>' + steplist([
        ('EMEA position paper (2003, revised 2004).', 'Europe first described a reduced non-clinical package for a single microdose.'),
        ('US FDA Exploratory IND guidance (January 2006).', 'Created the "exploratory IND" for microdose and limited-dose Phase 0 studies.'),
        ('ICH M3(R2), Section 7 (2009).', 'Harmonised five "exploratory clinical trial" approaches. Approaches 1 and 2 are microdosing; 3–5 are non-microdose Phase 0.'),
    ])
    s += table(['ICH M3(R2) approach', 'Dose limit', 'Number of doses', 'Minimum toxicology', 'Genotoxicity'],
        [['1 · Single microdose', '≤ 1/100 NOAEL and ≤ 1/100 active dose; ≤ 100 µg total (may be split)', '1', 'Extended single-dose study, one species (usually rodent), 14-day observation', 'Not recommended'],
         ['2 · Multiple microdose', 'Each ≤ 100 µg; ≤ 500 µg total', '≤ 5, washout ≥ 6 half-lives', '7-day repeated-dose study, one species', 'Not recommended'],
         ['3 · Single dose, sub-therapeutic to therapeutic', 'Into the anticipated therapeutic range, < ½ NOAEL', '1', 'Extended single-dose, rodent + non-rodent', 'Ames'],
         ['4 · Multiple doses, therapeutic range', 'Start < 1/50 NOAEL AUC; capped by AUC/NOAEL', '< 14 days', '14-day repeated-dose, two species', 'Ames + chromosomal damage'],
         ['5 · Multiple doses, therapeutic range', 'As 4, capped below non-rodent NOAEL AUC or ½ rodent NOAEL AUC', '< 14 days', '14-day repeated-dose, two species', 'Ames + chromosomal damage']])
    s += '<p class="fnote">Summarised from ICH M3(R2) Section 7 and its Table 3, as tabulated in published reviews. The Phase 0 planner above calculates the Approach 1 and 2 ceilings for any drug.</p>'
    s += '<h3>3 · Applications</h3>' + steplist([
        ('Human PK before Phase I.', 'Clearance, volume of distribution, half-life and oral bioavailability, to rank candidates and plan the Phase I dose and schedule.'),
        ('Absolute bioavailability.', 'An intravenous ¹⁴C-microdose given at the same time as an oral therapeutic dose (the "IV microtracer") gives F without a full IV toxicology package.'),
        ('Early metabolism.', 'Comparing total ¹⁴C with unchanged parent drug shows how much circulates as metabolites.'),
        ('Drug–drug interactions.', 'A microdose given before and after a known CYP inhibitor or inducer.'),
        ('Tissue and target distribution.', 'PET with a ¹¹C/¹⁸F-labelled microdose shows brain penetration or receptor occupancy; AMS can measure drug in cells or tissue.'),
        ('Special populations.', 'Paediatric PK with AMS, where full doses for research are hard to justify.'),
    ])
    s += '<h3>4 · Analytical techniques</h3>' + table(['Technique', 'Label', 'Strength', 'Limit'],
        [['Accelerator mass spectrometry (AMS)', '¹⁴C (very low radioactivity)', 'Attomole sensitivity; plasma, urine and tissue PK; metabolite fraction', 'Radiolabel synthesis; no imaging'],
         ['Positron emission tomography (PET)', '¹¹C, ¹⁸F, ⁸⁹Zr', 'Whole-body distribution, brain entry, receptor occupancy', 'Short isotope half-lives (except ⁸⁹Zr); cyclotron; radiation dose'],
         ['LC-MS/MS', 'None needed', 'Widely available; no radioactivity', 'Often not sensitive enough at 100 µg']])
    s += '<p class="fnote">Among 116 published Phase 0 studies reviewed, LC-MS/MS was used in 45%, AMS in 29% and PET in 23%.</p>'
    s += '<h3>5 · Evidence from human studies: does a microdose predict the therapeutic dose?</h3>' + col(
        '<b>CREAM (Lappin 2006).</b> Healthy volunteers received a ¹⁴C-microdose (100 µg) and, on a separate occasion, a therapeutic dose of five drugs chosen because animal or in-vitro prediction was difficult. Diazepam and midazolam scaled well; the development compound ZK253 showed the same poor bioavailability (< 1%) at both doses. Warfarin clearance was reasonably predicted, but its volume of distribution was nearly four times larger at the microdose, probably because of high-affinity, low-capacity tissue binding that saturates at therapeutic doses. Oral erythromycin gave no detectable plasma level at the microdose, probably because it is destroyed by stomach acid.',
        '<b>EUMAPP (Lappin 2011).</b> Clarithromycin, sumatriptan, propafenone, paracetamol and phenobarbital were tested in 6 volunteers each. An oral microdose predicted therapeutic-dose PK reasonably well for all five; only oral bioavailability of three drugs fell marginally outside the 2-fold range. The IV microdose was unaffected by therapeutic concentrations, so any non-linearity arises during absorption (gut transporters, first-pass metabolism).',
        '<b>Overall.</b> About 80% of drugs given orally, and 100% given intravenously, have shown microdose PK within 2-fold of the therapeutic dose.')
    s += forest('CREAM: microdose value ÷ therapeutic-dose value', [
        ('Diazepam · clearance', '1.38 vs 1.3 L/h', 1.06, None, None, 3),
        ('Diazepam · volume', '90.1 vs 123 L', 0.73, None, None, 3),
        ('Midazolam · clearance', '21.2 vs 20.4 L/h', 1.04, None, None, 3),
        ('Midazolam · oral F', '0.23 vs 0.22', 1.05, None, None, 3),
        ('Midazolam · volume', '145 vs 75 L', 1.93, None, None, 1),
        ('Warfarin · clearance', '0.17 vs 0.26 L/h', 0.65, None, None, 1),
        ('Warfarin · volume', '67 vs 17.9 L', 3.74, None, None, 2)],
        left='Microdose lower', right='Microdose higher', lo=0.25, hi=5, ticks=[0.5, 1, 2, 4], axlab='', esthead='Ratio',
        marks=[(0.5, '½×'), (2, '2×')],
        note='Ratios calculated from the values in the CREAM abstract. Points between the ½× and 2× marks meet the usual 2-fold acceptance range; warfarin volume falls outside it.')
    s += '<h3>6 · Advantages and limitations</h3>' + proscons(
        ['Human data months earlier, before full toxicology is paid for', 'Fewer animals and a smaller preclinical package', 'Very low risk to participants', 'Several candidates can be compared and the worst dropped early', 'Answers questions animals cannot (human-specific metabolism, BBB, transporters)'],
        ['Non-linear PK: saturable absorption, first-pass, protein or tissue binding (warfarin) and transporters', 'No information on safety, tolerability or efficacy', 'Poorly soluble or acid-labile drugs may not be absorbed at 100 µg (erythromycin)', 'Antibodies show target-mediated, mass-dependent distribution (⁸⁹Zr-trastuzumab, Chapter 3)', 'Needs ¹⁴C or PET radiolabel synthesis and specialist analysis; extra regulatory step'],
        ptitle='Advantages', ctitle='Limitations')
    s += '<h3>7 · Relation to the three oncology trials in this volume</h3>' + col(
        'None of the three chapters is a classical microdose study. <b>Veliparib</b> used a limited pharmacologic dose (10–50 mg) so that a pharmacodynamic effect could be seen in tumour. <b>Rucaparib</b> escalated into therapeutic doses. <b>⁸⁹Zr-trastuzumab</b> used tracer imaging, but showed that antibody mass (10 vs 50 mg) changed distribution, which is exactly the "linearity" assumption microdosing relies on.')
    s += '<h3>8 · Key points</h3>' + steplist([
        ('Dose.', 'Below 1/100 of the pharmacologically active dose and at most 100 µg (30 nmol for proteins).'),
        ('Regulation.', 'EMEA 2004, FDA exploratory IND 2006, ICH M3(R2) 2009 (Approaches 1–2).'),
        ('Purpose.', 'Human PK, absolute bioavailability, metabolism, interactions and PET distribution before Phase I.'),
        ('Requirements and techniques.', 'Reduced toxicology package; AMS, PET or LC-MS/MS.'),
        ('Evidence.', 'CREAM and EUMAPP: most drugs scale within 2-fold; warfarin volume and oral erythromycin did not.'),
        ('Place in development.', 'A candidate-selection tool, not a replacement for Phase I.'),
    ])
    s += callout('<b>Do not confuse.</b> "Microdosing" in the popular press means taking sub-perceptual doses of psychedelics. That is unrelated to the drug-development term.', caveat=True)
    qa = [('What are the dose limits for a microdose study?', 'Less than 1/100 of the pharmacologically active dose and no more than 100 µg (≤ 30 nmol for proteins). ICH Approach 2 allows up to 5 doses, each ≤ 100 µg, total ≤ 500 µg.'),
          ('Why did warfarin\'s volume of distribution differ between microdose and therapeutic dose in CREAM?', 'High-affinity, low-capacity tissue binding: at a microdose, most drug binds tissue sites; at therapeutic doses those sites saturate, so the apparent volume is smaller.'),
          ('Which analytical method makes microdose PK possible?', 'Accelerator mass spectrometry with a ¹⁴C label (or PET for distribution); conventional LC-MS/MS is often not sensitive enough.'),
          ('What toxicology supports a single microdose under ICH M3(R2)?', 'An extended single-dose toxicity study in one species (usually rodent) with 14-day observation; genotoxicity studies are not recommended.'),
          ('Is a Phase 0 trial always a microdose trial?', 'No. Phase 0 also includes limited-pharmacologic-dose studies (ICH Approaches 3–5), such as the veliparib trial, which need more toxicology.')]
    s += '<h3>Questions to check understanding</h3>' + ''.join(f'<details class="qa"><summary>{q}</summary><div class="col"><p>{a}</p></div></details>' for q, a in qa)
    s += refs([
        'ICH M3(R2). Nonclinical safety studies for the conduct of human clinical trials and marketing authorization for pharmaceuticals, Section 7: Exploratory clinical trials. 2009.',
        'US FDA. Guidance for industry, investigators and reviewers: Exploratory IND studies. 2006.',
        'EMEA/CPMP. Position paper on non-clinical safety studies to support clinical trials with a single microdose. CPMP/SWP/2599/02 Rev 1. 2004.',
        'Lappin G, Kuhnz W, Jochemsen R, et al. Use of microdosing to predict pharmacokinetics at the therapeutic dose: experience with 5 drugs. Clin Pharmacol Ther 2006;80:203–15. doi:10.1016/j.clpt.2006.05.008',
        'Lappin G, Shishikura Y, Jochemsen R, et al. Comparative pharmacokinetics between a microdose and therapeutic dose for clarithromycin, sumatriptan, propafenone, paracetamol (acetaminophen), and phenobarbital in human volunteers. Eur J Pharm Sci 2011;43:141–50. doi:10.1016/j.ejps.2011.04.009',
        'Lappin G. The expanding utility of microdosing. Clin Pharmacol Drug Dev 2015;4:401–6. doi:10.1002/cpdd.235',
        'Burt T, Young G, Lee W, et al. Phase 0/microdosing approaches: time for mainstream application in drug development? Nat Rev Drug Discov 2020;19:801–18.'])
    return s + '</section>\n'
