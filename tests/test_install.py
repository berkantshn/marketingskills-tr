"""install.py için birim testleri (yalnız sentetik veri, geçici klasörler)."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import install  # noqa: E402

BEKLENEN = {
    "extraKnownMarketplaces": {
        "marketingskills-tr": {
            "source": {"source": "github", "repo": "berkantshn/marketingskills-tr"},
            "autoUpdate": True,
        }
    }
}


class ProjeDogrulaTesti(unittest.TestCase):
    def setUp(self):
        self._gecici = tempfile.TemporaryDirectory()
        self.addCleanup(self._gecici.cleanup)
        self.ev = Path(self._gecici.name) / "ev"
        self.ev.mkdir()

    def test_bosluklu_turkce_yol_kabul(self):
        proje = self.ev / "Claude Code" / "Projem İş"
        proje.mkdir(parents=True)
        self.assertIsNone(install.proje_dogrula(proje, self.ev))

    def test_ev_klasoru_reddedilir(self):
        self.assertIsNotNone(install.proje_dogrula(self.ev, self.ev))

    def test_claude_klasoru_reddedilir(self):
        claude = self.ev / ".claude"
        (claude / "alt").mkdir(parents=True)
        self.assertIsNotNone(install.proje_dogrula(claude, self.ev))
        self.assertIsNotNone(install.proje_dogrula(claude / "alt", self.ev))

    def test_olmayan_yol_reddedilir(self):
        self.assertIsNotNone(install.proje_dogrula(self.ev / "yok", self.ev))

    def test_dosya_reddedilir(self):
        dosya = self.ev / "a.txt"
        dosya.write_text("x", encoding="utf-8")
        self.assertIsNotNone(install.proje_dogrula(dosya, self.ev))


class AyarlaraGuncellemeYazTesti(unittest.TestCase):
    def setUp(self):
        self._gecici = tempfile.TemporaryDirectory()
        self.addCleanup(self._gecici.cleanup)
        self.dosya = Path(self._gecici.name) / ".claude" / "settings.json"

    def oku(self):
        return json.loads(self.dosya.read_text(encoding="utf-8"))

    def test_ayar_yoksa_olusturur(self):
        self.assertEqual(install.ayarlara_guncelleme_yaz(self.dosya), "eklendi")
        self.assertEqual(self.oku(), BEKLENEN)

    def test_mevcut_ayarlar_korunur(self):
        self.dosya.parent.mkdir(parents=True)
        self.dosya.write_text(json.dumps({"permissions": {"allow": ["x"]}}), encoding="utf-8")
        install.ayarlara_guncelleme_yaz(self.dosya)
        veri = self.oku()
        self.assertEqual(veri["permissions"], {"allow": ["x"]})
        self.assertEqual(veri["extraKnownMarketplaces"], BEKLENEN["extraKnownMarketplaces"])

    def test_ikinci_kez_zaten_var(self):
        install.ayarlara_guncelleme_yaz(self.dosya)
        once = self.dosya.read_bytes()
        self.assertEqual(install.ayarlara_guncelleme_yaz(self.dosya), "zaten-var")
        self.assertEqual(self.dosya.read_bytes(), once)

    def test_bozuk_json_dokunulmaz(self):
        self.dosya.parent.mkdir(parents=True)
        self.dosya.write_bytes(b"{bozuk")
        with self.assertRaises(ValueError):
            install.ayarlara_guncelleme_yaz(self.dosya)
        self.assertEqual(self.dosya.read_bytes(), b"{bozuk")


if __name__ == "__main__":
    unittest.main()
