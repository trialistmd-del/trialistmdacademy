import sys; sys.path.insert(0, './lib')
from tmd import *
from infocus import section as _infocus
from scipy.stats import binom

def n_for_halfwidth(p, hw):
    for n in range(5, 2000):
        x = round(p * n)
        lo, hi = cp(x, n)
        if (hi - lo) / 2 <= hw: return n
    return None

def build(ready):
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>One protocol that keeps growing as the signal appears</h2><div style="margin-top:16px"></div>' + col(
        'A seamless Phase I/II design runs dose escalation and efficacy expansion inside a single protocol. Instead of closing a Phase I and writing a new Phase II, the sponsor adds expansion cohorts by amendment as signals emerge: a new tumour type, a biomarker-defined subgroup, a second dose. The first-in-human trial becomes a platform.',
        'It became the standard route for checkpoint inhibitors and targeted agents, for two reasons. First, these drugs often have no maximum tolerated dose, so escalation ends quickly and the real work is finding where the drug works. Second, biomarker hypotheses (PD-L1 expression, EGFR T790M) can be generated and tested within the same trial. KEYNOTE-001 grew to more than 1,200 patients; regulators approved drugs on single-arm expansion data.',
        'The price is statistical discipline. Expansion cohorts are usually single-arm, often added after seeing data, and their response rates are compared with historical figures. The FDA\'s 2022 guidance on expansion cohorts asks for a pre-specified rationale and sample size for each cohort, an independent safety assessment, and a plan for when a cohort could support registration.')
    primer += schem('The generic seamless escalation–expansion structure', [
        [B('First-in-human escalation', 'all-comers; 3+3, BOIN or accelerated titration', c='a1')],
        [B('Dose for expansion', 'often chosen on PK, PD and activity because no MTD is reached', c='key')],
        [B('Expansion A', 'tumour type 1', c='a3'), B('Expansion B', 'tumour type 2', c='a3'), B('Expansion C', 'biomarker-selected', c='a3'), B('Expansion D', 'second dose', c='note')],
        [B('Each cohort: own sample size, endpoint (usually ORR) and stopping rule', 'cohorts added or closed by amendment', c='end')],
        [B('Accelerated approval or randomized Phase III', c='end')],
    ])
    primer += '<h3>Sizing an expansion cohort</h3>' + col(
        'Every expansion cohort answers one of two questions. <b>Estimation:</b> how precisely do we know the response rate? The exact (Clopper–Pearson) confidence interval answers this, and its width is set by n. <b>Testing:</b> is the response rate above an uninteresting rate p<sub>0</sub> (often the historical rate)? That is a one-sample exact binomial test; the cohort needs enough patients for the lower confidence bound to clear p<sub>0</sub> with high probability when the true rate is p<sub>1</sub>.',
        'The tool does both, and also gives the confidence interval for any observed result, which is the first thing to compute when reading an expansion-cohort paper.')
    primer += '''
  <form class="calc tool" id="t4" onsubmit="return false" aria-label="Expansion cohort planner">
    <p class="cgroup">1 · Read a result: exact 95% CI</p>
    <div><label for="t4-x">Responders (x)</label><input id="t4-x" type="number" min="0" step="1" value="26"></div>
    <div><label for="t4-n">Patients (n)</label><input id="t4-n" type="number" min="1" step="1" value="32"></div>
    <div class="out full" id="t4-o1" aria-live="polite"></div>
    <p class="cgroup">2 · Plan a cohort</p>
    <div><label for="t4-p0">Uninteresting rate p₀</label><input id="t4-p0" type="number" min="0.01" max="0.9" step="0.01" value="0.10"></div>
    <div><label for="t4-p1">Expected rate p₁</label><input id="t4-p1" type="number" min="0.02" max="0.99" step="0.01" value="0.30"></div>
    <div><label for="t4-a">One-sided α</label><select id="t4-a"><option value="0.025" selected>0.025</option><option value="0.05">0.05</option><option value="0.1">0.10</option></select></div>
    <div><label for="t4-pw">Target power</label><select id="t4-pw"><option value="0.8" selected>80%</option><option value="0.9">90%</option></select></div>
    <div><label for="t4-hw">Desired CI half-width (±)</label><input id="t4-hw" type="number" min="0.03" max="0.3" step="0.01" value="0.10"></div>
    <div class="out full" id="t4-o2" aria-live="polite"></div>
    <details class="steps full" open><summary>Power of the exact test by cohort size</summary><div class="scroll" id="t4-tab"></div></details>
  </form>
  <p class="fnote">Exact binomial methods. The test rejects p₀ when responses ≥ r, where r is the smallest count with P(X ≥ r | p₀) ≤ α. Because the binomial is discrete, power does not rise smoothly with n; the table shows the saw-tooth. Precision search uses the Clopper–Pearson interval at the expected rate.</p>'''
    primer += '<h3>Running a seamless protocol, step by step</h3>' + steplist([
        ('Write the master structure first.', 'Escalation, then expansions with a template for each cohort (population, dose, endpoint, sample size, stopping rule), so amendments fill in a pre-approved frame.'),
        ('Choose the expansion dose deliberately.', 'Without an MTD, use exposure–response, receptor occupancy and early activity. Consider randomizing two doses in an expansion (KEYNOTE-001 did; FDA now expects this).'),
        ('Size each cohort for its question.', 'Use the tool: precision for "describe activity", exact-test power for "is it better than p₀?".'),
        ('Embed the biomarker prospectively.', 'Mandatory tissue and central testing (AURA\'s T790M, KEYNOTE-001\'s PD-L1) turn a correlation into a validated selection rule. Split training and validation sets when deriving a cut-off.'),
        ('Use independent review for response.', 'Single-arm ORR is the key endpoint; blinded central review protects it.'),
        ('Plan the confirmatory step early.', 'Accelerated approval requires a confirmatory randomized trial; start it while expansions run (KEYNOTE-010/024, CheckMate 017/057, AURA3).'),
    ])
    tool_js = r'''
  (function(){ if(!$('t4')) return;
    function run(){
      var x=Math.round(num('t4-x')), n=Math.round(num('t4-n')), o1=$('t4-o1');
      if(n>=1&&x>=0&&x<=n){ var c=cp(x,n); o1.innerHTML='<div><b>'+pct(x/n)+'</b><span>observed rate</span></div><div><b>'+pct(c[0])+' – '+pct(c[1])+'</b><span>exact 95% CI</span></div><div><b>±'+pct((c[1]-c[0])/2)+'</b><span>half-width</span></div>'; }
      else o1.innerHTML='<p>Need 0 ≤ x ≤ n.</p>';
      var p0=num('t4-p0'), p1=num('t4-p1'), a=num('t4-a'), pw=num('t4-pw'), hw=num('t4-hw'), o2=$('t4-o2');
      if(!(p0>0&&p1>p0&&p1<1&&hw>0)){ o2.innerHTML='<p>Need 0 < p₀ < p₁ < 1.</p>'; $('t4-tab').innerHTML=''; return; }
      function crit(nn){ for(var r=0;r<=nn;r++){ if(1-pbinom(r-1,nn,p0)<=a) return r; } return nn+1; }
      var nt=null, rt=null, res=[];
      for(var nn=5;nn<=300;nn++){ var r=crit(nn), pw2=1-pbinom(r-1,nn,p1), al=1-pbinom(r-1,nn,p0); res.push([nn,r,al,pw2]); if(nt===null&&pw2>=pw){ nt=nn; rt=r; } }
      var np=null; for(var m=5;m<=1500;m++){ var c2=cp(Math.round(p1*m),m); if((c2[1]-c2[0])/2<=hw){ np=m; break; } }
      o2.innerHTML='<div><b>'+(nt||'> 300')+'</b><span>patients for '+pct(pw,0)+' power (exact test)</span></div>'+(nt?'<div><b>≥ '+rt+'</b><span>responders needed to reject p₀</span></div>':'')+'<div><b>'+(np||'> 1500')+'</b><span>patients for ±'+pct(hw,0)+' precision at p₁</span></div>';
      var h='<table class="ttab"><thead><tr><th>n</th><th>Reject if ≥</th><th>Actual α</th><th>Power at p₁</th></tr></thead><tbody>';
      res.filter(function(q){ return q[0]%5===0 && q[0]<=Math.max(60,(nt||60)+15); }).forEach(function(q){ h+='<tr><td>'+q[0]+'</td><td>'+q[1]+'</td><td>'+pct(q[2])+'</td><td class="'+(q[3]>=pw?'e':'d')+'">'+pct(q[3])+'</td></tr>'; });
      $('t4-tab').innerHTML=h+'</tbody></table>';
    }
    bindTool('t4', run);
  })();
'''
    # ---------------- ch10 KEYNOTE-001
    c10 = chapter('keynote-001', 10, 'Phase I/II · Seamless · Multiple expansions · Biomarker discovery',
        'KEYNOTE-001 · Pembrolizumab, from first-in-human to approval in one protocol',
        'Hamid O, Robert C, Daud A, et al. N Engl J Med 2013;369:134–44 · Garon EB, Rizvi NA, Hui R, et al. N Engl J Med 2015;372:2018–28 · NCT01295827',
        [('Analysed here', '1,150', '655 melanoma + 495 NSCLC; one protocol'), ('Melanoma', '655', 'patients; 5-yr OS 34%'), ('NSCLC', '495', 'patients; ORR 19.4%'),
         ('PD-L1 ≥ 50%', '45.2%', 'ORR (validation set)'), ('MTD', 'none', 'dose chosen on PK and activity')],
        schem('KEYNOTE-001: how the protocol grew', [
            [B('Escalation: advanced solid tumours', '1 · 3 · 10 mg/kg every 2 weeks', 'no MTD identified', c='a1')],
            [B('Melanoma expansions', 'ipilimumab-naïve and -treated', 'randomized doses and schedules', c='a3'), B('NSCLC expansions', 'treatment-naïve and previously treated', 'PD-L1 training and validation sets', c='a3')],
            [B('Melanoma: ORR 38% (first 135)', 'grew to 655 patients', c='key'), B('NSCLC: ORR 19.4% overall', '45.2% with PD-L1 TPS ≥ 50%', c='key')],
            [B('Accelerated approval, melanoma (2014)', c='end'), B('Accelerated approval, PD-L1+ NSCLC with 22C3 test (2015)', c='end')],
        ]),
        [('Indication', 'Advanced solid tumours (escalation); melanoma and NSCLC expansion cohorts'),
         ('Phase / design', 'Phase I, open-label, seamless escalation with multiple amended expansion cohorts'),
         ('Sample size', '655 melanoma (Hamid 2019 analysis); 495 NSCLC (Garon 2015 analysis)'),
         ('Intervention', 'Pembrolizumab 1, 3 or 10 mg/kg every 2 or 3 weeks; 2 mg/kg every 3 weeks became the first label dose'),
         ('Primary endpoints', 'Safety; objective response by central review (RECIST 1.1) in expansion cohorts'),
         ('Biomarker work', 'PD-L1 tumour proportion score (22C3): cut-off of 50% derived in a training set (n = 182) and confirmed in a validation set (n = 313)'),
         ('Outcome', 'First FDA approvals of pembrolizumab in melanoma (2014) and PD-L1-positive NSCLC (2015) with a companion diagnostic')],
        bars('NSCLC: objective response rate, %', [(None, [('PD-L1 TPS ≥ 50% (validation set)', 45.2, 1, None, ''), ('All NSCLC patients (n = 495)', 19.4, 3, None, '')])], xmax=60, step=10,
            note='Published rates (Garon 2015). The TPS ≥ 50% cut-off was chosen in a training set and confirmed in a separate validation set; it defined the population later tested in KEYNOTE-024 (Volume 10).')
        + km('NSCLC: progression-free survival by PD-L1 group (modeled)', 24, [
            dict(name='TPS ≥ 50%', slot=1, median=6.3, endlab='median 6.3 mo'), dict(name='All NSCLC', slot=3, median=3.7, endlab='median 3.7 mo')],
            xlabel='Months since first dose', note='Anchors: median PFS 6.3 months (TPS ≥ 50%) and 3.7 months (all patients), Garon 2015. Exponential fits; immunotherapy curves in reality have a tail that an exponential model understates.')
        + dtable(['Cohort', 'n', 'ORR', 'Other outcomes'], [['Melanoma, first report (2013)', '135', '38% (52% at 10 mg/kg q2w)', 'mostly low-grade drug-related AEs'], ['Melanoma, 5-year analysis', '655', '—', '5-year OS 34%; median OS 23.8 mo'], ['NSCLC, all', '495', '19.4%', 'median PFS 3.7 mo; median OS 12.0 mo'], ['NSCLC, TPS ≥ 50% (validation)', '—', '45.2%', 'median PFS 6.3 mo']]),
        bars('Melanoma, 5-year analysis (n = 655): treatment-related adverse events, %', [(None, [('Any grade', 86, 3, None, ''), ('Grade 3–4', 17, 1, None, ''), ('Led to discontinuation', 7.8, 2, None, '')])], xmax=100, step=20,
             note='Immune-mediated pneumonitis, colitis, hepatitis and endocrinopathies were the events requiring specific management. No MTD was reached across 1–10 mg/kg.'),
        [('Why a seamless design fit.', 'PD-1 blockade had no dose–toxicity ceiling to anchor a conventional Phase I, and activity appeared across tumour types and in a biomarker-defined subgroup. A single, expandable protocol let Merck follow each signal without the year-long delays of opening new trials.'),
         ('Why the biomarker was split into training and validation.', 'Deriving the 50% cut-off in one set and testing it in another is the minimum safeguard when a biomarker threshold is chosen from the data. Without it, the cut-off would be optimistically biased.')],
        ('no concurrent control.', 'Every response rate rests on historical comparison, and the protocol changed so much that the cohorts supporting approval bear little resemblance to the escalation that opened it. Randomized confirmation (KEYNOTE-002, -006, -010, -024) was still required.'),
        levers('KEYNOTE-001', 'KEYNOTE-001 shows how many design decisions a single "Phase I" can contain once it becomes seamless.', [
            ['Dose selection', 'Randomized doses/schedules in expansions (2 vs 10 mg/kg)', 'Single RP2D from escalation', 'Showed a flat dose–response, supporting the lower dose.'],
            ['Cohort addition', 'By protocol amendment as signals emerged', 'Separate Phase II trials', 'Years saved; higher risk of data-driven cohort selection.'],
            ['Biomarker', 'Prospective tissue collection; training/validation split', 'Retrospective analysis only', 'Produced a validated cut-off and companion diagnostic.'],
            ['Endpoint', 'ORR by independent central review', 'Investigator-assessed ORR', 'Credible single-arm evidence for regulators.'],
            ['Size', '> 1,200 patients', 'Several smaller trials', 'Large safety database; one sponsor, one protocol.'],
        ]),
        proscons(['Fastest path from first dose to approval for its class.', 'Generated and validated a predictive biomarker in-trial.', 'Randomized dose comparison inside the expansion.', 'Very large safety database.'],
                 ['No concurrent control; historical comparisons only.', 'Protocol drift makes the trial hard to describe as one study.', 'Data-driven cohort addition risks optimistic bias.', 'Required many randomized trials to confirm benefit.']),
        ['Hamid O, Robert C, Daud A, et al. Safety and tumor responses with lambrolizumab (anti-PD-1) in melanoma. N Engl J Med 2013;369:134–44.',
         'Garon EB, Rizvi NA, Hui R, et al. Pembrolizumab for the treatment of non-small-cell lung cancer. N Engl J Med 2015;372:2018–28.',
         'Hamid O, Robert C, Daud A, et al. Five-year survival outcomes for patients with advanced melanoma treated with pembrolizumab in KEYNOTE-001. Ann Oncol 2019;30:582–8.',
         'US FDA. Expansion cohorts: use in first-in-human clinical trials to expedite development of oncology drugs and biologics. Guidance for industry, 2022.'])

    # ---------------- ch11 CA209-003
    c11 = chapter('ca209-003', 11, 'Phase I/II · Seamless · Multiple histologies · Dose ranging',
        'CA209-003 · Nivolumab across five tumour types',
        'Topalian SL, Hodi FS, Brahmer JR, et al. N Engl J Med 2012;366:2443–54 · Long-term: Topalian SL, et al. JAMA Oncol 2019;5:1411–20 · NCT00730639',
        [('Patients', '296', 'five tumour types'), ('Doses', '0.1–10', 'mg/kg every 2 weeks'), ('ORR', '28 · 27 · 18', '% melanoma · RCC · NSCLC'),
         ('PD-L1+ vs −', '36% vs 0%', 'response, 42 biopsies'), ('5-yr OS', '34 · 28 · 16', '% melanoma · RCC · NSCLC')],
        schem('CA209-003: patient flow and decision points', [
            [B('Heavily pretreated advanced cancers', 'melanoma, NSCLC, RCC, colorectal, prostate (CRPC)')],
            [B('Nivolumab 0.1 → 10 mg/kg IV every 2 weeks', 'dose escalation, then expansion by tumour type', 'no MTD defined', c='a1')],
            [B('Melanoma', 'ORR 28%', c='a3'), B('RCC', 'ORR 27%', c='a3'), B('NSCLC', 'ORR 18%', c='a3'), B('CRC · CRPC', 'ORR 0%', c='a2')],
            [B('Exploratory PD-L1 analysis (42 biopsies)', 'response 9/25 PD-L1+ vs 0/17 PD-L1−', c='key')],
            [B('Pivotal programme prioritized melanoma, NSCLC, RCC', c='end')],
        ]),
        [('Indication', 'Previously treated advanced melanoma, NSCLC, RCC, colorectal cancer and castration-resistant prostate cancer'),
         ('Phase / design', 'Phase I, open-label, dose escalation with tumour-specific expansion cohorts'),
         ('Sample size', '296 patients'),
         ('Intervention', 'Nivolumab 0.1, 0.3, 1, 3 or 10 mg/kg IV every 2 weeks, up to 96 weeks'),
         ('Primary endpoint', 'Safety'),
         ('Secondary endpoints', 'Objective response, duration of response, PK; exploratory PD-L1 expression'),
         ('Outcome', 'Durable responses in melanoma, RCC and NSCLC; none in CRC or CRPC; defined the nivolumab pivotal programme')],
        orr_plot('Objective response by tumour type', [('Melanoma', '', 26, 94, 1), ('Renal cell carcinoma', '', 9, 33, 1), ('NSCLC', '', 14, 76, 1), ('Colorectal', '', 0, 19, 2), ('Prostate (CRPC)', '', 0, 17, 2)],
                 note='Responses were durable: 20 of 31 responders (with ≥ 1 year of follow-up) responded for a year or more.')
        + km('Overall survival by tumour type, long-term follow-up (modeled)', 60, [
            dict(name='Melanoma', slot=1, median=20.3, land=(60, 0.342), endlab='34% at 5 yr'), dict(name='RCC', slot=3, median=22.4, land=(60, 0.277), endlab='28% at 5 yr'), dict(name='NSCLC', slot=2, median=9.9, land=(60, 0.156), endlab='16% at 5 yr')],
            xlabel='Months since first dose', note='Anchors: median OS 20.3, 22.4 and 9.9 months; 5-year OS 34.2%, 27.7% and 15.6% (Topalian 2019). Curves fitted with a cure-fraction model to show the plateau.')
        + orr_plot('Exploratory: response by tumour PD-L1 expression (42 biopsies)', [('PD-L1 positive', '', 9, 25, 1), ('PD-L1 negative', '', 0, 17, 2)],
                   note='P = 0.006. An early, small biomarker signal that later randomized trials only partly confirmed: PD-L1-negative tumours do respond, at lower rates.'),
        bars('Safety signals', [(None, [('Grade 3–4 drug-related AEs', 14, 2, None, ''), ('Deaths from pneumonitis', 1, 2, None, '3 of 296 patients')])], xmax=20, step=5,
             note='The three pneumonitis deaths were the first clear signal of a fatal immune-related lung toxicity and led to earlier recognition and steroid-based management algorithms.'),
        [('Why a seamless, multi-histology design fit.', 'PD-1 blockade had no obvious lead tumour and no toxicity ceiling. Testing five tumour types in one protocol showed which cancers responded and which did not, and that directly shaped the pivotal programme.'),
         ('Why the negative cohorts were as valuable as the positive ones.', 'Zero responses in colorectal and prostate cancer (in unselected patients) saved years of futile development and pointed later work toward MSI-high colorectal cancer, where checkpoint inhibitors do work.')],
        ('descriptive comparisons.', 'Cohorts were neither randomized nor powered, so cross-tumour comparisons are descriptive, and the striking PD-L1 association came from 42 biopsies. Prospective biomarker studies only partly confirmed it.'),
        levers('CA209-003', 'CA209-003 was more exploratory than KEYNOTE-001: it surveyed tumour types rather than pursuing one biomarker.', [
            ['Tumour types', 'Five in parallel', 'One lead indication', 'Found responsive and refractory cancers in one trial.'],
            ['Dose', 'Five levels, 0.1–10 mg/kg', 'Escalation then one dose', 'Flat dose–response; 3 mg/kg chosen for pivotal trials.'],
            ['Biomarker', 'Exploratory, 42 biopsies', 'Mandatory tissue in all', 'Early hypothesis; too small to validate.'],
            ['Follow-up', 'Extended to 5+ years', 'Stop at primary analysis', 'Documented durable plateaus (34% 5-year OS in melanoma).'],
            ['Primary endpoint', 'Safety', 'ORR', 'Appropriate for Phase I; efficacy read is descriptive.'],
        ]),
        proscons(['Mapped activity across five tumour types at once.', 'Negative cohorts prevented futile programmes.', 'Long follow-up showed the survival tail.', 'Early, honest reporting of fatal pneumonitis.'],
                 ['Small cohorts; wide confidence intervals.', 'No control arm.', 'Biomarker analysis underpowered.', 'Unselected CRC hid the MSI-high signal.']),
        ['Topalian SL, Hodi FS, Brahmer JR, et al. Safety, activity, and immune correlates of anti-PD-1 antibody in cancer. N Engl J Med 2012;366:2443–54.',
         'Topalian SL, Hodi FS, Brahmer JR, et al. Five-year survival and correlates among patients with advanced melanoma, renal cell carcinoma, or non-small cell lung cancer treated with nivolumab. JAMA Oncol 2019;5:1411–20.'])

    # ---------------- ch12 AURA
    c12 = chapter('aura', 12, 'Phase I/II · Seamless · Biomarker-mandated expansion',
        'AURA · Osimertinib in EGFR T790M resistance',
        'Jänne PA, Yang JC-H, Kim D-W, et al. N Engl J Med 2015;372:1689–99 · NCT01802632',
        [('Patients', '253', '31 escalation + 222 expansion'), ('Doses', '20–240', 'mg once daily; no DLT'), ('T790M+', '61%', 'ORR; median PFS 9.6 mo'),
         ('T790M−', '21%', 'ORR; median PFS 2.8 mo'), ('Confirmation', 'AURA3', 'PFS 10.1 vs 4.4 mo vs chemo')],
        schem('AURA: patient flow and decision points', [
            [B('EGFR-mutant NSCLC progressing on an EGFR TKI', 'Asia, Europe, USA')],
            [B('Escalation: 20 · 40 · 80 · 160 · 240 mg QD', '31 patients; no DLT; MTD not reached', c='a1')],
            [B('Mandatory pre-treatment biopsy', 'central EGFR T790M testing', c='key')],
            [B('Expansion cohorts (5)', '222 patients at 20–240 mg; 80 and 160 mg emphasized', c='a3')],
            [B('T790M-positive', 'ORR 61% · PFS 9.6 mo', c='a3'), B('T790M-negative', 'ORR 21% · PFS 2.8 mo', c='a2')],
            [B('Accelerated approval (2015) → AURA2 and AURA3', c='end')],
        ]),
        [('Indication', 'Advanced EGFR-mutant NSCLC with progression on an EGFR tyrosine kinase inhibitor'),
         ('Phase / design', 'Phase I, open-label, seamless escalation and biomarker-defined expansion'),
         ('Sample size', '253 (31 escalation, 222 expansion)'),
         ('Intervention', 'Osimertinib (AZD9291) 20, 40, 80, 160 or 240 mg once daily'),
         ('Primary endpoints', 'Safety; objective response by investigator, confirmed by central review'),
         ('Biomarker', 'Mandatory biopsy after progression; central T790M testing'),
         ('Outcome', 'Overall ORR 51%; T790M-positive ORR 61% vs 21% negative; 80 mg chosen; accelerated approval 2015')],
        orr_plot('Objective response by central T790M status', [('T790M positive', 'centrally confirmed', 78, 127, 1), ('T790M negative', '', 13, 61, 2)],
                 note='Counts reconstructed from the published rates (61% of 127; 21% of 61). The difference is the trial\'s central result: the drug was built to hit T790M, and response tracked T790M.')
        + km('Progression-free survival by T790M status (modeled)', 24, [
            dict(name='T790M positive', slot=1, median=9.6, endlab='median 9.6 mo'), dict(name='T790M negative', slot=2, median=2.8, endlab='median 2.8 mo')],
            xlabel='Months since first dose', note='Anchors: median PFS 9.6 vs 2.8 months (Jänne 2015). Exponential fits.'),
        col('No dose-limiting toxicity occurred from 20 to 240 mg. Diarrhoea and rash, the classic wild-type EGFR toxicities, were the most common adverse events, mostly grade 1, and became more frequent at 160 mg and above. That gradient, together with similar activity at 80 mg, is why 80 mg was chosen: it is a dose set by the therapeutic window, not by a maximum tolerated dose. Interstitial lung disease was uncommon but serious, as with other EGFR inhibitors.'),
        [('Why a seamless, biomarker-mandated design fit.', 'The drug was designed against a resistance mutation that only exists after progression on earlier EGFR inhibitors. Mandating a fresh biopsy and central T790M testing within the expansion turned the mechanistic hypothesis into a direct, prospective comparison of T790M-positive and -negative patients in the same trial.'),
         ('Why the dose came from the window, not the ceiling.', 'With no DLT up to 240 mg, AURA chose the lowest dose with full activity and fewer wild-type EGFR effects. That is the approach FDA\'s Project Optimus now asks for.')],
        ('single-arm evidence and selection.', 'The pivotal estimate came from a non-randomized cohort, and requiring a new biopsy may have selected fitter patients. Benefit needed the randomized AURA3 trial (PFS 10.1 vs 4.4 months and ORR 71% vs 31% against platinum–pemetrexed).'),
        levers('AURA', 'AURA shows the seamless design at its most focused: one biomarker hypothesis, tested prospectively in expansion.', [
            ['Biomarker', 'Mandatory biopsy + central T790M test', 'Archival tissue, local test', 'Clean comparison of positive vs negative; burden on patients.'],
            ['Negative cohort', 'T790M-negative patients enrolled', 'T790M-positive only', 'Showed selectivity (21% vs 61%); informed label restriction.'],
            ['Dose choice', 'Therapeutic window (80 mg)', 'Highest tolerated (240 mg)', 'Fewer rash/diarrhoea events with equal activity.'],
            ['Geography', 'Asia, Europe and USA from the start', 'Single region', 'Faster accrual; broad PK population.'],
            ['Confirmation', 'AURA2 and AURA3 planned in parallel', 'After expansion results', 'Accelerated approval within ~2.5 years of first dose.'],
        ]),
        proscons(['Hypothesis-driven: drug, biomarker and population designed together.', 'Included biomarker-negative patients, proving selectivity.', 'Window-based dose selection.', 'Parallel confirmatory trials shortened development.'],
                 ['Single-arm pivotal data.', 'Repeat-biopsy requirement may select patients.', 'Tissue testing missed some T790M (liquid biopsy later helped).', 'OS benefit needed randomized follow-up.']),
        ['Jänne PA, Yang JC-H, Kim D-W, et al. AZD9291 in EGFR inhibitor-resistant non-small-cell lung cancer. N Engl J Med 2015;372:1689–99.',
         'Mok TS, Wu Y-L, Ahn M-J, et al. Osimertinib or platinum–pemetrexed in EGFR T790M-positive lung cancer. N Engl J Med 2017;376:629–40.'])

    # ---------------- compare
    hw_rows = []
    grp = []
    for p in (0.2, 0.4, 0.6):
        items = []
        for hw in (0.15, 0.10, 0.075):
            n = n_for_halfwidth(p, hw)
            items.append((f'±{int(hw*100) if hw*100 == int(hw*100) else hw*100}% precision', n, 1 if hw == 0.10 else (3 if hw == 0.15 else 2), None, f'true ORR {int(p*100)}%'))
            hw_rows.append([f'{int(p*100)}%', f'±{hw*100:g}%', str(n)])
        grp.append((f'True response rate {int(p*100)}%', items))
    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Three seamless trials, three ways to follow a signal</h2><div style="margin-top:16px"></div>' + col(
        'All three trials started as first-in-human dose escalations, found no maximum tolerated dose, and grew into large expansion programmes that supported accelerated approval. They followed signals differently: KEYNOTE-001 chased a biomarker it discovered along the way, CA209-003 surveyed tumour types, and AURA tested a biomarker it was designed around.')
    comp += '<h3>At a glance</h3>' + table(['', 'KEYNOTE-001', 'CA209-003', 'AURA'], [
        ['Drug', 'Pembrolizumab (anti-PD-1)', 'Nivolumab (anti-PD-1)', 'Osimertinib (EGFR T790M TKI)'],
        ['Total N', '> 1,200', '296', '253'],
        ['MTD', 'Not reached', 'Not reached', 'Not reached'],
        ['How the dose was chosen', 'PK, activity, randomized dose comparison', 'Flat dose–response; 3 mg/kg', 'Therapeutic window (80 mg)'],
        ['Expansion logic', 'Tumour type + emerging biomarker', 'Tumour type survey', 'Pre-specified biomarker ± comparison'],
        ['Biomarker', 'PD-L1 TPS ≥ 50%, discovered and validated in-trial', 'PD-L1, exploratory (42 biopsies)', 'T790M, mandatory central test'],
        ['Key result', 'ORR 45% at TPS ≥ 50% vs 19% overall', 'ORR 28/27/18% in mel/RCC/NSCLC; 0% CRC/CRPC', 'ORR 61% vs 21% by T790M'],
        ['Confirmation', 'KEYNOTE-002, -006, -010, -024', 'CheckMate 017, 057, 066, 025', 'AURA3'],
    ])
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'KEYNOTE-001', 'CA209-003', 'AURA', 'Why move it', 'What it costs'], [
        ['Expansion population (one tumour)', '!Two tumours + biomarker subsets', '!Five tumours', 'One tumour, biomarker-split', 'Find where the drug works', 'Many small, imprecise cohorts'],
        ['Biomarker (none)', '!Discovered + validated', 'Exploratory', '!Mandatory, pre-specified', 'Select patients who benefit', 'Biopsy burden, assay dependence'],
        ['Dose (RP2D from escalation)', '!Randomized doses', 'Default', '!Window-based', 'No MTD to anchor on', 'More patients in expansion'],
        ['Size (≤ 100)', '!> 1,200', '!296', '!253', 'Registration-grade single-arm data', 'Large uncontrolled exposure'],
        ['Control (none)', 'Default', 'Default', 'Default', '—', 'All rely on historical comparison'],
    ])
    comp += '<h3>Why the field needs seamless designs</h3>' + col(
        '<b>For drugs without a toxicity ceiling, escalation is the short part.</b> The useful questions (which tumours, which patients, which dose) only appear once escalation ends. Running them in the same protocol avoids months of start-up per question.',
        '<b>Biomarkers are discovered as much as tested.</b> PD-L1 in NSCLC was refined inside KEYNOTE-001; T790M was confirmed inside AURA. A seamless protocol with mandatory tissue makes that possible.',
        '<b>They demand discipline.</b> Each expansion is a mini-trial and should be sized and justified as one. FDA\'s 2022 guidance formalizes this, and the tool in Part one shows how quickly precision costs patients.')
    comp += '<h3>Pros and cons side by side</h3>' + table(['', 'Biomarker discovery (KEYNOTE-001)', 'Tumour survey (CA209-003)', 'Biomarker-mandated (AURA)'], [
        ['Best for', 'Drugs with broad activity and a candidate biomarker', 'New mechanism, no lead tumour', 'Drug designed for a defined alteration'],
        ['Speed to approval', 'Very fast (≈ 3 years)', 'Informed a pivotal programme', 'Very fast (≈ 2.5 years)'],
        ['Risk of bias', 'Data-driven cut-off (mitigated by validation set)', 'Small cohorts, multiple comparisons', 'Biopsy-selected population'],
        ['Main limitation', 'Protocol sprawl', 'Underpowered biomarker work', 'Single-arm pivotal estimate'],
        ['What confirmation was needed', 'Randomized trials in each indication', 'Randomized trials in each indication', 'AURA3'],
    ])
    comp += '<h3>What precision costs in an expansion cohort</h3>' + col('Using the primer tool, the cohort size needed for a given precision of the response rate (exact 95% CI half-width) grows steeply as precision tightens, and is largest when the true rate is near 50%.') + bars(
        'Patients needed per expansion cohort for a given CI half-width', grp, xmax=max(r[1] for g in grp for r in g[1]) * 1.1 // 50 * 50 + 50, unit='', step=50,
        legend=[('s3', '±15%'), ('s1', '±10%'), ('s2', '±7.5%')],
        note='Exact Clopper–Pearson intervals. The vemurafenib extension in Volume 2 (32 patients) gives roughly ±15%; AURA\'s 127 T790M-positive patients give roughly ±9%; KEYNOTE-001\'s 495 NSCLC patients give about ±4%.') + dtable(['True ORR', 'Half-width', 'Patients'], hw_rows)
    comp += '<h3>Overall impact</h3>' + table(['', 'KEYNOTE-001', 'CA209-003', 'AURA'], [
        ['On the drug', 'Approvals in melanoma and NSCLC; foundation of the pembrolizumab franchise', 'Defined the nivolumab pivotal programme', 'Accelerated then full approval; later first-line and adjuvant use'],
        ['On regulation', 'Single-arm expansion data + companion diagnostic accepted for approval', 'Highlighted immune-related pneumonitis', 'Model of a biomarker-mandated seamless programme'],
        ['On trial design', 'Prompted FDA guidance on expansion cohorts (2022)', 'Template for multi-histology IO Phase I', 'Window-based dosing; precursor to Project Optimus'],
        ['Lasting lesson', 'Validate any cut-off you derive', 'Negative cohorts matter', 'Design the drug, biomarker and trial together'],
    ])
    comp += '<h3>Choosing a seamless strategy · a short guide</h3>' + steplist([
        ('If the drug targets a defined alteration,', 'mandate the biomarker and include a biomarker-negative cohort to prove selectivity (AURA).'),
        ('If activity may be broad,', 'survey several tumour types with small cohorts and a futility rule, then expand only the promising ones (CA209-003).'),
        ('If a biomarker emerges from the data,', 'derive the cut-off in a training set and confirm it in an independent validation set (KEYNOTE-001).'),
        ('Compare doses in the expansion,', 'ideally randomized, when no MTD is reached.'),
        ('Size every cohort with the tool and pre-specify its decision rule.', 'Otherwise the expansion is a case series.'),
    ]) + '</section>\n'

    _ifh, _ift = _infocus(4)
    body = primer + '</section>\n' + _ifh + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c10 + c11 + c12 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'Seamless protocols and an expansion-cohort planner'),
           ('infocus', 'IN FOCUS', _ift[0], _ift[1]),
           ('keynote-001', 'CHAPTER 10', 'KEYNOTE-001', 'Pembrolizumab, melanoma and NSCLC'),
           ('ca209-003', 'CHAPTER 11', 'CA209-003', 'Nivolumab, five tumour types'),
           ('aura', 'CHAPTER 12', 'AURA', 'Osimertinib, EGFR T790M'),
           ('compare', 'PART THREE', 'Across the volume', 'Variability, precision economics and impact')]
    return page(4, 'Seamless I/II', 'VOLUME 4 OF 13 · DOSE FINDING TO SIGNAL', 'Phase I/II · Seamless Escalation–Expansion',
                'First-in-human trials that grew into registration programmes, read through KEYNOTE-001, CA209-003 and AURA: a biomarker discovered along the way, a survey of tumour types, and a biomarker built into the design.',
                [('s1', 'Experimental / biomarker-positive'), ('s3', 'Overall or second cohort'), ('s2', 'Biomarker-negative / non-responsive')], toc, body, tool_js, ready)
