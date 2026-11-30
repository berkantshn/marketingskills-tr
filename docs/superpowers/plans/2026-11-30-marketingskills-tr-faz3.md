# marketingskills-tr Faz 3 Uygulama Planı

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Büyüme, içerik ve araştırma grubundaki 17 skill'i Türkiye'ye uyarlayıp `v0.3.0`'a hazırlamak.

**Architecture:** Faz 0-2 yapısı aynen (skills/, esleme.json, dogrula.py, guncellik_kontrol.py). Her skill bir alt ajan görevi; büyük skill'ler bölünür (`rakip-buyume-analizi` üçe, `sosyal-medya` ikiye). İnceleme faz sonunda tek seferde.

**Tech Stack:** Markdown + YAML frontmatter (Agent Skills), mevcut Python script'leri (değişmez).

**Spec:** `docs/superpowers/specs/2026-11-30-marketingskills-tr-design.md` (§6.1-6.2, §7 Faz 3 tablosu, §8).

## Global Constraints

- Faz 0-1 planının ve Faz 2 planının "Global Constraints" bölümlerinin tamamı geçerlidir (adlandırma, atıf satırı, yönlendirme, mevzuat atıf kuralı, platform iddiaları yalnız resmî belgeyle, kod/veri dosyaları değiştirilmeden kopyalanır, `SKILL.md` ≤ 450 satır, kişisel bilgi yasağı, commit/PR kuralları).
- **TDK:** "dâhil", "ünvan" ("ticaret unvanı" kanun terimi olarak kalır), "Kaydol". Türkçe yapay zekâ kokusu listesinin tek kaynağı `metin-yazarligi/references/yapay-zeka-kokusu.md`; Türkçe slug ve karaktersiz arama kurallarının tek kaynağı `seo-denetimi/references/turkce-seo.md`.
- **Yayımlanmış skill'e yönlendirmede** "(henüz yayımlanmadıysa …)" notu kullanılmaz; doğrulayıcı bunu uyarı olarak yakalar.
- **Düzenlenmiş sektörler** (kumar/bahis, kripto, sağlık, alkol/tütün gibi düzenlenmiş ürünler, finans, sigorta): Türkiye'de reklam ve pazarlama ciddi biçimde kısıtlıdır. Bu konularda kesin hüküm verilmez; kısa uyarı + `pazarlama:pazarlama-mevzuati` (konu orada yoksa `teyit-gerekenler.md`'ye yeni madde önerisi raporda) + "hukuki tavsiye değildir". Yasa dışı faaliyetin (ör. lisanssız bahis) pazarlamasına yardım eden içerik yazılmaz.
- **Gerçek şirket örnekleri:** Orijinaldeki ABD şirket örnekleri, aynı dersi veren belgelenebilir bir Türkiye örneği yoksa korunur ve "global örnek" diye işaretlenir; Türk şirketi hakkında doğrulanmamış büyüme hikâyesi uydurulmaz.
- Orijinal: commit `2bf95edb4ebd37198ab7fd18b99ba95c2145ec64` (2026-11-30 19:47'de güncel).

## Review Focus

1. **Müşteri araştırması ve KVKK:** Görüşme kaydı, anket ve müşteri verisi kullanımı aydınlatma/rıza açısından mevzuat skill'iyle tutarlı olmalı.
2. **Karşılaştırma sayfaları:** Rakip adı geçen sayfalar ve karşılaştırmalı iddialar reklam mevzuatı bağlantısıyla, doğrulanabilir ve tarihli olmalı.
3. **Tavsiye ve ortaklık programları:** Ödül/komisyon vergisi, çekiliş benzeri kurgular ve etkileyici açıklaması mevzuat bağlantısıyla; oranlar uydurulmaz.
4. **A/B test istatistiği:** Örneklem ve anlamlılık hesapları doğru kalmalı (çeviri sırasında formül veya sayı bozulmamalı).
5. **Düzenlenmiş sektör rehberleri:** Kumar/bahis, kripto, sağlık, düzenlenmiş ürünler dosyaları Türkiye kısıtlarını uydurmadan, temkinle ele almalı.

---

### Task 1: Branch ve plan

- [ ] `feature/faz-3` branch'inde bu planı commit et: `docs: add phase 3 implementation plan`.

### Task 2-21: Faz 3 skill'leri

Her biri Faz 0-1 planındaki **Task 6 ortak adımlarıyla**, ayrı commit. "Böl" işaretlilerde: A = `SKILL.md` + listelenen dosyalar (SKILL.md yalnız var olan dosyalara bağlantı verir; esleme A'da `uyarlandi`); sonraki parçalar kalan dosyaları ekler ve bağlantıları tamamlar.

| Task | Türkçe ← Orijinal (sürüm) | Türkiye odağı (spec §6.2'ye ek) |
|---|---|---|
| 2 | `musteri-arastirmasi` ← customer-research (2.0.9) | Görüşme kaydı ve anketlerde KVKK aydınlatma/rıza (bağlantı), Türkiye'de görüşmeye katılım teşviki, Şikayetvar/pazaryeri yorumları/Ekşi Sözlük/forumlar dinleme kaynağı olarak (kullanım koşullarına uyarak), Türkçe görüşme soruları |
| 3 | `rakip-profili` ← competitor-profiling (2.1.9) | Türkiye kaynakları: Ticaret Sicili Gazetesi, KAP (halka açıklar), pazaryeri mağaza sayfaları, Şikayetvar, iş ilanları; tarihli gözlem ile yorumu ayırma |
| 4 | `karsilastirma-sayfalari` ← competitors (2.3.3) | "X alternatifi / X vs Y" sayfaları için karşılaştırmalı reklam kuralları (bağlantı), Türkçe arama kalıpları ("X yerine", "X gibi", "X'e benzer"), tarih ve kaynak gösterme |
| 5 | `pazarlama-psikolojisi` ← marketing-psychology (2.0.3) | Türk tüketici bağlamında örnekler (taksit, indirim, sosyal kanıt, güven), dürüst olmayan taktiklerin mevzuat bağlantısıyla işaretlenmesi |
| 6 | `icerik-stratejisi` ← content-strategy (2.1.8) | Türkçe arama niyeti ve konu kümeleri, Türkiye takvimi, Türkçe içerik açığı, YouTube/Instagram ağırlığı |
| 7 | `programatik-seo` ← programmatic-seo (2.1.3) | İl/ilçe, "X için Y", entegrasyon ve karşılaştırma sayfaları; Türkçe ek/çekim sorunları, ince içerik riski; slug kuralları `seo-denetimi`'nden |
| 8 | `baglanti-kazanma` ← link-building (1.1.0) | Türk medyası, sektör dernekleri, üniversite/belediye bağlantıları (etik), haber sitelerinde sponsorlu içerik etiketleme (mevzuat bağlantısı), satın alınan bağlantı riskleri |
| 9 | `lead-miknatisi` ← lead-magnets (2.1.5) | Form alanları ve İYS/KVKK onayı (ayrı, işaretsiz), Türkçe hazır şablon/kontrol listesi örnekleri, e-posta teslimi `eposta-akislari`'na yönlendirme |
| 10 | `ucretsiz-araclar` ← free-tools (2.0.6) | Türkiye'ye özgü araç fikirleri (KDV/taksit/kargo/maaş/kira hesaplayıcı vb.), hesap doğruluğu ve sorumluluk notu |
| 11 | `tavsiye-programi` ← referrals (2.2.7) | Tavsiye ödülü, ortaklık komisyonu, etkileyici açıklaması, vergi ve çekiliş benzeri kurgular için mevzuat bağlantısı; Türk ödeme/hakediş pratikleri (oransız) |
| 12 | `ab-testi` ← ab-testing (2.0.7) | Formüller ve sayılar korunur; Türkçe örnek senaryolar, düşük trafikli Türk KOBİ siteleri için gerçekçi öneriler, araçlar (resmî belge) |
| 13 | `atif-modeli` ← attribution (1.1.10) | Türkiye'de WhatsApp/telefon/mağaza içi satışın atfı, "karanlık sosyal", çerez onayının veri kaybı etkisi (KVKK bağlantısı), pazaryeri satışlarının atfı |
| 14 | `sosyal-medya` ← social (2.6.1) **Böl A** — SKILL.md + platforms, platform-limits, post-templates, carousel-frameworks, short-form-video, ship-post | Instagram/TikTok/YouTube/LinkedIn/X Türkiye kullanımı (sayı uydurmadan), Türkçe gönderi şablonları, etkileyici ve reklam etiketi (bağlantı), platform sınırları resmî belgeyle |
| 15 | `sosyal-medya` **B** — listening, listening-sources-template, reverse-engineering, x-algorithm, chinese-platforms | Türkçe dinleme kaynakları (Ekşi Sözlük, Şikayetvar, forumlar, Reddit Türkiye toplulukları — kullanım koşullarına uyarak); `chinese-platforms` "global/Çin pazarına satanlar için" diye işaretlenir; X algoritma iddiaları yalnız resmî kaynakla |
| 16 | `video` ← video (2.4.7) | Türkçe seslendirme/altyazı, yapay zekâ ses ve avatar araçlarında Türkçe desteği yalnız resmî belgeyle, YouTube/Reels/TikTok Türkiye pratikleri, ses/görüntü hakları |
| 17 | `gorsel` ← image (2.0.8) | Türkçe metinli görsellerde karakter sorunları, görsel üretim araçlarında Türkçe, telif ve kişilik hakları (temkinli), pazaryeri görsel kuralları `pazaryeri-listeleme`'ye yönlendirme |
| 18 | `etkileyici-pazarlama` ← influencer-marketing (1.4.4) | Reklam Kurulu etkileyici kuralları (`reklam-ve-etkileyici.md` bağlantısı), Türkiye'de ajans/doğrudan çalışma, sözleşme ve kullanım hakları (temkinli), sahte takipçi denetimi |
| 19 | `rakip-buyume-analizi` ← reverse-engineer-marketing (1.2.0) **Böl A** — SKILL.md + content-teardown, data-sources, funnel-hack, go-inside, hidden-signals, landscape, play-routing, playbook-template, team-voices, timeline-analysis, weak-spots + scripts/teardown.mjs kopyası | Türkiye veri kaynakları (KAP, Ticaret Sicili Gazetesi, Şikayetvar, iş ilanı siteleri, pazaryeri mağaza sayfaları, Wayback Machine); `teardown.mjs`'deki ABD'ye özgü komutlar metinde "yalnız ABD şirketleri" diye belirtilir (spec §5.2) |
| 20 | `rakip-buyume-analizi` **B** — references/industries/ alfabetik ilk 16 dosya (agencies-b2b-services … healthcare) | Her sektör rehberine Türkiye notu; düzenlenmiş sektörlerde (kripto, kumar/bahis, sağlık) Global Constraints'teki kural |
| 21 | `rakip-buyume-analizi` **C** — references/industries/ kalan 15 dosya (hospitality-travel … solar-home-energy) | Aynı; `regulated-goods`, `insurance`, `finance`, `real-estate` dosyalarında Türkiye kısıtları temkinle |

### Task 22: Faz 3 incelemesi, PR ve v0.3.0 hazırlığı

- [ ] **Step 1:** README durum tablosu, her Faz 3 skill'i için bir "Deneme cümlesi", CHANGELOG `## [0.3.0] - <tarih>`, `marketplace.json` `metadata.version` `0.3.0`, PROGRESS.md.
- [ ] **Step 2:** Gerçek oturum denemesi (`claude -p --plugin-dir`, geçici klasör, orta model; mümkünse `--add-dir` olmadan, temiz bir klasörden): en az 4 cümle (müşteri araştırması, sosyal medya, A/B test, rakip analizi).
- [ ] **Step 3:** Bağımsız bütün-branch incelemesi (en güçlü model): en az 20 olgu iddiası resmî kaynakla, Review Focus 1-5, mevzuat atıf kuralı, kişisel bilgi, çapraz tutarlılık; tek düzeltme dalgası + kapsamlı yeniden inceleme.
- [ ] **Step 4:** `python scripts/guncellik_kontrol.py`; orijinali değişen skill varsa yeniden uyarla.
- [ ] **Step 5:** Testler + doğrulama + gitleaks → push → PR (`feat: add growth, content and research skills (phase 3)`) → merge → ff.
- [ ] **Step 6: DUR.** `v0.3.0` için kullanıcı onayı (repo private kalır).
