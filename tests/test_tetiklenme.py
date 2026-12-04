"""scripts/tetiklenme_testi.py için birim testleri (Claude çağırmaz; örnek akış satırları)."""
import json
import sys
import unittest
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KOK / "scripts"))

import tetiklenme_testi as tt  # noqa: E402


def arac(ad, girdi):
    return json.dumps({"type": "assistant", "message": {"content": [
        {"type": "tool_use", "name": ad, "input": girdi}]}}, ensure_ascii=False)


SISTEM = json.dumps({"type": "system", "subtype": "init"})
METIN = json.dumps({"type": "assistant", "message": {"content": [{"type": "text", "text": "Merhaba"}]}})
SONUC = json.dumps({"type": "result", "result": "bitti"})


class AkisTest(unittest.TestCase):
    def test_ilk_pazarlama_skill_bulunur(self):
        akis = [SISTEM, METIN, arac("Skill", {"skill": "pazarlama:pazarlama-mevzuati"}),
                arac("Skill", {"skill": "pazarlama:sosyal-medya"})]
        self.assertEqual(tt.ilk_pazarlama_skill(akis), "pazarlama-mevzuati")

    def test_baska_skill_atlanir(self):
        akis = [arac("Skill", {"skill": "superpowers:brainstorming"}),
                arac("Read", {"file_path": "x"}),
                arac("Skill", {"skill": "pazarlama:fiyatlandirma"})]
        self.assertEqual(tt.ilk_pazarlama_skill(akis), "fiyatlandirma")

    def test_skill_yoksa_none(self):
        self.assertIsNone(tt.ilk_pazarlama_skill([SISTEM, METIN, SONUC]))

    def test_bozuk_satir_atlanir(self):
        akis = ["{bozuk", "", "[1, 2]", arac("Skill", {"skill": "pazarlama:video"})]
        self.assertEqual(tt.ilk_pazarlama_skill(akis), "video")


class DegerlendirmeTest(unittest.TestCase):
    def test_gecti_mi_coklu_beklenen(self):
        self.assertTrue(tt.gecti_mi(["pazarlama-mevzuati", "video"], "video"))
        self.assertFalse(tt.gecti_mi(["pazarlama-mevzuati"], "video"))
        self.assertFalse(tt.gecti_mi(["video"], None))

    def test_ozet_sayilar(self):
        sonuclar = [
            {"cumle": "a", "beklenen": ["video"], "acilan": "video", "gecti": True},
            {"cumle": "b", "beklenen": ["reklam-yonetimi"], "acilan": "reklam-kreatifi", "gecti": False},
            {"cumle": "c", "beklenen": ["reklam-yonetimi"], "acilan": "reklam-kreatifi", "gecti": False},
            {"cumle": "d", "beklenen": ["analitik"], "acilan": None, "gecti": False},
        ]
        metin = tt.ozet(sonuclar)
        self.assertIn("1/4 geçti", metin)
        self.assertIn("b → beklenen: reklam-yonetimi / açılan: reklam-kreatifi", metin)
        self.assertIn("d → beklenen: analitik / açılan: (hiçbiri)", metin)
        self.assertIn("reklam-yonetimi → reklam-kreatifi: 2", metin)


class SurecAgaciTest(unittest.TestCase):
    """Windows'ta claude.cmd durdurulunca içteki node süreci kalıyordu; ağacın tamamı durmalı."""

    def test_alt_surecler_de_durdurulur(self):
        import subprocess
        import time
        cocuk = "import time; time.sleep(60)"
        ebeveyn = ("import subprocess, sys, time; "
                   f"c = subprocess.Popen([sys.executable, '-c', {cocuk!r}]); "
                   "print(c.pid, flush=True); time.sleep(60)")
        surec = subprocess.Popen([sys.executable, "-c", ebeveyn], stdout=subprocess.PIPE, text=True,
                                 **tt.surec_secenekleri())
        cocuk_pid = int(surec.stdout.readline())
        tt.agaci_durdur(surec)
        self.assertIsNotNone(surec.poll())
        for _ in range(50):
            if not tt.surec_calisiyor(cocuk_pid):
                break
            time.sleep(0.1)
        self.assertFalse(tt.surec_calisiyor(cocuk_pid), "alt süreç hâlâ çalışıyor")


class EvalListesiTest(unittest.TestCase):
    def test_eval_listesi_tum_skilleri_kapsar(self):
        liste = json.loads((KOK / "evals" / "tetiklenme.json").read_text(encoding="utf-8"))
        skiller = {p.name for p in (KOK / "skills").iterdir() if p.is_dir()}
        beklenenler = set()
        for oge in liste:
            self.assertTrue(oge["cumle"].strip())
            self.assertTrue(oge["beklenen"])
            beklenenler.update(oge["beklenen"])
        self.assertEqual(beklenenler - skiller, set(), "geçersiz skill adı")
        self.assertEqual(skiller - beklenenler, set(), "listede cümlesi olmayan skill")


if __name__ == "__main__":
    unittest.main()
