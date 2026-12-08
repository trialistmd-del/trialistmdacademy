import sys; sys.path.insert(0, './lib')
from tmd_rap import *
from stories import NON

S = lambda doi, pmid: f' · doi:<a href="https://doi.org/{doi}">{doi}</a> · PMID {pmid}'
YT = lambda a, b: [(y, str(y)) for y in range(a, b + 1)]

def build():
    primer = col(
        'Outside cancer, accelerated approval is used less often, and its best-known cases are cautionary. The surrogate is often an <b>intermediate clinical endpoint</b> (preterm birth before 37 weeks) or a <b>biomarker</b> (amyloid on PET, haemoglobin). The question is always the same: does moving the marker change how patients feel, function or survive?',
        'This module follows three withdrawals and one contrast case. Makena shows a single positive trial failing to replicate in a different population; aducanumab shows an approval on a biomarker after conflicting Phase 3 trials; voxelotor shows harm emerging after approval. Lecanemab, from the same drug class as aducanumab, shows the system working: accelerated approval followed by traditional approval within six months.')
    primer += schem('Why a strong first trial may not replicate', [
        [B('Trial 1 strongly positive', 'e.g. Meis 2003: RR 0.66', c='a1')],
        [B('Different population in trial 2', 'lower baseline risk', c='note'), B('Chance or early stopping inflated trial 1', c='note'), B('Biomarker not on the causal path', c='note')],
        [B('Trial 2 null', 'e.g. PROLONG: RR 0.95', c='a2')]])
    primer += '<h3>How likely was replication?</h3>' + col(
        'If the true effect equalled the first trial’s estimate, the chance that a second trial of the same size is significant (two-sided 0.05) is Φ(|z₁| − 1.96), where z₁ is the first trial’s z-statistic. Enter a relative risk (or hazard ratio) and its 95% CI. The Meis trial (RR 0.66; 0.54–0.81) gives z ≈ 4.0 and a replication probability near 98%, yet PROLONG was null: the populations differed, which no formula captures.')
    primer += '''
  <form class="calc tool" id="t8" onsubmit="return false" aria-label="Replication probability">
    <p class="cgroup">First trial result</p>
    <div><label for="t8-e">Relative risk or hazard ratio</label><input id="t8-e" type="number" min="0.01" step="0.01" value="0.66"></div>
    <div><label for="t8-l">Lower 95% CI</label><input id="t8-l" type="number" min="0.01" step="0.01" value="0.54"></div>
    <div><label for="t8-u">Upper 95% CI</label><input id="t8-u" type="number" min="0.01" step="0.01" value="0.81"></div>
    <div><label for="t8-k">Second trial size relative to first (×)</label><input id="t8-k" type="number" min="0.1" step="0.1" value="1"></div>
    <div class="out full" id="t8-o" aria-live="polite"></div>
    <p class="note">Assumes the true effect equals the first estimate (optimistic) and the same population. Default: Meis et al. 2003, delivery before 37 weeks.</p>
  </form>'''
    tool_js = r'''
  (function(){ if(!$('t8')) return;
    function run(){ var e=num('t8-e'), l=num('t8-l'), u=num('t8-u'), k=num('t8-k'), o=$('t8-o');
      if(!(e>0&&l>0&&u>l&&k>0)){ o.innerHTML='<p>Enter a positive estimate with lower &lt; upper CI.</p>'; return; }
      var se=(Math.log(u)-Math.log(l))/3.92, z=Math.log(e)/se, p=2*(1-Phi(Math.abs(z))), rep=Phi(Math.abs(z)*Math.sqrt(k)-1.96);
      o.innerHTML='<div><b>'+f(Math.abs(z),2)+'</b><span>|z| of first trial</span></div><div><b>'+(p<0.0001?'&lt;0.0001':p.toFixed(4))+'</b><span>two-sided P</span></div><div><b>'+pct(rep,0)+'</b><span>chance a ×'+k+' replication is significant</span></div>';
    }
    bindTool('t8', run);
  })();'''

    c1 = case('makena', 1, 'One Phase 3 on an intermediate endpoint → AA → larger Phase 3 null → forced withdrawal', 'Hydroxyprogesterone caproate (Makena) for recurrent preterm birth',
        'Meis PJ, et al. N Engl J Med 2003;348:2379–85' + S('10.1056/NEJMoa035140', 12802023) + ' · PROLONG: Blackwell SC, et al. Am J Perinatol 2020;37:127–36' + S('10.1055/s-0039-3400227', 31652479),
        [('Meis 2003', 'RR 0.66', 'birth <37 wk, n = 463'), ('PROLONG', 'RR 0.95', 'birth <35 wk, n = 1,708'), ('US AA', '4 Feb 2011', 'intermediate endpoint'), ('Withdrawn', '6 Apr 2023', 'Commissioner and Chief Scientist')],
        schem('Makena: from Meis to PROLONG', [
            [B('Meis trial (US)', '310 vs 153; stopped early for benefit', c='a1')],
            [B('AA 4 Feb 2011', 'intermediate endpoint: birth before 37 weeks', c='key')],
            [B('PROLONG (93 centres, 2:1, double-blind)', 'n = 1,708; 23% enrolled in the US', c='a3')],
            [B('No effect on birth <35 weeks or neonatal morbidity', c='a2')],
            [B('CDER proposes withdrawal (2020) → hearing → final withdrawal 6 Apr 2023', c='a2')]]),
        gantt('Makena: key dates', [
            ('Meis publication', 'NEJM, Jun 2003', 2003.45, 2003.45, 'n', 'RR 0.66'),
            ('Accelerated approval', '4 Feb 2011', 2011.1, 2011.1, 3, 'AA'),
            ('PROLONG publication', 'Am J Perinatol 2020', 2020.0, 2020.0, 'n', 'RR 0.95'),
            ('CDER proposal to withdraw', '2020', 2020.8, 2020.8, 'n', 'proposal'),
            ('Final withdrawal', '6 Apr 2023', 2023.26, 2023.26, 2, 'withdrawn')], 2003, 2024, [(y, str(y)) for y in range(2003, 2025, 3)]),
        [('Indication', 'Reduce the risk of preterm birth in a singleton pregnancy with a history of spontaneous preterm birth'), ('AA basis', 'Delivery before 37 weeks in one trial (intermediate endpoint)'),
         ('Confirmatory', 'PROLONG: co-primary birth <35 weeks and neonatal morbidity composite'), ('Outcome', 'Withdrawn with generics on 6 Apr 2023; reported as the first time FDA formally forced removal of an AA drug')],
        col('Meis et al. randomised 463 women (310 vs 153). 17P reduced delivery before 37 weeks (36.3% vs 54.9%; RR 0.66, 0.54–0.81), before 35 weeks (20.6% vs 30.7%) and before 32 weeks (11.4% vs 19.6%), with less necrotising enterocolitis and intraventricular haemorrhage. The placebo-group preterm rate was very high.') +
        forest('Preterm birth: Meis vs PROLONG', [('Meis: birth <37 weeks', 'n = 463', 0.66, 0.54, 0.81, 1), ('Meis: birth <35 weeks', '', 0.67, 0.48, 0.93, 1),
            ('PROLONG: birth <35 weeks', 'n = 1,708', 0.95, 0.71, 1.26, 2), ('PROLONG: US subgroup (n = 391)', 'birth <35 weeks', 0.88, 0.55, 1.40, 2)], lo=0.3, hi=2.0, left='Favours 17P', right='Favours placebo', axlab='Relative risk (log scale)'),
        col('PROLONG randomised 1,708 women (1,130 vs 578) at 93 centres, 41 in the US. Birth before 35 weeks was 11.0% vs 11.5% (RR 0.95; 0.71–1.26) and the neonatal composite 5.6% vs 5.0%. Even the US subgroup, with a higher event rate, showed no significant difference. Most participants were enrolled outside the US and had a much lower baseline risk than in Meis.'),
        col('CDER proposed withdrawal in 2020. After a sponsor-requested hearing, FDA Commissioner Robert Califf and Chief Scientist Namandjé Bumpus issued the final decision on 6 April 2023, effective immediately for Makena and its generics. Califf said the touchstone of approval is a favourable benefit–risk assessment.'),
        [('One trial is fragile.', 'Meis was stopped early and drew from a very high-risk population.'),
         ('Population shift can erase an effect.', 'PROLONG’s placebo preterm rate was a fraction of Meis’s.'),
         ('Withdrawal took 3+ years.', 'This case helped motivate FDORA’s faster procedures.')],
        ('Equity', 'FDA acknowledged the disproportionate burden of preterm birth on Black women; withdrawal left no approved drug for this use.'),
        ['Meis PJ, et al. N Engl J Med 2003;348:2379–85. doi:10.1056/NEJMoa035140', 'Blackwell SC, et al. Am J Perinatol 2020;37:127–36. doi:10.1055/s-0039-3400227', 'FDA. Commissioner and Chief Scientist announce decision to withdraw approval of Makena (6 Apr 2023).'],
        h_basis='The trial behind approval (Meis 2003)', h_conf='The confirmatory trial (PROLONG)')

    c2 = case('aducanumab', 2, 'Two Phase 3s, one positive and one negative → US AA on amyloid → EU refusal → discontinued', 'Aducanumab (Aduhelm) in early Alzheimer’s disease',
        'Budd Haeberlein S, et al. J Prev Alzheimers Dis 2022;9:197–210' + S('10.14283/jpad.2022.30', 35542991) + ' · Biogen statement, 31 Jan 2024 · EMA withdrawal page',
        [('EMERGE high dose', '−22% CDR-SB', 'difference −0.39, P = 0.012'), ('ENGAGE high dose', '+2% CDR-SB', 'difference +0.03, P = 0.83'), ('US AA', '7 Jun 2021', 'amyloid reduction'), ('Discontinued', '31 Jan 2024', 'ENVISION terminated')],
        schem('Aducanumab: conflicting trials, a biomarker approval', [
            [B('EMERGE and ENGAGE (identical Phase 3s)', 'stopped after a futility analysis', c='a1')],
            [B('Re-analysis with more data', 'EMERGE positive; ENGAGE negative', c='note')],
            [B('Advisory committee (Nov 2020) against', c='a2'), B('FDA AA 7 Jun 2021', 'on amyloid plaque reduction', c='key')],
            [B('EU: CHMP refusal (Dec 2021) → application withdrawn 20 Apr 2022', c='a2'), B('ENVISION confirmatory trial started', c='a3')],
            [B('Biogen discontinues; ENVISION terminated (31 Jan 2024)', c='a2')]]),
        gantt('Aducanumab: key dates', [
            ('Advisory committee', 'Nov 2020', 2020.85, 2020.85, 'n', 'against'),
            ('US accelerated approval', '7 Jun 2021', 2021.43, 2021.43, 3, 'AA'),
            ('CHMP negative opinion', 'Dec 2021', 2021.95, 2021.95, 2, 'refusal'),
            ('EU application withdrawn', '20 Apr 2022', 2022.3, 2022.3, 2, 'withdrawn'),
            ('Discontinuation', '31 Jan 2024', 2024.08, 2024.08, 2, 'stopped')], 2020.5, 2024.5, YT(2021, 2024)),
        [('Basis for AA', 'Reduction of amyloid-β plaque (surrogate)'), ('Clinical trials', 'EMERGE (positive at high dose) and ENGAGE (negative), both halted for futility then re-analysed'),
         ('Confirmatory', 'ENVISION (Phase 4), terminated 2024'), ('Biogen’s stated reason', 'Not related to safety or efficacy; resources moved to lecanemab'), ('Main adverse event', 'Amyloid-related imaging abnormalities with oedema (ARIA-E)')],
        col('EMERGE and ENGAGE were stopped after a futility analysis of pooled data from the first ~50% of patients. A later analysis with more data found the primary endpoint met in EMERGE (CDR-SB difference −0.39 for high dose; 95% CI −0.69 to −0.09; 22% less decline) but not in ENGAGE (+0.03; −0.26 to 0.33). Biomarker substudies confirmed dose-dependent amyloid reduction.') +
        forest('CDR-SB difference vs placebo (high dose)', [('EMERGE', 'P = 0.012', -0.39, -0.69, -0.09, 1), ('ENGAGE', 'P = 0.833', 0.03, -0.26, 0.33, 2)], log=False, lo=-0.8, hi=0.5, ref=0, ticks=[-0.75, -0.5, -0.25, 0, 0.25],
               axlab='Difference in CDR-SB change (negative = less decline)', left='Favours aducanumab', right='Favours placebo'),
        col('Rather than require a new Phase 3, FDA granted accelerated approval on amyloid reduction and required a confirmatory trial (ENVISION). The FDA advisory committee had voted 10–0 (1 uncertain) that EMERGE did not provide primary evidence of efficacy.'),
        col('In the EU, the CHMP recommended refusal in December 2021 and Biogen withdrew the application on 20 April 2022. On 31 January 2024 Biogen discontinued Aduhelm and terminated ENVISION, saying the decision was not related to safety or efficacy.'),
        [('Conflicting replicate trials are a red flag.', 'Regulators normally expect consistency between identical trials.'),
         ('A biomarker “reasonably likely” to predict benefit is a judgement.', 'FDA and EMA reached opposite conclusions on the same data.'),
         ('Withdrawal can happen commercially.', 'The confirmatory question was never answered.')],
        ('Post-hoc analysis', 'The positive EMERGE result came from data collected after the futility decision; its interpretation remains debated.'),
        ['Budd Haeberlein S, et al. J Prev Alzheimers Dis 2022;9:197–210. doi:10.14283/jpad.2022.30', 'Biogen. Biogen to realign resources for Alzheimer’s disease franchise (31 Jan 2024).', 'EMA. Aduhelm: withdrawal of the marketing authorisation application.'],
        h_basis='The trials behind approval (EMERGE and ENGAGE)', h_conf='Confirmatory evidence (ENVISION)')

    c3 = case('voxelotor', 3, 'Phase 3 on haemoglobin → AA → deaths and crises in later studies → worldwide withdrawal', 'Voxelotor (Oxbryta) in sickle cell disease',
        'HOPE: Vichinsky E, et al. N Engl J Med 2019;381:509–19' + S('10.1056/NEJMoa1903212', 31199090) + ' · Pfizer statement, 25 Sep 2024 · FDA alert, 26 Sep 2024',
        [('HOPE Hb response', '51% vs 7%', '1,500 mg vs placebo, n = 274'), ('US AA', '2019', 'age ≥12; extended to 4–11 in 2021'), ('Signal', 'More VOC and deaths', 'post-marketing trials and registries'), ('Withdrawn', '25 Sep 2024', 'all markets')],
        schem('Voxelotor: a surrogate that hid harm', [
            [B('HOPE (Phase 3, n = 274)', 'haemoglobin response at 24 weeks', c='a1')],
            [B('US AA 2019', 'surrogate: haemoglobin', c='key')],
            [B('Post-marketing trials and two real-world registries', 'imbalance in vaso-occlusive crises and deaths', c='a2')],
            [B('EMA Article 20 review (Jul 2024)', c='note')],
            [B('Pfizer withdraws all lots worldwide (25 Sep 2024)', c='a2')]]),
        gantt('Voxelotor: key dates', [
            ('HOPE publication', 'NEJM, Aug 2019', 2019.6, 2019.6, 'n', 'Hb 51% vs 7%'),
            ('Accelerated approval', 'Nov 2019', 2019.88, 2019.88, 3, 'AA'),
            ('Paediatric extension', '2021', 2021.9, 2021.9, 3, 'ages 4–11'),
            ('EMA referral', 'Jul 2024', 2024.53, 2024.53, 'n', 'Article 20'),
            ('Worldwide withdrawal', '25 Sep 2024', 2024.73, 2024.73, 2, 'withdrawn')], 2019, 2025, YT(2019, 2025)),
        [('Indication', 'Sickle cell disease, age ≥12 (2019), extended to 4–11 (2021)'), ('Mechanism', 'Increases haemoglobin’s affinity for oxygen'), ('AA basis', 'Haemoglobin response (surrogate)'),
         ('Signal', 'Higher VOC rate and deaths in post-marketing trials and two registries'), ('Outcome', 'Voluntary worldwide withdrawal; all trials stopped')],
        col('HOPE randomised 274 participants 1:1:1 to voxelotor 1,500 mg, 900 mg or placebo; two-thirds were on hydroxyurea. Haemoglobin response occurred in 51% (95% CI 41–61) with 1,500 mg vs 7% (1–12) with placebo, with lower indirect bilirubin and reticulocytes. Grade ≥3 adverse events were similar (26% vs 26%).') +
        bars('HOPE: haemoglobin response at 24 weeks', [(None, [('Voxelotor 1,500 mg', 51, 1, None, '95% CI 41–61'), ('Placebo', 7, 2, None, '95% CI 1–12')])], xmax=75, unit='%', step=25),
        col('After approval, post-marketing clinical trials showed more vaso-occlusive crises and more deaths on voxelotor than placebo, and two real-world registries showed higher VOC rates. In one study of 236 participants there were 8 deaths on voxelotor and 2 on placebo (Reuters). The EMA started an Article 20 review in July 2024.'),
        col('On 25 September 2024 Pfizer withdrew all lots worldwide and stopped all trials and expanded access, saying the overall benefit no longer outweighed the risk. FDA advised prescribers the next day to stop prescribing.'),
        [('Raising haemoglobin is not the goal itself.', 'Patients care about crises, organ damage and survival.'),
         ('Harm can surface only in larger or longer studies.', 'HOPE showed similar adverse-event rates over 24 weeks.'),
         ('Real-world registries added weight.', 'Two registries pointed the same way as the trials.')],
        ('Causality', 'EMA noted no clear evidence that the drug caused individual deaths; the imbalance was enough to change benefit–risk.'),
        ['Vichinsky E, et al. N Engl J Med 2019;381:509–19. doi:10.1056/NEJMoa1903212', 'Pfizer. Pfizer voluntarily withdraws all lots of Oxbryta (25 Sep 2024).', 'FDA. Alert on voluntary withdrawal of Oxbryta (26 Sep 2024).'],
        h_basis='Phase 3 (HOPE): the evidence behind approval', h_conf='Post-approval evidence')

    c4 = case('lecanemab', 4, 'Contrast case · AA on amyloid → Phase 3 positive → traditional approval in six months', 'Lecanemab (Leqembi) · the same class, done differently',
        'FDA press announcement, 6 Jul 2023 · AJMC, 31 Jan 2024',
        [('US AA', '6 Jan 2023', 'amyloid reduction'), ('CLARITY AD', '27% slower decline', 'at 18 months'), ('Traditional approval', '6 Jul 2023', '6 months after AA'), ('Contrast', 'Aducanumab', 'never confirmed')],
        schem('Lecanemab: confirmation already in hand', [
            [B('AA 6 Jan 2023', 'amyloid reduction', c='key')],
            [B('CLARITY AD (Phase 3) already completed', 'clinical decline slowed 27% at 18 months', c='a3')],
            [B('Traditional approval 6 Jul 2023', c='end')]]),
        gantt('Lecanemab: key dates', [('Accelerated approval', '6 Jan 2023', 2023.02, 2023.02, 3, 'AA'), ('Traditional approval', '6 Jul 2023', 2023.51, 2023.51, 3, 'converted')], 2022.8, 2023.8, [(2023, '2023'), (2023.5, 'mid-2023')]),
        [('Class', 'Anti-amyloid-β antibody, like aducanumab'), ('Confirmatory', 'CLARITY AD'), ('Outcome', 'Traditional approval 6 Jul 2023')],
        col('Lecanemab received accelerated approval on 6 January 2023 on amyloid reduction, as aducanumab had.'),
        col('The confirmatory Phase 3 CLARITY AD slowed cognitive and functional decline by 27% at 18 months compared with placebo.'),
        col('FDA converted the approval to traditional approval on 6 July 2023, six months after accelerated approval.'),
        [('The confirmatory trial was nearly done at AA.', 'This is the design FDORA now encourages.'),
         ('A single, clean positive trial beat two conflicting ones.', 'Contrast with EMERGE/ENGAGE.')],
        ('Effect size debate', 'The clinical meaningfulness of a 27% slowing and ARIA risk are still debated.'),
        ['FDA. FDA converts novel Alzheimer’s disease treatment to traditional approval (6 Jul 2023).', 'AJMC. Biogen abandons aducanumab, pivots focus to lecanemab (31 Jan 2024).'],
        h_basis='The basis for accelerated approval', h_conf='The confirmatory trial (CLARITY AD)')

    _c = [c1, c2, c3, c4]
    import re as _re
    _c = [add_story(x, NON[_re.search(r'id="([^"]+)"', x).group(1)]) for x in _c]
    c1, c2, c3, c4 = _c
    comp = part('compare', 'Part three · Across the cases', 'Four non-oncology cases compared',
        table(['Drug', 'Surrogate', 'Confirmatory evidence', 'Outcome', 'Lesson'], [
            ['Makena', 'Birth <37 weeks (intermediate)', 'PROLONG null', 'Withdrawn 2023', 'Replicate in the target population'],
            ['Aducanumab', 'Amyloid (biomarker)', 'Never completed', 'Discontinued 2024; EU refused', 'Conflicting Phase 3s'],
            ['Voxelotor', 'Haemoglobin', 'Harm signal post-approval', 'Withdrawn 2024', 'Surrogate missed harm'],
            ['Lecanemab', 'Amyloid (biomarker)', 'CLARITY AD positive', 'Traditional approval 2023', 'Confirmation in hand early']]) +
        '<h3>Oncology vs non-oncology accelerated approval</h3>' + col(
        'Oncology AAs mostly rest on response rate in single-arm trials, and failures usually come from survival or toxicity data in randomised trials. Non-oncology AAs more often rest on an intermediate endpoint or biomarker in a randomised trial, and failures come from non-replication or harm that the biomarker could not show. See <a href="rap-07.html">Module 7</a> for the oncology cases.'))

    body = part('primer', 'Part one · Primer', 'Surrogates outside cancer', primer) + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The cases</p></div>\n' + c1 + c2 + c3 + c4 + comp
    toc = [('primer', 'PART ONE', 'Primer', 'Replication probability calculator'), ('makena', 'CASE 1', 'Makena', 'Failed replication'), ('aducanumab', 'CASE 2', 'Aducanumab', 'Biomarker, conflicting trials'),
           ('voxelotor', 'CASE 3', 'Voxelotor', 'Harm after approval'), ('lecanemab', 'CASE 4', 'Lecanemab', 'Contrast: converted'), ('compare', 'PART THREE', 'Across the cases', 'Table and comparison')]
    body = STORY_CSS + body
    return page(8, 'Non-oncology AA case histories', 'MODULE 8 OF 10 · ACCELERATED APPROVAL · NON-ONCOLOGY', 'Accelerated Approval Outside Oncology: Surrogates on Trial',
                'Preterm birth, Alzheimer’s disease and sickle cell disease: three accelerated approvals that ended in withdrawal, each for a different reason, and one from the same class that converted within six months.',
                [('s1', 'Basis for approval'), ('s3', 'Confirmed'), ('s2', 'Failed / withdrawn')], toc, body, tool_js)
