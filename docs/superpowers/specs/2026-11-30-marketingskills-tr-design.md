# marketingskills-tr — Tasarım Belgesi

- **Tarih:** 2026-11-30
- **Durum:** Taslak (kullanıcı onayı bekliyor)
- **Kaynak:** [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills), MIT, Corey Haines. İncelenen sürüm: repo 2.14.29, commit `2bf95edb4ebd37198ab7fd18b99ba95c2145ec64` (2026-11-26)
- **İmza:** Made By FALCREB

## 1. Amaç ve neden

Claude Code için yazılmış, ABD pazarına göre hazırlanmış 53 pazarlama skill'ini (beceri: Claude'a bir işi nasıl yapacağını anlatan `SKILL.md` talimat dosyası) **Türkiye'ye yerelleştirip** herkese açık bir repo olarak yayınlamak.

Neden:

1. **Paylaşmak:** Türkiye'de satış yapan küçük işletmeler, e-ticaret satıcıları, SaaS/abonelik ve mobil uygulama geliştirenler bu paketi Türkçe ve Türkiye gerçekleriyle (TL, iyzico/PayTR, Trendyol, KVKK, İYS, Tüketici Kanunu) kullanabilsin.
2. **Kullanıcının kendi ihtiyacı:** Yakında mobil uygulama ve abonelik sistemi projeleri olacak. 18 Kasım 2026'da tek bir işletme için yapılan ilk uyarlama (12 skill, kullanıcının yerel çalışma kopyası) bu konuları bilerek dışarıda bırakmıştı. Bu sürüm hiçbirini atlamaz.

Başarı: Bir kullanıcı repoyu bulup yükleyiciyi çalıştırır, istediği projeye kurar. "Uygulamam için paywall tasarla" veya "Trendyol ürün sayfamı iyileştir" dediğinde, Claude Türkiye'ye uygun, Türkçe ve doğru kaynaklı bir yöntemle çalışır. Orijinal paket güncellendiğinde hangi Türkçe skill'in geride kaldığı tek komutla görülür.

## 2. Hedefler, hedef olmayanlar, anti-hedefler

**Hedefler**

- Orijinaldeki 53 skill'in **hepsinin** Türkçe, Türkiye'ye uyarlanmış karşılığı (abonelik, mobil, SaaS dahil).
- Türkiye'ye özel ek skill'ler: pazaryeri listeleme ve ortak pazarlama mevzuatı (bkz. §6.3).
- Her Türkçe skill'in hangi orijinal sürümden uyarlandığının izlenmesi ve geride kalanları gösteren bir kontrol script'i.
- **Proje bazında** kurulum: yükleyici kullanıcıya hangi projeye kurmak istediğini sorar, plugin'i yalnızca o projede etkinleştirir.
- Plugin olarak dağıtım: kullanıcının kurduğu skill'ler biz güncelledikçe kendiliğinden güncellenir.

**Hedef olmayanlar**

- Orijinaldeki `tools/clis/` altındaki 67 Node.js CLI aracını ve `tools/integrations/` altındaki 130 entegrasyon belgesini Türkçeleştirmek veya kopyalamak. Bunlar İngilizce kod ve ABD servislerine bağlı. Skill'ler araçlardan genel olarak bahseder. Türkiye'deki servisler için sadece bir başvuru listesi (`tools/TURKIYE.md`) yazılır.
- Orijinalin `evals/` (tetiklenme testleri) klasörlerini ilk sürümde taşımak. Sonraki bir sürüme bırakılabilir.
- Kullanıcının global `~/.claude/skills` klasörüne kurulum. Bilerek desteklenmez.
- İngilizce sürüm. README'de kısa bir İngilizce özet olur, skill'ler yalnız Türkçe.

**Anti-hedefler (teknik olarak çalışsa bile başarısızlık sayılır)**

- **Uydurma hukuk:** Kaynağı (kanun/yönetmelik adı, madde, doğrulama tarihi) gösterilmeyen veya yanlış Türk mevzuatı bilgisi. Mevzuat iddiaları her zaman kaynaklı ve "hukuki tavsiye değildir" notlu olmalı. Mevzuat skill'i dışındaki skill'lerde kaynak, `pazarlama-mevzuati` referans dosyasına verilen bağlantıdır (bkz. §6.1 madde 5 değişikliği).
- **Sadece çeviri:** ABD örneği, dolar fiyatı ve ABD yasası (TCPA, CAN-SPAM, FTC) Türkçeye çevrilip olduğu gibi bırakılırsa iş başarısızdır. Amaç Türkiye karşılığıyla değiştirmek.
- **Kişisel veya işletme bilgisi sızması:** Repoda kullanıcının adı, e-postası, şirket, müşteri veya sunucu bilgisi olmamalı (FALCREB markası ve GitHub kullanıcı adı hariç).
- **Lisans ihlali:** Corey Haines'in MIT telif satırının kaybolması.
- **Yapay zekâ kokan Türkçe:** Çeviri kokan, "sadece X değil, aynı zamanda Y" kalıplarıyla dolu metin. TDK yazımı esas alınır.

## 3. Kısıtlar

- **Agent Skills standardı** (orijinalin `AGENTS.md`'si):
  - `name` 1-64 karakter, yalnız `a-z`, rakam ve tire; klasör adıyla aynı olmalı. **Türkçe karakter kullanılamaz** (ç→c, ğ→g, ı→i, ö→o, ş→s, ü→u).
  - `description` en fazla 1024 karakter. Orijinal kendine 500 sınırı koyuyor, Türkçe metin daha uzun olduğu için biz 1024'e kadar izin veriyoruz.
  - `SKILL.md` 500 satırın altında kalmalı; ayrıntılar `references/` klasörüne taşınır.
- **Lisans:** MIT. `LICENSE` dosyasında hem orijinal telif satırı (Copyright (c) 2025 Corey Haines) hem bizimki (`Copyright (c) 2026 FALCREB`, kullanıcının diğer public repolarındaki teamül, örn. safe-vibe-coding-kit) yer alır. Her `SKILL.md` sonunda "Uyarlandığı orijinal" satırı bulunur.
- **Kullanıcının genel kuralları** (`~/.claude/CLAUDE.md`): README ve kod yorumları Türkçe, commit mesajları İngilizce (conventional commits); branch + PR akışı; commit öncesi gitleaks taraması; `.gitattributes` (`* text=auto eol=lf`); CHANGELOG; yeni repolar private açılır (görünürlük değişikliği onay ister).
- **Kurulum ortamı:** Windows ağırlıklı. Claude Code bazı kullanıcılarda yalnızca VS Code eklentisi olarak kurulu ve `claude` komutu PATH'te değil. Kit'in `install.py`'sindeki `editor_claude()` mantığı (`~/.vscode*/extensions/anthropic.claude-code-*` içinde arama) yeniden kullanılır. Windows'ta 260 karakter yol sınırına dikkat edilmeli (dosya/klasör adları kısa tutulur).
- **Güncel tutma yükü:** Orijinal ayda 100'den fazla commit alıyor ve her skill'in kendi sürümü var (`VERSIONS.md`).

## 4. Yaklaşımlar (kullanıcı seçti)

### Karar 1: Orijinal güncellendikçe ne olacak?

| Yol | Açıklama | Artı / eksi |
|---|---|---|
| A — Tek seferlik uyarlama | Hepsini bir kez Türkçeleştir, serbestçe birleştir/böl | En serbest; ama orijinalle bağ kopar, aylar içinde eskir |
| **B — Bire bir, takipli uyarlama (SEÇİLDİ)** | Her Türkçe skill tam bir orijinal skill'e karşılık gelir; uyarlandığı orijinal sürüm kayıtlıdır; bir script geride kalanları listeler | Güncellemeler parça parça yapılabilir. Bedeli: orijinalin skill sınırlarına bağlı kalınır (Türkiye'ye özel ekler ayrıca eklenir) |
| C — İngilizce gövde + Türkiye notu katmanı | Orijinal olduğu gibi, üstüne Türkiye notları | En ucuz; ama gövde İngilizce kalır, Türk kullanıcıya hitap etmez. Elendi |

### Karar 2: Kullanıcının projesine nasıl kurulacak?

| Yol | Açıklama | Artı / eksi |
|---|---|---|
| **A — Proje bazında plugin (SEÇİLDİ)** | Repo aynı zamanda plugin katalogu (marketplace). Yükleyici seçilen projede `--scope project` ile kurar | Güncellemeler kendiliğinden gider. Skill'ler `pazarlama:` ön ekiyle görünür |
| B — Dosyaları projeye kopyalamak | İlk uyarlamada kullanılan yöntem | Basit; ama güncellemeler gitmez. Elendi |

## 5. Mimari

### 5.1 Repo yapısı

```
marketingskills-tr/
├── .claude-plugin/
│   ├── marketplace.json      # katalog adı: marketingskills-tr
│   └── plugin.json           # plugin adı: pazarlama, "skills": "./skills"
├── skills/
│   └── <turkce-ad>/
│       ├── SKILL.md
│       ├── references/       # orijinalde varsa, uyarlanmış hâli
│       ├── assets/           # orijinalde varsa
│       └── scripts/          # orijinalde varsa (kod İngilizce kalabilir, yorumlar Türkçe)
├── tools/
│   └── TURKIYE.md            # Türkiye servisleri başvuru listesi (kod yok)
├── esleme.json               # Türkçe skill ↔ orijinal skill eşleme ve sürüm kaydı
├── scripts/
│   ├── dogrula.py            # yapı doğrulama (bkz. §5.4)
│   └── guncellik_kontrol.py  # orijinale göre geride kalanlar (bkz. §5.3)
├── install.py                # proje bazında yükleyici (bkz. §5.5)
├── README.md                 # Türkçe, sonunda kısa İngilizce özet
├── CHANGELOG.md
├── LICENSE                   # MIT, iki telif satırı
├── .gitattributes            # * text=auto eol=lf
├── .gitignore                # kullanıcının taban listesi
└── docs/superpowers/specs/   # bu belge
```

**Plugin adı `pazarlama`** (benim kararım): Skill'ler Claude Code'da `pazarlama:fiyatlandirma` biçiminde görünür. Kısa ve Türkçe. Katalog (marketplace) adı repo adıyla aynı: `marketingskills-tr`. Kurulum kimliği: `pazarlama@marketingskills-tr`.

### 5.2 Skill biçimi

```yaml
---
name: fiyatlandirma
description: "<Türkçe; ne yapar, ne zaman kullanılır, tetikleyici ifadeler. Türk pazarlamacıların İngilizce kullandığı terimler de geçer (paywall, churn, CRO, ASO) ki İngilizce yazan kullanıcıda da tetiklensin>"
metadata:
  version: 1.0.0
  upstream_skill: pricing
  upstream_version: 2.1.7
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---
```

- `version`: Bizim sürümümüz (semver). Herhangi bir değişiklikte artar.
- `upstream_*`: Uyarlamanın yapıldığı orijinal. Türkiye'ye özel skill'lerde `upstream_skill: null`.
- **İşletme bilgisi dosyası:** Orijinal `.agents/product-marketing.md` kullanıyor. Türkçe skill'ler önce `.agents/urun-pazarlama.md`'yi, yoksa orijinalin `.agents/product-marketing.md`'sini okur. Dosyayı `urun-pazarlama` skill'i oluşturur ve günceller; kullanıcı onu kendi projesinde doldurur. Orijinalin diğer bağlam dosyaları da aynı kuralla Türkçe adlandırılır: `brand.md` → `.agents/marka.md`, `design.md` → `.agents/tasarim.md`, `listening-sources.md` → `.agents/dinleme-kaynaklari.md`, `media-list.md` → `.agents/medya-listesi.md`.
- Skill'ler arası yönlendirmeler ("bunun için cro'ya bak") Türkçe adlarla yeniden yazılır. **Henüz uyarlanmamış (`bekliyor`) bir skill'e yönlendirme** *(benim kararım)*: Türkçe ad kullanılır ve orijinal ad parantezde verilir, örn. "`ab-testi` skill'i (henüz yayımlanmadıysa orijinal paketteki `ab-testing`)". Böylece sonraki fazlarda önceki skill'leri yeniden düzenlemek gerekmez; kullanıcı da nereye bakacağını bilir. `dogrula.py`, `esleme.json`'da kayıtlı her adı geçerli hedef sayar (durumu ne olursa olsun).
- **Orijinalin araç belgesi bağlantıları** *(benim kararım)*: 53 skill'in 35'i orijinalin `tools/integrations/*.md` belgelerine mutlak GitHub adresiyle bağlantı veriyor (PostHog, Hunter vb.). Bu bağlantılar korunur (o araçlar Türkiye'de de kullanılıyor) ve yanına "(İngilizce)" yazılır. Türkiye'de yaygın bir alternatif varsa `tools/TURKIYE.md`'deki ilgili bölüme ek bağlantı verilir. Orijinal belge kopyalanmaz.
- **ABD'ye özel kod** *(benim kararım)*: Kod dosyaları değiştirilmez (örn. `reverse-engineer-marketing/scripts/teardown.mjs` içindeki SEC/CFPB/FDIC komutları). Bunun yerine skill metni, bu komutların yalnız ABD şirketlerinde işe yaradığını söyler ve Türkiye karşılıklarını yöntem olarak anlatır: KAP (halka açık şirketler), Ticaret Sicili Gazetesi, Şikayetvar, iş ilanları. `dogrula.py` kod dosyalarında ABD kalıntısı aramaz, yalnız `.md` dosyalarında arar.
- Her `SKILL.md` sonunda: `> Uyarlandığı orijinal: coreyhaines31/marketingskills — pricing v2.1.7 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB`

### 5.3 Eşleme ve güncellik kontrolü

`esleme.json` her skill için bir kayıt tutar:

```json
{
  "kaynak_repo": "coreyhaines31/marketingskills",
  "skills": [
    {"tr": "fiyatlandirma", "upstream": "pricing", "upstream_version": "2.1.7",
     "upstream_commit": "2bf95ed...", "durum": "uyarlandi", "faz": 1}
  ]
}
```

`durum`: `bekliyor` (henüz yapılmadı) / `uyarlandi` / `tr-ozel` (orijinali yok).

`scripts/guncellik_kontrol.py`:
- Orijinalin güncel `VERSIONS.md`'sini GitHub'dan okur (ham dosya, kimlik doğrulama gerekmez).
- `esleme.json` ile karşılaştırıp şunları listeler: (a) orijinali yeni sürüme geçmiş Türkçe skill'ler, (b) orijinale yeni eklenmiş ve bizde karşılığı olmayan skill'ler, (c) orijinalden silinmiş skill'ler.
- Bir şeyi değiştirmez; sadece raporlar. Çıkış kodu: güncelse 0, geride kalan varsa 1.
- Yeniden uyarlama yapılırken, iki orijinal commit arasındaki farkı (`git diff <eski>..<yeni> -- skills/<ad>`) görmek için orijinali geçici klasöre klonlama talimatı README'nin "Bakım" bölümünde yazılır.

`SKILL.md` içindeki `metadata.upstream_*` ile `esleme.json` her zaman aynı olmalı. `dogrula.py` bunu denetler.

### 5.4 Doğrulama (`scripts/dogrula.py`)

Bağımlılık yok (Python 3.9+, yalnız standart kütüphane). Her skill için:
- Frontmatter geçerli, `name` = klasör adı ve kurallara uygun (§3).
- `description` 1-1024 karakter.
- `SKILL.md` < 500 satır.
- `references/` içindeki her dosyaya `SKILL.md`'den veya başka bir referanstan bağlantı var (orijinalin kuralı).
- Skill'ler arası `pazarlama:<ad>` veya düz `<ad>` yönlendirmeleri var olan bir skill'e gidiyor.
- `metadata.upstream_*` ile `esleme.json` tutarlı.
- Metinde ABD'ye özel kalıntı uyarısı (hata değil, uyarı): `$` ile başlayan fiyat, `TCPA`, `CAN-SPAM`, `FTC`, `10DLC`, `Stripe` (iyzico/PayTR yanında anılmıyorsa) vb. Uyarı, kasıtlı kullanımda ("yurt dışına satış yapıyorsan") satıra `<!-- abd-bilincli -->` yorumu eklenerek susturulur.
- Kişisel bilgi taraması: izin listesi dışındaki e-posta adresleri ve git'e girmeyen yerel desen dosyasındaki (`yerel/kisisel-desenler.txt`, her satır bir düzenli ifade) ifadeler geçerse hata. Kullanıcıya özel desenler (şirket adı, e-posta öneki, ad-soyad) böylece repoya hiç girmez. İstisnalar: GitHub kullanıcı adı `berkantshn` (repo adresleri) ve `FALCREB`.

Repoda test/lint aracı olarak bu script kullanılır. Push öncesi çalıştırılır.

### 5.5 Yükleyici (`install.py`)

Tek dosya, bağımlılıksız, Türkçe arayüz. Başta safe-vibe-coding-kit'teki büyük **MADE BY FALCREB** banner'ı gösterir.

Akış:
1. Banner.
2. `claude` komutunu bulur: önce PATH, sonra editör eklentisi (`editor_claude()`, kit'ten). Bulamazsa ne yapılacağını söyleyip durur.
3. **Projeyi sorar:** "Pazarlama becerilerini hangi projeye kurmak istiyorsun? Proje klasörünün yolunu yaz (boş bırakırsan şu anki klasör: …)". `--proje <yol>` parametresiyle soru atlanır (Claude çalıştırırken bu kullanılır). Klasör yoksa durur. Seçilen klasör kullanıcının ev klasörünün kendisi veya `~/.claude` ise uyarıp durur (global kuruluma izin verilmez).
4. Katalogu ekler: `claude plugin marketplace add berkantshn/marketingskills-tr` (zaten varsa atlar).
5. Seçilen proje klasöründe çalışarak kurar: `claude plugin install pazarlama@marketingskills-tr --scope project`. Bu, projenin `.claude/settings.json` dosyasına yazar. Uygulayıcı bu davranışı Claude Code dokümantasyonundan ve bir deneme kurulumundan doğrulamalı (bkz. §9).
5b. **Otomatik güncelleme** *(benim kararım)*: Claude Code'da üçüncü taraf kataloglar için otomatik güncelleme varsayılan olarak **kapalıdır**. Dokümantasyona göre bir katalogun `autoUpdate` değeri, bir ayar dosyasındaki `extraKnownMarketplaces` kaydında tanımlanabilir ve bu en yüksek önceliktir. Yükleyici, seçilen projenin `.claude/settings.json` dosyasına `extraKnownMarketplaces.marketingskills-tr = { source: github berkantshn/marketingskills-tr, autoUpdate: true }` yazar; böylece güncelleme de proje bazında kalır, kullanıcı geneline dokunulmaz. Uygulayıcı bunun proje ayar dosyasında gerçekten işe yaradığını doğrular. İşe yaramazsa yedek yol: yükleyici kullanıcıya "Bu katalog için otomatik güncellemeyi senin Claude Code ayarlarında açayım mı? (Skill'ler yine sadece seçtiğin projelerde çalışır)" diye sorar; hayır derse README'deki elle güncelleme yolunu (`install.py`'yi tekrar çalıştırmak) gösterir. Not: `claude plugin marketplace add` katalogu her durumda kullanıcı düzeyinde kaydeder. Bu sadece katalogun adresini bilmek demektir; skill'lerin başka projelerde etkin olması anlamına gelmez, dolayısıyla "global kurulum yok" kuralını bozmaz.
6. Projede `.agents/urun-pazarlama.md` yoksa bilgi verir: "İlk iş: Claude'a 'işletme bilgilerimi hazırla' de; urun-pazarlama skill'i soruları sorup dosyayı oluşturur." Dosyayı yükleyici oluşturmaz.
7. Kısa rapor ve "Claude Code'u yeniden başlat" notu.

Ek modlar:
- `--kontrol`: Seçilen projede kurulu mu, sürümü ne; hiçbir şey değiştirmez.
- `--kaldir`: Seçilen projeden plugin'i kaldırır (`claude plugin uninstall ... --scope project`), onay sorar.

Kit'te öğrenilenler: tekrar çalıştırmak güvenli olmalı (idempotent); Windows'ta UTF-8 çıktı; banner için renk desteği yoksa düz metin.

### 5.6 README

Türkçe. Bölümler:
- Ne olduğu (tek paragraf, orijinale teşekkür).
- Kimler için.
- Kurulum: zip indir veya klonla → `python install.py` → proje seç. Ya da Claude'a "bu repoyu README'sine göre projeme kur" de. Claude için adımlar ayrı bir alt başlıkta.
- İlk iş: işletme bilgisi dosyası.
- Skill listesi tablosu: Türkçe ad, ne işe yarar, orijinali, durum. Faz ilerledikçe güncellenir; `bekliyor` olanlar açıkça belirtilir.
- Mevzuat notu: "hukuki tavsiye değildir", doğrulama tarihleri.
- Bakım: güncellik kontrolü ve yeniden uyarlama adımları.
- Lisans ve teşekkür, Made By FALCREB.
- Kısa İngilizce özet.

## 6. Yerelleştirme kuralları

### 6.1 Her skill için yöntem

1. Orijinal `SKILL.md` ve tüm `references/` dosyalarını oku.
2. Her bölümü sınıflandır:
   - **Evrensel** (ilkeler, yöntemler, psikoloji): Türkçeye **uyarla**. Kelime kelime çevirme, Türk okura doğal gelen anlatımla yaz.
   - **ABD'ye özel** (yasa, para birimi, servis, platform, takvim, kültür): Türkiye karşılığıyla **değiştir** (§6.2).
   - **Türkiye'de karşılığı yok veya anlamsız:** Çıkar. Yurt dışına satış yapanlar için değerliyse "Yurt dışına satış yapıyorsan" alt başlığıyla kısaca koru.
3. Örnekleri Türkiye'den seç ve üç kitleye dengeli dağıt: e-ticaret satıcısı, SaaS/abonelik, mobil uygulama. Yerel hizmet işletmeleri de uygun yerlerde.
4. Fiyat örnekleri TL. Enflasyon nedeniyle mutlak rakamlar hızla eskir: oran, kademe ve göreli ifadeler tercih edilir ("en ucuz paketin ~3 katı"). Mutlak TL gerekiyorsa "(Kasım 2026 itibarıyla)" gibi tarih notu düşülür.
5. Mevzuat geçen her yer `pazarlama-mevzuati` skill'ine (§6.3) bağlantı verir. Kısa özet + kaynak + doğrulama tarihi verir, ayrıntıyı orada tutar.
   - **Değişiklik (2026-11-30, Faz 1 kararı):** Mevzuat skill'i dışındaki skill'ler kısa, sayı içermeyen bir özet + `pazarlama:pazarlama-mevzuati` referans dosyasına bağlantı + "hukuki tavsiye değildir" yazar. Madde numarası, süre, tutar ve doğrulama tarihi yalnız `pazarlama-mevzuati/references/` içinde tutulur (tek doğru kaynak); bu maddedeki "kaynak" şartı referans bağlantısıyla karşılanır. Kullanıcıya cevapta kaynak ve tarih referans dosyasından aktarılır.
6. Terminoloji: Türk pazarlamacıların gerçekten kullandığı terim tercih edilir. Yerleşmiş İngilizce terimler (paywall, churn, CRO, ASO, landing page, lead) korunur, ilk geçtiği yerde parantez içinde Türkçe açıklaması verilir.
7. Orijinaldeki İngilizce "yapay zekâ kokusu" kuralları (copy-editing, emails, copywriting) Türkçe karşılıklarıyla yeniden yazılır: "sadece X değil, aynı zamanda Y", "X'in gücünü keşfedin", "hayatınızı kolaylaştıracak", gereksiz ünlem ve emoji, "siz/sen" karışıklığı vb.
8. `description` Türkçe yazılır; tetikleyici cümleler Türk kullanıcının gerçekten yazacağı biçimde olur ("uygulamama abonelik ekranı", "neden kimse satın almıyor").

### 6.2 Değiştirme rehberi (ABD → Türkiye)

Uygulayıcı her kalemi kendi araştırmasıyla doğrular; bu tablo başlangıç noktasıdır.

| ABD'de | Türkiye'de |
|---|---|
| Stripe, Paddle, Chargebee (ödeme/abonelik) | iyzico, PayTR, Param, Papara; abonelikte iyzico Abonelik; uygulama içi satın almada App Store / Google Play faturalandırması. Yurt dışı satışta Stripe/Paddle korunur |
| Dolar fiyatlandırma, ".99" alışkanlığı | TL; KDV dahil fiyat gösterme zorunluluğu; taksit beklentisi; havale/EFT indirimi; ",90" / ",99" alışkanlığı |
| App Store / Google Play ABD fiyat kademeleri | Türkiye fiyat kademeleri (TL); Apple/Google'ın bölgesel fiyat ayarları; düşük alım gücüne göre bölgesel fiyat stratejisi |
| CAN-SPAM, TCPA, A2P 10DLC | 6563 sayılı Elektronik Ticaretin Düzenlenmesi Hakkında Kanun ve Ticari İletişim ve Ticari Elektronik İletiler Hakkında Yönetmelik; İYS (İleti Yönetim Sistemi); onay ve ret hakkı; tacir/esnaf istisnası |
| GDPR/CCPA çerez ve gizlilik | KVKK (6698), aydınlatma metni, açık rıza, VERBİS, yurt dışı aktarım (madde 9), Kurul'un çerez rehberi |
| FTC endorsement kuralları | Reklam Kurulu'nun Sosyal Medya Etkileyicileri Tarafından Yapılan Ticari Reklam ve Haksız Ticari Uygulamalar Hakkında Kılavuzu; Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği |
| ABD abonelik iptal kuralları (click-to-cancel vb.) | 6502 sayılı Tüketicinin Korunması Hakkında Kanun, Abonelik Sözleşmeleri Yönetmeliği, Mesafeli Sözleşmeler Yönetmeliği (cayma hakkı ve dijital içerik istisnaları), otomatik yenileme bildirimi |
| İndirim/karşılaştırmalı reklam (ABD) | İndirimli satış kuralı (indirim öncesi fiyatın hangi süredeki en düşük fiyat olacağı; süre değişebildiği için sayı burada yazılmaz, `pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` esas alınır), karşılaştırmalı reklam şartları (Ticari Reklam Yönetmeliği) |
| Product Hunt, BetaList, G2, Capterra | Bunlar korunur (global). Türkiye eklemeleri: Webrazzi, Startups.watch, Egirisim, ShiftDelete; yorum ve itibarda Şikayetvar, Google Yorumları, pazaryeri yorumları |
| Amazon/Shopify ağırlıklı e-ticaret | Trendyol, Hepsiburada, n11, Amazon.com.tr, Çiçeksepeti, Pazarama; altyapılar: ikas, Ticimax, IdeaSoft, T-Soft, Shopify; kargo: Yurtiçi, Aras, MNG, Sürat, Trendyol Express, HepsiJet |
| ABD SMS sağlayıcıları (Twilio vb.) | Netgsm, İleti Merkezi, Verimor, Mutlucell; WhatsApp Business API çözüm ortakları; başlık (originator) onayı |
| HARO, ABD medya listeleri | Türk teknoloji/iş medyası, sektör dergileri, haber ajansları, basın bülteni dağıtım servisleri |
| ABD takvimi (Thanksgiving, Super Bowl, July 4) | Ramazan ve Kurban Bayramı (her yıl kayar), Efsane Cuma / Black Friday, 11.11, Yılbaşı, Anneler/Babalar Günü, Sevgililer Günü, okul açılışı, yaz sezonu, 23 Nisan / 19 Mayıs (dikkatli kullanım) |
| LinkedIn/X ağırlıklı B2B sosyal medya | Instagram ve WhatsApp ağırlığı; LinkedIn B2B'de; X haber/gündem; TikTok; YouTube; yerel influencer ekonomisi |
| Fatura/vergi (ABD sales tax) | KDV oranları, e-Fatura/e-Arşiv, dijital hizmet vergisi (yabancı platformlar için bilgi) |
| ABD arama ekosistemi | Google ağırlıklı; Türkçe karakter sorunları (ı/i, ş/s) ve karaktersiz aramalar; Yandex'in küçük payı; yapay zekâ aramalarında Türkçe içerik açığı |

### 6.3 Türkiye'ye özel ek skill'ler

| Skill | Neden |
|---|---|
| `pazarlama-mevzuati` | Tüm skill'lerin bağlantı verdiği tek mevzuat kaynağı: KVKK, İYS/6563, 6502 + yönetmelikler, Reklam Kurulu ve etkileyici kılavuzu, indirimli satış kuralı, çekiliş/kampanya izinleri (Milli Piyango İdaresi), pazaryeri stopajı. Her madde: kaynak, kısa özet, doğrulama tarihi, "hukuki tavsiye değildir". Ayrıntılar `references/` altında konu başına ayrılır |
| `pazaryeri-listeleme` | Trendyol, Hepsiburada, n11, Amazon TR, Çiçeksepeti ürün kartı, barkod, kategori özellikleri, Buybox, komisyon ve kargo dahil marj hesabı, iade oranı, mağaza puanı. Orijinalde karşılığı yok (ilk uyarlamadaki aynı adlı skill genelleştirilerek temel alınır) |

İleride eklenebilir (bu belgenin kapsamında değil): `whatsapp-satis` (WhatsApp'ı satış kanalı olarak kullanmak; şimdilik `sms-ve-whatsapp` içinde).

### 6.4 İlk uyarlamadan yararlanma

Kullanıcının yerel makinesindeki ilk uyarlamanın `skills/` klasöründeki 12 skill (yolu uygulama sırasında ayrıca verilir) Türkiye bilgisi açısından iyi bir kaynak (PayTR, KVKK çerez, İYS, Trendyol, Türkçe SEO, TDK kuralları). Uygulayıcı bu bilgileri **genelleştirerek** kullanır; o işletmeye, sektörüne, şehrine ve kişilere özgü her şey çıkarılır. Oradaki "Kullanmadan önce kullanıcının vermesi gerekenler" listesindeki hukuki teyit gerektiren maddeler `pazarlama-mevzuati` içinde "teyit edilmesi gerekenler" olarak yer alır.

## 7. Skill eşlemesi ve fazlar

Türkçe adlar benim önerim; uygulayıcı anlam açısından daha doğal bir ad bulursa değiştirebilir (kurallar §3), ama değişikliği `esleme.json`'a ve README'ye yansıtır.

**Faz 0 — Altyapı** (repo, plugin dosyaları, `esleme.json` 55 kayıtla `bekliyor` durumunda, `dogrula.py`, `guncellik_kontrol.py`, `install.py`, README, LICENSE, CHANGELOG, `tools/TURKIYE.md`) + şu iki skill:

| Türkçe | Orijinal | Not |
|---|---|---|
| urun-pazarlama | product-marketing | İşletme bilgisi dosyasını kurar; diğer hepsi buna dayanır |
| pazarlama-mevzuati | — (TR'ye özel) | Diğer skill'lerin bağlandığı kaynak |

**Faz 1 — Abonelik ve mobil (kullanıcının yakın ihtiyacı)**

| Türkçe | Orijinal |
|---|---|
| fiyatlandirma | pricing |
| odeme-duvari | paywalls |
| uygulama-magazasi | aso |
| ilk-kullanim | onboarding |
| kayit-akisi | signup |
| abone-kaybi | churn-prevention |
| eposta-akislari | emails |
| sms-ve-whatsapp | sms |

**Faz 2 — E-ticaret ve site çekirdeği**

| Türkçe | Orijinal |
|---|---|
| donusum-optimizasyonu | cro |
| metin-yazarligi | copywriting |
| metin-duzeltme | copy-editing |
| seo-denetimi | seo-audit |
| yapisal-veri | schema |
| yapay-zeka-seo | ai-seo |
| site-mimarisi | site-architecture |
| analitik | analytics |
| donusum-takibi | conversion-tracking |
| reklam-yonetimi | ads |
| reklam-kreatifi | ad-creative |
| acilir-pencereler | popups |
| teklif-tasarimi | offers |
| pazaryeri-listeleme | — (TR'ye özel) |

**Faz 3 — Büyüme, içerik ve araştırma**

| Türkçe | Orijinal |
|---|---|
| icerik-stratejisi | content-strategy |
| programatik-seo | programmatic-seo |
| baglanti-kazanma | link-building |
| sosyal-medya | social |
| video | video |
| gorsel | image |
| etkileyici-pazarlama | influencer-marketing |
| musteri-arastirmasi | customer-research |
| rakip-profili | competitor-profiling |
| karsilastirma-sayfalari | competitors |
| rakip-buyume-analizi | reverse-engineer-marketing |
| pazarlama-psikolojisi | marketing-psychology |
| ab-testi | ab-testing |
| atif-modeli | attribution |
| tavsiye-programi | referrals |
| lead-miknatisi | lead-magnets |
| ucretsiz-araclar | free-tools |

**Faz 4 — Satış, plan ve geri kalanlar**

| Türkçe | Orijinal |
|---|---|
| pazarlama-plani | marketing-plan |
| pazarlama-fikirleri | marketing-ideas |
| pazarlama-donguleri | marketing-loops |
| pazarlama-kurulu | marketing-council |
| lansman | launch |
| dizin-kayitlari | directory-submissions |
| halkla-iliskiler | public-relations |
| etkinlikler | events |
| topluluk-pazarlama | community-marketing |
| ortak-pazarlama | co-marketing |
| soguk-eposta | cold-email |
| musteri-adayi-bulma | prospecting |
| satis-destegi | sales-enablement |
| gelir-operasyonlari | revops |

Toplam: 53 orijinal + 2 Türkiye'ye özel = 55 skill.

Notlar:
- `pazarlama-kurulu` (marketing-council): Orijinal gerçek kişilerin (Seth Godin vb.) belgelenmiş görüşlerini simüle ediyor. Bu kişiler korunur, çünkü yöntem onların yayımlanmış fikirlerine dayanıyor. Türk pazarlama düşünürü eklemek, belgelenmiş kaynağı olmadan yapılmaz (anti-hedef: uydurma).
- `donusum-takibi` (conversion-tracking): 75 dosya, çoğu GTM tarifleri ve JSON parçaları. Kod/JSON dosyaları değiştirilmez; yalnız açıklama metinleri uyarlanır ve Türkiye notları (PayTR/iyzico ödeme onayının dönüşüm sayılması, KVKK çerez onayı ve Consent Mode v2) eklenir.
- `rakip-buyume-analizi` (reverse-engineer-marketing, 45 dosya) ve `pazarlama-plani` (16 dosya) en büyükleri. Referanslarındaki ABD şirket örnekleri, Türkiye'den belgelenebilir örnek bulunamıyorsa korunur ("global örnek" diye işaretlenir); örnek uydurulmaz.

**Yayın ve sürümler** (benim kararım):
- Repo **private** açılır (kullanıcının kuralı). Faz 0 + Faz 1 bitince kullanıcı onayıyla public yapılır ve `v0.1.0` olarak etiketlenir.
- Her faz bir minor sürüm: Faz 2 → `v0.2.0`, Faz 3 → `v0.3.0`, Faz 4 → `v1.0.0`.
- README'deki skill tablosu durumları gösterir; `bekliyor` olan skill'ler plugin'de bulunmaz (`skills/` altında klasörü olmaz).
- Her faz ayrı branch ve PR. Bir faz büyükse skill gruplarına bölünebilir; her PR'da `dogrula.py` geçmeli.

## 8. Kalite ve kabul

Bir skill "uyarlandı" sayılmak için:
- `dogrula.py` hatasız geçer. ABD kalıntı uyarıları ya giderilmiştir ya da `abd-bilincli` ile gerekçelendirilmiştir.
- Orijinaldeki her bölümün bir karşılığı vardır veya neden çıkarıldığı skill sonundaki "Uyarlama notları" alt başlığında bir satırla yazılmıştır.
- En az bir Türkiye örneği içerir (uygun olan her yerde e-ticaret, abonelik, mobil kitlelerinden).
- Mevzuat iddiaları `pazarlama-mevzuati`'ne bağlanır ve kaynaklıdır.
- Faz sonunda, fazdaki skill'lerden biri örnek bir istekle (README'deki "Deneme cümleleri" listesinden) gerçek bir Claude oturumunda tetiklenip tetiklenmediği ve çıktının Türkiye'ye uygun olup olmadığı için denenir. Sonuç PR açıklamasına yazılır.
- Gözden geçirme: Her faz PR'ından önce bağımsız bir inceleme ajanı bir örneklem skill'i okuyup "çeviri kokusu, ABD kalıntısı, uydurma bilgi" açısından denetler.

## 9. Uygulayıcıya bırakılanlar

**Planın kapsamı** *(benim kararım)*: İlk uygulama planı **Faz 0 ve Faz 1'i ayrıntılı** kapsar. Faz 2-4 bu belgede yalnız liste olarak durur; her biri, başladığı anda `guncellik_kontrol.py` çalıştırılıp orijinalin o günkü hâline göre ayrıca planlanır (orijinal ayda 100'den fazla commit aldığı için şimdiden yazılan ayrıntılı notlar eskir).

- Türkçe skill adlarında daha doğal karşılıklar (kurallara ve `esleme.json`'a uyarak).
- `references/` dosyalarının bölünmesi veya birleştirilmesi (500 satır sınırı ve bağlantı kuralıyla).
- `install.py`'nin `--scope project` davranışının doğrulanması: kurulumun gerçekten yalnız seçilen projenin `.claude/settings.json`'ına yazdığını ve başka projede görünmediğini, kit'teki gibi geçici, sahte bir ev klasöründe test et. **Kısa yol kullan** (Windows 260 karakter sınırı; kit testlerinde bu yüzden yanlış alarm çıkmıştı).
- `guncellik_kontrol.py` için GitHub'dan okuma yöntemi (ham URL veya `gh api`).
- Mevzuatın güncel hâlini resmi kaynaklardan (mevzuat.gov.tr, kvkk.gov.tr, iys.org.tr, ticaret.gov.tr) doğrulamak.

## 10. Açık riskler

- **İş hacmi:** ~3,4 MB metin. Birden fazla oturum sürer ve kayda değer kullanım kotası harcar. Fazlara bölünmesinin sebebi bu.
- **Mevzuat değişkenliği:** Türk mevzuatı sık değişir; doğrulama tarihleri ve README'deki uyarı bu yüzden zorunlu.
- **Orijinalin hızlı değişmesi:** Uyarlama sürerken orijinal ilerler. Her faz başında `guncellik_kontrol.py` çalıştırılır; fazdaki skill'ler orijinalin o anki sürümünden uyarlanır.
