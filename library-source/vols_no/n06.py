import sys; sys.path.insert(0, './lib'); sys.path.insert(0, './vols')
from tmd_no import *
from infocus import infocus, QA_CSS

def build(ready):
    S = lambda doi, pmid: f' · doi:{doi} · PMID {pmid}'
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>Dose-ranging: which dose goes to Phase 3?</h2>\n  <div style="margin-top:16px"></div>' + col(
        'A <b>Phase IIb dose-ranging trial</b> randomizes patients to several doses (usually 3–6) and placebo, sometimes with an active comparator, to describe the <b>dose–response curve</b> for efficacy and tolerability. The output is the dose (or doses) for Phase 3. ICH E4 describes the principles.',
        'Common choices: number and spacing of doses (wide enough to see the plateau and the bottom of the curve), whether to titrate (GLP-1 agonists), whether to vary <b>interval</b> as well as dose (antibodies), whether to include an active comparator (to benchmark), and whether to use <b>adaptive</b> allocation (ASTIN) or model-based analysis (MCP-Mod, Bayesian).',
        'This volume shows six patterns: a titrated multi-dose curve with an active reference (semaglutide), a Bayesian-analysed curve with an active arm (tirzepatide), dose and interval regimens for an antibody (dupilumab), a flat curve (mepolizumab DREAM), a Bayesian adaptive curve stopped for futility (ASTIN) and a topical curve of strength × frequency (tapinarof).')
    primer += schem('The generic dose-ranging structure', [
        [B('Target population (as for Phase 3)')],
        [B('Dose 1', c='a1'), B('Dose 2', c='a1'), B('Dose 3', c='a1'), B('Dose 4', c='a1'), B('Placebo', c='a2'), B('Active comparator (optional)', c='a3')],
        [B('Fixed doses or titration to target dose', c='note')],
        [B('Model dose–response for efficacy and tolerability', 'Emax, MCP-Mod or Bayesian', c='key')],
        [B('Choose Phase 3 dose(s)', c='end')],
    ])
    primer += '<h3>The arithmetic: the Emax model</h3>' + col(
        'Many dose–response curves follow E(D) = E₀ + E<sub>max</sub> × D ÷ (ED₅₀ + D): E₀ is the placebo effect, E<sub>max</sub> the maximum drug effect and ED₅₀ the dose giving half of it. Doses well above ED₅₀ add little efficacy but often more side effects, which is why a plateau matters.',
        'To reach a target effect T: D = ED₅₀ × (T − E₀) ÷ (E<sub>max</sub> − (T − E₀)). With E₀ = 2.3%, E<sub>max</sub> = 14% and ED₅₀ = 0.1 mg (illustrative values), 10% weight loss needs 0.122 mg. The tool computes the curve and that dose.')
    primer += '''
  <form class="calc tool" id="t6" onsubmit="return false" aria-label="Emax dose-response">
    <p class="cgroup">Emax model</p>
    <div><label for="t6-e0">Placebo effect E₀</label><input id="t6-e0" type="number" step="0.1" value="2.3"></div>
    <div><label for="t6-em">Maximum drug effect Emax</label><input id="t6-em" type="number" step="0.1" value="14"></div>
    <div><label for="t6-ed">ED50 (dose units)</label><input id="t6-ed" type="number" min="0.0001" step="any" value="0.1"></div>
    <div><label for="t6-t">Target total effect</label><input id="t6-t" type="number" step="0.1" value="10"></div>
    <div><label for="t6-ds">Doses to evaluate (comma-separated)</label><input id="t6-ds" type="text" value="0.05,0.1,0.2,0.3,0.4"></div>
    <div class="out full" id="t6-o" aria-live="polite"></div>
    <details class="steps full" open><summary>Predicted effect at each dose</summary><div class="scroll" id="t6-tab"></div></details>
  </form>
  <p class="fnote">E(D) = E₀ + Emax·D/(ED50 + D). Dose for target T: ED50·(T−E₀)/(Emax−(T−E₀)), defined only if E₀ &lt; T &lt; E₀ + Emax. Default parameters are illustrative, chosen near the semaglutide doses in Chapter 1; they are not fitted to that trial.</p>'''
    primer += '<h3>Designing a dose-ranging trial, step by step</h3>' + steplist([
        ('Span the curve.', 'Include a dose expected to be near the bottom and one near the plateau; space doses roughly geometrically.'),
        ('Decide fixed vs titrated.', 'Titrate when tolerability limits the starting dose (GLP-1 agonists).'),
        ('Vary interval if relevant.', 'For long-acting biologics, interval is part of the regimen.'),
        ('Add an active arm if you need a benchmark.', 'Shows where the curve sits relative to standard care.'),
        ('Choose the analysis.', 'Pairwise tests, Emax or MCP-Mod modelling, or Bayesian adaptive allocation.'),
        ('Model tolerability too.', 'The best dose balances efficacy and adverse events.'),
    ])
    tool_js = r'''
  (function(){ if(!$('t6')) return;
    function run(){
      var e0=num('t6-e0'), em=num('t6-em'), ed=num('t6-ed'), t=num('t6-t'), o=$('t6-o');
      var ds=$('t6-ds').value.split(',').map(function(x){return parseFloat(x);}).filter(function(x){return isFinite(x)&&x>=0;});
      if(!(ed>0&&isFinite(e0)&&em!==0)){ o.innerHTML='<p>Enter E0, a non-zero Emax and a positive ED50.</p>'; $('t6-tab').innerHTML=''; return; }
      var dt=(t>e0&&t<e0+em)? ed*(t-e0)/(em-(t-e0)) : NaN;
      o.innerHTML='<div><b>'+(isFinite(dt)?f(dt,3):'not reachable')+'</b><span>dose for target effect '+t+'</span></div><div><b>'+f(e0+em*0.9,1)+'</b><span>effect at 90% of Emax (dose '+f(9*ed,3)+')</span></div>';
      var h='<table class="ttab"><thead><tr><th>Dose</th><th>Predicted effect</th><th>% of Emax</th></tr></thead><tbody>';
      ds.forEach(function(d){ var e=e0+em*d/(ed+d); h+='<tr><td>'+d+'</td><td>'+f(e,1)+'</td><td>'+f(100*d/(ed+d),0)+'%</td></tr>'; });
      $('t6-tab').innerHTML=h+'</tbody></table>';
    }
    bindTool('t6', run);
  })();
'''

    c1 = chapter('sema-obesity', 1, 'Phase II dose-ranging · Titration · Placebo + active · Peptide',
        'Semaglutide in obesity · Five doses, titrated, with liraglutide as a benchmark',
        "O'Neil PM, Birkenfeld AL, McGowan B, et al. Lancet 2018;392:637–49 · NCT02453711" + S('10.1016/S0140-6736(18)31773-2', 30122305),
        [('Randomized', '957', '102–103 per active group; 136 pooled placebo'), ('Doses', '0.05–0.4 mg', 'daily, escalated every 4 weeks'), ('Weight loss, top dose', '−13.8%', 'vs −2.3% placebo at 52 weeks'),
         ('Liraglutide 3.0 mg', '−7.8%', 'active reference'), ('≥ 10% loss', '37–65%', 'with ≥ 0.1 mg vs 10% placebo')],
        schem('Semaglutide Phase II: seven treatments, each with its own placebo', [
            [B('Adults with BMI ≥ 30, no diabetes; 71 sites, 8 countries')],
            [B('Semaglutide 0.05 · 0.1 · 0.2 · 0.3 · 0.4 mg daily', 'escalated from 0.05 mg every 4 weeks', c='a1'), B('Liraglutide 3.0 mg daily', 'escalated by 0.6 mg weekly', c='a3')],
            [B('Each active group randomized 6:1 with matching placebo (same volume and escalation); placebo pooled', c='note')],
            [B('Primary: % weight change at week 52', c='end')],
        ]),
        [('Design', 'Randomized, double-blind, placebo- and active-controlled, multicentre, dose-ranging Phase 2'), ('Population', 'Adults without diabetes with BMI ≥ 30'),
         ('Allocation', '6:1 to each active treatment or its matching placebo; block size 56; masked to treatment but not target dose'),
         ('Arms', 'Semaglutide 0.05, 0.1, 0.2, 0.3, 0.4 mg daily; liraglutide 3.0 mg; placebo'), ('Primary endpoint', '% weight loss at week 52'),
         ('Result', 'Placebo −2.3%; semaglutide −6.0%, −8.6%, −11.6%, −11.2%, −13.8%; liraglutide −7.8%')],
        bars('Semaglutide dose–response: weight loss at week 52', [(None, [
            ('Placebo', 2.3, 2, None, ''), ('0.05 mg', 6.0, 1, None, ''), ('0.1 mg', 8.6, 1, None, ''), ('0.2 mg', 11.6, 1, None, ''), ('0.3 mg', 11.2, 1, None, ''), ('0.4 mg', 13.8, 1, None, ''), ('Liraglutide 3.0 mg', 7.8, 3, None, 'active reference')])],
            xmax=15, unit='%', step=5, note='Estimated mean % weight loss (ITT, ANCOVA). All semaglutide doses significant vs placebo after adjustment for multiplicity (p ≤ 0.0055).'),
        col('Generally well tolerated; the most common adverse events were dose-related gastrointestinal symptoms, mainly nausea.'),
        [('Why a placebo for each arm.', 'Each dose had its own escalation schedule and injection volume. Matching placebo per arm kept blinding; pooling placebos kept the trial efficient.'),
         ('Why the curve led to 2.4 mg.', 'The curve had not clearly plateaued at 0.4 mg daily, supporting the higher weekly dose taken into Phase 3 (STEP 1, Vol. 9).')],
        ('masked dose not target.', 'Participants and investigators knew the target dose, which may influence behaviour in a weight-loss trial.'),
        levers('the semaglutide Phase II', 'A large, titrated dose-ranging trial with an active benchmark.', [
            ['Doses', '5', '2–3', 'Clear curve.'], ['Titration', 'Every 4 weeks', 'Fixed dose', 'Tolerability.'], ['Active arm', 'Liraglutide', 'None', 'Benchmark.']]),
        proscons(['Clear dose–response.', 'Active benchmark.', '52 weeks.'], ['Daily dosing differs from later weekly product.', 'Target dose not masked.', 'GI tolerability dose-related.']),
        ["O'Neil PM, Birkenfeld AL, McGowan B, et al. Efficacy and safety of semaglutide compared with liraglutide and placebo for weight loss in patients with obesity. Lancet 2018;392:637–49. doi:10.1016/S0140-6736(18)31773-2"])

    c2 = chapter('tirz-ph2', 2, 'Phase II dose-ranging · Bayesian analysis · Active comparator · Peptide',
        'Tirzepatide Phase II · Four doses against dulaglutide and placebo',
        'Frias JP, Nauck MA, Van J, et al. Lancet 2018;392:2180–93 · NCT03131687' + S('10.1016/S0140-6736(18)32260-8', 30293770),
        [('Randomized', '318', '1:1:1:1:1:1'), ('Doses', '1, 5, 10, 15 mg', 'weekly'), ('HbA1c, 15 mg', '−1.94%', 'vs −0.06% placebo, −1.21% dulaglutide'),
         ('Weight', 'up to −11.3 kg', 'vs −0.4 placebo, −2.7 dulaglutide'), ('GI events', '23–66%', 'dose-related')],
        schem('Tirzepatide Phase II: six parallel groups', [
            [B('Type 2 diabetes, HbA1c 7.0–10.5%, diet ± metformin')],
            [B('1 mg', c='a1'), B('5 mg', c='a1'), B('10 mg', c='a1'), B('15 mg', c='a1'), B('Dulaglutide 1.5 mg', c='a3'), B('Placebo', c='a2')],
            [B('26 weeks; Bayesian posterior differences with 80% credible sets', c='key')],
            [B('Primary: HbA1c change at 26 weeks', c='end')],
        ]),
        [('Design', 'Double-blind, randomized, Phase 2; stratified by HbA1c, metformin and BMI'), ('Population', 'Type 2 diabetes for ≥ 6 months, HbA1c 7.0–10.5%, BMI 23–50'),
         ('Arms', 'Tirzepatide 1, 5, 10, 15 mg; dulaglutide 1.5 mg; placebo (weekly, 26 weeks)'), ('Analysis', 'Bayesian; posterior mean differences with 80% credible sets'),
         ('Result', 'HbA1c −1.06, −1.73, −1.89, −1.94% vs −0.06% placebo and −1.21% dulaglutide; effect dose-dependent without plateau')],
        bars('Tirzepatide: HbA1c change at 26 weeks', [(None, [
            ('Placebo', 0.06, 2, None, '−0.06%'), ('1 mg', 1.06, 1, None, '−1.06%'), ('5 mg', 1.73, 1, None, '−1.73%'), ('10 mg', 1.89, 1, None, '−1.89%'), ('15 mg', 1.94, 1, None, '−1.94%'), ('Dulaglutide 1.5 mg', 1.21, 3, None, '−1.21%')])],
            xmax=2.5, unit='%', step=0.5, note='Bars show the reduction (absolute value).'),
        bars('Gastrointestinal adverse events', [(None, [('1 mg', 23.1, 1, None, ''), ('5 mg', 32.7, 1, None, ''), ('10 mg', 51.0, 1, None, ''), ('15 mg', 66.0, 1, None, ''), ('Dulaglutide', 42.6, 3, None, ''), ('Placebo', 9.8, 2, None, '')])],
            note='13 of 316 participants had serious adverse events; no severe hypoglycaemia.'),
        [('Why the curve mattered.', 'Efficacy kept rising to 15 mg but GI events rose steeply, so dose choice and titration became the key Phase 3 questions.'),
         ('Why Bayesian.', 'Credible sets allowed direct probability statements about each dose vs placebo and dulaglutide.')],
        ('no titration here.', 'Fixed starting doses produced high GI rates at 10–15 mg; Phase 3 used titration.'),
        levers('the tirzepatide Phase II', 'Benchmark plus curve.', [['Comparator', 'Dulaglutide + placebo', 'Placebo only', 'Positions against standard.'], ['Titration', 'None', 'Gradual', 'High GI events.'], ['Analysis', 'Bayesian', 'Frequentist', 'Probability statements.']]),
        proscons(['Active benchmark.', 'Clear dose–response.', 'Tolerability curve too.'], ['No titration.', '26 weeks.', 'About 50 per arm.']),
        ['Frias JP, Nauck MA, Van J, et al. Efficacy and safety of LY3298176, a novel dual GIP and GLP-1 receptor agonist, in patients with type 2 diabetes. Lancet 2018;392:2180–93. doi:10.1016/S0140-6736(18)32260-8'])

    c3 = chapter('dupi-2b', 3, 'Phase IIb · Dose and interval · Double-dummy weekly placebo · mAb',
        'Dupilumab Phase IIb · Choosing dose and interval for an antibody',
        'Thaçi D, Simpson EL, Beck LA, et al. Lancet 2016;387:40–52 · NCT01859988' + S('10.1016/S0140-6736(15)00388-8', 26454361),
        [('Randomized', '380', '379 dosed; 91 centres'), ('Regimens', '5 + placebo', 'weekly to every 4 weeks'), ('EASI, 300 mg weekly', '−74%', 'vs −18% placebo'),
         ('EASI, 100 mg Q4W', '−45%', 'lowest regimen'), ('TEAEs', '81% vs 80%', 'dupilumab vs placebo')],
        schem('Dupilumab Phase IIb: six arms, weekly injections for all', [
            [B('Adults with moderate-to-severe AD (EASI ≥ 16 at baseline)')],
            [B('300 mg QW', c='a1'), B('300 mg Q2W', c='a1'), B('200 mg Q2W', c='a1'), B('300 mg Q4W', c='a3'), B('100 mg Q4W', c='a3'), B('Placebo QW', c='a2')],
            [B('Volume-matched placebo in the weeks without dupilumab keeps the blind', c='note')],
            [B('Primary: % change in EASI at week 16', c='end')],
        ]),
        [('Design', 'Randomized, placebo-controlled, double-blind; stratified by severity and region'), ('Population', 'Adults, EASI ≥ 12 at screening and ≥ 16 at baseline, inadequate response to topicals'),
         ('Arms', '300 mg QW (n = 63), 300 mg Q2W (64), 200 mg Q2W (61), 300 mg Q4W (65), 100 mg Q4W (65), placebo (61), for 16 weeks'), ('Primary endpoint', 'LS mean % change in EASI to week 16'),
         ('Result', '−74%, −68%, −65%, −64%, −45% vs −18% (all p < 0.0001)')],
        bars('Dupilumab Phase IIb: EASI improvement at week 16', [(None, [
            ('300 mg QW', 74, 1, None, ''), ('300 mg Q2W', 68, 1, None, ''), ('200 mg Q2W', 65, 1, None, ''), ('300 mg Q4W', 64, 3, None, ''), ('100 mg Q4W', 45, 3, None, ''), ('Placebo', 18, 2, None, '')])],
            legend=[('s1', 'Weekly or every 2 weeks'), ('s3', 'Every 4 weeks'), ('s2', 'Placebo')], note='Least-squares mean % change from baseline.'),
        col('Treatment-emergent adverse events: 258/318 (81%) dupilumab vs 49/61 (80%) placebo; nasopharyngitis most frequent (28% vs 26%).'),
        [('Why vary the interval.', 'For a long-acting antibody, the same total dose given less often may lose efficacy at the trough. The curve showed 300 mg Q2W close to weekly, guiding the Phase 3 regimen.'),
         ('Why weekly placebo for all.', 'A double-dummy schedule kept every arm on weekly injections, so the interval could not be guessed.')],
        ('16 weeks.', 'Durability and the need for maintenance dosing were left to later trials (SOLO-CONTINUE, Vol. 11).'),
        levers('the dupilumab Phase IIb', 'Dose and interval together.', [['Regimens', 'Dose × interval', 'Dose only', 'Picks a practical schedule.'], ['Blinding', 'Weekly volume-matched placebo', 'Open interval', 'Robust blinding.'], ['Size', '~63 per arm', 'Smaller', 'Precise curve.']]),
        proscons(['Clear plateau above 300 mg Q2W.', 'Robust blinding.', 'Large for Phase IIb.'], ['16 weeks.', 'Adults only.', 'Many injections for participants.']),
        ['Thaçi D, Simpson EL, Beck LA, et al. Efficacy and safety of dupilumab in adults with moderate-to-severe atopic dermatitis inadequately controlled by topical treatments. Lancet 2016;387:40–52. doi:10.1016/S0140-6736(15)00388-8'])

    c4 = chapter('dream', 4, 'Dose-ranging · Flat dose–response · mAb',
        'Mepolizumab DREAM · When three doses work the same',
        'Pavord ID, Korn S, Howarth P, et al. Lancet 2012;380:651–9 · NCT01000506' + S('10.1016/S0140-6736(12)60988-X', 22901886),
        [('Randomized', '621', '81 centres, 13 countries'), ('Doses', '75 · 250 · 750 mg', 'IV every 4 weeks × 13'), ('Rate, placebo', '2.40', 'exacerbations/patient-year'),
         ('Reduction', '48% · 39% · 52%', 'by dose'), ('Exacerbations', '776', 'clinically significant')],
        schem('DREAM: four parallel arms', [
            [B('Severe asthma, recurrent exacerbations, eosinophilic inflammation; age 12–74')],
            [B('Mepolizumab 75 mg IV', 'n = 154', c='a1'), B('250 mg IV', 'n = 152', c='a1'), B('750 mg IV', 'n = 156', c='a1'), B('Placebo', 'n = 159', c='a2')],
            [B('13 infusions at 4-week intervals', c='note')],
            [B('Primary: rate of clinically significant exacerbations', c='end')],
        ]),
        [('Design', 'Multicentre, double-blind, placebo-controlled; 1:1:1:1, stratified by oral corticosteroid use'), ('Population', 'Age 12–74, recurrent severe exacerbations, eosinophilic inflammation'),
         ('Arms', 'Mepolizumab 75, 250, 750 mg IV or placebo; 13 infusions every 4 weeks'), ('Primary endpoint', 'Rate of clinically significant exacerbations'),
         ('Result', 'Rates 1.24, 1.46, 1.15 vs 2.40 per patient-year: 48% (31–61), 39% (19–54), 52% (36–64) reductions')],
        bars('DREAM: exacerbation rate per patient-year', [(None, [('Placebo', 2.40, 2, None, ''), ('75 mg', 1.24, 1, None, '−48%'), ('250 mg', 1.46, 1, None, '−39%'), ('750 mg', 1.15, 1, None, '−52%')])],
            xmax=3, unit='', step=0.5, note='Reductions with 95% CIs: 31–61%, 19–54%, 36–64%. The overlapping intervals show no clear dose–response.'),
        col('Three patients died during the study; deaths were not deemed treatment-related. The abstract describes mepolizumab as well tolerated.'),
        [('What a flat curve means.', 'All three doses gave similar reductions, so the lowest dose was on or near the plateau. The curve could not identify ED₅₀ because even 75 mg was near maximal.'),
         ('Lesson for design.', 'If the bottom of the curve is not found, include lower doses; a flat curve leaves the minimum effective dose unknown.')],
        ('the bottom was missed.', 'No dose was low enough to show a partial effect, so the dose–response below 75 mg IV remained unknown.'),
        levers('DREAM', 'Dose-ranging that found only the plateau.', [['Dose span', '10-fold (75–750 mg)', 'Wider, lower', 'Missed the bottom.'], ['Route', 'IV', 'SC', 'Later product was SC.'], ['Endpoint', 'Exacerbation rate', 'Lung function', 'Clinically meaningful.']]),
        proscons(['Large, year-long trial.', 'Clinically meaningful endpoint.', 'Showed biomarker selection works.'], ['Curve flat; ED50 unknown.', 'IV route.', 'Highest dose unnecessary.']),
        ['Pavord ID, Korn S, Howarth P, et al. Mepolizumab for severe eosinophilic asthma (DREAM). Lancet 2012;380:651–9. doi:10.1016/S0140-6736(12)60988-X'])

    c5 = chapter('astin-dr', 5, 'Bayesian adaptive dose-response · 15 doses · Stopped for futility',
        'ASTIN · Adaptive allocation across 15 doses',
        'Krams M, Lees KR, Hacke W, et al. Stroke 2003;34:2543–8' + S('10.1161/01.STR.0000092527.33910.89', 14563972),
        [('Patients', '966', 'acute stroke, treated < 6 h'), ('Doses', '15 + placebo', '10–120 mg'), ('Target', '+3 points', 'SSS over placebo'),
         ('Futility', '0.89', 'posterior probability'), ('Outcome', 'Stopped early', 'for futility')],
        schem('ASTIN: Bayesian adaptive allocation', [
            [B('Acute stroke within 6 hours')],
            [B('Real-time efficacy data', c='key')],
            [B('Continuous reassessment of dose–response', c='note')],
            [B('Allocation to 1 of 15 doses (10–120 mg) or placebo, updated as data accrue', c='a1')],
            [B('Stop for efficacy or futility', c='end')],
        ]),
        [('Drug', 'UK-279,276 (neutrophil inhibitory factor)'), ('Design', 'Bayesian sequential, adaptive allocation, double-blind, placebo-controlled'),
         ('Doses', '15 doses, 10–120 mg, plus placebo'), ('Primary endpoint', 'Change in Scandinavian Stroke Scale to day 90; target +3 points over placebo'),
         ('Result', 'No treatment effect (posterior probability of futility 0.89); stopped early; 966 treated')],
        bars('ASTIN: key numbers', [(None, [('Patients treated', 966, 1, None, ''), ('Of whom ischaemic', 887, 1, None, ''), ('Co-treated with IV tPA', 204, 3, None, '')])],
            xmax=1000, unit='', step=200, note='Post hoc, the tPA subset showed 1.6 points (credible interval 0.5–2.6), below the 3-point target.'),
        col('UK-279,276 was generally well tolerated, with no increase in infections.'),
        [('Why adaptive allocation.', 'With 15 doses, fixed equal allocation would waste patients on uninformative doses. The algorithm sent patients to doses that best informed the curve near the target effect.'),
         ('Why stopping for futility is success.', 'The design ended a programme that would have failed in Phase 3, saving time and patients.')],
        ('complexity.', 'Real-time data capture and Bayesian modelling need infrastructure and simulation before the trial.'),
        levers('ASTIN', 'Adaptive dose-finding (see also Vol. 7).', [['Allocation', 'Adaptive', 'Fixed equal', 'Efficient.'], ['Doses', '15', '3–4', 'Fine curve.'], ['Stopping', 'Futility or efficacy', 'Fixed size', 'Early answer.']]),
        proscons(['Efficient futility decision.', 'Fine-grained curve.', 'Avoided a failed Phase 3.'], ['Complex logistics.', 'Hard to explain.', 'Negative drug.']),
        ['Krams M, Lees KR, Hacke W, et al. ASTIN: an adaptive dose-response study of UK-279,276 in acute ischemic stroke. Stroke 2003;34:2543–8. doi:10.1161/01.STR.0000092527.33910.89'])

    c6 = chapter('tapinarof-2', 6, 'Phase II dose-finding · Strength × frequency · Topical',
        'Tapinarof cream · Dose for a topical is strength and frequency',
        'Robbins K, Bissonnette R, Maeda-Chubachi T, et al. J Am Acad Dermatol 2019;80:714–21' + S('10.1016/j.jaad.2018.10.037', 30612986),
        [('Arms', '6', '1:1:1:1:1:1'), ('Best success', '65%', '1% twice daily'), ('Vehicle success', '11% · 5%', 'twice · once daily'),
         ('TEAEs', '56% vs 25%', 'tapinarof vs vehicle'), ('Duration', '12 weeks', '+ 4 weeks off treatment')],
        schem('Tapinarof Phase II: 2 strengths × 2 frequencies + 2 vehicles', [
            [B('Adults with psoriasis, BSA 1–15%, PGA ≥ 2')],
            [B('1% twice daily', c='a1'), B('1% once daily', c='a1'), B('0.5% twice daily', c='a3'), B('0.5% once daily', c='a3'), B('Vehicle twice daily', c='a2'), B('Vehicle once daily', c='a2')],
            [B('Primary: PGA 0/1 with ≥ 2-grade improvement at week 12', c='end')],
        ]),
        [('Design', 'Double-blind, vehicle-controlled, randomized, 6 arms (1:1:1:1:1:1)'), ('Population', 'Adults with psoriasis, BSA 1–15%, PGA ≥ 2'),
         ('Arms', 'Tapinarof 1% and 0.5%, each once or twice daily; vehicle once or twice daily'), ('Primary endpoint', 'PGA 0/1 and ≥ 2-grade improvement at week 12'),
         ('Result', 'Success 65%, 56%, 46%, 36% vs 11% and 5%; maintained 4 weeks after treatment')],
        bars('Tapinarof: treatment success at week 12', [(None, [
            ('1% twice daily', 65, 1, None, ''), ('1% once daily', 56, 1, None, ''), ('0.5% twice daily', 46, 3, None, ''), ('0.5% once daily', 36, 3, None, ''), ('Vehicle twice daily', 11, 2, None, ''), ('Vehicle once daily', 5, 2, None, '')])],
            legend=[('s1', '1%'), ('s3', '0.5%'), ('s2', 'Vehicle')]),
        col('Treatment-emergent adverse events 85/152 (56%) tapinarof vs 19/75 (25%) vehicle, mostly mild to moderate; severe events occurred in all tapinarof arms except 0.5% once daily.'),
        [('Why two vehicles.', 'Application frequency itself can affect skin; a vehicle for each frequency isolates the drug effect.'),
         ('Why Phase 3 chose 1% once daily.', 'Once daily gave most of the twice-daily benefit with simpler use (PSOARING, Vol. 16).')],
        ('small arms.', 'About 38 per arm; the ranking of 1% twice vs once daily is uncertain.'),
        levers('the tapinarof Phase II', 'Topical dose-finding is factorial.', [['Factors', 'Strength × frequency', 'Strength only', 'Finds a practical regimen.'], ['Control', 'Two vehicles', 'One vehicle', 'Matches frequency.'], ['Follow-up', '4 weeks off drug', 'None', 'Shows durability.']]),
        proscons(['Factorial design.', 'Matched vehicles.', 'Off-treatment follow-up.'], ['Small arms.', 'More AEs with drug.', 'Limited BSA range.']),
        ['Robbins K, Bissonnette R, Maeda-Chubachi T, et al. Phase 2, randomized dose-finding study of tapinarof (GSK2894512 cream) for the treatment of plaque psoriasis. J Am Acad Dermatol 2019;80:714–21. doi:10.1016/j.jaad.2018.10.037'])

    foc = QA_CSS + infocus('infocus', 'Dose-ranging', 'Dose-ranging: describing the curve, not just picking a winner',
        'A <b>dose-ranging trial</b> estimates how efficacy and tolerability change with dose so that Phase 3 uses the right dose. Good designs span the curve, include placebo, and model the response rather than only testing each dose separately.',
        ('Patterns in this volume', ['Pattern', 'Example', 'What it showed'],
         [['Titrated multi-dose + active arm', 'Semaglutide', 'Rising curve to 0.4 mg; benchmark liraglutide'], ['Bayesian analysis + active arm', 'Tirzepatide', 'No plateau; GI events rise'],
          ['Dose × interval', 'Dupilumab', 'Plateau at 300 mg Q2W'], ['Flat curve', 'DREAM', 'Bottom of curve missed'], ['Adaptive allocation', 'ASTIN', 'Futility'], ['Strength × frequency', 'Tapinarof', '1% once daily practical']]),
        ('Design steps', [('Span.', 'Bottom to plateau.'), ('Titration.', 'If tolerability limits.'), ('Interval.', 'For biologics.'), ('Benchmark.', 'Active arm if needed.'), ('Model.', 'Emax, MCP-Mod or Bayesian.')]),
        ('Worked example (calculator defaults)', ['E₀ 2.3, Emax 14, ED50 0.1: target 10 needs 0.122; effects at 0.05–0.4 run 7.0 to 13.5 (illustrative).']),
        [('Semaglutide', '−6.0% to −13.8% vs −2.3% placebo.'), ('Tirzepatide', 'HbA1c −1.06% to −1.94%; GI 23–66%.'), ('Dupilumab', 'EASI −45% to −74% vs −18%.'),
         ('DREAM', '48%, 39%, 52% reductions: flat.'), ('ASTIN', 'Stopped for futility.'), ('Tapinarof', 'Success 36–65% vs 5–11%.')],
        ['Chooses Phase 3 dose', 'Shows plateau and tolerability', 'Can stop early (adaptive)'], ['Larger than PoC', 'Flat curves leave questions', 'Adaptive designs are complex'],
        [('Goal.', 'Describe the curve.'), ('Span.', 'Include low doses.'), ('Biologics.', 'Interval matters.'), ('Topicals.', 'Strength × frequency.'), ('Model.', 'Emax/MCP-Mod/Bayesian.')],
        [('What did DREAM fail to define?', 'The bottom of the curve: all doses were near maximal effect.'), ('Why did dupilumab test intervals?', 'To find the least frequent regimen that keeps efficacy.'),
         ('Why did ASTIN use adaptive allocation?', 'To concentrate patients on informative doses among 15 options.'), ('Why two vehicles in the tapinarof study?', 'To match application frequency.'),
         ('What does the Emax model add?', 'A continuous curve, ED50 and plateau, rather than pairwise tests.')],
        ['ICH E4. Dose-response information to support drug registration. 1994.', "O'Neil PM, et al. Lancet 2018;392:637–49.", 'Krams M, et al. Stroke 2003;34:2543–8.'])

    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Six dose–response curves</h2><div style="margin-top:16px"></div>'
    comp += table(['', 'Semaglutide', 'Tirzepatide', 'Dupilumab', 'DREAM', 'ASTIN', 'Tapinarof'], [
        ['n', '957', '318', '380', '621', '966', '~228 (6 arms)'], ['Doses', '5 + lira', '4 + dula', '5 regimens', '3', '15', '2 × 2'],
        ['Curve', 'Rising', 'Rising, no plateau', 'Plateau', 'Flat', 'None (futile)', 'Rising'], ['Analysis', 'ANCOVA', 'Bayesian', 'LS mean', 'Rate ratio', 'Bayesian adaptive', 'Proportions'],
        ['Drug type', 'Peptide', 'Peptide', 'mAb', 'mAb', 'Protein', 'Topical']])
    comp += '<p class="fnote">Tapinarof total calculated from 152 drug + 75 vehicle participants with adverse-event data (227); the abstract does not state the randomized total.</p>'
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'Semaglutide', 'Tirzepatide', 'Dupilumab', 'DREAM', 'ASTIN', 'Tapinarof'], [
        ['Allocation (fixed equal)', '!6:1 per arm', 'Equal', 'Equal', 'Equal', '!Adaptive', 'Equal'], ['Active arm (none)', '!Liraglutide', '!Dulaglutide', 'None', 'None', 'None', 'None'],
        ['Titration (none)', '!Every 4 wk', 'None', 'None', 'None', 'None', 'None'], ['Factor (dose only)', 'Dose', 'Dose', '!Dose × interval', 'Dose', 'Dose', '!Strength × frequency']])
    comp += '<h3>Choosing a dose-ranging design · a short guide</h3>' + steplist([('Tolerability-limited?', 'Titrate (Chapter 1).'), ('Need positioning?', 'Add an active arm (Chapters 1–2).'),
        ('Long-acting biologic?', 'Test intervals (Chapter 3).'), ('Unknown curve bottom?', 'Include low doses (Chapter 4 lesson).'), ('Many candidate doses?', 'Adaptive allocation (Chapter 5).'), ('Topical?', 'Strength × frequency (Chapter 6).')]) + '</section>\n'

    body = primer + '</section>\n' + foc + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c1 + c2 + c3 + c4 + c5 + c6 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'Dose-ranging and the Emax model'), ('calculator', 'TOOL', 'Calculator', 'Emax dose-response'), ('infocus', 'IN FOCUS', 'Dose-ranging', 'Six curve patterns'),
           ('sema-obesity', 'CHAPTER 1', 'Semaglutide', 'Titrated doses + active arm'), ('tirz-ph2', 'CHAPTER 2', 'Tirzepatide', 'Bayesian, active arm'), ('dupi-2b', 'CHAPTER 3', 'Dupilumab', 'Dose × interval'),
           ('dream', 'CHAPTER 4', 'DREAM', 'Flat curve'), ('astin-dr', 'CHAPTER 5', 'ASTIN', 'Adaptive, futility'), ('tapinarof-2', 'CHAPTER 6', 'Tapinarof', 'Topical factorial'), ('compare', 'PART THREE', 'Across the volume', 'Variability and a guide')]
    return page(6, 'Dose-ranging', 'VOLUME 6 OF 16 · PHASE IIb', 'Dose-Ranging: Phase IIb',
                'Six dose-ranging trials, each with a different curve: rising with titration, rising without a plateau, a plateau by interval, flat, futile under adaptive allocation, and a topical strength × frequency grid.',
                [('s1', 'Drug doses'), ('s3', 'Alternative / active'), ('s2', 'Placebo / vehicle')], toc, body, tool_js, ready)
