import sys; sys.path.insert(0, './lib'); sys.path.insert(0, './vols')
from tmd_no import *
from infocus import infocus, QA_CSS

def build(ready):
    S = lambda doi, pmid: f' · doi:{doi} · PMID {pmid}'
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>Rare-disease trials: small numbers, big decisions</h2>\n  <div style="margin-top:16px"></div>' + col(
        'In rare diseases the population is small, natural history is often poorly described, and there may be no approved therapy. Designs adapt: <b>sham controls</b> for invasive procedures, <b>single-arm trials against natural-history cohorts</b>, <b>hierarchical composite endpoints</b> that use every event, <b>biomarker endpoints</b> leading to conditional or accelerated approval, and, at the extreme, <b>N-of-1</b> treatment.',
        'Regulators allow flexibility but not a lower standard of evidence: FDA can approve on one adequate and well-controlled trial plus confirmatory evidence, and both FDA (accelerated approval) and EMA (conditional marketing authorisation) can approve on surrogate or less complete data with obligations to confirm benefit.',
        'This volume shows six patterns: <b>sham-controlled with interim stop</b> (ENDEAR), <b>single-arm vs natural history</b> (STR1VE), <b>hierarchical mortality-then-hospitalization endpoint</b> (ATTR-ACT), <b>biomarker endpoint and conditional approval</b> (APPROACH), <b>accelerated approval on a surrogate</b> (eteplirsen) and an <b>N-of-1 customized drug</b> (milasen).')
    primer += schem('Design choices when patients are few', [
        [B('Rare, serious disease')],
        [B('Randomized vs sham or placebo', 'if feasible', c='a1'), B('Single arm vs natural history', 'if control unethical/infeasible', c='a3'), B('N-of-1', 'mutation-specific', c='a3')],
        [B('Endpoint: clinical milestone, survival, biomarker or hierarchical composite', c='key')],
        [B('Approval: full, accelerated or conditional', c='end')],
    ])
    primer += '<h3>The arithmetic: small single-arm results</h3>' + col(
        'With small n, report the response proportion with a confidence interval and, when comparing with a natural-history rate p₀, the exact binomial probability of seeing at least x responders if the true rate were p₀.',
        'STR1VE: 13 of 22 infants sat independently (59%) vs 0 of 23 untreated in the natural-history cohort. Even if the true untreated rate were 5%, P(≥ 13 of 22) is about 4 × 10⁻¹². The <b>rule of three</b>: if 0 of n have an event, the 95% upper limit is about 3/n (0/23 → ≤ 13%).')
    primer += '''
  <form class="calc tool" id="t12" onsubmit="return false" aria-label="Small single-arm trial">
    <p class="cgroup">Single-arm result vs a natural-history rate</p>
    <div><label for="t12-x">Responders x</label><input id="t12-x" type="number" min="0" step="1" value="13"></div>
    <div><label for="t12-n">Treated n</label><input id="t12-n" type="number" min="1" max="1000" step="1" value="22"></div>
    <div><label for="t12-p0">Natural-history rate p₀ (%)</label><input id="t12-p0" type="number" min="0.01" max="99" step="0.1" value="5"></div>
    <div class="out full" id="t12-o" aria-live="polite"></div>
  </form>
  <p class="fnote">95% Wilson score interval for x/n. Exact one-sided binomial P(X ≥ x | n, p₀). Rule of three: 0/n events → 95% upper limit ≈ 3/n. The 5% rate is illustrative; STR1VE’s untreated cohort had 0/23 sitting.</p>'''
    primer += '<h3>Planning a rare-disease trial, step by step</h3>' + steplist([
        ('Know the natural history.', 'Registries and natural-history studies set p₀ and endpoint timing.'),
        ('Prefer randomization if feasible.', 'Sham or placebo; unequal allocation (2:1) improves acceptability.'),
        ('Choose endpoints that capture the disease.', 'Milestones, survival, hierarchical composites, validated biomarkers.'),
        ('Use every event.', 'Hierarchical (win-ratio-type) methods, repeated measures.'),
        ('Plan interim looks.', 'Early answers matter when the disease is fatal.'),
        ('Agree the pathway.', 'Full, accelerated or conditional approval and confirmatory obligations.'),
    ])
    tool_js = r'''
  (function(){ if(!$('t12')) return;
    function lchoose(n,k){ var s=0; for(var i=1;i<=k;i++) s+=Math.log(n-k+i)-Math.log(i); return s; }
    function run(){
      var x=Math.round(num('t12-x')), n=Math.round(num('t12-n')), p0=num('t12-p0')/100, o=$('t12-o');
      if(!(n>=1&&x>=0&&x<=n&&p0>0&&p0<1)){ o.innerHTML='<p>Need 0 ≤ x ≤ n and 0 &lt; p₀ &lt; 100.</p>'; return; }
      var p=x/n, z=1.96, d=1+z*z/n, c=(p+z*z/(2*n))/d, h=z*Math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d;
      var tail=0; for(var k=x;k<=n;k++) tail+=Math.exp(lchoose(n,k)+k*Math.log(p0)+(n-k)*Math.log(1-p0));
      o.innerHTML='<div><b>'+f(100*p,0)+'%</b><span>observed ('+x+'/'+n+'), 95% CI '+f(100*Math.max(0,c-h),0)+'–'+f(100*Math.min(1,c+h),0)+'%</span></div><div><b>'+(tail<0.0001?tail.toExponential(1):f(tail,4))+'</b><span>P(≥ '+x+' responders) if true rate '+(p0*100)+'%</span></div><div><b>'+f(300/n,1)+'%</b><span>rule-of-three upper limit if 0/'+n+'</span></div>';
    }
    bindTool('t12', run);
  })();
'''

    tl_end = gantt('ENDEAR: how the trial ended (analysis stages)', [
        ('Interim analysis', '78 infants evaluable', 0, 1, 1, '41% vs 0% milestone response'),
        ('Decision', 'efficacy shown', 1, 1, 2, 'early termination'),
        ('Final analysis', '110 infants', 1, 2, 3, 'hierarchical testing')],
        0, 3.2, [(0, ''), (1, 'interim'), (2, 'final')],
        note='The abstract gives no calendar dates. Only the first primary end point (motor milestones) was tested at the interim; event-free survival and secondary end points were tested hierarchically at the final analysis.', label_w=200)
    c1 = chapter('endear', 1, 'Randomized sham-controlled · Interim stop · Intrathecal ASO · Infants',
        'ENDEAR · Nusinersen against a sham procedure',
        'Finkel RS, Mercuri E, Darras BT, et al. N Engl J Med 2017;377:1723–32 · NCT02193074' + S('10.1056/NEJMoa1702752', 29091570),
        [('Interim', '21/51 vs 0/27', 'motor milestone response'), ('Final', '37/73 vs 0/37', '51% vs 0%'), ('Event-free survival', 'HR 0.53', 'p = 0.005'),
         ('Overall survival', 'HR 0.37', 'p = 0.004'), ('AEs', 'Similar', 'incidence and severity')],
        schem('ENDEAR', [
            [B('Infants with SMA (infantile onset)')],
            [B('Nusinersen intrathecal', c='a1'), B('Sham procedure', c='a2')],
            [B('Double-blind; sham keeps families and assessors unaware', c='note')],
            [B('Primary: motor-milestone response (HINE) and event-free survival', c='end')],
        ]),
        [('Design', 'Randomized, double-blind, sham-controlled Phase 3'), ('Primary', 'Motor-milestone response; event-free survival (death or permanent ventilation)'),
         ('Interim', 'Only the first primary end point tested; 41% vs 0% (p &lt; 0.001) → early termination'), ('Final', '51% vs 0%; EFS HR 0.53 (p = 0.005); OS HR 0.37 (p = 0.004)'),
         ('Subgroups', 'Shorter disease duration at screening → more benefit')],
        bars('ENDEAR: motor-milestone responders', [('Interim', [('Nusinersen', 41, 1, None, '21/51'), ('Sham', 0, 2, None, '0/27')]), ('Final', [('Nusinersen', 51, 1, None, '37/73'), ('Sham', 0, 2, None, '0/37')])], xmax=60, step=10),
        col('Incidence and severity of adverse events were similar in the two groups.'),
        [('Why a sham.', 'Intrathecal injection is invasive; a sham procedure preserves blinding of families and assessors without giving controls the drug.'),
         ('Why 2:1.', 'Allocation of about 2:1 (73 vs 37 in the final analysis) increases the chance of active treatment, important to families in a fatal disease.')],
        ('stopped early.', 'An early stop on the first primary end point limits long-term comparative data.'),
        levers('ENDEAR', 'Sham-controlled rare-disease trial.', [['Control', 'Sham', 'Untreated', 'Blinding.'], ['Allocation', '2:1', '1:1', 'Acceptability.'], ['Interim', 'Milestone only', 'All end points', 'Early answer with α control.']]),
        proscons(['Randomized, blinded.', 'Survival benefit.', 'Early decision.'], ['Sham ethics debated.', 'Early stop.', 'Infantile onset only.']),
        ['Finkel RS, Mercuri E, Darras BT, et al. Nusinersen versus sham control in infantile-onset spinal muscular atrophy. N Engl J Med 2017;377:1723–32. doi:10.1056/NEJMoa1702752'], timeline=tl_end)

    c2 = chapter('str1ve', 2, 'Single-arm · Natural-history comparator · One-time gene therapy',
        'STR1VE · Onasemnogene abeparvovec against natural history',
        'Day JW, Finkel RS, Chiriboga CA, et al. Lancet Neurol 2021;20:284–93 · NCT03306277' + S('10.1016/S1474-4422(21)00001-6', 33743238),
        [('Treated', '22', '24 Oct 2017 – 12 Nov 2019'), ('Sitting ≥ 30 s', '13/22 (59%)', 'vs 0/23 natural history'), ('Survival, 14 mo', '20 (91%)', 'vs 6 (26%)'),
         ('Dose', '1.1 × 10¹⁴ vg/kg', 'single IV infusion'), ('Related SAEs', '3', '2 transaminases, 1 hydrocephalus')],
        schem('STR1VE: one arm, external comparator', [
            [B('SMA type 1, < 6 months, biallelic SMN1, 1–2 SMN2 copies; 12 US sites')],
            [B('Onasemnogene abeparvovec once', c='a1'), B('PNCR natural-history cohort (n = 23)', 'external, untreated', c='a3')],
            [B('Coprimary: independent sitting ≥ 30 s at 18 months; survival without permanent ventilation at 14 months', c='end')],
        ]),
        [('Design', 'Open-label, single-arm, single-dose, multicentre Phase 3'), ('Comparator', 'Untreated infants ≤ 6 months with SMA type 1 (two SMN2 copies) from the PNCR dataset'),
         ('Follow-up', 'Weekly from day 7 for 4 weeks, then monthly to 18 months of age'), ('Result', 'Sitting 13/22 (59%, 97.5% CI 36–100) vs 0/23; survival 20 (91%) vs 6 (26%)'),
         ('Safety', 'All had ≥ 1 AE (pyrexia most common); 3 related SAEs')],
        bars('STR1VE vs natural history', [('Sitting ≥ 30 s, 18 mo', [('Treated', 59, 1, None, '13/22'), ('Natural history', 0, 3, None, '0/23')]), ('Survival w/o permanent ventilation, 14 mo', [('Treated', 91, 1, None, '20/22'), ('Natural history', 26, 3, None, '6/23')])], step=20),
        col('Most frequent SAEs: bronchiolitis, pneumonia, respiratory distress, RSV bronchiolitis. Related or possibly related: elevated aminotransferases (2), hydrocephalus (1).'),
        [('When single-arm is acceptable.', 'When the untreated course is uniform and severe (0 of 23 untreated sat), a large effect cannot plausibly be explained by bias.'),
         ('Why match the comparator.', 'The natural-history cohort was restricted to the same genotype (two SMN2 copies) and age, reducing confounding.')],
        ('external control bias.', 'Differences in era, supportive care and assessment can bias comparisons with external cohorts.'),
        levers('STR1VE', 'Single-arm with external control.', [['Control', 'Natural history', 'Randomized', 'Feasible, ethical.'], ['Treatment', 'One-time', 'Chronic', 'Long follow-up needed.'], ['Endpoint', 'Milestone never seen untreated', 'Scale change', 'Unambiguous.']]),
        proscons(['Large, unambiguous effect.', 'Matched comparator.', 'One-time therapy.'], ['No concurrent control.', 'Small n.', 'Hepatic safety.']),
        ['Day JW, Finkel RS, Chiriboga CA, et al. Onasemnogene abeparvovec gene therapy for symptomatic infantile-onset spinal muscular atrophy in patients with two copies of SMN2 (STR1VE). Lancet Neurol 2021;20:284–93. doi:10.1016/S1474-4422(21)00001-6'])

    c3 = chapter('attr-act', 3, 'Hierarchical composite (Finkelstein–Schoenfeld) · Pooled doses · 30 months',
        'ATTR-ACT · Death first, then hospitalizations',
        'Maurer MS, Schwartz JH, Gundapaneni B, et al. N Engl J Med 2018;379:1007–16 · NCT01994889' + S('10.1056/NEJMoa1805689', 30145929),
        [('Randomized', '441', '2:1:2 (80 mg, 20 mg, placebo)'), ('Death', '29.5% vs 42.9%', 'HR 0.70 (0.51–0.96)'), ('CV hospitalization', 'RR 0.68', '0.48 vs 0.70 per year'),
         ('Primary', 'p &lt; 0.001', 'hierarchical'), ('Duration', '30 months', '')],
        schem('ATTR-ACT', [
            [B('Transthyretin amyloid cardiomyopathy')],
            [B('Tafamidis 80 mg', c='a1'), B('Tafamidis 20 mg', c='a1'), B('Placebo', c='a2')],
            [B('Primary analysis pools tafamidis doses (n = 264) vs placebo (n = 177)', c='key')],
            [B('Hierarchical: all-cause mortality, then CV hospitalization frequency (Finkelstein–Schoenfeld)', c='end')],
        ]),
        [('Design', 'Multicentre, international, double-blind, placebo-controlled Phase 3; 2:1:2'), ('Primary method', 'Finkelstein–Schoenfeld: pairs of patients compared first on death, then on hospitalization frequency'),
         ('Result', 'Mortality 78/264 vs 76/177 (HR 0.70); CV hospitalization RR 0.68 (0.56–0.81)'), ('Key secondary', 'Less decline in 6-minute walk distance and KCCQ-OS (both p &lt; 0.001)'), ('Safety', 'Adverse events similar')],
        forest('ATTR-ACT: tafamidis (pooled) vs placebo', [('All-cause mortality', '29.5% vs 42.9%', 0.70, 0.51, 0.96, 1), ('CV-related hospitalization', '0.48 vs 0.70 /yr', 0.68, 0.56, 0.81, 1)], left='Favours tafamidis', right='Favours placebo', lo=0.4, hi=1.2, ticks=[0.4, 0.6, 0.8, 1.0]),
        col('Incidence and types of adverse events were similar in the two groups.'),
        [('Why a hierarchical composite.', 'Death matters more than hospitalization; comparing every pair of patients first on death and only then on hospitalization uses all information while respecting clinical priority.'),
         ('Why pool doses.', 'With limited patients, pooling maximized power; dose-specific conclusions are secondary.')],
        ('interpretation.', 'A significant hierarchical result needs its components (shown here) to understand what drove it.'),
        levers('ATTR-ACT', 'Hierarchical endpoint in a rare cardiomyopathy.', [['Endpoint', 'Hierarchical', 'Time to first event', 'Uses repeat events, ranks death first.'], ['Doses', 'Two, pooled', 'One', 'Power + dose info.'], ['Duration', '30 months', 'Shorter', 'Mortality signal.']]),
        proscons(['Mortality benefit.', 'Uses all events.', 'Function and QoL support.'], ['Complex statistic.', 'Pooled doses.', 'Long trial.']),
        ['Maurer MS, Schwartz JH, Gundapaneni B, et al. Tafamidis treatment for patients with transthyretin amyloid cardiomyopathy. N Engl J Med 2018;379:1007–16. doi:10.1056/NEJMoa1805689'])

    c4 = chapter('approach', 4, 'Biomarker primary endpoint · Ultra-rare · Conditional approval (EU)',
        'APPROACH · Triglycerides as the endpoint in familial chylomicronaemia',
        'Witztum JL, Gaudet D, Freedman SD, et al. N Engl J Med 2019;381:531–42 · NCT02211209' + S('10.1056/NEJMoa1715944', 31390500),
        [('Randomized', '66', '1:1'), ('Triglycerides, 3 mo', '−77% vs +18%', ''), ('TG < 750 mg/dL', '77% vs 10%', ''),
         ('Platelets < 100k', '15/33', 'vs 0 placebo'), ('EU approval', '3 May 2019', 'conditional')],
        schem('APPROACH', [
            [B('Familial chylomicronaemia syndrome')],
            [B('Volanesorsen', c='a1'), B('Placebo', c='a2')],
            [B('52 weeks, double-blind', c='note')],
            [B('Primary: % change in fasting triglycerides at 3 months', c='end')],
        ]),
        [('Design', 'Phase 3, double-blind, randomized, 52 weeks; 1:1'), ('Primary', 'Fasting triglycerides, baseline to 3 months'),
         ('Result', 'TG −77% (−1712 mg/dL) vs +18%; apoC-III −84% vs +6.1%'), ('Safety', 'Injection-site reactions 20/33; platelets < 100,000/µL in 15/33 (2 below 25,000)'),
         ('Regulatory', 'EU conditional marketing authorisation, 3 May 2019; platelet monitoring and dose adjustment in the label')],
        bars('APPROACH at 3 months', [('Triglyceride change', [('Volanesorsen', 77, 1, None, '−77%'), ('Placebo', 18, 2, None, '+18%')]), ('TG < 750 mg/dL', [('Volanesorsen', 77, 1, None, ''), ('Placebo', 10, 2, None, '')])], step=20,
            note='First pair shows the magnitude of change: decrease with volanesorsen, increase with placebo.'),
        col('No platelet count below 50,000/µL after enhanced platelet monitoring began.'),
        [('Why a biomarker endpoint.', 'Pancreatitis is the outcome that matters, but too infrequent to measure in 66 patients; triglyceride reduction is the mechanistically linked endpoint.'),
         ('Why conditional approval.', 'EMA granted conditional authorisation with obligations to gather more data (registry on monitoring and dose adjustment).')],
        ('safety signal in a small trial.', 'Thrombocytopenia required a monitoring programme; small trials can find, but not fully characterize, such risks.'),
        levers('APPROACH', 'Biomarker endpoint in an ultra-rare disease.', [['Endpoint', 'Triglycerides', 'Pancreatitis', 'Feasible.'], ['Size', '66', 'Larger', 'All that exist.'], ['Approval', 'Conditional', 'Full', 'Obligations.']]),
        proscons(['Large biomarker effect.', 'Randomized.', 'Ultra-rare feasibility.'], ['Surrogate endpoint.', 'Thrombocytopenia.', 'Small.']),
        ['Witztum JL, Gaudet D, Freedman SD, et al. Volanesorsen and triglyceride levels in familial chylomicronemia syndrome. N Engl J Med 2019;381:531–42. doi:10.1056/NEJMoa1715944', 'EMA. Waylivra EPAR: conditional marketing authorisation 3 May 2019.'])

    tl_ete = gantt('Eteplirsen: the regulatory path in 2016', [
        ('Advisory committee', 'April 2016', 2016.3, 2016.3, 2, 'voted against'),
        ('FDA accelerated approval', '19 Sep 2016', 2016.72, 2016.72, 1, 'dystrophin surrogate'),
        ('Confirmatory trial required', 'post-approval', 2016.72, 2017.4, 3, 'motor function')],
        2016, 2017.6, [(2016, 'Jan 2016'), (2016.5, 'Jul 2016'), (2017, 'Jan 2017'), (2017.5, 'Jul 2017')],
        note='From the FDA news release (19 Sep 2016) and contemporaneous reports. The confirmatory bar indicates an obligation, not a dated study period.', label_w=220)
    c5 = chapter('eteplirsen', 5, 'Accelerated approval · Surrogate endpoint (dystrophin) · Regulatory case',
        'Eteplirsen · Approval on a surrogate in a rare disease',
        'FDA news release, 19 September 2016: accelerated approval of Exondys 51 (eteplirsen)',
        [('Approval', '19 Sep 2016', 'accelerated'), ('Basis', 'Dystrophin', 'increase in skeletal muscle'), ('Population', '~13%', 'of DMD, exon 51 amenable'),
         ('Advisory committee', 'Against', 'April 2016'), ('Obligation', 'Confirmatory trial', 'motor function')],
        schem('Accelerated approval logic', [
            [B('Serious disease, unmet need')],
            [B('Surrogate reasonably likely to predict benefit', 'dystrophin production', c='key')],
            [B('Accelerated approval', c='a1')],
            [B('Confirmatory trial of clinical benefit', c='a3')],
            [B('Convert to full approval, or withdraw', c='end')],
        ]),
        [('Pathway', 'FDA accelerated approval (serious condition, surrogate reasonably likely to predict clinical benefit)'), ('Evidence', 'Increase in dystrophin in skeletal muscle observed in some treated patients'),
         ('Indication', 'DMD with a confirmed mutation amenable to exon 51 skipping (about 13% of patients)'), ('Controversy', 'An FDA advisory committee voted against approval in April 2016'), ('Obligation', 'Sponsor required to conduct a confirmatory trial of clinical benefit')],
        bars('What the surrogate decision rested on', [(None, [('Patients amenable to exon 51 skipping', 13, 1, None, '% of DMD (FDA)')])], xmax=100, step=20),
        col('The FDA stated that clinical benefit, including improved motor function, had not been established at approval.'),
        [('The trade-off.', 'Earlier access for a fatal childhood disease versus uncertainty about whether a modest surrogate change produces benefit.'),
         ('Lesson for design.', 'Plan the confirmatory trial before approval so the obligation can be met promptly.')],
        ('surrogate uncertainty.', 'Accelerated approval depends on a surrogate whose link to clinical benefit is not yet proven.'),
        levers('the eteplirsen decision', 'Regulatory flexibility in rare disease.', [['Endpoint', 'Dystrophin', 'Motor function', 'Faster, less certain.'], ['Pathway', 'Accelerated', 'Traditional', 'Earlier access.'], ['Obligation', 'Confirmatory trial', 'None', 'Verifies benefit.']]),
        proscons(['Earlier access.', 'Mechanistic evidence.', 'Confirmatory obligation.'], ['Clinical benefit unproven at approval.', 'Advisory committee disagreed.', 'Small datasets.']),
        ['FDA. FDA grants accelerated approval to first drug for Duchenne muscular dystrophy. News release, 19 September 2016.'], timeline=tl_ete)

    tl_mil = gantt('Milasen: from first contact to treatment within a year (sequence)', [
        ('Whole-genome sequencing', 'SVA insertion found', 0, 1, 3, 'diagnosis'),
        ('ASO design and cell testing', 'patient fibroblasts', 1, 2, 3, 'TY777 = milasen'),
        ('Rat toxicology', 'intrathecal, 3 doses', 2, 2.5, 2, 'hindlimb weakness at high doses'),
        ('Expanded-access IND', 'FDA-authorized', 2.4, 2.5, 'n', 'IND'),
        ('Clinical dosing', '3.5 → 42 mg, then ~3-monthly', 2.5, 4, 1, 'within 1 year of first contact')],
        0, 4.3, [(0, 'first contact'), (2.5, 'dosing starts'), (4, 'follow-up')],
        note='Relative sequence from the paper; clinical dosing began 1 month after the animal toxicology studies started, and treatment began within 1 year of first contact with the patient. The x-axis is ordinal, not to scale.', label_w=230)
    c6 = chapter('milasen', 6, 'N-of-1 · Expanded access · Patient-customized ASO',
        'Milasen · A drug designed for one child',
        'Kim J, Hu C, Moufawad El Achkar C, et al. N Engl J Med 2019;381:1644–52' + S('10.1056/NEJMoa1813279', 31597037),
        [('Patients', '1', 'CLN7 Batten disease'), ('Time to treatment', '< 1 year', 'from first contact'), ('Dose', '3.5 → 42 mg', 'intrathecal'),
         ('Seizures (EEG)', '−63%', '31.5 → 11.7/day'), ('SAEs', 'None', 'first year')],
        schem('An N-of-1 development path', [
            [B('Genome sequencing finds a private splicing mutation')],
            [B('Design ASOs; test in patient cells', c='a3')],
            [B('Toxicology in rats; manufacture 18 g', c='a3')],
            [B('FDA expanded-access IND', c='key')],
            [B('Intrathecal dosing; within-patient comparison to pre-treatment trajectory', c='end')],
        ]),
        [('Design', 'N-of-1 investigational treatment under an FDA-authorized expanded-access protocol'), ('Rationale', 'Same chemistry as nusinersen; target a cryptic splice site created by an SVA retrotransposon'),
         ('Dosing', 'Escalation about every 2 weeks from 3.5 to 42 mg, two loading doses, then about every 3 months'), ('Outcomes', 'Seizure count −63%, duration −52%, time in seizure −85% (EEG); Vineland subscores stabilized'),
         ('Safety', 'No serious adverse events in the first year; continued brain volume loss on MRI')],
        bars('Milasen: EEG seizure measures (mean of first 2 vs next 3 recordings)', [(None, [('Seizures per day', 63, 1, None, '31.5 → 11.7'), ('Seizure duration', 52, 1, None, '108 → 52 s'), ('Time in seizure', 85, 1, None, '3.9% → 0.6%')])], step=20, note='Bars show % reduction.'),
        col('No serious adverse events; no changes to antiepileptic therapy and stable topiramate levels.'),
        [('What N-of-1 can show.', 'Comparison with the patient’s own prior trajectory (worsening before, stabilization after) and objective measures (EEG) strengthen inference.'),
         ('What it cannot.', 'It cannot separate drug effect from natural fluctuation with certainty, and the drug suits only this mutation.')],
        ('not generalizable.', 'The authors stress substantial risks and that the approach suits only exceptionally serious situations and a minority of mutations.'),
        levers('milasen', 'Individualized therapy.', [['Population', 'One patient', 'Cohort', 'Mutation-specific.'], ['Pathway', 'Expanded access', 'IND trial', 'Speed.'], ['Control', 'Own history', 'Randomized', 'Only option.']]),
        proscons(['Speed.', 'Objective EEG data.', 'Template for others.'], ['n = 1.', 'Not generalizable.', 'Scalability limits.']),
        ['Kim J, Hu C, Moufawad El Achkar C, et al. Patient-customized oligonucleotide therapy for a rare genetic disease. N Engl J Med 2019;381:1644–52. doi:10.1056/NEJMoa1813279'], timeline=tl_mil)

    foc = QA_CSS + infocus('infocus', 'Rare-disease trials', 'Rare-disease trials: flexible design, firm evidence',
        'Rare-disease trials use sham controls, external natural-history comparators, hierarchical endpoints, biomarkers and N-of-1 designs to generate convincing evidence in small populations, often leading to accelerated or conditional approval with confirmatory obligations.',
        ('Patterns in this volume', ['Pattern', 'Example', 'Result'],
         [['Sham-controlled, interim stop', 'ENDEAR', '51% vs 0% milestones'], ['Single-arm vs natural history', 'STR1VE', '13/22 vs 0/23 sat'], ['Hierarchical composite', 'ATTR-ACT', 'Death HR 0.70'],
          ['Biomarker + conditional approval', 'APPROACH', 'TG −77%'], ['Accelerated approval', 'Eteplirsen', 'Dystrophin surrogate'], ['N-of-1', 'Milasen', 'Seizures −63%']]),
        ('Key ideas', [('Natural history.', 'Defines p₀.'), ('Sham.', 'Blinds procedures.'), ('Hierarchy.', 'Ranks outcomes.'), ('Pathways.', 'Accelerated / conditional.')]),
        ('Worked example (calculator defaults)', ['13/22 = 59% (Wilson CI 39–77%); P(≥ 13 | p₀ 5%) ≈ 4 × 10⁻¹²; rule of three with 0/22 → 13.6%.']),
        [('ENDEAR', 'EFS HR 0.53; OS HR 0.37.'), ('STR1VE', 'Survival 91% vs 26%.'), ('ATTR-ACT', 'CV hospitalization RR 0.68.'), ('APPROACH', '77% reached TG < 750.'), ('Eteplirsen', 'Approved 19 Sep 2016.'), ('Milasen', 'Treated within 1 year.')],
        ['Feasible in tiny populations', 'Earlier access', 'Uses every data point'], ['External control bias', 'Surrogate uncertainty', 'Limited safety data'],
        [('Randomize if possible.', 'Sham, 2:1.'), ('Otherwise.', 'Match natural history.'), ('Endpoints.', 'Milestones, hierarchy, biomarkers.'), ('Pathways.', 'With confirmation.'), ('N-of-1.', 'Exceptional cases.')],
        [('Why use a sham in ENDEAR?', 'To blind an invasive procedure.'), ('When is a single-arm trial convincing?', 'Uniform severe natural history and large effect.'),
         ('What does Finkelstein–Schoenfeld do?', 'Compares pairs on death first, then hospitalizations.'), ('What did EMA require for Waylivra?', 'Conditional authorisation with further data.'), ('What limits milasen?', 'One patient, one mutation.')],
        ['FDA accelerated approval regulations (21 CFR 314 Subpart H; 601 Subpart E).', 'EMA. Conditional marketing authorisation.', 'Finkel RS, et al. N Engl J Med 2017;377:1723–32.'])

    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Six rare-disease designs side by side</h2><div style="margin-top:16px"></div>'
    comp += table(['', 'ENDEAR', 'STR1VE', 'ATTR-ACT', 'APPROACH', 'Eteplirsen', 'Milasen'], [
        ['n', '110 (final analysis)', '22', '441', '66', 'Small (regulatory)', '1'], ['Control', 'Sham', 'Natural history', 'Placebo', 'Placebo', 'Historical / none', 'Own history'],
        ['Endpoint', 'Milestones, EFS', 'Sitting, survival', 'Hierarchical', 'Triglycerides', 'Dystrophin', 'Seizures'], ['Pathway outcome', 'Approval', 'Approval', 'Approval', 'EU conditional', 'US accelerated', 'Expanded access']])
    comp += '<p class="fnote">ENDEAR: number in the final analysis (73 + 37); the randomized total is not stated in the abstract. Eteplirsen data are from the FDA release, not a single trial publication.</p>'
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'ENDEAR', 'STR1VE', 'ATTR-ACT', 'APPROACH', 'Eteplirsen', 'Milasen'], [
        ['Control (concurrent placebo)', '!Sham', '!External', 'Placebo', 'Placebo', '!None', '!Own history'], ['Endpoint (clinical)', 'Clinical', 'Clinical', '!Hierarchical', '!Biomarker', '!Surrogate', 'Clinical'],
        ['Pathway (full)', 'Full', 'Full', 'Full', '!Conditional', '!Accelerated', '!Expanded access']])
    comp += '<h3>Choosing a rare-disease design · a short guide</h3>' + steplist([('Invasive administration?', 'Sham control (Chapter 1).'), ('Uniformly fatal course?', 'Single arm vs matched natural history (Chapter 2).'),
        ('Several outcomes of different weight?', 'Hierarchical composite (Chapter 3).'), ('Clinical events too rare?', 'Biomarker endpoint with confirmation (Chapters 4–5).'), ('Private mutation?', 'N-of-1 under expanded access (Chapter 6).')]) + '</section>\n'

    body = primer + '</section>\n' + foc + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c1 + c2 + c3 + c4 + c5 + c6 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'Small numbers'), ('calculator', 'TOOL', 'Calculator', 'Single-arm vs natural history'), ('infocus', 'IN FOCUS', 'Rare disease', 'Six patterns'),
           ('endear', 'CHAPTER 1', 'ENDEAR', 'Sham control'), ('str1ve', 'CHAPTER 2', 'STR1VE', 'Natural history'), ('attr-act', 'CHAPTER 3', 'ATTR-ACT', 'Hierarchical'),
           ('approach', 'CHAPTER 4', 'APPROACH', 'Biomarker'), ('eteplirsen', 'CHAPTER 5', 'Eteplirsen', 'Accelerated approval'), ('milasen', 'CHAPTER 6', 'Milasen', 'N-of-1'), ('compare', 'PART THREE', 'Across the volume', 'Variability and a guide')]
    return page(12, 'Rare-disease trials', 'VOLUME 12 OF 16 · RARE DISEASE', 'Rare-Disease Trials',
                'Six ways to generate evidence when patients are few: a sham control, a natural-history comparator, a hierarchical endpoint, a biomarker with conditional approval, a surrogate with accelerated approval and a drug made for one child.',
                [('s1', 'Treatment'), ('s3', 'External / alternative'), ('s2', 'Control / signal')], toc, body, tool_js, ready)
