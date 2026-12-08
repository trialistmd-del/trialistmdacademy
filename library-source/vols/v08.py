import sys; sys.path.insert(0, './lib')
from tmd import *
from infocus import section as _infocus
import numpy as np

def pred_prob(xa, na, xc, nc, n3=150, alpha=0.025, sims=40000, seed=3):
    rng = np.random.default_rng(seed)
    pa = rng.beta(1 + xa, 1 + na - xa, sims); pc = rng.beta(1 + xc, 1 + nc - xc, sims)
    ya = rng.binomial(n3, pa); yc = rng.binomial(n3, pc)
    p1, p2 = ya / n3, yc / n3; pb = (ya + yc) / (2 * n3)
    se = np.sqrt(np.maximum(pb * (1 - pb) * 2 / n3, 1e-12))
    from scipy.stats import norm
    z = (p1 - p2) / se
    return float(np.mean(pa > pc)), float(np.mean(z > norm.ppf(1 - alpha)))

def build(ready):
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>A trial that learns, drops losers and graduates winners</h2><div style="margin-top:16px"></div>' + col(
        'A Bayesian adaptive platform is a standing trial infrastructure rather than a single study. It keeps one shared control arm, tests several experimental arms against it at once, and lets arms enter and leave over time. After each batch of outcomes, a Bayesian model updates the probability that each arm is better than control within each biomarker signature.',
        'Three things depend on those probabilities. <b>Allocation:</b> response-adaptive randomization sends more patients to arms (and signatures) that are doing well. <b>Graduation:</b> when an arm\'s predictive probability of success in a future confirmatory trial passes a threshold (I-SPY2: 85% for a 300-patient Phase III), it leaves the platform with a recommended population. <b>Futility:</b> when that probability falls below a lower bound (I-SPY2: 10% in every signature; GBM AGILE: predictive power < 25%), the arm is dropped.',
        'The design works best with an endpoint that is observed quickly and predicts long-term outcome (pathological complete response in neoadjuvant breast cancer), or, if the endpoint is slow (overall survival in glioblastoma), with a seamless second stage that turns a graduated arm into registration evidence.')
    primer += schem('The generic Bayesian adaptive platform', [
        [B('Patients classified into biomarker signatures at entry', c='key')],
        [B('Shared control arm', 'refreshed over time', c='a2'), B('Arm A', c='a1'), B('Arm B', c='a1'), B('Arm C', 'added later', c='a3')],
        [B('Bayesian model updated after each batch of outcomes', 'posterior and predictive probabilities per arm × signature', c='note')],
        [B('Adaptive randomization', 'more patients to promising arms', c='a1'), B('Graduation', 'predictive probability ≥ threshold', c='a3'), B('Futility', 'predictive probability < floor', c='a2')],
        [B('Graduated arm → confirmatory Phase III (or seamless Stage 2)', c='end')],
    ])
    primer += '<h3>Posterior and predictive probability for a binary endpoint</h3>' + col(
        'The tool reproduces the core calculation of an I-SPY2-type platform for one arm and one signature. With Beta(1,1) priors, the posterior for each response rate is Beta(1 + responders, 1 + non-responders). From those, it computes the probability the arm is truly better than control, and the <b>predictive probability</b> that a future two-arm confirmatory trial of a chosen size would be statistically significant, by simulating that future trial from the posterior.')
    primer += '''
  <form class="calc tool" id="t8" onsubmit="return false" aria-label="Bayesian graduation calculator">
    <div><label for="t8-xa">Arm: responders</label><input id="t8-xa" type="number" min="0" step="1" value="41"></div>
    <div><label for="t8-na">Arm: patients</label><input id="t8-na" type="number" min="1" step="1" value="69"></div>
    <div><label for="t8-xc">Control: responders</label><input id="t8-xc" type="number" min="0" step="1" value="30"></div>
    <div><label for="t8-nc">Control: patients</label><input id="t8-nc" type="number" min="1" step="1" value="180"></div>
    <div><label for="t8-n3">Future confirmatory trial: patients per arm</label><input id="t8-n3" type="number" min="20" step="10" value="150"></div>
    <div><label for="t8-g">Graduation threshold</label><input id="t8-g" type="number" min="0.5" max="0.99" step="0.01" value="0.85"></div>
    <div><label for="t8-fu">Futility floor</label><input id="t8-fu" type="number" min="0.01" max="0.5" step="0.01" value="0.10"></div>
    <div class="out full" id="t8-o" aria-live="polite"></div>
  </form>
  <p class="fnote">Beta(1,1) priors; 20,000 Monte Carlo draws. The future trial is analysed with a one-sided two-proportion z-test at α = 0.025. Real platforms use richer models (covariate adjustment, time trends, hierarchical borrowing across signatures, and for I-SPY2 a longitudinal MRI model that predicts pCR before surgery). Defaults approximate pembrolizumab in all HER2-negative patients in I-SPY2 (pCR about 44% vs 17%).</p>'''
    primer += '<h3>Running a Bayesian platform, step by step</h3>' + steplist([
        ('Define the signatures in advance.', 'I-SPY2 used ten combinations of HR, HER2 and MammaPrint status; graduation is always in a named signature.'),
        ('Choose an endpoint the model can learn from quickly.', 'pCR at surgery (months), or OS with a seamless Stage 2 for registration (GBM AGILE).'),
        ('Pre-specify graduation, futility and maximum sample size per arm.', 'I-SPY2: graduate at ≥ 85% predictive probability; drop below 10%; cap at 120 patients per arm.'),
        ('Model time.', 'Controls accrue throughout; arms do not. Adjust for time trends or restrict comparisons to concurrent controls (the paxalisib lesson).'),
        ('Simulate the design.', 'Regulators expect extensive simulation of type I error and power under many scenarios, because adaptive allocation changes both.'),
        ('Confirm graduates.', 'A graduation is a probability statement, not proof. Plan the confirmatory trial before the arm enters.'),
    ])
    tool_js = r'''
  (function(){ if(!$('t8')) return;
    function run(){
      var xa=Math.round(num('t8-xa')), na=Math.round(num('t8-na')), xc=Math.round(num('t8-xc')), nc=Math.round(num('t8-nc')), n3=Math.round(num('t8-n3')), g=num('t8-g'), fu=num('t8-fu'), o=$('t8-o');
      if(!(na>0&&nc>0&&xa>=0&&xa<=na&&xc>=0&&xc<=nc&&n3>=10)){ o.innerHTML='<p>Check counts: 0 ≤ responders ≤ patients.</p>'; return; }
      var u=rng(99), S=20000, sup=0, succ=0, za=zq(0.975), sa=0, sc=0;
      for(var i=0;i<S;i++){ var pa=rbeta(1+xa,1+na-xa,u), pc=rbeta(1+xc,1+nc-xc,u); sa+=pa; sc+=pc; if(pa>pc) sup++;
        var ya=0,yc=0; // normal approx to binomial for speed
        ya=Math.max(0,Math.min(n3,Math.round(n3*pa+Math.sqrt(n3*pa*(1-pa))*rnorm(u)))); yc=Math.max(0,Math.min(n3,Math.round(n3*pc+Math.sqrt(n3*pc*(1-pc))*rnorm(u))));
        var pb=(ya+yc)/(2*n3), se=Math.sqrt(Math.max(pb*(1-pb)*2/n3,1e-12)); if((ya-yc)/n3/se>za) succ++; }
      var pp=succ/S, dec=pp>=g?'<b style="color:var(--s3)">Graduate</b>':(pp<fu?'<b style="color:var(--s2)">Drop for futility</b>':'<b>Continue randomizing</b>');
      o.innerHTML='<div><b>'+pct(sa/S)+' vs '+pct(sc/S)+'</b><span>posterior mean response, arm vs control</span></div><div><b>'+pct(sup/S)+'</b><span>P(arm better than control)</span></div><div><b>'+pct(pp)+'</b><span>predictive probability of success in a '+n3+'-per-arm trial</span></div><div>'+dec+'<span>decision at thresholds '+pct(g,0)+' / '+pct(fu,0)+'</span></div>';
    }
    bindTool('t8', run);
  })();
'''
    pm_sup, pm_pp = pred_prob(41, 69, 30, 180)
    # ---------------- ch22 I-SPY2
    c22 = chapter('i-spy2', 22, 'Phase II · Bayesian adaptive platform · Neoadjuvant · pCR',
        'I-SPY2 · Graduating drugs by biomarker signature',
        'Barker AD, Sigman CC, Kelloff GJ, et al. Clin Pharmacol Ther 2009;86:97–100 · Rugo HS, et al. N Engl J Med 2016;375:23–34 · Park JW, et al. N Engl J Med 2016;375:11–22 · Nanda R, et al. JAMA Oncol 2020;6:676–84 · NCT01042379',
        [('Signatures', '10', 'HR × HER2 × MammaPrint'), ('Graduation', '≥ 85%', 'predictive probability, 300-pt Phase III'), ('Futility', '< 10%', 'in every signature'),
         ('Pembrolizumab (TNBC)', '60% vs 22%', 'estimated pCR'), ('Confirmed by', 'KEYNOTE-522', 'pCR 64.8% vs 51.2%')],
        schem('I-SPY2: patient flow and decision points', [
            [B('High-risk stage II/III breast cancer', 'MammaPrint high-risk; HR and HER2 status', 'serial MRI during neoadjuvant therapy')],
            [B('Assigned to one of 10 biomarker signatures', c='key')],
            [B('Control', 'weekly paclitaxel (+ trastuzumab if HER2+) → AC', c='a2'), B('Experimental arms', 'agent added to paclitaxel → AC', 'adaptive randomization by signature', c='a1')],
            [B('Surgery: pCR', 'MRI-based model predicts pCR earlier to update allocation', c='note')],
            [B('Graduate: ≥ 85% predictive probability in a signature', c='a3'), B('Drop: < 10% in all signatures', c='a2'), B('Cap: 120 patients per arm', c='note')],
        ]),
        [('Indication', 'High-risk stage II/III breast cancer receiving neoadjuvant chemotherapy'),
         ('Phase / design', 'Phase II Bayesian adaptive platform with shared control and response-adaptive randomization within 10 signatures'),
         ('Control', 'Weekly paclitaxel (plus trastuzumab for HER2-positive), then doxorubicin–cyclophosphamide'),
         ('Primary endpoint', 'Pathological complete response (pCR) at surgery'),
         ('Decision rules', 'Graduate at ≥ 85% Bayesian predictive probability of success in a 300-patient Phase III; drop at < 10% in all signatures; max 120 patients per arm'),
         ('Examples', 'Veliparib + carboplatin (TNBC; 72 vs 44 controls; 88% predictive probability); neratinib (HER2+/HR−; 115 vs 78 controls; 79%); pembrolizumab (all HER2-negative signatures; 69 vs 181 controls)'),
         ('Outcome', 'Many agents screened since 2010; pembrolizumab\'s graduation fed KEYNOTE-522 and approval in early TNBC')],
        bars('Estimated pCR in the graduating signature: experimental arm vs control', [
            ('Veliparib + carboplatin · TNBC', [('Experimental', 51, 1, None, ''), ('Control', 26, 2, None, '')]),
            ('Neratinib · HER2+/HR−', [('Experimental', 56, 1, None, ''), ('Control', 33, 2, None, '')]),
            ('Pembrolizumab · TNBC', [('Experimental', 60, 1, None, ''), ('Control', 22, 2, None, '')]),
            ('Pembrolizumab · HR+/HER2−', [('Experimental', 30, 1, None, ''), ('Control', 13, 2, None, '')])],
            note='Bayesian estimates of pCR (posterior means) from the published graduation reports. They are model-based, include adjustment for covariates and time, and borrow from MRI-predicted outcomes, so they are not simple observed proportions.')
        + bars('What confirmation showed: pCR in the Phase III successor trials', [
            ('KEYNOTE-522 (pembrolizumab, TNBC)', [('Pembrolizumab + chemo', 64.8, 1, None, ''), ('Placebo + chemo', 51.2, 2, None, '')]),
            ('BrighTNess (veliparib + carboplatin, TNBC)', [('Veliparib + carbo + paclitaxel', 53, 1, None, ''), ('Carbo + paclitaxel', 58, 3, None, 'carboplatin alone explained the gain'), ('Paclitaxel alone', 31, 2, None, '')])],
            note='Pembrolizumab\'s benefit was confirmed and led to approval. For veliparib–carboplatin, the confirmatory trial showed that carboplatin, not veliparib, drove the pCR gain: I-SPY2 tested the combination, not each component.'),
        col('Each arm reported the toxicity of its agent added to standard chemotherapy. Immune-related adverse events with pembrolizumab (thyroid abnormalities 13% and adrenal insufficiency 8.7%, sometimes permanent) became a central part of the risk–benefit discussion for a curative-intent setting. The platform\'s safety advantage is structural: arms that are not helping are dropped early, so fewer patients receive toxicity without benefit.'),
        [('Why a Bayesian platform fit.', 'pCR is known within six months of randomization and is associated with long-term survival at the patient level. That fast feedback lets a model learn which drugs help which signatures while the trial runs, cycling many agents through small cohorts and committing Phase III resources only to the best.'),
         ('Why signatures, not one population.', 'Breast cancer is several diseases. Graduating "in TNBC" or "in HER2+/HR−" turned each success into a ready-made eligibility criterion for the confirmatory trial.')],
        ('surrogate and components.', 'pCR is a surrogate, and trial-level improvements in pCR do not always become survival gains. Graduation is a probability, not proof: veliparib–carboplatin\'s success came from carboplatin. Platforms that test combinations need factorial or component-wise confirmation.'),
        levers('I-SPY2', 'I-SPY2\'s levers are largely statistical, and each is a pre-specified rule rather than a judgement call.', [
            ['Allocation', 'Response-adaptive within signatures', 'Fixed equal randomization', 'More patients to promising arm–signature pairs; harder inference.'],
            ['Endpoint', 'pCR + longitudinal MRI model', 'Event-free survival', 'Fast learning; surrogate uncertainty.'],
            ['Control', 'Shared, concurrent, modelled with time', 'Separate control per arm', 'Big efficiency gain; needs time-trend modelling.'],
            ['Graduation', '≥ 85% predictive probability in a signature', 'Frequentist significance', 'Signature-specific recommendations for Phase III.'],
            ['Arm size', 'Max 120', 'Fixed per arm', 'Bounded cost per agent.'],
        ]),
        proscons(['Screens many agents quickly and cheaply.', 'Signature-specific graduation guides Phase III eligibility.', 'Drops ineffective arms early.', 'Predicted pembrolizumab\'s Phase III success.'],
                 ['pCR is a surrogate.', 'Combinations not decomposed (veliparib lesson).', 'Complex statistics; regulators require extensive simulation.', 'Time trends in a long-running control arm need modelling.']),
        ['Barker AD, Sigman CC, Kelloff GJ, et al. I-SPY 2: an adaptive breast cancer trial design in the setting of neoadjuvant chemotherapy. Clin Pharmacol Ther 2009;86:97–100.',
         'Rugo HS, Olopade OI, DeMichele A, et al. Adaptive randomization of veliparib–carboplatin treatment in breast cancer. N Engl J Med 2016;375:23–34.',
         'Park JW, Liu MC, Yee D, et al. Adaptive randomization of neratinib in early breast cancer. N Engl J Med 2016;375:11–22.',
         'Nanda R, Liu MC, Yau C, et al. Effect of pembrolizumab plus neoadjuvant chemotherapy on pathologic complete response in women with early-stage breast cancer: the I-SPY2 trial. JAMA Oncol 2020;6:676–84.',
         'Schmid P, Cortes J, Pusztai L, et al. Pembrolizumab for early triple-negative breast cancer (KEYNOTE-522). N Engl J Med 2020;382:810–21.',
         'Loibl S, O\'Shaughnessy J, Untch M, et al. Addition of the PARP inhibitor veliparib plus carboplatin or carboplatin alone to standard neoadjuvant chemotherapy in triple-negative breast cancer (BrighTNess). Lancet Oncol 2018;19:497–509.'])

    # ---------------- ch23 GBM AGILE
    c23 = chapter('gbm-agile', 23, 'Phase II/III · Bayesian adaptive platform · Seamless registration · OS',
        'GBM AGILE · A registration platform for glioblastoma',
        'Alexander BM, Ba S, Berger MS, et al. Clin Cancer Res 2018;24:737–43 · Wen PY, et al. J Clin Oncol 2026 (regorafenib arm) · NCT03970447',
        [('Endpoint', 'OS', 'primary, all arms'), ('Subtypes', '3', 'ND methylated · ND unmethylated · recurrent'), ('Regorafenib', 'Stopped', 'predictive power < 25%'),
         ('Paxalisib (NDU)', '15.5 vs 11.9', 'mo OS vs concurrent controls'), ('Same data', '14.8 vs 13.8', 'mo vs all accumulated controls')],
        schem('GBM AGILE: patient flow and decision points', [
            [B('Newly diagnosed or recurrent glioblastoma', 'international; Global Coalition for Adaptive Research')],
            [B('Subtype: ND methylated · ND unmethylated · recurrent', c='key')],
            [B('Common control', 'TMZ + RT (newly diagnosed) · lomustine (recurrent)', c='a2'), B('Experimental arms', 'regorafenib, paxalisib, VAL-083, others', c='a1')],
            [B('Stage 1: Bayesian adaptive randomization on OS', 'arm signatures pre-defined per drug', c='note')],
            [B('Graduate → Stage 2', 'fixed randomization; Stage 1 + 2 combined for registration', c='a3'), B('Stop for limited efficacy', 'e.g. predictive power < 25% in all signatures', c='a2')],
        ]),
        [('Indication', 'Newly diagnosed and recurrent glioblastoma'),
         ('Phase / design', 'Seamless Phase II/III Bayesian adaptive platform registration trial with a common control'),
         ('Control', 'Temozolomide + radiotherapy (newly diagnosed); lomustine (recurrent)'),
         ('Primary endpoint', 'Overall survival'),
         ('Stage 1', 'Response-adaptive randomization among arms within subtypes; arm signatures pre-specified'),
         ('Stage 2', 'Graduated arm moves to fixed randomization to accrue registration evidence; stages combined'),
         ('Results so far', 'Regorafenib: stopped for limited efficacy, no OS benefit in either subtype. Paxalisib: OS signal in ND unmethylated only against concurrent controls')],
        km('Paxalisib in newly diagnosed unmethylated GBM: OS against concurrent controls (modeled)', 36, [
            dict(name='Paxalisib (n = 54)', slot=1, median=15.54, endlab='median 15.5 mo'), dict(name='Concurrent control (n = 46)', slot=2, median=11.89, endlab='median 11.9 mo')],
            note='Anchors: medians from the pre-specified secondary analysis (2024). Exponential fits.')
        + bars('Same arm, different control group: median OS for paxalisib vs control', [
            ('Primary analysis: all accumulated controls', [('Paxalisib', 14.77, 1, None, 'n = 54'), ('All NDU controls', 13.84, 2, None, 'cumulative')]),
            ('Secondary analysis: concurrent controls only', [('Paxalisib', 15.54, 1, None, 'n = 54'), ('Concurrent controls', 11.89, 2, None, 'n = 46')])],
            xmax=20, unit=' mo', step=5, note='Using every control patient ever enrolled adds precision but can introduce time-trend bias; using only concurrent controls removes that bias at the cost of fewer patients. The two analyses gave very different impressions of the same arm.'),
        col('Platform safety is reported arm by arm. Regorafenib added toxicity relative to control without survival benefit. Paxalisib, a brain-penetrant PI3K/mTOR inhibitor, showed no new safety signals; hyperglycaemia, rash and mucositis are class effects. Glioblastoma\'s short survival makes OS both the right endpoint and a fast-maturing one.'),
        [('Why a Bayesian platform fit.', 'Glioblastoma is rare, lethal and has had almost no successful Phase III trials in two decades. No single sponsor can afford separate Phase III trials for every candidate in every subtype. A shared global control, adaptive allocation and a seamless registration stage let many agents be tested against one benchmark with registration intent from the start.'),
         ('Why the regorafenib result is a success of the design.', 'Regorafenib had a positive randomized Phase II (REGOMA) behind it. GBM AGILE tested it against a common control and stopped it efficiently when predictive power fell below 25%: a negative answer delivered with fewer patients than a stand-alone Phase III.')],
        ('controls over time.', 'Arms enter at different calendar times against a control that accumulates over years. Whether to use all controls (more precise, risk of drift) or concurrent ones (unbiased, smaller) changed the paxalisib conclusion. Platforms must pre-specify this choice and justify it.'),
        levers('GBM AGILE', 'GBM AGILE combines the Bayesian platform with a registration-grade second stage. Its levers reflect that dual purpose.', [
            ['Endpoint', 'Overall survival', 'PFS or response', 'Registration-grade; slower learning.'],
            ['Stages', 'Adaptive Stage 1 → fixed Stage 2', 'Adaptive throughout', 'Clean confirmatory evidence after learning.'],
            ['Control use', 'Concurrent and non-concurrent controls', 'Concurrent only', 'Precision vs time-trend bias (paxalisib).'],
            ['Subtypes', 'ND methylated, ND unmethylated, recurrent', 'All GBM together', 'Signature-specific claims.'],
            ['Sponsorship', 'Non-profit coalition, multiple companies', 'Single sponsor', 'Lower cost per drug; complex agreements.'],
        ]),
        proscons(['Registration intent from the first patient.', 'Shared global control for a rare disease.', 'Stops ineffective arms quickly.', 'Subtype-specific answers.'],
                 ['OS is slow to inform adaptation.', 'Non-concurrent controls risk bias.', 'Heavy statistical and operational infrastructure.', 'Small subtypes may never reach a decision.']),
        ['Alexander BM, Ba S, Berger MS, et al. Adaptive global innovative learning environment for glioblastoma: GBM AGILE. Clin Cancer Res 2018;24:737–43.',
         'Wen PY, et al. Evaluation of regorafenib in newly diagnosed and recurrent glioblastoma: GBM AGILE phase II/III Bayesian randomized platform trial. J Clin Oncol 2026.',
         'Lombardi G, De Salvo GL, Brandes AA, et al. Regorafenib compared with lomustine in patients with relapsed glioblastoma (REGOMA). Lancet Oncol 2019;20:110–9.'])

    # ---------------- ch24 BATTLE-2
    c24 = chapter('battle-2', 24, 'Phase II · Bayesian adaptive · Two-stage biomarker refinement',
        'BATTLE-2 · Testing a KRAS-based hypothesis adaptively',
        'Papadimitrakopoulou V, Lee JJ, Wistuba II, et al. J Clin Oncol 2016;34:3638–47 · NCT01248247',
        [('Randomized', '200', '186 evaluable'), ('KRAS-mutant', '27%', 'stratification factor'), ('8-week DCR', '48%', 'overall'),
         ('Best in KRAS-mut', '62%', 'MK-2206 + selumetinib DCR'), ('Verdict', 'Not confirmed', 'KRAS hypothesis')],
        schem('BATTLE-2: patient flow and decision points', [
            [B('Advanced NSCLC after ≥ 1 prior therapy', 'EGFR-mutant and ALK-positive excluded', 'mandatory fresh biopsy')],
            [B('Stratify by KRAS mutation status', c='key')],
            [B('Stage 1: adaptive randomization within KRAS strata', 'Bayesian model of treatment × KRAS', c='note')],
            [B('Erlotinib', 'n = 22', c='a2'), B('Erlotinib + MK-2206', 'n = 42', c='a3'), B('MK-2206 + selumetinib', 'n = 75', c='a1'), B('Sorafenib', 'n = 61', c='a3')],
            [B('Stage 2: refined biomarker models (gene signatures) guide allocation', c='note')],
            [B('Primary: 8-week disease control', 'KRAS predictive hypothesis not confirmed', c='end')],
        ]),
        [('Indication', 'Advanced, previously treated NSCLC without EGFR mutation or ALK rearrangement'),
         ('Phase / design', 'Phase II, Bayesian adaptive randomization in two stages, stratified by KRAS'),
         ('Sample size', '200 randomized; 186 evaluable'),
         ('Arms', 'Erlotinib; erlotinib + MK-2206 (AKT inhibitor); MK-2206 + selumetinib (AZD6244, MEK inhibitor); sorafenib'),
         ('Primary endpoint', '8-week disease control rate'),
         ('Biomarker work', 'KRAS status for stratification; mRNA expression signatures developed in Stage 1 and applied in Stage 2'),
         ('Outcome', 'DCR 48%; KRAS-mutant PFS longer with non-erlotinib regimens (2.5 vs 1.8 mo, P = 0.04); median OS 6.5 mo; predictive KRAS hypothesis not confirmed')],
        bars('Allocation after adaptation: patients per arm', [(None, [('Erlotinib', 22, 2, None, ''), ('Erlotinib + MK-2206', 42, 3, None, ''), ('MK-2206 + selumetinib', 75, 1, None, ''), ('Sorafenib', 61, 3, None, '')])],
             xmax=80, unit='', step=20, note='Erlotinib, the arm the model judged least promising in most patients, received fewest patients. Compare BATTLE (Chapter 20), where sorafenib received most.')
        + bars('8-week disease control by arm, %', [('KRAS-mutant', [('Erlotinib', 20, 2, None, ''), ('Erlotinib + MK-2206', 25, 2, None, ''), ('MK-2206 + selumetinib', 62, 1, None, ''), ('Sorafenib', 44, 3, None, '')]),
            ('KRAS wild-type', [('Erlotinib', 36, 2, None, ''), ('Erlotinib + MK-2206', 57, 3, None, ''), ('MK-2206 + selumetinib', 49, 3, None, ''), ('Sorafenib', 47, 3, None, '')])], xmax=80, step=20,
               note='Overall DCR 48% (arms 32/50/53/46%). In KRAS-mutant patients, PFS was longer on the non-erlotinib regimens (2.5 vs 1.8 months, P = 0.04). Median OS was 6.5 months overall. Interaction signals existed, but the pre-specified KRAS-based predictive hypothesis was not confirmed.'),
        col('MK-2206 combinations brought AKT- and MEK-inhibitor toxicities (rash, hyperglycaemia, diarrhoea, fatigue), and dose modifications were common in the MK-2206 + selumetinib arm. Biopsy safety was again acceptable. Neither MK-2206 nor selumetinib went on to approval in NSCLC.'),
        [('Why a two-stage Bayesian design fit.', 'BATTLE had generated hypotheses (sorafenib in KRAS-mutant disease). BATTLE-2 was built to test a sharper KRAS-centred hypothesis while still learning: Stage 1 trained the model and biomarker signatures, Stage 2 used them to allocate. That is the right structure for "hypothesis-confirming with learning".'),
         ('Why a negative answer is valuable.', 'The design concentrated patients where the model expected benefit and still could not confirm the hypothesis. That is a stronger negative than a small equal-randomization trial would give, and it redirected KRAS research toward direct KRAS inhibitors (later sotorasib and adagrasib for G12C).')],
        ('adaptive allocation does not create a biomarker.', 'Interim-driven allocation concentrates patients where the data point, but if the underlying biomarker is weak, the trial ends with suggestive interactions and no confirmed predictor. Small arms (22 on erlotinib) also limit precision.'),
        levers('BATTLE-2', 'BATTLE-2 refined BATTLE\'s approach. The changes show how adaptive biomarker trials evolved.', [
            ['Biomarker strategy', 'KRAS stratification + data-derived signatures', 'Fixed pre-specified marker groups (BATTLE)', 'Allows discovery; risks overfitting.'],
            ['Stages', 'Training stage, then signature-guided stage', 'Single adaptive stage', 'Separates learning from applying.'],
            ['Arms', 'Novel combinations (AKT, MEK)', 'Approved drugs', 'Tested mechanism-based combinations; more toxicity.'],
            ['Endpoint', '8-week DCR', 'PFS', 'Fast model feedback; weak surrogate.'],
            ['Population', 'Excluded EGFR/ALK', 'All NSCLC', 'Focused on patients without approved targets.'],
        ]),
        proscons(['Hypothesis-driven with built-in learning.', 'Efficiently delivered a clear negative.', 'Generated gene-expression signatures for future work.', 'Mandatory biopsy feasible again.'],
                 ['Weak surrogate endpoint.', 'Small arms and strata.', 'Data-derived signatures need external validation.', 'No confirmed predictive biomarker.']),
        ['Papadimitrakopoulou V, Lee JJ, Wistuba II, et al. The BATTLE-2 study: a biomarker-integrated targeted therapy study in previously treated patients with advanced non-small-cell lung cancer. J Clin Oncol 2016;34:3638–47.',
         'Berry DA. Adaptive clinical trials in oncology. Nat Rev Clin Oncol 2012;9:199–207.'])

    # ---------------- compare: adaptive randomization effect computed
    scen = []
    for xa, na, xc, nc, lab in [(41, 69, 30, 180, 'Strong effect (pembrolizumab-like): 59% vs 17%'), (25, 60, 30, 180, 'Moderate effect: 42% vs 17%'), (15, 60, 30, 180, 'Small effect: 25% vs 17%'), (10, 60, 30, 180, 'No effect: 17% vs 17%')]:
        s, p = pred_prob(xa, na, xc, nc)
        scen.append((lab, [('P(superior)', round(100 * s, 1), 1, None, 'posterior probability arm > control'), ('Predictive prob.', round(100 * p, 1), 3, None, '150/arm Phase III')]))
    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Three platforms that learn, and what they learned</h2><div style="margin-top:16px"></div>' + col(
        'I-SPY2 used a fast surrogate to screen many drugs and graduate a few into Phase III. GBM AGILE used overall survival and a seamless registration stage. BATTLE-2 used adaptive allocation to test a biomarker hypothesis and returned a clear negative. Together they show what Bayesian adaptive designs are good at (efficient learning, early dropping) and what they cannot do (make a weak biomarker strong, or substitute for confirmation).')
    comp += '<h3>At a glance</h3>' + table(['', 'I-SPY2', 'GBM AGILE', 'BATTLE-2'], [
        ['Disease / setting', 'Neoadjuvant high-risk breast cancer', 'Newly diagnosed and recurrent GBM', 'Previously treated NSCLC'],
        ['Endpoint', 'pCR (+ MRI model)', 'Overall survival', '8-week disease control'],
        ['Structure', 'Perpetual Phase II platform', 'Seamless Phase II/III registration platform', 'Two-stage adaptive Phase II'],
        ['Decision rule', 'Graduate ≥ 85% PP; drop < 10%', 'Stop if predictive power < 25%; graduate → Stage 2', 'Adaptive allocation by KRAS / signatures'],
        ['Control', 'Shared, concurrent', 'Shared, concurrent + non-concurrent', 'Erlotinib arm as reference'],
        ['Headline', 'Pembrolizumab graduated → KEYNOTE-522 approval', 'Regorafenib stopped; paxalisib control-dependent signal', 'KRAS hypothesis not confirmed'],
        ['Main lesson', 'Fast surrogate + signatures = efficient screening', 'How you use controls changes conclusions', 'Adaptation cannot rescue a weak biomarker'],
    ])
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'I-SPY2', 'GBM AGILE', 'BATTLE-2', 'Why move it', 'What it costs'], [
        ['Endpoint (short-term surrogate)', 'Default (pCR)', '!OS', 'Default (DCR)', 'Registration-grade evidence', 'Slow learning'],
        ['Registration intent (none)', 'Default', '!Seamless Stage 2', 'Default', 'Avoid a separate Phase III', 'Regulatory complexity'],
        ['Controls (concurrent)', 'Default', '!Plus non-concurrent', 'Default', 'Precision', 'Time-trend bias'],
        ['Biomarkers (pre-specified)', 'Default', 'Default', '!Data-derived signatures', 'Discovery', 'Overfitting risk'],
        ['Duration (finite)', '!Perpetual', '!Perpetual', 'Default', 'Reuse infrastructure', 'Standards drift'],
    ])
    comp += '<h3>Why the field needs Bayesian platforms</h3>' + col(
        '<b>More drugs than patients.</b> In neoadjuvant breast cancer and glioblastoma there are far more candidates than patients to test them in separate trials. Shared controls and early dropping stretch every patient further.',
        '<b>Direct probability statements.</b> "There is an 88% chance this drug would succeed in a 300-patient Phase III in TNBC" is the decision a sponsor actually needs to make.',
        '<b>Ethics of allocation.</b> Adaptive randomization assigns more patients to arms that appear better. The statistical cost (less efficient comparisons when there are only two arms) is smaller in multi-arm platforms.')
    comp += '<h3>Pros and cons side by side</h3>' + table(['', 'Screening platform (I-SPY2)', 'Registration platform (GBM AGILE)', 'Adaptive biomarker trial (BATTLE-2)'], [
        ['Strength', 'Many agents, fast graduation by signature', 'One protocol from signal to approval', 'Learning built into a hypothesis test'],
        ['Weakness', 'Surrogate; combinations not decomposed', 'OS slows adaptation; control-drift questions', 'Small, noisy, surrogate endpoint'],
        ['Regulatory view', 'Hypothesis-generating; Phase III needed', 'Designed with FDA input for registration', 'Exploratory'],
        ['Best when', 'Fast surrogate predicts outcome', 'Rare, lethal disease; many candidates', 'Several plausible biomarkers to test'],
    ])
    comp += '<h3>From data to a graduation decision</h3>' + col('The primer tool, applied to an arm of 60–69 patients against 180 shared controls (17% pCR), shows how quickly the predictive probability of Phase III success separates strong, moderate, small and null effects.') + bars(
        'Posterior and predictive probabilities for four effect sizes', scen, legend=[('s1', 'P(arm > control)'), ('s3', 'Predictive probability of success')],
        note=f'Monte Carlo from Beta(1,1) posteriors; future trial 150 patients per arm, one-sided α 0.025. With pembrolizumab-like data both probabilities exceed 99.9%, far above the 85% graduation bar. A small true effect can look superior (high posterior probability) yet have a modest chance of winning a realistically sized Phase III.')
    comp += '<h3>Overall impact</h3>' + table(['', 'I-SPY2', 'GBM AGILE', 'BATTLE-2'], [
        ['On practice', 'Pembrolizumab in early TNBC (via KEYNOTE-522)', 'No approval yet; efficient negative on regorafenib', 'Redirected KRAS work toward direct inhibitors'],
        ['On regulation', 'pCR-based accelerated approval framework (FDA 2014 guidance)', 'Template for platform registration trials', '—'],
        ['On methodology', 'Model for Bayesian platforms across oncology and beyond (I-SPY COVID, REMAP-CAP)', 'Concurrent vs non-concurrent control debate', 'Two-stage learn-then-apply design'],
        ['Lasting lesson', 'Graduation is a probability; confirm', 'Pre-specify how controls are used', 'Adaptation is not a substitute for a real biomarker'],
    ])
    comp += '<h3>Choosing a Bayesian adaptive design · a short guide</h3>' + steplist([
        ('Check the endpoint\'s speed and validity.', 'Fast and predictive (pCR): screening platform. Slow but definitive (OS): seamless registration design.'),
        ('Use adaptive randomization when there are three or more arms;', 'with two arms it often costs more power than it gains.'),
        ('Pre-specify thresholds and simulate', 'type I error, power and expected sample size across many scenarios.'),
        ('Decide in advance how non-concurrent controls are used', 'and run concurrent-only sensitivity analyses.'),
        ('Plan confirmation for every graduate,', 'and decompose combinations if component contribution matters.'),
    ]) + '</section>\n'

    _ifh, _ift = _infocus(8)
    body = primer + '</section>\n' + _ifh + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c22 + c23 + c24 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'Adaptive randomization, graduation and a predictive-probability calculator'),
           ('infocus', 'IN FOCUS', _ift[0], _ift[1]),
           ('i-spy2', 'CHAPTER 22', 'I-SPY2', 'Neoadjuvant breast cancer'),
           ('gbm-agile', 'CHAPTER 23', 'GBM AGILE', 'Glioblastoma registration platform'),
           ('battle-2', 'CHAPTER 24', 'BATTLE-2', 'Adaptive biomarker testing in NSCLC'),
           ('compare', 'PART THREE', 'Across the volume', 'Variability, decision probabilities and impact')]
    return page(8, 'Bayesian Platforms', 'VOLUME 8 OF 13 · SIGNAL FINDING', 'Phase II · Bayesian Adaptive Platform Trials',
                'Trials that learn as they go, read through I-SPY2, which graduated pembrolizumab toward approval in early breast cancer; GBM AGILE, a registration platform for glioblastoma; and BATTLE-2, which tested a biomarker hypothesis adaptively and found it wanting.',
                [('s1', 'Experimental / graduated'), ('s3', 'Other arms / secondary'), ('s2', 'Control / dropped')], toc, body, tool_js, ready)
