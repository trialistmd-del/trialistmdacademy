import sys; sys.path.insert(0, './lib'); sys.path.insert(0, './vols')
from tmd_no import *
from infocus import infocus, QA_CSS

def build(ready):
    S = lambda doi, pmid: f' · doi:{doi} · PMID {pmid}'
    primer = '<section id="primer" class="part">\n  <p class="eyebrow">Part one · Design primer</p>\n  <h2>Approval pathways: how trial evidence becomes a licence</h2>\n  <div style="margin-top:16px"></div>' + col(
        'A regulator approves when the evidence shows benefit outweighs risk for a defined population. Pathways differ in what evidence is accepted and what comes after: <b>traditional approval</b> on clinical benefit; <b>accelerated approval</b> (US) or <b>conditional marketing authorisation</b> (EU) on a surrogate or less complete data with confirmatory obligations; <b>emergency use authorization</b> (EUA) in a declared emergency; and <b>reliance</b>, where one regulator uses another’s decision (India’s Rule 101).',
        'Trial design should anticipate the pathway: a surrogate endpoint for accelerated approval must be “reasonably likely” to predict benefit and the confirmatory trial should be under way at approval; an EUA can be revised or revoked as evidence (or the virus) changes; reliance depends on approval elsewhere and local considerations.',
        'This volume follows six products: <b>aducanumab</b> (accelerated, then discontinued), <b>lecanemab</b> (accelerated, then converted to traditional), <b>inclisiran</b> (approval on LDL lowering from twin trials), <b>eteplirsen</b> (accelerated approval in a rare disease; Vol. 12), <b>COVID-19 monoclonal antibodies</b> (EUA, then limited because of Omicron) and India’s <b>Rule 101</b> reliance order.')
    primer += schem('Pathways and what follows', [
        [B('Evidence package')],
        [B('Traditional', 'clinical benefit', c='a1'), B('Accelerated / conditional', 'surrogate; obligations', c='a3'), B('EUA', 'emergency; revisable', c='a3'), B('Reliance', 'prior approval elsewhere', c='a3')],
        [B('Post-approval: confirmatory trials, label changes, withdrawal or conversion', c='end')],
    ])
    tl_reg = gantt('Six regulatory stories in calendar time', [
        ('Eteplirsen', 'accelerated (US)', 2016.72, 2016.72, 3, '19 Sep 2016'),
        ('Aducanumab', 'accelerated → discontinued', 2021.43, 2024.08, 2, '7 Jun 2021 → Jan 2024'),
        ('Inclisiran', 'US approval', 2021.97, 2021.97, 1, '22 Dec 2021'),
        ('COVID-19 mAbs', 'EUA limited (Omicron)', 2022.07, 2022.07, 2, '24 Jan 2022'),
        ('Lecanemab', 'accelerated → traditional', 2023.01, 2023.51, 1, '6 Jan → 6 Jul 2023'),
        ('India Rule 101 order', 'six regulators named', 2024.6, 2024.6, 3, '7 Aug 2024')],
        2016, 2025.2, [(2016, '2016'), (2018, '2018'), (2020, '2020'), (2022, '2022'), (2024, '2024')],
        note='Dates from FDA news releases, the Biogen announcement as reported (31 Jan 2024), and the CDSCO order of 7 August 2024.', label_w=200)
    primer += '<h3>The pathways in calendar time</h3>' + tl_reg
    primer += '<h3>The arithmetic: the review clock</h3>' + col(
        'Under PDUFA, FDA’s review goal for a new molecular entity is 10 months (standard) or 6 months (priority) from the 60-day filing date, i.e. about 12 or 8 months from submission. Non-NME applications use 10 or 6 months from receipt. Goals are targets, not guarantees: major amendments can extend them by 3 months.',
        'Example: an NME submitted on 1 March under priority review has a goal date about 8 months later, around 1 November; under standard review, about 1 March the following year. The tool computes goal dates from a submission date.')
    primer += '''
  <form class="calc tool" id="t14" onsubmit="return false" aria-label="FDA review goal dates">
    <p class="cgroup">PDUFA review goal (approximate)</p>
    <div><label for="t14-d">Submission date</label><input id="t14-d" type="date" value="2026-03-01"></div>
    <div><label for="t14-nme">New molecular entity / original BLA? (1 = yes, 0 = no)</label><input id="t14-nme" type="number" min="0" max="1" step="1" value="1"></div>
    <div><label for="t14-x">Major amendment extension (months, 0 or 3)</label><input id="t14-x" type="number" min="0" max="3" step="3" value="0"></div>
    <div class="out full" id="t14-o" aria-live="polite"></div>
  </form>
  <p class="fnote">NME/original BLA (the “Program”): goal = filing date (submission + 60 days) + 10 months (standard) or 6 months (priority). Other applications: submission + 10 or 6 months. Educational approximation; actual dates come from FDA’s filing communication.</p>'''
    primer += '<h3>Designing for the pathway, step by step</h3>' + steplist([
        ('Pick the endpoint for the pathway.', 'Clinical benefit (traditional) or a validated/reasonably likely surrogate (accelerated).'),
        ('Start the confirmatory trial early.', 'FDA can require it to be under way at accelerated approval.'),
        ('Plan for revision.', 'EUAs and conditional approvals change as evidence changes.'),
        ('Map reliance routes.', 'Approvals in reference countries can shorten local requirements.'),
        ('Engage early.', 'Pre-IND/End-of-Phase-2 meetings, scientific advice, PIPs.'),
    ])
    tool_js = r'''
  (function(){ if(!$('t14')) return;
    function addM(d,m){ var x=new Date(d.getTime()); var day=x.getDate(); x.setMonth(x.getMonth()+m); if(x.getDate()<day) x.setDate(0); return x; }
    function fmt(d){ return d.toISOString().slice(0,10); }
    function run(){
      var s=$('t14-d').value, nme=Math.round(num('t14-nme')), ext=num('t14-x')||0, o=$('t14-o');
      if(!s){ o.innerHTML='<p>Enter a submission date.</p>'; return; }
      var d=new Date(s+'T00:00:00Z'), base = nme===1 ? new Date(d.getTime()+60*864e5) : d;
      var std=addM(base,10+ext), pri=addM(base,6+ext);
      o.innerHTML=(nme===1?'<div><b>'+fmt(base)+'</b><span>filing date (submission + 60 days)</span></div>':'')+'<div><b>'+fmt(pri)+'</b><span>priority review goal</span></div><div><b>'+fmt(std)+'</b><span>standard review goal</span></div>';
    }
    bindTool('t14', run);
  })();
'''

    c1 = chapter('aducanumab', 1, 'Accelerated approval · Amyloid surrogate · Discontinued',
        'Aducanumab · Accelerated approval that did not reach confirmation',
        'FDA news release, 7 June 2021; Biogen announcement, 31 January 2024 (as reported)',
        [('Approval', '7 Jun 2021', 'accelerated'), ('Basis', 'Amyloid reduction', 'surrogate'), ('Advisory committee', 'Did not recommend', ''),
         ('Confirmatory study', 'ENVISION', 'required'), ('Outcome', 'Discontinued', 'Jan 2024, by the company')],
        schem('An accelerated approval that ended without conversion', [
            [B('Phase 3 programme with debated clinical results', c='a3')],
            [B('Accelerated approval on amyloid plaque reduction (surrogate)', c='key')],
            [B('Confirmatory trial required (ENVISION)', c='a3')],
            [B('Company discontinues development and commercialization (Jan 2024)', c='end')],
        ]),
        [('Pathway', 'US accelerated approval'), ('Surrogate', 'Reduction of amyloid beta plaque'), ('Context', 'Approval despite the advisory committee’s lack of a recommendation; intense scrutiny followed'),
         ('After approval', 'Restricted coverage; the company cited the time and investment needed for ENVISION and advances in the field'), ('Ending', 'Biogen discontinued development and commercialization (announced 31 Jan 2024); rights reverted to Neurimmune')],
        bars('Months from accelerated approval to discontinuation', [(None, [('Aducanumab', 32, 2, None, 'Jun 2021 → Jan 2024')])], xmax=40, unit=' mo', step=10),
        col('This chapter is regulatory; trial-level efficacy and ARIA data are not reproduced here because the two Phase 3 trial reports were not used as sources.'),
        [('Lesson: surrogate strength matters.', 'When the link between surrogate and clinical benefit is contested, an accelerated approval carries high uncertainty for patients, payers and the sponsor.'),
         ('Lesson: confirmatory design.', 'A confirmatory trial that will take years after approval can be overtaken by events.')],
        ('sources here are regulatory and reported.', 'Dates and events are from FDA and company announcements as reported; see Vol. 9 for a trial that did convert (lecanemab’s CLARITY AD).'),
        levers('the aducanumab decision', 'Accelerated approval under uncertainty.', [['Evidence', 'Surrogate + debated trials', 'Clinical benefit', 'Faster, uncertain.'], ['Confirmation', 'Post-approval', 'Pre-approval', 'Risk of non-confirmation.'], ['Access', 'Restricted coverage', 'Broad', 'Limited uptake.']]),
        proscons(['Earliest access.', 'Established anti-amyloid pathway precedent.', 'Required confirmation.'], ['Contested surrogate.', 'Advisory committee disagreed.', 'Never confirmed.']),
        ['FDA. FDA grants accelerated approval for Alzheimer’s drug. News release, 7 June 2021.', 'Biogen to discontinue Aduhelm (announcement 31 January 2024), as reported by AJMC and others.'])

    tl_lec = gantt('Lecanemab: accelerated to traditional (2022–2023)', [
        ('CLARITY AD published', 'NEJM (Vol. 9)', 2022.92, 2022.92, 3, 'CDR-SB −0.45'),
        ('Accelerated approval', '6 Jan 2023', 2023.01, 2023.01, 2, 'amyloid surrogate'),
        ('Traditional approval', '6 Jul 2023', 2023.51, 2023.51, 1, 'confirmatory trial verified benefit')],
        2022.6, 2023.9, [(2023, 'Jan 2023'), (2023.5, 'Jul 2023')],
        note='Dates from FDA news releases; CLARITY AD publication date shown approximately (online November 2022).', label_w=220)
    c2 = chapter('lecanemab', 2, 'Accelerated → traditional · Confirmatory trial verified benefit',
        'Lecanemab · A conversion in six months',
        'FDA news releases, 6 January 2023 and 6 July 2023; van Dyck CH, et al. N Engl J Med 2023;388:9–21' + S('10.1056/NEJMoa2212948', 36449413),
        [('Accelerated', '6 Jan 2023', ''), ('Traditional', '6 Jul 2023', 'first anti-amyloid antibody'), ('Confirmatory trial', 'CLARITY AD', '1795 randomized'),
         ('CDR-SB', '−0.45', '−0.67 to −0.23'), ('ARIA-E', '12.6%', '')],
        schem('From surrogate to clinical benefit', [
            [B('Accelerated approval on amyloid reduction', c='a3')],
            [B('Confirmatory Phase 3 (CLARITY AD): CDR-SB at 18 months', c='key')],
            [B('FDA determines the trial verified clinical benefit', c='a1')],
            [B('Converted to traditional approval', c='end')],
        ]),
        [('Pathway', 'Accelerated approval, then traditional approval'), ('Confirmatory evidence', 'CLARITY AD: CDR-SB difference −0.45 at 18 months'), ('Significance', 'First amyloid-beta-directed antibody converted from accelerated to traditional approval'),
         ('Safety', 'Infusion reactions 26.4%; ARIA-E 12.6%'), ('Design lesson', 'Confirmatory trial already complete at accelerated approval')],
        bars('Time from accelerated to traditional approval', [(None, [('Lecanemab', 6, 1, None, 'months'), ('Aducanumab', 32, 2, None, 'never converted; discontinued')])], xmax=40, unit=' mo', step=10),
        col('Safety details from CLARITY AD (Vol. 9).'),
        [('Why conversion was fast.', 'The confirmatory trial had read out before the accelerated approval decision; the obligation was met almost at once.'),
         ('Contrast with aducanumab.', 'Same pathway, different timing of confirmatory evidence, different outcome.')],
        ('effect size debate.', 'Traditional approval confirms benefit; the clinical meaning of −0.45 on CDR-SB remains discussed.'),
        levers('lecanemab’s path', 'Accelerated → traditional.', [['Confirmatory timing', 'Before approval', 'Years after', 'Fast conversion.'], ['Endpoint', 'Clinical (CDR-SB)', 'Biomarker only', 'Benefit verified.'], ['Trial', 'One large', 'Two', 'Sufficient here.']]),
        proscons(['Confirmed benefit.', 'Rapid conversion.', 'Clear precedent.'], ['Modest effect.', 'ARIA monitoring.', 'Single trial.']),
        ['FDA. FDA converts novel Alzheimer’s disease treatment to traditional approval. News release, 6 July 2023.', 'van Dyck CH, Swanson CJ, Aisen P, et al. Lecanemab in early Alzheimer’s disease. N Engl J Med 2023;388:9–21. doi:10.1056/NEJMoa2212948'], timeline=tl_lec)

    tl_inc = gantt('ORION-10/11: dosing schedule over 540 days', [
        ('Injections', 'day 1, day 90, then every 6 months', 0, 540, 1, 'days 1, 90, 270, 450'),
        ('Coprimary 1', 'LDL change at day 510', 510, 510, 2, 'day 510'),
        ('Coprimary 2', 'time-adjusted, day 90–540', 90, 540, 3, 'time-averaged')],
        0, 560, [(0, '1'), (90, '90'), (270, '270'), (450, '450'), (540, '540')],
        note='Schedule from the abstract (day 1, day 90 and every 6 months over 540 days). Injection days 270 and 450 are implied by “every 6 months” after day 90.', label_w=230)
    c3 = chapter('inclisiran', 3, 'Approval on a validated surrogate (LDL) · Twin Phase 3 trials',
        'Inclisiran · Twin trials on LDL, approval on the surrogate',
        'Ray KK, Wright RS, Kallend D, et al. N Engl J Med 2020;382:1507–19 · NCT03399370, NCT03400800' + S('10.1056/NEJMoa1912387', 32187462) + '; FDA approval 22 Dec 2021',
        [('ORION-10', '1561', 'ASCVD'), ('ORION-11', '1617', 'ASCVD or risk equivalent'), ('LDL at day 510', '−52.3% · −49.9%', 'placebo-corrected'),
         ('Dosing', 'Day 1, 90, then 6-monthly', '284 mg SC'), ('US approval', '22 Dec 2021', '')],
        schem('ORION-10 and ORION-11', [
            [B('Elevated LDL despite maximum-tolerated statin')],
            [B('Inclisiran 284 mg SC', c='a1'), B('Placebo', c='a2')],
            [B('Coprimary: % LDL change at day 510; time-adjusted change day 90–540', c='end')],
        ]),
        [('Design', 'Two randomized, double-blind, placebo-controlled Phase 3 trials (1:1)'), ('Population', 'ORION-10: ASCVD; ORION-11: ASCVD or risk equivalent; on maximum-tolerated statin'),
         ('Result', 'Day 510: −52.3% (48.8–55.7) and −49.9% (46.6–53.1); time-adjusted −53.8% and −49.2%'), ('Safety', 'AEs similar; injection-site events 2.6% vs 0.9% and 4.7% vs 0.5%'),
         ('Pathway', 'Approval on LDL lowering, an established surrogate for LDL-lowering drugs')],
        bars('Inclisiran: placebo-corrected LDL reduction at day 510', [(None, [('ORION-10', 52.3, 1, None, ''), ('ORION-11', 49.9, 1, None, '')])], xmax=60, step=10),
        col('Injection-site reactions were generally mild; none severe or persistent.'),
        [('Why LDL is accepted.', 'LDL lowering is a validated surrogate for cardiovascular risk with LDL-lowering therapies, allowing approval before outcome data.'),
         ('Why twin trials.', 'Replication in two populations supports the label claim.')],
        ('outcome data later.', 'Event reduction was not part of these trials; outcome evidence comes from separate studies.'),
        levers('inclisiran', 'Surrogate-based traditional approval.', [['Endpoint', 'LDL', 'MACE', 'Faster, validated.'], ['Replication', 'Two trials', 'One', 'Robust.'], ['Dosing', 'Twice yearly', 'Biweekly', 'Adherence.']]),
        proscons(['Validated surrogate.', 'Replicated.', 'Infrequent dosing.'], ['No outcome data in these trials.', 'Injection-site events.', 'Cost.']),
        ['Ray KK, Wright RS, Kallend D, et al. Two phase 3 trials of inclisiran in patients with elevated LDL cholesterol. N Engl J Med 2020;382:1507–19. doi:10.1056/NEJMoa1912387'], timeline=tl_inc)

    c4 = chapter('eteplirsen-ap', 4, 'Accelerated approval in rare disease · Cross-reference',
        'Eteplirsen (see Vol. 12) · A surrogate in a fatal childhood disease',
        'FDA news release, 19 September 2016',
        [('Approval', '19 Sep 2016', 'accelerated'), ('Surrogate', 'Dystrophin', ''), ('Population', '~13% of DMD', 'exon 51'), ('Advisory committee', 'Against', 'Apr 2016'), ('Obligation', 'Confirmatory trial', '')],
        schem('Eteplirsen in one line', [[B('Dystrophin increase (surrogate)')], [B('Accelerated approval', c='a3')], [B('Confirmatory trial of motor function', c='end')]]),
        [('Why it is here', 'It contrasts with lecanemab (converted) and aducanumab (discontinued) as a rare-disease accelerated approval'), ('Full chapter', 'Vol. 12, Chapter 5')],
        bars('Patients eligible', [(None, [('DMD amenable to exon 51 skipping', 13, 1, None, '% (FDA)')])], step=20),
        col('FDA stated that clinical benefit had not been established at approval.'),
        [('Rare-disease flexibility.', 'Regulators accept more uncertainty when the disease is fatal and there is no therapy.'),
         ('Obligation.', 'Confirmatory trials remain essential.')],
        ('see Vol. 12.', 'Details and timeline are in the rare-disease volume.'),
        levers('eteplirsen (pathway view)', 'Accelerated approval in rare disease.', [['Surrogate', 'Dystrophin', 'Function', 'Speed.'], ['Population', 'Small', 'Large', 'Feasibility.'], ['Obligation', 'Confirmatory', 'None', 'Verification.']]),
        proscons(['Access for fatal disease.', 'Mechanistic rationale.', 'Obligation set.'], ['Benefit unproven at approval.', 'Advisory committee disagreed.', 'Small data.']),
        ['FDA. FDA grants accelerated approval to first drug for Duchenne muscular dystrophy. News release, 19 September 2016.'])

    c5 = chapter('covid-eua', 5, 'Emergency use authorization · Revised for variants · Revoked',
        'COVID-19 monoclonal antibodies · An authorization that follows the virus',
        'FDA statement, 24 January 2022 (P. Cavazzoni, CDER)',
        [('Products', '2', 'bamlanivimab + etesevimab; REGEN-COV'), ('Revision', '24 Jan 2022', 'use limited'), ('Reason', 'Omicron', 'highly unlikely to be active'),
         ('Effect', 'Not authorized', 'in any US jurisdiction at that time'), ('Later', 'Revoked', 'EUAs archived')],
        schem('How an EUA changes', [
            [B('Public health emergency declared')],
            [B('EUA granted on available evidence', c='a3')],
            [B('New variant: in-vitro data show loss of activity', c='key')],
            [B('Authorization limited to susceptible variants (24 Jan 2022)', c='a2')],
            [B('EUA later revoked', c='end')],
        ]),
        [('Pathway', 'Emergency use authorization (US)'), ('Revision', 'Use limited to patients likely infected with or exposed to a susceptible variant'), ('Evidence', 'Data showed the treatments highly unlikely to be active against Omicron'),
         ('Consequence', 'Not authorized in any US state, territory or jurisdiction at that time; HHS paused allocations'), ('Later', 'FDA revoked the EUAs for bamlanivimab alone, bamlanivimab + etesevimab, and REGEN-COV')],
        bars('Products limited on 24 Jan 2022', [(None, [('Bamlanivimab + etesevimab', 1, 2, None, 'limited'), ('REGEN-COV', 1, 2, None, 'limited')])], xmax=1, unit='', step=1, note='Illustrative: both products limited on the same day.'),
        col('The NIH COVID-19 Treatment Guidelines Panel had recommended against these products because of markedly reduced activity against Omicron.'),
        [('Why EUAs are revisable.', 'They rest on the evidence and circumstances of the moment; a variant can remove the basis for use.'),
         ('Design lesson.', 'For anti-infectives against mutable targets, plan surveillance of susceptibility as part of development.')],
        ('regulatory, not trial, data.', 'The chapter uses FDA statements; trial efficacy data predate Omicron.'),
        levers('the mAb EUAs', 'Emergency pathway.', [['Pathway', 'EUA', 'Approval', 'Speed in emergency.'], ['Evidence', 'Evolving', 'Fixed', 'Revisable.'], ['Trigger', 'Variant data', 'Safety signal', 'Efficacy loss.']]),
        proscons(['Rapid access.', 'Responsive to new data.', 'Clear revision.'], ['Temporary.', 'Variant-dependent.', 'Confusing for clinicians.']),
        ['FDA. Coronavirus (COVID-19) update: FDA limits use of certain monoclonal antibodies to treat COVID-19 due to the Omicron variant. 24 January 2022.'])

    c6 = chapter('rule101', 6, 'Reliance pathway · India · Local clinical trial waiver',
        'India’s Rule 101 order · Relying on six regulators',
        'CDSCO order of 7 August 2024 under Rule 101, New Drugs and Clinical Trials Rules 2019 (as reported)',
        [('Order', '7 Aug 2024', 'Central Licensing Authority'), ('Countries', '6', 'US, UK, Japan, Australia, Canada, EU'), ('Rule', '101', 'NDCT Rules 2019'),
         ('Scope', 'Specified categories', 'of new drugs'), ('Waiver', 'Not automatic', 'case-by-case')],
        schem('Reliance under Rule 101', [
            [B('New drug approved in a specified country', c='a3')],
            [B('Belongs to a specified category (order of 7 Aug 2024)', c='key')],
            [B('CLA may consider waiver of the local clinical trial', c='a1')],
            [B('Approval in India without a local trial (case by case)', c='end')],
        ]),
        [('Legal basis', 'Rule 101, NDCT Rules 2019: CLA may specify countries for considering waiver of local clinical trials'), ('Countries', 'United States, United Kingdom, Japan, Australia, Canada and the European Union'),
         ('Categories', 'Specified categories of new drugs (for example, drugs representing a significant therapeutic advance over current standard of care)'), ('Nature', 'Neither automatic nor of prescribed extent: considered case by case'),
         ('Design implication', 'Global programmes may not need India-specific efficacy trials for eligible categories; PK, safety or post-marketing obligations may still apply')],
        bars('Regulators named in the order', [(None, [('Countries/regions named', 6, 1, None, 'US, UK, JP, AU, CA, EU')])], xmax=8, unit='', step=2),
        col('The order names the countries and categories; it does not by itself grant any waiver.'),
        [('What reliance changes.', 'It can remove years of delay for drugs already approved by trusted regulators.'),
         ('What it does not.', 'It does not remove local judgement; the authority may still ask for data, including local studies.')],
        ('categories and discretion.', 'Eligibility depends on drug category and the authority’s case-by-case decision.'),
        levers('Rule 101', 'Reliance pathway.', [['Basis', 'Approval elsewhere', 'Local trial', 'Speed.'], ['Scope', 'Specified categories', 'All drugs', 'Targeted.'], ['Decision', 'Case by case', 'Automatic', 'Local judgement.']]),
        proscons(['Faster access.', 'Uses trusted reviews.', 'Clear country list.'], ['Not automatic.', 'Categories limited.', 'Local data gaps.']),
        ['CDSCO. Order specifying names of countries under Rule 101 of the New Drugs and Clinical Trials Rules, 2019. 7 August 2024.', 'New Drugs and Clinical Trials Rules, 2019 (India).'])

    foc = QA_CSS + infocus('infocus', 'Approval pathways', 'Approval pathways: evidence, uncertainty and obligations',
        'Traditional approval rests on clinical benefit. Accelerated (US) or conditional (EU) approval accepts a surrogate or less complete data with confirmatory obligations. EUAs respond to emergencies and can be revised or revoked. Reliance uses another regulator’s decision.',
        ('Products in this volume', ['Product', 'Pathway', 'What happened'],
         [['Aducanumab', 'Accelerated', 'Discontinued (2024)'], ['Lecanemab', 'Accelerated → traditional', 'Converted in 6 months'], ['Inclisiran', 'Approval on LDL', 'Twin trials'],
          ['Eteplirsen', 'Accelerated', 'Confirmatory obligation'], ['COVID-19 mAbs', 'EUA', 'Limited, then revoked'], ['Rule 101', 'Reliance', 'Six regulators named']]),
        ('Key ideas', [('Surrogate strength.', 'Validated vs reasonably likely.'), ('Confirmation.', 'Timing decides fate.'), ('Revision.', 'EUAs move with evidence.'), ('Reliance.', 'Speed with local discretion.')]),
        ('Worked example (calculator defaults)', ['NME submitted 1 Mar 2026: filing 30 Apr 2026; priority goal 30 Oct 2026; standard goal 28 Feb 2027 (approximate; month-end handling).']),
        [('Aducanumab', 'Approved 7 Jun 2021.'), ('Lecanemab', '6 Jan → 6 Jul 2023.'), ('Inclisiran', 'LDL −52.3% / −49.9%.'), ('Eteplirsen', '19 Sep 2016.'), ('mAbs', 'Limited 24 Jan 2022.'), ('Rule 101', '7 Aug 2024.')],
        ['Earlier access', 'Flexibility for unmet need', 'Global reliance'], ['Uncertainty', 'Obligations may fail', 'Public confusion'],
        [('Traditional.', 'Clinical benefit.'), ('Accelerated.', 'Surrogate + confirmation.'), ('Conditional.', 'EU analogue.'), ('EUA.', 'Emergency; revisable.'), ('Reliance.', 'Prior approvals.')],
        [('What separated lecanemab from aducanumab?', 'Confirmatory evidence before approval.'), ('Why could inclisiran be approved on LDL?', 'Validated surrogate for LDL-lowering drugs.'),
         ('Why were mAb EUAs limited?', 'Omicron made them unlikely to work.'), ('Is a Rule 101 waiver automatic?', 'No; case by case.'), ('What does accelerated approval require after?', 'Confirmatory trials.')],
        ['FDA. Accelerated approval program; 21 CFR 314 Subpart H.', 'EMA. Conditional marketing authorisation.', 'CDSCO order under Rule 101, 7 August 2024.'])

    comp = '<section id="compare" class="part">\n  <p class="eyebrow">Part three · Across the volume</p>\n  <h2>Six regulatory paths side by side</h2><div style="margin-top:16px"></div>'
    comp += table(['', 'Aducanumab', 'Lecanemab', 'Inclisiran', 'Eteplirsen', 'COVID mAbs', 'Rule 101'], [
        ['Pathway', 'Accelerated', 'Accelerated → traditional', 'Approval (surrogate)', 'Accelerated', 'EUA', 'Reliance'], ['Evidence', 'Amyloid', 'Amyloid, then CDR-SB', 'LDL (twin trials)', 'Dystrophin', 'Pre-Omicron data', 'Foreign approval'],
        ['Jurisdiction', 'US', 'US', 'US', 'US', 'US', 'India'], ['Outcome', 'Discontinued', 'Converted', 'Approved', 'Confirmation pending (at approval)', 'Limited, revoked', 'Waiver possible']])
    comp += '<h3>Where the variability lies</h3>' + mxtable(['Lever (default)', 'Aducanumab', 'Lecanemab', 'Inclisiran', 'Eteplirsen', 'COVID mAbs', 'Rule 101'], [
        ['Endpoint (clinical)', '!Surrogate', '!Surrogate → clinical', '!Validated surrogate', '!Surrogate', 'Clinical (old)', '!Foreign'], ['Confirmation (before)', '!After', 'Before', 'n/a', '!After', 'n/a', 'n/a'],
        ['Permanence (permanent)', '!Ended', 'Permanent', 'Permanent', 'Conditional', '!Revoked', 'Case by case']])
    comp += '<h3>Choosing a pathway · a short guide</h3>' + steplist([('Clinical endpoint achievable?', 'Traditional approval.'), ('Validated surrogate?', 'Approval on surrogate (Chapter 3).'),
        ('Only a “reasonably likely” surrogate?', 'Accelerated, with confirmatory trial under way (Chapters 1, 2, 4).'), ('Declared emergency?', 'EUA, with plans for revision (Chapter 5).'), ('Approved by a reference regulator?', 'Reliance where available (Chapter 6).')]) + '</section>\n'

    body = primer + '</section>\n' + foc + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The products</p></div>\n' + c1 + c2 + c3 + c4 + c5 + c6 + comp
    toc = [('primer', 'PART ONE', 'Design primer', 'Pathways'), ('calculator', 'TOOL', 'Calculator', 'Review clock'), ('infocus', 'IN FOCUS', 'Approval pathways', 'Six stories'),
           ('aducanumab', 'CHAPTER 1', 'Aducanumab', 'Accelerated, discontinued'), ('lecanemab', 'CHAPTER 2', 'Lecanemab', 'Converted'), ('inclisiran', 'CHAPTER 3', 'Inclisiran', 'Validated surrogate'),
           ('eteplirsen-ap', 'CHAPTER 4', 'Eteplirsen', 'Rare disease'), ('covid-eua', 'CHAPTER 5', 'COVID mAbs', 'EUA'), ('rule101', 'CHAPTER 6', 'Rule 101', 'Reliance'), ('compare', 'PART THREE', 'Across the volume', 'Variability and a guide')]
    return page(14, 'Approval pathways', 'VOLUME 14 OF 16 · REGULATORY', 'Approval Pathways',
                'Six regulatory stories: an accelerated approval that ended, one that converted, approval on a validated surrogate, a rare-disease accelerated approval, an emergency authorization that followed the virus and India’s reliance order.',
                [('s1', 'Approved / confirmed'), ('s3', 'Conditional / pending'), ('s2', 'Ended / limited')], toc, body, tool_js, ready)
