from tmd_md import *  # noqa


def build():
    toc = [('what', '01', 'Start everyone on drug, then randomise', 'The randomised withdrawal idea'),
           ('variants', '02', 'Variants', 'RDT, EERW, maintenance withdrawal'),
           ('sorafenib', '03', 'Real trial: sorafenib RDT', 'Disease stabilisation in kidney cancer'),
           ('freedom', '04', 'Real trial: FREEDOM', 'Pregabalin in fibromyalgia'),
           ('enrich', '05', 'Enrichment more broadly', 'FDA\'s three kinds of enrichment'),
           ('traps', '06', 'Traps and checklist', 'What a withdrawal trial cannot tell you')]
    body = part('what', 'Introduction', 'Start everyone on the drug, then randomise',
        col('<p>In a <b>randomised withdrawal</b> design, all patients first receive the experimental drug openly (the run-in or enrichment phase). Those who respond, or at least do not progress, are then randomised to continue the drug or switch to placebo, usually double-blind. The outcome is loss of response, relapse or progression after randomisation. The design asks: <b>in patients who appear to benefit, does stopping the drug make them worse?</b></p>'),
        schem('Randomised withdrawal design', [
            [B('Open-label run-in', 'all patients on experimental drug', 'non-responders and intolerant patients leave here', c='key')],
            [B('Responders or stable disease', 'eligible for randomisation', c='a3')],
            [B('Continue drug', 'double-blind', c='a1'), B('Switch to placebo', 'double-blind', c='a2')],
            [B('Time to loss of response / relapse / progression', c='end')]]),
        col('<p>Advantages: fewer patients on placebo for long, a population enriched for drug-sensitive patients (more power), and placebo exposure limited to people who can be rescued quickly. It suits chronic symptomatic conditions (pain, psychiatry, epilepsy), maintenance treatment, and cytostatic drugs that stabilise rather than shrink disease.</p>'))
    body += part('variants', 'Variants', 'Variants of the design',
        table(['Variant', 'Run-in', 'Typical use'], [
            ['Randomised discontinuation trial (RDT)', 'Fixed period on drug; only "stable" patients randomised (clear responders often stay on drug)', 'Phase 2 cytostatic oncology drugs'],
            ['Enriched enrolment randomised withdrawal (EERW)', 'Titration to an effective dose; responders randomised', 'Chronic pain, fibromyalgia, opioid analgesics'],
            ['Maintenance or relapse-prevention withdrawal', 'Long stabilisation on drug (often months)', 'Schizophrenia, bipolar disorder, depression, epilepsy, inflammatory diseases']]))
    body += part('sorafenib', 'Real trial', 'Sorafenib randomised discontinuation trial',
        trial('Sorafenib RDT in metastatic renal cell carcinoma', 'Phase 2 randomised discontinuation trial, placebo-controlled · 12-week open-label run-in on sorafenib 400 mg twice daily', [
            ('Run-in', '202 patients treated; 73 had ≥25% tumour shrinkage and continued open sorafenib; those with ≥25% growth stopped'),
            ('Randomised', '65 patients with stable disease (change &lt;25%): sorafenib 32, placebo 33'),
            ('Primary endpoint', 'Progression-free at 24 weeks after starting sorafenib: 50% vs 18% (P=0.0077)'),
            ('Secondary', 'Median PFS from randomisation 24 vs 6 weeks; 28 patients progressing on placebo were re-treated with sorafenib')],
            'Tumour shrinkage was uncommon, so response rate would have under-called the drug. Randomising stable patients separated drug-induced stabilisation from slow natural history, and supported the phase 3 TARGET trial.',
            f'Ratain MJ, et al. <i>J Clin Oncol</i> 2006;24:2505–2512. {doi("10.1200/JCO.2005.03.6723")}'))
    body += part('freedom', 'Real trial', 'FREEDOM: pregabalin in fibromyalgia',
        trial('FREEDOM', 'Multicentre, double-blind, placebo-controlled randomised withdrawal (EERW) · adults with fibromyalgia and pain ≥40 mm on a 100-mm VAS', [
            ('Open-label phase', '1051 patients; 6 weeks titrating to their optimal dose (300, 450 or 600 mg/day); 178 (17%) stopped for adverse events'),
            ('Randomisation criteria', '≥50% pain reduction and "much" or "very much improved" on PGIC'),
            ('Randomised', '566: placebo 287, pregabalin 279; 26 weeks double-blind'),
            ('Primary endpoint', 'Time to loss of therapeutic response (&lt;30% pain reduction from open-label baseline, or worsening)'),
            ('Result', 'Half of the placebo group lost response by day 19; at the end, LTR 61% placebo vs 32% pregabalin (P&lt;0.0001)')],
            'The trial shows durability of benefit in responders. It does not show how many unselected patients benefit: roughly half the patients who entered were never randomised.',
            f'Crofford LJ, et al. <i>Pain</i> 2008;136:419–431. {doi("10.1016/j.pain.2008.02.027")}',
            extra=bars('FREEDOM: loss of therapeutic response by the end of double-blind treatment (published)', [('Loss of response', [(32, C1, 'Pregabalin'), (61, C2, 'Placebo')])],
                       'Patients', 80, note='Randomised responders only (n=566 of 1051 who entered). Source: Crofford 2008.')))
    body += part('enrich', 'Context', 'Enrichment more broadly',
        col('<p>FDA\'s 2019 guidance <i>Enrichment Strategies for Clinical Trials to Support Determination of Effectiveness</i> describes three types. <b>Practical enrichment</b> reduces noise (excluding unreliable measurements, placebo responders in a lead-in). <b>Prognostic enrichment</b> selects patients likely to have events, which raises absolute effects and power (for example high-risk cardiovascular populations). <b>Predictive enrichment</b> selects patients likely to respond, by biomarker or by an observed early response, which is what randomised withdrawal does.</p>'),
        callout('<b>Labels follow the population.</b> If a trial enrolled only responders, the label and the clinical message should say the evidence is about maintaining benefit, and the overall response rate comes from the open phase.'))
    body += part('traps', 'Pitfalls', 'Traps and a checklist',
        traps(['Quoting the post-randomisation effect as if it applied to all patients who might be prescribed the drug.',
               'Unblinding by withdrawal effects: patients switched to placebo may notice rebound or withdrawal symptoms, which can bias outcomes (and withdrawal itself can harm).',
               'Ignoring tolerability losses in the open phase, which do not appear in the randomised comparison.', 'Run-in so short that natural fluctuation, not drug, explains "response".']),
        checklist(['How many entered the run-in, how many were randomised, and why were the rest excluded?', 'How was response defined for randomisation?', 'Was withdrawal tapered and blinded?',
                   'What rescue was allowed after loss of response?', 'Do the label and conclusions match the enriched population?']),
        refs(['Kopec JA, Abrahamowicz M, Esdaile JM. Randomized discontinuation trials: utility and efficiency. <i>J Clin Epidemiol</i> 1993;46:959–971.',
              'Rosner GL, Stadler W, Ratain MJ. Randomized discontinuation design: application to cytostatic antineoplastic agents. <i>J Clin Oncol</i> 2002;20:4478–4484.',
              'US FDA. Enrichment strategies for clinical trials to support determination of effectiveness of human drugs and biological products. Guidance for industry, 2019.',
              'Ratain MJ, et al. <i>J Clin Oncol</i> 2006;24:2505–2512.', 'Crofford LJ, et al. <i>Pain</i> 2008;136:419–431.']))
    return page(10, 'Randomised Withdrawal and Enrichment Designs',
                'How randomised withdrawal, randomised discontinuation and enriched-enrolment designs work, what the sorafenib RDT and the FREEDOM pregabalin trial showed, and why results apply only to the enriched population.',
                toc, body)
