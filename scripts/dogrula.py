#!/usr/bin/env python3
"""marketingskills-tr depo doğrulayıcısı.

Skill klasörlerini, esleme.json tutarlılığını, ABD kalıntılarını ve kişisel bilgi
sızıntısını denetler. Yalnız standart kütüphane kullanır (Python 3.9+).

Kullanım: python scripts/dogrula.py [--sessiz-uyari] [--kok <klasör>] [--bugun YYYY-MM-DD]
                                   [--eskiyenler-json]
Hata varsa çıkış kodu 1, yoksa 0. Eskiyen yıllık tutar ve eski doğrulama tarihi yalnız uyarıdır.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path, PurePosixPath, PureWindowsPath
from typing import Optional

AD_REGEX = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
# Claude Code skill listesini bağlam penceresinin %1'i kadar bir bütçeyle gösterir; aşılınca
# açıklamalar düşer. 55 skill'in hepsi görünsün diye açıklamalar kısa tutulur.
ACIKLAMA_SINIRI = 250
SURUM_REGEX = re.compile(r"^\d+\.\d+\.\d+$")
YONLENDIRME_REGEX = re.compile(r"pazarlama:([a-z0-9-]+)")
ATIF_ONEKLERI = ("> Uyarlandığı orijinal:", "> Türkiye'ye özel skill.")
SUSTURMA = "<!-- abd-bilincli -->"

# (desen, açıklama); Stripe için ayrıca iyzico/PayTR kontrolü yapılır
ABD_DESENLERI = [
    (re.compile(r"\$\s?\d|\d\s?\$"), "dolar fiyatı"),
    (re.compile(r"\bUSD\b"), "USD"),
    (re.compile(r"\bTCPA\b"), "TCPA"),
    (re.compile(r"CAN-SPAM"), "CAN-SPAM"),
    (re.compile(r"\bFTC\b"), "FTC"),
    (re.compile(r"10DLC"), "10DLC"),
    (re.compile(r"\bCCPA\b"), "CCPA"),
    (re.compile(r"Thanksgiving"), "Thanksgiving"),
    (re.compile(r"\bStripe\b"), "Stripe (iyzico/PayTR yanında anılmıyor)"),
]

EPOSTA_REGEX = re.compile(r"[A-Za-z0-9._%+-]+@([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+)")
IZINLI_EPOSTALAR = {"noreply@anthropic.com"}
# you@company.com: orijinal paketin teardown.mjs dosyasındaki yer tutucu (kod dosyaları değiştirilmeden
# kopyalanır). Yalnız kod kopyalarında (scripts/ altında) ve testlerde serbesttir; düzyazıda gerçek
# görünümlü bir company.com adresi kullanılmasın diye her yerde izinli değildir.
KOD_KOPYASI_EPOSTALARI = {"you@company.com"}
KOD_KOPYASI_YOLU_REGEX = re.compile(r"^(?:skills/[^/]+/)?scripts/|^tests/")
IZINLI_ALANLAR = {"users.noreply.github.com", "example.com", "example.org", "example.net"}

# Dosya adı gibi görünen "alan adı" sonekleri (logo@2x.png), git adresleri ve sürüm numaraları
EPOSTA_DEGIL_SONEKLER = {"png", "jpg", "jpeg", "gif", "svg", "webp", "avif"}

# Yerel yol sızıntısı (kişisel desen dosyası olmayan makinede de yakalansın diye yerleşik);
# "you", "user", "kullanici", "ornek" gibi belgelerdeki örnek adlar serbest
YEREL_YOL_REGEX = re.compile(
    r"(?:[A-Za-z]:[\\/]+Users[\\/]+(?!(?:you|user|kullanici|ornek|adiniz)\b)[^\\/\s<]"
    r"|/home/(?!(?:you|user|kullanici|ornek)\b)[a-z]"
    r"|/Users/(?!(?:you|user|kullanici|ornek)\b)[A-Za-z]"
    r"|AppData[\\/])")

# Her yıl yeniden belirlenen tutarın satırına konan işaret: <!-- yillik: 2026 -->
YILLIK_ISARET_REGEX = re.compile(r"<!--\s*yillik:\s*(\d{4})\s*-->")
# İşarete benzeyen ama tam biçime uymayan yazımlar (yilik:, yıllık:, YILLIK:, iki nokta yok,
# yillik: 26 ...) hata sayılır;
# yoksa hiç eskimeyen bir tutar sessizce kalır.
YILLIK_ADAY_REGEX = re.compile(r"<!--\s*y[iıIİ]l+[iıIİ]?k?\w*\s*:?[^>]*-->", re.IGNORECASE)
DOGRULAMA_REGEX = re.compile(r"Doğrulama:\s*(\d{4}-\d{2}-\d{2})")
ESKI_DOGRULAMA_GUN = 365

# Bütün skill'lerde birebir bulunması gereken cevap biçimi bloğu (eklemek ve güncellemek için:
# python scripts/cevap_bicimi_ekle.py). Metni değiştirirsen betiği yeniden çalıştır.
CEVAP_BICIMI_BASLIGI = "## Cevap biçimi (bütün skill'lerde ortak)"
CEVAP_BICIMI_BLOGU = CEVAP_BICIMI_BASLIGI + """

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla. Madde numarasını yalnız mevzuat skill'inin kaynak dosyalarından al; elinde yoksa yalnız kanun veya yönetmelik adını yaz, numara uydurma.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de."""

DESEN_DOSYASI = Path("yerel") / "kisisel-desenler.txt"
ATLANAN_KLASORLER = {".git", "yerel", ".superpowers"}


@dataclass
class Bulgu:
    seviye: str  # "hata" | "uyari"
    dosya: str
    satir: Optional[int]
    mesaj: str


def _tirnak_sil(deger: str):
    deger = deger.strip()
    if deger == "null":
        return None
    if len(deger) >= 2 and deger[0] == deger[-1] and deger[0] in "\"'":
        return deger[1:-1]
    return deger


def frontmatter_oku(metin: str):
    """Küçük YAML alt kümesi ayrıştırıcısı. (frontmatter sözlüğü, gövde) döner."""
    metin = metin.replace("\r\n", "\n").replace("\r", "\n")
    if metin.startswith("\ufeff"):
        metin = metin[1:]
    satirlar = metin.split("\n")
    if not satirlar or satirlar[0].strip() != "---":
        raise ValueError("frontmatter bulunamadı (dosya '---' ile başlamıyor)")
    bitis = None
    for i in range(1, len(satirlar)):
        if satirlar[i].strip() == "---":
            bitis = i
            break
    if bitis is None:
        raise ValueError("frontmatter kapanmıyor (ikinci '---' yok)")
    veri: dict = {}
    blok = None  # açık iç içe blok anahtarı
    for no, ham in enumerate(satirlar[1:bitis], start=2):
        if not ham.strip() or ham.lstrip().startswith("#"):
            continue
        girintili = ham.startswith("  ")
        eslesme = re.match(r"^(\s*)([A-Za-z0-9_-]+):\s*(.*)$", ham)
        if not eslesme:
            raise ValueError(f"frontmatter satır {no}: anlaşılamadı: {ham!r}")
        anahtar, deger = eslesme.group(2), eslesme.group(3)
        if girintili:
            if blok is None:
                raise ValueError(f"frontmatter satır {no}: beklenmeyen girinti")
            veri[blok][anahtar] = _tirnak_sil(deger)
        elif deger == "":
            veri[anahtar] = {}
            blok = anahtar
        else:
            veri[anahtar] = _tirnak_sil(deger)
            blok = None
    govde = "\n".join(satirlar[bitis + 1:])
    return veri, govde


def _hata(dosya, satir, mesaj):
    return Bulgu("hata", str(dosya), satir, mesaj)


def _metin_oku(yol: Path) -> str:
    return yol.read_text(encoding="utf-8").replace("\r\n", "\n")


def skill_denetle(klasor: Path, esleme_kaydi, gecerli_adlar) -> list:
    """Tek bir skill klasörünü denetler."""
    bulgular: list = []
    skill_md = klasor / "SKILL.md"
    dosya = str(skill_md)
    if not skill_md.is_file():
        return [_hata(dosya, None, "SKILL.md bulunamadı")]
    try:
        metin = _metin_oku(skill_md)
    except UnicodeDecodeError:
        return [_hata(dosya, None, "SKILL.md UTF-8 olarak okunamadı")]
    try:
        fm, _govde = frontmatter_oku(metin)
    except ValueError as e:
        return [_hata(dosya, 1, str(e))]

    # name
    ad = fm.get("name")
    if not isinstance(ad, str) or not ad:
        bulgular.append(_hata(dosya, 1, "name eksik"))
    else:
        if len(ad) > 64 or not AD_REGEX.match(ad):
            bulgular.append(_hata(dosya, 1, f"name geçersiz: {ad!r} (küçük harf/rakam/tire, en çok 64, Türkçe karakter yok)"))
        if ad != klasor.name:
            bulgular.append(_hata(dosya, 1, f"name ({ad}) klasör adıyla ({klasor.name}) aynı değil"))

    # description
    aciklama = fm.get("description")
    if not isinstance(aciklama, str) or not (1 <= len(aciklama) <= ACIKLAMA_SINIRI):
        uzunluk = len(aciklama) if isinstance(aciklama, str) else 0
        bulgular.append(_hata(dosya, 1, f"description 1-{ACIKLAMA_SINIRI} karakter olmalı (şu an {uzunluk}; Claude Code skill listesi bütçesi)"))

    # ortak cevap biçimi bloğu
    if CEVAP_BICIMI_BLOGU not in metin:
        bulgular.append(_hata(dosya, None, "ortak 'Cevap biçimi' bloğu eksik veya farklı "
                                          "(düzeltmek için: python scripts/cevap_bicimi_ekle.py)"))

    # satır sayısı
    satir_sayisi = len(metin.splitlines())
    if satir_sayisi >= 500:
        bulgular.append(_hata(dosya, None, f"SKILL.md 500 satırdan az olmalı (şu an {satir_sayisi})"))

    # metadata
    meta = fm.get("metadata")
    if not isinstance(meta, dict):
        meta = {}
        bulgular.append(_hata(dosya, 1, "metadata bloğu eksik"))
    surum = meta.get("version")
    if not isinstance(surum, str) or not SURUM_REGEX.match(surum):
        bulgular.append(_hata(dosya, 1, f"metadata.version X.Y.Z biçiminde olmalı (şu an {surum!r})"))

    if esleme_kaydi is not None:
        durum = esleme_kaydi.get("durum")
        if durum == "tr-ozel":
            if meta.get("upstream_skill") is not None:
                bulgular.append(_hata(dosya, 1, "tr-ozel skill'de metadata.upstream_skill null olmalı"))
        else:
            for alan in ("upstream_skill", "upstream_version", "upstream_commit"):
                beklenen = esleme_kaydi.get("upstream" if alan == "upstream_skill" else alan)
                if meta.get(alan) != beklenen:
                    bulgular.append(_hata(
                        dosya, 1,
                        f"metadata.{alan} ({meta.get(alan)!r}) esleme.json ile ({beklenen!r}) uyuşmuyor"))

    # atıf satırı: son boş olmayan satır
    bos_degil = [s for s in metin.splitlines() if s.strip()]
    if not bos_degil or not bos_degil[-1].startswith(ATIF_ONEKLERI):
        bulgular.append(_hata(dosya, len(metin.splitlines()) or None,
                              "son boş olmayan satır atıf satırı olmalı ('> Uyarlandığı orijinal:' veya \"> Türkiye'ye özel skill.\")"))

    # referans bağlantıları
    ref_klasoru = klasor / "references"
    ref_dosyalari = sorted(p for p in ref_klasoru.rglob("*") if p.is_file()) if ref_klasoru.is_dir() else []
    ref_metinleri = {}
    for p in ref_dosyalari:
        try:
            ref_metinleri[p] = _metin_oku(p)
        except UnicodeDecodeError:
            ref_metinleri[p] = ""
    for p in ref_dosyalari:
        kaynaklar = [metin] + [t for q, t in ref_metinleri.items() if q != p]
        if not any(p.name in t for t in kaynaklar):
            bulgular.append(_hata(str(p), None, f"referans dosyasına ({p.name}) hiçbir yerden bağlantı yok"))

    # yönlendirmeler
    tum_metinler = [(skill_md, metin)] + [(p, t) for p, t in ref_metinleri.items() if p.suffix == ".md"]
    for yol, t in tum_metinler:
        for no, satir in enumerate(t.splitlines(), start=1):
            for m in YONLENDIRME_REGEX.finditer(satir):
                if m.group(1) not in gecerli_adlar:
                    bulgular.append(_hata(str(yol), no, f"bilinmeyen yönlendirme: pazarlama:{m.group(1)}"))
    return bulgular


def abd_kalinti_tara(metin: str, dosya: str) -> list:
    """ABD'ye özel kalıntıları uyarı olarak raporlar."""
    bulgular = []
    for no, satir in enumerate(metin.splitlines(), start=1):
        if SUSTURMA in satir:
            continue
        for desen, ad in ABD_DESENLERI:
            if not desen.search(satir):
                continue
            if ad.startswith("Stripe") and ("iyzico" in satir or "PayTR" in satir):
                continue
            bulgular.append(Bulgu("uyari", dosya, no, f"ABD kalıntısı olabilir: {ad}"))
    return bulgular


# Markdown bağlantısı: [metin](hedef) veya [metin](<hedef> "başlık")
MD_BAGLANTI_REGEX = re.compile(r"\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
# Ters tırnak içindeki paket yolu: `references/x.md`, `../assets/y.json`
TT_YOL_REGEX = re.compile(r"`((?:\.\./)*(?:references|assets|scripts)/[^`\s]+)`")
SATIR_ICI_KOD_REGEX = re.compile(r"`[^`]*`")
# https:, mailto:, tel: ... (en az iki harf: "C:" bir şema değil, Windows sürücüsüdür)
SEMA_REGEX = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]+:")
YER_TUTUCU_REGEX = re.compile(r"[*<>\[\]{}]")
YAYIMLANMIS_DURUMLAR = ("uyarlandi", "tr-ozel")
BAYAT_NOT_REGEX = re.compile(r"henüz yayımlanmadı|\byakında\)")
# Birden çok yönlendirmenin paylaştığı not: "(henüz yayımlanmadıysa orijinal paketteki `a`, `b` ve `c`)"
ORTAK_NOT_REGEX = re.compile(
    r"henüz yayımlanmadıysa orijinal paketteki ((?:`[a-z0-9-]+`(?:,\s*|\s+ve\s+|\s+veya\s+)?)+)")
TT_AD_REGEX = re.compile(r"`([a-z0-9-]+)`")


def _guvenli_yerel_yol(taban: Path, hedef: str, kok: Path) -> Optional[Path]:
    """Hedefi dosya sistemine dokunmadan denetler; güvenliyse birleşik yolu, değilse None döner.

    Ters bölü, UNC (//, \\), Windows sürücüsü/kökü ve mutlak yollar reddedilir: Windows'ta
    böyle bir yolda exists() çağırmak ağ paylaşımına (SMB) bağlanıp NTLM özetini sızdırabilir.
    Birleşik yol yalnız sözcüksel olarak normalize edilir (resolve() yok) ve depo kökünün
    içinde kalmalıdır.
    """
    if ("\\" in hedef or hedef.startswith("//") or PureWindowsPath(hedef).drive
            or PureWindowsPath(hedef).anchor or PurePosixPath(hedef).is_absolute()):
        return None
    birlesik = os.path.normpath(os.path.join(str(taban), hedef))
    kok_n = os.path.normpath(str(kok))
    try:
        icinde = os.path.commonpath([os.path.normcase(birlesik), os.path.normcase(kok_n)]) == os.path.normcase(kok_n)
    except ValueError:  # farklı sürücüler
        icinde = False
    return Path(birlesik) if icinde else None


def yerel_baglanti_tara(metin: str, yol: Path, dosya: str, skills_klasoru: Path) -> list:
    """skills/ altındaki bir .md dosyasında çözülmeyen yerel bağlantıları hata olarak raporlar.

    - Markdown bağlantıları dosyanın kendi klasörüne göre çözülür; http(s), mailto gibi
      şemalı adresler ve yalnız çapa (#...) yok sayılır. Ters bölülü, UNC, sürücülü, mutlak
      (site kökü /... dâhil) veya depo kökünden dışarı çıkan hedefler, dosya sistemine hiç
      dokunulmadan "güvensiz" hatası alır.
    - Ters tırnaklı `references/...`, `assets/...`, `scripts/...` yolları dosyaya göre veya
      herhangi bir skill klasörüne göre bulunmalıdır (başka skill'in referansını anmak serbest).
    - Kod blokları ve satır içi kod içindeki Markdown bağlantıları yok sayılır.
    """
    bulgular = []
    kok = skills_klasoru.parent
    skill_klasorleri = [p for p in skills_klasoru.iterdir() if p.is_dir()] if skills_klasoru.is_dir() else []
    kod_blogu = False
    for no, satir in enumerate(metin.splitlines(), start=1):
        if satir.lstrip().startswith(("```", "~~~")):
            kod_blogu = not kod_blogu
            continue
        if kod_blogu:
            continue
        for m in MD_BAGLANTI_REGEX.finditer(SATIR_ICI_KOD_REGEX.sub("", satir)):
            hedef = m.group(1)
            if SEMA_REGEX.match(hedef) or hedef.startswith("#"):
                continue
            hedef_yol = hedef.split("#", 1)[0].split("?", 1)[0]
            if not hedef_yol:
                continue
            guvenli = _guvenli_yerel_yol(yol.parent, hedef_yol, kok)
            if guvenli is None:
                bulgular.append(_hata(dosya, no, f"güvensiz bağlantı hedefi (mutlak, UNC, sürücülü, ters bölülü veya depo dışı): {hedef}"))
            elif not guvenli.exists():
                bulgular.append(_hata(dosya, no, f"yerel bağlantı çözülmüyor: {hedef}"))
        for m in TT_YOL_REGEX.finditer(satir):
            hedef_yol = m.group(1).split("#", 1)[0]
            if YER_TUTUCU_REGEX.search(hedef_yol):
                continue
            guvenli = _guvenli_yerel_yol(yol.parent, hedef_yol, kok)
            if guvenli is None:
                bulgular.append(_hata(dosya, no, f"güvensiz yol (ters bölülü veya depo dışı): {hedef_yol}"))
                continue
            if guvenli.exists():
                continue
            goreli = re.sub(r"^(?:\.\./)+", "", hedef_yol)
            adaylar = [_guvenli_yerel_yol(k, goreli, kok) for k in skill_klasorleri]
            if not any(a is not None and a.exists() for a in adaylar):
                bulgular.append(_hata(dosya, no, f"yerel bağlantı çözülmüyor (hiçbir skill'de yok): {hedef_yol}"))
    return bulgular


def bayat_not_tara(metin: str, dosya: str, durumlar: dict,
                   upstream_esleme: Optional[dict] = None) -> list:
    """Yayımlanmış (uyarlandi/tr-ozel) bir skill'e bağlı "henüz yayımlanmadı(ysa)" veya
    "(yakında)" notunu uyarı olarak raporlar. İki kural uygulanır:

    1. Bölüm kuralı: not, `pazarlama:<ad>` ile satırdaki bir sonraki yönlendirme arasındaki
       metinde aranır; böylece aynı satırdaki başka (bekleyen) skill'in notu yayımlanmış
       skill'e yüklenmez.
    2. Ortak not kuralı (upstream_esleme verilirse; upstream adı -> Türkçe skill adı):
       "orijinal paketteki `x`, `y`" notundaki her upstream adı esleme.json üzerinden skill'e
       eşlenir; o skill yayımlanmışsa uyarı verilir. Böylece birden çok yönlendirmenin
       paylaştığı tek not da yakalanır.

    Aynı satırda aynı skill için tek uyarı verilir."""
    bulgular = []
    for no, satir in enumerate(metin.splitlines(), start=1):
        uyarilan = set()
        eslesmeler = list(YONLENDIRME_REGEX.finditer(satir))
        for i, m in enumerate(eslesmeler):
            son = eslesmeler[i + 1].start() if i + 1 < len(eslesmeler) else len(satir)
            if durumlar.get(m.group(1)) in YAYIMLANMIS_DURUMLAR and BAYAT_NOT_REGEX.search(satir[m.end():son]):
                uyarilan.add(m.group(1))
        if upstream_esleme:
            for n in ORTAK_NOT_REGEX.finditer(satir):
                for upstream_ad in TT_AD_REGEX.findall(n.group(1)):
                    ad = upstream_esleme.get(upstream_ad)
                    if ad is not None and durumlar.get(ad) in YAYIMLANMIS_DURUMLAR:
                        uyarilan.add(ad)
        for ad in sorted(uyarilan):
            bulgular.append(Bulgu("uyari", dosya, no,
                                  f"pazarlama:{ad} yayımlandı; 'henüz yayımlanmadı'/'yakında' notunu kaldır"))
    return bulgular


def _eposta_izinli(tam: str, alan: str) -> bool:
    tam, alan = tam.lower(), alan.lower()
    son = alan.rsplit(".", 1)[-1]
    if son in EPOSTA_DEGIL_SONEKLER or son.isdigit() or tam.startswith("git@"):
        return True
    return (tam in IZINLI_EPOSTALAR or alan in IZINLI_ALANLAR
            or alan.endswith(".example") or alan.endswith(".users.noreply.github.com"))


def kisisel_bilgi_tara(metin: str, dosya: str, desenler: list) -> list:
    """İzin listesi dışı e-postaları ve yerel desenleri hata olarak raporlar."""
    derlenmis = []
    for d in desenler:
        try:
            derlenmis.append((re.compile(d, re.IGNORECASE), d))
        except re.error:
            derlenmis.append((re.compile(re.escape(d), re.IGNORECASE), d))
    bulgular = []
    for no, satir in enumerate(metin.splitlines(), start=1):
        for m in EPOSTA_REGEX.finditer(satir):
            if m.group(0).lower() in KOD_KOPYASI_EPOSTALARI and KOD_KOPYASI_YOLU_REGEX.match(dosya):
                continue
            if not _eposta_izinli(m.group(0), m.group(1)):
                bulgular.append(_hata(dosya, no, "izin listesi dışında e-posta adresi (değer gizlendi)"))
        if YEREL_YOL_REGEX.search(satir):
            bulgular.append(_hata(dosya, no, "yerel dosya yolu olabilir (değer gizlendi)"))
        for rx, ham in derlenmis:
            if rx.search(satir):
                bulgular.append(_hata(dosya, no, "yerel kişisel desenle eşleşti (değer gizlendi)"))
    return bulgular


def yillik_isaret_tara(metin: str, dosya: str, bugun: date) -> list:
    """`<!-- yillik: YYYY -->` işaretlerini denetler: geçmiş yıl ve gelecek yıl uyarı,
    bozuk yazım hata."""
    bulgular = []
    for no, satir in enumerate(metin.splitlines(), start=1):
        # satır içi koddaki işaret belgelerdeki örnektir, gerçek işaret değil
        for aday in YILLIK_ADAY_REGEX.finditer(SATIR_ICI_KOD_REGEX.sub("", satir)):
            m = YILLIK_ISARET_REGEX.fullmatch(aday.group(0))
            if m is None:
                bulgular.append(_hata(dosya, no, f"bozuk yıllık işaret: {aday.group(0)} "
                                                 "(biçim: <!-- yillik: YYYY -->)"))
                continue
            yil = int(m.group(1))
            if yil < bugun.year:
                bulgular.append(Bulgu("uyari", dosya, no,
                                      f"yıllık tutar {yil} için; {bugun.year} tutarıyla güncellenmeli"))
            elif yil > bugun.year:
                bulgular.append(Bulgu("uyari", dosya, no,
                                      f"yıllık tutar {yil} için; bu yıl henüz yürürlükte değil"))
    return bulgular


def eski_dogrulama_tara(metin: str, dosya: str, bugun: date) -> list:
    """`Doğrulama: YYYY-MM-DD` tarihi 365 günden eskiyse veya geçersizse uyarır."""
    bulgular = []
    for no, satir in enumerate(metin.splitlines(), start=1):
        for m in DOGRULAMA_REGEX.finditer(satir):
            try:
                tarih = date.fromisoformat(m.group(1))
            except ValueError:
                bulgular.append(Bulgu("uyari", dosya, no, f"geçersiz doğrulama tarihi: {m.group(1)}"))
                continue
            if (bugun - tarih).days > ESKI_DOGRULAMA_GUN:
                bulgular.append(Bulgu("uyari", dosya, no,
                                      f"doğrulama tarihi {m.group(1)} bir yıldan eski; yeniden kontrol et"))
    return bulgular


def _skill_md_dosyalari(kok: Path) -> list:
    return [y for y in _dosyalari_listele(kok)
            if y.suffix == ".md" and y.relative_to(kok).as_posix().startswith("skills/")]


def eskiyen_yillik_tutarlar(kok: Path, bugun: date) -> list:
    """Yılı geçmiş işaretli satırlar: [{"dosya", "satir", "yil", "metin"}]."""
    kok = Path(kok)
    sonuc = []
    for yol in _skill_md_dosyalari(kok):
        try:
            satirlar = _metin_oku(yol).splitlines()
        except (OSError, UnicodeDecodeError):
            continue
        for no, satir in enumerate(satirlar, start=1):
            for m in YILLIK_ISARET_REGEX.finditer(SATIR_ICI_KOD_REGEX.sub("", satir)):
                if int(m.group(1)) < bugun.year:
                    sonuc.append({"dosya": yol.relative_to(kok).as_posix(), "satir": no,
                                  "yil": int(m.group(1)), "metin": satir.rstrip()})
                    break
    return sonuc


def _dosyalari_listele(kok: Path) -> list:
    """git ls-files -co --exclude-standard; git yoksa/başarısızsa ağaç yürüyüşü."""
    try:
        sonuc = subprocess.run(
            ["git", "-C", str(kok), "ls-files", "-co", "--exclude-standard", "-z"],
            capture_output=True, check=True, timeout=60)
        yollar = [Path(x) for x in sonuc.stdout.decode("utf-8").split("\0") if x]
        return [kok / p for p in yollar if (kok / p).is_file() and p.parts[0] not in ATLANAN_KLASORLER]
    except (OSError, subprocess.SubprocessError, UnicodeDecodeError):
        pass
    dosyalar = []
    for p in kok.rglob("*"):
        if not p.is_file():
            continue
        if set(p.relative_to(kok).parts[:-1]) & ATLANAN_KLASORLER:
            continue
        dosyalar.append(p)
    return dosyalar


def _desenleri_oku(kok: Path) -> list:
    yol = kok / DESEN_DOSYASI
    if not yol.is_file():
        return []
    try:
        satirlar = yol.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError):
        return []
    return [s.strip() for s in satirlar if s.strip() and not s.lstrip().startswith("#")]


def repo_denetle(kok: Path, bugun: Optional[date] = None) -> list:
    """Tüm depoyu denetler. `bugun` tarih kuralları içindir (varsayılan: bugünün tarihi)."""
    kok = Path(kok)
    bugun = bugun or date.today()
    bulgular: list = []
    esleme_yolu = kok / "esleme.json"
    try:
        esleme = json.loads(esleme_yolu.read_text(encoding="utf-8"))
        kayitlar = {k["tr"]: k for k in esleme["skills"]}
    except (OSError, ValueError, KeyError, TypeError) as e:
        return [_hata(str(esleme_yolu), None, f"esleme.json okunamadı/geçersiz: {e}")]
    gecerli_adlar = set(kayitlar)

    skills_klasoru = kok / "skills"
    klasorler = {}
    if skills_klasoru.is_dir():
        klasorler = {p.name: p for p in sorted(skills_klasoru.iterdir()) if p.is_dir()}

    for ad, klasor in klasorler.items():
        kayit = kayitlar.get(ad)
        if kayit is None:
            bulgular.append(_hata(str(klasor), None, f"skills/{ad} için esleme.json kaydı yok"))
            continue
        if kayit.get("durum") not in ("uyarlandi", "tr-ozel"):
            bulgular.append(_hata(str(klasor), None,
                                  f"{ad} durumu {kayit.get('durum')!r} ama klasörü var"))
            continue
        bulgular += skill_denetle(klasor, kayit, gecerli_adlar)
    for ad, kayit in kayitlar.items():
        if kayit.get("durum") in ("uyarlandi", "tr-ozel") and ad not in klasorler:
            bulgular.append(_hata(str(esleme_yolu), None,
                                  f"{ad} durumu {kayit['durum']} ama skills/{ad} klasörü yok"))

    # ABD kalıntıları: yalnız skills/ altındaki .md dosyaları
    # kişisel bilgi: tüm metin dosyaları
    # yerel bağlantılar ve bayat "yayımlanmadı" notları: yalnız skills/ altındaki .md dosyaları
    desenler = _desenleri_oku(kok)
    durumlar = {ad: k.get("durum") for ad, k in kayitlar.items()}
    upstream_esleme = {k["upstream"]: ad for ad, k in kayitlar.items() if k.get("upstream")}
    for yol in _dosyalari_listele(kok):
        try:
            metin = yol.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue  # ikili dosya
        goreli = yol.relative_to(kok).as_posix()
        if yol.suffix == ".md" and goreli.startswith("skills/"):
            bulgular += abd_kalinti_tara(metin, goreli)
            bulgular += yerel_baglanti_tara(metin, yol, goreli, skills_klasoru)
            bulgular += bayat_not_tara(metin, goreli, durumlar, upstream_esleme)
            bulgular += yillik_isaret_tara(metin, goreli, bugun)
            bulgular += eski_dogrulama_tara(metin, goreli, bugun)
        bulgular += kisisel_bilgi_tara(metin, goreli, desenler)
    return bulgular


def main(argv=None) -> int:
    for akis in (sys.stdout, sys.stderr):
        try:
            akis.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description="marketingskills-tr depo doğrulayıcısı")
    ap.add_argument("--sessiz-uyari", action="store_true", help="uyarıları gizle")
    ap.add_argument("--kok", default=None, help="depo kökü (varsayılan: scriptin üst klasörü)")
    ap.add_argument("--bugun", type=date.fromisoformat, default=None,
                    help="tarih kuralları için bugün (YYYY-MM-DD; varsayılan: bugünün tarihi)")
    ap.add_argument("--eskiyenler-json", action="store_true",
                    help="yalnız yılı geçmiş yıllık tutarları JSON olarak yaz")
    args = ap.parse_args(argv)
    kok = Path(args.kok) if args.kok else Path(__file__).resolve().parents[1]
    bugun = args.bugun or date.today()

    if args.eskiyenler_json:
        print(json.dumps(eskiyen_yillik_tutarlar(kok, bugun), ensure_ascii=False, indent=2))
        return 0

    bulgular = repo_denetle(kok, bugun)
    hatalar = 0
    for b in bulgular:
        if b.seviye == "uyari" and args.sessiz_uyari:
            continue
        konum = b.dosya + (f":{b.satir}" if b.satir else "")
        etiket = "HATA" if b.seviye == "hata" else "UYARI"
        print(f"[{etiket}] {konum} {b.mesaj}")
        if b.seviye == "hata":
            hatalar += 1
    if hatalar:
        print(f"{hatalar} hata bulundu.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
