import sys; sys.path.insert(0, './lib')
from tmd_rap import *
from stories import ONC

S = lambda doi, pmid: f' · doi:<a href="https://doi.org/{doi}">{doi}</a> · PMID {pmid}'
YT = lambda a, b: [(y, str(y)) for y in range(a, b + 1)]

def build():
    primer = col(
        '<b>Accelerated approval (AA)</b> lets FDA approve a drug for a serious condition on a surrogate or intermediate endpoint that is <i>reasonably likely</i> to predict clinical benefit. In oncology the surrogate is usually objective response rate (ORR) with duration of response from a single-arm trial, or progression-free survival (PFS). The price is a <b>confirmatory trial</b> that must show real benefit afterwards.',
        'Every case in this module follows the same arc: a promising early signal → accelerated approval → a confirmatory randomised trial → conversion, withdrawal or a contested middle ground. Reading the Phase 2 and Phase 3 results side by side shows <b>where the signal broke</b>: an underpowered comparison, an endpoint that did not translate into survival, a toxicity that only a randomised trial could reveal, or a confirmatory trial run in the wrong setting.',
        'Since FDORA (December 2022) FDA can require the confirmatory trial to be under way before approval and can withdraw faster. Of 167 oncology AA indications studied, 61% had converted and 19% had been withdrawn by August 2024 (eClinicalMedicine 2025).')
    primer += schem('The accelerated-approval arc', [
        [B('Early signal', 'single-arm ORR, or randomised Phase 2', c='a1')],
        [B('Accelerated approval', 'surrogate “reasonably likely” to predict benefit', c='key')],
        [B('Confirmatory randomised trial', 'PFS or OS against standard of care', c='a3')],
        [B('Converted', 'benefit confirmed', c='end'), B('Withdrawn', 'benefit not confirmed or harm', c='a2'), B('Contested', 'result uninterpretable; stays on AA', c='note')],
    ])
    primer += '<h3>Four ways the signal breaks</h3>' + steplist([
        ('Response did not mean survival.', 'Bevacizumab in breast cancer: PFS gains, no OS gain.'),
        ('A small randomised Phase 2 overstated the effect.', 'Olaratumab: OS HR 0.46 in 133 patients; HR 1.05 in 509.'),
        ('Harm only a randomised trial could see.', 'Melflufen and umbralisib: survival worse, or possibly worse, on the drug.'),
        ('Confirmatory trial in a different setting.', 'Copanlisib: positive with rituximab (CHRONOS-3), negative with chemoimmunotherapy (CHRONOS-4, the required trial).'),
    ])
    primer += '<h3>Single-arm evidence: how precise is a response rate?</h3>' + col(
        'An ORR of 31% in 97 patients sounds definite, but its exact 95% confidence interval runs from about 22% to 41%. The calculator gives the exact (Clopper–Pearson) interval and the probability of seeing at least that many responses if the true rate were only the historical rate — the same logic FDA reviewers use when a single-arm trial supports AA.')
    primer += '''
  <form class="calc tool" id="t7" onsubmit="return false" aria-label="Single-arm response rate">
    <p class="cgroup">Single-arm trial result</p>
    <div><label for="t7-x">Responders</label><input id="t7-x" type="number" min="0" step="1" value="30"></div>
    <div><label for="t7-n">Patients evaluated</label><input id="t7-n" type="number" min="1" step="1" value="97"></div>
    <div><label for="t7-p0">Historical (null) response rate, %</label><input id="t7-p0" type="number" min="0" max="99" step="1" value="15"></div>
    <div class="out full" id="t7-o" aria-live="polite"></div>
    <p class="note">Default: DREAMM-2, 2.5 mg/kg cohort, 30 of 97 responders. The 15% null is illustrative only.</p>
  </form>'''
    tool_js = r'''
  (function(){ if(!$('t7')) return;
    function run(){ var x=Math.round(num('t7-x')), n=Math.round(num('t7-n')), p0=num('t7-p0')/100, o=$('t7-o');
      if(!(n>0&&x>=0&&x<=n&&p0>=0&&p0<1)){ o.innerHTML='<p>Enter 0 ≤ responders ≤ patients, and a null rate below 100%.</p>'; return; }
      var ci=cp(x,n,0.95), pv=1-pbinom(x-1,n,p0);
      o.innerHTML='<div><b>'+pct(x/n,1)+'</b><span>observed ORR</span></div><div><b>'+pct(ci[0],1)+' – '+pct(ci[1],1)+'</b><span>exact 95% CI</span></div><div><b>'+(pv<0.0001?'&lt;0.0001':pv.toFixed(4))+'</b><span>one-sided P(≥'+x+' responses | ORR '+pct(p0,0)+')</span></div><div><b>'+(ci[0]>p0?'Yes':'No')+'</b><span>lower CI bound above null?</span></div>';
    }
    bindTool('t7', run);
  })();'''

    # ---------- Case 1 bevacizumab
    c1 = case('bev-breast', 1, 'Randomised Phase 3 on PFS → AA → OS not improved → revoked', 'Bevacizumab (Avastin) in metastatic breast cancer',
        'E2100: Miller K, et al. N Engl J Med 2007;357:2666–76' + S('10.1056/NEJMoa072113', 18160686) + ' · RIBBON-1: Robert NJ, et al. J Clin Oncol 2011' + S('10.1200/JCO.2010.28.0982', 21383283),
        [('E2100 PFS', '11.8 vs 5.9 mo', 'HR 0.60, n = 722'), ('E2100 OS', '26.7 vs 25.2 mo', 'HR 0.88, P = 0.16'), ('US AA', '22 Feb 2008', 'with paclitaxel, first line'), ('Revoked', '18 Nov 2011', 'Commissioner Hamburg')],
        schem('Bevacizumab breast: from PFS to revocation', [
            [B('E2100 (open-label Phase 3)', 'paclitaxel ± bevacizumab, n = 722', c='a1')],
            [B('AA 22 Feb 2008', 'PFS doubled; OS not improved', c='key')],
            [B('AVADO', 'docetaxel ± bevacizumab', c='a3'), B('RIBBON-1', 'n = 1,237; PFS HR 0.64–0.69; no OS difference', c='a3')],
            [B('ODAC 6–0 to withdraw (June 2011 hearing)', c='note')],
            [B('Indication revoked 18 Nov 2011', c='a2')]]),
        gantt('Bevacizumab breast cancer: key dates', [
            ('E2100 enrolment', 'Dec 2001 – May 2004', 2001.92, 2004.4, 1, '722 patients'),
            ('Publication', 'NEJM, Dec 2007', 2007.98, 2007.98, 'n', 'PFS HR 0.60'),
            ('Accelerated approval', '22 Feb 2008', 2008.14, 2008.14, 3, 'AA'),
            ('Confirmatory evidence', 'AVADO, RIBBON-1', 2009.0, 2011.0, 1, 'no OS gain'),
            ('Hearing', 'June 2011', 2011.49, 2011.49, 'n', 'ODAC 6–0'),
            ('Revocation', '18 Nov 2011', 2011.88, 2011.88, 2, 'withdrawn')], 2001, 2012.5, YT(2002, 2012)),
        [('Indication', 'First-line HER2-negative metastatic breast cancer, with paclitaxel'), ('Basis for AA', 'PFS in E2100 (open-label, randomised Phase 3), not a single-arm trial'),
         ('Confirmatory trials', 'AVADO (docetaxel) and RIBBON-1 (capecitabine or taxane/anthracycline)'), ('Outcome', 'Indication revoked 18 Nov 2011 after a two-day hearing (June 2011); drug stays approved for other cancers'),
         ('EU', 'EMA kept the paclitaxel combination ' + tv())],
        col('E2100 randomised 722 patients. PFS rose from 5.9 to 11.8 months (HR 0.60; P<0.001) and ORR from 21.2% to 36.9%. OS was similar: 26.7 vs 25.2 months (HR 0.88; P=0.16). Grade 3–4 hypertension (14.8%), proteinuria and cerebrovascular ischaemia were more common with bevacizumab.') +
        forest('PFS and OS hazard ratios', [('E2100 PFS', 'paclitaxel ± bev, n = 722', 0.60, None, None, 1), ('E2100 OS', 'P = 0.16', 0.88, None, None, 2),
            ('RIBBON-1 PFS, capecitabine', 'n = 615', 0.69, 0.56, 0.84, 1), ('RIBBON-1 PFS, taxane/anthracycline', 'n = 622', 0.64, 0.52, 0.80, 1)],
            lo=0.3, hi=1.5, ticks=[0.5, 0.75, 1, 1.25], note='E2100 confidence intervals are not stated in the abstract, so only point estimates are shown. RIBBON-1 found no significant OS difference in either cohort.', left='Favours bevacizumab', right='Favours control'),
        col('RIBBON-1 (1,237 patients, double-blind) confirmed a PFS gain but a smaller one: capecitabine cohort 5.7 → 8.6 months (HR 0.69), taxane/anthracycline cohort 8.0 → 9.2 months (HR 0.64). OS did not differ. The large E2100 effect was not reproduced, and no trial showed longer life.'),
        col('At a June 2011 hearing ODAC voted 6–0 to withdraw the indication. On 18 November 2011 Commissioner Margaret Hamburg revoked it in a 69-page decision, concluding the drug had not been shown to be safe and effective for this use.'),
        [('PFS alone was not enough.', 'In a disease with several later lines of therapy, a PFS gain without OS or quality-of-life benefit did not outweigh serious toxicity.'),
         ('Open-label first, blinded later.', 'The open-label E2100 effect shrank in the double-blind RIBBON-1.'),
         ('Divergence is possible.', 'Regulators can weigh the same trials differently; check each region’s label.')],
        ('Not a single-arm case', 'Here AA rested on a randomised trial; the surrogate was PFS, not response. The lesson is about the surrogate, not the design.'),
        ['Miller K, et al. N Engl J Med 2007;357:2666–76. doi:10.1056/NEJMoa072113', 'Robert NJ, et al. J Clin Oncol 2011. doi:10.1200/JCO.2010.28.0982', 'FDA. Withdrawn cancer accelerated approvals (accessed Dec 2026).'],
        h_basis='The trial behind approval (E2100, randomised Phase 3)', h_conf='Confirmatory trials (AVADO, RIBBON-1)')

    # ---------- Case 2 olaratumab
    c2 = case('olaratumab', 2, 'Randomised Phase 2 (OS HR 0.46) → AA + EU CMA → Phase 3 HR 1.05 → withdrawn', 'Olaratumab (Lartruvo) in soft-tissue sarcoma',
        'Phase 1b/2: Tap WD, et al. Lancet 2016;388:488–97' + S('10.1016/S0140-6736(16)30587-6', 27291997) + ' · ANNOUNCE: Tap WD, et al. JAMA 2020' + S('10.1001/jama.2020.1707', 32259228),
        [('Phase 2 OS', '26.5 vs 14.7 mo', 'HR 0.46, n = 133'), ('ANNOUNCE OS', '20.4 vs 19.7 mo', 'HR 1.05, n = 509'), ('US AA', '19 Oct 2016', 'EU CMA 9 Nov 2016'), ('Withdrawn', 'US 25 Feb 2020', 'EU revoked 22 Jul 2019')],
        schem('Olaratumab: from a small randomised signal to a null Phase 3', [
            [B('Phase 1b (n = 15) + randomised Phase 2 (n = 133)', 'doxorubicin ± olaratumab; 16 US sites', c='a1')],
            [B('US AA 19 Oct 2016 · EU CMA 9 Nov 2016', 'on the OS benefit (secondary endpoint)', c='key')],
            [B('ANNOUNCE Phase 3', 'double-blind, 110 sites, 25 countries, n = 509', c='a3')],
            [B('OS HR 1.05 (total STS); 0.95 (leiomyosarcoma)', c='a2')],
            [B('EU revoked 22 Jul 2019 · US withdrawn 25 Feb 2020', c='a2')]]),
        gantt('Olaratumab: key dates', [
            ('Phase 2 publication', 'Lancet, Jul 2016', 2016.58, 2016.58, 'n', 'OS HR 0.46'),
            ('US accelerated approval', '19 Oct 2016', 2016.8, 2016.8, 3, 'AA'),
            ('EU conditional MA', '9 Nov 2016', 2016.86, 2016.86, 3, 'CMA'),
            ('ANNOUNCE conduct', 'Sep 2015 – Dec 2018', 2015.7, 2018.93, 1, 'n = 509'),
            ('EU revocation', '22 Jul 2019', 2019.55, 2019.55, 2, 'revoked'),
            ('US withdrawal', '25 Feb 2020', 2020.15, 2020.15, 2, 'withdrawn')], 2015, 2020.8, YT(2015, 2020)),
        [('Indication', 'Advanced soft-tissue sarcoma, with doxorubicin, anthracycline-naive'), ('Phase 2 design', 'Randomised 1:1, open-label; primary endpoint PFS at two-sided α = 0.2'),
         ('Basis for AA', 'OS, a secondary endpoint, in the Phase 2'), ('Confirmatory', 'ANNOUNCE: dual primary OS in all STS and in leiomyosarcoma'), ('Outcome', 'Withdrawn in both regions')],
        col('In the Phase 2, 133 patients were randomised (66 vs 67). The primary endpoint, PFS, was 6.6 vs 4.1 months (HR 0.67; 0.44–1.02; P=0.0615), which met the trial’s lenient α of 0.2 but would not meet a conventional 0.05. OS, a secondary endpoint, was striking: 26.5 vs 14.7 months (HR 0.46; 0.30–0.71). ORR was 18.2% vs 11.9% (P=0.34).') +
        forest('Overall survival: Phase 2 vs Phase 3', [('Phase 2 (n = 133)', 'OS, secondary endpoint', 0.46, 0.30, 0.71, 1), ('ANNOUNCE, all STS (n = 509)', 'OS, primary', 1.05, 0.84, 1.30, 2), ('ANNOUNCE, leiomyosarcoma', 'OS, primary', 0.95, 0.69, 1.31, 2)],
               lo=0.2, hi=2.0, note='HRs with 95% CIs from the two publications.', left='Favours olaratumab', right='Favours placebo'),
        col('ANNOUNCE randomised 509 patients (258 vs 251), double-blind. Median OS was 20.4 vs 19.7 months (HR 1.05; 0.84–1.30) in all STS and 21.6 vs 21.9 months (HR 0.95) in leiomyosarcoma. The control arm lived far longer than the Phase 2 control arm (19.7 vs 14.7 months).'),
        col('The EU conditional marketing authorisation was revoked on 22 July 2019 and the US accelerated approval was withdrawn on 25 February 2020.'),
        [('A secondary endpoint in a small trial is fragile.', 'The OS effect came from 133 patients in an open-label trial designed with α = 0.2.'),
         ('The control arm underperformed.', 'A 14.7-month control median against 19.7 months in ANNOUNCE suggests chance or selection inflated the Phase 2 difference.'),
         ('Both regulators acted on the same Phase 3.', 'FDA and EMA had both granted early approval; both withdrew it.')],
        ('Hindsight', 'The Phase 2 effect was biologically plausible at the time; the failure shows why a randomised confirmatory trial matters even after a randomised Phase 2.'),
        ['Tap WD, et al. Lancet 2016;388:488–97. doi:10.1016/S0140-6736(16)30587-6', 'Tap WD, et al. JAMA 2020;323:1266–76. doi:10.1001/jama.2020.1707', 'EMA. Lartruvo EPAR (revoked 22 Jul 2019).', 'FDA. Withdrawn cancer accelerated approvals.'],
        h_basis='Phase 1b/2: the evidence behind approval', h_conf='Phase 3 (ANNOUNCE): the confirmatory test')

    # ---------- Case 3 belantamab
    c3 = case('belantamab', 3, 'Single-arm ORR → AA → Phase 3 PFS HR 1.03 → withdrawn → new Phase 3 → re-approved', 'Belantamab mafodotin (Blenrep) in multiple myeloma',
        'DREAMM-2: Lonial S, et al. Lancet Oncol 2020;21:207–21' + S('10.1016/S1470-2045(19)30788-0', 31859245) + ' · DREAMM-3: Dimopoulos MA, et al. Lancet Haematol 2023' + S('10.1016/S2352-3026(23)00243-0', 37793771) + ' · DREAMM-7: Hungria V, et al. N Engl J Med 2024' + S('10.1056/NEJMoa2405090', 38828933),
        [('DREAMM-2 ORR', '31%', '30/97 at 2.5 mg/kg'), ('DREAMM-3 PFS', 'HR 1.03', 'vs pom-dex, n = 325'), ('DREAMM-7 PFS', '36.6 vs 13.4 mo', 'HR 0.41, n = 494'), ('US status', 'Re-approved 23 Oct 2025', 'withdrawn 6 Feb 2023')],
        schem('Belantamab: fail, withdraw, redesign, return', [
            [B('DREAMM-2 (Phase 2, n = 196)', 'two doses randomised; ORR 31% at 2.5 mg/kg', c='a1')],
            [B('AA 5 Aug 2020', 'monotherapy, ≥4 prior therapies', c='key')],
            [B('DREAMM-3 (Phase 3, n = 325)', 'monotherapy vs pomalidomide-dexamethasone; PFS HR 1.03', c='a2')],
            [B('Withdrawn 6 Feb 2023', c='a2')],
            [B('DREAMM-7 (Phase 3, n = 494)', 'BVd vs DVd; PFS HR 0.41', c='a3')],
            [B('Approved 23 Oct 2025 with bortezomib-dexamethasone', 'despite 7–1 negative ODAC vote', c='end')]]),
        gantt('Belantamab: key dates', [
            ('DREAMM-2 enrolment', 'Jun 2018 – Jan 2019', 2018.46, 2019.0, 1, 'n = 196'),
            ('Accelerated approval', '5 Aug 2020', 2020.59, 2020.59, 3, 'AA'),
            ('DREAMM-3 enrolment', 'Apr 2020 – Apr 2022', 2020.25, 2022.3, 1, 'n = 325'),
            ('US withdrawal', '6 Feb 2023', 2023.1, 2023.1, 2, 'withdrawn'),
            ('DREAMM-7 publication', 'NEJM, Aug 2024', 2024.58, 2024.58, 'n', 'HR 0.41'),
            ('Re-approval', '23 Oct 2025', 2025.81, 2025.81, 3, 'BVd')], 2018, 2026.3, YT(2018, 2026)),
        [('First indication', 'Relapsed/refractory myeloma after ≥4 therapies, monotherapy (AA)'), ('Key toxicity', 'Keratopathy (ocular); grade 3–4 in 27% at 2.5 mg/kg in DREAMM-2'),
         ('Confirmatory', 'DREAMM-3: superiority vs pomalidomide-dexamethasone, primary PFS'), ('Second chance', 'DREAMM-7 (and DREAMM-8) combinations in earlier lines'), ('Current US status', 'Approved with bortezomib-dexamethasone, 23 Oct 2025')],
        col('DREAMM-2 randomised 196 heavily pretreated patients (refractory to an IMiD and a proteasome inhibitor, refractory or intolerant to anti-CD38) to 2.5 or 3.4 mg/kg. ORR was 31% (30/97) and 34% (34/99). The trial also served as dose selection: the lower dose had similar activity and was chosen. Grade 3–4 keratopathy occurred in 27% and 21%.') +
        bars('Response and PFS across the programme', [(None, [('DREAMM-2 ORR, 2.5 mg/kg', 31, 1, None, '30/97'), ('DREAMM-2 ORR, 3.4 mg/kg', 34, 1, None, '34/99')])], xmax=50, unit='%', step=10, note='ORR from DREAMM-2 (IRC-assessed).'),
        col('DREAMM-3 randomised 325 patients 2:1 to belantamab monotherapy or pomalidomide-dexamethasone. Median PFS was numerically longer (11.2 vs 7.0 months) but the hazard ratio was 1.03 (0.72–1.47; P=0.56), so the trial failed its primary endpoint.') +
        forest('PFS hazard ratios: monotherapy vs combination', [('DREAMM-3, monotherapy', 'vs pom-dex, n = 325', 1.03, 0.72, 1.47, 2), ('DREAMM-7, with bortezomib-dex', 'vs dara-bortezomib-dex, n = 494', 0.41, 0.31, 0.53, 1)],
               lo=0.2, hi=2.0, left='Favours belantamab', right='Favours comparator'),
        col('At FDA’s request GSK withdrew the US indication; the withdrawal took effect on 6 Feb 2023. GSK then ran DREAMM-7: belantamab-bortezomib-dexamethasone (BVd) vs daratumumab-bortezomib-dexamethasone (DVd) after ≥1 prior line. Median PFS was 36.6 vs 13.4 months (HR 0.41; 0.31–0.53); ocular events occurred in 79% vs 29%. FDA approved BVd on 23 October 2025 although ODAC had voted 7–1 against.'),
        [('Monotherapy in late lines was the weak spot.', 'The same drug failed alone and succeeded in combination earlier in the disease.'),
         ('Withdrawal need not be the end.', 'A redesigned Phase 3 brought the drug back with a different indication and comparator.'),
         ('Toxicity shapes the benefit–risk debate.', 'Ocular events drove the negative ODAC vote even with a large PFS gain.')],
        ('Open question', 'OS maturity and ocular-toxicity management remain central to how the 2025 approval is judged.'),
        ['Lonial S, et al. Lancet Oncol 2020;21:207–21. doi:10.1016/S1470-2045(19)30788-0', 'Dimopoulos MA, et al. Lancet Haematol 2023;10:e801–12. doi:10.1016/S2352-3026(23)00243-0', 'Hungria V, et al. N Engl J Med 2024;391:393–407. doi:10.1056/NEJMoa2405090', 'FDA. Withdrawn cancer accelerated approvals.'])

    # ---------- Case 4 melflufen
    c4 = case('melflufen', 4, 'Single-arm ORR 29% → AA → Phase 3 PFS better but OS worse → first FDORA withdrawal', 'Melphalan flufenamide (Pepaxto) in multiple myeloma',
        'HORIZON: Richardson PG, et al. J Clin Oncol 2021;39:757–67' + S('10.1200/JCO.20.02259', 33296242) + ' · OCEAN: Schjesvold FH, et al. Lancet Haematol 2022;9:e98–110' + S('10.1016/S2352-3026(21)00381-1', 35032434),
        [('HORIZON ORR', '29%', 'n = 157, median 5 prior lines'), ('OCEAN PFS', 'HR 0.79', '6.8 vs 4.9 mo'), ('OCEAN OS', 'HR 1.10', '19.8 vs 25.0 mo'), ('Withdrawn', '23 Feb 2024', 'first under FDORA')],
        schem('Melflufen: a PFS win with a survival warning', [
            [B('HORIZON (single-arm Phase 2, n = 157)', 'ORR 29%; triple-class refractory 76%', c='a1')],
            [B('AA 26 Feb 2021', c='key')],
            [B('OCEAN (Phase 3, n = 495)', 'vs pomalidomide-dexamethasone', c='a3')],
            [B('PFS HR 0.79 (met)', c='end'), B('OS HR 1.10 (worse, not significant)', c='a2')],
            [B('ODAC 14–2 unfavourable · withdrawn 23 Feb 2024', c='a2')]]),
        gantt('Melflufen: key dates', [
            ('OCEAN enrolment', 'Jun 2017 – Sep 2020', 2017.45, 2020.67, 1, 'n = 495'),
            ('Accelerated approval', '26 Feb 2021', 2021.15, 2021.15, 3, 'AA'),
            ('OCEAN publication', 'Lancet Haematol 2022', 2022.08, 2022.08, 'n', 'OS HR 1.10'),
            ('Withdrawal', '23 Feb 2024', 2024.14, 2024.14, 2, 'FDORA')], 2017, 2024.8, YT(2017, 2024)),
        [('Indication (AA)', 'RRMM after ≥4 lines, refractory to a PI, an IMiD and an anti-CD38 antibody, with dexamethasone'), ('HORIZON safety', 'Grade ≥3 AEs 96%: neutropenia 79%, thrombocytopenia 76%'),
         ('Confirmatory', 'OCEAN: head-to-head vs pom-dex, lenalidomide-refractory, 2–4 prior lines; primary PFS by IRC'), ('Outcome', 'Withdrawn 23 Feb 2024; first use of FDORA expedited procedures')],
        col('HORIZON treated 157 patients (median five prior lines; 76% triple-class refractory; 35% extramedullary disease). ORR was 29% (26% in triple-class refractory); median DOR 5.5 months, PFS 4.2 months, OS 11.6 months. Toxicity was mainly haematological.'),
        forest('OCEAN: PFS and OS', [('PFS (primary)', '6.8 vs 4.9 months', 0.79, 0.64, 0.98, 1), ('OS (secondary)', '19.8 vs 25.0 months', 1.10, 0.85, 1.44, 2)], lo=0.4, hi=2.0, left='Favours melflufen', right='Favours pom-dex') +
        col('OCEAN randomised 495 patients (246 vs 249). PFS met its endpoint (HR 0.79; P=0.032) but median OS was 5 months shorter on melflufen (19.8 vs 25.0 months; HR 1.10). Grade 3–4 thrombocytopenia occurred in 63% vs 11%.'),
        col('FDA judged that the OS signal meant benefit–risk was not favourable. ODAC voted 14–2 against, and the approval was withdrawn on 23 February 2024, the first withdrawal completed under FDORA’s expedited procedures.'),
        [('Single-arm trials cannot show survival harm.', 'Only a randomised trial revealed the OS imbalance.'),
         ('A positive primary endpoint is not the whole story.', 'FDA weighed OS even though it was secondary and not significant.'),
         ('FDORA made withdrawal faster.', 'The process took about two years from the Phase 3 publication.')],
        ('OS interpretation', 'The OS difference was not statistically significant; regulators treated it as a safety signal, not proof of harm.'),
        ['Richardson PG, et al. J Clin Oncol 2021;39:757–67. doi:10.1200/JCO.20.02259', 'Schjesvold FH, et al. Lancet Haematol 2022;9:e98–110. doi:10.1016/S2352-3026(21)00381-1', 'FDA. Withdrawn cancer accelerated approvals.'])

    # ---------- Case 5 umbralisib
    c5 = case('umbralisib', 5, 'Single-arm ORR → AA → safety signal in a different-disease Phase 3 → withdrawn', 'Umbralisib (Ukoniq) in marginal zone and follicular lymphoma',
        'FDA approval announcement, 5 Feb 2021 · FDA Drug Safety Communications, 3 Feb 2022 and 1 Jun 2022 · Federal Register 2022-11631',
        [('MZL ORR', '49%', 'n = 69, CR 16%'), ('FL ORR', '43%', 'n = 117, CR 3%'), ('US AA', '5 Feb 2021', 'PI3Kδ / CK1ε inhibitor'), ('Withdrawn', '1 Jun 2022', 'possible increased risk of death')],
        schem('Umbralisib: a signal from another trial', [
            [B('UTX-TGR-205 (UNITY-NHL), single-arm cohorts', 'MZL n = 69; FL n = 117', c='a1')],
            [B('AA 5 Feb 2021', 'MZL after anti-CD20; FL after ≥3 lines', c='key')],
            [B('UNITY-CLL (Phase 3, CLL)', 'umbralisib + ublituximab vs control', c='a3')],
            [B('Possible increased risk of death; more serious AEs', c='a2')],
            [B('Withdrawn 1 Jun 2022', c='a2')]]),
        gantt('Umbralisib: key dates', [
            ('Accelerated approval', '5 Feb 2021', 2021.1, 2021.1, 3, 'AA'),
            ('FDA safety communication', '3 Feb 2022', 2022.09, 2022.09, 'n', 'investigating'),
            ('CLL application withdrawn', '15 Apr 2022', 2022.29, 2022.29, 'n', 'sponsor'),
            ('Approval withdrawn', '1 Jun 2022', 2022.42, 2022.42, 2, 'withdrawn')], 2020.8, 2022.8, [(2021, '2021'), (2021.5, 'mid-2021'), (2022, '2022'), (2022.5, 'mid-2022')]),
        [('Indications', 'Relapsed/refractory MZL (≥1 anti-CD20 regimen); FL (≥3 lines)'), ('Dose', '800 mg orally once daily'), ('Basis', 'ORR and DOR by independent review'),
         ('Signal source', 'UNITY-CLL, a randomised trial in a different disease'), ('Outcome', 'FDA withdrew approval 1 Jun 2022; sponsor withdrew the drug')],
        col('In single-arm cohorts of one trial, ORR was 49% in MZL (95% CI 37.0–61.6; CR 16%; median DOR not reached) and 43% in FL (33.6–52.2; CR 3%; median DOR 11.1 months).') +
        bars('Response rates supporting AA', [(None, [('Marginal zone lymphoma (n = 69)', 49, 1, None, 'CR 16%'), ('Follicular lymphoma (n = 117)', 43, 1, None, 'CR 3%')])], xmax=75, unit='%', step=25),
        col('The decisive data did not come from a lymphoma confirmatory trial. UNITY-CLL, a randomised Phase 3 of umbralisib with ublituximab in CLL, showed a possible increased risk of death and more serious adverse events on the combination. FDA considered these data to have implications for the MZL and FL uses.'),
        col('FDA issued a safety communication on 3 Feb 2022, the sponsor withdrew its CLL application in April 2022, and on 1 June 2022 FDA withdrew approval because updated UNITY-CLL findings “continued to show a possible increased risk of death”.'),
        [('Randomised data from any indication count.', 'A safety signal in CLL ended the lymphoma approvals.'),
         ('Class history matters.', 'Two PI3Kδ-pathway drugs in this module (umbralisib, copanlisib) lost their accelerated approvals.'),
         ('Response rates say nothing about mortality.', 'Single-arm cohorts could not detect the problem.')],
        ('Attribution', 'UNITY-CLL tested a combination; the excess deaths could not be attributed to umbralisib alone with certainty.'),
        ['FDA. FDA grants accelerated approval to umbralisib for MZL and FL (5 Feb 2021).', 'FDA Drug Safety Communication, 1 Jun 2022: Ukoniq approval withdrawn due to safety concerns.', 'Federal Register 2022-11631 (ODAC notice).'],
        h_basis='Phase 2 (single-arm cohorts): the evidence behind approval', h_conf='Randomised evidence: where the signal came from')

    # ---------- Case 6 copanlisib
    c6 = case('copanlisib', 6, 'Single-arm ORR → AA → a positive Phase 3 (wrong one) and a negative required Phase 3 → withdrawn', 'Copanlisib (Aliqopa) in follicular lymphoma',
        'CHRONOS-1: Dreyling M, et al. Am J Hematol 2020' + S('10.1002/ajh.25711', 31868245) + ' · CHRONOS-3: Matasar MJ, et al. Lancet Oncol 2021;22:678–89' + S('10.1016/S1470-2045(21)00145-5', 33848462) + ' · Bayer statement, 13 Nov 2023',
        [('CHRONOS-1 ORR (FL)', '58.7%', 'n = 104 FL of 142'), ('CHRONOS-3 PFS', 'HR 0.52', 'with rituximab, n = 458'), ('CHRONOS-4', 'Missed PFS', 'with chemoimmunotherapy'), ('Withdrawn', '18 Mar 2024', 'announced 13 Nov 2023')],
        schem('Copanlisib: confirmed in one setting, required in another', [
            [B('CHRONOS-1 (single-arm Phase 2, n = 142)', 'FL ORR 58.7%', c='a1')],
            [B('AA 14 Sep 2017', 'relapsed FL after ≥2 therapies', c='key')],
            [B('CHRONOS-3: + rituximab', 'PFS HR 0.52 (positive)', c='a3'), B('CHRONOS-4: + R-bendamustine / R-CHOP', 'required confirmatory; PFS not improved', c='a2')],
            [B('Bayer withdraws NDA (13 Nov 2023) · effective 18 Mar 2024', c='a2')]]),
        gantt('Copanlisib: key dates', [
            ('Accelerated approval', '14 Sep 2017', 2017.7, 2017.7, 3, 'AA'),
            ('CHRONOS-3 enrolment', 'Aug 2015 – Dec 2019', 2015.6, 2019.96, 1, 'n = 458'),
            ('CHRONOS-3 publication', 'Lancet Oncol 2021', 2021.35, 2021.35, 'n', 'HR 0.52'),
            ('CHRONOS-4 result / withdrawal announced', '13 Nov 2023', 2023.87, 2023.87, 2, 'missed PFS'),
            ('Withdrawal effective', '18 Mar 2024', 2024.21, 2024.21, 2, 'withdrawn')], 2015, 2024.8, YT(2015, 2024)),
        [('Indication', 'Relapsed FL after ≥2 systemic therapies (IV, days 1, 8, 15)'), ('Basis', 'CHRONOS-1 ORR'), ('Required confirmatory', 'CHRONOS-4 (NCT02626455): copanlisib + standard chemoimmunotherapy'),
         ('Other Phase 3', 'CHRONOS-3: copanlisib + rituximab, positive'), ('Outcome', 'Voluntary withdrawal after CHRONOS-4 missed its primary endpoint')],
        col('CHRONOS-1 enrolled 142 patients with relapsed indolent lymphoma (104 FL). ORR in FL was 58.7% (95% CI 48.6–68.2); in the 2-year update ORR across histologies was 60.6%, median DOR 14.1 months and PFS 12.5 months. Transient hyperglycaemia (50%) and hypertension (30%) were common.'),
        forest('Phase 3 results', [('CHRONOS-3: + rituximab', 'vs placebo + rituximab, n = 458', 0.52, 0.39, 0.69, 1)], lo=0.2, hi=2.0, left='Favours copanlisib', right='Favours control',
               note='CHRONOS-4 hazard ratio was not published in the sources checked; Bayer reported that the primary PFS endpoint was not met.') +
        col('CHRONOS-3 (double-blind, 458 patients) showed PFS 21.5 vs 13.8 months (HR 0.52). But FDA had tied the AA to CHRONOS-4, which added copanlisib to rituximab-bendamustine or R-CHOP. In November 2023 Bayer reported that CHRONOS-4 did not show a PFS benefit over chemoimmunotherapy alone.'),
        col('Bayer agreed with FDA to withdraw the NDA (announced 13 Nov 2023); the FDA list shows the withdrawal effective 18 Mar 2024. A positive Phase 3 in a different combination did not rescue the indication.'),
        [('The confirmatory trial is a contract.', 'FDA named CHRONOS-4; a different positive trial did not substitute.'),
         ('Add-on to intensive chemotherapy is a hard test.', 'Adding to R-CHOP or R-bendamustine leaves little room for benefit and more room for toxicity.'),
         ('Pick the confirmatory setting carefully.', 'Choose a design that matches the approved population and is likely to be interpretable.')],
        ('CHRONOS-3 regulatory use', 'Whether CHRONOS-3 could have supported a separate indication is not addressed in the sources checked ' + tv() + '.'),
        ['Dreyling M, et al. Am J Hematol 2020;95:362–71. doi:10.1002/ajh.25711', 'Matasar MJ, et al. Lancet Oncol 2021;22:678–89. doi:10.1016/S1470-2045(21)00145-5', 'Bayer. Bayer provides update on Aliqopa (13 Nov 2023).', 'FDA. Withdrawn cancer accelerated approvals.'])

    # ---------- Case 7 sotorasib
    c7 = case('sotorasib', 7, 'Single-arm ORR → AA → Phase 3 PFS HR 0.66 judged uninterpretable → CRL; stays on AA', 'Sotorasib (Lumakras) in KRAS G12C NSCLC',
        'CodeBreaK 100: Skoulidis F, et al. N Engl J Med 2021;384:2371–81' + S('10.1056/NEJMoa2103695', 34096690) + ' · CodeBreaK 200: de Langen AJ, et al. Lancet 2023;401:733–46' + S('10.1016/S0140-6736(23)00221-0', 36764316),
        [('CodeBreaK 100 ORR', '37.1%', '46/124 (FDA label 36%)'), ('CodeBreaK 200 PFS', '5.6 vs 4.5 mo', 'HR 0.66, n = 345'), ('ODAC', '10–2', 'PFS not reliably interpretable'), ('Status', 'CRL; new PMR', 'due Feb 2028')],
        schem('Sotorasib: a contested conversion', [
            [B('CodeBreaK 100 (single-arm Phase 2)', 'n = 126; ORR 37.1%', c='a1')],
            [B('AA 28 May 2021 · 960 mg', 'PMR: compare 960 vs 240 mg', c='key')],
            [B('CodeBreaK 200 (Phase 3, n = 345)', 'vs docetaxel; PFS HR 0.66; no OS difference', c='a3')],
            [B('ODAC 10–2: PFS cannot be reliably interpreted (5 Oct 2023)', c='note')],
            [B('CRL for full approval; remains on AA with new PMR', c='note')]]),
        gantt('Sotorasib: key dates', [
            ('Accelerated approval', '28 May 2021', 2021.41, 2021.41, 3, 'AA'),
            ('CodeBreaK 200 enrolment', 'Jun 2020 – Apr 2021', 2020.42, 2021.32, 1, 'n = 345'),
            ('CodeBreaK 200 publication', 'Lancet, Feb 2023', 2023.1, 2023.1, 'n', 'HR 0.66'),
            ('ODAC', '5 Oct 2023', 2023.76, 2023.76, 'n', '10–2'),
            ('Complete response letter', 'reported Jan 2024', 2024.0, 2024.0, 2, 'CRL'),
            ('New confirmatory PMR due', 'Feb 2028', 2028.1, 2028.1, 'n', 'PMR')], 2020, 2028.6, YT(2020, 2028)),
        [('Indication (AA)', 'KRAS G12C NSCLC after ≥1 systemic therapy'), ('Basis', 'ORR 36% (BICR), median DOR 10 months (FDA)'), ('Confirmatory', 'CodeBreaK 200: open-label vs docetaxel; primary PFS by BICR'),
         ('FDA concern', 'Early crossover and other study-conduct issues suggesting possible systemic bias'), ('Status', 'Not withdrawn as of Dec 2026 FDA list; CRL and a new PMR')],
        col('CodeBreaK 100 enrolled 126 patients, 81% previously treated with platinum and a PD-(L)1 inhibitor. In 124 evaluable patients ORR was 37.1% (28.6–46.2), median DOR 11.1 months, PFS 6.8 months and OS 12.5 months.'),
        forest('CodeBreaK 200 primary endpoint', [('PFS by BICR', '5.6 vs 4.5 months, n = 345', 0.66, 0.51, 0.86, 1)], lo=0.3, hi=1.5, ticks=[0.5, 0.75, 1, 1.25], left='Favours sotorasib', right='Favours docetaxel') +
        col('CodeBreaK 200 randomised 345 patients (171 vs 174). It met its primary endpoint (HR 0.66; P=0.0017), with fewer grade ≥3 events (33% vs 40%), but the median PFS difference was about one month and OS did not differ. FDA reviewers raised early crossover before BICR-confirmed progression and other conduct issues.'),
        col('ODAC voted 10–2 on 5 October 2023 that PFS by BICR could not be reliably interpreted. FDA issued a complete response letter for full approval and a new post-marketing requirement due by February 2028. The accelerated approval stays in place.'),
        [('“Positive” is not the same as “interpretable”.', 'Study conduct in an open-label trial can undermine a statistically significant result.'),
         ('Crossover and assessment timing matter.', 'Patients leaving docetaxel before confirmed progression complicated the PFS comparison.'),
         ('Not every failed conversion means withdrawal.', 'FDA kept the AA while asking for more evidence.')],
        ('Evolving', 'Status may change once the new confirmatory study reports.'),
        ['Skoulidis F, et al. N Engl J Med 2021;384:2371–81. doi:10.1056/NEJMoa2103695', 'de Langen AJ, et al. Lancet 2023;401:733–46. doi:10.1016/S0140-6736(23)00221-0', 'FDA ODAC summary minutes, 5 Oct 2023.'])

    # ---------- Case 8 osimertinib
    c8 = case('osimertinib', 8, 'Single-arm ORR → AA → Phase 3 PFS HR 0.30 → regular approval in 16 months', 'Osimertinib (Tagrisso) in EGFR T790M NSCLC · a successful conversion',
        'AURA3: Mok TS, et al. N Engl J Med 2017;376:629–40' + S('10.1056/NEJMoa1612674', 27959700) + ' · FDA approval page (30 Mar 2017)',
        [('AA basis', 'ORR 59%', '411 patients, 2 single-arm trials'), ('AURA3 PFS', '10.1 vs 4.4 mo', 'HR 0.30, n = 419'), ('US AA', '13 Nov 2015', ''), ('Regular approval', '30 Mar 2017', '~16 months later')],
        schem('Osimertinib: the model conversion', [
            [B('Two single-arm trials', 'ORR 59%, n = 411', c='a1')],
            [B('AA 13 Nov 2015', c='key')],
            [B('AURA3 (Phase 3, n = 419) already running', 'vs platinum-pemetrexed; PFS HR 0.30', c='a3')],
            [B('Regular approval 30 Mar 2017', c='end')]]),
        gantt('Osimertinib: key dates', [
            ('Accelerated approval', '13 Nov 2015', 2015.87, 2015.87, 3, 'AA'),
            ('AURA3 publication', 'NEJM, Feb 2017', 2017.13, 2017.13, 'n', 'HR 0.30'),
            ('Regular approval', '30 Mar 2017', 2017.24, 2017.24, 3, 'converted')], 2015.5, 2017.6, [(2016, '2016'), (2017, '2017')]),
        [('Indication', 'Metastatic EGFR T790M+ NSCLC after EGFR TKI'), ('Basis', 'ORR 59% in 411 patients'), ('Confirmatory', 'AURA3, randomised 2:1, open-label, investigator PFS primary'), ('Outcome', 'Regular approval 30 Mar 2017')],
        col('Accelerated approval rested on an ORR of 59% among 411 patients in two single-arm trials, in a biomarker-selected population with a clear mechanism of resistance.'),
        forest('AURA3', [('PFS (investigator)', '10.1 vs 4.4 months', 0.30, 0.23, 0.41, 1), ('PFS, CNS metastases (n = 144)', '8.5 vs 4.2 months', 0.32, 0.21, 0.49, 1)], lo=0.1, hi=1.5, ticks=[0.25, 0.5, 1], left='Favours osimertinib', right='Favours chemotherapy') +
        col('AURA3 randomised 419 patients 2:1. PFS was 10.1 vs 4.4 months (HR 0.30), ORR 71% vs 31%, and grade ≥3 adverse events 23% vs 47%.'),
        col('FDA granted regular approval on 30 March 2017, about 16 months after accelerated approval.'),
        [('The confirmatory trial was already running.', 'That is exactly what FDORA now encourages.'),
         ('Large effect, clear biology.', 'A biomarker-defined population with a big response effect converts easily.'),
         ('Compare with the failures.', 'Small effects, late confirmation and toxicity were absent here.')],
        ('Crossover', 'AURA3 allowed crossover, so OS comparisons are confounded; PFS was the agreed endpoint.'),
        ['Mok TS, et al. N Engl J Med 2017;376:629–40. doi:10.1056/NEJMoa1612674', 'FDA. Osimertinib (Tagrisso) approval, 30 Mar 2017.'])

    _c = [c1, c2, c3, c4, c5, c6, c7, c8]
    import re as _re
    _c = [add_story(x, ONC[_re.search(r'id="([^"]+)"', x).group(1)]) for x in _c]
    c1, c2, c3, c4, c5, c6, c7, c8 = _c
    comp = part('compare', 'Part three · Across the cases', 'Eight oncology accelerated approvals compared',
        table(['Drug', 'AA basis', 'Confirmatory result', 'Outcome', 'Main reason'], [
            ['Bevacizumab (breast)', 'PFS, Phase 3', 'PFS smaller, no OS gain', 'Revoked 2011', 'Surrogate did not translate'],
            ['Olaratumab', 'OS, randomised Phase 2 (n = 133)', 'OS HR 1.05', 'Withdrawn 2019/2020', 'Small-trial effect overstated'],
            ['Belantamab', 'ORR 31%', 'PFS HR 1.03 (mono)', 'Withdrawn 2023; re-approved 2025', 'Wrong setting; redesigned'],
            ['Melflufen', 'ORR 29%', 'PFS HR 0.79, OS HR 1.10', 'Withdrawn 2024', 'Survival signal'],
            ['Umbralisib', 'ORR 43–49%', 'Death signal (CLL trial)', 'Withdrawn 2022', 'Safety'],
            ['Copanlisib', 'ORR 58.7%', 'CHRONOS-4 negative', 'Withdrawn 2024', 'Required trial failed'],
            ['Sotorasib', 'ORR 36%', 'PFS HR 0.66, uninterpretable', 'CRL; still AA', 'Study conduct'],
            ['Osimertinib', 'ORR 59%', 'PFS HR 0.30', 'Converted 2017', 'Large effect, trial already running']]) +
        '<h3>Before you rely on an accelerated approval · a checklist</h3>' + steplist([
            ('Is the confirmatory trial under way?', 'FDORA lets FDA require it.'), ('Does it test the approved setting?', 'Copanlisib shows the risk of a mismatch.'),
            ('Is OS being collected cleanly?', 'Melflufen and umbralisib show why.'), ('Is the effect large?', 'Osimertinib vs olaratumab.'), ('Is the design blinded or BICR-protected?', 'Sotorasib shows what open-label conduct issues can do.')]))

    body = part('primer', 'Part one · Primer', 'How accelerated approval succeeds or fails', primer) + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The cases</p></div>\n' + c1 + c2 + c3 + c4 + c5 + c6 + c7 + c8 + comp
    toc = [('primer', 'PART ONE', 'Primer', 'The AA arc and a response-rate calculator'), ('bev-breast', 'CASE 1', 'Bevacizumab', 'PFS without OS'), ('olaratumab', 'CASE 2', 'Olaratumab', 'Phase 2 overstated'),
           ('belantamab', 'CASE 3', 'Belantamab', 'Withdrawn, then back'), ('melflufen', 'CASE 4', 'Melflufen', 'OS signal; FDORA'), ('umbralisib', 'CASE 5', 'Umbralisib', 'Safety from another trial'),
           ('copanlisib', 'CASE 6', 'Copanlisib', 'Wrong confirmatory setting'), ('sotorasib', 'CASE 7', 'Sotorasib', 'Contested conversion'), ('osimertinib', 'CASE 8', 'Osimertinib', 'Model conversion'), ('compare', 'PART THREE', 'Across the cases', 'Table and checklist')]
    body = STORY_CSS + body
    return page(7, 'Oncology AA case histories', 'MODULE 7 OF 10 · ACCELERATED APPROVAL · ONCOLOGY', 'Accelerated Approval in Oncology: The Full Story of Each Case',
                'Eight cancer drugs followed from the early trial that won accelerated approval to the confirmatory trial that decided their fate: six failures of different kinds, one contested result and one model conversion.',
                [('s1', 'Basis for approval'), ('s3', 'Confirmed / approved'), ('s2', 'Failed / withdrawn')], toc, body, tool_js)
