#!/usr/bin/env python3
"""Bir skill'in yama sürümünü artırır ve CHANGELOG.md [Unreleased] bölümüne madde ekler.

Yıllık tutar iş akışı (.github/workflows/yillik-tutarlar.yml) kullanır; elle de çalışır.
Yalnız standart kütüphane (Python 3.9+). Dosyaların satır sonu (LF/CRLF) korunur.

Kullanım:
  python scripts/surum_artir.py --skill skills/pazarlama-mevzuati/SKILL.md \
      --changelog CHANGELOG.md --bolum Değiştirilenler --madde "..."
Yeni sürümü ekrana yazar.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SURUM_SATIRI_REGEX = re.compile(r"^(\s+version:\s*)(\d+)\.(\d+)\.(\d+)(\s*)$", re.MULTILINE)


def _oku(yol: Path):
    """(LF'ye çevrilmiş metin, dosyanın satır sonu) döner."""
    ham = yol.read_bytes().decode("utf-8")
    satir_sonu = "\r\n" if "\r\n" in ham else "\n"
    return ham.replace("\r\n", "\n"), satir_sonu


def _yaz(yol: Path, metin: str, satir_sonu: str) -> None:
    yol.write_bytes(metin.replace("\n", satir_sonu).encode("utf-8"))


def yama_artir(skill_md: Path) -> str:
    """Frontmatter'daki `metadata.version` değerinin yama numarasını bir artırır."""
    metin, satir_sonu = _oku(skill_md)
    bitis = metin.find("\n---", 3)
    if not metin.startswith("---\n") or bitis == -1:
        raise ValueError(f"{skill_md}: frontmatter bulunamadı")
    on = metin[:bitis]
    m = SURUM_SATIRI_REGEX.search(on)
    if m is None:
        raise ValueError(f"{skill_md}: metadata.version bulunamadı")
    yeni = f"{m.group(2)}.{m.group(3)}.{int(m.group(4)) + 1}"
    on = on[:m.start()] + f"{m.group(1)}{yeni}{m.group(5)}" + on[m.end():]
    _yaz(skill_md, on + metin[bitis:], satir_sonu)
    return yeni


def changelog_ekle(changelog: Path, bolum: str, madde: str) -> None:
    """`## [Unreleased]` altındaki `### <bolum>` başlığının sonuna `- <madde>` ekler;
    başlık yoksa [Unreleased]'ın hemen altına oluşturur."""
    metin, satir_sonu = _oku(changelog)
    basla = metin.find("## [Unreleased]")
    if basla == -1:
        raise ValueError(f"{changelog}: [Unreleased] bölümü yok")
    govde_basi = metin.index("\n", basla) + 1
    sonraki = metin.find("\n## ", govde_basi)
    govde_sonu = len(metin) if sonraki == -1 else sonraki + 1
    govde = metin[govde_basi:govde_sonu]
    baslik = f"### {bolum}\n"
    i = govde.find(baslik)
    if i == -1:
        govde = "\n" + baslik + f"- {madde}\n" + govde
    else:
        alt_basi = i + len(baslik)
        alt_sonu = govde.find("\n### ", alt_basi)
        alt_sonu = len(govde) if alt_sonu == -1 else alt_sonu + 1
        alt = govde[alt_basi:alt_sonu]
        dolu = alt.rstrip("\n")
        kuyruk = alt[len(dolu):]  # alt bölümün sonundaki boş satırlar korunur
        if dolu:
            yeni_alt = f"{dolu}\n- {madde}\n" + kuyruk[1:]
        else:
            yeni_alt = f"- {madde}\n" + kuyruk
        govde = govde[:alt_basi] + yeni_alt + govde[alt_sonu:]
    _yaz(changelog, metin[:govde_basi] + govde + metin[govde_sonu:], satir_sonu)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Skill yama sürümünü artır ve CHANGELOG'a madde ekle")
    ap.add_argument("--skill", required=True, type=Path)
    ap.add_argument("--changelog", required=True, type=Path)
    ap.add_argument("--bolum", required=True, help="ör. Değiştirilenler")
    ap.add_argument("--madde", required=True)
    args = ap.parse_args(argv)
    yeni = yama_artir(args.skill)
    changelog_ekle(args.changelog, args.bolum, args.madde)
    print(yeni)
    return 0


if __name__ == "__main__":
    sys.exit(main())
