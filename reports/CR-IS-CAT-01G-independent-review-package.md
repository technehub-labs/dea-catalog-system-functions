# CR-IS-CAT-01G Independent Review Package

**Review status:** Prepared; reviewer not yet nominated  
**Independent reviewer:** Unassigned  
**Review date:** Not started  
**Scope:** Three-entity Information System Function documentation pilot  
**Baseline:** Main branch at the review-package preparation commit; confirm the exact PR base and entity file revisions before review.

## 1. Purpose and decision requested

This package enables an independent reviewer to assess the documentation delivered under CR-IS-CAT-01G and recommend whether its outstanding closure conditions have been met.

The reviewer is asked to:

1. Assess the accuracy and usefulness of each entity README and its supporting documentation against the adjacent canonical `function.yaml`.
2. Check that claim-oriented evidence is traceable, relevant and appropriately limited.
3. Confirm that the central relationship registry remains authoritative and has not been duplicated or redefined by entity documentation.
4. Assess whether architecture, requirements and examples distinguish declared facts from interpretation and illustration.
5. Review the three semantic reconciliation questions in Section 5 and record a reasoned disposition or an explicit owner/action for each.
6. Identify corrections required before CR-IS-CAT-01G can close.

This is a documentation and catalogue-semantics review. It is not an attestation that any deployed system, supplier product, runtime, interface or operational outcome conforms to the catalogue.

## 2. Independence and reviewer suitability

The reviewer should be a domain owner or senior enterprise/information-systems architect with relevant ISF semantics and catalogue governance experience, and should not have authored the pilot documentation or its implementation.

Before starting, the reviewer should record:

- Name and organisational role.
- Relevant domain expertise.
- Whether they authored or materially edited any pilot artefact.
- Any other relationship that could impair independent judgement.
- A declaration that the review is independent, or a statement of limitations if it is not.

If the nominated reviewer cannot meet the independence requirement, nominate another reviewer or record the review as advisory rather than independent. Do not change repository review status on the basis of an advisory or self-review.

## 3. Review boundaries and authority

Apply the following authority order:

1. The entity's canonical `function.yaml` is authoritative for function identity and declared semantics.
2. `relationships/v1-alpha/relationships.yaml` is authoritative for governed relationship records.
3. Entity README and supporting documentation explain and contextualise the canonical record; they do not override it.
4. Evidence registers identify the claims being supported and the limits of each source.
5. Illustrative examples are non-normative unless explicitly supported by authoritative evidence.

Do not infer implementation, deployment, performance, security certification, procurement readiness or operational effectiveness from catalogue documentation or structural CI success.

Any proposed change to canonical function semantics, identifiers, classification, decomposition, inputs, outputs or relationships must be raised through a separate change request. The reviewer may recommend such a CR but must not resolve the issue by silently editing explanatory prose.

## 4. Pilot scope and review files

Review exactly these three entities:

| Entity | Canonical ID | Entity directory |
|---|---|---|
| Transaction Execution | `dea:information-system-function-transaction-execution` | `entities/v1-alpha/domains/transaction-processing/functions/dea-isf-transaction-execution/` |
| API Request Handling | `dea:information-system-function-api-request-handling` | `entities/v1-alpha/domains/integration-and-interoperability/functions/dea-isf-api-request-handling/` |
| Inference Execution | `dea:information-system-function-inference-execution` | `entities/v1-alpha/domains/ai-and-intelligent-processing/functions/dea-isf-inference-execution/` |

For each entity, review the following where present:

- `function.yaml` (canonical baseline)
- `README.md` (22-section documentation profile)
- `evidence/README.md` and `evidence/evidence-register.yaml`
- `specification/README.md` and `specification/requirements.yaml`
- `architecture/README.md`, `architecture/context.md`, `architecture/interfaces.yaml`, `architecture/dependencies.yaml`, and diagrams
- `examples/README.md`, `examples/business-scenarios.md`, and `examples/usage-examples.md`
- `governance/README.md`, `governance/documentation-manifest.yaml`, and `governance/review-history.yaml`

Conditional files may be absent where the pilot had no authoritative basis to create them. Do not treat their absence as a defect without first assessing applicability and the documented rationale.

Also inspect:

- `relationships/v1-alpha/relationships.yaml` for any relationship references made by the entity documentation.
- `reports/CR-IS-CAT-01G-pilot-evaluation-2026-12-04.md`.
- `change-requests/CR-IS-CAT-01G-information-system-function-documentation-pilot.md`.
- The CR-01E standard and CR-01F scaffold/schema requirements as needed to assess conformance.

Record the exact commit SHA reviewed. If files change during review, identify the reviewed revision and request re-review of material changes.

## 5. Semantic reconciliation questions

These are deliberately open. The reviewer must not assume an answer from the current README wording.

### 5.1 Transaction Execution: output persistence boundary

**Observed tension:** The canonical output destination identifies the transaction store and audit log, while existing README wording describes output persistence as caller-owned.

Review questions:

- Do these statements describe distinct responsibilities, such as producing/publishing an execution result versus the consuming caller's subsequent persistence?
- Does the canonical record explicitly assign persistence responsibility, or merely identify destinations?
- Is there authoritative source material that resolves the distinction?
- If the record and README genuinely conflict, what separate canonical change request is required?

**Required disposition:** Explain the interpretation and cite evidence, or retain the question as unresolved with a named owner and next action. Do not infer a responsibility boundary.

### 5.2 API Request Handling: request security versus identity/access ownership

**Observed tension:** The canonical definition includes authentication and authorization; README wording excludes identity and access.

Review questions:

- Does the function perform request-level authentication/authorization enforcement or integration with external identity/policy services?
- Which identity lifecycle, credential management and access-policy ownership concerns belong elsewhere?
- Does the README exclusion refer to ownership of identity/access capabilities, rather than excluding request-level security behaviour?
- Is this boundary supported by canonical records or authoritative evidence?

**Required disposition:** State the supported boundary with evidence, or retain the ambiguity with an owner/action. Do not remove authentication or authorization from the declared function semantics by editorial inference.

### 5.3 Inference Execution: batch input versus synchronous real-time execution

**Observed tension:** The input description permits real-time or batch input, while execution characteristics identify synchronous, real-time execution.

Review questions:

- Does batch describe the packaging, origin or preparation of the input while the inference invocation itself remains synchronous?
- Does the canonical record intend to describe more than one execution mode?
- Is the distinction supported by an authoritative source?
- If the canonical characteristics are incomplete or inconsistent, should a separate CR clarify them?

**Required disposition:** Explain the interpretation with evidence, or retain the question with an owner/action. Do not silently narrow the canonical input contract.

## 6. Review checklist

For each entity, record Pass, Finding, Not applicable or Not assessed for each item, with a concise rationale.

### Identity and authority

- [ ] README identity and decomposition agree with adjacent canonical `function.yaml`.
- [ ] Canonical IDs, versions, lifecycle state, taxonomy and decomposition are not contradicted by explanatory material.
- [ ] No documentation is treated as authority over canonical records.
- [ ] Relationship references point to the central registry; no local copy redefines relationship semantics.

### README and audience pathways

- [ ] All applicable CR-01E sections are addressed, or their non-applicability is explained.
- [ ] Business purpose and outcomes are clear without asserting unsupported outcomes.
- [ ] Architecture/engineering information is useful and distinguishes declared facts from interpretation.
- [ ] Procurement content provides neutral questions and context, not unsupported universal thresholds or supplier-specific claims.
- [ ] Existing useful content has been preserved or its disposition explained.

### Evidence and requirements

- [ ] Material claims have traceable sources or are explicitly pending/unverified.
- [ ] Source relevance, provenance, version/date and limitations are clear enough for reproduction.
- [ ] Canonical catalogue sources are not represented as independent proof of runtime behaviour or implementation.
- [ ] Vendor material, if any, is not used to define normative function semantics.
- [ ] Confidence is not asserted without a documented method and inputs.
- [ ] Empty requirements registers are explained and are not misrepresented as proof that no requirements exist.
- [ ] Requirements, where present, are vendor-neutral, testable and supported.

### Architecture and examples

- [ ] Inputs, outputs, characteristics and declared component references are represented accurately.
- [ ] Interfaces and dependencies are not inferred beyond available authority.
- [ ] Architecture references are qualified as catalogue-declaration-level where that is the actual basis.
- [ ] Diagrams identify whether they are normative, evidence-derived or illustrative.
- [ ] Examples are clearly non-normative unless supported by authoritative evidence.

### Governance and maintainability

- [ ] Manifest states and applicability accurately reflect the actual documentation.
- [ ] Review history is not pre-populated or backdated.
- [ ] Conditional artefacts are present only where applicable and supported.
- [ ] The documentation can be maintained without duplicating canonical or registry authority.
- [ ] No implementation or procurement readiness claim is inferred from document completeness or CI success.

## 7. Evidence provenance improvement

The pilot evaluation notes that evidence source URLs currently use moving `blob/main` references. As a reproducibility improvement, assess whether each repository-hosted source can be pinned to an immutable commit permalink.

For each affected source, record:

- Evidence item ID and claim IDs.
- Current source URI.
- Verified repository and file path.
- Exact commit SHA containing the cited content.
- Immutable permalink and whether the cited content is unchanged.
- Any limitation or reason the source cannot be pinned.

Do not guess commit SHAs or replace a source URI with an unverified permalink. Do not change the substantive evidence assessment merely because a URL is pinned. Pinning improves source reproducibility; it does not create independent corroboration of runtime or implementation claims. This improvement may be handled as a narrowly scoped follow-up if it cannot be verified during this review.

## 8. Findings and disposition record

Create one record per finding using this template:

| Field | Reviewer entry |
|---|---|
| Finding ID | Unique review identifier |
| Entity / file / section | Exact location |
| Review dimension | Identity, authority, README, evidence, requirements, architecture, examples or governance |
| Severity | Critical, major, minor or observation, with rationale |
| Finding | Factual description of the issue |
| Evidence | Source, canonical field, file path and/or exact locator |
| Required action | Correction, clarification, separate CR, owner assignment or no action |
| Disposition | Accepted, rejected with rationale, deferred with owner/date, or resolved |
| Verification | How and by whom the correction will be checked |

For each semantic question in Section 5, record one of:

- **Clarified:** interpretation is supported by authoritative evidence, with source and locator.
- **Open with owner:** ambiguity remains, with named accountable owner, next action and target date.
- **Escalated:** a separate canonical change request is required; record its identifier when created.
- **No change justified:** explain why the canonical record and current documentation are consistent, with evidence.

Do not record a question as resolved solely because the reviewer prefers one interpretation.

## 9. Review outcome

The reviewer should provide an overall recommendation:

- **Accept for CR-01G closure:** no material review findings remain; all three semantic questions have evidence-backed dispositions or explicit accountable owners/actions; required corrections and validation are complete.
- **Accept with conditions:** only bounded, non-blocking actions remain, each with an owner and due date; the CR owner must decide whether the CR's exit criteria permit closure.
- **Changes required:** material corrections, canonical governance or additional evidence are required before closure.
- **Unable to conclude:** insufficient evidence, expertise or independence prevents a defensible conclusion.

These are review recommendations, not new manifest enum values. Repository manifest and review-history values must continue to use their schemas and reflect the actual review event and outcome.

## 10. Recording the review

After the review is actually completed:

1. Preserve the reviewer identity, role, independence declaration, date and exact reviewed commit.
2. Record findings and dispositions in the relevant entity review histories.
3. Update each manifest only to the state supported by the review and the applicable schema.
4. Keep unresolved semantic questions visible with owners and actions.
5. Make any required documentation corrections in a separate, reviewable change.
6. Run the relevant documentation-scaffold and repository validation workflows; report actual workflow run results.
7. Update the CR-01G evaluation and closure status only after the exit criteria are met.

No review-history entry, reviewer identity, review date or reviewed status is to be added merely because this package has been prepared.

## 11. Current state

- Independent reviewer: **Unassigned**
- Review: **Not started**
- Semantic questions: **Open**
- Evidence URI pinning: **Recommended follow-up; verification pending**
- CR-01G: **Implementation complete; closure pending independent review**
- CR-01H: **Proposed; Stage 1 not authorised**

Preparation of this package does not constitute independent review, semantic approval, CR-01G closure or approval to begin CR-01H adoption.
