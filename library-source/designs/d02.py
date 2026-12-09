from tmd_md import *  # noqa


def build():
    toc = [('why', '01', 'When patients have strong preferences', 'The recruitment problem'),
           ('designs', '02', 'Three preference designs', 'Comprehensive cohort, Brewin-Bradley, Rücker'),
           ('zelen', '03', 'Zelen randomised consent', 'Single and double consent'),
           ('sport', '04', 'Real trial: SPORT', 'Randomised and observational cohorts side by side'),
           ('traps', '05', 'Traps and checklist', 'What preference arms can and cannot show')]
    body = part('why', 'Introduction', 'When patients have strong preferences',
        col('<p>Some comparisons are hard to randomise because patients, or their doctors, already prefer one option: surgery versus physiotherapy, one psychotherapy versus another, a drug versus watchful waiting. Patients with strong preferences may refuse randomisation, so the trial recruits slowly and enrols an unusual minority. Those who are randomised to the option they did not want may cross over, drop out, or report worse outcomes because of disappointment.</p>',
            '<p><b>Patient-preference designs</b> keep a randomised comparison for people willing to be randomised, and follow the rest in their chosen treatment. "Preferential randomisation" in this sense is about patient choice. It is different from the <b>response-adaptive randomisation</b> of I-SPY 2 or BATTLE, where the probability of allocation shifts toward better-performing arms; that is covered in the oncology library\'s Bayesian platform module.</p>'))
    body += part('designs', 'Designs', 'Three patient-preference designs',
        schem('Comprehensive cohort (partially randomised) design', [
            [B('Eligible patients', 'asked about preference', c='key')],
            [B('No strong preference', 'randomised', c='end'), B('Strong preference', 'treated as chosen, followed identically', c='note')],
            [B('Randomised A', c='a1'), B('Randomised B', c='a2'), B('Chose A', c='a1'), B('Chose B', c='a2')]]),
        table(['Design', 'How it works', 'What you learn'], [
            ['Comprehensive cohort (Brewin-Bradley partially randomised)', 'Patients without strong preference are randomised; those with one receive their choice; everyone is followed the same way', 'An unbiased randomised effect plus an observational comparison and an idea of who refuses randomisation'],
            ['Two-stage randomised (Rücker)', 'Patients are first randomised to "choose" or "be randomised"; the choice arm picks its treatment', 'Separately estimates the treatment effect, the effect of choosing, and the "preference effect"'],
            ['Fully randomised preference trial', 'Preference is recorded before randomisation and used as a stratification or interaction factor', 'Whether the treatment effect differs between patients who preferred A and those who preferred B']]),
        callout('<b>Only the randomised part is a fair test.</b> The preference cohorts are observational: people who choose surgery differ from people who choose physiotherapy in pain, beliefs and circumstances. Their comparison is confounded.', caveat=True))
    body += part('zelen', 'Consent-based designs', 'Zelen randomised consent designs',
        col('<p>In a <b>Zelen design</b>, patients are randomised <b>before</b> consent is sought. In the single-consent version, only those allocated to the experimental treatment are approached and offered it; controls receive usual care without being told of the trial. In the double-consent version, both groups are approached and told their allocation, and can refuse.</p>',
            '<p>The design avoids disappointment and can make recruitment feasible for treatments that are hard to blind. It is ethically contested, because controls may not know they are in a trial, and analysis must be by intention-to-treat: patients who refuse their allocated treatment stay in their randomised group, which dilutes the effect. Zelen designs are now mostly used in cohort-based pragmatic trials (the "trials within cohorts", TwiCs, approach).</p>'))
    body += part('sport', 'Real trial', 'SPORT: a randomised trial and a preference cohort, side by side',
        trial('SPORT (Spine Patient Outcomes Research Trial), intervertebral disc herniation', 'Randomised trial plus concurrent observational cohort · 13 US spine centres · 2000–2004', [
            ('Randomised cohort', '501 surgical candidates with imaging-confirmed lumbar disc herniation and ≥6 weeks of radiculopathy; open discectomy vs individualised non-operative care'),
            ('Adherence in the RCT', '50% of those assigned to surgery had surgery within 3 months; 30% of those assigned to non-operative care had surgery in the same period'),
            ('RCT result (ITT)', 'Both groups improved substantially; differences favoured surgery at all times but were small and not statistically significant for the primary outcomes. The authors concluded that, because of crossover, the ITT analysis could not establish superiority or equivalence'),
            ('Observational cohort', '743 eligible patients who declined randomisation: 528 chose surgery, 191 non-operative care'),
            ('Cohort result', 'At 3 months, greater improvement with surgery in SF-36 bodily pain (treatment effect 14.8; 95% CI 10.8–18.9) and Oswestry Disability Index (−15.2; −18.5 to −11.8); at 2 years still favouring surgery (bodily pain 10.2; 5.9–14.5)')],
            'The preference cohort was larger than the randomised one, which shows how strong preferences were. But the cohort comparison is confounded, and heavy crossover diluted the randomised comparison. Neither half alone gave a clean answer.',
            f'Weinstein JN, et al. <i>JAMA</i> 2006;296:2441–2450 ({doi("10.1001/jama.296.20.2441")}) and 2451–2459 ({doi("10.1001/jama.296.20.2451")}).',
            extra=bars('SPORT: improvement at 3 months in the observational cohort (published means)', [
                ('SF-36 bodily pain', [(40.9, C1, 'Chose surgery'), (26.0, C2, 'Chose non-operative care')]),
                ('SF-36 physical function', [(40.7, C1, 'Chose surgery'), (25.3, C2, 'Chose non-operative care')])],
                'Mean change from baseline (points)', 50, fmt=lambda v: f'{v:g}', vfmt=lambda v: f'{v:.1f}', note='Observational comparison: patients chose their treatment, so differences are subject to confounding. Source: Weinstein 2006 (JAMA 296:2451).')))
    body += part('traps', 'Pitfalls', 'Traps and a checklist',
        traps(['Pooling randomised and preference patients and analysing them as if all were randomised.',
               'Reading the preference-cohort difference as a treatment effect: it mixes treatment with patient selection.',
               'Per-protocol or as-treated analyses of a randomised trial with heavy crossover, which re-introduce selection bias.',
               'Single-consent Zelen designs without independent ethical review of the consent waiver.']),
        checklist(['Which patients were randomised, and how many refused?', 'How much crossover was there in each direction?', 'Is the primary analysis intention-to-treat?',
                   'Are preference cohorts analysed separately and labelled as observational?', 'Was preference recorded before randomisation and tested as an effect modifier?']),
        refs(['Brewin CR, Bradley C. Patient preferences and randomised clinical trials. <i>BMJ</i> 1989;299:313–315.',
              'Rücker G. A two-stage trial design for testing treatment, self-selection and treatment preference effects. <i>Stat Med</i> 1989;8:477–485.',
              'Zelen M. A new design for randomized clinical trials. <i>N Engl J Med</i> 1979;300:1242–1245.',
              'Relton C, Torgerson D, O\'Cathain A, Nicholl J. Rethinking pragmatic randomised controlled trials: introducing the "cohort multiple randomised controlled trial" design. <i>BMJ</i> 2010;340:c1066.',
              'Preference Collaborative Review Group. Patients\' preferences within randomised trials: systematic review and patient level meta-analysis. <i>BMJ</i> 2008;337:a1864.']))
    return page(2, 'Patient-Preference and Zelen Designs: Randomising When Patients Have Strong Views',
                'How comprehensive-cohort, two-stage and fully randomised preference designs work, what Zelen randomised-consent designs trade away, and what the SPORT trial of surgery for disc herniation shows about crossover and confounding.',
                toc, body)
