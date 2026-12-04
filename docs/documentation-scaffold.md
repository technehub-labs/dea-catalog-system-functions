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
