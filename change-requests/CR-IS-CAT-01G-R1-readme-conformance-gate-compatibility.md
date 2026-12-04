# CR-IS-CAT-01G-R1: README Conformance Gate Compatibility Correction

| Field | Value |
|---|---|
| **CR** | CR-IS-CAT-01G-R1 |
| **Title** | README Conformance Gate Compatibility Correction |
| **Status** | Proposed, submitted for review in PR #20 |
| **Type** | Validation compatibility and documentation governance |
| **Repository** | \`technehub-labs/dea-catalog-system-functions\` |
| **Parent** | CR-IS-CAT-01E and CR-IS-CAT-01G |
| **Related** | CR-IS-CAT-01B, CR-IS-CAT-01F |
| **Date** | 2026-12-04 |

## 1. Executive Summary

This corrective change aligns the repository's automated README conformance gates with the documentation profiles authorised by CR-IS-CAT-01E. It resolves the CI regression exposed by the three-function pilot in CR-IS-CAT-01G without requiring an immediate rewrite of the remaining catalogue entities.

The current workflows contain duplicated inline checks for the original 19-section README headings. CR-IS-CAT-01E reorganised that technical baseline into a 22-section presentation model. The CR-01G pilot adopted the 22-section model, causing the entity and catalogue workflows to fail after merge. The entity workflow also assumes legacy bullet presentations for Canonical ID and Decomposition Level, while the enriched README presents these values in a table.

## 2. Problem Statement

The implementation of CR-IS-CAT-01E and its 22-section standard did not update both legacy CI validators. Consequently:

- the entity workflow rejects a complete CR-01E 22-section README because it searches for the old 19 exact headings;
- the catalogue workflow repeats the same outdated 19-heading check independently;
- the entity workflow's following identity check expects \`- Canonical ID:\` and \`- Decomposition Level:\` bullets and does not recognise the CR-01E table presentation;
- the validators have diverged through duplicated inline implementations, increasing the risk of further contract drift.

The failures are demonstrable on the merged CR-01G pilot. The dedicated documentation-scaffold workflow, three generator dry-runs, and scaffold tests passed; the entity and catalogue README checks did not complete successfully.

## 3. Objectives

1. Establish one reusable README conformance validator for all catalogue entity READMEs.
2. Recognise the complete CR-IS-CAT-01E 22-section profile as the current enriched standard.
3. Preserve the CR-IS-CAT-01B 19-section profile as a transitional compatibility profile for existing entities not yet migrated.
4. Validate Canonical ID and Decomposition Level against the adjacent canonical \`function.yaml\` record.
5. Accept the established legacy bullet and the CR-01E table presentations for both identity values.
6. Add automated tests for both profiles, incomplete documentation and mismatched or conflicting identity values.
7. Use the same validator from entity and catalogue CI workflows.

## 4. Scope

### 4.1 Included

- Add \`scripts/validate_readme_conformance.py\` as the shared validator.
- Add unit tests for the two profiles and failure cases.
- Replace duplicated README-heading checks and the separate entity README identity check in the relevant workflows with the shared validator.
- Run the conformance tests in the documentation-scaffold workflow.
- Document the distinction between current enriched conformance and legacy compatibility.

### 4.2 Excluded

This CR does not:

- rewrite the 641 non-pilot entity READMEs;
- change any of the three CR-01G pilot README contents;
- modify canonical \`function.yaml\` records, IDs, versions, taxonomy or decomposition;
- alter the relationship registry or relationship semantics;
- alter the CR-01E documentation model or CR-01F scaffold;
- claim evidence corroboration, specification readiness, procurement readiness or implementation conformance;
- initiate the catalogue-wide enrichment planned as a separate governed change.

## 5. Conformance Rules

The shared validator MUST apply the following rules:

| Profile | Required headings | Treatment |
|---|---:|---|
| CR-IS-CAT-01E enriched | All 22 defined CR-01E H2 headings | Current enriched profile |
| CR-IS-CAT-01B legacy | All 19 original CR-01B H2 headings | Transitional compatibility only |

A README passes section validation only when it satisfies one complete profile. A partial mixture that satisfies neither profile MUST fail. Legacy compatibility is not to be reported as current CR-01E conformance.

For every function record, the validator MUST:

1. locate the adjacent README;
2. identify a complete supported heading profile;
3. read the canonical ID and decomposition level from \`function.yaml\`;
4. confirm that the README presents both values using either the established legacy bullets or the CR-01E table rows;
5. fail on missing, conflicting or mismatched identity values.

The validator MUST inspect the whole versioned entity tree, not only the three pilot directories. It MUST report counts by profile and total validation errors.

## 6. Compatibility and Migration

The 19-section profile remains temporarily accepted so this corrective change does not turn the pilot into an implicit catalogue-wide migration. Such entities remain identified as legacy-compatible, not enriched-current.

New or materially revised entity documentation MUST use the CR-IS-CAT-01E 22-section profile. Migration of the remaining catalogue is subject to the separate scope, sequencing and review gates of its own change request.

## 7. Acceptance Criteria

- [ ] A single shared validator implements the two documented heading profiles.
- [ ] All 644 current function records have an adjacent README checked by the validator.
- [ ] All three CR-01G pilot entities are recognised as CR-IS-CAT-01E enriched.
- [ ] Existing non-pilot entities pass only through the legacy-compatible profile where they still use it.
- [ ] Legacy bullet and CR-01E table presentations for Canonical ID and Decomposition Level are validated against \`function.yaml\`.
- [ ] Missing README, incomplete profile, missing ID, missing decomposition level and mismatched/conflicting identity values fail.
- [ ] Unit tests pass.
- [ ] Entity, catalogue, taxonomy, allocation and documentation-scaffold workflows pass on the resulting merge commit.
- [ ] No canonical function record, taxonomy, decomposition or relationship registry record is changed by this CR.

## 8. Implementation and Review

The implementation is confined to the shared validator, its tests, workflow integration, this CR and explanatory documentation. Reviewers should focus on exact heading compatibility, identity parsing, all-entity coverage and preservation of the current authority boundaries.

## 9. Rollback

The change is additive apart from replacing duplicated inline workflow checks. Rollback consists of reverting this CR's validator, test, documentation and workflow changes. It does not require reverting or altering any entity record.

## 10. Relationship to Subsequent Work

CR-IS-CAT-01G-R1 closes the validation compatibility defect exposed by the pilot. It does not itself authorise catalogue-wide enrichment. Once its acceptance criteria are met, CR-IS-CAT-01G can be evaluated against its pilot exit criteria, and the separate rollout proposal can be prepared using measured pilot findings.
