import sys; sys.path.insert(0, './lib'); sys.path.insert(0, './vols')
from tmd_no import *
from infocus import infocus, QA_CSS

def build(ready):
    S = lambda doi, pmid: f' · doi:{doi} · PMID {pmid}'
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>Platform trials: one protocol, many questions</h2>\n  <div style="margin-top:16px"></div>' + col(
        'A <b>platform trial</b> runs under a single <b>master protocol</b> and tests several interventions against a shared control, with arms added or dropped over time by pre-specified rules. It is one kind of master protocol; others are <b>umbrella</b> (one disease, several targeted drugs) and <b>basket</b> (one drug, several diseases). FDA’s draft guidance on master protocols for drug and biological product development (December 2023) was replaced by a revised draft announced in June 2026.',
        'Platforms gain efficiency from a <b>shared control</b>, shared infrastructure and continuous enrolment. They raise specific issues: <b>non-concurrent controls</b> (patients randomized before an arm existed), changing standard of care, multiplicity across arms, and governance across many sponsors and domains.',
        'This volume shows six patterns: a frequentist multi-arm pragmatic platform (RECOVERY dexamethasone), a second randomization within the same platform (RECOVERY tocilizumab), three platforms harmonized into one trial (therapeutic heparin), a remote primary-care Bayesian platform (PRINCIPLE), a very large community platform with a null result (PANORAMIC) and a rare-disease platform with a shared, pooled placebo (DIAN-TU).')
    primer += schem('The generic platform', [
        [B('Master protocol', 'eligibility, outcomes, analysis, governance')],
        [B('Shared control', c='a2'), B('Arm A', c='a1'), B('Arm B', c='a1'), B('Arm C (added later)', c='a3')],
        [B('Regular interim analyses by independent DMC', c='key')],
        [B('Graduate / declare benefit', c='end'), B('Drop for futility or harm', c='a2'), B('Add new arms', c='a3')],
    ])
    tl_cov = gantt('Four COVID-19 platforms in calendar time (arm or cohort periods shown)', [
        ('RECOVERY: dexamethasone', '19 Mar – 8 Jun 2020', 2020.21, 2020.44, 1, '6425 randomized'),
        ('RECOVERY: tocilizumab', '23 Apr 2020 – 24 Jan 2021', 2020.31, 2021.07, 1, '4116'),
        ('Heparin multiplatform (severe)', '21 Apr – 19 Dec 2020', 2020.30, 2020.97, 3, 'futility'),
        ('PRINCIPLE: budesonide', '27 Nov 2020 – 31 Mar 2021', 2020.91, 2021.25, 3, 'superiority'),
        ('PANORAMIC: molnupiravir', '8 Dec 2021 – 27 Apr 2022', 2021.94, 2022.32, 2, '26,411')],
        2020, 2022.6, [(2020, '2020'), (2020.5, 'Jul 2020'), (2021, '2021'), (2021.5, 'Jul 2021'), (2022, '2022'), (2022.5, 'Jul 2022')],
        note='Dates from each paper (full text or abstract). PRINCIPLE began enrolment on 2 April 2020, before the budesonide arm opened. Bars show recruitment periods for the comparison reported, not the life of the platform.', label_w=250)
    primer += '<h3>Platforms in calendar time</h3>' + tl_cov
    primer += '<h3>The arithmetic: what a shared control saves</h3>' + col(
        'If one two-arm trial needs n patients per arm, k separate trials need 2kn. A platform with a shared control and equal allocation needs (k + 1)n. Allocating more to control, in the ratio √k : 1 (control : each arm), minimizes the total for the same precision of each comparison.',
        'For k = 3 and n = 100: separate trials 600; shared control 1:1:1:1 needs 400; with √3 ≈ 1.73 : 1 allocation each arm needs 79, control 137, total 374. The tool computes this for any k and n.')
    primer += '''
  <form class="calc tool" id="t8" onsubmit="return false" aria-label="Shared-control efficiency">
    <p class="cgroup">Shared-control efficiency</p>
    <div><label for="t8-k">Number of experimental arms k</label><input id="t8-k" type="number" min="1" max="20" step="1" value="3"></div>
    <div><label for="t8-n">Patients per arm for one two-arm trial (n)</label><input id="t8-n" type="number" min="2" step="1" value="100"></div>
    <div class="out full" id="t8-o" aria-live="polite"></div>
  </form>
  <p class="fnote">Same variance for each arm-versus-control comparison as a 1:1 trial with n per arm. Optimal ratio: n<sub>c</sub> = √k · n<sub>t</sub>, with n<sub>t</sub> = n(1 + 1/√k)/2. Ignores multiplicity and non-concurrent controls.</p>'''
    primer += '<h3>Setting up a platform, step by step</h3>' + steplist([
        ('Write the master protocol.', 'Common eligibility, outcomes and analysis; arm-specific appendices.'),
        ('Define entry and exit rules.', 'How arms are added, graduated or dropped.'),
        ('Decide on the control.', 'Concurrent controls only, or modelled use of non-concurrent data.'),
        ('Choose the framework.', 'Frequentist with fixed sizes (RECOVERY) or Bayesian thresholds (PRINCIPLE, PANORAMIC).'),
        ('Plan governance.', 'One DMC, or coordinated DMCs across platforms (heparin).'),
        ('Keep the infrastructure live.', 'Sites, data flows and supply ready for new arms.'),
    ])
    tool_js = r'''
  (function(){ if(!$('t8')) return;
    function run(){
      var k=Math.round(num('t8-k')), n=num('t8-n'), o=$('t8-o');
      if(!(k>=1&&n>=2)){ o.innerHTML='<p>Enter k ≥ 1 and n ≥ 2.</p>'; return; }
      var r=Math.sqrt(k), nt=Math.ceil(n*(1+1/r)/2), nc=Math.ceil(r*n*(1+1/r)/2);
      var sep=2*k*n, eq=(k+1)*n, opt=k*nt+nc;
      o.innerHTML='<div><b>'+sep+'</b><span>k separate two-arm trials</span></div><div><b>'+eq+'</b><span>shared control, equal allocation</span></div><div><b>'+opt+'</b><span>shared control, √k:1 ('+nt+' per arm, '+nc+' control)</span></div><div><b>'+f(100*(1-opt/sep),0)+'%</b><span>saving vs separate trials</span></div>';
    }
    bindTool('t8', run);
  })();
'''

    c1 = chapter('recovery-dex', 1, 'Pragmatic multi-arm platform · Frequentist · Open-label · Hospital',
        'RECOVERY dexamethasone · A platform answer in under three months',
        'RECOVERY Collaborative Group. N Engl J Med 2021;384:693–704 · NCT04381936' + S('10.1056/NEJMoa2021436', 32678530),
        [('Randomized', '6425', '2104 dexamethasone, 4321 usual care'), ('Allocation', '2:1', 'usual care : each active'), ('28-day death', '22.9% vs 25.7%', 'RR 0.83 (0.75–0.93)'),
         ('Ventilated', 'RR 0.64', '29.3% vs 41.4%'), ('Recruitment', '19 Mar – 8 Jun 2020', '176 NHS organizations')],
        schem('RECOVERY main randomization (early 2020)', [
            [B('Hospitalized with suspected or confirmed COVID-19')],
            [B('Usual care', '× 2', c='a2'), B('Dexamethasone 6 mg × 10 d', c='a1'), B('Lopinavir–ritonavir', c='a3'), B('Hydroxychloroquine', c='a3'), B('Azithromycin', c='a3')],
            [B('Only arms available and suitable for that patient', c='note')],
            [B('Primary: 28-day mortality', c='end')],
        ]),
        [('Design', 'Controlled, open-label platform comparing several treatments; 2:1 usual care : each active'), ('Population', 'Hospitalized patients; 9355 of 11,303 eligible for dexamethasone'),
         ('Intervention', 'Dexamethasone 6 mg once daily oral or IV, up to 10 days'), ('Primary outcome', '28-day mortality'),
         ('Arm closure', 'Steering committee closed recruitment on 8 June 2020 once enrolment exceeded 2000'), ('Result', 'Age-adjusted rate ratio 0.83 (0.75–0.93)')],
        forest('RECOVERY dexamethasone: 28-day mortality by respiratory support', [
            ('All patients', '22.9% vs 25.7%', 0.83, 0.75, 0.93, 1), ('Invasive ventilation', '29.3% vs 41.4%', 0.64, 0.51, 0.81, 1), ('Oxygen only', '23.3% vs 26.2%', 0.82, 0.72, 0.94, 1), ('No respiratory support', '17.8% vs 14.0%', 1.19, 0.92, 1.55, 2)],
            left='Favours dexamethasone', right='Favours usual care', lo=0.4, hi=2.0, ticks=[0.5, 1.0, 2.0], axlab='Rate ratio (log scale)'),
        col('Open-label; outcomes were mortality and hospital course, captured through routine NHS data and site forms.'),
        [('Why so fast.', 'A simple protocol, minimal data collection and enrolment across the NHS turned a common, cheap drug into evidence within weeks.'),
         ('Why 2:1.', 'With several active arms sharing one control, extra control patients improve each comparison (see the calculator).')],
        ('open-label.', 'Mortality is objective, but softer outcomes could be influenced by knowledge of assignment.'),
        levers('RECOVERY', 'The pragmatic, frequentist platform.', [['Data', 'Minimal', 'Full CRF', 'Speed.'], ['Allocation', '2:1 control', '1:1', 'Shared-control efficiency.'], ['Blinding', 'Open', 'Placebo', 'Pragmatic.']]),
        proscons(['Fast, large, generalizable.', 'Objective endpoint.', 'Many arms at once.'], ['Open-label.', 'Limited safety detail.', 'Arm availability varied by site.']),
        ['RECOVERY Collaborative Group. Dexamethasone in hospitalized patients with Covid-19. N Engl J Med 2021;384:693–704. doi:10.1056/NEJMoa2021436'])

    c2 = chapter('recovery-toci', 2, 'Platform · Factorial main randomization + second randomization · Open-label',
        'RECOVERY tocilizumab · A second randomization inside the platform',
        'RECOVERY Collaborative Group. Lancet 2021;397:1637–45 · NCT04381936' + S('10.1016/S0140-6736(21)00676-0', 33933206),
        [('Randomized', '4116', 'of 21,550 in RECOVERY'), ('On steroids', '82%', 'systemic corticosteroids'), ('28-day death', '31% vs 35%', 'RR 0.85 (0.76–0.94)'),
         ('Discharge by 28 d', '57% vs 50%', 'RR 1.22'), ('Recruitment', '23 Apr 2020 – 24 Jan 2021', '')],
        schem('RECOVERY: two layers of randomization', [
            [B('Hospitalized with COVID-19 → main randomization', 'factorial: part 1 (e.g., dexamethasone…), part 2 (e.g., plasma, REGN-COV2), part 3 (aspirin)', c='key')],
            [B('Later: hypoxia (SpO₂ < 92% or on O₂) and CRP ≥ 75 mg/L', c='note')],
            [B('Second randomization 1:1', c='key')],
            [B('Usual care + tocilizumab 400–800 mg IV', c='a1'), B('Usual care', c='a2')],
            [B('Primary: 28-day mortality (ITT)', c='end')],
        ]),
        [('Design', 'Randomized, controlled, open-label platform; main randomization in up to 3 factorial parts, then a second randomization for progressive disease'),
         ('Population', 'Hypoxia and CRP ≥ 75 mg/L; 3385 (82%) on systemic corticosteroids'), ('Intervention', 'Tocilizumab 400–800 mg IV by weight; optional second dose 12–24 h later'),
         ('Result', '621/2022 (31%) vs 729/2094 (35%) died; RR 0.85 (0.76–0.94)'), ('Secondary', 'Ventilation or death 35% vs 42% (RR 0.84) in those not ventilated at baseline')],
        forest('RECOVERY tocilizumab vs usual care', [('28-day mortality', '31% vs 35%', 0.85, 0.76, 0.94, 1), ('Ventilation or death', '35% vs 42%', 0.84, 0.77, 0.92, 1), ('Discharge within 28 days', '57% vs 50%', 1.22, 1.12, 1.33, 3)],
            left='Lower in tocilizumab', right='Higher in tocilizumab', lo=0.6, hi=1.5, ticks=[0.6, 0.8, 1.0, 1.25, 1.5], axlab='Rate or risk ratio (log scale)'),
        col('Consistent results across pre-specified subgroups, including patients receiving corticosteroids.'),
        [('Why a second randomization.', 'It targets the patients who progress (hypoxia and inflammation), so a drug for later disease can be tested in the same platform and the same patients.'),
         ('Why factorial.', 'Independent questions in one patient (e.g., an antiviral and aspirin) share recruitment without competing for patients.')],
        ('interactions.', 'Factorial and sequential randomizations assume treatments act independently; this is checked but not guaranteed.'),
        levers('RECOVERY tocilizumab', 'Layered randomization.', [['Layers', 'Main + second', 'Single', 'Two disease stages.'], ['Selection', 'CRP ≥ 75 + hypoxia', 'All patients', 'Enriched.'], ['Background', '82% on steroids', 'Untreated', 'Add-on effect.']]),
        proscons(['Add-on to dexamethasone shown.', 'Large.', 'Enriched population.'], ['Open-label.', 'Interaction assumptions.', 'Optional second dose varies.']),
        ['RECOVERY Collaborative Group. Tocilizumab in patients admitted to hospital with COVID-19 (RECOVERY): a randomised, controlled, open-label, platform trial. Lancet 2021;397:1637–45. doi:10.1016/S0140-6736(21)00676-0'])

    tl_hep = gantt('Therapeutic heparin (severe cohort): adaptive events in 2020', [
        ('Randomization', 'from 21 Apr 2020', 4.68, 12.6, 1, '1207 by stop'),
        ('Allocation changed (REMAP-CAP)', '20 Nov 2020', 11.65, 11.65, 3, '0.388 : 0.612'),
        ('Futility met; enrolment stopped', '19 Dec 2020', 12.6, 12.6, 2, 'severe cohort')],
        4, 13.2, [(4, 'Apr'), (6, 'Jun'), (8, 'Aug'), (10, 'Oct'), (12, 'Dec')],
        note='From the full text. The response-adaptive change applied within the REMAP-CAP platform. The moderate-illness cohorts (stratified by D-dimer) continued and were reported separately.', label_w=250)
    c3 = chapter('heparin', 3, 'Multiplatform · Harmonized protocols · Bayesian · Response-adaptive',
        'Therapeutic heparin · Three platforms, one trial',
        'REMAP-CAP, ACTIV-4a, ATTACC Investigators. N Engl J Med 2021;385:777–89' + S('10.1056/NEJMoa2103417', 34351722),
        [('Randomized (severe)', '1207', '393 sites, 10 countries'), ('Analysed', '534 vs 564', 'therapeutic vs usual care'), ('OSFD OR', '0.83', '95% CrI 0.67–1.03'),
         ('Futility', '99.9%', 'P(OR < 1.2)'), ('Major bleeding', '3.8% vs 2.3%', '')],
        schem('Multiplatform: harmonized protocols', [
            [B('REMAP-CAP', c='a3'), B('ACTIV-4a', c='a3'), B('ATTACC', c='a3')],
            [B('Aligned design, eligibility, interventions, outcomes and SAP; coordinated DSMBs', c='key')],
            [B('Therapeutic-dose heparin', c='a1'), B('Usual-care thromboprophylaxis', c='a2')],
            [B('Bayesian rules per cohort: superiority P(OR > 1) > 99%; futility P(OR < 1.2) > 95%', c='end')],
        ]),
        [('Design', 'Open-label, adaptive, multiplatform randomized trial'), ('Population', 'Severe (ICU-level organ support) COVID-19; moderate cohorts reported separately'),
         ('Primary outcome', 'Organ support-free days to day 21 (death = −1)'), ('Stop', 'Futility met in the severe cohort on 19 December 2020'),
         ('Result', 'Median OSFD 1 vs 4; OR 0.83 (0.67–1.03); survival to discharge 62.7% vs 64.5%')],
        forest('Therapeutic heparin vs usual care (severe COVID-19)', [('Organ support-free days', 'median 1 vs 4', 0.83, 0.67, 1.03, 1), ('Survival to discharge', '62.7% vs 64.5%', 0.84, 0.64, 1.11, 1)],
            left='Favours usual care', right='Favours therapeutic', lo=0.5, hi=1.6, ticks=[0.5, 0.75, 1.0, 1.5], axlab='Odds ratio (log scale); > 1 favours therapeutic', esthead='Median (95% CrI)'),
        col('Major bleeding 3.8% with therapeutic-dose anticoagulation vs 2.3% with usual-care thromboprophylaxis.'),
        [('Why combine platforms.', 'Pooling harmonized platforms reached a decision faster and across more health systems than any single platform.'),
         ('Why cohorts.', 'Severity changes the biology; separate stopping rules per cohort allowed different answers for severe and moderate disease.')],
        ('governance complexity.', 'Three sponsors, three DSMBs and a shared model require a cross-platform interaction plan agreed in advance.'),
        levers('the heparin multiplatform', 'Platforms combined.', [['Platforms', 'Three harmonized', 'One', 'Speed and reach.'], ['Allocation', 'Adapted (REMAP-CAP)', 'Fixed', 'Fewer on worse arm.'], ['Cohorts', 'By severity', 'Pooled', 'Heterogeneous effects.']]),
        proscons(['Fast, international.', 'Clear futility.', 'Pre-specified cohorts.'], ['Open-label.', 'Complex governance.', 'Pragmatic usual-care dosing varied.']),
        ['REMAP-CAP, ACTIV-4a, and ATTACC Investigators. Therapeutic anticoagulation with heparin in critically ill patients with Covid-19. N Engl J Med 2021;385:777–89. doi:10.1056/NEJMoa2103417'], timeline=tl_hep)

    c4 = chapter('principle', 4, 'Remote primary-care platform · Bayesian · Coprimary endpoints',
        'PRINCIPLE budesonide · A platform run from a central site',
        'Yu L-M, Bafadhel M, Dorward J, et al. Lancet 2021;398:843–55 · ISRCTN86534580' + S('10.1016/S0140-6736(21)01744-X', 34388395),
        [('Randomized', '4700', 'budesonide 1073, usual care 1988, other 1639'), ('Primary model', '2530', 'SARS-CoV-2 positive'), ('Recovery benefit', '2.94 days', '95% BCI 1.19–5.12'),
         ('P(superiority)', '> 0.999', 'recovery; threshold 0.99'), ('Hosp./death', 'OR 0.75', 'P 0.963 &lt; threshold 0.975')],
        schem('PRINCIPLE: remote, multi-arm, Bayesian', [
            [B('Age ≥ 65, or ≥ 50 with comorbidity; unwell ≤ 14 days; community')],
            [B('Usual care', c='a2'), B('Usual care + budesonide 800 µg bid × 14 d', c='a1'), B('Usual care + other interventions', c='a3')],
            [B('Coprimary: time to recovery; hospital admission or death (28 days)', c='key')],
            [B('Bayesian thresholds: 0.99 (recovery), 0.975 (hospital/death)', c='end')],
        ]),
        [('Design', 'Multicentre, open-label, multi-arm, randomized, adaptive platform run remotely and in primary care'), ('Timing', 'Enrolment from 2 Apr 2020; budesonide arm 27 Nov 2020 – 31 Mar 2021'),
         ('Analysis population', 'All eligible SARS-CoV-2-positive participants from platform start until budesonide closed (includes non-concurrent usual care)'),
         ('Result: recovery', '11.8 vs 14.7 days; HR 1.21 (1.08–1.36); P(superiority) > 0.999'), ('Result: hospital/death', '6.8% vs 8.8%; OR 0.75 (0.55–1.03); P 0.963')],
        forest('PRINCIPLE budesonide vs usual care', [('Time to recovery', 'HR, > 1 = faster', 1.21, 1.08, 1.36, 1), ('Hospital admission or death', 'OR', 0.75, 0.55, 1.03, 3)],
            left='Lower', right='Higher', lo=0.4, hi=2.0, ticks=[0.5, 1.0, 1.5, 2.0], axlab='Ratio (log scale)', esthead='Estimate (95% BCI)'),
        col('Serious adverse events: 2 budesonide vs 4 usual care (hospital admissions unrelated to COVID-19).'),
        [('Why remote.', 'Recruitment by phone and online reached older community patients without clinic visits.'),
         ('Why the analysis window matters.', 'The primary population ran from platform start, so usual-care patients randomized before the budesonide arm opened contributed; models must address time trends.')],
        ('self-reported, open-label recovery.', 'Knowledge of assignment can influence a self-reported recovery outcome; the objective outcome missed its threshold.'),
        levers('PRINCIPLE', 'Bayesian community platform.', [['Setting', 'Remote / primary care', 'Hospital', 'Reach.'], ['Endpoints', 'Two coprimary', 'One', 'Different thresholds.'], ['Controls', 'Includes non-concurrent', 'Concurrent only', 'Larger but drift-prone.']]),
        proscons(['Efficient remote recruitment.', 'Clear thresholds.', 'Older high-risk population.'], ['Open-label self-report.', 'Non-concurrent controls.', 'Hard outcome not met.']),
        ['Yu L-M, Bafadhel M, Dorward J, et al. Inhaled budesonide for COVID-19 in people at high risk of complications in the community in the UK (PRINCIPLE). Lancet 2021;398:843–55. doi:10.1016/S0140-6736(21)01744-X'])

    c5 = chapter('panoramic', 5, 'Community platform · Bayesian · Very large · Null result',
        'PANORAMIC molnupiravir · When the platform says no',
        'Butler CC, Hobbs FDR, Gbinigie OA, et al. Lancet 2023;401:281–93 · ISRCTN30448031' + S('10.1016/S0140-6736(22)02597-1', 36566761),
        [('Randomized', '26,411', '8 Dec 2021 – 27 Apr 2022'), ('Vaccinated', '94%', '≥ 3 doses'), ('Hosp./death', '1% vs 1%', '105 vs 98 events'),
         ('Adjusted OR', '1.06', '95% BCI 0.81–1.41'), ('P(superiority)', '0.33', '')],
        schem('PANORAMIC: open-label, 1:1, Bayesian', [
            [B('Age ≥ 50 (or ≥ 18 with comorbidity); COVID-19 ≤ 5 days; community')],
            [B('Molnupiravir 800 mg bid × 5 d + usual care', 'n = 12,821', c='a1'), B('Usual care', 'n = 12,962', c='a2'), B('Other groups', 'n = 628', c='a3')],
            [B('Stratified by age and vaccination; online daily diary × 28 days', c='note')],
            [B('Primary: hospitalization or death within 28 days', c='end')],
        ]),
        [('Design', 'National, multicentre, open-label, multigroup, prospective, platform-adaptive RCT'), ('Population', 'Mean age 56.6; 94% had ≥ 3 vaccine doses'),
         ('Primary outcome', 'All-cause hospitalization or death within 28 days (Bayesian)'), ('Result', '105/12,529 vs 98/12,525; OR 1.06 (0.81–1.41); P(superiority) 0.33'),
         ('Safety', 'SAEs 0.4% vs 0.3%; none judged related to molnupiravir')],
        bars('PANORAMIC: events in the primary analysis', [(None, [('Molnupiravir + usual care', 105, 1, None, 'of 12,529'), ('Usual care', 98, 2, None, 'of 12,525')])], xmax=120, unit='', step=20),
        col('Serious adverse events 50/12,774 (0.4%) vs 45/12,934 (0.3%); none judged related to molnupiravir.'),
        [('Why so large.', 'With about 1% event rates in a vaccinated population, precision on hospitalization needs tens of thousands of patients; a platform with remote recruitment made this possible.'),
         ('The value of a null.', 'A precise null result in the population that actually received the drug informed policy.')],
        ('the question changed.', 'Vaccination reduced the event rate after the drug’s pivotal trial; the platform tested effectiveness in the new context.'),
        levers('PANORAMIC', 'Scale for rare events.', [['Size', '26,411', 'Thousands', 'Precision at 1%.'], ['Follow-up', 'Online diary', 'Visits', 'Feasible at scale.'], ['Blinding', 'Open', 'Placebo', 'Pragmatic.']]),
        proscons(['Very precise.', 'Real-world population.', 'Fast recruitment.'], ['Open-label.', 'Low event rate.', 'Self-reported diary.']),
        ['Butler CC, Hobbs FDR, Gbinigie OA, et al. Molnupiravir plus usual care versus usual care alone as early treatment for adults with COVID-19 at increased risk of adverse outcomes (PANORAMIC). Lancet 2023;401:281–93. doi:10.1016/S0140-6736(22)02597-1'])

    tl_dian = gantt('DIAN-TU-001: one platform, a changing question (calendar years)', [
        ('Platform launched', 'Dec 2012', 2012.92, 2012.92, 'n', 'Dec 2012'),
        ('Original design', '2-year biomarker study', 2012.92, 2015.0, 3, 'biomarker primary'),
        ('Converted to 4-year cognitive trial', 'from 2015', 2015.0, 2019.85, 1, 'common close'),
        ('Trial end', 'Nov 2019', 2019.85, 2019.85, 2, 'Nov 2019')],
        2012.5, 2020.4, [(2013, '2013'), (2015, '2015'), (2017, '2017'), (2019, '2019')],
        note='From the full text: conducted at 25 sites in 7 countries; a common close kept double-blind treatment going until the last participant reached 4 years; treatment lasted 0.9–6.5 years (mean 4.0). Doses were later escalated toward target in both arms.', label_w=250)
    c6 = chapter('dian-tu', 6, 'Rare-disease platform · Shared pooled placebo · Bayesian · Prevention',
        'DIAN-TU · A shared placebo for a rare genetic dementia',
        'Salloway S, Farlow M, McDade E, et al. Nat Med 2021;27:1187–96 · NCT01760005' + S('10.1038/s41591-021-01369-8', 34155411),
        [('Carriers', '144', '52 gantenerumab, 52 solanezumab, 40 placebo'), ('Allocation', '3:1', 'drug : placebo within each arm'), ('Treatment', '4–7 years', 'mean 4.0'),
         ('Cognition', 'No benefit', 'either drug'), ('ARIA-E', '19.2%', 'gantenerumab vs 2.5% placebo')],
        schem('DIAN-TU: two drug arms, one pooled placebo', [
            [B('Mutation carriers for dominantly inherited AD, asymptomatic and symptomatic')],
            [B('Gantenerumab arm 3:1', c='a1'), B('Solanezumab arm 3:1', c='a1')],
            [B('Placebo recipients from both arms pooled (n = 40)', c='a2')],
            [B('Primary: DIAN multivariate cognitive end point (Bayesian progression model)', c='end')],
        ]),
        [('Design', 'Randomized, placebo-controlled, multi-arm platform with shared placebo; common-close double-blind'), ('Population', 'DIAD mutation carriers across asymptomatic and symptomatic stages'),
         ('Primary', 'Cognitive progression ratio vs pooled control; significance if P(CPR &lt; 1) &gt; 0.981'), ('Result', 'Gantenerumab CPR 1.063 (P(&lt; 1) = 0.144); solanezumab CPR 1.255; no benefit'),
         ('Biomarkers', 'Gantenerumab reduced amyloid plaques, CSF total tau and p-tau181 and attenuated NfL increase')],
        bars('DIAN-TU: ARIA-E (oedema)', [(None, [('Gantenerumab', 19.2, 1, None, '3 of 11 mildly symptomatic'), ('Solanezumab', 0, 1, None, ''), ('Placebo', 2.5, 2, None, '')])], xmax=25, step=5),
        col('Solanezumab showed greater decline on some cognitive measures. Asymptomatic groups did not decline, and symptomatic participants had declined before reaching target doses.'),
        [('Why a shared placebo.', 'In a rare disease, a 3:1 ratio within each arm plus pooling placebo gives each drug a larger control group than its own placebo patients alone.'),
         ('Why the question changed.', 'Starting as a 2-year biomarker study and converting to a 4-year cognitive trial kept the platform useful as the field evolved, but changed doses mid-course.')],
        ('no decline to detect.', 'Asymptomatic carriers did not decline during the trial, so prevention could not be tested on cognition.'),
        levers('DIAN-TU', 'A platform for a rare population.', [['Control', 'Pooled across arms', 'Per-arm placebo', 'More controls.'], ['Close', 'Common close', 'Fixed per patient', 'Longer exposure.'], ['Endpoint', 'Composite cognitive model', 'Single scale', 'Sensitive early.']]),
        proscons(['Efficient in rare disease.', 'Long exposure.', 'Rich biomarkers.'], ['Mid-course changes.', 'Low doses early.', 'Little decline in asymptomatic carriers.']),
        ['Salloway S, Farlow M, McDade E, et al. A trial of gantenerumab or solanezumab in dominantly inherited Alzheimer’s disease. Nat Med 2021;27:1187–96. doi:10.1038/s41591-021-01369-8'], timeline=tl_dian)

    foc = QA_CSS + infocus('infocus', 'Platform trials', 'Platform trials: shared control, changing arms',
        'A <b>platform trial</b> uses one master protocol to test several interventions against a shared control, adding and dropping arms by pre-specified rules. Its gains come from the shared control and infrastructure; its risks from non-concurrent controls, drift in standard of care and governance.',
        ('Patterns in this volume', ['Pattern', 'Example', 'Key feature'],
         [['Pragmatic multi-arm', 'RECOVERY dexamethasone', '2:1 control, minimal data'], ['Second randomization', 'RECOVERY tocilizumab', 'Enriched later-stage question'], ['Multiplatform', 'Heparin', 'Harmonized protocols'],
          ['Remote Bayesian', 'PRINCIPLE', 'Coprimary thresholds'], ['Very large null', 'PANORAMIC', '26,411 randomized'], ['Rare-disease shared placebo', 'DIAN-TU', 'Pooled placebo 3:1']]),
        ('Key issues', [('Shared control.', 'Efficiency.'), ('Non-concurrent controls.', 'Time trends.'), ('Standard of care.', 'Changes over time.'), ('Governance.', 'Many arms and sponsors.')]),
        ('Worked example (calculator defaults)', ['k = 3, n = 100: separate trials 600; shared 1:1 400; √k allocation 374 (79 per arm, 137 control).']),
        [('RECOVERY dexamethasone', 'RR 0.83; ventilated 0.64.'), ('RECOVERY tocilizumab', 'RR 0.85.'), ('Heparin', 'OR 0.83; futility 99.9%.'), ('PRINCIPLE', '2.94 days faster recovery.'),
         ('PANORAMIC', 'OR 1.06; P(sup) 0.33.'), ('DIAN-TU', 'No cognitive benefit.')],
        ['Efficient shared control', 'Fast answers', 'Many questions'], ['Non-concurrent controls', 'Open-label common', 'Complex governance'],
        [('Master protocol.', 'One framework.'), ('Shared control.', '√k:1 is optimal.'), ('Rules.', 'Entry and exit pre-specified.'), ('Time.', 'Watch drift.'), ('Rare disease.', 'Pool placebo.')],
        [('Why did RECOVERY allocate 2:1 to usual care?', 'A shared control serves several arms.'), ('What did the second randomization add?', 'A test in progressing patients within the same platform.'),
         ('Why harmonize three platforms?', 'Speed and generalizability.'), ('What is a non-concurrent control?', 'A control patient randomized before the arm opened.'), ('Why pool placebo in DIAN-TU?', 'Rare disease: maximize controls.')],
        ['FDA. Master Protocols for Drug and Biological Product Development. Draft guidance, December 2023; revised draft, June 2026.', 'RECOVERY Collaborative Group. N Engl J Med 2021;384:693–704.', 'Salloway S, et al. Nat Med 2021;27:1187–96.'])

    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Six platforms side by side</h2><div style="margin-top:16px"></div>'
    comp += table(['', 'RECOVERY dex', 'RECOVERY toci', 'Heparin', 'PRINCIPLE', 'PANORAMIC', 'DIAN-TU'], [
        ['Setting', 'Hospital', 'Hospital', 'ICU', 'Community', 'Community', 'Outpatient, rare'], ['Framework', 'Frequentist', 'Frequentist', 'Bayesian', 'Bayesian', 'Bayesian', 'Bayesian model'],
        ['Blinding', 'Open', 'Open', 'Open', 'Open', 'Open', 'Double-blind'], ['n (comparison)', '6425', '4116', '1207', '4700', '26,411', '144'], ['Result', 'Benefit', 'Benefit', 'Futility', 'Benefit (recovery)', 'Null', 'Null']])
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'RECOVERY dex', 'RECOVERY toci', 'Heparin', 'PRINCIPLE', 'PANORAMIC', 'DIAN-TU'], [
        ['Control (concurrent, 1:1)', '!2:1 shared', '1:1', '!Adapted', '!Non-concurrent included', '1:1', '!Pooled placebo'], ['Randomization (single)', '!Multi-arm', '!Second', 'Single', 'Multi-arm', 'Multi-arm', '!Multi-arm'],
        ['Platforms (one)', 'One', 'One', '!Three', 'One', 'One', 'One']])
    comp += '<h3>Choosing a platform design · a short guide</h3>' + steplist([('Many cheap candidates, urgent question?', 'Pragmatic multi-arm (Chapter 1).'), ('Disease has stages?', 'Second randomization (Chapter 2).'),
        ('Several groups asking the same question?', 'Harmonize into a multiplatform (Chapter 3).'), ('Community, older patients?', 'Remote platform (Chapters 4–5).'), ('Rare disease?', 'Shared pooled placebo (Chapter 6).')]) + '</section>\n'

    body = primer + '</section>\n' + foc + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The trials</p></div>\n' + c1 + c2 + c3 + c4 + c5 + c6 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'Master protocols and shared control'), ('calculator', 'TOOL', 'Calculator', 'Shared-control efficiency'), ('infocus', 'IN FOCUS', 'Platform trials', 'Six patterns'),
           ('recovery-dex', 'CHAPTER 1', 'RECOVERY dexamethasone', 'Pragmatic platform'), ('recovery-toci', 'CHAPTER 2', 'RECOVERY tocilizumab', 'Second randomization'), ('heparin', 'CHAPTER 3', 'Heparin', 'Multiplatform'),
           ('principle', 'CHAPTER 4', 'PRINCIPLE', 'Remote Bayesian'), ('panoramic', 'CHAPTER 5', 'PANORAMIC', 'Large null'), ('dian-tu', 'CHAPTER 6', 'DIAN-TU', 'Shared placebo'), ('compare', 'PART THREE', 'Across the volume', 'Variability and a guide')]
    return page(8, 'Platform trials', 'VOLUME 8 OF 16 · MASTER PROTOCOLS', 'Platform Trials',
                'Six platforms: a pragmatic hospital platform, a second randomization, three platforms run as one, two community Bayesian platforms and a rare-disease platform with a pooled placebo.',
                [('s1', 'Experimental'), ('s3', 'Other arms / platforms'), ('s2', 'Control')], toc, body, tool_js, ready)
