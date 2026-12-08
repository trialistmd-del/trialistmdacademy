import sys; sys.path.insert(0, './lib')
from tmd_rap import *

def build():
    primer = col(
        'Every regulator applies the same basic test: substantial evidence that the drug works, and benefits that outweigh its risks. What changes is <b>how much evidence is enough</b>, which depends on how serious the disease is, how large the unmet need is, and what treatments already exist.',
        'Expedited programmes do one of three things. Some change <b>how the review runs</b> (breakthrough therapy, fast track, RTOR, PRIME): more meetings, rolling submission, earlier data. Some change <b>when it ends</b> (priority review, vouchers, accelerated assessment, SAKIGAKE): a shorter clock. Only accelerated or conditional approval changes <b>what evidence is accepted</b>: a surrogate endpoint now, clinical benefit later.')
    primer += schem('Three levers of expedited development', [
        [B('Serious condition, unmet need', c='a1')],
        [B('Process', 'BTD · fast track · RTOR · PRIME · ILAP', c='note'), B('Clock', 'priority · voucher · accelerated assessment · SAKIGAKE', c='key'), B('Evidence', 'accelerated / conditional approval', c='a2')],
        [B('Same efficacy bar', c='note'), B('Same efficacy bar', c='note'), B('Surrogate now; confirm later', c='a2')]])
    primer += '<h3>Which programmes could fit your drug?</h3>' + col('Tick what applies. The tool lists FDA programmes that may fit, with the eligibility test in plain words. It is a screening aid, not a determination.')
    primer += '''
  <form class="calc tool" id="t1" onsubmit="return false" aria-label="Expedited programme screen">
    <p class="cgroup">Your product</p>
    <div class="chk">
      <label><input type="checkbox" id="t1-ser" checked> Serious or life-threatening condition</label>
      <label><input type="checkbox" id="t1-unmet" checked> Unmet medical need (nonclinical or clinical signal)</label>
      <label><input type="checkbox" id="t1-sub"> Preliminary clinical evidence of substantial improvement</label>
      <label><input type="checkbox" id="t1-sig"> Expected significant improvement in safety or efficacy</label>
      <label><input type="checkbox" id="t1-sur"> Surrogate endpoint reasonably likely to predict benefit</label>
      <label><input type="checkbox" id="t1-rare"> Rare disease (&lt;200,000 US patients)</label>
      <label><input type="checkbox" id="t1-ped"> Serious rare paediatric disease</label>
      <label><input type="checkbox" id="t1-onc"> Oncology</label>
    </div>
    <div class="out full" id="t1-o" aria-live="polite"></div>
  </form>'''
    tool_js = r'''
  (function(){ if(!$('t1')) return;
    function c(id){ return $(id).checked; }
    function run(){ var L=[];
      if(c('t1-ser')&&c('t1-unmet')) L.push(['Fast track','serious + unmet need; FDA answers within 60 days; rolling submission']);
      if(c('t1-ser')&&c('t1-sub')) L.push(['Breakthrough therapy','serious + preliminary clinical evidence of substantial improvement; request ideally by end of Phase 2']);
      if(c('t1-ser')&&c('t1-sig')) L.push(['Priority review','6-month goal instead of 10']);
      if(c('t1-ser')&&c('t1-sur')) L.push(['Accelerated approval','surrogate now, confirmatory trial (usually under way at approval since FDORA)']);
      if(c('t1-rare')) L.push(['Orphan designation','incentives and exclusivity; same efficacy bar']);
      if(c('t1-ped')) L.push(['Rare pediatric disease designation','may earn a priority review voucher (programme reauthorised to Sep 2029)']);
      if(c('t1-onc')) L.push(['RTOR, Assessment Aid, Project Orbis','oncology-only review programmes']);
      $('t1-o').innerHTML = L.length? L.map(function(x){ return '<div style="min-width:220px"><b style="font-size:1.05rem">'+x[0]+'</b><span>'+x[1]+'</span></div>'; }).join('') : '<p>No expedited programme fits these answers; standard review applies.</p>';
    }
    bindTool('t1', run);
  })();'''

    mech = part('mechanisms', 'Part two · Approval mechanisms', 'Full, accelerated and conditional approval across agencies',
        table(['Mechanism', 'What it allows', 'Evidence needed', 'If confirmation fails'], [
            ['<b>Full (traditional) approval</b>', 'Marketing on clinical benefit', 'Adequate, well-controlled trials of clinical benefit or a validated surrogate', '—'],
            ['<b>FDA accelerated approval</b> (21 CFR 314 Subpart H; 601 Subpart E; 1992)', 'Approval on a surrogate or intermediate endpoint reasonably likely to predict benefit', 'Effect on the surrogate plus confirmatory trials; FDORA (Dec 2022) lets FDA require them to be under way', 'Expedited withdrawal under FDORA'],
            ['<b>EMA conditional MA</b>', 'Earlier authorisation where immediate availability outweighs less complete data', 'Positive benefit–risk, comprehensive data expected, unmet need', 'Valid one year, renewed annually; can be varied, suspended or revoked'],
            ['<b>EMA exceptional circumstances</b>', 'When full data can never be obtained', 'Best data feasible', 'Reassessed annually'],
            ['<b>PMDA conditional approval</b>', 'Serious disease where confirmatory trials are hard to run', 'Exploratory efficacy + post-marketing commitments', 'Conditions attached'],
            ['<b>NMPA conditional approval</b>', 'Serious disease or urgent need, on early data', 'Data predicting clinical value; post-approval studies', 'Can be cancelled'],
            ['<b>CDSCO accelerated approval</b> (NDCT Rules 2019)', 'Serious disease or unmet need, on surrogate or Phase 2 data', 'Remarkable surrogate effect; post-marketing trial', 'Can be withdrawn'],
            ['<b>TGA provisional approval</b>', 'Time-limited registration on early data', 'Promising early data; confirmatory plan', 'Lapses if not converted'],
            ['<b>ANVISA</b>', 'Priority review; rare-disease route (RDC 205/2017); reliance (IN 289/2024)', 'Varies', 'Varies ' + tv()]]) +
        '<p class="fnote">See Modules 7 and 8 for what happened when confirmation failed.</p>')

    types = part('programmes', 'Part three · Expedited programmes', 'Review programmes: what changes and what does not',
        table(['Programme', 'Agency', 'Eligibility (short)', 'What changes', 'What does not', 'Mostly oncology?'], [
            ['Priority review', 'FDA', 'Significant improvement, serious condition; or voucher', 'Goal 6 months (vs 10)', 'Evidence bar', 'No'],
            ['Priority review voucher', 'FDA', 'Earned (e.g. rare paediatric disease); transferable', 'Converts a later application to priority', 'Evidence bar', 'No'],
            ['Breakthrough therapy', 'FDA', 'Serious + preliminary clinical evidence of substantial improvement; FDA answers in 60 days', 'Intensive guidance, rolling review', 'Goal date; evidence bar', 'Heavy, not exclusive (e.g. dupilumab 2017)'],
            ['Fast track', 'FDA', 'Serious + unmet need; FDA answers in 60 days', 'Meetings; rolling review', 'Goal date; evidence bar', 'No'],
            ['Accelerated approval', 'FDA', 'Serious; surrogate reasonably likely to predict benefit', 'Approval basis', 'Review clock', 'Yes in practice'],
            ['Orphan designation', 'FDA / EMA', 'Rare disease', 'Incentives, exclusivity', 'Evidence bar', 'No'],
            ['RTOR · Assessment Aid', 'FDA OCE', 'Oncology applications', 'Early data review; structured template', 'PDUFA goal', 'Yes'],
            ['Project Orbis', 'FDA + 7 partners', 'Oncology, usually priority', 'Concurrent review (TGA, ANVISA, Health Canada, Israel, HSA, Swissmedic, MHRA)', 'Independent decisions', 'Yes'],
            ['Accelerated assessment · PRIME', 'EMA', 'Major public-health interest; PRIME 40-day eligibility', '150 vs 210 days; early rapporteur', 'Evidence bar', 'No'],
            ['ILAP · IRP', 'MHRA', 'Innovation passport; reference approval', 'Priority advice; 60/110-day route', 'Evidence bar', 'No'],
            ['SAKIGAKE', 'MHLW/PMDA', 'Innovative, developed early in Japan', '6-month review target', 'Evidence bar', 'No'],
            ['Priority, breakthrough, conditional', 'NMPA', 'Significant clinical value', '130 vs 200 working days', 'Evidence bar (except conditional)', 'Heavy'],
            ['Accelerated approval, Rule 101', 'CDSCO', 'Unmet need; approval in named countries', 'Approval basis; local-trial waiver', '90-working-day decision', 'No'],
            ['Priority, provisional', 'TGA', 'Serious condition, major advance', '150 vs 255 working days', 'Evidence bar (except provisional)', 'No'],
            ['Priority, reliance', 'ANVISA', 'Priority criteria; equivalent foreign regulator', '120 vs 365 days', 'ANVISA decides', 'No']]) +
        '<p class="fnote">Sources: FDA expedited programmes guidance; PDUFA VII commitment letter; FDA OCE programme pages; EMA, MHRA, PMDA, NMPA, CDSCO, TGA and ANVISA regulations and guidance. Clock lengths are compared in <a href="rap-04.html">Module 4</a>.</p>')

    body = part('primer', 'Part one · Primer', 'One standard, flexible evidence', primer) + mech + types
    toc = [('primer', 'PART ONE', 'Primer', 'Three levers and a programme screen'), ('mechanisms', 'PART TWO', 'Approval mechanisms', 'Full, accelerated, conditional'), ('programmes', 'PART THREE', 'Programmes', 'What changes and what does not')]
    return page(1, 'Approval standards', 'MODULE 1 OF 10 · FOUNDATIONS', 'Approval Standards and Expedited Programmes',
                'What every regulator requires, what accelerated and conditional approval change, and which expedited programmes alter the process, the clock or the evidence — across FDA, EMA, MHRA, PMDA, NMPA, CDSCO, TGA and ANVISA.', [], toc, body, tool_js)
