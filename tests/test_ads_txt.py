"""Regression checks: the site carries no advertising.

AdSense was removed on 25 December 2026 so the site needs no advertising
consent banner. These checks keep ad scripts and ads.txt from returning
unnoticed.

Run: python -m unittest discover -s tests -v
"""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class NoAdvertisingTests(unittest.TestCase):
    def test_no_ads_txt(self):
        self.assertFalse((ROOT / "ads.txt").exists())
        self.assertFalse((ROOT / "Ads.txt").exists())

    def test_homepage_has_no_adsense(self):
        homepage = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("adsbygoogle", homepage)
        self.assertNotIn("googlesyndication", homepage)
        self.assertNotIn("ca-pub-", homepage)


if __name__ == "__main__":
    unittest.main()
