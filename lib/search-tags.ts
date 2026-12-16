// Facet tags for search, worked out from each item's own text, so new modules and calculators are tagged
// without anyone keeping a list up to date. Each rule is a label and the patterns that mark it.

type Rule = [label: string, patterns: RegExp[]];

export const AREA: Rule[] = [
  ['Oncology', [/oncolog/i, /cancer/i, /tumou?r/i, /lymphoma/i, /leuka?emia/i, /myeloma/i, /\bNSCLC\b/, /\bRECIST\b/, /\bORR\b/, /progression-free/i, /\bPFS\b/, /chemotherapy/i]],
  ['Cardiovascular', [/cardi/i, /\bheart\b/i, /\bQTc?\b/, /hypertension/i, /blood pressure/i, /\bMACE\b/, /stroke/i, /anticoagul/i, /atrial fibrillation/i]],
  ['Metabolic and endocrine', [/diabet/i, /obesity/i, /\bHbA1c\b/, /insulin/i, /\bGLP-1\b/, /lipid/i]],
  ['Infectious disease and vaccines', [/vaccin/i, /antibiotic/i, /antimicrobial/i, /\bHIV\b/, /infection/i, /COVID/i, /antiviral/i]],
  ['Neurology and psychiatry', [/neurolog/i, /Alzheimer/i, /depressi/i, /psychiatr/i, /migraine/i, /epilep/i, /\bpain\b/i, /Parkinson/i, /schizophren/i]],
  ['Dermatology', [/dermat/i, /psoriasis/i, /\btopical\b/i, /atopic/i, /\bskin\b/i, /vitiligo/i, /alopecia/i]],
  ['Respiratory', [/asthma/i, /\bCOPD\b/, /respirator/i, /inhal/i]],
  ['Immunology and rheumatology', [/rheumat/i, /arthritis/i, /lupus/i, /Crohn/i, /colitis/i, /immunolog/i]],
  ['Rare diseases', [/rare disease/i, /\borphan\b/i, /rare-disease/i]],
  ['Paediatrics', [/paediatric/i, /pediatric/i, /\bchildren\b/i]],
  ['Biologics and biosimilars', [/biosimilar/i, /monoclonal/i, /antibod/i, /\bbiologic/i]],
];

export const PHASE: Rule[] = [
  ['Phase 0', [/phase\s*0\b/i, /microdos/i]],
  ['Phase 1', [/phase\s*(1|I)\b(?!I)/i, /phase\s*(1|I)\s*\//i, /first-in-human/i, /\bFIH\b/, /dose[- ]escalation/i, /\bMABEL\b/, /\b3\s*\+\s*3\b/, /\bMTD\b/, /\bMRSD\b/, /ascending dose/i]],
  ['Phase 2', [/phase\s*(2|II)\b(?!I)/i, /\/\s*(2|II)\b/, /Simon/i, /proof[- ]of[- ]concept/i, /dose[- ](finding|ranging|response)/i]],
  ['Phase 3', [/phase\s*(3|III)\b/i, /\/\s*(3|III)\b/, /confirmatory/i, /pivotal/i]],
  ['Phase 4 and post-marketing', [/phase\s*(4|IV)\b/i, /post-?marketing/i, /\bregistr(y|ies)\b/i, /pharmacovigilance/i, /real-world/i]],
];

export const AGENCY: Rule[] = [
  ['FDA (US)', [/\bFDA\b/, /\bPDUFA\b/, /\bIND\b/, /\bNDA\b/, /\bBLA\b/]],
  ['EMA (EU)', [/\bEMA\b/, /\bCHMP\b/, /centralised/i]],
  ['MHRA (UK)', [/\bMHRA\b/]],
  ['PMDA (Japan)', [/\bPMDA\b/, /SAKIGAKE/i]],
  ['NMPA (China)', [/\bNMPA\b/]],
  ['CDSCO (India)', [/\bCDSCO\b/]],
  ['TGA (Australia)', [/\bTGA\b/]],
  ['ANVISA (Brazil)', [/\bANVISA\b/]],
  ['Health Canada', [/Health Canada/]],
  ['ICH guidelines', [/\bICH\b/]],
];

export const DESIGN: Rule[] = [
  ['Adaptive', [/adaptive/i, /seamless/i, /sample[- ]size re-?estimation/i]],
  ['Master protocol (basket, umbrella, platform)', [/basket/i, /umbrella/i, /platform/i, /master protocol/i]],
  ['Crossover', [/cross-?over/i]],
  ['Cluster randomised', [/cluster/i, /stepped[- ]wedge/i]],
  ['Non-inferiority and equivalence', [/non-?inferior/i, /equivalence/i]],
  ['Bioequivalence', [/bioequivalen/i, /\bBE\b/]],
  ['Single-arm', [/single-arm/i, /single arm/i, /external control/i, /historical control/i]],
  ['Dose-finding', [/dose[- ](finding|escalation|optimi[sz]ation|ranging)/i, /\bBOIN\b/, /\bCRM\b/, /\b3\s*\+\s*3\b/, /Optimus/i]],
  ['Group sequential and interim analysis', [/group[- ]sequential/i, /interim/i, /O'Brien/i, /Pocock/i, /alpha spending/i]],
  ['Factorial', [/factorial/i]],
  ['Randomised withdrawal', [/randomi[sz]ed[- ]withdrawal/i, /withdrawal design/i, /delayed[- ]start/i]],
  ['N-of-1', [/n-of-1/i]],
  ['Bayesian', [/bayes/i]],
  ['Pragmatic and real-world', [/pragmatic/i, /real-world/i, /registry-based/i]],
  ['Enrichment and biomarker', [/enrich/i, /biomarker/i]],
  ['Time-to-event', [/survival/i, /hazard/i, /Kaplan/i, /log-rank/i, /time-to-event/i]],
];

export function tagsFor(text: string, rules: Rule[]) {
  return rules.filter(([, pats]) => pats.some(p => p.test(text))).map(([label]) => label);
}

export function allTags(raw: string) {
  // "Non-oncology" must not count as oncology.
  const text = raw.replace(/non-?oncolog\w*/gi, ' ');
  return { area: tagsFor(text, AREA), phase: tagsFor(text, PHASE), agency: tagsFor(text, AGENCY), design: tagsFor(text, DESIGN) };
}
