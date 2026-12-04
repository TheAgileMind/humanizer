#!/usr/bin/env python3
"""Static checks for the Amazon Writing Standard Humanizer fork."""

from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = (ROOT / "SKILL.md").read_text(encoding="utf-8")
README = (ROOT / "README.md").read_text(encoding="utf-8")


class AmazonGuardrailTests(unittest.TestCase):
    def test_skill_has_amazon_leadership_rules(self) -> None:
        required = (
            "### Amazon leadership mode",
            "decision, business reason, size, and ask first",
            "Director-to-VP readers",
            "narrative paragraphs",
            "source and date",
            "active voice",
            "Define each acronym",
            "Move method detail to appendices",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, SKILL)

    def test_skill_forbids_invention(self) -> None:
        required = (
            "Never add facts, numbers, names, dates, owners, quotes, or claims.",
            "write `[TBD]` or ask for it",
            "Never supply a plausible detail",
            "source links, IDs, paths, code",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, SKILL)

    def test_old_invention_guidance_is_removed(self) -> None:
        forbidden = (
            "add a specific detail you know to be true",
            "Where the text is generic, add a specific detail",
            "it adds a specific detail it knows to be true",
        )
        combined = SKILL + "\n" + README
        for phrase in forbidden:
            with self.subTest(phrase=phrase):
                self.assertNotIn(phrase, combined)

    def test_detector_safe_purpose_and_attribution_remain(self) -> None:
        self.assertIn("does not try to get past AI detectors", README)
        self.assertIn("blader/humanizer", README)
        self.assertIn("MIT License", (ROOT / "LICENSE").read_text(encoding="utf-8"))

    def test_source_preservation_rules_remain(self) -> None:
        for phrase in ("frontmatter", "link targets", "code blocks", "data"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, SKILL + "\n" + README)


if __name__ == "__main__":
    unittest.main()
