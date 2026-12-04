import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from validate_readme_conformance import ENRICHED_22, LEGACY_19, validate_readme


FUNCTION_ID = "dea:information-system-function-example"
TICK = chr(96)


def document(headings, identity):
    return (
        "# Example Function\n\n"
        + "\n".join(f"## {heading}" for heading in headings)
        + f"\n\n{identity}\n"
    )


class ReadmeConformanceTests(unittest.TestCase):
    def test_legacy_nineteen_section_profile_and_bullet_identity(self):
        identity = (
            f"- Canonical ID: {TICK}{FUNCTION_ID}{TICK}\n"
            "- Decomposition Level: F2 (parent function)"
        )
        profile, errors = validate_readme(document(LEGACY_19, identity), FUNCTION_ID, "F2")
        self.assertEqual(profile, "CR-IS-CAT-01B legacy-compatible (19-section)")
        self.assertEqual(errors, [])

    def test_enriched_twenty_two_section_profile_and_table_identity(self):
        identity = (
            f"| Canonical ID | {TICK}{FUNCTION_ID}{TICK} |\n"
            "| Decomposition | F4 leaf |"
        )
        profile, errors = validate_readme(document(ENRICHED_22, identity), FUNCTION_ID, "F4")
        self.assertEqual(profile, "CR-IS-CAT-01E enriched (22-section)")
        self.assertEqual(errors, [])

    def test_incomplete_profile_is_rejected(self):
        identity = f"| Canonical ID | {TICK}{FUNCTION_ID}{TICK} |\n| Decomposition | F4 leaf |"
        profile, errors = validate_readme(document(ENRICHED_22[:-1], identity), FUNCTION_ID, "F4")
        self.assertIsNone(profile)
        self.assertTrue(any("complete supported section profile" in error for error in errors))

    def test_mismatched_canonical_identity_is_rejected(self):
        identity = (
            f"| Canonical ID | {TICK}dea:information-system-function-other{TICK} |\n"
            "| Decomposition | F4 leaf |"
        )
        profile, errors = validate_readme(document(ENRICHED_22, identity), FUNCTION_ID, "F4")
        self.assertIsNotNone(profile)
        self.assertTrue(any("do not agree" in error for error in errors))

    def test_mismatched_decomposition_is_rejected(self):
        identity = (
            f"| Canonical ID | {TICK}{FUNCTION_ID}{TICK} |\n"
            "| Decomposition | F3 leaf |"
        )
        profile, errors = validate_readme(document(ENRICHED_22, identity), FUNCTION_ID, "F4")
        self.assertIsNotNone(profile)
        self.assertTrue(any("decomposition level value(s)" in error for error in errors))

    def test_conflicting_identity_presentations_are_rejected(self):
        identity = (
            f"- Canonical ID: {TICK}{FUNCTION_ID}{TICK}\n"
            f"| Canonical ID | {TICK}dea:information-system-function-other{TICK} |\n"
            "- Decomposition Level: F4 (leaf)\n"
            "| Decomposition | F4 leaf |"
        )
        profile, errors = validate_readme(document(ENRICHED_22, identity), FUNCTION_ID, "F4")
        self.assertIsNotNone(profile)
        self.assertTrue(any("do not agree" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
