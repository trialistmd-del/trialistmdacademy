import sys; sys.path.insert(0, './lib'); sys.path.insert(0, './vols')
from tmd_no import *
from infocus import infocus, QA_CSS

def build(ready):
    S = lambda doi, pmid: f' · doi:{doi} · PMID {pmid}'
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>Proof of concept: does hitting the target change the disease?</h2>\n  <div style="margin-top:16px"></div>' + col(
        'A <b>proof-of-concept (PoC) or Phase IIa</b> study is the first test of whether the mechanism produces a clinically meaningful signal in patients. It is small, short and designed to make a <b>go/no-go decision</b>, not to win approval. The endpoint is usually a validated surrogate (LDL-C), a sensitive clinical scale (EASI, HAM-D) or an enriched event (asthma exacerbation after controller withdrawal).',
        'Designs are chosen to maximize signal per patient: <b>enrichment</b> (eosinophilic asthma), <b>withdrawal</b> of background therapy to provoke events quickly (dupilumab asthma), <b>crossover</b> for fast-acting drugs (ketamine), <b>basket-style</b> testing of one mechanism in several diseases (secukinumab), and <b>imaging biomarkers</b> where clinical change is slow (aducanumab).',
        'The danger is over-reading. Small PoC studies have wide confidence intervals; a biomarker effect may not translate into clinical benefit; a positive result in an enriched population may not generalize.')
    primer += schem('The generic PoC structure', [
        [B('Mechanism validated in Phase 1', 'target engagement, PK, tolerated dose range')],
        [B('Enriched patient population', 'most likely to show the effect', c='a1')],
        [B('Drug, 1–3 doses', c='a1'), B('Placebo', c='a2')],
        [B('Short treatment, sensitive endpoint', 'biomarker, scale or provoked events', c='key')],
        [B('Pre-set go/no-go rule', 'e.g. effect ≥ target with a given confidence', c='end')],
    ])
    primer += '<h3>The arithmetic: how many patients for a signal?</h3>' + col(
        'For a binary endpoint, the sample size per group for a two-sided test is n = (z<sub>α/2</sub> + z<sub>β</sub>)² × [p₁(1−p₁) + p₂(1−p₂)] ÷ (p₁ − p₂)². With 44% events on placebo, 15% on drug, α = 0.05 and 80% power: n = 7.85 × (0.246 + 0.128) ÷ 0.084 ≈ 35 per group.',
        'For a continuous endpoint: n = 2 × (z<sub>α/2</sub> + z<sub>β</sub>)² × SD² ÷ Δ². In a crossover, each patient is their own control, so the SD is that of the within-person difference, which is why seven patients could show a ketamine effect.')
    primer += '''
  <form class="calc tool" id="t5" onsubmit="return false" aria-label="Proof-of-concept sample size">
    <p class="cgroup">1 · Binary endpoint (two groups)</p>
    <div><label for="t5-p1">Event rate, placebo</label><input id="t5-p1" type="number" min="0.01" max="0.99" step="0.01" value="0.44"></div>
    <div><label for="t5-p2">Event rate, drug</label><input id="t5-p2" type="number" min="0.01" max="0.99" step="0.01" value="0.15"></div>
    <div><label for="t5-a">Two-sided α</label><select id="t5-a"><option value="1.96" selected>0.05</option><option value="1.645">0.10</option><option value="2.576">0.01</option></select></div>
    <div><label for="t5-pw">Power</label><select id="t5-pw"><option value="0.8416" selected>80%</option><option value="1.2816">90%</option><option value="0.5244">70%</option></select></div>
    <div class="out full" id="t5-o1" aria-live="polite"></div>
    <p class="cgroup">2 · Continuous endpoint (parallel or crossover)</p>
    <div><label for="t5-d">Difference to detect (Δ)</label><input id="t5-d" type="number" step="0.1" value="10"></div>
    <div><label for="t5-sd">SD (between-person for parallel; of differences for crossover)</label><input id="t5-sd" type="number" min="0.1" step="0.1" value="10"></div>
    <div><label for="t5-des">Design</label><select id="t5-des"><option value="p" selected>Parallel</option><option value="c">Crossover</option></select></div>
    <div class="out full" id="t5-o2" aria-live="polite"></div>
  </form>
  <p class="fnote">Normal-approximation formulas as in the text; results rounded up. Crossover: n = (zα/2 + zβ)² × SD_diff² ÷ Δ² total patients. Defaults: 44% vs 15% events → 35 per group; Δ 10 with SD 10 → 16 per group parallel, or 8 patients in a crossover.</p>'''
    primer += '<h3>Designing a PoC, step by step</h3>' + steplist([
        ('Define the decision.', 'What result means "go", what means "stop", and what is ambiguous.'),
        ('Enrich.', 'Choose patients most likely to respond (biomarker-high, severe, uncontrolled).'),
        ('Pick a fast, sensitive endpoint.', 'A surrogate, a validated scale or provoked events.'),
        ('Consider crossover or withdrawal.', 'Crossover for fast, reversible effects; withdrawal of background therapy to generate events quickly.'),
        ('Plan for the next step.', 'Collect PK and biomarkers to choose doses for Phase IIb.'),
    ])
    tool_js = r'''
  (function(){ if(!$('t5')) return;
    function run(){
      var p1=num('t5-p1'), p2=num('t5-p2'), za=parseFloat($('t5-a').value), zb=parseFloat($('t5-pw').value), o1=$('t5-o1');
      if(p1>0&&p1<1&&p2>0&&p2<1&&p1!==p2){ var n=Math.ceil(Math.pow(za+zb,2)*(p1*(1-p1)+p2*(1-p2))/Math.pow(p1-p2,2)); o1.innerHTML='<div><b>'+n+'</b><span>patients per group</span></div><div><b>'+2*n+'</b><span>total</span></div>'; }
      else o1.innerHTML='<p>Enter two different rates between 0 and 1.</p>';
      var d=num('t5-d'), sd=num('t5-sd'), des=$('t5-des').value, o2=$('t5-o2');
      if(d!==0&&sd>0){ var k=Math.pow(za+zb,2)*sd*sd/(d*d); if(des==='p'){ var n2=Math.ceil(2*k); o2.innerHTML='<div><b>'+n2+'</b><span>per group (parallel)</span></div><div><b>'+2*n2+'</b><span>total</span></div>'; } else { o2.innerHTML='<div><b>'+Math.ceil(k)+'</b><span>patients in total (crossover)</span></div>'; } }
      else o2.innerHTML='<p>Enter a non-zero difference and a positive SD.</p>';
    }
    bindTool('t5', run);
  })();
'''

    c1 = chapter('alirocumab', 1, 'Phase II · Add-on to statin · Surrogate endpoint · mAb',
        'Alirocumab (SAR236553) · LDL-C as a fast, validated read-out',
        'McKenney JM, Koren MJ, Kereiakes DJ, et al. J Am Coll Cardiol 2012;59:2344–53 · NCT01288443' + S('10.1016/j.jacc.2012.03.007', 22463922),
        [('Patients', '183', 'LDL-C ≥ 100 mg/dL on atorvastatin'), ('Regimens', '5 + placebo', 'every 2 or 4 weeks'), ('Duration', '12 weeks', ''),
         ('LDL-C fall', '40–72%', 'every 2 weeks, dose-dependent'), ('Placebo', '−5%', 'at week 12')],
        schem('Alirocumab Phase II: six parallel arms', [
            [B('183 patients on stable atorvastatin 10, 20 or 40 mg')],
            [B('50 mg Q2W', c='a1'), B('100 mg Q2W', c='a1'), B('150 mg Q2W', c='a1'), B('200 mg Q4W', c='a3'), B('300 mg Q4W', c='a3'), B('Placebo Q2W', c='a2')],
            [B('Q4W arms alternate with placebo to keep blinding', c='note')],
            [B('Primary: % change in LDL-C at week 12', c='end')],
        ]),
        [('Design', 'Double-blind, parallel-group, placebo-controlled, 12 weeks'), ('Population', 'LDL-C ≥ 100 mg/dL on stable atorvastatin 10, 20 or 40 mg for ≥ 6 weeks'),
         ('Arms', 'Placebo Q2W; alirocumab 50, 100, 150 mg Q2W; 200 or 300 mg Q4W alternating with placebo'), ('Primary endpoint', '% change in LDL-C at week 12'),
         ('Result', 'LDL-C −40%, −64%, −72% (50, 100, 150 mg Q2W); −43%, −48% (200, 300 mg Q4W); placebo −5%')],
        bars('Alirocumab: LDL-C reduction at week 12', [
            ('Every 2 weeks', [('50 mg', 40, 1, None, ''), ('100 mg', 64, 1, None, ''), ('150 mg', 72, 1, None, '')]),
            ('Every 4 weeks', [('200 mg', 43, 3, None, ''), ('300 mg', 48, 3, None, '')]), ('Placebo', [('Placebo', 5, 2, None, '')])],
            legend=[('s1', 'Q2W'), ('s3', 'Q4W'), ('s2', 'Placebo')], note='Mean % reductions from the abstract.'),
        col('Generally well tolerated; one serious adverse event of leukocytoclastic vasculitis on alirocumab.'),
        [('Why a surrogate was enough.', 'LDL-C is an accepted surrogate for cardiovascular risk, so a 12-week change answered "does PCSK9 blockade add to a statin?" without outcomes.'),
         ('Why both intervals.', 'Testing Q2W and Q4W showed that dosing frequency, not only dose, drives the effect: 300 mg Q4W (48%) was less effective than 150 mg Q2W (72%).')],
        ('surrogate only.', 'LDL-C lowering does not prove fewer cardiovascular events; that needed an outcome trial.'),
        levers('the alirocumab Phase II', 'A PoC that doubled as dose-finding.', [
            ['Endpoint', 'LDL-C at 12 weeks', 'Clinical events', 'Fast and small; surrogate.'], ['Background', 'Stable atorvastatin', 'No statin', 'Tests the add-on use.'],
            ['Blinding of Q4W', 'Alternating placebo', 'Open interval', 'Keeps all arms masked.']]),
        proscons(['Clear dose and interval response.', 'Realistic background therapy.', 'Fast read-out.'], ['Surrogate endpoint.', 'Short (12 weeks).', 'About 30 per arm.']),
        ['McKenney JM, Koren MJ, Kereiakes DJ, et al. Safety and efficacy of a monoclonal antibody to PCSK9, SAR236553/REGN727, in patients with primary hypercholesterolemia receiving ongoing stable atorvastatin therapy. J Am Coll Cardiol 2012;59:2344–53. doi:10.1016/j.jacc.2012.03.007'])

    tl_w = gantt('Dupilumab asthma: background therapy withdrawn while on study drug (weeks)', [
        ('Study drug (dupilumab or placebo)', '300 mg SC weekly', 0, 12, 1, 'up to 12 weeks or exacerbation'),
        ('LABA', 'stopped at week 4', 0, 4, 2, 'stopped week 4'),
        ('Inhaled glucocorticoid', 'tapered weeks 6–9', 0, 9, 3, 'taper 6–9, then off')], 0, 13, [(0, '0'), (4, '4'), (6, '6'), (9, '9'), (12, '12')],
        note='From the methods in the abstract. Exacerbations were provoked by removing controllers while patients continued study drug.', label_w=240)
    c2 = chapter('dupi-asthma', 2, 'PoC · Enriched population · Controller-withdrawal design · mAb',
        'Dupilumab in eosinophilic asthma · Provoking events by withdrawing therapy',
        'Wenzel S, Ford L, Pearlman D, et al. N Engl J Med 2013;368:2455–66 · NCT01312961' + S('10.1056/NEJMoa1304048', 23688323),
        [('Patients', '104', '52 dupilumab, 52 placebo'), ('Enrichment', 'Eosinophils', '≥ 300/µL blood or ≥ 3% sputum'), ('Exacerbations', '6% vs 44%', 'dupilumab vs placebo'),
         ('Odds ratio', '0.08', '95% CI 0.02–0.28'), ('Reduction', '87%', 'P < 0.001')],
        schem('Dupilumab asthma PoC', [
            [B('Persistent moderate-to-severe asthma, high eosinophils, on medium/high-dose ICS + LABA')],
            [B('Dupilumab 300 mg SC weekly', 'n = 52', c='a1'), B('Placebo weekly', 'n = 52', c='a2')],
            [B('LABA stopped week 4; ICS tapered weeks 6–9', c='key')],
            [B('Primary: asthma exacerbation (to 12 weeks)', c='end')],
        ]),
        [('Population', 'Persistent moderate-to-severe asthma with eosinophils ≥ 300/µL or sputum ≥ 3%, on ICS + LABA'), ('Arms', 'Dupilumab 300 mg or placebo SC once weekly'),
         ('Withdrawal', 'LABA stopped at week 4; ICS tapered and stopped during weeks 6–9'), ('Duration', '12 weeks or until an exacerbation'), ('Primary endpoint', 'Occurrence of an asthma exacerbation'),
         ('Result', 'Exacerbations 3/52 (6%) vs 23/52 (44%); OR 0.08 (0.02–0.28); improved lung function and Th2 biomarkers')],
        bars('Asthma exacerbations during controller withdrawal', [(None, [('Dupilumab', 6, 1, None, '3 of 52'), ('Placebo', 44, 2, None, '23 of 52')])],
            note='87% reduction; odds ratio 0.08 (95% CI 0.02–0.28).'),
        col('Injection-site reactions, nasopharyngitis, nausea and headache were more frequent with dupilumab than placebo.'),
        [('Why withdraw controllers.', 'Exacerbations are rare on full treatment, so a small 12-week study would see few. Removing LABA and ICS made placebo patients lose control quickly (44%), creating events to prevent.'),
         ('Why enrich for eosinophils.', 'IL-4/IL-13 blockade targets type 2 inflammation; selecting high-eosinophil patients increases the chance of seeing an effect.')],
        ('artificial setting.', 'Patients do not normally stop controllers. The design proves the mechanism but not the effect on top of standard therapy, which needed later trials.'),
        levers('the dupilumab asthma PoC', 'Withdrawal plus enrichment gives a large, fast signal.', [
            ['Background therapy', 'Withdrawn during study', 'Maintained', 'Many events in 12 weeks.'], ['Population', 'High eosinophils', 'All-comers', 'Bigger effect.'],
            ['Endpoint', 'Any exacerbation', 'FEV1 only', 'Clinically meaningful event.']]), proscons(['Large effect in 104 patients.', 'Mechanism-driven enrichment.', 'Biomarkers support mechanism.'],
                 ['Artificial withdrawal setting.', 'Short.', 'Single dose.']),
        ['Wenzel S, Ford L, Pearlman D, et al. Dupilumab in persistent asthma with elevated eosinophil levels. N Engl J Med 2013;368:2455–66. doi:10.1056/NEJMoa1304048'], timeline=tl_w)

    tl_b = gantt('Dupilumab AD: four separate studies run as one programme (weeks of treatment)', [
        ('Monotherapy study 1', '4 weeks', 0, 4, 1, '4 weeks'), ('Monotherapy study 2', '4 weeks', 0, 4, 1, '4 weeks'),
        ('Monotherapy study 3', '12 weeks', 0, 12, 3, '12 weeks'), ('Combination with topical steroids', '4 weeks', 0, 4, 2, '4 weeks')], 0, 13, [(0, '0'), (4, '4'), (8, '8'), (12, '12')],
        note='Bars show treatment duration only, aligned at week 0 for comparison; the paper reports them as four trials (four ClinicalTrials.gov numbers), not as one study with parallel parts, and their calendar timing is not given in the abstract.', label_w=240)
    c3 = chapter('dupi-ad', 3, 'PoC · Second indication · Four studies · mAb',
        'Dupilumab in atopic dermatitis · Same mechanism, new disease',
        'Beck LA, Thaçi D, Hamilton JD, et al. N Engl J Med 2014;371:130–9 · NCT01259323, NCT01385657, NCT01639040, NCT01548404' + S('10.1056/NEJMoa1314768', 25006719),
        [('Studies', '4', 'two 4-week, one 12-week monotherapy; one combination'), ('EASI-50, 12 weeks', '85% vs 35%', 'dupilumab vs placebo'), ('IGA 0–1', '40% vs 7%', '12-week study'),
         ('Pruritus', '−55.7% vs −15.1%', '12-week study'), ('Combination EASI-50', '100% vs 50%', 'with topical steroids')],
        schem('Dupilumab AD programme', [
            [B('Adults with moderate-to-severe AD despite topical steroids and calcineurin inhibitors')],
            [B('4-week monotherapy (×2)', 'dose-ranging', c='a1'), B('12-week monotherapy', 'confirmatory PoC', c='a3'), B('4-week combination', '+ topical steroids', c='a2')],
            [B('EASI, IGA, pruritus, biomarkers, skin transcriptome', c='end')],
        ]),
        [('Design', 'Randomized, double-blind, placebo-controlled trials'), ('Population', 'Adults with moderate-to-severe AD despite topical glucocorticoids and calcineurin inhibitors'),
         ('Studies', 'Two 4-week monotherapy, one 12-week monotherapy, one 4-week combination with topical glucocorticoids'), ('Endpoints', 'EASI, IGA, pruritus, biomarkers, transcriptome'),
         ('Result (12-week)', 'EASI-50 85% vs 35%; IGA 0–1 40% vs 7%; pruritus −55.7% vs −15.1% (all P < 0.001)'), ('Result (combination)', 'EASI-50 100% vs 50% (P = 0.002), with less than half the topical steroid use')],
        bars('Dupilumab AD: 12-week monotherapy and combination results', [
            ('12-week monotherapy', [('EASI-50, dupilumab', 85, 1, None, ''), ('EASI-50, placebo', 35, 2, None, ''), ('IGA 0–1, dupilumab', 40, 1, None, ''), ('IGA 0–1, placebo', 7, 2, None, '')]),
            ('4-week combination', [('EASI-50, dupilumab + TCS', 100, 1, None, ''), ('EASI-50, placebo + TCS', 50, 2, None, '')])],
            legend=[('s1', 'Dupilumab'), ('s2', 'Placebo')]),
        col('Skin infections were more frequent with placebo; nasopharyngitis and headache were the most frequent adverse events with dupilumab. Side effects were not dose-limiting.'),
        [('Why four small studies.', 'Short 4-week studies gave a quick dose–response and mechanism read-out; the 12-week study checked the effect grew and held; the combination study tested real-world use with topical steroids.'),
         ('Why the transcriptome.', 'Showing that dupilumab reversed the AD skin gene signature tied the clinical change to the mechanism.')],
        ('not pooled.', 'The four studies differ in length and design; their results are reported separately and should not be combined as one estimate.'),
        levers('the dupilumab AD programme', 'Several small PoC studies instead of one.', [
            ['Number of studies', '4', '1', 'Several questions answered at once.'], ['Background', 'Monotherapy and with TCS', 'One setting', 'Covers both uses.'],
            ['Biomarkers', 'Serum + transcriptome', 'Clinical only', 'Mechanistic proof.']]),
        proscons(['Consistent effects across studies.', 'Mechanism shown in skin.', 'Combination use tested early.'], ['Small studies.', 'Short.', 'Separate designs complicate summary.']),
        ['Beck LA, Thaçi D, Hamilton JD, et al. Dupilumab treatment in adults with moderate-to-severe atopic dermatitis. N Engl J Med 2014;371:130–9. doi:10.1056/NEJMoa1314768'], timeline=tl_b)

    c4 = chapter('secukinumab-poc', 4, 'PoC · One mechanism, three diseases · mAb',
        'Secukinumab (AIN457) · Testing IL-17A across psoriasis, RA and uveitis',
        'Hueber W, Patel DD, Dryja T, et al. Sci Transl Med 2010;2:52ra72' + S('10.1126/scitranslmed.3001107', 20926833),
        [('Diseases', '3', 'psoriasis, RA, uveitis'), ('Patients', '104', '36 + 52 + 16'), ('Dose', '3–10 mg/kg', 'intravenous'),
         ('Response', 'Variable', 'clinically relevant in each'), ('AEs incl. infections', 'Similar', 'to placebo')],
        schem('Secukinumab PoC programme', [
            [B('IL-17A neutralizing antibody, IV 3–10 mg/kg')],
            [B('Plaque psoriasis', 'n = 36 · PASI', c='a1'), B('Rheumatoid arthritis', 'n = 52 · ACR20', c='a3'), B('Non-infectious uveitis', 'n = 16 · responders', c='a2')],
            [B('Placebo comparison where applicable', c='note')],
            [B('Readout: which disease responds best?', c='end')],
        ]),
        [('Drug', 'AIN457 (secukinumab), fully human anti-IL-17A antibody'), ('Populations', 'Chronic plaque psoriasis (36), rheumatoid arthritis (52), chronic non-infectious uveitis (16)'),
         ('Dose', '3–10 mg/kg intravenously'), ('Endpoints', 'PASI (psoriasis), ACR20 (RA), responder status by vision, inflammation or steroid dose (uveitis)'),
         ('Result', 'Clinically relevant responses of variable magnitude in all three; AE and infection rates similar to placebo')],
        bars('Secukinumab PoC: patients enrolled per disease', [(None, [('Plaque psoriasis', 36, 1, None, ''), ('Rheumatoid arthritis', 52, 3, None, ''), ('Uveitis', 16, 2, None, '')])],
            xmax=60, unit='', step=10, note='The abstract reports responses qualitatively ("variable magnitude"), so effect sizes are not plotted.'),
        col('Rates of adverse events, including infections, were similar with AIN457 and placebo.'),
        [('Why test three diseases.', 'IL-17A was implicated in several immune diseases in animals. Testing them together showed where the mechanism mattered most; psoriasis later became the lead indication.'),
         ('Why IV mg/kg dosing.', 'High, weight-based IV doses ensured full target coverage, so a negative result would mean the mechanism, not the dose, failed.')],
        ('small heterogeneous groups.', 'The authors note variable response may reflect small samples, different roles of IL-17A and different disease biology.'),
        levers('the secukinumab PoC', 'A mechanism-first, multi-disease screen.', [
            ['Diseases', 'Three', 'One', 'Finds the best indication.'], ['Dose', 'High IV', 'Planned SC dose', 'Maximizes target coverage.'], ['Endpoints', 'Disease-specific', 'Common endpoint', 'Not comparable across diseases.']]),
        proscons(['Efficient multi-indication screen.', 'Showed tolerability early.', 'Guided indication choice.'], ['Small groups.', 'Effects not comparable across diseases.', 'IV, not the eventual route.']),
        ['Hueber W, Patel DD, Dryja T, et al. Effects of AIN457, a fully human antibody to interleukin-17A, on psoriasis, rheumatoid arthritis, and uveitis. Sci Transl Med 2010;2:52ra72. doi:10.1126/scitranslmed.3001107'])

    c5 = chapter('ketamine', 5, 'PoC · Randomized double-blind crossover · Small molecule',
        'Ketamine in depression · A crossover for a fast-acting drug',
        'Berman RM, Cappiello A, Anand A, et al. Biol Psychiatry 2000;47:351–4' + S('10.1016/s0006-3223(99)00230-9', 10686270),
        [('Patients', '7', 'major depression, completed both days'), ('Dose', '0.5 mg/kg', 'IV ketamine vs saline'), ('HDRS change', '−14 vs 0', 'points within 72 h'),
         ('Design', 'Crossover', '2 test days'), ('First', 'Placebo-controlled', 'NMDA antagonist trial in depression')],
        schem('Ketamine PoC: each patient received both treatments', [
            [B('7 patients with major depression')],
            [B('Test day A', 'ketamine 0.5 mg/kg IV', c='a1'), B('Test day B', 'saline IV', c='a2')],
            [B('Order randomized, double-blind', c='note')],
            [B('25-item HDRS up to 72 h after each infusion', c='end')],
        ]),
        [('Design', 'Randomized, double-blind, placebo-controlled crossover, 2 test days'), ('Population', '7 patients with major depression who completed both days'),
         ('Treatments', 'Ketamine hydrochloride 0.5 mg/kg IV vs saline'), ('Endpoint', '25-item Hamilton Depression Rating Scale'), ('Result', 'HDRS fell 14 ± 10 points within 72 h after ketamine vs 0 ± 12 after saline')],
        bars('Ketamine: fall in HDRS within 72 hours', [(None, [('Ketamine 0.5 mg/kg', 14, 1, None, 'SD 10'), ('Saline', 0.2, 2, None, '0 (SD 12)')])],
            xmax=20, unit=' pts', step=5, note='Mean decreases; saline mean was 0 (bar drawn minimally for visibility).'),
        col('The abstract reports efficacy only; the transient dissociative effects of ketamine make blinding difficult, a known weakness of later ketamine trials.'),
        [('Why crossover worked.', 'Ketamine acts within hours and the infusion is short, so each patient could receive both treatments and act as their own control. That made seven patients enough.'),
         ('Why it mattered.', 'It was the first placebo-controlled test of an NMDA antagonist in depression and opened a new mechanism class.')],
        ('blinding and carry-over.', 'Ketamine\'s noticeable effects can reveal allocation; a crossover also assumes no carry-over of mood benefit between test days.'),
        levers('the ketamine crossover', 'Crossover suits fast, reversible effects.', [
            ['Design', 'Crossover', 'Parallel', 'Tiny sample; carry-over risk.'], ['Control', 'Saline', 'Active placebo (e.g. midazolam)', 'Easier to unblind.'], ['Follow-up', '72 h', 'Weeks', 'Captures rapid effect only.']]),
        proscons(['Very efficient.', 'Clear rapid signal.', 'Opened a new drug class.'], ['Seven patients.', 'Blinding hard.', 'Durability unknown.']),
        ['Berman RM, Cappiello A, Anand A, et al. Antidepressant effects of ketamine in depressed patients. Biol Psychiatry 2000;47:351–4. doi:10.1016/s0006-3223(99)00230-9'])

    c6 = chapter('prime', 6, 'PoC · Imaging biomarker · mAb · Neurology',
        'Aducanumab PRIME · An amyloid-PET signal',
        'Sevigny J, Chiao P, Bussière T, et al. Nature 2016;537:50–6' + S('10.1038/nature19323', 27582220),
        [('Population', 'Prodromal or mild AD', 'amyloid-positive'), ('Treatment', 'Monthly IV', 'for one year'), ('Amyloid', '↓ dose- and time-dependent', 'PET'),
         ('Clinical', 'Slowing', 'CDR-SB and MMSE (exploratory)'), ('Main safety', 'ARIA', 'amyloid-related imaging abnormalities')],
        schem('PRIME: imaging biomarker PoC', [
            [B('Patients with prodromal or mild Alzheimer\'s disease')],
            [B('Aducanumab, several doses, monthly IV', c='a1'), B('Placebo', c='a2')],
            [B('Amyloid PET over one year', c='key')],
            [B('Exploratory clinical scales: CDR-SB, MMSE', c='end')],
        ]),
        [('Drug', 'Aducanumab, human antibody selective for aggregated Aβ'), ('Population', 'Prodromal or mild AD'),
         ('Treatment', 'Monthly IV infusions for one year'), ('Primary readout', 'Brain Aβ by PET'),
         ('Result', 'Dose- and time-dependent Aβ reduction; slowing of decline on CDR-SB and MMSE'), ('Safety', 'Amyloid-related imaging abnormalities (ARIA)')],
        col('The abstract reports the amyloid and clinical effects qualitatively ("dose- and time-dependent"); numeric values are not given there and are not reproduced here.'),
        col('ARIA, seen on MRI as oedema or microhaemorrhage, was the main safety and tolerability finding.'),
        [('Why an imaging biomarker.', 'Clinical decline in early AD is slow; amyloid PET shows target engagement within months in a small study.'),
         ('The lesson from later events.', 'The biomarker effect was clear, but whether it translates into meaningful clinical benefit remained contested through the Phase 3 programme (Vol. 14).')],
        ('surrogate risk.', 'A strong biomarker signal in a small study does not guarantee clinical benefit; clinical outcomes in PRIME were exploratory.'),
        levers('PRIME', 'Biomarker-driven PoC in a slow disease.', [
            ['Endpoint', 'Amyloid PET', 'Clinical scale', 'Fast, objective; surrogate.'], ['Population', 'Amyloid-positive early AD', 'Clinical diagnosis only', 'Ensures target present.'], ['Clinical scales', 'Exploratory', 'Primary', 'Underpowered for benefit.']]),
        proscons(['Clear target engagement.', 'Dose–response on imaging.', 'Enriched by PET.'], ['Clinical effect exploratory.', 'ARIA risk.', 'Biomarker may not predict benefit.']),
        ['Sevigny J, Chiao P, Bussière T, et al. The antibody aducanumab reduces Aβ plaques in Alzheimer\'s disease. Nature 2016;537:50–6. doi:10.1038/nature19323'])

    foc = QA_CSS + infocus('infocus', 'Proof of concept', 'Proof of concept: maximizing signal, minimizing patients',
        'A <b>proof-of-concept study</b> asks whether engaging the target produces a meaningful signal in patients, to support a go/no-go decision. Designs that concentrate the signal (enrichment, withdrawal, crossover, biomarkers) let small studies answer that question.',
        ('Signal-boosting tools', ['', 'How it works', 'Example', 'Risk'],
         [['Enrichment', 'Select likely responders', 'Eosinophilic asthma', 'Limits generalizability'], ['Withdrawal', 'Remove background therapy to provoke events', 'Dupilumab asthma', 'Artificial setting'],
          ['Crossover', 'Each patient own control', 'Ketamine', 'Carry-over, unblinding'], ['Multi-disease', 'One mechanism, several diseases', 'Secukinumab', 'Small groups'],
          ['Surrogate/biomarker', 'Fast objective readout', 'Alirocumab LDL-C; PRIME amyloid', 'May not predict outcomes']]),
        ('Designing a PoC', [('Decision rule.', 'Define go, stop and grey zone in advance.'), ('Population.', 'Enrich for mechanism.'), ('Endpoint.', 'Fast, sensitive, validated if possible.'),
            ('Design.', 'Crossover for fast effects; withdrawal for rare events.'), ('Next step.', 'Collect PK/biomarkers for dose-ranging.')]),
        ('Worked example (calculator defaults)', ['44% vs 15% event rates, α 0.05, 80% power → 35 per group.', 'Δ 10, SD 10 → 16 per group in parallel, or 8 patients in a crossover.']),
        [('Alirocumab', 'LDL-C −40% to −72% in 12 weeks.'), ('Dupilumab asthma', 'Exacerbations 6% vs 44% after controller withdrawal.'), ('Dupilumab AD', 'EASI-50 85% vs 35% at 12 weeks.'),
         ('Secukinumab', 'Signals in psoriasis, RA and uveitis.'), ('Ketamine', 'HDRS −14 vs 0 in 7 patients.'), ('Aducanumab', 'Dose-dependent amyloid reduction.')],
        ['Small, fast, cheap', 'Clear go/no-go', 'Mechanistic insight'], ['Wide uncertainty', 'Surrogates may mislead', 'Enriched settings may not generalize'],
        [('Purpose.', 'Go/no-go on the mechanism.'), ('Tools.', 'Enrichment, withdrawal, crossover, biomarkers.'), ('Size.', 'Tens of patients per group.'), ('Caution.', 'Do not over-read.'), ('Next.', 'Dose-ranging (Vol. 6).')],
        [('Why did the dupilumab asthma study withdraw LABA and ICS?', 'To provoke exacerbations quickly so a 12-week study of 104 patients would have enough events.'),
         ('Why could seven patients show a ketamine effect?', 'Crossover design: each patient was their own control and the effect was large and fast.'),
         ('What does the alirocumab study show about dosing frequency?', '150 mg every 2 weeks lowered LDL-C 72%, more than 300 mg every 4 weeks (48%).'),
         ('Why test secukinumab in three diseases?', 'To find where IL-17A blockade works best.'),
         ('What is the risk of a biomarker PoC like PRIME?', 'The biomarker may change without meaningful clinical benefit.')],
        ['McKenney JM, et al. J Am Coll Cardiol 2012;59:2344–53.', 'Wenzel S, et al. N Engl J Med 2013;368:2455–66.', 'Berman RM, et al. Biol Psychiatry 2000;47:351–4.'])

    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Six ways to get a signal from few patients</h2><div style="margin-top:16px"></div>'
    comp += table(['', 'Alirocumab', 'Dupilumab asthma', 'Dupilumab AD', 'Secukinumab', 'Ketamine', 'PRIME'], [
        ['Tool', 'Surrogate', 'Enrichment + withdrawal', 'Several short studies', 'Multi-disease', 'Crossover', 'Imaging biomarker'],
        ['n', '183', '104', '4 studies', '104', '7', 'Not in abstract'], ['Duration', '12 wk', '≤ 12 wk', '4–12 wk', 'Short', '72 h', '1 year'],
        ['Main result', 'LDL-C −72% (150 mg Q2W)', '6% vs 44%', 'EASI-50 85% vs 35%', 'Variable responses', 'HDRS −14 vs 0', 'Aβ ↓ dose-dependent'],
        ['Drug type', 'mAb', 'mAb', 'mAb', 'mAb', 'Small molecule', 'mAb']])
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'Alirocumab', 'Dupi asthma', 'Dupi AD', 'Secukinumab', 'Ketamine', 'PRIME'], [
        ['Design (parallel)', 'Parallel', 'Parallel', '!Four studies', '!Three diseases', '!Crossover', 'Parallel'],
        ['Background therapy (kept)', 'Kept', '!Withdrawn', '!Mono and combo', 'Kept', 'Kept', 'Kept'],
        ['Endpoint (clinical)', '!Surrogate', 'Clinical events', 'Clinical scale', 'Disease-specific', 'Clinical scale', '!Imaging']])
    comp += '<h3>Choosing a PoC design · a short guide</h3>' + steplist([('Validated surrogate exists?', 'Use it (Chapter 1).'), ('Events rare on standard care?', 'Withdrawal plus enrichment (Chapter 2).'),
        ('Several possible indications?', 'Multi-disease screen (Chapter 4).'), ('Fast, reversible effect?', 'Crossover (Chapter 5).'), ('Slow disease with imageable target?', 'Imaging biomarker, interpreted cautiously (Chapter 6).')]) + '</section>\n'

    body = primer + '</section>\n' + foc + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c1 + c2 + c3 + c4 + c5 + c6 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'PoC tools and sample size'), ('calculator', 'TOOL', 'Calculator', 'PoC sample size'), ('infocus', 'IN FOCUS', 'Proof of concept', 'Signal-boosting designs'),
           ('alirocumab', 'CHAPTER 1', 'Alirocumab', 'Surrogate endpoint'), ('dupi-asthma', 'CHAPTER 2', 'Dupilumab asthma', 'Withdrawal design'), ('dupi-ad', 'CHAPTER 3', 'Dupilumab AD', 'Second indication'),
           ('secukinumab-poc', 'CHAPTER 4', 'Secukinumab', 'Three diseases'), ('ketamine', 'CHAPTER 5', 'Ketamine', 'Crossover'), ('prime', 'CHAPTER 6', 'Aducanumab PRIME', 'Imaging biomarker'),
           ('compare', 'PART THREE', 'Across the volume', 'Variability and a guide')]
    return page(5, 'Proof of concept', 'VOLUME 5 OF 16 · PHASE IIa', 'Proof of Concept: Phase IIa',
                'Six proof-of-concept studies that each used a different trick to get a clear answer from few patients: a surrogate, controller withdrawal, several short studies, a multi-disease screen, a crossover and an imaging biomarker.',
                [('s1', 'Drug / dose'), ('s3', 'Alternative regimen'), ('s2', 'Placebo / control')], toc, body, tool_js, ready)
