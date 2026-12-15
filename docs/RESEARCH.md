# Field validation and research roadmap

## Research question
Can structured capability anchors and evidence retrieval improve the consistency, traceability and efficiency of innovation readiness assessment in small enterprises?

## Current evidence (v0.1.1 release candidate)
- Automated implementation tests: 41 assertions/test methods passed (including random monotonicity and boundary checks).
- The operator reported passing automated browser smoke testing on Windows on 15 December 2026, after the mobile overflow fix. This is functional verification, not field validation.
- Retrieval challenge: 24 positive, 4 unrelated synthetic examples. Top-1/3 24/24; unrelated abstention 3/4. These were authored with knowledge of the criteria and may contain direct lexical cues. They do not estimate generalization.
- One fictional enterprise case demonstrates end-to-end scoring; no company participated. No predictive validity, benchmark percentiles, outcome improvements or expert concordance have yet been established.

## Proposed staged validation (not yet performed)
1. **Content review:** 5–8 independent experts (innovation management, MSME operations, technology adoption). Rate relevance and clarity per item; document revisions, content validity index and disagreement. Pre-register version, analysis plan and inclusion rules.
2. **Cognitive interviews:** 5–10 consenting MSME respondents across manufacturing and services; examine understanding, non-applicability and evidence burden. Iterate before formal pilot.
3. **Pilot agreement:** purposive sample of approximately 30–50 consenting MSMEs across size, sector and geography, two independent assessors blinded to each other's ratings. Report item-level weighted Cohen kappa, domain agreement (ICC specified for design), completion rates, rating gaps, disagreement taxonomy and confidence intervals. Study size is a feasibility target, not a powered sample size.
4. **NLP comparison:** assemble independent, de-identified evidence excerpts with at least two human labels per excerpt, including unrelated, contradictory, multilingual and short ambiguous notes. Resolve disagreements before freezing held-out evaluation. Evaluate precision@k, recall@k, top-1 accuracy, abstention performance and error categories. Compare with keyword baseline. Tune thresholds only on a development set; freeze before test. Report confidence intervals and subgroup performance with sample sizes.
5. **Decision utility:** compare unaided rubric vs rubric + evidence retrieval in randomly counterbalanced order with different matched cases. Measure time, evidence traceability, assessor agreement and usability; mitigate learning and ordering effects.
6. **Longitudinal:** after a consented roadmap intervention, track chosen operational measures and maturity reassessment, with baseline and comparator if feasible. Observational change does not prove causality.

## Proposed governance
Seek relevant institutional review and consent before human-subject research. Minimize data; replace company names with codes, redact customer, worker and proprietary content; obtain organizational permission, document access and retention. Keep sensitive evidence off public platforms. Publish only appropriately anonymized aggregates or consented cases. Do not use assessments for lending, allocation of grants, employment or certification without purpose-specific validation and governance.

## Publication targets and claims
Possible manuscript: "An explainable evidence-aware framework for MSME innovation capability assessment: instrument development and multi-assessor evaluation." A submission requires actual independent data, validated analysis and transparent limitations. Do not report the current software tests as empirical findings. Code may support a teaching case, executive education pilot or design-science research artifact.
