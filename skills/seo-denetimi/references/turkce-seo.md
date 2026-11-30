# Türkçe Siteler İçin SEO Kontrolleri

SKILL.md'deki "Türkçe sitelere özel kontroller" bölümünün ayrıntısı. Google'a dair her iddia resmi belgeye dayanır, adresi satır içindedir. Resmi belgesi olmayan gözlemler "gözlem" veya "öneri" diye işaretlenmiştir; denetimde kendi verinle doğrula.

---

## 1. URL ve slug

### Google ne diyor

[URL yapısı belgesine](https://developers.google.com/search/docs/crawling-indexing/url-structure) (İngilizce) göre:
- URL'de hedef kitlenin dilindeki kelimeleri "ve uygunsa harf çevirisi yapılmış kelimeleri" kullan.
- ASCII aralığı dışındaki karakterler yüzde kodlamasıyla (percent-encoding) yazılmalı.
- Kelimeleri tireyle (`-`) ayır, alt çizgi (`_`) kullanma.
- Google URL'leri büyük-küçük harfe duyarlı işler: `/Canta` ile `/canta` iki ayrı URL'dir. Sunucu ikisini aynı sayıyorsa hepsini tek harf biçimine (küçük harf) çevir.
- Gereksiz parametreleri at.

### Harf çevirisi tablosu

| Türkçe | Slug'da | Örnek |
|---|---|---|
| ı, İ | i | `kadin-ayakkabi` |
| ğ, Ğ | g | `dogal-sabun` |
| ş, Ş | s | `sisme-bot` |
| ç, Ç | c | `cocuk-cantasi` |
| ö, Ö | o | `ogrenci-indirimi` |
| ü, Ü | u | `urun-karsilastirma` |
| â, î, û (şapkalı) | a, i, u | `hala-gecerli` |
| Boşluk, `&`, `/`, `+` | `-` (art arda tireler teke iner) | `ev-ve-yasam` |
| Kesme işareti (`'`) | Atılır | `istanbulda-kargo` |

Slug üretiminde sıra önemlidir: önce Türkçe harfleri çevir, sonra küçük harfe dönüştür. Tersi yapılırsa İ/ı hataları çıkar (bkz. 3. bölüm).

### Hangi yöntem?

| | Harf çevirisi (`/kadin-canta`) | Türkçe karakterli (`/kadın-çanta`) |
|---|---|---|
| Google'ın belgesi | "Uygunsa harf çevirisi" diyerek kabul ediyor | Yüzde kodlanmış biçimiyle kabul ediyor |
| Paylaşım | Her yerde aynı görünür | Bazı uygulamalarda ve e-postalarda `/kad%C4%B1n-%C3%A7anta` diye uzun görünür |
| Araçlar | Altyapılar, analitik, reklam ve tarama araçları sorunsuz işler | Bazı araçlar kodlanmış ve kodlanmamış biçimi iki ayrı URL sayabilir |
| Yineleme riski | Düşük | Aynı harf farklı Unicode biçimlerinde (hazır `ü` ya da `u` + birleşen iki nokta) yazılabilir; görünüşte aynı iki URL oluşur |
| Anlam | Bazı kelimelerde belirsizlik ("aci/acı", "kus/kuş", "cin/Çin") | Anlam korunur |

**Öneri:** Yeni sitelerde harf çevirisi Türkiye'de en yaygın ve en az sorun çıkaran yoldur. Türkçe karakterli URL kullanan bir site çalışıyorsa yalnız bu nedenle URL değiştirme; önce yinelenen URL olup olmadığını (Search Console'da "Yinelenen, Google kullanıcıdan farklı bir standart sayfa seçti" durumu, tarayıcı aracındaki yinelenen başlıklar) kontrol et. Değişiklik gerekiyorsa her eski URL'den yeni URL'ye 301, iç bağlantı, canonical ve site haritası güncellemesi aynı anda yapılır.

Harf çevirisi bir kelimeyi yanlış veya uygunsuz bir anlama dönüştürüyorsa slug'da eş anlamlı bir kelime seç; kategori adını değiştirme, yalnız slug'ı.

### Denetimde kontrol et

- [ ] Sitede tek yöntem kullanılıyor (aynı sitede `/kadin-canta` ve `/kadın-çanta` birlikte yok)
- [ ] URL'ler küçük harf; büyük harfli sürüm küçük harfe 301 veriyor veya canonical gösteriyor
- [ ] Ürün ve kategori adı değişince slug kendiliğinden değişmiyor (değişiyorsa eski URL'ye otomatik 301 kuruluyor mu?)
- [ ] Görsel dosya adları da aynı kuralla: `kirmizi-deri-canta.webp`
- [ ] UTM ve kampanya parametreleri canonical'a girmiyor

---

## 2. Karaktersiz ve farklı yazılan aramalar

Türkiye'de kullanıcılar mobil klavye alışkanlığıyla sık sık Türkçe karaktersiz yazar: "kadin canta", "cocuk bezi", "ogrenci indirimi", "kargo takip numarasi". Ayrıca yazım farkları yaygındır: "tişört / tshirt / t-shirt", "iPhone 15 kılıf / iphone15 kilif", "3x2,5 / 3x2.5", "telefon kılıfı / telefon kilifi".

**Gözlem (resmi belge yok):** Google bu tür yazımları çoğu durumda Türkçe karakterli biçimle eşleştirir gibi davranır; ama eşleşmenin her sorguda aynı olacağını garanti eden bir belge yoktur. Bu yüzden:

- **Sayfada doğru Türkçe yaz.** Karaktersiz biçimi title'a, başlığa, alt metne veya sayfa altına "yakalamak için" ekleme; bu hem okuru rahatsız eder hem anahtar kelime doldurma sayılabilir ([spam politikaları](https://developers.google.com/search/docs/essentials/spam-policies), İngilizce).
- **Search Console'da iki yazımı ayrı izle.** Performans raporunda sorgu filtresiyle "çanta" ve "canta" içeren sorguları ayrı ayrı aç; iki yazımda farklı sayfalar çıkıyorsa o sorgu için sayfa eşlemesi ve iç bağlantılar karışıktır.
- **Yaygın farklı yazımı içerikte doğal geçir.** "T-shirt" ve "tişört" gibi iki yerleşik kullanım varsa sayfada ikisi de doğal biçimde geçebilir (ör. "Tişört (t-shirt) modelleri"). Karaktersiz yazım ise bir yazım biçimi değil, hatadır; içeriğe girmez.
- **Site içi arama** karaktersiz yazımı, İ/ı farkını, büyük-küçük harfi, boşluk ve tire farkını aynı saymalı. Site içi arama kayıtları (sonuç vermeyen aramalar) hem SEO hem ürün eksikleri için iyi bir kaynaktır.

---

## 3. Noktalı ve noktasız i (İ/ı) tuzağı

Türkçede büyük-küçük harf dönüşümü İngilizceden farklıdır:

| Küçük | Büyük |
|---|---|
| i | İ |
| ı | I |

Yazılımların çoğu dil ayarı verilmezse İngilizce kuralı uygular. Sonuçları:

- **URL'de:** "İSTANBUL" dil ayarsız küçük harfe çevrilince bazı dillerde `i̇stanbul` (i + birleşen nokta, U+0307) olur. Gözle `istanbul` gibi görünür ama farklı bir URL'dir. Tersine, sunucu Türkçe dil ayarıyla çalışıyorsa İngilizce kelimeler bozulur: "TITLE" → `tıtle`, "IPHONE" → `ıphone`.
- **Title ve başlıkta:** Tamamen büyük harfli title veya CSS ile büyütülen başlıklar ("text-transform: uppercase") Türkçe dil ayarı yoksa "INDIRIM", "KIŞ İNDIRIMI" gibi yanlış görünür. CSS belirtimi büyük-küçük harf dönüşümünün sayfanın diline göre yapılmasını öngörür; `lang="tr"` doğru tanımlıysa güncel tarayıcılar CSS büyütmesinde Türkçe kuralı uygular (kendi sitende test et). Bu da `lang` özelliğinin doğru olması için bir nedendir.
- **Eşleştirmede:** Büyük-küçük harf duyarsız yönlendirme kuralları, canonical karşılaştırmaları, site içi arama ve tekrar eden URL temizliği "İ/i/I/ı" dörtlüsünü yanlış eşleyebilir.

**Geliştiriciye iletilecek kontrol:**
- [ ] Slug üretimi: önce harf çevirisi (İ→i, ı→i), sonra küçük harf
- [ ] Görünen metinde dil ayarlı dönüşüm (ör. JavaScript'te `toLocaleUpperCase('tr-TR')`)
- [ ] Teknik anahtarlarda (URL, kod, parametre) dil ayarından bağımsız dönüşüm, Türkçe dil ayarlı sunucuda bile
- [ ] Test verisi: "İstanbul", "IŞIK", "ılık", "iPhone", "TITLE" ile slug, arama ve yönlendirme denemesi

---

## 4. Dil etiketi ve hreflang

- **`<html lang="tr">`:** Ekran okuyucular, heceleme, otomatik çeviri önerisi ve CSS büyük harf dönüşümü için doğru değer. Google sayfanın dilini `lang` özelliğinden veya hreflang'den değil içerikten belirler ([yerelleştirilmiş sürümler](https://developers.google.com/search/docs/specialty/international/localized-versions), İngilizce). Yine de temadan kalan `lang="en"` düzeltilmeli.
- **Yalnız Türkçe site:** hreflang gerekmez.
- **Türkçe + başka diller:** her dil sürümü kendini ve diğerlerini listeler. Türkçe sürüm için:
  - Yalnız bir Türkçe sürüm varsa `hreflang="tr"` yeterli ve en kapsayıcı seçimdir (Türkiye, Kıbrıs, Almanya'daki Türkçe konuşanlar dâhil herkes).
  - Ülkeye göre farklı Türkçe sürümler varsa (ör. Türkiye'ye TL fiyatlı, Almanya'ya avro fiyatlı) `tr-TR` ve `tr-DE` kullan; eşleşmeyen Türkçe konuşanlar için birini ayrıca `tr` olarak da işaretlemek iyi bir yedektir.
  - Bölge kodu tek başına kullanılamaz (`hreflang="TR"` Türkçe dil kodu olarak okunur, Türkiye ülkesi olarak değil). Değerler büyük-küçük harfe duyarsızdır; ayraç tire olmalı (`tr-TR`, `tr_TR` değil).
- Ayrıntı ve kaynaklar: [uluslararasi-seo.md](uluslararasi-seo.md).

---

## 5. Google Türkiye ve Yandex

- **Sıralamayı Türkiye'den kontrol et.** Sonuçlar konuma göre değişir. Sıralama takip aracında konum Türkiye (yerel işletmede il veya ilçe), dil Türkçe seçilmeli. Ofisten yapılan tek bir arama kanıt değildir.
- **Search Console'da ülke filtresi:** Performans raporunda ülke = Türkiye filtresiyle Türkiye trafiğini ayır; yurt dışına satış yapan sitelerde diğer ülkeleri ayrıca incele.
- **Google'ın dışındaki yüzeyler:** Görsel arama, Google Alışveriş, Haritalar ve yapay zekâ özellikleri ayrı yüzeylerdir. Alışveriş için ürün verisi ve Merchant Center (`pazarlama:yapisal-veri`), yapay zekâ özellikleri için `pazarlama:yapay-zeka-seo` (henüz yayımlanmadıysa orijinal paketteki `ai-seo`).
- **Yandex:** Türkiye'deki payı küçüktür ama bölgeye ve kitleye göre değişebilir; kendi Search Console ve analitik verine bak. Analitikte Yandex'ten anlamlı trafik geliyorsa:
  - Siteyi Yandex Webmaster'a ekle, site haritasını gönder.
  - Çok dilli sitede Yandex hreflang'i HTML'de okur; kendi belgesine göre dil sürümleri için site haritası yöntemini artık kullanmıyor ([Yandex: yerel sayfalar](https://yandex.com/support/webmaster/yandex-indexing/locale-pages.html), İngilizce). Hreflang yalnız site haritasındaysa Yandex için HTML'e de ekle.
  - Yandex Haritalar'daki işletme kaydı yerel işletmeler için ayrıca kontrol edilebilir ([yerel-seo.md](yerel-seo.md)).

---

## 6. KVKK çerez bandı ve Core Web Vitals

Türkiye'de sitelerin çoğu ilk açılışta çerez bandı gösterir. Bant hıza ve görsel kararlılığa doğrudan dokunur.

**web.dev'in [çerez bildirimi iyi uygulamaları](https://web.dev/articles/cookie-notice-best-practices) (İngilizce) rehberine göre:**
- Çerez bildirimleri sık görülen bir düzen kayması (CLS) kaynağıdır; asıl sorun, sayfa çizildikten sonra üstten eklenip içeriği aşağı iten bantlardır. Kayan giriş animasyonları ve geç yüklenen yazı tipleri de kayma yaratabilir.
- Bildirimler genellikle LCP öğesi değildir, ama mobilde ekranın büyük kısmını kaplayan, uzun metinli bir bant LCP öğesi olabilir.
- Eş zamanlı (senkron) yüklenen betikler LCP'yi geciktirir; betik `async` yüklenmeli, etiket yöneticisi üzerinden değil doğrudan HTML'den çağrılmalı.
- Alt kısımda sabit bant veya katman (modal) içerik kaydırmaz; değilse bant için yer önceden ayrılmalı.
- Çerez yönetim platformunun "Kabul et" tıklamasından sonra tarayıcıya hemen boyama fırsatı vermesi INP'ye yardım eder.
- Bandın kaynağına `preconnect` / `dns-prefetch` eklemek bağlantı süresini kısaltır.

**Denetimde:**
- [ ] PageSpeed Insights'ta ve Chrome Geliştirici Araçları'nın Performans panelinde bant düzen kayması veya LCP öğesi olarak görünüyor mu?
- [ ] Bant mobilde ekranın ne kadarını kaplıyor; metni kısaltılabilir mi (aydınlatma metni bağlantıyla verilebilir)?
- [ ] Bant betiği `async` mi, kaç ayrı alan adından kaynak çekiyor?
- [ ] Bant ile pazarlama pop-up'ı aynı anda açılıyor mu? (`pazarlama:acilir-pencereler`)

**Yasal sınır:** Hız için yapılan değişiklik onay mantığını bozmamalı. Reklam ve analitik çerezleri onaydan önce çalışmamalı, "Reddet" seçeneği gizlenmemeli veya zorlaştırılmamalı, onay kutuları önceden işaretlenmemeli. Kurallar için `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`. Hukuki tavsiye değildir.

---

## 7. Türk e-ticaret altyapılarında genel kontroller

ikas, Ticimax, IdeaSoft, T-Soft, Shopify, WooCommerce gibi altyapılarda SEO ayarlarının bir kısmı panelden, bir kısmı temadan yönetilir; bazı ayarlar ise hiç değiştirilemez. Belirli bir altyapıda "şu hata hep vardır" gibi doğrulanmamış genelleme yapma. Her sitede şunları kendi gözünle kontrol et ve düzenlenemeyen bir şey çıkarsa altyapının güncel yardım belgesine veya destek ekibine yönlendir:

| Kontrol | Neye bak |
|---|---|
| Filtre ve sıralama URL'leri | `?marka=`, `?siralama=`, `?fiyat=` gibi URL'ler dizine giriyor mu, canonical nereyi gösteriyor? Aranma kanıtı olan birkaç filtre kombinasyonu kendi başlığı ve metniyle dizine açılabilir; gerisi canonical veya `noindex` ile kapatılır ([sayfalama ve filtreler](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading), İngilizce) |
| Ürün URL'sinin tekliği | Aynı ürün hem `/urun-adi` hem `/kategori/urun-adi` adresinde açılıyor mu? Açılıyorsa canonical tek adresi gösteriyor mu, iç bağlantılar hangisine gidiyor? |
| Title ve meta şablonları | Kategori ve ürün title'ları otomatik şablonla mı üretiliyor, "Ürün Adı - Ürün Adı - Mağaza" gibi tekrar var mı, sayfa sayfa düzenlenebiliyor mu? |
| Site haritası | Otomatik site haritası `noindex`, yönlendirilen, 404 veren veya filtre URL'lerini içeriyor mu? |
| Tükenen ve kaldırılan ürün | Tükenen ürün sayfası açık kalıyor mu (stok bilgisi ve benzer ürünlerle)? Silinen ürün 404 mü veriyor, en yakın ürüne veya kategoriye 301 kurulabiliyor mu? |
| Yönlendirme yönetimi | Panelde toplu 301 yüklenebiliyor mu? Taşıma öncesi eski URL listesi alındı mı? |
| robots.txt ve canonical | Panelden düzenlenebiliyor mu, tema canonical'ı doğru üretiyor mu? |
| Eklenen uygulamalar | WhatsApp düğmesi, canlı destek, yorum, pop-up, kampanya sayacı gibi eklentilerin her biri ek JavaScript'tir; Core Web Vitals'ı uygulama uygulama ölçerek değerlendir |
| Pazaryeriyle aynı metin | Ürün açıklaması Trendyol, Hepsiburada gibi pazaryerlerine de aynı gönderiliyorsa kendi sitendeki sayfa yinelenen içerikle yarışır; kendi sitende daha zengin bir açıklama düşün |
| Yapısal veri | Tema Product işaretlemesi ekliyor mu; elle eklenen ikinci bir blokla çakışıyor mu? (`pazarlama:yapisal-veri`) |

Türk altyapılarının listesi: `tools/TURKIYE.md` → "E-ticaret altyapısı".
