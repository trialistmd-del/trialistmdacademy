import sys; sys.path.insert(0, './lib')
from tmd_rap import *

wd = lambda n: round(n * 7 / 5 / 30.4375, 1)
cd = lambda n: round(n / 30.4375, 1)
ROWS = [('US FDA (NME)', 12, 8), ('EMA (active days)', cd(210), cd(150)), ('UK MHRA', cd(150), cd(60)), ('Japan PMDA', 12, 6),
        ('China NMPA', wd(200), wd(130)), ('Australia TGA', wd(255), wd(150)), ('India CDSCO', wd(90), None), ('Brazil ANVISA', cd(365), cd(120))]

CALC = r'''
  (function(){ if(!$('t4')) return;
    var AG=[['US FDA (NME)',['m',12],['m',8]],['EMA',['c',210],['c',150]],['UK MHRA',['c',150],['c',74]],['Japan PMDA',['m',12],['m',6]],['China NMPA',['w',200],['w',130]],['Australia TGA',['w',255],['w',170]],['India CDSCO',['w',90],null],['Brazil ANVISA',['c',365],['c',120]]];
    function end(S,c){ return c[0]==='c'?dAdd(S,c[1]):(c[0]==='w'?dAddWD(S,c[1]):dAddM(S,c[1])); }
    function run(){ var S=dParse($('t4-d').value)||dParse(dToday()), h='<table class="ttab"><thead><tr><th>Agency</th><th>Standard ends</th><th>Fastest route ends</th></tr></thead><tbody>', rows=[];
      AG.forEach(function(a){ var s=end(S,a[1]), x=a[2]?end(S,a[2]):null; h+='<tr><td style="text-align:left">'+a[0]+'</td><td>'+dFmt(s)+'</td><td>'+(x?dFmt(x):'—')+'</td></tr>'; rows.push([a[0]+' std',dMonths(S,s)]); if(x) rows.push([a[0]+' fast',dMonths(S,x)]); });
      $('t4-t').innerHTML=h+'</tbody></table>'; $('t4-ch').innerHTML=hbars(rows,-1,' mo');
    }
    if(!$('t4-d').value) $('t4-d').value=dToday();
    bindTool('t4', run);
  })();'''

def build():
    primer = col(
        'The same dossier meets eight different clocks. Some count calendar days, some working days, some months; EMA counts only active review days and stops the clock while the applicant answers. The chart and table convert them to months so they can be compared, but they show the <b>regulatory clock</b>, not the real time to approval, which adds clock stops, inspections and queues.')
    groups = []
    for n, s, f in ROWS:
        items = [('Standard', s, 1, None, f'{s} months')]
        if f is not None: items.append(('Fastest expedited', f, 3, None, f'{f} months'))
        groups.append((n, items))
    primer += bars('Standard vs fastest expedited review clock (months)', groups, xmax=14, unit=' mo', step=2, label_w=170,
                   note='Working days converted at 5 working days per week; months as 30.4 days. FDA NME figures include the 60-day filing period. EMA = active days only. CDSCO has no separate expedited clock.')
    primer += '<h3 id="calculator" style="scroll-margin-top:72px">Calculator · one submission date, eight agencies</h3>' + '''
  <form class="calc tool" id="t4" onsubmit="return false" aria-label="Eight agencies from one date">
    <div><label for="t4-d">Submission date (same day everywhere)</label><input id="t4-d" type="date"></div>
    <div class="full scroll" id="t4-t"></div><div class="full scroll" id="t4-ch"></div>
    <p class="note">Fastest route: FDA priority; EMA accelerated assessment; MHRA IRP A including 14-day validation; PMDA SAKIGAKE; NMPA priority; TGA priority including ~20-day designation; ANVISA priority.</p>
  </form>'''
    tbl = part('table', 'Part two · The detail', 'Clocks, mechanisms, fees and reliance',
        table(['Agency', 'Standard clock', 'Expedited clock', 'Accelerated / conditional', 'Fees (approximate)', 'Reliance and work-sharing'], [
            ['<b>US FDA</b>', '10 months (NME: from 60-day filing date)', '6 months (priority)', 'Accelerated approval', 'FY2026 $4,682,003 with clinical data; programme fee $442,213. FY2027 $4,600,753', 'Leads Project Orbis'],
            ['<b>EMA</b>', '210 active days', '150 (accelerated assessment)', 'CMA; exceptional circumstances', 'Regulation (EU) 2024/568 Annex I', 'WHO CRP, EU-M4all'],
            ['<b>UK MHRA</b>', '150 days (210 clock-on if issues)', 'IRP A 60; IRP B 110', 'Conditional MA', 'Consult schedule', 'IRP; Access Consortium (since Oct 2020); Orbis'],
            ['<b>Japan PMDA</b>', '12 months', '9 (priority); 6 (SAKIGAKE)', 'Conditional approval', 'Consult schedule', '—'],
            ['<b>China NMPA</b>', '200 working days', '130 (priority); 70 (urgent overseas rare)', 'Conditional approval', 'Consult NMPA', 'Accepts overseas data (2018 guidance)'],
            ['<b>Australia TGA</b>', '255 working days (target 220)', '150 working days (priority)', 'Provisional approval', 'Consult schedule', 'Access Consortium; Orbis'],
            ['<b>India CDSCO</b>', '90 working days', '—', 'Accelerated approval', 'Meeting fees ₹5,00,000 / ₹50,000', 'Rule 101 waiver'],
            ['<b>Brazil ANVISA</b>', '365 days (+⅓)', '120 days (+⅓)', 'Rare-disease route (RDC 205/2017)', 'Consult ANVISA', 'IN 289/2024 reliance; Orbis']]) +
        '<p class="fnote">Sources: PDUFA VII; FDA fee notices (FR 30 Jul 2026); EMA timetables and fee regulation; MHRA guidance; PMDA targets (FY2023 ≥80%); NMPA Provisions (2020); TGA timeframes; NDCT Rules 2019 and Rule 101 order (7 Aug 2024); ANVISA Law 13.411/2016, RDC 205/2017, IN 289/2024. Access Consortium: TGA, Health Canada, HSA, Swissmedic, MHRA.</p>')
    body = part('primer', 'Part one · Clocks compared', 'How long each regulator’s clock runs', primer) + tbl
    toc = [('primer', 'PART ONE', 'Clocks compared', 'Chart and calculator'), ('calculator', 'TOOL', 'Calculator', 'One date, eight agencies'), ('table', 'PART TWO', 'Detail', 'Mechanisms, fees, reliance')]
    return page(4, 'Eight agencies', 'MODULE 4 OF 10 · CROSS-AGENCY', 'Eight Agencies Compared: FDA, EMA, MHRA, PMDA, NMPA, TGA, CDSCO and ANVISA',
                'Standard and expedited review clocks, accelerated and conditional mechanisms, approximate fees, and reliance routes such as Project Orbis, the Access Consortium, the MHRA IRP, India’s Rule 101 and ANVISA’s reliance pathway.',
                [('s1', 'Standard clock'), ('s3', 'Fastest expedited clock')], toc, body, DATE_JS + CALC)
