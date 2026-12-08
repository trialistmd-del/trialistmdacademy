import sys; sys.path.insert(0, './lib')
from tmd import *
from infocus import section as _infocus
import numpy as np, math
from scipy.stats import norm

def mams(alphas, omegas, hr, A, K, sims=40000, seed=5):
    p = A / (1 + A)
    e = [(norm.ppf(1 - a) + norm.ppf(w)) ** 2 / (p * (1 - p) * math.log(hr) ** 2) for a, w in zip(alphas, omegas)]
    e = [max(e[i], e[i - 1] if i else 0) for i in range(len(e))]
    c = [norm.ppf(1 - a) for a in alphas]; t = np.array(e) / e[-1]
    rho = A / (1 + A); rng = np.random.default_rng(seed); J = len(e)
    dt = np.diff(np.concatenate([[0], t]))
    U = np.cumsum(rng.standard_normal((sims, J)) * np.sqrt(dt), axis=1)
    V = np.cumsum(rng.standard_normal((sims, K, J)) * np.sqrt(dt), axis=2)
    Z = (math.sqrt(rho) * U[:, None, :] + math.sqrt(1 - rho) * V) / np.sqrt(t)
    passall = np.all(Z > np.array(c), axis=2)
    fwer = float(np.mean(passall.any(axis=1))); pwa = float(np.mean(passall[:, 0]))
    th = -math.log(hr) * math.sqrt(p * (1 - p) * e[-1])
    Z1 = (U + 0) / np.sqrt(t)  # reuse for single-arm power
    W = (rng.standard_normal((sims, J)) * np.sqrt(dt)).cumsum(axis=1)
    Zh = (W + th * t) / np.sqrt(t)
    power = float(np.mean(np.all(Zh > np.array(c), axis=1)))
    stop_h1 = [float(np.mean(np.all(Zh[:, :j + 1] > np.array(c[:j + 1]), axis=1))) for j in range(J)]
    W0 = (rng.standard_normal((sims, J)) * np.sqrt(dt)).cumsum(axis=1) / np.sqrt(t)
    stop_h0 = [float(np.mean(np.all(W0[:, :j + 1] > np.array(c[:j + 1]), axis=1))) for j in range(J)]
    return e, fwer, pwa, power, stop_h0, stop_h1

def build(ready):
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>Many arms, one control, and the freedom to drop losers</h2><div style="margin-top:16px"></div>' + col(
        'A multi-arm, multi-stage (MAMS) trial compares several research arms with one shared control arm, and looks at the data in stages. At each interim stage, every research arm is compared with control on an <b>intermediate outcome</b> (I-outcome), such as failure-free survival, that occurs sooner than the definitive outcome. Arms that do not beat a lenient threshold are dropped; the rest continue. Only at the final stage is the <b>definitive outcome</b> (D-outcome, usually overall survival) tested at the conventional significance level.',
        'Royston, Parmar and Qian\'s framework (implemented in the nstage software) specifies a one-sided α and a power ω for each stage. Early stages use large α (0.5, then 0.25) so that a good arm is almost never dropped by chance, while bad arms are usually stopped. Because arms share the control group, adding an arm costs far less than a new trial, and in a <b>platform</b> new arms can be added as old ones finish, against a contemporaneous control.',
        'Two relatives appear in this volume. A <b>factorial</b> design (PEACE-1) answers two questions at once by crossing two interventions, so every patient informs both. A <b>Bayesian outcome-adaptive platform</b> (ProBio) re-weights randomization toward the arms performing best within biomarker signatures.')
    primer += schem('The generic MAMS platform', [
        [B('Eligible population', 'randomized with fixed allocation (e.g. 2 control : 1 each research arm)', c='key')],
        [B('Control (SOC)', 'shared by all comparisons', c='a2'), B('Arm B', c='a1'), B('Arm C', c='a1'), B('Arm D', 'added later', c='a3')],
        [B('Stage 1 … J−1: I-outcome (e.g. failure-free survival)', 'lenient α; arms below threshold dropped', c='note')],
        [B('Final stage: D-outcome (overall survival)', 'conventional α (e.g. one-sided 0.025)', c='end')],
    ])
    primer += '<h3>Designing the stages</h3>' + col('The tool computes, for each stage, the events needed in each pairwise comparison and in the control arm, and the hazard ratio an arm must beat to continue. A simulation then gives each arm\'s overall power, its pairwise type I error, and the family-wise error rate across all research arms (which is lower than K × α because arms share the control).')
    primer += '''
  <form class="calc tool" id="t11" onsubmit="return false" aria-label="MAMS stage calculator">
    <div><label for="t11-K">Research arms (K)</label><input id="t11-K" type="number" min="1" max="10" step="1" value="5"></div>
    <div><label for="t11-A">Allocation: research per control (A)</label><select id="t11-A"><option value="0.5" selected>1 : 2 (STAMPEDE)</option><option value="0.7071">1 : √2</option><option value="1">1 : 1</option></select></div>
    <div><label for="t11-hr">Target hazard ratio</label><input id="t11-hr" type="number" min="0.4" max="0.95" step="0.01" value="0.75"></div>
    <div class="full"><label for="t11-a">One-sided α by stage (comma-separated; last = final)</label><input id="t11-a" type="text" value="0.5, 0.25, 0.1, 0.025"></div>
    <div class="full"><label for="t11-w">Power ω by stage</label><input id="t11-w" type="text" value="0.95, 0.95, 0.95, 0.9"></div>
    <div class="out full" id="t11-o" aria-live="polite"></div>
    <details class="steps full" open><summary>Stage-by-stage requirements</summary><div class="scroll" id="t11-tab"></div></details>
  </form>
  <p class="fnote">Pairwise events per stage: (z₁₋α + z_ω)² ÷ [p(1 − p)(ln HR)²], p = A/(1 + A); control-arm events ≈ pair events ÷ (1 + A). Stage statistics simulated as Brownian motion (20,000 trials); correlation between arms sharing a control is A/(1 + A). Simplification: the I-outcome and D-outcome are treated as one outcome with the same HR; nstage models their correlation explicitly.</p>'''
    primer += '<h3>Building a MAMS trial, step by step</h3>' + steplist([
        ('Choose the I-outcome.', 'It must occur earlier than the D-outcome and lie on its causal pathway, so a treatment with no I-outcome effect is unlikely to have a D-outcome effect (STAMPEDE: failure-free survival for OS).'),
        ('Set stage-wise α and ω.', 'Classic: α 0.5, 0.25, 0.1 then 0.025; ω 0.95 at interims. Lenient early α keeps good arms; high ω protects them from accidental dropping.'),
        ('Choose the allocation.', 'More patients on control (2:1) makes each comparison more efficient when there are many arms; the optimum is roughly √K control per research patient.'),
        ('Compute events per stage and the HR thresholds.', 'Use the tool. Interim analyses are triggered by control-arm I-outcome events.'),
        ('Decide on multiplicity.', 'Each comparison answers a separate question, so many MAMS trials control the pairwise error and report the family-wise error rather than adjusting for it. State which you are doing.'),
        ('Plan for new arms.', 'Added arms are compared only with controls randomized at the same time; the protocol must define how and when.'),
    ])
    tool_js = r'''
  (function(){ if(!$('t11')) return;
    function run(){
      var K=Math.round(num('t11-K')), A=parseFloat($('t11-A').value), hr=num('t11-hr'), o=$('t11-o');
      var al=$('t11-a').value.split(',').map(Number), om=$('t11-w').value.split(',').map(Number);
      if(!(K>=1&&hr>0&&hr<1)||al.length!==om.length||al.length<1||al.some(function(x){return !(x>0&&x<1);})||om.some(function(x){return !(x>0&&x<1);})){ o.innerHTML='<p>Need matching α and ω lists with values between 0 and 1, K ≥ 1 and 0 < HR < 1.</p>'; $('t11-tab').innerHTML=''; return; }
      var p=A/(1+A), J=al.length, e=[], c=[];
      for(var j=0;j<J;j++){ var ej=Math.pow(zq(1-al[j])+zq(om[j]),2)/(p*(1-p)*Math.pow(Math.log(hr),2)); e.push(Math.max(ej, j?e[j-1]:0)); c.push(zq(1-al[j])); }
      var t=e.map(function(x){return x/e[J-1];}), dt=t.map(function(x,i){return i?x-t[i-1]:x;}), rho=A/(1+A), u=rng(4242), S=12000, fw=0, pw=0, pa0=0, th=-Math.log(hr)*Math.sqrt(p*(1-p)*e[J-1]);
      for(var s=0;s<S;s++){ var U=0, Ucum=[], j2;
        for(j2=0;j2<J;j2++){ U+=rnorm(u)*Math.sqrt(dt[j2]); Ucum.push(U); }
        var any=false;
        for(var k=0;k<K;k++){ var V=0, ok=true; for(j2=0;j2<J;j2++){ V+=rnorm(u)*Math.sqrt(dt[j2]); var Z=(Math.sqrt(rho)*Ucum[j2]+Math.sqrt(1-rho)*V)/Math.sqrt(t[j2]); if(Z<=c[j2]){ ok=false; break; } } if(ok){ any=true; if(k===0) pa0++; } }
        if(any) fw++;
        var W=0, ok2=true; for(j2=0;j2<J;j2++){ W+=rnorm(u)*Math.sqrt(dt[j2]); var Zh=(W+th*t[j2])/Math.sqrt(t[j2]); if(Zh<=c[j2]){ ok2=false; break; } } if(ok2) pw++; }
      o.innerHTML='<div><b>'+fi(e[J-1])+'</b><span>pairwise events at final stage</span></div><div><b>'+fi(e[J-1]/(1+A))+'</b><span>control-arm events at final stage</span></div><div><b>'+pct(pw/S)+'</b><span>overall power per arm (HR '+hr+')</span></div><div><b>'+pct(pa0/S,2)+'</b><span>pairwise one-sided type I error</span></div><div><b>'+pct(fw/S,2)+'</b><span>family-wise error, '+K+' arms</span></div>';
      var h='<table class="ttab"><thead><tr><th>Stage</th><th>α</th><th>ω</th><th>Pair events</th><th>Control events</th><th>Continue if HR <</th></tr></thead><tbody>';
      for(var q=0;q<J;q++) h+='<tr><td>'+(q+1)+(q===J-1?' (final)':'')+'</td><td>'+al[q]+'</td><td>'+om[q]+'</td><td>'+fi(e[q])+'</td><td>'+fi(e[q]/(1+A))+'</td><td>'+f(Math.exp(-c[q]/Math.sqrt(e[q]*p*(1-p))),3)+'</td></tr>';
      $('t11-tab').innerHTML=h+'</tbody></table>';
    }
    bindTool('t11', run);
  })();
'''
    # ---------------- ch31 STAMPEDE
    c31 = chapter('stampede', 31, 'Phase II/III · MAMS platform · Shared control · Prostate cancer',
        'STAMPEDE · Two decades of questions against one control arm',
        'James ND, Sydes MR, Clarke NW, et al. Lancet 2016;387:1163–77 · James ND, de Bono JS, Spears MR, et al. N Engl J Med 2017;377:338–51 · NCT00268476',
        [('Enrolled', '≈ 12,000', 'men, 2005–2023'), ('Docetaxel', 'HR 0.78', 'OS; median 81 vs 71 mo'), ('Zoledronic acid', 'HR 0.94', 'OS; not significant'),
         ('Abiraterone', 'HR 0.63', 'OS; 3-yr 83% vs 76%'), ('Celecoxib', 'Dropped', 'at interim on FFS')],
        schem('STAMPEDE: patient flow and decision points', [
            [B('High-risk locally advanced or metastatic prostate cancer', 'starting long-term ADT')],
            [B('Randomized: 2 control : 1 each research arm', c='key')],
            [B('A: SOC (ADT ± RT)', c='a2'), B('B: + zoledronic acid', c='a1'), B('C: + docetaxel', c='a1'), B('D: + celecoxib', c='a1'), B('E/F: + ZA + docetaxel / celecoxib', c='a1'), B('G: + abiraterone', '(added 2011)', c='a3')],
            [B('Interim stages on failure-free survival', 'α 0.5 → 0.25 → 0.1; arms dropped if not promising', c='note')],
            [B('Final: overall survival (one-sided α 0.025)', 'later arms: enzalutamide, metformin, transdermal oestradiol, RT to primary…', c='end')],
        ]),
        [('Indication', 'High-risk locally advanced, node-positive or metastatic hormone-naïve prostate cancer starting long-term ADT'),
         ('Phase / design', 'Multi-arm, multi-stage platform with a shared control arm; arms added and closed over time'),
         ('Allocation', '2:1 control to each research arm (original comparisons)'),
         ('I-outcome / D-outcome', 'Failure-free survival at interim stages; overall survival at the final stage'),
         ('Docetaxel comparison', '2,962 men in arms A, B, C, E (Lancet 2016)'),
         ('Abiraterone comparison', '1,917 men, arm G vs contemporaneous control (NEJM 2017)'),
         ('Outcome', 'Docetaxel and abiraterone both improved OS and became standards; zoledronic acid and celecoxib did not')],
        forest('Overall survival vs SOC for selected STAMPEDE comparisons', [
            ('Docetaxel (arm C)', 'Lancet 2016', 0.78, 0.66, 0.93, 1), ('Zoledronic acid (arm B)', 'Lancet 2016', 0.94, 0.79, 1.11, 3),
            ('Zoledronic acid + docetaxel (arm E)', 'Lancet 2016', 0.82, 0.69, 0.97, 1), ('Abiraterone (arm G)', 'NEJM 2017', 0.63, 0.52, 0.76, 1)],
            left='Favours research arm', right='Favours SOC', lo=0.4, hi=1.5, ticks=[0.5, 1],
            note='Each comparison uses only contemporaneously randomized controls. Abiraterone\'s failure-free-survival HR was 0.29 (0.25–0.34): the I-outcome moved far more than OS, as expected.')
        + bars('Abiraterone (arm G): 3-year overall survival', [(None, [('ADT + abiraterone', 83, 1, None, ''), ('ADT alone', 76, 2, None, '')])], xmax=100,
               note='James 2017. Upfront abiraterone joined upfront docetaxel as a standard for high-risk, newly diagnosed disease.'),
        col('Each comparison reported its own toxicity. Docetaxel raised grade 3–5 adverse events from 32% to 52%, mainly neutropenia-related; abiraterone (with prednisolone) added hypertension, hypokalaemia, liver-enzyme rises and cardiovascular events, with grade 3–5 adverse events in 47% vs 33% of men. The shared control arm also provided long-term data on ADT toxicity itself.'),
        [('Why a MAMS platform fit.', 'Prostate cancer had many plausible add-on therapies to test against the same evolving ADT backbone. STAMPEDE let each be answered against a shared control, with weak arms (celecoxib) dropped early on failure-free survival, at a fraction of the cost of separate trials.'),
         ('Why failure-free survival as the I-outcome.', 'FFS events (PSA, local, nodal or distant failure) occur years before deaths, so interim decisions could be made early. A treatment that does not delay failure is unlikely to improve survival, which justifies dropping on FFS.')],
        ('a moving control.', 'Over nearly twenty years, "standard of care" changed (docetaxel and abiraterone themselves became standard). Arms recruited in different eras are not directly comparable; only contemporaneous control comparisons are valid.'),
        levers('STAMPEDE', 'STAMPEDE is the reference MAMS platform. Its levers define the design class.', [
            ['Allocation', '2:1 control : each research arm', '1:1', 'More efficient with many arms sharing control.'],
            ['I-outcome', 'Failure-free survival', 'OS at every stage', 'Early, cheap dropping of weak arms.'],
            ['Stage α', '0.5 → 0.25 → 0.1 → 0.025', 'Single final analysis', 'Good arms rarely lost; bad arms stopped.'],
            ['New arms', 'Added by amendment against contemporaneous control', 'Fixed set', 'Long-lived infrastructure; era effects.'],
            ['Multiplicity', 'Pairwise error controlled per comparison', 'Family-wise correction', 'Each question answered at its own α.'],
        ]),
        proscons(['Many questions per patient enrolled.', 'Early dropping of ineffective arms.', 'Practice-changing results (docetaxel, abiraterone).', 'Durable infrastructure (> 11,000 men).'],
                 ['Era effects as SOC evolves.', 'Complex governance and analysis.', 'Open-label for most comparisons.', 'Family-wise error not controlled across arms.']),
        ['James ND, Sydes MR, Clarke NW, et al. Addition of docetaxel, zoledronic acid, or both to first-line long-term hormone therapy in prostate cancer (STAMPEDE). Lancet 2016;387:1163–77.',
         'James ND, de Bono JS, Spears MR, et al. Abiraterone for prostate cancer not previously treated with hormone therapy. N Engl J Med 2017;377:338–51.',
         'Royston P, Parmar MKB, Qian W. Novel designs for multi-arm clinical trials with survival outcomes with an application in ovarian cancer. Stat Med 2003;22:2239–56.',
         'Sydes MR, Parmar MKB, Mason MD, et al. Flexible trial design in practice — stopping arms for lack-of-benefit and adding research arms mid-trial in STAMPEDE. Trials 2012;13:168.'])

    # ---------------- ch32 PEACE-1
    c32 = chapter('peace-1', 32, 'Phase III · 2 × 2 factorial · Open-label',
        'PEACE-1 · Two questions, one population',
        'Fizazi K, Foulon S, Carles J, et al. Lancet 2022;399:1695–707 · NCT01957436',
        [('Randomized', '1,173', '77 sites, 7 countries'), ('Design', '2 × 2', 'abiraterone × radiotherapy'), ('rPFS (ADT + docetaxel)', 'HR 0.50', '4.5 vs 2.0 years'),
         ('OS (ADT + docetaxel)', 'HR 0.75', '95.1% CI 0.59–0.95'), ('Radiotherapy', 'No OS gain', 'fewer serious GU events')],
        schem('PEACE-1: patient flow and decision points', [
            [B('De novo metastatic castration-sensitive prostate cancer', 'SOC: ADT alone or ADT + docetaxel (investigator choice)')],
            [B('Randomized 1:1:1:1 (2 × 2 factorial)', c='key')],
            [B('SOC', c='a2'), B('SOC + radiotherapy', c='a3'), B('SOC + abiraterone', c='a1'), B('SOC + RT + abiraterone', c='a1')],
            [B('Abiraterone question: pooled over RT (no interaction found)', 'analysed in all patients, then in the ADT + docetaxel population', c='note')],
            [B('Co-primary: radiographic PFS and overall survival', c='end')],
        ]),
        [('Indication', 'De novo metastatic castration-sensitive prostate cancer'),
         ('Phase / design', 'Phase III, open-label, randomized, 2 × 2 factorial'),
         ('Sample size', '1,173 enrolled, 1,172 analysed (SOC 296, SOC + RT 293, SOC + abiraterone 292, SOC + RT + abiraterone 291)'),
         ('Factors', 'Abiraterone 1,000 mg + prednisone 5 mg BID (yes/no) × radiotherapy to the prostate 74 Gy (yes/no)'),
         ('Standard of care', 'ADT alone or with docetaxel 75 mg/m² q3w (docetaxel allowed from 2015; 710 men received it)'),
         ('Co-primary endpoints', 'Radiographic PFS and overall survival'),
         ('Outcome', 'Abiraterone improved rPFS and OS, including on top of ADT + docetaxel (triplet); radiotherapy did not improve OS')],
        km('Radiographic PFS in the ADT + docetaxel population (modeled)', 84, [
            dict(name='+ abiraterone', slot=1, median=4.5 * 12, endlab='median 4.5 yr'), dict(name='SOC', slot=2, median=2.0 * 12, endlab='median 2.0 yr')],
            xlabel='Months since randomization', note='Anchors: median rPFS 4.5 vs 2.0 years; HR 0.50 (99.9% CI 0.34–0.71). Exponential fits.')
        + forest('Abiraterone effect by population and endpoint', [
            ('rPFS · ADT + docetaxel', 'n = 710; 99.9% CI', 0.50, 0.34, 0.71, 1), ('OS · ADT + docetaxel', 'n = 710; 95.1% CI', 0.75, 0.59, 0.95, 1), ('OS · overall population', 'n = 1,172; 95.1% CI', 0.82, 0.69, 0.98, 3)],
            left='Favours abiraterone', right='Favours SOC', lo=0.3, hi=1.5, ticks=[0.5, 1],
            note='The factorial analysis pooled the RT and no-RT arms because adjusted Cox models showed no abiraterone × radiotherapy interaction.'),
        col('Adding abiraterone to ADT + docetaxel modestly increased toxicity, mostly hypertension; the triplet did not add meaningful haematological toxicity beyond docetaxel itself. Radiotherapy to the primary reduced serious genitourinary events (local complications) even without a survival benefit, an outcome only a factorial design could show alongside the systemic question.'),
        [('Why a factorial design fit.', 'Two biologically independent questions (intensify systemic therapy; treat the primary) needed answering in the same population at the same time. Crossing them meant every patient contributed to both main effects, roughly halving the sample size versus two separate trials, provided the treatments do not interact.'),
         ('Why the backbone was allowed to vary.', 'Docetaxel became standard during accrual. Allowing it, and pre-specifying the ADT + docetaxel population as a population of interest, turned a moving standard into the trial\'s most important result: the triplet.')],
        ('interaction and backbone shift.', 'Factorial efficiency depends on no interaction. Abiraterone\'s effect was assessed both overall and in the docetaxel population because the backbone changed during the trial, and subgroup estimates by backbone deserve caution. Open-label design adds bias risk to rPFS.'),
        levers('PEACE-1', 'The factorial structure gives PEACE-1 different levers from a MAMS platform.', [
            ['Structure', '2 × 2 factorial', 'Two separate trials', 'About half the patients for two answers.'],
            ['Interaction', 'Tested; none found, so pooled', 'Assume none', 'Justified pooling; low power to detect interaction.'],
            ['Backbone', 'ADT ± docetaxel (investigator choice)', 'Fixed ADT', 'Produced the triplet answer; heterogeneous control.'],
            ['Blinding', 'Open-label', 'Placebo-controlled', 'Feasible with RT; bias risk for rPFS.'],
            ['Endpoints', 'Co-primary rPFS and OS', 'OS only', 'Earlier answer with OS confirmation.'],
        ]),
        proscons(['Two questions for the price of about one.', 'Established triplet therapy (ADT + docetaxel + abiraterone).', 'Showed local benefits of RT despite no OS gain.', 'Pragmatic backbone mirrored practice.'],
                 ['Depends on no interaction.', 'Backbone shift complicates populations.', 'Open-label.', 'RT effect possibly confined to low-volume disease.']),
        ['Fizazi K, Foulon S, Carles J, et al. Abiraterone plus prednisone added to androgen deprivation therapy and docetaxel in de novo metastatic castration-sensitive prostate cancer (PEACE-1): a multicentre, open-label, randomised, phase 3 study with a 2 × 2 factorial design. Lancet 2022;399:1695–707.',
         'Bossi A, Foulon S, Maldonado X, et al. Efficacy and safety of prostate radiotherapy in de novo metastatic castration-sensitive prostate cancer (PEACE-1). Lancet 2024;404:2065–76.'])

    # ---------------- ch33 ProBio
    c33 = chapter('probio', 33, 'Phase III · Bayesian outcome-adaptive platform · ctDNA signatures',
        'ProBio · Outcome-adaptive randomization by ctDNA signature',
        'De Laere B, Crippa A, Discacciati A, et al. Nat Med 2024;30:3291–302 · Protocol: De Laere B, et al. Eur Urol Focus 2022;8:1617–21 · NCT03903835',
        [('Setting', 'mCRPC', 'ARPI-naïve'), ('Biomarker', 'ctDNA', '+ germline, before each line'), ('ARPI vs taxane', '11.1 vs 6.9', 'mo to no longer clinically benefiting'),
         ('ARPI vs physician\'s choice', '11.1 vs 7.4', 'months'), ('TP53-altered', 'No difference', 'ARPI ≈ taxane')],
        schem('ProBio: patient flow and decision points', [
            [B('Metastatic castration-resistant prostate cancer', 'Sweden, Belgium, Norway and others')],
            [B('ctDNA + germline profiling before randomization', 'assigned to pre-specified biomarker signatures', c='key')],
            [B('Physician\'s choice', 'control', c='a2'), B('ARPI', 'abiraterone or enzalutamide', c='a1'), B('Taxane', 'docetaxel or cabazitaxel', c='a3')],
            [B('Bayesian model updates randomization probabilities within each signature', c='note')],
            [B('Arm graduates in a signature when posterior probability of benefit is high', 'primary: time to no longer clinically benefiting (NLCB)', c='end')],
        ]),
        [('Indication', 'Metastatic castration-resistant prostate cancer'),
         ('Phase / design', 'Outcome-adaptive, randomized, multi-arm, biomarker-driven platform (Bayesian)'),
         ('Biomarkers', 'Serial ctDNA and germline DNA profiling at each treatment decision; pre-specified signatures (e.g. "all", TP53-altered, AR-altered, DNA-repair deficient)'),
         ('Arms', 'Physician\'s choice (control); androgen receptor pathway inhibitors; taxanes (more classes added later)'),
         ('Primary endpoint', 'Progression-free survival defined as time to no longer clinically benefiting (PCWG3)'),
         ('Outcome', 'ARPIs graduated in the "all" signature with about 50% longer time to NLCB than taxanes or physician\'s choice; no ARPI–taxane difference in TP53-altered disease')],
        bars('Median time to no longer clinically benefiting (signature "all")', [(None, [('ARPI', 11.1, 1, None, 'abiraterone or enzalutamide'), ('Taxane', 6.9, 3, None, 'docetaxel or cabazitaxel'), ('Physician\'s choice', 7.4, 2, None, 'control')])],
             xmax=12, unit=' mo', step=3, note='De Laere 2024. ARPIs also showed an overall-survival advantage. The benefit differed across ctDNA signatures; in TP53-altered disease ARPIs and taxanes performed similarly.'),
        col('All arms used approved drugs with known toxicity: fatigue, hypertension and hypokalaemia with ARPIs; neutropenia, neuropathy and fatigue with taxanes. The adaptive design\'s safety implication is indirect: fewer patients are randomized to arms that the data show are inferior in their signature.'),
        [('Why an outcome-adaptive platform fit.', 'The question was not whether a new drug works but which of several approved classes suits which molecularly defined patient. Continuously updating randomization within signatures uses accumulating evidence to treat later patients better, and graduates a class in a signature when the evidence is strong.'),
         ('Why ctDNA.', 'Repeat tissue biopsies in mCRPC (often bone-predominant) are difficult. Plasma ctDNA allows profiling before every treatment line and assigning signatures in real time.')],
        ('drift and small strata.', 'Adaptive allocation depends on timely, standardized ctDNA results; noisy early data can shift allocation before signals stabilize, and per-signature sample sizes are smaller than the overall trial suggests. Patients without detectable ctDNA were not the focus of the main analysis.'),
        levers('ProBio', 'ProBio applies the platform idea to choosing among approved treatments, with adaptation in place of staged dropping.', [
            ['Adaptation', 'Outcome-adaptive randomization within signatures', 'Fixed allocation with interim dropping (MAMS)', 'Treats later patients better; harder inference.'],
            ['Biomarker', 'Serial ctDNA + germline', 'Tissue biopsy', 'Feasible repeated profiling; requires detectable ctDNA.'],
            ['Arms', 'Approved drug classes', 'Investigational drugs', 'Directly changes practice; no new drug registration.'],
            ['Endpoint', 'Time to no longer clinically benefiting', 'Radiographic PFS', 'Pragmatic, PCWG3-aligned; less standardized.'],
            ['Control', 'Physician\'s choice', 'Fixed standard regimen', 'Real-world comparator; heterogeneous.'],
        ]),
        proscons(['Answers "which drug for which patient" among approved options.', 'Liquid biopsy at every decision.', 'Adaptive allocation benefits trial patients.', 'Self-learning infrastructure for future arms.'],
                 ['Signature strata small.', 'Adaptive randomization complicates frequentist inference.', 'ctDNA-negative patients underrepresented.', 'Open-label with a pragmatic endpoint.']),
        ['De Laere B, Crippa A, Discacciati A, et al. Androgen receptor pathway inhibitors and taxanes in metastatic prostate cancer: an outcome-adaptive randomized platform trial. Nat Med 2024;30:3291–302.',
         'De Laere B, Crippa A, Discacciati A, et al. Clinical trial protocol for ProBio: an outcome-adaptive and randomised multiarm biomarker-driven study in patients with metastatic prostate cancer. Eur Urol Focus 2022;8:1617–21.'])

    # ---------------- compare: MAMS vs separate trials, computed
    al = [0.5, 0.25, 0.1, 0.025]; om = [0.95, 0.95, 0.95, 0.9]
    e, fwer, pwa, power, s0, s1 = mams(al, om, 0.75, 0.5, 5)
    p = 0.5 / 1.5
    grp = []
    rows = []
    for K in (1, 2, 3, 5):
        # patients ∝ events; MAMS final: control events = e/(1.5), research arm events = e*0.5/1.5 each
        ctrl = e[-1] / 1.5; res = e[-1] * 0.5 / 1.5
        mams_total = ctrl + K * res
        sep = K * (norm.ppf(0.975) + norm.ppf(0.9)) ** 2 / (0.25 * math.log(0.75) ** 2)
        grp.append((f'{K} research arm{"s" if K > 1 else ""}', [('MAMS (max)', round(mams_total), 1, None, 'shared control, all arms reach final stage'), ('Separate trials', round(sep), 2, None, '1:1, 90% power each')]))
        rows.append([str(K), f'{round(mams_total):,}', f'{round(sep):,}', f'{100 * (1 - mams_total / sep):.0f}%'])
    stop_rows = [[f'Stage {j + 1}', f'{100 * (1 - s0[j]):.0f}%', f'{100 * (1 - s1[j]):.1f}%'] for j in range(4)]
    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Three ways to ask many questions in one phase III</h2><div style="margin-top:16px"></div>' + col(
        'STAMPEDE asked questions one after another against a shared, staged control. PEACE-1 asked two questions simultaneously by crossing them. ProBio let the data re-weight randomization among existing treatments by biomarker signature. All three got more answers per patient than a conventional two-arm trial; they differ in what they assume and what they can claim.')
    comp += '<h3>At a glance</h3>' + table(['', 'STAMPEDE', 'PEACE-1', 'ProBio'], [
        ['Structure', 'MAMS platform, shared control', '2 × 2 factorial', 'Bayesian outcome-adaptive platform'],
        ['Setting', 'Hormone-naïve high-risk / metastatic', 'De novo metastatic castration-sensitive', 'Metastatic castration-resistant'],
        ['Allocation', 'Fixed 2:1 control : research', 'Fixed 1:1:1:1', 'Adaptive by signature'],
        ['Early decisions', 'Drop arms on FFS at interim stages', 'None (fixed)', 'Re-weight allocation; graduate by signature'],
        ['N', '> 11,000 over 20 years', '1,173', 'Hundreds of randomizations (ongoing)'],
        ['Key answers', 'Docetaxel, abiraterone improve OS; ZA, celecoxib do not', 'Triplet improves OS; RT no OS gain', 'ARPIs beat taxanes in most ctDNA-positive patients'],
        ['Main assumption', 'I-outcome predicts D-outcome', 'No interaction between factors', 'Model and signatures are valid'],
    ])
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'STAMPEDE', 'PEACE-1', 'ProBio', 'Why move it', 'What it costs'], [
        ['Arms (two)', '!Many, added over time', '!Four (2 × 2)', '!Three + new classes', 'More answers per patient', 'Complexity'],
        ['Allocation (1:1 fixed)', '!2:1 control', 'Default (1:1:1:1)', '!Outcome-adaptive', 'Efficiency or patient benefit', 'Inference complexity'],
        ['Interim decisions (none)', '!Staged dropping on FFS', 'Default', '!Continuous Bayesian', 'Stop losers early', 'Needs valid intermediate outcome / model'],
        ['Biomarker (none)', 'Default', 'Default', '!ctDNA signatures', 'Personalize class choice', 'Assay logistics'],
        ['Duration (finite)', '!Perpetual platform', 'Default', '!Platform', 'Reuse infrastructure', 'Era effects'],
    ])
    comp += '<h3>Why the field needs these designs</h3>' + col(
        '<b>Too many questions for two-arm trials.</b> Prostate cancer alone has had dozens of plausible add-on therapies. MAMS platforms answer them faster and with fewer patients per answer.',
        '<b>Combinations need factorial thinking.</b> When two independent interventions are both candidates, a factorial design tests each and their combination at once, and checks whether they interact.',
        '<b>Choosing among approved drugs is a real question.</b> Many patients face several approved options with no head-to-head evidence; adaptive platforms like ProBio supply it, personalized by biomarker.')
    comp += '<h3>Pros and cons side by side</h3>' + table(['', 'MAMS (STAMPEDE)', 'Factorial (PEACE-1)', 'Adaptive platform (ProBio)'], [
        ['Efficiency source', 'Shared control + early dropping', 'Each patient answers two questions', 'Allocation follows evidence'],
        ['Key risk', 'Era effects; invalid I-outcome', 'Interaction between factors', 'Model misspecification, drift'],
        ['Inference', 'Pairwise frequentist', 'Main effects (frequentist)', 'Bayesian posterior by signature'],
        ['Best for', 'Many add-on candidates over time', 'Two independent interventions now', 'Choosing among existing options by biomarker'],
    ])
    comp += '<h3>What a shared control and staged dropping buy</h3>' + col(f'Using the primer tool with STAMPEDE-like settings (allocation 1 research : 2 control, HR 0.75, α 0.5 → 0.25 → 0.1 → 0.025, ω 0.95 → 0.9), each comparison needs about {round(e[-1]):,} pairwise events at the final stage. Overall power per arm is {100*power:.0f}%, pairwise type I error {100*pwa:.2f}%, and family-wise error across five arms {100*fwer:.1f}%. The chart compares the maximum total events with running separate 1:1 trials at 90% power.') + bars(
        'Maximum total events: MAMS with shared control vs separate two-arm trials', grp, xmax=2500, unit='', step=500, legend=[('s1', 'MAMS'), ('s2', 'Separate trials')],
        note='Events scale roughly with patients. MAMS totals are maxima (if every arm reaches the final stage); dropping arms early cuts them further. The single-arm case shows the cost of 2:1 allocation without the benefit of sharing.') + dtable(['Research arms', 'MAMS max events', 'Separate trials events', 'Saving'], rows) + dtable(
        ['Stage', 'Ineffective arm (HR 1.0) still in trial after stage', 'Effective arm (HR 0.75) dropped by end of stage'], stop_rows, summary='Arm survival through the stages')
    comp += '<h3>Overall impact</h3>' + table(['', 'STAMPEDE', 'PEACE-1', 'ProBio'], [
        ['On practice', 'Upfront docetaxel and abiraterone; RT to primary for low-volume disease (arm H)', 'Triplet therapy (ADT + docetaxel + ARPI)', 'Supports ARPIs before taxanes in ctDNA-positive mCRPC'],
        ['On methodology', 'Defined the MAMS platform; nstage software', 'Showed factorial design in modern Phase III', 'First outcome-adaptive biomarker platform in prostate cancer'],
        ['On later trials', 'Template for many platforms (e.g. RAMPART, Add-Aspirin, RECOVERY)', 'Factorial designs in radiotherapy/systemic questions', 'Liquid-biopsy-driven adaptive platforms'],
        ['Lasting lesson', 'Compare only with contemporaneous controls', 'Check for interaction before pooling', 'Signatures matter (TP53)'],
    ])
    comp += '<h3>Choosing a multi-question design · a short guide</h3>' + steplist([
        ('Many candidate add-ons over time, one backbone:', 'MAMS platform with a valid I-outcome.'),
        ('Two independent interventions to test now:', 'factorial, with a pre-specified interaction test and enough power to detect a meaningful interaction.'),
        ('Several existing options and a credible biomarker:', 'outcome-adaptive platform with pre-specified signatures.'),
        ('Size each stage with the tool', 'and report pairwise and family-wise error.'),
        ('Pre-specify how new arms use controls', '(contemporaneous only) and how standards-of-care changes are handled.'),
    ]) + '</section>\n'

    _ifh, _ift = _infocus(11)
    body = primer + '</section>\n' + _ifh + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c31 + c32 + c33 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'MAMS stages, factorials, adaptive platforms and a stage calculator'),
           ('infocus', 'IN FOCUS', _ift[0], _ift[1]),
           ('stampede', 'CHAPTER 31', 'STAMPEDE', 'MAMS platform, prostate cancer'),
           ('peace-1', 'CHAPTER 32', 'PEACE-1', '2 × 2 factorial, mCSPC'),
           ('probio', 'CHAPTER 33', 'ProBio', 'Outcome-adaptive ctDNA platform'),
           ('compare', 'PART THREE', 'Across the volume', 'Variability, shared-control economics and impact')]
    return page(11, 'MAMS Platforms', 'VOLUME 11 OF 13 · CONFIRMATION', 'Phase III · Multi-Arm Multi-Stage Platform Trials',
                'Phase III designs that answer many questions at once, read through STAMPEDE\'s shared-control platform, PEACE-1\'s factorial, and ProBio\'s outcome-adaptive randomization, all in prostate cancer.',
                [('s1', 'Research arm'), ('s3', 'Second research arm / measure'), ('s2', 'Control / separate trials')], toc, body, tool_js, ready)
