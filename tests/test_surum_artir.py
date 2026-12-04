"""scripts/surum_artir.py için birim testleri (geçici dosyalar)."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import surum_artir  # noqa: E402

SKILL = ("---\nname: pazarlama-mevzuati\ndescription: x\nmetadata:\n  version: 1.4.0\n"
         "  upstream_skill: null\n---\nGövde 1.4.0 burada değişmez.\n")

CHANGELOG = ("# Changelog\n\n## [Unreleased]\n\n### Eklenenler\n- Eski madde.\n\n"
             "### Değiştirilenler\n- Var olan.\n\n## [1.0.0] - 2026-12-01\n\n### Değiştirilenler\n- Eski sürüm.\n")


class SurumArtirTest(unittest.TestCase):
    def setUp(self):
        self._t = tempfile.TemporaryDirectory()
        self.kok = Path(self._t.name)
        self.addCleanup(self._t.cleanup)

    def yaz(self, ad, metin, newline="\n"):
        yol = self.kok / ad
        yol.write_bytes(metin.replace("\n", newline).encode("utf-8"))
        return yol

    def test_yama_artir(self):
        yol = self.yaz("SKILL.md", SKILL)
        self.assertEqual(surum_artir.yama_artir(yol), "1.4.1")
        self.assertEqual(yol.read_text(encoding="utf-8"), SKILL.replace("version: 1.4.0", "version: 1.4.1"))

    def test_surum_yoksa_hata(self):
        yol = self.yaz("SKILL.md", "---\nname: x\n---\nGövde\n")
        with self.assertRaises(ValueError):
            surum_artir.yama_artir(yol)

    def test_changelog_var_olan_basliga_ekler(self):
        yol = self.yaz("CHANGELOG.md", CHANGELOG)
        surum_artir.changelog_ekle(yol, "Değiştirilenler", "Yeni madde.")
        metin = yol.read_text(encoding="utf-8")
        self.assertIn("### Değiştirilenler\n- Var olan.\n- Yeni madde.\n", metin)
        self.assertEqual(metin.count("Yeni madde."), 1)
        self.assertIn("## [1.0.0] - 2026-12-01\n\n### Değiştirilenler\n- Eski sürüm.\n", metin)

    def test_changelog_baslik_yoksa_olusturur(self):
        yol = self.yaz("CHANGELOG.md", CHANGELOG)
        surum_artir.changelog_ekle(yol, "Düzeltilenler", "Düzeltme.")
        metin = yol.read_text(encoding="utf-8")
        self.assertIn("## [Unreleased]\n\n### Düzeltilenler\n- Düzeltme.\n\n### Eklenenler", metin)

    def test_crlf_korunur(self):
        yol = self.yaz("SKILL.md", SKILL, newline="\r\n")
        surum_artir.yama_artir(yol)
        ham = yol.read_bytes()
        self.assertIn(b"version: 1.4.1\r\n", ham)
        self.assertNotIn(b"\n", ham.replace(b"\r\n", b""))
        cl = self.yaz("CHANGELOG.md", CHANGELOG, newline="\r\n")
        surum_artir.changelog_ekle(cl, "Değiştirilenler", "Yeni madde.")
        ham = cl.read_bytes()
        self.assertIn(b"- Yeni madde.\r\n", ham)
        self.assertNotIn(b"\n", ham.replace(b"\r\n", b""))


if __name__ == "__main__":
    unittest.main()
