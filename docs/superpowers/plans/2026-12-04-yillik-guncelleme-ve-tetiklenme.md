# Yıllık Tutar Güncellemesi ve Tetiklenme Testleri — Uygulama Planı

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Yıllık tutarlar eskiyince doğrulayıcının uyarması, GitHub Actions'ın yeni tutarları Claude ile araştırıp PR açması, skill tetiklenme testleri ve mali müşavir soru listesi.

**Architecture:** `scripts/dogrula.py`'ye iki tarih kuralı ve bir JSON çıktısı eklenir; içerikteki yıllık tutarlar `<!-- yillik: YYYY -->` ile işaretlenir. Yeni `yillik-tutarlar.yml` iş akışı eskiyenleri bulur, `claude -p` ile araştırma + bağımsız doğrulama yaptırır, kendi adımlarıyla test/tarama/commit/PR yapar. `scripts/tetiklenme_testi.py` akıştaki ilk `pazarlama:` Skill çağrısını yakalar.

**Tech Stack:** Python 3.9+ (yalnız standart kütüphane, `unittest`), GitHub Actions (ubuntu-latest), Claude Code CLI (`@anthropic-ai/claude-code`), gitleaks, `gh`.

**Spec:** `docs/superpowers/specs/2026-12-04-yillik-guncelleme-ve-tetiklenme-design.md`

## Global Constraints

- Python yalnız standart kütüphane; Python 3.9 uyumlu (`from __future__ import annotations`).
- Yeni kurallar **uyarı** üretir; eskimiş tarih yüzünden `dogrula.py` çıkış kodu 1 olmaz. Bozuk işaret sözdizimi ise **hata**dır (kendi içeriğimiz, takvimden bağımsız).
- İşaret biçimi tam olarak: `<!-- yillik: YYYY -->` (regex `<!--\s*yillik:\s*(\d{4})\s*-->`).
- "Eski doğrulama" eşiği: 365 gün. Doğrulama satırı regex'i: `Doğrulama:\s*(\d{4}-\d{2}-\d{2})`.
- Bot bölümün `Doğrulama:` satırına dokunmaz; güncellenen tutarın ardına `(YYYY tutarı; kaynak: <adres>; doğrulama: YYYY-MM-DD)` yazar.
- Otomatik PR hiçbir zaman otomatik merge edilmez. Bot commit kimliği: `github-actions[bot]` / `41898282+github-actions[bot]@users.noreply.github.com`.
- Branch adı `chore/yillik-tutarlar-YYYY-MM`; commit `docs(pazarlama-mevzuati): update YYYY annual amounts`; PR başlığı İngilizce, gövdesi Türkçe.
- Token yalnız `CLAUDE_CODE_OAUTH_TOKEN` secret'ında; hiçbir adım değerini yazdırmaz.
- Repo dosyalarına yerel klasör yolu ve kişisel bilgi girmez (`dogrula.py` yakalar).
- README, yorumlar, talimat dosyaları Türkçe; commit mesajları İngilizce conventional commits, sonunda `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- Her PR öncesi: `python -m unittest discover -s tests`, `python scripts/dogrula.py`, staged dosyalarda `python ~/.claude/scripts/gitleaks-tara.py .`.

## Review Focus

1. Bozuk işaret (`<!-- yillik: 26 -->`, `<!-- yillik:2026-->` boşluksuz, `<!-- yilik: 2026 -->`): boşluksuz olan geçerli sayılmalı; iki haneli yıl ve yazım hatası hata vermeli, sessizce "hiç eskimeyen" tutar olmamalı → Task 1 testleri.
2. Gelecek yılın işareti (2026'da `yillik: 2027`): bot yürürlükte olmayan tutar yazmış olabilir; uyarı vermeli → Task 1 testi.
3. Geçersiz tarih (`Doğrulama: 2026-13-40`): çökmemeli, uyarı vermeli → Task 1 testi.
4. Claude'un `skills/pazarlama-mevzuati/` dışında dosya değiştirmesi: iş akışı PR açmadan durmalı ve issue açmalı → Task 5 adımı.
5. Akışta Skill çağrısı hiç yoksa veya önce `superpowers:` gibi başka bir Skill gelirse: tetiklenme betiği `pazarlama:` olmayanı atlamalı, hiç yoksa "açılmadı" demeli → Task 6 testleri.

---

## PR (a): işaret ve doğrulayıcı — branch `feature/yillik-isaret`

### Task 1: Doğrulayıcıya tarih kuralları

**Files:**
- Modify: `scripts/dogrula.py` (yeni sabitler üstte; yeni fonksiyonlar `bayat_not_tara`'dan sonra; `repo_denetle` ve `main` imzaları; modül docstring'indeki kullanım satırı)
- Test: `tests/test_dogrula.py` (yeni `class TarihKurallariTest`)

**Interfaces:**
- Produces:
  - `yillik_isaret_tara(metin: str, dosya: str, bugun: date) -> list[Bulgu]`
  - `eski_dogrulama_tara(metin: str, dosya: str, bugun: date) -> list[Bulgu]`
  - `eskiyen_yillik_tutarlar(kok: Path, bugun: date) -> list[dict]` — her öğe `{"dosya": "skills/...md", "satir": int, "yil": int, "metin": str}` (satırın kendisi, sondaki boşluk kırpılmış)
  - `repo_denetle(kok: Path, bugun: Optional[date] = None) -> list[Bulgu]` (None → `date.today()`)
  - CLI: `--bugun YYYY-MM-DD`, `--eskiyenler-json` (yalnız JSON listesini stdout'a yazar, `ensure_ascii=False`, `indent=2`; çıkış 0)

- [ ] **Step 1: Testleri yaz** (`TarihKurallariTest`, `bugun = date(2027, 1, 15)`):
  - `test_eskiyen_isaret_uyari`: `"Bedel 15.309,60 TL. <!-- yillik: 2026 -->"` → 1 bulgu, seviye `uyari`, satır 1, mesajda `"2026"` geçer.
  - `test_guncel_isaret_bulgusuz`: `yillik: 2027` → `[]`.
  - `test_bosluksuz_isaret_gecerli`: `<!--yillik:2026-->` → 1 uyarı (hata değil).
  - `test_bozuk_isaret_hata`: `<!-- yillik: 26 -->` ve `<!-- yilik: 2026 -->` → her biri 1 `hata`. (Bozuk desen: `<!--\s*yill?i[a-z]*\s*:` ile başlayıp tam regex'e uymayan.)
  - `test_gelecek_yil_uyari`: `yillik: 2028` → 1 uyarı, mesajda "henüz yürürlükte değil".
  - `test_eski_dogrulama_uyari`: `"- Doğrulama: 2026-01-14"` → 1 uyarı; `"- Doğrulama: 2026-01-15"` → `[]` (tam 365 gün eski değil sayılır).
  - `test_gecersiz_dogrulama_tarihi_uyari`: `"Doğrulama: 2026-13-40"` → 1 uyarı, çökmez.
  - `test_eskiyenler_json`: `repo_kur` ile tek skill, referansında iki işaretli satır (2026 ve 2027) → `eskiyen_yillik_tutarlar(kok, bugun)` tek öğe döner, alanları beklenen.
  - `test_main_eskiyenler_json_cikis_sifir`: `main(["--kok", kok, "--bugun", "2027-01-15", "--eskiyenler-json"])` → 0; stdout `json.loads` ile liste.
  - `test_main_eskiyen_tutar_cikis_kodunu_bozmaz`: aynı repo, `--eskiyenler-json` olmadan → 0.

- [ ] **Step 2: Çalıştır, kalmalı:** `python -m unittest tests.test_dogrula -v` → yeni testler `AttributeError`/FAIL.

- [ ] **Step 3: Uygula.** Kurallar yalnız `skills/` altındaki `.md` dosyalarına uygulanır (`repo_denetle`'deki mevcut `if yol.suffix == ".md" and goreli.startswith("skills/")` bloğuna eklenir). Eski doğrulama: `(bugun - tarih).days > 365`. Gelecek yıl: `yil > bugun.year`.

- [ ] **Step 4: Çalıştır, geçmeli:** `python -m unittest discover -s tests` → `OK`.

- [ ] **Step 5: Gerçek repoda dene:** `python scripts/dogrula.py` → bugünle çıktı yok, çıkış 0 (henüz işaret yok; 2025-12-04'ten eski `Doğrulama:` yoksa uyarı da yok).

- [ ] **Step 6: Commit** — `feat(dogrula): warn on stale annual amounts and old verification dates`

### Task 2: Yıllık tutarları işaretle

**Files:**
- Modify: `skills/pazarlama-mevzuati/references/*.md` (en az: `cekilis-ve-kampanya.md`, `iys-ticari-ileti.md`, `kvkk.md`, `tuketici-ve-abonelik.md`, `pazaryeri-ve-vergi.md`, `indirim-ve-fiyat.md`, `teyit-gerekenler.md`), gerekirse diğer skill'ler
- Modify: `skills/pazarlama-mevzuati/SKILL.md:108` civarı (bakım kuralına işaret cümlesi)
- Modify: `README.md` "Bakım" bölümü, `CHANGELOG.md` `[Unreleased]`

**Interfaces:**
- Consumes: Task 1 `--bugun`, `--eskiyenler-json`.
- Produces: işaretli içerik; Task 5 bunu okur.

- [ ] **Step 1: Aday satırları bul:** `grep -rnE "20[0-9]{2} (yılı|için)|[0-9.]+,?[0-9]* TL" skills --include=*.md` çıktısından yalnız **her yıl resmî olarak yeniden belirlenen** tutarları seç (idari para cezaları, çekiliş başvuru bedeli, küçük ödül sınırı, tüketici hakem heyeti sınırı, e-Fatura/e-Arşiv eşikleri, TCMB faizi gibi). Örnek fiyatlar (`aylık 149 TL`), sabit oranlar (`%15`) işaretlenmez. Şüpheli satırları listeye yaz; uygulama sonunda kullanıcıya göster.
- [ ] **Step 2: İşaretle:** seçilen her satırın sonuna `<!-- yillik: 2026 -->`. Tablo satırında `|` sonrasına.
- [ ] **Step 3: SKILL.md bakım cümlesi:** 108. satırdaki kurala ekle: "Her yıl yeniden belirlenen tutarın satırına `<!-- yillik: YYYY -->` koy; yıl değişince doğrulayıcı uyarır ve aylık iş akışı güncellemeyi dener."
- [ ] **Step 4: Doğrula:** `python scripts/dogrula.py` → çıkış 0, uyarı yok. `python scripts/dogrula.py --bugun 2027-01-15 --eskiyenler-json` → işaretlenen satır sayısı kadar öğe. `python -m unittest discover -s tests` → OK.
- [ ] **Step 5: README Bakım ve CHANGELOG:** Bakım'a iki madde (işaret kuralı; `--bugun` ile deneme). CHANGELOG `[Unreleased]` → "Eklenenler": yıllık tutar işareti ve doğrulayıcı uyarıları.
- [ ] **Step 6: Commit** — `docs(pazarlama-mevzuati): mark annual amounts with expiry year`; tasarım belgesi ve bu plan ayrı commit (`docs: add annual update and trigger eval design and plan`); PR (a) aç, merge et.

---

## PR (b): otomatik yıllık güncelleme — branch `feature/yillik-guncelleme-is-akisi`

### Task 3: Sürüm ve CHANGELOG betiği

**Files:**
- Create: `scripts/surum_artir.py`
- Test: `tests/test_surum_artir.py`

**Interfaces:**
- Produces: `yama_artir(skill_md: Path) -> str` (yeni sürümü döner; `metadata.version: X.Y.Z` → `X.Y.Z+1`, dosyanın geri kalanı bayt bayt aynı), `changelog_ekle(changelog: Path, bolum: str, madde: str) -> None` (`## [Unreleased]` altındaki `### <bolum>` başlığına `- <madde>` ekler; başlık yoksa `[Unreleased]`'ın hemen altına oluşturur). CLI: `python scripts/surum_artir.py --skill skills/pazarlama-mevzuati/SKILL.md --changelog CHANGELOG.md --bolum Değiştirilenler --madde "<metin>"`; yeni sürümü stdout'a yazar.

- [ ] **Step 1: Testler:** `test_yama_artir` (1.4.0 → 1.4.1, başka satır değişmez), `test_surum_yoksa_hata` (`ValueError`), `test_changelog_var_olan_basliga_ekler`, `test_changelog_baslik_yoksa_olusturur`, `test_crlf_korunur` (CRLF dosyada satır sonu CRLF kalır).
- [ ] **Step 2: Kalmalı:** `python -m unittest tests.test_surum_artir -v`.
- [ ] **Step 3: Uygula.**
- [ ] **Step 4: Geçmeli:** `python -m unittest discover -s tests` → OK.
- [ ] **Step 5: Commit** — `feat(scripts): add version bump and changelog helper`

### Task 4: Claude talimat dosyaları

**Files:**
- Create: `scripts/yillik_guncelleme_talimati.md`, `scripts/yillik_dogrulama_talimati.md`

Bunlar betik değil, `claude -p`'ye verilen Türkçe talimatlardır. Test yok; içerik şu kuralları **kesin** içerir:

- [ ] **Step 1: Araştırma talimatı:** girdi `eskiyenler.json` (repo kökünde) ve hedef yıl (`HEDEF_YIL` ortam değişkeni; iş akışı talimatın başına "Hedef yıl: YYYY" satırı ekler). Her öğe için: yalnız resmî kaynak (Resmî Gazete, ilgili kurumun sitesi — KVKK, Ticaret Bakanlığı, Milli Piyango İdaresi, GİB, TCMB); yeni tutar yalnız hedef yılda **yürürlükteyse** yazılır; satırdaki tutar değiştirilir, işaret yılı güncellenir, tutarın ardına `(YYYY tutarı; kaynak: <adres>; doğrulama: <bugün>)` eklenir; bölümün `Doğrulama:` satırına dokunulmaz; bulunamayan tutara dokunulmaz. Sadece `skills/pazarlama-mevzuati/` altındaki dosyalar düzenlenir. Sonunda repo kökünde `guncelleme-raporu.md` yazılır: tablo `| Dosya:satır | Eski | Yeni | Kaynak | Durum |`, durum `güncellendi` / `bulunamadı — <neden>`.
- [ ] **Step 2: Doğrulama talimatı:** `git diff` çıktısı talimata eklenir (iş akışı ekler; Claude'da Bash yok). Her değişen tutar için kaynak adresini aç, tutarın kaynakta aynen yazdığını ve hedef yılda yürürlükte olduğunu kontrol et; tutmayanı eski hâline döndür (eski satır diff'te var) ve rapordaki durumunu `doğrulanamadı — <neden>` yap. Rapor dışında yeni dosya yazma.
- [ ] **Step 3: Commit** — `feat(scripts): add Claude instructions for annual amount updates`

### Task 5: `yillik-tutarlar.yml` iş akışı

**Files:**
- Create: `.github/workflows/yillik-tutarlar.yml` (spec "aynı dosyada ayrı job" diyordu; `deneme`/`bugun` girdileri mevcut aylık kontrolü etkilemesin diye ayrı dosya — aynı takvim)
- Modify: `README.md` "Bakım" (kurulum: token, repo ayarı, deneme), `CHANGELOG.md`

**Interfaces:**
- Consumes: Task 1 CLI, Task 3 CLI, Task 4 dosyaları.

Tetikleyiciler: `schedule: '30 6 1 * *'` (aylık kontrolden 30 dk sonra) ve `workflow_dispatch` girdileri `deneme` (boolean, varsayılan false), `bugun` (string, boş; yalnız `deneme` true iken kullanılır, aksi hâlde adım hata verir). İzinler: `contents: write`, `pull-requests: write`, `issues: write`. `concurrency: yillik-tutarlar`.

- [ ] **Step 1: Adımları yaz** (her biri ayrı `name:`, Türkçe):
  1. checkout (`fetch-depth: 0`), setup-python 3.12.
  2. Tarih: `BUGUN` = deneme ise girdi, değilse `date -u +%F`; `HEDEF_YIL` = BUGUN'un yılı; `AY` = `YYYY-MM`.
  3. `python scripts/dogrula.py --bugun "$BUGUN" --eskiyenler-json > eskiyenler.json`; `jq length` 0 ise sonraki adımlar atlanır.
  4. Açık PR kontrolü: `gh pr list --state open --json headRefName --jq '[.[]|select(.headRefName|startswith("chore/yillik-tutarlar-"))]|length'` > 0 ise "önce açık PR merge edilmeli" yazıp atla.
  5. Token kontrolü: `secrets.CLAUDE_CODE_OAUTH_TOKEN` boşsa issue "Yıllık tutarlar eskidi; otomatik güncelleme için token kurulmamış (AY)" (deneme değilse; aynı başlıkta açık issue varsa açmaz) ve dur.
  6. setup-node (LTS), `npm install -g @anthropic-ai/claude-code`.
  7. Araştırma: `claude -p "<Hedef yıl satırı + talimat dosyası>" --allowedTools "Read Edit Write Glob Grep WebSearch WebFetch" --disallowedTools "Bash" --max-turns 80 --output-format json > arastirma.json`. Çıkış ≠ 0 → "elle bakılmalı" issue'su (deneme değilse) ve dur.
  8. Kapsam kontrolü: `git status --porcelain` içindeki her yol `skills/pazarlama-mevzuati/` altında ya da `guncelleme-raporu.md`, `eskiyenler.json`, `arastirma.json` olmalı; değilse dur + issue.
  9. Doğrulama: talimat + `git diff -- skills/` ile ikinci `claude -p` (aynı araçlar, `--max-turns 60`).
  10. `python scripts/dogrula.py` ve `python -m unittest discover -s tests`; başarısızsa dur + issue.
  11. `git diff --quiet -- skills/` ise değişiklik yok: rapordaki "bulunamadı" satırlarıyla issue "Yıllık tutarlar bulunamadı (AY)" (deneme değilse) ve dur.
  12. `python scripts/surum_artir.py --skill skills/pazarlama-mevzuati/SKILL.md --changelog CHANGELOG.md --bolum Değiştirilenler --madde "pazarlama-mevzuati: HEDEF_YIL yıllık tutarları güncellendi (otomatik araştırma, kaynaklı)."`
  13. gitleaks: sabit sürümlü resmî Linux sürümünü indir, sürüm sayfasındaki checksum ile doğrula; `git add skills/pazarlama-mevzuati CHANGELOG.md`; `gitleaks git --staged --redact --no-banner` (uygulama anında kurulan sürümün staged tarama komutunu `gitleaks --help` ile teyit et). Bulgu → dur + issue (değer yazdırılmaz).
  14. Deneme ise: `git diff --staged > degisiklik.diff`; `actions/upload-artifact` ile `guncelleme-raporu.md`, `degisiklik.diff`, `eskiyenler.json`; dur.
  15. Değilse: bot kimliğiyle commit (Global Constraints'teki mesaj), `chore/yillik-tutarlar-AY` branch'ine push, `gh pr create --base main --title "docs(pazarlama-mevzuati): update HEDEF_YIL annual amounts" --body-file guncelleme-raporu.md` (gövdenin başına Türkçe bir giriş paragrafı ve "otomatik merge edilmez, kaynakları kontrol et" notu).
  - `eskiyenler.json`, `arastirma.json`, `guncelleme-raporu.md` hiçbir zaman commit'e girmez (`.gitignore`'a ekle).
- [ ] **Step 2: Sözdizimi kontrolü:** `python -c "import yaml,sys; yaml.safe_load(open('.github/workflows/yillik-tutarlar.yml'))"` (PyYAML yoksa `pip install pyyaml` geçici ortama) ve varsa `actionlint`.
- [ ] **Step 3: README Bakım:** kullanıcı adımları — (1) terminalde `claude setup-token`, (2) `gh secret set CLAUDE_CODE_OAUTH_TOKEN --repo berkantshn/marketingskills-tr` ve token'ı yapıştır (değer sohbete/dosyaya yazılmaz), (3) Settings → Actions → "Allow GitHub Actions to create and approve pull requests", (4) deneme: Actions → "Yıllık tutarlar" → `deneme: true`, `bugun: 2027-01-15`.
- [ ] **Step 4: Commit** — `ci: add monthly annual-amount update workflow`; PR (b) aç, merge et.
- [ ] **Step 5: Kurulum ve deneme (merge sonrası, kullanıcıyla):** kullanıcı token'ı kaydeder; repo ayarı `gh api -X PUT repos/berkantshn/marketingskills-tr/actions/permissions/workflow -f default_workflow_permissions=read -F can_approve_pull_request_reviews=true`; `gh workflow run yillik-tutarlar.yml -f deneme=true -f bugun=2027-01-15`; bitince artifact'i indir, raporu kullanıcıya özetle. Beklenen: iş akışı yeşil, PR/issue yok, rapor her işaretli satır için bir durum içerir. Sorun çıkarsa ayrı `fix/` PR'ı.

---

## PR (c): tetiklenme testleri — branch `feature/tetiklenme-testleri`

### Task 6: Tetiklenme betiği ve cümle listesi

**Files:**
- Create: `scripts/tetiklenme_testi.py`, `evals/tetiklenme.json`
- Test: `tests/test_tetiklenme.py`, örnek akışlar `tests/veri/akis_*.jsonl`
- Modify: `README.md` "Bakım", `CHANGELOG.md`

**Interfaces:**
- Produces:
  - `ilk_pazarlama_skill(satirlar: Iterable[str]) -> Optional[str]` — stream-json satırlarından `type=="assistant"` mesajlarındaki `tool_use` blokları içinde `name=="Skill"` ve `input.skill` `pazarlama:` ile başlayan ilk değeri, önek atılmış hâlde döner (`"pazarlama-mevzuati"`); bozuk JSON satırları atlanır.
  - `gecti_mi(beklenen: list[str], acilan: Optional[str]) -> bool`
  - `ozet(sonuclar: list[dict]) -> str` — "X/Y geçti" + kalanların `cumle → beklenen / açılan` listesi + en sık karışan çiftler.
  - `calistir(cumle: str, repo: Path, model: Optional[str], zaman_asimi: int) -> Optional[str]` — boş geçici klasörde `claude -p <cumle> --setting-sources project --plugin-dir <repo> --allowedTools Skill --max-turns 3 --output-format stream-json --verbose --no-session-persistence` (+ `--model`); stdout'u satır satır okur, ilk `pazarlama:` Skill'de süreci sonlandırır.
  - CLI: `--model`, `--paralel N` (varsayılan 4), `--sadece <skill>`, `--json <dosya>`; çıkış 0 hepsi geçerse, 1 değilse.
- `evals/tetiklenme.json`: `[{"cumle": str, "beklenen": [str, ...]}]`; 55 skill'in her biri en az bir kez `beklenen`de; README'deki deneme cümleleri + karşılaştırma denemesinin 25 sorusu (beklenen alanındaki `/` ile ayrılan adlar liste olur).

- [ ] **Step 1: Testler:** `test_ilk_pazarlama_skill_bulunur`, `test_baska_skill_atlanir` (önce `superpowers:brainstorming`, sonra `pazarlama:fiyatlandirma` → `"fiyatlandirma"`), `test_skill_yoksa_none`, `test_bozuk_satir_atlanir`, `test_gecti_mi_coklu_beklenen`, `test_ozet_sayilar`, `test_eval_listesi_tum_skilleri_kapsar` (`evals/tetiklenme.json`'daki beklenenlerin birleşimi ⊇ `skills/` altındaki klasör adları, ve her beklenen geçerli bir skill adı).
- [ ] **Step 2: Kalmalı:** `python -m unittest tests.test_tetiklenme -v`.
- [ ] **Step 3: Uygula** (`calistir` test edilmez; `subprocess.Popen`, `terminate()` + `wait(5)`, sonra gerekirse `kill()`; Windows'ta `claude` yolu `shutil.which("claude") or shutil.which("claude.cmd")`).
- [ ] **Step 4: Geçmeli:** `python -m unittest discover -s tests` → OK; `python scripts/dogrula.py` → 0.
- [ ] **Step 5: Gerçek çalıştırma:** `python scripts/tetiklenme_testi.py --json <geçici klasör>/sonuc.json`; özet kullanıcıya raporlanır. Kalan cümleler için skill açıklaması değiştirilmez (ayrı iş); README Bakım'a "ne zaman çalıştırılır" ve son sonuç (tarih, X/Y) yazılır.
- [ ] **Step 6: Commit** — `test: add skill trigger evals and runner`; PR (c) aç, merge et.

---

## PR (d): mali müşavir soruları — branch `docs/mali-musavir-sorulari`

### Task 7: Soru listesi

**Files:**
- Create: `docs/mali-musavir-sorulari.md`

- [ ] **Step 1:** `skills/pazarlama-mevzuati/references/teyit-gerekenler.md` ve `pazaryeri-ve-vergi.md`'den açık/kısmen çözülmüş **vergi ve muhasebe** maddelerini çıkar (hukuk soruları dışarıda). En önemli 5-10'unu seç: ölçüt, yanlışsa kullanıcının parasını en çok etkileyecek olan.
- [ ] **Step 2:** Her soru: başlık, tek paragraf soru, "Pakette şu an yazan:" (bir-iki cümle + kaynak), "Teyit için:" (müşavirin bakacağı belge). Giriş: bunun bir Claude Code skill paketi olduğu ve sorunun neden sorulduğu, 3 cümle. Hedef okur mali müşavir; teknik terim yok.
- [ ] **Step 3:** `python scripts/dogrula.py` → 0. Commit — `docs: add accountant question list`; PR (d) aç, merge et.

---

## Kapanış

- [ ] PROGRESS.md ve CHANGELOG `/yukle` akışıyla güncellenir (kullanıcı isterse).
