import sys; sys.path.insert(0, './lib'); sys.path.insert(0, './vols')
from tmd_no import *
from math import comb

V01 = open('./vols/v01.py').read()

def _reuse(start, end, old_head, new_head):
    src = V01[V01.index(start):V01.index(end)]
    src = src.replace(old_head, new_head)
    ns = {}
    exec(compile('def _f():\n' + '\n'.join('    ' + l[4:] if l.startswith('    ') else '    ' + l for l in src.splitlines()) + '\n    return ' + start.split('=')[0].strip(), '<reuse>', 'exec'), globals(), ns)
    return ns['_f']()

def micro_infocus():
    import micro_note
    s = micro_note.micro_note()
    reps = [
        ("<td>None of the three trials (see below)</td>", "<td>CREAM, EUMAPP and the infant paracetamol study (Chapters 1–3)</td>"),
        ("<td>Veliparib (10–50 mg), rucaparib</td>", "<td>Veliparib, 10–50 mg (Chapter 6)</td>"),
        ("(⁸⁹Zr-trastuzumab, Chapter 3)", "(⁸⁹Zr-trastuzumab, Chapter 4)"),
        ("<h3>7 · Relation to the three oncology trials in this volume</h3>", "<h3>7 · How the six trials in this volume relate to microdosing</h3>"),
    ]
    for a, b in reps:
        assert a in s, a
        s = s.replace(a, b)
    i = s.index('<h3>7 · How the six trials'); j = s.index('<h3>8 · Key points</h3>')
    s = s[:i] + '<h3>7 · How the six trials in this volume relate to microdosing</h3>' + col(
        '<b>True microdose studies:</b> CREAM and EUMAPP (healthy adults, 100 µg ¹⁴C) and the infant paracetamol study (microdose vs therapeutic dose in babies). These test the core assumption that a microdose predicts the therapeutic dose.',
        '<b>Tracer studies:</b> ⁸⁹Zr-trastuzumab and raclopride PET use a radiolabel to see where a drug goes or how much of its receptor it occupies. ⁸⁹Zr-trastuzumab also showed that antibody mass (10 vs 50 mg) changes distribution, the exact assumption microdosing relies on.',
        '<b>Not a microdose:</b> veliparib used a limited pharmacologic dose (10–50 mg) so that a pharmacodynamic effect could be seen, which needs a larger toxicology package (ICH Approaches 3–5).') + s[j:]
    return s

def build(ready):
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>Human data before Phase I: microdoses, tracers and limited doses</h2>\n  <div style="margin-top:16px"></div>' + col(
        'An exploratory (Phase 0) study gives a new drug to a small number of people at a dose too low to treat or to harm, to answer one question before a full development programme is funded: <b>how does the human body handle this drug, and does it reach its target?</b> There is no therapeutic intent and the endpoint is pharmacokinetic (PK), distribution or target engagement, never efficacy.',
        'The regulatory basis is the EMEA microdose position paper (2004), the FDA Exploratory IND guidance (2006) and the five "exploratory clinical trial" approaches of ICH M3(R2) Section 7 (2009). Because exposure is tiny or brief, the preclinical package is reduced: a single microdose needs only an extended single-dose toxicity study in one species. That is what makes the design cheap enough to compare several candidates.',
        'This volume shows the variants side by side. <b>AMS microdose PK</b> in healthy adults (CREAM, EUMAPP) compares a ¹⁴C-microdose with a therapeutic dose. The <b>IV microtracer</b> gives an intravenous ¹⁴C-microdose together with an oral therapeutic dose to measure absolute bioavailability. The <b>paediatric microdose</b> (infant paracetamol) obtains PK in babies without a research-only therapeutic dose. <b>PET tracers</b> show distribution (⁸⁹Zr-trastuzumab) or receptor occupancy (raclopride). The <b>limited pharmacologic dose</b> (veliparib) goes above a microdose so that a pharmacodynamic effect can be seen.')
    primer += schem('The generic exploratory (Phase 0) structure', [
        [B('Question that only human data can answer', 'PK, bioavailability, distribution or target engagement')],
        [B('Reduced preclinical package', 'ICH M3(R2) Approach 1–5, chosen by dose and number of doses', c='note')],
        [B('Microdose', '≤ 100 µg, ≤ 1/100 active dose', 'AMS (¹⁴C) or PET readout', c='a1'), B('Limited pharmacologic dose', 'sub-therapeutic to therapeutic', 'PD readout (biopsy, blood)', c='a3')],
        [B('Small cohort', 'about 6–15 healthy volunteers or patients', c='key')],
        [B('Pre-specified decision', 'e.g. PK within 2-fold of prediction; PD effect in ≥ 2 of 3 patients', c='end')],
        [B('Go: plan Phase I dose and schedule', c='a3'), B('No go: drop the candidate early', c='a2')],
    ])
    primer += '<h3>The statistics of an exploratory decision</h3>' + col(
        'Microdose studies are judged against a <b>2-fold rule</b>: a microdose PK parameter is called predictive if it lies between half and twice the therapeutic-dose value. That is a pragmatic convention, not a statistical test, and with six volunteers per drug the uncertainty around each mean is wide.',
        'Pharmacodynamic Phase 0 studies use a two-level binomial rule (Rubinstein and colleagues, NCI). Each patient is called a responder if the post-dose change is significant against his or her own baseline at a per-patient false-positive rate α<sub>p</sub>; the dose is active if at least r of n patients respond. With r = 2 of n = 3 and α<sub>p</sub> = 0.10, the dose-level false-positive rate is 3 × 0.1² × 0.9 + 0.1³ = 2.8%; with an 80% true response rate, power is 89.6%. The tool works out both the microdose ceiling and these error rates.')
    primer += '''
  <form class="calc tool" id="t1" onsubmit="return false" aria-label="Phase 0 planner">
    <p class="cgroup">1 · Microdose ceiling (ICH M3(R2))</p>
    <div><label for="t1-type">Molecule</label><select id="t1-type"><option value="sm" selected>Small molecule</option><option value="pr">Protein / antibody</option></select></div>
    <div><label for="t1-dose">Predicted pharmacologically active human dose (mg)</label><input id="t1-dose" type="number" min="0.001" step="any" value="40"></div>
    <div><label for="t1-mw">Molecular weight (g/mol)</label><input id="t1-mw" type="number" min="50" step="any" value="244"></div>
    <div class="out full" id="t1-o1" aria-live="polite"></div>
    <p class="cgroup">2 · Pharmacodynamic decision rule (limited-dose Phase 0)</p>
    <div><label for="t1-n">Participants per dose level (n)</label><input id="t1-n" type="number" min="1" max="12" value="3"></div>
    <div><label for="t1-r">Responders needed (r)</label><input id="t1-r" type="number" min="1" max="12" value="2"></div>
    <div><label for="t1-ap">Per-participant false-positive rate α<sub>p</sub></label><input id="t1-ap" type="number" min="0.001" max="0.5" step="0.01" value="0.10"></div>
    <div><label for="t1-pt">Per-participant chance of a true PD response</label><input id="t1-pt" type="number" min="0.05" max="0.99" step="0.05" value="0.80"></div>
    <div class="out" id="t1-o2" aria-live="polite"></div>
    <details class="steps full" open><summary>Operating characteristics of common rules</summary><div class="scroll" id="t1-tab"></div></details>
  </form>
  <p class="fnote">Microdose limits follow ICH M3(R2) Approach 1 (≤ 1/100 of the pharmacologically active dose and ≤ 100 µg; ≤ 30 nmol for proteins) and Approach 2 (≤ 5 administrations of ≤ 100 µg, ≤ 500 µg in total). Defaults: a 40 mg small molecule of molecular weight 244 → 1/100 of the dose is 400 µg, so the 100 µg cap binds. Decision-rule maths: binomial, assuming participants are independent.</p>'''
    primer += '<h3>Planning an exploratory study, step by step</h3>' + steplist([
        ('State the single question.', 'Human clearance and bioavailability, brain or tissue distribution, receptor occupancy, or target engagement. Phase 0 cannot answer tolerability or efficacy questions.'),
        ('Choose the dose category.', 'A true microdose (Approach 1 or 2) if PK or distribution is the question; a limited pharmacologic dose (Approaches 3–5) if a pharmacodynamic effect must be seen.'),
        ('Choose the readout.', 'AMS with a ¹⁴C label for plasma PK at microgram doses; PET with ¹¹C, ¹⁸F or ⁸⁹Zr for distribution and occupancy; a validated biomarker assay for PD.'),
        ('Plan the comparison.', 'For prediction studies, give the therapeutic dose too (crossover) or compare with literature values; for absolute bioavailability, give the IV ¹⁴C-microtracer with the oral therapeutic dose.'),
        ('Pre-specify the decision.', 'The 2-fold rule for PK, or the r-of-n rule for PD (tool, part 2), and what each outcome means for the programme.'),
        ('Check for known sources of non-linearity.', 'Saturable absorption, first-pass metabolism, high-affinity tissue binding, transporters, acid lability and, for antibodies, target-mediated disposition.'),
    ])
    tool_js = V01[V01.index("    tool_js = r'''") + len("    tool_js = r'''"):V01.index("'''", V01.index("    tool_js = r'''") + 20)]

    # ---------------- chapter 1 CREAM
    c1 = chapter('cream', 1, 'Phase 0 · AMS microdose vs therapeutic dose · Healthy volunteers',
        'CREAM · Does a microdose predict therapeutic-dose PK?',
        'Lappin G, Kuhnz W, Jochemsen R, et al. Clin Pharmacol Ther 2006;80:203–15 · doi:10.1016/j.clpt.2006.05.008 · PMID 16952487',
        [('Compounds', '5', 'warfarin, ZK253, diazepam, midazolam, erythromycin'), ('Microdose', '100 µg', '¹⁴C-labelled'), ('Good concordance', '3 of 5', 'diazepam, midazolam, ZK253'),
         ('Warfarin volume', '67 vs 17.9', 'L, microdose vs 5 mg'), ('Oral erythromycin', 'Not detected', 'at the microdose')],
        schem('CREAM: design for each compound', [
            [B('Healthy volunteers', 'one of five compounds each', 'chosen because animal or in-vitro prediction was difficult')],
            [B('Period 1', '¹⁴C-microdose, 100 µg', c='a1'), B('Period 2', '¹⁴C-labelled therapeutic dose', c='a2'), B('Period 3 (ZK253, midazolam, erythromycin)', 'IV ¹⁴C-microdose + oral therapeutic dose', c='a3')],
            [B('Plasma analysis', 'HPLC + accelerator mass spectrometry (AMS); LC-MS/MS at therapeutic concentrations', c='key')],
            [B('Readout', 'half-life, clearance, volume, oral bioavailability: microdose vs therapeutic dose', c='end')],
        ]),
        [('Population', 'Healthy volunteers'),
         ('Design', 'Crossover: microdose and therapeutic dose on separate occasions; simultaneous IV microdose + oral therapeutic dose for three compounds'),
         ('Compounds and therapeutic doses', 'Warfarin 5 mg, diazepam 10 mg, midazolam 7.5 mg, ZK253 50 mg (Schering development compound), erythromycin'),
         ('Microdose', '100 µg, ¹⁴C-labelled'),
         ('Analysis', 'HPLC followed by AMS; LC-MS/MS for ZK253, midazolam and erythromycin at therapeutic concentrations'),
         ('Primary comparison', 'PK parameters at microdose vs therapeutic dose'),
         ('Result', 'Good concordance for diazepam, midazolam and ZK253; warfarin clearance reasonably predicted but volume not; oral erythromycin microdose undetectable')],
        forest('CREAM: microdose value ÷ therapeutic-dose value', [
            ('Diazepam · clearance', '1.38 vs 1.3 L/h', 1.06, None, None, 3),
            ('Diazepam · volume', '90.1 vs 123 L', 0.73, None, None, 3),
            ('Midazolam · clearance', '21.2 vs 20.4 L/h', 1.04, None, None, 3),
            ('Midazolam · oral F', '0.23 vs 0.22', 1.05, None, None, 3),
            ('Midazolam · volume', '145 vs 75 L', 1.93, None, None, 1),
            ('Warfarin · clearance', '0.17 vs 0.26 L/h', 0.65, None, None, 1),
            ('Warfarin · volume', '67 vs 17.9 L', 3.74, None, None, 2)],
            left='Microdose lower', right='Microdose higher', lo=0.25, hi=5, ticks=[0.5, 1, 2, 4], axlab='', esthead='Ratio',
            marks=[(0.5, '½×'), (2, '2×')],
            note='Ratios are calculated from the values in the CREAM abstract (derived, not reported as ratios). Points between the ½× and 2× marks meet the usual 2-fold acceptance range. ZK253 oral bioavailability was below 1% at both 100 µg and 50 mg.')
        + dtable(['Compound', 'Parameter', 'Microdose (100 µg)', 'Therapeutic dose'], [
            ['Diazepam', 't½ · CL · V', '45.1 h · 1.38 L/h · 90.1 L', '35.7 h · 1.3 L/h · 123 L (10 mg)'],
            ['Midazolam', 't½ · CL · V · F', '4.87 h · 21.2 L/h · 145 L · 0.23', '3.31 h · 20.4 L/h · 75 L · 0.22 (7.5 mg)'],
            ['ZK253', 'Oral F', '< 1%', '< 1% (50 mg)'],
            ['Warfarin', 'CL · V', '0.17 L/h · 67 L', '0.26 L/h · 17.9 L (5 mg)'],
            ['Erythromycin', 'Oral microdose', 'No detectable plasma level', '—']]),
        col('A 100 µg dose carries negligible pharmacological risk; the study was designed for PK, not safety. The radiation from a ¹⁴C microdose analysed by AMS is very low, which is why AMS rather than conventional radiolabel counting is used.'),
        [('Why the compounds were chosen.', 'Each drug represented a situation in which prediction from animals or in-vitro data was, or was likely to be, difficult. That makes CREAM a stress test of microdosing rather than a demonstration on easy drugs.'),
         ('Why warfarin failed the volume test.', 'The authors attribute the larger apparent volume at the microdose to high-affinity, low-capacity tissue binding: at 100 µg most drug is bound in tissue, while at 5 mg those sites saturate. Clearance, the parameter that matters most for dosing, was reasonably predicted.'),
         ('Why oral erythromycin failed.', 'No plasma drug was detected after the oral microdose, which the authors attribute to possible acid lability in the stomach. A loss that is trivial at therapeutic doses becomes total at 100 µg.')],
        ('2-fold is generous.', 'A ratio of 1.93 (midazolam volume) passes the 2-fold rule but is a near-doubling. With few volunteers per compound, small differences in means are not reliable, and the abstract does not report variability for each ratio.'),
        levers('CREAM', 'The CREAM template (microdose vs therapeutic dose in the same volunteers) became the reference design for testing microdose predictivity.', [
            ['Comparator', 'Therapeutic dose in the same volunteers (crossover)', 'Literature values only', 'Direct, within-subject comparison; needs a therapeutic-dose toxicology package for each drug.'],
            ['Label and assay', '¹⁴C + AMS', 'Unlabelled drug + LC-MS/MS', 'Sensitive enough for 100 µg; requires radiolabel synthesis.'],
            ['IV microtracer arm', 'Yes, for three compounds', 'Separate IV study', 'Absolute bioavailability without an IV toxicology package.'],
            ['Compound selection', 'Deliberately "difficult" drugs', 'Well-behaved drugs', 'Exposed the failure modes (tissue binding, acid lability).'],
        ]),
        proscons(['Within-subject comparison of microdose and therapeutic dose.', 'Covers several mechanisms of non-linearity in one study.', 'Introduced the IV microtracer for absolute bioavailability.', 'Clearance, the key parameter, was predicted for every detectable drug.'],
                 ['Healthy volunteers only.', 'Volumes of distribution can mislead (warfarin).', 'Poorly soluble or acid-labile drugs can fail at 100 µg.', 'Five compounds cannot establish a general success rate.']),
        ['Lappin G, Kuhnz W, Jochemsen R, et al. Use of microdosing to predict pharmacokinetics at the therapeutic dose: experience with 5 drugs. Clin Pharmacol Ther 2006;80:203–15. doi:10.1016/j.clpt.2006.05.008',
         'ICH M3(R2). Nonclinical safety studies for the conduct of human clinical trials and marketing authorization for pharmaceuticals, Section 7. 2009.'],
        heff='Results', hsaf='Safety and burden')

    # ---------------- chapter 2 EUMAPP
    c2 = chapter('eumapp', 2, 'Phase 0 · Oral and IV microdose · Source of non-linearity',
        'EUMAPP · Where does non-linearity come from?',
        'Lappin G, Shishikura Y, Jochemsen R, et al. Eur J Pharm Sci 2011;43:141–50 · doi:10.1016/j.ejps.2011.04.009 · PMID 21540108',
        [('Drugs', '5', 'clarithromycin, sumatriptan, propafenone, paracetamol, phenobarbital'), ('Volunteers', '6', 'healthy men per drug'), ('Microdose', '100 µg', '¹⁴C, oral and IV'),
         ('Outside 2-fold', 'Oral F', 'marginally, for 3 of 5 drugs'), ('Disposition', 'Linear', 'IV microdose unaffected by therapeutic dose')],
        schem('EUMAPP: three-way crossover (clarithromycin, sumatriptan, propafenone)', [
            [B('6 healthy male volunteers per drug')],
            [B('Period A', 'oral ¹⁴C-microdose, 100 µg', c='a1'), B('Period B', 'IV ¹⁴C-microdose, 100 µg', c='a1'), B('Period C', 'IV ¹⁴C-tracer + oral therapeutic dose', '250 · 50 · 150 mg', c='a2')],
            [B('AMS (± HPLC) for ¹⁴C; HPLC-ECD or HPLC-UV at therapeutic levels', c='key')],
            [B('Compare: oral microdose vs oral therapeutic; IV alone vs IV with therapeutic dose', c='end')],
        ]),
        [('Population', '6 healthy male volunteers per drug'),
         ('Drugs and design', 'Clarithromycin, sumatriptan, propafenone: 3-way crossover (oral microdose, IV microdose, IV tracer with oral therapeutic dose of 250, 50 and 150 mg). Paracetamol: 2-way (oral and IV microdose). Phenobarbital: oral microdose only'),
         ('Microdose', '100 µg ¹⁴C-labelled'),
         ('Comparator', 'Within-study therapeutic dose for three drugs; published literature for paracetamol and phenobarbital'),
         ('Analysis', 'AMS or HPLC + AMS; HPLC-electrochemical (clarithromycin) or HPLC-UV (sumatriptan, propafenone) at therapeutic doses'),
         ('Result', 'Oral microdose predicted therapeutic PK and plasma-profile shape for all five drugs; oral bioavailability marginally outside 2-fold for clarithromycin, sumatriptan and propafenone; IV PK unchanged by therapeutic concentrations')],
        forest('Companion study: fexofenadine microdose ÷ therapeutic dose', [
            ('Clearance', '13 vs 16 L/h', 0.81, None, None, 3),
            ('Renal clearance', '4.1 vs 6.2 L/h', 0.66, None, None, 3),
            ('Volume at steady state', '54 vs 64 L', 0.84, None, None, 3),
            ('Half-life', '16 vs 12 h', 1.33, None, None, 3),
            ('Oral bioavailability', '0.41 vs 0.30', 1.37, None, None, 1)],
            left='Microdose lower', right='Microdose higher', lo=0.25, hi=4, ticks=[0.5, 1, 2], axlab='', esthead='Ratio',
            marks=[(0.5, '½×'), (2, '2×')],
            note='Fexofenadine, an unmetabolized P-gp and OATP transporter substrate, was studied by the same group in 6 healthy men with the same three-way design (Lappin, Eur J Pharm Sci 2010;40:125–31; doi:10.1016/j.ejps.2010.03.009). Despite a 1200-fold dose difference (100 µg vs 120 mg), every parameter fell within 2-fold. Ratios are calculated from the published values. The 2011 paper reports its five drugs qualitatively in the abstract, so they are not plotted here.'),
        col('All doses were single, and the microdoses were far below pharmacological levels; the studies were designed for PK, not safety.'),
        [('Why give the IV microdose twice.', 'Giving the IV ¹⁴C-microdose alone and again alongside an oral therapeutic dose isolates disposition (distribution and elimination) from absorption. Because IV PK did not change in the presence of therapeutic concentrations, any difference between oral microdose and oral therapeutic dose must arise during absorption: gut transporters, solubility or first-pass metabolism.'),
         ('Why literature comparators for two drugs.', 'Paracetamol and phenobarbital have well-characterised PK, so the study saved volunteers and toxicology by comparing with published therapeutic data, at the cost of a between-study comparison.')],
        ('the comparison is uneven.', 'Three drugs had within-study comparators and two relied on literature, so their predictivity is less certain. Six volunteers per drug is small; "marginally outside 2-fold" depends on the mean of a few people.'),
        levers('EUMAPP', 'EUMAPP extended CREAM by asking not only whether a microdose predicts, but where it fails.', [
            ['Routes', 'Oral and IV microdose', 'Oral microdose only', 'Separated absorption from disposition.'],
            ['Comparator', 'Within study (3 drugs) or literature (2 drugs)', 'Within study for all', 'Fewer volunteers and less toxicology; weaker comparison for two drugs.'],
            ['Drug selection', 'Known transporter, CYP and solubility challenges', 'Random marketed drugs', 'Tests the mechanisms most likely to break linearity.'],
            ['Assays', 'AMS for ¹⁴C; HPLC-ECD/UV at therapeutic levels', 'One assay throughout', 'Each concentration range measured with a suitable method.'],
        ]),
        proscons(['Located non-linearity in absorption, not disposition.', 'Oral and IV microdose in the same volunteers.', 'Covers transporter, CYP and solubility issues.', 'Companion study showed a transporter substrate can still scale.'],
                 ['Six volunteers per drug.', 'Literature comparison for two drugs.', 'Bioavailability, the most dose-sensitive parameter, was the least well predicted.', 'Single doses only.']),
        ['Lappin G, Shishikura Y, Jochemsen R, et al. Comparative pharmacokinetics between a microdose and therapeutic dose for clarithromycin, sumatriptan, propafenone, paracetamol (acetaminophen), and phenobarbital in human volunteers. Eur J Pharm Sci 2011;43:141–50. doi:10.1016/j.ejps.2011.04.009',
         'Lappin G, Shishikura Y, Jochemsen R, et al. Pharmacokinetics of fexofenadine: evaluation of a microdose and assessment of absolute oral bioavailability. Eur J Pharm Sci 2010;40:125–31. doi:10.1016/j.ejps.2010.03.009'],
        heff='Results', hsaf='Safety and burden')

    # ---------------- chapter 3 infant paracetamol
    c3 = chapter('infant-para', 3, 'Phase 0 · Paediatric microdose · Observational',
        '¹⁴C-paracetamol in infants · Microdosing makes paediatric PK ethical',
        'Garner CR, Park KB, French NS, et al. Br J Clin Pharmacol 2015;80:157–67 · doi:10.1111/bcp.12597 · PMID 25619398',
        [('Infants analysed', '34', '35–127 weeks post-menstrual age'), ('Groups', '4', 'oral or IV · microdose or therapeutic'), ('Sample volume', '10–15 µl', 'plasma per AMS sample'),
         ('Clearance', '1.46–2.93', 'L/h, group means'), ('Centres', '2', 'in Europe')],
        schem('Infant paracetamol: observational design', [
            [B('Infants already receiving paracetamol as part of care', 'or a single isolated microdose')],
            [B('Oral microdose', 'n = 4', c='a1'), B('IV microdose', 'n = 6', c='a1'), B('Oral, mixed in therapeutic dose', 'n = 6', c='a2'), B('IV, mixed in therapeutic dose', 'n = 18', c='a2')],
            [B('¹⁴C-paracetamol in 10–15 µl plasma by AMS', c='key')],
            [B('Readout', 'clearance, half-life, dose-normalised AUC by group', c='end')],
        ]),
        [('Population', 'Infants 0–2 years (35–127 weeks post-menstrual age) at two European centres'),
         ('Design', 'Observational exploratory PK study; ¹⁴C-paracetamol given as an isolated microdose or mixed into a therapeutic dose'),
         ('Groups', 'Oral microdose (n = 4), IV microdose (n = 6), oral therapeutic (n = 6), IV therapeutic (n = 18)'),
         ('Assay', 'Accelerator mass spectrometry on 10–15 µl plasma samples'),
         ('Endpoints', 'Clearance, half-life, dose-normalised AUC; feasibility of paediatric AMS'),
         ('Conclusion of authors', 'PK parameters within a two-fold range after a therapeutic dose or a microdose')],
        bars('Infant paracetamol: mean clearance and half-life by group', [
            ('Clearance (L/h)', [('Oral microdose', 1.46, 1, None, 'n = 4; SD 1.00'), ('IV microdose', 1.76, 1, None, 'n = 6; SD 1.07'), ('Oral therapeutic', 2.93, 2, None, 'n = 6; SD 2.08'), ('IV therapeutic', 2.72, 2, None, 'n = 18; SD 3.10')]),
            ('Half-life (h)', [('Oral microdose', 2.65, 1, None, 'n = 4'), ('IV microdose', 2.55, 1, None, 'n = 6'), ('Oral therapeutic', 8.36, 2, None, 'n = 6'), ('IV therapeutic', 7.16, 2, None, 'n = 18')])],
            xmax=10, unit='', step=2.5, legend=[('s1', 'Microdose'), ('s2', 'Therapeutic dose')],
            note='Group means from the abstract. Clearance at the microdose was about half the therapeutic-dose value, at the edge of the 2-fold range; mean half-lives differed about 3-fold (calculated). Standard deviations were large, and groups are different infants, not a crossover.')
        + dtable(['Group', 'n', 'CL, L/h (SD)', 't½, h', 'Dose-normalised AUC₀₋ₜ (SD)'], [
            ['Oral microdose', '4', '1.46 (1.00)', '2.65', '0.90 (0.43)'], ['IV microdose', '6', '1.76 (1.07)', '2.55', '0.84 (0.57)'],
            ['Oral therapeutic', '6', '2.93 (2.08)', '8.36', '0.7 (0.79)'], ['IV therapeutic', '18', '2.72 (3.10)', '7.16', '0.54 (0.26)']]),
        col('Most infants were already prescribed paracetamol, so the label was added to care they were receiving; the isolated microdose groups received an ng/kg dose. Blood volumes of 10–15 µl per sample are what make serial PK sampling acceptable in babies.'),
        [('Why microdosing fits paediatrics.', 'Giving a therapeutic dose purely for research is hard to justify in infants. Labelling the dose they already receive, or giving a microdose with no pharmacological effect, removes most of the risk, and AMS sensitivity allows tiny blood samples.'),
         ('Why an observational design.', 'The study piggy-backed on clinical prescribing rather than randomizing infants, so group sizes depended on who was being treated (18 IV therapeutic vs 4 oral microdose).')],
        ('read the numbers, not only the conclusion.', 'The abstract concludes that parameters were within two-fold, yet mean half-lives were 2.55–2.65 h at the microdose and 7.16–8.36 h at the therapeutic dose. Small, unbalanced, between-infant groups with large standard deviations make the comparison exploratory.'),
        levers('the infant paracetamol study', 'The paediatric variant changes who is studied and how the dose is delivered, not the AMS principle.', [
            ['Population', 'Infants 0–2 years', 'Adult volunteers + extrapolation', 'Direct paediatric PK; ethics and consent are more complex.'],
            ['Dose delivery', 'Label mixed into the clinically prescribed dose', 'Research-only therapeutic dose', 'No added pharmacological exposure.'],
            ['Comparison', 'Between infants (observational groups)', 'Within-infant crossover', 'Feasible in practice; confounded by age and illness.'],
            ['Sample volume', '10–15 µl', 'Conventional 0.5–1 ml samples', 'Made serial sampling acceptable; only possible with AMS.'],
        ]),
        proscons(['Showed paediatric microdose PK is feasible across two European centres.', 'Tiny sample volumes suit neonates and infants.', 'Oral and IV routes both studied.', 'Regulatory and ethics pathway documented for others to follow.'],
                 ['Small, unbalanced groups (n = 4 to 18).', 'Between-infant comparison, not crossover.', 'Half-life differed more than clearance.', 'Wide age range (35–127 weeks) adds variability.']),
        ['Garner CR, Park KB, French NS, et al. Observational infant exploratory [¹⁴C]-paracetamol pharmacokinetic microdose/therapeutic dose study with accelerator mass spectrometry bioanalysis. Br J Clin Pharmacol 2015;80:157–67. doi:10.1111/bcp.12597'],
        heff='Results', hsaf='Safety and burden')

    # ---------------- chapter 4 89Zr trastuzumab (reused, verified)
    c4 = _reuse("    c3 = chapter('zr-trastuzumab', 3,", "    # ---------------- compare", "chapter('zr-trastuzumab', 3,", "chapter('zr-trastuzumab', 4,")

    # ---------------- chapter 5 raclopride PET
    c5 = chapter('raclopride', 5, 'Exploratory · PET receptor occupancy · Patients',
        'Raclopride · Confirming D₂ receptor occupancy by PET',
        'Farde L, Wiesel FA, Jansson P, et al. Psychopharmacology (Berl) 1988;94:1–7 · doi:10.1007/BF00735871 · PMID 3126517',
        [('Patients', '10', 'acute schizophrenia'), ('Dose', '≤ 4 mg', 'twice daily, 4 weeks'), ('D₂ occupancy', '68% · 72%', 'in the 2 patients scanned'),
         ('BPRS', '−55%', 'mean reduction at endpoint'), ('Extrapyramidal effects', '4 of 10', 'resolved with dose reduction or biperiden')],
        schem('Raclopride: open-label study with a PET sub-study', [
            [B('10 patients with acute schizophrenia')],
            [B('Raclopride up to 4 mg twice daily', 'open-label, non-comparative, 4 weeks', c='a1')],
            [B('Clinical', 'BPRS, global rating', c='key'), B('Biochemical', 'prolactin, plasma HVA', c='key'), B('PET (2 patients)', 'central D₂ occupancy', c='a3')],
            [B('Readout', 'occupancy compared with conventional neuroleptics', c='end')],
        ]),
        [('Population', '10 patients with acute schizophrenia'),
         ('Design', 'Open-label, non-comparative, 4 weeks'),
         ('Drug', 'Raclopride, a highly selective D₂ receptor antagonist, up to 4 mg twice daily'),
         ('Endpoints', 'Safety, tolerability, BPRS, global improvement, prolactin, plasma homovanillic acid (HVA)'),
         ('Imaging', 'PET measurement of central D₂ occupancy in 2 patients'),
         ('Result', 'Occupancy 68% and 72%, the same as found with conventional neuroleptics; BPRS −55%; 7 of 10 "much" or "very much" improved')],
        bars('Raclopride: D₂ occupancy and clinical response', [
            ('PET D₂ occupancy (2 patients)', [('Patient A', 68, 1, None, 'PET'), ('Patient B', 72, 1, None, 'PET')]),
            ('Clinical (10 patients)', [('BPRS reduction', 55, 3, None, 'mean at endpoint'), ('Much or very much improved', 70, 3, None, '7 of 10'), ('Extrapyramidal effects', 40, 2, None, '4 of 10')])],
            legend=[('s1', 'Target occupancy'), ('s3', 'Clinical response'), ('s2', 'Adverse effect')],
            note='Values from the abstract; 70% and 40% are calculated from 7 of 10 and 4 of 10. Occupancy was measured in only two patients, so it confirms the principle rather than defining a dose–occupancy curve.'),
        col('Raclopride was well tolerated with no major deviations in biochemical or physiological safety parameters. Extrapyramidal side effects in 4 patients disappeared after dose reduction or single doses of biperiden. Plasma prolactin rose briefly in both sexes, and plasma HVA fell significantly after 4 weeks.'),
        [('Why PET occupancy fit.', 'For a receptor antagonist acting in the brain, plasma levels say little about how much receptor is blocked. PET measures occupancy directly in the target organ, linking dose to the mechanism thought to drive both efficacy and extrapyramidal effects.'),
         ('Why it belongs in an exploratory volume.', 'PET radioligands are given at tracer (microdose-level) amounts. The same technique, used before Phase II, lets a sponsor choose doses that achieve a target occupancy instead of escalating to toxicity.')],
        ('two scans.', 'Occupancy was measured in 2 of 10 patients, open-label and without a comparator. It shows that clinically effective dosing reached occupancy similar to conventional neuroleptics; it cannot define the dose–occupancy relationship.'),
        levers('the raclopride study', 'This is a therapeutic-dose study with a PET tracer sub-study, the template for occupancy-guided dosing of CNS drugs.', [
            ['Readout', 'PET D₂ occupancy', 'Plasma concentration', 'Measures the mechanism in the brain.'],
            ['Population', 'Patients', 'Healthy volunteers', 'Clinical response observed alongside occupancy; less homogeneous.'],
            ['Comparator', 'None (open-label)', 'Placebo or active control', 'Simple and fast; no causal efficacy claim possible.'],
            ['Imaging sample', '2 patients', 'All patients at several doses', 'Proof of principle only.'],
        ]),
        proscons(['Direct measurement of target occupancy in the brain.', 'Linked occupancy to clinical and side-effect observations.', 'Same occupancy range as conventional neuroleptics.', 'Tracer amounts carry negligible pharmacological risk.'],
                 ['Only 2 patients scanned.', 'Open-label, no control group.', 'Single dose range; no dose–occupancy curve.', 'Needs a cyclotron and short-lived radioligand chemistry.']),
        ['Farde L, Wiesel FA, Jansson P, et al. An open label trial of raclopride in acute schizophrenia. Confirmation of D2-dopamine receptor occupancy by PET. Psychopharmacology (Berl) 1988;94:1–7. doi:10.1007/BF00735871'],
        heff='Results', hsaf='Safety')

    # ---------------- chapter 6 veliparib (reused, verified)
    c6 = _reuse("    c1 = chapter('veliparib', 1,", "    # ---------------- chapter 2 rucaparib", "chapter('veliparib', 1,", "chapter('veliparib', 6,")

    # ---------------- compare
    def atleast(r, n, p):
        return sum(comb(n, k) * p**k * (1-p)**(n-k) for k in range(r, n+1))
    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Six exploratory studies, six ways to look before Phase I</h2><div style="margin-top:16px"></div>' + col(
        'All six studies were small and asked a mechanistic question before larger trials were built on an assumption. They differ in who took part (healthy adults, infants, patients), what was measured (plasma PK, image, receptor occupancy, tumour enzyme) and how much drug was given (100 µg to a therapeutic dose).')
    comp += '<h3>At a glance</h3>' + table(['', 'CREAM', 'EUMAPP', 'Infant paracetamol', '⁸⁹Zr-trastuzumab', 'Raclopride PET', 'Veliparib'], [
        ['Variant', 'AMS microdose vs therapeutic', 'Oral + IV microdose', 'Paediatric microdose', 'PET tracer, antibody', 'PET occupancy', 'Limited pharmacologic dose'],
        ['Population', 'Healthy volunteers', 'Healthy men, 6 per drug', '34 infants', '14 patients', '10 patients (2 scanned)', '13 patients'],
        ['Drug type', 'Small molecules', 'Small molecules', 'Small molecule', 'Monoclonal antibody', 'Small molecule', 'Small molecule'],
        ['Dose', '100 µg vs therapeutic', '100 µg vs therapeutic', 'Microdose vs therapeutic', '10 or 50 mg tracer', 'Up to 4 mg twice daily', '10–50 mg single'],
        ['Readout', 'Plasma PK (AMS)', 'Plasma PK (AMS)', 'Plasma PK (AMS)', 'PET uptake', 'PET D₂ occupancy', 'Tumour and PBMC PAR'],
        ['Main lesson', 'Most drugs scale; binding and acid lability do not', 'Non-linearity arises in absorption', 'Paediatric PK without a research dose', 'Antibody mass changes distribution', 'Occupancy links dose to mechanism', 'Phase 0 is not always a microdose'],
    ])
    comp += '<h3>Where the variability lies</h3>' + col('Against a default microdose study (healthy adults, oral ¹⁴C-microdose, plasma PK), each study moved different levers.') + mxtable(
        ['Lever (default)', 'CREAM', 'EUMAPP', 'Infant paracetamol', '⁸⁹Zr-trastuzumab', 'Raclopride', 'Veliparib'], [
        ['Population (healthy adults)', 'Healthy', 'Healthy', '!Infants', '!Patients', '!Patients', '!Patients'],
        ['Route (oral)', '!Oral + IV tracer', '!Oral + IV', '!Oral or IV', '!IV', 'Oral', 'Oral'],
        ['Dose (microdose)', '!+ therapeutic', '!+ therapeutic', '!+ therapeutic', '!Tracer mass varied', '!Therapeutic', '!Limited pharmacologic'],
        ['Readout (plasma PK)', 'Plasma PK', 'Plasma PK', 'Plasma PK', '!PET image', '!PET occupancy', '!Tumour PD'],
        ['Drug type (small molecule)', 'Small molecule', 'Small molecule', 'Small molecule', '!Antibody', 'Small molecule', 'Small molecule'],
    ])
    comp += '<h3>Pros and cons side by side</h3>' + table(['', 'AMS microdose (CREAM, EUMAPP)', 'Paediatric microdose', 'PET tracer (⁸⁹Zr, raclopride)', 'Limited pharmacologic dose (veliparib)'], [
        ['Main strength', 'Human PK before full toxicology', 'PK without research-only exposure', 'Distribution or occupancy in the target organ', 'Shows target engagement'],
        ['Main weakness', 'Non-linearity in absorption or binding', 'Small, observational groups', 'Radiation; specialist radiochemistry', 'Larger toxicology package; biopsies'],
        ['Preclinical package', 'ICH Approach 1 or 2', 'Approach 1 (plus clinical use)', 'Approach 1 for tracers', 'Approaches 3–5'],
        ['Best used for', 'Ranking candidates, absolute F', 'Paediatric dose planning', 'CNS drugs, antibodies, radioligands', 'New target classes'],
    ])
    rules = [(1, 1), (2, 3), (3, 5), (2, 2), (3, 3)]
    grp = [(f'≥ {r} of {n}', [('False positive', round(100 * atleast(r, n, 0.10), 1), 2, None, 'α_p = 0.10'), ('Power', round(100 * atleast(r, n, 0.80), 1), 1, None, 'true per-participant response 0.80')]) for r, n in rules]
    comp += '<h3>Decision statistics</h3>' + col('Microdose PK studies use the 2-fold rule (CREAM and fexofenadine charts above). Pharmacodynamic Phase 0 studies use an r-of-n rule; its error rates are shown below and can be recalculated with the primer tool.') + bars(
        'Dose-level false-positive rate and power for common PD decision rules', grp, legend=[('s2', 'False positive'), ('s1', 'Power')],
        note='Binomial calculation; α_p = 0.10 per participant, true detection 0.80. "≥ 2 of 3" keeps false positives near 3% with about 90% power.')
    comp += '<h3>Choosing a variant · a short guide</h3>' + steplist([
        ('Need human clearance or bioavailability early?', 'AMS microdose, with an IV microtracer if absolute F matters (CREAM, EUMAPP).'),
        ('Is the drug a likely absorption problem?', 'Expect the oral microdose to mislead; give IV and oral microdoses to locate the problem (EUMAPP).'),
        ('Need paediatric PK?', 'Label the clinically prescribed dose or give a microdose, with AMS on microlitre samples (infant paracetamol).'),
        ('Does the drug act in the brain or on a receptor you can image?', 'Use a PET occupancy study to link dose to mechanism (raclopride).'),
        ('Is it an antibody?', 'Treat tracer mass as a variable and test more than one (⁸⁹Zr-trastuzumab).'),
        ('Must you see a pharmacodynamic effect?', 'Move to a limited pharmacologic dose with a validated assay and an r-of-n rule (veliparib).'),
    ]) + '</section>\n'

    body = (primer + '</section>\n' + micro_infocus() +
            '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c1 + c2 + c3 + c4 + c5 + c6 + comp)
    toc = [('primer', 'PART ONE', 'Design primer', 'Exploratory designs, the 2-fold rule and decision rules'),
           ('calculator', 'TOOL', 'Calculator', 'Phase 0 planner: microdose ceiling and PD decision rule'),
           ('microdosing', 'IN FOCUS', 'Microdosing', 'Definition, ICH approaches, techniques and evidence'),
           ('cream', 'CHAPTER 1', 'CREAM', 'Microdose vs therapeutic dose for five drugs'),
           ('eumapp', 'CHAPTER 2', 'EUMAPP', 'Oral and IV microdoses locate non-linearity'),
           ('infant-para', 'CHAPTER 3', 'Infant paracetamol', 'Paediatric microdose with AMS'),
           ('zr-trastuzumab', 'CHAPTER 4', '⁸⁹Zr-trastuzumab PET', 'Antibody tracer: mass changes distribution'),
           ('raclopride', 'CHAPTER 5', 'Raclopride PET', 'D₂ receptor occupancy'),
           ('veliparib', 'CHAPTER 6', 'Veliparib Phase 0', 'A limited pharmacologic dose with PD'),
           ('compare', 'PART THREE', 'Across the volume', 'Variability, pros and cons, decision statistics')]
    return page(1, 'Phase 0', 'VOLUME 1 OF 16 · EXPLORATORY', 'Phase 0 and Microdosing',
                'Six exploratory studies read side by side: AMS microdosing in CREAM and EUMAPP, a paediatric microdose with paracetamol, PET tracers with ⁸⁹Zr-trastuzumab and raclopride, and a limited pharmacologic dose with veliparib.',
                [('s1', 'Microdose or primary readout'), ('s3', 'Second readout'), ('s2', 'Therapeutic dose or comparison')], toc, body, tool_js, ready)
