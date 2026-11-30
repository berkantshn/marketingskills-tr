"""scripts/guncellik_kontrol.py için birim testleri (yalnız sentetik veri)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import guncellik_kontrol as gk  # noqa: E402

ORNEK = """# Marketing Skills Versions

| Skill | Version | Last Updated |
|-------|---------|--------------|
| ab-testing | 2.0.7 | 2026-11-09 |
| ads | 2.7.9 | 2026-11-19 |
| aso | 2.1.0 | 2026-11-23 |
"""


def kayit(tr, up, surum, durum):
    return {"tr": tr, "upstream": up, "upstream_version": surum,
            "upstream_commit": None, "durum": durum, "faz": 1}


class GuncellikTesti(unittest.TestCase):
    def test_versions_ayristir(self):
        self.assertEqual(gk.versions_ayristir(ORNEK),
                         {"ab-testing": "2.0.7", "ads": "2.7.9", "aso": "2.1.0"})

    def test_bicim_bozuk_versions(self):
        with self.assertRaises(ValueError):
            gk.versions_ayristir("merhaba")

    def test_geride_kalan(self):
        esleme = {"skills": [
            kayit("fiyatlandirma", "pricing", "2.1.7", "uyarlandi"),
            kayit("reklam", "ads", None, "bekliyor"),
        ]}
        sonuc = gk.karsilastir(esleme, {"pricing": "2.1.8", "ads": "2.7.9"})
        self.assertEqual(sonuc["geride"], [{"tr": "fiyatlandirma", "upstream": "pricing",
                                            "bizdeki": "2.1.7", "guncel": "2.1.8"}])
        self.assertEqual(sonuc["bekleyen"], 1)

    def test_yeni_ve_silinen(self):
        esleme = {"skills": [
            kayit("eski", "eski-skill", None, "bekliyor"),
            kayit("ozel", None, None, "tr-ozel"),
        ]}
        sonuc = gk.karsilastir(esleme, {"yeni-skill": "1.0.0"})
        self.assertEqual(sonuc["yeni"], ["yeni-skill"])
        self.assertEqual(sonuc["silinen"], ["eski-skill"])

    def test_ag_hatasi_cikis_2(self):
        self.assertEqual(gk.main(["--dosya", "yok/olmayan/VERSIONS.md"]), 2)

    def test_url_hatasi_cikis_2(self):
        import urllib.error
        from unittest import mock
        with mock.patch("urllib.request.urlopen", side_effect=urllib.error.URLError("ağ yok")):
            self.assertEqual(gk.main([]), 2)


if __name__ == "__main__":
    unittest.main()
