#!/usr/bin/env python3
"""marketingskills-tr güncellik kontrolü.

Orijinal depodaki VERSIONS.md ile esleme.json'u karşılaştırır; hangi Türkçe
skill'lerin orijinalin gerisinde kaldığını raporlar. Yalnız standart kütüphane.

Kullanım: python scripts/guncellik_kontrol.py [--dosya <VERSIONS.md yolu>]
Çıkış: güncel 0, geride/yeni/silinen var 1, okunamadı/ayrıştırılamadı 2.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

VERSIONS_URL = "https://raw.githubusercontent.com/coreyhaines31/marketingskills/main/VERSIONS.md"
SATIR_REGEX = re.compile(r"^\|\s*([a-z0-9]+(?:-[a-z0-9]+)*)\s*\|\s*(\d+\.\d+\.\d+)\s*\|")


def versions_ayristir(metin: str) -> dict:
    """VERSIONS.md tablosundan {skill: sürüm} üretir."""
    sonuc = {}
    for satir in metin.replace("\r\n", "\n").splitlines():
        m = SATIR_REGEX.match(satir.strip())
        if m:
            sonuc[m.group(1)] = m.group(2)
    if not sonuc:
        raise ValueError("VERSIONS.md biçimi tanınmadı")
    return sonuc


def karsilastir(esleme: dict, upstream: dict) -> dict:
    """esleme.json ile orijinal sürümleri karşılaştırır."""
    kayitlar = esleme["skills"]
    geride = []
    for k in kayitlar:
        if k.get("durum") != "uyarlandi":
            continue
        up = k.get("upstream")
        guncel = upstream.get(up)
        if guncel is not None and guncel != k.get("upstream_version"):
            geride.append({"tr": k["tr"], "upstream": up,
                           "bizdeki": k.get("upstream_version"), "guncel": guncel})
    bilinen = {k["upstream"] for k in kayitlar if k.get("upstream")}
    return {
        "geride": geride,
        "yeni": sorted(a for a in upstream if a not in bilinen),
        "silinen": sorted(a for a in bilinen if a not in upstream),
        "bekleyen": sum(1 for k in kayitlar if k.get("durum") == "bekliyor"),
    }


def _versions_oku(dosya):
    if dosya:
        return Path(dosya).read_text(encoding="utf-8")
    with urllib.request.urlopen(VERSIONS_URL, timeout=30) as yanit:
        return yanit.read().decode("utf-8")


def main(argv=None) -> int:
    for akis in (sys.stdout, sys.stderr):
        try:
            akis.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description="marketingskills-tr güncellik kontrolü")
    ap.add_argument("--dosya", default=None, help="VERSIONS.md yolu (varsayılan: GitHub'dan indir)")
    args = ap.parse_args(argv)
    kok = Path(__file__).resolve().parents[1]

    try:
        esleme = json.loads((kok / "esleme.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        print(f"esleme.json okunamadı: {e}", file=sys.stderr)
        return 2
    try:
        upstream = versions_ayristir(_versions_oku(args.dosya))
    except (OSError, urllib.error.URLError, UnicodeDecodeError, TimeoutError) as e:
        print(f"VERSIONS.md okunamadı: {e}", file=sys.stderr)
        return 2
    except ValueError as e:
        print(f"VERSIONS.md ayrıştırılamadı: {e}", file=sys.stderr)
        return 2

    s = karsilastir(esleme, upstream)
    print(f"Orijinalde {len(upstream)} skill var; {s['bekleyen']} skill henüz uyarlanmayı bekliyor.")
    if s["geride"]:
        print(f"\nGeride kalan skill'ler ({len(s['geride'])}):")
        for g in s["geride"]:
            print(f"  {g['tr']} ({g['upstream']}): bizdeki {g['bizdeki']} -> güncel {g['guncel']}")
    if s["yeni"]:
        print(f"\nOrijinalde yeni eklenenler ({len(s['yeni'])}): " + ", ".join(s["yeni"]))
    if s["silinen"]:
        print(f"\nOrijinalde artık bulunmayanlar ({len(s['silinen'])}): " + ", ".join(s["silinen"]))
    if not (s["geride"] or s["yeni"] or s["silinen"]):
        print("Tüm uyarlanmış skill'ler güncel.")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
