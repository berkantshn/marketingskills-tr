#!/usr/bin/env python3
"""Yıllık tutar iş akışında Claude'un yaptığı değişiklikleri mekanik olarak sınırlar.

Kural: Yalnız hem eski hem yeni hâlinde `<!-- yillik: YYYY -->` işareti bulunan satırlar
değişebilir ve dosyanın satır sayısı aynı kalmalıdır. Böylece işaretsiz bir satıra (ör. skill
talimatlarına) yapılan beklenmedik bir değişiklik, iki Claude çağrısı da kaçırsa PR'a giremez.

Kullanım: python scripts/degisiklik_kontrol.py <dosya>...
Dosyaları HEAD'deki hâlleriyle karşılaştırır; izinsiz değişiklik varsa yazdırır, çıkış kodu 1.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from dogrula import YILLIK_ISARET_REGEX  # noqa: E402


def izinsiz_satirlar(eski: str, yeni: str) -> list:
    """İzin verilmeyen değişikliklerin açıklamalarını döner (boş liste: sorun yok)."""
    eski_satirlar = eski.replace("\r\n", "\n").split("\n")
    yeni_satirlar = yeni.replace("\r\n", "\n").split("\n")
    if len(eski_satirlar) != len(yeni_satirlar):
        return [f"satır sayısı değişti ({len(eski_satirlar) - 1} → {len(yeni_satirlar) - 1})"]
    sorunlar = []
    for no, (e, y) in enumerate(zip(eski_satirlar, yeni_satirlar), start=1):
        if e == y:
            continue
        if not (YILLIK_ISARET_REGEX.search(e) and YILLIK_ISARET_REGEX.search(y)):
            sorunlar.append(f"satır {no}: işaretsiz satır değişti")
    return sorunlar


def main(argv=None) -> int:
    for akis in (sys.stdout, sys.stderr):
        try:
            akis.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    dosyalar = sys.argv[1:] if argv is None else argv
    hata = 0
    for dosya in dosyalar:
        eski = subprocess.run(["git", "show", f"HEAD:{dosya}"], capture_output=True, check=True).stdout
        yeni = Path(dosya).read_bytes()
        for sorun in izinsiz_satirlar(eski.decode("utf-8"), yeni.decode("utf-8")):
            print(f"{dosya}: {sorun}")
            hata += 1
    return 1 if hata else 0


if __name__ == "__main__":
    sys.exit(main())
