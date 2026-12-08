import sys; sys.path.insert(0, './lib'); sys.path.insert(0, './vols')
from tmd import *
from infocus import section as _infocus
from sim33 import oc33

def build(ready):
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>The oldest dose-finding rule, and why it is still everywhere</h2><div style="margin-top:16px"></div>' + col(
        'The 3+3 design finds a maximum tolerated dose (MTD) with a fixed algorithm and no statistical model. Patients are treated in cohorts of three at pre-set dose levels. Each cohort is watched for dose-limiting toxicities (DLTs), defined in advance and usually counted only in cycle 1.',
        'The rules fit on a card. <b>0 of 3</b> with a DLT: escalate. <b>1 of 3</b>: add three more at the same dose; if that gives <b>1 of 6</b>, escalate. <b>2 or more</b> DLTs (of 3 or of 6): this dose is too toxic, and the MTD is the next lower dose, which must have been tested in six patients with at most one DLT. The recommended Phase 2 dose (RP2D) is usually the MTD, sometimes adjusted for later or cumulative toxicity.',
        'Its appeal is transparency: anyone can audit a decision, and regulators have decades of familiarity with it. Its weaknesses are well documented. It ignores information from earlier cohorts, treats many patients at doses far below the active range, and identifies a dose with a DLT rate somewhere around 15–30% rather than estimating a target rate with known precision.')
    primer += schem('The 3+3 decision algorithm at each dose level', [
        [B('Treat 3 patients at dose level k', 'observe DLTs during cycle 1', c='key')],
        [B('0 of 3 DLT', 'escalate to k + 1', c='a3'), B('1 of 3 DLT', 'treat 3 more at k', c='note'), B('≥ 2 of 3 DLT', 'stop: k exceeds the MTD', c='a2')],
        [B('1 of 6 DLT', 'escalate to k + 1', c='a3'), B('≥ 2 of 6 DLT', 'stop: k exceeds the MTD', c='a2')],
        [B('MTD = highest level with ≤ 1 of 6 DLT', 'expand the level below to 6 if it had only 3', c='end')],
    ])
    primer += '<h3>Where the starting dose comes from</h3>' + col(
        'The first cohort is dosed well below any expected toxicity. For cytotoxics the classic choice was one-tenth of the dose lethal to 10% of mice (LD<sub>10</sub>), checked against a second species. For most new drugs the FDA\'s 2005 guidance converts the animal no-observed-adverse-effect level (NOAEL) to a human-equivalent dose (HED) by body-surface-area scaling, then divides by a safety factor of at least 10. Escalation then follows a pre-set ladder, classically "modified Fibonacci": steps of about +100%, +67%, +50%, +40%, then +33%.',
        'The tool below does both parts of the planning: the maximum recommended starting dose, and a simulation of how a 3+3 escalation behaves when you specify the true DLT probability at each level.')
    primer += '''
  <form class="calc tool" id="t2" onsubmit="return false" aria-label="3+3 planner">
    <p class="cgroup">1 · Starting dose (FDA 2005, body-surface-area scaling)</p>
    <div><label for="t2-sp">Most sensitive species</label><select id="t2-sp"><option value="3">Mouse (Km 3)</option><option value="6" selected>Rat (Km 6)</option><option value="12">Monkey (Km 12)</option><option value="20">Dog (Km 20)</option></select></div>
    <div><label for="t2-no">NOAEL (mg/kg)</label><input id="t2-no" type="number" min="0" step="any" value="10"></div>
    <div><label for="t2-sf">Safety factor</label><input id="t2-sf" type="number" min="1" step="1" value="10"></div>
    <div><label for="t2-wt">Body weight (kg)</label><input id="t2-wt" type="number" min="1" step="1" value="60"></div>
    <div class="out full" id="t2-o1" aria-live="polite"></div>
    <p class="cgroup">2 · 3+3 operating characteristics (simulation)</p>
    <div class="full"><label for="t2-p">True DLT probability at each dose level, lowest first (comma-separated)</label><input id="t2-p" type="text" value="0.05, 0.10, 0.20, 0.30, 0.45, 0.60"></div>
    <div><label for="t2-tg">Target DLT rate (defines the "correct" MTD)</label><input id="t2-tg" type="number" min="0.05" max="0.5" step="0.01" value="0.30"></div>
    <div><label for="t2-ns">Simulated trials</label><select id="t2-ns"><option value="5000">5,000</option><option value="20000" selected>20,000</option></select></div>
    <div class="out full" id="t2-o2" aria-live="polite"></div>
    <details class="steps full" open><summary>Per-level results</summary><div class="scroll" id="t2-tab"></div></details>
  </form>
  <p class="fnote">Starting dose: HED (mg/kg) = NOAEL × (animal Km ÷ human Km 37); MRSD = HED ÷ safety factor. Simulation uses the classic 3+3 with de-escalation, requiring six patients at the declared MTD; "correct" means the declared MTD is the highest level whose true DLT rate does not exceed the target. Probability of escalating from one level with true DLT rate p is (1 − p)³ + 3p(1 − p)⁵.</p>'''
    primer += '<h3>Running a 3+3 trial, step by step</h3>' + steplist([
        ('Define the DLT and its window.', 'Typically grade ≥ 3 non-haematological or grade 4 haematological toxicity in cycle 1. A short window is fast but misses cumulative toxicity (docetaxel\'s fluid retention, trastuzumab deruxtecan\'s lung toxicity).'),
        ('Set the starting dose.', 'Use the tool: NOAEL → HED → divide by ≥ 10. For biologics with agonist activity, a MABEL (minimal anticipated biological effect level) approach is safer.'),
        ('Fix the ladder.', 'Modified Fibonacci or fixed percentage steps; accelerated titration (single-patient cohorts at low doses) can shorten the useless lower levels.'),
        ('Apply the rules without improvising.', 'Decisions are made on evaluable patients after the DLT window closes; replacements for non-evaluable patients are pre-specified.'),
        ('Expand at the MTD.', 'Six patients minimum, often a 10–30 patient expansion to refine safety, PK and early activity before naming the RP2D.'),
        ('Check the RP2D against PK and PD.', 'Vemurafenib showed that a toxicity-defined ceiling is meaningless if exposure does not rise with dose. Confirm that higher doses actually raise exposure.'),
    ])
    tool_js = r'''
  (function(){ if(!$('t2')) return;
    function run33(p,u){ var K=p.length,n=[],d=[],i=0,k; for(k=0;k<K;k++){n.push(0);d.push(0);}
      function dl(k,m){ var s=0; for(var j=0;j<m;j++) if(u()<p[k]) s++; return s; }
      for(;;){ var x=dl(i,3); n[i]+=3; d[i]+=x;
        if(x===1){ var y=dl(i,3); n[i]+=3; d[i]+=y; if(d[i]<=1){ if(i===K-1) return [i,n]; i++; continue; } }
        else if(x===0){ if(i===K-1) return [i,n]; i++; continue; }
        var j=i-1; while(j>=0){ if(n[j]<6){ var z=dl(j,3); n[j]+=3; d[j]+=z; } if(d[j]<=1) return [j,n]; j--; } return [-1,n]; } }
    function run(){
      var sp=num('t2-sp'), no=num('t2-no'), sf=num('t2-sf'), wt=num('t2-wt'), o1=$('t2-o1');
      if(no>0&&sf>=1&&wt>0){ var hed=no*sp/37, mrsd=hed/sf;
        o1.innerHTML='<div><b>'+f(hed,3)+'</b><span>HED, mg/kg</span></div><div><b>'+f(mrsd,4)+'</b><span>MRSD, mg/kg</span></div><div><b>'+f(mrsd*wt,2)+' mg</b><span>flat dose at '+wt+' kg</span></div><div><b>'+f(mrsd*37,2)+'</b><span>MRSD, mg/m² (× 37)</span></div>'; }
      else o1.innerHTML='<p>Enter a NOAEL, safety factor ≥ 1 and body weight.</p>';
      var p=$('t2-p').value.split(',').map(function(s){return parseFloat(s);}), tg=num('t2-tg'), ns=parseInt($('t2-ns').value,10), o2=$('t2-o2');
      if(p.length<2||p.some(function(x){return !(x>=0&&x<=1);})){ o2.innerHTML='<p>Enter at least two probabilities between 0 and 1.</p>'; $('t2-tab').innerHTML=''; return; }
      var K=p.length, sel=new Array(K+1).fill(0), nt=new Array(K).fill(0), N=0, u=rng(12345);
      for(var s=0;s<ns;s++){ var r=run33(p,u); sel[r[0]+1]++; for(var k=0;k<K;k++){ nt[k]+=r[1][k]; N+=r[1][k]; } }
      var tru=-1; for(var k2=0;k2<K;k2++) if(p[k2]<=tg+1e-9) tru=k2;
      var pc=tru>=0? sel[tru+1]/ns : sel[0]/ns, below=0, above=0;
      for(var k3=0;k3<K;k3++){ if(k3<tru) below+=nt[k3]; if(k3>tru) above+=nt[k3]; }
      o2.innerHTML='<div><b>'+pct(pc)+'</b><span>chance of picking the correct MTD (level '+(tru+1)+')</span></div><div><b>'+f(N/ns,1)+'</b><span>expected patients</span></div><div><b>'+pct(below/N)+'</b><span>of patients treated below the correct MTD</span></div><div><b>'+pct(above/N)+'</b><span>treated above it</span></div><div><b>'+pct(sel[0]/ns)+'</b><span>trials that find no tolerable dose</span></div>';
      var h='<table class="ttab"><thead><tr><th>Level</th><th>True DLT rate</th><th>P(escalate past level)</th><th>P(selected as MTD)</th><th>Mean patients treated</th></tr></thead><tbody>';
      for(var q=0;q<K;q++){ var pe=Math.pow(1-p[q],3)+3*p[q]*Math.pow(1-p[q],5);
        h+='<tr><td>'+(q+1)+'</td><td'+(q===tru?' class="e"':'')+'>'+f(p[q],2)+'</td><td>'+pct(pe)+'</td><td'+(q===tru?' class="e"':'')+'>'+pct(sel[q+1]/ns)+'</td><td>'+f(nt[q]/ns,2)+'</td></tr>'; }
      $('t2-tab').innerHTML=h+'</tbody></table>';
    }
    bindTool('t2', run);
  })();
'''
    # ---------------- ch4 docetaxel
    c4 = chapter('docetaxel', 4, 'Phase I · 3+3 · Cytotoxic · First in human',
        'Docetaxel · Classic 3+3 escalation for a cytotoxic',
        'Extra JM, Rousseau F, Bruno R, et al. Cancer Res 1993;53:1037–42 · Institut Curie / Rhône-Poulenc Rorer',
        [('Patients', '65', '248 courses'), ('Dose levels', '10', '5 → 115 mg/m²'), ('DLT', 'Neutropenia', 'dose-dependent, reversible'),
         ('Half-life', '13.5 h', 'clearance 21.1 L/h/m²'), ('RP2D', '100', 'mg/m² every 3 weeks')],
        schem('Docetaxel FIH: patient flow and decision points', [
            [B('Advanced solid tumours refractory to standard therapy', 'adequate marrow, liver and renal function')],
            [B('Start 5 mg/m² · 1–2 h IV infusion', 'every 2 or 3 weeks', c='a1')],
            [B('3+3 escalation over 10 dose levels', 'cohorts of 3, expanded to 6 on a single DLT', 'DLT assessed in the first course', c='key')],
            [B('DLT: neutropenia', 'dose-dependent and reversible', c='a2'), B('Beyond 70 mg/m²', 'cumulative skin reactions, alopecia', c='note')],
            [B('RP2D 100 mg/m² every 3 weeks', 'PK in 23 patients; 4 partial responses', c='end')],
        ]),
        [('Indication', 'Advanced solid tumours, refractory to or without standard therapy'),
         ('Phase / design', 'First-in-human Phase I, 3+3 rule-based escalation'),
         ('Sample size', '65 patients (49 women, 16 men; median age 57); 248 courses'),
         ('Pharmacokinetics', 'In 23 patients (20–115 mg/m²): linear; terminal half-life 13.5 ± 7.5 h; clearance 21.1 ± 5.3 L/h/m²; < 5% renal excretion'),
         ('Dose levels', '10 levels from 5 to 115 mg/m²'),
         ('Schedule', '1–2 h IV infusion every 2 or 3 weeks'),
         ('Primary endpoint', 'MTD and dose-limiting toxicity'),
         ('Secondary endpoints', 'Pharmacokinetics (23 patients), antitumour activity'),
         ('Outcome', 'Neutropenia dose-limiting; RP2D 100 mg/m² every 3 weeks')],
        bars('Partial responses in the escalation (n = 4)', [(None, [('Ovarian', 1, 1, None, ''), ('Breast', 1, 1, None, ''), ('Small-cell lung', 1, 1, None, ''), ('Unknown primary', 1, 1, None, '')])],
             xmax=2, unit='', step=1, note='Four partial responses among 65 heavily pretreated patients of mixed histology. In Phase I, responses are a signal for where to look in Phase II, not an efficacy estimate; docetaxel\'s later approvals came in breast, lung, prostate, gastric and head-and-neck cancer.')
        + bars('A modified Fibonacci ladder: size of each escalation step', [(None, [('Step 1 → 2', 100, 3, None, ''), ('Step 2 → 3', 67, 3, None, ''), ('Step 3 → 4', 50, 3, None, ''), ('Step 4 → 5', 40, 3, None, ''), ('Step 5 onward', 33, 3, None, 'constant thereafter')])],
             xmax=100, note='Generic schedule used by many cytotoxic Phase I trials of the era: large early steps when toxicity is unlikely, smaller steps as the expected MTD approaches. The exact docetaxel ladder (5 → 115 mg/m² over ten levels) followed this logic.'),
        col('Neutropenia was dose-dependent, reversible and dose-limiting, which made it an ideal 3+3 endpoint: it appears within one cycle and scales with dose. Two other toxicities behaved differently. Skin reactions and alopecia emerged beyond 70 mg/m² and were cumulative, appearing with repeated courses. Fluid retention, which became a defining docetaxel toxicity, was characterized later in Phase II and led to routine corticosteroid premedication. Neither was well captured by a first-cycle DLT window.'),
        [('Why 3+3 fit.', 'A cytotoxic with predictable, dose-proportional, quickly reversible myelosuppression is the case 3+3 was designed for. No biomarker was needed, toxicity tracked exposure, and the rule found a tolerable, active dose that Phase II could use immediately.'),
         ('Why the schedule was tested too.', 'Running every-2-week and every-3-week schedules let the trial pick a schedule as well as a dose. Linear PK (half-life 13.5 h) made dose adjustments predictable.')],
        ('the first-cycle window.', 'The 3+3 MTD has wide, unquantified uncertainty, and a cycle-1 DLT window misses cumulative toxicity. Docetaxel\'s skin reactions beyond 70 mg/m² and later fluid retention are the textbook example.'),
        levers('the docetaxel trial', 'Even within "standard 3+3", the trial made choices that shaped what it could and could not see.', [
            ['DLT window', 'First course', 'Two or more cycles', 'Fast decisions; cumulative skin and fluid toxicity surfaced only later.'],
            ['Dose ladder', '10 levels, 5 → 115 mg/m²', 'Accelerated titration at low doses', 'Many patients at low, inactive doses.'],
            ['Schedules', 'q2w and q3w tested', 'One schedule', 'Chose the schedule as well as the dose.'],
            ['Population', 'Mixed refractory solid tumours', 'Single histology', 'Fast accrual; responses only hint at where to look.'],
            ['PK', 'Sampled in 23 patients', 'No PK', 'Confirmed linear exposure, supporting dose-proportional toxicity.'],
        ]),
        proscons(['Transparent, auditable decisions.', 'Ideal for acute, dose-proportional toxicity.', 'Delivered an RP2D used in every later docetaxel trial.', 'PK confirmed exposure rose with dose.'],
                 ['Ten levels meant many patients at subtherapeutic doses.', 'Cumulative toxicity missed by the cycle-1 window.', 'MTD precision unknown.', 'Mixed histology gives little efficacy information.']),
        ['Extra JM, Rousseau F, Bruno R, et al. Phase I and pharmacokinetic study of Taxotere (RP 56976; NSC 628503) given as a short intravenous infusion. Cancer Res 1993;53:1037–42.',
         'Storer BE. Design and analysis of phase I clinical trials. Biometrics 1989;45:925–37.',
         'US FDA. Guidance for industry: Estimating the maximum safe starting dose in initial clinical trials for therapeutics in adult healthy volunteers. 2005.'])

    # ---------------- ch5 vemurafenib
    c5 = chapter('vemurafenib', 5, 'Phase I · 3+3 · Targeted oral agent · Reformulation',
        'Vemurafenib (PLX4032) · When the ceiling is pharmaceutical, not biological',
        'Flaherty KT, Puzanov I, Kim KB, et al. N Engl J Med 2010;363:809–19 · BRIM-1 (PLX06-02) · NCT00405587',
        [('Escalation', '55', 'patients, mostly melanoma'), ('Extension', '32', 'BRAF V600E melanoma'), ('Response', '81%', '26 of 32 (2 CR, 24 PR)'),
         ('DLT level', '1,120', 'mg BID: 4 of 6 with DLT'), ('RP2D', '960', 'mg twice daily')],
        schem('Vemurafenib BRIM-1: patient flow and decision points', [
            [B('Advanced solid tumours, mostly BRAF V600E melanoma')],
            [B('Crystalline formulation', '200 mg QD → 1,600 mg BID', 'exposure plateaued: poor bioavailability', c='a2')],
            [B('Reformulated: microprecipitated bulk powder', 'restart 160 mg BID, 3+3 escalation', c='a1')],
            [B('1,120 mg BID: 4 of 6 DLTs', 'grade 3 rash, fatigue, arthralgia', c='note'), B('RP2D 960 mg BID', 'highest level tolerated in its initial 6', c='key')],
            [B('Extension cohort: 32 BRAF V600E melanoma', 'all at 960 mg BID; paired biopsies for pathway inhibition', c='a3')],
            [B('ORR 81% (26/32)', 'proof of concept for BRIM-2 and BRIM-3', c='end')],
        ]),
        [('Indication', 'Metastatic melanoma with BRAF V600E (extension); mixed solid tumours in early escalation'),
         ('Phase / design', 'First-in-human Phase I, 3+3 escalation with a mid-trial reformulation, followed by an extension cohort'),
         ('Sample size', '55 escalation patients; 32 extension patients'),
         ('Intervention', 'Oral vemurafenib; crystalline capsule 200 mg QD to 1,600 mg BID, then microprecipitated bulk powder 160 to 1,120 mg BID'),
         ('Primary endpoints', 'Safety, MTD, pharmacokinetics'),
         ('Key secondary', 'Objective response; pathway inhibition (pERK) in paired biopsies'),
         ('Outcome', 'RP2D 960 mg BID; 81% response in the extension; led to BRIM-2 and BRIM-3 and FDA approval in 2011')],
        orr_plot('Response in the BRAF V600E melanoma extension cohort', [('Extension, 960 mg BID', 'BRAF V600E melanoma', 26, 32, 1), ('of which complete response', '', 2, 32, 3)],
                 note='Even the lower bound of the confidence interval (≈ 64%) far exceeded anything available for melanoma at the time, which is why a single-arm signal of this size moved straight to a randomized Phase III.')
        + dtable(['Phase of trial', 'Formulation', 'Dose range', 'Key finding'], [['Escalation 1', 'Crystalline capsule', '200 mg QD – 1,600 mg BID', 'Low exposure, no MTD: a pharmaceutical ceiling'], ['Escalation 2', 'Microprecipitated bulk powder', '160 – 1,120 mg BID', '1,120 mg BID: 4/6 DLT'], ['Extension', 'MBP', '960 mg BID', '26/32 responses (81%)']]),
        col('Dose-limiting toxicities at 1,120 mg BID occurred in 4 of 6 patients: grade 3 rash in three (two also with grade 3 fatigue) and grade 3 arthralgia in one. In the extension, the most notable class effect was cutaneous squamous-cell carcinoma of keratoacanthoma type, seen in 10 of 32 extension patients (31%) and managed by simple excision. It reflects paradoxical MAPK activation in BRAF wild-type keratinocytes, a mechanism later blunted by combining BRAF with MEK inhibitors. Photosensitivity was also common.'),
        [('Why the 3+3 survived a reformulation.', 'The algorithm only asks "how many DLTs at this exposure level?", so when the crystalline formulation failed to raise exposure the trial could restart escalation with the new formulation without redesigning the protocol.'),
         ('Why PK and paired biopsies saved the trial.', 'Toxicity alone would have produced a reassuring "MTD" for the crystalline formulation at doses that never reached active exposure. Plasma PK and pERK inhibition in tumour showed the drug was under-dosed, not inactive.')],
        ('toxicity-only escalation.', 'Classic 3+3 cannot detect under-dosing from poor absorption. Without PK and PD sampling, the crystalline formulation could have been carried forward at an ineffective dose.'),
        levers('BRIM-1', 'BRIM-1 is a 3+3 trial on the surface, but its success depended on what was added around the algorithm.', [
            ['Formulation', 'Switched mid-trial to microprecipitated powder', 'Continue escalating the original', 'Exposure rose roughly in proportion to dose; the drug\'s activity became visible.'],
            ['PK/PD sampling', 'Plasma PK + paired biopsies (pERK)', 'Toxicity only', 'Detected under-exposure; linked dose to pathway inhibition.'],
            ['Population', 'Biomarker-selected (BRAF V600E) in extension', 'All-comers', 'A huge, interpretable response signal from 32 patients.'],
            ['Extension cohort', '32 patients at the RP2D', 'Stop at 6 at the MTD', 'Efficacy estimate precise enough to launch Phase III.'],
            ['RP2D', 'One level below the DLT level', 'Highest tolerated after more expansion', 'Chronic dosing later needed frequent reductions for rash and arthralgia.'],
        ]),
        proscons(['Simple rules absorbed a mid-study reformulation.', 'Biomarker selection turned Phase I into a proof of concept.', 'PK and PD sampling exposed a pharmaceutical ceiling.', 'About five years from first-in-human dosing to approval, fast for its era.'],
                 ['Toxicity-only logic would have missed under-dosing.', 'The RP2D proved hard to tolerate long term; dose reductions were common.', 'Single-arm response says nothing about durability (resistance in months).', 'Squamous skin tumours needed a new monitoring plan.']),
        ['Flaherty KT, Puzanov I, Kim KB, et al. Inhibition of mutated, activated BRAF in metastatic melanoma. N Engl J Med 2010;363:809–19.',
         'Bollag G, Hirth P, Tsai J, et al. Clinical efficacy of a RAF inhibitor needs broad target blockade in BRAF-mutant melanoma. Nature 2010;467:596–9.',
         'Chapman PB, Hauschild A, Robert C, et al. Improved survival with vemurafenib in melanoma with BRAF V600E mutation. N Engl J Med 2011;364:2507–16.'])

    # ---------------- ch6 T-DXd
    c6 = chapter('t-dxd', 6, 'Phase I · 3+3 · Antibody–drug conjugate',
        'Trastuzumab deruxtecan (DS-8201a) · No MTD, and a toxicity that arrived later',
        'Doi T, Shitara K, Naito Y, et al. Lancet Oncol 2017;18:1512–22 · DS8201-A-J101 · NCT02564900',
        [('Patients', '24', 'breast, gastric, GEJ cancers'), ('Dose levels', '6', '0.8 → 8.0 mg/kg q3w'), ('DLTs', '0', 'MTD not reached'),
         ('Response', '43%', '10 of 23 evaluable'), ('Disease control', '91%', '21 of 23')],
        schem('DS-8201a first-in-human: patient flow and decision points', [
            [B('Advanced HER2-expressing breast, gastric or GEJ cancer', 'heavily pretreated; HER2-low allowed', 'two Japanese sites')],
            [B('3+3 escalation, IV every 3 weeks', '0.8 · 1.6 · 3.2 · 5.4 · 6.4 · 8.0 mg/kg', c='a1')],
            [B('No DLT at any level', 'MTD not reached', c='key')],
            [B('RP2D 5.4 or 6.4 mg/kg', 'expansion opened at these levels', c='a3')],
            [B('ORR 43% · DCR 91%', 'supported HER2-positive and HER2-low programmes', c='end')],
        ]),
        [('Indication', 'Advanced HER2-expressing breast, gastric or gastro-oesophageal junction cancer, including low HER2 expression'),
         ('Phase / design', 'First-in-human Phase I, 3+3 escalation with planned expansion'),
         ('Sample size', '24 patients in escalation'),
         ('Intervention', 'Trastuzumab deruxtecan IV every 3 weeks: 0.8, 1.6, 3.2, 8.0 mg/kg (3 each); 5.4 and 6.4 mg/kg (6 each)'),
         ('Primary endpoints', 'DLT, MTD, safety'),
         ('Secondary endpoints', 'PK, objective response, disease control'),
         ('Outcome', 'MTD not reached; RP2D 5.4 or 6.4 mg/kg; ORR 43%, DCR 91%')],
        ladder('Escalation: patients and DLTs at each dose level', [('0.8 mg/kg', 3, 0, ''), ('1.6 mg/kg', 3, 0, ''), ('3.2 mg/kg', 3, 0, ''), ('5.4 mg/kg', 6, 0, 'later the breast cancer dose'), ('6.4 mg/kg', 6, 0, 'later the gastric cancer dose'), ('8.0 mg/kg', 3, 0, 'top level, no DLT')],
               note='All 24 patients completed the DLT window without a DLT. The two expanded levels (six patients each) became the doses carried forward, chosen on exposure and activity rather than toxicity.')
        + orr_plot('Activity in the escalation (response-evaluable patients)', [('Objective response', 'all doses', 10, 23, 1), ('Disease control', 'all doses', 21, 23, 3)],
                   note='Six of the 23 evaluable patients had low HER2-expressing tumours; responses occurred in this group too, foreshadowing the HER2-low programme.'),
        bars('The toxicity the escalation could not see: interstitial lung disease', [
            ('DS8201-A-J101 escalation (n = 24)', [('ILD reported at data cut-off', 0, 2, None, 'none in the DLT window')]),
            ('DESTINY-Breast01, 5.4 mg/kg (n = 184)', [('ILD, any grade', 13.6, 2, 2.2, 'grade 5 (fatal) 2.2%')])],
            xmax=20, step=5, note='Pale bar = any grade, solid = fatal. Interstitial lung disease/pneumonitis emerged in larger, longer trials with median onset of months, well beyond a 21-day DLT window. In the first-in-human report the main grade 3 events were decreased lymphocyte (n = 3) and neutrophil (n = 2) counts.'),
        [('Why 3+3 was still used.', 'An ADC with a new linker-payload had no validated toxicity model, and investigators needed flexibility to climb six levels in a biologically mixed population. 3+3 offered a simple, regulator-familiar path, and the expansion at the top two levels supplied an early efficacy read.'),
         ('Why "no MTD" is not "no toxicity".', 'When escalation stops without a DLT, the RP2D rests on PK and activity. That is reasonable, but it also means the dose was never tested against the toxicity that later mattered most, because that toxicity was delayed and cumulative.')],
        ('delayed toxicity.', 'Interstitial lung disease became the defining serious risk of trastuzumab deruxtecan (about 14% any grade and 2% fatal at 5.4 mg/kg in DESTINY-Breast01). A first-cycle DLT design cannot see such toxicity; it has to be caught by longer follow-up and larger expansions.'),
        levers('DS8201-A-J101', 'For ADCs, the levers that matter most are the length of observation and how the RP2D is chosen when toxicity does not define it.', [
            ['DLT window', 'Cycle 1 (21 days)', 'Extended window or time-to-event design (e.g. TITE-CRM)', 'Fast escalation; delayed ILD invisible.'],
            ['RP2D basis', 'Exposure and activity (5.4/6.4 mg/kg)', 'MTD', 'Avoided the 8.0 mg/kg top dose; ILD risk later appeared dose-related.'],
            ['Population', 'HER2-positive and HER2-low', 'HER2-positive only', 'Early hint of activity in HER2-low disease, later confirmed in DESTINY-Breast04.'],
            ['Sites', 'Two Japanese centres', 'Multinational', 'Fast, consistent conduct; limited ethnic diversity for PK.'],
            ['Expansion', 'At two candidate doses', 'Single RP2D', 'Let later trials pick 5.4 (breast) vs 6.4 (gastric).'],
        ]),
        proscons(['Climbed six levels quickly with 24 patients.', 'Expansion at two doses supported indication-specific dosing.', 'Strong early activity, including HER2-low.', 'Familiar design eased regulatory interactions.'],
                 ['No MTD: the toxicity ceiling was never located.', 'Cycle-1 window blind to ILD.', 'Small, single-country population.', 'RP2D choice required later dose-optimization evidence.']),
        ['Doi T, Shitara K, Naito Y, et al. Safety, pharmacokinetics, and antitumour activity of trastuzumab deruxtecan (DS-8201), a HER2-targeting antibody–drug conjugate, in patients with advanced breast and gastric or gastro-oesophageal tumours: a phase 1 dose-escalation study. Lancet Oncol 2017;18:1512–22.',
         'Modi S, Saura C, Yamashita T, et al. Trastuzumab deruxtecan in previously treated HER2-positive breast cancer. N Engl J Med 2020;382:610–21.',
         'Modi S, Jacot W, Yamashita T, et al. Trastuzumab deruxtecan in previously treated HER2-low advanced breast cancer. N Engl J Med 2022;387:9–20.'])

    # ---------------- compare with simulation
    scen = [('MTD at level 2', [0.10, 0.30, 0.50, 0.65, 0.80]), ('MTD at level 3', [0.05, 0.12, 0.30, 0.50, 0.65]), ('MTD at level 4', [0.02, 0.06, 0.12, 0.30, 0.50]), ('MTD at level 5', [0.01, 0.03, 0.06, 0.12, 0.30])]
    grp = []; rows = []
    for name, p in scen:
        sel, N, nt = oc33(p)
        tru = max(i for i, x in enumerate(p) if x <= 0.30)
        below = sum(nt[:tru]) / N
        grp.append((name, [('Correct MTD chosen', round(100 * sel[tru + 1], 1), 1, None, ''), ('Patients below MTD', round(100 * below, 1), 2, None, f'mean N = {N:.1f}')]))
        rows.append([name, ', '.join(f'{x:.2f}' for x in p), f'{100 * sel[tru + 1]:.1f}%', f'{N:.1f}', f'{100 * below:.1f}%'])
    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>One algorithm, three drug classes, three different blind spots</h2><div style="margin-top:16px"></div>' + col(
        'The same 3+3 rules were applied to a cytotoxic, an oral targeted agent and an antibody–drug conjugate. The algorithm behaved well for docetaxel, nearly failed for vemurafenib, and never reached its endpoint for trastuzumab deruxtecan. The differences come from the drugs, not the rules: 3+3 works when toxicity is acute, dose-proportional and the thing that limits dose.')
    comp += '<h3>At a glance</h3>' + table(['', 'Docetaxel', 'Vemurafenib (BRIM-1)', 'Trastuzumab deruxtecan'], [
        ['Drug class', 'Cytotoxic (taxane)', 'Oral BRAF inhibitor', 'Antibody–drug conjugate'],
        ['N (escalation)', '65', '55 (+32 extension)', '24'],
        ['Dose levels', '10 (5–115 mg/m²)', 'Two ladders (crystalline, MBP)', '6 (0.8–8.0 mg/kg)'],
        ['Population', 'Mixed refractory solid tumours', 'Mostly BRAF V600E melanoma', 'HER2-expressing breast/gastric'],
        ['MTD reached?', 'Yes', 'Yes (MBP); not with crystalline', 'No'],
        ['RP2D basis', 'Toxicity (neutropenia)', 'Toxicity + PK', 'Exposure + activity'],
        ['Early activity', '4 PRs', 'ORR 81% (extension)', 'ORR 43%, DCR 91%'],
        ['Blind spot', 'Cumulative skin/fluid toxicity', 'Under-dosing from poor bioavailability', 'Delayed interstitial lung disease'],
    ])
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'Docetaxel', 'Vemurafenib', 'T-DXd', 'Why move it', 'What it costs'], [
        ['Population (all-comers)', 'Default', '!Biomarker-selected extension', '!HER2-expressing', 'Concentrate the efficacy signal', 'Narrower safety database'],
        ['DLT anchor (toxicity only)', 'Default', '!Toxicity + PK/PD', '!PK + activity (no DLT)', 'Toxicity does not limit targeted agents', 'More sampling, more judgement'],
        ['Expansion (6 at MTD)', 'Default', '!32-patient extension', '!Two expanded levels', 'Early efficacy and dose comparison', 'More patients before Phase II'],
        ['Formulation (fixed)', 'Default', '!Changed mid-trial', 'Default', 'Exposure plateaued', 'Restart of escalation'],
        ['DLT window (cycle 1)', 'Default', 'Default', 'Default', '—', 'All three missed late or cumulative toxicity'],
    ])
    comp += '<h3>Why the field still needs to understand 3+3</h3>' + col(
        '<b>It remains the reference point.</b> Model-based designs (Volume 3) are judged by how much better they do than 3+3. Knowing its operating characteristics, shown below, is how you argue for an alternative.',
        '<b>It is still reasonable for some questions.</b> For a new cytotoxic or ADC payload with acute, dose-proportional toxicity and few dose levels, 3+3 is quick and transparent. Its failures appear when toxicity is late, when exposure does not rise with dose, or when the drug barely causes DLTs at all.',
        '<b>Its blind spots define modern dose optimization.</b> All three trials needed information beyond the DLT count (PK, PD, longer follow-up, randomized dose comparison). FDA\'s Project Optimus now asks for exactly that before a pivotal trial.')
    comp += '<h3>Pros and cons side by side</h3>' + table(['', 'Cytotoxic (docetaxel)', 'Targeted oral (vemurafenib)', 'ADC (trastuzumab deruxtecan)'], [
        ['Fit of 3+3 logic', 'Excellent: acute, dose-proportional toxicity', 'Partial: needed PK to interpret', 'Poor: no DLTs, delayed toxicity'],
        ['Patients at low doses', 'Many (10 levels)', 'Many (two ladders)', 'Few (6 levels, 3 each)'],
        ['What decided the RP2D', 'DLT', 'DLT, checked by exposure', 'Exposure and response'],
        ['Main risk carried forward', 'Cumulative toxicity', 'Chronic tolerability at RP2D', 'Lung toxicity'],
        ['What a better design would add', 'Longer DLT window', 'Mandatory PK gate before escalation', 'Randomized dose comparison, longer follow-up'],
    ])
    comp += '<h3>How well does 3+3 find the MTD?</h3>' + col('The primer\'s simulator, run on four toxicity scenarios (target DLT rate 30%), shows the design\'s well-known behaviour: it often stops one level too low, and when the true MTD is high, most patients are treated at subtherapeutic doses.') + bars(
        '3+3 operating characteristics across four scenarios (20,000 simulated trials each)', grp, legend=[('s1', 'Correct MTD chosen'), ('s2', 'Share of patients below the MTD')],
        note='"Correct" = highest level with true DLT rate ≤ 30%. 3+3 picks the right level only about a third of the time (it usually stops one level low, because a true 30% DLT rate often produces 2 of 6), and the later the true MTD, the larger the share of patients treated below it. Model-based designs (Volume 3) typically raise correct selection and lower under-dosing.') + dtable(
        ['Scenario', 'True DLT rates (levels 1–5)', 'P(correct MTD)', 'Mean patients', 'Patients below MTD'], rows)
    comp += '<h3>Overall impact</h3>' + table(['', 'Docetaxel', 'Vemurafenib', 'Trastuzumab deruxtecan'], [
        ['On the drug', 'Approved across breast, lung, prostate, gastric and head-and-neck cancer', 'FDA approval 2011 after BRIM-3; later combined with cobimetinib', 'Approvals in HER2-positive, HER2-low and HER2-mutant cancers'],
        ['On dose', '100 mg/m² later often lowered to 75 mg/m² for tolerability', 'Frequent dose reductions in practice', 'Indication-specific dosing (5.4 vs 6.4 mg/kg)'],
        ['On methodology', 'Textbook cytotoxic 3+3', 'Showed PK/PD must accompany escalation for targeted drugs', 'Showed cycle-1 DLT windows miss ADC toxicity'],
        ['Lasting lesson', 'The MTD is a starting point, not the optimal dose', 'Check exposure before trusting a "ceiling"', 'No DLT does not mean no toxicity'],
    ])
    comp += '<h3>Choosing a dose-escalation approach · a short guide</h3>' + steplist([
        ('Ask what limits the dose.', 'Acute, dose-proportional toxicity: 3+3 or a model-based design. Delayed toxicity: extend the window or use a time-to-event method. Little toxicity: anchor on PK/PD and randomize doses.'),
        ('Count the levels.', 'Many levels favour accelerated titration or a model-based design; 3+3 wastes patients climbing.'),
        ('Plan PK gates.', 'Do not escalate past a level unless exposure has risen as expected (vemurafenib).'),
        ('Plan the expansion.', 'Use expansions to compare candidate doses (T-DXd), not just to add safety data at one dose.'),
        ('Simulate before you write the protocol.', 'Use the primer tool to show the review board how often your design picks the right dose.'),
    ]) + '</section>\n'

    _ifh, _ift = _infocus(2)
    body = primer + '</section>\n' + _ifh + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c4 + c5 + c6 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'The 3+3 rules, starting dose and an escalation simulator'),
           ('infocus', 'IN FOCUS', _ift[0], _ift[1]),
           ('docetaxel', 'CHAPTER 4', 'Docetaxel FIH', 'Classic cytotoxic escalation'),
           ('vemurafenib', 'CHAPTER 5', 'Vemurafenib BRIM-1', 'Reformulation and a huge signal'),
           ('t-dxd', 'CHAPTER 6', 'Trastuzumab deruxtecan FIH', 'ADC with no MTD'),
           ('compare', 'PART THREE', 'Across the volume', 'Blind spots, simulated performance and impact')]
    return page(2, '3+3 Escalation', 'VOLUME 2 OF 13 · DOSE FINDING', 'Phase I · 3+3 Rule-Based Dose Escalation',
                'The cohort-of-three algorithm, read through three first-in-human trials: docetaxel, where it worked as designed; vemurafenib, where a formulation problem nearly fooled it; and trastuzumab deruxtecan, where no maximum dose was ever reached.',
                [('s1', 'Experimental / no DLT'), ('s3', 'Secondary measure'), ('s2', 'DLT / toxicity / control')], toc, body, tool_js, ready)
