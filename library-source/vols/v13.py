import sys; sys.path.insert(0, './lib')
from tmd import *
from infocus import section as _infocus
import math

def build(ready):
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>What happens after approval, in the patients trials left out</h2><div style="margin-top:16px"></div>' + col(
        'Pivotal trials are small, short and selective. They enrol fit patients with few comorbidities, follow them for a few years at most, and cannot detect toxicities rarer than about 1 in 100. Phase IV designs fill those gaps after approval. They come in three main forms, and this volume reads one of each.',
        '<b>Mandatory registries</b> capture every treated patient (CIBMTR\'s cellular therapy registry for commercial CAR-T, required by FDA). Their power is completeness and duration: tens of thousands of patients followed for up to 15 years. <b>Pragmatic post-marketing trials</b> enrol the patients pivotal trials excluded, with minimal restrictions, and can embed a randomized question (CheckMate 153\'s treatment-duration randomization). <b>Real-world data studies</b> analyse routine electronic health records at scale (Flatiron Health), describing uptake, outcomes and endpoints in everyday practice.',
        'Their shared weakness is confounding. Without randomization, differences between groups reflect who received what as much as what it did. Phase IV evidence is strongest for safety, uptake and generalizability, and weakest for comparative effectiveness, unless a randomized element is built in.')
    primer += schem('The landscape of post-approval evidence', [
        [B('Regulatory approval', 'on pivotal trial evidence', c='key')],
        [B('Mandatory registry', 'all treated patients; long follow-up', c='a1'), B('Pragmatic Phase IIIb/IV trial', 'broad eligibility; optional embedded randomization', c='a3'), B('Real-world data (EHR, claims)', 'retrospective, very large', c='note')],
        [B('Rare and late toxicity', c='end'), B('Effectiveness in excluded groups', c='end'), B('Practice patterns and RW endpoints', c='end')],
        [B('Label updates, REMS changes, guideline revisions', c='key')],
    ])
    primer += '<h3>How big does a safety database need to be?</h3>' + col(
        'The tool answers the three questions a pharmacovigilance plan starts with. How many patients must be followed to see at least one case of an adverse event of a given rarity? If none has been seen in n patients, how high could the true rate still be (the "rule of three": about 3/n)? And how precisely does a registry estimate a rate, either per patient or per person-year?')
    primer += '''
  <form class="calc tool" id="t13" onsubmit="return false" aria-label="Phase IV safety planner">
    <p class="cgroup">1 · Detecting a rare event</p>
    <div><label for="t13-p">True event rate (per patient)</label><input id="t13-p" type="number" min="0.00001" max="0.5" step="any" value="0.001"></div>
    <div><label for="t13-c">Probability of seeing ≥ 1 case</label><select id="t13-c"><option value="0.8">80%</option><option value="0.9">90%</option><option value="0.95" selected>95%</option><option value="0.99">99%</option></select></div>
    <div class="out full" id="t13-o1" aria-live="polite"></div>
    <p class="cgroup">2 · Zero events observed</p>
    <div><label for="t13-n0">Patients followed with no event</label><input id="t13-n0" type="number" min="1" step="1" value="410"></div>
    <div class="out full" id="t13-o2" aria-live="polite"></div>
    <p class="cgroup">3 · Rate with exact 95% CI</p>
    <div><label for="t13-x">Events</label><input id="t13-x" type="number" min="0" step="1" value="41"></div>
    <div><label for="t13-n">Patients</label><input id="t13-n" type="number" min="1" step="1" value="255"></div>
    <div><label for="t13-py">Person-years (optional)</label><input id="t13-py" type="number" min="0" step="any" placeholder="e.g. 3,500"></div>
    <div class="out full" id="t13-o3" aria-live="polite"></div>
  </form>
  <p class="fnote">Detection: n = ln(1 − P) ÷ ln(1 − p). Zero events: exact one-sided 95% upper bound 1 − 0.05^(1/n), ≈ 3/n. Proportions: Clopper–Pearson; incidence rates: exact Poisson (gamma) limits. Defaults: grade ≥ 3 CRS in 41 of 255 ALL patients in the CIBMTR tisagenlecleucel registry.</p>'''
    primer += '<h3>Planning post-approval evidence, step by step</h3>' + steplist([
        ('List the uncertainties the pivotal trials left.', 'Rare or delayed toxicity, excluded populations (elderly, PS 2, organ dysfunction), long-term durability, optimal duration.'),
        ('Match each to a design.', 'Rare/late toxicity: registry. Excluded groups: pragmatic trial or RWD. Duration or sequencing: embedded randomization.'),
        ('Size for the rarest important event.', 'Use the tool: detecting a 1-in-1,000 event with 95% probability needs about 3,000 patients.'),
        ('Fix data standards.', 'Common data elements, grading systems (ASTCT for CRS/ICANS), and source verification determine whether registry data are usable.'),
        ('Plan for confounding.', 'Pre-specify comparators, propensity methods and sensitivity analyses; report what cannot be adjusted for.'),
        ('Close the loop with regulators.', 'Registry and RWD results feed label changes, REMS modifications and guideline updates; agree the reporting cadence in advance.'),
    ])
    tool_js = r'''
  (function(){ if(!$('t13')) return;
    function gser(a,x){ var sum=1/a,del=sum,ap=a; for(var n=1;n<500;n++){ ap+=1; del*=x/ap; sum+=del; if(Math.abs(del)<Math.abs(sum)*1e-12) break; } return sum*Math.exp(-x+a*Math.log(x)-lgam(a)); }
    function gcf(a,x){ var b=x+1-a,c=1e300,d=1/b,h=d; for(var i=1;i<500;i++){ var an=-i*(i-a); b+=2; d=an*d+b; if(Math.abs(d)<1e-300)d=1e-300; c=b+an/c; if(Math.abs(c)<1e-300)c=1e-300; d=1/d; var del=d*c; h*=del; if(Math.abs(del-1)<1e-12) break; } return Math.exp(-x+a*Math.log(x)-lgam(a))*h; }
    function pgam(a,x){ if(x<=0) return 0; return x<a+1? gser(a,x) : 1-gcf(a,x); }
    function qgam(p,a){ var lo=0,hi=Math.max(10,a*5+50); for(var i=0;i<200;i++){ var m=(lo+hi)/2; if(pgam(a,m)<p) lo=m; else hi=m; } return (lo+hi)/2; }
    function run(){
      var p=num('t13-p'), cf=num('t13-c');
      $('t13-o1').innerHTML = (p>0&&p<1)? '<div><b>'+fi(Math.ceil(Math.log(1-cf)/Math.log(1-p)))+'</b><span>patients to see ≥ 1 case with '+pct(cf,0)+' probability</span></div><div><b>'+fi(Math.ceil(3/p))+'</b><span>rule-of-three approximation (95%)</span></div><div><b>1 in '+fi(1/p)+'</b><span>event rarity</span></div>' : '<p>Enter a rate between 0 and 1.</p>';
      var n0=Math.round(num('t13-n0'));
      $('t13-o2').innerHTML = n0>=1? '<div><b>'+pct(1-Math.pow(0.05,1/n0),2)+'</b><span>exact 95% upper bound on the true rate</span></div><div><b>'+pct(3/n0,2)+'</b><span>rule of three (3/n)</span></div>' : '<p>Enter n ≥ 1.</p>';
      var x=Math.round(num('t13-x')), n=Math.round(num('t13-n')), py=num('t13-py'), h='';
      if(n>=1&&x>=0&&x<=n){ var c=cp(x,n); h='<div><b>'+pct(x/n)+'</b><span>proportion ('+x+'/'+n+')</span></div><div><b>'+pct(c[0])+' – '+pct(c[1])+'</b><span>exact 95% CI</span></div>';
        if(py>0){ var lo=x===0?0:qgam(0.025,x), hi=qgam(0.975,x+1); h+='<div><b>'+f(100*x/py,2)+'</b><span>per 100 person-years</span></div><div><b>'+f(100*lo/py,2)+' – '+f(100*hi/py,2)+'</b><span>exact Poisson 95% CI</span></div>'; } }
      else h='<p>Need 0 ≤ events ≤ patients.</p>';
      $('t13-o3').innerHTML=h;
    }
    bindTool('t13', run);
  })();
'''
    # ---------------- ch37 CIBMTR
    c37 = chapter('cibmtr', 37, 'Phase IV · Mandatory registry · REMS-linked · Cell therapy',
        'CIBMTR Cellular Therapy Registry · Every commercial CAR-T patient, followed for years',
        'Pasquini MC, Hu Z-H, Curran K, et al. Blood Adv 2020;4:5414–24 (tisagenlecleucel) · Center for International Blood and Marrow Transplant Research',
        [('Mandate', 'FDA', 'post-marketing requirement'), ('Follow-up', 'up to 15 yr', 'secondary malignancies'), ('Tisa-cel report', '511', 'patients, 73 centres'),
         ('ALL CR', '85.5%', 'vs 82.3% in ELIANA'), ('Grade ≥ 3 CRS, ALL', '16.1%', 'vs 48.1% in ELIANA')],
        schem('CIBMTR CAR-T registry: data flow', [
            [B('Commercial CAR-T infusion at an authorized centre', 'all products, all indications')],
            [B('Mandatory enrolment of every treated patient', 'no exclusion criteria', c='key')],
            [B('Early forms: CRS, ICANS, infections, cytopenias, response', c='a1'), B('Long-term forms: relapse, survival, secondary malignancies (to 15 years)', c='a3')],
            [B('Analyses: real-world effectiveness and safety vs pivotal trials', c='note')],
            [B('Feeds FDA post-marketing requirements, label and REMS updates', c='end')],
        ]),
        [('Setting', 'All recipients of commercial CAR-T cell products at US authorized treatment centres (with international participation)'),
         ('Design', 'Prospective, mandatory, observational registry linked to FDA post-marketing requirements'),
         ('Data', 'CRS and ICANS grade, infections, cytopenias, response, relapse, survival, subsequent malignancies'),
         ('Follow-up', 'Up to 15 years (long-term follow-up expected for gene-modified cell therapies)'),
         ('Example analysis', 'Tisagenlecleucel, Pasquini 2020: 511 enrolled from 73 centres; 410 with follow-up (ALL 255, NHL 155)'),
         ('Comparator', 'Pivotal trials ELIANA (ALL, n = 79) and JULIET (NHL, n = 115), descriptively'),
         ('Outcome', 'Effectiveness similar to pivotal trials; severe CRS and neurotoxicity less frequent in real-world practice')],
        bars('Effectiveness: registry vs pivotal trials', [
            ('ALL: complete remission', [('CIBMTR registry', 85.5, 1, None, 'n = 249 evaluable'), ('ELIANA', 82.3, 2, None, 'n = 79')]),
            ('NHL: overall response', [('CIBMTR registry', 61.8, 1, 39.5, 'CR 39.5%'), ('JULIET', 52, 2, 40, 'CR 40%')])],
            note='Pale bar = overall response, solid = complete response (NHL). Real-world outcomes matched the trials despite older, sicker patients, including some who would have been ineligible for the pivotal trials.')
        + dtable(['Endpoint', 'CIBMTR', 'Pivotal trial'], [['ALL 12-month OS', '77.2%', '≈ 77% (ELIANA)'], ['ALL 12-month DOR / EFS', '60.9% / 52.4%', '—'], ['NHL 6-month DOR / PFS / OS', '55.3% / 38.7% / 70.7%', '—']]),
        bars('Safety: CRS and neurotoxicity, registry vs pivotal trials', [
            ('ALL: CRS', [('CIBMTR, any', 54.9, 1, 16.1, 'grade ≥ 3: 16.1%'), ('ELIANA, any', 77.2, 2, 48.1, 'grade ≥ 3: 48.1%')]),
            ('NHL: CRS', [('CIBMTR, any', 45.2, 1, 4.5, 'grade ≥ 3: 4.5%'), ('JULIET, any', 57.4, 2, 22.6, 'grade ≥ 3: 22.6%')]),
            ('Neurotoxicity, any grade', [('CIBMTR ALL', 27.1, 1, None, ''), ('ELIANA', 39.2, 2, None, ''), ('CIBMTR NHL', 18.1, 1, None, ''), ('JULIET', 20.0, 2, None, '')])],
            note='Pale = any grade, solid = grade ≥ 3 (from the published correction to Table 2). Lower real-world rates likely reflect earlier tocilizumab and steroid use, experience, and the switch to ASTCT consensus grading, so the comparison is not like-for-like. The registry\'s long follow-up later contributed to recognizing secondary T-cell malignancies, which led to an FDA boxed warning for CAR-T products in 2024.'),
        [('Why a mandatory registry fit.', 'CAR-T therapy is a one-time, irreversible, genetically engineered treatment approved on small single-arm trials. Once approved, a randomized post-approval trial is neither ethical nor practical, yet rare and delayed harms (including secondary malignancies) need very large numbers and many years. Making registry enrolment a condition of certification guaranteed completeness.'),
         ('Why comparison with trials is descriptive.', 'Registry and trial populations differ, CRS grading systems changed, and supportive care improved. The registry shows that real-world outcomes are not worse; it cannot show that they are better.')],
        ('no control.', 'Without randomization or a contemporaneous comparator, the registry cannot establish comparative effectiveness or fully adjust for differences from trial populations, and completeness depends on centres\' data entry.'),
        levers('the CIBMTR registry', 'Registries trade randomization for completeness and duration. The levers are about who is captured and how.', [
            ['Enrolment', 'Mandatory, all treated patients', 'Voluntary', 'Near-complete capture; administrative burden.'],
            ['Eligibility', 'None', 'Trial-like criteria', 'Generalizable; heterogeneous.'],
            ['Follow-up', 'Up to 15 years', '1–2 years', 'Detects late malignancies; attrition over time.'],
            ['Grading', 'ASTCT consensus (CRS/ICANS)', 'Trial-specific scales', 'Standardized now; complicates trial comparison.'],
            ['Infrastructure', 'Built on an existing transplant registry', 'New registry', 'Rapid, validated data collection.'],
        ]),
        proscons(['Captures essentially every commercial patient.', 'Long follow-up for late harms.', 'Real-world outcomes in excluded populations.', 'Direct link to regulatory decisions.'],
                 ['No randomized comparator.', 'Confounding by indication.', 'Data quality depends on centres.', 'Changing grading and practice over time.']),
        ['Pasquini MC, Hu Z-H, Curran K, et al. Real-world evidence of tisagenlecleucel for pediatric acute lymphoblastic leukemia and non-Hodgkin lymphoma. Blood Adv 2020;4:5414–24 (correction: Blood Adv 2021;5:1136).',
         'Maude SL, Laetsch TW, Buechner J, et al. Tisagenlecleucel in children and young adults with B-cell lymphoblastic leukemia (ELIANA). N Engl J Med 2018;378:439–48.',
         'Schuster SJ, Bishop MR, Tam CS, et al. Tisagenlecleucel in adult relapsed or refractory diffuse large B-cell lymphoma (JULIET). N Engl J Med 2019;380:45–56.'])

    # ---------------- ch38 CheckMate 153
    c38 = chapter('checkmate-153', 38, 'Phase IIIb/IV · Pragmatic all-comer cohort + embedded randomization',
        'CheckMate 153 · Nivolumab in the patients pivotal trials left out, and how long to treat',
        'Spigel DR, McCleod M, Jotte RM, et al. J Thorac Oncol 2019;14:1628–39 · Waterhouse DM, Garon EB, Chandler J, et al. J Clin Oncol 2020;38:3863–73 · NCT02066636',
        [('Treated', '1,426', 'previously treated NSCLC'), ('Aged ≥ 70', '39%', 'ECOG PS 2: 9%'), ('Grade 3–5 select TRAEs', '6–9%', 'similar across subgroups'),
         ('Randomized at 1 year', '252', 'continue vs stop'), ('PFS', 'HR 0.56', '24.7 vs 9.4 mo, continuing')],
        schem('CheckMate 153: patient flow and decision points', [
            [B('Previously treated advanced NSCLC', 'age ≥ 70 and ECOG PS 2 allowed; community practices')],
            [B('Open-label nivolumab 3 mg/kg every 2 weeks', 'largely community practices', c='a1')],
            [B('Primary: grade 3–5 select treatment-related AEs', 'in the overall cohort and poor-prognosis subgroups', c='key')],
            [B('On treatment and progression-free at 1 year → randomized 1:1', c='note')],
            [B('Continue nivolumab', 'n ≈ 126', c='a1'), B('Stop at 1 year', '(retreatment at progression)', c='a2')],
        ]),
        [('Indication', 'Advanced NSCLC after ≥ 1 prior systemic therapy'),
         ('Phase / design', 'Phase IIIb/IV, open-label, single-arm pragmatic safety study with a nested randomized treatment-duration comparison'),
         ('Sample size', '1,426 treated (Spigel 2019; 1,428 at the 2020 analysis); 252 randomized at 1 year (127 continue, 125 stop)'),
         ('Population', 'Broad: 39% aged ≥ 70, 9% ECOG PS 2; predominantly community practices'),
         ('Primary endpoint', 'Incidence of grade 3–5 select treatment-related adverse events'),
         ('Randomized question', 'Continuous nivolumab vs stopping at 1 year in patients still on treatment and progression-free'),
         ('Outcome', 'Safety consistent across subgroups; continuous therapy longer PFS and OS than 1-year fixed duration')],
        km('Embedded randomization: PFS from randomization at 1 year (modeled)', 36, [
            dict(name='Continue', slot=1, median=24.7, endlab='median 24.7 mo'), dict(name='Stop at 1 year', slot=2, median=9.4, endlab='median 9.4 mo')],
            xlabel='Months since randomization', note='Anchors: medians 24.7 vs 9.4 months, HR 0.56, in the 174 progression-free patients (Waterhouse 2020). OS also favoured continuation (not reached vs 28.8 months; HR 0.62). Exponential fits.')
        + forest('Continue vs stop nivolumab at 1 year', [('Progression-free survival', 'n = 174 progression-free at randomization', 0.56, 0.37, 0.84, 1), ('Overall survival', 'n = 252 (ITT)', 0.62, 0.42, 0.92, 1)],
                 left='Favours continuing', right='Favours stopping', lo=0.3, hi=1.5, ticks=[0.5, 1], note='95% CIs from Waterhouse 2020. The PFS comparison is in the 174 patients still progression-free at randomization (89 vs 85); OS is in all 252 randomized (127 continuous vs 125 fixed-duration). This was an exploratory analysis.'),
        bars('Who was included that pivotal trials excluded', [(None, [('Aged ≥ 70 years', 39, 3, None, ''), ('ECOG performance status 2', 9, 3, None, '')])], xmax=50, step=10,
             note='Grade 3–5 select treatment-related adverse events occurred in roughly 6–9% across the overall population and these subgroups, consistent with the pivotal trials. Median OS was 9.1 months overall, 10.3 months at age ≥ 70 and 4.0 months with ECOG PS 2.'),
        [('Why a pragmatic hybrid fit.', 'One broad cohort answered "do excluded patients tolerate nivolumab like trial patients?" without separate trials for each excluded group, and a small embedded randomization answered a genuinely open question, treatment duration, at little extra cost.'),
         ('Why randomize at 1 year.', 'Whether to stop immunotherapy in responding patients cannot be answered by observational comparison: those who stop differ from those who continue. Randomizing among patients still doing well at 1 year isolates the effect of continuing.')],
        ('landmark selection.', 'Only patients on drug and progression-free at 1 year were randomized, a "good responder" subset, so the result applies to them, not to all patients. With 252 randomized, the duration question is underpowered to be fully practice-defining, and stopping was compared with continuing indefinitely, not with other durations such as 2 years.'),
        levers('CheckMate 153', 'A pragmatic trial still has levers; CheckMate 153 used them to answer two different questions.', [
            ['Eligibility', 'Broad (PS 2, elderly, brain mets)', 'Pivotal-trial criteria', 'Generalizable safety; heterogeneous efficacy.'],
            ['Sites', 'Largely community', 'Academic', 'Real-world practice conditions.'],
            ['Primary endpoint', 'Select high-grade TRAEs', 'Efficacy', 'Matched the question (safety in excluded groups).'],
            ['Embedded randomization', 'Continue vs stop at 1 year', 'None', 'Causal answer to a duration question.'],
            ['Randomization point', 'Landmark at 1 year', 'At start of treatment', 'Isolates duration effect; restricts population.'],
        ]),
        proscons(['Safety data in patients excluded from pivotal trials.', 'Randomized answer to a duration question at low cost.', 'Community-practice relevance.', 'Large cohort (> 1,400).'],
                 ['Single-arm main cohort; no comparator.', 'Landmark-selected randomized population.', 'Small randomized sample.', 'Open-label.']),
        ['Spigel DR, McCleod M, Jotte RM, et al. Safety, efficacy, and patient-reported health-related quality of life and symptom burden with nivolumab in patients with advanced non-small cell lung cancer, including patients aged 70 years or older or with poor performance status (CheckMate 153). J Thorac Oncol 2019;14:1628–39.',
         'Waterhouse DM, Garon EB, Chandler J, et al. Continuous versus 1-year fixed-duration nivolumab in previously treated advanced non-small-cell lung cancer: CheckMate 153. J Clin Oncol 2020;38:3863–73.'])

    # ---------------- ch39 Flatiron
    c39 = chapter('flatiron', 39, 'Phase IV · Real-world data · EHR-derived cohort · Regulatory science',
        'Flatiron Health real-world evidence · Checkpoint inhibitors in everyday NSCLC care',
        'Khozin S, Miksad RA, Adami J, et al. Cancer 2019;125:4019–32 · with FDA co-authors',
        [('Patients', '5,257', 'advanced NSCLC on PD-(L)1'), ('1L PD-(L)1 use', '0% → 42%', 'Q3 2014 → Q2 2017'), ('PD-L1 testing', '3% → 70%', 'Q3 2015 → Q2 2017'),
         ('Median OS', '9.3 mo', 'rwPFS 3.2 mo'), ('rwPFS–OS ρ', '0.75', 'patient-level correlation')],
        schem('Flatiron real-world study: data flow', [
            [B('Community and academic oncology practices', 'routine electronic health records')],
            [B('De-identified EHR-derived database', 'structured data + technology-enabled abstraction of unstructured notes', c='key')],
            [B('Cohort: advanced NSCLC treated with PD-(L)1 before July 2017', '≥ 6 months follow-up; N = 5,257', c='a1')],
            [B('Treatment patterns and testing over time', c='a3'), B('OS and real-world endpoints (rwPFS, rwTTP, rwTTNT, rwTTD)', c='a3')],
            [B('Correlation of real-world endpoints with OS', 'informs regulatory use of RWD', c='end')],
        ]),
        [('Data source', 'Flatiron Health nationwide de-identified EHR-derived database (US)'),
         ('Design', 'Retrospective, observational, multicentre cohort'),
         ('Population', '5,257 patients with advanced NSCLC who received PD-1/PD-L1 inhibitors before July 1, 2017, with ≥ 6 months of follow-up'),
         ('Outcomes', 'Treatment and testing patterns; OS; real-world PFS, time to progression, time to next treatment, time to discontinuation'),
         ('Key analysis', 'Patient-level correlation of each real-world intermediate endpoint with OS'),
         ('Collaboration', 'Co-authored with FDA scientists'),
         ('Outcome', 'Rapid uptake of immunotherapy and PD-L1 testing; rwPFS and rwTTD correlated moderately to strongly with OS')],
        bars('Practice change captured in real time', [('First-line PD-(L)1 inhibitor use', [('Q3 2014', 0, 2, None, ''), ('Q2 2017', 42, 1, None, '')]), ('PD-L1 testing', [('Q3 2015', 3, 2, None, ''), ('Q2 2017', 70, 1, None, '')])],
             note='Within three years of the first approvals, immunotherapy moved into the first line for 42% of patients and PD-L1 testing became routine. No trial could have documented this shift as it happened.')
        + km('Real-world OS and rwPFS in the same cohort (modeled)', 36, [
            dict(name='Overall survival', slot=1, median=9.3, endlab='median 9.3 mo'), dict(name='Real-world PFS', slot=3, median=3.2, endlab='median 3.2 mo')],
            xlabel='Months from start of PD-(L)1 therapy', note='Anchors: medians 9.3 and 3.2 months (95% CIs 8.9–9.8 and 3.1–3.3). Real-world outcomes were shorter than in pivotal trials, consistent with an older, sicker population and later-line use. Exponential fits.')
        + bars('How well do real-world endpoints track overall survival?', [(None, [('rwPFS', 0.75, 1, None, 'ρ = 0.75 (0.73–0.76)'), ('rwTTP', 0.60, 3, None, 'ρ = 0.60'), ('rwTTNT', 0.60, 3, None, 'ρ = 0.60 (n = 856)'), ('rwTTD', 0.81, 1, None, 'ρ = 0.81 (0.80–0.82)')])],
               xmax=1, unit='', step=0.25, note='Patient-level correlation with OS. Time to treatment discontinuation correlated best, but it reflects toxicity and patient choice as well as progression; rwPFS depends on how progression is abstracted from notes. Standardizing these endpoints is a prerequisite for regulatory use.'),
        col('EHR-derived studies capture adverse events incompletely; safety is not their strength. The analysis did identify subgroups under-represented in trials with worse outcomes, for example patients with hepatic dysfunction, which is the kind of signal that prompts targeted prospective study.'),
        [('Why real-world data fit.', 'Immunotherapy was adopted faster than any trial could track. EHR-derived data showed uptake, testing and outcomes across thousands of community patients within months, and tested whether practical endpoints could stand in for OS, a question that matters for using RWD in regulation.'),
         ('Why the FDA collaboration matters.', 'Developing and validating real-world endpoints with regulators is what turned EHR data from descriptive statistics into a candidate evidence source (FDA\'s 2018 RWE framework followed).')],
        ('confounding and measurement.', 'Retrospective EHR data carry confounding by indication, missing data and inconsistent outcome capture. Real-world progression is abstracted from clinicians\' notes rather than measured by RECIST. Without randomization, comparative effectiveness claims need strong assumptions.'),
        levers('the Flatiron study', 'RWD studies have no randomization lever; their levers are about data and definitions.', [
            ['Data source', 'EHR with human-abstracted unstructured data', 'Claims data', 'Clinical detail (PD-L1, progression); smaller than claims.'],
            ['Progression', 'Clinician-documented rwPFS', 'RECIST imaging review', 'Feasible at scale; less standardized.'],
            ['Cohort definition', 'Treated before July 2017, ≥ 6 months follow-up', 'All diagnosed patients', 'Clear exposure; immortal-time considerations.'],
            ['Analysis', 'Descriptive + endpoint correlation', 'Comparative effectiveness', 'Avoided causal claims the data could not support.'],
            ['Partnership', 'FDA co-authorship', 'Industry only', 'Regulatory relevance and methodological rigour.'],
        ]),
        proscons(['Very large, contemporary, community-based cohort.', 'Documents practice change as it happens.', 'Develops endpoints usable in real-world data.', 'Includes trial-excluded patients.'],
                 ['Confounding; no randomization.', 'Outcome definitions less standardized.', 'Incomplete adverse-event capture.', 'US-specific practice patterns.']),
        ['Khozin S, Miksad RA, Adami J, et al. Real-world progression, treatment, and survival outcomes during rapid adoption of immunotherapy for advanced non-small cell lung cancer. Cancer 2019;125:4019–32.',
         'Khozin S, Carson KR, Zhi J, et al. Real-world outcomes of patients with metastatic non-small cell lung cancer treated with programmed cell death protein 1 inhibitors in the year following U.S. regulatory approval. Oncologist 2019;24:648–56.',
         'US FDA. Framework for FDA\'s Real-World Evidence Program. 2018.'])

    # ---------------- compare: rule of three
    sizes = [('ELIANA (pivotal ALL)', 79), ('JULIET (pivotal NHL)', 115), ('CheckMate 153 randomized', 252), ('CIBMTR tisa-cel report', 410), ('CheckMate 153 cohort', 1426), ('Flatiron cohort', 5257)]
    grp = [(None, [(lab, round(100 * (1 - 0.05 ** (1 / n)), 2), 1 if n > 1000 else (3 if n > 200 else 2), None, f'n = {n:,}') for lab, n in sizes])]
    det = [(f'1 in {int(1/p):,}', p) for p in (0.01, 0.005, 0.002, 0.001)]
    det_rows = [[lab, f'{math.ceil(math.log(0.05) / math.log(1 - p)):,}'] for lab, p in det] + [['1 in 10,000', f'{math.ceil(math.log(0.05) / math.log(1 - 0.0001)):,}']]
    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Three kinds of evidence after approval</h2><div style="margin-top:16px"></div>' + col(
        'The CIBMTR registry follows every commercial CAR-T patient for years. CheckMate 153 enrolled the patients pivotal trials excluded and slipped a randomized question inside. Flatiron mined routine records to show what actually happened in practice. Each answers questions pivotal trials cannot, and each depends on a different defence against bias: completeness, embedded randomization, or scale with careful definitions.')
    comp += '<h3>At a glance</h3>' + table(['', 'CIBMTR registry', 'CheckMate 153', 'Flatiron RWE'], [
        ['Type', 'Mandatory prospective registry', 'Pragmatic Phase IIIb/IV trial + nested RCT', 'Retrospective EHR cohort'],
        ['Population', 'All commercial CAR-T recipients', 'Broad previously treated NSCLC', '5,257 NSCLC patients on PD-(L)1'],
        ['Randomization', 'None', 'Yes, for duration (n = 252)', 'None'],
        ['Follow-up', 'Up to 15 years', '≈ 2–3 years', 'Routine care, ≥ 6 months'],
        ['Main question', 'Real-world safety, effectiveness, late harms', 'Safety in excluded groups; treatment duration', 'Uptake, outcomes, real-world endpoints'],
        ['Key result', 'Outcomes match trials; less severe CRS', 'Similar safety; continuing beats stopping', 'Rapid adoption; rwPFS ρ 0.75 with OS'],
        ['Main limitation', 'No comparator', 'Landmark-selected randomization', 'Confounding, measurement'],
    ])
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'CIBMTR', 'CheckMate 153', 'Flatiron', 'Why move it', 'What it costs'], [
        ['Data collection (prospective trial)', '!Registry forms', 'Default', '!Retrospective EHR', 'Scale and completeness', 'Less control over quality'],
        ['Eligibility (strict)', '!None', '!Broad', '!All treated', 'Generalizability', 'Heterogeneity'],
        ['Randomization (yes)', '!None', 'Nested only', '!None', 'Feasibility', 'Confounding'],
        ['Duration (2–3 years)', '!Up to 15 years', 'Default', 'Variable', 'Late harms', 'Attrition'],
        ['Mandate (voluntary)', '!Regulatory requirement', 'Default', 'Default', 'Completeness', 'Burden on centres'],
    ])
    comp += '<h3>Why the field needs Phase IV designs</h3>' + col(
        '<b>Pivotal trials are too small for rare harms.</b> A trial of 100 patients cannot rule out a toxicity occurring in 3%. Registries of thousands can.',
        '<b>Approved drugs reach different patients.</b> Older, frailer and more comorbid patients receive them in practice. Pragmatic trials and RWD show whether benefit and safety carry over.',
        '<b>Some questions only arise after approval.</b> How long to treat, in what sequence, with what testing. Embedded randomization (CheckMate 153) is the efficient way to answer them causally.')
    comp += '<h3>Pros and cons side by side</h3>' + table(['', 'Mandatory registry', 'Pragmatic trial + nested RCT', 'Real-world data'], [
        ['Strength', 'Completeness, duration', 'Causal answer for the nested question', 'Scale, speed, practice patterns'],
        ['Weakness', 'No comparator', 'Small randomized subset', 'Confounding, measurement error'],
        ['Best for', 'Rare and late toxicity', 'Duration and strategy questions', 'Uptake, outcomes, endpoint development'],
        ['Regulatory role', 'Post-marketing requirements, REMS', 'Label and guideline updates', 'Supportive RWE; label expansions in selected cases'],
    ])
    comp += '<h3>How much can zero events rule out?</h3>' + col('Using the primer tool, the exact 95% upper bound on the rate of an event never observed shrinks with sample size. This is why rare toxicities appear only after approval.') + bars(
        'Upper 95% bound on an unseen event\'s rate, by database size', grp, xmax=4, unit='%', step=1,
        note='Rule of three: about 3/n. A pivotal trial of 79 patients cannot exclude a 3.7% rate of an unseen toxicity; a cohort of 5,000 can exclude rates above about 0.06%. Registries of tens of thousands (CIBMTR\'s CAR-T registry today) push the bound below 1 in 10,000.') + dtable(
        ['Event rarity', 'Patients to see ≥ 1 case with 95% probability'], det_rows, summary='Patients needed to detect a rare event')
    comp += '<h3>Overall impact</h3>' + table(['', 'CIBMTR registry', 'CheckMate 153', 'Flatiron RWE'], [
        ['On practice', 'Reassurance on real-world CAR-T effectiveness; earlier CRS management', 'Supported continuing PD-1 therapy beyond 1 year in responders', 'Documented immunotherapy adoption and outcomes in community care'],
        ['On regulation', 'Contributed to 2024 boxed warning on secondary T-cell malignancies', 'Safety in under-studied groups', 'Groundwork for FDA\'s RWE framework and real-world endpoints'],
        ['On methodology', 'Model for REMS-linked registries', 'Model for nested randomization in pragmatic trials', 'Validation of EHR-derived endpoints'],
        ['Lasting lesson', 'Completeness beats size alone', 'Randomize the open question, even late', 'Define endpoints before drawing conclusions'],
    ])
    comp += '<h3>Choosing a Phase IV approach · a short guide</h3>' + steplist([
        ('Rare or delayed harm:', 'mandatory registry with long follow-up; size with the tool.'),
        ('Effectiveness in excluded groups:', 'pragmatic single-arm cohort or RWD, with clear comparators to pivotal results.'),
        ('An open treatment-strategy question:', 'embed a randomization (duration, dose, sequencing).'),
        ('Practice patterns and endpoints:', 'EHR-derived RWD with validated definitions.'),
        ('Whatever the design,', 'pre-specify analyses, handle confounding transparently, and agree reporting with regulators.'),
    ]) + '</section>\n'

    _ifh, _ift = _infocus(13)
    body = primer + '</section>\n' + _ifh + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c37 + c38 + c39 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'Registries, pragmatic trials, RWD and a safety-database planner'),
           ('infocus', 'IN FOCUS', _ift[0], _ift[1]),
           ('cibmtr', 'CHAPTER 37', 'CIBMTR CAR-T registry', 'Mandatory, long-term'),
           ('checkmate-153', 'CHAPTER 38', 'CheckMate 153', 'Pragmatic cohort + duration RCT'),
           ('flatiron', 'CHAPTER 39', 'Flatiron RWE', 'EHR-derived NSCLC cohort'),
           ('compare', 'PART THREE', 'Across the volume', 'Variability, safety-database size and impact')]
    return page(13, 'Phase IV & Registries', 'VOLUME 13 OF 13 · AFTER APPROVAL', 'Phase IV · Pragmatic and Registry-Based Designs',
                'What happens after approval, read through the CIBMTR CAR-T registry, CheckMate 153\'s pragmatic cohort with an embedded duration trial, and Flatiron Health\'s real-world study of immunotherapy in lung cancer.',
                [('s1', 'Real-world / primary'), ('s3', 'Second measure'), ('s2', 'Pivotal trial / comparator')], toc, body, tool_js, ready)
