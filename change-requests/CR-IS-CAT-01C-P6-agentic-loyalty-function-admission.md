# CR-IS-CAT-01C-P6 — Agentic loyalty function admission and reference resolution

- **Status:** Approved; catalogue admission complete; independent semantic review disposition recorded; consolidation and consumer alignment implementation in progress
- **Change type:** Controlled catalogue population extension
- **Parent programme:** CR-IS-CAT-01C population
- **Related consumer evidence:** [Agentic-Operation Spec-444 adoption PR #9](https://github.com/Agentic-Operation/agent-bootstrap-management/pull/9)
- **Source review:** [Issue #27 — six unresolved Agentic-Operation System Function references](https://github.com/technehub-labs/dea-catalog-system-functions/issues/27)
- **Source snapshot reviewed:** `0bf44e27587a969481f7fdd2259c8f3b26d4a998` (catalogue version `1.3`)
- **Decision:** Catalogue-owner approval recorded 2026-12-23; independent reviewer eaojnr recorded six-candidate dispositions on 2026-12-28. Tier fast-track is rejected as a separate function and consolidated into tier progression. Five surviving functions remain F4 / planned; the original fast-track identifier is retained as a retired tombstone.

## 1. Purpose

This change request records the controlled admission and subsequent independent semantic review of six Information System Function identifiers used by the Agentic-Operation Loyalty Management Agent worked example. The catalogue owner initially admitted all six on 2026-12-23. Independent review on 2026-12-28 retained five functions and consolidated the accelerated qualification path into tier progression. The retired fast-track identifier remains indexed as a tombstone for identity continuity; consumers must reference the surviving progression identifier.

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

The following semantic boundaries were confirmed or dispositioned by independent reviewer eaojnr on 2026-12-28:

- **Loyalty enrolment is not identity registration.** It establishes programme membership and its programme-specific terms; it must not be mapped to a generic identity-registration function unless the canonical record explicitly covers this responsibility.
- **Tier progression and fast-track qualification are one governed tier-qualification responsibility.** Both evaluate qualification criteria and record the same outcome type; their rule source differs (standard criteria versus a configured accelerated challenge). The accelerated path is included in the tier-progression definition. The separate fast-track candidate is rejected and its identifier retained as retired, pointing to the progression ID. **Grace-period extension remains distinct** because its outcome is an extension of the qualification period, not a qualification decision.
- **Churn scoring is not synonymous with generic customer-health scoring or predictive lead scoring.** The function must be bounded by its churn outcome, population, features, score semantics, and intended use.
- **Win-back offer selection is not offer composition, discount application, campaign dispatch, or generic recommendation generation.** Its responsibility is the constrained selection decision; execution and delivery remain separate responsibilities.

### 3.2 Independent domain disposition

The independent reviewer confirmed ISF-03 for enrolment, tier qualification (including the accelerated path), and grace-period extension; and ISF-08 for loyalty-member churn scoring and constrained win-back offer selection. The reviewer applied behaviour-based classification: bounded transaction/state-transition outcomes remain in ISF-03 rather than workflow coordination in ISF-04; analytical scoring and recommendation remain in ISF-08. Agent or model technology does not determine classification.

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
- [x] Domain and decomposition decisions are confirmed against current catalogue doctrine by independent reviewer eaojnr (2026-12-28); tier progression and fast-track are consolidated.
- [x] Independent reviewer disposition covers all six candidates and records the tier-progression / fast-track consolidation rationale; exact neighbouring canonical IDs and collision decisions are recorded in §9.1.
- [x] Every admitted record conforms to the current InformationSystemFunction v2 schema and required documentation profile (entity and catalogue validation passed on the final main commit).
- [x] Domain and root indexes enumerate all canonical identities, including the retired fast-track tombstone; root index version `1.5` declares 650 indexed identifiers across 15 domains.
- [x] No unsupported business alignment, executing component, data/event reference, or relationship was added for the six P6 records.
- [x] All six catalogue workflows passed on main commit `bdd504363a768e688c8deb17ddcf3814bba0a7cd` (2026-12-23).
- [ ] The published immutable snapshot is independently audited by the Spec-444 consumer (completed for v1.4; the post-consolidation v1.5 snapshot audit remains pending).
- [ ] The consumer references are reconciled to the five surviving P6 functions; the retired fast-track ID is not used as a live skill reference (pending coordinated consumer PRs).
- [ ] Consumer audit remains blocking; the coordinated Spec-443/444/445 examples and pin pairs must be updated to the v1.5 immutable snapshot.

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

Owner disposition approved on 2026-12-23. The catalogue owner initially approved all six candidates at F4. Independent semantic and domain review was subsequently recorded by eaojnr on 2026-12-28 in Issue #32 comment 8144290255. The reviewer confirmed five surviving functions and consolidated fast-track into tier progression. The source remains the Agentic-Operation Loyalty Management Agent worked example; detailed operational, policy, interface, data-contract, capability/process and implementation evidence remains outstanding.

| Candidate | Owner disposition | Domain decision | Reviewer / evidence |
|---|---|---|---|
| Loyalty lifecycle enrolment | **Admit** | ISF-03 Transaction Processing; F4; planned | Independent reviewer eaojnr, 2026-12-28; distinct from identity, organisation membership and employee-benefit enrolment |
| Loyalty lifecycle tier progression | **Admit; revised to include standard and accelerated qualification paths** | ISF-03 Transaction Processing; F4; planned | Independent reviewer eaojnr, 2026-12-28; same qualification outcome type across rule paths |
| Loyalty tier grace period | **Admit standalone** | ISF-03 Transaction Processing; F4; planned | Independent reviewer eaojnr, 2026-12-28; qualification-period extension is a distinct outcome |
| Loyalty tier fast-track | **Reject as a separate function; consolidate into tier progression** | No separate live function; original ID retained as retired tombstone | Independent reviewer eaojnr, 2026-12-28; accelerated path is a rule variant, not a distinct outcome |
| Loyalty analytics churn scoring | **Admit; explicitly not a duplicate** | ISF-08 Analytics and Decision Support; F4; planned | Independent reviewer eaojnr, 2026-12-28; compared CRM customer-health, predictive lead scoring, data analysis and insight generation |
| Loyalty campaign win-back offer selection | **Admit as constrained selection decision** | ISF-08 Analytics and Decision Support; F4; planned | Independent reviewer eaojnr, 2026-12-28; distinct from insight generation, offer composition, repricing and storefront recommendations |


## 9.1 Independent semantic non-duplication disposition (2026-12-28)

Reviewer: **eaojnr**, independent of the 2026-12-23 catalogue-owner admission decision. Source record: [Issue #32, comment 8144290255](https://github.com/technehub-labs/dea-catalog-system-functions/issues/32#issuecomment-8144290255). The reviewer also corroborated the canonical comparison package in [comment 8144125399](https://github.com/technehub-labs/dea-catalog-system-functions/issues/32#issuecomment-8144125399).

| Candidate | Independent disposition | Exact neighbouring canonical IDs examined / comparison |
|---|---|---|
| Loyalty lifecycle enrolment | **Admit** | `dea:information-system-function-identity-registration` creates an identity and initial credentials; `dea:information-system-function-customer-service-ticketing-platform-customer-service-management-maintain-organizations-and-memberships` maintains organisation memberships; `dea:information-system-function-human-capital-management-hcm-system-human-capital-management-administer-benefits-enrollment-and-change-events` and `dea:information-system-function-enterprise-resource-planning-erp-system-human-capital-management-manage-benefits-enrollment-and-eligibility` concern employee benefits. Loyalty enrolment establishes programme membership and programme-specific eligibility/consent, a distinct subject and outcome. ISF-03 / F4 retained. |
| Loyalty lifecycle tier progression | **Admit, revised** | No existing canonical loyalty-tier progression function was identified in the reviewed population. It evaluates standard tier criteria and records the tier-qualification outcome. The accelerated challenge path is included in this responsibility. ISF-03 / F4 retained. |
| Loyalty tier grace period | **Admit standalone** | No existing canonical loyalty grace-period function was identified. Its outcome is an extension of the member's qualification period, not a qualification/progression decision. ISF-03 / F4 retained. |
| Loyalty tier fast-track | **Reject as a separate function; consolidate** | Same subject, qualification responsibility and outcome type as `dea:information-system-function-loyalty-lifecycle-tier-progression`; only the rule source differs (standard criteria versus configured accelerated challenge). The worked example does not establish a distinct outcome. The progression ID is retained; this ID is retired and retained as a tombstone. |
| Loyalty analytics churn scoring | **Admit; not a duplicate** | Compared `dea:information-system-function-customer-relationship-management-crm-system-customer-service-marketing-perform-customer-health-snapshot-scoring`, `dea:information-system-function-customer-relationship-management-crm-system-customer-service-marketing-execute-predictive-lead-scoring-model`, `dea:information-system-function-data-analysis`, and `dea:information-system-function-insight-generation`. P6 is member-level loyalty churn-risk scoring; the CRM record is generically described customer-health scoring, lead scoring concerns prospective leads, data analysis produces analytical transformations, and insight generation produces broader insights. The CRM record's generic definition remains a material evidence limitation; the reviewer nevertheless explicitly retained the loyalty-specific function as distinct. ISF-08 / F4 retained. |
| Loyalty campaign win-back offer selection | **Admit as constrained selection decision** | Compared `dea:information-system-function-insight-generation`, `dea:information-system-function-customer-relationship-management-crm-system-customer-service-marketing-execute-customer-segmentation-for-journeys`, `dea:information-system-function-customer-relationship-management-crm-system-sales-force-automation-capture-campaign-responses-and-attribution`, `dea:information-system-function-telecom-business-support-system-bss-product-offer-catalog-management-compose-commercial-offers-and-bundles`, `dea:information-system-function-policy-administration-system-policy-origination-administration-generate-renewal-offers-with-repricing`, and `dea:information-system-function-e-commerce-platform-commerce-orders-index-storefront-search-and-recommendations`. P6 selects a win-back offer for a loyalty member; neighbours cover insight production, segmentation, campaign response/attribution, offer composition, renewal repricing, and storefront discovery/recommendation. Offer execution, dispatch and composition remain excluded. ISF-08 / F4 retained. |

### Resulting P6 disposition

- Five surviving loyalty functions: **ISF-03 = 3** (enrolment, tier qualification, grace-period extension); **ISF-08 = 2** (member churn scoring, win-back offer selection).
- All five surviving functions remain **F4 / `planned`**.
- The fast-track canonical identifier remains in the declared catalogue population as **F4 / `retired`**, with governance disposition **rejected as a separate function** and successor `dea:information-system-function-loyalty-lifecycle-tier-progression`.
- No implementation, deployment, runtime, production-use, policy, data-contract, business-alignment or component-realisation claim follows from this semantic review.
- G-12 evidence breadth remains limited: the P6 source is one consumer worked example. Corroboration or an explicit doctrine exception remains required before any surviving function is promoted beyond `planned`.
## 10. Implementation and validation record

- **PR #29 — admission:** https://github.com/technehub-labs/dea-catalog-system-functions/pull/29 (merged; implementation commit `0d14a73c20febac065d886fa6004c85932b8c127`).
- **PR #30 — README conformance correction:** https://github.com/technehub-labs/dea-catalog-system-functions/pull/30 (merged; final main commit `bdd504363a768e688c8deb17ddcf3814bba0a7cd`).
- **Catalogue index:** `entities/v1-alpha/index.yaml`, version `1.5`, 650 indexed identifiers across 15 domains.
- **Affected domain counts:** ISF-03 = 191; ISF-08 = 5.
- **Validation:** entity, taxonomy, allocation, cross-catalogue reference, documentation scaffold and catalogue workflows all passed on the final main commit.
- **Outstanding governance:** independent semantic and domain-review dispositions are recorded. Controlled consumer migration to the five surviving P6 functions, immutable catalogue pin refresh, and Spec-443/444/445 triad realignment remain pending. The retired fast-track tombstone remains indexed so the declared population reconciles.

