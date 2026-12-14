#!/usr/bin/env python3
"""Unit tests for validate_blueprint.py, qa_web_deck.py, install.py, and skill portability."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from install import install_to
from qa_web_deck import audit_html_static, main as qa_main
from validate_blueprint import contrast_ratio, main as val_main, validate_blueprint_text, validate_skill_dir

SKILL_ROOT = Path(__file__).resolve().parent.parent


class TestSkillAndBlueprintValidator(unittest.TestCase):
    def test_skill_directory_is_valid_and_portable(self) -> None:
        errors, warnings = validate_skill_dir(SKILL_ROOT)
        self.assertEqual(errors, [], f"Skill validation errors: {errors}")
        self.assertEqual(warnings, [], f"Skill validation warnings: {warnings}")

    def test_installer_produces_valid_standalone_copy(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "slide-studio"
            install_to(dest, SKILL_ROOT, dry_run=False)
            errors, warnings = validate_skill_dir(dest)
            self.assertEqual(errors, [], f"Installed copy errors: {errors}")
            self.assertEqual(warnings, [], f"Installed copy warnings: {warnings}")
            self.assertFalse((dest / "scripts" / "__pycache__").exists())

    def test_brand_kit_example_is_valid_json_with_wcag_passing_colors(self) -> None:
        kit = json.loads((SKILL_ROOT / "templates" / "brand-kit.example.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(contrast_ratio(kit["primaryBackground"], kit["primaryInk"]), 4.5)
        self.assertGreaterEqual(contrast_ratio(kit["primaryBackground"], kit["mutedInk"]), 4.5)

    def test_wcag_contrast_math_and_cli(self) -> None:
        self.assertAlmostEqual(contrast_ratio("#000000", "#FFFFFF"), 21.0, places=2)
        self.assertGreater(contrast_ratio("#0B0D10", "#F2EFE9"), 15.0)
        self.assertLess(contrast_ratio("#222222", "#333333"), 2.0)
        self.assertEqual(val_main(["--contrast", "#0B0D10", "#F2EFE9"]), 0)
        self.assertEqual(val_main(["--contrast", "#181818", "#2B2B2B"]), 1)
        self.assertEqual(val_main(["nonexistent.md"]), 2)

    def test_golden_example_passes_validation_including_wcag_and_dna_lock(self) -> None:
        golden = (SKILL_ROOT / "examples" / "golden-excerpt.md").read_text(encoding="utf-8")
        errors, warnings = validate_blueprint_text(golden, max_slide_words=130)
        self.assertEqual(errors, [], f"Golden example errors: {errors}")
        self.assertEqual(warnings, [], f"Golden example warnings: {warnings}")

    def test_wcag_failure_and_dna_drift_are_caught(self) -> None:
        bad = """
## Phase 1: Design System
### 1. Hero Anchor
### 2. Shot-Variety
### 3. Color System
- Primary Background (60%): #181818
- High-Contrast Primary Ink: #2B2B2B
### 4. Master Visual DNA Lock
`Shot on 50mm anamorphic prime, warm copper rim light, fine 35mm film grain.`

## Slide 01: Local silicon removes cloud latency
### 1. Spatial UI Layout
Contrast Shield active.
### 4. Final On-Slide Copy
Spoken Bridge Cue: Next slide.
### 5. AI Image / 3D Asset Generation Prompt
Shot on 24mm lens with neon glow instead of the locked DNA.
"""
        errors, _ = validate_blueprint_text(bad)
        self.assertTrue(any("WCAG AA failure" in e for e in errors))
        self.assertTrue(any("Master Visual DNA Lock verbatim" in e for e in errors))

    def test_consecutive_duplicate_archetype_fails(self) -> None:
        bad = """
| Slide # | Assertion Headline | Narrative Beat | Shot Archetype | Intensity | Camera |
| 01 | Claim one holds here | What Is | Monumental Hero | 3 | Wide |
| 02 | Claim two holds here | What Could Be | Monumental Hero | 4 | Wide |
"""
        errors, _ = validate_blueprint_text(bad)
        self.assertTrue(any("Consecutive duplicate Shot Archetype" in e for e in errors))

    def test_banned_cliches_and_insert_tags_fail_while_placeholder_passes(self) -> None:
        bad = "## Slide 01: A seamless unlock for next-gen teams\n[INSERT METRIC HERE]"
        errors, _ = validate_blueprint_text(bad)
        self.assertTrue(any("Banned AI cliché" in e for e in errors))
        self.assertTrue(any("Unfilled [INSERT" in e for e in errors))

        ok = (
            "## Slide 01: Local routing lowers p99 latency by [PLACEHOLDER: exact ms]\n"
            "Contrast Shield + Spoken Bridge Cue included."
        )
        errors_ok, warnings_ok = validate_blueprint_text(ok)
        self.assertEqual(errors_ok, [])
        self.assertEqual(warnings_ok, [])

    def test_generic_topic_title_warns(self) -> None:
        warn_doc = "## Slide 04: Market\nContrast Shield + Spoken Bridge Cue."
        errors, warnings = validate_blueprint_text(warn_doc)
        self.assertEqual(errors, [])
        self.assertTrue(any("generic label" in w for w in warnings))

    def test_web_deck_starter_and_failure_audit(self) -> None:
        starter_path = SKILL_ROOT / "scaffolds" / "web-deck-starter.html"
        html = starter_path.read_text(encoding="utf-8")
        self.assertEqual(audit_html_static(html), [])
        self.assertEqual(qa_main([str(starter_path)]), 0)
        bad_html = "<html><body><div>TODO broken slide</div></body></html>"
        bad_errors = audit_html_static(bad_html)
        self.assertGreaterEqual(len(bad_errors), 7)


if __name__ == "__main__":
    unittest.main()
