import sys; sys.path.insert(0, './lib')
from tmd import *
from infocus import section as _infocus
from scipy.stats import norm, binom
from scipy import integrate
import math

def biv(c1, c2, rho):
    f = lambda z: norm.pdf(z) * norm.sf((c2 - rho * z) / math.sqrt(1 - rho * rho))
    return integrate.quad(f, c1, 12)[0]

def seamless(e1, a1, e2, a2, hr, p=0.5):
    c1, c2 = norm.ppf(1 - a1), norm.ppf(1 - a2); rho = math.sqrt(e1 / e2)
    d1 = -math.log(hr) * math.sqrt(e1 * p * (1 - p)); d2 = -math.log(hr) * math.sqrt(e2 * p * (1 - p))
    pc = norm.sf(c1 - d1)
    f = lambda z: norm.pdf(z - d1) * norm.sf((c2 - d2 - rho * (z - d1)) / math.sqrt(1 - rho * rho))
    pw = integrate.quad(f, c1, 12)[0]
    return pc, pw, e1 + pc * (e2 - e1)

def build(ready):
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>Removing the gap between Phase II and Phase III</h2><div style="margin-top:16px"></div>' + col(
        'In conventional development, a Phase II trial ends, its data are analysed, a Phase III protocol is written and approved, and recruitment starts again under a new number. That gap often lasts one to two years, and the Phase II patients do not count toward the confirmatory answer. A <b>seamless Phase II/III</b> design writes both stages into one protocol. A randomized comparison begins at Phase II scale; at a pre-specified interim analysis on an early endpoint or an early look at the primary endpoint, it either stops for lack of benefit or continues, without pause, to a Phase III-sized analysis in which stage-1 patients are counted.',
        'Because the same patients contribute to both looks, the two test statistics are correlated (ρ = √(events at interim ÷ events at final)). That correlation is what makes the design efficient, and it must be accounted for in the type I error. A lenient interim threshold (one-sided α<sub>1</sub> of 0.10–0.30) drops clearly inactive treatments early while rarely stopping effective ones.',
        'When several molecularly defined sub-trials run seamlessly under one infrastructure, the result is a seamless umbrella (FOCUS4). The other two trials in this volume use the same "start small, expand if promising" logic in different ways: the National Lung Matrix Trial with Bayesian single-arm cohorts, and TAPUR with a pragmatic Simon-type rule in routine practice.')
    primer += schem('The generic seamless Phase II/III structure', [
        [B('Randomize: experimental vs control', 'one protocol, one population', c='key')],
        [B('Stage 1 (Phase II scale)', 'interim analysis at e₁ events, lenient threshold α₁', c='a1')],
        [B('HR not small enough', 'stop for lack of benefit', c='a2'), B('HR below threshold', 'continue without pause', c='a3')],
        [B('Stage 2 (Phase III scale)', 'stage-1 patients included; final analysis at e₂ events, α₂', c='a1')],
        [B('Confirmatory result for registration', c='end')],
    ])
    primer += '<h3>Operating characteristics of a seamless design</h3>' + col('The tool computes the interim hazard-ratio threshold, the probability of continuing under no effect and under the target effect, the overall power and type I error (using the correlation between stages), and the expected number of events, and compares them with running Phase II and Phase III as separate trials.')
    primer += '''
  <form class="calc tool" id="t9" onsubmit="return false" aria-label="Seamless Phase II/III calculator">
    <div><label for="t9-e1">Interim events (stage 1)</label><input id="t9-e1" type="number" min="10" step="5" value="120"></div>
    <div><label for="t9-a1">Interim one-sided α₁ (lenient)</label><input id="t9-a1" type="number" min="0.01" max="0.5" step="0.01" value="0.25"></div>
    <div><label for="t9-e2">Final events</label><input id="t9-e2" type="number" min="20" step="10" value="330"></div>
    <div><label for="t9-a2">Final one-sided α₂</label><input id="t9-a2" type="number" min="0.001" max="0.1" step="0.005" value="0.025"></div>
    <div><label for="t9-hr">True hazard ratio under the alternative</label><input id="t9-hr" type="number" min="0.3" max="0.99" step="0.01" value="0.70"></div>
    <div><label for="t9-r">Allocation</label><select id="t9-r"><option value="0.5" selected>1:1</option><option value="0.6667">2:1</option></select></div>
    <div class="out full" id="t9-o" aria-live="polite"></div>
    <details class="steps full" open><summary>Seamless vs separate trials</summary><div class="scroll" id="t9-tab"></div></details>
  </form>
  <p class="fnote">Log-rank statistics as correlated normals with information proportional to events × p(1 − p). Overall type I error and power from the bivariate normal (numerical integration). "Separate trials" assumes a Phase II with e₁ events at α₁, then, if positive, an independent Phase III with e₂ events at α₂.</p>'''
    primer += '<h3>Designing a seamless Phase II/III, step by step</h3>' + steplist([
        ('Choose the stage-1 decision endpoint.', 'The same primary endpoint at fewer events (FOCUS4: PFS) or an intermediate endpoint (MAMS designs, Volume 11: failure-free survival).'),
        ('Set a lenient interim threshold.', 'α₁ of 0.10–0.30 drops drugs with little or no effect while rarely stopping a good one. Use the tool to check P(continue | target effect) is ≥ 90%.'),
        ('Fix the final analysis.', 'Final events and α₂ as for a Phase III. Because inactive arms are often stopped early, the final α can usually stay near the nominal value.'),
        ('Pre-specify everything at the start.', 'Regulators accept stage-1 data in the confirmatory analysis only if the adaptation rules were fixed in advance and the interim results were kept confidential.'),
        ('Keep the sponsor blinded.', 'An independent data monitoring committee sees interim results; leaking them would compromise stage 2.'),
        ('Plan for parallel sub-trials if biomarkers matter.', 'Each molecular cohort can run its own seamless pathway under one infrastructure (FOCUS4).'),
    ])
    tool_js = r'''
  (function(){ if(!$('t9')) return;
    function bivUp(c1,c2,d1,d2,rho){ var n=400, hi=c1+12, h=(hi-c1)/n, s=0, sr=Math.sqrt(1-rho*rho);
      for(var i=0;i<=n;i++){ var z=c1+i*h, w=(i===0||i===n)?1:(i%2?4:2); s+=w*Math.exp(-0.5*(z-d1)*(z-d1))/Math.sqrt(2*Math.PI)*(1-Phi((c2-d2-rho*(z-d1))/sr)); } return s*h/3; }
    function run(){
      var e1=num('t9-e1'), a1=num('t9-a1'), e2=num('t9-e2'), a2=num('t9-a2'), hr=num('t9-hr'), p=parseFloat($('t9-r').value), o=$('t9-o');
      if(!(e1>0&&e2>e1&&a1>0&&a1<0.5&&a2>0&&a2<0.2&&hr>0&&hr<1)){ o.innerHTML='<p>Need final events > interim events, 0 < α < 0.5 and 0 < HR < 1.</p>'; $('t9-tab').innerHTML=''; return; }
      var c1=zq(1-a1), c2=zq(1-a2), rho=Math.sqrt(e1/e2), v=p*(1-p), d1=-Math.log(hr)*Math.sqrt(e1*v), d2=-Math.log(hr)*Math.sqrt(e2*v);
      var hrc=Math.exp(-c1/Math.sqrt(e1*v));
      var pc0=1-Phi(c1), pc1=1-Phi(c1-d1), al=bivUp(c1,c2,0,0,rho), pw=bivUp(c1,c2,d1,d2,rho);
      var E0=e1+pc0*(e2-e1), E1=e1+pc1*(e2-e1);
      var sepAl=a1*a2, sepPw=pc1*(1-Phi(c2-d2)), sE0=e1+pc0*e2, sE1=e1+pc1*e2;
      o.innerHTML='<div><b>HR < '+f(hrc,3)+'</b><span>needed at interim to continue</span></div><div><b>'+pct(pc1)+'</b><span>P(continue) if true HR = '+hr+'</span></div><div><b>'+pct(pw)+'</b><span>overall power</span></div><div><b>'+pct(al,2)+'</b><span>overall one-sided type I error</span></div><div><b>'+fi(E0)+' / '+fi(E1)+'</b><span>expected events, no effect / target effect</span></div>';
      $('t9-tab').innerHTML='<table class="ttab"><thead><tr><th></th><th>Seamless</th><th>Separate Phase II + III</th></tr></thead><tbody>'+
        '<tr><td>Overall type I error</td><td>'+pct(al,2)+'</td><td>'+pct(sepAl,2)+'</td></tr>'+
        '<tr><td>Overall power</td><td class="e">'+pct(pw)+'</td><td>'+pct(sepPw)+'</td></tr>'+
        '<tr><td>Expected events, no effect</td><td>'+fi(E0)+'</td><td>'+fi(sE0)+'</td></tr>'+
        '<tr><td>Expected events, target effect</td><td class="e">'+fi(E1)+'</td><td>'+fi(sE1)+'</td></tr>'+
        '<tr><td>Gap between phases</td><td class="e">none</td><td class="d">typically 12–24 months</td></tr></tbody></table><p class="fnote">Seamless designs reuse stage-1 events, so with the same final event target they gain power and need fewer events in total. Separate trials have lower overall type I error only because two independent tests must both succeed.</p>';
    }
    bindTool('t9', run);
  })();
'''
    # ---------------- ch25 FOCUS4
    c25 = chapter('focus4', 25, 'Phase II/III · Seamless · Molecularly stratified umbrella · Maintenance',
        'FOCUS4 · Seamless sub-trials for maintenance therapy in colorectal cancer',
        'Brown LC, Fisher D, Adams R, et al. Efficacy Mech Eval 2022;9(9) · Brown LC, Graham J, Fisher D, et al. Clin Trials 2022;19:146–57 · ISRCTN90061546',
        [('Registered', '1,434', '88 UK hospitals, 2014–2020'), ('Randomized', '361', '25% of registered'), ('Sub-trials', '4', 'B · C · D molecular + N non-stratified'),
         ('FOCUS4-C', 'HR 0.35', 'adavosertib vs monitoring'), ('FOCUS4-N', 'HR 0.40', 'capecitabine vs monitoring')],
        schem('FOCUS4: patient flow and decision points', [
            [B('Newly diagnosed metastatic colorectal cancer', 'central biomarker testing during induction')],
            [B('16 weeks first-line chemotherapy', 'stable or responding disease → eligible', c='key')],
            [B('FOCUS4-B', 'PIK3CA mut / PTEN: aspirin vs placebo', c='a3'), B('FOCUS4-C', 'RAS + TP53 mut: adavosertib vs monitoring', c='a3'), B('FOCUS4-D', 'BRAF/PIK3CA/RAS wt: AZD8931 vs placebo', c='a3'), B('FOCUS4-N', 'capecitabine vs monitoring', c='a2')],
            [B('Each sub-trial: seamless II/III with interim PFS analyses', 'stop early or continue toward Phase III power', c='note')],
            [B('C: positive', c='a3'), B('D: stopped at first interim', c='a2'), B('B: closed (6 patients)', c='a2'), B('N: positive', c='a3')],
        ]),
        [('Indication', 'Metastatic colorectal cancer, stable or responding after 16 weeks of first-line chemotherapy'),
         ('Phase / design', 'Phase II/III molecularly stratified umbrella; each sub-trial seamless with interim PFS analyses; new sub-trials added by amendment'),
         ('Sample size', '1,434 registered; 1,291 of 1,382 samples successfully tested; 361 randomized'),
         ('Sub-trials', 'B: aspirin vs placebo (PIK3CA/PTEN); C: adavosertib vs active monitoring (RAS + TP53 mutant); D: AZD8931 vs placebo (all wild type); N: capecitabine vs active monitoring (non-stratified)'),
         ('Primary endpoint', 'PFS from randomization'),
         ('Outcome', 'Two positive results (C and N), one negative (D), one closed for poor accrual (B)'),
         ('Selection', '20 drug combinations considered; three molecular sub-trials activated')],
        forest('PFS hazard ratios by sub-trial', [
            ('FOCUS4-C: adavosertib', 'RAS + TP53 mutant; vs active monitoring', 0.35, 0.18, 0.68, 1),
            ('FOCUS4-N: capecitabine', 'non-stratified; vs active monitoring (n = 254)', 0.40, 0.21, 0.75, 1)],
            left='Favours treatment', right='Favours monitoring', lo=0.1, hi=2, ticks=[0.25, 0.5, 1, 2],
            note='FOCUS4-C: median PFS 3.61 vs 1.87 months, P = 0.0022; activity was most marked in left-sided tumours. FOCUS4-D (32 patients, 16 per arm) showed no benefit and closed at its first interim analysis. FOCUS4-B recruited only six patients.')
        + funnel('From registration to randomization', [('Registered', 1434, 'newly diagnosed mCRC'), ('Samples tested successfully', 1291, 'of 1,382 received'), ('Randomized into a sub-trial', 361, 'after 16 weeks of induction')],
                 note='Most attrition came from disease progression during induction and patients not wanting maintenance therapy, not from the biomarker test.'),
        col('Each sub-trial reported its drug\'s toxicity. AZD8931 caused mainly skin rash (grade ≥ 3 in 2 of 16 patients); adavosertib caused diarrhoea, nausea and fatigue; capecitabine maintenance brought hand–foot syndrome. In maintenance, toxicity matters more than usual, because the comparator is a treatment break.'),
        [('Why a seamless umbrella fit.', 'Maintenance efficacy was expected to be biomarker-specific, and no single molecular subgroup was common enough for a standalone Phase III. One infrastructure that screened during induction and ran several seamless sub-trials made rare-subgroup questions fundable, and each could stop early (D) or keep going (C).'),
         ('Why active monitoring as control.', 'After induction, the standard alternative is a treatment break. Comparing a targeted agent with monitoring asks the clinically real question: is continuing therapy worth it in this molecular group?')],
        ('asynchronous sub-trials.', 'Sub-trials opened and closed over six years while first-line standards shifted, and the rarest strata took years to reach usable size or never did (B). Seamless platforms cut bureaucratic delay but cannot create patients in rare subgroups.'),
        levers('FOCUS4', 'FOCUS4 combined seamless II/III statistics with an umbrella structure. Its levers span both.', [
            ['Timing of randomization', 'After 16 weeks of induction', 'At diagnosis', 'Biomarker results ready in time; only responders randomized.'],
            ['Control', 'Placebo or active monitoring', 'Continued chemotherapy', 'Asks whether maintenance beats a break.'],
            ['Stage-1 decision', 'Interim PFS analyses with lenient thresholds', 'Separate Phase II', 'D stopped after 32 patients; C continued.'],
            ['Sub-trial addition', 'By amendment (20 combinations considered)', 'Fixed set', 'Flexibility; few drugs actually available.'],
            ['Non-stratified arm', 'FOCUS4-N for all others', 'Only molecular sub-trials', 'Every patient had an option; a clean positive answer for capecitabine.'],
        ]),
        proscons(['Seamless decisions within each molecular sub-trial.', 'Screening during induction avoided delay.', 'Answered a practical maintenance question (FOCUS4-N).', 'Efficient negative (D) after 32 patients.'],
                 ['Only 25% of registered patients randomized.', 'Rare strata could not accrue (B).', 'Drug availability limited sub-trials.', 'Era effects across six years.']),
        ['Brown LC, Fisher D, Adams R, et al. Molecular selection of therapy in metastatic colorectal cancer: the FOCUS4 molecularly stratified RCT. Efficacy Mech Eval 2022;9(9).',
         'Kaplan R, Maughan T, Crook A, et al. Evaluating many treatments and biomarkers in oncology: a new design. J Clin Oncol 2013;31:4562–8.',
         'Seligmann JF, Fisher DJ, Brown LC, et al. Inhibition of WEE1 is effective in TP53- and RAS-mutant metastatic colorectal cancer: a randomized trial (FOCUS4-C). J Clin Oncol 2021;39:3705–15.'])

    # ---------------- ch26 NLMT
    c26 = chapter('nlmt', 26, 'Phase II · Bayesian single-arm cohorts · Umbrella',
        'National Lung Matrix Trial · Bayesian cohorts that report as they go',
        'Middleton G, Fletcher P, Popat S, et al. Nature 2020;583:807–12 · Cancer Research UK · ISRCTN38344105 / NCT02664935',
        [('Screened', '5,467', 'via CRUK Stratified Medicine Programme 2'), ('Molecularly eligible', '2,007', '28-gene NGS panel'), ('Treated', '302', 'in 19 reported cohorts'),
         ('Design', 'Bayesian', 'posterior probability of benefit'), ('Signal', 'Never-smoker', 'cancers; few signals in smokers')],
        schem('NLMT: patient flow and decision points', [
            [B('Advanced NSCLC after first-line therapy', 'UK-wide; tissue profiled by SMP2 28-gene panel')],
            [B('Assignment by genotype to a drug arm', 'drugs incl. AZD4547, vistusertib, palbociclib, crizotinib, selumetinib + docetaxel, capivasertib, osimertinib, durvalumab, sitravatinib', c='key')],
            [B('Drug–biomarker cohorts (19 reported in 2020)', 'single-arm; no fixed sample size', c='a1')],
            [B('Bayesian model per cohort', 'posterior probability of clinically relevant ORR, DCB and PFS', c='note')],
            [B('Signal: expand / study further', c='a3'), B('No signal: close', c='a2')],
        ]),
        [('Indication', 'Advanced NSCLC (all histologies) after first-line therapy'),
         ('Phase / design', 'Phase II umbrella of single-arm, Bayesian adaptive biomarker–drug cohorts'),
         ('Screening', 'Cancer Research UK Stratified Medicine Programme 2, 28-gene NGS panel'),
         ('Sample size', '5,467 screened; 2,007 molecularly eligible; 302 treated (including 14 re-registered for a second drug)'),
         ('Cohorts', 'Multiple drug arms, each with several biomarker cohorts; 19 drug–biomarker cohorts reported in 2020'),
         ('Endpoints', 'Objective response and durable clinical benefit; PFS'),
         ('Outcome', 'Clinically relevant benefit concentrated in cancers associated with minimal tobacco exposure; most cohorts in smokers showed little activity')],
        funnel('Screening funnel', [('Screened', 5467, 'SMP2 molecular profiling'), ('Molecularly eligible', 2007, 'actionable genotype'), ('Entered a drug cohort', 302, 'incl. 14 re-registrations')],
               note='Only about 15% of molecularly eligible patients entered the trial. Performance status, prior treatment and open-cohort availability all narrowed the funnel.')
        + col('NLMT reported results as Bayesian estimates with 95% credible intervals for response rate, durable clinical benefit rate and median PFS in each cohort, using minimally informative priors. Open and closed cohorts were reported together, which a frequentist design with fixed analyses would not allow. Only a limited number of drug–biomarker combinations showed clinically relevant benefit, and those were concentrated in cancers associated with minimal tobacco exposure; most cohorts targeting alterations common in smoking-related lung cancer did not.'),
        col('Each drug arm reported its known toxicity profile; combinations such as selumetinib with docetaxel were the most toxic. The platform added no new safety concerns.'),
        [('Why a Bayesian umbrella fit.', 'Dozens of biomarker–drug pairs were each too rare and too uncertain to justify a randomized trial. A Bayesian single-arm design needs no fixed sample size, updates as each patient\'s outcome arrives, and lets a cohort close early when the posterior probability of meaningful benefit is low: fast, cheap failure.'),
         ('Why reporting open cohorts mattered.', 'The Bayesian framework allows interim estimates to be published without "spending" α. That gave the field early, honest information on many pairings at once.')],
        ('no control.', 'Every cohort was single-arm, so an observed response rate mixes drug activity with the natural history of that molecular subgroup. A "positive" cohort could reflect favourable biology rather than drug effect.'),
        levers('NLMT', 'NLMT chose Bayesian single-arm cohorts over seamless randomization. Its levers show the trade-offs.', [
            ['Cohort design', 'Single-arm, Bayesian', 'Randomized vs docetaxel', 'Fast signal-seeking; no comparative evidence.'],
            ['Sample size', 'Flexible per cohort', 'Fixed Simon design', 'Can report anytime; decision rules need simulation.'],
            ['Screening', 'National programme (SMP2)', 'Trial-specific screen', 'Lower cost; eligibility depended on SMP2 coverage.'],
            ['Population', 'All NSCLC histologies', 'Squamous only (Lung-MAP 1.0)', 'Included never-smoker adenocarcinoma, where signals lay.'],
            ['Reporting', 'Open and closed cohorts together', 'Only completed cohorts', 'Early transparency.'],
        ]),
        proscons(['Many biomarker–drug pairs tested at once.', 'Bayesian estimates reportable at any time.', 'Fast closure of unpromising cohorts.', 'Clear biological lesson about tobacco-associated cancers.'],
                 ['No concurrent control.', 'Only ~15% of eligible patients treated.', 'Small cohorts; wide credible intervals.', 'Drug availability defined the questions.']),
        ['Middleton G, Fletcher P, Popat S, et al. The National Lung Matrix Trial of personalized therapy in lung cancer. Nature 2020;583:807–12.',
         'Middleton G, Crack LR, Popat S, et al. The National Lung Matrix Trial: translating the biology of stratification in advanced non-small-cell lung cancer. Ann Oncol 2015;26:2464–9.'])

    # ---------------- ch27 TAPUR
    oc = [(p, 1 - sum(binom.pmf(k, 10, p) for k in range(2)), sum(binom.pmf(x1, 10, p) * binom.sf(6 - x1, 18, p) for x1 in range(2, 11))) for p in (0.15, 0.25, 0.35, 0.45)]
    c27 = chapter('tapur', 27, 'Phase II · Pragmatic basket/umbrella · Off-label access · Community practice',
        'TAPUR · Testing approved drugs off-label in routine practice',
        'Mangat PK, Halabi S, Bruinooge SS, et al. JCO Precis Oncol 2018;2:1–14 · American Society of Clinical Oncology · NCT02693535',
        [('Sponsor', 'ASCO', 'with donated drugs'), ('Setting', 'Community', 'and academic practices'), ('Testing', 'Routine', 'commercial genomic reports'),
         ('Endpoint', 'Disease control', 'OR or SD ≥ 16 weeks'), ('Rule', '≥ 2/10 → 28', 'promising if ≥ 7 of 28')],
        schem('TAPUR: patient flow and decision points', [
            [B('Advanced cancer, no standard option', 'genomic result from any qualified commercial test')],
            [B('Match: tumour type × alteration × FDA-approved drug', 'molecular tumour board reviews', c='key')],
            [B('Cohort (e.g. drug X in alteration Y, tumour Z)', 'off-label use of an approved targeted drug', c='a1')],
            [B('Stage 1: 10 patients', 'continue if ≥ 2 with disease control', c='note')],
            [B('Stage 2: expand to 28', 'promising if ≥ 7 of 28', c='a3'), B('Stop: fewer than 2 of 10', c='a2')],
        ]),
        [('Indication', 'Advanced solid tumours, multiple myeloma or B-cell non-Hodgkin lymphoma with no standard treatment option'),
         ('Phase / design', 'Pragmatic, non-randomized, multi-cohort Phase II (basket/umbrella hybrid) using routine genomic testing'),
         ('Sponsor', 'ASCO, with drugs donated by pharmaceutical companies'),
         ('Cohorts', 'Defined by tumour type, genomic alteration and matched FDA-approved drug; many opened since 2016'),
         ('Primary endpoint', 'Disease control: objective response or stable disease ≥ 16 weeks'),
         ('Statistical rule', 'Simon-type two-stage: 10 patients; if ≥ 2 achieve disease control, expand to 28; promising if ≥ 7 of 28'),
         ('Outcome', 'Prospective evidence on off-label targeted therapy for alterations too rare for registration trials; several cohorts with signals reported')],
        bars('Operating characteristics of the TAPUR rule (≥ 2 of 10, then ≥ 7 of 28)', [(f'True disease-control rate {int(p*100)}%', [('Pass stage 1', round(100 * s1, 1), 3, None, ''), ('Declared promising', round(100 * pr, 1), 1 if p >= 0.35 else 2, None, '')]) for p, s1, pr in oc],
             note='Binomial calculation from the published rule. At a 15% "no-benefit" disease-control rate, about 1 in 10 cohorts would be called promising; at 35%, most would. The design trades a modest false-positive rate for small, fast cohorts in a pragmatic setting.'),
        col('TAPUR collects serious and drug-related adverse events, but because every drug is already approved, the safety question is whether known toxicities behave differently in new tumour types. No unexpected class-wide signals have been the main finding; the value lies in efficacy signals and in describing real-world use.'),
        [('Why a pragmatic design fit.', 'Patients were already being sequenced in routine care, and oncologists were already prescribing targeted drugs off-label, mostly without collecting outcomes. TAPUR turned that unstructured practice into prospective evidence, using existing reports instead of a trial-specific screen.'),
         ('Why disease control at 16 weeks.', 'In heavily pretreated patients receiving off-label drugs, durable stable disease is a meaningful outcome, and a non-randomized trial needs an endpoint that is rare without treatment. Sixteen weeks is long enough that stable disease is unlikely to be natural history alone, though not impossible.')],
        ('evidence grade.', 'With routine-practice testing, no central confirmation, no control and a lenient endpoint, TAPUR cohorts generate signals, not registration-grade evidence. Some promising cohorts may reflect patient selection or indolent biology.'),
        levers('TAPUR', 'TAPUR deliberately loosened many conventional trial controls to fit routine practice.', [
            ['Screening', 'Existing commercial reports', 'Central, trial-specific testing', 'Low cost, broad reach; assay heterogeneity.'],
            ['Drugs', 'Approved, used off-label', 'Investigational agents', 'Immediately usable results; fewer novel mechanisms.'],
            ['Endpoint', 'Disease control at 16 weeks', 'Objective response', 'Captures cytostatic benefit; easier to achieve by chance.'],
            ['Sites', 'Community practices', 'Academic centres', 'Representative patients; variable data quality.'],
            ['Rule', 'Simon-type 10 → 28', 'Bayesian or randomized', 'Simple and transparent; modest false positives.'],
        ]),
        proscons(['Brings trials to community patients.', 'Uses testing already done.', 'Fast answers on off-label use.', 'Simple, transparent decision rule.'],
                 ['No control; lenient endpoint.', 'No central confirmation of alterations.', 'Signals require confirmation.', 'Depends on drug donations.']),
        ['Mangat PK, Halabi S, Bruinooge SS, et al. Rationale and design of the Targeted Agent and Profiling Utilization Registry (TAPUR) study. JCO Precis Oncol 2018;2:1–14.'])

    # ---------------- compare: seamless vs separate computed
    E1, A1, E2, A2 = 120, 0.25, 330, 0.025
    rows = []; grp = []
    for hr in (1.0, 0.85, 0.75, 0.70):
        if hr == 1.0:
            pc = A1; E = E1 + pc * (E2 - E1); sep = E1 + pc * E2; pw = None
        else:
            pc, pw, E = seamless(E1, A1, E2, A2, hr); sep = E1 + pc * E2
        grp.append((f'True HR {hr:.2f}', [('Seamless: expected events', round(E), 1, None, ''), ('Separate trials: expected events', round(sep), 2, None, '')]))
        rows.append([f'{hr:.2f}', f'{100*pc:.1f}%', f'{round(E)}', f'{round(sep)}', '—' if pw is None else f'{100*pw:.1f}%'])
    al = biv(norm.ppf(1 - A1), norm.ppf(1 - A2), math.sqrt(E1 / E2))
    hrc = math.exp(-norm.ppf(1 - A1) / math.sqrt(E1 * 0.25))
    pc70, pw70, _ = seamless(E1, A1, E2, A2, 0.70)
    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Three ways to go from signal to answer without starting over</h2><div style="margin-top:16px"></div>' + col(
        'FOCUS4 ran randomized seamless sub-trials that could stop at an interim or continue to Phase III power. The National Lung Matrix Trial used Bayesian single-arm cohorts that report continuously and close when unpromising. TAPUR used a simple two-stage rule in routine practice with approved drugs. All three avoid the start–stop–restart cycle of conventional development; they differ in how much comparative evidence they buy.')
    comp += '<h3>At a glance</h3>' + table(['', 'FOCUS4', 'National Lung Matrix Trial', 'TAPUR'], [
        ['Setting', 'Maintenance mCRC after induction', 'Advanced NSCLC after first line', 'Advanced cancers without standard options'],
        ['Randomized?', 'Yes, within each sub-trial', 'No', 'No'],
        ['Progression rule', 'Seamless interim PFS analyses', 'Bayesian posterior probabilities', 'Simon-type 10 → 28'],
        ['Screening', 'Central, during induction', 'National SMP2 panel', 'Routine commercial reports'],
        ['Scale', '1,434 registered; 361 randomized', '5,467 screened; 302 treated', 'Many cohorts in community practice'],
        ['Key result', 'Adavosertib positive (HR 0.35); capecitabine maintenance positive', 'Signals concentrated in never-smoker cancers', 'Off-label signals for further study'],
        ['Evidence grade', 'Randomized, potentially confirmatory', 'Single-arm, signal', 'Single-arm, pragmatic signal'],
    ])
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'FOCUS4', 'NLMT', 'TAPUR', 'Why move it', 'What it costs'], [
        ['Control (randomized)', 'Default', '!None', '!None', 'Speed and feasibility in rare cohorts', 'No comparative evidence'],
        ['Stage rule (frequentist interim)', 'Default', '!Bayesian, continuous', '!Simon-type', 'Flexible reporting / simplicity', 'Simulation or modest error control'],
        ['Screening (trial-specific)', 'Default', '!National programme', '!Routine reports', 'Lower cost, broader reach', 'Less uniform testing'],
        ['Drugs (investigational)', 'Default', 'Default', '!Approved, off-label', 'Immediate clinical relevance', 'Fewer novel mechanisms'],
        ['Endpoint (PFS / ORR)', 'Default (PFS)', 'Default (ORR, DCB)', '!Disease control 16 wk', 'Capture cytostatic benefit', 'Higher chance of false signal'],
    ])
    comp += '<h3>Why the field needs seamless approaches</h3>' + col(
        '<b>Time.</b> The gap between Phase II and Phase III is often longer than either phase\'s recruitment. Removing it shortens development by a year or more.',
        '<b>Patients.</b> Stage-1 patients count toward the final answer, and inactive drugs stop early. Both reduce the number of patients needed per question.',
        '<b>Rare subgroups.</b> Molecular subsets in common cancers are rare cancers in effect. Only shared, continuous infrastructure can answer questions in them within a reasonable time.')
    comp += '<h3>Pros and cons side by side</h3>' + table(['', 'Seamless randomized (FOCUS4)', 'Bayesian single-arm (NLMT)', 'Pragmatic two-stage (TAPUR)'], [
        ['Strength', 'Confirmatory potential; efficient', 'Continuous learning and reporting', 'Reach, cost, real-world relevance'],
        ['Weakness', 'Slow in rare strata; complex', 'No control', 'No control; lenient endpoint; variable testing'],
        ['Error control', 'Formal (correlated interim/final)', 'Posterior thresholds (simulated)', 'Simon-type, modest'],
        ['Best for', 'Molecular subgroups where randomization is feasible', 'Many rare biomarker–drug pairs', 'Off-label use of approved drugs'],
    ])
    comp += '<h3>How much a seamless design saves</h3>' + col(f'Using the primer tool with an interim at {E1} events (one-sided α₁ {A1}, continue if HR below about {hrc:.2f}) and a final analysis at {E2} events (α₂ {A2}), a drug with a true HR of 0.70 continues past the interim {100*pc70:.0f}% of the time and the design has {100*pw70:.0f}% overall power. The seamless design needs fewer events on average than running the same Phase II and Phase III separately, and its overall one-sided type I error is {100*al:.2f}%, below 2.5%.') + bars(
        'Expected events: seamless vs separate Phase II + Phase III', grp, xmax=450, unit='', step=100, legend=[('s1', 'Seamless'), ('s2', 'Separate trials')],
        note=f'Under no effect, both designs usually stop after {E1} events; the seamless design saves the most when the drug works, because stage-1 events count toward the final analysis. The time saved by removing the gap between phases (often 12–24 months) is not shown and is usually the larger gain.') + dtable(['True HR', 'P(continue at interim)', 'Seamless expected events', 'Separate expected events', 'Seamless overall power'], rows)
    comp += '<h3>Overall impact</h3>' + table(['', 'FOCUS4', 'NLMT', 'TAPUR'], [
        ['On practice', 'Supported capecitabine maintenance; WEE1 inhibition as a target in RAS/TP53 mCRC', 'Clarified where targeted therapy works in NSCLC', 'Evidence for or against specific off-label uses'],
        ['On methodology', 'Template for molecularly stratified seamless platforms', 'Bayesian umbrella reporting model', 'Pragmatic, practice-embedded precision trials'],
        ['Lasting lesson', 'Seamlessness cannot create rare patients', 'Biology (smoking) shapes targetability', 'Lenient endpoints need confirmation'],
    ])
    comp += '<h3>Choosing a seamless strategy · a short guide</h3>' + steplist([
        ('If you want confirmatory evidence, randomize from the start', 'and use a seamless interim (FOCUS4) with the tool to check error rates.'),
        ('If you want to screen many rare pairs quickly, use Bayesian single-arm cohorts', '(NLMT) and plan randomized follow-up for winners.'),
        ('If the drugs are already approved and the question is real-world off-label use,', 'a pragmatic design (TAPUR) can generate useful signals cheaply.'),
        ('Pre-specify every adaptation', 'and keep interim results with an independent committee.'),
        ('Model accrual for the rarest subgroup', 'before committing to a sub-trial.'),
    ]) + '</section>\n'

    _ifh, _ift = _infocus(9)
    body = primer + '</section>\n' + _ifh + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c25 + c26 + c27 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'Seamless logic and an interim/final error calculator'),
           ('infocus', 'IN FOCUS', _ift[0], _ift[1]),
           ('focus4', 'CHAPTER 25', 'FOCUS4', 'Seamless molecular sub-trials, mCRC'),
           ('nlmt', 'CHAPTER 26', 'National Lung Matrix Trial', 'Bayesian cohorts, NSCLC'),
           ('tapur', 'CHAPTER 27', 'TAPUR', 'Pragmatic off-label cohorts'),
           ('compare', 'PART THREE', 'Across the volume', 'Variability, seamless economics and impact')]
    return page(9, 'Seamless II/III', 'VOLUME 9 OF 13 · SIGNAL TO CONFIRMATION', 'Phase II/III · Seamless Adaptive Designs',
                'Designs that carry a promising signal straight into a larger answer, read through FOCUS4\'s seamless molecular sub-trials, the National Lung Matrix Trial\'s Bayesian cohorts, and TAPUR\'s pragmatic off-label cohorts.',
                [('s1', 'Experimental / seamless'), ('s3', 'Secondary measure'), ('s2', 'Control / separate trials')], toc, body, tool_js, ready)
