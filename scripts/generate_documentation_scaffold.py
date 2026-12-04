#!/usr/bin/env python3
"""Dry-run-first, single-entity scaffold generator. Existing files are never overwritten."""
import argparse
import json
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
FILES = {
 "evidence/README.md": "# Evidence\nClaim-level sources for {{FUNCTION_NAME}}. Record precise locators, provenance, assessment and limitations.\n",
 "evidence/evidence-register.yaml": 'register_version: "1.0"\nfunction_id: "{{FUNCTION_ID}}"\nclaims: []\nevidence: []\n',
 "evidence/sources/README.md": "# Evidence sources\nPreserve only redistributable source artefacts. Record attribution, version, retrieval date, locator and licence constraints.\n",
 "specification/README.md": "# Specification and requirements\nDerived, vendor-neutral requirements for {{FUNCTION_NAME}}. Canonical semantics remain in function.yaml. Buyer-specific thresholds and supplier responses stay outside the catalogue.\n",
 "specification/requirements.yaml": 'register_version: "1.0"\nfunction_id: "{{FUNCTION_ID}}"\nassessment_status: not-assessed\nrequirements: []\n',
 "architecture/README.md": "# Architecture references\nExplanatory material only. Governed relationships remain authoritative in the relationship registry. Distinguish verified facts from assumptions.\n",
 "architecture/interfaces.yaml": 'register_version: "1.0"\nfunction_id: "{{FUNCTION_ID}}"\nreferences: []\n',
 "architecture/dependencies.yaml": 'register_version: "1.0"\nfunction_id: "{{FUNCTION_ID}}"\nreferences: []\n',
 "architecture/diagrams/README.md": "# Diagrams\nAdd only supported diagrams; label their source and whether verified or illustrative.\n",
 "examples/README.md": "# Examples\nIllustrative scenarios only. Do not invent canonical behaviour or relationships.\n",
 "governance/README.md": "# Documentation governance\nDocumentation applicability and review are independent of entity lifecycle.\n",
 "governance/documentation-manifest.yaml": 'manifest_version: "1.0"\nfunction_id: "{{FUNCTION_ID}}"\nfunction_version: "{{FUNCTION_VERSION}}"\ndocumentation_standard: CR-IS-CAT-01E\nscaffold_standard: CR-IS-CAT-01F\ngroups:\n  evidence: {state: pending, applicability: applicable, reason: "Evidence assessment pending."}\n  specification: {state: not-assessed, applicability: applicable, reason: "Requirement assessment pending."}\n  architecture: {state: not-assessed, applicability: not-assessed, reason: "Applicability not assessed."}\n  examples: {state: not-assessed, applicability: not-assessed, reason: "Applicability not assessed."}\n  governance: {state: pending, applicability: applicable, reason: "Scaffold governance initialised."}\nreview: {status: not-reviewed, reviewed_on: null, reviewer: null}\n',
 "governance/review-history.yaml": 'review_history_version: "1.0"\nfunction_id: "{{FUNCTION_ID}}"\nreviews: []\n'
}
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target",required=True,help="One entity directory containing function.yaml")
    parser.add_argument("--apply",action="store_true",help="Write files; otherwise perform a dry run")
    args=parser.parse_args()
    target=Path(args.target).resolve()
    try: target.relative_to(ROOT/"entities")
    except ValueError: parser.error("--target must be inside this repository's entities directory")
    record_path=target/"function.yaml"
    if not record_path.is_file(): parser.error("target does not contain function.yaml")
    record=yaml.safe_load(record_path.read_text(encoding="utf-8"))
    if not isinstance(record,dict) or not all(record.get(k) for k in ("id","name","version")):
        parser.error("function.yaml must contain id, name and version")
    values={"FUNCTION_ID":str(record["id"]),"FUNCTION_NAME":str(record["name"]),"FUNCTION_VERSION":str(record["version"])}
    created=[]; preserved=[]
    for relative,template in FILES.items():
        destination=target/relative
        if destination.exists(): preserved.append(relative); continue
        for key,value in values.items(): template=template.replace("{{"+key+"}}",value)
        created.append((relative,template))
    report={"target":str(target.relative_to(ROOT)),"mode":"apply" if args.apply else "dry-run","created":[p for p,_ in created],"preserved":preserved,"conflicts":[]}
    if args.apply:
        for relative,content in created:
            destination=target/relative
            if destination.exists(): report["conflicts"].append(relative); continue
            destination.parent.mkdir(parents=True,exist_ok=True)
            destination.write_text(content,encoding="utf-8")
    print(json.dumps(report,indent=2))
    if report["conflicts"]: raise SystemExit(1)
if __name__=="__main__": main()
