# Uluslararası SEO: Kanıtlar ve Kaynaklar

SKILL.md'deki "Uluslararası SEO ve yerelleştirme" bölümünün dayandığı kanıtlar ve kontrol listesi. Konu başına düzenlendi; kaynak adresleri satır içinde. Google'ın kendi belgeleri birincil kaynaktır. Üçüncü taraf çalışmalar ve Google çalışanlarının toplantı sözleri, orijinal paketin aktardığı biçimde ve öyle olduğu belirtilerek verilmiştir.

Türkiye'den yurt dışına satış yapan, Türkçe + İngilizce/Almanca/Arapça sürümü olan veya Türkiye'ye başka bir ülkeden hizmet veren siteler için geçerlidir. Yalnız Türkçe olan bir sitenin hreflang'e ihtiyacı yoktur.

---

## Hreflang

### Yerleştirme yöntemleri

Google üç yöntemi destekler: `<head>` içinde HTML `<link>`, HTTP `Link` başlığı ve XML site haritasında `<xhtml:link>`. Google'a göre üçü eşdeğerdir; birden fazlasını birlikte kullanmak aramada ek fayda sağlamaz, yalnız bakımı zorlaştırır ([yerelleştirilmiş sürümler](https://developers.google.com/search/docs/specialty/international/localized-versions), İngilizce).

Orijinal paketin aktardığına göre Google HTML ve site haritası sinyallerini birleştirir; aynı dil-bölge çifti iki yöntemde farklı URL'leri gösteriyorsa Google tahmin yürütmek yerine o çifti yok sayar ([SEJ haberi](https://www.searchenginejournal.com/google-combines-hreflang-signals-from-html-sitemaps/389219/), İngilizce). Google'ın kendi belgesi bu durumu ayrıca anlatmıyor; pratik sonuç aynı: yöntemler çelişmemeli.

**Öneri:** 10'dan fazla dil/bölge sürümünde site haritası yöntemi sayfa ağırlığı eklemez, istek başına maliyet getirmez. Yandex kullanıcıları önemliyse Yandex'in dil sürümleri için site haritasını artık okumadığını, HTML'deki hreflang'i okuduğunu unutma ([Yandex: yerel sayfalar](https://yandex.com/support/webmaster/yandex-indexing/locale-pages.html), İngilizce).

### Karşılıklılık şartı

Google: "Her dil sürümü kendini ve diğer tüm dil sürümlerini listelemelidir." İki sayfa birbirine bağlantı vermiyorsa etiketler yok sayılır (aynı belge).

Orijinal paketin aktardığı çalışmalara göre kendini göstermeyen hreflang en sık hatadır; geniş örneklemli çalışmalar hreflang kurulumlarının önemli bir kısmında hata bulmuştur ([Semrush: hreflang hataları](https://www.semrush.com/blog/hreflang-errors/), [Search Engine Land çalışması](https://searchengineland.com/study-31-of-international-websites-contain-hreflang-errors-395161), İngilizce).

### x-default

Eşleşmeyen dil veya bölgedeki kullanıcılar için önerilen bir yedektir; geçerli dil etiketleri için zorunlu değildir. Eksikliğini "hreflang geçersiz" diye değil, yedek sayfa yararlıysa bir tasarım önerisi diye raporla.

Google'a göre `x-default`, kullanıcının tarayıcı ayarıyla başka hiçbir dil/bölge eşleşmediğinde kullanılır ve en çok dil seçim sayfalarına uygundur (aynı belge). Dil sürümlerinden biriyle aynı URL'yi gösterebilir. Kullanılıyorsa her sürüm sayfasındaki tam etiket setinde tutarlı yer almalı ([x-default, 2013](https://developers.google.com/search/blog/2013/04/x-default-hreflang-for-international-pages); [x-default nasıl yardımcı olur, 2023](https://developers.google.com/search/blog/2023/05/x-default), İngilizce).

### Dil ve bölge kodları

Dil: ISO 639-1 (iki harf). Bölge: ISO 3166-1 Alpha 2 (iki harf). Google yalnız bu listelerdeki kodları destekler; değerler büyük-küçük harfe duyarsızdır; bölge kodu tek başına kullanılamaz (aynı belge).

| Doğru | Yanlış | Neden |
|---|---|---|
| `tr`, `tr-TR` | `tr_TR`, `tu`, `tur` | Ayraç tire; dil kodu iki harfli ISO 639-1 |
| `en-GB` | `en-UK` | Birleşik Krallık'ın ISO kodu `GB` |
| `de-DE`, `de-AT` | `DE` (bölge niyetiyle) | Tek başına iki harf dil kodu sayılır (`de` = Almanca) |
| `ar` | `ar-ME` | `ME` Karadağ'dır; "Orta Doğu" diye bir ülke kodu yok |

Türkçe için seçim:
- Tek Türkçe sürüm: `tr` (tüm Türkçe konuşanlar).
- Ülkeye göre ayrışan Türkçe sürümler (fiyat, kargo, para birimi farklı): `tr-TR`, `tr-DE`, `tr-CY` gibi; bunlardan birini ayrıca `tr` olarak işaretlemek eşleşmeyen Türkçe konuşanlar için yedek olur.

### Büyük ölçekte hreflang (20+ sürüm)

Orijinal paketin aktardığına göre 20 sürümde `<head>` içindeki hreflang sayfa başına kabaca 1,5 KB ekler; site haritası yöntemi çalışma anında hiçbir yük getirmez. `<xhtml:link>` alt öğeleri site haritasının 50.000 URL sınırına sayılmaz, yalnız `<loc>` öğeleri sayılır ([SERoundtable](https://www.seroundtable.com/google-child-elements-dont-count-towards-sitemap-url-limit-34377.html), İngilizce).

Orijinal pakete göre bir Google çalışanı hreflang'i her sayfaya değil, yanlış dilde trafik alan sayfalara odaklamayı önermiştir ([SERoundtable](https://www.seroundtable.com/using-hreflang-34127.html), İngilizce).

### Google, Bing ve Yandex

- **Google:** hreflang'i kullanır; sayfanın dilini ise `lang` özelliğinden veya hreflang'den değil içerikten belirler ([yerelleştirilmiş sürümler](https://developers.google.com/search/docs/specialty/international/localized-versions), İngilizce).
- **Bing:** Orijinal paketin aktardığı üçüncü taraf kaynaklara göre Bing hreflang'i zayıf sinyal sayar; `content-language` meta etiketine, HTML `lang` özelliğine, ülke alan adına ve sunucu konumuna dayanır ([Yoast: hreflang rehberi](https://yoast.com/hreflang-ultimate-guide/), İngilizce). Bu, Bing'in kendi belgesinden doğrulanmadı.
- **Yandex:** hreflang'i HTML'de okur; Türkiye için örneğinde `tr-tr` kullanır; dil sürümleri için site haritasını artık kullanmaz ([Yandex: yerel sayfalar](https://yandex.com/support/webmaster/yandex-indexing/locale-pages.html), İngilizce).

**Pratik kurulum:** hreflang (Google ve Yandex) + `<html lang="...">` + gerekiyorsa `<meta http-equiv="content-language">` (Bing için).

---

## Canonical ve çok dillilik

### Canonical'ı içerik ve dile göre seç

Ayrı dil sürümleri (gerçekten çevrilmiş içerik dâhil) kendi canonical'ını taşır. Farklı dillerdeki çevirileri yalnız aynı ürünü anlattıkları için tek URL'de birleştirme.

**Aynı dilde** benzer veya aynı bölgesel sayfalar için Google tercih edilen bir sürüm seçmeyi ve tutarlı hreflang kullanmayı önerir ([çok bölgeli siteler](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites); [yinelenen URL'leri birleştirme](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls), İngilizce). Örneğin `example.com.tr/` ve `example.com/tr/` adreslerindeki aynı Türkçe içerik tek bir tercih edilen canonical paylaşabilir.

### Canonical ve hreflang sinyallerini hizala

- Canonical hedefleri ve hreflang kümeleri aynı stratejiye uymalı. Hreflang yerel alternatifleri tanımlar; her URL'nin ayrı dizine eklenmesini zorlamaz. Canonical bir sinyaldir, dizine ekleme garantisi değildir.
- Tercih edilen canonical hreflang kümesinin içindeki bir URL olmalı. Orijinal pakete göre Google, başka bir URL'ye canonical'lanmış sayfadaki hreflang'i yok sayar.
- Protokol ve alan adı biçimi (https, www'li/www'siz) canonical, hreflang ve site haritasında aynı olmalı.

### Neredeyse aynı bölgesel sürümler

Orijinal paketin aktardığına göre bir Google çalışanı, içerik tamamen aynıysa ve fark anlaşılamıyorsa Google'ın hreflang olsa bile tek sürümü gösterebileceğini söylemiştir ([International Web Mastery](https://internationalwebmastery.com/blog/how-google-handles-canonicalization-of-same-language-duplicate-near-duplicate-pages/), İngilizce). Kendini gösteren canonical'ların veya kozmetik farkların her bölgesel URL'yi dizinde tutacağını vaat etme.

### Dillere göre sayfalama

Google: Sayfalanmış dizide ilk sayfayı canonical olarak kullanma, her sayfaya kendi canonical'ını ver. `rel="next/prev"` Google tarafından artık kullanılmıyor ([sayfalama](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading), İngilizce). Her dildeki her sayfa kendi canonical'ını taşır.

### Sık hatalar

- Tüm diller İngilizce (veya Türkçe) sürüme canonical'lanmış: diğer sürümler dizinden düşer
- Canonical URL hreflang kümesinde yok
- Canonical ile hreflang arasında protokol farkı
- Altyapının derin sayfalarda canonical'ı ana sayfaya ayarlaması

---

## Uluslararası site haritaları

### Yapı

Her `<url>` girdisi kendisi dâhil tüm sürümler için `<xhtml:link>` içerir; `<urlset>` üzerinde `xmlns:xhtml="http://www.w3.org/1999/xhtml"` ad alanı gerekir ([yerelleştirilmiş sürümler](https://developers.google.com/search/docs/specialty/international/localized-versions), İngilizce).

```xml
<url>
  <loc>https://www.example.com/tr/kadin-canta</loc>
  <xhtml:link rel="alternate" hreflang="tr" href="https://www.example.com/tr/kadin-canta"/>
  <xhtml:link rel="alternate" hreflang="en" href="https://www.example.com/en/womens-bags"/>
  <xhtml:link rel="alternate" hreflang="x-default" href="https://www.example.com/en/womens-bags"/>
</url>
```

**Öneri:** Site haritalarını dile göre değil içerik türüne göre böl (ürün, kategori, blog). Dile göre bölünce her dil site haritası diğer hepsine başvurmak zorunda kalır ve bakım zorlaşır.

### Boyut sınırları

Tek site haritası en fazla 50.000 URL veya sıkıştırılmamış 50 MB; dosya UTF-8 kodlanmalı ve mutlak URL içermeli ([site haritası oluşturma](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap), İngilizce). Her girdide çok sayıda hreflang alternatifi olunca 50 MB sınırı URL sınırından önce dolar. Orijinal paket tam hreflang'li site haritası başına 2.000-5.000 URL planlamayı öneriyor.

### Gönderme

Site haritası dizinini Search Console'un Site Haritaları raporundan gönder ve robots.txt'ye `Sitemap:` satırıyla yaz (aynı belge). Alt site haritalarını ayrı ayrı göndermek site haritası başına rapor almayı sağlar.

### Next.js notu

Next.js `alternates.languages`, `<loc>` URL'sinin kendi dili için kendini gösteren `<xhtml:link>`'i kendiliğinden eklemez; mevcut dili `languages` nesnesine açıkça yaz ([Next.js: sitemap.xml](https://nextjs.org/docs/app/api-reference/file-conventions/metadata/sitemap), İngilizce).

---

## URL yapısı

### Yöntemlerin karşılaştırması

Google'ın listesi: ülke kodlu alan adı (`.com.tr`, `.de`; net hedefleme ama daha pahalı), genel alan adında alt alan adı veya alt klasör, URL parametresi (`?lang=en`; "önerilmez") ([çok bölgeli siteler](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites), İngilizce). Orijinal paketin aktardığına göre bir Google çalışanı alt alan adı ile alt klasörü Google açısından "temelde eşdeğer" saymıştır.

**Öneri:** Alt klasör (`/tr/`, `/en/`) yönetimi en kolay yapıdır.

### Varsayılan dil

Orijinal paketin aktardığına göre Google kök adresi (`/`) `x-default` olarak işaretlemeyi ve her dili kendi önekine koymayı öneriyor; aksi hâlde `/` diğerlerinden ayrı bir sayfa gibi görünebilir ([x-default, 2023](https://developers.google.com/search/blog/2023/05/x-default); [doğru ana sayfayı oluşturmak, 2014](https://developers.google.com/search/blog/2014/05/creating-right-homepage-for-your), İngilizce).

### İçerik pazarlığı ve IP yönlendirmesi

Google IP analizine göre içerik uyarlamamayı, kullanıcıyı tahmin edilen dile göre otomatik yönlendirmemeyi ve sürümler arasında seçim bağlantıları sunmayı öneriyor ([çok bölgeli siteler](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites), İngilizce). Googlebot'un varsayılan IP adresleri ABD'de görünür, ABD dışından da tarama yapar ve `Accept-Language` başlığı göndermez; Google ayrı URL'ler + hreflang önerir ([yerel ayara uyarlanan sayfalar](https://developers.google.com/search/docs/specialty/international/locale-adaptive-pages), İngilizce).

Türkiye'deki ziyaretçiyi IP'ye göre `/tr/`'ye, diğerlerini `/en/`'ye zorla yönlendiren site, Googlebot'a Türkçe sürümü hiç göstermeyebilir.

### Sondaki eğik çizgi ve harf tutarlılığı

Google URL'leri büyük-küçük harfe duyarlı işler ([URL yapısı](https://developers.google.com/search/docs/crawling-indexing/url-structure), İngilizce); sondaki eğik çizgi de URL'yi değiştirir. Tüm dil yollarında, iç bağlantılarda, canonical'larda, hreflang'de ve site haritalarında tek biçim seç; standart olmayan biçimden standarda 301 ver. Orijinal paketin aktardığına göre bir Google çalışanı 2025'te tutarlılığı "en büyük teknik SEO etkeni" diye nitelemiştir ([SERoundtable](https://www.seroundtable.com/google-consistency-seo-40427.html), İngilizce).

### Search Console'da ülke hedefleme

Search Console'daki Uluslararası Hedefleme raporu kullanımdan kaldırıldı ([Google Yardım](https://support.google.com/webmasters/answer/12474899?hl=tr)). Hedefleme hreflang, içerik dili ve bağlantılar gibi sinyallere dayanır. Dil başına rapor için alt klasör mülkleri eklenebilir.

### Çatıların dil modları

next-intl'de `localePrefix: 'always'` veya karşılığını kullan; dili URL'den gizleme. Google'ın her dil için ayrı URL'ye ihtiyacı var; `'never'` modu alternatif bağlantıları tamamen kapatır ([next-intl: yönlendirme ayarı](https://next-intl.dev/docs/routing/configuration), İngilizce).

---

## Dillere göre içerik kalitesi

### Otomatik çevrilmiş içerik

Google'ın spam politikalarına göre ölçekli içerik kötüye kullanımı, değer katmadan çok sayıda sayfa üretmektir ve örnekleri arasında eş anlamlı kelimeyle değiştirme ve **çeviri** gibi otomatik dönüştürmeler sayılır ([spam politikaları](https://developers.google.com/search/docs/essentials/spam-policies), İngilizce). Yani çeviri yöntemi tek başına sorun değildir; belirleyici olan sayfanın kullanıcıya değer katıp katmadığıdır. Orijinal paket, Google'ın 2025'te otomatik çeviriye karşı eski uyarısını kaldırdığını aktarıyor ([Glenn Gabe](https://www.gsqi.com/marketing-blog/auto-translating-content-google-scaled-content-abuse/), İngilizce).

**Türkçe için:** Makine çevirisi Türkçede ek yapısı, sen/siz tutarlılığı ve terimlerde sık hata yapar. Çevrilmiş Türkçe sayfaları bir Türkçe editörden geçir (`pazarlama:metin-duzeltme`).

### Zayıf dil sayfaları

Google: "Bir sayfanın yerelleştirilmiş sürümleri yalnız ana içerik çevrilmeden kalırsa yinelenen sayılır" ([yerelleştirilmiş sürümler](https://developers.google.com/search/docs/specialty/international/localized-versions), İngilizce). Yalnız kalıp metni çevrilmiş sayfalar yinelenen olarak kümelenir.

İstenmeyen dil sayfalarını gizlemek için farklı dildeki başka bir sürüme canonical'lama. **Öneri:** Gerçekten yararlı hâle getiremeyeceğin dil sayfasını hiç açma.

### Site geneli kalite etkisi

Google Mart 2024'te yararlı içerik sinyallerinin çekirdek sıralama sistemlerine dâhil edildiğini ve bunun için artık tek bir sinyal veya sistem olmadığını duyurdu ([Mart 2024 çekirdek güncellemesi ve spam politikaları](https://developers.google.com/search/blog/2024/03/core-update-spam-policies), İngilizce). Orijinal paket, düşük kaliteli çeviri sayfalarının bütün sitenin performansını aşağı çekebileceğini savunuyor; bu, yararlı olmayan dil sayfası açmamanın en güçlü gerekçesidir.

### Kısmi çeviri

Google, sayfaların yalnız kalıp metnini çevirip içeriğin büyük kısmını tek dilde bırakmanın kötü kullanıcı deneyimi yaratabileceğini söylüyor ve yan yana çevirilerden kaçınmayı öneriyor ([çok bölgeli siteler](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites), İngilizce). Bir dil sürümü açıyorsan sayfadaki her şeyi çevir: title, meta description, başlıklar, gövde, görsel alt metinleri, düğmeler. Title'ın dili sayfanın diliyle aynı olmalı; değilse Google başka bir metni title olarak seçebilir ([title bağlantıları](https://developers.google.com/search/docs/appearance/title-link), İngilizce).

### Tarama bütçesi

Google'ın tarama bütçesi rehberi kabaca 1 milyon+ sayfalı veya günlük değişen 10.000+ sayfalı siteler içindir ([tarama bütçesi](https://developers.google.com/search/docs/crawling-indexing/large-site-managing-crawl-budget), İngilizce). Rehber, yönetimi için `noindex` kullanmamayı (Google yine de ister), yinelenenleri birleştirmeyi veya önemsiz URL'leri robots.txt ile engellemeyi öneriyor. Kırık hreflang bağlantıları (404, yönlendirme) taramayı boşa harcar ve kümeyi bozar.

### Yerel sinyaller

Google'ın saydığı hedefleme sinyalleri: sayfalardaki yerel adres ve telefon numaraları, yerel dil ve para birimi, yerel sitelerden bağlantılar, İşletme Profili sinyalleri ([çok bölgeli siteler](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites), İngilizce). Türkiye sürümünde TL fiyat, `+90` telefon, Türkiye adresi; yurt dışı sürümlerde o ülkenin para birimi ve iletişim bilgisi.

---

## Kontrol listesi

- [ ] Her sayfa kendini hreflang kümesinde listeliyor
- [ ] Karşılıklılık var; dönüş bağlantısı eksik çift yok
- [ ] Kodlar geçerli (`tr`, `tr-TR`; `tr_TR` veya `en-UK` yok)
- [ ] `x-default` gerekiyorsa tutarlı; yoksa öneri olarak raporlandı
- [ ] Hedef URL'ler 200, dizine eklenebilir, kendi canonical'ları
- [ ] Aynı dil-bölge kodu farklı URL'leri göstermiyor; HTML ve site haritası çelişmiyor
- [ ] Hiçbir dil başka bir dile canonical'lanmamış
- [ ] IP veya tarayıcı diline göre zorunlu yönlendirme yok; dil seçici bağlantıları var
- [ ] Ana içerik her dilde tam çevrilmiş; title ve meta description dâhil
- [ ] Para birimi, telefon ve adres sürümün ülkesine uygun
