#!/usr/bin/env python3
"""Pure-stdlib unit test suite for the frm-falsified-maybes registry.

Verifies license integrity, flat directory policy, registry metadata and
attribution strings, top-page word budgets, leak hygiene, and SHA-256
checksums.
"""
from __future__ import annotations

import json
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import verify_registry as VR  # noqa: E402


class TestFrmFalsifiedMaybes(unittest.TestCase):
    """Unit tests covering frm-falsified-maybes registry invariants."""

    def test_01_apache2_license(self) -> None:
        """Verify LICENSE exists and matches the verbatim Apache-2.0 hash."""
        lic = ROOT / "LICENSE"
        self.assertTrue(lic.is_file())
        self.assertEqual(VR.sha256_file(lic), VR.APACHE2_SHA256)

    def test_02_thin_links_only_no_subdirs(self) -> None:
        """Verify no subdirectories exist besides .git."""
        subdirs = [
            path.name
            for path in ROOT.iterdir()
            if path.is_dir() and path.name != ".git"
        ]
        self.assertEqual(subdirs, [])

    def test_03_registry_entries_and_vivien_credit(self) -> None:
        """Verify REGISTRY.json IDs, flags, and required Markdown credits."""
        reg = json.loads(
            (ROOT / "REGISTRY.json").read_text(encoding="utf-8")
        )
        self.assertIs(reg["certifies_zero_unknowns"], False)
        self.assertTrue(reg["thin_links_only"])
        self.assertEqual(
            [entry["id"] for entry in reg["entries"]],
            ["PRIOR_P01", "FM-01", "FM-02", "FM-03", "FM-04"],
        )
        for md_name in ("README.md", "TOP_PAGE_SUMMARY.md"):
            txt = (ROOT / md_name).read_text(encoding="utf-8")
            self.assertIn("Vivien Cheng", txt)
            self.assertIn("Stanford Hazy Research", txt)
            self.assertIn("certifies_zero_unknowns: false", txt)

    def test_04_word_budget_leaks_and_checksums(self) -> None:
        """Verify full verifier report passes word, leak, and hash checks."""
        rep = VR.verify_all(ROOT)
        self.assertTrue(rep["passed"], f"Verification failed: {rep}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
