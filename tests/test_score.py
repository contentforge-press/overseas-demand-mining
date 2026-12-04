#!/usr/bin/env python3
"""Smoke tests for score.py — run with: python3 -m unittest discover -s tests"""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import score  # noqa: E402


def row(**overrides):
    base = {
        "id": "T1",
        "name": "test",
        "pain": "4.5",
        "wtp": "4.5",
        "reach": "4",
        "leverage": "4.5",
        "gap": "3",
        "risk": "4",
        "evidence_count": "18",
        "notes": "",
    }
    base.update(overrides)
    return base


class ScoreRowTests(unittest.TestCase):
    def test_prioritize(self):
        result = score.score_row(row(), 2, 5)
        self.assertEqual(result["score"], 4.22)
        self.assertEqual(result["verdict"], "PRIORITIZE")

    def test_watch(self):
        result = score.score_row(row(pain="3.5", wtp="3", reach="3.5", leverage="4", gap="2.5", risk="4"), 2, 5)
        self.assertEqual(result["score"], 3.4)
        self.assertEqual(result["verdict"], "WATCH")

    def test_drop(self):
        result = score.score_row(row(pain="2", wtp="2", reach="2", leverage="2", gap="2", risk="2"), 2, 5)
        self.assertEqual(result["score"], 2.0)
        self.assertEqual(result["verdict"], "DROP")

    def test_insufficient_evidence_caps_verdict(self):
        result = score.score_row(row(evidence_count="2"), 2, 5)
        self.assertEqual(result["verdict"], "INSUFFICIENT_EVIDENCE")

    def test_out_of_range_raises(self):
        with self.assertRaises(ValueError):
            score.score_row(row(pain="6"), 2, 5)

    def test_non_numeric_raises(self):
        with self.assertRaises(ValueError):
            score.score_row(row(wtp="high"), 2, 5)

    def test_missing_column_raises(self):
        import tempfile

        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8") as handle:
            handle.write("id,name,pain\nX,test,4\n")
            path = Path(handle.name)
        try:
            with self.assertRaises(ValueError):
                score.load(path)
        finally:
            path.unlink(missing_ok=True)


if __name__ == "__main__":
    unittest.main()
