# İçerik Yönetim Sistemi (Headless CMS) Rehberi

Pazarlama içeriği için headless CMS seçme, içerik modeli kurma ve uygulama rehberi.

## Bu dosya ne zaman kullanılır

Yeni bir proje için CMS seçerken, pazarlama sitesi için içerik modeli tasarlarken, yayın akışı kurarken veya CMS içeriğini programatik sayfalara bağlarken.

---

## Headless ve geleneksel CMS

Headless CMS (başsız içerik yönetim sistemi), içeriğin yönetimini görünümünden ayırır. İçerik yapılandırılmış bir arka uçta saklanır ve API ile herhangi bir ön yüze (site, uygulama, e-posta) iletilir.

### Headless ne zaman mantıklı

- Aynı içeriği birden çok ön yüz kullanıyor (site, mobil uygulama, e-posta)
- Geliştiriciler ön yüz teknolojisinde tam kontrol istiyor
- İçerik kanallar arasında yeniden kullanılacak
- Next.js, Remix, Astro gibi modern bir çatıyla çalışılıyor
- Pazarlama ekibi yapılandırılmış, tekrar kullanılabilir içerik blokları istiyor
- Site Türkçe ve İngilizce gibi birden çok dilde yayın yapacak ve içerik dil sürümleri arasında eşlenmeli

### Geleneksel ne zaman daha iyi

- Ekip küçük, ayrılmış geliştirici yok
- Basit bir blog veya tanıtım sitesi
- Görsel (WYSIWYG) düzenleme vazgeçilmez
- Bütçe dar ve WordPress veya Webflow işi görüyor
- E-ticaret sitesi hazır bir altyapıda (ikas, Ticimax, IdeaSoft, T-Soft, Shopify gibi) çalışıyor: önce altyapının kendi blog ve içerik özelliklerinin ihtiyacı karşılayıp karşılamadığına bak; özellikleri altyapının güncel belgesinden kontrol et

### Karar tablosu

| Etken | Headless | Geleneksel |
|--------|----------|-------------|
| Çok kanallı yayın | Var | Sınırlı |
| Geliştirici kontrolü | Tam | Kısıtlı |
| Teknik olmayan düzenleme | Kurulum ister | Hazır gelir |
| Yayına çıkış süresi | Daha uzun | Daha kısa |
| İçeriği yeniden kullanma | Doğal | Elle |
| Barındırma esnekliği | Her ön yüz | Platforma bağlı |

---

## Pazarlama için içerik modeli

### Temel ilkeler

1. **İçerik türleriyle düşün.** "Açılış sayfası", alanları olan bir içerik türüdür. Böylece bileşenleri sayfalar arasında yeniden kullanırsın.
2. **İçeriği görünümden ayır.** Başlığın düz metnini sakla; biçim ve görünüm ön yüzün işidir.
3. **Yeniden kullanım için tasarla.** Müşteri yorumları 5 sayfada görünüyorsa bir "Müşteri yorumu" türü oluştur ve ona başvur; kopyalama.
4. **Modelleri düz tut.** Derin iç içe yapılar sorgulaması ve bakımı zor yapılardır. İç içe yerleştirmek yerine başvuruyu (reference) tercih et.

### Yaygın pazarlama içerik türleri

| Tür | Ana alanlar | Notlar |
|------|-----------|-------|
| **Açılış sayfası** | title, slug, hero, sections[], seo | Esneklik için modüler bölümler |
| **Blog yazısı** | title, slug, body, author, category, tags, publishedAt, updatedAt, seo | Zengin metin veya Portable Text gövde; mevzuat ve fiyat içeren yazılar için güncelleme tarihi |
| **Vaka çalışması** | title, customer, challenge, solution, results, metrics[], logo, consent | İlgili ürün ve özelliklere bağla; müşteri izni alanı tut |
| **Müşteri yorumu** | quote, author, role, company, avatar, rating, consent | Açılış sayfalarından başvur; kişi adı ve fotoğrafı için izin kaydı |
| **SSS** | question, answer, category | Programatik sayfalar için kategoriye göre grupla |
| **Yazar** | name, bio, avatar, social links | Blog yazılarından başvur |
| **Çağrı bloğu (CTA)** | heading, body, buttonText, buttonUrl, variant | Sayfalar arasında yeniden kullanılır |
| **Kampanya bandı** | text, startDate, endDate, link | İndirim duyurularında başlangıç ve bitiş tarihi zorunluluğu için tarih alanları |

Müşteri yorumu, vaka çalışması ve yazar türlerinde kişisel veri tutulur; izin ve aydınlatma için `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`, indirim duyurusu kuralları için `references/indirim-ve-fiyat.md`. Hukuki tavsiye değildir.

### SEO alanları kontrol listesi

Sayfa düzeyindeki her içerik türünde bulunmalı:

- `metaTitle`: Google title için sabit karakter sınırı koymuyor, sonuçta genişliğe göre kesiyor; yazım kuralları için `pazarlama:seo-denetimi` → `references/title-etiketleri.md`
- `metaDescription`: Sayfanın özeti; uzunluk için de aynı skill'e bak
- `ogImage`: Sosyal medya paylaşım görseli (boyutu her platformun güncel belgesinden kontrol et)
- `slug`: URL yolu; Türkçe karakterlerin harf çevirisi ve İ/ı tuzağı için `pazarlama:seo-denetimi` → `references/turkce-seo.md`. CMS'nin otomatik slug üretimini "İstanbul", "IŞIK", "ılık", "iPhone" gibi kelimelerle test et
- `canonicalUrl`: İsteğe bağlı geçersiz kılma
- `noIndex`: Aramadan çıkarmak için evet/hayır alanı
- `structuredData`: İsteğe bağlı JSON-LD geçersiz kılma (`pazarlama:yapisal-veri`)

---

## Yayın akışları

### Taslak → İnceleme → Yayın döngüsü

1. **Taslak:** Yazar içeriği oluşturur veya düzenler
2. **İnceleme:** Editör doğruluk, marka sesi ve SEO açısından inceler (Türkçe yazım ve hitap tutarlılığı dâhil)
3. **Onay:** Sorumlu kişi onaylar (iddia, fiyat veya mevzuat içeren içerikte gerekiyorsa hukuk)
4. **Zamanlama:** Yayın tarihi ve saati belirlenir
5. **Yayın:** İçerik API ile yayına girer

### Önizleme

Büyük headless CMS platformlarının hepsi taslak önizlemeyi destekler:

- **Sanity:** Presentation aracı ön yüzü Studio içinde açar ve taslak modunda canlı önizleme ve görsel düzenleme sağlar ([Presentation aracı](https://www.sanity.io/docs/visual-editing/configuring-the-presentation-tool), İngilizce)
- **Contentful:** Ayrı bir Content Preview API'si vardır (`https://preview.contentful.com`); üretim erişim anahtarları bu API'de çalışmaz, ayrı önizleme anahtarı gerekir ([Content Preview API](https://www.contentful.com/developers/docs/references/content-preview-api/), İngilizce)
- **Strapi:** Strapi 5 REST API'sinde `status` parametresi `draft` veya `published` (varsayılan) değeri alır ([Status](https://docs.strapi.io/cms/api/rest/status), İngilizce). Orijinal pakete göre bu, v4'teki `publicationState`'in yerini alır

Ön yüzde kimlik doğrulayan ve taslak içeriği gösteren bir önizleme yolu kur (ör. `/api/preview`).

### Roller ve izinler

| Rol | Oluşturma | Düzenleme | Yayımlama | Silme |
|------|:----------:|:--------:|:-----------:|:----------:|
| Yazar | Evet | Kendi içeriği | Hayır | Kendi taslakları |
| Editör | Evet | Hepsi | Evet | Taslaklar |
| Yönetici | Evet | Hepsi | Evet | Hepsi |

Tam izin modeli platforma göre değişir. Orijinal pakete göre Sanity rol tabanlı erişim, Contentful alan (space) düzeyinde roller, Strapi ayrıntılı rol tabanlı erişim (RBAC) kullanır; güncel belgeden kontrol et.

---

## Platform karşılaştırması

Aşağıdaki karşılaştırma orijinal paketin değerlendirmesidir; fiyat, ücretsiz plan ve özellikler sık değişir, karar vermeden önce her platformun güncel fiyat ve belge sayfasına bak.

| Özellik | Sanity | Contentful | Strapi |
|---------|--------|------------|--------|
| Barındırma | Bulut (yönetilen) | Bulut (yönetilen) | Kendi sunucun veya bulut |
| Sorgu dili | GROQ | REST / GraphQL | REST / GraphQL |
| Ücretsiz kullanım | Cömert | Sınırlı | Açık kaynak (ücretsiz) |
| Gerçek zamanlı ortak çalışma | Var (yerleşik) | Sınırlı | Yok |
| En uygun olduğu durum | Geliştirici esnekliği | Kurumsal, çok dilli | Bütçe, kendi sunucusu |
| İçerik modelleme | Kodla şema | Web arayüzü | Web arayüzü veya kod |
| Medya yönetimi | Yerleşik varlık yönetimi | Yerleşik | Eklentiyle |

### Sanity

**Güçlü yanları:** GROQ sorgu dili güçlü ve esnektir. Şema kodla tanımlanır (sürüm kontrolüne girer). Gerçek zamanlı ortak düzenleme. Zengin içerik için Portable Text. Cömert ücretsiz kullanım.

**Dikkat:** Geliştirici olmayanlar için öğrenmesi daha zor. Studio'yu özelleştirmek React bilgisi ister. GROQ sorguları platforma bağımlılık yaratır.

**Pazarlamaya uygunluğu:** Geliştiricilerle pazarlamacıların yakın çalıştığı ekiplerde en iyisi. Karmaşık modelleri olan içerik ağırlıklı sitelerde güçlü.

### Contentful

**Güçlü yanları:** Olgun kurumsal platform. Çok dilli içerikte (locale) güçlü destek. Geniş entegrasyon ekosistemi. İyi belgelenmiş API'ler.

**Dikkat:** Fiyat, içerik türü ve dil sayısıyla artar. İki ayrı API vardır (Delivery ve Management). Alt planlarda istek sınırları dar olabilir.

**Pazarlamaya uygunluğu:** Birden çok pazar için içerik yöneten kurumsal yapılarda en iyisi (ör. Türkiye ve yurt dışı siteleri). Köklü bir sağlayıcının güvencesi gerektiğinde iyi seçim.

### Strapi

**Güçlü yanları:** Açık kaynak, kendi sunucunda çalıştırılabilir. Veri üzerinde tam kontrol. Kullanıcı başına ücret yok. Özelleştirilebilir yönetim paneli. Eklenti ekosistemi. Varsayılan REST, eklentiyle GraphQL.

**Dikkat:** Kendi sunucunda çalıştırmak altyapıyı senin yönetmen demektir. Sanity ve Contentful'a göre daha küçük ekosistem. V4'ten V5'e geçiş büyük iş olabilir.

**Pazarlamaya uygunluğu:** Sunucu ve dağıtım (DevOps) yetkinliği olan, tam kontrol isteyen ve platforma bağlanmak istemeyen ekipler için. Bütçesi dar projelerde iyi seçim.

### Türkiye'den kullanırken

- **Veri nerede tutuluyor?** Bulut CMS'ler verileri çoğu zaman yurt dışındaki sunucularda tutar; sağlayıcının veri konumu belgesine bak. İçerikte kişisel veri (müşteri yorumları, yazar bilgisi, form gönderimleri) varsa bunu yurt dışındaki bulutta tutmak, Kurum'un rehberine göre yurt dışına aktarım sayılır ve aktarım kuralları uygulanır: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` bölüm 7. Hukuki tavsiye değildir. Kendi sunucunda çalışan bir CMS bu soruyu basitleştirebilir ama tek başına çözmez.
- **Ödeme ve fiyat:** Yabancı platformlar genellikle döviz üzerinden faturalar; kur değişimi bütçeyi etkiler. Açık kaynak ve kendi sunucunda çalışan seçenekleri toplam maliyetle (sunucu, bakım, geliştirici zamanı) karşılaştır.
- **Türkçe arayüz ve editör:** Editörlerin Türkçe karakterleri sorunsuz yazıp arayabildiğini, yerel saatle zamanlama yapabildiğini dene; panel dilinin Türkçe olup olmadığını platformun güncel belgesinden kontrol et.

### Bilinmesi gereken diğerleri

Orijinal pakete göre:
- **Hygraph:** GraphQL tabanlı; birden çok kaynaktan içerik birleştirmede güçlü
- **Keystatic:** Git tabanlı; geliştirici ve içerik iş akışını birleştirmeye uygun
- **Payload:** TypeScript öncelikli, kendi sunucunda, Sanity gibi kodla yapılandırılır
- **Builder.io:** Görsel editör ve headless arka uç; teknik olmayan pazarlamacılar için uygun
- **Prismic:** Dilim (slice) tabanlı içerik modeli, güçlü Next.js entegrasyonu

---

## Pazarlama skill'leriyle bağlantı

### Programatik SEO

CMS'yi programatik sayfaların veri kaynağı olarak kullan. Yapılandırılmış veriyi (SSS, karşılaştırmalar, il/ilçe sayfaları) içerik türü olarak sakla ve sayfaları sorgulardan üret. Bkz. `pazarlama:programatik-seo`.

### Metin yazarlığı

CMS içerik modelleri tutarlı bir yapıyı zorunlu kılar. Alanları metin çerçevelerine göre tanımla (başlık, alt başlık, sosyal kanıt, çağrı). Bkz. `pazarlama:metin-yazarligi`.

### Site mimarisi

URL yapısı, menü hiyerarşisi ve iç bağlantılar, içeriğin CMS'de nasıl düzenlendiğine bağlıdır. İçerik modelini ve site mimarisini birlikte planla. Bkz. `pazarlama:site-mimarisi`.

### E-posta dizileri

Web ile e-posta arasında tutarlı mesaj için CMS içeriğini e-posta şablonlarına çek. Vaka çalışmaları, müşteri yorumları ve blog yazıları besleme dizilerini (nurture) besleyebilir. Bkz. `pazarlama:eposta-akislari`.

---

## Uygulama kontrol listesi

- [ ] İçerik türlerini sayfa türlerine ve tekrar kullanılan bloklara göre tanımla
- [ ] Sayfa düzeyindeki her içerik türüne SEO alanları ekle
- [ ] Ön yüzde önizleme / taslak modunu kur
- [ ] Ekip için rolleri ve izinleri ayarla
- [ ] Ön yüzü kurmadan önce her tür için örnek içerik oluştur (Türkçe karakterli başlıklar dâhil)
- [ ] İçerik değişikliklerinde yeniden derlemeyi tetikleyen webhook bildirimleri kur
- [ ] Editörler için içerik kılavuzu yaz (alan açıklamaları, karakter sınırları, hitap: sen/siz)
- [ ] İçerik dağıtım performansını test et (CDN, önbellek, ISR)
- [ ] Var olan bir CMS'den taşınıyorsan taşıma planı yap (eski URL'lerden 301 yönlendirmeleri dâhil; `pazarlama:site-mimarisi`)

---

## İlgili entegrasyon belgeleri

- [Sanity](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/sanity.md) (İngilizce): GROQ sorguları, değişiklikler, CLI
- [Contentful](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/contentful.md) (İngilizce): Delivery/Management API'leri, yayımlama
- [Strapi](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/strapi.md) (İngilizce): REST CRUD, filtreler, belge API'si
