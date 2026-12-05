#!/usr/bin/env python3
"""Ortak "Cevap biçimi" bloğunu bütün skill'lerin SKILL.md dosyasına ekler veya günceller.

Blok metni `scripts/dogrula.py` içindeki CEVAP_BICIMI_BLOGU sabitindedir. Blok, frontmatter
sonrasında gövdenin ilk `## ` başlığının hemen önüne gelir (kod bloğundaki satırlar sayılmaz);
gövdede başlık yoksa atıf satırından önce eklenir. Zaten varsa eskisi yenisiyle değişir, blok
çoğalmaz. Satır sonu (LF/CRLF) korunur.

Kullanım: python scripts/cevap_bicimi_ekle.py [--surum-artir]
`--surum-artir`: bloğu değişen her skill'in yama sürümünü bir artırır.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from dogrula import ATIF_ONEKLERI, CEVAP_BICIMI_BASLIGI, CEVAP_BICIMI_BLOGU  # noqa: E402
from surum_artir import yama_artir  # noqa: E402

KOK = Path(__file__).resolve().parents[1]


def _govde_basi(satirlar: list) -> int:
    """Frontmatter'dan sonraki ilk satırın dizini."""
    if satirlar and satirlar[0] == "---":
        for i in range(1, len(satirlar)):
            if satirlar[i] == "---":
                return i + 1
    return 0


def blok_yerlestir(metin: str) -> str:
    satir_sonu = "\r\n" if "\r\n" in metin else "\n"
    satirlar = metin.replace("\r\n", "\n").split("\n")
    blok = CEVAP_BICIMI_BLOGU.split("\n")

    # varsa eski bloğu (başlıktan bir sonraki "## " başlığına kadar) çıkar
    if CEVAP_BICIMI_BASLIGI in satirlar:
        bas = satirlar.index(CEVAP_BICIMI_BASLIGI)
        # blok bir sonraki "## " başlığında veya (başlık yoksa) atıf satırında biter
        son = next((i for i in range(bas + 1, len(satirlar))
                    if satirlar[i].startswith("## ") or satirlar[i].startswith(ATIF_ONEKLERI)),
                   len(satirlar))
        satirlar = satirlar[:bas] + satirlar[son:]
        while bas < len(satirlar) and bas > 0 and satirlar[bas - 1] == "" and satirlar[bas] == "":
            del satirlar[bas]

    # ilk gerçek "## " başlığı (kod bloğu dışında)
    hedef = None
    kod = False
    for i in range(_govde_basi(satirlar), len(satirlar)):
        if satirlar[i].lstrip().startswith("```"):
            kod = not kod
            continue
        if not kod and satirlar[i].startswith("## "):
            hedef = i
            break
    if hedef is None:
        # başlık yok: atıf satırından (son boş olmayan satır) önce
        hedef = max(i for i, s in enumerate(satirlar) if s.strip())
        if not satirlar[hedef].startswith(ATIF_ONEKLERI):
            hedef = len(satirlar)

    once = satirlar[:hedef]
    while once and once[-1] == "":
        once.pop()
    sonra = satirlar[hedef:]
    yeni = once + [""] + blok + [""] + sonra
    return satir_sonu.join(yeni)


def main(argv=None) -> int:
    for akis in (sys.stdout, sys.stderr):
        try:
            akis.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description="Ortak Cevap biçimi bloğunu SKILL.md dosyalarına yaz")
    ap.add_argument("--surum-artir", action="store_true", help="değişen skill'lerin yama sürümünü artır")
    args = ap.parse_args(argv)
    degisen = 0
    for skill_md in sorted((KOK / "skills").glob("*/SKILL.md")):
        eski = skill_md.read_bytes().decode("utf-8")
        yeni = blok_yerlestir(eski)
        if yeni != eski:
            skill_md.write_bytes(yeni.encode("utf-8"))
            if args.surum_artir:
                yama_artir(skill_md)
            degisen += 1
    print(f"{degisen} dosya güncellendi")
    return 0


if __name__ == "__main__":
    sys.exit(main())
