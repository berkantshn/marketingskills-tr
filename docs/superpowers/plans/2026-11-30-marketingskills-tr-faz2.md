# marketingskills-tr Faz 2 Uygulama Planı

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** E-ticaret ve site çekirdeğindeki 14 skill'i (13 orijinal + Türkiye'ye özel `pazaryeri-listeleme`) Türkiye'ye uyarlayıp `v0.2.0`'a hazırlamak.

**Architecture:** Faz 0-1'de kurulan yapı aynen kullanılır (skills/, esleme.json, dogrula.py, guncellik_kontrol.py). Her skill bir alt ajan görevi; dört büyük skill (bağlam sınırı nedeniyle) ikiye bölünür. İnceleme faz sonunda tek seferde yapılır.

**Tech Stack:** Markdown + YAML frontmatter (Agent Skills), mevcut Python script'leri (değişmez).

**Spec:** `docs/superpowers/specs/2026-11-30-marketingskills-tr-design.md` (§6.1-6.2, §7 Faz 2 tablosu, §8 kabul ölçütleri).

## Global Constraints

- Faz 0-1 planının (`docs/superpowers/plans/2026-11-30-marketingskills-tr-faz0-1.md`) "Global Constraints" bölümünün tamamı bu fazda da geçerlidir (adlandırma, atıf satırı, yönlendirme biçimi, kişisel bilgi yasağı, commit/PR kuralları, test ve doğrulama komutları).
- **Mevzuat atıf kuralı:** Mevzuat skill'i dışındaki skill'ler kısa özet + `pazarlama:pazarlama-mevzuati` + referans dosya adı + "hukuki tavsiye değildir" yazar; madde numarası, süre, oran ve doğrulama tarihi yazmaz.
- **Platform ve ürün iddiaları** (Google Ads/Meta/TikTok/Merchant Center/Search Console/GA4/GTM/schema.org/pazaryeri satıcı kuralları, karakter sınırları): yalnız resmi belgeyle doğrulananlar, adresi satır içinde. Doğrulanamayan → temkinli ifade + "güncel resmi belgeyi kontrol et".
- **İşletme bilgisi dosyası başlıkları:** Ürüne genel bakış, Hedef kitle, Personalar, Problemler ve acı noktaları, Rekabet ortamı, Farklılaşma, İtirazlar, Geçiş dinamikleri, Müşteri dili, Marka sesi (ilk alan: Hitap), Kanıtlar, Hedefler, Satış kanalları, Ödeme ve fatura, Yasal hazırlık, Ücretli reklam (isteğe bağlı), Öğrenilenler, Değişiklik günlüğü.
- **Kod ve veri dosyaları** (`assets/`, `scripts/`, `.json`, `.html`, `.js`, `.py`) değiştirilmeden kopyalanır; yalnız açıklama metinleri (`.md`) uyarlanır.
- **Satır sınırı payı:** Yeni `SKILL.md` dosyaları 450 satırı geçmemeli (sonraki güncellemeler için pay).
- Orijinal: commit `2bf95edb4ebd37198ab7fd18b99ba95c2145ec64` (2026-11-30 14:13'te güncel). Sürümler aşağıdaki tabloda.

## Review Focus

1. **TRY / Türkiye fiyat biçimi:** Yapısal veri ve dönüşüm takibi örneklerinde `priceCurrency: "TRY"`, ondalık ayırıcı ve KDV dahil fiyat tutarlı olmalı.
2. **Ödeme onayı ile satın alma sayımı:** PayTR/iyzico ödeme bildirimi (callback/webhook) gelmeden "purchase" sayılmamalı; tarayıcı tarafı ile sunucu tarafı çift sayımı uyarılmalı.
3. **KVKK çerez onayı ve ölçüm:** Onay verilmeden reklam/analitik etiketleri tetiklenmemeli; Consent Mode anlatımı resmi Google belgesine dayanmalı.
4. **Türkçe karakterli URL'ler ve aramalar:** slug önerileri (ı→i vb.), Türkçe karaktersiz aramalar, `hreflang="tr-TR"` / `tr` tutarlılığı.
5. **Pazaryeri marj hesabı:** komisyon + kargo + hizmet bedeli + stopaj + KDV + iade payı; oranlar sabit yazılmaz, satıcı panelinden alınması söylenir.

---

### Task 1: Branch ve plan

- [ ] `feature/faz-2` branch'inde bu planı commit et: `docs: add phase 2 implementation plan`.

### Task 2-19: Faz 2 skill'leri

Her biri Faz 0-1 planındaki **Task 6 ortak adımlarıyla** (Step 1-6), ayrı commit. Sıra tablodaki gibidir (mevzuata en çok dayananlar önce). "Böl" işaretli skill'ler iki görevdir: **A** = `SKILL.md` + listelenen referanslar (SKILL.md yalnız var olan referanslara bağlantı verir; esleme kaydı A'da `uyarlandi` olur), **B** = kalan referanslar + SKILL.md'ye bağlantıları ekleme + metadata `version` 1.0.0 kalır.

| Task | Türkçe ← Orijinal (sürüm) | Türkiye odağı (spec §6.2'ye ek) |
|---|---|---|
| 2 | `donusum-optimizasyonu` ← cro (2.0.6) | Türk ödeme sayfası: taksit tablosu, havale/EFT, kapıda ödeme, ücretsiz kargo eşiği, güven işaretleri (iade politikası, iletişim, ETBİS kaydı — mevzuat bağlantısıyla), ön bilgilendirme ve mesafeli satış sözleşmesi onayı (mevzuat bağlantısı); mobil ağırlıklı trafik |
| 3 | `metin-yazarligi` ← copywriting (2.3.6) | Türkçe başlık ve değer önerisi örnekleri, sen/siz, abartı ve karşılaştırmalı iddialar için reklam mevzuatı bağlantısı, Türkçe "yapay zekâ kokusu" listesi (`eposta-akislari`'ndaki listeyle uyumlu) |
| 4 | `metin-duzeltme` ← copy-editing (2.2.4) | TDK yazım denetimi (de/da, ki, -mi, kesme işareti, büyük harf, birim ve sayı yazımı, tarih biçimi), Türkçe yapay zekâ kokusu düzeltmeleri, çeviri kokan kalıplar |
| 5 | `teklif-tasarimi` ← offers (1.0.6) | İndirim ve "önceki fiyat" kuralı (`indirim-ve-fiyat.md`), çekiliş/kampanya izinleri (`cekilis-ve-kampanya.md`), taksit, ücretsiz kargo, garanti ve cayma hakkı (bağlantıyla), Türkiye kampanya takvimi |
| 6 | `acilir-pencereler` ← popups (2.0.4) | KVKK çerez bandıyla çakışma, e-posta/SMS toplama pop-up'ında İYS onayı ayrı ve işaretsiz, Google'ın mobil araya giren pencere yönergesi (resmi belge) |
| 7 | `yapisal-veri` ← schema (2.0.5) | Product/Offer `TRY`, Merchant listing, LocalBusiness için Türkiye adres biçimi (il/ilçe/posta kodu), Organization; Google zengin sonuç uygunluğu yalnız resmi belgeye göre |
| 8 | `seo-denetimi` ← seo-audit (2.2.10) | Google Türkiye, Türkçe karakter/slug, karaktersiz aramalar, `hreflang`, Yandex'in küçük payı (doğrulanamazsa oransız), çerez bandının Core Web Vitals etkisi, Türk e-ticaret altyapılarında sık teknik sorunlar (genel, iddiasız) |
| 9 | `site-mimarisi` ← site-architecture (2.1.3) | Türk altyapıları (ikas, Ticimax, IdeaSoft, T-Soft, Shopify) ile kategori/URL yapısı, il/ilçe sayfaları, Türkçe menü adlandırma, yasal sayfalar (KVKK, mesafeli satış, iade) için bağlantı |
| 10 | `analitik` ← analytics (2.2.7) | GA4 + KVKK çerez onayı + Consent Mode (resmi Google belgesi), Türk e-ticaret olayları (taksit seçimi, kapıda ödeme), UTM'de Türkçe karakter, Yandex Metrica notu |
| 11 | `donusum-takibi` ← conversion-tracking (1.0.6) **Böl** — A: SKILL.md, references/conversion-moments.md, browser-side.md, server-side.md, discrepancies.md, audit-playbook.md, assets/gtm-recipes/README.md, assets/snippets/README.md + tüm kod/JSON assets ve scripts kopyası | PayTR/iyzico ödeme bildirimi sonrası satın alma, çift sayım, KVKK onayı ve Consent Mode, Türk e-ticaret altyapılarında etiket kurulumu |
| 12 | `donusum-takibi` **B** — references/google-ads.md, meta.md, other-platforms.md, ecommerce-platforms.md | `ecommerce-platforms.md`'ye Türk altyapıları (resmi yardım sayfasıyla), diğerlerinde TRY ve Türkiye notları |
| 13 | `yapay-zeka-seo` ← ai-seo (2.12.7) **Böl** — A: SKILL.md + platform-ranking-factors, citations-vs-recommendations, content-patterns, content-types, multilingual-and-commerce, answer-accuracy, ai-attribution, format-volatility | Türkçe içerik açığı, Türkçe sorgu kalıpları, Türkiye'de erişilen yapay zekâ arama yüzeyleri (yalnız doğrulananlar), çok dilli siteler |
| 14 | `yapay-zeka-seo` **B** — agent-defaults, agent-readiness, linkedin-ai-citations, okf, positioning-and-consensus, prompt-portfolio, youtube-ai-citations | Türkçe örnekler; ABD'ye özgü örnekler "global örnek" diye işaretlenir |
| 15 | `reklam-yonetimi` ← ads (2.7.9) **Böl** — A: SKILL.md + google-search-playbook, google-ads-audit-checklist, reading-google-ads-data, meta-decision-system, meta-andromeda-playbook, audience-targeting, payback-period, operating-check | TL bütçe ve küçük bütçe stratejisi, Google Alışveriş/Merchant Center Türkiye, Meta tıkla-WhatsApp'a reklamları, reklam faturası ve vergi notu (yalnız resmi kaynakla), Reklam Kurulu bağlantısı |
| 16 | `reklam-yonetimi` **B** — abm-playbook, ad-copy-templates, audit-guardrails, b2b-paid-playbook, creative-research-automation, linkedin-b2b-playbook, platform-setup-checklists, rsa-output-spec | Türkçe RSA başlık/açıklama karakter sınırları (Türkçe karakterle), LinkedIn'in Türkiye B2B'deki rolü (iddiasız) |
| 17 | `reklam-kreatifi` ← ad-creative (2.13.5) **Böl** — A: SKILL.md + hook-system, awareness-headlines, platform-specs, meta-creative-formats, creative-roadmap, creative-review-page + assets/creative-review-template.html kopyası | Türkçe kanca ve başlık örnekleri, karşılaştırmalı reklam ve etkileyici kuralları bağlantısı, Türkiye platform formatları |
| 18 | `reklam-kreatifi` **B** — static-ad-templates, short-form-video-specs, motion-video-ads, imessage-video-ads, generative-tools | `imessage-video-ads`: Türkiye'de WhatsApp sohbet görünümlü reklam karşılığı olarak uyarla (dosya adı korunabilir veya Türkçeleştirilebilir; bağlantıları güncelle) |
| 19 | `pazaryeri-listeleme` (Türkiye'ye özel, `upstream: null`, `durum: tr-ozel`) | Trendyol, Hepsiburada, n11, Amazon.com.tr, Çiçeksepeti, Pazarama: ürün kartı, kategori özellikleri, barkod (GTIN), görsel kuralları, marj hesabı (oranlar sabit yazılmaz, satıcı panelinden), Buybox, iade oranı ve mağaza puanı, kampanya katılımı. Kaynak: resmi satıcı merkezi/yardım sayfaları. İlk uyarlamadaki aynı adlı skill genelleştirilerek başlangıç olarak kullanılır. Son satır: `> Türkiye'ye özel skill. marketingskills-tr. Made By FALCREB` |

### Task 20: Faz 2 incelemesi, PR ve v0.2.0 hazırlığı

- [ ] **Step 1:** README durum tablosu (esleme.json'dan), her Faz 2 skill'i için bir "Deneme cümlesi", CHANGELOG `## [0.2.0] - <tarih>`, `marketplace.json` `metadata.version` `0.2.0` (`plugin.json`'a sürüm eklenmez), PROGRESS.md.
- [ ] **Step 2:** Gerçek oturum denemesi (`claude -p --plugin-dir`, geçici klasör, orta model): en az 4 cümle (CRO, yapısal veri, reklam, pazaryeri). Tetiklenen skill ve Türkiye uygunluğu rapora.
- [ ] **Step 3:** Bağımsız bütün-branch incelemesi (en güçlü model): en az 15 olgu iddiası resmi kaynakla kontrol, mevzuat atıf kuralı uyumu, Review Focus maddeleri, kişisel bilgi; tek düzeltme dalgası + kapsamlı yeniden inceleme.
- [ ] **Step 4:** `python scripts/guncellik_kontrol.py`; orijinali bu arada değişen skill varsa yeniden uyarla.
- [ ] **Step 5:** Testler + doğrulama + gitleaks → push → PR (`feat: add e-commerce and site skills (phase 2)`) → merge → ff.
- [ ] **Step 6: DUR.** `v0.2.0` sürümü için kullanıcı onayı iste (repo private kalır).
