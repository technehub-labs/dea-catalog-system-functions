# CR-IS-CAT-01G: Information System Function Documentation Pilot

| Field | Value |
|---|---|
| **CR** | CR-IS-CAT-01G |
| **Title** | Information System Function Documentation Pilot |
| **Status** | Implementation complete; closure pending independent review |
| **Type** | Controlled documentation enrichment and evidence validation |
| **Repository** | `technehub-labs/dea-catalog-system-functions` (legacy repository name pending org-admin transfer) |
| **Parent** | CR-IS-CAT-01 |
| **Depends on** | CR-IS-CAT-01E (documentation standard); CR-IS-CAT-01F (scaffold and tooling, merged via PR #17, merge commit `51244d7`) |
| **Enables** | CR-IS-CAT-01H (progressive catalogue adoption); CR-IS-CAT-01I (documentation conformance and reporting) |
| **Author** | Emmanuel A. Otchere |
| **Date** | 2026-12-04 |

## 1. Executive Summary

This change request authorises a controlled pilot of the documentation architecture and tooling established by CR-IS-CAT-01E and CR-IS-CAT-01F. The pilot covers exactly three existing Information System Function entities, selected to exercise distinct documentation needs:

1. Transaction Execution (ISF-03 Transaction Processing)
2. API Request Handling (ISF-05 Integration and Interoperability)
3. Inference Execution (ISF-13 AI and Intelligent Processing)

The pilot must demonstrate that the scaffold supports meaningful, grounded, audience-appropriate information, not merely additional files. It will reconcile existing README content against canonical `function.yaml`, trace claims to evidence, distinguish known facts from assumptions and unresolved questions, derive reusable vendor-neutral requirement candidates only where justified, and document architecture references without duplicating the relationship registry.

The pilot is a content and process validation exercise. It is not a catalogue-wide migration and does not approve the semantic correctness of the three canonical function records.

## 2. Baseline and Repository Evidence

The repository currently contains 644 function entities across 15 functional domains. Each sampled entity has a canonical `function.yaml` and a 19-section `README.md`. The CR-01F scaffold tooling has been merged and its dedicated workflow, together with the existing entity, catalogue, taxonomy and allocation workflows, reported successful runs on the PR head commit.

The following records were inspected on the main branch after PR #17:

| Pilot entity | Canonical ID | Domain | Current baseline observations |
|---|---|---|---|
| Transaction Execution | `dea:information-system-function-transaction-execution` | ISF-03 | Structured authorized-transaction input, executed-transaction output and synchronous transactional execution are recorded. README states output persistence is caller-owned, while the canonical output destination includes the transaction store and audit log. This boundary requires evidence-led reconciliation. |
| API Request Handling | `dea:information-system-function-api-request-handling` | ISF-05 | Definition includes authentication and authorization alongside rate limiting, routing, response shaping and audit. README places identity and access out of scope. The responsibility boundary must be clarified rather than silently resolved. |
| Inference Execution | `dea:information-system-function-inference-execution` | ISF-13 | Canonical inputs identify an inference feature bundle and model reference; output is a prediction with confidence and provenance. Execution is marked synchronous and real-time, while the input definition permits real-time or batch. The supported execution context requires clarification. |

These observations are documentation reconciliation questions, not findings that authorise changing canonical records. The canonical identifiers, versions, lifecycle states, domain classifications, decomposition and relationships remain unchanged unless a separately approved CR authorises a change.

## 3. Objectives

The pilot MUST:

1. Validate the practical usability of the CR-01E 22-section documentation model and its business, architecture/engineering and procurement pathways.
2. Exercise the CR-01F generator in dry-run mode against each selected entity before any files are written.
3. Adopt the scaffold only for the three named entities, preserving all existing files and content.
4. Establish claim-to-source traceability in each evidence register.
5. Identify unsupported, ambiguous, conflicting or context-dependent statements in existing documentation.
6. Separate canonical facts, derived interpretations, illustrative examples, assumptions and open questions.
7. Derive vendor-neutral requirement candidates from supported function semantics and evidence; do not invent requirements to fill a template.
8. Record architecture context, interface and dependency information only where supported by canonical records, authoritative registries or cited sources.
9. Test the discoverability and usefulness of the documentation for business stakeholders, solution/enterprise architects, engineers and procurement practitioners.
10. Produce an evidence-based pilot evaluation and recommendations for CR-01H and CR-01I.

## 4. Scope

### 4.1 Included

- The three named entity directories only.
- Existing README review and mapping to the CR-01E 22-section structure.
- Additive CR-01F scaffold adoption.
- Evidence register population and source provenance.
- Requirements candidate register, where justified.
- Functional specification, acceptance criteria, architecture context, interfaces, dependencies, diagrams, scenarios and usage examples only where applicable and supported.
- Documentation manifest and review history.
- Pilot validation, reviewer feedback, issue log and outcome report.
- Corrections to the new documentation artefacts and scaffold tooling if the pilot exposes defects, provided canonical authority boundaries are preserved.

### 4.2 Excluded

This CR MUST NOT:

- Apply the scaffold to any entity beyond the three named pilot entities.
- Rewrite or alter canonical `function.yaml` records.
- Change canonical IDs, versions, lifecycle status, classification, decomposition, inputs, outputs, business alignment or executing components.
- Add, remove or reinterpret relationship registry records.
- Treat a README assertion, generated template, vendor statement or illustrative scenario as canonical semantics.
- Copy proprietary or non-redistributable source material into the repository.
- Create fabricated evidence, requirements, acceptance thresholds, performance targets, metrics, interface contracts or examples.
- Declare procurement readiness, implementation status or evidence confidence from document presence.
- Initiate CR-01H catalogue-wide adoption.

## 5. Pilot Entity Selection

### 5.1 Transaction Execution

Path: `entities/v1-alpha/domains/transaction-processing/functions/dea-isf-transaction-execution/`

Purpose in pilot: test a transaction-oriented function with state transition, transactional execution, audit and persistence boundaries. The current README and canonical output destination contain a boundary question that should be resolved in explanatory documentation as an explicit open question unless authoritative evidence supports a definitive interpretation.

### 5.2 API Request Handling

Path: `entities/v1-alpha/domains/integration-and-interoperability/functions/dea-isf-api-request-handling/`

Purpose in pilot: test an integration-facing function with protocol/request context, API response, security responsibilities and a component realisation. The definition includes authentication and authorization, while the README excludes identity and access. The pilot must distinguish request-level enforcement/integration behaviour from ownership of identity lifecycle and access policy semantics. It must not decide that boundary by assumption.

### 5.3 Inference Execution

Path: `entities/v1-alpha/domains/ai-and-intelligent-processing/functions/dea-isf-inference-execution/`

Purpose in pilot: test an AI-related function with model reference, input provenance, prediction output, confidence, runtime characteristics and multiple executing components. The real-time/synchronous characteristics and the input's real-time-or-batch wording must be treated as a context question, not harmonised by editorial guesswork.

## 6. Required Work per Entity

### 6.1 Baseline capture

Before editing, record:
- canonical `function.yaml` content and blob SHA;
- current `README.md` content and blob SHA;
- entity directory path;
- relevant domain index entry;
- relevant relationship registry references, without copying or changing their definitions;
- existing references and source locators;
- identified inconsistencies, omissions and unresolved questions.

### 6.2 Scaffold adoption

For each entity:
1. Run `scripts/generate_documentation_scaffold.py --target <entity-path>` without `--apply`.
2. Review the dry-run output and confirm that only expected files would be created and all existing files would be preserved.
3. Apply the generator only after the dry-run is recorded and reviewed.
4. Populate the manifest honestly. Use `not-assessed` or `not-applicable` with a reason where appropriate.
5. Do not add conditional files solely to make the directory structure look complete.
6. Run `scripts/validate_documentation_scaffold.py` and the focused unit tests.

### 6.3 README reconciliation

Map existing content to the CR-01E 22-section standard. Preserve useful entity-specific material and links. Consolidate repetition where appropriate. Identify:
- content already grounded in canonical records;
- claims requiring external or operational evidence;
- content that is illustrative rather than normative;
- contradictions between README and `function.yaml`;
- statements that should be removed, qualified or marked as unresolved;
- missing business and procurement context that can be responsibly documented.

Do not make a canonical record change as part of editorial reconciliation.

### 6.4 Evidence and source management

Every substantive claim introduced or retained as an asserted fact in the new evidence material MUST have a claim identifier and one or more source references, or be explicitly marked as unverified/pending. Record, where available:
- source title and publisher/owner;
- stable URL, document identifier or repository path;
- version/date and retrieval date;
- precise section, page, clause or locator;
- source type and relevance;
- claim supported;
- assessment and limitations;
- licensing or redistribution constraints.

Evidence assessments must use the CR-01F vocabulary. Do not assign confidence unless a documented confidence method and its inputs are present. Vendor sources may substantiate product-specific market or implementation claims, not normative function semantics.

### 6.5 Requirements and acceptance

Requirement candidates MUST:
- be vendor-neutral;
- trace to the canonical function ID and, where possible, evidence claim IDs;
- state a testable obligation without embedding an unsupported numeric threshold;
- identify rationale, verification method and expected evidence;
- separate reusable catalogue requirements from buyer-specific context parameters.

Buyer-specific thresholds, service levels, compliance profiles and supplier responses remain contextual inputs, not universal function properties. If no defensible requirement can be derived, leave the register empty and explain why.

### 6.6 Architecture and relationships

Use canonical inputs, outputs, execution characteristics, business alignment and executing components as the baseline. Consult the relationship registry for governed relationships. Link to authoritative relationship records; do not reproduce or redefine them in per-entity architecture files.

Mark diagrams as normative, evidence-derived or illustrative. Include source references and scope. Do not infer network topology, deployment architecture, API contracts or component internals from a function record alone.

### 6.7 Examples and audience pathways

Provide only examples that clarify the function without introducing unsupported semantics. Each example must be labelled as illustrative or evidence-derived. Demonstrate:
- business purpose and outcome context;
- architecture/engineering invocation, inputs, outputs, boundaries and dependencies;
- procurement-relevant functional requirements and verification questions.

Do not write supplier-specific procurement specifications into the vendor-neutral catalogue.

## 7. Pilot Evaluation

Evaluate each entity against the following dimensions:

| Dimension | Evaluation question |
|---|---|
| Identity integrity | Do all documentation artefacts retain the canonical function ID and version? |
| Authority integrity | Are canonical records and relationship registry authority preserved? |
| README coverage | Are all applicable CR-01E sections addressed or explicitly assessed? |
| Claim traceability | Can a reviewer trace material claims to sources and limitations? |
| Evidence quality | Are source relevance, provenance and assessment transparent? |
| Requirements quality | Are derived requirements testable, vendor-neutral and traceable? |
| Architecture usefulness | Does architecture material clarify context without inventing implementation details? |
| Audience usefulness | Can business, engineering and procurement readers find the information they need? |
| Change safety | Were existing files preserved and all changes scoped to the three pilot entities? |
| Maintainability | Can a contributor update and review the documentation without duplicating authoritative data? |

The pilot report MUST distinguish:
- structural/tooling success;
- documentation completeness for the applicable scope;
- evidence sufficiency;
- semantic questions requiring canonical governance;
- unresolved limitations.

No aggregate readiness score is authorised unless a separate, approved measurement method defines it.

## 8. Exit Criteria

The pilot is complete only when:

1. Exactly three named entities have adopted the scaffold.
2. Dry-run output was reviewed before application for each entity.
3. The generator preserved existing README and canonical record files.
4. All adopted manifests and registers pass structural validation.
5. Each entity README has been reconciled against its canonical record and the CR-01E standard.
6. Material claims have evidence references or explicit pending/unverified status.
7. Requirements and architecture artefacts contain only supported material, with applicability declared.
8. Relationship authority remains with the central relationship registry.
9. Existing catalogue validation workflows pass.
10. Review feedback and unresolved issues are recorded.
11. A pilot evaluation report recommends whether to proceed, revise the standard/tooling, or defer catalogue-wide adoption.

## 9. Deliverables

- Three enriched entity directories, limited to the named pilot.
- Three completed documentation manifests and review histories.
- Three claim-oriented evidence registers.
- Requirements and architecture material only where applicable and supported.
- README reconciliation records and unresolved-question logs.
- Pilot evaluation report with evidence, reviewer feedback, defects and recommendations.
- Any narrowly scoped tooling/schema fixes justified by pilot findings.

## 10. Change Control and Sequencing

1. Approve this CR.
2. Recon the three entities and their relationship-registry references; capture immutable baselines.
3. Execute and review three generator dry runs.
4. Apply the scaffold to the three entities only.
5. Populate and reconcile documentation in reviewable increments.
6. Run scaffold, entity, catalogue, taxonomy and allocation validation.
7. Review the pilot outcomes and close the CR with a recommendation.
8. Prepare CR-01H only after the pilot demonstrates repeatable value and the remaining risks are understood.

Any proposed change to canonical function semantics, identifiers, taxonomy, decomposition or relationships MUST be raised as a separate change request with its own evidence and review.

## 11. Implementation and evaluation status

The pilot implementation was merged through PR #19 at commit \`4c7eead2b1345296aa56b6b20621777d8b398fed\`. The README conformance compatibility correction was merged through PR #20 at commit \`b3f7bed900b286fc2da331986e93f974dbe90b96\`.

The pilot evaluation is recorded in \`reports/CR-IS-CAT-01G-pilot-evaluation-2026-12-04.md\`. The evaluation finds implementation and structural validation successful, with closure conditional on independent review of all three entity documentation sets, recorded review-history entries, manifest updates and disposition of the three semantic reconciliation questions. CR-01G is not marked closed until those conditions are satisfied.

## 12. References

- CR-IS-CAT-01E: Information System Function Catalogue Documentation and Navigation Standard.
- CR-IS-CAT-01F: Information System Function Entity Documentation and Evidence Scaffold.
- CR-IS-CAT-01F implementation: PR #17, merge commit `51244d7`.
- `docs/documentation-scaffold.md`
- `schemas/documentation/`
- `scripts/generate_documentation_scaffold.py`
- `scripts/validate_documentation_scaffold.py`
