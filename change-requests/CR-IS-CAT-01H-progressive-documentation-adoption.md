# CR-IS-CAT-01H: Progressive Information System Function Documentation Adoption

| Field | Value |
|---|---|
| **CR** | CR-IS-CAT-01H |
| **Title** | Progressive Information System Function Documentation Adoption |
| **Status** | Proposed |
| **Type** | Controlled, cohort-based documentation adoption |
| **Repository** | \`technehub-labs/dea-catalog-system-functions\` |
| **Parent** | CR-IS-CAT-01 |
| **Depends on** | CR-IS-CAT-01E, CR-IS-CAT-01F, CR-IS-CAT-01G and CR-IS-CAT-01G-R1 |
| **Evaluation reference** | \`reports/CR-IS-CAT-01G-pilot-evaluation-2026-12-04.md\` |
| **Date** | 2026-12-04 |

## 1. Executive Summary

CR-IS-CAT-01H proposes a progressive, evidence-led migration of existing Information System Function entity documentation from the CR-01B legacy-compatible README profile to the CR-01E enriched profile, with adoption of the CR-01F evidence and documentation scaffold where it is useful and applicable.

The repository-wide conformance baseline currently reports 644 function records: three enriched pilot entities and 641 legacy-compatible entities, with zero README conformance errors. This is a documentation-profile count, not a measure of entity quality, semantic correctness, evidence sufficiency or implementation readiness.

The migration MUST proceed through bounded cohorts, with explicit entity selection, baseline capture, dry-run, authoring, review and validation. It MUST NOT become a bulk rewrite or an automated assertion that every section or scaffold artefact is applicable to every function.

## 2. Objectives

1. Migrate existing entity documentation to the current CR-01E presentation model in controlled, reviewable increments.
2. Apply the CR-01F scaffold only where the documentation need and applicability justify it.
3. Preserve canonical function records and relationship registry authority.
4. Improve claim provenance, evidence limitations, functional context and audience navigation.
5. Make migration progress visible without conflating documentation state with lifecycle, evidence quality, procurement readiness or implementation status.
6. Use defects and reviewer feedback from each cohort to improve authoring guidance and tooling before increasing throughput.
7. Retain a reproducible rollback path for each adoption cohort.

## 3. Preconditions and Activation Gate

No cohort implementation may begin until all of the following are true:

- CR-01G has completed the independent review and closure conditions recorded in its pilot evaluation report, or the programme owner has explicitly approved a documented exception with rationale.
- The three pilot semantic questions have documented dispositions or named owners and follow-up actions. Unresolved questions may remain open; they must not be hidden.
- CR-01G-R1 is merged and the shared README conformance validator is active in entity and catalogue CI.
- Entity, catalogue, taxonomy, allocation and documentation-scaffold workflows pass on the selected base commit.
- The cohort selection register identifies each proposed entity, its canonical ID, domain, decomposition level, selection rationale and known risks.

Approval of this CR alone does not satisfy the activation gate.

## 4. Scope

### 4.1 Included

- Existing function entity README migration from the legacy-compatible 19-section profile to the CR-01E 22-section profile.
- CR-01F scaffold adoption for selected entities, with applicability declared honestly.
- Evidence registers for material claims introduced or retained as asserted facts.
- Requirements, architecture, examples and governance artefacts only where applicable and supported.
- Domain index and navigation updates when required to expose the new documentation consistently.
- Cohort selection, baseline snapshots, review records, validation reports and migration status reporting.
- Narrowly scoped improvements to templates, schemas, generator, validator and authoring guidance based on observed cohort defects.

### 4.2 Excluded

This CR does not authorise:

- bulk rewriting or generator application to all 641 legacy-compatible entities;
- automatic creation of conditional files or content to make every scaffold appear complete;
- canonical function record, identifier, version, lifecycle, taxonomy, decomposition, input/output or component changes;
- additions, removals or reinterpretations of relationship registry records;
- fabricated sources, claims, requirements, acceptance thresholds, metrics, interface contracts or architecture;
- supplier-specific specifications or procurement-readiness declarations;
- aggregate readiness scoring without a separately approved measurement method;
- changes to other catalogues or repositories.

Any proposed canonical semantic change requires a separate CR and its own evidence and approval.

## 5. Adoption Principles

### 5.1 Canonical authority

\`function.yaml\` remains authoritative for canonical identity, definition, classification, decomposition and lifecycle. The relationship registry remains authoritative for governed relationships. README and scaffold artefacts explain and reference those authorities; they do not replace them.

### 5.2 Evidence before assertion

Material claims must be traceable to a source or explicitly identified as pending, unverified, disputed or illustrative. A canonical record is authoritative evidence of what the catalogue currently declares; it is not independent proof that a real implementation behaves accordingly.

### 5.3 Applicability, not template completion

The manifest must distinguish \`applicable\`, \`not-applicable\` and \`not-assessed\`. Group state must reflect actual work. Conditional specifications, acceptance criteria, diagrams and interface details must not be created merely to fill a folder.

### 5.4 Separate dimensions

Documentation completeness, evidence assessment, specification maturity, procurement suitability, implementation state and entity lifecycle remain separate dimensions. No dimension may be inferred from another.

### 5.5 Preserve existing knowledge

Existing README content and links must be mapped and reconciled, not discarded wholesale. Contradictions are recorded and escalated; they are not silently harmonised.

## 6. Cohort Model

### Stage 0: Pilot closure

Complete the CR-01G independent reviews, review-history entries, manifest updates and semantic-question dispositions. Re-run all required validation workflows.

### Stage 1: First adoption cohort

Select a bounded cohort of **up to 12 entities across at least three functional domains**, with no more than four entities from one domain. The exact entities are selected only after repository reconnaissance and approval of a cohort register.

Selection criteria:

- canonical record and adjacent README are present and parseable;
- function identity and decomposition are stable for the duration of the cohort;
- business or architecture value makes enriched documentation useful;
- sufficient authoritative material exists to document at least the canonical function contract without inventing implementation detail;
- no unresolved canonical dispute makes editorial migration unsafe;
- the entity exercises a useful documentation pattern not already covered by the three pilot entities.

The first cohort should deliberately include more than one decomposition level and more than one functional domain. Do not select entities solely because their current README is short or easy to rewrite.

### Stage 2: Evaluation and adjustment

Evaluate the first cohort against the criteria in section 9. Fix documentation standards, schemas, tooling or workflow defects before authorising another cohort. Record cases where the scaffold is not applicable or where evidence is insufficient.

### Stage 3: Subsequent cohorts

Continue in bounded PRs with a cohort register, review assignments and validation evidence. Cohort size may increase only after two consecutive cohorts pass their exit gates without material regression. A larger cohort is not an entitlement and remains subject to review capacity and evidence availability.

### Stage 4: Migration completion and steady state

When all eligible entities have been assessed, publish a migration report that distinguishes enriched, legacy-compatible, not-assessed and explicitly deferred entities. Migration completion does not require forcing inapplicable artefacts or resolving every domain-level semantic issue.

## 7. Required Workflow per Entity

1. **Reconnaissance:** inspect canonical \`function.yaml\`, README, domain index, relevant relationship registry references, source locators and existing artefacts.
2. **Baseline capture:** record file paths and blob SHAs for canonical records and existing README; record any relevant registry entry identifiers.
3. **Selection confirmation:** record the entity in the approved cohort register with rationale and known risks.
4. **Dry-run:** run the scaffold generator without \`--apply\`; inspect the proposed files and confirm existing files will be preserved.
5. **README migration:** map the legacy content to all 22 CR-01E sections; mark genuinely inapplicable content with an explanation rather than inventing detail.
6. **Evidence:** register material claims, sources, locators, assessment and limitations. Use pending/unverified status when evidence is absent.
7. **Supporting artefacts:** populate only applicable and substantiated evidence, specification, architecture, examples and governance files.
8. **Review:** require an authoring review and an independent domain/technical review appropriate to the claims. Record outcomes in review history and update the manifest.
9. **Validation:** run scaffold validator, README conformance validator, unit tests and all entity, catalogue, taxonomy and allocation workflows.
10. **Merge and report:** merge only after required checks and review approval; update the cohort report from actual merged results.

The generator remains explicit-target and dry-run-first. Do not add an automatic loop over all entities or silently apply the scaffold catalogue-wide.

## 8. Cohort Change Control

- One cohort must have a named register and a defined list of canonical entity IDs.
- Keep each cohort implementation PR reviewable. The initial cohort must not be split in a way that hides cross-entity consistency issues.
- Any canonical semantic correction is a separate CR, not a side effect of documentation migration.
- If a selected entity exposes material ambiguity, pause that entity and record the issue; do not block unrelated cohort entities unless the issue reveals a systemic standard defect.
- A failed validator or material review finding blocks the affected entity from being reported as migrated.
- Rollback is by reverting the cohort PR or the affected entity change, without altering canonical records.

## 9. Exit Criteria

A cohort passes only when:

1. Every selected entity has a complete CR-01E 22-section README or an explicitly approved exception with a documented reason.
2. Canonical ID and decomposition declarations match the adjacent \`function.yaml\`.
3. Existing canonical records and relationship registry authority are unchanged.
4. Scaffold files are present only where required and applicable.
5. Material claims have traceable sources or explicit non-verified status and limitations.
6. Requirements and acceptance material is vendor-neutral, testable and supported, or its absence is explained.
7. Architecture material does not invent topology, deployment or interface contracts.
8. Examples are clearly labelled normative only where authorised; otherwise illustrative.
9. Review history and manifest reflect actual review outcomes.
10. README, scaffold, entity, catalogue, taxonomy and allocation validation passes.
11. A cohort report records completed, deferred and blocked entities, reasons and follow-up actions.

A cohort may be structurally complete while retaining evidence limitations or open semantic questions. Those limitations must remain visible.

## 10. Reporting and Measures

Report counts and lists for:

- total function records in scope;
- enriched CR-01E READMEs;
- legacy-compatible CR-01B READMEs;
- not-assessed and deferred entities, with reasons;
- scaffold adoption by group and applicability;
- entities awaiting review, disputed or blocked;
- validation errors and remediation status;
- semantic change requests raised separately.

Do not publish a single readiness percentage or quality score. A simple profile count may be shown as migration progress, provided its meaning and denominator are explicit.

The existing \`reports/documentation-coverage.yaml\` is a legacy coverage artefact and must not be silently reinterpreted as a CR-01E enrichment report. Any replacement or extension must preserve its provenance and clearly identify the measurement definition.

## 11. Risks and Controls

| Risk | Control |
|---|---|
| Template-driven invention | Require claim provenance and applicability reasons; permit empty or not-assessed artefacts |
| Canonical drift during editorial work | Validate identity/decomposition; review canonical files and relationship registry diffs |
| Large, low-quality PRs | Bounded cohorts, explicit entity lists and independent review |
| Evidence confused with implementation proof | Distinguish canonical declaration from independent implementation evidence |
| Legacy documentation discarded | Baseline capture and content mapping before editing |
| Unresolved semantics silently normalised | Record open questions and raise separate canonical CRs |
| Misleading maturity reporting | Separate profile, evidence, review, procurement and implementation dimensions |

## 12. Deliverables

- Approved cohort register for each adoption wave.
- Per-entity baseline and reconciliation records.
- Enriched README and applicable CR-01F scaffold artefacts.
- Review-history entries and updated manifests.
- Cohort validation and evaluation report.
- Separate canonical CRs for any justified semantic corrections.
- Updated migration reporting with explicit profile definitions and exclusions.

## 13. Approval and Sequencing

1. Approve CR-IS-CAT-01H as the progressive adoption policy.
2. Complete CR-01G closure conditions.
3. Recon and propose the first cohort register of up to 12 entities across at least three domains.
4. Obtain approval of the exact cohort before editing entity documentation.
5. Implement and evaluate the first cohort.
6. Adjust the standard/tooling if needed.
7. Authorise subsequent cohorts only after the first cohort's evaluation and review.

**This CR is a proposal for controlled adoption. It does not authorise immediate execution of Stage 1 or any bulk migration.**
