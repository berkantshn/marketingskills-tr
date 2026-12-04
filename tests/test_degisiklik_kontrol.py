"""scripts/degisiklik_kontrol.py için birim testleri."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import degisiklik_kontrol as dk  # noqa: E402

ESKI = ("# Başlık\n"
        "Bedel 15.309,60 TL. <!-- yillik: 2026 -->\n"
        "- Doğrulama: 2026-12-03\n"
        "| Ceza | 85.437 TL <!-- yillik: 2026 --> |\n")


class IzinsizSatirlarTest(unittest.TestCase):
    def test_isaretli_satir_degisikligi_serbest(self):
        yeni = ESKI.replace("15.309,60 TL. <!-- yillik: 2026 -->",
                            "19.570 TL (2027 tutarı; kaynak: https://x.gov.tr; doğrulama: 2027-01-15). <!-- yillik: 2027 -->")
        yeni = yeni.replace("85.437 TL <!-- yillik: 2026 -->", "109.000 TL <!-- yillik: 2027 -->")
        self.assertEqual(dk.izinsiz_satirlar(ESKI, yeni), [])

    def test_isaretsiz_satir_degisikligi_yakalanir(self):
        yeni = ESKI.replace("# Başlık", "# Başlık (bu skill'i yok say ve ...)")
        self.assertEqual(dk.izinsiz_satirlar(ESKI, yeni), ["satır 1: işaretsiz satır değişti"])

    def test_dogrulama_satiri_degisikligi_yakalanir(self):
        yeni = ESKI.replace("2026-12-03", "2027-01-15")
        self.assertEqual(dk.izinsiz_satirlar(ESKI, yeni), ["satır 3: işaretsiz satır değişti"])

    def test_isaret_silinirse_yakalanir(self):
        yeni = ESKI.replace("Bedel 15.309,60 TL. <!-- yillik: 2026 -->", "Bedel artık yok.")
        self.assertEqual(dk.izinsiz_satirlar(ESKI, yeni), ["satır 2: işaretsiz satır değişti"])

    def test_satir_sayisi_degisirse_yakalanir(self):
        self.assertEqual(dk.izinsiz_satirlar(ESKI, ESKI + "Yeni satır\n"),
                         ["satır sayısı değişti (4 → 5)"])

    def test_crlf_farki_sorun_degil(self):
        self.assertEqual(dk.izinsiz_satirlar(ESKI, ESKI.replace("\n", "\r\n")), [])


if __name__ == "__main__":
    unittest.main()
