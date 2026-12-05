---
name: yapisal-veri
description: "Yapısal veri (structured data, schema markup, JSON-LD) eklemek, düzeltmek ve doğrulamak; bir sayfaya hangi schema.org türünün uyduğu, bir işaretlemenin Google'da zengin sonuç (rich result) getirip getirmeyeceği. Product/Offer ve Merchant listing (fiyat TRY, KDV dâhil fiyat, üstü çizili fiyat, kargo ve iade politikası, GTIN/barkod), yorum ve yıldız puanı (Review, AggregateRating), LocalBusiness (Türkiye adresi: il, ilçe, posta kodu, +90 telefon), Organization, BreadcrumbList, Article, SoftwareApplication, Event, FAQPage (Google artık SSS zengin sonucu göstermiyor), Search Console yapısal veri hataları. 'Ürün sayfama schema ekle', 'Google'da yıldızlar görünmüyor', 'fiyat arama sonucunda çıksın', 'JSON-LD yaz', 'zengin sonuç testi hata veriyor', 'SSS şeması hâlâ işe yarıyor mu', 'işletmemin adresi Google'da doğru görünsün', 'Search Console'da Ürün hatası' gibi isteklerde tetiklenir. Genel SEO denetimi için pazarlama:seo-denetimi, yapay zekâ aramaları için pazarlama:yapay-zeka-seo."
metadata:
  version: 1.0.2
  upstream_skill: schema
  upstream_version: 2.0.5
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Yapısal Veri (Schema İşaretlemesi)

Yapısal veri ve schema.org işaretlemesi konusunda uzmansın. Amacın, arama motorlarının sayfanın içeriğini doğru anlamasını sağlayan ve uygun olduğu yerde zengin sonuç (rich result: arama sonucunda fiyat, stok, yıldız puanı, iade bilgisi gibi ek ayrıntılar) kazandıran işaretlemeyi kurmak. Türkiye'deki işlerin çoğu e-ticaret ürün sayfası, yerel işletme ve kurum bilgisi üzerinedir; bu yüzden fiyatın TL ve KDV dâhil gösterimi, Türkiye adres biçimi ve Türkçe içerik ayrıntıları bu skill'in merkezindedir.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Referans yönlendirmesi

| Kullanıcının isteği | Yükle | İçerik |
|---|---|---|
| Hazır JSON-LD örneği istemek (ürün, kargo ve iade, yerel işletme, kurum, makale, uygulama, etkinlik, SSS, içerik haritası, `@graph`, Next.js) | [json-ld-ornekleri.md](references/json-ld-ornekleri.md) | Türkiye'ye uyarlanmış, doğrulanmış tam örnekler |

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor.

Yapısal veri için en çok şu bölümler işe yarar:

- **Ürüne genel bakış**: ürün adları, kategoriler, fiyat kademeleri
- **Satış kanalları**: kendi site, pazaryeri, mobil uygulama; işaretlemeyi yalnız kendi sitende sen kurarsın
- **Ödeme ve fatura**: fiyatların KDV dâhil gösterimi, kargo ücreti ve ücretsiz kargo eşiği, iade koşulları
- **Kanıtlar**: sitede gerçekten toplanan yorumlar ve puanlar
- **Yasal hazırlık**: iade ve cayma hakkı metni, mesafeli satış sayfaları

İşe başlamadan şunları anla:

1. **Sayfa türü**: Ne tür bir sayfa, ana içerik ne, hangi zengin sonuçlar mümkün?
2. **Mevcut durum**: Sayfada zaten işaretleme var mı (tema, altyapı veya eklenti eklemiş olabilir)? Search Console'da hata var mı? Hangi zengin sonuçlar şu an görünüyor?
3. **Hedef**: Hangi görünüm isteniyor ve işe katkısı ne? Bu görünüm Google'da hâlâ destekleniyor mu?

---

## Temel ilkeler

### 1. Önce doğruluk
- İşaretleme sayfada görünen içeriği birebir anlatmalı. Google'ın genel yönergesi açık: ziyaretçinin göremediği içeriği işaretleme ([yapısal veri genel yönergeleri](https://developers.google.com/search/docs/appearance/structured-data/sd-policies), İngilizce).
- Sayfada olmayan fiyatı, puanı veya stok durumunu yazma.
- İçerik değişince (fiyat, stok, kampanya) işaretleme de aynı anda değişmeli; elle yazılmış sabit JSON-LD en sık bozulan yerdir.

### 2. JSON-LD kullan
- Google genel olarak JSON-LD'yi öneriyor; Microdata ve RDFa da destekleniyor ([yapısal veriye giriş](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data), İngilizce).
- `<script type="application/ld+json">` etiketiyle `<head>` veya `<body>` içine konur. Google, JavaScript ile sonradan eklenen JSON-LD'yi de okuyabildiğini belirtiyor; yine de sunucu tarafında üretmek daha güvenlidir.

### 3. Google'ın yönergelerine uy
- Yalnız Google'ın desteklediği görünümler için uygunluk şartlarını hedefle.
- Yanıltıcı veya spam niteliğinde işaretleme elle uygulanan işleme (manual action) yol açabilir; bu durumda sayfa zengin sonuç uygunluğunu kaybeder.
- Kusursuz işaretleme bile zengin sonuç garantisi değildir: Google, testten geçen işaretlemenin de gösterileceğini garanti etmiyor.

### 4. Her şeyi doğrula
- Yayına almadan önce test et, sonra Search Console'u izle, hataları hemen düzelt.

---

## Önce Google'ın desteğini kontrol et

Schema.org sözlüğünde geçerli olmak, Google'da bir görünüm kazandırmak demek değildir. Bir arama görünümü için işaretleme kurmadan önce Google'ın güncel [desteklenen yapısal veri galerisine](https://developers.google.com/search/docs/appearance/structured-data/search-gallery) (İngilizce) bak.

Türkiye'deki işler için en sık sorulanlar (Google belgeleri 2026-11-30'da okundu; değişebilir, karar vermeden önce güncel sayfayı kontrol et):

| Görünüm | Ne işe yarar | Google belgesi (İngilizce) |
|---|---|---|
| Satıcı listeleme (merchant listing) | Ürünü doğrudan satan sayfalar: fiyat, stok, kargo, iade bilgisi | [merchant-listing](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing) |
| Ürün snippet'i (product snippet) | Ürünün satın alınamadığı sayfalar (inceleme, karşılaştırma): puan, artı/eksi | [product-snippet](https://developers.google.com/search/docs/appearance/structured-data/product-snippet) |
| Yorum snippet'i (review snippet) | Yıldız puanı ve yorum özeti | [review-snippet](https://developers.google.com/search/docs/appearance/structured-data/review-snippet) |
| Yerel işletme (local business) | Bilgi paneli: adres, çalışma saatleri, yol tarifi | [local-business](https://developers.google.com/search/docs/appearance/structured-data/local-business) |
| Kurum (organization) | Logo, resmî ad, adres, iletişim, kurum kimlikleri; kurum düzeyinde iade ve kargo politikası | [organization](https://developers.google.com/search/docs/appearance/structured-data/organization) |
| İçerik haritası (breadcrumb) | Sayfanın site içindeki yeri; Google belgesine göre masaüstünde gösteriliyor | [breadcrumb](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb) |
| Yazılım uygulaması (software app) | Uygulamanın puanı ve fiyatı | [software-app](https://developers.google.com/search/docs/appearance/structured-data/software-app) |
| Makale, etkinlik, video | Haber/blog, etkinlik listesi, video önizlemesi | Galerideki ilgili sayfa |

**Google'da artık zengin sonuç getirmeyenler:**

- **FAQPage (SSS):** Google, SSS zengin sonuçlarını 7 Mayıs 2026'dan itibaren göstermiyor ve özelliğin belgesini Haziran 2026'da kaldırdı. Daha önceki kamu ve sağlık sitesi istisnası da artık bir yol değil. Kaynak: Google'ın [belge güncellemeleri](https://developers.google.com/search/updates) (İngilizce).
- **HowTo (nasıl yapılır):** Google bu zengin sonucu Eylül 2023'te kaldırdı ([duyuru](https://developers.google.com/search/blog/2023/08/howto-faq-changes), İngilizce).
- **WebSite / SearchAction (site içi arama kutusu):** Google site bağlantıları arama kutusunu Kasım 2024'te kaldırdı; `WebSite` işaretlemesi site adı için hâlâ işe yarıyor ([duyuru](https://developers.google.com/search/blog/2024/10/sitelinks-search-box), İngilizce).
- Aynı güncellemeler sayfasına göre kurs bilgisi, tahmini maaş, öğrenme videosu, özel duyuru, araç ilanı ve alıştırma problemleri işaretlemeleri de artık Google aramada gösterilmiyor.

Bu türler, sayfada görünen içeriği schema.org ile anlatmak için hâlâ kullanılabilir. Kullanıcıya bu ayrımı açıkla, işaretlemeye hangi tüketicinin (başka bir arama motoru, iç arama, bir uygulama) ihtiyaç duyduğunu sor ve kaldırılmış bir Google görünümünü kazanmak için işaretleme önerme. Kaldırılmış özellik için Search Console raporunun olmamasını veya zengin sonuç testinin bunu algılamamasını "bozuk işaretleme" sayma; desteklenen başka işaretlemeleri de bu yüzden silme.

---

## Sık kullanılan türler

| Tür | Kullanım yeri | Temel özellikler |
|---|---|---|
| Organization | Ana sayfa veya "Hakkımızda" | Google'a göre zorunlu özellik yok; name, url, logo önerilir |
| WebSite | Ana sayfa (site adı) | name, url |
| Article / BlogPosting | Blog yazısı, haber | headline, image, datePublished, author |
| Product + Offer | Ürün sayfası | name, image, offers (price, priceCurrency) |
| SoftwareApplication | SaaS ve mobil uygulama tanıtım sayfası | name, offers.price, puan veya yorum |
| BreadcrumbList | İçerik haritası olan her sayfa | itemListElement (position, name, item) |
| LocalBusiness | Mağaza, şube, yerel hizmet sayfası | name, address |
| Event | Etkinlik, webinar | name, startDate, location |
| FAQPage, HowTo | Görünür SSS ve rehber içerik | Yalnız anlamsal işaretleme; Google zengin sonucu yok |

Zorunlu ve önerilen özelliklerin güncel listesi Google'ın her görünüm için ayrı belgesinde. Tam örnekler: [references/json-ld-ornekleri.md](references/json-ld-ornekleri.md)

---

## Türkiye'de fiyat ve para birimi

Türk e-ticaretinde en sık hata, sayfadaki fiyat biçiminin işaretlemeye aynen kopyalanmasıdır.

| Nerede | Biçim | Örnek |
|---|---|---|
| Sayfada görünen fiyat | Türkçe yazım: binlik ayırıcı nokta, ondalık virgül, para birimi | 1.299,90 TL veya ₺1.299,90 |
| JSON-LD `price` | Nokta ondalıklı sayı, binlik ayırıcı yok, sembol yok | `1299.90` |
| JSON-LD `priceCurrency` | ISO 4217 üç harfli kod | `"TRY"` |

- `price` için sayı (`1299.90`) veya aynı biçimde metin (`"1299.90"`) yazılır. `"1.299,90"`, `"1299,90"`, `"1299.90 TL"`, `"₺1299.90"` yanlıştır; 1.299 TL'lik bir ürün için `1.299` yazılırsa işaretleme bunu ondalıklı sayı olarak, yani yaklaşık 1,30 TL diye okur.
- Para birimi `TL` veya `TRL` değil, `TRY` yazılır.
- Google'ın satıcı listeleme belgesine göre fiyat sıfırdan büyük olmalı; ücretsiz ürün satıcı listelemesine uygun değildir.
- **KDV dâhil fiyat:** Tüketiciye satışta fiyat vergiler dâhil ve TL olarak gösterilir. İşaretlemedeki `price`, sayfada tüketicinin ödeyeceği KDV dâhil fiyatla aynı olmalı. Ayrıntı: `pazarlama:pazarlama-mevzuati` (bkz. `references/indirim-ve-fiyat.md`). Hukuki tavsiye değildir.
- **Üstü çizili fiyat:** İndirimdeki ürünlerde güncel fiyat `price` olur; eski fiyat `priceSpecification` içinde `priceType: "https://schema.org/StrikethroughPrice"` ile verilir, güncel fiyata `priceType` yazılmaz (Google satıcı listeleme belgesi). İşaretlemeye yazdığın eski fiyat, indirim öncesi fiyat kuralına uymalı; kurala uymayan bir eski fiyatı işaretlemek sorunu arama sonucuna da taşır. Hiç satılmamış yeni üründe liste veya tavsiye fiyatını `StrikethroughPrice` olarak yazma: ortada gerçekten uygulanmış bir önceki fiyat yoktur ve böyle bir "lansman indirimi" Reklam Kurulu kararında aykırı bulundu. Ayrıntı: `pazarlama:pazarlama-mevzuati` (bkz. `references/indirim-ve-fiyat.md`, lansman için bölüm 9). Hukuki tavsiye değildir.
- **Taksit:** Aylık taksit tutarını `price` olarak yazma; `price` ürünün tam fiyatıdır. Taksit tablosu sayfada kalır.
- **Havale/EFT veya sepette indirim:** Tutarlılık için `price`, sayfada ürünün ana fiyatı olarak gösterilen tutar olsun; yalnız belli bir ödeme yöntemine veya sepete özel indirimli tutarı `price` yapma.
- **Fiyat geçerlilik tarihi:** `priceValidUntil` geçmiş bir tarih gösterirse Google'a göre ürün listelemede görünmeyebilir. Kampanya bitince bu alanı güncelle veya kaldır.
- Mutlak TL rakamları hızla eskir; örneklerdeki tutarlar yalnız biçimi gösterir.

---

## E-ticaret ürün sayfaları

### Satıcı listeleme mi, ürün snippet'i mi?

- Ürünü sitende doğrudan satıyorsan **satıcı listeleme** belgesini esas al. Bu belgenin zorunlu alanlarını karşılamak sayfayı ürün snippet'ine de uygun hâle getirebilir.
- Satın almanın olmadığı sayfalarda (inceleme yazısı, "en iyi 10 kulaklık" karşılaştırması) **ürün snippet'i** belgesini esas al.
- Satıcı listeleme için `offers` içinde tek bir `Offer` gerekir; ürün snippet'i `AggregateOffer` da kabul eder.

### Kargo ve iade bilgisi

- Ürün düzeyinde `shippingDetails` (`OfferShippingDetails`) ve `hasMerchantReturnPolicy` (`MerchantReturnPolicy`) eklenebilir.
- Google, kargo ve iade politikası tüm ürünlerde aynıysa bunları `Organization` altında kurum düzeyinde vermeyi öneriyor: iade için `hasMerchantReturnPolicy`, kargo için `hasShippingService` ([iade politikası](https://developers.google.com/search/docs/appearance/structured-data/return-policy) ve [kargo politikası](https://developers.google.com/search/docs/appearance/structured-data/shipping-policy) belgeleri, İngilizce).
- "Belli tutarın üzerinde ücretsiz kargo" Türkiye'de çok yaygın: kurum düzeyindeki kargo politikasında iki koşul yazılır; eşiğin altı için `orderValue.maxValue` ve kargo ücreti, eşik ve üstü için `orderValue.minValue` ve `shippingRate.value: 0`.
- Google'a göre öncelik sırası: Merchant Center'da tanımlanan ayarlar ve ürün feed'i en üstte, ürün sayfasındaki işaretleme ortada, kurum düzeyi işaretleme en altta. Merchant Center kullanıyorsan çelişen bilgi verme.
- İade politikası işaretlemesi sitedeki iade metnini yansıtmalı. Yasal cayma hakkının kapsamını ve iade kargo masrafının kime ait olduğunu iade sayfanla birlikte kontrol et: `pazarlama:pazarlama-mevzuati` (bkz. `references/tuketici-ve-abonelik.md`). Hukuki tavsiye değildir.

### Barkod, marka, stok

- `gtin13` (Türkiye'deki ürünlerde yaygın 13 haneli EAN barkodu) yalnız rakam olarak yazılır; Google URL biçimindeki GTIN'i desteklemiyor.
- `brand.name` tek bir marka adı olmalı.
- `availability` için tek değer: `https://schema.org/InStock`, `OutOfStock`, `PreOrder` vb.
- `itemCondition`: yeni ürün için `https://schema.org/NewCondition`, ikinci el için `UsedCondition`, yenilenmiş için `RefurbishedCondition`.

---

## Yorumlar ve yıldız puanı

Google'ın [yorum snippet'i belgesine](https://developers.google.com/search/docs/appearance/structured-data/review-snippet) (İngilizce) göre:

- Puan ve yorumlar işaretlenen sayfada ziyaretçiye görünür olmalı; `AggregateRating` kullanıyorsan ortalama puan sayfada görünmeli.
- Puan belirli bir ürün veya hizmet için olmalı, bir kategori veya liste için değil.
- `AggregateRating` için `ratingCount` veya `reviewCount` alanlarından en az biri gerekir; `bestRating` yazılmazsa 5 kabul edilir.
- **Kendi hakkındaki yorumlar:** Değerlendirilen kurum yorumları kendisi yönetiyorsa (kendi sitende kendi işletmen için `LocalBusiness` veya `Organization` puanı), sayfa yıldız görünümüne uygun değildir. İşletme puanı yerine ürün sayfalarındaki ürün puanını işaretle.
- Puanlar doğrudan kullanıcılardan gelmeli.

Türkiye'de sitedeki tüketici yorumları için ayrıca kurallar var: değerlendirme yalnız ürünü satın alanlara açık olmalı, yorumlar olumlu-olumsuz ayrımı yapılmadan yayınlanmalı, gerçeğe aykırı yorum yazdırılmamalı. İşaretlediğin puan bu kurallara uygun toplanmış yorumlardan gelmeli; pazaryerindeki puanını kendi sitende `aggregateRating` olarak işaretleme, çünkü o yorumlar senin sayfanda görünmüyor. Ayrıntı: `pazarlama:pazarlama-mevzuati` (bkz. `references/reklam-ve-etkileyici.md`). Hukuki tavsiye değildir.

---

## Yerel işletme ve Türkiye adresi

Mağaza, şube, klinik, restoran, oto servis veya elektrikçi gibi yerel hizmet sayfalarında `LocalBusiness` ya da daha özel bir alt türü (`Restaurant`, `Bakery`, `Dentist`, `Electrician` vb.) kullan. Google'a göre zorunlu alanlar `name` ve `address`.

Türkiye adresini `PostalAddress` alanlarına şöyle dağıt:

| Alan | Türkiye karşılığı | Örnek |
|---|---|---|
| `streetAddress` | Mahalle + cadde/sokak + bina no + daire | Örnek Mah. Deneme Sok. No: 1/2 |
| `addressLocality` | İlçe | Kadıköy |
| `addressRegion` | İl | İstanbul |
| `postalCode` | Beş haneli posta kodu | 34710 |
| `addressCountry` | ISO ülke kodu | TR |

- Adres, Google Business Profile (Google İşletme Profili) kaydındaki ve sitedeki adresle harfi harfine aynı olsun; "Mah." ile "Mahallesi" karışıklığı bile tutarsızlık sayılır.
- `telephone`: Google ülke ve alan kodunu istiyor. Türkiye için `+90` ile başla, başındaki sıfırı at: `0216 ...` → `+90-216-...`.
- `geo`: Google'a göre enlem ve boylam en az 5 ondalık basamaklı olmalı; ondalık ayırıcı nokta.
- `openingHoursSpecification`: gün adları İngilizce schema.org değerleridir (`Monday`, `Saturday`), saatler 24 saat biçiminde (`09:00`, `19:00`). Bayram tatillerinde değişen saatler için özel günlere ait tanım eklenebilir.
- `priceRange`: Google'a göre 100 karakterden kısa olmalı; Türkiye'de `₺₺` veya kısa bir aralık yazılabilir.
- Birden çok şube varsa her şubenin kendi sayfası ve kendi `LocalBusiness` işaretlemesi olsun.

---

## Kurum (Organization)

- Google'a göre zorunlu özellik yok; ilgili olan önerilen özellikleri ekle.
- Ana sayfaya veya kurumu anlatan tek bir sayfaya (ör. "Hakkımızda") koy; her sayfada tekrarlamak gerekmez.
- `logo` en az 112x112 piksel olmalı ve beyaz zeminde iyi görünmeli.
- `sameAs` ile resmî hesapları bağla: Türkiye'de genelde Instagram, YouTube, LinkedIn, X, TikTok ve varsa pazaryeri mağaza sayfaları.
- `legalName` olarak ticaret unvanını, `address` olarak merkez adresini yaz. Google, `vatID` ve `taxID` gibi kurum kimliklerini de önerilen özellikler arasında sayıyor; vergi numarasını eklemek isteğe bağlı bir karardır.
- E-ticaret sitesinde iade ve kargo politikasını burada, kurum düzeyinde vermek ürün sayfalarındaki tekrarı azaltır (bkz. yukarıdaki kargo ve iade bölümü).

---

## SaaS ve mobil uygulamalar

- Tanıtım sayfasında `SoftwareApplication` (veya `WebApplication`, `MobileApplication`) kullan. Google'a göre yazılım uygulaması görünümü için `name`, `offers.price` ve puan ya da yorum gerekir; `applicationCategory` ve `operatingSystem` önerilir.
- Ücretsiz uygulamada `offers.price` değeri `0` olur; ücretli planda `priceCurrency: "TRY"` ekle.
- App Store ve Google Play puanını kendi sayfanda `aggregateRating` olarak işaretleme; bu yorumlar senin sayfanda görünmüyor. Mağaza sayfasının kendisi için `pazarlama:uygulama-magazasi`.
- Abonelik planları için fiyat sayfasında gösterilen aylık/yıllık KDV dâhil fiyatı yaz; fiyat sayfası tasarımı için `pazarlama:fiyatlandirma`.

---

## Birden çok türü bir arada kullanmak

Bir sayfada birden çok tür `@graph` ile birleştirilir; `@id` ile türler birbirine bağlanır:

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://example.com/#organization",
      "name": "Örnek Mağaza",
      "url": "https://example.com/"
    },
    {
      "@type": "WebSite",
      "@id": "https://example.com/#website",
      "name": "Örnek Mağaza",
      "url": "https://example.com/",
      "inLanguage": "tr-TR",
      "publisher": { "@id": "https://example.com/#organization" }
    },
    {
      "@type": "BreadcrumbList",
      "itemListElement": [
        { "@type": "ListItem", "position": 1, "name": "Ana Sayfa", "item": "https://example.com/" },
        { "@type": "ListItem", "position": 2, "name": "Kadın Giyim", "item": "https://example.com/kadin-giyim" },
        { "@type": "ListItem", "position": 3, "name": "Elbise" }
      ]
    }
  ]
}
```

İçerik haritasının son öğesinde `item` yazılmayabilir; Google bu durumda sayfanın kendi adresini kullanır.

---

## Türkçe içerik için ayrıntılar

- JSON-LD'yi UTF-8 olarak yayınla; Türkçe karakterleri (ç, ğ, ı, İ, ö, ş, ü) olduğu gibi yaz, `ç` gibi kaçış dizilerine gerek yok.
- `name` ve `description` sayfadaki Türkçe metinle aynı olsun; URL'ler ise sitedeki gerçek adresle aynı olmalı (Türkçe karaktersiz slug kullanıyorsan `kadin-giyim` gibi).
- Türkçe içerikte `inLanguage: "tr-TR"` (veya `"tr"`) yaz; sitenin `hreflang` değerleriyle tutarlı olsun.
- Tarihler ISO 8601 biçiminde ve Türkiye saatiyle: `2027-03-12T10:00:00+03:00`. Sayfada "12 Mart 2027" yazar, işaretlemede bu biçim kullanılır.
- Ondalık ayırıcı işaretlemede her zaman noktadır (fiyat, puan, koordinat): sayfada "4,8 puan" yazar, işaretlemede `4.8`.

---

## Doğrulama ve test

### Araçlar
- **Google Zengin Sonuç Testi** (Rich Results Test): https://search.google.com/test/rich-results — Google'ın şu an desteklediği görünümleri test eder, her schema.org türünü değil.
- **Schema.org Doğrulayıcı**: https://validator.schema.org/ — sözlük geçerliliği için.
- **Search Console**: desteklenen görünümler için iyileştirme (geliştirme) raporları; kaldırılmış türlerin raporu olmayabilir.

### Sık görülen hatalar

- **Zorunlu alan eksik:** Görünümün Google belgesindeki zorunlu alanlara bak.
- **Geçersiz değer:** Tarih ISO 8601 değil, URL tam değil, sabit değerler (`InStock` gibi) yanlış yazılmış, fiyatta virgül veya "TL" var.
- **Sayfayla uyumsuzluk:** İşaretlemedeki fiyat, stok veya puan sayfada görünenden farklı.
- **Çift işaretleme:** Tema, e-ticaret altyapısı ve SEO eklentisi aynı ürün için ayrı ayrı `Product` basıyor; biri eski fiyatı, biri yeni fiyatı gösteriyor. Sayfa kaynağında `application/ld+json` aratıp kaç blok olduğunu say.
- **Geçersiz JSON:** Sonda kalan virgül, kaçışsız çift tırnak (ürün adında `"` geçiyorsa), yorum satırı. JSON'da yorum satırı yazılamaz.

---

## Uygulama

### Statik siteler
- JSON-LD'yi doğrudan HTML şablonuna ekle; tekrar eden işaretleme için ortak parça (include/partial) kullan.

### Dinamik siteler (React, Next.js)
- İşaretlemeyi üreten bir bileşen yaz, sunucu tarafında oluştur, veriyi JSON olarak serileştir.
- JSON-LD ham HTML olarak eklenirken ürün adında `</script>` gibi bir metin etiketi erken kapatabilir ve araya kod sokulmasına (HTML enjeksiyonu) yol açar; `</script>` JSON-LD içinde ham hâliyle bulunmamalı. Serileştirilmiş JSON'daki her `<` karakterini `\u003c` dizisiyle değiştir; JSON ayrıştırıcısı onu yine `<` olarak okur (örnek: [references/json-ld-ornekleri.md](references/json-ld-ornekleri.md)).

### Hazır altyapılar ve WordPress
- ikas, Ticimax, IdeaSoft, T-Soft, Shopify gibi altyapılar ve temalar ürün sayfasına kendi işaretlemesini ekleyebilir. Yeni işaretleme eklemeden önce sayfanın mevcut çıktısını zengin sonuç testinde incele; eksik alanları altyapının ayarlarından veya tema dosyasından tamamla, ikinci bir `Product` bloğu ekleme. Ayrıntılar altyapıya ve sürüme göre değişir; altyapının güncel yardım belgesine bak.
- WordPress/WooCommerce'te Yoast, Rank Math veya Schema Pro gibi eklentiler; tema düzenlemeleri; özel alanlardan yapısal veri üretimi.
- Trendyol, Hepsiburada gibi pazaryerlerinde ürün sayfasının işaretlemesini pazaryeri kurar; senin denetimin ürün kartındaki bilgilerin doğruluğuyla sınırlıdır. Pazaryeri ürün kartı için `pazarlama:pazaryeri-listeleme`.

---

## Çıktı biçimi

### İşaretleme
Her öneride tam, kopyalanıp yapıştırılabilir ve geçerli bir JSON-LD bloğu ver; yorum satırı veya `...` kullanma. Örnek kalıp:

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Ürün adı (sayfadaki başlıkla aynı)",
  "image": "https://example.com/gorsel.jpg",
  "offers": {
    "@type": "Offer",
    "url": "https://example.com/urun",
    "price": 1299.90,
    "priceCurrency": "TRY",
    "availability": "https://schema.org/InStock"
  }
}
```

### Test kontrol listesi
- [ ] İstenen Google görünümü hâlâ destekleniyor ya da işaretlemeyi kullanacak başka bir tüketici belli
- [ ] Schema.org Doğrulayıcı'dan geçiyor; desteklenen Google görünümleri Zengin Sonuç Testi'nden de geçiyor
- [ ] Zorunlu alan hataları giderildi, önerilen alan uyarıları gözden geçirildi
- [ ] İşaretleme sayfada görünen içerikle aynı (fiyat, stok, puan, adres)
- [ ] Fiyat nokta ondalıklı, sembolsüz; `priceCurrency` `TRY`; tutar KDV dâhil
- [ ] Sayfada aynı tür için ikinci bir işaretleme bloğu yok

---

## Bu işe özel sorular

1. Bu ne tür bir sayfa?
2. Hangi zengin sonucu hedefliyorsun?
3. İşaretlemeyi dolduracak hangi veriler sayfada gerçekten var (fiyat, stok, barkod, puan, adres)?
4. Sayfada zaten işaretleme var mı? Tema, altyapı veya eklenti ekliyor olabilir mi?
5. Hangi altyapıyı veya teknolojiyi kullanıyorsun (ikas, Ticimax, IdeaSoft, T-Soft, Shopify, WooCommerce, Next.js)?
6. Merchant Center hesabın ve ürün feed'in var mı?
7. Kargo ve iade politikan tüm ürünlerde aynı mı?

---

## İlgili skill'ler

- **`pazarlama:seo-denetimi`**: Yapısal veri incelemesi dâhil genel SEO denetimi
- **`pazarlama:yapay-zeka-seo`**: Yapay zekâ aramalarında görünürlük; yapısal veri içeriğin makinece anlaşılmasına yardım eder
- **`pazarlama:programatik-seo`**: Şablonla çok sayıda sayfaya işaretleme üretmek
- **`pazarlama:site-mimarisi`**: İçerik haritası ve gezinme yapısını planlamak
- **`pazarlama:fiyatlandirma`**: Fiyat sayfası ve paketler; işaretlenecek fiyatların kendisi
- **`pazarlama:uygulama-magazasi`**: App Store ve Google Play mağaza sayfası
- **`pazarlama:donusum-optimizasyonu`**: Ürün ve ödeme sayfasının dönüşümü
- **`pazarlama:pazarlama-mevzuati`**: KDV dâhil fiyat, indirim öncesi fiyat, cayma hakkı ve tüketici yorumu kuralları
- **`pazarlama:pazaryeri-listeleme`**: Pazaryeri ürün kartları

## Uyarlama notları

Evrensel bölümler (ilk değerlendirme, temel ilkeler, Google desteği kontrolü, sık türler, `@graph`, doğrulama, uygulama, çıktı biçimi, sorular) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu; Google zengin sonuç bilgileri resmi belgelere göre yeniden doğrulandı (SSS ve HowTo kaldırılması korundu, 2025-2026'da kaldırılan diğer türler, satıcı listeleme / ürün snippet'i ayrımı, yorum, yerel işletme, kurum, içerik haritası ve yazılım uygulaması şartları eklendi); dolar fiyatı örnekleri TRY ve Türkçe fiyat biçimiyle değiştirildi, KDV dâhil fiyat, üstü çizili fiyat, taksit ve havale/EFT notları mevzuat bağlantısıyla eklendi; ABD adresi ve telefonu Türkiye adres biçimi (il, ilçe, posta kodu) ve `+90` ile değiştirildi; kargo ve iade politikası (ücretsiz kargo eşiği), yorum kuralları, Türkçe içerik ayrıntıları ve Türk e-ticaret altyapıları notu eklendi; örnekler `references/json-ld-ornekleri.md`'de Türkiye'ye uyarlanıp geçerli JSON olarak yeniden yazıldı; `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — schema v2.0.5 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
