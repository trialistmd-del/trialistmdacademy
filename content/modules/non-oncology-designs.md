---
id: non-oncology-designs
title: Non-oncology trial designs
category: trial-design
minutes: 45
summary: How trials outside oncology are designed, from first-in-human studies to outcome trials, platform trials and rare-disease programmes, with real examples.
illustration: phase-pipeline
passMark: 70
updated: 2026-12-08
objectives:
  - Explain why randomisation, blinding and a control arm protect a trial's conclusions.
  - Describe how first-in-human studies escalate doses safely, and what TGN1412 changed.
  - Tell superiority and non-inferiority trials apart and read their confidence intervals.
  - Explain why cardiovascular outcome trials became a requirement for diabetes drugs.
  - Recognise randomised withdrawal, platform and external-control designs and when each is used.
references:
  - "EMA. Guideline on strategies to identify and mitigate risks for first-in-human and early clinical trials with investigational medicinal products (revised July 2017)."
  - "Suntharalingam G, et al. N Engl J Med 2006;355:1018–28. doi:10.1056/NEJMoa063842"
  - "Connolly SJ, et al. N Engl J Med 2009;361:1139–51 (RE-LY). doi:10.1056/NEJMoa0905561"
  - "Zinman B, et al. N Engl J Med 2015;373:2117–28 (EMPA-REG OUTCOME). doi:10.1056/NEJMoa1504720"
  - "Worm M, et al. JAMA Dermatol 2020;156:131–43 (SOLO-CONTINUE). doi:10.1001/jamadermatol.2019.3617"
  - "RECOVERY Collaborative Group. N Engl J Med 2021;384:693–704 (dexamethasone). doi:10.1056/NEJMoa2021436"
  - "Day JW, et al. Lancet Neurol 2021;20:284–93 (STR1VE). doi:10.1016/S1474-4422(21)00001-6"
quiz:
  - id: q1
    type: mcq
    prompt: What is the main purpose of randomisation?
    options:
      - To make sure every participant receives the new drug
      - To balance known and unknown factors between groups on average
      - To keep participants unaware of their treatment
      - To reduce the number of participants needed
    answer: 1
    explanation: Randomisation balances both measured and unmeasured factors on average; keeping treatment hidden is blinding.
  - id: q2
    type: mcq
    prompt: Which practice became standard in first-in-human trials after TGN1412?
    options:
      - Dosing all volunteers in a cohort at the same moment
      - Testing only in patients, never healthy volunteers
      - Dosing one or two sentinel participants first and observing them
      - Skipping single-dose studies for antibodies
    answer: 2
    explanation: In TGN1412 six volunteers were dosed within minutes of each other; staggered sentinel dosing limits harm if an unexpected reaction occurs.
  - id: q3
    type: tf
    prompt: A non-inferiority trial can also show superiority if the whole confidence interval lies below 1.0 (on a scale where lower favours the new drug).
    answer: true
    explanation: If non-inferiority is shown first, superiority can then be tested; an interval entirely below 1.0 supports it, as with dabigatran 150 mg in RE-LY.
  - id: q4
    type: mcq
    prompt: In RE-LY, what did dabigatran 150 mg twice daily show for stroke or systemic embolism compared with warfarin?
    options:
      - Non-inferiority only (RR 0.91)
      - Superiority (RR 0.66, 95% CI 0.53–0.82)
      - Inferiority
      - No analysis was done at this dose
    answer: 1
    explanation: The 150 mg dose had 1.11% per year versus 1.69% with warfarin, an RR of 0.66, so it was superior; the 110 mg dose was non-inferior.
  - id: q5
    type: mcq
    prompt: Under the 2008 FDA guidance for diabetes drugs, what upper confidence bound for the MACE hazard ratio ruled out excess cardiovascular risk definitively?
    options:
      - 1.1
      - 1.3
      - 1.8
      - 2.0
    answer: 1
    explanation: Sponsors had to exclude 1.8 before approval and 1.3 to rule out unacceptable risk; the guidance was replaced by a 2020 draft.
  - id: q6
    type: mcq
    prompt: Why is a randomised withdrawal design often used in paediatric trials?
    options:
      - It needs no placebo at all
      - It limits the time children spend on placebo, because all start on the drug and only responders are randomised
      - It removes the need for an endpoint
      - It guarantees that results apply to every child who starts treatment
    answer: 1
    explanation: Everyone gets the drug first; only responders are randomised, which reduces placebo exposure but means results apply to responders.
  - id: q7
    type: tf
    prompt: A platform trial such as RECOVERY tests several treatments against a shared control under one master protocol.
    answer: true
    explanation: Platform trials add and drop treatments over time and compare them with a shared control, which saves patients and time.
  - id: q8
    type: mcq
    prompt: When is a single-arm trial with an external control most convincing?
    options:
      - When the disease course is variable and the endpoint is subjective
      - When the effect is small
      - When the disease course is severe and predictable, the endpoint is objective and the effect is large
      - When a placebo-controlled trial would be easy to run
    answer: 2
    explanation: STR1VE worked because untreated infants with SMA type 1 almost never sit unaided, so 13 of 22 sitting was far beyond what bias could explain.
---

## Why trial design matters {#why-design}

A clinical trial is an experiment built to answer one question so clearly that the answer can change practice. Every design choice protects that answer from a specific threat. [[Randomisation]] protects against selection: it balances known and unknown factors between groups, so a difference in outcome can be attributed to the treatment. [[Blinding]] protects against expectation: participants and assessors who do not know the allocation cannot bias symptoms or measurements. A [[control arm]] protects against the natural ups and downs of disease, and against effects that have nothing to do with the drug.

The question comes first. "Does this drug lower blood pressure?" needs a different trial from "Does it prevent strokes?", and "Is it as good as warfarin?" needs a different analysis from "Is it better than placebo?". Each design in this module is a different answer to the same discipline: decide the question, choose the [[primary endpoint]] that answers it, and build the trial so that nothing else could explain the result.

:::callout How to use this module
Tap or hover over any underlined term to see a plain-language definition. Each section ends with a short example from a real trial. The quiz at the end has 8 questions and a pass mark of 70%.
:::

## First-in-human: single and multiple ascending doses {#first-in-human}

The first time a drug is given to people, the aim is safety, not efficacy. Most non-oncology programmes start in [[healthy volunteers]], because they can tolerate the procedures and give a clean picture of [[pharmacokinetics]]. The classic structure has two parts. In a [[SAD]] study, small cohorts each receive one dose, and the dose rises only after a review of the previous cohort. In a [[MAD]] study, cohorts receive repeated doses, to see whether the drug accumulates and whether side effects appear with continued exposure.

The starting dose is usually derived from animal data, such as the [[NOAEL]], with a safety factor. For drugs that act on the immune system or other high-risk targets, regulators expect a more cautious start based on the [[MABEL]].

{{figure:sad-mad|SAD cohorts step up one at a time; MAD cohorts start only after the matching single dose has been cleared.}}

:::callout Example: TGN1412 (London, 2006)
TGN1412, an antibody that activates T cells, was given to six healthy men within minutes of each other. All six developed a severe cytokine storm within hours. The tragedy changed practice: [[sentinel dosing]], MABEL-based starting doses for high-risk agents and staggered dosing within cohorts became expected. The EMA first-in-human guideline was revised in July 2017 after a second serious incident, with BIA 10-2474 in France in 2016, where single- and multiple-dose cohorts overlapped and harm occurred in the 50 mg multiple-dose cohort.
:::

## Dose-finding in phase 2 {#dose-finding}

Phase 2 asks two linked questions: does the drug work in patients, and at what dose? Testing several doses against [[placebo]] describes the [[dose–response]] curve. A curve that rises and then flattens suggests a dose beyond which more drug adds side effects but little benefit. A dose chosen without this information is a common reason why phase 3 programmes fail or why doses must be changed after approval.

Dose-ranging can be done in a fixed parallel design, or in an [[adaptive design]] that moves more participants to informative doses as data accumulate. Adaptive designs are efficient, but their rules must be written in advance and protected from the people running the trial.

:::callout Example: ASTIN in acute stroke
ASTIN tested a neutrophil-inhibitory agent in acute ischaemic stroke with a Bayesian adaptive design that updated the dose–response model as patients were enrolled and could stop early for futility. It stopped early when the model showed no worthwhile effect at any dose, sparing patients and resources. It is still taught as an early example of adaptive dose-finding.
:::

## Superiority and non-inferiority {#hypotheses}

A [[superiority trial]] asks whether a treatment is better. A [[non-inferiority trial]] asks whether a new treatment is not unacceptably worse than an effective active comparator, usually because it offers another advantage, such as fewer side effects or no need for monitoring. The [[non-inferiority margin]] is set before the trial from the historical effect of the comparator, so that "not much worse" still means "clearly better than nothing".

The result is read from the [[confidence interval]], not the p-value. If the whole interval sits on the favourable side of the margin, non-inferiority is shown. If it also excludes no difference, superiority can be claimed, provided it was tested in a pre-specified order.

{{figure:ni-margin|Reading three possible results against the line of no difference and the non-inferiority margin.}}

:::callout Example: RE-LY (dabigatran versus warfarin)
RE-LY randomised 18,113 patients with atrial fibrillation to two blinded doses of dabigatran or open-label warfarin. Stroke or systemic embolism occurred at 1.69% per year with warfarin, 1.53% with dabigatran 110 mg ([[relative risk]] 0.91, 0.74–1.11: non-inferior) and 1.11% with 150 mg (RR 0.66, 0.53–0.82: superior). Major bleeding was lower with 110 mg and similar with 150 mg. One trial gave clinicians two doses with different benefit–risk profiles.
:::

## Cardiovascular outcome trials {#outcome-trials}

Many drugs are approved on a [[surrogate endpoint]], such as HbA1c or blood pressure, but patients care about heart attacks, strokes and death. In 2008, after concerns about rosiglitazone, the FDA asked sponsors of new diabetes drugs to rule out excess cardiovascular risk: the upper bound of the 95% confidence interval for the [[hazard ratio]] of [[MACE]] had to be below 1.8 before approval and below 1.3 to exclude excess risk definitively. That guidance was replaced by a draft in 2020, but it created a generation of large outcome trials.

These trials use a [[composite endpoint]] so that enough events accumulate. They are event-driven: the trial runs until a pre-set number of events has occurred, not for a fixed time.

:::callout Example: EMPA-REG OUTCOME
Designed to show safety, EMPA-REG OUTCOME found benefit. Among 7,020 patients with type 2 diabetes and cardiovascular disease, MACE occurred in 10.5% with empagliflozin versus 12.1% with placebo (HR 0.86, 95.02% CI 0.74–0.99), driven by fewer cardiovascular deaths (3.7% versus 5.9%). It changed diabetes trials from excluding harm to looking for benefit. By contrast, SAVOR-TIMI 53 met its safety objective for saxagliptin but showed more heart-failure hospitalisations (HR 1.27): a safety trial can raise an unexpected signal.
:::

## Randomised withdrawal and maintenance {#withdrawal}

For chronic diseases the question is often "Does the benefit last, and what happens if treatment stops?". In a [[randomised withdrawal]] trial, everyone first receives the drug, and only responders are then randomised to continue or switch to placebo. The outcome is loss of response, flare or relapse. The design limits placebo exposure, which is why it is popular in children, but its results apply to responders, not to everyone who starts treatment.

{{figure:randomised-withdrawal|Everyone starts on the drug; only responders are randomised.}}

:::callout Examples: SOLO-CONTINUE and tofacitinib in JIA
SOLO-CONTINUE re-randomised 422 adults whose atopic dermatitis had responded to dupilumab. EASI-75 was kept by 71.6% who continued weekly or every-two-week dosing, against 30.4% on placebo, with intermediate results for less frequent dosing. In juvenile idiopathic arthritis, children who responded to open-label tofacitinib flared less often if they continued it (29% versus 53%, HR 0.46).
:::

## Platform and adaptive trials {#platform}

A [[platform trial]] runs under one master protocol, tests several treatments against a shared control and adds or drops treatments as evidence accumulates. Shared infrastructure and a shared control arm mean each new question needs fewer patients and less set-up time. Some platforms also adapt allocation, sending more patients to treatments that look promising, using pre-specified Bayesian rules and regular [[interim analysis]] by an independent committee.

:::callout Example: RECOVERY in COVID-19
RECOVERY enrolled patients across UK hospitals with minimal data collection and a simple mortality endpoint. Dexamethasone was tested in a 2:1 randomisation from March to June 2020 and reduced 28-day mortality, with the largest benefit in patients receiving invasive ventilation. The result was available within months of the pandemic's start and changed treatment worldwide. The same platform later showed benefit from tocilizumab and no benefit from several other widely used treatments.
:::

## Rare diseases and external controls {#rare-disease}

In rare, severe diseases, a conventional placebo-controlled trial may be impossible or unethical. Two approaches are common. When an invasive procedure is needed, a [[sham procedure]] can keep a randomised trial blinded: in ENDEAR, infants with spinal muscular atrophy received intrathecal nusinersen or a sham skin prick, and the trial stopped early for benefit. When randomisation is not feasible, a single-arm trial may be compared with an [[external control]] drawn from [[natural history]] data.

External controls are vulnerable to differences in patient selection and care, so they convince only when the untreated course is severe and predictable, the endpoint is objective and the effect is large.

:::callout Example: STR1VE (onasemnogene abeparvovec)
STR1VE treated 22 infants with SMA type 1 with a single gene-therapy infusion. Thirteen (59%) sat independently, against none of 23 untreated infants in a natural-history cohort, and 20 (91%) were alive without permanent ventilation at 14 months against 6 (26%). The effect was too large to be explained by bias.
:::
