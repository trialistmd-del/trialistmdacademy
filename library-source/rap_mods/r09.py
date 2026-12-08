import sys; sys.path.insert(0, './lib')
from tmd_rap import *

def build():
    primer = col(
        'The legal standard for a cancer drug is the same as for any drug. What differs is the evidence regulators accept for a serious, life-threatening disease with limited options: <b>full approval</b> usually rests on randomised trials with overall survival (OS), progression-free survival (PFS) or event-free survival; <b>accelerated approval</b> often rests on objective response rate (ORR) and duration of response from a single-arm trial in a refractory population, with a randomised confirmatory trial to follow.',
        'Unmet need decides whether a single-arm trial is acceptable: if an effective therapy exists, a randomised comparison is expected. Oncology also has review programmes found nowhere else — RTOR, Assessment Aid, Project Orbis — and, since 2024, firm expectations on dose optimisation (<a href="rap-06.html">Module 6</a>).')
    primer += schem('A typical oncology programme', [
        [B('Phase 1 escalation + dose expansion', 'two or more doses (Project Optimus)', c='a1')],
        [B('Single-arm Phase 2 (ORR, DOR)', 'refractory, biomarker-selected', c='key'), B('Randomised Phase 2', 'when options exist', c='note')],
        [B('Accelerated approval', 'confirmatory trial under way (FDORA)', c='a3')],
        [B('Randomised Phase 3 (PFS/OS)', 'conversion to full approval', c='end')]])
    primer += '<h3>Sizing a single-arm trial for accelerated approval</h3>' + col(
        'A single-arm trial must exclude a response rate that would not be worthwhile (p₀) and have good power if the drug achieves a useful rate (p₁). The calculator finds the smallest exact binomial design: n patients, success if at least r respond, with one-sided type I error ≤ α and power ≥ 1−β.')
    primer += '''
  <form class="calc tool" id="t9" onsubmit="return false" aria-label="Single-arm exact binomial design">
    <p class="cgroup">Design targets</p>
    <div><label for="t9-p0">Uninteresting ORR p₀ (%)</label><input id="t9-p0" type="number" min="1" max="90" step="1" value="15"></div>
    <div><label for="t9-p1">Target ORR p₁ (%)</label><input id="t9-p1" type="number" min="2" max="99" step="1" value="35"></div>
    <div><label for="t9-a">One-sided α</label><input id="t9-a" type="number" min="0.005" max="0.2" step="0.005" value="0.025"></div>
    <div><label for="t9-pw">Power</label><input id="t9-pw" type="number" min="0.5" max="0.99" step="0.01" value="0.9"></div>
    <div class="out full" id="t9-o" aria-live="polite"></div>
  </form>'''
    tool_js = r'''
  (function(){ if(!$('t9')) return;
    function run(){ var p0=num('t9-p0')/100, p1=num('t9-p1')/100, a=num('t9-a'), pw=num('t9-pw'), o=$('t9-o');
      if(!(p0>0&&p1>p0&&p1<1&&a>0&&pw>0&&pw<1)){ o.innerHTML='<p>Need 0 &lt; p₀ &lt; p₁ &lt; 100%.</p>'; return; }
      for(var n=5;n<=400;n++){ for(var r=0;r<=n;r++){ var al=1-pbinom(r-1,n,p0); if(al<=a){ var p=1-pbinom(r-1,n,p1); if(p>=pw){ o.innerHTML='<div class="hi"><b>'+n+'</b><span>patients</span></div><div><b>≥'+r+'</b><span>responders needed ('+pct(r/n,0)+')</span></div><div><b>'+al.toFixed(4)+'</b><span>exact type I error</span></div><div><b>'+pct(p,1)+'</b><span>exact power</span></div>'; return; } break; } } }
      o.innerHTML='<p>No design up to 400 patients.</p>'; }
    bindTool('t9', run);
  })();'''
    ph = part('phases', 'Part two · Evidence by phase', 'Phase-by-phase expectations, with real examples',
        table(['Phase', 'What regulators expect', 'Worked example', 'Source'], [
            ['<b>Phase 1</b>', 'Safety, PK, more than one dose explored (Project Optimus)', 'Belantamab DREAMM-2 randomised 2.5 vs 3.4 mg/kg; 2.5 mg/kg chosen', '<a href="rap-07.html#belantamab">Module 7</a>'],
            ['<b>Single-arm Phase 2</b>', 'ORR with DOR, independent review, refractory population', 'Sotorasib CodeBreaK 100: n = 124 evaluable, ORR 37.1%; AA 28 May 2021', 'NEJM 2021'],
            ['<b>Pooled tissue-agnostic Phase 2</b>', 'Response across tumour types sharing a biomarker', 'Pembrolizumab MSI-H/dMMR: 149 patients, 5 trials, ORR 39.6%; AA 23 May 2017. Larotrectinib NTRK: 55 patients, ORR 75%; 26 Nov 2018', 'FDA'],
            ['<b>Randomised Phase 3</b>', 'PFS/OS vs standard of care; confirms AA', 'Osimertinib AURA3: PFS HR 0.30; converted 30 Mar 2017. Belantamab DREAMM-7: PFS HR 0.41; approved 23 Oct 2025', '<a href="rap-07.html">Module 7</a>'],
            ['<b>Dose-optimisation trial</b>', 'Randomised dose comparison', 'Ponatinib OPTIC: 45 → 15 mg label (Dec 2020)', '<a href="rap-06.html">Module 6</a>']]))
    paths = part('paths', 'Part three · Pathways used most in oncology', 'Oncology-specific programmes and their track record',
        table(['Programme', 'What it does', 'Track record'], [
            ['RTOR (Feb 2018)', 'FDA reviews top-line data before formal submission', '20 approvals in first two years; median 3.3 months submission-to-approval'],
            ['Assessment Aid (Apr 2018)', 'Sponsor drafts a structured review template', '—'],
            ['Project Orbis (May 2019)', 'Concurrent review with 7 partners', 'Median action gap 5.8 months'],
            ['Accelerated approval', 'Response-based approval', '167 indications: 61% converted, 19% withdrawn by Aug 2024'],
            ['Breakthrough therapy', 'Intensive guidance', 'Most used in oncology; FDA decides within 60 days']]) +
        '<h3>Oncology at a glance</h3>' + facts([('Pivotal design', 'Randomised Phase 3 (PFS/OS); single-arm Phase 2 for AA in refractory settings'), ('Typical endpoint', 'OS, PFS, EFS; ORR + DOR for AA'),
            ('Confirmatory obligation', 'Randomised trial, usually under way at AA (FDORA)'), ('Withdrawal experience', '19% of 167 AA indications by Aug 2024; eight case histories in Module 7'),
            ('Dose justification', 'Randomised dose comparison (Aug 2024 guidance)'), ('Typical FDA timeline', 'NME priority ≈ 8 months from submission; RTOR median 3.3 months')]))
    body = part('primer', 'Part one · Primer', 'How cancer drugs reach approval', primer) + ph + paths
    toc = [('primer', 'PART ONE', 'Primer', 'Single-arm design calculator'), ('phases', 'PART TWO', 'By phase', 'Expectations and examples'), ('paths', 'PART THREE', 'Pathways', 'Oncology programmes')]
    return page(9, 'Oncology track', 'MODULE 9 OF 10 · ONCOLOGY TRACK', 'Oncology Track: Evidence by Phase',
                'What regulators expect at each phase of a cancer-drug programme, the single-arm trial behind most accelerated approvals (with an exact binomial design calculator), and the programmes that exist only for oncology.', [], toc, body, tool_js)
