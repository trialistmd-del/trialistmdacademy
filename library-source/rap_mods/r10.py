import sys; sys.path.insert(0, './lib')
from tmd_rap import *

def build():
    primer = col(
        'Most non-oncology drugs are approved on randomised, placebo- or active-controlled trials with clinical endpoints or validated scales (skin clearance, exacerbation rate, HbA1c, blood pressure). The usual standard is <b>two adequate and well-controlled trials</b>, or one trial plus confirmatory evidence. Expedited programmes are used, especially in rare and serious diseases, but accelerated approval is less common and its failures have been high-profile (<a href="rap-08.html">Module 8</a>).')
    primer += schem('A typical non-oncology programme', [
        [B('Phase 1 SAD/MAD in healthy volunteers', 'PK, food effect, interactions', c='a1')],
        [B('Phase 2 dose-ranging in patients', 'End-of-Phase 2 meeting (Type B EOP, 70 days)', c='note')],
        [B('Two replicate Phase 3 trials', 'or one + confirmatory evidence', c='key')],
        [B('Approval; post-marketing safety and paediatric studies', c='end')]])
    primer += '<h3>Why two trials?</h3>' + col(
        'Two independent positive trials make a false-positive conclusion very unlikely: with one-sided α = 0.025 each, the chance both are positive for an ineffective drug is 0.025² = 0.000625. The cost is that both must succeed: at 90% power each, the chance both are positive for an effective drug is only 81%. The calculator shows the trade-off and the single-trial α that gives the same false-positive protection.')
    primer += '''
  <form class="calc tool" id="t10" onsubmit="return false" aria-label="Two trials vs one">
    <p class="cgroup">Per-trial design</p>
    <div><label for="t10-a">One-sided α per trial</label><input id="t10-a" type="number" min="0.001" max="0.1" step="0.001" value="0.025"></div>
    <div><label for="t10-p">Power per trial</label><input id="t10-p" type="number" min="0.5" max="0.99" step="0.01" value="0.9"></div>
    <div class="out full" id="t10-o" aria-live="polite"></div>
  </form>'''
    tool_js = r'''
  (function(){ if(!$('t10')) return;
    function run(){ var a=num('t10-a'), p=num('t10-p'), o=$('t10-o'); if(!(a>0&&a<0.5&&p>0&&p<1)){ o.innerHTML='<p>Check inputs.</p>'; return; }
      var za=zq(1-a), zb=zq(p), a2=a*a, z2=zq(1-a2), n1=Math.pow((z2+zb)/(za+zb),2);
      o.innerHTML='<div><b>'+(a2).toExponential(2)+'</b><span>false-positive risk, two trials</span></div><div><b>'+pct(p*p,0)+'</b><span>both trials positive (true effect)</span></div><div><b>'+(a2).toExponential(2)+'</b><span>equivalent single-trial α</span></div><div><b>'+f(n1,2)+'×</b><span>single-trial size vs one of the two</span></div>';
    }
    bindTool('t10', run);
  })();'''
    ph = part('phases', 'Part two · Evidence by phase', 'Phase-by-phase expectations, with real examples',
        table(['Phase', 'What regulators expect', 'Worked example', 'Source'], [
            ['<b>Phase 1</b>', 'SAD and MAD, usually in healthy volunteers; PK, food effect, interactions', 'Standard design', 'ICH M3, E4'],
            ['<b>Phase 2</b>', 'Dose-ranging in patients to choose the Phase 3 dose', 'Reviewed at End-of-Phase 2 (Type B EOP, 70 days)', '<a href="rap-03.html">Module 3</a>'],
            ['<b>Phase 3</b>', 'Two adequate, well-controlled trials, or one + confirmatory evidence', 'Dupilumab, atopic dermatitis: SOLO 1 and SOLO 2 (monotherapy, 1,379 patients) and CHRONOS (with topical steroids, 740); approved 28 Mar 2017 with breakthrough therapy and priority review', 'FDA Drug Trials Snapshot'],
            ['<b>Post-approval</b>', 'Long-term safety, paediatrics, confirmatory trials for AA', 'Makena: confirmatory PROLONG null; withdrawn 6 Apr 2023', '<a href="rap-08.html#makena">Module 8</a>']]) +
        callout('Dupilumab shows that breakthrough therapy and priority review are not only for cancer: they brought intensive FDA input and a 6-month goal, while the evidence was still replicate Phase 3 trials.'))
    rare = part('rare', 'Part three · Rare disease and pathways', 'Unmet need, rare-disease flexibility and the pathways used most',
        col('<b>Orphan designation</b> (FDA, EMA) gives incentives and exclusivity without lowering the efficacy bar, but trials can be smaller. The <b>rare pediatric disease voucher</b> was reauthorised on 3 Feb 2026 through September 2029. Single-trial approvals and natural-history comparisons are more accepted in ultra-rare genetic disease. Outside the US, NMPA has a 70-working-day route for urgently needed overseas rare-disease drugs, ANVISA a rare-disease procedure (RDC 205/2017), and EMA approval under exceptional circumstances.') +
        facts([('Pivotal design', 'Randomised, controlled; often two trials'), ('Typical endpoint', 'Clinical outcome or validated scale'), ('Confirmatory obligation', 'Only after accelerated or conditional approval'),
               ('Withdrawal experience', 'Few but prominent: Makena (2023), voxelotor (2024); aducanumab discontinued (2024)'), ('Dose justification', 'Phase 2 dose-ranging reviewed at End-of-Phase 2'), ('Typical FDA timeline', 'NME ≈ 12 months standard, 8 months priority')]))
    body = part('primer', 'Part one · Primer', 'How non-oncology drugs reach approval', primer) + ph + rare
    toc = [('primer', 'PART ONE', 'Primer', 'Two-trial calculator'), ('phases', 'PART TWO', 'By phase', 'Expectations and examples'), ('rare', 'PART THREE', 'Rare disease', 'Flexibility and pathways')]
    return page(10, 'Non-oncology track', 'MODULE 10 OF 10 · NON-ONCOLOGY TRACK', 'Non-Oncology Track: Evidence by Phase',
                'Replicate randomised trials, clinical endpoints and confirmatory evidence; why regulators ask for two trials (with a calculator); and the flexibility available in rare disease.', [], toc, body, tool_js)
