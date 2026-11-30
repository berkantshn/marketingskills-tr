# marketingskills-tr Faz 0 + Faz 1 Uygulama Planı

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** marketingskills-tr reposunu altyapısıyla (plugin, eşleme, doğrulama, güncellik kontrolü, proje bazında yükleyici) kurmak ve ilk 10 skill'i (Faz 0: 2, Faz 1: 8) Türkiye'ye uyarlayıp v0.1.0'a hazır hâle getirmek.

**Architecture:** Repo hem Claude Code plugin katalogu hem de plugin'in kendisi. `skills/` altında Türkçe skill'ler, `esleme.json` orijinalle eşlemeyi tutar. Üç bağımlılıksız Python script'i var: `dogrula.py` yapıyı denetler, `guncellik_kontrol.py` orijinale göre geride kalanları raporlar, `install.py` plugin'i seçilen projeye `--scope project` ile kurar.

**Tech Stack:** Python 3.9+ (yalnız standart kütüphane, testler `unittest`), Markdown + YAML frontmatter (Agent Skills standardı), Claude Code plugin/marketplace JSON, git + gh CLI.

**Spec:** `docs/superpowers/specs/2026-11-30-marketingskills-tr-design.md`. Her görevden önce ilgili bölümünü oku; bu plan onun üzerine kurulur ve onu tekrar etmez.

## Global Constraints

- Repo kökü: `marketingskills-tr/` (yerel yolu yürütücü verir). GitHub: `berkantshn/marketingskills-tr`, **private** açılır.
- Orijinal kaynak: `coreyhaines31/marketingskills`. Salt-okunur yerel klon: `<ORIJINAL_KLON>` (yolu yürütücü verir; commit `2bf95edb4ebd37198ab7fd18b99ba95c2145ec64`). İçerik görevlerinden önce `git -C <klon> pull` ile güncellenir; uyarlama o anki commit'ten yapılır ve o commit `upstream_commit` olarak yazılır.
- Skill `name`: `^[a-z0-9]+(-[a-z0-9]+)*$`, en fazla 64 karakter, klasör adıyla aynı, Türkçe karakter yok.
- `description`: 1-1024 karakter. `SKILL.md`: 500 satırdan az.
- Plugin adı `pazarlama`, katalog adı `marketingskills-tr`, kurulum kimliği `pazarlama@marketingskills-tr`.
- İşletme bilgisi dosyası: `.agents/urun-pazarlama.md`; yoksa `.agents/product-marketing.md`.
- Skill'ler arası yönlendirme **yalnız** `pazarlama:<ad>` biçiminde yazılır. Hedef henüz yoksa: "`pazarlama:ab-testi` (henüz yayımlanmadıysa orijinal paketteki `ab-testing`)".
- Her `SKILL.md` son satırı: `> Uyarlandığı orijinal: coreyhaines31/marketingskills — <orijinal> v<sürüm> (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB`. Türkiye'ye özel olanlarda: `> Türkiye'ye özel skill. marketingskills-tr. Made By FALCREB`.
- LICENSE: MIT, iki satır: `Copyright (c) 2025 Corey Haines` ve `Copyright (c) 2026 FALCREB`.
- Kişisel bilgi yasağı: izin listesi dışında e-posta adresi ve `yerel/kisisel-desenler.txt` (git'e girmez) desenleri geçemez. `berkantshn` ve `FALCREB` serbest. Repoya giren hiçbir dosya (script, test, belge) kullanıcıya özel desen içermez.
- Mevzuat iddiası: kaynak (kanun/yönetmelik adı + madde veya resmi adres) + "Doğrulama: AAAA-AA-GG" + "hukuki tavsiye değildir". Ayrıntı yalnız `pazarlama-mevzuati` içinde, diğer skill'ler kısa özet + bağlantı verir.
  - Değişiklik (2026-11-30, Faz 1 kararı): kaynak + doğrulama tarihi biçimi yalnız `pazarlama-mevzuati/references/` içinde uygulanır. Diğer skill'ler madde numarası, süre, tutar veya tarih yazmaz; kısa özet + `pazarlama:pazarlama-mevzuati` referans dosyası bağlantısı + "hukuki tavsiye değildir" verir (kaynak = referans bağlantısı).
- Kullanıcı kuralları: README/yorum Türkçe; commit İngilizce conventional; her commit öncesi `python ~/.claude/scripts/gitleaks-tara.py .` (bulgu varsa dur); main'e doğrudan commit yalnız ilk yüklemede; sonrası branch + PR + `gh pr merge --merge --delete-branch`; push öncesi `git fetch` ile remote kontrol.
- Testler: `python -m unittest discover -s tests -v`. Doğrulama: `python scripts/dogrula.py`. İkisi de her PR öncesi geçmeli.

## Review Focus

1. **Boşluklu/Türkçe karakterli proje yolu** (`<ev>\Claude Code\Projem İş`): yükleyici yolu doğru işlemeli. Test: Task 4 `test_bosluklu_turkce_yol_kabul`.
2. **Projede zaten `.claude/settings.json` var:** başka ayarlar korunmalı; dosya bozuk JSON ise üzerine yazılmamalı, durulmalı. Test: Task 4 `test_mevcut_ayarlar_korunur`, `test_bozuk_json_dokunulmaz`.
3. **Ev klasörü veya `~/.claude` seçilmesi:** global kurulum reddedilmeli. Test: Task 4 `test_ev_klasoru_reddedilir`, `test_claude_klasoru_reddedilir`.
4. **CRLF satır sonlu SKILL.md** (Windows'ta düzenlenmiş): frontmatter okunabilmeli. Test: Task 2 `test_crlf_frontmatter`.
5. **Orijinalin VERSIONS.md'si erişilemez veya biçimi değişmiş:** çökme değil, anlaşılır hata ve çıkış kodu 2. Test: Task 3 `test_bicim_bozuk_versions`, `test_ag_hatasi_cikis_2`.

---

### Task 1: Repo iskeleti ve ilk yükleme

**Files:**
- Create: `.gitattributes`, `.gitignore`, `LICENSE`, `README.md` (iskelet), `CHANGELOG.md`, `PROGRESS.md`, `.claude-plugin/marketplace.json`, `.claude-plugin/plugin.json`, `esleme.json`
- Mevcut: `docs/superpowers/specs/...design.md`, `docs/superpowers/plans/...faz0-1.md`

**Interfaces:**
- Produces: `esleme.json` şeması (Task 2-3 okur):
  `{"kaynak_repo": "coreyhaines31/marketingskills", "skills": [{"tr": str, "upstream": str|null, "upstream_version": str|null, "upstream_commit": str|null, "durum": "bekliyor"|"uyarlandi"|"tr-ozel", "faz": int}]}`
- Produces: `plugin.json` → `{"name": "pazarlama", "version": "0.1.0", "skills": "./skills", "license": "MIT", ...}`; `marketplace.json` → `{"name": "marketingskills-tr", "plugins": [{"name": "pazarlama", "source": "./"}]}`

- [ ] **Step 1:** `git init -b main`, `.gitattributes` = `* text=auto eol=lf`, `.gitignore` = kullanıcının taban listesi (`node_modules/`, `__pycache__/`, `.venv/`, `dist/`, `build/`, `*.log`, `.DS_Store`, `.env`, `.env.*`, `!.env.example`).
- [ ] **Step 2:** `esleme.json`'u spec §7'deki 55 satırla yaz. Faz 0-4 numaraları tablodaki gibi; `pazarlama-mevzuati` ve `pazaryeri-listeleme` için `upstream: null`, `durum: "bekliyor"`. Diğer tüm kayıtlar `durum: "bekliyor"`, `upstream_version`/`upstream_commit` null.
- [ ] **Step 3:** Plugin dosyaları, LICENSE (Global Constraints'teki iki satır + MIT metni), CHANGELOG (`## [Unreleased]`), PROGRESS.md (kullanıcının CLAUDE.md şablonu; hostname `hostname` komutuyla alınır), README iskeleti: başlık, tek paragraf tanım, "Yapım aşamasında" notu, lisans/teşekkür, Made By FALCREB.
- [ ] **Step 4:** Doğrula: `python -c "import json;json.load(open('esleme.json',encoding='utf-8'));print(len(json.load(open('esleme.json',encoding='utf-8'))['skills']))"` → `55`.
- [ ] **Step 5:** Git kimliği global ayardan mı geliyor kontrol et (local tanımlıysa kaldır), gitleaks taraması, ilk commit main'e: `chore: initial repository skeleton with design and plan`.
- [ ] **Step 6:** `gh repo create berkantshn/marketingskills-tr --private --source . --push --description "Claude Code için Türkiye'ye uyarlanmış pazarlama becerileri: e-ticaret, SEO, reklam, abonelik, mobil uygulama. Made By FALCREB"`. Ardından: "Protect default branch" ruleset'i (doğrudan push, force push, silme engelli; onay şartı yok) ve `gh api -X PUT repos/berkantshn/marketingskills-tr/vulnerability-alerts`. Kontrol: `gh api repos/berkantshn/marketingskills-tr/rulesets --jq '.[].name'` → `Protect default branch`.
- [ ] **Step 7:** `git switch -c feature/faz-0` (Task 2-7 bu branch'te).

### Task 2: `scripts/dogrula.py`

**Files:**
- Create: `scripts/dogrula.py`, `tests/test_dogrula.py`, `tests/ornekler/` (test için küçük sahte skill klasörleri, testin içinde `tempfile` ile de üretilebilir)

**Interfaces:**
- Consumes: `esleme.json` şeması (Task 1).
- Produces:
  - `@dataclass Bulgu: seviye: str  # "hata" | "uyari"; dosya: str; satir: int | None; mesaj: str`
  - `frontmatter_oku(metin: str) -> tuple[dict, str]`: Kendi küçük ayrıştırıcısı (PyYAML yok). Desteklediği alt küme: üst düzey `anahtar: değer` (tırnaklı/tırnaksız), bir düzey iç içe `metadata:` bloğu (2 boşluk girinti), `null`. CRLF'yi LF'ye çevirerek okur. Frontmatter yoksa `ValueError`.
  - `skill_denetle(klasor: Path, esleme_kaydi: dict | None, gecerli_adlar: set[str]) -> list[Bulgu]`
  - `abd_kalinti_tara(metin: str, dosya: str) -> list[Bulgu]` (yalnız `uyari`)
  - `kisisel_bilgi_tara(metin: str, dosya: str) -> list[Bulgu]` (yalnız `hata`)
  - `repo_denetle(kok: Path) -> list[Bulgu]`
  - `main(argv: list[str] | None = None) -> int`: Bulguları `[HATA] dosya:satir mesaj` / `[UYARI] ...` biçiminde basar; hata varsa 1, yoksa 0. `--sessiz-uyari` uyarıları gizler.

Kurallar (`skill_denetle` + `repo_denetle`):
- name regex ve 64 sınırı, name == klasör adı; description 1-1024; SKILL.md satır sayısı < 500; `metadata.version` `^\d+\.\d+\.\d+$`.
- `uyarlandi` kayıtta `metadata.upstream_skill/upstream_version/upstream_commit` = `esleme.json` değerleri; `tr-ozel` kayıtta `upstream_skill` null.
- Son satır Global Constraints'teki atıf satırıyla başlamalı (`> Uyarlandığı orijinal:` veya `> Türkiye'ye özel skill.`).
- `references/` altındaki her dosyanın adı, SKILL.md'de veya başka bir referans dosyasında `references/<dosya>` ya da `<dosya>` olarak geçmeli.
- Metindeki her `pazarlama:([a-z0-9-]+)` adı `gecerli_adlar` içinde olmalı (`gecerli_adlar` = esleme.json'daki tüm `tr` adları).
- `repo_denetle`: her `skills/<ad>/` için esleme kaydı var ve durumu `uyarlandi`/`tr-ozel`; esleme'de `uyarlandi`/`tr-ozel` olup klasörü olmayan kayıt hata; `bekliyor` olup klasörü olan kayıt hata.
- ABD kalıntı desenleri (satırda `<!-- abd-bilincli -->` varsa atla, yalnız `.md`): `\$\s?\d`, `\bTCPA\b`, `CAN-SPAM`, `\bFTC\b`, `10DLC`, `\bCCPA\b`, `Thanksgiving`, `\bStripe\b` (aynı satırda `iyzico` veya `PayTR` yoksa).
- Kişisel bilgi (tüm metin dosyaları, `docs/` dahil): (a) e-posta adresleri; izin listesi `noreply@anthropic.com`, `*@users.noreply.github.com` ve örnek için ayrılmış alan adları (`example.com`, `example.org`, `example.net`, `*.example`); (b) `yerel/kisisel-desenler.txt` varsa boş ve `#` ile başlayan satırlar dışındaki her satırı büyük/küçük harf duyarsız düzenli ifade olarak uygulanır (dosya yoksa bu adım sessizce atlanır). `yerel/` klasörünün kendisi taranmaz. `.gitignore`'da `yerel/` var.

- [ ] **Step 1: Failing testleri yaz** (`tests/test_dogrula.py`, `unittest`), en az şunlar:
  - `test_gecerli_skill_bulgusuz`: kurallara uyan geçici skill → `skill_denetle` boş liste.
  - `test_ad_klasorle_uyusmaz`: `name: fiyat`, klasör `fiyatlandirma` → 1 `hata`.
  - `test_turkce_karakterli_ad_reddedilir`: `name: odeme-duvarı` → `hata`.
  - `test_aciklama_1025_karakter_hata`.
  - `test_500_satir_hata`: 500 satırlık SKILL.md → `hata`; 499 → yok.
  - `test_crlf_frontmatter`: `\r\n`'li metin → `frontmatter_oku` doğru `name` döner.
  - `test_esleme_uyusmazligi`: metadata `upstream_version: 2.1.6`, esleme `2.1.7` → `hata`.
  - `test_baglantisiz_referans_hata`: `references/x.md` var, hiçbir yerde geçmiyor → `hata`.
  - `test_bilinmeyen_yonlendirme_hata`: metinde `pazarlama:yok-boyle` → `hata`; `pazarlama:ab-testi` (esleme'de bekliyor) → bulgu yok.
  - `test_abd_kalinti_uyari_ve_susturma`: `$29/ay` → 1 `uyari`; aynı satır + `<!-- abd-bilincli -->` → 0; `Stripe ve iyzico` → 0.
  - `test_kisisel_bilgi_hata`: geçici desen dosyasında `ornek-sirket` varken metinde `Ornek-Sirket` → `hata`; `github.com/berkantshn/x` → 0; gerçek alan adlı bir e-posta (testte `"ali" + "@" + "sirket.com.tr"` diye birleştirilir ki test dosyası da taramaya takılmasın) → `hata`; `noreply@anthropic.com` ve `ali@example.com` → 0. (`kisisel_bilgi_tara` desen listesini parametre olarak alır: `kisisel_bilgi_tara(metin: str, dosya: str, desenler: list[str]) -> list[Bulgu]`; `repo_denetle` dosyadan okuyup geçirir.)
  - `test_atif_satiri_eksik_hata`.
  - `test_bekliyor_ama_klasor_var_hata` (`repo_denetle` ile geçici repo).
- [ ] **Step 2:** `python -m unittest tests.test_dogrula -v` → FAIL (modül yok).
- [ ] **Step 3:** `scripts/dogrula.py`'yi yukarıdaki imzalarla yaz. Testlerin `scripts`'i içe aktarabilmesi için `tests/__init__.py` ve testte `sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))`.
- [ ] **Step 4:** `python -m unittest tests.test_dogrula -v` → hepsi PASS. `python scripts/dogrula.py` → henüz skill yok, `0` ile çıkar.
- [ ] **Step 5:** gitleaks + commit: `feat: add repository validator for skills and mapping`.

### Task 3: `scripts/guncellik_kontrol.py`

**Files:**
- Create: `scripts/guncellik_kontrol.py`, `tests/test_guncellik.py`

**Interfaces:**
- Consumes: `esleme.json` (Task 1).
- Produces:
  - `versions_ayristir(metin: str) -> dict[str, str]`: Orijinal `VERSIONS.md`'deki `| skill | x.y.z | tarih |` tablo satırlarından `{skill: sürüm}`. Başlık/ayraç satırlarını atlar. Hiç satır bulunamazsa `ValueError("VERSIONS.md biçimi tanınmadı")`.
  - `karsilastir(esleme: dict, upstream: dict[str, str]) -> dict`: anahtarlar `geride: list[dict(tr, upstream, bizdeki, guncel)]` (yalnız `uyarlandi` kayıtlar, sürüm farklıysa), `yeni: list[str]` (orijinalde olup esleme'de `upstream` olarak hiç geçmeyenler), `silinen: list[str]` (esleme'de olup orijinalde olmayanlar), `bekleyen: int`.
  - `main(argv=None) -> int`: `--dosya <yol>` verilirse VERSIONS.md'yi oradan okur, yoksa `https://raw.githubusercontent.com/coreyhaines31/marketingskills/main/VERSIONS.md` (urllib, 30 sn zaman aşımı). Raporu Türkçe basar. Çıkış: güncel → 0, geride/yeni/silinen var → 1, okunamadı/ayrıştırılamadı → 2 (anlaşılır mesajla, traceback yok).

- [ ] **Step 1: Failing testler:**
  - `test_versions_ayristir`: 3 satırlık örnek tablo → `{"ab-testing": "2.0.7", "ads": "2.7.9", "aso": "2.1.0"}`.
  - `test_bicim_bozuk_versions`: `"merhaba"` → `ValueError`.
  - `test_geride_kalan`: esleme `fiyatlandirma←pricing 2.1.7 uyarlandi`, upstream `pricing 2.1.8` → `geride` 1 kayıt; `bekliyor` kayıtlar `geride`'ye girmez.
  - `test_yeni_ve_silinen`: upstream'de `yeni-skill` var, esleme'de `eski-skill` upstream'i var ama upstream'de yok → `yeni == ["yeni-skill"]`, `silinen == ["eski-skill"]`.
  - `test_ag_hatasi_cikis_2`: `--dosya` olmayan bir yol → `main` 2 döner.
- [ ] **Step 2:** Çalıştır → FAIL.
- [ ] **Step 3:** Yaz.
- [ ] **Step 4:** Testler PASS. Canlı deneme: `python scripts/guncellik_kontrol.py` → 53 skill'in bekliyor olduğunu ve (varsa) orijinale yeni eklenenleri raporlar.
- [ ] **Step 5:** Commit: `feat: add upstream freshness check`.

### Task 4: `install.py` (proje bazında yükleyici)

**Files:**
- Create: `install.py`, `tests/test_install.py`
- Kaynak alınacak: `https://github.com/berkantshn/safe-vibe-coding-kit/blob/main/install.py` (public; yerel kopyası varsa yolunu yürütücü verir) içindeki `BANNER`, `show_banner()`, `run()`, `run_json()`, `editor_claude()`, `EDITOR_DIRS` (Türkçe adlarla uyarlanabilir; davranış aynı kalır).

**Interfaces:**
- Produces:
  - `proje_dogrula(yol: Path, ev: Path) -> str | None`: Sorun yoksa `None`, varsa Türkçe hata mesajı. Reddeder: var olmayan yol, klasör olmayan yol, `ev` ile aynı yol, `ev/.claude` veya altı.
  - `ayarlara_guncelleme_yaz(ayar_dosyasi: Path) -> str`: Projenin `.claude/settings.json`'una `extraKnownMarketplaces["marketingskills-tr"] = {"source": {"source": "github", "repo": "berkantshn/marketingskills-tr"}, "autoUpdate": true}` ekler, diğer anahtarları korur. Dönüş: `"eklendi"` / `"zaten-var"`. Dosya yoksa oluşturur. Dosya bozuk JSON ise `ValueError` atar, dosyaya dokunmaz.
  - `claude_bul() -> str | None`: PATH'te `claude`, yoksa `editor_claude()`.
  - `main(argv=None) -> int`. Parametreler: `--proje <yol>`, `--kontrol`, `--kaldir`, `--evet`. Akış spec §5.5 + 5b. `--kontrol` hiçbir şey yazmaz. `--kaldir` onay sorar (`--evet` atlar). Etkileşimsiz ortamda (`stdin` TTY değil) `--proje` verilmemişse şu anki klasörü kullanmaz, hata verip çıkar (Claude'un yanlış klasöre kurmasını önler).

- [ ] **Step 1: Failing testler** (`tempfile` ile sahte ev/proje):
  - `test_bosluklu_turkce_yol_kabul`: `ev/Claude Code/Projem İş` → `None`.
  - `test_ev_klasoru_reddedilir`, `test_claude_klasoru_reddedilir`, `test_olmayan_yol_reddedilir`.
  - `test_ayar_yoksa_olusturur`: dosya yok → `"eklendi"`, içerik beklenen JSON.
  - `test_mevcut_ayarlar_korunur`: `{"permissions": {"allow": ["x"]}}` → sonrasında `permissions` aynen duruyor ve yeni anahtar eklenmiş.
  - `test_ikinci_kez_zaten_var`: iki kez çağrı → ikincisi `"zaten-var"`, dosya içeriği değişmemiş.
  - `test_bozuk_json_dokunulmaz`: `{bozuk` → `ValueError`, dosya içeriği bayt bayt aynı.
- [ ] **Step 2:** Çalıştır → FAIL.
- [ ] **Step 3:** Yaz.
- [ ] **Step 4:** Testler PASS.
- [ ] **Step 5: Entegrasyon denemesi** (gerçek `claude` ile, kısa yolda sahte ev: `%TEMP%\mstr-ev`, iki sahte proje `p1`, `p2`). Repo henüz private olduğu için katalog GitHub'dan eklenemeyebilir. Bu denemede katalogu yerel klasörden ekle (`claude plugin marketplace add <repo-yolu>`). Gerekirse `install.py`'ye yalnız test amaçlı `--katalog <yol|repo>` parametresi ekle (varsayılan `berkantshn/marketingskills-tr`). Doğrulanacaklar:
  - `p1`'e kurulum sonrası `p1/.claude/settings.json`'da plugin etkin ve `extraKnownMarketplaces` kaydı var; `p2`'de yok.
  - `p1` içinde `claude plugin list --json` plugin'i gösterir; `p2` içinde göstermez.
  - İkinci çalıştırma hiçbir şeyi değiştirmez.
  - `--kaldir --evet` sonrası `p1`'de etkin değil.
  - **autoUpdate kontrolü:** Projede `autoUpdate: true` yazılıyken `claude plugin marketplace list --json` veya `/plugin` ekranı bu katalog için otomatik güncellemeyi açık gösteriyor mu? Gösteriyorsa spec 5b birincil yol geçerli. Göstermiyorsa yedek yolu (kullanıcıya sorup kullanıcı düzeyinde açmak) uygula ve sonucu PR açıklamasına yaz.
  - Testten sonra sahte ev ve projeleri sil.
- [ ] **Step 6:** Commit: `feat: add per-project installer with auto-update setting`.

### Task 5: `tools/TURKIYE.md` ve `pazarlama-mevzuati` skill'i

**Files:**
- Create: `tools/TURKIYE.md`
- Create: `skills/pazarlama-mevzuati/SKILL.md`, `skills/pazarlama-mevzuati/references/kvkk.md`, `iys-ticari-ileti.md`, `tuketici-ve-abonelik.md`, `reklam-ve-etkileyici.md`, `indirim-ve-fiyat.md`, `cekilis-ve-kampanya.md`, `pazaryeri-ve-vergi.md`, `teyit-gerekenler.md`
- Modify: `esleme.json` (`pazarlama-mevzuati` → `tr-ozel`)

**Interfaces:**
- Produces: Diğer skill'lerin bağlanacağı referans yolları. Biçim: `pazarlama:pazarlama-mevzuati` + "(bkz. `references/<dosya>`)". Faz 1 skill'leri bu dosya adlarını kullanır.

- [ ] **Step 1:** Araştır: her referans konusu için **resmi** kaynağı aç ve güncel metni doğrula (mevzuat.gov.tr, kvkk.gov.tr, iys.org.tr, ticaret.gov.tr Reklam Kurulu sayfası, Milli Piyango İdaresi çekiliş sayfası, gib.gov.tr). Kaynak açılamıyorsa o iddiayı yazma; `teyit-gerekenler.md`'ye ekle.
- [ ] **Step 2:** Referans dosyalarını yaz. Her madde: başlık, 2-5 cümle özet, `Kaynak:` (ad + madde + adres), `Doğrulama: 2026-MM-GG`. Her dosyanın başında "Bu bilgiler hukuki tavsiye değildir; uygulamadan önce bir hukukçuya veya mali müşavire danış." İlk uyarlamadaki (`<ILK_UYARLAMA>`, yolu yürütücü verir) mevzuat notlarını genelleştirerek başlangıç olarak kullan, ama her birini kaynakla yeniden doğrula. `tuketici-ve-abonelik.md` özellikle şunları kapsar: abonelikte otomatik yenileme ve bildirim, iptal kolaylığı, cayma hakkı ve dijital içerik/hizmet istisnası, uygulama içi satın almada mağaza kurallarının önceliği.
- [ ] **Step 3:** `SKILL.md`: ne zaman kullanılır (description), hangi konuda hangi referansa bakılacağı tablosu, "emin olmadığında söyle, uydurma" kuralı, atıf satırı (`tr-ozel` biçimi). Metadata: `version: 1.0.0`, `upstream_skill: null`, `upstream_version: null`, `upstream_commit: null`.
- [ ] **Step 4:** `tools/TURKIYE.md`: başlıklar halinde Türkiye servisleri (ödeme ve abonelik, e-ticaret altyapısı, pazaryerleri, kargo, SMS/WhatsApp, İYS, e-posta, analitik/reklam, yorum ve itibar, girişim medyası/dizinleri). Her satırda: servis adı, ne işe yarar, resmi adres. Fiyat yazma. Sıralama alfabetik; reklam veya tavsiye dili kullanma.
- [ ] **Step 5:** `python scripts/dogrula.py` → hata yok (uyarılar gerekçeli). Testler PASS.
- [ ] **Step 6:** Commit: `feat: add Turkish marketing law reference skill and tool list`.

### Task 6: `urun-pazarlama` (← product-marketing)

**Files:**
- Create: `skills/urun-pazarlama/SKILL.md` + orijinaldeki her `references/` dosyasının uyarlanmış karşılığı (orijinal: `skills/product-marketing/`)
- Modify: `esleme.json`

**Interfaces:**
- Produces: `.agents/urun-pazarlama.md` dosyasının bölüm başlıkları (diğer tüm skill'ler bu başlıklara göre okur). Orijinalin şablon bölümlerini Türkçeleştir. Türkiye için şu bölümleri ekle: satış kanalları (site, pazaryerleri, uygulama mağazaları, WhatsApp, fiziksel), ödeme yöntemleri (iyzico/PayTR/havale/taksit/uygulama içi satın alma), fatura tipi (e-Fatura/e-Arşiv), İYS kaydı var mı, KVKK aydınlatma metni var mı, hitap (sen/siz).

**Her içerik görevinin (Task 6-14) ortak adımları:**

- [ ] **Step 1:** Orijinal klonu güncelle (`git -C <klon> pull`). Orijinal skill'in `SKILL.md` ve tüm `references/` dosyalarını oku, sürüm ve commit'i not et.
- [ ] **Step 2:** Spec §6.1'deki sınıflandırmayı yap: her bölüm için evrensel/ABD'ye özel/çıkarılacak. Kararları SKILL.md sonundaki "## Uyarlama notları" alt başlığına bir satırda yaz (çıkarılan ve değiştirilen bölümler).
- [ ] **Step 3:** Uyarla: spec §5.2 (araç belgesi bağlantıları korunur ve "(İngilizce)" diye işaretlenir; `assets/`/`scripts/` kod dosyaları değiştirilmeden kopyalanır, yalnız açıklamaları uyarlanır) ve §6.1-6.2 kuralları, Global Constraints'teki yönlendirme ve atıf biçimi, `description` Türkçe tetikleyicilerle. Mevzuat noktalarında `pazarlama:pazarlama-mevzuati` (Task 5 referans adlarıyla). Örnekler: e-ticaret, abonelik/SaaS, mobil uygulama kitlelerinden dengeli.
- [ ] **Step 4:** `esleme.json` kaydını `uyarlandi` yap, `upstream_version`/`upstream_commit` doldur. Metadata aynı değerleri taşır, `version: 1.0.0`.
- [ ] **Step 5:** `python scripts/dogrula.py` → hata yok; ABD uyarıları ya giderilmiş ya `abd-bilincli` ile gerekçelendirilmiş. `python -m unittest discover -s tests` → PASS.
- [ ] **Step 6:** gitleaks + commit: `feat: add <tr-ad> skill adapted from <upstream>`.

### Task 7: Faz 0 PR'ı

- [ ] **Step 1:** README'yi güncelle (spec §5.6): kurulum (`python install.py`, Claude'a yaptırma ve "Claude için" adımları: proje yolunu kullanıcıya sor, `python install.py --proje "<yol>"`, banner'ı kod bloğunda göster), ilk iş (işletme bilgisi), skill tablosu (55 satır, durum sütunu `esleme.json`'dan), mevzuat uyarısı, bakım (güncellik kontrolü, yeniden uyarlama adımları), lisans, Made By FALCREB, kısa İngilizce özet. CHANGELOG `[Unreleased]`: 1-2 madde Türkçe.
- [ ] **Step 2:** Bağımsız inceleme ajanı: `pazarlama-mevzuati` ve `urun-pazarlama`'yı "uydurma bilgi, ABD kalıntısı, çeviri kokusu, kişisel bilgi" açısından okur; bulguları düzelt.
- [ ] **Step 3:** Testler + `dogrula.py` + gitleaks → push → PR (başlık: `feat: add infrastructure, law reference and product marketing skill`, açıklama kısa Türkçe, test sonuçlarıyla) → `gh pr merge --merge --delete-branch` → `git fetch` + `git merge --ff-only origin/main`. Sonra `git switch -c feature/faz-1`.

### Task 8-14: Faz 1 skill'leri

Her biri Task 6'daki ortak adımlarla, ayrı commit. Skill'e özel Türkiye odağı:

| Task | Türkçe ← Orijinal | Türkiye odağı (spec §6.2'ye ek) |
|---|---|---|
| 8 | `fiyatlandirma` ← pricing | TL ve enflasyon (oransal kademeler, fiyat güncelleme iletişimi), KDV dahil gösterim, taksit, yıllık plan indirimi, bölgesel fiyat (yurt dışına satanlar için), mağaza komisyonu sonrası net gelir |
| 9 | `odeme-duvari` ← paywalls | App Store/Google Play Türkiye fiyat kademeleri ve abonelik kuralları, deneme süresi ve otomatik yenileme bildirimi (`tuketici-ve-abonelik.md`), Türkçe paywall metni örnekleri |
| 10 | `uygulama-magazasi` ← aso | Türkçe anahtar kelime (karaktersiz yazımlar), Türkiye mağaza vitrinleri, yerel yorum yönetimi, Huawei AppGallery notu |
| 11 | `ilk-kullanim` ← onboarding ve `kayit-akisi` ← signup | İki ayrı skill, iki ayrı commit. Türkiye: telefonla kayıt/SMS doğrulama, e-Devlet ile giriş beklentisi olmadığı notu, KVKK aydınlatma ve açık rızanın kayıt akışında ayrı tutulması, Türkçe boş ekran ve hata metinleri |
| 12 | `abone-kaybi` ← churn-prevention | Kart son kullanma/limit yetersizliği ve banka ret kodları (iyzico/PayTR yeniden deneme), iptal akışında Türk mevzuatı (iptal zorlaştırılamaz), dondurma/indirim teklifleri |
| 13 | `eposta-akislari` ← emails | İYS izin durumu ve bilgilendirme/ticari ileti ayrımı, Türkçe e-posta tonu (sen/siz), Türkiye takvimine bağlı akışlar |
| 14 | `sms-ve-whatsapp` ← sms | TCPA/10DLC → İYS + 6563 + başlık onayı; Türk SMS sağlayıcıları; WhatsApp Business şablon/24 saat penceresi; WhatsApp'ın Türkiye'deki satış kanalı rolü |

(Task 11 iki skill üretir; Faz 1 toplamı 8 skill.)

### Task 15: Faz 1 PR'ı ve v0.1.0 hazırlığı

- [ ] **Step 1:** README skill tablosu ve CHANGELOG güncellenir. CHANGELOG'da `## [0.1.0] - <tarih>` başlığı hazırlanır. `plugin.json` ve `marketplace.json` sürümü `0.1.0`. PROGRESS.md güncellenir (Sıradaki iş: Faz 2 planı).
- [ ] **Step 2:** README'deki "Deneme cümleleri" listesine her Faz 1 skill'i için bir cümle ekle (örn. "Uygulamam için aylık/yıllık abonelik paywall ekranı tasarla"). Gerçek bir Claude oturumunda sahte bir projeye `install.py` ile kurup en az 3 cümleyi dene: doğru skill tetikleniyor mu, çıktı Türkçe ve Türkiye'ye uygun mu? Sonucu PR açıklamasına yaz.
- [ ] **Step 3:** Bağımsız inceleme ajanı: Faz 1'den 3 skill'i (en az `odeme-duvari` ve `sms-ve-whatsapp`) Task 7 Step 2 ölçütleriyle okur; bulguları düzelt.
- [ ] **Step 4:** `python scripts/guncellik_kontrol.py` çalıştır; Faz 1 skill'lerinden orijinali bu arada değişen varsa o skill'i yeniden uyarla (ortak adımlar).
- [ ] **Step 5:** Testler + doğrulama + gitleaks → push → PR (`feat: add subscription and mobile app skills (phase 1)`) → merge → ff.
- [ ] **Step 6: DUR.** Kullanıcıdan iki onay iste, onaysız yapma: (a) repoyu public yapmak, (b) `v0.1.0` tag'ini atmak. Onaydan sonra `gh repo edit --visibility public --accept-visibility-change-consequences`, tag, ve public kurulumun GitHub'dan (`berkantshn/marketingskills-tr`) çalıştığını kısa yolda sahte ev ile bir kez daha doğrula.
