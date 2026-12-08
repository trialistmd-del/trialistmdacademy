import sys; sys.path.insert(0, './lib')
from tmd_rap import *

def build():
    primer = col(
        'A drug developed in the US or Europe cannot simply be filed everywhere with the same dossier. China and Japan in particular ask whether the drug behaves the same way in their populations — in exposure (PK), in safety and in efficacy — before local patients join late-phase trials and before approval. The scientific basis is <b>ICH E5</b> (ethnic factors and bridging) and <b>ICH E17</b> (multiregional clinical trials, MRCTs).',
        'In practice this creates three kinds of requirement: (1) <b>early local data</b> — a local Phase 1, a PK study in the local population, or a <b>safety run-in</b> cohort of local patients before they enter the pivotal part of a global trial; (2) <b>enough local patients</b> in the MRCT to show consistency with the overall result; and (3) <b>administrative rules</b> such as China’s human genetic resources (HGR) approvals or India’s local-trial waiver.',
        'Both countries have relaxed these rules since 2017–2023 to reduce “drug lag” and “drug loss”, but they are still applied case by case, and they are among the most common causes of delayed Asian launches.')
    primer += schem('Where regional requirements sit in a global programme', [
        [B('Global Phase 1 (Western sites)', c='a1')],
        [B('Local PK / Phase 1, or ethnobridging study', 'Japanese or Chinese participants', c='note'), B('Safety run-in of local patients', 'before joining the pivotal part', c='note')],
        [B('Global Phase 3 (MRCT) with enough local patients', 'consistency assessment', c='key')],
        [B('Local filing: CDE / PMDA / CDSCO / ANVISA', c='end')]])
    primer += '<h3>How many local patients? The Japanese “Method 1” consistency rule</h3>' + col(
        'Japan’s 2007 Basic Principles on Global Clinical Trials describe a consistency check: the effect in Japanese patients (D<sub>J</sub>) should be at least a fraction π (usually 0.5) of the overall effect (D<sub>all</sub>), with a probability of at least 80%. If a fraction f of patients are Japanese and the trial is powered at 1−β with two-sided α, the probability is approximately Φ((1−π)(z<sub>α/2</sub>+z<sub>β</sub>) ÷ √(1/f − 2π + π²)). It does not depend on the effect size. China’s CDE applies similar consistency thinking to Chinese subgroups (the cohorts of about 180–190 Chinese patients in AstraZeneca’s POSEIDON and CASPIAN protocols were sized for this).')
    primer += '''
  <form class="calc tool" id="t5" onsubmit="return false" aria-label="Regional consistency Method 1">
    <p class="cgroup">MRCT design</p>
    <div><label for="t5-a">Two-sided α</label><input id="t5-a" type="number" min="0.001" max="0.2" step="0.005" value="0.05"></div>
    <div><label for="t5-p">Power (1 − β)</label><input id="t5-p" type="number" min="0.5" max="0.99" step="0.01" value="0.9"></div>
    <div><label for="t5-pi">Fraction of effect to retain (π)</label><input id="t5-pi" type="number" min="0.1" max="0.9" step="0.05" value="0.5"></div>
    <div><label for="t5-f">Local share of patients (%)</label><input id="t5-f" type="number" min="1" max="100" step="1" value="15"></div>
    <div class="out full" id="t5-o" aria-live="polite"></div>
    <p class="note">Normal approximation, equal allocation, same effect in all regions. The 80% target is the commonly cited threshold from the 2007 guidance.</p>
  </form>'''
    tool_js = r'''
  (function(){ if(!$('t5')) return;
    function prob(za, zb, pi, f){ return Phi((1-pi)*(za+zb)/Math.sqrt(1/f-2*pi+pi*pi)); }
    function run(){ var a=num('t5-a'), pw=num('t5-p'), pi=num('t5-pi'), fr=num('t5-f')/100, o=$('t5-o');
      if(!(a>0&&a<1&&pw>0.5&&pw<1&&pi>0&&pi<1&&fr>0&&fr<=1)){ o.innerHTML='<p>Check the inputs.</p>'; return; }
      var za=zq(1-a/2), zb=zq(pw), P=prob(za,zb,pi,fr), need=null;
      for(var k=1;k<=100;k++){ if(prob(za,zb,pi,k/100)>=0.8){ need=k; break; } }
      o.innerHTML='<div class="hi"><b>'+pct(P,0)+'</b><span>P(local effect ≥ '+pi+' × overall)</span></div><div><b>'+(need?need+'%':'>100%')+'</b><span>local share needed for ≥80%</span></div><div><b>'+f(za+zb,2)+'</b><span>z<sub>α/2</sub> + z<sub>β</sub></span></div>';
    }
    bindTool('t5', run);
  })();'''

    china = region('china', 1, 'NMPA / CDE · local PK, safety run-in, Chinese cohort, HGR', 'China: early Chinese data, safety run-ins and consistency cohorts',
        'NMPA. Technical Guidance for Accepting Overseas Clinical Trial Data (2018, No. 52); Clinical Technical Requirements for Drugs Marketed Overseas but Not Marketed in China (Nov 2020); Provisions for Drug Registration (2020)',
        [('CTA review', '60 working days', 'implied approval'), ('2007 rule', 'Local PK + RCT >100', 'for imported drugs (since relaxed)'), ('Typical ask today', 'Chinese PK / safety run-in', 'before pivotal enrolment'), ('HGR', 'Approval or filing', 'NHC oversight; 2026 draft')],
        schem('China: route for a drug developed abroad', [
            [B('Overseas Phase 1/2 data', 'ethnic-sensitivity assessment (ICH E5/E17)', c='a1')],
            [B('Pre-IND communication with CDE', 'is Chinese PK or a run-in needed?', c='note')],
            [B('Chinese PK study, ethnobridging Phase 1, or safety run-in in Chinese patients', c='a3')],
            [B('Join the MRCT; China cohort or extension for consistency', 'HGR approval or filing in parallel', c='key')],
            [B('NDA: 200 working days (priority 130)', c='end')]]),
        [('2005', 'China could join MRCTs only for drugs already approved abroad or in Phase II/III (Lancet Reg Health WP 2025); CDE later stated this precondition no longer applies'),
         ('2007', 'Imported-drug applications required Chinese PK studies and a local confirmatory RCT with more than 100 participants'),
         ('2018', 'Technical Guidance for Accepting Overseas Clinical Trial Data (No. 52): overseas data acceptable if GCP-compliant and ethnic sensitivity is addressed'),
         ('2020', 'Requirements for drugs marketed overseas but not in China: evaluate racial differences in PK/PD using ICH E5 and E17'),
         ('2020 Provisions', 'CTA 60 working days with implied approval; NDA 200 working days, priority 130'),
         ('2024', 'NMPA guideline on benefit–risk assessment based on MRCT data in global simultaneous development'),
         ('HGR', '2019 Regulation; MOST rules (1 Jul 2023); oversight moved to NHC; NHC consultation draft 8 May 2026')],
        '<h3>The Chinese safety run-in in practice</h3>' + col(
            'There is no single legal rule that every foreign drug must have a Chinese run-in. What NMPA does is <b>encourage</b> early Chinese participation and Chinese PK, safety and efficacy data for ethnic-sensitivity analysis, and CDE frequently asks for <b>Chinese PK data before an MRCT starts</b>. Industry reviews list the situations in which CDE is most likely to ask: significant safety concerns in other regions, a mechanism that is not well understood, and a novel active ingredient with no precedent product.',
            'Sponsors meet the request in one of three ways: a Chinese Phase 1 or PK study; an <b>ethnobridging</b> Phase 1 at a Western site in Chinese-born volunteers (accepted by CDE in reported cases); or a <b>safety run-in</b> — a small cohort of Chinese patients treated first in the global trial, with PK and safety reviewed before further Chinese enrolment. In a published Merck KGaA example (enpatoran), the safety run-in was completed with exposure data and China joined the global Phase 2 without a separate bridging study.',
            'Later, CDE expects enough Chinese patients to judge consistency with the overall result. AstraZeneca’s POSEIDON protocol planned up to 180 Chinese patients and CASPIAN about 189, continuing Chinese enrolment after global enrolment closed, “to satisfy CFDA requirements”.') +
        table(['Ask from CDE', 'Typical trigger', 'How sponsors respond'], [
            ['Chinese PK before MRCT', 'Novel active ingredient with no precedent product', 'Chinese Phase 1, or ethnobridging Phase 1 abroad'],
            ['Safety run-in of Chinese patients', 'Safety concerns elsewhere; unclear mechanism; first-in-class', 'Run-in cohort with DLT/PK review before full Chinese enrolment'],
            ['Chinese consistency cohort', 'Pivotal MRCT intended for Chinese filing', 'China cohort or extension (e.g., ~180–190 patients)'],
            ['HGR approval or filing', 'Chinese samples or data collected, stored or exported', 'Plan before first patient in China']]),
        [('Ask CDE early.', 'A pre-IND meeting settles whether Chinese PK or a run-in is needed.'),
         ('Use global Phase 1 data first.', 'Asian PK from dose escalation can support a waiver.'),
         ('Budget time for HGR.', 'It runs in parallel with the CTA and can delay first patient.')],
        ['Tang W, et al. Clin Transl Sci 2021 (NMPA clinical pharmacology guidance review). doi:10.1111/cts.12987', 'Lu Y, et al. Clin Transl Sci 2024. doi:10.1111/cts.70050', 'Lancet Reg Health West Pac 2025: approvals of imported cancer drugs in China, 2012–2021.', 'NMPA. Clinical Technical Requirements for Drugs Marketed Overseas but Not Marketed in China (18 Nov 2020).', 'POSEIDON (NCT03164616) and CASPIAN (NCT03043872) protocols.'])

    japan = region('japan', 2, 'PMDA / MHLW · Japanese Phase 1, safety run-in, Japanese share of MRCT', 'Japan: Japanese participants in early trials before Phase 3',
        'MHLW. Basic Principles on Global Clinical Trials (28 Sep 2007); Reference Cases (5 Sep 2012); Basic principles for conducting Phase 1 studies in Japanese prior to MRCTs (PSB/PED Notification No. 1225-2, 25 Dec 2023)',
        [('Until 2023', 'Japanese Phase 1 first', 'generally expected before joining MRCTs'), ('Since 25 Dec 2023', 'Not mandatory in general', 'case-by-case assessment'), ('Data packages', 'Almost all include Japanese PK', '159 drugs, Apr 2019–Mar 2024'), ('Drug loss', '86 drugs', 'not developed in Japan (Mar 2023)')],
        schem('Japan: before and after December 2023', [
            [B('2007–2023: Japanese Phase 1 (J-Ph1) generally conducted first', c='a2')],
            [B('Drug loss: 143 US/EU-approved drugs unapproved; 86 never developed in Japan (Mar 2023)', c='note')],
            [B('25 Dec 2023 notification', 'J-Ph1 not mandatory in general; decide on safety and PK evidence', c='key')],
            [B('Join MRCT directly, sometimes with a Japanese safety run-in', c='a3'), B('J-Ph1 still conducted if risk warrants', c='a1')]]),
        [('2007 Basic Principles', 'Recommended that Phase 1 studies in Japanese subjects generally precede Japan’s participation in later-phase global trials; introduced consistency methods'),
         ('2012, 2014', 'Reference Cases (2012) and a notification on Japanese Phase 1 prior to global trials (2014)'),
         ('25 Dec 2023', 'New notification: a Phase 1 study in each race or region is in general not mandatory before an MRCT; the need is judged from available safety and PK data'),
         ('Late-phase safeguards', 'Safety measures specific to Japanese participants (e.g., a safety run-in) may still be requested in late-phase trials'),
         ('Rare diseases', 'Separate notification on Japanese data for rare-disease drugs whose confirmatory trials were run only overseas ' + tv('date to verify')),
         ('Evidence of practice', 'Of 159 drugs approved Apr 2019–Mar 2024, almost all data packages had Japanese PK and efficacy/safety data')],
        '<h3>Why Japan asked for early Japanese data</h3>' + col(
            'The concern is safety and exposure: body size, metabolism and genetic polymorphisms can raise exposure in Japanese patients. Before 2023 the default was a Japanese Phase 1 (often in healthy Japanese volunteers) before Japan could join a global Phase 2b/3. For biotechs without a Japan presence this extra study was a reason to skip Japan altogether, which MHLW identified as a driver of drug loss.',
            'The December 2023 notification changed the default: a Japanese Phase 1 is now needed only if an assessment of existing safety and PK data (including Asian data from global dose escalation) shows it is necessary. Japan can join an MRCT directly, sometimes with a <b>Japanese safety run-in</b> inside the global trial. Reviewers note that such run-ins add protocol complexity, and in practice almost every approved package still contains Japanese PK data — the change is about <i>when</i> those data are collected, not whether.') +
        table(['Requirement', 'Before Dec 2023', 'After Dec 2023'], [
            ['Japanese Phase 1 before MRCT', 'Generally expected', 'Only if safety/PK assessment requires'],
            ['Japanese PK', 'Separate J-Ph1', 'From J-Ph1, ethnobridging, run-in or the MRCT itself'],
            ['Japanese share of MRCT', 'Sized for consistency (Method 1/2)', 'Unchanged'],
            ['Safety run-in for Japanese participants', 'Sometimes', 'Sometimes (case by case)']]),
        [('Discuss with PMDA early.', 'A consultation can confirm whether a J-Ph1 waiver is acceptable.'),
         ('Generate Asian PK in global dose escalation.', 'It is the evidence the 2023 notification asks for.'),
         ('Size the Japanese cohort.', 'With π = 0.5, α = 0.05 and 90% power, Method 1 needs about 23% Japanese patients for an 80% probability (see the calculator above).')],
        ['MHLW. Basic principles for conducting phase 1 studies in Japanese prior to MRCTs (PSB/PED No. 1225-2, 25 Dec 2023).', 'Clin Pharmacol Ther 2025;117:270–7 (Japanese data in 159 approvals). doi:10.1002/cpt.3456', 'Kawakita, et al. Clin Transl Sci 2026. doi:10.1111/cts.70467', 'PMDA. Actual conditions of drug lag/drug loss (2023).'])

    india = region('india', 3, 'CDSCO · NDCT Rules 2019 · local Phase 3 and Rule 101 waiver', 'India: local trials, SEC review and the Rule 101 waiver',
        'New Drugs and Clinical Trials Rules, 2019 · CDSCO order under Rule 101 (7 Aug 2024)',
        [('CTA (India-discovered)', '30 working days', 'deemed approval'), ('CTA (others)', '90 working days', ''), ('NDA decision', '90 working days', ''), ('Rule 101 countries', 'US, UK, Japan, Australia, Canada, EU', 'order of 7 Aug 2024')],
        schem('India: route for a drug approved abroad', [
            [B('Foreign approval and data', c='a1')],
            [B('Subject Expert Committee (SEC) review', c='note')],
            [B('Local Phase 3 / bridging trial', c='a3'), B('Waiver under Rule 101', 'eligible categories, approval in a named country', c='key')],
            [B('Marketing authorisation (90 working days)', c='end')]]),
        [('CTA clocks', '30 working days for drugs discovered in India (deemed approval); 90 working days otherwise'),
         ('Local data', 'Local clinical trial generally expected for a new drug, unless waived'),
         ('Rule 101 (7 Aug 2024)', 'Names the US, UK, Japan, Australia, Canada and EU as countries whose approvals can support a waiver'),
         ('Eligible categories', 'Orphan drugs, gene and cell therapies, pandemic drugs, defence use, significant therapeutic advance ' + tv()),
         ('Accelerated approval', 'Possible on surrogate or Phase 2 data for serious conditions, with a post-marketing trial'),
         ('Fees', 'Pre-submission meeting ₹5,00,000; post-submission ₹50,000')],
        '', [('Check Rule 101 eligibility first.', 'It can remove the need for a local Phase 3.'), ('Include Indian sites in the MRCT.', 'Indian data shorten the SEC discussion.')],
        ['New Drugs and Clinical Trials Rules, 2019.', 'CDSCO. Order under Rule 101 (7 Aug 2024).'])

    brazil = region('brazil-uk', 4, 'ANVISA reliance · MHRA ILAP and IRP', 'Brazil and the UK: reliance routes',
        'Brazil Law 13.411/2016; RDC 205/2017; IN 289/2024 · MHRA ILAP application guidance (updated 16 Oct 2025); International Recognition Procedure',
        [('ANVISA priority', '120 days', '+⅓ possible'), ('ANVISA reliance', 'IN 289/2024', 'abbreviated analysis added 6 May 2026'), ('MHRA IRP', '60 or 110 days', 'reference regulator'), ('ILAP', 'Relaunched 2025', 'applications from 31 Mar 2025')],
        schem('Reliance: using another regulator’s decision', [
            [B('Approval by FDA, EMA or another reference regulator', c='a1')],
            [B('ANVISA: AREE reliance (IN 289/2024)', c='key'), B('MHRA: IRP Recognition A or B', c='key')],
            [B('Local decision, shorter review', c='end')]]),
        [('ANVISA', 'Priority 120 days and ordinary 365 days, each extendable by one third; rare-disease route RDC 205/2017; Project Orbis partner'),
         ('MHRA IRP', 'Recognition A: 60 days, no clock stop; Recognition B: 110 days, clock stop at day 70'),
         ('MHRA ILAP', 'For products with trials under way but confirmatory trials not yet started; priority access to MHRA scientific advice and joint regulatory–HTA advice')],
        '', [('Sequence filings.', 'A reference approval unlocks reliance routes in Brazil and the UK.'), ('Use Orbis for oncology.', 'ANVISA and MHRA are both partners.')],
        ['Brazil Law 13.411/2016; ANVISA RDC 205/2017; IN 289/2024.', 'MHRA. ILAP application guidance (16 Oct 2025); International Recognition Procedure guidance.'])

    comp = part('compare', 'Part three · Across regions', 'Regional requirements compared',
        table(['', 'China', 'Japan', 'India', 'Brazil', 'UK'], [
            ['Local early data', 'Chinese PK or safety run-in often asked', 'J-Ph1 no longer default (Dec 2023)', 'Not usually', 'No', 'No'],
            ['Local patients in pivotal trial', 'Consistency cohort expected', 'Consistency (Method 1/2)', 'Local trial unless waived', 'Not required', 'Not required'],
            ['Special administrative step', 'HGR approval/filing', 'PMDA consultation', 'SEC review; Rule 101', 'Reliance (AREE)', 'IRP / ILAP'],
            ['Recent relaxation', '2018 and 2020 overseas-data rules', '2023 notification', '2024 Rule 101 order', '2024/2026 reliance', '2025 ILAP relaunch']]) +
        '<h3>A planning sequence for a global programme</h3>' + steplist([
            ('During Phase 1:', 'collect Asian PK in dose escalation, or run an ethnobridging cohort.'), ('Before Phase 3:', 'hold CDE and PMDA consultations; ask whether a run-in is needed.'),
            ('In Phase 3:', 'size China and Japan cohorts for consistency; start HGR early.'), ('At filing:', 'use reliance routes (ANVISA, MHRA, Rule 101) after the first reference approval.')]))

    body = part('primer', 'Part one · Primer', 'Ethnic factors, bridging and regional rules', primer) + '<div class="part" style="margin-top:56px"><p class="eyebrow">Part two · The regions</p></div>\n' + china + japan + india + brazil + comp
    toc = [('primer', 'PART ONE', 'Primer', 'ICH E5/E17 and a consistency calculator'), ('china', 'CHAPTER 1', 'China', 'Chinese PK, safety run-in, HGR'), ('japan', 'CHAPTER 2', 'Japan', 'Japanese Phase 1 before Phase 3'),
           ('india', 'CHAPTER 3', 'India', 'Rule 101 waiver'), ('brazil-uk', 'CHAPTER 4', 'Brazil and UK', 'Reliance routes'), ('compare', 'PART THREE', 'Across regions', 'Comparison and planning')]
    return page(5, 'Regional requirements', 'MODULE 5 OF 10 · GLOBAL TRIALS', 'Regional Requirements for Global Trials: China, Japan, India, Brazil and the UK',
                'Why China often asks for Chinese PK data or a safety run-in before Chinese patients join a pivotal trial, why Japan expected a Japanese Phase 1 until December 2023, and how India, Brazil and the UK let sponsors rely on other regulators.',
                [], toc, body, tool_js)
