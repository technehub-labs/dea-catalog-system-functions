# Inference Execution

> Canonical function documentation. [`function.yaml`](./function.yaml) remains the machine-readable authority. This README explains the declaration and records its limits; it does not amend canonical semantics.

## 1. Identity and Classification
| Attribute | Value |
|---|---|
| Canonical ID | `dea:information-system-function-inference-execution` |
| Version / lifecycle | `1.0.0` / `planned` |
| Domain | ISF-13 AI and Intelligent Processing |
| Decomposition | F4 leaf |
| Parent | `dea:information-system-function-ai-and-intelligent-processing` |

## 2. Executive Introduction
Inference Execution is an F4 Information System Function within its parent function. Its lifecycle is `planned`; the record does not assert that a production implementation has been verified.

## 3. Business Purpose and Value
The atomic function that evaluates a model against input features and produces a prediction or a decision with confidence. The business relevance is expressed through the declared capability and process alignment. These are catalogue relationships, not measured business outcomes.

## 4. Business Outcomes and Use Context
- Realized capability: `capabilities:capability-insight-management-ms4n9d`
- Enabled process: `dea:process-customer-insight-and-retention`
The catalogue does not provide quantified benefit attribution or outcome evidence for this function. These must be established in the enterprise context.

## 5. Functional Definition
The atomic function that evaluates a model against input features and produces a prediction or a decision with confidence.
This definition is transcribed from `function.yaml` and is normative within this catalogue version.

## 6. Functional Responsibilities
The canonical responsibility is limited to the declared definition and input/output contract. Additional responsibilities must not be inferred from component names or illustrative scenarios.

## 7. Functional Scope and Boundaries
**Declared scope:** process the required input and produce the declared output or an error response. The function is an F4 leaf. Responsibility boundaries that conflict between the previous README and canonical record are listed in Section 22 for evidence-led resolution.

## 8. Behavioural Specification
The canonical record declares an API-call trigger, synchronous execution and real-time processing. It states that the output is always produced or an error response is returned. It does not define a complete state machine, validation rules, retry policy, timeout semantics or error taxonomy.

## 9. Functional Inputs
| Input ID | Name | Definition | Source | Required | Sensitivity |
|---|---|---|---|---|---|
| `inference-input` | Inference input | The input feature bundle for an inference (real-time or batch). | Caller. | Yes | sensitive |
| `model-reference` | Model reference | The model reference (id + version) to evaluate. | Model registry. | Yes | non-sensitive |

## 10. Functional Outputs
| Output ID | Name | Definition | Destination | Conditions |
|---|---|---|---|---|
| `prediction` | Prediction | A prediction (value, confidence, model reference, input provenance). | Caller, audit log. | Always produced (or an error response). |

## 11. Data and Event Interactions
Inputs and outputs are defined in Sections 9 and 10. The previous README names completion and failure events, but the canonical record does not declare event outputs. Those event names are not treated as normative contracts pending an authoritative event-catalogue reference.

## 12. Functional Composition and Dependencies
- Parent: `dea:information-system-function-ai-and-intelligent-processing`
- Decomposition: F4 leaf; no child functions declared.
- Declared executing components:
  - `dea:information-system-component-ai-inference-platform`
  - `dea:information-system-component-model-serving-runtime`
These identifiers are copied from `function.yaml`. They do not establish deployment topology or runtime dependency direction.

## 13. Interfaces and Integration Considerations
The canonical record identifies an API-call trigger. The declared inputs and outputs are the available catalogue-level interface contract. Endpoint paths, protocol schemas, authentication protocols, versioning rules and error payload schemas are not defined.

## 14. Execution Characteristics
| Characteristic | Value |
|---|---|
| Execution pattern | synchronous |
| Trigger mechanism | api-call |
| Processing mode | real-time |
| Idempotency | idempotent |
| Transactional | true |
| Concurrency | multi-threaded |
These are declared characteristics, not measured runtime performance or service-level commitments.

## 15. Business Capability and Process Alignment
- Capability: `capabilities:capability-insight-management-ms4n9d`
- Process: `dea:process-customer-insight-and-retention`
The central relationship registry remains authoritative for governed relationship records. This README does not create or redefine relationships.

## 16. System and Component Realisation
The canonical record declares the component references listed in Section 12. A component reference in `function.yaml` is not, by itself, proof of deployment or a substitute for an explicit registered `executes` relationship. See [architecture dependencies](./architecture/dependencies.yaml).

## 17. Non-Functional Requirements
The canonical record declares criticality as `mission-critical`. It does not specify quantified availability, throughput, latency, recovery, scalability or capacity requirements. Those must be defined for a buyer's context and supported by separate evidence.

## 18. Security, Privacy and Governance
- Functional owner: Architecture team.
- Steward: Architecture team.
- Approval status: proposed.
- Governance review date in the canonical record: 2027-10-18.
The canonical record does not define a detailed control framework, retention period, privacy basis, threat model or certification.

## 19. Operational Measurement and Observability
The previous README listed request rate, success rate, latency percentiles, error rate, dashboards and alert thresholds. These are not declared in `function.yaml` and are not adopted as normative metrics or acceptance thresholds by this pilot. An authoritative observability specification is required.

## 20. Procurement and RFQ Specification
This entry can inform procurement discovery through its declared function, inputs, outputs, execution characteristics and criticality. It is not a supplier-neutral RFQ specification or a statement of supplier capability. Buyers should define context-specific protocols, security obligations, performance and recovery targets, conformance evidence, support, portability and exit requirements. No numeric threshold is imposed here.

## 21. Verification and Acceptance Criteria
The canonical record supports document-level verification of identity, declared input/output structure and declared characteristics. It does not define executable acceptance criteria for a deployed system. Project-specific test data, expected state transitions, error cases, audit expectations and performance thresholds require separate approval.

## 22. Evidence, References and Change History
- Evidence register: [`evidence/evidence-register.yaml`](./evidence/evidence-register.yaml). The canonical record supports catalogue declarations only, not independent proof of implementation.
- Requirements assessment: [`specification/requirements.yaml`](./specification/requirements.yaml). No reusable buyer-neutral requirement has been accepted as a baseline in this pilot. This does not mean the function has no requirements.
- Architecture references: [interfaces](./architecture/interfaces.yaml), [dependencies](./architecture/dependencies.yaml).
- The input definition permits real-time or batch input, while execution characteristics declare synchronous, real-time API execution. Supported invocation modes and any batch pathway require clarification.
- The previous README describes metrics, alert thresholds, horizontal scaling and error logging that are not substantiated by the canonical function record.
- The canonical record and relationship registry identify executing components but do not specify deployment topology, model lifecycle controls or model governance requirements.
- 2026-12-04: CR-01E reconciliation and CR-01F scaffold adoption under CR-01G. Canonical `function.yaml` unchanged.
