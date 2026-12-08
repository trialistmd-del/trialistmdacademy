import sys; sys.path.insert(0, './lib'); sys.path.insert(0, './vols')
from tmd_no import *
from infocus import infocus, QA_CSS
from n02_timeline import *

def build(ready):
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>The first human doses: single, then multiple, ascending</h2>\n  <div style="margin-top:16px"></div>' + col(
        'A first-in-human (FIH) programme gives a new drug to people for the first time, in small cohorts at rising doses. The <b>single ascending dose (SAD)</b> part gives one dose per participant; the <b>multiple ascending dose (MAD)</b> part gives repeated doses, usually for 1–4 weeks, to see accumulation and steady state. The aims are safety, tolerability and pharmacokinetics (PK), often with pharmacodynamics (PD).',
        'The starting dose comes from animal data. The US FDA 2005 guidance converts the no-observed-adverse-effect level (NOAEL) to a human-equivalent dose (HED) by body-surface-area scaling and divides by a safety factor of at least 10 to give the maximum recommended starting dose (MRSD). For high-risk biologics the minimal anticipated biological effect level (MABEL) is used instead. The EMA guideline on first-in-human trials, first issued after the TGN1412 events of 2006 and revised in July 2017 after the BIA 10-2474 events of 2016, says that in most cases the starting dose should be (just) below pharmacologically or biologically active levels, advocates sentinel dosing in any cohort, and requires a clear exposure limit in the protocol.',
        'The variants in this volume: <b>healthy volunteers dosed together without sentinels</b> (TGN1412); <b>SAD, food and MAD parts overlapping within one protocol</b> (BIA 10-2474); <b>SAD in volunteers, MAD in patients</b> (evolocumab, tirzepatide); <b>a single-dose stage followed by a multiple-dose stage in one protocol</b> (inclisiran); and <b>patients only from the first dose</b> (nusinersen).')
    primer += schem('The generic SAD/MAD structure', [
        [B('Starting dose', 'NOAEL → HED → MRSD, or MABEL / PAD for high-risk agents', c='note')],
        [B('SAD cohort 1', 'sentinels (e.g. 1 active + 1 placebo), then the rest', c='a1')],
        [B('Data review', 'safety, PK, PD before the next dose', c='key')],
        [B('SAD cohorts 2…k', 'escalate by pre-set steps to the exposure limit', c='a1')],
        [B('MAD cohorts', 'doses chosen from SAD exposure and predicted accumulation', 'healthy volunteers or patients', c='a3')],
        [B('Output', 'tolerated dose range, PK, PD; doses for Phase II', c='end')],
    ])
    primer += primer_patterns()
    primer += '<h3>The arithmetic of a starting dose</h3>' + col(
        'HED (mg/kg) = animal NOAEL × (animal K<sub>m</sub> ÷ human K<sub>m</sub> 37), where K<sub>m</sub> is body weight divided by body surface area (mouse 3, rat 6, monkey 12, dog 20). MRSD = HED ÷ safety factor (at least 10). For a rat NOAEL of 10 mg/kg: HED = 10 × 6/37 = 1.62 mg/kg; MRSD = 0.162 mg/kg, or 9.7 mg for a 60 kg adult.',
        'If a MABEL estimate (from receptor occupancy or in-vitro activity) is lower, the lower value is the starting dose. Escalation then proceeds by fold-steps until the pre-set exposure limit, with cohort sizes, sentinels and placebo set in the protocol. The tool below combines these steps.')
    primer += '''
  <form class="calc tool" id="t2" onsubmit="return false" aria-label="First-in-human dose planner">
    <p class="cgroup">1 · Starting dose</p>
    <div><label for="t2-sp">Most sensitive species</label><select id="t2-sp"><option value="3">Mouse (Km 3)</option><option value="6" selected>Rat (Km 6)</option><option value="12">Monkey (Km 12)</option><option value="20">Dog (Km 20)</option></select></div>
    <div><label for="t2-no">NOAEL (mg/kg)</label><input id="t2-no" type="number" min="0" step="any" value="10"></div>
    <div><label for="t2-sf">Safety factor</label><input id="t2-sf" type="number" min="1" step="1" value="10"></div>
    <div><label for="t2-wt">Body weight (kg)</label><input id="t2-wt" type="number" min="1" step="1" value="60"></div>
    <div><label for="t2-mb">MABEL or PAD estimate, mg (0 if none)</label><input id="t2-mb" type="number" min="0" step="any" value="2"></div>
    <div class="out full" id="t2-o1" aria-live="polite"></div>
    <p class="cgroup">2 · Escalation plan</p>
    <div><label for="t2-top">Highest planned dose (mg)</label><input id="t2-top" type="number" min="0" step="any" value="100"></div>
    <div><label for="t2-st">Fold-step between cohorts</label><input id="t2-st" type="number" min="1.1" step="0.1" value="3"></div>
    <div><label for="t2-ca">Active per cohort</label><input id="t2-ca" type="number" min="1" step="1" value="6"></div>
    <div><label for="t2-cp">Placebo per cohort</label><input id="t2-cp" type="number" min="0" step="1" value="2"></div>
    <div class="out full" id="t2-o2" aria-live="polite"></div>
    <details class="steps full" open><summary>How this was calculated</summary><div class="scroll" id="t2-tab"></div></details>
  </form>
  <p class="fnote">HED = NOAEL × animal Km ÷ 37; MRSD = HED ÷ safety factor; flat dose = MRSD × body weight. Starting dose = the lower of the MRSD flat dose and the MABEL/PAD estimate. Doses rise by the fold-step until the highest planned dose, which is used as the last cohort. Defaults: rat NOAEL 10 mg/kg, safety factor 10, 60 kg → MRSD 9.73 mg; MABEL 2 mg → start 2 mg; 3-fold steps to 100 mg give 2, 6, 18, 54 and 100 mg: 5 cohorts, 40 participants. Illustrative values, not from any one drug.</p>'''
    primer += '<h3>Designing a SAD/MAD programme, step by step</h3>' + steplist([
        ('Choose the population.', 'Healthy volunteers when the drug is expected to be safe and PD can be read in them; patients when the drug is toxic, the route invasive (intrathecal) or the effect needs disease or background therapy.'),
        ('Set the starting dose.', 'Use the tool: NOAEL-based MRSD, compared with MABEL or PAD; take the lower for agonists and immune-active agents.'),
        ('Plan sentinels and cohort size.', 'Dose one or two sentinels (with placebo) and observe before the rest of the cohort; typical cohorts are 6 active and 2 placebo.'),
        ('Fix the escalation steps and the exposure limit.', 'Smaller steps when the dose–response is steep or unknown; state the maximum exposure in the protocol.'),
        ('Pre-specify review and stopping rules.', 'Which data are reviewed before each cohort, and which adverse events stop dosing in a participant, a cohort or the study.'),
        ('Plan the MAD from SAD data.', 'Predict accumulation from SAD half-life; start MAD only when enough SAD exposure has been reviewed.'),
    ])
    tool_js = r'''
  (function(){ if(!$('t2')) return;
    function run(){
      var sp=num('t2-sp'), no=num('t2-no'), sf=num('t2-sf'), wt=num('t2-wt'), mb=num('t2-mb'), o1=$('t2-o1');
      if(!(no>0&&sf>=1&&wt>0&&mb>=0)){ o1.innerHTML='<p>Enter a NOAEL, a safety factor of at least 1, body weight and a MABEL of 0 or more.</p>'; $('t2-o2').innerHTML=''; $('t2-tab').innerHTML=''; return; }
      var hed=no*sp/37, mrsd=hed/sf, flat=mrsd*wt, start=(mb>0? Math.min(flat,mb) : flat);
      o1.innerHTML='<div><b>'+f(hed,3)+'</b><span>HED, mg/kg</span></div><div><b>'+f(mrsd,4)+'</b><span>MRSD, mg/kg</span></div><div><b>'+f(flat,2)+' mg</b><span>MRSD at '+wt+' kg</span></div><div><b>'+f(start,2)+' mg</b><span>starting dose ('+(mb>0&&mb<flat?'MABEL/PAD lower':'MRSD')+')</span></div>';
      var top=num('t2-top'), st=num('t2-st'), ca=Math.round(num('t2-ca')), cp_=Math.round(num('t2-cp')), o2=$('t2-o2');
      if(!(top>=start&&st>1&&ca>=1&&cp_>=0)){ o2.innerHTML='<p>Highest dose must be at least the starting dose, and the fold-step above 1.</p>'; $('t2-tab').innerHTML=''; return; }
      var d=[start]; while(d[d.length-1]*st<top && d.length<40) d.push(d[d.length-1]*st); if(d[d.length-1]<top) d.push(top);
      var n=d.length, tot=n*(ca+cp_);
      o2.innerHTML='<div><b>'+n+'</b><span>cohorts</span></div><div><b>'+tot+'</b><span>participants ('+n*ca+' active, '+n*cp_+' placebo)</span></div><div><b>'+f(top/start,1)+'×</b><span>range from first to last dose</span></div>';
      var h='<table class="ttab"><thead><tr><th>Step</th><th>Formula</th><th>Value</th></tr></thead><tbody>';
      h+='<tr><td>HED</td><td>'+no+' × '+sp+' ÷ 37</td><td>'+f(hed,3)+' mg/kg</td></tr>';
      h+='<tr><td>MRSD</td><td>'+f(hed,3)+' ÷ '+sf+'</td><td>'+f(mrsd,4)+' mg/kg = '+f(flat,2)+' mg</td></tr>';
      h+='<tr><td>Start</td><td>lower of MRSD and MABEL/PAD</td><td>'+f(start,2)+' mg</td></tr>';
      d.forEach(function(x,i){ h+='<tr><td>Cohort '+(i+1)+'</td><td>'+(i===0?'start':(i===n-1&&x===top?'capped at highest planned dose':'previous × '+st))+'</td><td class="'+(i===n-1?'e':'')+'">'+(x<10?f(x,2):f(x,1))+' mg</td></tr>'; });
      $('t2-tab').innerHTML=h+'</tbody></table>';
    }
    bindTool('t2', run);
  })();
'''
    cite_sfx = lambda doi, pmid: f' · doi:{doi} · PMID {pmid}'

    # ---------------- ch1 TGN1412
    c1 = chapter('tgn1412', 1, 'FIH · Healthy volunteers · Agonist antibody · No sentinel',
        'TGN1412 · Six volunteers dosed at once',
        'Suntharalingam G, Perry MR, Ward S, et al. N Engl J Med 2006;355:1018–28' + cite_sfx('10.1056/NEJMoa063842', 16908486),
        [('Volunteers', '6 + 2', 'TGN1412 + placebo, healthy young men'), ('Onset', '< 90 min', 'cytokine release after one IV dose'), ('Critical illness', '12–16 h', 'lung injury, renal failure, DIC'),
         ('Organ support', '8 and 16 days', 'in the 2 most severe cases'), ('Survival', '6 of 6', 'all survived')],
        schem('TGN1412: what happened', [
            [B('Superagonist anti-CD28 monoclonal antibody', 'stimulates T cells directly')],
            [B('8 healthy volunteers, same day', '6 TGN1412, 2 placebo, single IV dose', 'dosed about 10 minutes apart; no sentinel', c='a2')],
            [B('< 90 min', 'systemic inflammatory response, cytokine surge', c='key'), B('12–16 h', 'critical illness: lungs, kidneys, coagulation', c='key'), B('< 24 h', 'lymphocyte and monocyte depletion', c='key')],
            [B('Intensive care', 'dialysis, methylprednisolone, anti-IL-2 receptor antibody', c='end')],
            [B('All six survived', '30-day clinical course documented', c='a3')],
        ]),
        [('Drug', 'TGN1412, a superagonist anti-CD28 monoclonal antibody that directly stimulates T cells'),
         ('Population', 'Eight healthy young male volunteers at a contract research organization: six received TGN1412 and two placebo'),
         ('Design', 'Double-blind, randomized, placebo-controlled Phase 1, single intravenous dose; all eight dosed on the same day, at 10-minute intervals according to the lead author (BMJ 2006;332:683)'),
         ('Clinical course', 'Cytokine release syndrome within 90 minutes; critical illness at 12–16 hours; lymphocyte and monocyte depletion within 24 hours'),
         ('Treatment', 'Intensive cardiopulmonary support including dialysis, high-dose methylprednisolone and an anti-IL-2 receptor antibody'),
         ('Outcome', 'All survived; 2 had prolonged shock and ARDS needing organ support for 8 and 16 days')],
        bars('TGN1412: timing of events after a single dose', [(None, [
            ('Cytokine release begins', 1.5, 2, None, 'within 90 minutes'), ('Critical illness (latest)', 16, 2, None, '12–16 hours'), ('Lymphocyte and monocyte depletion', 24, 2, None, 'within 24 hours')])],
            xmax=24, unit=' h', step=6, label_w=250,
            note='Upper bounds of the time windows reported in the abstract; bars show "by this time", not exact onset.')
        + dtable(['Outcome', 'Patients'], [['Systemic inflammatory response', '6 of 6'], ['Critical illness requiring ICU', '6 of 6'], ['Prolonged shock and ARDS', '2 (organ support 8 and 16 days)'], ['Survived', '6 of 6']]),
        col('The trial produced no efficacy data; its importance is entirely about safety. The authors documented a systemic inflammatory response syndrome in the absence of infection, endotoxin or underlying disease.'),
        [('Why the design failed.', 'All active participants received the drug at about the same time, so the reaction in the first was not seen before the others were dosed. A sentinel approach, in which one or two participants are dosed and observed first, would have limited harm to one person.'),
         ('What changed.', 'The first EMA guideline on first-in-human trials followed these events (EMA 2007), emphasising risk factors such as agonist mechanism and immune targets, the MABEL approach to the starting dose, sentinel dosing and staggered administration.')],
        ('one event, many causes.', 'Species differences in CD28 biology, an agonist mechanism, the starting dose basis and simultaneous dosing all contributed; no single change would have made the trial safe.'),
        levers('TGN1412', 'Each lever below is now addressed explicitly in FIH protocols.', [
            ['Dosing schedule', 'All six dosed the same day', 'Sentinel dosing with observation', 'Exposed six people instead of one.'],
            ['Starting-dose basis', 'Animal toxicology', 'MABEL from human-relevant in-vitro data', 'Starting exposure was pharmacologically active in humans.'],
            ['Route and rate', 'Single IV dose', 'Slow infusion that can be stopped', 'No chance to stop exposure once symptoms began.'],
            ['Population', 'Healthy volunteers', 'Patients for high-risk immune agonists', 'No possible benefit to offset the risk.'],
        ]),
        proscons(['Detailed clinical documentation for others to learn from.', 'All participants survived with intensive care.', 'Led directly to better FIH guidance in Europe.'],
                 ['No sentinel dosing or staggering.', 'Agonist immune mechanism underestimated.', 'Single IV administration could not be stopped.', 'Healthy volunteers exposed to an immune-activating agent.'],
                 ptitle='What the case provided', ctitle='Design failures'),
        ['Suntharalingam G, Perry MR, Ward S, et al. Cytokine storm in a phase 1 trial of the anti-CD28 monoclonal antibody TGN1412. N Engl J Med 2006;355:1018–28. doi:10.1056/NEJMoa063842',
         'van Gerven J, Bonelli M. Commentary on the EMA Guideline on strategies to identify and mitigate risks for first-in-human and early clinical trials with investigational medicinal products. Br J Clin Pharmacol 2018 (PMC6005602).'],
        timeline=tl_tgn(), heff='Clinical course', hsaf='Safety lesson')

    # ---------------- ch2 BIA 10-2474
    c2 = chapter('bia', 2, 'FIH · Healthy volunteers · Combined SAD/food/MAD protocol · Small molecule',
        'BIA 10-2474 · Harm in the highest multiple-dose cohort',
        'Kerbrat A, Ferré JC, Fillatre P, et al. N Engl J Med 2016;375:1717–25' + cite_sfx('10.1056/NEJMoa1604221', 27806235),
        [('Earlier participants', '84', 'no severe adverse events'), ('SAD range', '0.25–100 mg', 'single oral doses'), ('MAD range', '2.5–20 mg', 'daily × 10 days'),
         ('Final cohort', '50 mg/day', '6 active, 2 placebo'), ('Onset', 'Day 5', 'neurologic syndrome in 3 of 4 reported')],
        schem('BIA 10-2474: programme structure', [
            [B('Oral reversible FAAH inhibitor', 'healthy volunteers')],
            [B('SAD · 8 cohorts', '0.25 → 100 mg single doses', 'Jul–Oct 2015', c='a1'), B('Food part · 12 volunteers', '40 mg fasted, then fed', 'Oct–Nov 2015', c='a3'), B('MAD · cohorts 1–4', '2.5 → 20 mg daily × 10 days', 'Oct–Dec 2015; started before SAD ended', c='a3')],
            [B('84 active participants dosed; no severe adverse events', c='key')],
            [B('Next MAD cohort: 50 mg/day', '6 active, 2 placebo', c='a2')],
            [B('From day 5: acute neurologic syndrome', 'headache, cerebellar syndrome, memory impairment, altered consciousness', c='end')],
        ]),
        [('Drug', 'BIA 10-2474, an orally administered reversible fatty acid amide hydrolase (FAAH) inhibitor'),
         ('Population', 'Healthy volunteers'),
         ('Design', 'One combined double-blind, placebo-controlled protocol with SAD (0.25–100 mg), food-interaction (40 mg) and MAD (2.5–20 mg daily for 10 days) parts that overlapped in time; 84 active participants dosed, then a 50 mg/day MAD cohort (6 active, 2 placebo)'),
         ('Report', 'Neurologic adverse events in the final cohort; 4 of 6 active participants consented to publication'),
         ('Findings', 'Acute, rapidly progressive neurologic syndrome in 3 of 4 from day 5; MRI showed bilateral symmetric lesions with microhaemorrhages, mainly pons and hippocampi'),
         ('Outcome', 'One brain death; two improved with residual memory impairment or cerebellar syndrome; one asymptomatic')],
        bars('BIA 10-2474: highest daily dose reached in each part', [(None, [
            ('SAD (single dose)', 100, 1, None, '0.25–100 mg'), ('MAD before the final cohort', 20, 1, None, '2.5–20 mg/day × 10 days'), ('Final MAD cohort', 50, 2, None, '50 mg/day; harm from day 5')])],
            xmax=100, unit=' mg', step=25, label_w=230,
            note='The final cohort was 2.5 times the previous highest repeated daily dose (calculated: 50 ÷ 20), although it was below the highest single dose already given.')
        + dtable(['Participant (of 4 reported)', 'Outcome'], [['1', 'Brain death'], ['2', 'Improved; residual memory impairment'], ['3', 'Improved; residual cerebellar syndrome'], ['4', 'Asymptomatic']]),
        col('The underlying mechanism of the toxic cerebral syndrome remained unknown at publication. It appeared only with repeated dosing at the highest dose level, after 84 participants at lower or single doses had no severe adverse events.'),
        [('Why single-dose safety did not protect the MAD.', 'A 100 mg single dose was tolerated, but 50 mg every day accumulates exposure over time. Single-dose tolerance does not cap repeated-dose risk; MAD doses must be planned from SAD exposure and predicted accumulation.'),
         ('What changed.', 'The EMA guideline was revised in July 2017. It addresses integrated protocols with several parts, requires adequate data review before each new cohort or part, asks for a clear exposure limit, and discourages doses above the pharmacodynamic range.')],
        ('what the paper can and cannot say.', 'Only 4 of 6 active participants consented to publication, and the mechanism was unknown. The dose-step and exposure arguments are design lessons drawn from the structure of the programme, not conclusions of the paper.'),
        levers('the BIA 10-2474 programme', 'Most FIH programmes today combine SAD, MAD and food parts; this case shows what that structure must control.', [
            ['Programme structure', 'Combined protocol; MAD began 3 days before the last SAD cohort', 'SAD completed and reviewed before any MAD', 'Faster, but repeated dosing started before the full single-dose range was known.'],
            ['MAD step size', '20 → 50 mg/day (2.5×)', 'Smaller steps near the top', 'Larger jump into untested repeated exposure.'],
            ['Upper limit', 'Escalation above PD-active doses', 'Exposure cap at the PD range', 'Exposure beyond what was needed pharmacologically.'],
            ['Sentinels', 'Only SAD cohort 1 (1 active + 1 placebo, 24 h ahead)', 'Sentinels in every SAD and MAD cohort', 'Six active participants exposed together in later cohorts.'],
        ]),
        proscons(['Sequential cohorts with placebo.', '84 participants before the event with no severe adverse events.', 'Rapid clinical and MRI documentation.'],
                 ['Large final step in repeated dose.', 'Dosing beyond the pharmacodynamic range.', 'Delayed-onset toxicity (day 5) not caught by within-cohort sentinels.', 'Mechanism unknown.'],
                 ptitle='What the programme did', ctitle='Design weaknesses'),
        ['Kerbrat A, Ferré JC, Fillatre P, et al. Acute neurologic disorder from an inhibitor of fatty acid amide hydrolase. N Engl J Med 2016;375:1717–25. doi:10.1056/NEJMoa1604221',
         'European Medicines Agency. Guideline on strategies to identify and mitigate risks for first-in-human and early clinical trials with investigational medicinal products. July 2017.'],
        timeline=tl_bia(), heff='Clinical course', hsaf='Safety lesson')

    # ---------------- ch3 evolocumab
    c3 = chapter('evolocumab', 3, 'FIH · SAD in volunteers, MAD in patients · Monoclonal antibody',
        'Evolocumab (AMG 145) · Reading the target effect in Phase 1',
        'Dias CS, Shaywitz AJ, Wasserman SM, et al. J Am Coll Cardiol 2012;60:1888–98' + cite_sfx('10.1016/j.jacc.2012.08.986', 23083772),
        [('Participants', '113', '85 AMG 145, 28 placebo'), ('Single dose', '−64%', 'LDL-C, up to, ≥ 21 mg'), ('Repeated dose', '−81%', 'LDL-C, up to, ≥ 35 mg weekly'),
         ('Serious AEs', '0', 'none reported'), ('TEAEs', '69% vs 71%', 'AMG 145 vs placebo, Phase 1a')],
        schem('Evolocumab Phase 1: two studies, two populations', [
            [B('Phase 1a · healthy adults', 'single dose', c='a1'), B('Phase 1b · hypercholesterolaemia on statins', 'multiple doses', c='a3')],
            [B('SC 7, 21, 70, 210, 420 mg; IV 21 or 420 mg; or placebo', c='a1'), B('SC 14 or 35 mg weekly ×6; 140 or 280 mg every 2 weeks ×3; 420 mg every 4 weeks ×2; or placebo', c='a3')],
            [B('Extra Phase 1b cohorts', '11 on high-dose statins and 6 with heterozygous FH: 140 mg or placebo every 2 weeks ×3', c='note')],
            [B('Readout', 'safety; LDL-C change vs placebo', c='end')],
        ]),
        [('Drug', 'AMG 145 (evolocumab), a fully human monoclonal antibody to PCSK9'),
         ('Phase 1a', 'Healthy adults randomized to a single dose: 7, 21, 70, 210 or 420 mg SC; 21 or 420 mg IV; or placebo'),
         ('Phase 1b', 'Hypercholesterolaemic adults on low- to moderate-dose statins: 14 or 35 mg weekly ×6, 140 or 280 mg every 2 weeks ×3, 420 mg every 4 weeks ×2, or placebo'),
         ('Additional cohorts', '11 participants on high-dose statins and 6 with heterozygous familial hypercholesterolaemia: 140 mg or placebo every 2 weeks ×3'),
         ('Sample size', 'AMG 145 n = 85; placebo n = 28'),
         ('Result', 'LDL-C reduced up to 64% after one dose ≥ 21 mg and up to 81% with repeated doses ≥ 35 mg weekly; no serious adverse events')],
        bars('Evolocumab Phase 1: maximum LDL-C reduction vs placebo', [(None, [
            ('Single dose ≥ 21 mg (healthy adults)', 64, 1, None, 'p < 0.0001'), ('Repeated ≥ 35 mg weekly (patients on statins)', 81, 3, None, 'p < 0.001')])],
            label_w=290, note='"Up to" values from the abstract: the largest reductions observed, not means across all doses.'),
        bars('Treatment-emergent adverse events', [
            ('Phase 1a (healthy)', [('AMG 145', 69, 1, None, ''), ('Placebo', 71, 2, None, '')]),
            ('Phase 1b (patients)', [('AMG 145', 65, 1, None, ''), ('Placebo', 64, 2, None, '')])],
            legend=[('s1', 'AMG 145'), ('s2', 'Placebo')], note='No serious adverse events occurred in either study.'),
        [('Why patients in the MAD.', 'The therapeutic question is whether PCSK9 inhibition adds LDL-C lowering on top of statins, which raise PCSK9. Only patients on statins can answer that, so the multiple-dose study moved straight to them, including the hardest cases (high-dose statins, heterozygous FH).'),
         ('Why test intervals in Phase 1.', 'Weekly, two-weekly and four-weekly schedules were compared early, which shaped the dosing options tested later.')],
        ('Phase 1 effect sizes.', 'The "up to" reductions are the best results across cohorts of a few participants each; they are not estimates for any single regimen.'),
        levers('the evolocumab Phase 1 programme', 'Splitting populations between SAD and MAD is common when the drug acts on a disease or background-therapy pathway.', [
            ['MAD population', 'Patients on statins', 'Healthy volunteers', 'Read the clinically relevant effect early; more variability.'],
            ['Routes', 'SC and IV in SAD', 'SC only', 'Absolute exposure reference for the SC formulation.'],
            ['Dosing intervals', 'Weekly, 2-weekly, 4-weekly', 'One interval', 'Informed later regimen choice.'],
            ['Special cohorts', 'High-dose statins, heterozygous FH', 'Typical patients only', 'Showed effect where PCSK9 is most up-regulated.'],
        ]),
        proscons(['Target effect (LDL-C) seen from Phase 1.', 'Hard-to-treat cohorts included early.', 'Several intervals and routes compared.', 'Placebo control in both studies.'],
                 ['Small cohorts per regimen.', 'Two studies with different populations complicate pooling.', 'Short exposure; no long-term safety.']),
        ['Dias CS, Shaywitz AJ, Wasserman SM, et al. Effects of AMG 145 on low-density lipoprotein cholesterol levels: results from 2 randomized, double-blind, placebo-controlled, ascending-dose phase 1 studies in healthy volunteers and hypercholesterolemic subjects on statins. J Am Coll Cardiol 2012;60:1888–98. doi:10.1016/j.jacc.2012.08.986'],
        timeline=tl_evo(), heff='Pharmacodynamics', hsaf='Safety')

    # ---------------- ch4 inclisiran
    c4 = chapter('inclisiran', 4, 'FIH · SAD and multiple-dose phases in one study · siRNA',
        'Inclisiran · One dose, six months of effect',
        'Fitzgerald K, White S, Borodovsky A, et al. N Engl J Med 2017;376:41–51 · NCT02314442' + cite_sfx('10.1056/NEJMoa1609243', 27959715),
        [('SAD doses', '25–800 mg', 'single SC injection'), ('Randomization', '3:1', 'inclisiran vs placebo'), ('LDL-C, single dose', '−50.6%', 'up to, at day 84'),
         ('LDL-C, multiple doses', '−59.7%', 'up to, at day 84'), ('Serious AEs', '0', 'no discontinuations for AEs')],
        schem('Inclisiran Phase 1: two phases in one protocol', [
            [B('Healthy volunteers with LDL-C ≥ 100 mg/dL', 'randomized 3:1 inclisiran : placebo; 4–8 per cohort')],
            [B('Single-ascending-dose phase', '25 · 100 · 300 · 500 · 800 mg SC', c='a1'), B('Multiple-dose phase', '125 mg weekly ×4 · 250 mg every other week ×2 · 300 or 500 mg monthly ×2', 'with or without a statin', c='a3')],
            [B('Readout', 'safety; PCSK9 and LDL-C to day 84 and beyond', c='end')],
        ]),
        [('Drug', 'Inclisiran (ALN-PCSsc), a long-acting RNA interference therapeutic that inhibits PCSK9 synthesis'),
         ('Population', 'Healthy volunteers with LDL-C ≥ 100 mg/dL'),
         ('Design', 'Randomized 3:1, single-blind, placebo-controlled, adaptive (safety review committee); single-dose phase followed by a multiple-dose phase. Single-ascending-dose phase (25, 100, 300, 500, 800 mg) and multiple-dose phase (125 mg weekly ×4; 250 mg every other week ×2; 300 or 500 mg monthly ×2), with or without statin; 4–8 per cohort'),
         ('Endpoints', 'Safety; PCSK9, LDL-C and exploratory lipids'),
         ('Result', 'Single doses ≥ 300 mg cut PCSK9 up to 74.5% and doses ≥ 100 mg cut LDL-C up to 50.6% at day 84; effects maintained at day 180 for ≥ 300 mg'),
         ('Safety', 'Adverse events mild or moderate; no serious adverse events; one grade 3 γ-glutamyltransferase rise attributed to statin')],
        bars('Inclisiran: maximum reduction from baseline at day 84', [
            ('Single dose', [('PCSK9 (≥ 300 mg)', 74.5, 1, None, 'least-squares mean'), ('LDL-C (≥ 100 mg)', 50.6, 3, None, 'least-squares mean')]),
            ('Multiple doses', [('PCSK9', 83.8, 1, None, 'least-squares mean'), ('LDL-C', 59.7, 3, None, 'least-squares mean')])],
            legend=[('s1', 'PCSK9'), ('s3', 'LDL-C')],
            note='"Up to" values from the abstract: the largest least-squares mean reductions across dose cohorts. Reductions with single doses of 300 mg or more were maintained at day 180.'),
        col('The most common adverse events were cough, musculoskeletal pain, nasopharyngitis, headache, back pain and diarrhoea, all mild or moderate. There were no serious adverse events or discontinuations due to adverse events.'),
        [('Why combine single and multiple doses.', 'A long-acting siRNA needs to show both how long one dose lasts and whether repeat dosing adds anything. Running both phases under one protocol, in a population with raised LDL-C, answered both and tested the effect with and without a statin.'),
         ('Why volunteers with raised LDL-C.', 'They are healthy enough for a first-in-human study but have enough LDL-C for a reduction to be measured.')],
        ('durability vs safety window.', 'A drug whose effect lasts six months also keeps acting for six months if a problem appears. Small cohorts (4–8) cannot detect rare adverse events.'),
        levers('the inclisiran Phase 1 study', 'Long duration of effect changes what a FIH study must measure.', [
            ['Structure', 'Single and multiple doses in one study', 'Separate SAD and MAD studies', 'Faster; one population and protocol.'],
            ['Population', 'Volunteers with LDL-C ≥ 100 mg/dL', 'Normolipidaemic volunteers', 'Measurable LDL-C effect.'],
            ['Background therapy', 'With and without statin', 'No statin', 'Tested the add-on use case.'],
            ['Follow-up', 'Beyond day 180', 'Day 28–84', 'Showed durability that supports twice-yearly dosing.'],
        ]),
        proscons(['Durability shown in Phase 1.', 'Statin interaction tested early.', 'Placebo-controlled with 3:1 allocation.', 'No serious adverse events.'],
                 ['Small cohorts.', 'Long-acting effect cannot be reversed quickly.', 'Healthy volunteers, not patients with ASCVD.']),
        ['Fitzgerald K, White S, Borodovsky A, et al. A highly durable RNAi therapeutic inhibitor of PCSK9. N Engl J Med 2017;376:41–51. doi:10.1056/NEJMoa1609243'],
        timeline=tl_inc(), heff='Pharmacodynamics', hsaf='Safety')

    # ---------------- ch5 nusinersen
    c5 = chapter('nusinersen', 5, 'FIH · Patients only · Intrathecal antisense oligonucleotide',
        'Nusinersen · When healthy volunteers cannot be used',
        'Chiriboga CA, Swoboda KJ, Darras BT, et al. Neurology 2016;86:890–7' + cite_sfx('10.1212/WNL.0000000000002445', 26865511),
        [('Children', '28', 'SMA types 2 and 3, aged 2–14'), ('Doses', '1 · 3 · 6 · 9', 'mg, single intrathecal'), ('CSF half-life', '4–6 months', 'after initial clearance'),
         ('HFMSE at 3 months', '+3.1', 'points, 9 mg (p = 0.016)'), ('HFMSE at 9–14 months', '+5.8', 'points, 9 mg (p = 0.008)')],
        schem('Nusinersen Phase 1: open-label single ascending dose in children', [
            [B('Medically stable children with SMA types 2 and 3', 'aged 2–14 years')],
            [B('1 mg', 'n = 6', c='a1'), B('3 mg', 'n = 6', c='a1'), B('6 mg', 'n = 6', c='a1'), B('9 mg', 'n = 10', c='a1')],
            [B('Single intrathecal injection; long-term extension', c='key')],
            [B('Readout', 'safety, CSF and plasma PK; exploratory HFMSE and quality of life', c='end')],
        ]),
        [('Drug', 'Nusinersen (ISIS-SMNRx), an antisense oligonucleotide that alters SMN2 splicing'),
         ('Population', 'Medically stable children with SMA types 2 and 3, aged 2–14 years'),
         ('Design', 'Open-label Phase 1 with long-term extension; four ascending single intrathecal doses (1, 3, 6, 9 mg) in cohorts of 6–10'),
         ('Sample size', '28 (6, 6, 6 and 10)'),
         ('Endpoints', 'Safety and tolerability; CSF and plasma PK; exploratory Hammersmith Functional Motor Scale Expanded (HFMSE) and Pediatric Quality of Life Inventory'),
         ('Result', 'Well tolerated; dose-dependent drug levels; CSF half-life 4–6 months; HFMSE +3.1 at 3 months and +5.8 at 9–14 months at 9 mg')],
        bars('Nusinersen 9 mg: change in HFMSE score', [(None, [
            ('3 months after dose', 3.1, 1, None, 'p = 0.016'), ('9–14 months (extension)', 5.8, 1, None, 'p = 0.008')])],
            xmax=8, unit=' pts', step=2, label_w=230,
            note='Exploratory, open-label, uncontrolled change from baseline in the 9 mg cohort (n = 10). Class IV evidence by the authors\' classification.'),
        col('Intrathecal nusinersen was well tolerated with no safety or tolerability concerns identified. Plasma and CSF drug levels were dose-dependent and consistent with preclinical data.'),
        [('Why patients only.', 'The drug is given by lumbar puncture and acts on a disease-specific splicing defect. Exposing healthy volunteers to an intrathecal procedure with no possible benefit, and no measurable target effect, could not be justified.'),
         ('Why single doses with long follow-up.', 'A CSF half-life of 4–6 months means one dose gives months of exposure, so a single-dose design with an extension captured both PK and early clinical signals.')],
        ('uncontrolled efficacy.', 'HFMSE gains in 10 children without a control group are hypothesis-generating; natural variability and practice effects can move motor scores.'),
        levers('the nusinersen Phase 1 study', 'Patients-only FIH changes almost every design lever.', [
            ['Population', 'Children with SMA', 'Healthy adult volunteers', 'Ethical for an invasive route; clinical signals possible.'],
            ['Route', 'Intrathecal', 'Systemic', 'Delivers drug to the CNS target; procedure-related risk.'],
            ['Control', 'None (open-label)', 'Sham procedure', 'Simpler for Phase 1; no causal efficacy claim (sham control came later, in ENDEAR).'],
            ['Follow-up', 'Long-term extension', 'Weeks', 'Captured the long CSF half-life and later motor gains.'],
        ]),
        proscons(['Ethical FIH design for an invasive route.', 'PK and clinical signals from the first study.', 'Long CSF half-life identified early.', 'Supported progression to controlled trials.'],
                 ['No control group.', 'Small cohorts (6–10).', 'Children aged 2–14 only; infants studied later.']),
        ['Chiriboga CA, Swoboda KJ, Darras BT, et al. Results from a phase 1 study of nusinersen (ISIS-SMNRx) in children with spinal muscular atrophy. Neurology 2016;86:890–7. doi:10.1212/WNL.0000000000002445'],
        timeline=tl_nus(), heff='Exploratory efficacy', hsaf='Safety')

    # ---------------- ch6 tirzepatide
    c6 = chapter('tirzepatide', 6, 'FIH · SAD and MAD in volunteers, Phase 1b in patients · Peptide',
        'Tirzepatide (LY3298176) · Titration enters at Phase 1',
        'Coskun T, Sloop KW, Loghin C, et al. Mol Metab 2018;18:3–14 · NCT02759107' + cite_sfx('10.1016/j.molmet.2018.09.009', 30473097),
        [('Participants', '142', 'received ≥ 1 dose (drug, dulaglutide or placebo)'), ('SAD range', '0.25–8 mg', 'healthy subjects'), ('MAD range', '0.5–10 mg', '4 weeks, healthy subjects'),
         ('Phase 1b range', '0.5–15 mg', '4 weeks, type 2 diabetes'), ('Titration', '> 5 mg', 'doses above 5 mg reached by titration')],
        schem('Tirzepatide Phase 1: three parts in one study', [
            [B('Randomized, placebo-controlled, double-blind', 'dulaglutide control in the healthy-subject MAD only')],
            [B('Part 1 · SAD', 'healthy subjects, 0.25–8 mg', c='a1'), B('Part 2 · MAD, 4 weeks', 'healthy subjects, 0.5–10 mg', c='a1'), B('Part 3 · Phase 1b POC, 4 weeks', 'type 2 diabetes, 0.5–15 mg', c='a3')],
            [B('Doses above 5 mg reached by titration', c='note')],
            [B('Readout', 'safety and tolerability (primary); PK; glucose and body weight', c='end')],
        ]),
        [('Drug', 'LY3298176 (tirzepatide), a once-weekly dual GIP and GLP-1 receptor agonist peptide'),
         ('Design', 'Phase 1, randomized, placebo-controlled, double-blind, three parts; dulaglutide 1.5 mg weekly as active control in the healthy-subject MAD'),
         ('Parts', 'SAD 0.25–8 mg and 4-week MAD 0.5–10 mg in healthy subjects; 4-week Phase 1b proof of concept 0.5–15 mg in type 2 diabetes'),
         ('Primary objective', 'Safety and tolerability'),
         ('Sample size', '142 received at least one dose'),
         ('Result', 'PK supported once-weekly dosing; fasting glucose fell 49.12 mg/dL (10 mg) and 43.15 mg/dL (15 mg) vs placebo in type 2 diabetes')],
        bars('Tirzepatide Phase 1: weight loss vs placebo (least-squares mean)', [
            ('Healthy subjects, 4-week MAD', [('1.5 mg', 1.75, 1, None, '95% CI 0.12–3.38'), ('4.5 mg', 5.09, 1, None, '95% CI 3.46–6.72'), ('10 mg', 4.61, 1, None, '95% CI 3.01–6.21')]),
            ('Type 2 diabetes, Phase 1b', [('10 mg', 2.62, 3, None, '95% CI 1.45–3.79'), ('15 mg', 2.07, 3, None, '95% CI 0.88–3.25')])],
            xmax=8, unit=' kg', step=2, legend=[('s1', 'Healthy subjects'), ('s3', 'Type 2 diabetes')],
            note='Bars show the reduction in body weight vs placebo (published as negative differences). 95% CIs from the abstract.')
        + dtable(['Population · dose', 'Fasting glucose vs placebo (mg/dL, 95% CI)'], [['Type 2 diabetes · 10 mg', '−49.12 (−78.14 to −20.12)'], ['Type 2 diabetes · 15 mg', '−43.15 (−73.06 to −13.21)']]),
        col('The most frequent side effects were gastrointestinal (vomiting, nausea, decreased appetite, diarrhoea and abdominal distension) in both healthy subjects and patients; all were dose-dependent and mild to moderate.'),
        [('Why add a patient part.', 'Glucose lowering cannot be judged in people with normal glucose. A 4-week Phase 1b in type 2 diabetes gave proof of concept inside the first-in-human study.'),
         ('Why titration in Phase 1.', 'GI effects were dose-dependent, so doses above 5 mg were reached step by step. Building titration into the first study tells later trials how to reach high doses.')],
        ('short exposure.', 'Four weeks is too short to judge durable glycaemic or weight effects, and the weight results in healthy subjects did not rise steadily with dose (4.5 mg vs 10 mg).'),
        levers('the tirzepatide Phase 1 study', 'Incretin-class drugs need tolerability-driven dosing from the start.', [
            ['Structure', 'SAD, MAD and Phase 1b in one study', 'Separate studies', 'Faster programme; one protocol.'],
            ['Patient part', 'Type 2 diabetes, 4 weeks', 'Healthy subjects only', 'Proof of concept on glucose.'],
            ['Active control', 'Dulaglutide in the healthy MAD', 'Placebo only', 'Benchmarks tolerability and effect against an approved GLP-1 agonist.'],
            ['Dosing', 'Titration above 5 mg', 'Fixed doses', 'Allowed higher doses with GI tolerability.'],
        ]),
        proscons(['Proof of concept within FIH.', 'Active benchmark (dulaglutide).', 'Titration identified early.', 'PK supported once-weekly dosing.'],
                 ['Four weeks only.', 'Dose–weight relationship not monotonic in MAD.', 'GI adverse events dose-dependent.']),
        ['Coskun T, Sloop KW, Loghin C, et al. LY3298176, a novel dual GIP and GLP-1 receptor agonist for the treatment of type 2 diabetes mellitus: from discovery to clinical proof of concept. Mol Metab 2018;18:3–14. doi:10.1016/j.molmet.2018.09.009'],
        timeline=tl_tirz(), heff='Pharmacodynamics', hsaf='Safety')

    # ---------------- in focus
    foc = QA_CSS + infocus('infocus', 'First-in-human', 'First-in-human trials: starting dose, escalation, sentinels and SAD/MAD structure',
        'A <b>first-in-human (FIH) trial</b> is the first administration of a new drug to people. It usually has a <b>single ascending dose (SAD)</b> part and a <b>multiple ascending dose (MAD)</b> part, given to small cohorts at rising doses, with safety, tolerability and PK as the main aims.',
        ('Ways of setting the starting dose', ['', 'NOAEL-based MRSD', 'MABEL', 'PAD'],
         [['Basis', 'Highest animal dose without adverse effects', 'Lowest dose expected to cause any biological effect', 'Dose expected to give pharmacological activity'],
          ['Calculation', 'NOAEL → HED (body-surface scaling) → ÷ safety factor ≥ 10', 'From receptor occupancy, in-vitro potency and PK modelling', 'From animal or in-vitro dose–response'],
          ['Used for', 'Most small molecules', 'Agonists and immune-activating biologics', 'Supplementary check'],
          ['Source', 'FDA 2005 guidance', 'EMA FIH guideline (2007; revised 2017)', 'EMA FIH guideline (2017)']]),
        ('Planning a FIH study', [
            ('Starting dose.', 'Calculate the MRSD and, for higher-risk agents, MABEL/PAD; in most cases start (just) below pharmacologically active levels.'),
            ('Population.', 'Healthy volunteers unless the drug is toxic, invasive or needs disease to show an effect; patients may warrant a more cautious design.'),
            ('Sentinel dosing.', 'Dose one or two participants first and observe; the 2017 EMA guideline advocates sentinels for any cohort and study part.'),
            ('Escalation.', 'Steps based on predicted and observed exposure; more cautious when knowledge is limited.'),
            ('Exposure limit.', 'A clear maximum in the protocol; doses above the pharmacodynamic range are discouraged.'),
            ('Integrated protocols.', 'Plan MAD from SAD data; review adequate data before each new cohort or part; deadlines must not force decisions on incomplete data.'),
            ('Stopping rules and route.', 'Pre-specified rules for stopping an individual, a cohort or the study; for IV dosing a slow infusion that can be stopped.'),
        ]),
        ('Worked example (calculator defaults)', [
            'Rat NOAEL 10 mg/kg → HED = 10 × 6/37 = 1.62 mg/kg → MRSD with a safety factor of 10 = 0.162 mg/kg = 9.73 mg at 60 kg.',
            'A MABEL estimate of 2 mg is lower, so the study starts at 2 mg. Three-fold steps to a 100 mg limit give 2, 6, 18, 54 and 100 mg: five cohorts of 6 active and 2 placebo, 40 participants in all. These are illustrative numbers.']),
        [('TGN1412', 'Six healthy volunteers dosed with an agonist antibody without sentinels; all developed cytokine release within 90 minutes and survived after intensive care.'),
         ('BIA 10-2474', 'One protocol whose SAD (0.25–100 mg), food and MAD (2.5–20 mg × 10 days) parts overlapped in time, in 84 active volunteers, then a 50 mg/day cohort in which 3 of 4 reported participants developed a neurologic syndrome from day 5.'),
         ('Evolocumab', 'SAD in healthy adults and MAD in patients on statins; LDL-C fell up to 64% after one dose and up to 81% with repeated doses, with no serious adverse events.'),
         ('Inclisiran', 'Single and multiple doses in one study in volunteers with LDL-C ≥ 100 mg/dL; LDL-C fell up to 50.6% after one dose and stayed lower at day 180 for doses ≥ 300 mg.'),
         ('Nusinersen', 'Children with SMA from the first dose because the route is intrathecal; CSF half-life 4–6 months.'),
         ('Tirzepatide', 'SAD and MAD in healthy subjects plus a Phase 1b in type 2 diabetes; doses above 5 mg needed titration because GI effects were dose-dependent.')],
        ['A small, controlled first exposure with stepwise risk', 'PK and often PD within weeks', 'Patient cohorts can give early proof of concept', 'Sentinels limit harm to one or two people'],
        ['Small cohorts cannot detect rare events', 'Single-dose tolerance does not predict repeated-dose safety (BIA 10-2474)', 'Animal models can miss human-specific immune effects (TGN1412)', 'Long-acting drugs (inclisiran, nusinersen) cannot be withdrawn quickly'],
        [('Starting dose.', 'NOAEL → HED → MRSD (÷ ≥ 10); MABEL or PAD for high-risk agents; take the lower.'),
         ('Sentinels.', 'Dose one or two first; advocated for any cohort.'),
         ('Structure.', 'SAD then MAD, often in one integrated protocol with data review before each step.'),
         ('Population.', 'Healthy volunteers by default; patients when the drug or route demands it.'),
         ('Limits.', 'A pre-set exposure cap; avoid exceeding the pharmacodynamic range.')],
        [('How is the HED calculated from a rat NOAEL of 10 mg/kg?', '10 × 6 ÷ 37 = 1.62 mg/kg; with a safety factor of 10 the MRSD is 0.162 mg/kg.'),
         ('What is MABEL and when is it used?', 'The minimal anticipated biological effect level: the lowest dose expected to produce any biological effect. It is used for agonists and immune-activating agents, where NOAEL-based doses can already be active in humans.'),
         ('What is sentinel dosing?', 'Dosing one or two participants (often one active, one placebo) and observing them before dosing the rest of the cohort.'),
         ('Why did nusinersen start in patients?', 'It is given intrathecally and acts on a disease-specific splicing defect, so healthy volunteers would bear procedural risk with no measurable effect or benefit.'),
         ('What did BIA 10-2474 show about SAD and MAD?', 'A single 100 mg dose was tolerated, but 50 mg daily caused severe neurotoxicity from day 5: single-dose tolerance does not cap repeated-dose risk.')],
        ['US FDA. Guidance for industry: Estimating the maximum safe starting dose in initial clinical trials for therapeutics in adult healthy volunteers. 2005.',
         'European Medicines Agency. Guideline on strategies to identify and mitigate risks for first-in-human and early clinical trials with investigational medicinal products. July 2017.',
         'van Gerven J, Bonelli M. Commentary on the EMA guideline on first-in-human and early clinical trials. Br J Clin Pharmacol 2018 (PMC6005602).',
         'Suntharalingam G, et al. N Engl J Med 2006;355:1018–28. doi:10.1056/NEJMoa063842',
         'Kerbrat A, et al. N Engl J Med 2016;375:1717–25. doi:10.1056/NEJMoa1604221'])

    # ---------------- compare
    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Same aims, six different first-in-human designs</h2><div style="margin-top:16px"></div>' + col(
        'Every FIH study asks about safety, tolerability and PK, yet these six differ in who was dosed, how SAD and MAD were combined, and how the drug type shaped the design.')
    comp += '<h3>At a glance</h3>' + table(['', 'TGN1412', 'BIA 10-2474', 'Evolocumab', 'Inclisiran', 'Nusinersen', 'Tirzepatide'], [
        ['Drug type', 'Agonist mAb', 'Small molecule', 'mAb', 'siRNA', 'Antisense oligonucleotide', 'Peptide'],
        ['Route', 'IV', 'Oral', 'SC and IV', 'SC', 'Intrathecal', 'SC'],
        ['Population', 'Healthy volunteers', 'Healthy volunteers', 'Healthy (SAD), patients (MAD)', 'Volunteers with LDL-C ≥ 100 mg/dL', 'Children with SMA', 'Healthy (SAD, MAD), T2D (Phase 1b)'],
        ['SAD/MAD timing', 'One cohort only', 'One protocol; MAD began before SAD ended', 'Two separate studies (timing not reported)', 'One protocol; single-dose stage, then multiple-dose stage', 'Sequential SAD groups only; extension later', 'Three parts; patient part last'],
        ['Control', 'Placebo (2 of 8)', 'Placebo', 'Placebo', 'Placebo (3:1)', 'None', 'Placebo; dulaglutide in MAD'],
        ['Key lesson', 'Sentinels and MABEL', 'Repeated-dose risk; exposure caps', 'Read the target effect early', 'Durability in Phase 1', 'Patients-only FIH', 'Titration from the start'],
    ])
    comp += '<h3>Where the variability lies</h3>' + col('Against a default FIH (healthy volunteers, oral small molecule, separate SAD then MAD, sentinels, placebo), each study moved different levers.') + mxtable(
        ['Lever (default)', 'TGN1412', 'BIA 10-2474', 'Evolocumab', 'Inclisiran', 'Nusinersen', 'Tirzepatide'], [
        ['Population (healthy)', 'Healthy', 'Healthy', '!Patients in MAD', '!Raised LDL-C', '!Patients only', '!Patients in Phase 1b'],
        ['Drug type (small molecule)', '!mAb', 'Small molecule', '!mAb', '!siRNA', '!ASO', '!Peptide'],
        ['Structure (separate SAD, MAD)', '!Single dose only', '!Overlapping in one protocol', 'Separate', '!Two stages, one protocol', '!SAD only', '!Three parts'],
        ['Sentinels (yes)', '!No (10-minute intervals)', '!SAD cohort 1 only', 'Not reported', 'Not reported', 'Not reported', 'Not reported'],
        ['Comparator (placebo)', 'Placebo', 'Placebo', 'Placebo', 'Placebo', '!None', '!+ active control'],
    ])
    comp += '<p class="fnote">"Not reported" means the abstract does not describe sentinel dosing; it does not mean sentinels were absent.</p>'
    comp += '<h3>Pros and cons by structure</h3>' + table(['Structure', 'Example', 'Pros', 'Cons'], [
        ['Separate SAD and MAD studies', 'Evolocumab', 'Full review between studies; populations can differ', 'Slower; two protocols'],
        ['Overlapping SAD, food and MAD in one protocol', 'BIA 10-2474', 'Fastest; one protocol', 'Repeated dosing starts before the single-dose range is complete; needs strict review and small steps'],
        ['Single-dose stage then multiple-dose stage in one protocol', 'Inclisiran', 'One approval and population; MD informed by SD data', 'Small cohorts per regimen'],
        ['Healthy-volunteer SAD/MAD plus patient Phase 1b', 'Tirzepatide', 'Proof of concept inside FIH', 'Short exposure; complex protocol'],
        ['Patients from the first dose', 'Nusinersen', 'Ethical for invasive or toxic drugs; clinical signals', 'Heterogeneous population; often uncontrolled'],
    ])
    comp += '<h3>Choosing a design · a short guide</h3>' + steplist([
        ('Is the mechanism an immune agonist or highly potent?', 'Use MABEL, sentinels and slow infusion; consider patients (TGN1412).'),
        ('Will exposure accumulate with repeated doses?', 'Plan MAD from SAD PK; use smaller steps near the top and a hard exposure cap (BIA 10-2474).'),
        ('Does the effect need disease or background therapy?', 'Run the MAD or a Phase 1b in patients (evolocumab, tirzepatide).'),
        ('Is the drug long-acting?', 'Combine single and multiple doses and follow for months (inclisiran).'),
        ('Is the route invasive or the drug toxic?', 'Start in patients (nusinersen).'),
    ]) + '</section>\n'

    body = primer + '</section>\n' + foc + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c1 + c2 + c3 + c4 + c5 + c6 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'SAD, MAD, starting dose and escalation'),
           ('arrangements', 'PART ONE', 'SAD/MAD timing', 'Separate, sequential or overlapping: which trial did what'),
           ('calculator', 'TOOL', 'Calculator', 'FIH planner: NOAEL → HED → MRSD, MABEL and escalation'),
           ('infocus', 'IN FOCUS', 'First-in-human', 'Starting dose, sentinels, exposure limits, SAD/MAD'),
           ('tgn1412', 'CHAPTER 1', 'TGN1412', 'Six volunteers dosed at once'),
           ('bia', 'CHAPTER 2', 'BIA 10-2474', 'Harm in the highest multiple-dose cohort'),
           ('evolocumab', 'CHAPTER 3', 'Evolocumab', 'SAD in volunteers, MAD in patients'),
           ('inclisiran', 'CHAPTER 4', 'Inclisiran', 'Single and multiple doses in one study'),
           ('nusinersen', 'CHAPTER 5', 'Nusinersen', 'Patients only, intrathecal'),
           ('tirzepatide', 'CHAPTER 6', 'Tirzepatide', 'Three parts, titration from Phase 1'),
           ('compare', 'PART THREE', 'Across the volume', 'Variability, structures and a design guide')]
    return page(2, 'First-in-human', 'VOLUME 2 OF 16 · FIRST-IN-HUMAN', 'First-in-Human: Single and Multiple Ascending Dose',
                'Six first-in-human studies read side by side: two that went wrong (TGN1412, BIA 10-2474) and four that show how population, drug type and route change the design (evolocumab, inclisiran, nusinersen, tirzepatide).',
                [('s1', 'Experimental / healthy volunteers'), ('s3', 'Second readout / patients'), ('s2', 'Control or harm')], toc, body, tool_js, ready)
