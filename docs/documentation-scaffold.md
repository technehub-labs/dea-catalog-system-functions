# Information System Function documentation scaffold

This is an additive documentation layer. It does not replace or relocate the canonical `function.yaml` or existing entity `README.md`.

| Artefact | Authority |
|---|---|
| `function.yaml` | Canonical identity, definition, classification, decomposition and lifecycle |
| Entity `README.md` | Human-readable function explanation |
| Evidence register | Claim-to-source traceability and assessment |
| Requirements register | Derived, vendor-neutral requirement candidates |
| Architecture references | Explanatory references; relationship registry remains authoritative |
| Documentation manifest | Applicability and documentation state |
| Review history | Scope-limited documentation review events |

Install dependencies using `python -m pip install -r requirements-docs.txt`. Run the generator against one explicit entity directory for a dry run, then add `--apply` to write files. Existing files are never overwritten.

```bash
python3 scripts/generate_documentation_scaffold.py --target entities/v1-alpha/domains/<domain>/functions/<entity>
python3 scripts/generate_documentation_scaffold.py --target entities/v1-alpha/domains/<domain>/functions/<entity> --apply
python3 scripts/validate_documentation_scaffold.py
python3 -m unittest discover -s tests -p 'test_documentation_scaffold*.py'
```

The generator creates mandatory control files only. Conditional specifications, acceptance criteria, interfaces, dependencies, diagrams and examples require a positive applicability assessment and supporting material. Structural validity is not evidence credibility, semantic correctness, procurement readiness or proof of implementation. No catalogue-wide adoption is authorised by this tooling.

## README conformance profiles

Run \`python3 scripts/validate_readme_conformance.py\` to validate every function README against its adjacent canonical \`function.yaml\`.

The validator recognises two distinct profiles:

- **CR-IS-CAT-01E enriched:** all 22 required section headings and table presentations of Canonical ID and Decomposition Level. This is the current format for new and materially revised entity documentation.
- **CR-IS-CAT-01B legacy-compatible:** all 19 original section headings and the established Canonical ID and Decomposition Level bullets. This preserves existing catalogue documentation during the governed migration; it is not reported as enriched-current conformance.

A README must satisfy one complete profile and its canonical identity values must match the record. Partial profile mixtures and missing or conflicting identity declarations fail validation. Run the unit tests with \`python3 -m unittest discover -s tests -p 'test_*.py'\`.

