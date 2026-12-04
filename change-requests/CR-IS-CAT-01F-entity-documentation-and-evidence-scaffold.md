# CR-IS-CAT-01F: Information System Function Entity Documentation and Evidence Scaffold

| Field | Value |
|---|---|
| **CR** | CR-IS-CAT-01F |
| **Title** | Information System Function Entity Documentation and Evidence Scaffold |
| **Status** | Approved and merged (PR #16, merge commit `296c3b75aa38c122dd4fbb7f2ca47c4e30d804cf`, 2026-12-04) |
| **Type** | Entity documentation architecture, evidence model, specification scaffold and migration tooling |
| **Repository** | `technehub-labs/dea-catalog-information-system-functions` (legacy URL: `technehub-labs/dea-catalog-system-functions` until org-admin transfer) |
| **Parent** | CR-IS-CAT-01 |
| **Depends on** | CR-IS-CAT-01B (entity documentation and schema); CR-IS-CAT-01D (relationship authority and conformance); CR-IS-CAT-01E (documentation and navigation standard, merged via PR #15, merge commit `9509889`) |
| **Enables** | CR-IS-CAT-01G (three-function documentation pilot); CR-IS-CAT-01H (catalogue-wide enrichment); CR-IS-CAT-01I (documentation and evidence conformance) |
| **Canonical entity** | `dea:InformationSystemFunction` (class alias `ISF`) |
| **Author** | Emmanuel A. Otchere |
| **Date** | 2026-12-04 |

## 1. Executive Summary

This CR specifies and introduces a reusable documentation and evidence scaffold for each Information System Function entity. It operationalises the documentation architecture established by CR-IS-CAT-01E.

The catalogue contains 644 function entities. Each currently has a canonical `function.yaml` record and a 19-section README. The new scaffold MUST enrich the information available around each function without replacing those existing authorities or requiring all 644 entities to be fully rewritten in one migration.

The scaffold provides consistent locations and contracts for:

1. Canonical entity record and human-readable overview.
2. Grounding evidence, source artefacts and claim-level traceability.
3. Derived functional specification and vendor-neutral requirement candidates.
4. Architecture context, interfaces, dependencies and diagrams.
5. Business scenarios and technical usage examples.
6. Documentation applicability, review and change governance.

The implementation MUST support progressive adoption. A function can adopt the structural scaffold while honestly recording that evidence or a specification has not yet been assessed. The existence of a folder or template MUST NOT be interpreted as evidence completeness, semantic approval, procurement readiness or implementation.

## 2. Problem Statement

CR-IS-CAT-01E established the target information architecture and audience pathways. Current entity directories contain only `function.yaml` and `README.md`. This is sufficient for the current catalogue baseline but does not provide standardised, traceable locations for source evidence, derived requirements, acceptance criteria, interface contracts, scenarios or governance artefacts.

Without a common scaffold:
- source references can be detached from the claims they support;
- evidence quality and provenance cannot be consistently assessed;
- derived requirements can be confused with canonical function semantics;
- procurement-specific values can leak into vendor-neutral catalogue records;
- architecture diagrams and examples can become untraceable illustrations;
- absent information can be mistaken for omitted documentation;
- contributors can create inconsistent folder structures and naming conventions.

## 3. Objectives

The scaffold MUST:

1. Provide a consistent and discoverable per-function folder structure.
2. Preserve `function.yaml` as the canonical machine-readable function record.
3. Preserve `README.md` as the human-readable function explanation under the CR-IS-CAT-01E standard.
4. Introduce a claim-oriented evidence register with source provenance, assessment and limitations.
5. Separate functional specification, reusable requirement candidates, acceptance criteria and buyer-specific procurement artefacts.
6. Provide structured architecture references without duplicating the authoritative relationship registry.
7. Provide explicit applicability and maturity declarations for artefact groups.
8. Support progressive adoption across existing and future function records.
9. Define schemas and validation for scaffold metadata without forcing unsupported substantive claims.
10. Enable later pilot and catalogue-wide enrichment under CR-IS-CAT-01G and 01H.

## 4. Non-Objectives and Authority Boundaries

This CR MUST NOT:

- Replace, rename or relocate existing `function.yaml` or `README.md` files.
- Redefine the InformationSystemFunction metamodel entity or the v2 function-record schema.
- Create new function entities or change existing canonical identifiers.
- Change taxonomy, decomposition, lifecycle status or relationship records.
- Duplicate relationship definitions from `relationships/v1-alpha/relationships.yaml`.
- Treat evidence registers as proof of runtime implementation.
- Treat vendor product documentation as normative function semantics.
- Store buyer-specific RFQ values, supplier responses, commercial terms or evaluation results in canonical function folders as if they were reusable catalogue facts.
- Create empty placeholder files merely to make a directory tree appear complete.
- Automatically assign evidence confidence, documentation maturity or procurement readiness based on file presence.
- Mass-rewrite the content of all 644 existing READMEs.

Authority boundaries:

| Artefact | Authority and purpose |
|---|---|
| `function.yaml` | Canonical catalogue identity, definition, classification, decomposition, lifecycle and supported structured properties |
| Entity `README.md` | Human-readable explanation; must agree with the canonical record |
| `evidence/evidence-register.yaml` | Claim-to-source traceability and evidence assessment; does not itself prove claims |
| `specification/requirements.yaml` | Derived, vendor-neutral requirement candidates traceable to the function |
| `specification/acceptance-criteria.md` | Verification and acceptance guidance for requirements in a declared context |
| `architecture/*` | Explanatory architecture material and references; registered relationships remain authoritative |
| `examples/*` | Clearly labelled illustrative scenarios and usage examples |
| `governance/*` | Documentation applicability, review and artefact change history; does not override entity lifecycle in `function.yaml` |

## 5. Canonical Directory Structure

The target structure for each function directory is:

```text
<function-directory>/
  function.yaml
  README.md
  evidence/
    README.md
    evidence-register.yaml
    sources/
      README.md
  specification/
    README.md
    functional-specification.md
    requirements.yaml
    acceptance-criteria.md
  architecture/
    README.md
    context.md
    interfaces.yaml
    dependencies.yaml
    diagrams/
      README.md
  examples/
    README.md
    business-scenarios.md
    usage-examples.md
  governance/
    README.md
    documentation-manifest.yaml
    review-history.yaml
```

### 5.1 Mandatory existing files

- `function.yaml` MUST remain at the current path and retain its existing schema contract.
- `README.md` MUST remain at the current path and retain its entity-specific history and canonical links.

### 5.2 Mandatory scaffold control files

The following files MUST be provided by the implementation for every adopted function scaffold:

- `evidence/README.md`
- `evidence/evidence-register.yaml`
- `specification/README.md`
- `specification/requirements.yaml`
- `architecture/README.md`
- `examples/README.md`
- `governance/README.md`
- `governance/documentation-manifest.yaml`
- `governance/review-history.yaml`

A control file may declare that its content is pending assessment or not applicable. It MUST NOT contain invented evidence, requirements, interfaces or scenarios.

### 5.3 Conditional artefacts

The following artefacts are created only where applicable and supported:
- source documents and excerpts under `evidence/sources/`;
- `functional-specification.md`;
- `acceptance-criteria.md`;
- `context.md`;
- `interfaces.yaml`;
- `dependencies.yaml`;
- diagrams;
- business scenarios and usage examples.

When a conditional artefact is not created, the manifest MUST state the applicability decision and reason. An empty directory is not a valid substitute for an applicability declaration.

### 5.4 Directory and filename conventions

- Directory names MUST be stable, lower-case, hyphen-separated slugs.
- Existing function directory names MUST NOT be changed by this CR.
- Filenames MUST be descriptive and stable; avoid dates in filenames unless the artefact is inherently a dated snapshot.
- Source files MUST retain their original filename where practical and be referenced by stable evidence ID.
- Large or binary source artefacts SHOULD be linked by durable external or repository references rather than copied without licensing and provenance review.
- Git does not preserve empty directories; scaffold creation MUST be driven by actual control files, not empty folder placeholders.

## 6. Documentation Manifest

Each adopted function scaffold MUST contain `governance/documentation-manifest.yaml`.

The manifest records the state of each artefact group independently of the entity lifecycle. The minimum conceptual structure is:

```yaml
manifest_version: "1.0"
function_id: dea:information-system-function-example
function_version: "1.0.0"
documentation_standard: CR-IS-CAT-01E
scaffold_standard: CR-IS-CAT-01F
groups:
  evidence:
    state: pending
    applicability: applicable
    reason: "Evidence review has not yet been completed."
    artefacts:
      - path: evidence/evidence-register.yaml
        state: present
  specification:
    state: not-assessed
    applicability: applicable
    reason: "Requirement candidates have not yet been assessed."
    artefacts:
      - path: specification/requirements.yaml
        state: present
  architecture:
    state: partial
    applicability: applicable
    reason: "Only registered dependencies have been reviewed."
    artefacts:
      - path: architecture/dependencies.yaml
        state: present
  examples:
    state: not-assessed
    applicability: not-assessed
    reason: "Scenario applicability requires domain review."
  governance:
    state: current
    applicability: applicable
review:
  status: not-reviewed
  reviewed_on: null
  reviewer: null
```

The example is illustrative only. Its sample function ID MUST NOT be used as a real catalogue record.

### 6.1 Allowed applicability states

- `applicable`
- `not-applicable`
- `not-assessed`

### 6.2 Allowed artefact-group states

- `not-started`
- `pending`
- `partial`
- `complete`
- `reviewed`
- `disputed`
- `not-applicable`
- `not-assessed`

The manifest MUST support a reason for `not-applicable`, `not-assessed`, `pending` and `disputed`. State transitions MUST be reviewable and MUST NOT be inferred from the mere presence of files.

## 7. Evidence Register

Each function MUST have `evidence/evidence-register.yaml`. It records evidence items and the claims they support.

### 7.1 Minimum evidence item fields

- `evidence_id`: stable identifier, unique within the function.
- `title`: source title.
- `source_type`: declared source category.
- `source_organisation`: source publisher or organisation, where known.
- `source_uri`: durable source URL or repository reference, where available.
- `source_location`: section, page, heading, record, paragraph or other precise locator.
- `published_date`: source publication date, where known.
- `source_version`: source version or edition, where applicable.
- `retrieved_on`: date accessed or reviewed.
- `supports_claims`: one or more explicit claim identifiers.
- `assessment`: evidence assessment status.
- `confidence`: assessed confidence, if the method supports it.
- `limitations`: source limitations, scope and ambiguity.
- `independence_group`: identifier to prevent multiple documents from one underlying source being counted as independent corroboration.
- `reviewer`: reviewer or assessment provenance, where known.

### 7.2 Claim register

The evidence register MUST make the supported claim explicit. A claim SHOULD include:
- stable claim ID;
- claim statement;
- canonical record field or documentation section supported;
- claim type (semantic definition, behaviour, input/output, boundary, relationship context, quality expectation or other declared type);
- evidence IDs;
- assessment state;
- assessment rationale and limitations.

A source is not evidence for every claim about a function merely because it mentions a similar product feature or term.

### 7.3 Evidence assessment states

The implementation MUST support:
- `corroborated`: independent sources support the claim;
- `supported`: credible source support exists, but independent corroboration is limited;
- `indicative`: useful context, insufficient to establish a normative claim;
- `disputed`: credible sources conflict or claim meaning is materially ambiguous;
- `pending`: not yet assessed;
- `not-applicable`: evidence is not required for the claim, with rationale.

Confidence MUST be optional and MUST be accompanied by an explicit assessment method if used. The implementation MUST NOT invent a numerical confidence score or aggregate evidence scores without an approved method.

### 7.4 Source artefacts

- Source artefacts MUST be referenced from the evidence register.
- Local copies MUST include source attribution, source version/date where known, retrieval date and any licence or redistribution constraint.
- Unmodified source material and analyst-authored extracts or notes MUST be distinguishable.
- A quote or extract MUST include a precise locator and remain within applicable copyright and licence terms.
- Vendor sources MAY corroborate product support or market usage; they MUST NOT define the canonical function semantics by themselves.
- Source material MUST NOT be silently modified to fit the catalogue definition.

## 8. Specification Scaffold

Each function MUST have `specification/requirements.yaml`, even when the file explicitly declares that no requirement candidates have yet been assessed.

### 8.1 Requirement record

Each requirement candidate SHOULD include:

- `requirement_id`: stable within the function and specification version.
- `statement`: precise, vendor-neutral and testable requirement statement.
- `requirement_class`: controlled classification.
- `rationale`: why the requirement is relevant.
- `source_function_id`: canonical function ID.
- `source_claim_ids`: evidence-backed claims or rationale references.
- `priority`: optional; assigned by the consuming buyer or authority, not inferred by the catalogue.
- `verification_method`: test, inspection, demonstration, analysis or other declared method.
- `acceptance_criteria_ref`: link to explicit criteria.
- `evidence_expected`: evidence expected from a supplier or implementation team.
- `context_parameters`: buyer/workload-specific values kept as parameters, not universal constants.
- `status`: draft, reviewable, accepted-as-baseline, deprecated or rejected.
- `notes`: limitations and assumptions.

### 8.2 Requirement identity

Requirement IDs MUST be stable within a function and specification version, for example `ISF-REQ-001`. The implementation MUST define collision handling and MUST NOT assume a global ID from the short example alone.

### 8.3 Vendor neutrality

Requirements MUST describe required behaviour or quality, not a vendor feature name, product SKU, platform packaging or proprietary architecture. Product-specific mappings belong in separate implementation or supplier-response material.

### 8.4 Buyer-specific parameters

Availability, throughput, latency, capacity, retention, recovery and similar values MUST be represented as context parameters unless the catalogue has a justified and approved universal semantic constraint. A blank or unset parameter MUST NOT be interpreted as zero or as an accepted threshold.

### 8.5 Acceptance criteria

Where a requirement has a defined verification method, its acceptance basis MUST be specified or explicitly marked as pending. Acceptance criteria MUST be measurable or objectively assessable and MUST identify relevant preconditions, test data, expected result and evidence output where applicable.

## 9. Architecture Artefacts

The architecture folder provides explanatory and derived information; it does not create a parallel relationship registry.

- `context.md` describes the function's relevant context and boundary.
- `interfaces.yaml` records interface references and interaction contracts where supported by authoritative sources or approved design artefacts.
- `dependencies.yaml` records dependency references and their basis.
- `diagrams/` contains Mermaid or other repository-supported diagrams with explicit source and status.

### 9.1 Relationship authority

Any governed cross-catalogue relationship MUST resolve to an authorised relationship record or metamodel allocation. The scaffold MAY provide a readable view or link to the registry record, but MUST NOT define a new relationship predicate or treat free-text dependency notes as a governed relationship.

### 9.2 Interface and dependency record status

Each architecture assertion MUST identify its basis:
- registered relationship;
- canonical function record;
- authoritative external specification;
- approved architecture artefact;
- explanatory assumption;
- pending assessment.

Assumptions MUST be visibly distinguished from verified facts.

## 10. Examples

The examples folder supports business and technical comprehension.

- `business-scenarios.md` describes business context, actor or initiating condition, desired outcome and the role of the function.
- `usage-examples.md` describes illustrative invocation, inputs, outputs and exception paths where useful.

Examples MUST:
- be explicitly labelled illustrative;
- avoid inventing canonical relationships or unsupported behaviour;
- use vendor-neutral terms unless a vendor example is explicitly presented as non-normative evidence;
- avoid exposing sensitive or real customer information;
- link to relevant claims, requirements or source records where applicable.

## 11. Governance and Review History

### 11.1 Documentation manifest

The manifest is the authoritative status summary for scaffold artefact groups. It MUST NOT duplicate or override `function.yaml.lifecycle_status`.

### 11.2 Review history

`governance/review-history.yaml` MUST record meaningful review events, including:
- review date;
- reviewer or responsible role;
- artefact groups reviewed;
- outcome;
- findings or limitations;
- follow-up actions or change references.

A review event MUST NOT be represented as approval of the function's semantics unless that approval is explicitly within the review scope.

### 11.3 Change history

Changes to the canonical function record remain traceable through the existing record metadata and catalogue governance. The scaffold review history records documentation and evidence changes. It MUST NOT become a competing lifecycle history for the function entity.

## 12. Migration and Adoption Strategy

The scaffold MUST be adopted progressively.

### Phase 1: Scaffold specification and templates

- Add the scaffold directory READMEs and reusable templates.
- Add JSON Schemas for the documentation manifest, evidence register, requirements register and architecture reference structures where appropriate.
- Add examples that are clearly synthetic and cannot be mistaken for catalogue entities.
- Add validation tooling that validates structure, references and allowed states without asserting substantive truth.

### Phase 2: Pilot preparation

- Select three existing functions for CR-IS-CAT-01G: one business-intensive function from Transaction Processing, one technically intensive function from AI and Intelligent Processing (including Inference Execution as a candidate), and one cross-system function from Integration and Interoperability.
- Inspect the selected canonical records and current README content before choosing final pilot subjects.
- Create a migration inventory for those candidates, identifying current claims, evidence gaps and artefacts to carry forward.
- Do not create or alter function identities for the pilot.

### Phase 3: Progressive adoption

- Provide a deterministic scaffold generator or migration script.
- Support dry-run mode and explicit target selection.
- Preserve existing files and content.
- Never overwrite an existing artefact without an explicit, reviewable migration rule.
- Generate a migration report with created, preserved, skipped and conflicting paths.
- Do not apply the scaffold to all 644 functions until the pilot is reviewed and the rollout is authorised under CR-IS-CAT-01H.

## 13. Validation Requirements

The implementation MUST add or extend validation for:

1. Manifest schema and supported state values.
2. Manifest `function_id` matching the canonical `function.yaml` ID.
3. Manifest `function_version` matching the canonical record version.
4. Required control-file presence for adopted scaffold entities.
5. Conditional artefact applicability declarations.
6. Evidence ID uniqueness within a function.
7. Evidence claim references resolving to declared claim IDs.
8. Evidence source references and local paths resolving.
9. Evidence assessment states and required rationale.
10. Requirement ID uniqueness within the declared scope.
11. Requirement source function ID matching the containing function.
12. Requirement claim references resolving to evidence claims or declared rationale.
13. Requirement verification and acceptance references resolving where status requires them.
14. Architecture references resolving to canonical entity IDs or registered relationship records where asserted.
15. No duplicate relationship registry or unauthorised relationship predicates introduced.
16. Relative links and source locations resolving where machine validation is practical.
17. Migration script dry-run and preservation tests.
18. Deterministic output and report generation.

Validation MUST report structural completeness separately from evidence quality, semantic correctness, procurement readiness and implementation status. A schema-valid evidence item is not necessarily credible; a resolved URL is not necessarily corroboration.

## 14. Reporting

The implementation SHOULD produce a scaffold adoption report with, at minimum:
- total function entities in scope;
- number and percentage with scaffold adopted;
- number with valid manifests;
- number with evidence registers present;
- evidence assessment distribution;
- number with requirements register present;
- number of requirements with verification and acceptance basis;
- architecture artefact applicability and coverage;
- number of migration conflicts or skipped paths.

Reports MUST distinguish:
- not yet adopted;
- adopted but not assessed;
- partially documented;
- reviewed;
- not applicable.

Reports MUST NOT aggregate these into a single misleading completeness score.

## 15. Implementation Deliverables

The implementation of this CR MUST provide:

1. Scaffold folder contract and contributor guidance.
2. Templates for each mandatory control README and manifest/register file.
3. JSON Schemas or equivalent deterministic validation contracts for the manifest, evidence register, requirement register and architecture reference artefacts.
4. One clearly labelled synthetic example demonstrating valid structure without introducing a canonical function record.
5. Scaffold generator or migration tooling with dry-run, preservation and conflict reporting.
6. Validation integrated into the existing CI architecture.
7. Documentation for adding evidence sources, claims, requirements, diagrams and examples.
8. A report describing current adoption baseline and migration implications.
9. An updated change-request index and cross-reference to CR-IS-CAT-01E.
10. Verification evidence for schema tests, migration dry-run and regression tests against existing function records.

Exact implementation paths MUST be confirmed against the repository tree. The implementation MUST reuse existing validation conventions and avoid creating a parallel workflow where the existing catalogue validator can be extended.

## 16. Acceptance Criteria

CR-IS-CAT-01F is complete when:

1. A contributor can identify where each kind of entity documentation and evidence belongs.
2. Existing `function.yaml` and `README.md` files remain at their current paths and preserve their content unless separately approved.
3. Every adopted scaffold has a valid documentation manifest tied to the canonical function ID and version.
4. Every adopted scaffold has the mandatory evidence, specification, architecture, examples and governance control files.
5. Empty or unassessed content is represented explicitly and honestly.
6. Evidence entries trace claims to source locations and record provenance, assessment and limitations.
7. Requirement candidates trace to their source function and claim/rationale basis.
8. Procurement-specific parameters and supplier responses remain outside canonical function records.
9. Architecture material does not duplicate or invent relationship semantics.
10. Examples are clearly labelled and cannot be mistaken for normative function behaviour.
11. Validation distinguishes structural validity from substantive evidence quality and readiness.
12. Migration tooling supports dry-run and does not overwrite existing content silently.
13. Existing 644 function records, identifiers, taxonomy assignments, decomposition levels and relationship records remain unchanged by scaffold adoption.
14. The three pilot candidates for CR-IS-CAT-01G can be selected and migrated without identity changes.
15. CI and migration tests demonstrate backward compatibility with existing catalogue validation.
16. The implementation provides a clear adoption report and does not claim catalogue-wide completion prematurely.

## 17. Risks and Mitigations

| Risk | Mitigation |
|---|---|
| Scaffold creates boilerplate without information value | Require explicit applicability and evidence states; pilot before rollout |
| Evidence register becomes an uncurated URL list | Require claim-level support, precise source locations, assessment and limitations |
| Vendor sources bias canonical definitions | Enforce source-type and authority separation |
| Requirements become buyer-specific | Keep buyer parameters and supplier responses outside canonical catalogue records |
| Relationship semantics are duplicated | Reference the authoritative relationship registry |
| Migration damages existing content | Dry-run, path preservation, conflict report and regression tests |
| File presence is mistaken for maturity | Use explicit manifest states and separate reporting dimensions |
| Scaffold creates maintenance burden | Make conditional artefacts optional and require rationale for applicability |
| Documentation status is confused with entity lifecycle | Keep manifest and `function.yaml` lifecycle independent |

## 18. References

- `change-requests/CR-IS-CAT-01B-decomposition.md` — canonical function documentation and v2 record schema.
- `change-requests/CR-IS-CAT-01D-integration.md` — relationship authority and conformance.
- `change-requests/CR-IS-CAT-01E-documentation-and-navigation-standard.md` — documentation architecture, evidence and procurement boundaries.
- `entities/v1-alpha/domains/ai-and-intelligent-processing/functions/dea-isf-inference-execution/function.yaml` — existing canonical F4 example.
- `entities/v1-alpha/domains/ai-and-intelligent-processing/functions/dea-isf-inference-execution/README.md` — existing 19-section entity README example.
- `schemas/entities/information-system-function.v2.json` — canonical catalogue record schema.
- `relationships/v1-alpha/relationships.yaml` — authoritative relationship registry.
- `reports/documentation-coverage.yaml` — current README coverage baseline.

---

End of CR-IS-CAT-01F.


## 12. Approval and implementation record

CR-IS-CAT-01F was approved and merged through PR #16 on 2026-12-04 (merge commit `296c3b75aa38c122dd4fbb7f2ca47c4e30d804cf`). The normative requirements in this CR are being implemented separately. The implementation PR supplies schemas, templates, a dry-run-first single-entity generator, structural validation, tests and CI. It does not authorise bulk adoption across the catalogue.
