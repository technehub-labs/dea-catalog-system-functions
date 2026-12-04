#!/usr/bin/env python3
"""Validate legacy-compatible and current ISF entity README profiles."""
import argparse
import re
import sys
from pathlib import Path

import yaml

LEGACY_19 = (
    "1. Identity",
    "2. Definition",
    "3. Purpose and Responsibility",
    "4. Functional Scope",
    "5. Behavioural Specification",
    "6. Inputs",
    "7. Outputs",
    "8. Data and Event Interaction",
    "9. Composition and Dependencies",
    "10. Execution Characteristics",
    "11. Business Alignment",
    "12. Executing Components",
    "13. Non-Functional Characteristics",
    "14. Security and Governance",
    "15. Measurement and Observability",
    "16. Examples and Use Cases",
    "17. Limitations and Assumptions",
    "18. References",
    "19. Change History",
)

ENRICHED_22 = (
    "1. Identity and Classification",
    "2. Executive Introduction",
    "3. Business Purpose and Value",
    "4. Business Outcomes and Use Context",
    "5. Functional Definition",
    "6. Functional Responsibilities",
    "7. Functional Scope and Boundaries",
    "8. Behavioural Specification",
    "9. Functional Inputs",
    "10. Functional Outputs",
    "11. Data and Event Interactions",
    "12. Functional Composition and Dependencies",
    "13. Interfaces and Integration Considerations",
    "14. Execution Characteristics",
    "15. Business Capability and Process Alignment",
    "16. System and Component Realisation",
    "17. Non-Functional Requirements",
    "18. Security, Privacy and Governance",
    "19. Operational Measurement and Observability",
    "20. Procurement and RFQ Specification",
    "21. Verification and Acceptance Criteria",
    "22. Evidence, References and Change History",
)

PROFILES = (
    ("CR-IS-CAT-01E enriched (22-section)", ENRICHED_22),
    ("CR-IS-CAT-01B legacy-compatible (19-section)", LEGACY_19),
)

TICK = r"\x60"
CANONICAL_ID_PATTERNS = (
    re.compile(r"(?m)^\s*-\s*Canonical ID:\s*" + TICK + r"([^" + TICK + r"]+)" + TICK + r"\s*$"),
    re.compile(r"(?m)^\s*\|\s*Canonical ID\s*\|\s*" + TICK + r"([^" + TICK + r"]+)" + TICK + r"\s*\|\s*$"),
)
DECOMPOSITION_PATTERNS = (
    re.compile(r"(?m)^\s*-\s*Decomposition Level:\s*([A-Z]\d+)\b"),
    re.compile(r"(?m)^\s*\|\s*Decomposition(?: Level)?\s*\|\s*([A-Z]\d+)\b[^|]*\|"),
)


def extract_section_headings(content: str) -> set[str]:
    """Return level-two Markdown headings without their hash prefixes."""
    return {
        match.group(1).strip()
        for line in content.splitlines()
        if (match := re.match(r"^##\s+(.+?)\s*#*\s*$", line))
    }


def extract_values(content: str, patterns: tuple[re.Pattern, ...]) -> list[str]:
    values = []
    for pattern in patterns:
        values.extend(pattern.findall(content))
    return values


def validate_readme(
    content: str,
    expected_function_id: str,
    expected_decomposition_level: str,
) -> tuple[str | None, list[str]]:
    """Return the matching profile and any conformance errors."""
    headings = extract_section_headings(content)
    profile = None
    missing_by_profile = []
    for name, required in PROFILES:
        missing = [heading for heading in required if heading not in headings]
        missing_by_profile.append((len(missing), name, missing))
        if not missing:
            profile = name
            break

    errors = []
    if profile is None:
        _, closest_name, closest_missing = min(missing_by_profile, key=lambda item: item[0])
        preview = ", ".join(closest_missing[:5])
        errors.append(
            f"README does not satisfy a complete supported section profile; "
            f"closest is {closest_name}, missing {len(closest_missing)} heading(s): {preview}"
        )

    canonical_ids = extract_values(content, CANONICAL_ID_PATTERNS)
    if not canonical_ids:
        errors.append("README has no canonical ID in a supported identity presentation")
    elif expected_function_id not in canonical_ids or any(
        value != expected_function_id for value in canonical_ids
    ):
        errors.append(
            f"README canonical ID value(s) {canonical_ids!r} do not agree with "
            f"function.yaml ID {expected_function_id!r}"
        )

    decomposition_levels = extract_values(content, DECOMPOSITION_PATTERNS)
    if not decomposition_levels:
        errors.append("README has no decomposition level in a supported identity presentation")
    elif expected_decomposition_level not in decomposition_levels or any(
        value != expected_decomposition_level for value in decomposition_levels
    ):
        errors.append(
            f"README decomposition level value(s) {decomposition_levels!r} do not agree with "
            f"function.yaml decomposition_level {expected_decomposition_level!r}"
        )

    return profile, errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="Repository root (defaults to this script's parent repository)",
    )
    args = parser.parse_args()
    root = args.root.resolve()
    function_files = sorted((root / "entities").glob("v*/domains/*/functions/*/function.yaml"))
    if not function_files:
        print(f"ERROR: no function.yaml records found beneath {root / 'entities'}")
        return 1

    counts = {name: 0 for name, _ in PROFILES}
    errors = []
    for function_path in function_files:
        readme_path = function_path.with_name("README.md")
        if not readme_path.is_file():
            errors.append(f"{readme_path}: README.md missing")
            continue
        try:
            record = yaml.safe_load(function_path.read_text(encoding="utf-8"))
            expected_id = record.get("id") if isinstance(record, dict) else None
            expected_level = record.get("decomposition_level") if isinstance(record, dict) else None
            if not expected_id:
                errors.append(f"{function_path}: canonical id missing")
                continue
            if not expected_level:
                errors.append(f"{function_path}: decomposition_level missing")
                continue
            content = readme_path.read_text(encoding="utf-8")
            profile, validation_errors = validate_readme(content, expected_id, expected_level)
        except (OSError, yaml.YAMLError) as exc:
            errors.append(f"{function_path}: unable to read or parse record/documentation: {exc}")
            continue

        if profile:
            counts[profile] += 1
        for error in validation_errors:
            errors.append(f"{readme_path}: {error}")

    print(f"Function records checked: {len(function_files)}")
    for name, count in counts.items():
        print(f"{name}: {count}")
    print(f"Conformance errors: {len(errors)}")
    for error in errors:
        print(f"FAIL: {error}")
    if errors:
        return 1
    print("OK: README section, canonical identity and decomposition checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
