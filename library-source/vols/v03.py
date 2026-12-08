import sys; sys.path.insert(0, './lib'); sys.path.insert(0, './vols')
from tmd import *
from infocus import section as _infocus
from sim33 import oc33
from simboin import oc_boin, bounds

def build(ready):
    le30, ld30 = bounds(0.30); le25, ld25 = bounds(0.25)
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>Letting every patient\'s data inform the next dose</h2><div style="margin-top:16px"></div>' + col(
        'Model-based and model-assisted designs replace the memoryless 3+3 rule with a target. The trial team chooses a target DLT rate φ (commonly 25–33%) and the design steers dosing toward the dose whose true DLT probability is closest to it, using all patients treated so far.',
        '<b>The continual reassessment method (CRM)</b> fits a one-parameter dose–toxicity curve after each cohort and assigns the next cohort to the dose whose estimated DLT rate is nearest φ. It is efficient but needs a statistician to refit the model at every decision. <b>The Bayesian optimal interval design (BOIN)</b> keeps most of CRM\'s accuracy but reduces each decision to comparing the observed DLT rate at the current dose with two pre-computed boundaries. Those boundaries can be printed as a table in the protocol, so sites can apply the rule without software.',
        f'For φ = 0.30 the BOIN boundaries are λ<sub>e</sub> = {le30:.4f} and λ<sub>d</sub> = {ld30:.4f}: escalate if the observed DLT rate at the current dose is ≤ λ<sub>e</sub>, de-escalate if it is ≥ λ<sub>d</sub>, otherwise stay. A safety rule eliminates a dose (and all higher doses) if the posterior probability that its DLT rate exceeds φ is above 95%. At the end, isotonic regression smooths the DLT estimates so they increase with dose, and the MTD is the dose whose estimate is closest to φ.')
    primer += schem('The BOIN decision cycle', [
        [B('Treat a cohort at the current dose', 'record DLTs; update n and y at that dose', c='key')],
        [B('Observed DLT rate p̂ = y / n', 'compare with λe and λd', c='a1')],
        [B('p̂ ≤ λe', 'escalate', c='a3'), B('λe < p̂ < λd', 'stay', c='note'), B('p̂ ≥ λd', 'de-escalate', c='a2')],
        [B('Safety: P(DLT rate > φ | data) > 0.95 and n ≥ 3', 'eliminate this and higher doses', c='a2')],
        [B('Stop at the maximum sample size', 'isotonic regression → MTD = estimate closest to φ', c='end')],
    ])
    primer += '<h3>BOIN boundaries, decision table and a head-to-head simulation</h3>' + col(
        'The tool computes BOIN\'s boundaries for any target, prints the decision table a protocol would contain, and then simulates BOIN and 3+3 on the same true dose–toxicity curve so you can see what the model-assisted approach buys.')
    primer += '''
  <form class="calc tool" id="t3" onsubmit="return false" aria-label="BOIN planner">
    <p class="cgroup">1 · Boundaries and decision table</p>
    <div><label for="t3-phi">Target DLT rate φ</label><input id="t3-phi" type="number" min="0.1" max="0.5" step="0.01" value="0.30"></div>
    <div><label for="t3-c">Cohort size</label><select id="t3-c"><option value="1">1</option><option value="2">2</option><option value="3" selected>3</option></select></div>
    <div><label for="t3-N">Maximum sample size</label><input id="t3-N" type="number" min="6" max="60" step="3" value="30"></div>
    <div class="out full" id="t3-o1" aria-live="polite"></div>
    <details class="steps full" open><summary>Decision table for the protocol</summary><div class="scroll" id="t3-tab"></div></details>
    <p class="cgroup">2 · BOIN vs 3+3 on the same scenario (simulation)</p>
    <div class="full"><label for="t3-p">True DLT probability at each dose, lowest first</label><input id="t3-p" type="text" value="0.02, 0.06, 0.12, 0.30, 0.50"></div>
    <div><label for="t3-ns">Simulated trials</label><select id="t3-ns"><option value="2000" selected>2,000</option><option value="5000">5,000</option></select></div>
    <div class="out full" id="t3-o2" aria-live="polite"></div>
    <div class="scroll full" id="t3-tab2"></div>
  </form>
  <p class="fnote">BOIN as in Liu &amp; Yuan (2015): φ₁ = 0.6φ, φ₂ = 1.4φ; elimination with a Beta(1,1) prior; final MTD by isotonic regression. 3+3 as in Volume 2 (its sample size is set by the algorithm, not by the maximum). "Correct" = highest dose with true DLT rate ≤ φ.</p>'''
    primer += '<h3>Setting up a model-assisted escalation, step by step</h3>' + steplist([
        ('Choose the target DLT rate.', 'About 0.30 is typical for cytotoxics; 0.20–0.25 for radiosensitizers, curative-intent or surgical settings (HIPEC used 0.25), where toxicity is less acceptable.'),
        ('Fix the dose levels and cohort size.', 'Cohorts of 3 keep the familiar cadence; cohorts of 1 speed early escalation but need faster DLT turnaround.'),
        ('Set the maximum sample size.', 'BOIN accuracy rises with N; 24–36 patients for 4–6 dose levels is common. Add a stopping rule such as "stop when 9–12 patients have been treated at the recommended dose".'),
        ('Print the decision table.', 'Use the tool: for each number treated at the current dose, the DLT counts that mean escalate, stay, de-escalate or eliminate.'),
        ('Simulate operating characteristics.', 'Show the review board correct-selection rates and overdose risk across several plausible scenarios.'),
        ('Estimate the MTD with isotonic regression.', 'Report the estimate with a credible interval (as the lapatinib and HIPEC trials did), which a 3+3 trial cannot provide.'),
    ])
    tool_js = r'''
  (function(){ if(!$('t3')) return;
    function bnd(phi){ var p1=0.6*phi,p2=1.4*phi; return [Math.log((1-p1)/(1-phi))/Math.log(phi*(1-p1)/(p1*(1-phi))), Math.log((1-phi)/(1-p2))/Math.log(p2*(1-phi)/(phi*(1-p2)))]; }
    function pava(y,n){ var b=[]; for(var i=0;i<y.length;i++) b.push([y[i]/n[i],n[i],1]); var i2=0; while(i2<b.length-1){ if(b[i2][0]>b[i2+1][0]){ var a=b[i2],c=b[i2+1]; b[i2]=[(a[0]*a[1]+c[0]*c[1])/(a[1]+c[1]),a[1]+c[1],a[2]+c[2]]; b.splice(i2+1,1); i2=Math.max(i2-1,0);} else i2++; } var o=[]; b.forEach(function(q){ for(var j=0;j<q[2];j++) o.push(q[0]); }); return o; }
    function boin(p,phi,N,c,u){ var lb=bnd(phi),K=p.length,n=new Array(K).fill(0),y=new Array(K).fill(0),el=K,d=0,tot=0;
      while(tot<N){ var x=0; for(var j=0;j<c;j++) if(u()<p[d]) x++; n[d]+=c; y[d]+=x; tot+=c;
        if(n[d]>=3 && 1-pbeta(phi,1+y[d],1+n[d]-y[d])>0.95){ el=Math.min(el,d); if(d===0) return [-1,n]; d--; continue; }
        var ph=y[d]/n[d]; if(ph<=lb[0]&&d+1<el) d++; else if(ph>=lb[1]&&d>0) d--; }
      var tr=[]; for(var k=0;k<Math.min(el,K);k++) if(n[k]>0) tr.push(k); if(!tr.length) return [-1,n];
      var es=pava(tr.map(function(k){return y[k];}),tr.map(function(k){return n[k];})), best=0, bd=9;
      for(var i=0;i<tr.length;i++){ var e=es[i]+1e-5*i, dd=Math.abs(e-phi)+(e>phi?1e-9:0); if(dd<bd){bd=dd;best=i;} } return [tr[best],n]; }
    function run33(p,u){ var K=p.length,n=new Array(K).fill(0),d=new Array(K).fill(0),i=0;
      function dl(k,m){ var s=0; for(var j=0;j<m;j++) if(u()<p[k]) s++; return s; }
      for(;;){ var x=dl(i,3); n[i]+=3; d[i]+=x;
        if(x===1){ var y=dl(i,3); n[i]+=3; d[i]+=y; if(d[i]<=1){ if(i===K-1) return [i,n]; i++; continue; } }
        else if(x===0){ if(i===K-1) return [i,n]; i++; continue; }
        var j=i-1; while(j>=0){ if(n[j]<6){ var z=dl(j,3); n[j]+=3; d[j]+=z; } if(d[j]<=1) return [j,n]; j--; } return [-1,n]; } }
    function run(){
      var phi=num('t3-phi'), c=parseInt($('t3-c').value,10), N=parseInt(num('t3-N'),10), o1=$('t3-o1');
      if(!(phi>0.05&&phi<0.6)){ o1.innerHTML='<p>Enter a target between 0.05 and 0.6.</p>'; return; }
      var lb=bnd(phi);
      o1.innerHTML='<div><b>'+f(lb[0],4)+'</b><span>λe: escalate if p̂ ≤ this</span></div><div><b>'+f(lb[1],4)+'</b><span>λd: de-escalate if p̂ ≥ this</span></div><div><b>'+f(0.6*phi,3)+' / '+f(1.4*phi,3)+'</b><span>φ₁ / φ₂ (under- / over-dosing limits)</span></div>';
      var h='<table class="ttab"><thead><tr><th>Patients at dose (n)</th>', ns=[]; for(var k=1;k<=Math.min(N,15);k++){ if(k%c===0||c===1) ns.push(k); } if(c>1&&ns.length<4){ ns=[]; for(var k1=c;k1<=Math.max(N,12);k1+=c) ns.push(k1);} ns=ns.slice(0,10);
      ns.forEach(function(k){ h+='<th>'+k+'</th>'; }); h+='</tr></thead><tbody>';
      var rows=[['Escalate if DLTs ≤','e'],['De-escalate if DLTs ≥','d'],['Eliminate if DLTs ≥','x']];
      rows.forEach(function(r){ h+='<tr><td style="text-align:left">'+r[0]+'</td>'; ns.forEach(function(k){ var v;
        if(r[1]==='e'){ v=Math.floor(k*lb[0]+1e-9); }
        else if(r[1]==='d'){ v=Math.ceil(k*lb[1]-1e-9); if(v>k) v='—'; }
        else { v='—'; if(k>=3){ for(var y=0;y<=k;y++){ if(1-pbeta(phi,1+y,1+k-y)>0.95){ v=y; break; } } } }
        h+='<td class="'+r[1]+'">'+v+'</td>'; }); h+='</tr>'; });
      $('t3-tab').innerHTML=h+'</tbody></table><p class="fnote">Between the escalate and de-escalate counts, stay at the current dose.</p>';
      var p=$('t3-p').value.split(',').map(function(s){return parseFloat(s);}), ns2=parseInt($('t3-ns').value,10), o2=$('t3-o2');
      if(p.length<2||p.some(function(x){return !(x>=0&&x<=1);})){ o2.innerHTML='<p>Enter probabilities between 0 and 1.</p>'; $('t3-tab2').innerHTML=''; return; }
      var K=p.length, tru=-1; for(var q=0;q<K;q++) if(p[q]<=phi+1e-9) tru=q;
      var sB=new Array(K+1).fill(0), sT=new Array(K+1).fill(0), nB=new Array(K).fill(0), nT=new Array(K).fill(0), NB=0, NT=0, u=rng(777);
      for(var s=0;s<ns2;s++){ var a=boin(p,phi,N,c,u); sB[a[0]+1]++; for(var k2=0;k2<K;k2++){ nB[k2]+=a[1][k2]; NB+=a[1][k2]; }
        var b=run33(p,u); sT[b[0]+1]++; for(var k3=0;k3<K;k3++){ nT[k3]+=b[1][k3]; NT+=b[1][k3]; } }
      function over(nn,NN){ var o=0; for(var k=0;k<K;k++) if(p[k]>phi+1e-9) o+=nn[k]; return o/NN; }
      o2.innerHTML='<div><b>'+pct(tru>=0?sB[tru+1]/ns2:0)+'</b><span>BOIN: correct MTD (level '+(tru+1)+')</span></div><div><b>'+pct(tru>=0?sT[tru+1]/ns2:0)+'</b><span>3+3: correct MTD</span></div><div><b>'+f(NB/ns2,1)+' vs '+f(NT/ns2,1)+'</b><span>mean patients, BOIN vs 3+3</span></div><div><b>'+pct(over(nB,NB))+' vs '+pct(over(nT,NT))+'</b><span>patients treated above the target dose</span></div>';
      var h2='<table class="ttab"><thead><tr><th>Level</th><th>True DLT</th><th>BOIN: selected</th><th>3+3: selected</th><th>BOIN: mean n</th><th>3+3: mean n</th></tr></thead><tbody>';
      for(var r2=0;r2<K;r2++) h2+='<tr><td>'+(r2+1)+'</td><td'+(r2===tru?' class="e"':'')+'>'+f(p[r2],2)+'</td><td'+(r2===tru?' class="e"':'')+'>'+pct(sB[r2+1]/ns2)+'</td><td>'+pct(sT[r2+1]/ns2)+'</td><td>'+f(nB[r2]/ns2,1)+'</td><td>'+f(nT[r2]/ns2,1)+'</td></tr>';
      $('t3-tab2').innerHTML=h2+'<tr><td>none</td><td></td><td>'+pct(sB[0]/ns2)+'</td><td>'+pct(sT[0]/ns2)+'</td><td></td><td></td></tr></tbody></table>';
    }
    bindTool('t3', run);
  })();
'''
    # ---------------- ch7 NIVIX
    c7 = chapter('nivix', 7, 'Phase I · BOIN · Drug + radiotherapy · Closed early',
        'NIVIX · Niraparib with chemoradiation in cervical cancer',
        'Pathak P, Jo E, Hilsenbeck S, et al. Front Oncol 2026;16:1677424 · doi:10.3389/fonc.2026.1677424',
        [('Target DLT rate', '30%', 'BOIN'), ('Boundaries', f'{le30:.4f} / {ld30:.4f}', 'escalate / de-escalate'), ('Patients', '4', 'all at 100 mg/day'),
         ('Protocol DLTs', '0 of 4', 'BOIN says escalate'), ('Outcome', 'Closed', 'COVID-era accrual; no escalation made')],
        schem('NIVIX: patient flow and decision points', [
            [B('Stage IIIC2, IVA or IVB cervical cancer', 'CR/PR after 3–6 cycles of platinum-based chemotherapy')],
            [B('Niraparib 100 mg/day orally', 'with pelvic IMRT 45–57.5 Gy (nodal boosts) + brachytherapy', 'continued 28 days after radiotherapy', c='a1')],
            [B('BOIN, φ = 0.30', f'escalate if p̂ ≤ {le30:.4f}; de-escalate if p̂ ≥ {ld30:.4f}', c='key')],
            [B('Dose level 1 (100 mg): n = 4', '0 protocol DLTs; 2 stopped niraparib for grade 2 thrombocytopenia', c='note')],
            [B('Study closed early; amended to Phase I only', 'slow accrual during COVID-19; emerging new standard of care', c='a2')],
        ]),
        [('Indication', 'Stage IIIC2/IVA/IVB carcinoma of the cervix with complete or partial response after 3–6 cycles of platinum-based chemotherapy'),
         ('Phase / design', 'Phase I, BOIN dose escalation of niraparib with definitive chemoradiation'),
         ('Target DLT rate', '30%; boundaries λe 0.2365, λd 0.3585'),
         ('DLT definition', 'Grade ≥ 4 non-haematological toxicity; prolonged grade 4 thrombocytopenia; grade 3–4 thrombocytopenia with bleeding; toxicity forcing > 28-day niraparib delay or > 2-day radiotherapy delay'),
         ('Intervention', 'Niraparib 100 mg/day with pelvic IMRT and brachytherapy, continued 28 days after radiotherapy'),
         ('Sample size', '4 patients treated (dose level 1)'),
         ('Outcome', '0/4 protocol DLTs; closed early without an escalation decision; no MTD or RP2D; hypothesis-generating')],
        ladder('Dose level 1: patients and protocol-defined DLTs', [('100 mg/day', 4, 0, 'only level opened')],
               note=f'With 0 DLTs in 4 patients the observed rate (0%) is below λe = {le30:.4f}, so BOIN would have escalated. The trial closed before the next cohort.')
        + bars('What happened to the four patients', [(None, [('Protocol-defined DLT', 0, 2, None, ''), ('Stopped niraparib: grade 2 thrombocytopenia (not a DLT)', 2, 3, None, 'treatment-limiting but below the DLT definition'), ('Completed without limiting toxicity', 2, 1, None, '')])],
               xmax=4, unit='', step=1, label_w=330, note='Counts of patients. Two of four discontinuing for a toxicity that the protocol did not count as a DLT is a warning sign the DLT definition may have been too narrow for this combination.'),
        col('Both niraparib and pelvic radiotherapy suppress the marrow, and platelets were the pressure point. No patient met the protocol DLT definition, yet two of four stopped niraparib for grade 2 thrombocytopenia. Efficacy was not a formal endpoint: the paper reports, as exploratory, pelvic control in 4 of 4 patients at 12 months (median follow-up 30 months), which four patients cannot support as a conclusion. The report also notes a dosing error for one patient and an inconsistency in recorded niraparib duration, a reminder to audit dosing records in small trials.'),
        [('Why a model-assisted design fit.', 'The toxicity of a PARP inhibitor layered on pelvic radiotherapy cannot be extrapolated from either treatment alone, the population was small and vulnerable, and escalation decisions had to be made quickly between radiotherapy courses. BOIN provided a pre-agreed, table-based rule for those decisions.'),
         ('What the trial still teaches.', 'Even a closed trial shows the design working: the decision for the next cohort was unambiguous from the table. It also shows that a design is only as good as its DLT definition and its accrual plan.')],
        ('closure.', 'Four patients at one dose, with no escalation decision acted upon, yield no MTD and no RP2D. The authors describe the results as hypothesis-generating. The non-DLT discontinuations suggest that "tolerability over the full course" might have been a better endpoint than a narrowly defined DLT.'),
        levers('NIVIX', 'A model-assisted design changes how decisions are made; NIVIX shows the other choices still determine whether a trial can deliver.', [
            ['Escalation rule', 'BOIN, φ = 0.30', '3+3', 'Same first decision here (0/3 → escalate), but BOIN would use all data as the trial grew.'],
            ['Target DLT rate', '30%', '20–25% for a curative-intent combination', 'A lower target would have been more conservative for definitive chemoradiation.'],
            ['DLT definition', 'Severe events only (grade ≥ 4, bleeding, long delays)', 'Include treatment-limiting grade 2–3 cytopenias', 'Discontinuations were not counted, so the rule could escalate despite poor tolerability.'],
            ['Starting dose', '100 mg/day (below monotherapy dose)', '200 mg/day', 'Safe start; slow route to an informative dose.'],
            ['Accrual plan', 'Single-centre, niche population', 'Multi-centre consortium', 'Closed after four patients.'],
        ]),
        proscons(['Pre-specified, table-based decisions suit radiotherapy schedules.', 'Conservative start for a marrow-toxic combination.', 'Clear DLT definition tied to radiotherapy delays.', 'Honest reporting of an incomplete trial.'],
                 ['Too few patients to inform any decision.', 'DLT definition missed the toxicity that actually limited treatment.', 'Accrual risk not mitigated.', 'Standard-of-care change overtook the question.']),
        ['Pathak P, Jo E, Hilsenbeck S, et al. Phase I study of niraparib with radiotherapy for treatment of metastatic and locally advanced invasive carcinoma of the cervix (NIVIX). Front Oncol 2026;16:1677424.',
         'Liu S, Yuan Y. Bayesian optimal interval designs for phase I clinical trials. J R Stat Soc Ser C 2015;64:507–23.',
         'Yuan Y, Hess KR, Hilsenbeck SG, Gilbert MR. Bayesian optimal interval design: a simple and well-performing design for phase I oncology trials. Clin Cancer Res 2016;22:4291–301.'])

    # ---------------- ch8 lapatinib
    c8 = chapter('lapatinib', 8, 'Phase I · BOIN · Targeted agent + chemotherapy · Single centre',
        'Lapatinib pulse plus weekly paclitaxel · Recurrent ovarian cancer',
        'Cao CD, McCorkle JR, Yan D, et al. Cancers (Basel) 2026;18:626 · doi:10.3390/cancers18040626 · NCT04608409',
        [('DLT-evaluable', '16', 'single centre'), ('Dose levels', '3', '750 · 1,500 · 2,000 mg BID'), ('DLTs', '2', 'diarrhoea; neutropenia'),
         ('MTD estimate', '0.17', 'DLT rate at 2,000 mg (95% CrI 0.01–0.53)'), ('ORR at RP2D', '71%', '5 of 7 patients')],
        schem('Lapatinib + paclitaxel: patient flow and decision points', [
            [B('Recurrent ovarian cancer', 'single centre')],
            [B('Lapatinib pulse: BID for 2 days', 'immediately before each weekly paclitaxel 80 mg/m²', 'days 1, 8, 15 of 28-day cycles', c='a1')],
            [B('BOIN escalation over 3 dose levels', '750 → 1,500 → 2,000 mg BID', c='key')],
            [B('DL1 750 mg: 0/3', c='a3'), B('DL2 1,500 mg: 1/6', 'diarrhoea', c='note'), B('DL3 2,000 mg: 1/7', 'neutropenia', c='note')],
            [B('Isotonic regression: DL3 DLT estimate 0.17', 'MTD and RP2D = 2,000 mg BID pulse + paclitaxel 80 mg/m²', c='end')],
        ]),
        [('Indication', 'Recurrent ovarian cancer'),
         ('Phase / design', 'Single-centre, open-label Phase I, three-level BOIN escalation'),
         ('Sample size', '16 evaluable for DLT'),
         ('Intervention', 'Oral lapatinib twice daily for 2 days before weekly paclitaxel 80 mg/m² (days 1, 8, 15, q28d); 48-hour lapatinib pulse; up to 3 cycles'),
         ('Dose levels', 'DL1 750 mg (n = 3); DL2 1,500 mg (n = 6); DL3 2,000 mg (n = 7)'),
         ('Primary endpoint', 'MTD / RP2D by BOIN with isotonic estimation'),
         ('Secondary endpoints', 'Objective response, safety'),
         ('Outcome', 'RP2D lapatinib 2,000 mg BID (2-day pulse) + paclitaxel 80 mg/m²; ORR 50% overall, 71.4% at RP2D')],
        ladder('Escalation: patients and DLTs at each dose level', [('750 mg BID', 3, 0, 'DL1'), ('1,500 mg BID', 6, 1, 'DL2 · diarrhoea'), ('2,000 mg BID', 7, 1, 'DL3 · neutropenia · RP2D')],
               note='The pooled isotonic estimate of the DLT rate at 2,000 mg was 0.17 (95% credible interval 0.01–0.53), the level closest to target. Note how wide the interval is: 7 patients cannot pin down a toxicity rate.')
        + orr_plot('Objective response', [('All evaluable patients', '1 CR, 7 PR', 8, 16, 1), ('At the RP2D (2,000 mg)', '', 5, 7, 1)],
                   note='Response is an exploratory endpoint in a Phase I trial. The 71% at the RP2D rests on seven patients; its 95% interval runs from about 29% to 96%.'),
        col('The two DLTs were diarrhoea at 1,500 mg and neutropenia at 2,000 mg, both expected from the component drugs. Low-grade (grade 1–2) toxicity was common: diarrhoea 87.5%, leukopenia 56.3% and anaemia 50% of patients. Short, high-dose lapatinib pulses were tolerable because exposure was intermittent; continuous lapatinib at these doses would not be.'),
        [('Why a model-assisted design fit.', 'The schedule (a 2-day lapatinib pulse to transiently block a resistance-associated efflux pathway before each taxane dose) had no precedent, so neither drug\'s monotherapy data predicted the combination\'s toxicity. BOIN\'s printed table let a single centre make real-time decisions, and isotonic regression produced an MTD estimate with a credible interval.'),
         ('Why the estimate matters more than the label.', 'A 3+3 trial would have said only "1 of 6 at DL3". BOIN reported 0.17 with an interval of 0.01–0.53, which tells the next trial how uncertain the RP2D still is.')],
        ('small numbers.', 'Single-centre, single-arm, and only 15–16 patients informed the MTD. The 71.4% response at the RP2D comes from seven patients and needs a larger or multicentre expansion before it can guide practice.'),
        levers('the lapatinib trial', 'With only three dose levels, the main levers were schedule, sample size and how the result was summarized.', [
            ['Escalation rule', 'BOIN with isotonic MTD estimate', '3+3', 'Uses all patients and reports uncertainty; same decisions as 3+3 on these data.'],
            ['Schedule', '2-day pulse before each paclitaxel dose', 'Continuous daily lapatinib', 'Allowed very high peak doses with tolerable toxicity.'],
            ['Number of levels', '3', '5–6 finer levels', 'Fast; coarse resolution around the MTD.'],
            ['Sample size', '16 evaluable', '24–30', 'Feasible at one centre; wide credible interval.'],
            ['Backbone', 'Weekly paclitaxel 80 mg/m² fixed', 'Escalate both drugs', 'Clean attribution of dose effects to lapatinib.'],
        ]),
        proscons(['Decision table usable without on-site statistics.', 'MTD reported with a credible interval.', 'Mechanism-driven schedule tested efficiently.', 'Early efficacy signal for a cheap, available drug.'],
                 ['Single centre, 16 evaluable patients.', 'Response estimate very imprecise.', 'Only three dose levels.', 'No randomized comparison with paclitaxel alone.']),
        ['Cao CD, McCorkle JR, Yan D, et al. A phase 1 dose-escalation study of lapatinib with paclitaxel in recurrent ovarian cancer. Cancers (Basel) 2026;18:626.',
         'Yuan Y, Hess KR, Hilsenbeck SG, Gilbert MR. Bayesian optimal interval design. Clin Cancer Res 2016;22:4291–301.'])

    # ---------------- ch9 HIPEC
    c9 = chapter('hipec', 9, 'Phase I · BOIN · Regional (intraperitoneal) therapy · Multicentre',
        'HIPEC paclitaxel + cisplatin · Ovarian cancer',
        'Wu MF, Cheng XY, Wang DY, et al. Gynecol Oncol 2024;181:125–32 · doi:10.1016/j.ygyno.2023.12.019 · NCT05620654',
        [('Target DLT rate', '25%', 'BOIN'), ('Patients', '21', 'multicentre'), ('Levels', '150 · 175 · 200', 'mg/m² IP paclitaxel'),
         ('DLTs', '0 · 2 · 4', 'at 150 · 175 · 200'), ('MTD', '175', 'mg/m² + cisplatin 75 mg/m²')],
        schem('HIPEC dose finding: patient flow and decision points', [
            [B('Ovarian cancer undergoing cytoreductive surgery', 'multiple centres')],
            [B('HIPEC at 43 °C for 90 minutes after surgery', 'cisplatin fixed at 75 mg/m²', 'paclitaxel started at 175 mg/m², 25 mg/m² steps up or down', c='a1')],
            [B('BOIN, φ = 0.25', f'escalate if p̂ ≤ {le25:.3f}; de-escalate if p̂ ≥ {ld25:.3f}', 'cohort of 1, then cohorts of 3; max 30 patients, 12 per level', c='key')],
            [B('150 mg/m²: 0/3', c='a3'), B('175 mg/m²: 2/12', c='note'), B('200 mg/m²: 4/6', c='a2')],
            [B('Isotonic estimate at 175 mg/m²: 0.17 (closest to 0.25)', 'MTD = paclitaxel 175 + cisplatin 75 mg/m²', c='end')],
        ]),
        [('Indication', 'Ovarian cancer undergoing cytoreductive (debulking) surgery'),
         ('Phase / design', 'Multicentre Phase I, BOIN escalation of intraperitoneal paclitaxel with fixed cisplatin'),
         ('Target DLT rate', '25%'),
         ('Sample size', '21 patients (planned maximum 30; at most 12 per dose level); first cohort of 1, then cohorts of 3'),
         ('Intervention', 'HIPEC at 43 °C for 90 minutes: cisplatin 75 mg/m² + paclitaxel 150, 175 or 200 mg/m² (starting dose 175 mg/m²)'),
         ('DLTs', '175 mg/m²: grade 4 neutropenia; grade 4 anaemia with leukopenia. 200 mg/m²: grade 4 diarrhoea, grade 3 acute kidney injury, two grade 4 anaemia'),
         ('Outcome', 'MTD and recommended HIPEC regimen: paclitaxel 175 mg/m² + cisplatin 75 mg/m²')],
        ladder('Escalation: patients and DLTs at each dose level', [('150 mg/m²', 3, 0, ''), ('175 mg/m²', 12, 2, 'MTD'), ('200 mg/m²', 6, 4, 'too toxic')])
        + forest('Observed DLT rate by dose level with exact 95% CI', [
            ('150 mg/m²', '0 of 3', 0, 0, 100 * cp(0, 3)[1], 3), ('175 mg/m²', '2 of 12 · selected', 100 * 2 / 12, 100 * cp(2, 12)[0], 100 * cp(2, 12)[1], 1), ('200 mg/m²', '4 of 6', 100 * 4 / 6, 100 * cp(4, 6)[0], 100 * cp(4, 6)[1], 2)],
            log=False, lo=0, hi=100, ref=25, ticks=[0, 25, 50, 75, 100], left='below target', right='above target', axlab='DLT rate, % (dashed line = 25% target)', fmt='{:.0f}',
            note='Exact Clopper–Pearson intervals from the published counts. The paper\'s isotonic estimate at 175 mg/m² was 0.17 (95% CI 0.02–0.42). Twelve patients at the selected dose is what BOIN buys: the MTD level has the most information.'),
        col('Toxicity combined drug effects with the physiological stress of surgery and heated perfusion: marrow suppression (neutropenia, anaemia, leukopenia), renal injury (cisplatin) and diarrhoea. At 200 mg/m², four of six patients had a DLT, which crossed BOIN\'s de-escalation and elimination boundaries.'),
        [('Why a model-assisted design fit.', 'HIPEC toxicity is entangled with recovery from major surgery, and accrual across several surgical centres was slow and intermittent. A pre-computed decision table meant every centre applied the same rule without refitting a model, and BOIN concentrated patients (12 of 21) at the dose that became the MTD.'),
         ('Why the target was 25%.', 'Patients were undergoing curative-intent surgery, so a lower tolerance for severe toxicity than in palliative first-in-human trials was appropriate.')],
        ('confounding and generalizability.', 'Fixing cisplatin means its own contribution to toxicity was never characterized, and surgical complications can be hard to separate from drug toxicity. HIPEC requires specialized equipment and teams, so the regimen may not transfer to lower-volume centres.'),
        levers('the HIPEC trial', 'Regional therapy adds levers that systemic dose-finding does not have: temperature, duration and the surgery itself.', [
            ['Escalation rule', 'BOIN, φ = 0.25', '3+3', 'Consistent decisions across centres; 12 patients at the MTD.'],
            ['Drug escalated', 'Paclitaxel only', 'Both drugs', 'Clear attribution; cisplatin\'s role untested.'],
            ['Perfusion', '43 °C for 90 min (fixed)', 'Vary temperature or duration', 'Keeps a single question; protocol-specific result.'],
            ['DLT window', 'Perioperative', 'Longer, including late renal and bowel effects', 'Captures surgery-related toxicity; may confound attribution.'],
            ['Step size', '25 mg/m²', 'Larger steps', 'Fine resolution near the MTD.'],
        ]),
        proscons(['Same decision rule at every centre.', 'Most information at the selected dose.', 'Conservative target for a curative-intent setting.', 'Clear, monotone dose–toxicity signal.'],
                 ['Cisplatin contribution unknown.', 'Drug vs surgical toxicity hard to separate.', 'Specialist setting limits generalizability.', 'No efficacy endpoint.']),
        ['Wu MF, Cheng XY, Wang DY, et al. Determining the maximum tolerated dose of paclitaxel combined with fixed dose of cisplatin for hyperthermic intraperitoneal chemotherapy in ovarian cancer: a multicenter phase I trial. Gynecol Oncol 2024;181:125–32. doi:10.1016/j.ygyno.2023.12.019.',
         'van Driel WJ, Koole SN, Sikorska K, et al. Hyperthermic intraperitoneal chemotherapy in ovarian cancer. N Engl J Med 2018;378:230–40.',
         'O\'Quigley J, Pepe M, Fisher L. Continual reassessment method: a practical design for phase 1 clinical trials in cancer. Biometrics 1990;46:33–48.'])

    # ---------------- compare: BOIN vs 3+3 simulation
    scen = [('MTD at level 2', [0.10, 0.30, 0.50, 0.65, 0.80]), ('MTD at level 3', [0.05, 0.12, 0.30, 0.50, 0.65]), ('MTD at level 4', [0.02, 0.06, 0.12, 0.30, 0.50]), ('MTD at level 5', [0.01, 0.03, 0.06, 0.12, 0.30])]
    grp = []; rows = []
    for name, p in scen:
        tru = max(i for i, x in enumerate(p) if x <= 0.30)
        s3, N3, n3 = oc33(p, sims=10000)
        sb, Nb, nb = oc_boin(p, 0.30, 30, sims=3000)
        grp.append((name, [('3+3', round(100 * s3[tru + 1], 1), 2, None, f'mean N {N3:.1f}'), ('BOIN (N = 30)', round(100 * sb[tru + 1], 1), 1, None, f'N = 30')]))
        ov3 = sum(n3[k] for k in range(len(p)) if p[k] > 0.30) / N3; ovb = sum(nb[k] for k in range(len(p)) if p[k] > 0.30) / Nb
        rows.append([name, f'{100 * s3[tru + 1]:.1f}%', f'{100 * sb[tru + 1]:.1f}%', f'{N3:.1f}', '30', f'{100 * ov3:.1f}%', f'{100 * ovb:.1f}%'])
    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Same decision rule, three very different settings</h2><div style="margin-top:16px"></div>' + col(
        'All three trials used BOIN. One closed after four patients, one found an MTD at a single centre with 16 evaluable patients, and one found an MTD across several surgical centres with 21. The design performed as intended in each; what differed was the setting (radiotherapy, oral pulse dosing, intraperitoneal chemotherapy), the target, and whether the trial could recruit.')
    comp += '<h3>At a glance</h3>' + table(['', 'NIVIX', 'Lapatinib + paclitaxel', 'HIPEC paclitaxel + cisplatin'], [
        ['Combination', 'PARP inhibitor + chemoradiation', 'TKI pulse + weekly taxane', 'IP paclitaxel + fixed cisplatin at 43 °C'],
        ['Target DLT rate', '30%', 'Pre-specified (BOIN)', '25%'],
        ['Centres', 'Single', 'Single', 'Multiple'],
        ['Levels opened', '1 of planned', '3', '3'],
        ['Evaluable patients', '4', '16', '21'],
        ['DLTs', '0', '2', '6'],
        ['MTD', 'Not reached (closed)', '2,000 mg BID (est. 0.17)', '175 mg/m² (est. 0.17)'],
        ['Main lesson', 'A design cannot fix accrual or a narrow DLT definition', 'Report the MTD with its uncertainty', 'A table-based rule works across centres'],
    ])
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'NIVIX', 'Lapatinib', 'HIPEC', 'Why move it', 'What it costs'], [
        ['Target (0.30)', 'Default', 'Default', '!0.25', 'Curative-intent surgery tolerates less toxicity', 'Lower, more conservative MTD'],
        ['Setting (systemic, outpatient)', '!With radiotherapy', '!Pulsed schedule', '!Intraperitoneal, perioperative', 'Toxicity not predictable from single agents', 'Toxicity attribution harder'],
        ['Centres (one)', 'Default', 'Default', '!Several', 'Surgical accrual is slow', 'Needs a rule anyone can apply (BOIN table)'],
        ['Escalated drugs (one)', 'Default', 'Default', 'Default', '—', 'Partner drug contribution untested'],
        ['Completion', '!Closed early', 'Complete', 'Complete', '—', 'No MTD from NIVIX'],
    ])
    comp += '<h3>Why model-assisted designs matter</h3>' + col(
        '<b>They use all the data.</b> 3+3 decides from the last cohort only. BOIN and CRM accumulate evidence, so a dose that looked safe in 3 patients but toxic in 9 is handled correctly.',
        '<b>They target a stated toxicity rate.</b> The protocol says "we want about 25% DLT", and the design aims there. 3+3 lands somewhere between 15% and 30% depending on luck.',
        '<b>They report uncertainty.</b> Isotonic estimates with credible intervals (lapatinib: 0.17, 0.01–0.53) tell the next trial how solid the RP2D is.',
        '<b>BOIN makes the model invisible.</b> Its decision table is as easy to follow as 3+3, which is why it has become the default for academic and combination trials, and why the FDA has granted it fit-for-purpose designation.')
    comp += '<h3>Pros and cons side by side</h3>' + table(['', '3+3 (reference)', 'BOIN', 'CRM'], [
        ['Decision basis', 'Last cohort only', 'All data at current dose vs fixed boundaries', 'Model fitted to all data'],
        ['Ease of use at site', 'Very easy', 'Very easy (printed table)', 'Needs statistician and software'],
        ['Correct MTD selection', 'Low (often one level low)', 'High', 'High'],
        ['Overdose protection', 'Implicit', 'Elimination rule', 'Escalation restrictions / EWOC'],
        ['Uncertainty reported', 'No', 'Yes (isotonic + CrI)', 'Yes (posterior)'],
        ['Main weakness', 'Inefficient, imprecise', 'Fixed sample size needed in advance', 'Sensitive to prior/skeleton choice'],
    ])
    comp += '<h3>How much better is BOIN than 3+3?</h3>' + col('The primer tool, run on the same four scenarios used in Volume 2 (target 30%, BOIN with a maximum of 30 patients in cohorts of 3), shows the gain directly.') + bars(
        'Probability of selecting the correct MTD: BOIN vs 3+3', grp, legend=[('s2', '3+3'), ('s1', 'BOIN (N = 30)')],
        note='BOIN roughly doubles correct selection in most scenarios. Part of the gain comes from a larger, fixed sample size; the rest from using all accumulated data and a defined target. Simulation: 10,000 trials for 3+3, 3,000 for BOIN.') + dtable(
        ['Scenario', '3+3 correct', 'BOIN correct', '3+3 mean N', 'BOIN N', '3+3 patients above MTD', 'BOIN patients above MTD'], rows)
    comp += '<h3>Overall impact</h3>' + table(['', 'NIVIX', 'Lapatinib + paclitaxel', 'HIPEC'], [
        ['On practice', 'None yet; question overtaken by changing standards', 'Candidate regimen for expansion', 'Defined a HIPEC regimen for Phase II/III use'],
        ['On methodology', 'Shows that a decision rule cannot rescue accrual', 'Shows BOIN reporting with credible intervals', 'Shows BOIN tables enabling multicentre surgical trials'],
        ['Lasting lesson', 'Define DLTs around what actually limits treatment', 'Small n means wide uncertainty, so say so', 'Choose the target to match the clinical setting'],
    ])
    comp += '<h3>Choosing a dose-finding design · a short guide</h3>' + steplist([
        ('Default to BOIN for most single-agent and combination escalations.', 'It is simple, well characterized and accepted by regulators.'),
        ('Use CRM or a Bayesian logistic regression model when you have strong prior information', 'or need to model two drugs jointly (drug-combination BOIN and BLRM also exist).'),
        ('Use a time-to-event variant (TITE-BOIN, TITE-CRM) for late toxicity', 'such as radiotherapy combinations or ADCs, so patients need not wait for every DLT window to close.'),
        ('Set the target from the clinical context.', '0.30 palliative; 0.20–0.25 curative-intent or combined-modality.'),
        ('Plan accrual realistically.', 'NIVIX is the reminder that design efficiency is irrelevant if the trial cannot enrol.'),
    ]) + '</section>\n'

    _ifh, _ift = _infocus(3)
    body = primer + '</section>\n' + _ifh + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c7 + c8 + c9 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'BOIN and CRM, decision tables and a BOIN-vs-3+3 simulator'),
           ('infocus', 'IN FOCUS', _ift[0], _ift[1]),
           ('nivix', 'CHAPTER 7', 'NIVIX', 'Niraparib + chemoradiation, cervix'),
           ('lapatinib', 'CHAPTER 8', 'Lapatinib + paclitaxel', 'Pulsed TKI with weekly taxane, ovary'),
           ('hipec', 'CHAPTER 9', 'HIPEC paclitaxel + cisplatin', 'Intraperitoneal therapy, ovary'),
           ('compare', 'PART THREE', 'Across the volume', 'Variability, simulated performance and impact')]
    return page(3, 'BOIN/CRM', 'VOLUME 3 OF 13 · DOSE FINDING', 'Phase I · Model-Based Escalation (BOIN and CRM)',
                'Dose finding that targets a stated toxicity rate and uses every patient\'s data, read through three BOIN trials: a radiosensitizer combination that closed early, a pulsed TKI with weekly paclitaxel, and heated intraperitoneal chemotherapy.',
                [('s1', 'No DLT / experimental'), ('s3', 'Secondary measure'), ('s2', 'DLT / comparator')], toc, body, tool_js, ready)
