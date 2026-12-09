"""Writes quizzes/chr-01.json … chr-14.json for the Reading Trial Charts series.
Edit the questions here and run:  python quizzes/make_chr.py   (from library-source). The correct option is
written first below; the script shuffles option order with a fixed seed so answers are spread across positions."""
import json
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))

# (prompt, [correct, wrong, wrong, wrong], explanation)  or  ('TF', prompt, True/False, explanation)
Q = {
 1: [
  ('Two hazard ratios, 0.5 and 2.0, are drawn on a forest plot. Why should the axis be logarithmic?', ['So that a halving and a doubling sit the same distance from 1', 'Because hazard ratios cannot be below 1', 'To make small effects look larger', 'Because confidence intervals are always symmetric on a linear axis'], 'Ratios are multiplicative; on a log axis 0.5 and 2 are equally far from 1, and their CIs become symmetric.'),
  ('Which error bar shrinks as the sample size grows?', ['The standard error', 'The standard deviation', 'The range', 'The interquartile range'], 'SE = SD/√n, so it falls with larger samples; the SD describes patient-to-patient spread and does not.'),
  ('TF', 'If the 95% confidence intervals of two group means overlap, the difference between the groups cannot be statistically significant.', False, 'Intervals can overlap by up to about a quarter of their length while p is still below 0.05. Test the CI of the difference.'),
  ('A risk falls from 2% to 1%. What is the number needed to treat?', ['100', '50', '2', '1'], 'Absolute risk reduction = 1 percentage point = 0.01; NNT = 1/0.01 = 100.'),
  ('A bar chart of response rates starts its y-axis at 60%. What is the problem?', ['Bar length no longer represents the value, so differences look exaggerated', 'Bar charts must use a log axis', 'Response rates should be shown as lines', 'Nothing, as long as the bars are labelled'], 'Bars encode values by length, so their axis should start at zero.'),
  ('In a mean-change plot, why read the "n analysed" row under each visit?', ['Later means may describe a smaller, selected group of patients', 'It shows the statistical power at each visit', 'It gives the number of adverse events', 'It is needed to convert SD to SE only'], 'Drop-out shrinks the denominator; later means describe the patients who remained.'),
 ],
 2: [
  ('What does a small vertical tick on a Kaplan-Meier curve represent?', ['A censored patient: follow-up ended without the event', 'A patient who had the event', 'A protocol deviation', 'A scheduled scan'], 'Ticks mark censoring; drops mark events.'),
  ('Why are drops at the right-hand end of a KM curve often larger?', ['The same event is divided by fewer patients still at risk', 'Events become more severe later', 'Censored patients are counted as events', 'The curve is smoothed at the tail'], 'Each step multiplies the curve by (1 − events/number at risk).'),
  ('How is the median read from a KM curve?', ['The first time the curve reaches 50% or below', 'The time when half the patients have been censored', 'The average follow-up time', 'The midpoint of the x-axis'], 'Read across from 50% to the curve and down to the time axis.'),
  ('Which method best estimates median follow-up?', ['Reverse Kaplan-Meier, treating censoring as the event', 'Median time to the event', 'Mean time on treatment', 'Time from first patient in to data cut-off'], 'Reverse KM avoids understating follow-up because early events stop contributing.'),
  ('TF', 'A median that is "not reached" means the drug cures most patients.', False, 'It means fewer than half have had the event so far; follow-up may simply be short.'),
  ('What does the number-at-risk table tell you?', ['How many patients are still followed and event-free at each time, and so how reliable that part of the curve is', 'How many events occurred in each interval', 'The number of patients randomised to each arm only', 'The number of patients who responded'], 'Few patients at risk means an imprecise, jumpy estimate.'),
 ],
 3: [
  ('A trial reports HR 0.68 for progression. Which reading is correct?', ['At any time, patients still progression-free on the drug have about 32% lower risk of progressing', '32% fewer patients progressed', 'Patients live 32% longer', 'The drug works in 68% of patients'], 'The HR is a ratio of instantaneous event rates, assumed constant over time.'),
  ('KM curves overlap for 4 months, then separate. What does this imply for a single hazard ratio?', ['Hazards are not proportional; the HR averages periods of no effect and large effect and depends on follow-up', 'The HR is unaffected', 'The log-rank test gains power', 'The HR must be above 1'], 'Delayed separation breaks the proportional-hazards assumption.'),
  ('What is the restricted mean survival time (RMST)?', ['The area under the survival curve up to a chosen time τ: mean event-free time within that window', 'The median survival in months', 'The survival rate at τ', 'The hazard ratio restricted to τ'], 'RMST gives an absolute, interpretable effect that is valid under non-proportional hazards.'),
  ('Under proportional hazards, control survival at 12 months is 40% and HR = 0.5. What is drug survival at 12 months?', ['About 63% (0.40 raised to the power 0.5)', '80%', '20%', '50%'], 'S_drug(t) = S_control(t)^HR = 0.40^0.5 ≈ 0.63.'),
  ('TF', 'On a log(−log S) versus log time plot, parallel lines for the two arms are consistent with proportional hazards.', True, 'Converging or crossing lines suggest non-proportional hazards.'),
  ('Why can an overall survival HR be diluted toward 1?', ['Control patients crossing over to the drug after progression', 'Too many censored patients', 'Using a log axis', 'Reporting the median'], 'Crossover gives control patients the drug later, shrinking the survival difference.'),
 ],
 4: [
  ('In a subgroup forest plot, what is the right test of whether the drug works differently in men and women?', ['The test for interaction between sex and treatment', 'Whether each subgroup\'s p-value is below 0.05', 'Whether the female CI crosses 1', 'The overall log-rank test'], 'Compare the effects, not the subgroup p-values.'),
  ('A small subgroup has an HR of 0.45 with a CI from 0.28 to 0.71, while the overall HR is 0.69. How should you read it?', ['Consistent with the overall effect; the wide CI reflects few patients', 'Proof the drug works best in that subgroup', 'Evidence of harm', 'Evidence that randomisation failed'], 'Extreme estimates in small subgroups are expected by chance.'),
  ('What does the size of the square in a forest plot usually show?', ['The weight or amount of information (events, inverse variance)', 'The size of the effect', 'The p-value', 'The number of sites'], 'Bigger boxes carry more information.'),
  ('In a meta-analysis forest plot, what does the diamond represent?', ['The pooled estimate (centre) and its confidence interval (width)', 'The largest trial', 'The prediction interval only', 'The median of the trial estimates'], 'The diamond summarises the pooled result.'),
  ('TF', 'With 20 independent subgroup factors tested at p < 0.05 and no true differences, about one "significant" interaction is expected by chance.', True, '20 × 0.05 = 1.'),
  ('What does a high I² in a meta-analysis indicate?', ['Much of the variation between trials is beyond chance (heterogeneity)', 'The pooled effect is large', 'Publication bias is proven', 'The trials are all very precise'], 'High I² means a single pooled number may hide real differences.'),
 ],
 5: [
  ('Relapse can be pre-empted by death from other causes. What happens if deaths are censored and 1 − KM is plotted?', ['The relapse risk is overestimated', 'The relapse risk is underestimated', 'Nothing changes', 'The curve becomes a hazard ratio'], 'Censoring assumes those patients could still relapse, inflating the estimate.'),
  ('Which estimator gives the actual proportion of patients who relapse when death competes?', ['The Aalen-Johansen cumulative incidence function', 'Kaplan-Meier', 'Reverse Kaplan-Meier', 'Log-rank'], 'The cumulative incidence function accounts for competing events.'),
  ('In a stacked cumulative incidence plot, what must be true at every time point?', ['The bands for each state add up to 100%', 'Relapse is always the largest band', 'Bands never change size', 'The y-axis is logarithmic'], 'Each patient is in exactly one state.'),
  ('Which hazard ratio relates directly to the cumulative incidence curve?', ['The Fine-Gray subdistribution hazard ratio', 'The cause-specific hazard ratio', 'The odds ratio', 'The log-rank statistic'], 'Subdistribution HRs map to cumulative incidence; cause-specific HRs to event rates among those still at risk.'),
  ('TF', 'In a large cardiovascular outcomes trial, cutting the y-axis to 0–14% is acceptable as long as you read the absolute differences.', True, 'Event rates are low, so the axis is cut legitimately, but the visual gap overstates absolute differences.'),
  ('A composite endpoint (CV death, MI or stroke) improves. What should you check next?', ['Which components drive the result', 'Only the overall p-value', 'The y-axis colour', 'Whether the curve starts at 100%'], 'A composite is only as convincing as its most important component.'),
 ],
 6: [
  ('What does each bar of a waterfall plot usually show?', ['One patient\'s best percentage change from baseline in the sum of target lesions', 'The response rate in each cohort', 'Change at the final scan only', 'Time on treatment'], 'Bars are sorted from largest increase to largest decrease.'),
  ('Under RECIST 1.1, what defines a partial response in target lesions?', ['At least a 30% decrease in the sum of diameters versus baseline', 'At least a 50% decrease versus nadir', 'Any shrinkage', 'At least a 20% decrease versus baseline'], 'PR is ≥30% decrease from baseline, with no new lesions or non-target progression.'),
  ('Under RECIST 1.1, progression in target lesions is measured against what?', ['The smallest sum on study (nadir), with ≥20% and ≥5 mm increase', 'The baseline sum, with ≥30% increase', 'The previous scan only, with any increase', 'The largest sum on study'], 'PD is ≥20% above nadir and at least 5 mm absolute.'),
  ('A bar at −22% is coloured "progressive disease". How is that possible?', ['A new lesion or unequivocal non-target progression appeared', 'It is a plotting error', 'Shrinkage below −20% counts as progression', 'The patient was not evaluable'], 'The colour is the overall response, which includes new and non-target lesions.'),
  ('TF', 'Counting bars below −30% gives the objective response rate.', False, 'Response also needs confirmation (often), no new lesions and no non-target progression.'),
  ('Which information does a waterfall plot not show?', ['How long each response lasted', 'The depth of shrinkage', 'Which patients grew', 'Best response category by colour'], 'Pair it with a swimmer plot or a duration-of-response analysis.'),
 ],
 7: [
  ('In a swimmer plot, what does an arrow at the end of a lane mean?', ['The patient is still on treatment at data cut-off: the duration is censored', 'The patient died', 'The patient progressed', 'The dose was increased'], 'Arrows mean the story is not finished.'),
  ('Why can you not read a median duration of response directly from the lanes?', ['Many lanes are ongoing (censored), so a Kaplan-Meier estimate is needed', 'Lanes are not to scale', 'Only non-responders are shown', 'Lanes start at different dates'], 'Censoring must be handled with KM methods.'),
  ('What does a swimmer plot add that a waterfall plot lacks?', ['Timing and duration of benefit, and reasons treatment stopped', 'Depth of tumour shrinkage', 'A p-value', 'Randomised comparison'], 'Waterfall = depth; swimmer = timing and duration.'),
  ('TF', 'Time to response in a swimmer plot depends partly on the scan schedule.', True, 'Responses are only detected at scheduled scans.'),
  ('A swimmer plot shows only responders. What is the risk?', ['It hides how many patients progressed quickly', 'It overstates toxicity', 'It cannot show dose reductions', 'It must use a log axis'], 'Always check how many treated patients are shown.'),
  ('Benefit continuing after a dose reduction (open circle) is a hint toward what?', ['That a lower dose may retain efficacy', 'That the drug is ineffective', 'Pseudoprogression', 'That the patient should be excluded'], 'Relevant to dose optimisation (Project Optimus).'),
 ],
 8: [
  ('What does each line of a spider plot represent?', ['One patient\'s percentage change in tumour size at each scan over time', 'One trial arm\'s mean', 'One lesion\'s diameter', 'One dose level'], 'All lines start at zero.'),
  ('On immunotherapy, a tumour grows 28% at the first scan then shrinks deeply. What is this called?', ['Pseudoprogression', 'Hyperprogression', 'Acquired resistance', 'Stable disease'], 'Uncommon apparent growth before response.'),
  ('Under iRECIST, first progression is labelled iUPD. When is it confirmed (iCPD)?', ['If the next scan 4–8 weeks later shows further progression', 'Immediately', 'After 6 months', 'Only by biopsy'], 'Confirmation allows for pseudoprogression in clinically stable patients.'),
  ('From when to when is duration of response measured?', ['From first documented response to progression or death', 'From randomisation to progression', 'From first dose to last dose', 'From response to the data cut-off only'], 'DoR is measured among responders.'),
  ('TF', 'Comparing duration of response between two arms is a fully randomised comparison.', False, 'DoR is measured only in responders, a group selected by outcome.'),
  ('A spider-plot line falls to −60% and later rises. Progression is judged against what?', ['That patient\'s own nadir (lowest point)', 'Zero', 'The cohort mean', 'The −30% line'], 'RECIST PD is relative to the smallest sum on study.'),
 ],
 9: [
  ('On a semi-log concentration-time plot, a straight terminal line indicates what?', ['First-order (exponential) elimination', 'Zero-order elimination', 'Saturated absorption', 'Enterohepatic recycling'], 'The slope is −λz; half-life = ln2/λz.'),
  ('Which summary is usually used for Cmax and AUC?', ['Geometric mean with CV%', 'Arithmetic mean only', 'Mode', 'Maximum value'], 'PK parameters are right-skewed.'),
  ('Why is Tmax usually reported as median and range?', ['It can only take the scheduled sampling times', 'It is normally distributed', 'It is the same in all subjects', 'It equals the half-life'], 'Tmax is a discrete sampled time.'),
  ('Roughly how long does a drug take to reach steady state with repeated dosing?', ['4–5 half-lives, regardless of dose', 'One dosing interval', 'It depends only on the dose', 'Two Tmax values'], 'Steady state depends on half-life.'),
  ('In a power-model dose-proportionality plot, exact proportionality corresponds to what slope on log-log axes?', ['1', '0', '0.5', '2'], 'AUC = α·dose^β with β = 1.'),
  ('TF', 'On an Emax dose-response curve, doses well above the ED50 usually add little extra effect.', True, 'The curve plateaus; extra dose mainly adds toxicity.'),
 ],
 10: [
  ('What does an exposure-response plot use on the x-axis instead of assigned dose?', ['Each patient\'s measured or predicted exposure (AUC, Cmin, Cmax)', 'Time since randomisation', 'Body weight only', 'Response rate'], 'Natural variation in exposure is used to study effects.'),
  ('Efficacy plateaus while toxicity keeps rising with exposure. What does this suggest?', ['A lower dose may keep most of the benefit with less toxicity', 'The highest dose is always best', 'The drug is inactive', 'Exposure is irrelevant'], 'This is the therapeutic-window reasoning behind dose optimisation.'),
  ('All patients received the same antibody dose, yet survival is best in the highest-exposure quartile. What is a likely explanation?', ['Confounding: sicker patients clear the drug faster and have worse prognosis', 'Proof that higher doses improve survival', 'Measurement error only', 'Randomisation failure'], 'Clearance tracks disease burden (e.g. pembrolizumab, Turner 2018).'),
  ('TF', 'Survival curves split by exposure quartile are a randomised comparison.', False, 'Patients "choose" exposure through their biology.'),
  ('Which approach helps reduce confounding in exposure-response analyses?', ['Using early or baseline exposure and adjusting for prognostic factors', 'Using steady-state exposure only', 'Ignoring covariates', 'Plotting on a linear scale'], 'Also compare with randomised dose arms.'),
  ('Why show quartile points with the model curve?', ['To check that the model fits the observed data', 'To replace the model', 'To show the p-value', 'To indicate dose levels'], 'The model should pass through the observed rates.'),
 ],
 11: [
  ('What does the right-hand panel of an AE dot plot (Amit 2008) usually show?', ['The risk difference (or relative risk) between arms with a 95% CI', 'Grade ≥3 events only', 'Time to onset', 'Number of deaths'], 'Left panel: incidence; right panel: difference with uncertainty.'),
  ('In a butterfly chart, dark bars inside pale bars typically show what?', ['Grade ≥3 events within any-grade events', 'Placebo inside drug', 'Serious events inside deaths', 'Discontinuations'], 'Severity matters as much as frequency.'),
  ('On an eDISH plot, which quadrant contains potential Hy\'s law cases?', ['Upper right: ALT > 3 × ULN and bilirubin > 2 × ULN', 'Lower right', 'Upper left', 'Lower left'], 'Hepatocellular injury with jaundice.'),
  ('What is Temple\'s corollary on an eDISH plot?', ['Transaminase elevations without jaundice (lower right quadrant)', 'Bilirubin rise alone', 'Normal liver tests', 'A confirmed Hy\'s law case'], 'An excess on drug suggests liver-injury potential.'),
  ('TF', 'Patients on a drug for three times longer than placebo can report more AEs simply because of longer exposure.', True, 'Exposure-adjusted incidence rates correct for this.'),
  ('Why are many unadjusted p-values for individual AEs not confirmatory?', ['With many comparisons, some differences appear by chance and rare real harms can look non-significant', 'Safety data cannot be analysed', 'AEs are always pre-specified endpoints', 'P-values are not allowed for safety'], 'Safety graphics show signals; they do not settle them.'),
 ],
 12: [
  ('What is the anchor number in a CONSORT flow diagram from which every later box should reconcile?', ['The number randomised in each arm', 'The number screened', 'The number analysed per protocol', 'The number of sites'], 'ITT keeps every randomised patient in the assigned arm.'),
  ('22 patients stopped for adverse events on drug versus 6 on placebo. What concern does this raise?', ['Patients remaining later differ between arms, and side effects may unblind', 'Randomisation was not done', 'The trial must be stopped', 'Nothing, discontinuations are irrelevant'], 'Differential drop-out biases completer analyses.'),
  ('Three patients randomised to the drug never received a dose. Where do they belong?', ['In the ITT analysis, but not in the safety set', 'Excluded from all analyses', 'In the placebo arm', 'In the per-protocol set'], 'ITT includes them; safety sets usually require at least one dose.'),
  ('How many items does the CONSORT 2025 checklist contain?', ['30', '25', '22', '37'], 'CONSORT 2025: 30 items plus the participant flow diagram.'),
  ('TF', 'A per-protocol set that removes many more patients from one arm than the other is still a randomised comparison.', False, 'Post-randomisation exclusions can break the balance randomisation created.'),
  ('A large gap between patients screened and randomised mainly tells you about what?', ['How selected, and possibly unrepresentative, the trial population is', 'The treatment effect', 'Statistical power', 'Blinding'], 'Exclusion criteria define who the results apply to.'),
 ],
 13: [
  ('What are LS means in a mean-change plot?', ['Model-based estimates (e.g. from MMRM), adjusted for covariates and missing-data assumptions', 'Raw averages of observed patients', 'Medians', 'Last observations carried forward'], 'The caption should say which is plotted.'),
  ('What does a spaghetti plot reveal that a mean line hides?', ['How widely individual patients\' trajectories vary and cross', 'The p-value', 'The treatment effect', 'The MCID'], 'Some placebo patients improve more than the average drug patient.'),
  ('In a cumulative distribution (responder) plot, the vertical gap between arms at a threshold shows what?', ['The difference in the proportion of patients reaching that level of change', 'The mean difference', 'The hazard ratio', 'The number of drop-outs'], 'eCDF plots show every responder threshold at once.'),
  ('Why do completer-only means often look better than other analyses?', ['Patients doing well are more likely to stay', 'Completers are randomised again', 'They use more data', 'They include imputed values'], 'Completers are a selected group.'),
  ('Which guideline introduced estimands and intercurrent events into trial analysis?', ['ICH E9(R1)', 'ICH E6(R3)', 'CONSORT 2010', 'RECIST 1.1'], 'ICH E9(R1), 2019.'),
  ('TF', 'A statistically significant mean difference is always clinically important.', False, 'Compare with the minimal clinically important difference.'),
 ],
 14: [
  ('Why do O\'Brien-Fleming boundaries set a very high bar at early interim analyses?', ['To spend little alpha early so the final test stays close to the usual threshold', 'Because early data are always biased', 'To make early stopping impossible', 'Because they are Bayesian'], 'Early boundary Z ≈ 3.47 with three looks; final ≈ 2.00.'),
  ('A trial stops early for benefit. What should you expect about its effect estimate?', ['It tends to overestimate the true effect', 'It is unbiased', 'It underestimates harm only', 'It cannot be reported'], 'Stopping at a random high exaggerates the effect.'),
  ('What does "non-binding" futility mean?', ['The monitoring committee may continue despite crossing it without inflating type I error', 'The trial must stop', 'Futility is tested after the final analysis', 'It applies only to safety'], 'Non-binding bounds are advisory.'),
  ('In a Bayesian plot, what does the area of the posterior left of HR = 1 represent?', ['The probability that the drug is beneficial', 'The p-value', 'The prior probability', 'The power'], 'Posteriors read directly as probabilities.'),
  ('TF', 'A sceptical prior centred on no effect pulls the posterior estimate toward HR = 1.', True, 'It tests whether the data could persuade a doubter.'),
  ('What does an asymmetric funnel plot with missing small unfavourable studies suggest?', ['Possible publication bias or other small-study effects', 'Proof of fraud', 'High statistical power', 'Perfect homogeneity'], 'Asymmetry can also have other causes; with fewer than ~10 studies funnel plots are unreliable.'),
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
        json.dump(out, open(os.path.join(HERE, f'chr-{m:02d}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('quizzes:', len(Q), 'modules,', sum(len(v) for v in Q.values()), 'questions')


if __name__ == '__main__':
    main()
