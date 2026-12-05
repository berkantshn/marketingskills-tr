# Cevap Biçimi ve Tetiklenme Düzeltmeleri — Uygulama Planı

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Skill cevaplarının önce istenen çıktıyı vermesi, kısa olması ve iç ayrıntı sızdırmaması; tetiklenmeyen skill'lerin açılması; sonucun yeniden ölçülmesi.

**Architecture:** Ortak "Cevap biçimi" bloğu `scripts/dogrula.py`'de tek sabit olarak durur; `scripts/cevap_bicimi_ekle.py` bunu her `SKILL.md`'ye yazar, doğrulayıcı birebir varlığını denetler. Mevzuat ve plan skill'lerinde hedefli metin değişiklikleri, dört skill'de açıklama eklemeleri. Ölçüm oturumun geçici klasöründe, önceki karşılaştırma altyapısıyla.

**Tech Stack:** Python 3.9+ standart kütüphane, `unittest`; Claude Code CLI (ölçüm).

**Spec:** `docs/superpowers/specs/2026-12-05-cevap-bicimi-design.md`

## Global Constraints

- Blok başlığı tam olarak `## Cevap biçimi (bütün skill'lerde ortak)`; metni spec §4.1'deki dört madde, birebir.
- Blok, frontmatter sonrası gövdede ilk `## ` başlığının hemen önüne gelir; önünde ve arkasında birer boş satır.
- Eksik veya farklı blok doğrulayıcıda **hata**.
- `SKILL.md` 500 satırı aşamaz; `description` en çok 1024 karakter.
- İçerik değişen her skill'in `metadata.version`'ı artar: blok eklenenlerde yama, `pazarlama-mevzuati` ve `pazarlama-plani`'de küçük sürüm (1.4.0 → 1.5.0, X.Y.Z → X.(Y+1).0).
- Referans dosyalarının içeriği ve kaynak satırları değişmez.
- Repo dosyalarına yerel yol ve kişisel bilgi girmez.

## Review Focus

1. CRLF satır sonlu bir `SKILL.md`'ye blok eklenince dosya CRLF kalmalı → Task 1 testi `test_crlf_korunur`.
2. Betik ikinci kez çalışınca blok çoğalmamalı; blok metni değişmişse eskisi yenisiyle değişmeli → Task 1 testleri `test_tekrar_calisinca_cogalmaz`, `test_eski_blok_guncellenir`.
3. Gövdede `##` başlığı olmayan bir SKILL.md: blok atıf satırından önce, gövdenin sonuna eklenmeli, atıf satırı son satır kalmalı → Task 1 testi `test_basliksiz_govde`.
4. Kod bloğu içindeki `## ` satırı ilk başlık sayılmamalı → Task 1 testi `test_kod_blogundaki_baslik_sayilmaz`.
5. Blok eklemesiyle 500 satırı aşan skill → doğrulayıcı hatası; Task 1 Step 6'da kontrol.

---

### Task 1: Ortak blok, ekleme betiği ve doğrulayıcı kuralı

**Files:**
- Modify: `scripts/dogrula.py` (sabit `CEVAP_BICIMI_BLOGU`, `skill_denetle` içinde kontrol)
- Create: `scripts/cevap_bicimi_ekle.py`
- Modify: `tests/test_dogrula.py` (`skill_metni` yardımcısı bloğu varsayılan olarak içerir; yeni testler)
- Create: `tests/test_cevap_bicimi_ekle.py`
- Modify: `skills/*/SKILL.md` (55 dosya; betikle)

**Interfaces:**
- Produces: `dogrula.CEVAP_BICIMI_BLOGU: str` (başlık + dört madde, sonunda `\n` yok); `cevap_bicimi_ekle.blok_yerlestir(metin: str) -> str`; CLI `python scripts/cevap_bicimi_ekle.py [--surum-artir]` (bütün `skills/*/SKILL.md`; `--surum-artir` değişen dosyalarda `surum_artir.yama_artir` çağırır; değişen dosya sayısını yazar).

- [ ] **Step 1: Testler.** `test_dogrula.py`: `test_cevap_bicimi_eksik_hata` (blok yok → 1 hata, mesajda "Cevap biçimi"), `test_cevap_bicimi_farkli_hata` (bir kelimesi değişmiş → hata), mevcut testlerin hepsi blok varken geçer (yardımcı güncellenir). `test_cevap_bicimi_ekle.py`: `test_ilk_basliktan_once_eklenir`, `test_tekrar_calisinca_cogalmaz`, `test_eski_blok_guncellenir` (başlık aynı, maddeler farklı → yenisiyle değişir), `test_basliksiz_govde`, `test_kod_blogundaki_baslik_sayilmaz`, `test_crlf_korunur`.
- [ ] **Step 2: Kalmalı:** `python -m unittest discover -s tests` → yeni testler FAIL/ERROR.
- [ ] **Step 3: Uygula.** Eski blok, başlık satırından bir sonraki `## ` başlığına kadar olan bölümdür.
- [ ] **Step 4: Geçmeli:** `python -m unittest discover -s tests` → OK.
- [ ] **Step 5: Betiği çalıştır:** `python scripts/cevap_bicimi_ekle.py --surum-artir` → "55 dosya güncellendi"; ikinci çalıştırma → "0 dosya".
- [ ] **Step 6: Doğrula:** `python scripts/dogrula.py` → çıkış 0 (500 satır aşımı varsa o skill'in bir bölümünü `references/`'a taşı ve bağla).
- [ ] **Step 7: Commit** — `feat(skills): add shared answer-format rules to every skill`.

### Task 2: `pazarlama-mevzuati` cevap biçimi

**Files:** Modify `skills/pazarlama-mevzuati/SKILL.md` (kural 3 satır 21; "Çıktı biçimi" bölümü; satır 94 cümlesi; `metadata.version` 1.5.0)

- [ ] **Step 1:** Kural 3'ü spec §4.2'ye göre yeniden yaz: kaynak `references/`'tan alınır, cevabın sonundaki "Kaynaklar" listesinde (kanun/yönetmelik + madde) verilir; doğrulama tarihi listenin altında tek satır; madde başına kaynak yalnız kullanıcı ayrıntılı hukuki not isterse.
- [ ] **Step 2:** "Çıktı biçimi": adım 2'den `Kaynak:`/`Doğrulama:` satırı zorunluluğunu çıkar; adım 4 "Teyit edilecekler" → "Netleşmeyen noktalar: kullanıcıya dosya veya madde numarası vermeden, kime sorulacağıyla"; yeni adım "Kaynaklar listesi + tek satır doğrulama tarihi"; yeni kural: soru uygulama da istiyorsa ilgili skill'i (ör. `analitik`, `donusum-takibi`, `metin-yazarligi`) açıp uygulanabilir çıktıyı ver.
- [ ] **Step 3:** Satır 94: "aktarır" cümlesine "cevabın sonundaki Kaynaklar listesinde" ekle.
- [ ] **Step 4:** `python scripts/dogrula.py` → 0; `python -m unittest discover -s tests` → OK.
- [ ] **Step 5: Commit** — `docs(pazarlama-mevzuati): move sources to a short list at the end of answers`.

### Task 3: `pazarlama-plani` ölçek kuralı

**Files:** Modify `skills/pazarlama-plani/SKILL.md` ("Çıktı biçimi" ~satır 313, "Plan ne kadar kapsamlı olmalı" ~satır 349, "Uyarlama notları", `metadata.version` küçük sürüm)

- [ ] **Step 1:** Spec §4.3: küçük/tek şubeli/tek kişilik işletmede varsayılan kısa uygulama planı (1.000-2.500 kelime; hedef, aylık bütçe tablosu, hafta hafta işler, ölçüm, hukuki kontrol listesi); 13 bölümlük plan istenirse veya yatırım almış/ekip yönetecek şirket için. "Varsayılan olarak kapsamlı ol" ve "8.000-12.000 kelime" ifadeleri bu ayrıma göre yeniden yazılır. İç sayıların (fikir kataloğu numarası, puan, açık karar numarası) kullanıcıya gösterilmeyeceği cümlesi eklenir.
- [ ] **Step 2:** Uyarlama notlarına bilinçli sapma cümlesi.
- [ ] **Step 3:** `python scripts/dogrula.py` → 0; testler OK.
- [ ] **Step 4: Commit** — `docs(pazarlama-plani): default to a short action plan for small businesses`.

### Task 4: Tetiklenme açıklamaları

**Files:** Modify `description` + yama sürümü: `skills/urun-pazarlama/SKILL.md`, `skills/metin-duzeltme/SKILL.md`, `skills/pazarlama-donguleri/SKILL.md`, `skills/pazarlama-mevzuati/SKILL.md`

- [ ] **Step 1:** Açıklamalara tırnaklı örnek cümleler ekle: urun-pazarlama — 'işletme bilgilerimi hazırla', 'işletmemi tanıt', 'pazarlama bağlam dosyası oluştur'; metin-duzeltme — 'bu metni düzelt', 'sadeleştir', 'kısalt', 'ürün açıklamasını düzelt'; pazarlama-donguleri — 'her hafta kendiliğinden kontrol eden yapay zekâ', 'otomatik takip döngüsü', 'düzenli çalışan ajan'; pazarlama-mevzuati — 'yorum karşılığı indirim veya hediye olur mu'. Her açıklama ≤1024 karakter.
- [ ] **Step 2:** `python scripts/dogrula.py` → 0.
- [ ] **Step 3: Tetiklenme (yalnız bu skill'ler):** `python scripts/tetiklenme_testi.py --sadece <skill>` her biri için → ilgili cümleler geçer.
- [ ] **Step 4: Commit** — `fix(skills): add natural trigger phrases to four skill descriptions`.

### Task 4a: Skill listesi bütçesi (spec §4.4a)

**Files:** `scripts/dogrula.py` (açıklama sınırı 250), `tests/test_dogrula.py`; `install.py` (`ayarlara_skill_butcesi_yaz(ayar_dosyasi: Path, oran: float = 0.03) -> str`, "eklendi"/"zaten-var", bozuk JSON → ValueError, daha yüksek değeri düşürmez; `main` autoUpdate'ten sonra çağırır), `tests/test_install.py`; 55 `skills/*/SKILL.md` description + yama sürümü; README kurulum notu.

- [ ] **Step 1: Testler:** `test_aciklama_251_karakter_hata` (250 geçer, 251 hata); `test_butce_eklenir`, `test_butce_yuksek_deger_korunur`, `test_butce_dusuk_deger_yukseltilir`, `test_butce_bozuk_json_dokunulmaz`, `test_butce_diger_ayarlar_korunur`.
- [ ] **Step 2: Kalmalı**, **Step 3: Uygula**, **Step 4: Geçmeli** (`python -m unittest discover -s tests`).
- [ ] **Step 5:** 55 açıklamayı yeniden yaz (≤250, en önemli kullanım başta, 2-3 doğal Türkçe ifade); `python scripts/dogrula.py` → 0.
- [ ] **Step 6:** Açıklamasız skill sayımı (Claude'a listeyi sor) → 0; tetiklenme testi varsayılan modelde ≥78/80 ve `--model sonnet` ile çalıştırılır.
- [ ] **Step 7: Commit** — `fix(skills): shorten descriptions to fit the skill listing budget` ve `feat(install): raise skill listing budget in the target project`.

### Task 5: Ölçüm ve belgeleme

**Files:** Modify `README.md` (Bakım madde 7 sonuç cümlesi; yeni "Karşılaştırma" özeti), `CHANGELOG.md`

- [ ] **Step 1:** Geçici klasörde q09, q19, q22, q23, q01, q08, q15, q25'i yalnız skill'li kolda önceki komutla yeniden çalıştır (`--plugin-dir` bu branch).
- [ ] **Step 2:** Yeni skill'li cevap vs önceki skill'siz cevap, rastgele A/B, önceki değerlendirici talimatıyla kör puanlat (2 değerlendirici × 4 soru).
- [ ] **Step 3:** Sızıntı taraması: yeni cevaplarda `\.md\b`, `pazarlama:`, `references/`, `teyit` geçiş sayısı → 0 beklenir.
- [ ] **Step 4:** Tetiklenme testi 80 cümle → ≥78 beklenir.
- [ ] **Step 5:** Başarı ölçütü (spec §4.5) karşılanmazsa dur, sonucu kullanıcıya göster. Karşılanırsa README ve CHANGELOG'a sonuçları yaz; commit `docs: record answer-format evaluation results`.
- [ ] **Step 6:** Bağımsız son inceleme, PR, merge.
