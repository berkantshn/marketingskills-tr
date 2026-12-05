"""scripts/cevap_bicimi_ekle.py için birim testleri."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import cevap_bicimi_ekle as ce  # noqa: E402
import dogrula  # noqa: E402

BLOK = dogrula.CEVAP_BICIMI_BLOGU
ON = "---\nname: x\ndescription: y\n---\n\n# Başlık\n\nGiriş paragrafı.\n\n"
ATIF = "\n> Türkiye'ye özel skill. Made By FALCREB\n"


class BlokYerlestirTest(unittest.TestCase):
    def test_ilk_basliktan_once_eklenir(self):
        metin = ON + "## Başlamadan önce\n\nMetin.\n" + ATIF
        sonuc = ce.blok_yerlestir(metin)
        self.assertIn("Giriş paragrafı.\n\n" + BLOK + "\n\n## Başlamadan önce\n", sonuc)
        self.assertEqual(sonuc.count(BLOK), 1)

    def test_tekrar_calisinca_cogalmaz(self):
        metin = ON + "## Bölüm\n\nMetin.\n" + ATIF
        bir = ce.blok_yerlestir(metin)
        self.assertEqual(ce.blok_yerlestir(bir), bir)

    def test_eski_blok_guncellenir(self):
        eski_blok = "## Cevap biçimi (bütün skill'lerde ortak)\n\n- Eski kural."
        metin = ON + eski_blok + "\n\n## Bölüm\n\nMetin.\n" + ATIF
        sonuc = ce.blok_yerlestir(metin)
        self.assertNotIn("Eski kural.", sonuc)
        self.assertIn(BLOK + "\n\n## Bölüm\n", sonuc)
        self.assertEqual(sonuc.count("## Cevap biçimi"), 1)

    def test_basliksiz_govde(self):
        metin = ON + "Yalnız düz metin.\n" + ATIF
        sonuc = ce.blok_yerlestir(metin)
        self.assertIn(BLOK, sonuc)
        self.assertTrue(sonuc.rstrip("\n").endswith("> Türkiye'ye özel skill. Made By FALCREB"))
        # ikinci çalıştırma atıf satırını silmemeli ve hiçbir şeyi değiştirmemeli
        self.assertEqual(ce.blok_yerlestir(sonuc), sonuc)

    def test_kod_blogundaki_baslik_sayilmaz(self):
        metin = ON + "```\n## kod içi\n```\n\n## Gerçek\n\nMetin.\n" + ATIF
        sonuc = ce.blok_yerlestir(metin)
        self.assertIn("```\n## kod içi\n```\n\n" + BLOK + "\n\n## Gerçek\n", sonuc)

    def test_crlf_korunur(self):
        metin = (ON + "## Bölüm\n\nMetin.\n" + ATIF).replace("\n", "\r\n")
        sonuc = ce.blok_yerlestir(metin)
        self.assertNotIn("\n", sonuc.replace("\r\n", ""))
        self.assertIn(BLOK.replace("\n", "\r\n"), sonuc)


if __name__ == "__main__":
    unittest.main()
