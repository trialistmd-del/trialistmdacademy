from tmd_md import *  # noqa

TOOL_JS = r'''
  bindTool('alloc', function(){
    var k=num('al-k'), n=num('al-n');
    if(!(k>0&&n>0)){ $('al-out').innerHTML=''; return; }
    var eff=4*k/Math.pow(1+k,2), need=n/eff, nA=need*k/(1+k), nB=need/(1+k);
    $('al-out').innerHTML='<div class="hi"><b>'+(eff*100).toFixed(1)+'%</b><span>Statistical efficiency vs 1:1</span></div>'+
      '<div><b>'+Math.ceil(need)+'</b><span>Total patients for the same power</span></div>'+
      '<div><b>'+Math.ceil(nA)+' : '+Math.ceil(nB)+'</b><span>Experimental : control</span></div>'+
      '<div><b>+'+Math.ceil(need-n)+'</b><span>Extra patients needed</span></div>';
  });
'''


def build():
    toc = [('why', '01', 'Why and how we randomise', 'Balance, concealment, sequence'),
           ('methods', '02', 'Simple, block and stratified', 'The everyday methods'),
           ('mini', '03', 'Minimisation', 'Balancing many factors at once'),
           ('unequal', '04', 'Unequal allocation', '2:1 and the multi-arm √k rule'),
           ('calc', '05', 'Calculator', 'What does 2:1 cost?'),
           ('trials', '06', 'Real trials', 'TB-PRACTECAL and MAMS-TB'),
           ('traps', '07', 'Traps and checklist', 'Where randomisation breaks')]
    body = part('why', 'Introduction', 'Why and how we randomise',
        col('<p>Randomisation does two jobs. It removes the investigator\'s choice of who gets which treatment, so selection bias cannot creep in, and it balances <b>known and unknown</b> prognostic factors between arms on average, so any difference in outcome can be attributed to treatment or chance. Every other design in this course is built on it.</p>',
            '<p>Three separate things are often confused. The <b>sequence</b> is the random list of allocations. <b>Allocation concealment</b> means nobody enrolling a patient can know or influence the next allocation (central web or interactive response systems, IWRS/IRT). <b>Blinding</b> hides the allocation after it is made. A trial can be randomised and concealed but open-label, as in most surgical trials.</p>'),
        schem('From eligible patient to allocation', [
            [B('Eligible, consented patient', 'baseline data entered', c='key')],
            [B('Central system (IWRS/IRT)', 'checks stratum or minimisation factors', c='end')],
            [B('Arm A', 'allocation revealed only now', c='a1'), B('Arm B', 'allocation revealed only now', c='a2')]]),
        callout('<b>Concealment matters more than people think.</b> Meta-epidemiological studies of trials with inadequate allocation concealment found larger apparent treatment effects than in adequately concealed trials (Schulz et al., JAMA 1995).'))
    body += part('methods', 'Methods', 'Simple, permuted-block and stratified randomisation',
        table(['Method', 'How it works', 'Strength', 'Weakness'], [
            ['Simple', 'Each patient allocated by an independent coin toss (or computer equivalent)', 'Completely unpredictable', 'Chance imbalance in arm size and in prognostic factors, a real risk in trials under about 200 patients'],
            ['Permuted blocks', 'Within each block of, say, 4 (AABB, ABAB…) the arms are equal', 'Arm sizes stay balanced throughout recruitment', 'With fixed, known block sizes the last allocation in a block can be guessed: use randomly varying block sizes'],
            ['Stratified (blocked within strata)', 'A separate block list for each stratum, e.g. site × disease stage', 'Balances the few factors that matter most', 'Too many strata (factors × levels) leaves many half-filled blocks and the balance is lost'],
            ['Minimisation', 'Each new patient goes to the arm that minimises total imbalance across several factors, usually with a random element', 'Balances many factors even in small trials', 'Partly deterministic; needs a central system; analysis should adjust for the factors used']]),
        col('<p><b>Rule of thumb.</b> Stratify on centre (or region) and on one or two strong prognostic factors only, and include the stratification factors as covariates in the primary analysis (ICH E9). A stratified log-rank test or Cox model is the time-to-event equivalent.</p>'))
    body += part('mini', 'Many factors', 'Minimisation: balancing several factors at once',
        col('<p>Minimisation (Taves 1974; Pocock and Simon 1975) is not random in its pure form. For each new patient the system counts, for every factor level the patient has, how many patients already in each arm share that level, sums the counts per arm, and assigns the patient to the arm with the smaller total. Most trials add a random element, assigning to the preferred arm with probability 0.7–0.8, so the next allocation is not fully predictable.</p>'),
        worked('A worked minimisation step', [
            'Factors: sex, age group and site. The new patient is a woman, aged ≥65, at site 3. So far, among women: 12 in A, 10 in B; aged ≥65: 8 in A, 9 in B; site 3: 5 in A, 5 in B.',
            'Totals: A = 12 + 8 + 5 = 25; B = 10 + 9 + 5 = 24. Arm B has the smaller total, so B is preferred and is assigned with probability 0.8 (a weighted coin), A with 0.2.']),
        col('<p>Regulators accept minimisation, though EMA guidance has historically asked sponsors to justify deterministic schemes and to adjust the analysis for the factors used. It is common in academic multi-arm trials, where many factors and small arms make stratified blocks impractical.</p>'))
    body += part('unequal', 'Allocation ratio', 'Unequal allocation: 2:1 and the multi-arm √k rule',
        col('<p>Allocating more patients to the experimental arm (2:1 or 3:1) gives more safety data on the new drug and can help recruitment, because patients have a better chance of receiving it. The cost is <b>statistical efficiency</b>: for a fixed total, a k:1 split has efficiency 4k / (1 + k)² relative to 1:1. A 2:1 trial is 89% efficient, so it needs about 12.5% more patients for the same power; 3:1 is 75% efficient and needs a third more.</p>',
            '<p>Multi-arm trials do the reverse: the shared control arm is compared with every experimental arm, so it is made larger. The classic optimum gives the control √k patients for every one in each of k experimental arms (Dunnett). With four experimental arms, control gets about twice as many patients as each experimental arm, exactly the pattern in MAMS-TB below.</p>'))
    body += part('calc', 'Tool', 'What does unequal allocation cost?',
        calc('alloc', [('al-k', 'Experimental : control ratio (k : 1)', 2, 0.5), ('al-n', 'Total needed at 1:1', 400, 10)], 'al-out',
             'Normal-approximation efficiency for comparing two means or proportions with equal variances.'))
    body += part('trials', 'Real trials', 'Randomisation in practice',
        trial('TB-PRACTECAL', 'Phase 2b/3, multi-arm, multi-stage, open-label · rifampicin-resistant pulmonary tuberculosis · Uzbekistan, Belarus, South Africa', [
            ('Randomised', '552 patients to standard care (152), BPaLM (151), BPaLC (126) or BPaL (123)'),
            ('Randomisation', 'Stage 1: four arms, stratified by site; only the most promising regimen continued to stage 2'),
            ('Primary outcome', 'Unfavourable outcome at 72 weeks (failure, death, loss to follow-up, recurrence)'),
            ('Result', 'BPaLM 16/137 (12%) vs standard care 56/137 (41%); risk difference −29.2 points (96.6% CI −39.8 to −18.6); non-inferiority and superiority p&lt;0.0001'),
            ('Safety', 'Grade ≥3 or serious AEs: 23% BPaLM vs 48% standard care')],
            'Stratifying by site protects balance when practice, population and follow-up differ between countries. Unequal arm sizes in stage 1 reflect arms stopping early, not a planned ratio.',
            f'Nyang\'wa BT, et al. <i>Lancet Respir Med</i> 2024;12:117–128. {doi("10.1016/S2213-2600(23)00389-2")}'),
        trial('MAMS-TB', 'Phase 2, multi-arm multi-stage · drug-sensitive pulmonary TB · 2013–2014', [
            ('Randomised', '365 patients: control 123; four experimental arms of 57–63 each'),
            ('Allocation', 'Control arm about twice the size of each experimental arm (the √k idea for a shared control)'),
            ('Primary outcome', 'Time to stable sputum culture conversion in liquid media'),
            ('Result', 'Rifampicin 35 mg/kg arm faster than control: median 48 vs 62 days, adjusted HR 1.78 (95% CI 1.22–2.58). SQ109 arms stopped at the interim analysis for lack of efficacy')],
            'A larger shared control arm improves every pairwise comparison at once.',
            f'Boeree MJ, et al. <i>Lancet Infect Dis</i> 2017;17:39–49. {doi("10.1016/S1473-3099(16)30274-2")}'))
    body += part('traps', 'Pitfalls', 'Traps and a checklist',
        traps(['Calling a trial "randomised" when allocation was by date of birth, hospital number or alternate days: these are quasi-random and predictable.',
               'Fixed block sizes in an open-label trial, which let staff predict the next allocation.',
               'Stratifying on many factors in a small trial, so blocks are never completed.',
               'Ignoring stratification or minimisation factors in the analysis, which gives standard errors that are too large (conservative) and loses power.',
               'Reporting "baseline differences were not significant": with proper randomisation, baseline differences are by definition due to chance, so significance tests of baseline tables are uninformative (CONSORT).']),
        checklist(['How was the sequence generated, and by whom?', 'How was allocation concealed (central system)?', 'Which stratification or minimisation factors, and are they in the analysis?',
                   'What allocation ratio, and why?', 'Are block sizes varied in an open-label trial?']),
        refs(['Schulz KF, Chalmers I, Hayes RJ, Altman DG. Empirical evidence of bias: dimensions of methodological quality associated with estimates of treatment effects in controlled trials. <i>JAMA</i> 1995;273:408–412.',
              'Pocock SJ, Simon R. Sequential treatment assignment with balancing for prognostic factors in the controlled clinical trial. <i>Biometrics</i> 1975;31:103–115.',
              'Altman DG, Bland JM. Treatment allocation by minimisation. <i>BMJ</i> 2005;330:843.',
              'Kernan WN, et al. Stratified randomization for clinical trials. <i>J Clin Epidemiol</i> 1999;52:19–26.',
              'ICH E9. Statistical principles for clinical trials. 1998; EMA Guideline on adjustment for baseline covariates in clinical trials, 2015.']))
    return page(1, 'Randomisation Methods: Blocks, Strata, Minimisation and Allocation Ratios',
                'How the random sequence is generated and concealed, when to use permuted blocks, stratification or minimisation, what a 2:1 ratio costs, and why multi-arm trials enlarge their control arm, with TB-PRACTECAL and MAMS-TB as worked examples.',
                toc, body, TOOL_JS)
