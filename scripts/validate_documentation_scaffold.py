#!/usr/bin/env python3
"""Validate adopted scaffold structure and traceability; do not score evidence quality."""
import json
import sys
from pathlib import Path
import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT=Path(__file__).resolve().parents[1]
SCHEMA_DIR=ROOT/"schemas/documentation"
REQUIRED=["evidence/README.md","evidence/evidence-register.yaml","evidence/sources/README.md","specification/README.md","specification/requirements.yaml","architecture/README.md","architecture/interfaces.yaml","architecture/dependencies.yaml","architecture/diagrams/README.md","examples/README.md","governance/README.md","governance/documentation-manifest.yaml","governance/review-history.yaml"]
def main():
    names=["documentation-manifest.schema.json","evidence-register.schema.json","requirements-register.schema.json","architecture-references.schema.json"]
    schemas={name:json.loads((SCHEMA_DIR/name).read_text(encoding="utf-8")) for name in names}
    errors=[]; adopted=0
    for manifest_path in (ROOT/"entities").glob("v*/domains/*/functions/*/governance/documentation-manifest.yaml"):
        adopted+=1; entity=manifest_path.parents[1]; record_path=entity/"function.yaml"
        if not record_path.is_file(): errors.append(f"{manifest_path}: function.yaml missing"); continue
        record=yaml.safe_load(record_path.read_text(encoding="utf-8"))
        manifest=yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
        for error in Draft202012Validator(schemas[names[0]],format_checker=FormatChecker()).iter_errors(manifest):
            errors.append(f"{manifest_path}: {error.message}")
        if manifest.get("function_id")!=record.get("id"): errors.append(f"{manifest_path}: function_id mismatch")
        if str(manifest.get("function_version"))!=str(record.get("version")): errors.append(f"{manifest_path}: function_version mismatch")
        for relative in REQUIRED:
            if not (entity/relative).is_file(): errors.append(f"{entity}: required file missing: {relative}")
        for relative,schema_name in [("evidence/evidence-register.yaml",names[1]),("specification/requirements.yaml",names[2]),("architecture/interfaces.yaml",names[3]),("architecture/dependencies.yaml",names[3])]:
            path=entity/relative
            if not path.is_file(): continue
            data=yaml.safe_load(path.read_text(encoding="utf-8"))
            for error in Draft202012Validator(schemas[schema_name],format_checker=FormatChecker()).iter_errors(data):
                errors.append(f"{path}: {error.message}")
            if data.get("function_id")!=record.get("id"): errors.append(f"{path}: function_id mismatch")
            if relative.startswith("evidence/"):
                claim_ids={item["claim_id"] for item in data.get("claims",[])}
                evidence_ids={item["evidence_id"] for item in data.get("evidence",[])}
                for claim in data.get("claims",[]):
                    if not set(claim.get("evidence_ids",[]))<=evidence_ids: errors.append(f"{path}: unknown evidence reference in {claim['claim_id']}")
                for item in data.get("evidence",[]):
                    if not set(item.get("supports_claims",[]))<=claim_ids: errors.append(f"{path}: unknown claim reference in {item['evidence_id']}")
                    if item.get("confidence") is not None and not item.get("confidence_method"): errors.append(f"{path}: confidence requires confidence_method")
            if relative.startswith("specification/"):
                for requirement in data.get("requirements",[]):
                    if requirement.get("source_function_id")!=record.get("id"): errors.append(f"{path}: source function mismatch in {requirement['requirement_id']}")
    print(f"Adopted scaffolds: {adopted}\nStructural validation errors: {len(errors)}")
    for error in errors: print("ERROR:",error)
    return 1 if errors else 0
if __name__=="__main__": sys.exit(main())
