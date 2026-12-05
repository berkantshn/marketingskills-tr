#!/usr/bin/env python3
"""marketingskills-tr proje bazında yükleyici. Made By FALCREB.

Pazarlama becerilerini (plugin: pazarlama@marketingskills-tr) yalnızca seçtiğin
projeye kurar; başka projelere ve kullanıcı genel ayarlarına dokunmaz.

Kullanım:
  python install.py                    # hangi projeye kurulacağını sorar
  python install.py --proje <yol>      # soru sormadan (Claude çalıştırırken)
  python install.py --proje <yol> --kontrol   # yalnız durumu gösterir, hiçbir şey yazmaz
  python install.py --proje <yol> --kaldir    # projeden kaldırır (onay sorar; --evet atlar)

Yeniden çalıştırmak güvenlidir (idempotent). Çıkış kodu: 0 = tamam, 1 = sorun var.
Banner, run(), run_json() ve editor_claude() github.com/berkantshn/safe-vibe-coding-kit
reposundaki install.py'den uyarlanmıştır.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except AttributeError:
    pass

PLUGIN = "pazarlama"
KATALOG_AD = "marketingskills-tr"
PLUGIN_ID = f"{PLUGIN}@{KATALOG_AD}"
VARSAYILAN_KATALOG = "berkantshn/marketingskills-tr"
ISLETME_DOSYALARI = (".agents/urun-pazarlama.md", ".agents/product-marketing.md")

# Claude Code yalnız editör eklentisi olarak kuruluysa terminalde `claude` komutu
# olmaz; eklenti kendi programını bu editörlerin eklenti klasöründe taşır
EDITOR_DIRS = [".vscode", ".vscode-insiders", ".cursor"]

BANNER = r"""
███╗   ███╗ █████╗ ██████╗ ███████╗    ██████╗ ██╗   ██╗
████╗ ████║██╔══██╗██╔══██╗██╔════╝    ██╔══██╗╚██╗ ██╔╝
██╔████╔██║███████║██║  ██║█████╗      ██████╔╝ ╚████╔╝
██║╚██╔╝██║██╔══██║██║  ██║██╔══╝      ██╔══██╗  ╚██╔╝
██║ ╚═╝ ██║██║  ██║██████╔╝███████╗    ██████╔╝   ██║
╚═╝     ╚═╝╚═╝  ╚═╝╚═════╝ ╚══════╝    ╚═════╝    ╚═╝

███████╗ █████╗ ██╗      ██████╗██████╗ ███████╗██████╗
██╔════╝██╔══██╗██║     ██╔════╝██╔══██╗██╔════╝██╔══██╗
█████╗  ███████║██║     ██║     ██████╔╝█████╗  ██████╔╝
██╔══╝  ██╔══██║██║     ██║     ██╔══██╗██╔══╝  ██╔══██╗
██║     ██║  ██║███████╗╚██████╗██║  ██║███████╗██████╔╝
╚═╝     ╚═╝  ╚═╝╚══════╝ ╚═════╝╚═╝  ╚═╝╚══════╝╚═════╝
"""


def show_banner() -> None:
    """Büyük 'MADE BY FALCREB' yazısı; renk destekleyen terminalde renkli."""
    renkli = sys.stdout.isatty() and not os.environ.get("NO_COLOR")
    if renkli and os.name == "nt":
        os.system("")  # Windows konsolunda ANSI renk kodlarını açar
    try:
        if renkli:
            print("\033[1;36m" + BANNER + "\033[0m")
        else:
            print(BANNER)
    except UnicodeEncodeError:
        print("\n  *** MADE BY FALCREB ***\n")
    print("  falcreb.com\n", flush=True)


def run(cmd: list[str], timeout: int = 300, cwd: Path | None = None) -> tuple[bool, str]:
    yol = shutil.which(cmd[0]) or (cmd[0] if Path(cmd[0]).exists() else None)
    if not yol:
        return False, f"{cmd[0]} bulunamadı"
    try:
        sonuc = subprocess.run(
            [yol, *cmd[1:]], capture_output=True, text=True, encoding="utf-8",
            errors="replace", timeout=timeout, cwd=str(cwd) if cwd else None,
            stdin=subprocess.DEVNULL,
        )
    except subprocess.TimeoutExpired:
        return False, f"zaman aşımı ({timeout} sn)"
    return sonuc.returncode == 0, (sonuc.stdout + sonuc.stderr).strip()


def run_json(cmd: list[str], cwd: Path | None = None):
    ok, cikti = run(cmd, cwd=cwd)
    if not ok:
        return None
    try:
        return json.loads(cikti)
    except json.JSONDecodeError:
        return None


def _surum(v: str):
    try:
        return tuple(int(x) for x in v.split("."))
    except ValueError:
        return None


def editor_claude() -> Path | None:
    """Editör eklentisinin içindeki en yeni claude programını bulur, yoksa None."""
    exe = "claude.exe" if sys.platform == "win32" else "claude"
    adaylar = []
    for editor in EDITOR_DIRS:
        for klasor in (Path.home() / editor / "extensions").glob("anthropic.claude-code-*"):
            surum = _surum(klasor.name.removeprefix("anthropic.claude-code-").split("-")[0])
            yol = klasor / "resources" / "native-binary" / exe
            if surum and yol.exists():
                adaylar.append((surum, yol))
    return max(adaylar)[1] if adaylar else None


def claude_bul() -> str | None:
    """PATH'te `claude`, yoksa editör eklentisindeki kopya."""
    yol = shutil.which("claude")
    if yol:
        return yol
    editor = editor_claude()
    return str(editor) if editor else None


KENDI_KLASOR = Path(__file__).resolve().parent


def proje_dogrula(yol: Path, ev: Path, kendi: Path | None = None) -> str | None:
    """Sorun yoksa None, varsa Türkçe hata mesajı.

    Global kurulumu ve yükleyicinin kendi klasörünü (indirilen paket) reddeder.
    """
    if not yol.exists():
        return f"Klasör bulunamadı: {yol}"
    if not yol.is_dir():
        return f"Bu bir klasör değil: {yol}"
    gercek = yol.resolve()
    ev_gercek = ev.resolve()
    if gercek == ev_gercek:
        return ("Ev klasörü seçilemez: bu, becerileri tüm projelerde açardı. "
                "Lütfen tek bir proje klasörü seç.")
    claude = ev_gercek / ".claude"
    if gercek == claude or claude in gercek.parents:
        return "Claude'un kendi ayar klasörü (.claude) seçilemez. Lütfen bir proje klasörü seç."
    kendi_gercek = (kendi or KENDI_KLASOR).resolve()
    if gercek == kendi_gercek or kendi_gercek in gercek.parents:
        return ("Bu, indirdiğin beceri paketinin kendi klasörü; becerileri buraya kurmanın "
                "anlamı yok. Kurmak istediğin projenin klasör yolunu yaz.")
    return None


def _ayar_oku(ayar_dosyasi: Path) -> dict:
    """Ayar dosyasını okur; yoksa boş sözlük. Bozuk JSON ise ValueError (dosyaya dokunmaz)."""
    if not ayar_dosyasi.exists():
        return {}
    try:
        veri = json.loads(ayar_dosyasi.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError) as hata:
        raise ValueError(f"{ayar_dosyasi} geçerli JSON değil: {hata}") from hata
    if not isinstance(veri, dict):
        raise ValueError(f"{ayar_dosyasi} beklenen biçimde değil (nesne değil)")
    return veri


def ayarlara_skill_butcesi_yaz(ayar_dosyasi: Path, oran: float = 0.03) -> str:
    """Projenin ayar dosyasına skill listesi bütçesini (skillListingBudgetFraction) yazar.

    Claude Code skill listesini bağlam penceresinin %1'i kadar bir bütçeyle gösterir; 55
    skill'lik bu pakette bütçe aşılınca bazı skill'ler açıklamasız kalır ve açılmaz. Daha
    yüksek bir değer zaten varsa dokunmaz. Dönüş: "eklendi" / "zaten-var".
    """
    veri = _ayar_oku(ayar_dosyasi)
    mevcut = veri.get("skillListingBudgetFraction")
    if isinstance(mevcut, (int, float)) and mevcut >= oran:
        return "zaten-var"
    veri["skillListingBudgetFraction"] = oran
    ayar_dosyasi.parent.mkdir(parents=True, exist_ok=True)
    ayar_dosyasi.write_text(json.dumps(veri, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return "eklendi"


def ayarlara_guncelleme_yaz(ayar_dosyasi: Path) -> str:
    """Projenin ayar dosyasına katalog kaydını autoUpdate: true ile yazar.

    Diğer anahtarlar korunur. Dönüş: "eklendi" / "zaten-var". Dosya bozuk JSON ise
    ValueError atar ve dosyaya dokunmaz. Kayıt zaten varsa (örn. claude yazmışsa)
    kaynak bilgisi korunur, yalnız autoUpdate açılır.
    """
    veri = _ayar_oku(ayar_dosyasi)
    kayitlar = veri.get("extraKnownMarketplaces")
    if kayitlar is None:
        kayitlar = veri["extraKnownMarketplaces"] = {}
    if not isinstance(kayitlar, dict):
        raise ValueError("extraKnownMarketplaces beklenen biçimde değil")
    mevcut = kayitlar.get(KATALOG_AD)
    if isinstance(mevcut, dict):
        if mevcut.get("autoUpdate") is True:
            return "zaten-var"
        mevcut["autoUpdate"] = True
    else:
        kayitlar[KATALOG_AD] = {
            "source": {"source": "github", "repo": VARSAYILAN_KATALOG},
            "autoUpdate": True,
        }
    ayar_dosyasi.parent.mkdir(parents=True, exist_ok=True)
    ayar_dosyasi.write_text(json.dumps(veri, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return "eklendi"


def _kurulu_mu(claude: str, proje: Path) -> dict | None:
    """Bu projede (scope: project) plugin kuruluysa kaydını döndürür."""
    liste = run_json([claude, "plugin", "list", "--json"], cwd=proje)
    if not isinstance(liste, list):
        return None
    for kayit in liste:
        # Kurulum kaydı kullanıcı düzeyinde tutulur; "bu projede etkin mi" sorusu için
        # enabled alanına bakılır (başka projede kuruluysa burada enabled=false gelir)
        if (kayit.get("id") == PLUGIN_ID and kayit.get("scope") == "project"
                and kayit.get("enabled") is True):
            return kayit
    return None


def _katalog_ekli_mi(claude: str, proje: Path) -> bool:
    # Katalog proje kapsamında eklendiği için liste de proje klasöründen okunur
    liste = run_json([claude, "plugin", "marketplace", "list", "--json"], cwd=proje)
    if not isinstance(liste, list):
        return False
    return any(k.get("name") == KATALOG_AD for k in liste)


def guncelleme_ozeti(eski, yeni) -> str:
    """Güncelleme öncesi ve sonrası sürüm bilgisinden kullanıcıya gösterilecek cümle."""
    if not yeni:
        return "Güncelleme tamamlandı; yeni sürüm bilgisi okunamadı."
    if eski == yeni:
        return f"Zaten güncel (sürüm {yeni})."
    return f"Güncellendi: {eski or '?'} -> {yeni}."


def guncelle(claude: str, proje: Path, kayit: dict) -> tuple[bool, str]:
    """Katalogu yeniler, sonra plugin'i bu proje için günceller. (başarılı mı, özet)."""
    ok, cikti = run([claude, "plugin", "marketplace", "update", KATALOG_AD], cwd=proje)
    if not ok:
        return False, f"HATA: katalog yenilenemedi: {cikti}"
    ok, cikti = run([claude, "plugin", "update", PLUGIN_ID, "--scope", "project", "-y"], cwd=proje)
    if not ok:
        return False, f"HATA: plugin güncellenemedi: {cikti}"
    yeni = _kurulu_mu(claude, proje)
    ozet = guncelleme_ozeti(kayit.get("version"), yeni.get("version") if yeni else None)
    return True, ozet


def _proje_sec(arg: str | None) -> Path | None:
    if arg:
        return Path(arg).expanduser()
    if not sys.stdin.isatty():
        print("HATA: Etkileşimsiz ortamda --proje <yol> vermelisin "
              "(yanlış klasöre kurulmasın diye şu anki klasör kullanılmaz).")
        return None
    # Varsayılan yok: şu anki klasör çoğu zaman indirilen paketin kendi klasörüdür
    try:
        cevap = input("Pazarlama becerilerini hangi projeye kurmak istiyorsun?\n"
                      "Proje klasörünün yolunu yaz: ").strip()
    except EOFError:
        # Windows'ta NUL aygıtı da TTY gibi görünebilir; girdi yoksa sessizce cwd'ye düşme
        print("\nHATA: Girdi alınamadı; --proje <yol> ver.")
        return None
    cevap = cevap.strip('"').strip()
    if not cevap:
        print("HATA: Proje klasörünün yolunu yazmalısın; boş bırakılamaz.")
        return None
    return Path(cevap).expanduser()


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Pazarlama becerilerini seçilen projeye kurar.")
    ap.add_argument("--proje", help="Kurulacak proje klasörü")
    ap.add_argument("--kontrol", action="store_true", help="Yalnız durumu göster, hiçbir şey yazma")
    ap.add_argument("--kaldir", action="store_true", help="Plugin'i projeden kaldır")
    ap.add_argument("--evet", action="store_true", help="Onay sorma")
    ap.add_argument("--guncelleme", choices=("evet", "hayir"),
                    help="Katalog için otomatik güncellemeyi kullanıcı düzeyinde aç/açma (sormadan)")
    ap.add_argument("--katalog", default=VARSAYILAN_KATALOG,
                    help="Katalog kaynağı (yalnız test için: yerel yol veya kullanıcı/repo)")
    args = ap.parse_args(argv)

    show_banner()
    claude = claude_bul()
    if not claude:
        print("HATA: `claude` komutu bulunamadı. Önce Claude Code'u kur: "
              "https://code.claude.com/docs/en/quickstart")
        return 1

    proje = _proje_sec(args.proje)
    if proje is None:
        return 1
    hata = proje_dogrula(proje, Path.home())
    if hata:
        print(f"HATA: {hata}")
        return 1
    proje = proje.resolve()
    print(f"Proje: {proje}")

    kayit = _kurulu_mu(claude, proje)

    if args.kontrol:
        if kayit:
            print(f"Kurulu ve etkin: {PLUGIN_ID} (sürüm {kayit.get('version', '?')})")
        else:
            print(f"Bu projede etkin değil: {PLUGIN_ID}")
        return 0

    if args.kaldir:
        if not kayit:
            print("Bu projede kurulu değil; yapılacak bir şey yok.")
            return 0
        if not args.evet:
            if not sys.stdin.isatty():
                print("HATA: Etkileşimsiz ortamda onay için --evet ver.")
                return 1
            try:
                cevap = input(f"{PLUGIN_ID} bu projeden kaldırılsın mı? [e/H]: ").strip().lower()
            except EOFError:
                cevap = ""
            if cevap not in ("e", "evet"):
                print("Vazgeçildi.")
                return 0
        ok, cikti = run([claude, "plugin", "uninstall", PLUGIN_ID, "--scope", "project", "-y"], cwd=proje)
        print("Kaldırıldı." if ok else f"HATA: kaldırılamadı: {cikti}")
        return 0 if ok else 1

    # Kurulum
    if _katalog_ekli_mi(claude, proje):
        print(f"Katalog zaten ekli: {KATALOG_AD}")
    else:
        # --scope project: katalog kaydı kullanıcı ayarlarına değil, yalnız bu projeye yazılır
        ok, cikti = run([claude, "plugin", "marketplace", "add", args.katalog, "--scope", "project"],
                        cwd=proje)
        if not ok:
            print(f"HATA: katalog eklenemedi: {cikti}")
            return 1
        print(f"Katalog eklendi: {KATALOG_AD}")

    if kayit:
        print(f"Plugin bu projede zaten kurulu: {PLUGIN_ID}; güncelleme denetleniyor...")
        ok, ozet = guncelle(claude, proje, kayit)
        print(ozet)
        if not ok:
            return 1
    else:
        ok, cikti = run([claude, "plugin", "install", PLUGIN_ID, "--scope", "project", "-y"], cwd=proje)
        if not ok:
            print(f"HATA: plugin kurulamadı: {cikti}")
            return 1
        print(f"Plugin kuruldu: {PLUGIN_ID}")

    try:
        durum = ayarlara_guncelleme_yaz(proje / ".claude" / "settings.json")
    except ValueError as hata:
        print(f"HATA: otomatik güncelleme ayarı yazılamadı, dosyaya dokunulmadı: {hata}")
        return 1
    print("Otomatik güncelleme ayarı eklendi." if durum == "eklendi"
          else "Otomatik güncelleme ayarı zaten var.")
    try:
        butce = ayarlara_skill_butcesi_yaz(proje / ".claude" / "settings.json")
    except ValueError as hata:
        print(f"HATA: skill listesi bütçesi yazılamadı, dosyaya dokunulmadı: {hata}")
        return 1
    print("Skill listesi bütçesi bu proje için yükseltildi (skillListingBudgetFraction)."
          if butce == "eklendi" else "Skill listesi bütçesi zaten yeterli.")

    # Yedek yol (spec 5b): Claude Code'un belgesi autoUpdate'i yalnız yönetilen ayar ve
    # /plugin ekranındaki kullanıcı anahtarı olarak tanımlıyor; proje dosyasındaki değerin
    # işe yaradığı hiçbir komutla doğrulanamadı. O yüzden kullanıcıya sorulur.
    if args.guncelleme:
        cevap = args.guncelleme == "evet"
    elif sys.stdin.isatty():
        try:
            cevap = input("Bu katalog için otomatik güncellemeyi senin Claude Code ayarlarında açayım mı?\n"
                          "(Skill'ler yine sadece seçtiğin projelerde çalışır) [e/H]: ").strip().lower() in ("e", "evet")
        except EOFError:
            cevap = False
    else:
        cevap = False
    if cevap:
        try:
            ayarlara_guncelleme_yaz(Path.home() / ".claude" / "settings.json")
            print("Otomatik güncelleme kullanıcı ayarlarında açıldı.")
        except ValueError as hata:
            print(f"UYARI: kullanıcı ayarı yazılamadı, dosyaya dokunulmadı: {hata}")
    else:
        print("Otomatik güncelleme kapalı. Güncellemek için bu betiği aynı proje yoluyla tekrar "
              "çalıştır (güncellemeyi o yapar) veya Claude Code'da /plugin > Marketplaces "
              "bölümünden otomatik güncellemeyi aç.")

    if not any((proje / d).exists() for d in ISLETME_DOSYALARI):
        print("\nİlk iş: Claude'a 'işletme bilgilerimi hazırla' de; urun-pazarlama skill'i "
              "soruları sorup .agents/urun-pazarlama.md dosyasını oluşturur.")
    print("\nClaude Code'u yeniden başlat (veya /reload-plugins yaz).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
