# CR-IS-CAT-01E: Information System Function Catalogue Documentation and Navigation Standard

| Field | Value |
|---|---|
| **CR** | CR-IS-CAT-01E |
| **Title** | Information System Function Catalogue Documentation and Navigation Standard |
| **Status** | Approved and merged (PR #15, merge commit `95098897d1317e57618e38c1c0e5520e326f1be6`, 2026-12-04) |
| **Type** | Documentation architecture, information architecture and catalogue usability |
| **Repository** | `technehub-labs/dea-catalog-information-system-functions` (legacy URL: `technehub-labs/dea-catalog-system-functions` until org-admin transfer) |
| **Parent** | CR-IS-CAT-01 |
| **Depends on** | CR-IS-CAT-01, 01A, 01B, 01C and 01D; current catalogue population and relationship registry |
| **Enables** | CR-IS-CAT-01F (entity documentation and evidence scaffold); 01G (documentation pilot); 01H (catalogue-wide enrichment); 01I (conformance and procurement readiness) |
| **Canonical entity** | `dea:InformationSystemFunction` (class alias `ISF`; OpenDEAM-local allocation ID `dea:entity-information-system-function`) |
| **Author** | Emmanuel A. Otchere |
| **Date** | 2026-12-04 |

## 1. Executive Summary

This CR establishes a coherent documentation and navigation architecture for the Information System Function (ISF) catalogue. The catalogue currently contains 644 function records across 15 functional domains. Each function has a machine-readable `function.yaml` record and a human-readable README, but the repository-level entry point and documentation model do not yet provide a sufficiently clear route from business intent to architectural detail, technical specification, evidence and procurement use.

The catalogue MUST serve three complementary audiences:

1. **Business and operating-model stakeholders** who need to understand the business purpose, outcome, scope and context of a function.
2. **Enterprise, solution and software architects and engineering teams** who need its semantic boundary, behaviour, inputs, outputs, dependencies, relationships and execution characteristics.
3. **Procurement, sourcing and assurance stakeholders** who need vendor-neutral requirements, supplier-response structure, evidence expectations and verifiable acceptance criteria.

The catalogue is a governed reference asset, not a product directory and not a supplier implementation catalogue. It describes reusable information-system behaviour independently of vendor, product, deployment and technology choices.

This CR establishes the documentation contract, navigation model, identity and version presentation rules, evidence principles, procurement-documentation boundary, governance dimensions and subsequent implementation sequence. It does not rewrite all 644 entity READMEs or alter canonical function records.

## 2. Problem Statement

The current repository has a mature population and established validation controls, but several usability and governance gaps remain:

- The root README still describes the repository as a scaffold and planned population, which conflicts with the populated catalogue.
- The root entry point does not adequately guide business, architecture, engineering and procurement users to the information they need.
- The versioned entity tree has an entry README, but there is no consistent version-independent navigation layer or catalogue-version registry.
- Functional-domain indexes are machine-oriented and are not accompanied by domain-level explanatory guides.
- The 19-section entity README standard is a strong technical baseline, but it does not consistently foreground business outcomes, procurement use, supplier-neutral requirements or acceptance evidence.
- A function's definition, its supporting evidence, a derived specification, an example implementation and a supplier response can be confused unless their authority is explicit.
- Documentation completeness, evidence confidence, specification readiness, lifecycle status and implementation status are not independent dimensions in the current human-facing model.
- Existing identity and version references in the root README and metamodel pointer need an explicit explanatory treatment rather than ad hoc edits.

## 3. Objectives

The documentation architecture MUST:

1. Make the catalogue understandable and navigable without requiring users to inspect YAML first.
2. Explain each function in business, architecture/engineering and procurement contexts.
3. Preserve the machine-readable function record as the canonical catalogue statement.
4. Make grounding evidence, provenance, corroboration, limitations and confidence traceable.
5. Provide a predictable per-function directory structure for evidence, specifications, architecture material, examples and governance artefacts.
6. Support vendor-neutral RFQ/RFP requirement derivation without embedding buyer-specific thresholds or supplier claims in canonical function definitions.
7. Provide stable navigation across catalogue versions and functional domains.
8. Preserve canonical identifiers and the authority of the metamodel, taxonomy, decomposition model and relationship registry.
9. Distinguish lifecycle, documentation maturity, evidence status, specification readiness and implementation status.
10. Enable deterministic validation and meaningful documentation coverage reporting.

## 4. Non-Objectives and Authority Boundaries

This CR MUST NOT:

- Redefine `dea:InformationSystemFunction` or any other metamodel entity.
- Create new relationship semantics or duplicate the authoritative relationship registry.
- Change function identifiers, decomposition levels, taxonomy assignments or the 644-record population.
- Convert vendors, products, platforms, applications or deployment instances into canonical functions.
- Treat vendor product documentation as normative function semantics.
- Treat a README, diagram, evidence item or generated report as a replacement for `function.yaml`.
- Treat procurement requirements or supplier responses as canonical function definitions.
- Set universal performance thresholds where the correct values depend on buyer context, workload, risk or operating environment.
- Assert that a function is implemented, available or production-ready merely because it is documented.
- Perform the pending repository rename or manually edit generated metamodel-pointer allocations.

Authority is separated as follows:

| Information | Authority |
|---|---|
| Entity type, semantic definition and authorized relationships | Normative metamodel and applicable OpenDEAM allocation |
| Function identity, definition, classification, decomposition and lifecycle record | Function catalogue `function.yaml` |
| Functional-domain classification | Catalogue taxonomy and domain indexes |
| Cross-catalogue relationship endpoints and provenance | `relationships/v1-alpha/relationships.yaml` |
| Supporting sources and evidence assessment | Per-function evidence register, with source artefacts |
| Human-readable explanation and navigation | README files and catalogue documentation |
| Procurement-specific requirement values and supplier responses | Buyer-owned procurement package, not the canonical catalogue |
| Conformance results | Deterministically generated reports and CI |

## 5. Audience and Information Pathways

The repository MUST provide three explicit discovery pathways.

### 5.1 Business-led pathway

Business need or outcome → functional domain → relevant function → purpose and expected outcome → business capability/process alignment → scope and exclusions → evidence and related functions.

Business-facing documentation MUST explain what the function enables or accomplishes without implying that the function is itself a business capability, process or service.

### 5.2 Architecture and engineering pathway

Architecture concern → functional domain → function → semantic boundary → behaviour and triggers → inputs and outputs → dependencies and relationships → interfaces and execution characteristics → security and non-functional considerations → verification.

Architecture diagrams MUST be derived from canonical records and registered relationships or clearly labelled as explanatory illustrations.

### 5.3 Procurement and assurance pathway

Requirement or sourcing objective → relevant function → vendor-neutral functional requirement → buyer-specific parameterisation → supplier response → evidence requested → verification method → acceptance decision.

The catalogue provides reusable requirement baselines and evidence prompts. It does not prescribe a supplier, product, commercial term or buyer-specific threshold.

## 6. Documentation Architecture

The documentation model has five related but distinct layers:

1. **Canonical record:** machine-readable function identity and semantic content in `function.yaml`.
2. **Entity explanation:** human-readable README that explains the function and links to relevant supporting artefacts.
3. **Grounding evidence:** sources and an evidence register that support claims made by the canonical record or documentation.
4. **Derived specification:** requirements, interfaces, scenarios and acceptance material derived from the function for a stated context.
5. **External realisation:** supplier, product, deployment or implementation material, kept separate from canonical function semantics.

A supporting artefact MUST declare what it describes, its relationship to the function, its owner or source, its version or date where available, and whether it is normative, informative, illustrative or buyer-specific.

## 7. Entity README Standard

The existing 19-section standard from CR-IS-CAT-01B remains the baseline and MUST be mapped into the following 22-section presentation model. This is an enrichment and reorganisation, not a deletion of existing technical requirements.

1. **Identity and Classification** — canonical ID, name, aliases, domain, decomposition level, version and lifecycle.
2. **Executive Introduction** — concise plain-language explanation of the function.
3. **Business Purpose and Value** — business problem, purpose and value contribution.
4. **Business Outcomes and Use Context** — outcomes, scenarios, stakeholders and operating context.
5. **Functional Definition** — precise, implementation-neutral definition.
6. **Functional Responsibilities** — responsibilities and expected result.
7. **Functional Scope and Boundaries** — inclusions, exclusions and adjacent concepts.
8. **Behavioural Specification** — triggers, preconditions, postconditions, rules, states and exceptions.
9. **Functional Inputs** — input definitions, sources, constraints and validation.
10. **Functional Outputs** — output definitions, consumers, conditions and quality expectations.
11. **Data and Event Interactions** — consumed and produced data and events.
12. **Functional Composition and Dependencies** — parent/child structure, dependencies and orchestration boundaries.
13. **Interfaces and Integration Considerations** — relevant interfaces and interaction contracts, where known.
14. **Execution Characteristics** — execution mode, transactionality, idempotency, retries, recovery and concurrency.
15. **Business Capability and Process Alignment** — governed references to capabilities and processes.
16. **System and Component Realisation** — executing component references, without conflating function and component.
17. **Non-Functional Requirements** — quality attributes and contextual expectations.
18. **Security, Privacy and Governance** — relevant controls, data sensitivity, audit and governance constraints.
19. **Operational Measurement and Observability** — registered metric references, observability needs and measurement distinctions.
20. **Procurement and RFQ Specification** — reusable vendor-neutral requirement prompts and buyer-specific parameterisation guidance.
21. **Verification and Acceptance Criteria** — testable verification approaches and acceptance evidence.
22. **Evidence, References and Change History** — source register summary, limitations, review and change traceability.

### 7.1 Applicability and completeness

- A section that does not apply MUST say why it is not applicable.
- A section that cannot yet be completed MUST state what evidence or decision is missing.
- A section MUST NOT be populated with invented content merely to achieve apparent completeness.
- The README MUST identify the canonical `function.yaml` record and link to its evidence and supporting specifications.
- The README is a human-readable view; conflicting values MUST be resolved in favour of the authoritative record or authority identified in Section 4.

### 7.2 Procurement content boundary

The procurement section MAY identify functional requirement candidates, requirement attributes, verification methods and evidence expected from a supplier. It MUST distinguish:
- catalogue-level vendor-neutral requirement baseline;
- buyer-specific requirement values, priorities, constraints and thresholds;
- supplier claims, proposed solutions and evidence;
- evaluation and acceptance outcomes.

Buyer-specific requirements and supplier responses MUST NOT be written into the canonical `function.yaml` record unless they are genuinely reusable semantic facts and are admitted through the catalogue governance process.

## 8. Per-Function Directory Scaffold

The target structure for a function entity is:

```text
<function-id>/
  README.md
  function.yaml
  evidence/
    README.md
    evidence-register.yaml
    sources/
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
  examples/
    README.md
    business-scenarios.md
    usage-examples.md
  governance/
    README.md
    lifecycle.md
    change-history.md
```

The following artefacts are mandatory in the target standard:

- `README.md`
- `function.yaml`
- `evidence/README.md`
- `evidence/evidence-register.yaml`
- `specification/README.md`
- `specification/requirements.yaml`

A mandatory register or README MAY state that no qualifying material has yet been assessed, provided the state and rationale are explicit. It MUST NOT fabricate evidence or requirements.

Conditional artefacts include source files, a detailed functional specification, acceptance criteria, interface/dependency definitions, diagrams, business scenarios, usage examples and lifecycle narrative. Their applicability MUST be recorded in the relevant directory README or manifest. CR-IS-CAT-01F will define the exact scaffold files, schemas and migration-safe adoption method.

## 9. Evidence and Grounding Requirements

Each function MUST have an evidence register. The register is a traceability mechanism, not a list of unqualified URLs.

Each evidence entry SHOULD include:

- Stable evidence identifier.
- Source title and source organisation.
- Source type (standard, public documentation, product documentation, research, operational record, interview or other declared type).
- Source URL or repository/file location.
- Publication date and source version, where available.
- Retrieval or review date.
- Exact claim, definition or field supported.
- Evidence location (section, page, heading, record or excerpt reference).
- Corroborating sources, where required.
- Assessment status and confidence.
- Limitations, ambiguity and known bias.
- Relationship to the canonical function record.
- Reviewer or assessment provenance, where available.

Evidence assessment MUST distinguish at least:
- **Corroborated:** multiple independent sources support the stated claim.
- **Supported:** a credible source supports the claim, but independent corroboration is limited.
- **Indicative:** useful context, not sufficient to establish a normative claim.
- **Disputed:** credible evidence conflicts or the claim is materially ambiguous.
- **Pending:** evidence has not yet been assessed.
- **Not applicable:** evidence is not required for the stated claim, with rationale.

Vendor materials MAY corroborate that a function is present in a product or module. They MUST NOT make the vendor's product terminology, packaging or implementation the canonical function definition. The catalogue MUST preserve vendor neutrality and evidence-before-assertion.

## 10. Requirements and Acceptance Model

Where requirements are documented, each requirement SHOULD include:

- Stable requirement ID scoped to the function and specification version.
- Requirement statement using precise, testable language.
- Requirement class (functional, interface, data, security, performance, resilience, operational or other defined class).
- Priority or criticality, where assigned by the relevant owner.
- Rationale and source function.
- Preconditions and applicable context.
- Verification method.
- Acceptance criteria or reference to an acceptance test.
- Evidence expected from a supplier or implementation team.
- Status and change history.

A requirement MUST be traceable to its source function and evidence or rationale. A requirement MUST NOT be labelled procurement-ready if its verification method and acceptance basis are absent.

Numerical performance, availability, capacity and service-level thresholds MUST be parameterised for the buyer's workload and context. The catalogue MUST NOT imply universal thresholds.

## 11. Version and Navigation Model

### 11.1 Version-independent entry point

The `entities/README.md` file MUST explain the catalogue's version model and link to every supported version. Users MUST NOT need to know a version folder name before they can begin discovery.

### 11.2 Catalogue version registry

A version-independent `entities/catalog-index.yaml` MUST register each catalogue version and identify at minimum:
- version identifier and lifecycle status;
- effective date and governing CR;
- version-level README and index paths;
- schema version;
- metamodel/OpenDEAM allocation reference and version;
- domain coverage and entity count;
- predecessor or supersession relationship, where applicable.

The registry MUST NOT duplicate all function records or replace the version-specific `index.yaml`.

### 11.3 Version-level and domain-level navigation

Each version MUST have a README explaining its status, scope, schema and navigation. Each functional domain MUST have a README explaining its purpose, scope, inclusion/exclusion boundaries, decomposition profile, navigation to its index and functions, and relevant relationships.

The existing domain `index.yaml` remains the machine-readable listing. A domain README is explanatory and MUST NOT become a second authority for membership or counts.

### 11.4 Stable identity

Canonical function identifiers MUST remain independent of:
- catalogue version folder;
- file or directory path;
- display name changes;
- vendor or product names;
- deployment or organisational structure.

Moving a function between documentation folders or catalogue versions MUST NOT silently create a new semantic identity. Identity changes require a separately governed change and traceable disposition.

## 12. Identity and Version Reconciliation

The current repository contains several identity and version expressions that MUST be explained consistently:

- Metamodel canonical entity: `dea:InformationSystemFunction`.
- OpenDEAM-local allocation identifier in `metamodel-pointer.yaml`: `dea:entity-information-system-function`.
- Catalogue record identifiers: `dea:information-system-function-<semantic-name>`.
- The pointer identifies OpenDEAM v0.7.0; the root README currently refers to metamodel v1.0.0.

These identifiers serve different scopes and MUST NOT be collapsed into one string. The documentation MUST explain the distinction and link each identifier to its authority. The metamodel pointer is marked generated and MUST NOT be manually edited as part of this documentation CR. Any actual allocation or metamodel-version change requires the owning source repository's governance process.

The repository's rename status is also still represented as pending org-admin transfer in the pointer. The README MUST describe the repository's current canonical/legacy naming accurately and MUST NOT claim that the transfer has occurred unless verified.

## 13. Governance Dimensions

The documentation and reporting model MUST keep these dimensions separate:

| Dimension | Illustrative states | What it measures |
|---|---|---|
| Entity lifecycle | proposed, planned, active, deprecated, retired | Governance standing of the function |
| Documentation maturity | not-started, partial, complete, reviewed | Coverage and quality of explanatory artefacts |
| Evidence status | pending, indicative, supported, corroborated, disputed | Strength and assessment of grounding |
| Specification readiness | not-assessed, draft, reviewable, procurement-ready | Readiness of derived requirements and acceptance material |
| Implementation status | not-assessed, not-allocated, allocated, implemented, verified | Realisation status, where evidence exists |

These are not interchangeable. For example, an entity can be planned while its documentation is complete; a function can be implemented while its evidence register remains incomplete; and a complete README does not imply procurement readiness.

CR-IS-CAT-01F and 01I will define machine-readable fields and validation rules. This CR does not mass-update the lifecycle state of the existing 644 records.

## 14. Cross-Catalogue Traceability

Function documentation SHOULD provide user-friendly links to relevant governed relationships, including:
- business capabilities realized by the function;
- business processes enabled by the function;
- components that execute the function;
- services and interfaces through which related behaviour is exposed;
- data entities consumed or produced;
- events consumed or produced;
- metrics allocated to measure the function;
- parent, child and dependent functions.

The relationship registry remains authoritative for governed relationship records. README tables, diagrams and narrative summaries MUST be generated from or reconciled with that registry; they MUST NOT introduce independent relationship assertions.

## 15. Diagrams and Examples

Diagrams SHOULD be provided where they materially improve understanding. Appropriate forms include:
- business-context diagrams;
- function input/output diagrams;
- sequence or interaction diagrams;
- composition and dependency diagrams;
- data/event interaction diagrams;
- architecture context diagrams;
- procurement requirement-to-verification traceability diagrams.

Diagrams MUST:
- use GitHub-renderable Mermaid where a text-based diagram is sufficient;
- identify whether they are normative or explanatory;
- use canonical identifiers or unambiguous links where entities are referenced;
- be traceable to the canonical record and relationship registry;
- avoid implying implementation details unsupported by evidence.

Examples MUST be clearly labelled as illustrative, not canonical. Use generic and vendor-neutral examples.

## 16. Root README and Repository Navigation

The root README MUST be rewritten as the catalogue's authoritative human entry point and MUST:
- state what the Information System Function catalogue contains and who it serves;
- accurately report the current population and direct users to the machine-readable indexes;
- provide the three audience pathways in Section 5;
- explain the relationship between the metamodel, catalogue records, taxonomy, decomposition, relationship registry, evidence and derived specifications;
- provide a concise repository map and links to schemas, templates, reports, change requests and contribution guidance;
- explain version navigation and stable identifiers;
- distinguish catalogue definition from implementation and procurement context;
- describe validation and conformance without claiming that structural CI proves semantic or evidence quality;
- remove stale scaffold-only and planned-population statements;
- explain the repository rename state without claiming an unverified transfer.

The root README MUST not become a full substitute for the entity documentation standard. It should orient users and link to authoritative detail.

## 17. Validation and Conformance

The follow-on implementation MUST extend existing CI and reporting rather than introduce a competing validation workflow. Validation SHOULD cover:

1. Root and navigation README link integrity.
2. Version registry schema and index consistency.
3. Domain README coverage and domain-index agreement.
4. Required entity documentation structure.
5. README and `function.yaml` identity agreement.
6. Evidence-register schema and evidence reference integrity.
7. Claim-to-evidence traceability for claims marked as evidence-backed.
8. Requirement ID uniqueness and source-function traceability.
9. Requirement verification method and acceptance basis.
10. Explicit applicability and missing-information states.
11. Separation of lifecycle, documentation maturity, evidence status, specification readiness and implementation status.
12. Relationship references against the authoritative relationship registry.
13. Mermaid and relative-link checks where practical.
14. Generated report consistency and deterministic output.

A structural pass MUST NOT be reported as proof that a claim is true, evidence is independent, a function is implemented or a specification is procurement-ready. Reports MUST distinguish structural completeness from substantive evidence assessment.

## 18. Implementation Sequence

This CR establishes the standard. Implementation is divided into bounded follow-on CRs:

| CR | Scope | Exclusions |
|---|---|---|
| **CR-IS-CAT-01E** | Documentation contract, root README, version-independent navigation, catalogue version registry, domain README standard, identity/version explanation | No mass rewrite of 644 entity READMEs; no canonical ID changes |
| **CR-IS-CAT-01F** | Per-function directory scaffold, evidence register schema, specification and supporting artefact templates, applicability manifest and migration-safe tooling | No bulk evidence invention or forced completion |
| **CR-IS-CAT-01G** | Pilot three representative functions: one transaction-processing, one AI/inference or technically intensive function, and one integration/interoperability function | No catalogue-wide rollout |
| **CR-IS-CAT-01H** | Evidence-led catalogue-wide enrichment, prioritised by business value, architectural centrality and documentation gaps | No automatic fabrication or blanket status promotion |
| **CR-IS-CAT-01I** | CI gates, documentation/evidence/procurement readiness reports and governance conformance | No claim that documentation validation proves runtime implementation |

The pilot candidates MUST be selected from existing canonical records after inspecting their current content and evidence. The pilot MUST not create new functions merely to fit a documentation example.

## 19. Risks and Mitigations

| Risk | Mitigation |
|---|---|
| Documentation becomes a second source of truth | Keep `function.yaml`, taxonomy and relationship registry authoritative; generate or validate narrative summaries |
| Evidence is mistaken for proof of implementation | Classify evidence by claim and source type; separate implementation status |
| Procurement language introduces supplier bias | Require vendor-neutral wording and separate buyer/supplier artefacts |
| Documentation expansion creates empty boilerplate | Explicit applicability and missing-evidence states; pilot before rollout |
| Identity migration is mixed into documentation work | Explain scoped identifiers; prohibit unapproved ID changes |
| Version navigation duplicates indexes | Registry points to version indexes; it does not reproduce entity membership |
| CI produces false assurance | Report structural, semantic, evidence and readiness outcomes separately |
| Existing 19-section material is lost | Map and preserve all existing requirements in the 22-section model |

## 20. Deliverables

The implementation of this CR MUST provide:

- Updated root `README.md` with accurate catalogue status and audience navigation.
- Version-independent `entities/README.md`.
- Machine-readable `entities/catalog-index.yaml` and its schema or validation contract.
- Domain README template and domain navigation guidance.
- Updated version README guidance, preserving `entities/v1-alpha/index.yaml` as the version-level authoritative index.
- Normative documentation standard that maps the existing 19-section README contract to the 22-section model.
- Explicit identity/version and repository rename explanation.
- Updated change-request index.
- Documentation architecture and navigation diagrams where useful.
- CI or validation updates only where required to validate new artefacts introduced by this CR.
- A report of changed paths, compatibility considerations and verification results.

The exact target paths and schema names MUST be confirmed against the current repository tree before implementation. Existing files MUST be preserved unless a specific replacement is justified.

## 21. Acceptance Criteria

CR-IS-CAT-01E is complete when:

1. A business stakeholder can understand the catalogue's purpose and navigate to a relevant function without first reading YAML.
2. An architect or engineer can locate canonical records, taxonomy, decomposition, relationship and supporting architecture information.
3. A procurement user can identify how to derive vendor-neutral requirements and acceptance evidence without treating the catalogue as a supplier specification.
4. Root README accurately describes the populated catalogue and does not call it a scaffold.
5. Version-independent navigation exposes all supported catalogue versions.
6. The version registry points to authoritative version indexes and does not duplicate their entity data.
7. Domain documentation explains domain intent and boundaries while leaving membership to domain indexes.
8. The canonical metamodel ID, OpenDEAM-local allocation ID and catalogue record IDs are clearly distinguished.
9. The OpenDEAM v0.7.0 pointer and metamodel canonical entity are represented without silently changing either authority.
10. The existing 19-section documentation obligations are preserved in the new 22-section presentation model.
11. Evidence, specification, supplier and implementation artefacts have explicit authority boundaries.
12. Lifecycle, documentation maturity, evidence status, specification readiness and implementation status are separate.
13. No canonical function ID, function definition, taxonomy assignment, decomposition level or relationship record is changed by this CR unless separately authorised.
14. The documentation standard is implementable through the follow-on scaffold and pilot CRs.
15. All new links and machine-readable navigation artefacts pass the applicable validation.
16. No claim of semantic correctness, evidence quality, procurement readiness or implementation status is inferred solely from README presence or structural CI success.

## 22. References

- `change-requests/CR-IS-CAT-01-information-system-functions-rename.md` — catalogue identity and rename baseline.
- `change-requests/CR-IS-CAT-01A-taxonomy.md` — functional-domain taxonomy.
- `change-requests/CR-IS-CAT-01B-decomposition.md` — decomposition and 19-section documentation standard.
- `change-requests/CR-IS-CAT-01C-population.md` and population follow-on CRs — catalogue population and evidence method.
- `change-requests/CR-IS-CAT-01D-integration.md` — cross-catalogue relationship and conformance contract.
- `metamodel-pointer.yaml` — generated OpenDEAM-local entity allocation and catalogue pointer.
- `entities/v1-alpha/index.yaml` — authoritative version-level catalogue index.
- `relationships/v1-alpha/relationships.yaml` — authoritative relationship registry.
- `reports/documentation-coverage.yaml` — current documentation coverage snapshot.
- `schemas/entities/information-system-function.v2.json` — machine-readable function schema.

---

End of CR-IS-CAT-01E.
