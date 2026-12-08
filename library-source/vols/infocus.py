import sys; sys.path.insert(0, './lib')
from tmd import *

QA_CSS = '<style>details.qa{border:1px solid var(--rule);border-radius:10px;padding:10px 14px;margin:8px 0}details.qa summary{cursor:pointer;font-weight:600;color:var(--accent)}details.qa .col{margin-top:8px}</style>'


def infocus(sid, topic, h2, definition, compare, mech, worked, examples, pros, cons, keypoints, qa, refs_, examples_chart=''):
    """compare: (title, head, rows); mech: (title, [(b, t)]); worked: (title, [paras]) or None;
    examples: [(name, text)]"""
    s = f'<section id="{sid}" class="part">\n  <p class="eyebrow">In focus · {topic}</p>\n  <h2>{h2}</h2>\n  <div style="margin-top:16px"></div>'
    s += callout('<b>Definition.</b> ' + definition)
    n = 1
    s += f'<h3>{n} · {compare[0]}</h3>' + table(compare[1], compare[2]); n += 1
    s += f'<h3>{n} · {mech[0]}</h3>' + steplist(mech[1]); n += 1
    if worked:
        s += f'<h3>{n} · {worked[0]}</h3>' + col(*worked[1]); n += 1
    s += f'<h3>{n} · Real-life examples from this volume</h3>' + col(*[f'<b>{a}.</b> {b}' for a, b in examples]) + examples_chart; n += 1
    s += f'<h3>{n} · Advantages and limitations</h3>' + proscons(pros, cons, ptitle='Advantages', ctitle='Limitations'); n += 1
    s += f'<h3>{n} · Key points</h3>' + steplist(keypoints)
    s += '<h3>Questions to check understanding</h3>' + ''.join(f'<details class="qa"><summary>{q}</summary><div class="col"><p>{a}</p></div></details>' for q, a in qa)
    s += refs(refs_)
    return s + '</section>\n'


TOC = {}

def v02():
    TOC[2] = ('3+3 dose escalation', 'Rules, starting dose, operating characteristics, Project Optimus')
    tbl = [[f'{p:.0%}', f'{q:.0%}'] for p, q in ((0.1, 0.906), (0.2, 0.709), (0.3, 0.494), (0.4, 0.309), (0.5, 0.172))]
    return infocus('infocus', '3+3 dose escalation', 'The 3+3 design: rules, dose selection and why it is being replaced',
        'The 3+3 design is a rule-based Phase I dose-escalation method. Patients are treated in cohorts of three at increasing dose levels; the decision to escalate, expand or stop depends only on the number of dose-limiting toxicities (DLTs) seen at the current dose. The maximum tolerated dose (MTD) is the highest dose at which no more than 1 of 6 patients has a DLT.',
        ('The decision rules', ['DLTs at current dose', 'Action'], [
            ['0 of 3', 'Escalate to the next dose level'],
            ['1 of 3', 'Treat 3 more at the same dose (6 in total)'],
            ['1 of 6', 'Escalate'],
            ['≥ 2 of 3, or ≥ 2 of 6', 'Stop: this dose exceeds the MTD; the next lower dose (if 6 treated with ≤ 1 DLT) is the MTD'],
        ]),
        ('How a 3+3 trial is built', [
            ('Starting dose.', 'For cytotoxics, usually one-tenth of the dose that is severely toxic to 10% of rodents (STD₁₀); otherwise the FDA maximum recommended starting dose (MRSD) method: convert the animal NOAEL to a human equivalent dose by body-surface area and divide by a safety factor (typically 10). For high-risk biologics, the minimal anticipated biological effect level (MABEL).'),
            ('Dose increments.', 'Classically a "modified Fibonacci" sequence: +100%, +67%, +50%, +40%, then +33%. Accelerated titration designs use single-patient cohorts and 100% steps until the first moderate toxicity.'),
            ('DLT definition and window.', 'Pre-specified (for example grade 4 neutropenia > 7 days, febrile neutropenia, grade ≥ 3 non-haematological toxicity) and assessed in cycle 1.'),
            ('RP2D.', 'The recommended Phase II dose is usually the MTD or one level below, adjusted for PK, PD and later-cycle tolerability.'),
        ]),
        ('Operating characteristics: why 3+3 is imprecise', [
            'The chance of escalating past a dose depends only on its true DLT rate p: P(escalate) = (1 − p)³ + 3p(1 − p)² × (1 − p)³. Even a dose with a 30% DLT rate is passed almost half the time, and a dose with a 10% DLT rate is wrongly stopped about 1 time in 10.',
            table(['True DLT rate at a dose', 'Chance the 3+3 escalates past it'], tbl),
            'Simulation studies consistently show that the 3+3 identifies the correct MTD less often than model-based designs (Volume 3) and treats more patients at sub-therapeutic doses. It also assumes toxicity and efficacy both rise with dose, which is not true for most targeted drugs and antibodies.']),
        [('Docetaxel first-in-human', '65 patients over 10 dose levels (5 to 115 mg/m²); neutropenia was dose-limiting and the recommended dose became 100 mg/m² every 3 weeks. A textbook cytotoxic escalation.'),
         ('Vemurafenib BRIM-1', 'The first formulation gave poor exposure; after reformulation, escalation reached 1,120 mg twice daily, where 4 of 6 patients had DLTs. The RP2D was set at 960 mg twice daily, and 26 of 32 BRAF V600E melanoma patients (81%) responded in the extension cohort.'),
         ('Trastuzumab deruxtecan', '24 patients across 6 levels (0.8 to 8.0 mg/kg); no DLTs, so no MTD was reached. The dose was chosen on PK, activity and later-cycle tolerability, the situation Project Optimus now addresses.')],
        ['Simple, transparent, needs no software or statistician at each decision', 'Conservative: few patients overdosed', 'Accepted by every regulator and ethics committee', 'Works well enough for cytotoxics with a steep dose–toxicity curve'],
        ['MTD estimate is imprecise (based on 6 patients)', 'Many patients treated at sub-therapeutic doses', 'Ignores information from lower doses', 'Toxicity-driven; unsuited to targeted drugs and antibodies with a flat dose–toxicity curve', 'Late-cycle toxicity not captured'],
        [('Rule.', '0/3 escalate; 1/3 expand to 6; ≥ 2 stop. MTD = highest dose with ≤ 1/6 DLT.'),
         ('Starting dose.', 'STD₁₀/10 (cytotoxics), MRSD from NOAEL with a 10-fold safety factor, or MABEL for high-risk biologics.'),
         ('Increments.', 'Modified Fibonacci; accelerated titration as an alternative.'),
         ('Weakness.', 'Poor MTD accuracy; a 30%-DLT dose is passed about half the time.'),
         ('Modern direction.', 'Model-based designs and randomized dose optimization (FDA Project Optimus, 2024 guidance).')],
        [('What is the definition of the MTD in a 3+3 design?', 'The highest dose level at which no more than 1 of 6 patients experiences a dose-limiting toxicity.'),
         ('Why is the modified Fibonacci sequence used?', 'Increments shrink as dose rises (+100%, +67%, +50%, +40%, +33%), so early steps move quickly through likely safe doses and later steps are cautious near the expected MTD.'),
         ('Why did trastuzumab deruxtecan not have an MTD?', 'No dose-limiting toxicities occurred up to 8.0 mg/kg, so the rule never stopped escalation; the dose had to be chosen on PK, activity and tolerability.'),
         ('What is MABEL and when is it used?', 'The minimal anticipated biological effect level, used to set the first-in-human dose for high-risk biologics (agonists, immune activators) after the TGN1412 incident, instead of a NOAEL-based dose.')],
        ['Storer BE. Design and analysis of phase I clinical trials. Biometrics 1989;45:925–37.',
         'Le Tourneau C, Lee JJ, Siu LL. Dose escalation methods in phase I cancer clinical trials. J Natl Cancer Inst 2009;101:708–20.',
         'Simon R, Freidlin B, Rubinstein L, et al. Accelerated titration designs for phase I clinical trials in oncology. J Natl Cancer Inst 1997;89:1138–47.',
         'US FDA. Estimating the maximum safe starting dose in initial clinical trials for therapeutics in adult healthy volunteers. 2005.',
         'US FDA. Optimizing the dosage of human prescription drugs and biological products for the treatment of oncologic diseases. 2024.'])


def v03():
    TOC[3] = ('Model-based escalation', 'CRM, BOIN, boundaries and why they beat 3+3')
    return infocus('infocus', 'Model-based dose escalation', 'Model-based and model-assisted escalation: CRM and BOIN',
        'Model-based dose-finding designs choose each next dose using all toxicity data accumulated so far and a pre-specified target DLT rate (usually 20–33%). The continual reassessment method (CRM) fits a dose–toxicity model; the Bayesian optimal interval (BOIN) design is "model-assisted": it compares the observed DLT rate at the current dose with two fixed boundaries.',
        ('3+3, CRM and BOIN compared', ['', '3+3', 'CRM', 'BOIN'], [
            ['Target DLT rate', 'Implicit (~17–33%)', 'Explicit (e.g. 25%)', 'Explicit (e.g. 30%)'],
            ['Uses data from', 'Current dose only', 'All doses, via a model', 'Current dose (with PAVA isotonic estimate at the end)'],
            ['Decision tool', 'Rule table', 'Statistical model and software at each step', 'Pre-tabulated escalation/de-escalation boundaries'],
            ['Accuracy of MTD', 'Lowest', 'High', 'Similar to CRM'],
            ['Ease of use', 'Highest', 'Needs a statistician', 'Nearly as simple as 3+3'],
        ]),
        ('How BOIN works', [
            ('Choose the target DLT rate φ.', 'For φ = 30%, the boundaries are λ<sub>e</sub> = 0.236 and λ<sub>d</sub> = 0.358; for φ = 25%, 0.197 and 0.298.'),
            ('Treat a cohort and compute p̂ = DLTs / patients treated at the current dose.', ''),
            ('Decide.', 'If p̂ ≤ λ<sub>e</sub>, escalate; if p̂ ≥ λ<sub>d</sub>, de-escalate; otherwise stay.'),
            ('Eliminate unsafe doses.', 'A dose is dropped if the posterior probability that its DLT rate exceeds φ is above 95% (with at least 3 patients treated).'),
            ('Select the MTD at the end.', 'Isotonic regression (PAVA) across doses; choose the dose whose estimate is closest to φ.'),
        ]),
        ('How CRM differs', [
            'CRM starts with a "skeleton" of prior DLT guesses at each dose and a one-parameter model (for example a power model). After every cohort the model is updated and the next patient receives the dose whose estimated DLT rate is closest to the target. Safety modifications (no dose skipping, start at the lowest dose, cohorts of 2–3) are now standard. EWOC adds a constraint on the probability of overdosing.',
            'In 2021 the FDA granted BOIN a fit-for-purpose designation for dose finding, which has accelerated its use.']),
        [('HIPEC paclitaxel + cisplatin', 'BOIN with a 25% target. DLTs were 0, 2 and 4 at 150, 175 and 200 mg/m² intraperitoneal paclitaxel; 175 mg/m² (with cisplatin 75 mg/m²) was the MTD in 21 patients.'),
         ('Lapatinib + paclitaxel', 'Model-based estimation gave a posterior DLT rate of 0.17 at 2,000 mg twice daily (95% credible interval 0.01–0.53), showing how wide uncertainty stays with 16 patients.'),
         ('NIVIX', 'BOIN with a 30% target. All 4 patients at 100 mg/day had no protocol DLT, so the rule said escalate, but the trial closed for slow COVID-era accrual before any escalation.')],
        ['More accurate MTD than 3+3', 'Fewer patients at sub-therapeutic doses', 'Any target DLT rate, any cohort size', 'BOIN boundaries can be printed in the protocol in advance', 'Handles late or partial toxicity extensions (TITE-CRM, TITE-BOIN)'],
        ['CRM needs software and statistical support at each decision', 'Prior skeleton choice influences early decisions', 'Still toxicity-driven; does not optimise efficacy', 'Small samples still give wide uncertainty', 'Some committees remain unfamiliar with the methods'],
        [('Target.', 'Pre-specified DLT rate, typically 25–30%.'),
         ('BOIN boundaries.', '0.236 / 0.358 for φ = 30%; escalate below, de-escalate above, stay between.'),
         ('CRM.', 'Updates a dose–toxicity model after every cohort; assigns the dose closest to target.'),
         ('Performance.', 'Both identify the true MTD more often than 3+3 and treat fewer patients at ineffective doses.'),
         ('Regulatory.', 'FDA fit-for-purpose designation for BOIN (2021).')],
        [('What does BOIN do if 1 of 3 patients has a DLT at a target of 30%?', 'p̂ = 0.33, which lies between 0.236 and 0.358, so it stays at the same dose.'),
         ('What is a CRM "skeleton"?', 'The set of prior guesses of the DLT probability at each dose level, used with the model before data accumulate.'),
         ('Why is BOIN called model-assisted?', 'Its decisions use fixed boundaries derived from a model, so no model needs to be fitted during the trial.'),
         ('How is the MTD chosen at the end of a BOIN trial?', 'By isotonic regression (pooled adjacent violators algorithm) across doses, selecting the dose whose estimate is closest to the target.')],
        ['O\'Quigley J, Pepe M, Fisher L. Continual reassessment method: a practical design for phase 1 clinical trials in cancer. Biometrics 1990;46:33–48.',
         'Liu S, Yuan Y. Bayesian optimal interval designs for phase I clinical trials. J R Stat Soc Ser C 2015;64:507–23.',
         'Yuan Y, Hess KR, Hilsenbeck SG, Gilbert MR. Bayesian optimal interval design: a simple and well-performing design for phase I oncology trials. Clin Cancer Res 2016;22:4291–301.',
         'Le Tourneau C, Lee JJ, Siu LL. Dose escalation methods in phase I cancer clinical trials. J Natl Cancer Inst 2009;101:708–20.'])


def v04():
    TOC[4] = ('Seamless Phase I/II', 'Expansion cohorts, biomarker enrichment, oversight')
    return infocus('infocus', 'Seamless Phase I/II and expansion cohorts', 'Seamless Phase I/II: from first dose to signal in one protocol',
        'A seamless Phase I/II (first-in-human, multiple-expansion-cohort) trial combines dose escalation with several expansion cohorts in one protocol. Each expansion cohort asks its own question (a tumour type, a biomarker group, a dose or schedule) and can enrol hundreds of patients, so the trial can move directly from first dose to registration-quality activity data.',
        ('Traditional sequence vs seamless protocol', ['', 'Separate Phase I then Phase II', 'Seamless Phase I/II'], [
            ['Protocols', 'Two or more, each with its own approval', 'One, amended as data emerge'],
            ['Time between phases', 'Months to years', 'None'],
            ['Cohort size', 'Phase I small; Phase II 30–100', 'Expansions from ~20 to several hundred'],
            ['Statistical plan', 'Pre-specified per trial', 'Must be pre-specified per cohort; risk of ad hoc additions'],
            ['Oversight', 'Standard', 'Needs independent safety committee and regular regulator interaction'],
        ]),
        ('How it is run', [
            ('Escalation part.', 'Rule- or model-based (Volumes 2–3) to find a tolerable dose range; for antibodies often no MTD.'),
            ('Expansion cohorts.', 'Opened by tumour type, biomarker, dose or schedule, each with its own objective, sample size and stopping rule.'),
            ('Biomarker enrichment.', 'A training set defines a biomarker cut-off; a separate validation set confirms it.'),
            ('Safety governance.', 'Independent safety assessment committee, regular aggregate safety review and early regulator contact (FDA 2022 guidance on expansion cohorts).'),
            ('Exit.', 'A randomized Phase III, or accelerated approval when the effect is large in an unmet-need population.'),
        ]),
        None,
        [('KEYNOTE-001', 'Pembrolizumab, analysed in 655 melanoma and 495 NSCLC patients under one protocol. A PD-L1 tumour proportion score ≥ 50% cut-off chosen in a training set gave an objective response rate of 45.2% in the validation set, against 19.4% in all NSCLC. That population became KEYNOTE-024 (Volume 10).'),
         ('CA209-003', 'Nivolumab in 296 patients across five tumour types at 0.1–10 mg/kg. Response was 28%, 27% and 18% in melanoma, RCC and NSCLC; 5-year OS was 34%, 28% and 16%.'),
         ('AURA', 'Osimertinib in 253 patients (31 escalation, 222 expansion). T790M-positive tumours responded in 61% (median PFS 9.6 months) vs 21% in T790M-negative; AURA3 then confirmed PFS 10.1 vs 4.4 months against chemotherapy.')],
        ['Saves years between first dose and pivotal data', 'Biomarker and dose questions can be answered in parallel', 'Large cohorts give precise response estimates', 'Can support accelerated approval'],
        ['Many uncontrolled comparisons; multiplicity and selection bias', 'Exposes many patients before efficacy is shown', 'Protocol becomes complex with frequent amendments', 'Single-arm data cannot separate prognostic from predictive biomarkers'],
        [('Structure.', 'Escalation followed by multiple expansion cohorts under one protocol.'),
         ('Biomarker.', 'Training set to choose a cut-off; separate validation set to confirm it.'),
         ('Oversight.', 'Independent safety committee and pre-specified cohort objectives (FDA 2022).'),
         ('Examples.', 'KEYNOTE-001 (PD-L1 ≥ 50%: ORR 45.2%), CA209-003, AURA (T790M+ ORR 61%).'),
         ('Limit.', 'Needs randomized confirmation (KEYNOTE-024, AURA3).')],
        [('Why does a seamless trial need a separate validation set for a biomarker cut-off?', 'A cut-off chosen on the same data that measure its performance overestimates benefit; an independent validation set gives an unbiased estimate.'),
         ('What did AURA3 add to AURA?', 'A randomized comparison with platinum–pemetrexed, confirming PFS (10.1 vs 4.4 months) and ORR (71% vs 31%).'),
         ('What is the main statistical risk of many expansion cohorts?', 'Multiplicity: with many cohorts some will look positive by chance unless each has a pre-specified hypothesis and error control.')],
        ['US FDA. Expansion cohorts: use in first-in-human clinical trials to expedite development of oncology drugs and biologics. 2022.',
         'Prowell TM, Theoret MR, Pazdur R. Seamless oncology-drug development. N Engl J Med 2016;374:2001–3.',
         'Garon EB, Rizvi NA, Hui R, et al. Pembrolizumab for the treatment of non-small-cell lung cancer. N Engl J Med 2015;372:2018–28.'])


def v05():
    TOC[5] = ('Simon two-stage', 'Hypotheses, optimal vs minimax, a worked design')
    return infocus('infocus', 'Simon two-stage design', 'Simon\'s two-stage design: stopping early for futility in single-arm Phase II',
        'Simon\'s two-stage design is a single-arm Phase II design for a binary endpoint (usually objective response). It tests H₀: p ≤ p₀ (uninteresting response rate) against H₁: p ≥ p₁ (promising rate). After n₁ patients the trial stops for futility if r₁ or fewer respond; otherwise it continues to n patients, and the drug is declared promising if more than r respond.',
        ('Optimal vs minimax vs single-stage', ['', 'Optimal', 'Minimax', 'Single-stage'], [
            ['Minimises', 'Expected sample size under H₀', 'Maximum sample size', '—'],
            ['Stage 1', 'Often small, stops early more often', 'Larger', 'None'],
            ['Best when', 'Drug likely inactive; accrual fast', 'Accrual slow; total size matters', 'No interim possible'],
        ]),
        ('Building the design', [
            ('Set p₀.', 'The response rate of standard therapy or historical control (what would not be worth pursuing).'),
            ('Set p₁.', 'The response rate that would justify further study (usually p₀ + 15–20 percentage points).'),
            ('Set error rates.', 'One-sided α (commonly 0.05–0.10) and power (0.80–0.90).'),
            ('Search all (r₁, n₁, r, n).', 'Keep designs meeting α and power; choose the one minimising expected N under H₀ (optimal) or maximum N (minimax).'),
        ]),
        ('Worked example: p₀ = 10%, p₁ = 30%, α = 0.05, power 80%', [
            '<b>Optimal design:</b> enrol 10; stop if ≤ 1 response. Otherwise enrol to 29; declare promising if ≥ 6 responses (reject H₀ if > 5). Probability of early termination under H₀ = 74%; expected sample size under H₀ = 15.0.',
            '<b>Minimax design:</b> enrol 15; stop if ≤ 1 response; otherwise to 25, promising if > 5. Expected size under H₀ = 19.5; maximum 25.',
            'These match the designs in Simon\'s original tables; the calculator in this volume reproduces them for any inputs.']),
        [('Sunitinib in neuroendocrine tumours', '107 patients in two cohorts: pancreatic NET 11 of 66 responded (16.7%) vs 1 of 41 carcinoid (2.4%). The cohort split exposed different activity, and the Phase III in pancreatic NET confirmed PFS 11.4 vs 5.5 months (HR 0.42).'),
         ('Everolimus + octreotide', '60 patients (30 carcinoid, 30 islet cell); intention-to-treat response 20%, median PFS 60 weeks. A single-arm signal that led to the RADIANT Phase III programme.'),
         ('ERIVANCE BCC (vismodegib)', 'Two cohorts with different null hypotheses: metastatic 10 of 33 (30%) against H₀ 10%, locally advanced 27 of 63 (43%) against H₀ 20%. Both rejected H₀, and the trial supported FDA approval in 2012 without a randomized comparison.')],
        ['Small, fast, ethical: stops early if the drug is inactive', 'Exact binomial operating characteristics', 'Easy to pre-specify and audit', 'Can support approval when effects are large and the disease is rare'],
        ['Depends on a correct historical p₀', 'Binary endpoint only; ignores duration', 'Single-arm: cannot separate drug effect from patient selection', 'Accrual often continues while stage 1 responses are assessed'],
        [('Hypotheses.', 'H₀: p ≤ p₀ vs H₁: p ≥ p₁, one-sided.'),
         ('Rule.', 'Stop after n₁ if ≤ r₁ responses; promising after n if > r responses.'),
         ('Optimal vs minimax.', 'Minimises expected N under H₀ vs maximum N.'),
         ('Example.', 'p₀ 10%, p₁ 30%: optimal 1/10, 5/29 (EN 15.0).'),
         ('Use.', 'ERIVANCE: H₀ 10% and 20% rejected; supported approval.')],
        [('What does "optimal" minimise in Simon\'s design?', 'The expected sample size when the drug is truly ineffective (under H₀).'),
         ('Why did ERIVANCE use different null rates for the two cohorts?', 'Locally advanced and metastatic basal cell carcinoma have different expected responses to existing options, so the uninteresting rate (p₀) differed: 20% vs 10%.'),
         ('What is the main weakness of any single-arm Phase II?', 'The comparison is with a historical rate, so differences in patient selection can create or hide an apparent drug effect.')],
        ['Simon R. Optimal two-stage designs for phase II clinical trials. Control Clin Trials 1989;10:1–10.',
         'Sekulic A, Migden MR, Oro AE, et al. Efficacy and safety of vismodegib in advanced basal-cell carcinoma. N Engl J Med 2012;366:2171–9.',
         'Raymond E, Dahan L, Raoul JL, et al. Sunitinib malate for the treatment of pancreatic neuroendocrine tumors. N Engl J Med 2011;364:501–13.'])


def v06():
    TOC[6] = ('Basket trials', 'One target, many histologies; borrowing and multiplicity')
    fw = [[str(k), f'{1 - 0.95 ** k:.0%}'] for k in (1, 3, 6, 10)]
    return infocus('infocus', 'Basket trials', 'Basket trials: one drug, one biomarker, many tumour types',
        'A basket trial tests one targeted drug in patients who share a molecular alteration (for example BRAF V600E or an NTRK fusion), regardless of where the tumour arose. Each tumour type forms a "basket" (cohort). It is one of the master-protocol designs, alongside umbrella and platform trials.',
        ('Basket, umbrella and platform compared', ['', 'Basket', 'Umbrella', 'Platform'], [
            ['Drugs', 'One', 'Several', 'Several, added or dropped over time'],
            ['Diseases', 'Several histologies', 'One histology', 'One or several'],
            ['Assignment', 'By shared biomarker', 'By different biomarkers', 'By biomarker or randomization'],
            ['Typical endpoint', 'Response per basket', 'Response or PFS per sub-study', 'Any; often with shared control'],
            ['Example', 'VE-BASKET, larotrectinib', 'Lung-MAP, BATTLE', 'I-SPY2, STAMPEDE'],
        ]),
        ('Design choices', [
            ('Independent baskets.', 'Each basket has its own Simon or exact-binomial design. Simple, but small baskets have little power.'),
            ('Pooled analysis.', 'All baskets combined. Powerful if the effect is similar, misleading if histology matters.'),
            ('Bayesian hierarchical borrowing.', 'Baskets "borrow" information in proportion to how similar their results are; reduces sample size but can inflate false positives in a truly negative basket.'),
            ('Rare baskets.', 'An "all others" basket captures uncommon histologies for exploratory signals.'),
        ]),
        ('Multiplicity: the cost of many baskets', [
            'If each basket is tested at one-sided α = 0.05 and the drug is inactive everywhere, the chance that at least one basket looks positive by chance rises quickly:',
            table(['Baskets', 'Chance of ≥ 1 false positive'], fw),
            'This is why basket results need pre-specified hypotheses, confirmation in independent cohorts, or biological plausibility before approval.']),
        [('VE-BASKET (vemurafenib)', '122 BRAF V600 patients. Response was 42% in NSCLC and 43% in Erdheim–Chester disease/Langerhans cell histiocytosis, but 0% in colorectal cancer alone and 4% with cetuximab. The same mutation behaved differently by histology.'),
         ('NCI-MATCH', '5,954 patients screened, 93% profiling success, 37.6% had an actionable alteration but only 17.8% were assigned to a sub-protocol. 7 of 27 substudies were positive. A "basket of baskets" that showed the screening burden.'),
         ('Larotrectinib (NTRK fusions)', 'Pooled analysis of 159 patients (153 evaluable): response 79% (121 of 153), complete response 16%, median duration of response 35.2 months. Supported tissue-agnostic approval.')],
        ['Makes rare molecular subsets studiable', 'One protocol, one assay, many histologies', 'Can support tissue-agnostic approval when effect is large and consistent', 'Shows whether histology modifies the drug effect'],
        ['Small baskets: imprecise estimates', 'Multiplicity and false-positive baskets', 'Borrowing can mislead when histologies truly differ', 'Large screening effort for few eligible patients', 'Usually single-arm'],
        [('Concept.', 'One drug and one biomarker across many histologies.'),
         ('Analysis.', 'Independent, pooled or Bayesian hierarchical.'),
         ('Multiplicity.', 'Six baskets at α 0.05 give a ~26% chance of a false positive somewhere.'),
         ('Lesson.', 'VE-BASKET: histology matters (NSCLC 42% vs CRC 0%).'),
         ('Success.', 'Larotrectinib ORR 79%: tissue-agnostic approval.')],
        [('What is the key difference between a basket and an umbrella trial?', 'A basket tests one drug across many tumour types sharing a biomarker; an umbrella tests many drugs within one tumour type, assigned by different biomarkers.'),
         ('Why did vemurafenib fail in BRAF-mutant colorectal cancer?', 'Colorectal cells re-activate MAPK signalling through EGFR feedback when BRAF is inhibited, so the histological context changes the response; adding cetuximab only partly helped (4%).'),
         ('What is the risk of Bayesian borrowing?', 'A truly inactive basket can be pulled towards the positive baskets and appear active.')],
        ['Woodcock J, LaVange LM. Master protocols to study multiple therapies, multiple diseases, or both. N Engl J Med 2017;377:62–70.',
         'Park JJH, Siden E, Zoratti MJ, et al. Systematic review of basket trials, umbrella trials, and platform trials: a landscape analysis of master protocols. Trials 2019;20:572.',
         'Hyman DM, Puzanov I, Subbiah V, et al. Vemurafenib in multiple nonmelanoma cancers with BRAF V600 mutations. N Engl J Med 2015;373:726–36.'])


def v07():
    TOC[7] = ('Umbrella trials', 'One disease, many targets; screening yield')
    yld = [['10%', '90%', '60%', f'{10 / (0.10 * 0.9 * 0.6):.0f}'], ['5%', '90%', '60%', f'{10 / (0.05 * 0.9 * 0.6):.0f}'], ['2%', '90%', '60%', f'{10 / (0.02 * 0.9 * 0.6):.0f}']]
    return infocus('infocus', 'Umbrella trials', 'Umbrella trials: one disease, many biomarker-defined sub-studies',
        'An umbrella trial enrols patients with a single disease, profiles each tumour with a common assay, and assigns patients to biomarker-matched sub-studies (each with its own drug), with a "non-match" sub-study for those without a qualifying alteration. One screening infrastructure supports many questions.',
        ('Fixed vs adaptive umbrella', ['', 'Fixed assignment (e.g. Lung-MAP, ALCHEMIST)', 'Adaptive randomization (e.g. BATTLE)'], [
            ['Assignment', 'By biomarker rule', 'Randomized, probabilities updated by outcome and biomarker'],
            ['Control', 'Often randomized vs standard within each sub-study', 'Arms compared with each other'],
            ['Strength', 'Clean comparisons per sub-study', 'Patients steered towards better arms'],
            ['Weakness', 'Small sub-studies for rare alterations', 'Complex; outcome must be quick (e.g. 8-week disease control)'],
        ]),
        ('How it works', [
            ('Common screening.', 'One validated panel (e.g. FoundationOne in Lung-MAP) for every patient.'),
            ('Assignment algorithm.', 'Pre-specified hierarchy when a patient has several alterations.'),
            ('Sub-studies.', 'Each with its own hypothesis, sample size and stopping rule; can open or close independently.'),
            ('Non-match arm.', 'Keeps unselected patients in the protocol and maintains accrual.'),
        ]),
        ('Screening yield: how many patients must be tested?', [
            'Patients screened per enrolled patient = 1 ÷ (biomarker prevalence × assay success × proportion eligible and willing). To enrol 10 patients:',
            table(['Biomarker prevalence', 'Assay success', 'Eligible and consent', 'Patients to screen'], yld),
            'This arithmetic explains why umbrella trials need national networks and why rare-alteration sub-studies often close for slow accrual.']),
        [('Lung-MAP (SWOG S1400)', '1,864 patients enrolled with squamous NSCLC; 90.9% had biomarker results, but only 655 registered to a sub-study (9 sub-studies: 6 matched, 3 non-match). Low match rates and modest responses showed the limits of targeting in squamous disease. S1400I (nivolumab ± ipilimumab) closed for futility (HR 0.87).'),
         ('BATTLE', '255 patients randomized after a mandatory fresh biopsy; adaptive randomization sent 41% to sorafenib, which gave 61% disease control in KRAS-mutant vs 32% in other arms. 8-week disease control overall 46%.'),
         ('ALCHEMIST', 'Adjuvant umbrella in resected stage IB–IIIA non-squamous NSCLC (~8,000 planned for screening). The EGFR sub-trial (erlotinib vs observation) gave DFS HR 0.75 (95% CI 0.55–1.02) and no overall survival gain.')],
        ['One screening platform serves many questions', 'Patients have a better chance of matched therapy', 'Sub-studies can be added or closed independently', 'Shared infrastructure lowers cost per question'],
        ['Very large screening effort', 'Rare alterations give tiny sub-studies', 'Complex governance with several drug companies', 'Biomarker may be prognostic, not predictive'],
        [('Concept.', 'One disease, many biomarkers and drugs, with a non-match arm.'),
         ('Yield.', 'Screened = enrolled ÷ (prevalence × assay success × eligibility).'),
         ('Lung-MAP.', '1,864 enrolled, 655 on sub-studies.'),
         ('BATTLE.', 'Adaptive randomization; sorafenib favoured in KRAS-mutant tumours.'),
         ('ALCHEMIST.', 'Adjuvant setting; EGFR sub-trial DFS HR 0.75, no OS gain.')],
        [('Why does an umbrella trial include a non-match sub-study?', 'To offer a study treatment to patients without a qualifying alteration, which keeps enrolment efficient and gives useful comparison data.'),
         ('If a biomarker occurs in 5% of patients, how many must be screened to enrol 10?', 'About 370, assuming 90% assay success and 60% eligibility and consent.'),
         ('What does "adaptive randomization" mean in BATTLE?', 'The probability of assignment to each arm was updated from accumulating disease-control results within biomarker groups.')],
        ['Woodcock J, LaVange LM. Master protocols to study multiple therapies, multiple diseases, or both. N Engl J Med 2017;377:62–70.',
         'Redman MW, Papadimitrakopoulou VA, Minichiello K, et al. Biomarker-driven therapies for previously treated squamous non-small-cell lung cancer (Lung-MAP SWOG S1400). Lancet Oncol 2020;21:1589–601.',
         'Park JJH, Siden E, Zoratti MJ, et al. Systematic review of basket trials, umbrella trials, and platform trials. Trials 2019;20:572.'])


def v08():
    TOC[8] = ('Bayesian adaptive platforms', 'Predictive probability, graduation, shared and non-concurrent controls')
    return infocus('infocus', 'Bayesian adaptive platform trials', 'Bayesian adaptive platform trials: learning while randomizing',
        'A platform trial is a perpetual master protocol in which several experimental arms are tested against a shared control, arms enter and leave according to pre-specified decision rules, and randomization probabilities can adapt to accumulating results. Bayesian platforms use posterior and predictive probabilities to decide when an arm "graduates" or stops for futility.',
        ('Frequentist fixed trial vs Bayesian platform', ['', 'Fixed two-arm trial', 'Bayesian adaptive platform'], [
            ['Arms', 'Fixed at start', 'Added and dropped over time'],
            ['Randomization', 'Fixed ratio', 'Response-adaptive, often within biomarker signatures'],
            ['Decision quantity', 'P value at the end', 'Posterior probability of benefit; predictive probability of success in a future Phase III'],
            ['Control arm', 'Own control', 'Shared; concurrent and sometimes non-concurrent'],
            ['Error control', 'Pre-specified α', 'Calibrated by simulation to keep type I error acceptable'],
        ]),
        ('Key Bayesian quantities', [
            ('Prior.', 'What is believed before data; usually weak or sceptical.'),
            ('Posterior probability.', 'Probability that the arm is better than control, given data so far.'),
            ('Predictive probability.', 'Probability that a future confirmatory trial of a given size would be positive. I-SPY2 graduates an arm at ≥ 85% for a 300-patient Phase III and drops it below 10%.'),
            ('Simulation.', 'Operating characteristics (false-positive rate, power) are estimated by simulating thousands of trials before starting.'),
        ]),
        ('Concurrent vs non-concurrent controls', [
            'Shared controls make platforms efficient, but controls randomized before an arm opened (non-concurrent) can differ because practice, imaging or patient mix changes over time. Results that rely on non-concurrent controls need a time-trend adjustment or a sensitivity analysis using concurrent controls only.']),
        [('I-SPY2 (neoadjuvant breast cancer)', '10 biomarker signatures defined by HR, HER2 and MammaPrint. Pembrolizumab graduated in TNBC with an estimated pCR of 60% vs 22%; KEYNOTE-522 then confirmed pCR 64.8% vs 51.2%. Arm sizes stayed small (pembrolizumab 69 vs 181 controls).'),
         ('GBM AGILE (glioblastoma)', 'Overall survival is the primary endpoint in three subtypes. Regorafenib stopped when its predictive power fell below 25%. Paxalisib in newly diagnosed unmethylated disease showed 15.5 vs 11.9 months against concurrent controls but only 14.8 vs 13.8 months against all accumulated controls: the control choice changed the message.'),
         ('BATTLE-2 (NSCLC)', '200 patients randomized adaptively by KRAS status across four arms; 8-week disease control 48%. The best KRAS-mutant result was 62% with MK-2206 + selumetinib, but the pre-specified KRAS predictive hypothesis was not confirmed.')],
        ['Tests many drugs efficiently with shared controls', 'More patients assigned to better arms', 'Biomarker signatures identified during the trial', 'Infrastructure reused for years'],
        ['Complex statistics; simulation needed to show error control', 'Time trends bias non-concurrent comparisons', 'Graduation by predictive probability is not proof of benefit', 'Operational and drug-supply complexity', 'Regulators may require separate confirmation'],
        [('Platform.', 'Perpetual protocol; arms enter and leave; shared control.'),
         ('Bayesian decisions.', 'Posterior and predictive probability; I-SPY2 graduates at ≥ 85%, drops at < 10%.'),
         ('Control caution.', 'Non-concurrent controls can mislead (GBM AGILE paxalisib).'),
         ('Success.', 'I-SPY2 pembrolizumab → KEYNOTE-522 confirmation.'),
         ('Calibration.', 'Type I error is checked by simulation.')],
        [('What is predictive probability in I-SPY2?', 'The probability that the arm would succeed in a future 300-patient randomized Phase III trial within the same signature, calculated from current data.'),
         ('Why can non-concurrent controls bias a platform trial?', 'Patients randomized at different times may differ in prognosis or care, so an apparent benefit may reflect time rather than treatment.'),
         ('How are false-positive rates controlled in a Bayesian platform?', 'By choosing decision thresholds and checking, through extensive simulation, that the chance of graduating an ineffective arm stays acceptably low.')],
        ['Berry DA. Bayesian clinical trials. Nat Rev Drug Discov 2006;5:27–36.',
         'Saville BR, Berry SM. Efficiencies of platform clinical trials: a vision of the future. Clin Trials 2016;13:358–66.',
         'US FDA. Adaptive designs for clinical trials of drugs and biologics. 2019.',
         'Nanda R, Liu MC, Yau C, et al. Effect of pembrolizumab plus neoadjuvant chemotherapy on pathologic complete response in women with early-stage breast cancer (I-SPY2). JAMA Oncol 2020;6:676–84.'])


def v09():
    TOC[9] = ('Seamless Phase II/III', 'Operational vs inferential seamlessness, interim selection')
    return infocus('infocus', 'Seamless Phase II/III and signal-to-confirmation designs', 'Seamless Phase II/III: carrying a signal straight into confirmation',
        'A seamless Phase II/III design combines a learning stage (selecting a treatment, dose or population, often on an early endpoint) and a confirming stage (testing on the definitive endpoint) in one protocol. In an <b>operationally seamless</b> design the two stages are analysed separately; in an <b>inferentially seamless</b> design patients from both stages contribute to the final test, which requires statistical methods that control type I error.',
        ('Operationally vs inferentially seamless', ['', 'Operationally seamless', 'Inferentially seamless'], [
            ['Stage 1 data used in final analysis', 'No', 'Yes'],
            ['Statistical method', 'Standard', 'Combination tests, closed testing, alpha-spending'],
            ['Saving', 'Time (no gap)', 'Time and patients'],
            ['Regulatory scrutiny', 'Lower', 'Higher; needs pre-specification and firewalls'],
        ]),
        ('Typical structure', [
            ('Stage 1.', 'Several arms, doses or subgroups; intermediate endpoint (response, PFS) at a pre-planned interim.'),
            ('Interim decision.', 'An independent committee selects arms or populations by pre-specified rules; the sponsor stays blinded.'),
            ('Stage 2.', 'Selected arm(s) continue against control to the definitive endpoint (often OS or PFS).'),
            ('Analysis.', 'Combine stages with methods that account for selection, or analyse stage 2 alone.'),
        ]),
        None,
        [('FOCUS4 (metastatic colorectal cancer)', '1,434 patients registered at 88 UK hospitals; 361 (25%) randomized into four sub-trials after initial chemotherapy. FOCUS4-C (adavosertib, RAS/TP53-mutant) improved PFS (HR 0.35) and FOCUS4-N (capecitabine maintenance) HR 0.40. Each sub-trial had built-in interim futility stops.'),
         ('National Lung Matrix Trial', '5,467 patients screened, 2,007 molecularly eligible on a 28-gene panel, 302 treated in 19 reported cohorts. A Bayesian design estimated the posterior probability of benefit per cohort; signals were concentrated in never-smoker cancers.'),
         ('TAPUR', 'A pragmatic ASCO study of approved drugs used off-label in community practice. Each cohort enrols 10; if ≥ 2 show disease control (objective response or stable disease ≥ 16 weeks) it expands to 28, and is promising if ≥ 7 of 28.')],
        ['No gap between learning and confirming', 'Fewer patients overall if stages are combined', 'Early futility stops save resources', 'Adapts to emerging biomarker information'],
        ['Complex type I error control when stages are combined', 'Intermediate endpoint may not predict the final one', 'Interim results must be firewalled from the sponsor', 'Logistics of drug supply for arms that may stop'],
        [('Two stages.', 'Learn (select) then confirm, in one protocol.'),
         ('Types.', 'Operationally seamless (separate analysis) vs inferentially seamless (combined, needs error control).'),
         ('FOCUS4.', '361 of 1,434 randomized; FOCUS4-C HR 0.35.'),
         ('NLMT.', 'Bayesian cohorts; 302 treated of 5,467 screened.'),
         ('TAPUR.', '≥ 2/10 → 28; promising if ≥ 7/28.')],
        [('What makes a design "inferentially" seamless?', 'Data from the learning stage are included in the final confirmatory analysis, so selection must be accounted for to control type I error.'),
         ('Why must interim selection be done by an independent committee?', 'Knowledge of comparative interim results by the sponsor could influence the conduct of the remaining trial and bias the final result.'),
         ('What is the TAPUR decision rule?', 'Enrol 10; expand to 28 if at least 2 achieve disease control; declare promising if at least 7 of 28 do.')],
        ['Bretz F, Koenig F, Brannath W, Glimm E, Posch M. Adaptive designs for confirmatory clinical trials. Stat Med 2009;28:1181–217.',
         'US FDA. Adaptive designs for clinical trials of drugs and biologics. 2019.',
         'Seligmann JF, Fisher DJ, Brown LC, et al. Inhibition of WEE1 is effective in TP53- and RAS-mutant metastatic colorectal cancer: a randomized trial (FOCUS4-C). J Clin Oncol 2021;39:3705–15.'])


def v10():
    TOC[10] = ('The randomized controlled trial', 'Randomization, blinding, ITT, events and crossover')
    return infocus('infocus', 'The two-arm randomized controlled trial', 'The randomized controlled trial: the reference design for confirmation',
        'A randomized controlled trial (RCT) assigns participants by chance to an experimental or control treatment so that, on average, known and unknown prognostic factors are balanced. Differences in outcome can then be attributed to treatment. Phase III oncology RCTs are usually event-driven, with time-to-event primary endpoints (OS or PFS).',
        ('Elements of a well-designed RCT', ['Element', 'Purpose', 'Common methods'], [
            ['Randomization', 'Removes selection bias; balances prognosis', 'Permuted blocks, stratification, minimisation'],
            ['Allocation concealment', 'Prevents knowing the next assignment', 'Central web or IVRS randomization'],
            ['Blinding', 'Prevents performance and assessment bias', 'Placebo, blinded independent central review (BICR) of scans'],
            ['Intention-to-treat (ITT)', 'Preserves randomization in analysis', 'Analyse as randomized'],
            ['Pre-specified endpoint and α', 'Avoids multiplicity and selective reporting', 'Hierarchical testing, alpha-spending at interims'],
        ]),
        ('Sample size for a time-to-event endpoint', [
            ('Specify the hazard ratio.', 'The smallest clinically worthwhile effect (e.g. HR 0.70).'),
            ('Specify α and power.', 'Commonly two-sided 5% and 80–90%.'),
            ('Compute events (Schoenfeld).', 'd = 4(z<sub>α/2</sub> + z<sub>β</sub>)² / (ln HR)² for 1:1 allocation. For HR 0.70, α 0.05, power 90%: about 331 events.'),
            ('Convert events to patients.', 'Divide by the expected probability of an event during follow-up; this volume\'s calculator handles 2–4 arms and unequal ratios.'),
            ('Plan interims.', 'O\'Brien–Fleming-type boundaries keep most α for the final analysis.'),
        ]),
        ('Why overall survival can disagree with PFS', [
            'Crossover to the experimental drug after progression, effective later therapies and long post-progression survival all dilute OS differences. Missing survival follow-up that differs between arms adds further uncertainty.']),
        [('KEYNOTE-024', '305 patients with PD-L1 ≥ 50% NSCLC; PFS primary. At 5 years, median OS 26.3 vs 13.4 months (HR 0.62) and 5-year OS 31.9% vs 16.3%, despite 66% effective crossover from chemotherapy to anti-PD-(L)1 therapy.'),
         ('PALOMA-2', '666 patients randomized 2:1 to palbociclib or placebo with letrozole; a large PFS gain, but final OS 53.9 vs 51.2 months (HR 0.96, not significant). Missing survival status was imbalanced (13.3% vs 21.2%), and more control patients later received a CDK4/6 inhibitor.'),
         ('CheckMate 067', '945 patients randomized 1:1:1 (nivolumab + ipilimumab, nivolumab, ipilimumab). At 10 years, OS was 43%, 37% and 19%; the combination vs nivolumab comparison (HR 0.85) was descriptive only, because the trial was not powered for it.')],
        ['Strongest evidence of causation', 'Balances unknown confounders', 'Accepted standard for approval', 'ITT gives an unbiased estimate of the policy of offering the drug'],
        ['Large, slow and expensive', 'Strict eligibility limits generalisability', 'Crossover can mask OS benefit', 'Open-label designs risk assessment bias without BICR', 'Answers only the pre-specified comparisons'],
        [('Core.', 'Randomization, concealment, blinding, ITT, pre-specified endpoint.'),
         ('Events.', 'Schoenfeld: ~331 events for HR 0.70 at 90% power, two-sided 5%.'),
         ('Interims.', 'O\'Brien–Fleming boundaries; DMC-led.'),
         ('PFS vs OS.', 'Crossover and later therapy dilute OS (PALOMA-2).'),
         ('Descriptive comparisons.', 'Unpowered contrasts (CheckMate 067 combo vs nivo) cannot confirm superiority.')],
        [('What is the difference between randomization and allocation concealment?', 'Randomization generates an unpredictable sequence; concealment prevents anyone enrolling patients from knowing the next assignment before the patient is irreversibly enrolled.'),
         ('Why is the sample size of an oncology RCT expressed in events?', 'Statistical power for time-to-event endpoints depends on the number of events, not the number of patients.'),
         ('Why might a drug improve PFS but not OS?', 'Crossover, effective subsequent therapy and long survival after progression dilute OS differences.')],
        ['ICH E9. Statistical principles for clinical trials. 1998.',
         'Schulz KF, Altman DG, Moher D. CONSORT 2010 statement: updated guidelines for reporting parallel group randomised trials. BMJ 2010;340:c332.',
         'Schoenfeld DA. Sample-size formula for the proportional-hazards regression model. Biometrics 1983;39:499–503.'])


def v11():
    TOC[11] = ('Multi-arm multi-stage platforms', 'Shared control, intermediate outcomes, factorial designs')
    return infocus('infocus', 'Multi-arm multi-stage (MAMS) and factorial designs', 'Multi-arm multi-stage trials: testing many treatments against one control',
        'A multi-arm multi-stage (MAMS) trial compares several experimental arms with a single shared control. At pre-planned interim stages, arms are dropped for lack of benefit on an intermediate outcome (for example failure-free survival), while promising arms continue to the definitive outcome (usually overall survival). New arms can be added, making the trial a platform.',
        ('MAMS vs separate trials vs factorial', ['', 'Separate two-arm trials', 'MAMS', '2 × 2 factorial'], [
            ['Control', 'One per trial', 'Shared by all arms', 'Each factor compared within the same patients'],
            ['Patients needed (4 questions)', '4 × (experimental + control)', 'Fewer: one control serves all', 'Two questions for roughly the price of one, if no interaction'],
            ['Interim dropping', 'Per trial', 'Built in, on intermediate outcome', 'Usually not'],
            ['Key assumption', '—', 'Intermediate outcome predicts lack of OS benefit', 'No (or small) interaction between treatments'],
        ]),
        ('How MAMS works', [
            ('Shared control.', 'Often randomized 2:1:1:1 (control receives more) to keep comparisons precise.'),
            ('Intermediate outcome.', 'Chosen because a lack of effect on it reliably predicts a lack of effect on OS.'),
            ('Stage boundaries.', 'Lenient thresholds at early stages (stop only clearly ineffective arms), stricter later.'),
            ('Adding arms.', 'New comparisons use only concurrently randomized controls.'),
        ]),
        ('Efficiency in numbers', [
            'Four separate trials, each with n experimental and n control patients, need 8n patients. A five-arm MAMS with n per arm needs 5n, about 37% fewer, before counting the further savings from dropping ineffective arms early.']),
        [('STAMPEDE (prostate cancer)', 'About 12,000 men randomized from 2005 to 2023. Docetaxel improved OS (HR 0.78; median 81 vs 71 months), zoledronic acid did not (HR 0.94), abiraterone did (HR 0.63; 3-year OS 83% vs 76%), and celecoxib arms were dropped at interim on failure-free survival.'),
         ('PEACE-1', '1,173 men in a 2 × 2 factorial of abiraterone and radiotherapy. Abiraterone improved radiographic PFS (HR 0.50; 4.5 vs 2.0 years) and OS (HR 0.75) with ADT + docetaxel; radiotherapy gave no OS gain but fewer serious genitourinary events.'),
         ('ProBio', 'An outcome-adaptive platform in metastatic castration-resistant prostate cancer using circulating tumour DNA before each line. Androgen-receptor pathway inhibitors outperformed taxanes (11.1 vs 6.9 months to no longer clinically benefiting), except in TP53-altered disease.')],
        ['Many treatments tested with fewer patients', 'Ineffective arms dropped early', 'New questions added without new infrastructure', 'Factorial designs answer two questions at once'],
        ['Long duration and complex governance', 'Intermediate outcome must be validated', 'Factorial results misleading if treatments interact', 'Standard of care may change during the trial, altering the control'],
        [('MAMS.', 'Several arms vs one shared control, with staged dropping.'),
         ('Intermediate outcome.', 'FFS in STAMPEDE predicts lack of OS benefit.'),
         ('Factorial.', '2 × 2 tests two treatments in one trial if they do not interact (PEACE-1).'),
         ('Results.', 'STAMPEDE: docetaxel HR 0.78, abiraterone HR 0.63.'),
         ('Efficiency.', 'Five-arm MAMS ≈ 37% fewer patients than four separate trials.')],
        [('Why is the control arm often randomized at a higher ratio in MAMS?', 'Because it is compared with every experimental arm, a larger control group improves the precision of all comparisons.'),
         ('What assumption does a 2 × 2 factorial design depend on?', 'That the effect of one treatment does not depend on whether the other is given (no important interaction).'),
         ('Why was failure-free survival used at STAMPEDE interims?', 'It occurs earlier than death, and a lack of effect on it reliably predicts a lack of effect on overall survival.')],
        ['Royston P, Parmar MKB, Qian W. Novel designs for multi-arm clinical trials with survival outcomes with an application in ovarian cancer. Stat Med 2003;22:2239–56.',
         'Parmar MKB, Barthel FMS, Sydes M, et al. Speeding up the evaluation of new agents in cancer. J Natl Cancer Inst 2008;100:1204–14.',
         'James ND, Sydes MR, Clarke NW, et al. Addition of docetaxel, zoledronic acid, or both to first-line long-term hormone therapy in prostate cancer (STAMPEDE). Lancet 2016;387:1163–77.'])


def v12():
    TOC[12] = ('Non-inferiority trials', 'Margins, assay sensitivity, ITT and per-protocol')
    return infocus('infocus', 'Non-inferiority trials', 'Non-inferiority trials: showing a new treatment is not unacceptably worse',
        'A non-inferiority (NI) trial aims to show that a new treatment is not worse than an active control by more than a pre-specified margin (M). It is used when the new treatment offers another advantage (less toxicity, shorter duration, lower cost or easier use). Non-inferiority is shown when the upper limit of the confidence interval for the difference (or HR) lies below the margin.',
        ('Superiority, equivalence and non-inferiority', ['', 'Superiority', 'Non-inferiority', 'Equivalence'], [
            ['Question', 'Is new better?', 'Is new not worse by more than M?', 'Is new within ±M?'],
            ['Null hypothesis', 'No difference', 'New is worse by ≥ M', 'Difference ≥ M in either direction'],
            ['Test', 'Two-sided', 'One-sided (usually 2.5%)', 'Two one-sided tests'],
            ['Sample size', 'Moderate', 'Often large', 'Large'],
        ]),
        ('Choosing the margin (FDA 2016)', [
            ('M1.', 'The entire effect of the active control over placebo, estimated conservatively from historical trials.'),
            ('M2.', 'The largest loss of that effect that is clinically acceptable (often 50% of M1). M2 is the margin actually tested.'),
            ('Constancy assumption.', 'The control\'s effect in the new trial must be similar to its historical effect.'),
            ('Assay sensitivity.', 'The trial must be able to detect a difference if one exists; poor adherence or crossover makes treatments look similar and favours a false NI conclusion.'),
            ('Analysis.', 'Both ITT and per-protocol analyses should support NI, because ITT alone can be biased towards similarity.'),
        ]),
        ('Worked example: events for an HR margin', [
            'If the true HR is 1.0 and the margin is HR 1.30, one-sided α 2.5% and 80% power need about 4 × (1.96 + 0.84)² / (ln 1.3)² ≈ 456 events. A tighter margin of 1.15 would need about 1,600, which is why NI trials are large.']),
        [('PERSEPHONE (6 vs 12 months trastuzumab)', '4,089 patients at 152 UK centres, absolute margin 3% in 4-year DFS. DFS 89.4% vs 89.8%; HR 1.07 (90% CI 0.93–1.24), NI shown. Cardiac-related stopping 3% vs 8%.'),
         ('IDEA (3 vs 6 months oxaliplatin)', 'Pooled analysis of 12,834 patients from six trials, margin HR 1.12. Overall HR 1.07 (95% CI 1.00–1.15) did not meet NI, but with CAPOX 3 months was non-inferior (HR 0.95); across regimens grade ≥ 2 neuropathy fell from about 46% to 15% with 3 months.'),
         ('ACOSOG Z0011 (omitting axillary dissection)', '891 of 1,900 planned patients, margin HR 1.3 for OS. 10-year OS 86.3% vs 83.6% (HR 0.85) and surgical morbidity 25% vs 70%. Underpowered by early closure, but practice-changing.')],
        ['Allows less toxic, shorter or cheaper treatments to be adopted', 'Answers de-escalation questions patients care about', 'Ethical when placebo is not acceptable'],
        ['Margin choice is partly subjective', 'Large sample sizes', 'Sloppy conduct biases towards NI', 'Depends on constancy and assay sensitivity', '"Biocreep" when successive NI trials use weaker controls'],
        [('Goal.', 'New is not worse than active control by more than M.'),
         ('Margin.', 'M2 = clinically acceptable fraction of M1 (control vs placebo effect).'),
         ('Conclusion.', 'Upper CI limit below margin; check ITT and per-protocol.'),
         ('Events.', '~456 for HR margin 1.3 at 80% power, one-sided 2.5%.'),
         ('Examples.', 'PERSEPHONE met NI; IDEA overall did not; Z0011 changed practice.')],
        [('What is the difference between M1 and M2?', 'M1 is the whole effect of the active control over placebo; M2 is the largest loss of that effect considered clinically acceptable, and is the margin tested.'),
         ('Why can a poorly conducted NI trial wrongly show non-inferiority?', 'Non-adherence, crossover and measurement error make arms look more alike, which favours the NI conclusion.'),
         ('Why did IDEA conclude differently for CAPOX and FOLFOX?', 'The pre-specified overall NI test failed, but in the CAPOX subgroup three months was non-inferior, with much less neuropathy.')],
        ['US FDA. Non-inferiority clinical trials to establish effectiveness. 2016.',
         'Piaggio G, Elbourne DR, Pocock SJ, et al. Reporting of noninferiority and equivalence randomized trials: extension of the CONSORT 2010 statement. JAMA 2012;308:2594–604.',
         'ICH E10. Choice of control group and related issues in clinical trials. 2000.'])


def v13():
    TOC[13] = ('Phase IV and real-world evidence', 'Registries, pragmatic trials, EHR data, rare-event detection')
    return infocus('infocus', 'Phase IV, registries and real-world evidence', 'After approval: Phase IV, registries and real-world evidence',
        'Phase IV covers studies after marketing approval. They monitor long-term and rare safety, confirm benefit in broader populations, and answer practical questions (duration, sequencing, older or frailer patients). Real-world data (RWD) come from registries, electronic health records and claims; real-world evidence (RWE) is the clinical evidence derived from analysing them.',
        ('Types of post-approval study', ['Type', 'Main use', 'Strength', 'Weakness'], [
            ['Post-marketing requirement or commitment', 'Regulator-mandated safety or efficacy question', 'Enforceable', 'Often delayed'],
            ['Registry', 'Long-term outcomes in all treated patients', 'Large, complete follow-up', 'No randomized control'],
            ['Pragmatic trial', 'Effectiveness in routine care', 'Randomization with broad eligibility', 'Less control over conduct'],
            ['EHR / claims cohort', 'Patterns of use and outcomes', 'Fast, cheap, large', 'Confounding, missing data, endpoint definitions'],
            ['Spontaneous reporting', 'Signal detection', 'Captures rare events', 'Under-reporting; no denominator'],
        ]),
        ('Key methods', [
            ('Rule of three.', 'If 0 events are seen in n patients, the upper 95% confidence limit of the event rate is about 3/n. To be 95% confident of detecting at least one case of a 1-in-1,000 reaction, about 3,000 patients must be exposed.'),
            ('Pragmatic design.', 'Broad eligibility, usual-care follow-up and patient-relevant outcomes; rated with the PRECIS-2 tool.'),
            ('Confounding control.', 'Propensity scores, target-trial emulation and sensitivity analyses for observational data.'),
            ('Endpoint validation.', 'Real-world PFS and response need checking against OS or trial definitions.'),
        ]),
        None,
        [('CIBMTR CAR-T registry', 'An FDA post-marketing requirement with follow-up up to 15 years for secondary malignancies. The tisagenlecleucel report included 511 patients from 73 centres: ALL complete remission 85.5% (82.3% in the ELIANA trial) with grade ≥ 3 CRS in 16.1% vs 48.1%.'),
         ('CheckMate 153', 'A pragmatic study of 1,426 previously treated NSCLC patients (39% aged ≥ 70, 9% ECOG PS 2) with grade 3–5 select treatment-related events of 6–9% across subgroups. An embedded randomization of 252 patients at 1 year tested stopping vs continuing nivolumab (PFS HR 0.56 favouring continuation in those progression-free).'),
         ('Flatiron Health EHR cohort', '5,257 advanced NSCLC patients on PD-(L)1 therapy. First-line use rose from 0% to 42% and PD-L1 testing from 3% to 70% over three years; median OS 9.3 months, and real-world PFS correlated with OS (ρ 0.75).')],
        ['Detects rare and late adverse events', 'Includes patients excluded from trials', 'Answers practical questions trials leave open', 'Large numbers at modest cost'],
        ['Confounding and selection bias in non-randomized data', 'Missing or inconsistent data', 'Endpoints less standardised than in trials', 'Registries need long-term funding and mandate'],
        [('Purpose.', 'Long-term and rare safety, effectiveness in routine care, practical questions.'),
         ('Sources.', 'Registries, EHR, claims, pragmatic trials, spontaneous reports.'),
         ('Rule of three.', '0 events in n → upper 95% limit ≈ 3/n.'),
         ('Examples.', 'CIBMTR (15-year follow-up), CheckMate 153 (older, PS 2), Flatiron (RWE endpoints).'),
         ('Caution.', 'Observational data need confounding control.')],
        [('How many patients must be treated to be 95% confident of seeing one case of a 1-in-5,000 adverse reaction?', 'About 15,000 (rule of three: 3 × 5,000).'),
         ('What is the difference between real-world data and real-world evidence?', 'RWD are the routinely collected health data; RWE is the clinical evidence obtained by analysing those data.'),
         ('Why did CheckMate 153 matter clinically?', 'It showed similar safety in older and PS 2 patients excluded from registration trials, and gave randomized data on treatment duration.')],
        ['US FDA. Framework for FDA\'s real-world evidence program. 2018.',
         'Sherman RE, Anderson SA, Dal Pan GJ, et al. Real-world evidence — what is it and what can it tell us? N Engl J Med 2016;375:2293–7.',
         'Loudon K, Treweek S, Sullivan F, et al. The PRECIS-2 tool: designing trials that are fit for purpose. BMJ 2015;350:h2147.',
         'Hanley JA, Lippman-Hand A. If nothing goes wrong, is everything all right? Interpreting zero numerators. JAMA 1983;249:1743–5.'])


BUILDERS = {2: v02, 3: v03, 4: v04, 5: v05, 6: v06, 7: v07, 8: v08, 9: v09, 10: v10, 11: v11, 12: v12, 13: v13}

def section(n):
    html = BUILDERS[n]()
    return html, TOC[n]
