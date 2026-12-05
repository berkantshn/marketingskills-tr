"""install.py için birim testleri (yalnız sentetik veri, geçici klasörler)."""
import json
import sys
import tempfile
import unittest
from unittest import mock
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

    def test_repo_klasoru_ve_alti_reddedilir(self):
        kendi = self.ev / "indirilen-paket"
        (kendi / "skills").mkdir(parents=True)
        self.assertIsNotNone(install.proje_dogrula(kendi, self.ev, kendi))
        self.assertIsNotNone(install.proje_dogrula(kendi / "skills", self.ev, kendi))

    def test_kardes_klasor_kabul(self):
        kendi = self.ev / "indirilen-paket"
        kendi.mkdir()
        proje = self.ev / "indirilen-paket-2"
        proje.mkdir()
        self.assertIsNone(install.proje_dogrula(proje, self.ev, kendi))

    def test_varsayilan_kendi_klasor_gercek_repo(self):
        self.assertIsNotNone(install.proje_dogrula(install.KENDI_KLASOR, self.ev))


class ProjeSecTesti(unittest.TestCase):
    def test_arguman_verilirse_kullanilir(self):
        self.assertEqual(install._proje_sec("abc"), Path("abc"))

    def test_bos_cevap_reddedilir(self):
        with mock.patch.object(sys.stdin, "isatty", return_value=True),                 mock.patch("builtins.input", return_value="  "):
            self.assertIsNone(install._proje_sec(None))

    def test_yol_yazilirsa_kabul(self):
        with mock.patch.object(sys.stdin, "isatty", return_value=True),                 mock.patch("builtins.input", return_value='"C:/x/y"'):
            self.assertEqual(install._proje_sec(None), Path("C:/x/y"))

    def test_etkilesimsizde_reddedilir(self):
        with mock.patch.object(sys.stdin, "isatty", return_value=False):
            self.assertIsNone(install._proje_sec(None))


class GuncellemeTesti(unittest.TestCase):
    def test_ozet_ayni_surum(self):
        self.assertIn("Zaten güncel", install.guncelleme_ozeti("abc123", "abc123"))

    def test_ozet_yeni_surum(self):
        ozet = install.guncelleme_ozeti("abc123", "def456")
        self.assertIn("Güncellendi", ozet)
        self.assertIn("abc123 -> def456", ozet)

    def test_ozet_surum_okunamadi(self):
        self.assertIn("okunamadı", install.guncelleme_ozeti("abc123", None))

    def test_guncelle_iki_komutu_sirayla_calistirir(self):
        cagrilar = []

        klasorler = []

        def sahte_run(cmd, timeout=300, cwd=None):
            cagrilar.append(cmd)
            klasorler.append(cwd)
            return True, ""

        yeni = {"id": install.PLUGIN_ID, "version": "def456"}
        with mock.patch.object(install, "run", sahte_run),                 mock.patch.object(install, "_kurulu_mu", return_value=yeni):
            ok, ozet = install.guncelle("claude", Path("p"), {"version": "abc123"})
        self.assertTrue(ok)
        # Proje kapsamlı katalog, iki komutta da proje klasöründen yönetilir
        self.assertEqual(klasorler, [Path("p"), Path("p")])
        self.assertEqual(cagrilar[0][1:], ["plugin", "marketplace", "update", "marketingskills-tr"])
        self.assertEqual(cagrilar[1][1:], ["plugin", "update", "pazarlama@marketingskills-tr",
                                           "--scope", "project", "-y"])
        self.assertIn("abc123 -> def456", ozet)

    def test_katalog_yenilenemezse_durur(self):
        cagrilar = []

        def sahte_run(cmd, timeout=300, cwd=None):
            cagrilar.append(cmd)
            return False, "ağ yok"

        with mock.patch.object(install, "run", sahte_run):
            ok, ozet = install.guncelle("claude", Path("p"), {"version": "abc123"})
        self.assertFalse(ok)
        self.assertEqual(len(cagrilar), 1)
        self.assertIn("HATA", ozet)


class KatalogEkliMiTesti(unittest.TestCase):
    def test_listeyi_proje_klasorunden_okur(self):
        klasorler = []

        def sahte_run_json(cmd, cwd=None):
            klasorler.append(cwd)
            return [{"name": install.KATALOG_AD}]

        with mock.patch.object(install, "run_json", sahte_run_json):
            self.assertTrue(install._katalog_ekli_mi("claude", Path("p")))
        self.assertEqual(klasorler, [Path("p")])

    def test_katalog_yoksa_false(self):
        with mock.patch.object(install, "run_json", return_value=[{"name": "baska"}]):
            self.assertFalse(install._katalog_ekli_mi("claude", Path("p")))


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



class SkillButcesiTesti(unittest.TestCase):
    """Skill listesi bütçesi (skillListingBudgetFraction) yalnız kurulan projeye yazılır."""

    def setUp(self):
        self._gecici = tempfile.TemporaryDirectory()
        self.addCleanup(self._gecici.cleanup)
        self.dosya = Path(self._gecici.name) / ".claude" / "settings.json"

    def yaz(self, veri):
        self.dosya.parent.mkdir(parents=True, exist_ok=True)
        self.dosya.write_text(json.dumps(veri), encoding="utf-8")

    def oku(self):
        return json.loads(self.dosya.read_text(encoding="utf-8"))

    def test_butce_eklenir(self):
        self.assertEqual(install.ayarlara_skill_butcesi_yaz(self.dosya), "eklendi")
        self.assertEqual(self.oku(), {"skillListingBudgetFraction": 0.03})

    def test_butce_yuksek_deger_korunur(self):
        self.yaz({"skillListingBudgetFraction": 0.05})
        self.assertEqual(install.ayarlara_skill_butcesi_yaz(self.dosya), "zaten-var")
        self.assertEqual(self.oku()["skillListingBudgetFraction"], 0.05)

    def test_butce_dusuk_deger_yukseltilir(self):
        self.yaz({"skillListingBudgetFraction": 0.01})
        self.assertEqual(install.ayarlara_skill_butcesi_yaz(self.dosya), "eklendi")
        self.assertEqual(self.oku()["skillListingBudgetFraction"], 0.03)

    def test_butce_bozuk_json_dokunulmaz(self):
        self.dosya.parent.mkdir(parents=True)
        self.dosya.write_bytes(b"{bozuk")
        with self.assertRaises(ValueError):
            install.ayarlara_skill_butcesi_yaz(self.dosya)
        self.assertEqual(self.dosya.read_bytes(), b"{bozuk")

    def test_butce_diger_ayarlar_korunur(self):
        self.yaz({"permissions": {"allow": ["x"]}})
        install.ayarlara_skill_butcesi_yaz(self.dosya)
        self.assertEqual(self.oku(), {"permissions": {"allow": ["x"]}, "skillListingBudgetFraction": 0.03})

if __name__ == "__main__":
    unittest.main()
