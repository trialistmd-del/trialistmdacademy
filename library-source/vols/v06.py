import sys; sys.path.insert(0, './lib')
from tmd import *
from infocus import section as _infocus
from scipy.stats import binom

def build(ready):
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>One alteration, many tumour types</h2><div style="margin-top:16px"></div>' + col(
        'A basket trial enrols patients with different cancers that share one molecular alteration, and tests one targeted drug across them. Each histology (or group of histologies) is a "basket", usually analysed as its own small single-arm cohort with a Simon-type rule. The design asks a scientific question as well as a practical one: does the alteration predict response wherever it occurs, or does the tissue of origin change the biology?',
        'Three answers are possible. If the drug works in every basket, the alteration is <b>histology-agnostic</b> and a tumour-agnostic approval may follow (larotrectinib, NTRK fusions). If it works in some baskets and not others, the result is <b>histology-dependent</b> (vemurafenib in BRAF V600: lung yes, colorectal no). If it works in none, the target is not a driver in these settings.',
        'The statistical tension is between <b>separate analysis</b> of each basket (honest but underpowered, because baskets are small) and <b>pooling</b> (powerful but can declare a drug active in baskets where it does nothing). Bayesian hierarchical models sit between the two: they borrow strength across baskets in proportion to how similar the results look.')
    primer += schem('The generic basket structure', [
        [B('Patients with many tumour types', 'shared alteration found by local or central sequencing', c='key')],
        [B('Basket 1', 'histology A', c='a3'), B('Basket 2', 'histology B', c='a3'), B('Basket 3', 'histology C', c='a3'), B('"All others"', 'rare histologies', c='note')],
        [B('Same targeted drug in every basket', c='a1')],
        [B('Each basket: own response threshold and stopping rule', 'optional pooled or hierarchical analysis across baskets', c='end')],
    ])
    primer += '<h3>Separate, pooled or somewhere between</h3>' + col(
        'The tool simulates K baskets of n patients each. Enter the true response rate in each basket. It reports, for each basket analysed separately with an exact one-sided test against p<sub>0</sub>, the chance it is declared active; the family-wise chance of at least one false positive among the inactive baskets; and what happens if all baskets are pooled into one test.')
    primer += '''
  <form class="calc tool" id="t6" onsubmit="return false" aria-label="Basket trial planner">
    <div class="full"><label for="t6-p">True response rate in each basket (comma-separated; one value per basket)</label><input id="t6-p" type="text" value="0.45, 0.40, 0.05, 0.05, 0.30, 0.10"></div>
    <div><label for="t6-n">Patients per basket (n)</label><input id="t6-n" type="number" min="3" max="100" step="1" value="13"></div>
    <div><label for="t6-p0">Null response rate p₀</label><input id="t6-p0" type="number" min="0.01" max="0.6" step="0.01" value="0.15"></div>
    <div><label for="t6-a">One-sided α per basket</label><select id="t6-a"><option value="0.1">0.10</option><option value="0.05" selected>0.05</option><option value="0.025">0.025</option></select></div>
    <div class="out full" id="t6-o" aria-live="polite"></div>
    <details class="steps full" open><summary>Basket by basket</summary><div class="scroll" id="t6-tab"></div></details>
  </form>
  <p class="fnote">Exact binomial calculations. A basket counts as "inactive" if its true rate ≤ p₀. Pooled test: all K·n patients tested against p₀ at the same α; when it is positive, every basket is implicitly called active, including the inactive ones. Hierarchical Bayesian borrowing (not computed here) shrinks basket estimates toward each other and lies between these extremes.</p>'''
    primer += '<h3>Designing a basket trial, step by step</h3>' + steplist([
        ('Define the alteration precisely.', 'Which variants count (BRAF V600E only, or V600K too)? Which assay, tissue or blood? Central or local testing? Ambiguity here becomes heterogeneity later.'),
        ('Decide which histologies get their own basket.', 'Common ones with a biological rationale get dedicated baskets; rare ones go into an "all others" basket. Exclude histologies where the answer is known (melanoma for BRAF).'),
        ('Set p₀ per basket.', 'Standard-care response differs by tumour type; a single p₀ for all baskets is convenient but can be wrong.'),
        ('Choose the analysis: separate, pooled or hierarchical.', 'Use the tool to see the trade-off. Pre-specify any borrowing method and how much it can borrow.'),
        ('Plan adaptive changes.', 'Allow a basket to add a combination arm if monotherapy fails for a known reason (vemurafenib + cetuximab in colorectal cancer).'),
        ('Plan for tumour-agnostic regulation.', 'If you hope for a tissue-agnostic label, you need several tumour types with responses, durable responses, and a strong biological rationale (FDA 2022 guidance).'),
    ])
    tool_js = r'''
  (function(){ if(!$('t6')) return;
    function run(){
      var p=$('t6-p').value.split(',').map(function(s){return parseFloat(s);}), n=Math.round(num('t6-n')), p0=num('t6-p0'), a=num('t6-a'), o=$('t6-o');
      if(p.length<2||p.some(function(x){return !(x>=0&&x<=1);})||!(n>=3)||!(p0>0&&p0<1)){ o.innerHTML='<p>Enter at least two rates between 0 and 1, n ≥ 3 and 0 < p₀ < 1.</p>'; $('t6-tab').innerHTML=''; return; }
      var r=n+1; for(var k=0;k<=n;k++){ if(1-pbinom(k-1,n,p0)<=a){ r=k; break; } }
      var K=p.length, h='<table class="ttab"><thead><tr><th>Basket</th><th>True rate</th><th>Status</th><th>P(declared active)</th></tr></thead><tbody>', none=1, ec=0, ni=0;
      for(var i=0;i<K;i++){ var pr=1-pbinom(r-1,n,p[i]), inact=p[i]<=p0+1e-9; if(inact){ none*=1-pr; ni++; } else ec+=pr;
        h+='<tr><td>'+(i+1)+'</td><td>'+f(p[i],2)+'</td><td>'+(inact?'inactive':'active')+'</td><td class="'+(inact?(pr>0.05?'d':'e'):(pr>=0.8?'e':'d'))+'">'+pct(pr)+'</td></tr>'; }
      var N=K*n, pbar=p.reduce(function(s,x){return s+x;},0)/K, rp=N+1; for(var k2=0;k2<=N;k2++){ if(1-pbinom(k2-1,N,p0)<=a){ rp=k2; break; } }
      // pooled power with heterogeneous rates: approximate by normal on sum of binomials
      var mu=0, v=0; p.forEach(function(x){ mu+=n*x; v+=n*x*(1-x); }); var pp=1-Phi((rp-0.5-mu)/Math.sqrt(Math.max(v,1e-9)));
      o.innerHTML='<div><b>≥ '+r+' of '+n+'</b><span>responders to call a basket active</span></div><div><b>'+(ni?pct(1-none):'—')+'</b><span>chance ≥ 1 of '+ni+' inactive baskets is called active</span></div><div><b>'+f(ec,2)+'</b><span>expected true positives (of '+(K-ni)+' active)</span></div><div><b>'+pct(Math.min(1,Math.max(0,pp)))+'</b><span>pooled test positive (mean rate '+pct(pbar,0)+')</span></div>';
      $('t6-tab').innerHTML=h+'</tbody></table><p class="fnote">If the pooled test is positive, all '+K+' baskets inherit the "active" label, including the '+ni+' inactive one(s). That is the colorectal problem in Chapter 16.</p>';
    }
    bindTool('t6', run);
  })();
'''
    # ---------------- ch16 VE-BASKET
    c16 = chapter('ve-basket', 16, 'Phase II · Basket · Histology-specific cohorts · Adaptive',
        'VE-BASKET · Vemurafenib in BRAF V600 non-melanoma cancers',
        'Hyman DM, Puzanov I, Subbiah V, et al. N Engl J Med 2015;373:726–36 · NCT01524978',
        [('Patients', '122', '6 named cohorts + all others'), ('NSCLC ORR', '42%', 'BRAF V600'), ('ECD/LCH ORR', '43%', 'histiocytic neoplasms'),
         ('Colorectal ORR', '0% → 4%', 'alone → with cetuximab'), ('Verdict', 'Histology matters', 'same mutation, different biology')],
        schem('VE-BASKET: patient flow and decision points', [
            [B('BRAF V600-mutant non-melanoma cancers', 'local mutation testing; melanoma excluded')],
            [B('Vemurafenib 960 mg twice daily', '(cetuximab added in one colorectal cohort)', c='a1')],
            [B('NSCLC', 'n = 20', c='a3'), B('Colorectal', 'n = 10 mono · 27 + cetuximab', c='a2'), B('Cholangio · ATC', 'n = 8 · 7', c='a3'), B('ECD/LCH · myeloma · others', 'n = 18 · 5 · 27', c='a3')],
            [B('Each cohort: own two-stage rule on response', c='key')],
            [B('Active: NSCLC, ECD/LCH, some ATC', c='a3'), B('Inactive: colorectal (EGFR feedback)', c='a2')],
        ]),
        [('Indication', 'BRAF V600-mutant non-melanoma cancers'),
         ('Phase / design', 'Phase II, open-label, histology-specific basket cohorts with adaptive addition of cohorts and a combination arm'),
         ('Sample size', '122 patients'),
         ('Cohorts', 'NSCLC (20); colorectal: vemurafenib (10), vemurafenib + cetuximab (27); cholangiocarcinoma (8); anaplastic thyroid (7); Erdheim–Chester disease/Langerhans cell histiocytosis (18); multiple myeloma (5); all others (27)'),
         ('Intervention', 'Vemurafenib 960 mg twice daily; cetuximab added in one colorectal cohort'),
         ('Primary endpoint', 'Objective response rate at week 8, per cohort'),
         ('Outcome', 'Activity in NSCLC, ECD/LCH and anaplastic thyroid; none in colorectal cancer, even with EGFR blockade')],
        orr_plot('Objective response by basket', [
            ('NSCLC', '', 8, 19, 1), ('Erdheim–Chester / LCH', '', 6, 14, 1), ('Anaplastic thyroid', '', 2, 7, 3), ('Cholangiocarcinoma', '', 1, 8, 3),
            ('Colorectal, vemurafenib alone', '', 0, 10, 2), ('Colorectal, + cetuximab', '', 1, 26, 2)],
            note='Responders over evaluable patients, from the paper\'s response table: NSCLC 8/19 (42%), ECD/LCH 6/14 (43%; 1 CR), anaplastic thyroid 2/7 (1 CR, 1 PR), cholangiocarcinoma 1/8, colorectal 0/10 alone and 1/26 with cetuximab. The wide intervals are the defining feature of basket results: with 7–20 patients per basket, only very large differences are detectable.'),
        col('Toxicity matched vemurafenib\'s melanoma profile: rash, fatigue, arthralgia, photosensitivity, and cutaneous squamous-cell carcinomas or keratoacanthomas from paradoxical MAPK activation in normal skin. No new histology-specific safety signals emerged.'),
        [('Why a basket design fit.', 'Each BRAF V600-mutant non-melanoma cancer is individually rare (about 1–10% of many tumour types), so dedicated trials were not feasible. One protocol answered the practical question (where does vemurafenib work?) and the biological one (is BRAF V600 a driver everywhere?).'),
         ('Why the colorectal result is the lesson.', 'In colorectal epithelium, BRAF inhibition triggers rapid EGFR-mediated reactivation of MAPK signalling, a feedback loop absent in melanoma and lung cancer. A pooled analysis would have labelled the drug active in colorectal cancer; separate baskets exposed the failure. The adaptive cetuximab cohort then tested the mechanism directly. Later, the triplet or doublet of BRAF + EGFR (± MEK) inhibition succeeded in BEACON.')],
        ('small baskets.', 'With 7–27 patients per cohort, confidence intervals are wide, and striking results in ultra-rare diseases (ECD/LCH) rest on single-digit response counts. Those findings needed independent confirmation before approval (vemurafenib for ECD was approved in 2017).'),
        levers('VE-BASKET', 'The basket structure gave VE-BASKET several levers that a single-cohort trial does not have.', [
            ['Analysis', 'Each basket separately', 'Pooled across histologies', 'Exposed colorectal inactivity; small, imprecise cohorts.'],
            ['Adaptive arms', 'Added vemurafenib + cetuximab for colorectal', 'Fixed design', 'Tested the feedback mechanism within the same protocol.'],
            ['Histology selection', 'Melanoma excluded; "all others" basket', 'Only pre-named histologies', 'Captured unexpected responders (ECD/LCH).'],
            ['Mutation testing', 'Local', 'Central', 'Faster enrolment; some assay heterogeneity.'],
            ['Endpoint', 'ORR at week 8', 'PFS', 'Interpretable without a control; misses cytostatic benefit.'],
        ]),
        proscons(['Answered several rare-cancer questions in one trial.', 'Separate baskets revealed histology-dependence.', 'Adaptive combination arm tested mechanism.', 'Led to an approval in Erdheim–Chester disease.'],
                 ['Small baskets, wide intervals.', 'No control; durability uncertain.', 'Local testing heterogeneity.', 'Multiple baskets raise the chance of a false positive somewhere.']),
        ['Hyman DM, Puzanov I, Subbiah V, et al. Vemurafenib in multiple nonmelanoma cancers with BRAF V600 mutations. N Engl J Med 2015;373:726–36.',
         'Corcoran RB, Ebi H, Turke AB, et al. EGFR-mediated reactivation of MAPK signaling contributes to insensitivity of BRAF-mutant colorectal cancers to RAF inhibition with vemurafenib. Cancer Discov 2012;2:227–35.',
         'Kopetz S, Grothey A, Yaeger R, et al. Encorafenib, binimetinib, and cetuximab in BRAF V600E-mutated colorectal cancer. N Engl J Med 2019;381:1632–43.'])

    # ---------------- ch17 NCI-MATCH
    c17 = chapter('nci-match', 17, 'Phase II · Basket of baskets · National master protocol',
        'NCI-MATCH · Dozens of baskets under one screening protocol',
        'Flaherty KT, Gray R, Chen A, et al. J Natl Cancer Inst 2020;112:1021–9 · Flaherty KT, et al. J Clin Oncol 2020;38:3883–94 · Salama AKS, et al. J Clin Oncol 2020;38:3895–904 · NCT02465060',
        [('Screened', '5,954', 'patients with refractory cancers'), ('Profiling success', '93%', 'fresh tumour biopsies'), ('Actionable', '37.6%', 'had an alteration'),
         ('Assigned', '17.8%', '985 of 5,540'), ('Positive substudies', '7 of 27', '26%')],
        schem('NCI-MATCH: patient flow and decision points', [
            [B('Refractory solid tumours, lymphoma, myeloma', 'any histology; ~1,100 US sites')],
            [B('Fresh biopsy → central NGS + IHC', 'master screening protocol', c='key')],
            [B('Actionable alteration?', 'rules-based matching algorithm', c='note')],
            [B('Subprotocol A', 'alteration–drug pair', c='a3'), B('Subprotocol H', 'BRAF V600 → dabrafenib + trametinib', c='a3'), B('Subprotocol …', 'up to 38 opened', c='a3'), B('No match', 'standard care', c='a2')],
            [B('Each subprotocol: single-arm, ORR primary, exact test vs 5% null', c='end')],
        ]),
        [('Indication', 'Relapsed or refractory solid tumours, lymphomas and myeloma, any histology'),
         ('Phase / design', 'Phase II master protocol: central genomic screening feeding many single-arm, alteration-matched subprotocols'),
         ('Run by', 'ECOG-ACRIN Cancer Research Group and the National Cancer Institute, 2015–2023'),
         ('Sample size', '5,954 patients screened; 985 assigned to a treatment subprotocol'),
         ('Subprotocols', 'Up to 38 opened over the trial\'s life; 27 reported in the 2023 overview'),
         ('Primary endpoint (each subprotocol)', 'Centrally assessed ORR; one-sided exact binomial test against a 5% null'),
         ('Example', 'Subprotocol H: dabrafenib + trametinib in BRAF V600E tumours (melanoma, thyroid, colorectal excluded): ORR 38%, PFS 11.4 months'),
         ('Outcome', '7 of 27 reported substudies met their endpoint; feasibility of national genomic screening shown')],
        bars('Screening funnel: what share of screened patients reached a matched drug', [(None, [
            ('Molecular profiling successful', 93.0, 3, None, 'fresh biopsies'), ('Actionable alteration present', 37.6, 1, None, ''),
            ('Match after molecular, prior-therapy and histology exclusions', 26.4, 1, None, ''), ('Assigned to an open subprotocol', 17.8, 2, None, '985 of 5,540')])],
            label_w=330, note='Lack of an open slot (subprotocol full, or its histology quota reached) was the main reason a matched patient was not assigned. Assignment exceeded 25% in some cancers, such as CNS tumours, urothelial and pancreaticobiliary cancers.')
        + orr_plot('Subprotocol H: dabrafenib + trametinib in BRAF V600E tumours', [('Subprotocol H', 'primary efficacy population, 16+ histologies', 11, 29, 1)], ref=5, reflab='null 5%',
                   note='Counts reconstructed from the published 37.9% response rate in the primary efficacy analysis. Responses came from 7 distinct tumour types; median PFS 11.4 months. The 95% interval excludes the 5% null by a wide margin.'),
        col('Each subprotocol reported the known safety profile of its drug. The trial-level safety question was the biopsy: fresh tissue was required for every screened patient, and the procedure proved safe at national scale. Most reported adverse events in Subprotocol H matched the established dabrafenib–trametinib profile, including pyrexia.'),
        [('Why a basket of baskets fit.', 'Most actionable alterations occur in 1–5% of any given cancer, so no single-alteration trial could accrue on its own. A national screen feeding many subprotocols tested the whole precision-oncology premise at once: how often is there a match, and how often does matching produce a response?'),
         ('What the low assignment rate taught.', 'Finding an alteration in 38% of patients but assigning only 18% showed that the bottleneck is not sequencing but drug availability, slot capacity and patient fitness. Successor trials (ComboMATCH, MyeloMATCH) and the later inclusion of commercial-test referrals were designed around that lesson.')],
        ('enrolment and signal.', 'Well under half of patients with an alteration ever received a matched drug, which limited power in several subprotocols. And with a 5% null and single-arm design, a "positive" subprotocol identifies a signal, not a proven benefit.'),
        levers('NCI-MATCH', 'NCI-MATCH scaled the basket idea up to a national infrastructure. Its levers were about screening and capacity.', [
            ['Tissue', 'Fresh biopsy for every patient', 'Archival tissue or commercial reports', 'Current biology and uniform assay; slower, more invasive.'],
            ['Testing', 'Central NGS + IHC', 'Local commercial tests', 'Consistent calls; later supplemented by designated outside labs.'],
            ['Histology rules', 'Exclude histologies where the drug is approved; cap per-histology accrual', 'Open to all', 'Focused on unexplored cancers; turned away some matched patients.'],
            ['Null rate', '5% for every subprotocol', 'Histology-specific null', 'Simple and conservative for refractory disease.'],
            ['Capacity', 'Fixed slots per subprotocol', 'Expand popular arms', 'Arms filled, lowering the assignment rate.'],
        ]),
        proscons(['Tested precision oncology at national scale.', 'Uniform central assay.', 'Many hypotheses for the cost of one screen.', 'Proved fresh-biopsy screening is safe and feasible.'],
                 ['Only 18% of screened patients assigned.', 'Single-arm with a low null: signals, not proof.', 'Many subprotocols underpowered.', 'Complex governance and drug supply.']),
        ['Flaherty KT, Gray R, Chen A, et al. The Molecular Analysis for Therapy Choice (NCI-MATCH) trial: lessons for genomic trial design. J Natl Cancer Inst 2020;112:1021–9.',
         'Flaherty KT, Gray RJ, Chen AP, et al. Molecular landscape and actionable alterations in a genomically guided cancer clinical trial: NCI-MATCH. J Clin Oncol 2020;38:3883–94.',
         'Salama AKS, Li S, Macrae ER, et al. Dabrafenib and trametinib in patients with tumors with BRAF V600E mutations: results of the NCI-MATCH trial subprotocol H. J Clin Oncol 2020;38:3895–904.',
         'O\'Dwyer PJ, Gray RJ, Flaherty KT, et al. The NCI-MATCH trial: lessons for precision oncology. Nat Med 2023;29:1349–57.'])

    # ---------------- ch18 larotrectinib
    c18 = chapter('larotrectinib', 18, 'Phase I/II pooled · Tumour-agnostic basket · Paediatric + adult',
        'Larotrectinib in TRK fusion-positive cancers · A tumour-agnostic approval',
        'Hong DS, DuBois SG, Kummar S, et al. Lancet Oncol 2020;21:531–40 · Drilon A, Laetsch TW, Kummar S, et al. N Engl J Med 2018;378:731–9',
        [('Pooled patients', '159', '153 evaluable'), ('ORR', '79%', '121 of 153'), ('Complete response', '16%', ''),
         ('Median DoR', '35.2 mo', 'durable'), ('Median PFS', '28.3 mo', '')],
        schem('Larotrectinib: three trials pooled into one tumour-agnostic analysis', [
            [B('Phase I adult trial', c='a3'), B('Phase I/II paediatric (SCOUT)', c='a3'), B('Phase II basket (NAVIGATE)', c='a3')],
            [B('NTRK1/2/3 fusion-positive solid tumours', 'any histology, any age', c='key')],
            [B('Larotrectinib 100 mg BID (adults) · 100 mg/m² BID (children)', c='a1')],
            [B('Pooled efficacy analysis (n = 159)', 'investigator-assessed ORR', c='end')],
            [B('Tumour-agnostic accelerated approval (2018)', 'first 55 patients; confirmed in the expanded pool', c='end')],
        ]),
        [('Indication', 'Non-CNS-primary solid tumours with an NTRK1, NTRK2 or NTRK3 gene fusion, any histology, children and adults'),
         ('Phase / design', 'Pooled analysis of three single-arm trials (adult Phase I, paediatric Phase I/II, Phase II basket)'),
         ('Sample size', '159 patients; 153 evaluable for response'),
         ('Intervention', 'Larotrectinib 100 mg twice daily (adults); 100 mg/m² twice daily (children)'),
         ('Primary endpoint', 'ORR by investigator assessment (RECIST 1.1)'),
         ('Secondary endpoints', 'Duration of response, PFS, OS, safety'),
         ('Outcome', 'ORR 79% (16% CR) across many histologies; durable responses; tumour-agnostic approval (FDA 2018) supported by the initial 55-patient set')],
        orr_plot('Objective response in the pooled analysis', [('All responses', 'pooled, investigator-assessed', 121, 153, 1), ('Complete responses', '', 24, 153, 3)],
                 note='121 responders (24 CR, 97 PR) of 153 evaluable; median follow-up for PFS 11.1 months, so the 28.3-month median rests on few late events (47 progressions). The original 55-patient primary analysis (Drilon 2018) showed 75% by independent review across 17 tumour types.')
        + km('Duration of response and progression-free survival (modeled)', 48, [
            dict(name='Duration of response', slot=3, median=35.2, endlab='median 35.2 mo'), dict(name='Progression-free survival', slot=1, median=28.3, endlab='median 28.3 mo')],
            xlabel='Months', note='Anchors: medians from Hong 2020. Exponential fits for illustration; DoR is measured from first response among responders only.'),
        col('Larotrectinib was well tolerated: most adverse events were grade 1–2 (fatigue, raised liver enzymes, dizziness, cough, constipation). Grade 3–4 treatment-related events were uncommon, the most frequent being raised ALT (about 3%), anaemia and decreased neutrophil count (about 2% each). On-target TRK effects such as dizziness, weight gain and withdrawal pain are worth knowing for long-term use.'),
        [('Why a pooled tumour-agnostic design fit.', 'NTRK fusions create a uniform oncogenic dependency regardless of tissue, but are vanishingly rare in common cancers (well under 1%) and frequent only in a few rare tumours (infantile fibrosarcoma, secretory breast and salivary carcinomas). No histology could accrue a conventional trial; pooling across trials and ages was the only route.'),
         ('Why this differs from VE-BASKET.', 'With vemurafenib, histology changed the biology. With larotrectinib it did not: response was high almost everywhere. A pooled, tumour-agnostic estimate is only appropriate when the biology is truly uniform, which is a scientific judgement the basket data must support.')],
        ('the pooled estimate.', 'Efficacy in most individual histologies rests on one to a few patients, so the 79% is a population-level estimate that may not hold for every tumour type. No randomized comparison was used, and some later analyses (and entrectinib data) suggested lower response in specific settings such as some primary CNS tumours.'),
        levers('the larotrectinib programme', 'The levers here concern pooling and regulatory strategy more than single-trial design.', [
            ['Data source', 'Three trials pooled', 'One prospective basket', 'Enough patients for a tumour-agnostic claim; heterogeneous eligibility.'],
            ['Population', 'Children and adults', 'Adults only', 'Captured the paediatric tumours with the highest fusion prevalence.'],
            ['Analysis', 'Single pooled ORR', 'Histology-specific estimates', 'Supports a tumour-agnostic label; hides per-histology uncertainty.'],
            ['Testing', 'Fusion by NGS/FISH, local', 'Central', 'Practical; assay sensitivity varies, especially for NTRK3.'],
            ['Approval basis', 'Single-arm ORR + durability', 'Randomized trial', 'Only feasible route; post-marketing follow-up required.'],
        ]),
        proscons(['Made a tumour-agnostic approval possible for an ultra-rare alteration.', 'Very high, durable responses.', 'Included children.', 'Low toxicity.'],
                 ['Thin data in most histologies.', 'No randomized comparator.', 'Pooling across trials with different rules.', 'Depends on reliable fusion testing.']),
        ['Hong DS, DuBois SG, Kummar S, et al. Larotrectinib in patients with TRK fusion-positive solid tumours: a pooled analysis of three phase 1/2 clinical trials. Lancet Oncol 2020;21:531–40.',
         'Drilon A, Laetsch TW, Kummar S, et al. Efficacy of larotrectinib in TRK fusion-positive cancers in adults and children. N Engl J Med 2018;378:731–9.',
         'US FDA. Tissue agnostic drug development in oncology. Draft guidance for industry, 2022.'])

    # ---------------- compare: separate vs pooled analysis computed
    n = 13; p0 = 0.15; a = 0.05
    r = next(k for k in range(n + 1) if binom.sf(k - 1, n, p0) <= a)
    scen = [('Uniform biology (larotrectinib-like)', [0.75] * 6), ('Mixed (VE-BASKET-like)', [0.45, 0.40, 0.30, 0.10, 0.05, 0.05]), ('Mostly inactive', [0.45, 0.10, 0.05, 0.05, 0.05, 0.05])]
    grp = []; rows = []
    for name, ps in scen:
        inact = [x for x in ps if x <= p0]; act = [x for x in ps if x > p0]
        fw = 1 - __import__('math').prod(1 - binom.sf(r - 1, n, x) for x in inact) if inact else 0
        sens = sum(binom.sf(r - 1, n, x) for x in act) / len(act) if act else 0
        N = n * len(ps); rp = next(k for k in range(N + 1) if binom.sf(k - 1, N, p0) <= a)
        mu = sum(n * x for x in ps); v = sum(n * x * (1 - x) for x in ps)
        from scipy.stats import norm
        pp = 1 - norm.cdf((rp - 0.5 - mu) / v ** 0.5)
        grp.append((name, [('Separate: active baskets found', round(100 * sens, 1), 1, None, 'mean over active baskets'), ('Separate: any false positive', round(100 * fw, 1), 2, None, f'{len(inact)} inactive baskets'), ('Pooled test positive', round(100 * pp, 1), 3, None, f'labels all {len(ps)} baskets active')]))
        rows.append([name, ', '.join(f'{x:.2f}' for x in ps), f'{100*sens:.1f}%', f'{100*fw:.1f}%', f'{100*pp:.1f}%', str(len(inact))])
    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Three basket trials, three answers to "does histology matter?"</h2><div style="margin-top:16px"></div>' + col(
        'VE-BASKET found that histology mattered (BRAF V600 in lung versus colorectal cancer). NCI-MATCH scaled the idea to dozens of alterations and found that most matches did not produce responses. Larotrectinib found that histology did not matter for NTRK fusions. Same design family, three different scientific conclusions, and three different regulatory outcomes.')
    comp += '<h3>At a glance</h3>' + table(['', 'VE-BASKET', 'NCI-MATCH', 'Larotrectinib pooled'], [
        ['Alteration(s)', 'BRAF V600', 'Dozens (one per subprotocol)', 'NTRK1/2/3 fusions'],
        ['Drug(s)', 'Vemurafenib (± cetuximab)', 'Many targeted agents', 'Larotrectinib'],
        ['Structure', 'Pre-named histology baskets + "others"', 'Master screen → many tumour-agnostic subprotocols', 'Three trials pooled'],
        ['N', '122', '5,954 screened; 985 assigned', '159'],
        ['Analysis', 'Per basket', 'Per subprotocol vs 5% null', 'Pooled across histologies'],
        ['Headline', 'NSCLC 42%; colorectal 0–4%', '7 of 27 subprotocols positive; Arm H 38%', 'ORR 79%, durable'],
        ['Does histology matter?', 'Yes', 'Varies by alteration', 'No (largely)'],
        ['Regulatory outcome', 'Approval in Erdheim–Chester disease', 'Signals for further trials', 'Tumour-agnostic approval'],
    ])
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'VE-BASKET', 'NCI-MATCH', 'Larotrectinib', 'Why move it', 'What it costs'], [
        ['Number of alterations (one)', 'Default', '!Dozens', 'Default', 'Test the precision-oncology premise broadly', 'Huge infrastructure; many small arms'],
        ['Baskets (by histology)', 'Default', '!Tumour-agnostic arms', '!Pooled', 'Biology may be uniform', 'Per-histology uncertainty hidden'],
        ['Data source (one trial)', 'Default', 'Default', '!Three trials', 'Ultra-rare alteration', 'Heterogeneous eligibility'],
        ['Testing (local)', 'Default', '!Central, fresh biopsy', 'Default', 'Uniform calls', 'Slower, invasive'],
        ['Adaptation (fixed)', '!Combination arm added', '!Arms opened and closed', 'Default', 'Respond to emerging biology', 'Complex governance'],
    ])
    comp += '<h3>Why the field needs basket designs</h3>' + col(
        '<b>Rare alterations need pooled recruitment.</b> Most actionable alterations occur in a few percent of any one cancer. Basket trials are the only practical way to test them.',
        '<b>They test biology, not just drugs.</b> Whether an alteration is a driver everywhere (NTRK) or only in some tissues (BRAF) is a scientific discovery that changes how future drugs are developed.',
        '<b>They created tumour-agnostic regulation.</b> Pembrolizumab for MSI-high tumours (2017), larotrectinib (2018), entrectinib, dabrafenib–trametinib for BRAF V600E (2022) and others were approved on basket-type evidence.')
    comp += '<h3>Pros and cons side by side</h3>' + table(['', 'Histology baskets (VE-BASKET)', 'Basket of baskets (NCI-MATCH)', 'Pooled tumour-agnostic (larotrectinib)'], [
        ['Strength', 'Detects histology-dependence', 'Many hypotheses for one screen', 'Enough patients for a tissue-agnostic claim'],
        ['Weakness', 'Small, imprecise baskets', 'Low assignment rate; signals only', 'Hides per-histology uncertainty'],
        ['False-positive risk', 'Multiple baskets', 'Many subprotocols', 'Pooling can carry inactive histologies'],
        ['Best when', 'Biology may differ by tissue', 'Building a national precision-oncology pipeline', 'Biology is uniform and the alteration ultra-rare'],
    ])
    comp += '<h3>Separate versus pooled analysis</h3>' + col(f'Using the primer tool with six baskets of {n} patients, p₀ = {int(p0*100)}% and one-sided α = {a} (a basket is called active with ≥ {r} of {n} responses), the choice of analysis matters most when biology is mixed.') + bars(
        'Separate-basket vs pooled analysis across three biological scenarios', grp, legend=[('s1', 'Separate: power'), ('s2', 'Separate: false positive'), ('s3', 'Pooled positive')],
        note='When biology is uniform, both approaches work. When it is mixed, a positive pooled test (here about half the time) labels every basket active, including the inactive ones (the colorectal case); separate analysis keeps false positives below 1% but finds each active basket only about 60% of the time with 13 patients. Hierarchical Bayesian borrowing aims to sit between the two.') + dtable(
        ['Scenario', 'True rates', 'Separate: mean power', 'Separate: P(any false positive)', 'Pooled: P(positive)', 'Inactive baskets'], rows)
    comp += '<h3>Overall impact</h3>' + table(['', 'VE-BASKET', 'NCI-MATCH', 'Larotrectinib'], [
        ['On practice', 'Vemurafenib approved for Erdheim–Chester disease (2017); BRAF in NSCLC pursued with dabrafenib–trametinib', 'Several subprotocols informed later approvals and trials', 'Routine NTRK testing; first tumour-agnostic kinase-inhibitor approval'],
        ['On science', 'Showed tissue-specific feedback (EGFR in colorectal cancer)', 'Quantified how often matching works', 'Showed a truly tissue-agnostic dependency'],
        ['On trial design', 'Template for histology baskets with adaptive arms', 'Template for national master protocols (ComboMATCH, MyeloMATCH)', 'Template for pooled tumour-agnostic submissions'],
        ['Lasting lesson', 'Analyse baskets separately first', 'Screening is easy; matching and slots are hard', 'Pool only when biology is uniform'],
    ])
    comp += '<h3>Choosing a basket strategy · a short guide</h3>' + steplist([
        ('Start from biology.', 'If the alteration is a dominant driver with no tissue-specific feedback (fusions, MSI-H), pooling or borrowing is defensible. If not, analyse baskets separately.'),
        ('Use an "all others" basket', 'to catch unexpected responders without over-committing resources.'),
        ('Pre-specify borrowing', 'if using a hierarchical model, and show its false-positive behaviour by simulation.'),
        ('Plan capacity and drug supply', 'as carefully as statistics; NCI-MATCH\'s bottleneck was slots, not sequencing.'),
        ('Use the tool to show reviewers the trade-off', 'between per-basket power and family-wise false positives.'),
    ]) + '</section>\n'

    _ifh, _ift = _infocus(6)
    body = primer + '</section>\n' + _ifh + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c16 + c17 + c18 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'Histology-agnostic vs histology-dependent, and a basket simulator'),
           ('infocus', 'IN FOCUS', _ift[0], _ift[1]),
           ('ve-basket', 'CHAPTER 16', 'VE-BASKET', 'Vemurafenib, BRAF V600 non-melanoma'),
           ('nci-match', 'CHAPTER 17', 'NCI-MATCH', 'National basket of baskets'),
           ('larotrectinib', 'CHAPTER 18', 'Larotrectinib', 'NTRK fusions, tumour-agnostic'),
           ('compare', 'PART THREE', 'Across the volume', 'Variability, separate vs pooled analysis and impact')]
    return page(6, 'Basket Trials', 'VOLUME 6 OF 13 · SIGNAL FINDING', 'Phase II · Basket Trials',
                'One alteration, many cancers. Read through VE-BASKET, where histology changed everything; NCI-MATCH, which scaled baskets to a national platform; and larotrectinib, where histology did not matter and a tumour-agnostic approval followed.',
                [('s1', 'Responsive basket / primary'), ('s3', 'Secondary measure'), ('s2', 'Unresponsive basket')], toc, body, tool_js, ready)
