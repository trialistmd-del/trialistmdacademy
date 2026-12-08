import sys; sys.path.insert(0, './lib'); sys.path.insert(0, './vols')
from tmd_no import *
from infocus import infocus, QA_CSS

def build(ready):
    S = lambda doi, pmid: f' · doi:{doi} · PMID {pmid}'
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>Post-marketing evidence: what pre-approval trials cannot see</h2>\n  <div style="margin-top:16px"></div>' + col(
        'Pre-approval programmes rarely include more than a few thousand patients for a limited time, so rare, delayed or population-specific harms can only be found after approval. <b>Post-marketing evidence</b> comes from meta-analyses of trials, long-term trials run for other purposes, required safety outcome trials, pooled pharmacovigilance and registries, and pragmatic <b>registry-based randomized trials</b>.',
        'Regulatory tools that follow include label changes and boxed warnings, <b>REMS</b> (US) or additional risk-minimisation measures (EU), restricted distribution, and withdrawal. Evidence quality varies: a meta-analysis without patient-level data (rosiglitazone) is weaker than a randomized outcome trial (SCOUT), and registries need an expected rate for comparison (PEER).',
        'This volume shows six patterns: a <b>meta-analysis signal</b> (rosiglitazone), a <b>harm found in a long-term trial for another indication</b> (APPROVe), a <b>required outcome trial confirming harm</b> (SCOUT), <b>risk stratification from pooled post-marketing data</b> (natalizumab PML), a <b>registry cohort against population rates</b> (PEER) and a <b>registry-based randomized trial</b> (TASTE).')
    primer += schem('From signal to action', [
        [B('Signal', 'meta-analysis, spontaneous reports, trial')],
        [B('Evaluate', 'outcome trial, registry, pooled analysis', c='key')],
        [B('Label / boxed warning', c='a3'), B('REMS / restricted access', c='a3'), B('Withdrawal', c='a2'), B('Reassurance / restrictions removed', c='a1')],
    ])
    tl_reg = gantt('Six post-marketing stories in calendar time', [
        ('Rofecoxib (APPROVe)', 'withdrawn by Merck', 2004.75, 2004.75, 2, '30 Sep 2004'),
        ('Pimecrolimus / TCIs', 'boxed warning', 2006.05, 2006.05, 3, '19 Jan 2006'),
        ('Rosiglitazone', 'meta-analysis → REMS → lifted', 2007.38, 2013.9, 3, 'May 2007 → Nov 2013'),
        ('Sibutramine (SCOUT)', 'withdrawn in US', 2010.77, 2010.77, 2, '8 Oct 2010'),
        ('Natalizumab PML', 'risk stratification paper', 2012.37, 2012.37, 1, 'May 2012'),
        ('TASTE', 'registry RCT published', 2013.67, 2013.67, 1, '2013')],
        2004, 2015, [(2004, '2004'), (2006, '2006'), (2008, '2008'), (2010, '2010'), (2012, '2012'), (2014, '2014')],
        note='Dates from FDA communications (rofecoxib Q&A 30 Sep 2004; TCI 19 Jan 2006; sibutramine 8 Oct 2010; rosiglitazone REMS Sep 2010 and removal 25 Nov 2013) and publication dates.', label_w=220)
    primer += '<h3>Post-marketing actions in calendar time</h3>' + tl_reg
    primer += '<h3>The arithmetic: rare events and registries</h3>' + col(
        'To have a 95% chance of seeing at least one case of an adverse event with true incidence p, you need about n = ln(0.05) ÷ ln(1 − p) ≈ 3/p patients. An event occurring in 1 in 1000 needs about 3000 exposed patients; most approval databases are near that size, so rarer events emerge later.',
        'Registries compare observed (O) with expected (E) cases from population rates: the standardized incidence ratio (SIR) is O/E. PEER observed 5 malignancies with an SIR of 1.2 (95% CI 0.5–2.8), implying about 4.2 expected. The tool computes both the exposure needed and an SIR with an approximate (Byar) 95% CI.')
    primer += '''
  <form class="calc tool" id="t15" onsubmit="return false" aria-label="Rare events and SIR">
    <p class="cgroup">Exposure needed to see a rare event</p>
    <div><label for="t15-r">Event incidence: 1 in</label><input id="t15-r" type="number" min="2" step="1" value="1000"></div>
    <div><label for="t15-c">Probability of seeing ≥ 1 case (%)</label><input id="t15-c" type="number" min="50" max="99.9" step="0.1" value="95"></div>
    <p class="cgroup">Standardized incidence ratio</p>
    <div><label for="t15-o">Observed cases O</label><input id="t15-o" type="number" min="0" step="1" value="5"></div>
    <div><label for="t15-e">Expected cases E</label><input id="t15-e" type="number" min="0.01" step="0.01" value="4.17"></div>
    <div class="out full" id="t15-o2" aria-live="polite"></div>
  </form>
  <p class="fnote">n = ln(1 − confidence)/ln(1 − p). SIR = O/E with Byar’s approximation for the 95% CI. Default E (4.17) is back-calculated from PEER’s reported SIR of 1.2 with 5 cases; the paper’s exact CI (0.5–2.8) may differ slightly.</p>'''
    primer += '<h3>Planning post-marketing evidence, step by step</h3>' + steplist([
        ('Identify gaps at approval.', 'Rare, delayed and special-population risks.'),
        ('Choose the instrument.', 'Outcome trial, registry, pooled pharmacovigilance or registry RCT.'),
        ('Define comparators.', 'Randomized control, population rates or matched cohorts.'),
        ('Plan risk minimisation.', 'Labels, REMS, testing (e.g. JCV antibodies).'),
        ('Re-evaluate.', 'Actions can be tightened or lifted as evidence changes (rosiglitazone).'),
    ])
    tool_js = r'''
  (function(){ if(!$('t15')) return;
    function run(){
      var r=num('t15-r'), c=num('t15-c')/100, O=num('t15-o'), E=num('t15-e'), o=$('t15-o2'), s='';
      if(r>=2&&c>0&&c<1){ var p=1/r, n=Math.ceil(Math.log(1-c)/Math.log(1-p)); s+='<div><b>'+n.toLocaleString()+'</b><span>patients for '+(c*100)+'% chance of ≥ 1 case (1 in '+r+')</span></div>'; }
      if(O>=0&&E>0){ var sir=O/E, lo=O>0? O*Math.pow(1-1/(9*O)-1.96/(3*Math.sqrt(O)),3)/E : 0, O1=O+1, hi=O1*Math.pow(1-1/(9*O1)+1.96/(3*Math.sqrt(O1)),3)/E;
        s+='<div><b>'+f(sir,2)+'</b><span>SIR, 95% CI '+f(lo,2)+'–'+f(hi,2)+'</span></div>'; }
      o.innerHTML=s||'<p>Check the inputs.</p>';
    }
    bindTool('t15', run);
  })();
'''

    c1 = chapter('rosiglitazone', 1, 'Meta-analysis signal · Summary-level data · Regulatory reversal',
        'Rosiglitazone · A meta-analysis signal, restrictions, then their removal',
        'Nissen SE, Wolski K. N Engl J Med 2007;356:2457–71' + S('10.1056/NEJMoa072761', 17517853) + '; FDA Drug Safety Communications 2010, 25 Nov 2013, 16 Dec 2015',
        [('Trials pooled', '42', 'of 116 screened'), ('MI', 'OR 1.43', '1.03–1.98'), ('CV death', 'OR 1.64', '0.98–2.74'),
         ('FDA REMS', 'Sep 2010', 'restricted access'), ('Restrictions removed', '25 Nov 2013', 'after RECORD readjudication')],
        schem('From meta-analysis to regulatory action and back', [
            [B('Meta-analysis of 42 trials (fixed effects, summary data)', c='a3')],
            [B('Signal: MI OR 1.43; CV death borderline', c='key')],
            [B('FDA REMS restricts access (2010); RECORD readjudication required', c='a2')],
            [B('Readjudication: no increased MI risk vs standard drugs → restrictions removed (2013); REMS eliminated (2015)', c='end')],
        ]),
        [('Design', 'Meta-analysis: trials > 24 weeks with a non-rosiglitazone randomized control and MI/CV death data'), ('Method', 'Fixed-effects model on summary data; no access to patient-level data'),
         ('Result', 'MI OR 1.43 (1.03–1.98; p = 0.03); CV death OR 1.64 (0.98–2.74; p = 0.06)'), ('FDA 2010', 'REMS restricting access; comprehensive readjudication of RECORD required'),
         ('FDA 2013/2015', 'Data did not show increased MI risk vs metformin and sulfonylurea; restrictions removed (2013); REMS eliminated (2015)')],
        forest('Rosiglitazone meta-analysis (2007)', [('Myocardial infarction', '', 1.43, 1.03, 1.98, 2), ('Death from CV causes', '', 1.64, 0.98, 2.74, 2)], left='Lower with rosiglitazone', right='Higher with rosiglitazone', lo=0.5, hi=3.0, ticks=[0.5, 1.0, 2.0, 3.0], axlab='Odds ratio (log scale)'),
        col('The authors noted their study was limited by lack of access to original source data that would have enabled time-to-event analysis.'),
        [('Signal vs proof.', 'A summary-level meta-analysis of small trials not designed for CV outcomes can raise, but not settle, a safety question.'),
         ('Actions can reverse.', 'Better evidence (an adjudicated outcome trial) led FDA to remove restrictions; the episode also led to the 2008 CVOT guidance (Vol. 10).')],
        ('few events, no patient-level data.', 'Rare events across heterogeneous trials make estimates fragile.'),
        levers('the rosiglitazone story', 'Meta-analysis as a signal.', [['Data', 'Summary level', 'Patient level', 'Faster, weaker.'], ['Model', 'Fixed effects', 'Random effects', 'Sensitivity to choice.'], ['Follow-up', 'Outcome trial readjudication', 'None', 'Resolution.']]),
        proscons(['Raised an important question.', 'Prompted CVOT era.', 'Transparent methods.'], ['Summary data only.', 'Few events.', 'Later not confirmed.']),
        ['Nissen SE, Wolski K. Effect of rosiglitazone on the risk of myocardial infarction and death from cardiovascular causes. N Engl J Med 2007;356:2457–71. doi:10.1056/NEJMoa072761', 'FDA Drug Safety Communications on rosiglitazone (2010; 25 November 2013; 16 December 2015).'])

    c2 = chapter('approve', 2, 'Harm found in a long-term trial for another indication · Placebo-controlled',
        'APPROVe · A polyp-prevention trial that revealed CV harm',
        'Bresalier RS, Sandler RS, Quan H, et al. N Engl J Med 2005;352:1092–102' + S('10.1056/NEJMoa050493', 15713943) + '; FDA, 30 Sep 2004',
        [('Randomized', '2586', '1287 rofecoxib, 1299 placebo'), ('Thrombotic events', '1.50 vs 0.78', 'per 100 patient-years'), ('Relative risk', '1.92', '1.19–3.11'),
         ('Separation', 'After 18 months', ''), ('Action', 'Withdrawn', 'by Merck, 30 Sep 2004')],
        schem('APPROVe', [
            [B('History of colorectal adenomas')],
            [B('Rofecoxib 25 mg daily', c='a1'), B('Placebo', c='a2')],
            [B('3 years; adjudicated thrombotic CV events (blinded external committee)', c='key')],
            [B('Original aim: prevent recurrent polyps', c='end')],
        ]),
        [('Design', 'Long-term, multicentre, randomized, placebo-controlled, double-blind'), ('Original question', 'Effect of 3 years of rofecoxib on recurrent adenomas'),
         ('Safety result', '46 vs 26 confirmed thrombotic events; RR 1.92 (1.19–3.11)'), ('Timing', 'Increased risk apparent after 18 months; HF/oedema separated at about 5 months (HR 4.61)'), ('Mortality', 'Overall and CV mortality similar')],
        forest('APPROVe: rofecoxib vs placebo', [('Confirmed thrombotic events', '1.50 vs 0.78 /100 PY', 1.92, 1.19, 3.11, 2), ('HF, pulmonary oedema or cardiac failure', 'non-adjudicated', 4.61, 1.50, 18.83, 2)],
            left='Lower with rofecoxib', right='Higher with rofecoxib', lo=0.5, hi=20, ticks=[0.5, 1, 2, 5, 10, 20], axlab='Relative risk / hazard ratio (log scale)'),
        col('Excess driven mainly by myocardial infarction and ischaemic cerebrovascular events.'),
        [('Why long placebo-controlled trials matter.', 'Only a long trial with placebo and adjudicated events could show a delayed (after 18 months) increase in risk.'),
         ('Unplanned safety discovery.', 'The trial was designed for an efficacy question in another indication, yet answered a safety one.')],
        ('timing.', 'Early-period similarity (first 18 months) shows why short trials can miss delayed harm.'),
        levers('APPROVe', 'Safety discovered in a long trial.', [['Duration', '3 years', 'Months', 'Delayed harm visible.'], ['Control', 'Placebo', 'Active', 'Clean signal.'], ['Adjudication', 'Blinded external', 'Investigator', 'Credible.']]),
        proscons(['Randomized evidence of harm.', 'Adjudicated events.', 'Clear timing.'], ['Not designed for CV safety.', 'One dose.', 'Population-specific.']),
        ['Bresalier RS, Sandler RS, Quan H, et al. Cardiovascular events associated with rofecoxib in a colorectal adenoma chemoprevention trial. N Engl J Med 2005;352:1092–102. doi:10.1056/NEJMoa050493', 'FDA. Questions and answers on Vioxx withdrawal, 30 September 2004.'])

    tl_scout = gantt('SCOUT: lead-in then randomized treatment (years)', [
        ('Single-blind lead-in', 'all on sibutramine', 0, 0.115, 3, '6 weeks; 10,744'),
        ('Randomization', '9804', 0.115, 0.115, 2, 'double-blind'),
        ('Randomized treatment', 'mean 3.4 years', 0.115, 3.5, 1, 'sibutramine vs placebo')],
        0, 3.8, [(0, '0'), (1, '1'), (2, '2'), (3, '3')],
        note='From the abstract. The lead-in selected participants who tolerated sibutramine before randomization.', label_w=230)
    c3 = chapter('scout', 3, 'Required outcome trial · Lead-in · Harm confirmed · Withdrawal',
        'SCOUT · Sibutramine in a high-risk population',
        'James WPT, Caterson ID, Coutinho W, et al. N Engl J Med 2010;363:905–17 · NCT00234832' + S('10.1056/NEJMoa1003114', 20818901) + '; FDA DSC 8 Oct 2010',
        [('Lead-in', '10,744', '6 weeks on sibutramine'), ('Randomized', '9804', '4906 vs 4898'), ('Primary', '11.4% vs 10.0%', 'HR 1.16 (1.03–1.31)'),
         ('Non-fatal MI', 'HR 1.28', '1.04–1.57'), ('Non-fatal stroke', 'HR 1.36', '1.04–1.77')],
        schem('SCOUT', [
            [B('Age ≥ 55, overweight/obese, CVD and/or T2D')],
            [B('6-week single-blind lead-in: all receive sibutramine + weight management', c='a3')],
            [B('Sibutramine', c='a1'), B('Placebo', c='a2')],
            [B('Primary: non-fatal MI, non-fatal stroke, resuscitated arrest or CV death', c='end')],
        ]),
        [('Design', 'Randomized, double-blind after a single-blind active lead-in'), ('Population', 'High CV risk, including pre-existing CVD (a population in which the drug was contraindicated)'),
         ('Result', 'Primary HR 1.16 (1.03–1.31); MI HR 1.28; stroke HR 1.36; CV and all-cause death not increased'), ('Weight', 'Lead-in −2.6 kg; further −1.7 kg with sibutramine'), ('Regulatory', 'FDA DSC 8 Oct 2010: Abbott agreed to withdraw sibutramine from the US market')],
        forest('SCOUT: sibutramine vs placebo', [('Primary outcome', '11.4% vs 10.0%', 1.16, 1.03, 1.31, 2), ('Non-fatal MI', '4.1% vs 3.2%', 1.28, 1.04, 1.57, 2), ('Non-fatal stroke', '2.6% vs 1.9%', 1.36, 1.04, 1.77, 2)],
            left='Lower with sibutramine', right='Higher with sibutramine', lo=0.7, hi=2.0, ticks=[0.8, 1.0, 1.25, 1.5, 2.0]),
        col('Mean blood pressure fell in both groups, more with placebo (difference 1.2/1.4 mm Hg).'),
        [('Why a high-risk population.', 'It maximized events, but included patients in whom the label already advised against use.'),
         ('Why the lead-in matters.', 'Only tolerant participants were randomized, so the trial tests continued use, not initiation.')],
        ('generalizability.', 'Results apply most directly to high-risk patients; the agency nonetheless judged the benefit–risk unfavourable overall.'),
        levers('SCOUT', 'Required outcome trial.', [['Population', 'High risk', 'Label population', 'Events vs relevance.'], ['Lead-in', 'Active, single-blind', 'None', 'Enriches tolerant.'], ['Duration', '3.4 years', 'Shorter', 'Outcomes visible.']]),
        proscons(['Randomized harm evidence.', 'Large.', 'Clear regulatory consequence.'], ['High-risk population.', 'Enriched by lead-in.', 'Small weight benefit.']),
        ['James WPT, Caterson ID, Coutinho W, et al. Effect of sibutramine on cardiovascular outcomes in overweight and obese subjects. N Engl J Med 2010;363:905–17. doi:10.1056/NEJMoa1003114', 'FDA Drug Safety Communication, 8 October 2010 (sibutramine).'], timeline=tl_scout)

    c4 = chapter('natalizumab', 4, 'Pooled post-marketing data · Risk stratification · REMS',
        'Natalizumab PML · Turning a rare harm into a stratified risk',
        'Bloomgren G, Richman S, Hotermans C, et al. N Engl J Med 2012;366:1870–80' + S('10.1056/NEJMoa1107829', 22591293) + '; Tysabri label (TOUCH REMS)',
        [('Patients', '99,571', 'treated, to 29 Feb 2012'), ('PML cases', '212', '2.1 per 1000'), ('JCV antibody-negative', '≤ 0.09', 'per 1000'),
         ('Highest-risk group', '11.1', 'per 1000 (8.3–14.5)'), ('Pre-PML samples', '54/54', 'JCV antibody-positive')],
        schem('Three risk factors', [
            [B('Post-marketing sources + clinical studies + Swedish registry')],
            [B('Anti-JCV antibodies', c='key'), B('Prior immunosuppressants', c='key'), B('Treatment duration 25–48 months', c='key')],
            [B('Stratified PML incidence → patient selection and monitoring (REMS)', c='end')],
        ]),
        [('Design', 'Pooled analysis of post-marketing data, clinical studies and an independent registry'), ('Testing', 'Anti-JCV antibody status in 5896 MS patients and 54 who later developed PML'),
         ('Overall', '212 PML cases among 99,571 treated (2.1 per 1000)'), ('Stratified', 'JCV-negative ≤ 0.09/1000; JCV-positive + prior immunosuppressant + 25–48 months 11.1/1000'), ('Use', 'Risk stratification underpins prescribing under the TOUCH REMS')],
        bars('PML incidence by risk profile (per 1000 patients)', [(None, [('Anti-JCV antibody negative', 0.09, 1, None, '≤ 0.09'), ('All treated', 2.1, 3, None, ''), ('JCV+, prior IS, 25–48 months', 11.1, 2, None, '8.3–14.5')])], xmax=12, unit='', step=2),
        col('All 54 patients with pre-diagnosis samples were anti-JCV antibody positive.'),
        [('Why pooling.', 'PML is rare; only very large exposure from post-marketing use yields enough cases to estimate risk by subgroup.'),
         ('Why stratification is useful.', 'It allows continued use with low risk for many patients rather than withdrawal for all.')],
        ('observational and sponsor-led.', 'Exposure counts and case ascertainment rely on post-marketing reporting.'),
        levers('the PML analysis', 'Post-marketing risk stratification.', [['Data', 'Pooled post-marketing', 'Trials', 'Enough cases.'], ['Biomarker', 'JCV antibodies', 'None', 'Selects patients.'], ['Action', 'REMS', 'Withdrawal', 'Preserves access.']]),
        proscons(['Actionable risk tiers.', 'Very large exposure.', 'Biomarker-guided.'], ['Observational.', 'Reporting dependence.', 'Sponsor analysis.']),
        ['Bloomgren G, Richman S, Hotermans C, et al. Risk of natalizumab-associated progressive multifocal leukoencephalopathy. N Engl J Med 2012;366:1870–80. doi:10.1056/NEJMoa1107829'])

    c5 = chapter('peer', 5, 'Registry cohort vs population rates · Boxed-warning follow-up · Children',
        'PEER · Checking a boxed warning in children',
        'Margolis DJ, Abuabara K, Hoffstad OJ, et al. JAMA Dermatol 2015;151:594–9' + S('10.1001/jamadermatol.2014.4305', 25692459) + '; FDA, 19 Jan 2006',
        [('Children', '7457', 'Pediatric Eczema Elective Registry'), ('Person-years', '26,792', 'to May 2014'), ('Malignancies', '5', '2 leukaemia, 1 osteosarcoma, 2 lymphoma'),
         ('SIR', '1.2', '0.5–2.8'), ('Skin cancers', '0', '')],
        schem('PEER', [
            [B('Children with AD who used pimecrolimus')],
            [B('Long-term registry follow-up', c='a1')],
            [B('Observed malignancies vs expected (SEER)', c='key')],
            [B('Primary: SIR for all malignancies', c='end')],
        ]),
        [('Context', 'Boxed warning on topical calcineurin inhibitors (FDA, January 2006) based on mechanism and spontaneous reports'), ('Design', 'Longitudinal cohort in a nationwide registry'),
         ('Comparator', 'Age-standardized SEER population rates'), ('Result', 'SIR 1.2 (0.5–2.8); lymphoma 2.9 (0.7–11.7); leukaemia 2.0 (0.5–8.2); none significant'), ('Exposure', 'Mean 793 g pimecrolimus')],
        forest('PEER: standardized incidence ratios', [('All malignancies', '5 cases', 1.2, 0.5, 2.8, 1), ('Lymphoma', '2 cases', 2.9, 0.7, 11.7, 3), ('Leukaemia', '2 cases', 2.0, 0.5, 8.2, 3)],
            left='Lower than expected', right='Higher than expected', lo=0.3, hi=15, ticks=[0.5, 1, 2, 5, 10], axlab='SIR (log scale)'),
        col('No skin cancers were reported.'),
        [('Why a registry.', 'Malignancy in children is rare and delayed; only long follow-up of thousands of children can estimate it.'),
         ('Why SEER.', 'An external population rate provides the expected count when no randomized control exists.')],
        ('wide intervals.', 'With 5 cases, an increase cannot be excluded for specific cancers.'),
        levers('PEER', 'Registry vs population.', [['Comparator', 'SEER rates', 'Internal control', 'Feasible.'], ['Follow-up', 'Years', 'Months', 'Delayed outcomes.'], ['Endpoint', 'All malignancy', 'Lymphoma only', 'Power.']]),
        proscons(['Large exposure.', 'Long follow-up.', 'Reassuring.'], ['External comparator.', 'Few events.', 'Wide CIs for subtypes.']),
        ['Margolis DJ, Abuabara K, Hoffstad OJ, et al. Association between malignancy and topical use of pimecrolimus. JAMA Dermatol 2015;151:594–9. doi:10.1001/jamadermatol.2014.4305', 'FDA. Boxed warning for topical calcineurin inhibitors, 19 January 2006.'])

    c6 = chapter('taste', 6, 'Registry-based randomized trial · Pragmatic · Open-label',
        'TASTE · Randomizing inside a national registry',
        'Fröbert O, Lagerqvist B, Olivecrona GK, et al. N Engl J Med 2013;369:1587–97 · NCT01093404' + S('10.1056/NEJMoa1308789', 23991656),
        [('Randomized', '7244', 'STEMI undergoing PCI'), ('30-day death', '2.8% vs 3.0%', 'HR 0.94 (0.72–1.22)'), ('Lost to follow-up', '0', 'national registries'),
         ('Reinfarction', '0.5% vs 0.9%', 'HR 0.61'), ('Stent thrombosis', '0.2% vs 0.5%', 'HR 0.47')],
        schem('TASTE', [
            [B('STEMI patients in the Swedish SCAAR registry')],
            [B('Thrombus aspiration + PCI', c='a1'), B('PCI only', c='a2')],
            [B('End points collected through national registries', c='key')],
            [B('Primary: all-cause mortality at 30 days', c='end')],
        ]),
        [('Design', 'Multicentre, prospective, randomized, controlled, open-label, registry-based'), ('Platform', 'SCAAR registry for enrolment; national registries for outcomes'),
         ('Result', '103/3621 vs 110/3623; HR 0.94 (0.72–1.22); p = 0.63'), ('Secondary', 'Reinfarction HR 0.61 (0.34–1.07); stent thrombosis HR 0.47 (0.20–1.02)'), ('Completeness', 'No patients lost to follow-up')],
        forest('TASTE: thrombus aspiration vs PCI only', [('Death at 30 days', '2.8% vs 3.0%', 0.94, 0.72, 1.22, 1), ('Reinfarction hospitalization', '0.5% vs 0.9%', 0.61, 0.34, 1.07, 1), ('Stent thrombosis', '0.2% vs 0.5%', 0.47, 0.20, 1.02, 1)],
            left='Favours aspiration', right='Favours PCI only', lo=0.15, hi=1.6, ticks=[0.2, 0.5, 1.0, 1.5]),
        col('No difference in stroke or neurological complications at discharge (p = 0.87).'),
        [('Why registry-based randomization.', 'It combines randomization with registry efficiency: low cost, broad inclusion, complete follow-up.'),
         ('Post-marketing relevance.', 'Registry RCTs can test established treatments and devices in routine practice.')],
        ('registry endpoints.', 'Only outcomes captured by registries can be measured; adjudication is limited.'),
        levers('TASTE', 'Registry-based RCT.', [['Data', 'Registries', 'CRFs', 'Cost and completeness.'], ['Blinding', 'Open', 'Blinded', 'Objective endpoint.'], ['Population', 'All-comers', 'Selected', 'Generalizable.']]),
        proscons(['Large and cheap.', 'Complete follow-up.', 'Generalizable.'], ['Limited endpoints.', 'Open-label.', 'Needs mature registries.']),
        ['Fröbert O, Lagerqvist B, Olivecrona GK, et al. Thrombus aspiration during ST-segment elevation myocardial infarction. N Engl J Med 2013;369:1587–97. doi:10.1056/NEJMoa1308789'])

    foc = QA_CSS + infocus('infocus', 'Post-marketing evidence', 'Post-marketing evidence: finding what approval trials miss',
        'Post-marketing evidence detects rare, delayed and population-specific harms and tests treatments in practice. Tools range from meta-analyses and pooled pharmacovigilance to registries and registry-based randomized trials; regulatory responses range from labels and REMS to withdrawal, and can be reversed.',
        ('Patterns in this volume', ['Pattern', 'Example', 'Action'],
         [['Meta-analysis signal', 'Rosiglitazone', 'REMS (2010), lifted (2013)'], ['Harm in long-term trial', 'APPROVe', 'Withdrawal (2004)'], ['Outcome trial', 'SCOUT', 'Withdrawal (2010)'],
          ['Pooled risk stratification', 'Natalizumab', 'REMS with JCV testing'], ['Registry vs population', 'PEER', 'Reassurance'], ['Registry RCT', 'TASTE', 'Practice change']]),
        ('Key ideas', [('Rule of three.', 'n ≈ 3/p to see one case.'), ('SIR.', 'Observed/expected.'), ('Stratify.', 'Preserve access.'), ('Reverse.', 'Better data can lift actions.')]),
        ('Worked example (calculator defaults)', ['1 in 1000 event: 2995 patients for a 95% chance of ≥ 1 case. O = 5, E = 4.17: SIR 1.20 (Byar 95% CI 0.39–2.80).']),
        [('Rosiglitazone', 'MI OR 1.43.'), ('APPROVe', 'RR 1.92.'), ('SCOUT', 'HR 1.16.'), ('Natalizumab', '0.09 to 11.1 per 1000.'), ('PEER', 'SIR 1.2.'), ('TASTE', 'HR 0.94.')],
        ['Finds rare harms', 'Real-world populations', 'Can reassure'], ['Weaker designs', 'Confounding', 'Reporting bias'],
        [('Signal.', 'Then confirm.'), ('Outcome trials.', 'Strongest.'), ('Registries.', 'Need expected rates.'), ('Risk tools.', 'REMS, testing.'), ('Re-evaluate.', 'Lift when warranted.')],
        [('Why did APPROVe find harm?', 'Long placebo-controlled exposure; risk after 18 months.'), ('What weakened the rosiglitazone meta-analysis?', 'Summary data, few events.'),
         ('What did SCOUT’s lead-in do?', 'Randomized only tolerant patients.'), ('How is PML risk stratified?', 'JCV antibodies, prior immunosuppressants, duration.'), ('What makes TASTE efficient?', 'Registry enrolment and outcomes.')],
        ['FDA. REMS framework.', 'EMA. Good pharmacovigilance practices (GVP).', 'Bloomgren G, et al. N Engl J Med 2012;366:1870–80.'])

    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Six post-marketing designs side by side</h2><div style="margin-top:16px"></div>'
    comp += table(['', 'Rosiglitazone', 'APPROVe', 'SCOUT', 'Natalizumab', 'PEER', 'TASTE'], [
        ['Design', 'Meta-analysis', 'RCT (other indication)', 'Outcome RCT', 'Pooled observational', 'Registry cohort', 'Registry RCT'], ['n', '42 trials', '2586', '9804', '99,571 treated', '7457', '7244'],
        ['Comparator', 'Trial controls', 'Placebo', 'Placebo', 'Strata', 'SEER', 'PCI only'], ['Finding', 'MI signal', 'CV harm', 'CV harm', 'Risk tiers', 'No excess', 'No benefit']])
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'Rosiglitazone', 'APPROVe', 'SCOUT', 'Natalizumab', 'PEER', 'TASTE'], [
        ['Randomized (yes)', '!Pooled RCTs', 'Yes', 'Yes', '!No', '!No', 'Yes'], ['Data (patient level)', '!Summary', 'Patient', 'Patient', 'Patient', 'Patient', '!Registry'],
        ['Action (label)', '!REMS → lifted', '!Withdrawal', '!Withdrawal', '!REMS', 'Reassurance', 'Practice']])
    comp += '<h3>Choosing a post-marketing design · a short guide</h3>' + steplist([('Many small trials exist?', 'Meta-analysis as a signal (Chapter 1).'), ('Delayed harm possible?', 'Long placebo-controlled follow-up (Chapters 2–3).'),
        ('Rare harm with risk factors?', 'Pooled data and stratification (Chapter 4).'), ('Long-term rare outcome in children?', 'Registry vs population rates (Chapter 5).'), ('Practice question with a registry?', 'Registry-based RCT (Chapter 6).')]) + '</section>\n'

    body = primer + '</section>\n' + foc + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The studies</p></div>\n' + c1 + c2 + c3 + c4 + c5 + c6 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'What approval misses'), ('calculator', 'TOOL', 'Calculator', 'Rare events and SIR'), ('infocus', 'IN FOCUS', 'Post-marketing', 'Six patterns'),
           ('rosiglitazone', 'CHAPTER 1', 'Rosiglitazone', 'Meta-analysis'), ('approve', 'CHAPTER 2', 'APPROVe', 'Long trial'), ('scout', 'CHAPTER 3', 'SCOUT', 'Outcome trial'),
           ('natalizumab', 'CHAPTER 4', 'Natalizumab PML', 'Risk stratification'), ('peer', 'CHAPTER 5', 'PEER', 'Registry cohort'), ('taste', 'CHAPTER 6', 'TASTE', 'Registry RCT'), ('compare', 'PART THREE', 'Across the volume', 'Variability and a guide')]
    return page(15, 'Post-marketing evidence', 'VOLUME 15 OF 16 · PHASE IV', 'Post-Marketing Evidence',
                'Six ways evidence keeps arriving after approval: a meta-analysis signal, harm in a long trial, a required outcome trial, pooled risk stratification, a registry cohort and a registry-based randomized trial.',
                [('s1', 'Benefit / reassurance'), ('s3', 'Neutral / other'), ('s2', 'Harm signal')], toc, body, tool_js, ready)
