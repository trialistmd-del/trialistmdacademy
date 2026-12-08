"""Plain-language narratives for the accelerated-approval case histories (Modules 7 and 8).
Every fact here also appears, with its source, in the case's fact sheet, charts or references."""

ONC = {
'bev-breast': [
 ('Why it was approved early',
  'By 2008 bevacizumab was already approved for other cancers. In metastatic breast cancer, the ECOG E2100 trial randomised 722 women to weekly paclitaxel with or without bevacizumab as first treatment. Tumours were held in check for almost twice as long (median PFS 11.8 vs 5.9 months) and more tumours shrank. For a disease with few first-line options this looked like a major step, and FDA granted accelerated approval on 22 February 2008, accepting PFS as reasonably likely to predict real benefit and asking for more trials to confirm it.'),
 ('What happened next',
  'The follow-up trials told a weaker story. AVADO (with docetaxel) and RIBBON-1 (1,237 patients, double-blind, with capecitabine or a taxane/anthracycline) were run to confirm the benefit. RIBBON-1 still showed PFS gains, but much smaller ones (1.2 to 2.9 months), and, like E2100 itself, no trial showed that women lived longer. Meanwhile the drug’s risks were clear: severe high blood pressure, protein in the urine, reduced blood flow to the brain and infections.'),
 ('How it ended',
  'FDA concluded that a modest delay in tumour growth, without longer survival or better quality of life, did not justify the risks. Genentech asked for a formal hearing — an unusual step — and in June 2011 the advisory committee voted 6–0 to withdraw. On 18 November 2011 Commissioner Margaret Hamburg revoked the breast cancer indication. Bevacizumab stayed approved for its other cancers.'),
 ('Why it matters',
  'This is the classic case of a surrogate (PFS) that did not turn into the outcome patients care about (survival), and of an open-label effect shrinking in larger, blinded trials.')],

'olaratumab': [
 ('Why it was approved early',
  'Soft-tissue sarcomas are rare and hard to treat; doxorubicin had been the standard for decades with median survival of only 12–16 months, and many combinations had failed. In a small US trial, 133 patients were randomised to doxorubicin with or without olaratumab, an antibody against PDGFR-α. The trial’s main goal, delaying progression, was only borderline (it was judged at a lenient significance level of 0.2). But survival — a secondary result — looked dramatic: 26.5 vs 14.7 months, almost a year longer. Faced with such an unmet need, FDA granted accelerated approval on 19 October 2016 and the EU gave a conditional marketing authorisation in November 2016.'),
 ('What happened next',
  'Lilly ran ANNOUNCE, a large, double-blind confirmatory trial in 509 patients across 25 countries. It was designed to confirm exactly the survival benefit seen before. It did not: median survival was 20.4 months with olaratumab and 19.7 months with placebo, and there was no benefit in the leiomyosarcoma subgroup either. Strikingly, patients on doxorubicin alone lived far longer than in the earlier trial (19.7 vs 14.7 months), suggesting the first trial’s control group had done unusually badly.'),
 ('How it ended',
  'With the confirmatory trial clearly negative, the EU revoked the authorisation on 22 July 2019 and the US approval was withdrawn on 25 February 2020.'),
 ('Why it matters',
  'A survival effect from a small, open-label trial — especially from a secondary endpoint — can be a chance finding. Even a randomised Phase 2 needs a properly sized Phase 3 behind it.')],

'belantamab': [
 ('Why it was approved early',
  'Patients with myeloma that has stopped responding to the three main drug classes (immunomodulators, proteasome inhibitors and anti-CD38 antibodies) had few options in 2020. Belantamab mafodotin, an antibody–drug conjugate and the first BCMA-targeted drug to be approved, was tested in DREAMM-2 in exactly these patients: about a third responded (31% at the dose later approved). Because responses in this setting were rare, FDA granted accelerated approval on 5 August 2020 for patients who had received at least four prior therapies. Its main side effect was damage to the surface of the eye (keratopathy).'),
 ('What happened next',
  'The confirmatory trial, DREAMM-3, compared belantamab alone with pomalidomide plus dexamethasone in 325 patients. It failed: the hazard ratio for progression was 1.03, meaning no difference. At FDA’s request GSK withdrew the US indication, effective 6 February 2023.'),
 ('A second act',
  'GSK did not abandon the drug. It moved it earlier in the disease and combined it with standard drugs. In DREAMM-7 (494 patients), belantamab with bortezomib and dexamethasone more than doubled median PFS compared with daratumumab, bortezomib and dexamethasone (36.6 vs 13.4 months; HR 0.41), although eye problems were much more common (79% vs 29%). On 23 October 2025 FDA approved the combination, even though its advisory committee had voted 7–1 against because of the eye toxicity.'),
 ('Why it matters',
  'A drug that fails as a single agent in very late disease can succeed in combination earlier on. Withdrawal of an accelerated approval does not necessarily end a drug’s life.')],

'melflufen': [
 ('Why it was approved early',
  'Melphalan flufenamide is a peptide–drug conjugate designed to deliver an alkylating agent into myeloma cells. In the single-arm HORIZON trial, 157 heavily pretreated patients (median five prior lines; three-quarters triple-class refractory) received it with dexamethasone, and 29% responded. For patients who had exhausted the main options, FDA granted accelerated approval on 26 February 2021.'),
 ('What happened next',
  'The randomised OCEAN trial compared melflufen with pomalidomide (both with dexamethasone) in 495 patients. On its main goal it succeeded: progression was delayed (median PFS 6.8 vs 4.9 months; HR 0.79). But overall survival pointed the other way — median 19.8 months on melflufen vs 25.0 months on pomalidomide (HR 1.10). The difference was not statistically significant, but a drug that might shorten life is a serious concern.'),
 ('How it ended',
  'FDA judged that benefit no longer outweighed risk. Its advisory committee voted 14–2 against the drug, and the approval was withdrawn on 23 February 2024 — the first withdrawal completed under the faster procedures that Congress created in 2022 (FDORA).'),
 ('Why it matters',
  'Only a randomised trial can show that a drug may shorten survival; a single-arm response rate never could. Regulators will act on a survival signal even when the primary endpoint is positive.')],

'umbralisib': [
 ('Why it was approved early',
  'Umbralisib, an oral inhibitor of PI3K-delta and CK1-epsilon, was tested in single-arm cohorts of patients with relapsed marginal zone lymphoma (69 patients) and follicular lymphoma (117 patients). About half of MZL patients and 43% of FL patients responded. On 5 February 2021 FDA granted accelerated approval for both lymphomas, expecting confirmatory trials to follow.'),
 ('What happened next',
  'The warning did not come from a lymphoma trial at all. In UNITY-CLL, a randomised trial in chronic lymphocytic leukaemia, patients given umbralisib with the antibody ublituximab appeared more likely to die and had more serious side effects than the control group. In February 2022 FDA announced it was investigating a possible increased risk of death, and in April the company withdrew its CLL application.'),
 ('How it ended',
  'On 1 June 2022 FDA withdrew approval for MZL and FL, saying updated UNITY-CLL data “continued to show a possible increased risk of death” and that the risks outweighed the benefits. The company removed the drug from the market.'),
 ('Why it matters',
  'Randomised safety data from any disease can overturn an approval, and response rates from single-arm cohorts reveal nothing about mortality.')],

'copanlisib': [
 ('Why it was approved early',
  'Copanlisib, an intravenous PI3K inhibitor given intermittently, produced responses in about 59% of patients with relapsed follicular lymphoma in the single-arm CHRONOS-1 trial. FDA granted accelerated approval on 14 September 2017 for patients who had received at least two prior therapies, and named a specific trial, CHRONOS-4, as the confirmatory study.'),
 ('What happened next',
  'Two Phase 3 trials followed. CHRONOS-3, which added copanlisib to rituximab, was positive (median PFS 21.5 vs 13.8 months; HR 0.52). But CHRONOS-4 — the trial FDA had required — added copanlisib to intensive chemoimmunotherapy (rituximab-bendamustine or R-CHOP), and it did not improve progression-free survival.'),
 ('How it ended',
  'In November 2023 Bayer announced it would work with FDA to withdraw the indication; the withdrawal took effect on 18 March 2024. The positive CHRONOS-3 result did not rescue it.'),
 ('Why it matters',
  'The confirmatory trial agreed at approval is effectively a contract. Choosing a hard test — adding a new drug to intensive chemotherapy — made success less likely.')],

'sotorasib': [
 ('Why it was approved early',
  'KRAS was long thought “undruggable”. Sotorasib was the first drug approved to block the KRAS G12C mutation in lung cancer. In CodeBreaK 100, 37% of previously treated patients responded and responses lasted about 11 months. On 28 May 2021 FDA granted accelerated approval at 960 mg daily and asked for a comparison with a lower 240 mg dose.'),
 ('What happened next',
  'The confirmatory trial CodeBreaK 200 compared sotorasib with docetaxel chemotherapy in 345 patients. Technically it succeeded (PFS HR 0.66), but the median gain was only about a month and survival did not differ. FDA also found problems with how the open-label trial was run — for example, some patients in the docetaxel group stopped and switched before their progression was confirmed — which could bias the comparison.'),
 ('Where it stands',
  'In October 2023 the advisory committee voted 10–2 that the PFS result could not be reliably interpreted. FDA declined to grant full approval (a complete response letter) but did not withdraw the accelerated approval; it asked for a new confirmatory study due by February 2028. The dose comparison was accepted, and 960 mg remains the dose.'),
 ('Why it matters',
  'A statistically positive result is not enough if the way a trial was conducted makes it untrustworthy. Not every failed conversion leads to withdrawal.')],

'osimertinib': [
 ('Why it was approved early',
  'Most lung cancers with EGFR mutations eventually resist first-generation EGFR inhibitors, often through a second mutation called T790M. Osimertinib was designed to block it. In two single-arm trials in 411 such patients, 59% responded. FDA granted accelerated approval on 13 November 2015.'),
 ('What happened next',
  'The randomised AURA3 trial was already running. In 419 patients it compared osimertinib with platinum-pemetrexed chemotherapy: median PFS was 10.1 vs 4.4 months (HR 0.30), responses were far more common (71% vs 31%) and serious side effects were half as frequent.'),
 ('How it ended',
  'FDA converted the approval to regular approval on 30 March 2017, about 16 months after accelerated approval.'),
 ('Why it matters',
  'This is accelerated approval working as intended: a large effect in a clearly defined biomarker group, and a confirmatory trial already under way at the time of approval.')],
}

NON = {
'makena': [
 ('Why it was approved early',
  'Preterm birth is a major cause of infant death and disability, and no drug was approved to prevent it. In 2003 a US trial (Meis et al.) randomised 463 women with a previous spontaneous preterm birth to weekly hydroxyprogesterone caproate injections or placebo. Births before 37 weeks fell from 54.9% to 36.3%, and the trial was stopped early because the benefit looked so large. Babies also had fewer serious complications. On 4 February 2011 FDA granted accelerated approval, treating birth before 37 weeks as an intermediate endpoint and requiring a confirmatory trial.'),
 ('What happened next',
  'The confirmatory PROLONG trial enrolled 1,708 women at 93 centres, most of them outside the US. It found no benefit: births before 35 weeks were 11.0% with the drug and 11.5% with placebo, and newborn complications were no different. Even among US women, who had higher risk, there was no significant effect. The women in PROLONG had a far lower baseline risk than those in the original trial.'),
 ('How it ended',
  'FDA’s drug centre proposed withdrawal in 2020. The company fought it, a public hearing followed, and on 6 April 2023 FDA Commissioner Robert Califf and Chief Scientist Namandjé Bumpus withdrew approval of Makena and its generics with immediate effect. FDA acknowledged that preterm birth falls hardest on Black women, but said a favourable benefit–risk assessment is the touchstone of approval.'),
 ('Why it matters',
  'A single positive trial, especially one stopped early in a very high-risk population, may not replicate. The years it took to remove the drug helped drive the faster withdrawal rules in FDORA.')],

'aducanumab': [
 ('Why it was approved early',
  'Alzheimer’s disease had no treatment that targeted its underlying biology. Aducanumab clears amyloid plaques from the brain. Biogen ran two identical Phase 3 trials, EMERGE and ENGAGE, and stopped both after an interim analysis suggested they would fail. Later analysis of more data found that EMERGE’s high dose slowed decline by 22% on the CDR-SB scale, while ENGAGE showed no benefit. FDA’s advisory committee concluded that EMERGE alone did not provide convincing evidence. FDA nevertheless granted accelerated approval on 7 June 2021, using amyloid reduction as the surrogate, and required a confirmatory trial (ENVISION).'),
 ('What happened next',
  'The decision was controversial. In Europe the CHMP recommended refusal in December 2021 and Biogen withdrew its application in April 2022. In the US, insurance coverage was limited.'),
 ('How it ended',
  'On 31 January 2024 Biogen announced it would stop selling aducanumab and end the ENVISION trial, saying the decision was not related to safety or efficacy but to resources; it would focus on lecanemab. The question of whether aducanumab works was never answered by a confirmatory trial.'),
 ('Why it matters',
  'When two identical trials disagree, regulators can reach opposite conclusions on the same data. A biomarker approval leaves the key clinical question open.')],

'voxelotor': [
 ('Why it was approved early',
  'Sickle cell disease causes chronic anaemia and painful vaso-occlusive crises. Voxelotor makes haemoglobin hold oxygen more tightly, which is meant to reduce sickling. In the HOPE trial, 274 patients were randomised; 51% on the higher dose had a meaningful rise in haemoglobin, compared with 7% on placebo, and markers of red-cell destruction improved. FDA granted accelerated approval in November 2019 for patients aged 12 and over, and extended it to children aged 4–11 in 2021, using haemoglobin as the surrogate.'),
 ('What happened next',
  'Later trials and two real-world registries told a worrying story: more vaso-occlusive crises and more deaths in patients taking voxelotor than in those on placebo. In one study of 236 participants there were eight deaths on the drug and two on placebo. In July 2024 the EMA began a formal review.'),
 ('How it ended',
  'On 25 September 2024 Pfizer withdrew voxelotor from every market and stopped all trials, saying the overall benefit no longer outweighed the risk. FDA told doctors to stop prescribing it the next day.'),
 ('Why it matters',
  'Raising haemoglobin was not the goal in itself; patients need fewer crises and longer lives. A 24-week surrogate trial could not show the harm that emerged later.')],

'lecanemab': [
 ('Why it was approved early',
  'Lecanemab, like aducanumab, is an antibody that removes amyloid. It received accelerated approval on 6 January 2023 on the basis of amyloid reduction.'),
 ('What happened next',
  'Unlike aducanumab, its large confirmatory trial, CLARITY AD, was essentially complete. It showed that lecanemab slowed cognitive and functional decline by 27% over 18 months compared with placebo.'),
 ('How it ended',
  'FDA converted the approval to traditional approval on 6 July 2023, just six months after accelerated approval.'),
 ('Why it matters',
  'Same drug class, same surrogate, opposite outcome: the difference was a clean, completed confirmatory trial.')],
}
