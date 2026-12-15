# Measurement model and interpretation (I360-0.1)

## Scope and construct mapping

The unit of assessment is one enterprise at one point in time (or a comparable business unit). The assessor declares sector and size; this version does not calculate statutory MSME status. Evidence refers to current practices and outcomes, preferably from a consistent recent period (e.g., preceding 12 months); users should record the chosen period in evidence references. This is a capability diagnostic, not a credit score, certification or predictive model.

| Innovate360 dimension | Construct inspiration | Criteria |
|---|---|---|
| Strategy and leadership | Oslo business management and resources; DMA digital strategy; ZED leadership | L1–L3 |
| Innovation process | Oslo innovation capabilities and activity measurement | I1–I3 |
| Customer and market | Oslo knowledge and management capabilities | C1–C3 |
| Digital and data | DMA readiness, data, automation and intelligence | D1–D3 |
| Operations and quality | ZED quality, delivery, process control, maintenance, supply chain | O1–O3 |
| People and capabilities | Oslo workforce skills; DMA human-centric digitalisation; ZED HR | P1–P3 |
| Resources and finance | Oslo resources, DMA digital investments | F1–F3 |
| Risk and sustainability | ZED risk, energy, safety, environment; DMA data security and green digitalisation | R1–R3 |

The reference frameworks inspired the domains only. Original items, anchors, weights, bands and coverage rules are normative design hypotheses, not source-defined or empirically fitted values. References:
- OECD/Eurostat (2018). *Oslo Manual 2018*, chapter 5 on measuring business capabilities for innovation. https://www.oecd.org/en/publications/oslo-manual-2018_9789264304604-en/full-report/component-11.html
- European Digital Innovation Hubs, *DMA Framework Guidelines for EDIHs*. https://european-digital-innovation-hubs.ec.europa.eu/system/files/2023-11/DMA_Framework_Guidelines_for_EDIHs.pdf
- Ministry of MSME, Government of India. ZED scheme guidelines amendment, September 2024, assessment parameters. https://ramp.msme.gov.in/ramp/pdf-documents/scheme-guidelines/Amendment_ZED_guideline_2.0_17.9.2024.pdf

## Instrument

Each item has five criterion-specific ordered anchors. 0 signals that the capability is absent, 1 informal, 2 defined, 3 monitored, 4 adaptively improved, subject to the item's actual wording. Assign the highest **supported** anchor, not the aspirational level. Unknown is null, not zero. If not applicable, leave unknown and explain why; no sector-specific exclusions are yet validated. Evidence references should be redacted document IDs, dates and review notes, not actual private documents.

Statuses: not reviewed; self-reported; reviewer confirmed. A confirmed rating requires a note and reference; it is a human declaration, not machine verification or a cryptographic audit. Contradictory evidence should be resolved before rating; if unresolved choose unknown.

## Scoring
For domain d with domain weight Wd, each of three criteria receives weight wi = Wd/3. For rated set A and ratings si from 0 to 4:
- Coverage = 100 × sum(wi for i in A).
- Observed score = 100 × sum(wi × si/4 for i in A) / sum(wi for i in A).
- Lower and upper missing-data bounds = 100 × [sum(wi × si/4 for i in A), sum(wi × si/4 for i in A) + sum(wi for i outside A)].
- Reviewer-confirmed bounds use reviewer-confirmed ratings as A, treating all other ratings as unknown.
- Domain score = 100 × sum(si for rated criteria in domain)/(4 × number rated). It is withheld for fewer than two rated items.
- Overall score withheld if fewer than 18 criteria rated OR any domain has fewer than two rated. This conservative design rule is not empirically calibrated.
- Display rounding to one decimal. Missing bounds are arithmetic worst/best possibilities, not statistical probability or confidence intervals.
- Descriptive bands: Initial [0,25); Emerging [25,50); Structured [50,75); Established [75,100); Optimized at 100 only. Boundary classification uses displayed rounded scores. These bands are not percentile ranks or official maturity categories.

Balanced weights = 12.5% per dimension. Market growth prioritizes innovation and customer; operational excellence prioritizes operations and digital. Exact weights are exposed by API and framework.py. Comparison reports alternative scores and top five action IDs. Changing weights expresses stakeholder preferences, not observed causal effects.

## Priorities
For each rated item at level 0, 1 or 2, priority index = 100 × wi × (4 − si)/4. Higher gaps and higher stakeholder weights rank earlier; equal scores ordered by criterion ID. Missing ratings generate information-gathering requests, not fabricated recommendations. Confirm or challenge unreviewed items before acting. Actions, role, KPI and qualitative effort are proposals, not cost/ROI estimates. No action is automatically executed.

## NLP evidence retrieval
A TF-IDF corpus built from each criterion title, question and evidence examples; English stop words, word unigrams and bigrams, sublinear term frequencies; cosine similarity between redacted text and criterion corpus. Return up to three scores above 0.075. This threshold is provisional. Similarity is not probability, truth, completeness, sentiment or maturity. Negative statements can be relevant evidence. A human interprets content, resolves contradictions and assigns the rating. No LLM claims, data sent externally, or supervised model trained on enterprise outcomes.

## Integrity
Canonical input JSON sorted by criterion ID and keys is hashed using SHA-256; supports reproducibility, not authentication. The same version and input yield the same score. Export input and report together; retain reviewer identity and evidence in an approved organizational system. Do not treat generated recommendations as audit findings.
