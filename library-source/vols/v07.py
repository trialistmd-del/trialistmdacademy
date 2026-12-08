import sys; sys.path.insert(0, './lib')
from tmd import *
from infocus import section as _infocus
import math

def build(ready):
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>One disease, many biomarker-defined questions</h2><div style="margin-top:16px"></div>' + col(
        'An umbrella trial is the mirror image of a basket trial. It enrols one disease (here, lung cancer), screens every patient with a common biomarker panel, and routes each patient to a sub-study matched to their tumour\'s alteration. Patients with no match usually go to a "non-match" sub-study, often immunotherapy. Each sub-study is a self-contained trial with its own design (single-arm or randomized), endpoint and sample size.',
        'The efficiency comes from sharing: one consent, one screening assay, one pathology and data system, one statistical centre. A new drug question needs only its own sub-study protocol, not a new trial. The master protocol can run for years, opening and closing sub-studies as drugs succeed, fail or are replaced.',
        'The cost is complexity, and one number dominates feasibility: the <b>screening yield</b>. If a biomarker occurs in 5% of patients and only half of matched patients actually register, each enrolled patient costs about 40 screens. Umbrella trials live or die on prevalence, assay success and the drop-out between "match found" and "patient enrolled".')
    primer += schem('The generic umbrella structure', [
        [B('One disease population', 'e.g. previously treated NSCLC', c='key')],
        [B('Common screening: central NGS / IHC panel', 'one consent, one assay, one result', c='note')],
        [B('Biomarker A', 'drug A sub-study', c='a3'), B('Biomarker B', 'drug B sub-study', c='a3'), B('Biomarker C', 'drug C sub-study', c='a3'), B('No match', 'non-match sub-study', c='a2')],
        [B('Each sub-study: own design, endpoint, sample size and stopping rules', 'opens and closes independently', c='end')],
    ])
    primer += '<h3>How many patients must be screened?</h3>' + col('The tool works backwards from each sub-study\'s target enrolment: patients to screen = target ÷ (assay success × prevalence × proportion of matched patients who enrol). The rarest biomarker sets the screening requirement for the whole trial.')
    primer += '''
  <form class="calc tool" id="t7" onsubmit="return false" aria-label="Umbrella screening planner">
    <div class="full"><label for="t7-prev">Biomarker prevalence for each sub-study (comma-separated, %)</label><input id="t7-prev" type="text" value="6, 9, 20, 4, 12"></div>
    <div class="full"><label for="t7-tgt">Target enrolment for each sub-study (comma-separated, same order)</label><input id="t7-tgt" type="text" value="40, 40, 100, 40, 60"></div>
    <div><label for="t7-as">Assay success rate (%)</label><input id="t7-as" type="number" min="10" max="100" step="1" value="91"></div>
    <div><label for="t7-en">Matched patients who enrol (%)</label><input id="t7-en" type="number" min="5" max="100" step="1" value="50"></div>
    <div><label for="t7-rate">Patients screened per month</label><input id="t7-rate" type="number" min="1" step="1" value="40"></div>
    <div class="out full" id="t7-o" aria-live="polite"></div>
    <details class="steps full" open><summary>Sub-study by sub-study</summary><div class="scroll" id="t7-tab"></div></details>
  </form>
  <p class="fnote">Deterministic expected values; real accrual varies. Default assay success (≈ 91%) and enrolment fraction (≈ 47% of matched or eligible patients) are close to Lung-MAP\'s first reporting period. Prevalences here are illustrative. Patients whose tumours carry two alterations need a pre-specified assignment rule.</p>'''
    primer += '<h3>Building an umbrella trial, step by step</h3>' + steplist([
        ('Fix the disease and the line of therapy.', 'A narrow population makes sub-study comparisons interpretable; Lung-MAP widened from squamous to all histologies when accrual demanded it.'),
        ('Choose one screening platform.', 'Central NGS gives uniform calls (Lung-MAP: FoundationOne); fresh biopsy gives current biology but costs time (BATTLE).'),
        ('Write the assignment algorithm.', 'Including priority rules for patients with more than one alteration, and what happens to those with none.'),
        ('Design each sub-study for its question.', 'Single-arm with a Simon rule for signal-seeking; randomized against standard care when a registration claim is possible.'),
        ('Size the screen with the tool.', 'The rarest biomarker and the enrolment fraction set the number of patients you must screen.'),
        ('Plan for change.', 'Standards of care will shift during a multi-year platform (ALCHEMIST and adjuvant osimertinib). Build in rules for closing or redesigning sub-studies.'),
    ])
    tool_js = r'''
  (function(){ if(!$('t7')) return;
    function run(){
      var pv=$('t7-prev').value.split(',').map(function(s){return parseFloat(s)/100;}), tg=$('t7-tgt').value.split(',').map(function(s){return parseFloat(s);}),
          as=num('t7-as')/100, en=num('t7-en')/100, rate=num('t7-rate'), o=$('t7-o');
      if(pv.length!==tg.length||pv.some(function(x){return !(x>0&&x<=1);})||tg.some(function(x){return !(x>0);})||!(as>0&&as<=1&&en>0&&en<=1&&rate>0)){ o.innerHTML='<p>Give one prevalence (0–100%) and one positive target per sub-study, and valid rates.</p>'; $('t7-tab').innerHTML=''; return; }
      var worst=0, wi=0, h='<table class="ttab"><thead><tr><th>Sub-study</th><th>Prevalence</th><th>Target n</th><th>Enrolled per 100 screened</th><th>Patients to screen</th><th>Months at this screening rate</th></tr></thead><tbody>', tot=0;
      for(var i=0;i<pv.length;i++){ var y=as*pv[i]*en, ns=tg[i]/y; tot+=tg[i]; if(ns>worst){ worst=ns; wi=i; }
        h+='<tr><td>'+(i+1)+'</td><td>'+pct(pv[i])+'</td><td>'+tg[i]+'</td><td>'+f(100*y,1)+'</td><td>'+fi(ns)+'</td><td>'+f(ns/rate,1)+'</td></tr>'; }
      var sump=pv.reduce(function(s,x){return s+x;},0);
      o.innerHTML='<div><b>'+fi(worst)+'</b><span>patients to screen (set by sub-study '+(wi+1)+')</span></div><div><b>'+f(worst/rate,1)+'</b><span>months of screening</span></div><div><b>'+f(worst/tot,1)+'</b><span>screens per enrolled patient, overall</span></div><div><b>'+pct(Math.max(0,1-sump))+'</b><span>non-match (if alterations exclusive)</span></div>';
      $('t7-tab').innerHTML=h+'</tbody></table>';
    }
    bindTool('t7', run);
  })();
'''
    # ---------------- ch19 Lung-MAP
    c19 = chapter('lung-map', 19, 'Phase II/III · Umbrella · Master protocol · NCI/SWOG',
        'Lung-MAP (S1400) · A permanent screening platform for lung cancer',
        'Redman MW, Papadimitrakopoulou VA, Minichiello K, et al. Lancet Oncol 2020;21:1589–601 · Gettinger SN, et al. JAMA Oncol 2021;7:1368–77 (S1400I) · NCT02154490',
        [('Enrolled', '1,864', '2014–2019'), ('Biomarker results', '90.9%', '1,674 patients'), ('Registered to a sub-study', '655', ''),
         ('Sub-studies', '9', '6 matched + 3 non-match'), ('S1400I', 'HR 0.87', 'nivo+ipi vs nivo; closed for futility')],
        schem('Lung-MAP: patient flow and decision points', [
            [B('Previously treated advanced squamous NSCLC', 'later expanded to all histologies')],
            [B('Central screening: FoundationOne NGS + PD-L1', 'one consent; results returned to sites', c='key')],
            [B('PIK3CA', 'taselisib', c='a3'), B('Cell cycle', 'palbociclib', c='a3'), B('FGFR', 'AZD4547', c='a3'), B('HRD', 'talazoparib', c='a3'), B('MET', 'rilotumumab + erlotinib; teliso-V', c='a3')],
            [B('No match: durvalumab · nivolumab + ipilimumab vs nivolumab (S1400I) · durvalumab + tremelimumab', c='a2')],
            [B('Each sub-study runs to its own decision', 'platform continues with new sub-studies', c='end')],
        ]),
        [('Indication', 'Previously treated advanced NSCLC (squamous at launch; all histologies from 2019)'),
         ('Phase / design', 'Master protocol (umbrella) with biomarker-matched and non-match sub-studies; single-arm Phase II and randomized Phase II/III sub-studies'),
         ('Sponsor', 'SWOG / NCI National Clinical Trials Network with FNIH and industry partners'),
         ('Screening', 'FoundationOne NGS on tumour tissue; results returned to clinicians'),
         ('Sample size (2014–2019)', '1,864 enrolled; 1,841 submitted tissue; 1,674 (90.9%) with biomarker results; 1,404 assigned to a sub-study; 655 (46.7% of assigned) registered'),
         ('Primary endpoints', 'Sub-study specific: ORR for single-arm targeted sub-studies; OS or PFS for randomized ones'),
         ('Outcome', 'Targeted sub-studies largely negative (pooled ORR 7.0%); immunotherapy sub-studies informative; infrastructure retained for new sub-studies')],
        bars('Pooled objective response by therapy class across sub-studies', [(None, [('Targeted therapy (matched sub-studies)', 7.0, 3, None, ''), ('Anti-PD-(L)1, checkpoint-naïve', 16.8, 1, None, ''), ('Docetaxel (control arms)', 5.4, 2, None, '')])],
             xmax=25, step=5, label_w=280, note='Pooled across sub-studies (Redman 2020): 10 of 143, 53 of 315 and 3 of 56 patients. Median OS 5.9, 10.8 and 7.7 months respectively. Matching to a genomic alteration did not translate into meaningful response for most targets tested in squamous NSCLC.')
        + forest('S1400I: nivolumab + ipilimumab vs nivolumab in the non-match population', [('Overall survival', 'n = 252; closed at interim for futility', 0.87, 0.66, 1.16, 1)],
                 left='Favours combination', right='Favours nivolumab', lo=0.4, hi=2.0, ticks=[0.5, 1, 2], note='A clean randomized negative result obtained without building a separate trial (P = 0.34). Interval from Gettinger 2021.'),
        col('Each sub-study reported the known toxicity profile of its drug. S1400I showed more grade ≥ 3 treatment-related adverse events with nivolumab–ipilimumab than with nivolumab alone (39.5% vs 33.3%; discontinuation for toxicity 25% vs 15%), with no survival gain (median OS 10 vs 11 months); it closed for futility at the planned interim analysis. The platform itself raised no new safety signals; the screening biopsy used archival or fresh tissue as available.'),
        [('Why an umbrella design fit.', 'In squamous NSCLC each actionable alteration is present in a small minority of patients, so stand-alone trials could not accrue. One screening funnel let nine drug hypotheses share a recruitment base across hundreds of sites, and returned genomic results to clinicians as a service.'),
         ('Why the negative results matter.', 'Most matched targeted sub-studies did not reach their response thresholds. That is itself an answer: in squamous NSCLC, these alterations were not reliable drivers. Lung-MAP delivered those answers faster and more cheaply than separate trials would have.')],
        ('cross-sub-study comparison.', 'Sub-studies ran in different eras with different prevalences and prognoses, so "which drug did best" cannot be read across sub-studies. Only randomized sub-studies (like S1400I) support comparative conclusions.'),
        levers('Lung-MAP', 'As a long-running master protocol, Lung-MAP\'s levers were about population, screening and how sub-studies were designed.', [
            ['Population', 'Squamous NSCLC, then all histologies', 'Squamous only throughout', 'Improved accrual; more heterogeneity.'],
            ['Screening', 'Central NGS (FoundationOne)', 'Local testing', 'Uniform calls; turnaround time a constraint.'],
            ['Sub-study design', 'Mix of single-arm and randomized', 'All randomized vs docetaxel', 'Faster signal-seeking; fewer comparative answers.'],
            ['Non-match arm', 'Immunotherapy sub-studies', 'Off-study standard care', 'Every screened patient had a trial option.'],
            ['Governance', 'NCTN + FNIH + industry partnership', 'Single sponsor', 'Multiple drugs from multiple companies in one protocol.'],
        ]),
        proscons(['One screen serves many sub-studies.', 'A trial option for every screened patient.', 'Fast, clean negative answers.', 'Long-lived infrastructure for new questions.'],
                 ['Only about a third of enrolled patients reached a sub-study.', 'Single-arm sub-studies lack comparative evidence.', 'Cross-sub-study comparisons confounded by era.', 'Complex multi-stakeholder governance.']),
        ['Redman MW, Papadimitrakopoulou VA, Minichiello K, et al. Biomarker-driven therapies for previously treated squamous non-small-cell lung cancer (Lung-MAP SWOG S1400): a biomarker-driven master protocol. Lancet Oncol 2020;21:1589–601.',
         'Gettinger SN, Redman MW, Bazhenova L, et al. Nivolumab plus ipilimumab vs nivolumab for previously treated patients with stage IV squamous cell lung cancer: the Lung-MAP S1400I phase 3 randomized clinical trial. JAMA Oncol 2021;7:1368–77.',
         'Herbst RS, Gandara DR, Hirsch FR, et al. Lung Master Protocol (Lung-MAP)—a biomarker-driven protocol for accelerating development of therapies for squamous cell lung cancer: SWOG S1400. Clin Cancer Res 2015;21:1514–24.'])

    # ---------------- ch20 BATTLE
    c20 = chapter('battle', 20, 'Phase II · Umbrella · Bayesian adaptive randomization · Biopsy-mandated',
        'BATTLE · Adaptive randomization by biomarker in refractory NSCLC',
        'Kim ES, Herbst RS, Wistuba II, et al. Cancer Discov 2011;1:44–53 · NCT00409968 and related',
        [('Randomized', '255', 'after mandatory fresh biopsy'), ('8-week DCR', '46%', '112 of 244'), ('Sorafenib share', '41%', '105 of 255 assigned'),
         ('Sorafenib, KRAS-mut', '61% vs 32%', 'DCR vs other arms'), ('Median OS', '9 mo', '1-yr OS 35%')],
        schem('BATTLE: patient flow and decision points', [
            [B('Chemorefractory advanced NSCLC', 'single centre (MD Anderson)')],
            [B('Mandatory fresh core biopsy', '11 biomarkers in 5 groups: EGFR, KRAS/BRAF, VEGF/VEGFR-2, RXR/cyclin D1, none', c='key')],
            [B('Equal randomization period', 'model learns biomarker × treatment effects', c='note')],
            [B('Bayesian adaptive randomization', 'P(assign arm) ∝ posterior DCR in the patient\'s biomarker group', c='a1')],
            [B('Erlotinib', 'n = 59', c='a3'), B('Vandetanib', 'n = 54', c='a3'), B('Erlotinib + bexarotene', 'n = 37', c='a3'), B('Sorafenib', 'n = 105', c='a3')],
            [B('Primary: 8-week disease control rate', c='end')],
        ]),
        [('Indication', 'Chemorefractory advanced NSCLC'),
         ('Phase / design', 'Phase II umbrella with Bayesian response-adaptive randomization within biomarker groups'),
         ('Sample size', '255 randomized (341 enrolled); 244 evaluable for the primary endpoint'),
         ('Biomarkers', 'Fresh core biopsy: EGFR mutation/copy number, KRAS/BRAF mutation, VEGF/VEGFR-2, RXR/cyclin D1'),
         ('Arms', 'Erlotinib; vandetanib; erlotinib + bexarotene; sorafenib'),
         ('Primary endpoint', '8-week disease control rate'),
         ('Outcome', 'Overall DCR 46%; median PFS 1.9 months; median OS 9 months; sorafenib favoured in KRAS-mutant and EGFR wild-type tumours')],
        bars('Allocation followed the data: patients assigned to each arm', [(None, [('Erlotinib', 59, 3, None, ''), ('Vandetanib', 54, 3, None, ''), ('Erlotinib + bexarotene', 37, 3, None, ''), ('Sorafenib', 105, 1, None, '41% of all randomized')])],
             xmax=120, unit='', step=30, note='After the equal-randomization period, the model shifted allocation toward sorafenib, which was doing best in the largest biomarker groups. Equal randomization would have given each arm about 64 patients.')
        + orr_plot('8-week disease control rate by arm', [('Erlotinib', '', 20, 58, 3), ('Vandetanib', '', 17, 52, 3), ('Erlotinib + bexarotene', '', 18, 36, 3), ('Sorafenib', '', 57, 98, 1)],
                   note='Disease control, not response, is shown on the same scale. Among KRAS-mutant patients, sorafenib\'s DCR was 61% vs 32% for the other arms (P = 0.11); among EGFR wild-type patients, 64% vs 33% (P < 0.001).'),
        col('Fresh core-needle biopsies were mandatory and proved feasible, with an acceptable complication rate (mainly pneumothorax for lung biopsies). Drug toxicities were those expected: rash and diarrhoea with erlotinib, hypertension and QT effects with vandetanib, hypertriglyceridaemia with bexarotene, and hand–foot reaction with sorafenib.'),
        [('Why adaptive randomization fit.', 'With several candidate biomarkers of uncertain predictive value and patients with few options, fixed equal randomization would have assigned many patients to arms the accumulating data already disfavoured. Adaptive randomization steered patients toward the arm most likely to help someone with their biomarker profile.'),
         ('Why fresh biopsies.', 'Biomarkers measured in old diagnostic tissue may not reflect a chemotherapy-treated tumour. BATTLE showed that real-time biopsy-driven assignment works, setting the template for BATTLE-2 and Lung-MAP.')],
        ('learning versus proving.', 'Adaptive randomization in a 255-patient trial gives imprecise biomarker-by-treatment estimates and can chase early noise. The sorafenib–KRAS signal (P = 0.11) was a hypothesis, which BATTLE-2 then tested and did not confirm.'),
        levers('BATTLE', 'BATTLE combined two ideas, umbrella screening and adaptive allocation. Both added levers.', [
            ['Allocation', 'Bayesian adaptive, within biomarker group', 'Fixed equal randomization', 'More patients on better-performing arms; less precise comparisons.'],
            ['Tissue', 'Mandatory fresh core biopsy', 'Archival tissue', 'Current biology; procedure risk and logistics.'],
            ['Endpoint', '8-week disease control', 'Response or PFS', 'Fast feedback for the model; weak surrogate.'],
            ['Arms', 'Four approved/late-stage agents', 'Novel agents', 'Feasible supply; modest expected effects.'],
            ['Setting', 'Single centre', 'Multicentre', 'Fast biomarker turnaround; limited generalizability.'],
        ]),
        proscons(['Proved real-time biopsy-based assignment is feasible.', 'Allocated more patients to better arms.', 'Generated biomarker hypotheses for later testing.', 'Shared infrastructure across four arms.'],
                 ['Small, single-centre.', 'Weak surrogate endpoint.', 'Adaptive allocation can chase noise.', 'Hypotheses not confirmed in BATTLE-2.']),
        ['Kim ES, Herbst RS, Wistuba II, et al. The BATTLE trial: personalizing therapy for lung cancer. Cancer Discov 2011;1:44–53.',
         'Zhou X, Liu S, Kim ES, Herbst RS, Lee JJ. Bayesian adaptive design for targeted therapy development in lung cancer — a step toward personalized medicine. Clin Trials 2008;5:181–93.'])

    # ---------------- ch21 ALCHEMIST
    c21 = chapter('alchemist', 21, 'Phase III · Umbrella · Adjuvant · Screening registry + randomized sub-trials',
        'ALCHEMIST · Genotype-directed adjuvant trials after lung cancer surgery',
        'Govindan R, Mandrekar SJ, Gerber DE, et al. Clin Cancer Res 2015;21:5439–44 · Alden RS, Mandrekar SJ, Oxnard GR. Chin Clin Oncol 2015;4:37 · Alliance A081105 final OS, ASCO 2026 · NCT02194738 (screening), NCT02193282 (EGFR)',
        [('Setting', 'Adjuvant', 'resected stage IB–IIIA NSCLC'), ('Planned screen', '~8,000', 'non-squamous NSCLC'), ('EGFR sub-trial', 'erlotinib', 'vs placebo → observation'),
         ('EGFR DFS', 'HR 0.75', '95% CI 0.55–1.02'), ('EGFR OS', 'No gain', 'primary endpoint not met')],
        schem('ALCHEMIST: patient flow and decision points', [
            [B('Resected stage IB (≥ 4 cm)–IIIA non-squamous NSCLC', 'screened before or after surgery')],
            [B('A151216 screening registry', 'central EGFR and ALK testing; tissue and blood banked', c='key')],
            [B('EGFR ex19del / L858R', 'A081105: erlotinib × 2 y vs placebo', '(converted to open-label observation)', c='a3'), B('ALK rearrangement', 'E4512: crizotinib × 2 y vs placebo', c='a3'), B('Neither', 'follow-up in registry; later chemo-IO sub-trial', c='a2')],
            [B('Primary endpoint: overall survival', c='end')],
        ]),
        [('Indication', 'Completely resected stage IB (≥ 4 cm) to IIIA non-squamous NSCLC'),
         ('Phase / design', 'Umbrella: screening registry (A151216) feeding genotype-specific randomized Phase III adjuvant trials'),
         ('Sponsor', 'NCI National Clinical Trials Network (Alliance, ECOG-ACRIN, SWOG, NRG, CCTG)'),
         ('Screening', 'Central EGFR mutation and ALK testing; planned on the order of 8,000 patients'),
         ('EGFR sub-trial (A081105)', 'Erlotinib 150 mg daily for 2 years vs placebo, later vs observation; about 390 patients'),
         ('ALK sub-trial (E4512)', 'Crizotinib for 2 years vs placebo/observation'),
         ('Primary endpoint', 'Overall survival'),
         ('Outcome (EGFR)', 'DFS median 5.6 vs 4.1 years (HR 0.75, not significant); no OS benefit; closed early after adjuvant osimertinib was approved')],
        forest('A081105 (EGFR): disease-free survival', [('Disease-free survival', 'erlotinib vs placebo/observation', 0.75, 0.55, 1.02, 1)],
               left='Favours erlotinib', right='Favours control', lo=0.4, hi=1.5, ticks=[0.5, 1],
               note='Median DFS 5.6 vs 4.1 years; one-sided P = 0.034. The primary endpoint, overall survival, was not improved in the final analysis (ASCO 2026).')
        + km('A081105: disease-free survival (modeled from medians)', 96, [
            dict(name='Erlotinib', slot=1, median=5.6 * 12, endlab='median 5.6 yr'), dict(name='Control', slot=2, median=4.1 * 12, endlab='median 4.1 yr')],
            xlabel='Months since randomization', note='Anchors: median DFS 5.6 vs 4.1 years. Exponential fits for illustration only.'),
        bars('A081105: grade 3 adverse events', [(None, [('Erlotinib', 39.3, 1, None, ''), ('Placebo / observation', 23.1, 2, None, '')])], xmax=50, step=10,
             note='Two years of adjuvant erlotinib roughly doubled grade 3 toxicity (rash, diarrhoea) for a disease-free survival gain that did not translate into longer survival. Adjuvant osimertinib (ADAURA) later showed both DFS and OS benefit.'),
        [('Why an umbrella design fit.', 'EGFR mutations occur in roughly 10–15% and ALK rearrangements in about 5% of resected non-squamous NSCLC in the US. A single-marker adjuvant trial would have needed to screen thousands of patients on its own. One national screening registry fed both biomarker-defined trials and banked tissue for future research.'),
         ('Why OS as the primary endpoint.', 'Earlier adjuvant TKI trials had shown DFS gains that evaporated once treatment stopped. ALCHEMIST chose OS to answer whether adjuvant targeted therapy cures more patients, not just delays relapse. The EGFR result (DFS gain, no OS gain) vindicated that choice.')],
        ('a moving standard of care.', 'Adjuvant trials are slow. Poor accrual forced conversion from placebo-controlled to open-label, and the approval of adjuvant osimertinib after ADAURA closed the erlotinib trial early. A biomarker-matched sub-trial can become underpowered or irrelevant before it finishes.'),
        levers('ALCHEMIST', 'ALCHEMIST took the umbrella design into the curative setting, where the levers carry higher stakes.', [
            ['Setting', 'Adjuvant (curative intent)', 'Advanced disease', 'Long follow-up; OS answers take years.'],
            ['Primary endpoint', 'Overall survival', 'Disease-free survival', 'Answers the cure question; very slow.'],
            ['Control', 'Placebo, then observation', 'Placebo throughout', 'Rescued accrual; introduced open-label bias for DFS.'],
            ['Screening', 'Registry with central testing and biobank', 'Local testing, no registry', 'Scientific legacy (tissue/blood) beyond the sub-trials.'],
            ['Drug', 'Erlotinib (first-generation)', 'Third-generation TKI', 'Overtaken by osimertinib during the trial.'],
        ]),
        proscons(['Shared national screening for rare genotypes.', 'OS endpoint answers the question that matters.', 'Large biobank for future research.', 'Clear answer: first-generation adjuvant TKI does not improve OS.'],
                 ['Very slow; standard of care changed mid-trial.', 'Design changes (placebo → observation) weaken the evidence.', 'Underpowered after early closure.', 'Drug choice outdated by completion.']),
        ['Govindan R, Mandrekar SJ, Gerber DE, et al. ALCHEMIST trials: a golden opportunity to transform outcomes in early-stage non-small cell lung cancer. Clin Cancer Res 2015;21:5439–44.',
         'Alden RS, Mandrekar SJ, Oxnard GR. Designing a definitive trial for adjuvant targeted therapy in genotype defined lung cancer: the ALCHEMIST trials. Chin Clin Oncol 2015;4:37.',
         'Wu Y-L, Tsuboi M, He J, et al. Osimertinib in resected EGFR-mutated non-small-cell lung cancer (ADAURA). N Engl J Med 2020;383:1711–23.'])

    # ---------------- compare: screening economics
    scen = [('Common marker (20%)', 0.20), ('Moderate (10%)', 0.10), ('Uncommon (5%)', 0.05), ('Rare (2%)', 0.02)]
    grp = []; rows = []
    for name, pv in scen:
        items = []
        for en, slot in ((0.8, 1), (0.47, 3), (0.25, 2)):
            ns = 40 / (0.91 * pv * en)
            items.append((f'{int(en*100)}% of matched enrol', round(ns), slot, None, f'to enrol 40'))
            rows.append([name, f'{int(en*100)}%', f'{round(ns):,}'])
        grp.append((name, items))
    mx = max(i[1] for g in grp for i in g[1])
    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Three umbrellas, three settings, one feasibility problem</h2><div style="margin-top:16px"></div>' + col(
        'Lung-MAP built a permanent screening platform for advanced lung cancer; BATTLE used biopsies and adaptive randomization to learn within one centre; ALCHEMIST took the umbrella into the curative, adjuvant setting. All three faced the same constraint: the proportion of screened patients who end up on a matched treatment.')
    comp += '<h3>At a glance</h3>' + table(['', 'Lung-MAP', 'BATTLE', 'ALCHEMIST'], [
        ['Setting', 'Previously treated advanced NSCLC', 'Chemorefractory NSCLC', 'Resected early-stage NSCLC'],
        ['Screening', 'Central NGS, multi-site', 'Fresh biopsy, single centre', 'Central EGFR/ALK, national registry'],
        ['Sub-studies', '6 matched + 3 non-match (first period)', '4 arms within biomarker groups', '2 genotype trials (+ later chemo-IO)'],
        ['Allocation', 'By biomarker; randomized or single-arm within', 'Bayesian adaptive randomization', 'By genotype; randomized vs placebo/observation'],
        ['Primary endpoints', 'ORR / PFS / OS by sub-study', '8-week disease control', 'Overall survival'],
        ['N', '1,864 enrolled; 655 in sub-studies', '255 randomized', 'Thousands screened; ~390 in EGFR trial'],
        ['Headline', 'Targeted sub-studies mostly negative; S1400I negative', 'Sorafenib favoured in KRAS-mutant (hypothesis)', 'Erlotinib: DFS HR 0.75 (NS), no OS gain'],
        ['Main lesson', 'Infrastructure outlives individual questions', 'Adaptive allocation learns but does not prove', 'Slow trials can be overtaken by practice'],
    ])
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'Lung-MAP', 'BATTLE', 'ALCHEMIST', 'Why move it', 'What it costs'], [
        ['Setting (advanced)', 'Default', 'Default', '!Adjuvant', 'Cure is the bigger prize', 'Years to an OS answer'],
        ['Allocation (fixed by biomarker)', 'Default', '!Adaptive randomization', 'Default', 'Steer patients to better arms', 'Imprecise comparisons'],
        ['Tissue (archival)', 'Default', '!Fresh biopsy', 'Default', 'Current biology', 'Invasive, slower'],
        ['Within-sub-study design (single-arm)', '!Mixed, some randomized', '!Randomized (adaptive)', '!Randomized Phase III', 'Comparative evidence', 'Larger sample sizes'],
        ['Duration (fixed)', '!Perpetual platform', 'Fixed', '!Multi-year registry', 'Reuse infrastructure', 'Standards change mid-trial'],
    ])
    comp += '<h3>Why the field needs umbrella trials</h3>' + col(
        '<b>Disease-centred precision oncology.</b> Clinicians treat a disease, not an alteration. An umbrella gives every patient with that disease a route to a matched or non-match study after one test.',
        '<b>Shared infrastructure lowers the cost per question.</b> Lung-MAP ran nine sub-studies through one screen; adding a new question means writing a sub-study, not a trial.',
        '<b>They generate fast negatives.</b> Most of Lung-MAP\'s targeted sub-studies were negative; learning that in one platform saved years of separate trials.')
    comp += '<h3>Pros and cons side by side</h3>' + table(['', 'Master protocol (Lung-MAP)', 'Adaptive umbrella (BATTLE)', 'Adjuvant umbrella (ALCHEMIST)'], [
        ['Strength', 'Scale, permanence, many sponsors', 'Patients steered to better arms', 'Definitive OS answers in rare genotypes'],
        ['Weakness', 'Low share of screened patients treated', 'Small, single centre, noisy', 'Very slow; vulnerable to practice change'],
        ['Comparative evidence', 'Only in randomized sub-studies', 'Within-trial, imprecise', 'Strong (randomized Phase III)'],
        ['Best for', 'Ongoing signal-seeking in a common cancer', 'Exploring several biomarker hypotheses', 'Testing whether targeted therapy cures'],
    ])
    comp += '<h3>The screening economics</h3>' + col('Using the primer tool (assay success 91%), the patients that must be screened to enrol 40 into one sub-study rise steeply as prevalence and the enrolment fraction fall. Lung-MAP\'s enrolment fraction was about 47%.') + bars(
        'Patients to screen to enrol 40 into one sub-study', grp, xmax=int(math.ceil(mx / 1000.0)) * 1000, unit='', step=1000,
        legend=[('s1', '80% of matched enrol'), ('s3', '47% (Lung-MAP-like)'), ('s2', '25%')],
        note='A 2%-prevalence sub-study with Lung-MAP-like drop-out needs about 4,700 screens for 40 patients. This is why rare-biomarker sub-studies close slowly and why umbrella trials need very large, long-running screening programmes.') + dtable(['Prevalence', 'Enrolment fraction', 'Patients to screen'], rows)
    comp += '<h3>Overall impact</h3>' + table(['', 'Lung-MAP', 'BATTLE', 'ALCHEMIST'], [
        ['On practice', 'Few targeted successes; informed which targets matter in squamous NSCLC', 'None directly', 'Showed first-generation adjuvant TKI does not prolong survival'],
        ['On methodology', 'Model for NCI master protocols (with NCI-MATCH)', 'First biopsy-mandated adaptive umbrella', 'Model for adjuvant biomarker platforms with biobanking'],
        ['On later trials', 'Continuing platform with new sub-studies', 'BATTLE-2 (Volume 8)', 'Chemo-IO and other adjuvant sub-trials'],
        ['Lasting lesson', 'Plan for low match-to-treatment yield', 'Adaptive learning needs confirmation', 'Choose OS when the question is cure'],
    ])
    comp += '<h3>Choosing an umbrella strategy · a short guide</h3>' + steplist([
        ('Start from feasibility.', 'Use the tool: if the rarest sub-study needs more screens than you can realistically perform, drop it or partner with other platforms.'),
        ('Offer every screened patient something,', 'usually a non-match sub-study, or enrolment collapses.'),
        ('Randomize where you want comparative claims;', 'use single-arm sub-studies only for signal-seeking.'),
        ('Use adaptive randomization to learn,', 'then confirm in a separate, fixed-allocation test.'),
        ('In curative settings, pick endpoints and drugs that will still matter when the trial ends.', 'ALCHEMIST is the cautionary tale.'),
    ]) + '</section>\n'

    _ifh, _ift = _infocus(7)
    body = primer + '</section>\n' + _ifh + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c19 + c20 + c21 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'Master protocols and a screening-yield planner'),
           ('infocus', 'IN FOCUS', _ift[0], _ift[1]),
           ('lung-map', 'CHAPTER 19', 'Lung-MAP', 'SWOG S1400, advanced NSCLC'),
           ('battle', 'CHAPTER 20', 'BATTLE', 'Adaptive randomization by biomarker'),
           ('alchemist', 'CHAPTER 21', 'ALCHEMIST', 'Adjuvant genotype-directed trials'),
           ('compare', 'PART THREE', 'Across the volume', 'Variability, screening economics and impact')]
    return page(7, 'Umbrella Trials', 'VOLUME 7 OF 13 · SIGNAL FINDING', 'Phase II · Umbrella Trials',
                'One disease, one screen, many biomarker-matched questions. Read through Lung-MAP, a permanent national platform; BATTLE, which let the data steer randomization; and ALCHEMIST, which took the umbrella into adjuvant therapy.',
                [('s1', 'Experimental / favoured arm'), ('s3', 'Other arms / secondary'), ('s2', 'Control / non-match')], toc, body, tool_js, ready)
