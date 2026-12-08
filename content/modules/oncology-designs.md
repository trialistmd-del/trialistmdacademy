---
id: oncology-designs
title: Oncology trial designs
category: oncology
minutes: 50
summary: How cancer trials find a dose, look for activity, prove benefit and test targeted drugs across tumour types, and how accelerated approval depends on all of them.
illustration: oncology-illustration
passMark: 70
updated: 2026-12-08
objectives:
  - Explain why oncology phase 1 trials are run in patients and how the 3+3 and model-based designs escalate dose.
  - Describe why Project Optimus moved oncology away from simply taking the maximum tolerated dose.
  - Choose between response rate, progression-free survival and overall survival, and read a Kaplan–Meier curve.
  - Tell basket, umbrella and platform trials apart.
  - Explain how accelerated approval relies on surrogate endpoints and confirmatory trials.
references:
  - "Extra JM, et al. Cancer Res 1993 (docetaxel phase 1)."
  - "FDA. Optimizing the Dosage of Human Prescription Drugs and Biological Products for the Treatment of Oncologic Diseases. Final guidance, August 2024."
  - "Reck M, et al. J Clin Oncol 2021 (KEYNOTE-024 five-year outcomes)."
  - "Mok TS, et al. N Engl J Med 2017;376:629–40 (AURA3). doi:10.1056/NEJMoa1612674"
  - "Beaver JA, et al. JAMA Oncol 2018. doi:10.1001/jamaoncol.2017.5618"
  - "Hyman DM, et al. N Engl J Med 2015 (VE-BASKET)."
quiz:
  - id: q1
    type: mcq
    prompt: Why are most oncology phase 1 trials run in patients rather than healthy volunteers?
    options:
      - Healthy volunteers cannot give consent
      - Many anticancer drugs are toxic, so exposure is justified only when patients may benefit
      - Regulators forbid healthy volunteers in all phase 1 trials
      - Patients are cheaper to recruit
    answer: 1
    explanation: Cytotoxic and many targeted drugs cause real harm at active doses, so they are tested in patients with advanced cancer who may gain from treatment.
  - id: q2
    type: mcq
    prompt: In a 3+3 design, one of the first three patients at a dose has a dose-limiting toxicity. What happens next?
    options:
      - Escalate to the next dose
      - Stop the trial
      - Treat three more patients at the same dose
      - Lower the dose for everyone
    answer: 2
    explanation: One DLT in three triggers expansion to six; escalation continues only if no more than one of six has a DLT.
  - id: q3
    type: tf
    prompt: Project Optimus encourages sponsors to compare more than one dose before approval rather than relying only on the maximum tolerated dose.
    answer: true
    explanation: The FDA's 2024 dose-optimisation guidance asks for randomised comparison of doses where feasible, because the MTD is often more than patients need.
  - id: q4
    type: mcq
    prompt: Which endpoint is least affected by crossover from the control arm to the experimental drug?
    options:
      - Overall survival
      - Progression-free survival
      - Both equally
      - Neither is affected by crossover
    answer: 1
    explanation: Crossover usually happens after progression, so PFS is already recorded; overall survival is diluted because control patients later receive the drug.
  - id: q5
    type: mcq
    prompt: On a Kaplan–Meier curve, where do you read the median survival?
    options:
      - Where the curve meets the x-axis
      - Where the curve crosses 50% on the y-axis
      - At the last tick mark
      - At the first step down
    answer: 1
    explanation: The median is the time at which half the patients have had the event, where the curve crosses the 50% line.
  - id: q6
    type: mcq
    prompt: A trial gives one drug to patients with lung, colon and thyroid cancers that all share the same gene fusion. What kind of trial is it?
    options:
      - Umbrella trial
      - Basket trial
      - Non-inferiority trial
      - Randomised withdrawal trial
    answer: 1
    explanation: One drug and one biomarker across several tumour types is a basket design; larotrectinib's tissue-agnostic approval rested on such data.
  - id: q7
    type: tf
    prompt: In the Beaver 2018 review of oncology accelerated approvals, most were based on response rate from single-arm trials.
    answer: true
    explanation: Of 93 oncology accelerated approvals (1992–2017), 87% used response rate and 72% came from single-arm trials.
  - id: q8
    type: mcq
    prompt: Osimertinib received accelerated approval in 2015 on response rate. What converted it to full approval?
    options:
      - A second single-arm trial
      - The randomised AURA3 trial showing longer progression-free survival than chemotherapy (HR 0.30)
      - Real-world data alone
      - An advisory committee vote
    answer: 1
    explanation: AURA3 (419 patients) confirmed benefit, and full approval followed in March 2017.
---

## What makes oncology trials different {#different}

Cancer trials follow the same principles as any trial, but three features change the designs. First, many anticancer drugs are toxic at active doses, so early trials are run in patients with advanced cancer, not in [[healthy volunteers]]. Second, the disease is often fatal and progressive, so delaying access to an active drug can be costly, which shapes how comparisons and approvals work. Third, cancers are increasingly defined by molecular changes, so one drug may work across several tumour types or only in a small genetic subgroup.

For cytotoxic chemotherapy the working assumption was "more is better": efficacy and toxicity rise together, so the best dose is the highest tolerable one, the [[maximum tolerated dose]]. Targeted drugs and antibodies often reach full target inhibition well below the MTD, which is why dose-finding has changed (see Project Optimus below).

## Phase 1: escalating the dose {#phase-1}

Oncology phase 1 trials escalate dose in small cohorts until [[dose-limiting toxicity]] becomes unacceptable. The [[3+3 design]] is a simple rule: treat three patients; with no DLT escalate; with one DLT treat three more; with two or more stop. It is easy to run but slow, treats many patients at low doses and estimates the MTD imprecisely.

Model-based and model-assisted designs, such as the continual reassessment method and [[BOIN]], use all the toxicity data collected so far to recommend the next dose. They reach the target dose with fewer patients at subtherapeutic doses and are now widely accepted by regulators. Phase 1 ends with a [[recommended phase 2 dose]], often followed by expansion cohorts.

{{figure:three-plus-three|The 3+3 rule in one picture.}}

:::callout Example: docetaxel phase 1
The first docetaxel trial treated 65 patients across 10 dose levels from 5 to 115 mg/m². Neutropenia was the dose-limiting toxicity, skin toxicity appeared above 70 mg/m², and four partial responses were seen. The recommended dose was 100 mg/m² every three weeks: a classic cytotoxic MTD-based path.
:::

## Dose optimisation and Project Optimus {#optimus}

For targeted drugs, the MTD can be more than patients need. Doses that cause frequent dose reductions or chronic side effects can harm adherence and quality of life over months or years of treatment. The FDA's Project Optimus, set out in final guidance in August 2024, asks sponsors to characterise the [[dose–response]] for efficacy and safety and, where feasible, to compare more than one dose in a randomised way before approval.

:::callout Examples: sotorasib and ponatinib
Sotorasib received accelerated approval in May 2021 at 960 mg daily, the highest dose tested; FDA required a post-marketing comparison with a lower dose. Ponatinib's label was revised in December 2020, after the OPTIC dose-ranging trial, to start at 45 mg and reduce to 15 mg once a response is achieved, because arterial occlusive events rose with dose.
:::

## Phase 2: looking for activity {#phase-2}

Phase 2 asks whether the drug has enough activity to justify a large trial. In solid tumours the usual early endpoint is the [[objective response rate]]: tumours rarely shrink on their own, so a single-arm trial can detect activity without a control group. The [[Simon two-stage design]] stops after a first stage if too few patients respond, limiting exposure to an inactive drug. Randomised phase 2 trials, often with [[progression-free survival]] as the endpoint, are preferred when the drug is expected to slow growth rather than shrink tumours, or when comparing with standard treatment.

:::callout Example: osimertinib
Osimertinib received FDA accelerated approval in November 2015 for EGFR T790M-positive lung cancer, based on a response rate of 59% in 411 patients from single-arm trials. The randomised AURA3 trial (419 patients) then showed much longer progression-free survival than platinum chemotherapy (HR 0.30), and full approval followed in March 2017.
:::

## Phase 3: proving benefit {#phase-3}

Phase 3 trials randomise patients to the new treatment or the standard of care and measure benefit that matters to patients. [[Overall survival]] is the most objective endpoint but needs large trials and long follow-up, and it can be diluted by [[crossover]] when control patients receive the experimental drug after progression. Progression-free survival is reached sooner and is not affected by later treatments, but it is a [[surrogate endpoint]] whose link to survival varies between cancers. Quality of life and symptoms are increasingly expected as supportive evidence.

Results are shown as [[Kaplan–Meier curve]]s and summarised by the [[hazard ratio]]. A hazard ratio of 0.62 means the event rate in the experimental arm was 38% lower over the follow-up period; it does not mean patients lived 38% longer. Medians, landmark rates (for example, the proportion alive at 5 years) and the shape of the curves complete the picture.

{{figure:km-curves|Reading medians and censoring on a Kaplan–Meier plot (illustrative data).}}

:::callout Example: KEYNOTE-024
In untreated lung cancer with PD-L1 on at least 50% of tumour cells, pembrolizumab was compared with platinum chemotherapy. At five years, median overall survival was 26.3 versus 13.4 months (HR 0.62), and 31.9% versus 16.3% of patients were alive, despite most control patients crossing over to immunotherapy.
:::

## Master protocols: basket, umbrella and platform {#master-protocols}

Molecularly targeted drugs led to new designs that share infrastructure across many questions. A [[basket trial]] tests one drug in several tumour types that share a molecular change. An [[umbrella trial]] takes one tumour type, screens patients' tumours and assigns each to a drug matched to its biomarker. A [[platform trial]] adds and drops arms over time against a shared control.

{{figure:master-protocols|Three master-protocol designs.}}

:::callout Examples
VE-BASKET tested vemurafenib in BRAF V600-mutant cancers outside melanoma and showed that the same mutation does not guarantee the same response: activity was seen in some tumour types but very little in colorectal cancer. Basket data supported the first tissue-agnostic approvals: pembrolizumab for MSI-high cancers in May 2017 (149 patients from 5 trials, response rate 39.6%) and larotrectinib for NTRK fusion-positive cancers in November 2018 (55 patients, response rate 75%). Lung-MAP (umbrella) and I-SPY2 and STAMPEDE (platforms) applied these ideas at scale.
:::

## Accelerated approval and confirmatory trials {#accelerated}

[[Accelerated approval]] lets the FDA approve a drug for a serious condition on a surrogate endpoint "reasonably likely" to predict clinical benefit, usually response rate in oncology, provided the sponsor completes a [[confirmatory trial]]. It brings active drugs to patients years earlier, but some approvals are not confirmed. A review of 93 oncology accelerated approvals from 1992 to 2017 found that 87% were based on response rate and 72% on single-arm trials; 55% had been verified (after a median 3.4 years) and 5% withdrawn. The Food and Drug Omnibus Reform Act of December 2022 strengthened the FDA's ability to require confirmatory trials to be under way at approval and to withdraw unconfirmed indications faster.

:::callout Example: belantamab mafodotin
Belantamab mafodotin received accelerated approval in myeloma on response rate. Its confirmatory trial, DREAMM-3, did not show longer progression-free survival than the comparator (HR 1.03), and the US indication was withdrawn. A later trial, DREAMM-7 (494 patients, HR 0.41 for progression-free survival in combination), led to a new approval in October 2025: a reminder that the confirmatory trial's design matters as much as the drug.
:::
