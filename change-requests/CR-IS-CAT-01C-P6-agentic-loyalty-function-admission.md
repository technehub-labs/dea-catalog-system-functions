# CR-IS-CAT-01C-P6 — Agentic loyalty function admission and reference resolution

- **Status:** Approved; catalogue implementation complete; consumer adoption pending
- **Change type:** Controlled catalogue population extension
- **Parent programme:** CR-IS-CAT-01C population
- **Related consumer evidence:** [Agentic-Operation Spec-444 adoption PR #9](https://github.com/Agentic-Operation/agent-bootstrap-management/pull/9)
- **Source review:** [Issue #27 — six unresolved Agentic-Operation System Function references](https://github.com/technehub-labs/dea-catalog-system-functions/issues/27)
- **Source snapshot reviewed:** `0bf44e27587a969481f7fdd2259c8f3b26d4a998` (catalogue version `1.3`)
- **Decision:** Catalogue-owner approval recorded 2026-12-23; six canonical records admitted in catalogue index version `1.4`.

## 1. Purpose

This change request records the controlled admission of six Information System Function identifiers used by the Agentic-Operation Loyalty Management Agent worked example. The consumer audit established that the identifiers were absent from the owner-declared catalogue index. The catalogue owner approved all six admissions on 2026-12-23; the records are now declared in catalogue index version `1.4`. Consumer references were treated as evidence of demand for review, not as authority to create catalogue identity.

The change preserves the catalogue's root-index declaration boundary. No consumer-side directory scan, alias invention, silent identifier substitution, or lifecycle promotion is proposed.

## 2. Evidence and limits

The source audit at the pinned catalogue commit establishes:

- 15 domain indexes and 644 indexed function records;
- 644 physical `function.yaml` records, with no unindexed records;
- six unresolved references in the consumer example;
- the six IDs below are not currently admitted through the declared root-index surface.

The consumer worked example supplies short functional descriptions, not a complete function specification. It does not establish authoritative inputs and outputs, business capability/process alignment, parent decomposition, executing components, operational implementation, or runtime evidence.

Accordingly, the domain and decomposition proposals below are **review hypotheses**, not approved classifications. No executing-component relationship, business alignment, information contract, metric association, or implementation claim is asserted by this CR.

## 3. Candidate admission register

| Candidate canonical identifier | Intended functional responsibility in the consumer example | Proposed domain for owner review | Proposed decomposition | Initial lifecycle |
|---|---|---|---|---|
| `dea:information-system-function-loyalty-lifecycle-enrolment` | Register a customer as a participant in a loyalty programme, including the programme's enrolment-specific eligibility and consent outcome | ISF-03 Transaction Processing — provisional; confirm whether the behaviour is a bounded enrolment transaction rather than workflow coordination | F4 candidate; no parent asserted | planned |
| `dea:information-system-function-loyalty-lifecycle-tier-progression` | Evaluate whether a loyalty member satisfies the programme's rules for progression to a higher tier and record the resulting progression decision | ISF-03 Transaction Processing — provisional; confirm the primary behaviour is a bounded state-transition decision | F4 candidate; no parent asserted | planned |
| `dea:information-system-function-loyalty-tier-grace-period` | Determine and apply a programme-defined extension to a member's tier qualification period when approved eligibility conditions are met | ISF-03 Transaction Processing — provisional; confirm whether policy evaluation and member-state mutation form one bounded transaction | F4 candidate; no parent asserted | planned |
| `dea:information-system-function-loyalty-tier-fast-track` | Evaluate a member's satisfaction of an explicitly configured accelerated tier-qualification challenge and record the resulting qualification outcome | ISF-03 Transaction Processing — provisional; confirm whether the challenge is a transaction decision or a coordinated workflow | F4 candidate; no parent asserted | planned |
| `dea:information-system-function-loyalty-analytics-churn-scoring` | Calculate a member-level churn-risk score from defined behavioural and temporal features | ISF-08 Analytics and Decision Support — provisional; distinguish analytical scoring from model execution infrastructure and generic lead scoring | F4 candidate; no parent asserted | planned |
| `dea:information-system-function-loyalty-campaign-winback-offer-selection` | Select a suitable win-back offer for a member using defined eligibility, value, campaign, and policy constraints | ISF-08 Analytics and Decision Support — provisional; confirm that the primary responsibility is decision support/recommendation rather than offer execution or campaign orchestration | F4 candidate; no parent asserted | planned |

### 3.1 Semantic boundaries

The following distinctions are required during owner review:

- **Loyalty enrolment is not identity registration.** It establishes programme membership and its programme-specific terms; it must not be mapped to a generic identity-registration function unless the canonical record explicitly covers this responsibility.
- **Tier progression, grace-period handling, and fast-track qualification are distinct decision responsibilities only if their rule sets and outcomes are independently bounded.** If they are merely stages or variants of one governed tier-qualification responsibility, the catalogue should prefer one correctly scoped function and document the consumer mapping rather than create artificial granularity.
- **Churn scoring is not synonymous with generic customer-health scoring or predictive lead scoring.** The function must be bounded by its churn outcome, population, features, score semantics, and intended use.
- **Win-back offer selection is not offer composition, discount application, campaign dispatch, or generic recommendation generation.** Its responsibility is the constrained selection decision; execution and delivery remain separate responsibilities.

### 3.2 Domain disposition is a required decision

ISF-03 and ISF-08 are proposed only as review starting points. The owner must apply the current domain definitions and inclusion/exclusion criteria. In particular, if tier-related behaviour is primarily sequencing, assignment, or coordination of work, ISF-04 may be more appropriate; if offer selection is primarily analytical recommendation, ISF-08 is the stronger fit. A function must not be classified by the technology or agent that happens to execute it.

## 4. Required owner decisions

For each candidate, the catalogue owner and domain reviewer must record:

1. **Admit / revise / reject** and the rationale.
2. Approved name and one-paragraph definition, including explicit exclusions and neighbouring-function distinction.
3. Primary functional domain and applicable category/facets.
4. Decomposition level and parent/child relationship, if any. F4 is a candidate default only; no parent should be invented to satisfy a template.
5. Inputs, outputs, data/event references, conditions, and execution characteristics to the extent evidenced.
6. Business capability and process alignment, using existing canonical identifiers only where semantic fit is established.
7. Executing-component candidates and any corresponding governed `dea:executes` relationship evidence. A component reference alone is not proof of deployment.
8. Evidence provenance, limitations, functional owner, steward, and approval disposition.

If a candidate is rejected or consolidated, the consumer owner must update the worked example through an explicit semantic mapping or withdraw the reference. A near-match must not be substituted solely to make validation pass.

## 5. Lifecycle and evidence policy

All admitted records under this CR begin at `planned`, subject to the catalogue's approval process. `planned` denotes an approved catalogue definition, not production implementation. No candidate may be made `active` without separate implementation and operational evidence and the applicable lifecycle review.

The consumer's use of these functions remains design-time/planning use while their lifecycle is `planned`. It must not declare production inventory for these references.

## 6. Implementation sequence

Implementation was executed in controlled stages:

1. Record the catalogue-owner disposition for all six candidates (completed 2026-12-23).
2. Create the six approved `function.yaml` records and adjacent 22-section READMEs (PR #29).
3. Update the affected ISF-03 and ISF-08 domain indexes and root catalogue index to version `1.4`, with 650 total functions (PR #29).
4. Correct the six README decomposition labels to match the case-sensitive conformance validator (PR #30).
5. Run entity, index, taxonomy, allocation, cross-catalogue reference, documentation-scaffold and full catalogue validation on the resulting `main` commit (all six workflows passed).
6. Publish/identify the immutable source snapshot and update the Spec-444 consumer pin to its exact root-index commit (consumer adoption step pending).
7. Re-run the consumer audit against the new pin, retain the report, and coordinate Spec-443/444/445 adoption before changing the audit from report-only to blocking.


## 7. Acceptance criteria

- [x] Each candidate has an explicit owner disposition (owner approval recorded 2026-12-23).
- [x] Domain and decomposition decisions are approved against current catalogue doctrine; independent domain-review sign-off remains outstanding.
- [ ] No candidate duplicates an existing function or collapses distinct responsibilities without a documented rationale.
- [x] Every admitted record conforms to the current InformationSystemFunction v2 schema and required documentation profile (entity and catalogue validation passed on the final main commit).
- [x] Domain and root indexes enumerate the admitted records; root index version `1.4` declares 650 functions across 15 domains, and catalogue validation passed.
- [x] No unsupported business alignment, executing component, data/event reference, or relationship was added for the six P6 records.
- [x] All six catalogue workflows passed on main commit `bdd504363a768e688c8deb17ddcf3814bba0a7cd` (2026-12-23).
- [ ] The published immutable snapshot is independently audited by the Spec-444 consumer.
- [ ] The six references either resolve through the declared root-index surface or are removed/replaced through an approved semantic disposition.
- [ ] Consumer audit becomes blocking only after the coordinated Spec-443/444/445 examples and pin pairs are aligned.

## 8. Non-goals

This CR does not:

- assert that the Loyalty Management Agent is deployed or operational;
- establish a loyalty business capability or business process;
- define programme-specific commercial rules, thresholds, scoring models, or offer policies;
- prescribe a vendor, application, model, agent framework, or implementation architecture;
- admit all six candidates automatically;
- promote any function beyond `planned`;
- relax the consumer's immutable-snapshot or root-index validation boundary.

## 9. Decision record

Owner disposition approved on 2026-12-23. The catalogue owner approved admission of all six candidates at F4 with the four ISF-03 / two ISF-08 assignments recorded below. This is an owner disposition, not a claim of independent domain-review or assurance sign-off. The source remains the Agentic-Operation Loyalty Management Agent worked example; detailed operational, policy, interface, data-contract, capability/process and implementation evidence remains outstanding.

| Candidate | Owner disposition | Domain decision | Reviewer / evidence |
|---|---|---|---|
| Loyalty lifecycle enrolment | **Admit** | ISF-03 Transaction Processing; F4; planned | Owner approval 2026-12-23; consumer worked example only; independent domain review outstanding |
| Loyalty lifecycle tier progression | **Admit** | ISF-03 Transaction Processing; F4; planned | Owner approval 2026-12-23; consumer worked example only; independent domain review outstanding |
| Loyalty tier grace period | **Admit** | ISF-03 Transaction Processing; F4; planned | Owner approval 2026-12-23; consumer worked example only; independent domain review outstanding |
| Loyalty tier fast-track | **Admit** | ISF-03 Transaction Processing; F4; planned | Owner approval 2026-12-23; consumer worked example only; independent domain review outstanding |
| Loyalty analytics churn scoring | **Admit** | ISF-08 Analytics and Decision Support; F4; planned | Owner approval 2026-12-23; consumer worked example only; independent domain review outstanding |
| Loyalty campaign win-back offer selection | **Admit** | ISF-08 Analytics and Decision Support; F4; planned | Owner approval 2026-12-23; consumer worked example only; independent domain review outstanding |


## 10. Implementation and validation record

- **PR #29 — admission:** https://github.com/technehub-labs/dea-catalog-system-functions/pull/29 (merged; implementation commit `0d14a73c20febac065d886fa6004c85932b8c127`).
- **PR #30 — README conformance correction:** https://github.com/technehub-labs/dea-catalog-system-functions/pull/30 (merged; final main commit `bdd504363a768e688c8deb17ddcf3814bba0a7cd`).
- **Catalogue index:** `entities/v1-alpha/index.yaml`, version `1.4`, 650 functions across 15 domains.
- **Affected domain counts:** ISF-03 = 191; ISF-08 = 5.
- **Validation:** entity, taxonomy, allocation, cross-catalogue reference, documentation scaffold and catalogue workflows all passed on the final main commit.
- **Outstanding governance:** independent domain-review sign-off has not been represented as complete. The semantic non-duplication criterion remains open pending a dedicated comparative review. Consumer pin refresh, independent consumer audit and coordinated Spec-443/444/445 alignment remain pending.
