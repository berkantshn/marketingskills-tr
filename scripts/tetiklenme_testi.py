#!/usr/bin/env python3
"""Skill tetiklenme testi: her cümlede Claude'un hangi `pazarlama:` skill'ini açtığını ölçer.

`evals/tetiklenme.json` içindeki her cümle, yalnız bu plugin yüklü ve kullanıcının diğer
ayarları kapalıyken (`--setting-sources project`, boş geçici klasör) `claude -p` ile sorulur.
Akıştaki ilk `pazarlama:` Skill çağrısı görülünce süreç durdurulur; cevabın tamamı
üretilmediği için maliyet düşük kalır. Yine de her cümle bir Claude çağrısıdır: elle çalıştırın.

Kullanım:
  python scripts/tetiklenme_testi.py [--model <ad>] [--paralel 4] [--sadece <skill>] [--json <dosya>]
Hepsi geçerse çıkış kodu 0, değilse 1.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Iterable, Optional

KOK = Path(__file__).resolve().parents[1]
ONEK = "pazarlama:"


def ilk_pazarlama_skill(satirlar: Iterable[str]) -> Optional[str]:
    """stream-json satırlarındaki ilk `pazarlama:` Skill çağrısının adını (öneksiz) döner."""
    for satir in satirlar:
        try:
            olay = json.loads(satir)
        except ValueError:
            continue
        if not isinstance(olay, dict) or olay.get("type") != "assistant":
            continue
        for blok in (olay.get("message") or {}).get("content") or []:
            if not isinstance(blok, dict) or blok.get("type") != "tool_use" or blok.get("name") != "Skill":
                continue
            ad = str((blok.get("input") or {}).get("skill", ""))
            if ad.startswith(ONEK):
                return ad[len(ONEK):]
    return None


def gecti_mi(beklenen: list, acilan: Optional[str]) -> bool:
    return acilan is not None and acilan in beklenen


def ozet(sonuclar: list) -> str:
    gecen = sum(1 for s in sonuclar if s["gecti"])
    satirlar = [f"{gecen}/{len(sonuclar)} geçti"]
    kalanlar = [s for s in sonuclar if not s["gecti"]]
    if kalanlar:
        satirlar.append("")
        satirlar.append("Kalanlar:")
        for s in kalanlar:
            satirlar.append(f"- {s['cumle']} → beklenen: {', '.join(s['beklenen'])}"
                            f" / açılan: {s['acilan'] or '(hiçbiri)'}")
        karisan = Counter((s["beklenen"][0], s["acilan"]) for s in kalanlar if s["acilan"])
        if karisan:
            satirlar.append("")
            satirlar.append("Karışan skill çiftleri:")
            for (b, a), n in karisan.most_common():
                satirlar.append(f"- {b} → {a}: {n}")
    return "\n".join(satirlar)


def _claude_yolu() -> str:
    yol = shutil.which("claude") or shutil.which("claude.cmd")
    if not yol:
        raise SystemExit("HATA: 'claude' komutu bulunamadı (Claude Code CLI kurulu ve PATH'te olmalı).")
    return yol


def surec_secenekleri() -> dict:
    """Alt süreçlerin birlikte durdurulabilmesi için Popen seçenekleri."""
    if os.name == "nt":
        return {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP}
    return {"start_new_session": True}


def agaci_durdur(surec: subprocess.Popen) -> None:
    """Süreci ve bütün alt süreçlerini durdurur. Windows'ta claude.cmd'yi durdurmak
    içteki node sürecini durdurmaz; bu yüzden ağaç bütün olarak sonlandırılır."""
    if os.name == "nt":
        subprocess.run(["taskkill", "/T", "/F", "/PID", str(surec.pid)],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    else:
        try:
            os.killpg(surec.pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            pass
    try:
        surec.wait(10)
    except subprocess.TimeoutExpired:
        surec.kill()
        surec.wait(10)


def surec_calisiyor(pid: int) -> bool:
    if os.name == "nt":
        cikti = subprocess.run(["tasklist", "/FI", f"PID eq {pid}", "/NH"],
                               capture_output=True, text=True, errors="replace").stdout
        return str(pid) in cikti.split()
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def calistir(cumle: str, repo: Path, model: Optional[str], zaman_asimi: int,
             bos_klasor: Path) -> Optional[str]:
    """Cümleyi Claude'a sorar; ilk `pazarlama:` Skill çağrısını görünce süreç ağacını durdurur.
    `bos_klasor` kullanıcının hiçbir projesini içermeyen boş bir çalışma klasörüdür."""
    komut = [_claude_yolu(), "-p", cumle, "--setting-sources", "project",
             "--plugin-dir", str(repo), "--allowedTools", "Skill", "--max-turns", "3",
             "--output-format", "stream-json", "--verbose", "--no-session-persistence"]
    if model:
        komut += ["--model", model]
    surec = subprocess.Popen(komut, cwd=bos_klasor, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                             text=True, encoding="utf-8", errors="replace", **surec_secenekleri())
    # zaman aşımında ağaç durdurulur; stdout kapanınca okuma döngüsü biter
    zamanlayici = threading.Timer(zaman_asimi, agaci_durdur, args=(surec,))
    zamanlayici.start()
    try:
        # ilk eşleşmede ilk_pazarlama_skill döner ve okuma orada kesilir
        return ilk_pazarlama_skill(surec.stdout)
    finally:
        zamanlayici.cancel()
        agaci_durdur(surec)


def main(argv=None) -> int:
    for akis in (sys.stdout, sys.stderr):
        try:
            akis.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description="Skill tetiklenme testi")
    ap.add_argument("--model", default=None, help="Claude modeli (varsayılan: hesabın varsayılanı)")
    ap.add_argument("--paralel", type=int, default=4)
    ap.add_argument("--sadece", default=None, help="yalnız bu skill'i bekleyen cümleler")
    ap.add_argument("--json", type=Path, default=None, help="sonuçları bu dosyaya yaz")
    ap.add_argument("--zaman-asimi", type=int, default=300, help="cümle başına saniye")
    args = ap.parse_args(argv)

    liste = json.loads((KOK / "evals" / "tetiklenme.json").read_text(encoding="utf-8"))
    if args.sadece:
        liste = [o for o in liste if args.sadece in o["beklenen"]]
    _claude_yolu()

    bos_klasor = Path(tempfile.mkdtemp(prefix="tetiklenme-"))

    def tek(oge):
        try:
            acilan = calistir(oge["cumle"], KOK, args.model, args.zaman_asimi, bos_klasor)
        except OSError as e:
            print(f"HATA: {oge['cumle'][:50]}...: {e}", file=sys.stderr)
            acilan = None
        sonuc = {"cumle": oge["cumle"], "beklenen": oge["beklenen"], "acilan": acilan,
                 "gecti": gecti_mi(oge["beklenen"], acilan)}
        print(("✓ " if sonuc["gecti"] else "✗ ") + oge["cumle"][:70], flush=True)
        return sonuc

    try:
        with ThreadPoolExecutor(max(1, args.paralel)) as ex:
            sonuclar = list(ex.map(tek, liste))
    finally:
        shutil.rmtree(bos_klasor, ignore_errors=True)
    print()
    print(ozet(sonuclar))
    if args.json:
        args.json.write_text(json.dumps(sonuclar, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0 if all(s["gecti"] for s in sonuclar) else 1


if __name__ == "__main__":
    sys.exit(main())
