import sys; sys.path.insert(0, './lib'); sys.path.insert(0, './vols')
from tmd import *
from infocus import section as _infocus
from simon import cached

def build(ready):
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>Stopping early when a drug is not working</h2><div style="margin-top:16px"></div>' + col(
        'Simon\'s two-stage design is the standard single-arm Phase II screen. It tests whether a drug\'s response rate p exceeds an uninteresting rate p<sub>0</sub> (what standard care or no treatment achieves) against a hoped-for rate p<sub>1</sub>. Type I error α is the chance of calling an inactive drug active; type II error β is the chance of missing an active one.',
        'Enrolment runs in two stages. <b>Stage 1:</b> treat n<sub>1</sub> patients; if r<sub>1</sub> or fewer respond, stop for futility. <b>Stage 2:</b> otherwise treat n<sub>2</sub> more; the drug is declared worth further study if more than r responses occur among all n = n<sub>1</sub> + n<sub>2</sub>. Simon (1989) searched all combinations of (r<sub>1</sub>, n<sub>1</sub>, r, n) meeting α and β and proposed two choices: the <b>optimal</b> design, which minimizes the expected sample size if the drug is inactive (EN<sub>0</sub>), and the <b>minimax</b> design, which minimizes the maximum sample size n.',
        'The design is ethical as much as statistical: when a drug does not work, most trials stop after stage 1, so few patients receive an ineffective treatment. That matters most in rare cancers, where patients are scarce. ERIVANCE, the third trial in this volume, uses the single-stage version of the same exact binomial test.')
    primer += schem('The Simon two-stage structure', [
        [B('Single-arm population', 'response rate p; H₀: p ≤ p₀ vs H₁: p ≥ p₁', c='a1')],
        [B('Stage 1: treat n₁ patients', 'count responses x₁', c='key')],
        [B('x₁ ≤ r₁', 'stop for futility', c='a2'), B('x₁ > r₁', 'continue to stage 2', c='a3')],
        [B('Stage 2: treat n₂ more', 'total n = n₁ + n₂; count all responses x', c='key')],
        [B('x ≤ r', 'drug not worth pursuing', c='a2'), B('x > r', 'promising: move to a randomized trial', c='a3')],
    ])
    primer += '<h3>Find the optimal and minimax designs</h3>' + col('The tool performs the same exhaustive search Simon did. Enter p<sub>0</sub>, p<sub>1</sub>, α and power; it returns both designs with their operating characteristics, plus the single-stage design for comparison.')
    primer += '''
  <form class="calc tool" id="t5" onsubmit="return false" aria-label="Simon two-stage calculator">
    <div><label for="t5-p0">Uninteresting response rate p₀</label><input id="t5-p0" type="number" min="0.01" max="0.9" step="0.01" value="0.10"></div>
    <div><label for="t5-p1">Target response rate p₁</label><input id="t5-p1" type="number" min="0.02" max="0.95" step="0.01" value="0.30"></div>
    <div><label for="t5-a">α (one-sided)</label><select id="t5-a"><option value="0.05" selected>0.05</option><option value="0.1">0.10</option><option value="0.025">0.025</option></select></div>
    <div><label for="t5-pw">Power</label><select id="t5-pw"><option value="0.8" selected>80%</option><option value="0.9">90%</option></select></div>
    <div><label for="t5-nx">Search up to n =</label><select id="t5-nx"><option value="60">60</option><option value="90" selected>90</option><option value="120">120 (slower)</option></select></div>
    <div class="out full" id="t5-o" aria-live="polite"></div>
    <details class="steps full" open><summary>Design details</summary><div class="scroll" id="t5-tab"></div></details>
  </form>
  <p class="fnote">Exhaustive search over n ≤ the limit: for each (n, n₁, r₁) the smallest r satisfying α is found and power checked. EN₀ = n₁ + (1 − PET₀)·n₂, where PET₀ = P(x₁ ≤ r₁ | p₀) is the probability of early termination when the drug is inactive. The search is recomputed when you change an input; larger limits take a few seconds.</p>'''
    primer += '<h3>Designing a single-arm Phase II, step by step</h3>' + steplist([
        ('Set p₀ from real data.', 'Use the response rate of current standard care in the same population, not a round number. An optimistic p₀ makes a mediocre drug look active.'),
        ('Set p₁ as the smallest clinically worthwhile rate.', 'The gap p₁ − p₀ drives sample size: 10→30% needs ~25–29 patients, 20→40% needs ~33–43.'),
        ('Choose optimal or minimax.', 'Optimal if you expect many drugs to fail (it spends fewest patients on inactive drugs). Minimax if maximum enrolment is the binding constraint (rare disease, limited drug supply).'),
        ('Define response and who assesses it.', 'Use RECIST or disease-specific criteria with central review where feasible; ERIVANCE shows how subjective endpoints undermine single-arm trials.'),
        ('Pause accrual at the end of stage 1?', 'Strictly yes; in practice many trials keep enrolling while stage-1 responses are confirmed. Pre-specify how over-enrolment is handled.'),
        ('Plan the next step.', 'A positive Simon trial justifies a randomized trial (sunitinib, everolimus) or, for dramatic effects in diseases with no option, an approval (vismodegib).'),
    ])
    tool_js = r'''
  (function(){ if(!$('t5')) return;
    function pmfArr(n,p){ var a=[]; for(var k=0;k<=n;k++) a.push(dbinom(k,n,p)); return a; }
    function sfArr(n,p){ var pm=pmfArr(n,p), s=new Array(n+2).fill(0); for(var k=n;k>=0;k--) s[k]=(s[k+1]||0)+pm[k]; return s; } // s[k]=P(X>=k)
    var cache={};
    function sf(n,p){ var key=n+'|'+p; if(!cache[key]) cache[key]=sfArr(n,p); return cache[key]; }
    function pm(n,p){ var key='m'+n+'|'+p; if(!cache[key]) cache[key]=pmfArr(n,p); return cache[key]; }
    function search(p0,p1,a,b,nmax){ var opt=null,mm=null;
      for(var n=2;n<=nmax;n++){
        for(var n1=1;n1<n;n1++){ var n2=n-n1, m0=pm(n1,p0), m1=pm(n1,p1), S0=sf(n2,p0), S1=sf(n2,p1), c0=0;
          var r=0;
          function alpha(r1,r){ var al=0; for(var x=r1+1;x<=n1;x++){ var need=r-x+1; al+=m0[x]*(need<=0?1:(need>n2?0:S0[need])); } return al; }
          for(var r1=0;r1<n1;r1++){ c0+=m0[r1]; if(r<r1) r=r1;
            while(r-1>=r1 && alpha(r1,r-1)<=a) r--;
            while(r<n && alpha(r1,r)>a) r++;
            if(r>=n) continue;
            var pw=0, al2=0; for(var x2=r1+1;x2<=n1;x2++){ var nd=r-x2+1; pw+=m1[x2]*(nd<=0?1:(nd>n2?0:S1[nd])); al2+=m0[x2]*(nd<=0?1:(nd>n2?0:S0[nd])); }
            if(pw>=1-b){ var en0=n1+(1-c0)*n2, d=[r1,n1,r,n,en0,c0,al2,pw];
              if(!opt||en0<opt[4]-1e-9) opt=d; if(!mm||n<mm[3]||(n===mm[3]&&en0<mm[4])) mm=d; }
          } }
        if(mm&&n>mm[3]+30) break; }
      return [opt,mm]; }
    function single(p0,p1,a,b){ for(var n=2;n<400;n++){ var S0=sf(n,p0),S1=sf(n,p1); for(var r=0;r<=n;r++){ if(S0[r+1]<=a){ if(S1[r+1]>=1-b) return [r,n,S0[r+1],S1[r+1]]; break; } } } return null; }
    var timer=null;
    function run(){ clearTimeout(timer); $('t5-o').innerHTML='<p>Searching…</p>'; timer=setTimeout(go,30); }
    function go(){
      var p0=num('t5-p0'), p1=num('t5-p1'), a=num('t5-a'), b=1-num('t5-pw'), nx=parseInt($('t5-nx').value,10), o=$('t5-o');
      if(!(p0>0&&p1>p0&&p1<1)){ o.innerHTML='<p>Need 0 < p₀ < p₁ < 1.</p>'; $('t5-tab').innerHTML=''; return; }
      var res=search(p0,p1,a,b,nx), s=single(p0,p1,a,b), opt=res[0], mm=res[1];
      if(!opt){ o.innerHTML='<p>No design found with n ≤ '+nx+'. Raise the limit or widen p₁ − p₀.</p>'; $('t5-tab').innerHTML=''; return; }
      function lab(d){ return d[0]+'/'+d[1]+' → '+d[2]+'/'+d[3]; }
      o.innerHTML='<div><b>'+lab(opt)+'</b><span>optimal: r₁/n₁ → r/n</span></div><div><b>'+f(opt[4],1)+'</b><span>optimal EN₀</span></div><div><b>'+lab(mm)+'</b><span>minimax: r₁/n₁ → r/n</span></div><div><b>'+f(mm[4],1)+'</b><span>minimax EN₀</span></div>'+(s?'<div><b>'+s[0]+'/'+s[1]+'</b><span>single-stage: reject if > '+s[0]+' of '+s[1]+'</span></div>':'');
      var h='<table class="ttab"><thead><tr><th>Design</th><th>Stage 1: stop if ≤ r₁ of n₁</th><th>Overall: positive if > r of n</th><th>PET₀</th><th>EN₀</th><th>Actual α</th><th>Power</th></tr></thead><tbody>';
      [['Optimal',opt],['Minimax',mm]].forEach(function(q){ var d=q[1]; h+='<tr><td>'+q[0]+'</td><td>'+d[0]+' of '+d[1]+'</td><td>'+d[2]+' of '+d[3]+'</td><td>'+pct(d[5])+'</td><td>'+f(d[4],1)+'</td><td>'+pct(d[6])+'</td><td>'+pct(d[7])+'</td></tr>'; });
      if(s) h+='<tr><td>Single stage</td><td>—</td><td>'+s[0]+' of '+s[1]+'</td><td>0%</td><td>'+s[1]+'</td><td>'+pct(s[2])+'</td><td>'+pct(s[3])+'</td></tr>';
      $('t5-tab').innerHTML=h+'</tbody></table>';
    }
    $('t5').addEventListener('change', run); $('t5').addEventListener('input', run); go();
  })();
'''
    # ---------------- ch13 sunitinib
    c13 = chapter('sunitinib-net', 13, 'Phase II · Single-arm · Two histology cohorts',
        'Sunitinib in advanced neuroendocrine tumours · Two cohorts, two answers',
        'Kulke MH, Lenz HJ, Meropol NJ, et al. J Clin Oncol 2008;26:3403–10 · Phase III: Raymond E, et al. N Engl J Med 2011;364:501–13',
        [('Treated', '107', '66 pNET · 41 carcinoid'), ('pNET ORR', '16.7%', '11 of 66'), ('Carcinoid ORR', '2.4%', '1 of 41'),
         ('pNET TTP', '7.7 mo', '1-yr survival 81%'), ('Phase III', 'HR 0.42', 'PFS 11.4 vs 5.5 mo')],
        schem('Sunitinib NET Phase II: patient flow and decision points', [
            [B('Advanced well-differentiated neuroendocrine tumours', 'progressive; no effective cytotoxic option')],
            [B('Sunitinib 50 mg/day, 4 weeks on / 2 off', c='a1')],
            [B('Pancreatic NET cohort (n = 66)', 'own response threshold', c='a3'), B('Carcinoid cohort (n = 41)', 'own response threshold', c='a3')],
            [B('ORR 16.7%, SD 68%', 'TTP 7.7 mo', c='key'), B('ORR 2.4%, SD 83%', 'TTP 10.2 mo', c='a2')],
            [B('Randomized Phase III in pNET', 'sunitinib vs placebo (n = 171)', c='end'), B('Not pursued as monotherapy', c='a2')],
        ]),
        [('Indication', 'Advanced, well-differentiated pancreatic neuroendocrine tumours and carcinoid tumours'),
         ('Phase / design', 'Phase II, open-label, single-arm, two independent histology cohorts with response-based screening'),
         ('Sample size', '109 enrolled; 107 treated (66 pancreatic NET, 41 carcinoid)'),
         ('Intervention', 'Sunitinib 50 mg/day orally, 4 weeks on, 2 weeks off'),
         ('Primary endpoint', 'Objective response rate (RECIST)'),
         ('Secondary endpoints', 'Time to progression, survival, safety'),
         ('Outcome', 'Activity in pancreatic NET (ORR 16.7%); minimal in carcinoid (2.4%); pNET signal confirmed by Phase III and FDA approval (2011)')],
        orr_plot('Objective response by histology cohort', [('Pancreatic NET', '', 11, 66, 1), ('Carcinoid', '', 1, 41, 2)],
                 note='Each cohort was evaluated on its own. Response, not stable disease, was the screen, because stable disease is common in indolent NETs regardless of treatment.')
        + km('What the signal predicted: Phase III PFS in pancreatic NET (modeled)', 24, [
            dict(name='Sunitinib', slot=1, median=11.4, endlab='median 11.4 mo'), dict(name='Placebo', slot=2, median=5.5, endlab='median 5.5 mo')],
            note='Anchors: median PFS 11.4 vs 5.5 months, HR 0.42 (Raymond 2011, n = 171; stopped early). Objective response in the Phase III was 9.3% vs 0%. Exponential fits.'),
        col('Toxicities were those expected of a VEGFR/PDGFR inhibitor: fatigue, diarrhoea, nausea, hand–foot syndrome, hypertension and cytopenias, generally manageable with the 4-on/2-off schedule or dose reduction. The later Phase III used continuous 37.5 mg/day dosing, which became the approved schedule in pNET.'),
        [('Why a single-arm screen fit.', 'Pancreatic NETs and carcinoids are rare, there was no effective systemic comparator to randomize against at the time, and the goal was a disciplined go/no-go before committing to a Phase III. A response threshold with early stopping protects patients if the drug is inactive.'),
         ('Why two cohorts.', 'Pancreatic and midgut (carcinoid) NETs differ in biology and natural history. Running them as separate cohorts with separate rules prevented a strong pNET signal from being diluted by inactive carcinoids, and vice versa.')],
        ('natural history.', 'In single-arm trials of indolent tumours, stable disease and time to progression cannot be separated from natural history. Only the randomized Phase III could show that sunitinib changed the course of pNET.'),
        levers('the sunitinib NET trial', 'The choices that determined what this single-arm trial could conclude:', [
            ['Cohorts', 'Two histologies, separately evaluated', 'One pooled NET cohort', 'Found pNET activity that pooling would have diluted.'],
            ['Endpoint', 'Objective response', 'PFS or disease control', 'Response is interpretable without a control; stable disease is not.'],
            ['Schedule', '50 mg/day, 4 on / 2 off', 'Continuous 37.5 mg/day', 'Standard at the time; Phase III switched to continuous dosing.'],
            ['Design', 'Single-arm screen', 'Randomized Phase II vs placebo', 'Smaller and faster; needed Phase III to prove benefit.'],
            ['Population', 'Progressive disease', 'Any advanced NET', 'Enriched for patients in whom stable disease means something.'],
        ]),
        proscons(['Efficient screen in a rare disease.', 'Separate cohorts gave histology-specific answers.', 'Objective endpoint interpretable without control.', 'Correctly predicted Phase III success in pNET.'],
                 ['Modest ORR (17%) is a weak absolute signal.', 'No control for an indolent disease.', 'TTP uninterpretable without randomization.', 'Schedule later changed.']),
        ['Kulke MH, Lenz HJ, Meropol NJ, et al. Activity of sunitinib in patients with advanced neuroendocrine tumors. J Clin Oncol 2008;26:3403–10.',
         'Raymond E, Dahan L, Raoul JL, et al. Sunitinib malate for the treatment of pancreatic neuroendocrine tumors. N Engl J Med 2011;364:501–13.',
         'Simon R. Optimal two-stage designs for phase II clinical trials. Control Clin Trials 1989;10:1–10.'])

    # ---------------- ch14 everolimus
    c14 = chapter('everolimus-net', 14, 'Phase II · Single-arm · Stratified by histology and dose',
        'Everolimus plus octreotide LAR · The lead-in to RADIANT',
        'Yao JC, Phan AT, Chang DZ, et al. J Clin Oncol 2008;26:4311–8 · RADIANT-3: Yao JC, et al. N Engl J Med 2011;364:514–23',
        [('Patients', '60', '30 carcinoid · 30 islet cell'), ('Doses', '5 · 10', 'mg/day, + octreotide LAR'), ('ORR', '20%', 'intention to treat'),
         ('Median PFS', '60 wk', '≈ 14 months'), ('3-yr survival', '78%', '1-yr 83%, 2-yr 81%')],
        schem('Everolimus + octreotide Phase II: patient flow and decision points', [
            [B('Advanced low- to intermediate-grade NET', 'single centre (MD Anderson)')],
            [B('Carcinoid (n = 30)', c='a3'), B('Islet cell / pancreatic NET (n = 30)', c='a3')],
            [B('Everolimus 5 mg/day (n = 30)', '+ octreotide LAR 30 mg q28d', c='a1'), B('Everolimus 10 mg/day (n = 30)', '+ octreotide LAR 30 mg q28d', c='a1')],
            [B('ORR 20% (ITT) · SD 70% · PD 8%', 'median PFS 60 weeks', c='key')],
            [B('RADIANT-2 (carcinoid) · RADIANT-3 (pNET) · RADIANT-4 (lung/GI)', c='end')],
        ]),
        [('Indication', 'Advanced low- to intermediate-grade neuroendocrine tumours (carcinoid and islet cell)'),
         ('Phase / design', 'Phase II, single-arm, stratified by histology; two everolimus dose groups; response-based screening'),
         ('Sample size', '60 patients (30 carcinoid, 30 islet cell; 30 at each dose)'),
         ('Intervention', 'Everolimus 5 or 10 mg/day orally + octreotide LAR 30 mg every 28 days'),
         ('Primary endpoint', 'Objective response rate'),
         ('Secondary endpoints', 'PFS, overall survival, safety, biomarkers'),
         ('Outcome', 'ORR 20% (ITT); PFS 60 weeks; justified the RADIANT Phase III programme')],
        bars('Best response (per protocol)', [(None, [('Partial response', 22, 1, None, '13 patients'), ('Stable disease', 70, 3, None, '42 patients'), ('Progressive disease', 8, 2, None, '5 patients')])],
             note='Intention-to-treat ORR was 20%. A 70% stable-disease rate is typical of indolent NETs and cannot be attributed to treatment without a control arm.')
        + forest('What the signal predicted: Phase III PFS hazard ratios in the RADIANT programme', [
            ('RADIANT-3: pancreatic NET', 'everolimus vs placebo (n = 410)', 0.35, 0.27, 0.45, 1),
            ('RADIANT-2: carcinoid', 'everolimus + octreotide vs placebo + octreotide (n = 429)', 0.77, 0.59, 1.00, 3),
            ('RADIANT-4: lung/GI NET', 'everolimus vs placebo (n = 302)', 0.48, 0.35, 0.67, 1)],
            left='Favours everolimus', right='Favours control', lo=0.2, hi=1.5, ticks=[0.25, 0.5, 1],
            note='RADIANT-3 (PFS 11.0 vs 4.6 mo) and RADIANT-4 (11.0 vs 3.9 mo) were clearly positive. RADIANT-2 (16.4 vs 11.3 mo) narrowly missed its pre-specified significance threshold, partly because of imbalances and central-review discordance, so the carcinoid indication with octreotide was not approved.'),
        bars('Most common adverse events of everolimus (RADIANT-3, any grade)', [(None, [('Stomatitis', 64, 2, None, 'vs 17% placebo'), ('Rash', 49, 2, None, ''), ('Diarrhoea', 34, 2, None, ''), ('Fatigue', 31, 2, None, '')])],
             note='Drug-related events, mostly grade 1–2 (Yao 2011). Grade 3–4 events more frequent than placebo were anaemia (6% vs 0%) and hyperglycaemia (5% vs 2%). In the Phase II lead-in, grade 3/4 toxicities in ≥ 10% were hypophosphataemia, fatigue and diarrhoea (11% each). Mouth ulcers are the hallmark mTOR-inhibitor toxicity.'),
        [('Why a single-arm screen fit.', 'mTOR inhibition was untested in NETs, which are rare and heterogeneous. Stratifying by histology and testing two doses let a small trial concentrate later development on the combinations most likely to work.'),
         ('Why the Phase III programme split by histology.', 'The Phase II hinted that activity differed between carcinoid and islet-cell tumours. RADIANT-3 (pNET) and RADIANT-2/-4 (non-pancreatic) were run separately, and their different outcomes confirmed that the split mattered.')],
        ('stable disease.', 'With 70% stable disease and no control, the trial could not separate drug effect from the slow natural history of low-grade NETs. Only RADIANT-3 and -4 could.'),
        levers('the everolimus NET trial', 'Two strata and two doses in 60 patients: more questions than a single Simon design normally carries.', [
            ['Strata', 'Carcinoid and islet cell', 'One NET population', 'Histology-specific signals guided separate Phase IIIs.'],
            ['Dose', '5 vs 10 mg/day', 'Single dose', 'Informed the choice of 10 mg for Phase III.'],
            ['Backbone', 'Octreotide LAR in all', 'Everolimus alone', 'Mirrors practice; confounds attribution of effect.'],
            ['Endpoint', 'ORR', 'PFS', 'Interpretable single-arm screen; weak for cytostatic drugs.'],
            ['Setting', 'Single centre', 'Multicentre', 'Consistent assessment; limited generalizability.'],
        ]),
        proscons(['Small trial, two strata, two doses: efficient learning.', 'Clear go decision for a large programme.', 'Separate Phase IIIs by histology followed from the data.', 'Long survival follow-up (3 years).'],
                 ['Response is a weak endpoint for a cytostatic drug.', 'Octreotide in all patients muddies attribution.', 'Stable disease uninterpretable.', 'RADIANT-2 showed that a Phase II signal does not guarantee Phase III success.']),
        ['Yao JC, Phan AT, Chang DZ, et al. Efficacy of RAD001 (everolimus) and octreotide LAR in advanced low- to intermediate-grade neuroendocrine tumors. J Clin Oncol 2008;26:4311–8.',
         'Yao JC, Shah MH, Ito T, et al. Everolimus for advanced pancreatic neuroendocrine tumors. N Engl J Med 2011;364:514–23.',
         'Pavel ME, Hainsworth JD, Baudin E, et al. Everolimus plus octreotide LAR for advanced neuroendocrine tumours associated with carcinoid syndrome (RADIANT-2). Lancet 2011;378:2005–12.',
         'Yao JC, Fazio N, Singh S, et al. Everolimus for the treatment of advanced, non-functional neuroendocrine tumours of the lung or gastrointestinal tract (RADIANT-4). Lancet 2016;387:968–77.'])

    # ---------------- ch15 ERIVANCE
    c15 = chapter('erivance', 15, 'Phase II · Single-arm · Single-stage exact test · Registration',
        'ERIVANCE BCC · Vismodegib, approved on a single-arm trial',
        'Sekulic A, Migden MR, Oro AE, et al. N Engl J Med 2012;366:2171–9 · NCT00833417',
        [('Cohorts', '2', 'metastatic · locally advanced'), ('Metastatic ORR', '30%', '10 of 33 (H₀ 10%)'), ('Locally adv. ORR', '43%', '27 of 63 (H₀ 20%)'),
         ('Complete response', '21%', '13 of 63 laBCC'), ('Approval', '2012', 'FDA, on this trial')],
        schem('ERIVANCE BCC: patient flow and decision points', [
            [B('Advanced basal cell carcinoma', 'not suitable for surgery or radiotherapy', 'central pathology review')],
            [B('Vismodegib 150 mg orally once daily', c='a1')],
            [B('Metastatic BCC (n = 33)', 'H₀: ORR ≤ 10% vs > 10%', c='a3'), B('Locally advanced BCC (n = 63 evaluable)', 'H₀: ORR ≤ 20% vs > 20%', c='a3')],
            [B('Independent review ORR 30%', 'P = 0.001', c='key'), B('Independent review ORR 43% (21% CR)', 'P < 0.001', c='key')],
            [B('FDA approval 2012', 'first Hedgehog-pathway inhibitor', c='end')],
        ]),
        [('Indication', 'Metastatic or locally advanced basal cell carcinoma inappropriate for surgery or radiotherapy'),
         ('Phase / design', 'Pivotal Phase II, single-arm, two cohorts, one-sided exact binomial tests (single stage)'),
         ('Sample size', '104 enrolled: 33 metastatic, 71 locally advanced (63 evaluable after central review)'),
         ('Intervention', 'Vismodegib 150 mg orally daily'),
         ('Primary endpoint', 'ORR by independent review; null rates 10% (metastatic) and 20% (locally advanced)'),
         ('Secondary endpoints', 'Investigator ORR, duration of response, PFS, OS, safety'),
         ('Outcome', 'Both hypotheses met; median response duration 7.6 months; FDA approval January 2012')],
        orr_plot('Objective response by independent review vs the null rates', [('Metastatic BCC', 'H₀ = 10%', 10, 33, 1), ('Locally advanced BCC', 'H₀ = 20%', 27, 63, 1), ('Locally advanced: complete response', '', 13, 63, 3)],
                 note='In both cohorts the lower 95% bound sits above the null rate (10% and 20%), which is what the one-sided exact tests established. Median duration of response was 7.6 months in both cohorts at the primary analysis; in the final analysis it was 14.8 (metastatic) and 26.2 months (locally advanced).'),
        bars('Most common adverse events, any grade (final analysis, n = 104)', [(None, [('Muscle spasms', 71.2, 2, None, ''), ('Alopecia', 66.3, 2, None, ''), ('Dysgeusia (taste loss)', 55.8, 2, None, ''), ('Weight decreased', 51.9, 2, None, ''), ('Fatigue', 43.3, 2, None, '')])],
             note='Final ERIVANCE analysis, 39 months after accrual (Sekulic 2017); grade ≥ 3 AEs in 55.8%. The primary report listed the same five events as those in > 30% of patients, with serious AEs in 25% and seven deaths from AEs. Class effects of Hedgehog inhibition. They are rarely severe but persistent, and they drive discontinuation in long-term use, which became the main practical limit of the drug.'),
        [('Why a single-arm registration trial fit.', 'Advanced BCC unsuitable for surgery or radiotherapy is rare, disfiguring and life-threatening, with essentially no spontaneous regression and no effective systemic therapy. A placebo-controlled trial would have been impractical and arguably unethical after a strong Phase I signal.'),
         ('Why two null rates.', 'Metastatic and locally advanced disease differ in prognosis and in how response is measured. Setting a lower bar (10%) for metastatic disease and a higher one (20%) for locally advanced disease matched each cohort\'s clinical context.')],
        ('endpoint subjectivity.', 'Locally advanced response used a composite of visible tumour size, ulceration and imaging, and investigator-assessed response (45% metastatic, 60% locally advanced) ran well above independent review (30% and 43%). Single-arm trials without blinded comparison are particularly exposed to how response is defined and judged.'),
        levers('ERIVANCE', 'ERIVANCE uses the single-stage cousin of Simon\'s design at registration scale. Its levers were about thresholds and assessment.', [
            ['Stages', 'Single stage, fixed n', 'Simon two-stage', 'No futility stop; reasonable given strong Phase I data.'],
            ['Null rates', '10% (metastatic), 20% (locally advanced)', 'One common threshold', 'Each cohort judged against its own context.'],
            ['Assessment', 'Independent review committee', 'Investigator only', 'Credible primary analysis; revealed discordance.'],
            ['Response definition (laBCC)', 'Composite: size, ulceration, imaging', 'RECIST only', 'Captures clinical benefit; subjective.'],
            ['Pathology', 'Central review of eligibility', 'Local diagnosis', 'Removed 8 ineligible patients; cleaner population.'],
        ]),
        proscons(['Fast route to approval in a rare disease with no option.', 'Objective null rates pre-specified per cohort.', 'Independent review as primary.', 'Clear evidence of activity (21% complete responses).'],
                 ['No control; durability and survival benefit uncertain.', 'Subjective composite response in laBCC.', 'Chronic tolerability limits long-term use.', 'Small metastatic cohort (33).']),
        ['Sekulic A, Migden MR, Oro AE, et al. Efficacy and safety of vismodegib in advanced basal-cell carcinoma. N Engl J Med 2012;366:2171–9.',
         'Sekulic A, Migden MR, Basset-Seguin N, et al. Long-term safety and efficacy of vismodegib in patients with advanced basal cell carcinoma: final update of the pivotal ERIVANCE BCC study. BMC Cancer 2017;17:332.',
         'Von Hoff DD, LoRusso PM, Rudin CM, et al. Inhibition of the hedgehog pathway in advanced basal-cell carcinoma. N Engl J Med 2009;361:1164–72.'])

    # ---------------- compare
    cfg = [(0.05, 0.25), (0.10, 0.30), (0.20, 0.40), (0.30, 0.50)]
    grp = []; rows = []
    for p0, p1 in cfg:
        c = cached(p0, p1, 0.05, 0.2); o, m, s = c['opt'], c['mm'], c['single']
        grp.append((f'p₀ {int(p0*100)}% → p₁ {int(p1*100)}%', [
            ('Single stage, n', s[1], 2, None, f'reject if > {s[0]} of {s[1]}'),
            ('Minimax, EN₀', round(m[4], 1), 3, None, f'{m[0]}/{m[1]} → {m[2]}/{m[3]}; max n {m[3]}'),
            ('Optimal, EN₀', round(o[4], 1), 1, None, f'{o[0]}/{o[1]} → {o[2]}/{o[3]}; max n {o[3]}')]))
        rows.append([f'{int(p0*100)}% → {int(p1*100)}%', f'{s[0]}/{s[1]}', f'{m[0]}/{m[1]} → {m[2]}/{m[3]}', f'{m[4]:.1f}', f'{o[0]}/{o[1]} → {o[2]}/{o[3]}', f'{o[4]:.1f}', f'{100*o[5]:.0f}%'])
    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Three single-arm screens, three different next steps</h2><div style="margin-top:16px"></div>' + col(
        'All three trials used single-arm, response-threshold logic in rare tumours. The outcomes diverged: sunitinib\'s modest pNET signal was confirmed by a randomized Phase III; everolimus led to a programme that succeeded in two of three Phase IIIs; vismodegib\'s large effect in a disease with no alternative was approved on the single-arm data alone.')
    comp += '<h3>At a glance</h3>' + table(['', 'Sunitinib NET', 'Everolimus + octreotide', 'Vismodegib (ERIVANCE)'], [
        ['Disease', 'pNET and carcinoid', 'Carcinoid and islet cell NET', 'Advanced basal cell carcinoma'],
        ['Design', 'Two cohorts, response screen', 'Two strata × two doses', 'Two cohorts, single-stage exact test'],
        ['N', '107', '60', '96 evaluable (104 enrolled)'],
        ['Key ORR', 'pNET 16.7%; carcinoid 2.4%', '20% (ITT)', '30% metastatic; 43% locally advanced'],
        ['Null rate (H₀)', 'Cohort threshold', 'Cohort threshold', '10% / 20%'],
        ['What came next', 'Phase III vs placebo (HR 0.42) → approval', 'RADIANT-2/-3/-4 → approvals in pNET, lung/GI NET', 'Approval on this trial'],
        ['Main lesson', 'Separate cohorts prevent dilution', 'A Phase II signal is not a Phase III result', 'Large effect + no option can justify single-arm approval'],
    ])
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'Sunitinib', 'Everolimus', 'Vismodegib', 'Why move it', 'What it costs'], [
        ['Stages (two)', 'Default', 'Default', '!Single stage', 'Strong prior signal; registration intent', 'No early futility stop'],
        ['Cohorts (one)', '!Two histologies', '!Two strata, two doses', '!Two disease extents', 'Different biology or prognosis', 'Smaller cohorts, more tests'],
        ['Endpoint (ORR by investigator)', 'Default', 'Default', '!Independent review, composite for laBCC', 'Credibility for approval', 'Discordance exposed'],
        ['Purpose (screen for Phase III)', 'Default', 'Default', '!Registration', 'Rare disease, no comparator', 'Uncontrolled evidence base'],
    ])
    comp += '<h3>Why single-arm screening remains essential</h3>' + col(
        '<b>It filters drugs cheaply.</b> Most Phase II drugs fail. A two-stage design that stops after 10–15 patients when a drug is inactive saves patients and money for the drugs that work.',
        '<b>It is the only option in some diseases.</b> When a disease is rare and has no effective therapy, randomization may be infeasible or unethical; single-arm trials with an objective endpoint and an honest null rate are then the evidence base (ERIVANCE).',
        '<b>It depends on a measurable, unbiased endpoint.</b> Response works because tumours rarely shrink on their own. Stable disease, PFS and survival need a control arm, which is why randomized Phase II designs exist for cytostatic drugs.')
    comp += '<h3>Pros and cons side by side</h3>' + table(['', 'Simon two-stage (screen)', 'Multi-stratum screen', 'Single-stage pivotal'], [
        ['Patients exposed if drug inactive', 'Few (early stop)', 'Few per stratum', 'All n'],
        ['Questions answered', 'One', 'Several (smaller each)', 'One per cohort, definitively'],
        ['Risk', 'Optimistic p₀ inflates false positives', 'Multiplicity across strata', 'Subjective endpoint, no control'],
        ['Next step', 'Randomized trial', 'Randomized trials per stratum', 'Approval or confirmatory trial'],
    ])
    comp += '<h3>Simon designs compared</h3>' + col('The Python version of the primer tool, run at α = 0.05 and 80% power, shows how much the two-stage designs save over a single-stage trial when the drug is inactive.') + bars(
        'Expected sample size when the drug is inactive (EN₀) vs single-stage n', grp, xmax=50, unit='', step=10,
        legend=[('s2', 'Single stage'), ('s3', 'Minimax'), ('s1', 'Optimal')],
        note='Optimal designs cut the expected sample size under H₀ by 25–40% compared with a single-stage trial, at the price of a larger maximum n. Minimax designs keep the maximum n at (or near) the single-stage size while still allowing an early stop.') + dtable(
        ['p₀ → p₁', 'Single stage (r/n)', 'Minimax', 'Minimax EN₀', 'Optimal', 'Optimal EN₀', 'Optimal PET₀'], rows)
    comp += '<h3>Overall impact</h3>' + table(['', 'Sunitinib NET', 'Everolimus + octreotide', 'Vismodegib'], [
        ['On the drug', 'Approved for progressive pNET (2011)', 'Approved for pNET (2011) and lung/GI NET (2016)', 'Approved for advanced BCC (2012)'],
        ['On practice', 'First targeted therapy for pNET', 'mTOR inhibition a NET standard', 'First Hedgehog inhibitor; sonidegib followed'],
        ['On methodology', 'Separate histology cohorts', 'Multi-stratum Phase II feeding parallel Phase IIIs', 'Single-arm approval with cohort-specific null rates'],
        ['Lasting lesson', 'Response screens work when response means something', 'Confirm each stratum separately', 'Define response objectively and review centrally'],
    ])
    comp += '<h3>Choosing a single-arm design · a short guide</h3>' + steplist([
        ('Use response-based single-arm designs only when spontaneous response is rare.', 'Otherwise randomize (Volume 10) or use a randomized Phase II.'),
        ('Ground p₀ in contemporary data for the same population.', 'This is the most common source of false-positive Phase II trials.'),
        ('Choose optimal (many candidate drugs) or minimax (scarce patients).', 'Compute both with the tool.'),
        ('Split biologically different populations into separate cohorts', 'with their own rules, as sunitinib did.'),
        ('If seeking approval, plan independent review and an objective response definition', 'from the start (ERIVANCE).'),
    ]) + '</section>\n'

    _ifh, _ift = _infocus(5)
    body = primer + '</section>\n' + _ifh + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c13 + c14 + c15 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'Two-stage logic and an optimal/minimax design finder'),
           ('infocus', 'IN FOCUS', _ift[0], _ift[1]),
           ('sunitinib-net', 'CHAPTER 13', 'Sunitinib NET', 'pNET vs carcinoid cohorts'),
           ('everolimus-net', 'CHAPTER 14', 'Everolimus + octreotide', 'Lead-in to RADIANT'),
           ('erivance', 'CHAPTER 15', 'ERIVANCE BCC', 'Vismodegib, single-arm approval'),
           ('compare', 'PART THREE', 'Across the volume', 'Variability, design efficiency and impact')]
    return page(5, 'Simon Two-Stage', 'VOLUME 5 OF 13 · SIGNAL FINDING', 'Phase II · Simon Two-Stage and Single-Arm Designs',
                'Single-arm screens that decide which drugs deserve a randomized trial, read through sunitinib and everolimus in neuroendocrine tumours, and vismodegib in basal cell carcinoma, which was approved on single-arm data.',
                [('s1', 'Experimental / responders'), ('s3', 'Second cohort or measure'), ('s2', 'Inactive / control / toxicity')], toc, body, tool_js, ready)
