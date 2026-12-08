import sys; sys.path.insert(0, './lib')
from tmd_rap import *

CALC_B = r'''
  (function(){ if(!$('tB')) return;
    var M={A:['Type A',14,30,null,2,'Clinical hold, dispute resolution, post-action within 3 months, refuse-to-file, stalled programmes, safety.'],
           B:['Type B',21,60,30,2,'Pre-IND, pre-NDA/BLA, pre-EUA, breakthrough programme, REMS or PMR, post-action after 3 months.'],
           BEOP:['Type B (End-of-Phase)',14,70,50,5,'End-of-Phase 2 and similar milestone meetings (dose, Phase 3 design).'],
           C:['Type C',21,75,47,5,'Any other development question; early consultation on a new surrogate (package with request).'],
           D:['Type D',14,50,null,5,'A narrow issue: one or two topics.'],
           INT:['INTERACT',21,75,null,5,'Novel products, before a pre-IND meeting.']};
    function run(){ var R=dParse($('tB-d').value)||dParse(dToday()), m=M[$('tB-t').value], mt=dAdd(R,m[2]), mn=dAdd(mt,30);
      $('tB-o').innerHTML=outCells([['FDA response to request (day '+m[1]+')',dFmt(dAdd(R,m[1]))],['meeting package due',m[3]?dFmt(dAdd(mt,-m[3]))+' ('+m[3]+' d before)':'with request'],['meeting or WRO by (day '+m[2]+')',dFmt(mt),1],['preliminary responses ('+m[4]+' d before)',dFmt(dAdd(mt,-m[4]))],['minutes (30 d after)',dFmt(mn)],['clarification request by',dFmt(dAdd(mn,20))],['FDA reply by',dFmt(dAdd(mn,40))]]);
      $('tB-r').innerHTML='<p class="fnote"><b>Used for:</b> '+m[5]+'</p><p class="fnote"><b>Rule used:</b> FDA final guidance on formal meetings (Aug 2026); calendar days; ≤10 questions per request; clarification dates assume minutes on the last allowed day.</p>';
    }
    if(!$('tB-d').value) $('tB-d').value=dToday();
    bindTool('tB', run);
  })();
  (function(){ if(!$('tB2')) return;
    var I={
      emaAA:['EMA: plan around a target MAA date','Target submission date',function(D){return [['pre-submission meeting (6–7 mo before)',dFmt(dAddM(D,-7))+' – '+dFmt(dAddM(D,-6))],['accelerated assessment request (2–3 mo before)',dFmt(dAddM(D,-3))+' – '+dFmt(dAddM(D,-2)),1]];},'EMA pre-authorisation guidance.'],
      emaP:['EMA: PRIME eligibility request','Request date',function(D){var e=dAdd(D,40);return [['eligibility outcome (40 days)',dFmt(e),1],['rapporteur (~1 month later)',dFmt(dAddM(e,1))],['kick-off (3–4 months later)',dFmt(dAddM(e,3))+' – '+dFmt(dAddM(e,4))]];},'EMA PRIME guidance. Full scientific-advice timetable not verified, so not computed.'],
      mhra:['MHRA: scientific advice meeting','Meeting date',function(D){return [['advice letter (30 working days)',dFmt(dAddWD(D,30)),1]];},'MHRA scientific advice.'],
      pmda:['PMDA: face-to-face consultation','Request date',function(D){return [['typical consultation (~2 months)',dFmt(dAddM(D,2)),1],['SAKIGAKE (~1 month)',dFmt(dAddM(D,1))]];},'PMDA consultations are fee-based (e.g. ¥1,199,900 for pharmacogenomics); pre-consultation free.'],
      nmpa:['NMPA: clinical trial application','Acceptance date',function(D){return [['may start if no objection (60 working days)',dFmt(dAddWD(D,60)),1]];},'Provisions for Drug Registration (2020). Communication-meeting clocks not verified.'],
      cdIn:['CDSCO: CTA, drug discovered in India','Application date',function(D){return [['decision or deemed approval (30 working days)',dFmt(dAddWD(D,30)),1]];},'NDCT Rules 2019. Pre-submission meeting ₹5,00,000; post-submission ₹50,000.'],
      cdOut:['CDSCO: CTA, drug discovered abroad','Application date',function(D){return [['decision (90 working days)',dFmt(dAddWD(D,90)),1]];},'NDCT Rules 2019.'],
      tga:['TGA: priority designation','Request date',function(D){return [['designation decision (~20 working days)',dFmt(dAddWD(D,20)),1]];},'TGA priority pathway guidance.'],
      anv:['ANVISA: pre-submission meeting','Request date',function(D){return [['no published timeline','consult ANVISA',1]];},'No published meeting clock found.']};
    $('tB2-t').innerHTML=Object.keys(I).map(function(k){return '<option value="'+k+'">'+I[k][0]+'</option>';}).join('');
    function run(){ var it=I[$('tB2-t').value]; $('tB2-l').firstChild.nodeValue=it[1]; var D=dParse($('tB2-d').value)||dParse(dToday());
      $('tB2-o').innerHTML=outCells(it[2](D)); $('tB2-r').innerHTML='<p class="fnote"><b>Rule used:</b> '+it[3]+' Working days skip weekends only.</p>'; }
    if(!$('tB2-d').value) $('tB2-d').value=dToday();
    bindTool('tB2', run);
  })();'''

def build():
    primer = col(
        'Formal meetings are where development plans are agreed: the pre-IND meeting before first-in-human, the End-of-Phase 2 meeting before Phase 3 (dose, endpoints, sample size), and the pre-NDA/BLA meeting before submission. FDA’s final guidance on formal meetings (August 2026) sets six meeting types, each with its own clock for FDA’s response, the meeting date, the briefing package and the minutes.',
        'Every meeting can be held face to face, virtually, or as <b>written responses only (WRO)</b>. After the minutes, the sponsor has 20 days to send a follow-up clarification request and FDA replies within 20 days. Keep requests to 10 questions or fewer.')
    primer += table(['Meeting', 'Response to request', 'Meeting or WRO by', 'Package due', 'Preliminary responses', 'Minutes'], [
        ['Type A', '14 days', '30 days', 'With request', '2 days before', '30 days after'], ['Type B', '21 days', '60 days', '30 days before', '2 days before', '30 days after'],
        ['Type B (EOP)', '14 days', '70 days', '50 days before', '5 days before', '30 days after'], ['Type C', '21 days', '75 days', '47 days before*', '5 days before', '30 days after'],
        ['Type D', '14 days', '50 days', 'With request', '5 days before', '30 days after'], ['INTERACT', '21 days', '75 days', 'With request', '5 days before', '30 days after']])
    primer += '<p class="fnote">* For a Type C meeting on a new surrogate endpoint, the package goes with the request. Biosimilar (BsUFA) BPD meetings: Type 1 at 30 days, 2a 60, 2b 90, 3 120, 4 60. Source: FDA final guidance (Aug 2026; FR 2026-16452).</p>'
    primer += gantt('A Type B (End-of-Phase 2) meeting requested on day 0', [
        ('Request', 'day 0', 0, 0, 'n', 'day 0'), ('FDA grants or denies', 'by day 14', 0, 14, 1, 'day 14'), ('Briefing package due', '50 days before meeting', 20, 20, 2, 'day 20'),
        ('Preliminary responses', '5 days before', 65, 65, 'n', 'day 65'), ('Meeting or WRO', 'by day 70', 70, 70, 3, 'day 70'), ('Minutes', '30 days after', 70, 100, 1, 'day 100'), ('Clarification window', '20 + 20 days', 100, 140, 1, 'to day 140')],
        0, 150, [(0, '0'), (30, '30'), (60, '60'), (90, '90'), (120, '120'), (150, '150')], note='Days from the meeting request.')
    primer += '<h3 id="calculator" style="scroll-margin-top:72px">Calculator B · FDA meeting dates</h3>' + '''
  <form class="calc tool" id="tB" onsubmit="return false" aria-label="FDA meeting dates">
    <p class="cgroup">Request</p>
    <div><label for="tB-d">Meeting request date</label><input id="tB-d" type="date"></div>
    <div><label for="tB-t">Meeting type</label><select id="tB-t"><option value="A">Type A</option><option value="B" selected>Type B (pre-IND, pre-NDA)</option><option value="BEOP">Type B (End-of-Phase)</option><option value="C">Type C</option><option value="D">Type D</option><option value="INT">INTERACT</option></select></div>
    <div class="out full" id="tB-o" aria-live="polite"></div><div class="full" id="tB-r"></div>
  </form>'''
    oth = part('other', 'Part two · Other agencies', 'Scientific advice and pre-submission interactions elsewhere',
        '<h3>Calculator B2 · other agencies</h3>' + '''
  <form class="calc tool" id="tB2" onsubmit="return false" aria-label="Other agency interactions">
    <div><label for="tB2-t">Interaction</label><select id="tB2-t"></select></div>
    <div><label for="tB2-d" id="tB2-l">Date<input id="tB2-d" type="date" style="margin-top:4px"></label></div>
    <div class="out full" id="tB2-o" aria-live="polite"></div><div class="full" id="tB2-r"></div>
  </form>''' +
        table(['Agency', 'Interaction', 'Published timing', 'Fee (approximate)'], [
            ['EMA', 'Scientific advice; PRIME; pre-submission', 'PRIME eligibility 40 days; rapporteur ~1 month; kick-off 3–4 months; pre-submission 6–7 months before MAA. Scientific-advice timetable ' + tv(), 'Regulation (EU) 2024/568, Annex I'],
            ['MHRA', 'Scientific advice', 'Letter within 30 working days of the meeting', 'Consult schedule'],
            ['PMDA', 'Consultations', 'Wait ~2 months (SAKIGAKE ~1 month)', 'e.g. ¥1,199,900 (pharmacogenomics)'],
            ['NMPA / CDE', 'Communication meetings; CTA', 'CTA 60 working days, implied approval; meeting clocks ' + tv(), 'Consult NMPA'],
            ['CDSCO', 'Pre-/post-submission meetings; SEC', 'CTA 30 working days (India-discovered) or 90', '₹5,00,000 / ₹50,000'],
            ['TGA', 'Priority/provisional determination', '~20 working days; pre-submission clock ' + tv(), 'Consult schedule'],
            ['ANVISA', 'Pre-submission meeting', 'No published clock', 'Consult ANVISA']]))
    body = part('primer', 'Part one · FDA meetings', 'Six meeting types and their clocks', primer) + oth
    toc = [('primer', 'PART ONE', 'FDA meetings', 'Types A–D, EOP, INTERACT'), ('calculator', 'TOOL', 'Calculator B', 'FDA meeting dates'), ('other', 'PART TWO', 'Other agencies', 'Calculator B2 and table')]
    return page(3, 'Sponsor meetings', 'MODULE 3 OF 10 · SPONSOR MEETINGS', 'Sponsor Meetings: FDA Types A to D and Equivalents Elsewhere',
                'The August 2026 FDA meeting clocks for Type A, B, B (End-of-Phase), C, D and INTERACT, with a date calculator, plus scientific-advice and pre-submission timings for EMA, MHRA, PMDA, NMPA, CDSCO, TGA and ANVISA.',
                [('s1', 'FDA step'), ('s2', 'Sponsor deadline'), ('s3', 'Meeting')], toc, body, DATE_JS + CALC_B)
