# Information System Function Catalogue

> A governed, vendor-neutral catalogue of the functional behaviour performed by information systems and their components. It describes **what an information system does**, independently of the particular application, product, supplier, deployment or technology used to do it.

An Information System Function (ISF) is a defined unit of functional behaviour performed by an information system or one of its components to process information, execute logic, respond to events or produce an intended system outcome.

| Catalogue identity | Allocation and classification |
|---|---|
| **Canonical metamodel entity** | `dea:InformationSystemFunction` |
| **Class alias** | `ISF` |
| **OpenDEAM allocation identifier** | `dea:entity-information-system-function` |
| **Architecture placement** | **L5 — Systems**, building block `L5-systems` |
| **Metamodel entity lifecycle** | `planned` |
| **Metamodel schema version** | `1.0.0` |
| **OpenDEAM allocation source** | `v0.7.0` |
| **Legacy identity** | `dea:entity-system-function` / `SF` — retained for identity continuity; new records use ISF |
| **Current repository URL** | `technehub-labs/dea-catalog-system-functions` |
| **Intended canonical repository name** | `technehub-labs/dea-catalog-information-system-functions` |

[![View ISF in the Metamodel Explorer](https://img.shields.io/badge/Metamodel%20Explorer-Information%20System%20Function-2C3E50?style=flat)](https://technehub-labs.github.io/metamodel/?entity=ISF)

The repository name shown above is the current GitHub location. The canonical repository rename is recorded by [CR-IS-CAT-01](./change-requests/CR-IS-CAT-01-information-system-functions-rename.md) and remains subject to the organisation-admin repository transfer. The current URL continues to resolve until that transfer is completed. The catalogue identity and its canonical function identifiers are not dependent on the GitHub repository name.

---

## 1. What this catalogue is for

The Information System Function Catalogue establishes a reusable, semantically governed inventory of information-system behaviour. It provides a common functional vocabulary for describing, analysing, designing, sourcing and governing the capabilities delivered through information systems.

It answers questions such as:

- What functional behaviour must an information system perform?
- How is that behaviour bounded, decomposed and classified?
- What information does it consume and produce?
- Which business capabilities does it realise, and which business processes does it enable?
- Which information-system components execute it?
- Which services and interfaces expose related functionality?
- What evidence, requirements and measures are relevant to understanding or assessing it?

The catalogue is intended to be useful across enterprise architecture, solution architecture, business analysis, engineering, application rationalisation, sourcing, procurement and assurance. It is a reference model for functional behaviour, not a directory of software products or a claim that every listed function is currently implemented.

### Why the distinction matters

Enterprises often describe systems by product, application, platform or organisational ownership. Those descriptions are useful, but they do not provide a stable account of the functional behaviour delivered across a changing application estate.

An ISF gives the enterprise a technology- and supplier-neutral unit of analysis. It can be related to business intent, information, system components, interfaces and measures without equating the function with any one of them. This makes it possible to compare different implementations against a common functional reference and to reason about duplication, gaps, dependencies, sourcing choices and target architecture.

## 2. The Information System Function construct

### Definition

An **Information System Function** is a defined unit of functional behaviour performed by an information system or one of its components.

A function describes the behaviour or responsibility being performed. It is not the implementation that performs it.

| Concept | What it represents | How it differs from an ISF |
|---|---|---|
| **Business Capability** | An enterprise's ability to achieve a business outcome | Describes what the business must be capable of doing; an ISF may realise or contribute to that capability |
| **Business Process** | An organised sequence of activities that produces a business result | Describes how work is performed; an ISF may enable or support a process |
| **Information System** | A coherent system boundary within which information is processed and managed | Provides the system context; it is not itself a single function |
| **Information System Component** | A deployable or architecturally identifiable part of an information system | May execute one or more ISFs |
| **Information System Service** | A service made available by one or more system components | May expose or package functionality for use |
| **Integration Interface** | A defined interaction boundary between systems or components | Describes how interaction is exposed, not the functional responsibility itself |
| **Data Entity / Event** | Information or an occurrence represented and exchanged in the architecture | May be consumed or produced by an ISF |
| **Metric** | A defined measure | May measure an ISF; it is not the function itself |

The catalogue therefore separates functional identity from implementation identity. A function can remain semantically stable while the system, component, service, interface, supplier or technology used to execute it changes.

### The legacy System Function identity

The former `dea:SystemFunction` / `SF` concept had capability-oriented wording that risked conflating system behaviour with business or system capability. The metamodel's D-1 disposition introduced `dea:InformationSystemFunction` as the canonical entity and retained the old identity for EGV-004 identity continuity.

Accordingly:

- New catalogue records use `dea:InformationSystemFunction` and the `ISF` alias.
- Existing references to the legacy `SF` identity are not silently deleted or reclassified.
- The OpenDEAM-local identifier `dea:entity-system-function` is retained as a legacy identifier and resolves through the architecture identifier mapping.
- The canonical OpenDEAM allocation is `dea:entity-information-system-function`.

See [CR-018 in the metamodel repository](https://github.com/technehub-labs/dea-metamodel/blob/main/change-requests/CR-018-information-system-function.md), [the OpenDEAM identifier map](./docs/is-semantic-architecture/opendeam-identifier-map.yaml), and [the allocation pointer](./metamodel-pointer.yaml).

## 3. Position in the OpenDEA architecture

The metamodel introduces `dea:InformationSystemFunction` as a Digital Profile specialisation of the abstract `dea:Behavior` kernel. Its OpenDEAM allocation places it in **L5 — Systems**, within the `L5-systems` building block.

This is the functional layer of the information-systems architecture: it describes the behaviour that system components execute, and connects that behaviour to the business and information architecture.

### Functional context and direct relationships

The following is a conceptual view of the principal relationships represented in the catalogue's governed relationship registry. It is not a claim that every function has every relationship.

```mermaid
flowchart TB
    BP["Business Process"]
    BC["Business Capability"]
    ISF["Information System Function\n(dea:InformationSystemFunction)"]
    ISC["Information System Component"]
    ISS["Information System Service"]
    II["Integration Interface"]
    DATA["Data Entity / Event"]
    METRIC["Metric"]

    ISF -->|"dea:enables"| BP
    ISF -->|"dea:realizes"| BC
    ISC -->|"dea:executes"| ISF
    ISC -->|"dea:provides"| ISS
    ISS -->|"dea:exposes"| II
    ISF -->|"dea:consumes / dea:produces"| DATA
    ISF -->|"dea:measured_by"| METRIC

    classDef focus fill:#e8f1fb,stroke:#245b91,stroke-width:2px,color:#102a43
    class ISF focus
```

The relationship directions are significant:

| Relationship | Source → target | Architectural meaning |
|---|---|---|
| `dea:realizes` | Information System Function → Business Capability | The function realises or contributes to a business capability |
| `dea:enables` | Information System Function → Business Process | The function enables a business process |
| `dea:executes` | Information System Component → Information System Function | The component performs the function |
| `dea:provides` | Information System Component → Information System Service | The component provides a service |
| `dea:exposes` | Information System Service → Integration Interface | The service exposes an interaction interface |
| `dea:consumes` | Information System Function → Data Entity / Event | The function consumes the referenced information or event |
| `dea:produces` | Information System Function → Data Entity / Event | The function produces the referenced information or event |
| `dea:measured_by` | Information System Function → Metric | The function is associated with a governed measure |

The relationship registry is authoritative for the actual relationship instances, their identifiers, provenance, validity status and evidence. A function's `executing_components` field is a declaration on the function record; it must not be treated as a substitute for a registered `dea:executes` relationship or proof of deployment.

### How to read the architecture

- **Business intent:** capabilities express the business ability required; processes express the organised work to be performed.
- **Functional behaviour:** ISFs identify the system behaviour that contributes to those business concerns.
- **System realisation:** components execute functions. A component may execute multiple functions, and a function may be executed by more than one component depending on architecture and context.
- **Service exposure:** components may provide services, and services may expose interfaces. These are distinct architectural constructs and are catalogued separately.
- **Information and measurement:** data and events are consumed or produced by functions; metrics provide a governed measurement vocabulary.

This separation supports traceability from business intent through functional behaviour to system realisation without collapsing the architecture into a product or application inventory.

### Related OpenDEA assets

- [DEA Metamodel](https://github.com/technehub-labs/dea-metamodel) — canonical entity and relationship semantics.
- [OpenDEAM Architecture Framework](https://github.com/technehub-labs/dea-architecture-framework) — enterprise architecture allocation and placement.
- [Enterprise Concept Framework](https://github.com/technehub-labs/dea-metaframework) — higher-level conceptual framing and conformance.
- [Business Capabilities Catalogue](https://github.com/technehub-labs/dea-catalog-business-capabilities) — business capability instances.
- [Business Processes Catalogue](https://github.com/technehub-labs/dea-catalog-processes) — business process instances.
- [Application Components Catalogue](https://github.com/technehub-labs/dea-catalog-application-components) — application and system component instances.
- [Information System Services Catalogue](https://github.com/technehub-labs/dea-catalog-information-system-services) — service instances.
- [Integration Interfaces Catalogue](https://github.com/technehub-labs/dea-catalog-information-system-integration-interfaces) — interface instances.
- [Data Entities Catalogue](https://github.com/technehub-labs/dea-catalog-data-entities) — data entity instances.
- [Metrics Catalogue](https://github.com/technehub-labs/dea-catalog-metrics) — metric definitions.

## 4. Functional classification and decomposition

The catalogue uses two separate structures: **functional-domain classification** and **function decomposition**. They answer different questions and must not be conflated.

### 4.1 Functional domains

Each function is assigned one primary functional domain. The 15 domains establish the catalogue's top-level classification boundaries.

| Code | Functional domain | Functions |
|---|---|---:|
| ISF-01 | Identity and Access | 30 |
| ISF-02 | Information and Data Management | 82 |
| ISF-03 | Transaction Processing | 191 |
| ISF-04 | Workflow and Orchestration | 175 |
| ISF-05 | Integration and Interoperability | 47 |
| ISF-06 | Communication and Collaboration | 13 |
| ISF-07 | Content and Knowledge Management | 3 |
| ISF-08 | Analytics and Decision Support | 5 |
| ISF-09 | Security, Privacy and Trust | 3 |
| ISF-10 | Monitoring and Observability | 15 |
| ISF-11 | Configuration and Administration | 19 |
| ISF-12 | Resource and Capacity Management | 40 |
| ISF-13 | AI and Intelligent Processing | 3 |
| ISF-14 | Experience and Interaction | 21 |
| ISF-15 | Search and Discovery | 3 |
| **Total** | **15 domains** | **650** |

Counts are the function counts in the versioned catalogue index. They describe catalogue population, not implementation coverage or maturity.

The domain taxonomy defines each domain's identity, scope, inclusion and exclusion criteria. The boundary rules are important where a function could plausibly be classified in more than one area. The taxonomy is maintained in [functional-domains.yaml](./taxonomy/functional-domains.yaml), with supporting [classification rules](./taxonomy/classification-rules.yaml).

### 4.2 Orthogonal classification facets

A primary domain is supplemented by orthogonal facets that describe characteristics of the function without creating additional domains. The current taxonomy defines seven facets:

1. Functional nature.
2. Interaction pattern.
3. Execution characteristics.
4. Functional criticality.
5. Processing characteristics.
6. Information characteristics.
7. Automation characteristics.

A function must have one primary functional-domain assignment. Facet values are assigned according to their defined cardinality and the evidence available. In particular, AI-assisted or agent-orchestrated execution does not automatically make a function part of ISF-13: the primary functional behaviour determines the domain, while automation characteristics are captured separately.

See [orthogonal-facets.yaml](./taxonomy/orthogonal-facets.yaml).

### 4.3 Function decomposition

The decomposition levels describe increasing functional specificity:

| Level | Designation | Meaning |
|---|---|---|
| F0 | Functional domain context | Taxonomy context only; **not** a function instance |
| F1 | Function family | Optional grouping of related functions |
| F2 | Parent function | Significant, composable functional responsibility |
| F3 | Subfunction | More specific functional responsibility |
| F4 | Atomic function | Bounded functional behaviour; normally a leaf |
| F5 | Execution operation | Optional implementation-level decomposition, justified only where necessary |

F1 through F5 are catalogue decomposition conventions, not additional metamodel entity types. F4 functions should not be decomposed merely to manufacture granularity. F5 is optional and must be tied to a justified execution/component relationship.

**Composition is not orchestration.** Composition describes how a parent function is structurally related to child functions. Orchestration describes sequencing, coordination, control flow, retries and compensation during execution. A parent function can compose child functions without owning their orchestration. The catalogue's decomposition guidance explains this boundary and the required responsibility allocation.

See [Decomposition and Documentation Guide](./docs/decomposition-guide.md).

## 5. Catalogue population and current state

At the main-branch baseline verified on **2026-12-23** (catalogue index version `1.4`), the catalogue contains:

| Inventory | Current count | Interpretation |
|---|---:|---|
| Canonical function records | **650** | Function records across all 15 functional domains |
| Functional domains | **15** | All defined top-level domains are represented |
| Governed relationship records | **1,284** | Typed relationship instances in the central registry |

The relationship registry includes function-to-capability and function-to-process relationships, component-to-function execution relationships, information and interface relationships, and metric associations. Its records are governed separately from the function population. The P5 registry population added 1,188 relationship records: 594 `dea:executes` declarations and 594 `dea:measured_by` associations for the P4 function cohort. Metric definitions remain owned by the Metrics Catalogue; the `measured_by` relationship records the architecture allocation.

### Documentation adoption status

The catalogue's entity directories contain a `function.yaml` and a human-readable `README.md` for each of the 650 function records. The README conformance baseline distinguishes two documentation profiles:

| Profile | Count | Meaning |
|---|---:|---|
| CR-IS-CAT-01E enriched profile | 9 | Enriched 22-section documentation profile (three original pilots plus six P6 admissions) |
| CR-IS-CAT-01B legacy-compatible profile | 641 | Existing 19-section documentation retained under transitional conformance |
| **Total** | **650** | Zero conformance errors at the 2026-12-23 validation baseline |

The three original pilot entities are Transaction Execution, API Request Handling and Inference Execution. The six P6 loyalty admissions also use the enriched 22-section profile. Together, the nine enriched records demonstrate the current presentation model and its supporting evidence, requirements, architecture, examples and governance scaffold.

The pilot evaluation recorded successful implementation and structural validation, but formal closure remains conditional on independent review and disposition of three semantic reconciliation questions. The domain-owner review has been nominated; the separate independent assurance reviewer remains unassigned. Catalogue-wide migration is not authorised merely by the existence of the proposal: [CR-IS-CAT-01H](./change-requests/CR-IS-CAT-01H-progressive-documentation-adoption.md) defines an activation gate and bounded-cohort approach.

Documentation profile, evidence sufficiency, specification maturity, procurement suitability, implementation state and function lifecycle are separate dimensions. None may be inferred from another.

For the current pilot evaluation and review package, see:

- [CR-01G Pilot Evaluation Report](./reports/CR-IS-CAT-01G-pilot-evaluation-2026-12-04.md)
- [CR-01G Independent Review Package](./reports/CR-IS-CAT-01G-independent-review-package.md)

## 6. How a function is represented

Each function is represented by a machine-readable record and a human-readable explanation.

### 6.1 Canonical function record

The `function.yaml` file is authoritative for the function's catalogue identity and declared semantics. It carries, as applicable:

- Canonical identifier, entity type, name, description and record version.
- Lifecycle status.
- Primary functional domain and category.
- Decomposition level, parent/child declarations, rationale and responsibility allocation.
- Inputs and outputs, including references, sources, destinations and conditions.
- Execution characteristics such as trigger, processing mode, synchrony, idempotency, transactionality and concurrency.
- Business alignment to realised capabilities and enabled processes.
- Executing component references.
- Non-functional characteristics and governance declarations.
- References and metadata.

The catalogue-specific v2 schema extends the base entity schema for the additional decomposition, functional-contract and governance fields. It does not redefine the metamodel entity.

- [Base InformationSystemFunction schema](./schemas/entities/information-system-function.json)
- [Catalogue v2 function schema](./schemas/entities/information-system-function.v2.json)
- [Function template](./templates/function-template.yaml)

Not every field is populated for every record, and the presence of a field does not independently establish runtime implementation or verified operational behaviour.

### 6.2 Human-readable function documentation

Each function directory contains a `README.md` adjacent to its `function.yaml`. The README explains the canonical record for human readers; it must not silently override the YAML record or the relationship registry.

The legacy-compatible documentation profile contains 19 sections. The enriched CR-01E profile expands this to 22 sections and gives clearer pathways for business, architecture/engineering and procurement readers. Both profiles are currently recognised by the shared conformance validator during the controlled migration.

### 6.3 Evidence and supporting documentation

The CR-01F scaffold provides a standard location for supporting artefacts where they are applicable and justified:

| Artefact | Purpose |
|---|---|
| `evidence/evidence-register.yaml` | Claim-oriented source references, provenance, assessment and limitations |
| `specification/requirements.yaml` | Derived, vendor-neutral requirement candidates and their evidence |
| `architecture/` | Architecture references, dependencies, interfaces and diagrams |
| `examples/` | Business scenarios and technical examples |
| `governance/documentation-manifest.yaml` | Applicability and documentation state |
| `governance/review-history.yaml` | Review and disposition history |

The scaffold is progressive. A folder, template or manifest is not proof that evidence is complete, a requirement is approved, an implementation exists or a function is procurement-ready. Artefacts may be marked applicable, not applicable or not assessed as appropriate.

See [Documentation Scaffold Guide](./docs/documentation-scaffold.md) and the [documentation templates](./templates/documentation/).

## 7. Using the catalogue

### Business and operating-model stakeholders

Use the catalogue to:

- Trace business capabilities and processes to the system behaviour that supports them.
- Understand functional responsibilities and boundaries without beginning from a supplier product list.
- Identify duplicated, missing or fragmented functional responsibilities across the application estate.
- Inform operating-model, sourcing and transformation discussions with a stable functional vocabulary.

Start with the domain index, then read the relevant function's definition, purpose, scope, business alignment and lifecycle. Treat capability and process relationships as governed catalogue statements, not quantified proof of business outcomes.

### Enterprise, solution and software architects

Use the catalogue to:

- Establish functional boundaries and decompose composite responsibilities.
- Trace functions to components that execute them.
- Map inputs, outputs, consumed and produced information, and declared execution characteristics.
- Relate function definitions to services, interfaces and metrics through the central relationship registry.
- Compare current and target architecture without coupling functional identity to a particular product or deployment.

Use `function.yaml` for machine-readable declarations, the relationship registry for governed relationship instances, and the decomposition guide for F-level modelling. Do not infer deployment topology from a component reference or orchestration from a parent/child decomposition alone.

### Engineering and delivery teams

Use the catalogue as an architectural reference when designing, implementing, integrating or testing information-system behaviour. Validate the function's declared inputs, outputs, execution characteristics, dependencies and limitations against the delivery context. Where implementation details are needed, record them in the appropriate system, component, service, interface or implementation artefact rather than embedding vendor-specific assumptions in the canonical function identity.

### Procurement, sourcing and assurance

Use function definitions as a vendor-neutral starting point for discovery, market engagement and requirement derivation. A function record is not, by itself, an RFQ/RFP specification or an acceptance test. Buyer-specific volumes, service levels, thresholds, security controls, compliance obligations and acceptance criteria must be defined and evidenced in the procurement or solution context.

The catalogue's evidence and requirements scaffold is intended to make the derivation traceable. It must not be used to imply supplier endorsement or verified product conformity.

## 8. Worked examples

### Example A — A composite function

The Transaction Processing domain includes an F2 parent function:

`dea:information-system-function-transaction-processing`

It composes three F4 child functions:

- `dea:information-system-function-transaction-initiation`
- `dea:information-system-function-transaction-execution`
- `dea:information-system-function-transaction-reconciliation`

This illustrates structural decomposition: the F2 parent presents a composite functional responsibility and allocates responsibilities to its children. The catalogue explicitly distinguishes that composition from orchestration of the child execution sequence. The lifecycle status in the canonical record is `planned`; the record must not be read as evidence of a deployed transaction-processing implementation.

[Open the Transaction Processing record](./entities/v1-alpha/domains/transaction-processing/functions/dea-isf-transaction-processing/).

### Example B — An atomic function

[Inference Execution](./entities/v1-alpha/domains/ai-and-intelligent-processing/functions/dea-isf-inference-execution/) is an F4 function in ISF-13 AI and Intelligent Processing. Its canonical record declares an inference input and model reference, and a prediction output. It identifies executing component references and business alignment. Its lifecycle is `planned`; those declarations describe the catalogue model, not independently verified production behaviour.

These examples illustrate how the catalogue connects a bounded function to decomposition, information contract, component realisation and business context without conflating those dimensions.

## 9. Repository structure

The repository separates canonical function records, classification, relationship instances, documentation standards, schemas, governance and validation tooling.

```text
dea-catalog-system-functions/
├── README.md
├── metamodel-pointer.yaml
├── change-requests/                  # Governed catalogue changes and decisions
├── taxonomy/
│   ├── functional-domains.yaml       # 15 primary functional domains
│   ├── orthogonal-facets.yaml        # 7 cross-cutting facets
│   └── classification-rules.yaml
├── entities/
│   └── v1-alpha/
│       ├── index.yaml                # Versioned catalogue and domain counts
│       └── domains/
│           └── <domain>/
│               ├── index.yaml        # Domain membership and decomposition index
│               └── functions/
│                   └── <function>/
│                       ├── function.yaml
│                       ├── README.md
│                       ├── evidence/       # Where adopted
│                       ├── specification/ # Where adopted
│                       ├── architecture/   # Where adopted
│                       ├── examples/       # Where adopted
│                       └── governance/    # Where adopted
├── relationships/
│   └── v1-alpha/relationships.yaml   # Central relationship registry
├── schemas/
│   ├── entities/
│   ├── relationships/
│   └── documentation/
├── templates/
│   ├── function-template.yaml
│   └── documentation/
├── docs/
│   ├── decomposition-guide.md
│   ├── documentation-scaffold.md
│   ├── coverage-reports/
│   └── is-semantic-architecture/
├── reports/                          # Conformance and pilot evaluation reports
├── scripts/                          # Generation and validation tooling
├── tests/
└── .github/workflows/                # Allocation, entity, taxonomy and catalogue CI
```

The versioned `entities/v1-alpha/index.yaml` is the catalogue entry point for domain membership and counts. Each domain index records its functions and decomposition relationships. The central relationship registry is maintained separately from the entity directories so that relationship identity, semantics and provenance have one governed source.

## 10. Governance, change and validation

### Authority boundaries

The following authority order applies:

1. **DEA Metamodel** — defines the canonical entity and relationship semantics.
2. **OpenDEAM root model and metamodel pointer** — define the enterprise architecture allocation and repository mapping.
3. **Canonical `function.yaml`** — defines the function record's identity and declared functional semantics.
4. **Central relationship registry** — defines governed relationship instances and their provenance.
5. **Function README and supporting artefacts** — explain, contextualise and evidence the canonical declarations without overriding them.
6. **Examples and derived requirements** — remain illustrative or derived unless separately evidenced and approved.

A documentation correction must not be used to make an unapproved change to a function's identity, domain, decomposition, inputs, outputs, lifecycle or relationships. Such changes require the appropriate governed change request and review.

### Lifecycle is not implementation status

Function records use the lifecycle values `proposed`, `planned`, `active`, `deprecated` and `retired`. Lifecycle status is a catalogue governance declaration. It must not be interpreted as proof that a production system implements the function, that a supplier conforms to it, or that its operational performance has been measured.

### Change requests and contribution

Changes to taxonomy, decomposition, function population, relationships, documentation standards and supporting tooling are governed through the change-request process. The [change-request index](./change-requests/README.md) and [CHANGELOG](./CHANGELOG.md) provide the governing history and change context. Contribution requirements are recorded in the applicable change request and repository workflows.

### Automated validation

The repository's GitHub Actions workflows validate the relevant catalogue assets, including:

- Metamodel allocation and pointer conformance.
- Function YAML structure, schema conformance, identifier uniqueness and decomposition consistency.
- Functional-domain taxonomy and classification.
- Relationship record schema and catalogue-level consistency.
- README conformance against the current enriched or transitional legacy-compatible profile.
- Documentation scaffold structure, generator behaviour and tests where the scaffold is changed.

The main workflow definitions are in [`.github/workflows`](./.github/workflows/). Local documentation checks include:

```bash
python3 scripts/validate_readme_conformance.py
python3 scripts/validate_documentation_scaffold.py
python3 -m unittest discover -s tests -p 'test_*.py'
```

These checks establish structural and declared-record conformance. They do not independently attest to runtime implementation, operational outcomes, evidence sufficiency or supplier conformity.

## 11. Start here

| If you need to… | Start with… |
|---|---|
| Understand the entity's semantics | [Metamodel Explorer — ISF](https://technehub-labs.github.io/metamodel/?entity=ISF) |
| Understand its OpenDEA placement | [Metamodel pointer](./metamodel-pointer.yaml) |
| Browse the catalogue | [Versioned catalogue index](./entities/v1-alpha/index.yaml) |
| Understand the 15 domains | [Functional domains](./taxonomy/functional-domains.yaml) |
| Understand classification facets | [Orthogonal facets](./taxonomy/orthogonal-facets.yaml) |
| Understand decomposition | [Decomposition guide](./docs/decomposition-guide.md) |
| Understand documentation and evidence | [Documentation scaffold guide](./docs/documentation-scaffold.md) |
| Review the documentation pilot | [Pilot evaluation](./reports/CR-IS-CAT-01G-pilot-evaluation-2026-12-04.md) |
| Understand catalogue changes | [Change requests](./change-requests/README.md) and [CHANGELOG](./CHANGELOG.md) |

---

## 12. Version and identity notes

The following identifiers and versions refer to different architectural concerns and must not be conflated:

- `dea:InformationSystemFunction` is the canonical metamodel entity.
- `dea:entity-information-system-function` is the OpenDEAM-local allocation identifier.
- `ISF` is the class alias used by the catalogue and Metamodel Explorer.
- `1.0.0` is the metamodel schema version referenced by the catalogue schemas.
- `v0.7.0` is the OpenDEAM allocation source recorded in the metamodel pointer.
- `v1-alpha` is the catalogue record directory/version line.
- Individual `function.yaml` files carry their own record versions.
- The GitHub repository's current name remains the legacy slug until the approved rename is completed.

The pointer is generated from the OpenDEAM root-model allocation and must not be hand-edited. Allocation changes follow the root-model governance process.

