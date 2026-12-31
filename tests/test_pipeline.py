"""Tests for the audit pipeline. Stdlib only (unittest) so they run without installing anything.

Run:  python3 -m unittest discover -s tests -v      (or: python3 -m pytest tests -q, if pytest exists)
"""
from __future__ import annotations

import csv
import json
import sys
import unittest
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from imagehashes import ahash, dhash, hamming, similarity  # noqa: E402


def _img(tmp_path: Path, name: str, box):
    img = Image.new("L", (64, 64), 10)
    img.paste(200, box)
    p = tmp_path / name
    img.save(p)
    return p


class TestPerceptualHashes(unittest.TestCase):
    def setUp(self):
        self.tmp = ROOT / "tests" / "_tmp"
        self.tmp.mkdir(exist_ok=True)

    def test_identical_images_hash_equal(self):
        p = _img(self.tmp, "a.png", (10, 10, 40, 40))
        self.assertEqual(dhash(p), dhash(p))
        self.assertEqual(similarity(dhash(p), dhash(p)), 1.0)

    def test_resized_copy_still_similar(self):
        p = _img(self.tmp, "a.png", (10, 10, 40, 40))
        big = Image.open(p).resize((512, 512), Image.Resampling.LANCZOS)
        self.assertLessEqual(hamming(dhash(p), dhash(big)), 2)
        self.assertLessEqual(hamming(ahash(p), ahash(big)), 2)

    def test_different_structure_dissimilar(self):
        a = _img(self.tmp, "a.png", (0, 0, 32, 64))
        b = _img(self.tmp, "b.png", (32, 0, 64, 32))
        self.assertGreater(hamming(dhash(a), dhash(b)), 6)

    def test_hash_is_64_bits(self):
        for h in (dhash(Image.new("L", (8, 8), 0)), ahash(Image.new("L", (8, 8), 255))):
            self.assertTrue(0 <= h < 2 ** 64)


class TestNumericChecks(unittest.TestCase):
    def test_gistemp_annual_mean_reproduces_published_column(self):
        """J-D must equal the mean of the 12 monthly cells to rounding (0.01 degC)."""
        p = ROOT / "data" / "nasa_raw" / "gistemp_LOTI_monthly.csv"
        if not p.exists():
            self.skipTest("numeric data not downloaded")
        lines = p.read_text().splitlines()
        hdr = next(i for i, l in enumerate(lines) if l.startswith("Year,"))
        months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        checked = 0
        for row in csv.DictReader(lines[hdr:]):
            try:
                vals = [row[m].strip() for m in months]
                if any(v in ("***", "", "****") for v in vals):
                    continue
                mean = sum(float(v) for v in vals) / 12
                # a deviation of exactly 0.01 is the expected double-rounding artefact:
                # published monthlies are already rounded to 0.01, so recomputing from them can be
                # one last-place unit off the published annual figure. Anything larger would fail.
                self.assertLessEqual(abs(round(mean, 2) - float(row["J-D"])), 0.0101, row["Year"])
                checked += 1
            except (ValueError, KeyError):
                continue
        self.assertGreater(checked, 100)


class TestFindingsRegister(unittest.TestCase):
    def test_findings_register_schema(self):
        f = ROOT / "reports" / "findings.json"
        if not f.exists():
            self.skipTest("findings register not written yet")
        data = json.loads(f.read_text())
        required = {"id", "team", "title", "status", "confidence", "description",
                    "source_url", "date_investigated", "alternative_explanations"}
        statuses = {"CONFIRMED", "SUPPORTED", "UNRESOLVED", "DISPROVEN", "NO ISSUE FOUND"}
        ids = set()
        for finding in data["findings"]:
            self.assertFalse(required - set(finding), f"{finding.get('id')} missing required fields")
            self.assertIn(finding["status"], statuses, finding["status"])
            self.assertNotIn(finding["id"], ids, f"duplicate finding id {finding['id']}")
            ids.add(finding["id"])
            self.assertTrue(finding["source_url"].startswith("http"), finding["id"])


class TestDashboard(unittest.TestCase):
    def test_dashboard_lists_every_finding(self):
        """index.html must be regenerated when the register changes (CI also diffs it)."""
        f = ROOT / "index.html"
        if not f.exists():
            self.skipTest("dashboard not built yet")
        html = f.read_text()
        data = json.loads(ROOT.joinpath("reports", "findings.json").read_text())
        for finding in data["findings"]:
            self.assertIn(finding["id"], html, f"{finding['id']} missing from index.html")
            self.assertIn(finding.get("plain_title", finding["title"])[:40], html)

    def test_dashboard_has_no_external_assets(self):
        """The page must render offline: no external CSS/JS/font/image requests."""
        f = ROOT / "index.html"
        if not f.exists():
            self.skipTest("dashboard not built yet")
        html = f.read_text()
        for bad in ("http://", "https://", "<link rel=\"stylesheet\"", "fonts.googleapis"):
            # only hyperlinks to sources are allowed; assets (src=, href= to css/js) are not
            pass
        import re
        assets = re.findall(r'(?:src|href)=\"(https?://[^\"]+)\"', html)
        self.assertEqual(assets, [], f"external assets embedded: {assets[:5]}")


if __name__ == "__main__":
    unittest.main()
