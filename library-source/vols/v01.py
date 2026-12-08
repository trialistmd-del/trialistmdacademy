import sys; sys.path.insert(0, './lib')
from tmd import *
from math import comb
from micro_note import micro_note

def atleast(r, n, p):
    return sum(comb(n, k) * p**k * (1-p)**(n-k) for k in range(r, n+1))

def build(ready):
    # ---------------- primer
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>Proving a drug reaches its target before proving anything else</h2>\n  <div style="margin-top:16px"></div>' + col(
        'A Phase 0 trial asks one narrow question before a full development programme is funded: <b>does the drug engage its intended target in human tissue, at doses far below any expected therapeutic or toxic level?</b> It has no therapeutic intent, gives a single dose or a few doses, and enrolls roughly 10–15 patients. The endpoint is pharmacodynamic (PD) or pharmacokinetic, never toxicity or response.',
        'The regulatory basis is the FDA\'s 2006 Exploratory IND guidance and the microdose approaches in ICH M3(R2). Because exposure is sub-pharmacologic or only briefly pharmacologic, the preclinical package can be reduced (for example, a single-species extended single-dose toxicology study for a true microdose). That is what makes the design fast and cheap enough to be used as a go/no-go filter.',
        'Three variants appear in this volume. The <b>biopsy-PD variant</b> (veliparib) measures target inhibition in paired tumour biopsies. The <b>PD-anchored dose-finding variant</b> (rucaparib) chooses a dose by the biomarker rather than by toxicity. The <b>imaging variant</b> (⁸⁹Zr-trastuzumab) replaces the biopsy with a radiolabelled tracer and whole-body PET.')
    primer += schem('The generic Phase 0 structure', [
        [B('Advanced solid tumour, no standard option', 'accessible lesion for biopsy, or imageable disease', 'informed consent: no therapeutic benefit expected')],
        [B('Exploratory IND · reduced preclinical package', 'microdose or limited pharmacologic dose', c='note')],
        [B('Single dose or ≤ 7 days of dosing', 'small cohorts (≈ 3 per dose level)', c='a1')],
        [B('Pre-dose sample', 'tumour biopsy, PBMCs or baseline scan', c='key'), B('Post-dose sample', 'same tissue at the PD time-point', c='key')],
        [B('Pre-specified PD decision rule', 'e.g. effect declared if ≥ 2 of 3 patients show significant target inhibition', c='end')],
        [B('Go: dose and schedule for Phase I', 'mechanism confirmed in tumour', c='a3'), B('No go: stop early', 'before Phase I money is spent', c='a2')],
    ])
    primer += '<h3>The statistics of a Phase 0 decision rule</h3>' + col(
        'With only three to six patients per dose, Phase 0 cannot estimate an effect size with any precision. Instead it uses a two-level test (Rubinstein and colleagues, NCI). <b>Within each patient</b>, the post-dose PD value is compared with that patient\'s own baseline, using the assay\'s known variability, and the patient is called a PD responder if the change is statistically significant at a per-patient false-positive rate α<sub>p</sub> (often 10%). <b>Across patients</b>, the dose is declared active if at least r of n patients respond.',
        'The dose-level error rates follow from the binomial distribution. With r = 2 of n = 3 and α<sub>p</sub> = 0.10, the chance of wrongly declaring an inactive dose active is 3 × 0.1² × 0.9 + 0.1³ = 2.8%. If 80% of patients truly respond, the chance of detecting the effect is 3 × 0.8² × 0.2 + 0.8³ = 89.6%. The tool below also works out the microdose ceiling that sets how much drug may be given at all.')
    primer += '''
  <form class="calc tool" id="t1" onsubmit="return false" aria-label="Phase 0 planner">
    <p class="cgroup">1 · Microdose ceiling (ICH M3(R2))</p>
    <div><label for="t1-type">Molecule</label><select id="t1-type"><option value="sm" selected>Small molecule</option><option value="pr">Protein / antibody</option></select></div>
    <div><label for="t1-dose">Predicted pharmacologically active human dose (mg)</label><input id="t1-dose" type="number" min="0.001" step="any" value="40"></div>
    <div><label for="t1-mw">Molecular weight (g/mol)</label><input id="t1-mw" type="number" min="50" step="any" value="244"></div>
    <div class="out full" id="t1-o1" aria-live="polite"></div>
    <p class="cgroup">2 · PD decision rule</p>
    <div><label for="t1-n">Patients per dose level (n)</label><input id="t1-n" type="number" min="1" max="12" value="3"></div>
    <div><label for="t1-r">Responders needed (r)</label><input id="t1-r" type="number" min="1" max="12" value="2"></div>
    <div><label for="t1-ap">Per-patient false-positive rate α<sub>p</sub></label><input id="t1-ap" type="number" min="0.001" max="0.5" step="0.01" value="0.10"></div>
    <div><label for="t1-pt">Per-patient chance of a true PD response</label><input id="t1-pt" type="number" min="0.05" max="0.99" step="0.05" value="0.80"></div>
    <div class="out" id="t1-o2" aria-live="polite"></div>
    <details class="steps full" open><summary>Operating characteristics of common rules</summary><div class="scroll" id="t1-tab"></div></details>
  </form>
  <p class="fnote">Microdose limits follow ICH M3(R2) Approach 1 (≤ 1/100 of the pharmacologically active dose and ≤ 100 µg total; ≤ 30 nmol for proteins) and Approach 2 (≤ 5 administrations of ≤ 100 µg, ≤ 500 µg in total). A limited-pharmacologic-dose Phase 0 (as with veliparib) sits outside the microdose limits and needs a correspondingly larger toxicology package. Decision-rule maths: binomial, assuming patients are independent.</p>'''
    primer += '<h3>Planning a Phase 0 trial, step by step</h3>' + steplist([
        ('Confirm the question is binary and mechanistic.', 'Phase 0 suits "is the target hit in tumour at a safe dose?" It does not suit questions about tolerability, efficacy or the maximum tolerated dose.'),
        ('Validate the PD assay before the first patient.', 'Establish its intra-patient variability on repeat samples, its stability through shipping and its behaviour in biopsy-sized tissue. The per-patient significance threshold depends on this variability.'),
        ('Fix the PD time-point from preclinical PK/PD.', 'Veliparib sampled at 3–6 hours, rucaparib at 5 hours, ⁸⁹Zr-trastuzumab imaged at days 4–5. A wrong time-point turns an active drug into a false negative.'),
        ('Choose the dose range.', 'A true microdose stays under the ICH ceiling (tool, part 1). A limited-pharmacologic-dose study starts at a fraction of the predicted active dose and escalates in a few steps.'),
        ('Write the decision rule.', 'Choose per-patient α<sub>p</sub>, n and r so that the dose-level false-positive rate is low and power is high (tool, part 2). The common choice is r = 2 of n = 3, with expansion to 5 if the result is borderline.'),
        ('Pre-specify the go/no-go consequence.', 'State in the protocol what a positive or negative PD result means for the development plan. Without that, a Phase 0 is just an expensive biopsy study.'),
    ])
    tool_js = r'''
  (function(){ var t=$('t1'); if(!t) return;
    function run(){
      var dose=num('t1-dose'), mw=num('t1-mw'), pr=$('t1-type').value==='pr', o1=$('t1-o1');
      if(!(dose>0)||!(mw>0)){ o1.innerHTML='<p>Enter a positive dose and molecular weight.</p>'; }
      else {
        var hund=dose/100*1000; // µg
        var cap=pr? 30e-9*mw*1e6 : 100; // µg (30 nmol x MW g/mol -> g -> µg)
        var a1=Math.min(hund,cap);
        o1.innerHTML='<div><b>'+(a1<10?f(a1,2):fi(a1))+' µg</b><span>Approach 1 ceiling (single dose)</span></div>'+
          '<div><b>'+(hund<10?f(hund,2):fi(hund))+' µg</b><span>1/100 of the active dose</span></div>'+
          '<div><b>'+(cap<10?f(cap,2):fi(cap))+' µg</b><span>'+(pr?'30 nmol at this molecular weight':'absolute cap for small molecules')+'</span></div>'+
          (pr?'':'<div><b>≤ 5 × 100 µg</b><span>Approach 2: up to 500 µg in total</span></div>')+
          '<div><b>'+(a1===hund?'1/100 rule':'absolute cap')+'</b><span>binding limit</span></div>';
      }
      var n=Math.round(num('t1-n')), r=Math.round(num('t1-r')), ap=num('t1-ap'), pt=num('t1-pt'), o2=$('t1-o2');
      if(!(n>=1&&r>=1&&r<=n&&ap>0&&ap<1&&pt>0&&pt<1)){ o2.innerHTML='<p>Need 1 ≤ r ≤ n and rates between 0 and 1.</p>'; return; }
      var fp=1-pbinom(r-1,n,ap), pw=1-pbinom(r-1,n,pt);
      o2.innerHTML='<div><b>'+pct(fp)+'</b><span>dose-level false-positive rate</span></div><div><b>'+pct(pw)+'</b><span>power to declare a real PD effect</span></div><div><b>'+r+' of '+n+'</b><span>rule being evaluated</span></div>';
      var rules=[[1,1],[2,2],[2,3],[3,3],[3,4],[3,5],[4,6]], h='<table class="ttab"><thead><tr><th>Rule</th><th>False positive (α<sub>p</sub> = '+ap+')</th><th>Power (true response '+pt+')</th></tr></thead><tbody>';
      rules.forEach(function(q){ var a=1-pbinom(q[0]-1,q[1],ap), b=1-pbinom(q[0]-1,q[1],pt); h+='<tr><td>≥ '+q[0]+' of '+q[1]+'</td><td class="'+(a<=0.05?'e':'d')+'">'+pct(a)+'</td><td class="'+(b>=0.8?'e':'d')+'">'+pct(b)+'</td></tr>'; });
      $('t1-tab').innerHTML=h+'</tbody></table><p class="fnote">Green: false positive ≤ 5% or power ≥ 80%.</p>';
    }
    bindTool('t1', run);
  })();
'''
    # ---------------- chapter 1 veliparib
    c1 = chapter('veliparib', 1, 'Phase 0 · Biopsy pharmacodynamics · Single dose',
        'Veliparib (ABT-888) · First Phase 0 trial in oncology',
        'Kummar S, Kinders R, Gutierrez ME, et al. J Clin Oncol 2009;27:2705–11 · NCT00387608 · NCI Center for Cancer Research',
        [('Patients dosed', '13', 'single oral dose'), ('Dose levels', '10 · 25 · 50', 'mg (protocol allowed to 150 mg)'),
         ('Tumour PAR inhibition', '2/3 · 2/3', 'patients at 25 and 50 mg'), ('PD window', '3–6 h', '> 90% PAR inhibition; pivotal data in 5 months'),
         ('Outcome', 'Go', 'combination trials at 10 mg twice daily')],
        schem('Veliparib Phase 0: patient flow and decision points', [
            [B('Advanced, treatment-refractory solid tumours', 'lesion amenable to percutaneous biopsy', 'no therapeutic intent; single dose only')],
            [B('Exploratory IND', 'limited preclinical package for a single dose', c='note')],
            [B('Pre-dose', 'tumour biopsy + PBMCs', c='key'), B('Single oral veliparib', '10 → 25 → 50 mg', 'cohorts of 3, escalate on PD not toxicity', c='a1'), B('Post-dose, 3–6 h', 'repeat tumour biopsy + PBMCs', c='key')],
            [B('PAR immunoassay (validated)', 'per-patient change vs own baseline', c='end')],
            [B('Decision rule', 'dose active if ≥ 2 of 3 patients show significant PAR reduction', c='end')],
            [B('10 mg: no PD effect', c='a2'), B('25 mg: 2 of 3 tumours', c='a3'), B('50 mg: 2 of 3 tumours', c='a3')],
        ]),
        [('Indication', 'Advanced solid tumours and lymphomas refractory to standard therapy, with lesions accessible for biopsy'),
         ('Phase / design', 'Phase 0, open-label, single-dose, PD-driven dose escalation under an exploratory IND'),
         ('Sample size', '13 patients dosed (3 at 10 mg, 3 at 25 mg, 7 at 50 mg); 9 paired tumour biopsies'),
         ('Intervention', 'Single oral dose of veliparib: 10, 25 or 50 mg (escalation planned to 150 mg)'),
         ('Primary endpoint', 'Inhibition of poly(ADP-ribose) (PAR) in tumour biopsies and PBMCs, measured with a validated immunoassay'),
         ('Secondary endpoints', 'Plasma pharmacokinetics; PAR in PBMCs as a surrogate tissue; safety'),
         ('Decision rule', 'Dose active if ≥ 2 of 3 patients show significant PAR reduction in tumour or PBMCs; each patient tested at one-sided α 0.10 (dose-level false-positive rate ≈ 0.03, 90% power for an 80% true response rate)'),
         ('Outcome', 'Target inhibition shown at 25 and 50 mg; 10 mg twice daily recommended as the starting dose for combination trials')],
        bars('Patients with a significant PAR reduction, by dose and tissue', [
            ('25 mg', [('Tumour', 66.7, 1, None, '2 of 3 patients'), ('PBMCs', 100, 3, None, '2 of 2 patients')]),
            ('50 mg', [('Tumour', 66.7, 1, None, '2 of 3 patients'), ('PBMCs', 66.7, 3, None, '4 of 6 patients')])],
            legend=[('s1', 'Tumour biopsy'), ('s3', 'PBMCs (surrogate)')],
            note='No PD effect was seen at 10 mg. Bars show the share of assessed patients with a statistically significant fall in PAR; denominators are small (2–6), so each bar is a decision-rule count, not a precise estimate. PAR inhibition exceeded 90% at 3–6 h. Recovery was only partial: at 24 h, tumour PAR in the three 50-mg patients biopsied again was still at least 49% below baseline (significant in one).')
        + dtable(['Dose', 'Tumour: significant PAR reduction', 'PBMCs: significant PAR reduction', 'Decision'],
                 [['10 mg (n = 3)', 'not demonstrated', 'not demonstrated', 'inactive'], ['25 mg (n = 3)', '2 of 3 (third borderline, P = 0.14)', '2 of 2 assessable', 'active'], ['50 mg (n = 7)', '2 of 3 assessable', '4 of 6 evaluable', 'active']]),
        col('No significant adverse effects occurred: one patient at 10 mg had mild dizziness and nausea (attributed to concurrent narcotics) and one at 25 mg had 3 days of mild dysgeusia. That is expected at single, limited exposures. The trial was not designed to characterize safety: a single dose says nothing about repeated-dose toxicity, which was left to Phase I.'),
        [('Why Phase 0 fit.', 'The field needed one answer before investing in a combination programme: does an oral PARP inhibitor hit its target in human tumour, not just in blood? Phase 0 answered that with 13 patients and a single dose. A conventional Phase I would have needed more patients and many months, and would have treated tumour biopsies as optional.'),
         ('Why tumour and PBMC were both measured.', 'PBMCs are easy to sample and give a time course; tumour is what matters. Measuring both showed that the surrogate moved with the tumour here, which later trials could rely on to reduce biopsies.')],
        ('information yield.', 'A single sub-therapeutic dose says nothing about efficacy or repeated-dose safety, and with three patients per dose the PD read is noisy. Mandatory paired biopsies restrict enrolment to patients with accessible lesions, which may not represent the broader population.'),
        levers('the veliparib trial', 'Phase 0 trials vary less in structure than in what they measure and how they decide. These are the choices that shaped the veliparib trial.', [
            ['Endpoint tissue', 'Paired tumour biopsies plus PBMCs', 'PBMCs only', 'Proved target engagement in the tissue that matters; limited enrolment to biopsy-accessible disease.'],
            ['Dose', 'Limited pharmacologic dose (10–50 mg)', 'True microdose (≤ 100 µg)', 'Allowed a real PD effect to be seen; required more preclinical toxicology than a microdose.'],
            ['Decision rule', '≥ 2 of 3 patients with significant PAR reduction', 'Mean change across patients', 'Controls dose-level false positives (≈ 2.8%) without needing a large sample.'],
            ['Dosing', 'Single dose', 'Up to 7 days of dosing', 'Lowest risk and fastest; cannot show steady-state inhibition.'],
            ['Stopping', 'Stopped once the question was answered (50 mg)', 'Escalate to the planned 150 mg', 'Saved patients and time; left the top of the PD dose-response undefined.'],
        ]),
        proscons(['Answered the target-engagement question with 13 patients.', 'Tumour-level PD as the primary endpoint, not an exploratory add-on.', 'Validated the PBMC surrogate against tumour.', 'Gave a rational starting dose for combination trials.'],
                 ['No information on efficacy or repeated-dose safety.', 'Serial biopsies limit who can enrol.', 'Three patients per dose makes the PD estimate noisy.', 'Patients accept procedures with no prospect of benefit, which complicates consent.']),
        ['Kummar S, Kinders R, Gutierrez ME, et al. Phase 0 clinical trial of the poly (ADP-ribose) polymerase inhibitor ABT-888 in patients with advanced malignancies. J Clin Oncol 2009;27:2705–11.',
         'Kinders RJ, Hollingshead M, Khin S, et al. Preclinical modeling of a phase 0 clinical trial: qualification of a pharmacodynamic assay of poly (ADP-ribose) polymerase in tumor biopsies of mouse xenografts. Clin Cancer Res 2008;14:6877–85.',
         'Rubinstein LV, Steinberg SM, Kummar S, et al. The statistics of phase 0 trials. Stat Med 2010;29:1072–6.',
         'US FDA. Guidance for industry, investigators and reviewers: Exploratory IND studies. 2006.'])

    # ---------------- chapter 2 rucaparib
    c2 = chapter('rucaparib', 2, 'Phase 0/I · PD-anchored dose selection · Combination',
        'Rucaparib (AG-014699) · Choosing a dose by the biomarker',
        'Plummer R, Jones C, Middleton M, et al. Clin Cancer Res 2008;14:7917–23 · Cancer Research UK',
        [('Patients', '33', 'advanced solid tumours'), ('PARP-inhibitory dose', '12', 'mg/m² AG-014699 (IV)'),
         ('Lymphocyte inhibition', '74–97%', 'at the PID'), ('Tumour inhibition', '92%', 'mean at 5 h (range 46–97%)'),
         ('Recommended combination', '12 + 200', 'mg/m² AG-014699 + temozolomide')],
        schem('Rucaparib: two-part, PD-anchored design', [
            [B('Advanced solid tumours', 'melanoma sub-cohort with paired tumour biopsies')],
            [B('Part 1 · escalate AG-014699', 'temozolomide held at a fixed dose', 'endpoint: lymphocyte PARP inhibition', c='a1')],
            [B('PARP-inhibitory dose (PID) = 12 mg/m²', 'lowest dose with near-maximal (74–97%) inhibition', c='key')],
            [B('Part 2 · fix AG-014699 at the PID', 'escalate temozolomide toward its own MTD', 'endpoint: toxicity (classic escalation)', c='a3')],
            [B('Recommended regimen', 'AG-014699 12 mg/m² + temozolomide 200 mg/m²', c='end')],
        ]),
        [('Indication', 'Advanced solid tumours; melanoma sub-cohort for tumour biopsies'),
         ('Phase / design', 'First-in-human Phase I with a PD-anchored first part (Phase 0 logic) and a toxicity-anchored second part'),
         ('Sample size', '33 patients'),
         ('Interventions', 'Intravenous AG-014699 (rucaparib) with oral temozolomide'),
         ('Part 1 endpoint', 'PARP inhibition in peripheral lymphocytes, defining the PARP-inhibitory dose (PID)'),
         ('Part 2 endpoint', 'Dose-limiting toxicity of temozolomide with AG-014699 fixed at the PID'),
         ('Supporting PD', 'Tumour PARP inhibition at 5 h in melanoma biopsies; DNA single-strand breaks; PK interaction'),
         ('Outcome', 'Proof of principle for PARP inhibition as chemosensitization; recommended AG-014699 12 mg/m² + temozolomide 200 mg/m²')],
        forest('PARP inhibition at the PARP-inhibitory dose', [
            ('Peripheral lymphocytes', 'range across patients at the PID', None, 74, 97, 3),
            ('Tumour (melanoma biopsies)', 'mean, range; 5 h after dose', 92, 46, 97, 1)],
            log=False, lo=0, hi=100, ref=None, ticks=[0, 25, 50, 75, 100], axlab='PARP inhibition (%)', fmt='{:.0f}',
            note='Lines show the reported range (not a confidence interval); the square is the tumour mean. Tumour inhibition tracked the lymphocyte surrogate closely, which justified using lymphocytes to pick the dose.'),
        col('AG-014699 itself caused no attributable toxicity at the PID, which is exactly why toxicity could not be used to choose its dose. The toxicity seen in part 2 came from escalating temozolomide, as expected for an alkylating agent combined with a DNA-repair inhibitor. Pharmacokinetics of the two drugs did not interact.'),
        [('Why a PD anchor fit.', 'The question was "how much AG-014699 is needed to shut down PARP?", not "how much can be tolerated?". A drug that is non-toxic at active doses never produces a DLT on its own, so a 3+3 escalation would either stop at an arbitrary dose or push into needlessly high exposures. The lymphocyte assay gave a biologically defined endpoint instead.'),
         ('Why two parts.', 'Separating the questions kept each one clean: part 1 found the dose of the sensitizer by PD, part 2 found the dose of the cytotoxic partner by toxicity. Escalating both at once would have confounded which drug caused what.')],
        ('surrogate tissue.', 'The design assumes lymphocyte PARP inhibition predicts tumour inhibition. That held here (tumour mean 92%), but the range in tumour (46–97%) shows the agreement is not guaranteed for every patient, target or tissue. Biopsies again biased enrolment toward accessible disease.'),
        levers('the rucaparib trial', 'Rucaparib sits on the border between Phase 0 and Phase I: it borrowed the Phase 0 logic of a PD endpoint to choose one drug\'s dose, then switched to toxicity for the second drug.', [
            ['Dose-selection endpoint (drug 1)', 'Biomarker: lymphocyte PARP inhibition', 'Toxicity (3+3)', 'A biologically meaningful dose; no DLT was needed.'],
            ['Dose-selection endpoint (drug 2)', 'Toxicity of temozolomide', 'Fixed standard temozolomide dose', 'Found the tolerable chemotherapy dose with PARP fully inhibited.'],
            ['Surrogate tissue', 'Lymphocytes, checked against tumour biopsies', 'Tumour biopsies only', 'Practical, repeatable sampling; validated in a sub-cohort.'],
            ['Combination order', 'Sensitizer first, then cytotoxic', 'Escalate both together', 'Kept toxicity attribution clear.'],
            ['Population', 'Mixed solid tumours with a melanoma biopsy cohort', 'BRCA-mutant tumours', 'Tested chemosensitization broadly; did not yet test synthetic lethality.'],
        ]),
        proscons(['Dose chosen on biology, not on an arbitrary ceiling.', 'Lymphocyte surrogate validated against tumour.', 'Clean separation of two dose-finding questions.', 'Showed no PK interaction, simplifying later trials.'],
                 ['Surrogate–tumour agreement varied between patients.', 'The PID is the minimum active dose, not necessarily the optimal one.', 'Chemosensitization raised myelotoxicity, the main limit of PARP-plus-chemo regimens.', 'Rucaparib\'s eventual approvals came from a different (oral, monotherapy, BRCA/HRD) strategy.']),
        ['Plummer R, Jones C, Middleton M, et al. Phase I study of the poly(ADP-ribose) polymerase inhibitor, AG014699, in combination with temozolomide in patients with advanced solid tumors. Clin Cancer Res 2008;14:7917–23.',
         'Plummer R, Lorigan P, Steven N, et al. A phase II study of the potent PARP inhibitor, rucaparib (PF-01367338, AG014699), with temozolomide in patients with metastatic melanoma demonstrating evidence of chemopotentiation. Cancer Chemother Pharmacol 2013;71:1191–9.'])

    # ---------------- chapter 3 89Zr trastuzumab
    c3 = chapter('zr-trastuzumab', 3, 'Phase 0 · Molecular imaging · Tracer dose',
        '⁸⁹Zr-trastuzumab PET · Imaging the target instead of biopsying it',
        'Dijkers EC, Oude Munnink TH, Kosterink JG, et al. Clin Pharmacol Ther 2010;87:586–92 · University Medical Center Groningen',
        [('Patients', '14', 'HER2+ metastatic breast cancer'), ('Activity', '37', 'MBq ⁸⁹Zr'), ('Antibody mass', '10 or 50', 'mg trastuzumab'),
         ('Best imaging', 'Day 4–5', '50 mg in trastuzumab-naïve'), ('⁸⁹Zr half-life', '78.4 h', 'matches antibody kinetics')],
        schem('⁸⁹Zr-trastuzumab PET: patient flow and decision points', [
            [B('HER2-positive metastatic breast cancer', 'known metastatic lesions on standard imaging')],
            [B('Trastuzumab-naïve', 'receptors unoccupied', c='a1'), B('On trastuzumab therapy', 'receptors partly occupied by drug', c='a3')],
            [B('37 MBq ⁸⁹Zr-trastuzumab', '10 mg or 50 mg mass dose', 'cohorts compared for image quality', c='a1'), B('37 MBq ⁸⁹Zr-trastuzumab', '10 mg mass dose only', c='a3')],
            [B('PET scans on ≥ 2 days between day 2 and day 5', 'uptake quantified in tumour, liver, bone, brain and blood pool', c='key')],
            [B('Readout', 'tumour-to-background contrast; lesion detection; organ biodistribution', c='end')],
        ]),
        [('Indication', 'HER2-positive metastatic breast cancer'),
         ('Phase / design', 'Phase 0-type imaging study (tracer dose, no therapeutic intent), dose and time-point optimization'),
         ('Sample size', '14 patients'),
         ('Intervention', '37 MBq ⁸⁹Zr-trastuzumab with 10 mg or 50 mg total antibody mass; PET on at least two days between day 2 and day 5'),
         ('Primary endpoint', 'Optimal antibody mass dose and imaging day for tumour-to-background contrast'),
         ('Secondary endpoints', 'Biodistribution and organ uptake; detection of lesions not seen on standard imaging; heterogeneity of uptake between lesions'),
         ('Outcome', '50 mg in trastuzumab-naïve patients imaged at day 4–5 gave the best images; uptake in known and previously unknown lesions, including brain metastases')],
        bars('Why zirconium-89 suits antibody imaging: physical half-life of common PET isotopes', [(None, [
            ('¹⁸F', 1.83, 2, None, 'fluorine-18: 109.8 min'), ('⁶⁸Ga', 1.13, 2, None, 'gallium-68: 67.7 min'),
            ('⁶⁴Cu', 12.7, 2, None, 'copper-64'), ('⁸⁹Zr', 78.4, 1, None, 'zirconium-89: used here'), ('¹²⁴I', 100.2, 2, None, 'iodine-124; label dehalogenates in vivo')])],
            xmax=110, unit=' h', step=25,
            note='An intact antibody takes days to clear from blood and accumulate in tumour, so the label must last days. ⁸⁹Zr (78.4 h) allowed imaging at day 4–5, when contrast peaked; short-lived isotopes such as ¹⁸F decay long before the antibody reaches its target. Physical half-lives are standard nuclear data.')
        + dtable(['Group', 'Mass dose', 'Finding'], [['Trastuzumab-naïve', '10 mg', 'High blood-pool and liver uptake; weaker tumour contrast'], ['Trastuzumab-naïve', '50 mg', 'Best tumour-to-background contrast, at day 4–5'], ['On trastuzumab', '10 mg', 'Adequate images; circulating drug already saturates non-specific binding']]),
        col('A tracer dose of an approved antibody carries little pharmacologic risk. The relevant exposure is radiation: ⁸⁹Zr\'s long half-life adds a meaningful effective dose and repeated scans add scheduling burden. No safety concerns from the tracer itself were reported.'),
        [('Why imaging fit.', 'HER2 expression can differ between metastases in the same patient. A single biopsy samples one site at one time; whole-body PET measures every lesion, non-invasively, and can be repeated. For a question about heterogeneity, imaging is the only practical readout.'),
         ('Why the mass dose mattered.', 'Classical microdosing assumes the dose does not change distribution. For antibodies it does: at 10 mg, target-independent clearance (liver, blood pool) dominated in naïve patients; at 50 mg that sink was saturated and tumour contrast improved. The trial tested this directly instead of assuming it.')],
        ('the microdose premise.', 'Image quality depended on antibody mass, so the "dose-independent tracer" assumption of microdosing does not strictly hold for antibodies. PET uptake is a surrogate for receptor density and accessibility, not a direct measure of HER2 signalling, and ⁸⁹Zr adds non-trivial radiation exposure.'),
        levers('the ⁸⁹Zr-trastuzumab trial', 'The imaging variant changes what is measured and how often; the other Phase 0 principles (no therapeutic intent, small n, a mechanistic go/no-go) are unchanged.', [
            ['Readout', 'Whole-body PET uptake', 'Tumour biopsy', 'Non-invasive, repeatable, all lesions; measures delivery and binding, not downstream effect.'],
            ['Tracer', 'The drug itself, radiolabelled', 'A small-molecule HER2 ligand', 'Shows where the actual therapeutic antibody goes.'],
            ['Isotope', '⁸⁹Zr (78.4 h)', '⁶⁴Cu or ¹²⁴I', 'Half-life matched to antibody kinetics; higher radiation dose.'],
            ['Mass dose', '10 vs 50 mg, compared', 'Fixed tracer mass', 'Found that mass changes biodistribution; set the dose for later studies.'],
            ['Population', 'Naïve and on-treatment patients', 'Naïve only', 'Showed that circulating drug changes the optimal tracer dose.'],
        ]),
        proscons(['Maps target expression across the whole body in one patient.', 'Non-invasive and repeatable, unlike biopsy.', 'Detected lesions missed on standard imaging, including brain metastases.', 'Template later used to predict response (e.g. to trastuzumab emtansine).'],
                 ['Uptake is a surrogate for receptor density, not for drug effect.', 'Antibody mass alters biodistribution, so protocols must be optimized per antibody.', 'Radiation dose and multi-day scheduling are burdensome.', 'Needs on-site radiochemistry under GMP, limiting it to specialist centres.']),
        ['Dijkers EC, Oude Munnink TH, Kosterink JG, et al. Biodistribution of ⁸⁹Zr-trastuzumab and PET imaging of HER2-positive lesions in patients with metastatic breast cancer. Clin Pharmacol Ther 2010;87:586–92.',
         'Gebhart G, Lamberts LE, Wimana Z, et al. Molecular imaging as a tool to investigate heterogeneity of advanced HER2-positive breast cancer and to predict patient outcome under trastuzumab emtansine (T-DM1): the ZEPHIR trial. Ann Oncol 2016;27:619–24.',
         'ICH M3(R2). Nonclinical safety studies for the conduct of human clinical trials and marketing authorization for pharmaceuticals. 2009.'])

    # ---------------- compare
    rules = [(1, 1), (2, 3), (3, 5), (2, 2), (3, 3)]
    grp = []
    for r, n in rules:
        grp.append((f'≥ {r} of {n}', [('False positive', round(100 * atleast(r, n, 0.10), 1), 2, None, 'α_p = 0.10'), ('Power', round(100 * atleast(r, n, 0.80), 1), 1, None, 'true per-patient response 0.80')]))
    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Three trials, one purpose, three ways to measure it</h2><div style="margin-top:16px"></div>' + col(
        'All three trials were small, non-therapeutic and mechanistic. Each asked whether a drug reached and engaged its target before larger trials were built on that assumption. They differ in what they measured (a tumour enzyme, a blood surrogate, a whole-body image), in how dose was chosen, and in what the answer was used for.')
    comp += '<h3>At a glance</h3>' + table(['', 'Veliparib', 'Rucaparib (AG-014699)', '⁸⁹Zr-trastuzumab'], [
        ['Variant', 'Biopsy-PD Phase 0', 'PD-anchored dose finding (Phase 0/I hybrid)', 'Molecular-imaging Phase 0'],
        ['Question', 'Is PARP inhibited in tumour at a safe single dose?', 'What dose fully inhibits PARP, and how much chemo can be added?', 'Where does the antibody go, and at what tracer dose and day?'],
        ['N', '13', '33', '14'],
        ['Dosing', 'Single oral dose, 10–50 mg', 'Repeated IV dosing with temozolomide', 'Single tracer injection, 10 or 50 mg'],
        ['Primary readout', 'Tumour and PBMC PAR', 'Lymphocyte PARP inhibition', 'PET uptake and contrast'],
        ['Decision rule', '≥ 2 of 3 patients with significant PAR reduction', 'Lowest dose with near-maximal inhibition', 'Best contrast across mass doses and days'],
        ['Therapeutic intent', 'None', 'Yes (combination)', 'None'],
        ['Outcome', 'Go: 10 mg BID start dose for combinations', 'Recommended combination dose', 'Optimal imaging protocol; heterogeneity shown'],
        ['Main lesson', 'Tumour PD can be a primary endpoint', 'Choose a non-toxic drug\'s dose by biology', 'Antibody mass changes tracer behaviour'],
    ])
    comp += '<h3>Where the variability lies</h3>' + col('Against a "default" Phase 0 (single microdose, blood-based PK, no decision rule), each trial moved different levers.') + mxtable(
        ['Lever (default)', 'Veliparib', 'Rucaparib', '⁸⁹Zr-trastuzumab', 'Why move it', 'What it costs'], [
        ['Dose (true microdose)', '!Limited pharmacologic', '!Therapeutic, escalated', 'Tracer, two masses', 'A PD effect needs pharmacologic exposure', 'Larger toxicology package'],
        ['Tissue (blood)', '!Tumour biopsy', 'Blood, checked in tumour', '!Whole-body image', 'Target engagement must be shown where it matters', 'Biopsy risk or radiation dose'],
        ['Decision rule (none)', '!Binomial ≥ 2 of 3', '!PD plateau', 'Image-quality comparison', 'Turns a small study into a decision', 'Must be pre-specified and assay-validated'],
        ['Number of drugs (one)', 'One', '!Two (sensitizer + chemo)', 'One', 'Answer the combination question early', 'Toxicity attribution becomes harder'],
        ['Therapeutic intent (none)', 'None', '!Yes', 'None', 'Patients may benefit', 'No longer a pure exploratory IND'],
    ])
    comp += '<h3>Why the field needs all three variants</h3>' + col(
        '<b>Biopsy PD proves mechanism in the tumour.</b> When a new target class enters the clinic, the riskiest assumption is that the drug reaches tumour at adequate concentration. Veliparib tested that assumption in 13 patients, before money went into combination trials.',
        '<b>PD-anchored dose finding fixes the dose of drugs that are not toxic alone.</b> Sensitizers, many targeted agents and some immunomodulators have no meaningful maximum tolerated dose. Rucaparib shows how to pick a dose on biology and then layer a toxic partner on top. The same idea now underpins the FDA\'s Project Optimus push toward biologically optimal rather than maximum doses.',
        '<b>Imaging maps heterogeneity that a biopsy cannot.</b> For antibodies, ADCs and radioligands, where the drug goes in the body is part of the mechanism. ⁸⁹Zr-trastuzumab established the method that theranostic and ADC programmes now use to select patients and doses.')
    comp += '<h3>Pros and cons side by side</h3>' + table(['', 'Biopsy-PD (veliparib)', 'PD-anchored dose finding (rucaparib)', 'Imaging (⁸⁹Zr-trastuzumab)'], [
        ['Speed', 'Fastest: single dose, ~13 patients', 'Moderate: two sequential escalations', 'Fast, but needs GMP radiochemistry'],
        ['Strength of evidence', 'Direct target engagement in tumour', 'Dose–PD relationship in surrogate, checked in tumour', 'Delivery and binding in every lesion'],
        ['Patient burden', 'Two biopsies, no benefit', 'Repeated dosing; some benefit possible', 'Injection, multiple scans, radiation'],
        ['What it cannot tell you', 'Efficacy, repeated-dose safety', 'Optimal (vs minimum active) dose', 'Downstream signalling effect'],
        ['Main risk at design stage', 'Unvalidated assay or wrong time-point', 'Surrogate does not reflect tumour', 'Tracer mass distorts biodistribution'],
    ])
    comp += '<h3>The statistics behind a Phase 0 decision</h3>' + col('The decision rule is the design. Using the primer tool with a per-patient false-positive rate of 10% and an 80% chance that a truly inhibited patient is detected, common rules trade false positives against power as follows.') + bars(
        'Dose-level false-positive rate and power for common decision rules', grp, legend=[('s2', 'False positive'), ('s1', 'Power')],
        note='Binomial calculation; α_p = 0.10 per patient, true per-patient detection 0.80. "≥ 2 of 3" (veliparib) keeps false positives near 3% with ~90% power, which is why it became the standard NCI Phase 0 rule. "≥ 1 of 1" is cheap but unreliable in both directions.')
    comp += '<h3>Overall impact</h3>' + table(['', 'Veliparib', 'Rucaparib', '⁸⁹Zr-trastuzumab'], [
        ['On the drug', 'Fed into a broad combination programme; Phase III results did not lead to approval', 'Established the PARP chemosensitization concept; approval later came as an oral monotherapy in BRCA/HRD cancers', 'Trastuzumab already approved; established HER2-PET as a research tool'],
        ['On methodology', 'First oncology Phase 0 under the 2006 exploratory IND guidance; template for NCI Phase 0 trials', 'Popularized PD-defined "biologically effective dose" selection', 'Template for antibody, ADC and radioligand PET studies'],
        ['On later trials', 'Validated PAR assay reused across PARP programmes', 'Showed myelotoxicity limits PARP–chemo combinations', 'Led to ZEPHIR, which linked HER2-PET heterogeneity to T-DM1 outcome'],
        ['Lasting lesson', 'A Phase 0 is only as good as its assay', 'Toxicity is the wrong anchor for non-toxic drugs', 'For antibodies, "tracer dose" is itself a variable'],
    ])
    comp += '<h3>Choosing a variant · a short guide</h3>' + steplist([
        ('Ask whether target engagement is truly uncertain.', 'If preclinical PK/PD is strong and the class is known, skip Phase 0 and go straight to Phase I with PD sampling.'),
        ('Pick the tissue where the answer lives.', 'Intracellular enzyme in tumour: biopsy. Surface receptor or antibody distribution: imaging. Systemic target: blood.'),
        ('Check the drug\'s toxicity profile.', 'If it will not produce DLTs at active doses, anchor dose selection on PD (rucaparib model) rather than on toxicity.'),
        ('Validate the assay first.', 'Precision, stability and per-patient variability determine the per-patient threshold and therefore the whole decision rule.'),
        ('Set the rule with the tool.', 'Aim for a dose-level false-positive rate ≤ 5% and power ≥ 80–90%; ≥ 2 of 3 with expansion to 5 is the usual compromise.'),
    ]) + '</section>\n'

    body = primer + '</section>\n' + micro_note() + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c1 + c2 + c3 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'Exploratory IND, decision rules, microdose and PD planner'),
           ('microdosing', 'IN FOCUS', 'Microdosing', 'Definition, ICH approaches, techniques, CREAM and EUMAPP'),
           ('veliparib', 'CHAPTER 1', 'Veliparib Phase 0', 'Tumour PAR inhibition after one dose'),
           ('rucaparib', 'CHAPTER 2', 'Rucaparib PD trial', 'Dose chosen by the biomarker'),
           ('zr-trastuzumab', 'CHAPTER 3', '⁸⁹Zr-trastuzumab PET', 'Imaging the target'),
           ('compare', 'PART THREE', 'Across the volume', 'Variability, pros and cons, decision statistics and impact')]
    return page(1, 'Phase 0', 'VOLUME 1 OF 13 · EXPLORATORY', 'Phase 0 · Exploratory and Microdosing Trials',
                'The smallest trials in oncology, read through three that defined the approach: tumour-biopsy pharmacodynamics with veliparib, biomarker-anchored dose selection with rucaparib, and whole-body imaging with ⁸⁹Zr-trastuzumab.',
                [('s1', 'Experimental / primary readout'), ('s3', 'Surrogate or second group'), ('s2', 'Control / comparison')], toc, body, tool_js, ready)

if __name__ == '__main__':
    open('./out/vol-01.html', 'w').write(build({1, 10}))
