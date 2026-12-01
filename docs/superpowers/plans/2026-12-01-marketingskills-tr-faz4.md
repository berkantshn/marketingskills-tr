# marketingskills-tr Faz 4 Uygulama Planı

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Satış, plan ve kalan 14 skill'i Türkiye'ye uyarlamak, mevzuat skill'ine telif/marka ve sektörel kısıtlar dosyalarını eklemek ve `v1.0.0`'a (55 skill'in tamamı) hazırlamak.

**Architecture:** Faz 0-3 yapısı aynen. İlk görev mevzuat skill'ini genişletir (Faz 3 incelemesinin önerisi); sonra 14 skill, büyükler bölünerek. İnceleme faz sonunda tek seferde.

**Tech Stack:** Markdown + YAML frontmatter (Agent Skills), mevcut Python script'leri.

**Spec:** `docs/superpowers/specs/2026-11-30-marketingskills-tr-design.md` (§6.1-6.3, §7 Faz 4 tablosu, §8).

## Global Constraints

- Faz 0-1, Faz 2 ve Faz 3 planlarının "Global Constraints" bölümlerinin tamamı geçerlidir (düzenlenmiş sektör kuralı ve "global örnek" kuralı dâhil).
- Ortak uygulayıcı kuralları: `.superpowers/sdd/2026-12-01-marketingskills-tr-faz4/ortak-gorev.md` (Faz 3'ünkünün Faz 4 sürümü).
- **Toplu ileti ve soğuk erişim:** E-posta, SMS, LinkedIn ve telefonla soğuk erişimde ticari elektronik ileti, tacir/esnaf istisnası, ret hakkı ve İYS konuları yalnız `pazarlama-mevzuati` (`iys-ticari-ileti.md`, `kvkk.md`) üzerinden; kesin olmayan nokta `teyit-gerekenler.md`'ye. Kişisel veri zenginleştirme (enrichment), e-posta tahmini ve kazıma (scraping) için KVKK temkini zorunlu.
- **Simüle danışmanlar** (`pazarlama-kurulu`): Orijinaldeki gerçek kişilerin görüşleri yalnız onların yayımlanmış fikirlerine dayanır (spec §7 notu); kişilere yeni söz veya görüş uydurulmaz; Türk pazarlamacı eklenmez.
- Orijinal: commit `2bf95edb4ebd37198ab7fd18b99ba95c2145ec64` (2026-12-01 01:00'de güncel).

## Review Focus

1. **Soğuk erişim mevzuatı:** `soguk-eposta`, `musteri-adayi-bulma`, `satis-destegi`, `gelir-operasyonlari` içinde İYS/tacir istisnası/KVKK anlatımı mevzuat skill'iyle tutarlı ve kesin olmayan yerde temkinli olmalı.
2. **Basın ve halkla ilişkiler:** Basın bülteni, gazeteci verisi (KVKK) ve haber gibi görünen ilan (reklam mevzuatı) doğru bağlanmalı.
3. **Dizin kayıtları:** Türkiye dizinleri ve kaynakları yalnız resmî sayfasıyla doğrulananlar; ölü veya şüpheli dizin önerilmemeli.
4. **Pazarlama planı örneği:** Orijinaldeki 68 KB'lık örnek plan Türkiye'ye uyarlanırken rakamlar ve bütçe hesapları kendi içinde tutarlı ve TL'de oransal kalmalı.
5. **Yeni mevzuat dosyaları:** `telif-ve-marka.md` ve `sektorel-kisitlar.md`'deki her iddia mevzuat.gov.tr/resmî kurum kaynağıyla, tarihli; doğrulanamayan teyit listesinde.

---

### Task 1: Branch ve plan

- [ ] `feature/faz-4` branch'inde bu planı commit et: `docs: add phase 4 implementation plan`.

### Task 2: Mevzuat skill'ini genişlet

- `skills/pazarlama-mevzuati/references/telif-ve-marka.md`: FSEK (eser, kullanım hakları, fotoğraf/video/müzik, yapay zekâ çıktılarının durumu yalnız resmî kaynağın desteklediği kadar) ve SMK (marka kullanımı, karşılaştırmada marka, alan adı) — her iddia mevzuat.gov.tr / turkpatent.gov.tr kaynağıyla, `Doğrulama: AAAA-AA-GG`.
- `skills/pazarlama-mevzuati/references/sektorel-kisitlar.md`: Faz 3 sektör rehberlerindeki düzenlenmiş alan özetlerinin (bahis, kripto, sağlık, alkol/tütün, finans/sigorta, avukatlık/meslekler, gayrimenkul, bağış toplama) tek kaynağı; her biri resmî kaynakla. Sonra sektör rehberleri bu dosyaya bağlantı verir; rehberlerdeki kanun adı/numarası özetleri buraya taşınır.
- SKILL.md'deki konu tablosuna iki dosya eklenir; teyit listesindeki ilgili maddeler (ör. telif, sektörler) çözülürse "Çözüldü" diye işaretlenir. Metadata sürümü minor artar.
- Commit: `feat: add copyright, trademark and sector restriction references`.

### Task 3-19: Faz 4 skill'leri

Her biri ortak kurallarla, ayrı commit. "Böl" işaretlilerde A = `SKILL.md` + listelenen dosyalar; B kalanları ekler ve bağlantıları tamamlar.

| Task | Türkçe ← Orijinal (sürüm) | Türkiye odağı |
|---|---|---|
| 3 | `pazarlama-fikirleri` ← marketing-ideas (2.0.5) | 139 fikrin Türkiye'de uygulanabilir olanları, uyarlamalar (Türk platformları, Türkiye takvimi), uygulanamayanların işaretlenmesi |
| 4 | `lansman` ← launch (2.2.4) | Product Hunt yanında Türk girişim medyası/toplulukları (yalnız doğrulananlar), bekleme listesi ve İYS onayı, Türkiye'de lansman zamanlaması |
| 5 | `topluluk-pazarlama` ← community-marketing (2.0.5) | Discord/Telegram/WhatsApp toplulukları, Türkçe moderasyon, KVKK |
| 6 | `ortak-pazarlama` ← co-marketing (2.0.7) | Türk entegrasyon ortakları, ortak kampanyada veri paylaşımı (KVKK), ortak çekiliş (mevzuat) |
| 7 | `etkinlikler` ← events (1.0.3) | Webinar/fuar/meetup, Türkiye fuar takvimi (kaynaklı), etkinlik kaydında KVKK/İYS, sponsorluk |
| 8 | `halkla-iliskiler` ← public-relations (1.3.1) | Türk medyası ve haber ajansları, bülten dağıtım servisleri (doğrulananlar), gazeteci verisi ve KVKK, haber görünümlü ilan (reklam mevzuatı), kriz iletişimi |
| 9 | `dizin-kayitlari` ← directory-submissions (2.2.1) | Global dizinler korunur; Türkiye dizinleri ve listeleri (yalnız resmî sayfası doğrulananlar), kod/veri dosyası değiştirilmez |
| 10 | `soguk-eposta` ← cold-email (2.2.7) | Tacir/esnaf istisnası ve ret hakkı (yalnız mevzuat skill'inin desteklediği kadar), gönderim alan adı ve teslim edilebilirlik (resmî Google/Yahoo), Türkçe soğuk e-posta (sen/siz), LinkedIn mesajı |
| 11 | `musteri-adayi-bulma` ← prospecting (1.8.0) **Böl A** — SKILL.md + compliance, data-sources, account-research, b2b-prospecting, enrichment-playbook, sourcing-and-enrichment | KVKK ve zenginleştirme/kazıma temkini, Türkiye veri kaynakları (Ticaret Sicili, sektör odaları, fuar katılımcı listeleri — kullanım koşullarıyla) |
| 12 | `musteri-adayi-bulma` **B** — demand-signals, signal-plays, local-prospecting, saas-prospecting | Türkiye'de satın alma sinyalleri (ihale ilanları EKAP — resmî kaynak, iş ilanları, yatırım haberleri), yerel işletme hedefleme |
| 13 | `satis-destegi` ← sales-enablement (2.4.4) | Türkçe teklif ve sunum şablonları, itiraz cevapları (fiyat, vade, taksit), e-fatura ve vade pratikleri (oransız) |
| 14 | `gelir-operasyonlari` ← revops (2.2.4) | Türk CRM'leri ve muhasebe/ERP entegrasyonları (yalnız resmî belgeyle), lead puanlamada KVKK, e-fatura/e-arşiv akışı (bilgi düzeyinde) |
| 15 | `pazarlama-donguleri` ← marketing-loops (1.9.1) **Böl A** — SKILL.md + loop-guardrails, loop-orchestration, loop-state, loop-template, outbound-operator, seo-operator | `rakip-buyume-analizi`'ndeki geçici Türkçe döngü adlarıyla tutarlılık (gerekirse orada güncelle) |
| 16 | `pazarlama-donguleri` **B** — loop-catalog (70 KB) | Türkiye'ye uygun döngüler, uygun olmayanların işaretlenmesi |
| 17 | `pazarlama-kurulu` ← marketing-council (1.0.3) | Global Constraints'teki simüle danışman kuralı; danışman dosya adları kişi adlarıyla kalabilir |
| 18 | `pazarlama-plani` ← marketing-plan (1.2.6) **Böl A** — SKILL.md + methodology, aarrr-framework, plan-template, budget-planning, measurement-framework, client-types, current-state-rubric | TL bütçe (oransal), Türkiye kanal karışımı, mevzuat ve vergi notları bağlantıyla |
| 19 | `pazarlama-plani` **B** — example-quietude (68 KB, Türkiye'ye uyarlanmış kurgusal örnek plan olarak; rakamlar script ile kontrol), funding-stage-unlocks, growth-patterns, idea-cross-reference, market-sizing (TÜİK vb. yalnız resmî), ops-stack-mapping, team-and-agency-model | Review Focus 4 |

### Task 20: Faz 4 incelemesi, PR ve v1.0.0 hazırlığı

- [ ] **Step 1:** README (55 skill hazır, "Yapım aşamasında" notu kaldırılır, deneme cümleleri), CHANGELOG `## [1.0.0] - <tarih>`, `marketplace.json` `metadata.version` `1.0.0`, PROGRESS.md.
- [ ] **Step 2:** Gerçek oturum denemesi (temiz geçici klasör, orta model): en az 4 cümle (soğuk e-posta, halkla ilişkiler, pazarlama planı, pazarlama kurulu).
- [ ] **Step 3:** Bağımsız bütün-branch incelemesi (en güçlü model): en az 20 olgu iddiası, Review Focus 1-5, mevzuat atıf kuralı, kişisel bilgi, çapraz tutarlılık; tek düzeltme dalgası + kapsamlı yeniden inceleme.
- [ ] **Step 4:** `python scripts/guncellik_kontrol.py` → 0 bekleyen olmalı.
- [ ] **Step 5:** Testler + doğrulama + gitleaks → push → PR (`feat: add sales, planning and remaining skills (phase 4)`) → merge → ff.
- [ ] **Step 6:** Kullanıcının fazlar arası onay beklenmemesi talimatı (2026-12-01) gereği `v1.0.0` private olarak yayınlanır. Repoyu public yapmak ayrıca kullanıcı onayı ister.
