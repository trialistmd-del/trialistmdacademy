"""Writes quizzes/mtd-01.json … mtd-12.json for the More Trial Designs series.
Edit the questions here and run:  python quizzes/make_mtd.py   (from library-source). The correct option is
written first below; the script shuffles option order with a fixed seed so answers are spread across positions."""
import json
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))

# (prompt, [correct, wrong, wrong, wrong], explanation)  or  ('TF', prompt, True/False, explanation)
Q = {
 1: [
  ('Why are block sizes varied (for example 4 and 6) in an open-label trial?', ['So staff cannot predict the last allocations in a block', 'To increase statistical power', 'To allow unequal allocation', 'Because regulators forbid fixed blocks in blinded trials'], 'With a fixed, known block size the final allocation in each block can be deduced.'),
  ('What does minimisation do for each new patient?', ['Assigns the arm that most reduces imbalance across the chosen factors, usually with a random element', 'Assigns patients alternately', 'Randomises within each stratum using fixed blocks', 'Assigns the arm with the fewest adverse events'], 'Minimisation balances many factors at once; a weighted coin keeps it unpredictable.'),
  ('A trial uses 2:1 allocation. Relative to 1:1, about how many more patients does it need for the same power?', ['About 12.5% more', 'Twice as many', 'The same number', 'About 50% more'], 'Efficiency is 4k/(1+k)² = 8/9 = 89%, so about 1/0.89 ≈ 1.125 times as many patients.'),
  ('In a trial with four experimental arms sharing one control, roughly how large should the control arm be relative to each experimental arm?', ['About twice as large (√4)', 'The same size', 'Four times as large', 'Half as large'], 'The √k rule: the control gets √k patients per patient in each experimental arm.'),
  ('TF', 'Allocation by date of birth or hospital number counts as randomisation if it produces balanced groups.', False, 'It is quasi-random and predictable, so allocation cannot be concealed.'),
  ('Why should stratification factors be included in the analysis?', ['Ignoring them gives standard errors that are too large and loses power', 'Otherwise the trial is not randomised', 'They replace the primary endpoint', 'Regulators require p-values for baseline balance'], 'The analysis should reflect the randomisation design.'),
 ],
 2: [
  ('In a comprehensive cohort design, what happens to patients with a strong treatment preference?', ['They receive their chosen treatment and are followed with the same schedule', 'They are excluded from the study', 'They are randomised anyway', 'They are analysed with the randomised patients'], 'The preference cohort runs alongside the randomised trial.'),
  ('Why can the preference-cohort difference in SPORT not be read as a treatment effect?', ['Patients chose their treatment, so the comparison mixes treatment with patient selection', 'The cohort was too small', 'Outcomes were measured differently', 'The trial had no control group'], 'Observational comparisons are subject to confounding.'),
  ('In SPORT\'s randomised trial, what weakened the intention-to-treat comparison?', ['Heavy crossover between surgery and non-operative care', 'Too short follow-up', 'Unblinded outcome assessors only', 'An unequal allocation ratio'], 'About half of those assigned surgery had it within 3 months and 30% of those assigned non-operative care crossed to surgery.'),
  ('What is distinctive about a Zelen (randomised consent) design?', ['Patients are randomised before consent, and only those allocated to the new treatment are asked to consent to it', 'Consent is never sought', 'Patients choose their own arm', 'Randomisation happens after the outcome is known'], 'It reduces disappointment bias but raises ethical concerns about consent.'),
  ('TF', 'Per-protocol analyses of a trial with heavy crossover remove the selection bias introduced by crossover.', False, 'They re-introduce selection bias, because who crosses over is not random.'),
  ('When is a preference design most useful?', ['When many eligible patients refuse randomisation because they want a particular treatment', 'When the drug is a generic', 'When outcomes are measured by laboratory tests only', 'When blinding is easy'], 'It lets researchers study the patients who would not be randomised, and check generalisability.'),
 ],
 3: [
  ('In a 2×2 factorial trial of drugs A and B, how is the effect of A estimated?', ['By comparing all patients given A with all not given A (the margins)', 'By comparing A only with neither', 'By comparing A + B with B only', 'It cannot be estimated without a separate trial'], 'Each patient contributes to both comparisons, which is why factorial trials are efficient.'),
  ('What assumption makes the "two trials for the price of one" efficiency valid?', ['No important interaction between A and B', 'Both drugs work', 'The drugs have the same side effects', 'Equal numbers in every cell'], 'If the effect of A depends on B, the margin estimates are averages that may mislead.'),
  ('In ISIS-2, what was 5-week vascular mortality with both streptokinase and aspirin compared with neither?', ['8.0% vs 13.2%', '9.2% vs 12.0%', '9.4% vs 11.8%', '10.7% vs 10.7%'], 'Combining the two drugs gave the largest reduction, consistent with additive effects.'),
  ('In HOPE-3, which factor reduced major cardiovascular events?', ['Rosuvastatin, not blood-pressure lowering overall', 'Blood-pressure lowering, not rosuvastatin', 'Both equally', 'Neither'], 'The factorial design gave a clear answer for each question separately.'),
  ('TF', 'A factorial trial powered for main effects is usually well powered to detect an interaction.', False, 'Detecting an interaction needs roughly four times as many patients as a main effect of the same size.'),
  ('Why did VITAL test vitamin D and omega-3 together in one factorial trial?', ['To answer two prevention questions in one large population at little extra cost', 'To test their interaction as the primary aim', 'Because they are always given together', 'Because separate trials were forbidden'], 'Prevention trials are large and long, so factorial designs are attractive.'),
 ],
 4: [
  ('What is the main advantage of a crossover design?', ['Each patient is their own control, so fewer patients are needed', 'It avoids the need for blinding', 'It works for any disease', 'It removes period effects'], 'Between-patient variation drops out of the comparison.'),
  ('A parallel trial needs 120 patients and the within-patient correlation is 0.6. Roughly how many patients does a 2×2 crossover need?', ['24', '60', '96', '120'], 'n × (1 − ρ)/2 = 120 × 0.4 / 2 = 24.'),
  ('Which condition is least suitable for a crossover trial?', ['An acute infection that is cured by treatment', 'Chronic neuropathic pain', 'Stable hypertension', 'Bioequivalence in healthy volunteers'], 'The condition must return to baseline between periods.'),
  ('How should carryover be handled?', ['Prevent it with an adequate washout and end-of-period measurements', 'Test for it first and then analyse period 1 only', 'Ignore it, because randomisation balances it', 'Add a third period'], 'Grizzle\'s two-stage approach inflates type I error and is discredited.'),
  ('TF', 'In the Gilron 2009 crossover trial, the combination of gabapentin and nortriptyline gave lower pain than either drug alone.', True, 'Mean pain was 2.3 on the combination vs 3.2 (gabapentin) and 2.9 (nortriptyline).'),
  ('Why does drop-out hurt a crossover more than a parallel trial?', ['A patient who leaves after period 1 provides no within-patient comparison', 'Drop-outs must be replaced by new patients', 'It changes the allocation ratio', 'It invalidates the washout'], 'Completers carry the information in a crossover.'),
 ],
 5: [
  ('What question does an individual N-of-1 trial answer?', ['Does this treatment help this particular patient?', 'Does the treatment work on average in the population?', 'What is the maximum tolerated dose?', 'Is the drug bioequivalent to a generic?'], 'It is a multiple crossover within one person.'),
  ('In StatinWISE, how did muscle symptom scores compare between statin and placebo periods?', ['No difference: −0.11 (95% CI −0.36 to 0.14)', 'Much worse on statin', 'Much worse on placebo', 'The trial was stopped for harm'], 'Symptoms were as common on placebo as on atorvastatin.'),
  ('What practical result followed StatinWISE for participants?', ['About two thirds of completers planned to restart long-term statins', 'Most stopped statins permanently', 'All switched to a different statin', 'None changed treatment'], 'The individual results changed patient decisions.'),
  ('How should results from a series of N-of-1 trials be combined?', ['With a hierarchical (mixed or Bayesian) model that estimates between-patient variation', 'By simple averaging of each patient\'s mean difference', 'By counting how many patients improved', 'They cannot be combined'], 'The model gives both a population estimate and heterogeneity.'),
  ('TF', 'An unblinded "try it and see" period counts as an N-of-1 trial.', False, 'N-of-1 trials need randomised order and, ideally, blinding to control placebo and nocebo effects.'),
  ('Which requirement does an N-of-1 trial share with any crossover?', ['A stable condition with a rapid, reversible treatment effect', 'A mortality endpoint', 'At least 100 patients', 'A biosimilar comparator'], 'The same suitability rules as Module 4 apply.'),
 ],
 6: [
  ('What is the standard bioequivalence criterion?', ['The 90% CI of the test/reference geometric mean ratio for AUC and Cmax within 80.00–125.00%', 'The 95% CI of the difference within ±20%', 'p > 0.05 for the difference', 'The point estimate within 90–110%'], 'Average bioequivalence uses the 90% CI on the log scale.'),
  ('Why is the limit 125% rather than 120%?', ['The limits are symmetric on the log scale: 1/0.8 = 1.25', 'Generics may be up to 25% stronger', 'It is a historical typing error', 'To allow for food effects'], 'Log-transformed data give multiplicative limits.'),
  ('A 90% CI corresponds to which testing procedure?', ['Two one-sided tests (TOST), each at 5%', 'One two-sided test at 10%', 'A superiority test at 5%', 'A chi-squared test'], 'Each one-sided test rejects one direction of non-equivalence.'),
  ('When can EMA widen the Cmax limits up to 69.84–143.19%?', ['For highly variable drugs with reference within-subject CV ≥50%, shown in a replicate design', 'For any drug with a long half-life', 'For narrow-therapeutic-index drugs', 'Whenever the study fails'], 'ABEL scales limits to CVwR, capped at 50%, with a point-estimate constraint.'),
  ('TF', 'A narrow-therapeutic-index drug such as warfarin may need tighter limits (EMA 90.00–111.11% for AUC).', True, 'Small exposure differences matter clinically for NTI drugs.'),
  ('What did the FDA-funded tacrolimus replicate BE study in transplant recipients show?', ['Innovator and two generics, and the two generics with each other, met FDA BE criteria in patients', 'Generic tacrolimus caused more acute rejections', 'Healthy-volunteer BE did not apply to patients', 'Only the kidney cohort met the criteria'], 'All comparisons met FDA average and scaled BE; EMA NTI limits were narrowly missed for one comparison.'),
  ('Why are BE studies usually done in healthy volunteers?', ['The question is about the formulation, and healthy volunteers reduce variability', 'Patients cannot take generics', 'Regulators forbid patient studies', 'Healthy volunteers metabolise drugs faster'], 'Exceptions include cytotoxic drugs, studied in patients.'),
 ],
 7: [
  ('Why is bioequivalence alone not enough for a biosimilar?', ['A protein made in living cells cannot be identical to the originator, so similarity in structure and function must be shown', 'Biosimilars are given intravenously', 'Biosimilars have no reference product', 'Regulators require two phase 3 trials'], 'The standard is "highly similar, with no clinically meaningful differences".'),
  ('Which step is the foundation of the totality-of-evidence approach?', ['Comparative analytical assessment', 'The comparative efficacy study', 'Post-marketing pharmacovigilance', 'Animal toxicology'], 'Analytics are the most sensitive way to detect differences.'),
  ('What was PLANETRA\'s ACR20 result at week 30?', ['60.9% vs 58.6%; 95% CI of the difference −6% to 10%, within ±15%', 'CT-P13 was superior to infliximab', '45% vs 60%, outside the margin', 'The trial was stopped early'], 'Equivalence was shown, supporting extrapolation to other indications.'),
  ('Why did HERITAGE use overall response rate rather than overall survival?', ['ORR is more sensitive to small differences and is less affected by later treatments', 'Survival data were not collected', 'Regulators forbid survival endpoints', 'ORR needs more patients'], 'Sensitive endpoints are chosen to detect differences.'),
  ('TF', 'FDA\'s October 2025 draft guidance proposed that comparative efficacy studies may generally not be needed for therapeutic proteins with adequate analytical and PK data.', True, 'It reflects experience that such studies rarely reveal differences missed by analytics.'),
  ('A biosimilar shows a numerically higher response rate than the reference. How should this be read?', ['Within the equivalence margin it supports similarity; it is not evidence of superiority', 'As proof the biosimilar is better', 'As a trial failure', 'As evidence of higher immunogenicity'], 'Equivalence trials are not designed to show superiority.'),
 ],
 8: [
  ('What did NOR-SWITCH test?', ['Whether one switch from originator infliximab to CT-P13 was non-inferior to staying on the originator', 'Whether CT-P13 was superior to infliximab', 'Multiple alternating switches with PK endpoints', 'Switching between two different TNF inhibitors'], 'A single non-medical switch across six diseases.'),
  ('NOR-SWITCH disease worsening was 26% vs 30% with a 15-point margin. What does the 95% CI (−12.7 to 3.9) mean?', ['Non-inferiority was shown, though up to 12.7 points more worsening is compatible with the data', 'The products are identical', 'CT-P13 was inferior', 'Superiority of CT-P13'], 'Non-inferior is not the same as identical.'),
  ('Why do multiple-switch interchangeability studies use PK as the primary endpoint?', ['Exposure is the most sensitive signal of immunogenicity-driven differences', 'Efficacy cannot be measured in psoriasis', 'PK studies are cheaper only', 'Regulators forbid efficacy endpoints'], 'VOLTAIRE-X measured AUCτ and Cmax after the last switch.'),
  ('What did VOLTAIRE-X find after three switches?', ['AUCτ ratio 105.2% and Cmax ratio 101.1%, both within 80–125%', 'Exposure fell by 30%', 'More anti-drug antibodies with switching', 'The trial was stopped for safety'], 'It supported the first interchangeable adalimumab biosimilar in the US.'),
  ('TF', 'In open-label switching, patients who know they were switched may report more symptoms (a nocebo effect).', True, 'Blinded designs avoid this.'),
  ('What is the EU position on interchangeability since 2022?', ['EMA and HMA consider EU-approved biosimilars interchangeable; pharmacy substitution is a national decision', 'Biosimilars may never be substituted', 'A switching study is mandatory for every product', 'Only the prescriber can decide, by EU law'], 'Interchangeability at prescriber level is accepted EU-wide.'),
 ],
 9: [
  ('What is the main idea of a drop-the-arm (MAMS) design?', ['Several arms share one control, and unpromising arms are closed at planned interim analyses', 'Arms are added only after the trial ends', 'Patients drop out of one arm into another', 'The control arm is dropped once the drug works'], 'Later patients go only to arms still in contention.'),
  ('In MAMS-TB, which arms were stopped at the interim analysis?', ['Both SQ109 arms', 'The high-dose rifampicin arm', 'The control arm', 'The moxifloxacin arm only'], 'They failed the prespecified efficacy thresholds.'),
  ('Which RECOVERY result shows why pre-specified subgroups matter?', ['Dexamethasone reduced death in patients on oxygen or ventilation but not in those without oxygen', 'Hydroxychloroquine helped only ventilated patients', 'Dexamethasone harmed ventilated patients', 'All subgroups had identical effects'], 'Ventilated RR 0.64; oxygen RR 0.82; no oxygen RR 1.19.'),
  ('Why should comparisons use concurrent controls only?', ['Care and case mix change over time, so earlier controls may not be comparable', 'Concurrent controls are cheaper', 'It increases the sample size', 'Regulators forbid shared controls'], 'Time trends can bias non-concurrent comparisons.'),
  ('TF', 'An arm continuing to stage 2 of a MAMS trial is proof that the treatment works.', False, 'Continuing is a screening decision; confirmation comes at the final analysis.'),
  ('Why does the arm selected as "best" tend to overestimate its effect?', ['It was chosen partly because random variation made it look good', 'Its patients were healthier by design', 'It had more patients', 'The control arm was smaller'], 'Selection bias: confirm with new patients.'),
 ],
 10: [
  ('In a randomised withdrawal design, who is randomised?', ['Patients who responded or stayed stable during an open-label run-in on the drug', 'All screened patients', 'Only non-responders', 'Healthy volunteers'], 'Randomisation follows the enrichment phase.'),
  ('In the sorafenib randomised discontinuation trial, what proportion were progression-free at 24 weeks?', ['50% on sorafenib vs 18% on placebo', '18% vs 50%', '73% vs 65%', '29% vs 24%'], 'Stable patients who continued sorafenib did better than those switched to placebo.'),
  ('In FREEDOM, what fraction lost therapeutic response by the end of double-blind treatment?', ['32% on pregabalin vs 61% on placebo', '61% on pregabalin vs 32% on placebo', '17% vs 50%', '50% in both'], 'Half of the placebo group lost response by day 19.'),
  ('What is the main limitation of a randomised withdrawal result?', ['It applies to patients who already responded, not to all patients who might be prescribed the drug', 'It cannot be blinded', 'It needs more patients than a parallel trial', 'It cannot use time-to-event outcomes'], 'The label should reflect the enriched population.'),
  ('TF', 'Withdrawal or rebound symptoms after switching to placebo can unblind patients and bias outcomes.', True, 'Tapering and careful outcome definitions help.'),
  ('Which FDA enrichment type does randomised withdrawal represent?', ['Predictive enrichment (selecting likely responders)', 'Prognostic enrichment', 'Practical enrichment', 'Geographic enrichment'], 'It selects patients by an observed early response.'),
 ],
 11: [
  ('What problem does the delayed-start design address?', ['Separating symptomatic benefit from slowing of the underlying disease', 'Reducing the number of patients on placebo', 'Testing two drugs at once', 'Measuring bioequivalence'], 'Both kinds of drug beat placebo in a standard trial.'),
  ('Why does a purely symptomatic drug fail the delayed-start test?', ['The delayed-start group catches up once it receives the drug', 'It never beats placebo in phase 1', 'It causes more drop-outs', 'Its effect is too large'], 'A persistent gap suggests disease modification.'),
  ('Which result did rasagiline 1 mg achieve in ADAGIO?', ['All three hierarchical endpoints, including week-72 UPDRS change 2.82 vs 4.52', 'None of the endpoints', 'Only the phase 1 slope', 'Superiority for 2 mg but not 1 mg'], 'The 1 mg dose met all three; 2 mg did not.'),
  ('Why was ADAGIO not accepted as proof of disease modification?', ['The 2 mg dose failed and the 1.7-point difference was of uncertain clinical importance', 'The trial was not randomised', 'It lacked a placebo phase', 'It used healthy volunteers'], 'Inconsistent dose findings weakened the conclusion.'),
  ('TF', 'Open-label extensions in which placebo patients later start drug are as reliable as a planned double-blind delayed-start phase.', False, 'Open-label extensions lose blinding and randomised comparability.'),
  ('What does the slope non-inferiority test in phase 2 check?', ['That the two groups worsen in parallel, so the gap is stable rather than closing', 'That the drug is safe', 'That phase 1 was long enough', 'That the delayed group improved faster'], 'A closing gap would suggest only a lag in symptomatic effect.'),
 ],
 12: [
  ('Why randomise clusters rather than individuals?', ['The intervention works at group level or individual randomisation would cause contamination', 'Cluster trials need fewer participants', 'It removes the need for consent', 'It always increases power'], 'Examples: community health worker programmes, hospital policies.'),
  ('With clusters of 100 and ICC 0.02, what is the design effect?', ['2.98', '1.02', '2.00', '100'], 'DE = 1 + (m − 1)ρ = 1 + 99 × 0.02 = 2.98.'),
  ('What did the Nepal chlorhexidine trial find for severe omphalitis?', ['A 75% reduction (IRR 0.25) vs dry cord care', 'No effect', 'An increase with chlorhexidine', 'Soap and water was best'], 'Neonatal mortality was also 24% lower overall and 34% lower if enrolled within 24 h.'),
  ('What is the key analytical challenge in a stepped-wedge trial?', ['The intervention effect is confounded with calendar time unless time is modelled', 'There is no control period', 'Clusters never cross over', 'ICC cannot be estimated'], 'Later periods have more clusters on the intervention.'),
  ('TF', 'Analysing a cluster trial as if individuals were randomised gives confidence intervals that are too narrow.', True, 'Clustering must be accounted for with mixed models or GEE.'),
  ('Which design choice usually improves a cluster trial\'s efficiency most?', ['More, smaller clusters rather than fewer, larger ones', 'Fewer, larger clusters', 'Unequal cluster sizes', 'Ignoring the ICC'], 'The design effect grows with cluster size.'),
 ],
}


def main():
    rnd = random.Random(2026)
    for m, items in Q.items():
        out = []
        for k, it in enumerate(items):
            if it[0] == 'TF':
                _, prompt, ans, exp = it
                out.append({'id': f'q{k + 1}', 'type': 'tf', 'prompt': prompt, 'answer': ans, 'explanation': exp})
            else:
                prompt, opts, exp = it
                order = list(range(len(opts)))
                rnd.shuffle(order)
                out.append({'id': f'q{k + 1}', 'type': 'mcq', 'prompt': prompt, 'options': [opts[i] for i in order], 'answer': order.index(0), 'explanation': exp})
        json.dump(out, open(os.path.join(HERE, f'mtd-{m:02d}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('quizzes:', len(Q), 'modules,', sum(len(v) for v in Q.values()), 'questions')


if __name__ == '__main__':
    main()
