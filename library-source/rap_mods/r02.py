import sys; sys.path.insert(0, './lib')
from tmd_rap import *

CALC_A = r'''
  (function(){ if(!$('tA')) return;
    var OTHER = {
      EMA:{name:'EMA', paths:[['std','Standard centralised review',210,'cd',0,'','210 active days; clock stops and the Commission decision are not counted.'],['acc','Accelerated assessment',150,'cd',0,'','150 active days; request 2–3 months before submission; EMA can revert to 210 days.'],['cma','Conditional MA (standard clock)',210,'cd',0,'','A CMA changes the evidence standard, not the clock.']]},
      MHRA:{name:'MHRA', paths:[['nat','National route',150,'cd',0,'','150 days (decision within 210 clock-on days if issues remain).'],['irpa','IRP Recognition A',60,'cd',14,'cd','14-day validation, then 60 days, no clock stop.'],['irpb','IRP Recognition B',110,'cd',14,'cd','14-day validation, then 110 days (clock stop at day 70 not counted).']]},
      PMDA:{name:'PMDA', paths:[['std','Standard review',12,'mo',0,'','12-month target (met for ≥80% of applications).'],['pri','Priority review',9,'mo',0,'','9-month target.'],['sak','SAKIGAKE',6,'mo',0,'','6-month target.']]},
      NMPA:{name:'NMPA', paths:[['std','Standard review',200,'wd',0,'','200 working days (Provisions for Drug Registration, 2020).'],['pri','Priority review',130,'wd',0,'','130 working days.'],['rare','Urgent overseas rare-disease drug',70,'wd',0,'','70 working days.']]},
      TGA:{name:'TGA', paths:[['std','Standard',255,'wd',0,'','Legislated 255 working days (target 220).'],['pri','Priority review',150,'wd',20,'wd','~20 working days for designation, then 150 working days.']]},
      CDSCO:{name:'CDSCO', paths:[['std','New drug application',90,'wd',0,'','90 working days (NDCT Rules 2019); SEC review and any local trial come first.']]},
      ANVISA:{name:'ANVISA', paths:[['ord','Ordinary review',365,'cd',0,'','365 days (Law 13.411/2016).'],['ordx','Ordinary + ⅓ extension',487,'cd',0,'','365 + one third.'],['pri','Priority review',120,'cd',0,'','120 days.'],['prix','Priority + ⅓ extension',160,'cd',0,'','120 + one third.']]}
    };
    function endOf(S,p){ var st=S; if(p[4]) st = p[5]==='wd'? dAddWD(S,p[4]) : dAdd(S,p[4]); return p[3]==='cd'? dAdd(st,p[2]) : (p[3]==='wd'? dAddWD(st,p[2]) : dAddM(st,p[2])); }
    function fda(S,type,pri,maj){ var fil=null,g; if(type==='nme'){ fil=dAdd(S,60); g=dAddM(fil,pri?6:10); } else if(type==='non'){ fil=dAdd(S,60); g=dAddM(S,pri?6:10); } else if(type==='c1'){ g=dAddM(S,2); } else { g=dAddM(S,6); } if(maj) g=dAddM(g,3); return {fil:fil,g:g}; }
    function run(){
      var S=dParse($('tA-d').value)||dParse(dToday()), ag=$('tA-ag').value, o=$('tA-o'), r=$('tA-r'), t=$('tA-t'), ch=$('tA-ch');
      $('tA-fda').style.display = ag==='FDA'?'contents':'none'; $('tA-oth').style.display = ag==='FDA'?'none':'';
      if(ag==='FDA'){
        var ty=$('tA-ty').value, pri=$('tA-pri').checked||$('tA-prv').checked, maj=$('tA-maj').checked, x=fda(S,ty,pri,maj), cells=[];
        if(x.fil){ cells.push(['filing date (day 60)',dFmt(x.fil)]); cells.push(['Day-74 letter by',dFmt(dAdd(S,74))]); }
        cells.push(['PDUFA goal date',dFmt(x.g),1]); cells.push(['months from submission',f(dMonths(S,x.g),1)]);
        o.innerHTML=outCells(cells);
        var n=['<b>Rule used:</b> PDUFA VII (FY2023–2027), 90% goals. '+({nme:'NME NDA / original BLA: 60-day filing date + '+(pri?6:10)+' months',non:'Non-NME NDA: receipt + '+(pri?6:10)+' months',c1:'Class 1 resubmission: 2 months',c2:'Class 2 resubmission: 6 months'})[ty]+(maj?'; major amendment +3 months.':'.')];
        if($('tA-prv').checked) n.push('Voucher: converts a standard review to 6-month priority review.');
        if($('tA-btd').checked) n.push('Breakthrough therapy: intensive guidance and rolling review; does not move the goal date.');
        if($('tA-ft').checked) n.push('Fast track: rolling submission; the clock starts when the application is complete.');
        if($('tA-rtor').checked) n.push('RTOR: goal unchanged; observed median submission-to-approval 3.3 months (range 0.4–5.9) in the first two years.');
        if($('tA-orb').checked) n.push('Project Orbis: FDA clock unchanged; partners (TGA, ANVISA, Health Canada, Israel, HSA, Swissmedic, MHRA) review in parallel; median gap between FDA and partner actions 5.8 months.');
        if($('tA-aa').checked) n.push('Accelerated approval changes the evidence basis, not the clock.');
        r.innerHTML=n.map(function(s){return '<p class="fnote">'+s+'</p>';}).join('');
        var sc=[['Standard',fda(S,ty,false,false).g],['Priority or voucher',fda(S,ty,true,false).g],['Standard + major amendment',fda(S,ty,false,true).g],['Priority + major amendment',fda(S,ty,true,true).g]];
        if(ty==='nme'||ty==='non') sc.push(['RTOR observed median',dAdd(S,Math.round(3.3*30.4375))]);
        var sel=pri?(maj?3:1):(maj?2:0);
        t.innerHTML='<table class="ttab"><thead><tr><th>Scenario</th><th>Date</th><th>Months</th></tr></thead><tbody>'+sc.map(function(s,i){return '<tr'+(i===sel?' style="font-weight:600"':'')+'><td style="text-align:left">'+s[0]+(i===sel?' ← selected':'')+'</td><td>'+dFmt(s[1])+'</td><td>'+f(dMonths(S,s[1]),1)+'</td></tr>';}).join('')+'</tbody></table>';
        ch.innerHTML=hbars(sc.map(function(s){return [s[0],dMonths(S,s[1])];}),sel,' mo');
      } else {
        var A=OTHER[ag], sp=$('tA-p'); if(sp.dataset.ag!==ag){ sp.innerHTML=A.paths.map(function(p){return '<option value="'+p[0]+'">'+p[1]+'</option>';}).join(''); sp.dataset.ag=ag; }
        var p=A.paths.filter(function(q){return q[0]===sp.value;})[0]||A.paths[0], e=endOf(S,p), cells=[];
        cells.push(['review clock ends',dFmt(e),1]); cells.push(['months from submission',f(dMonths(S,e),1)]); cells.push(['clock',p[2]+' '+({cd:'days',wd:'working days',mo:'months'})[p[3]]]);
        o.innerHTML=outCells(cells);
        r.innerHTML='<p class="fnote"><b>Rule used:</b> '+p[6]+' Working days skip weekends only. Clocks exclude clock stops, inspections and queues.</p>';
        var sel=A.paths.indexOf(p);
        t.innerHTML='<table class="ttab"><thead><tr><th>Pathway</th><th>Clock ends</th><th>Months</th></tr></thead><tbody>'+A.paths.map(function(q,i){var d=endOf(S,q);return '<tr'+(i===sel?' style="font-weight:600"':'')+'><td style="text-align:left">'+q[1]+(i===sel?' ← selected':'')+'</td><td>'+dFmt(d)+'</td><td>'+f(dMonths(S,d),1)+'</td></tr>';}).join('')+'</tbody></table>';
        ch.innerHTML=hbars(A.paths.map(function(q){return [q[1],dMonths(S,endOf(S,q))];}),sel,' mo');
      }
    }
    if(!$('tA-d').value) $('tA-d').value=dToday();
    bindTool('tA', run);
  })();'''

def build():
    primer = col(
        'Under PDUFA VII (fiscal years 2023–2027) FDA aims to act on 90% of applications by a <b>goal date</b>. For a new molecular entity (NME) NDA or an original BLA, the clock runs from the <b>60-day filing date</b>: 10 months for standard review, 6 months for priority, so about 12 or 8 months from submission. Non-NME NDAs run from receipt (10 or 6 months). A Class 1 resubmission gets 2 months, a Class 2 resubmission 6 months, and a major amendment in the last three months of review adds 3 months.',
        'By day 74 FDA tells the sponsor about substantive issues found during filing review (the Day-74 letter). Breakthrough therapy, fast track, RTOR and Project Orbis change how the review runs; only priority review (or a voucher) shortens the goal itself. Other agencies run their own clocks in calendar days, working days or months — the calculator converts each to a date.')
    primer += gantt('FDA review of an NME NDA submitted on day 0 (standard vs priority)', [
        ('Submission', 'day 0', 0, 0, 'n', 'day 0'), ('Filing review', 'to day 60', 0, 60, 1, 'filing date'), ('Day-74 letter', 'filing issues', 74, 74, 'n', 'day 74'),
        ('Priority review', '6 months from filing', 60, 243, 3, '≈ month 8'), ('Standard review', '10 months from filing', 60, 365, 1, '≈ month 12'), ('+ major amendment', '+3 months', 365, 456, 2, '≈ month 15')],
        0, 470, [(0, '0'), (91, '3 mo'), (183, '6 mo'), (274, '9 mo'), (365, '12 mo'), (456, '15 mo')], note='Illustrative; months approximated as 30.4 days.')
    primer += '<h3 id="calculator" style="scroll-margin-top:72px">Calculator A · from submission to approval</h3>' + '''
  <form class="calc tool" id="tA" onsubmit="return false" aria-label="Submission to approval">
    <p class="cgroup">Application</p>
    <div><label for="tA-d">Submission date</label><input id="tA-d" type="date"></div>
    <div><label for="tA-ag">Agency</label><select id="tA-ag"><option value="FDA">US FDA</option><option value="EMA">EMA</option><option value="MHRA">UK MHRA</option><option value="PMDA">Japan PMDA</option><option value="NMPA">China NMPA</option><option value="TGA">Australia TGA</option><option value="CDSCO">India CDSCO</option><option value="ANVISA">Brazil ANVISA</option></select></div>
    <div id="tA-fda" style="display:contents">
      <div><label for="tA-ty">Application type</label><select id="tA-ty"><option value="nme">NME NDA or original BLA</option><option value="non">Non-NME NDA</option><option value="c1">Class 1 resubmission</option><option value="c2">Class 2 resubmission</option></select></div>
      <p class="cgroup">Designations granted</p>
      <div class="chk"><label><input type="checkbox" id="tA-pri"> Priority review</label><label><input type="checkbox" id="tA-prv"> Voucher used</label><label><input type="checkbox" id="tA-btd"> Breakthrough</label><label><input type="checkbox" id="tA-ft"> Fast track</label><label><input type="checkbox" id="tA-rtor"> RTOR</label><label><input type="checkbox" id="tA-orb"> Project Orbis</label><label><input type="checkbox" id="tA-aa"> Accelerated approval</label><label><input type="checkbox" id="tA-maj"> Major amendment</label></div>
    </div>
    <div id="tA-oth" style="display:none"><label for="tA-p">Pathway</label><select id="tA-p"></select></div>
    <div class="out full" id="tA-o" aria-live="polite"></div>
    <div class="full" id="tA-r"></div>
    <div class="full scroll" id="tA-t"></div>
    <div class="full scroll" id="tA-ch"></div>
  </form>'''
    var = part('variation', 'Part two · How pathways change the timeline', 'Which designations move the date?',
        table(['Designation', 'Effect on the FDA goal date', 'Real-world note'], [
            ['Priority review', '10 → 6 months', 'About 4 months sooner'], ['Priority review voucher', 'Standard → priority', 'Transferable; rare paediatric programme to Sep 2029'],
            ['Breakthrough therapy', 'None', 'Rolling review; often paired with priority review (e.g. dupilumab 2017)'], ['Fast track', 'None', 'Rolling review; clock starts when complete'],
            ['RTOR (oncology)', 'None', 'Median 3.3 months submission-to-approval in first two years (20 approvals)'], ['Assessment Aid (oncology)', 'None', 'Structured review template'],
            ['Project Orbis (oncology)', 'None for FDA', 'Partner submission gap 1.9 months; action gap 5.8 months (medians)'], ['Accelerated approval', 'None', 'Changes the evidence basis'],
            ['Major amendment', '+3 months', 'In the last 3 months of review']]) +
        '<p class="fnote">Sources: PDUFA VII commitment letter; FDA OCE RTOR and Project Orbis publications. Other agencies’ clocks: <a href="rap-04.html">Module 4</a>.</p>')
    body = part('primer', 'Part one · The PDUFA clock', 'How long does review take?', primer) + var
    toc = [('primer', 'PART ONE', 'The clock', 'PDUFA timeline'), ('calculator', 'TOOL', 'Calculator A', 'Submission to approval, 8 agencies'), ('variation', 'PART TWO', 'Pathway effects', 'What moves the date')]
    return page(2, 'Review clocks', 'MODULE 2 OF 10 · SUBMISSION TO APPROVAL', 'Review Clocks: From Submission to Approval',
                'The PDUFA goal-date arithmetic, how priority review, vouchers, breakthrough, fast track, RTOR, Orbis and major amendments change (or do not change) the timeline, and a calculator for all eight agencies.',
                [('s1', 'Standard'), ('s3', 'Priority'), ('s2', 'Extension / selected')], toc, body, DATE_JS + CALC_A)
