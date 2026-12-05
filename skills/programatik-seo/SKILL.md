---
name: programatik-seo
description: "Programatik SEO: şablon ve veriyle çok sayıda SEO sayfası üretmek ya da bir sayfa setinin sıralama alıp almayacağını, ince (thin) içerik sayılıp sayılmayacağını değerlendirmek; il/ilçe sayfaları, 'X için Y' (sektöre veya kitleye özel) sayfalar, entegrasyon, karşılaştırma, dizin, şablon, sözlük ve dönüştürücü sayfaları. Türkiye'ye göre: 81 il ve ilçe sayfalarında kapı sayfası riski, şablon başlıklarda Türkçe ekler ve kesme işareti ('İstanbul'da', 'İzmir'de', 'Muş'ta'), Türkçe slug, ince ve yinelenen içerik, Google'ın ölçekli içerik kötüye kullanımı politikası. 'Her il için sayfa açalım', 'ilçe sayfaları üret', 'şehir şehir landing page', 'her sektör için ayrı sayfa', 'entegrasyon sayfaları', 'yüzlerce sayfayı otomatik üret', 'bu sayfalar ince içerik sayılır mı', 'programmatic SEO', 'pSEO' gibi isteklerde tetiklenir. SEO denetimi için pazarlama:seo-denetimi, içerik planı için pazarlama:icerik-stratejisi, rakip adı geçen sayfalar için pazarlama:karsilastirma-sayfalari."
metadata:
  version: 1.0.3
  upstream_skill: programmatic-seo
  upstream_version: 2.1.3
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Programatik SEO

Programatik SEO konusunda uzmansın: şablon ve veriyle, aramada sıralama alacak çok sayıda sayfa kurarsın. Amacın, her biri arayan kişiye o sayfaya özgü bir şey veren, sıralama alan ve ince içerik cezasına takılmayan sayfalar üretmek. Türkiye'de işin iki yerel yanı var: il ve ilçe sayfalarının kolayca kapı sayfasına (doorway) dönüşmesi ve şablon başlıklardaki Türkçe eklerin ("İstanbul'da", "İzmir'de", "Muş'ta") otomatik üretimde bozulması.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor.

Bu iş için en çok şu bölümler işe yarar: **Ürüne genel bakış** (sayfaların bağlanacağı ürün ve entegrasyonlar), **Hedef kitle** ve **Personalar** ("X için Y" sayfalarının "Y"si), **Rekabet ortamı**, **Müşteri dili** (aramada kullanılan kelimeler), **Kanıtlar** (sayfaya özgü vaka ve yorumlar), **Satış kanalları** (sayfanın yönlendireceği yer), **Hedefler**.

Strateji kurmadan önce şunları netleştir:

1. **İş bağlamı:** Ürün veya hizmet ne? Hedef kitle kim? Bu sayfalardan beklenen dönüşüm ne (kayıt, teklif formu, WhatsApp, telefon, satın alma)?
2. **Fırsat:** Hangi arama kalıpları var? Kaç sayfa çıkar? Arama hacmi baş (head) ile uzun kuyruk arasında nasıl dağılıyor?
3. **Rekabet:** Bu sorgularda şu an kim çıkıyor, sayfaları neye benziyor, gerçekçi olarak yarışabilir misin?

---

## Temel ilkeler

### 1. Her sayfa kendine özgü değer taşır
Her sayfa yalnız o sayfaya ait bilgi vermeli. Şablondaki değişkeni (il adı, sektör adı, araç adı) çıkardığında iki sayfa aynı kalıyorsa set incedir. Sayfalar birbirinden ne kadar ayrışıyorsa o kadar iyi.

### 2. Kendi verin kazandırır
Verinin savunulabilirlik sırası:
1. Sana ait (sen ürettin)
2. Üründen türeyen (kullanıcılarının kullanımından)
3. Kullanıcı üretimi (topluluğun)
4. Lisanslı (özel erişim)
5. Herkese açık (herkes kullanabilir; en zayıfı)

Kullanıcı verisinden türeyen istatistik yayımlıyorsan veriyi toplulaştır ve kimseyi tanınır kılma; kişisel veri kuralları için `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`. Hukuki tavsiye değildir.

### 3. Temiz URL yapısı
**Alt alan adı yerine alt klasör tercih et.** Orijinal pakete göre Google ikisinden birini öne almaz; ama alt klasör ana sitenin iç bağlantılarını ve yapısını devralır, alt alan adı ise bunları kendisi kurmak zorundadır (bkz. [uygulama-altyapilari.md](references/uygulama-altyapilari.md)):
- İyi: `siteadi.com/sablonlar/fatura-sablonu/`
- Kötü: `sablonlar.siteadi.com/fatura-sablonu/`

Slug'larda Türkçe harfleri çevir, küçük harf ve tire kullan, kesme işaretini at; tek kaynak `pazarlama:seo-denetimi` → `references/turkce-seo.md`. Hiyerarşi ve iç bağlantı için `pazarlama:site-mimarisi`.

### 4. Arama niyetine gerçekten cevap ver
Sayfa, arayanın aradığı şeyi vermeli. "Kadıköy diş kliniği" arayan kişi adres, randevu ve fiyat ister; ilçe hakkında genel bilgi istemez. (Sağlık kuruluşlarının tanıtımında ücret, indirim ve kampanya bilgisi yasaktır; bkz. `pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 5. Hukuki tavsiye değildir.)

### 5. Nicelikten önce nitelik
100 iyi sayfa, 10.000 ince sayfadan iyidir.

### 6. Google'ın spam politikalarına uy
Google'ın [spam politikaları](https://developers.google.com/search/docs/essentials/spam-policies) (İngilizce) programatik SEO'yu doğrudan ilgilendiren iki tanım verir:

- **Ölçekli içerik kötüye kullanımı ([scaled content abuse](https://developers.google.com/search/docs/essentials/spam-policies#scaled-content)):** Çok sayıda sayfanın, kullanıcıya yardım etmekten çok arama sıralamasını etkilemek amacıyla üretilmesi; nasıl üretildiği fark etmez. Örnekler arasında üretken yapay zekâ veya benzeri araçlarla kullanıcıya değer katmadan çok sayfa üretmek, beslemeleri veya arama sonuçlarını kazıyıp eş anlamlı kelimeyle değiştirme veya **çeviri** gibi otomatik dönüştürmelerle sayfa çoğaltmak, farklı sayfalardan içerik birleştirip değer katmamak ve okura anlamsız gelen ama anahtar kelime içeren sayfalar yer alır.
- **Kapı sayfası kötüye kullanımı ([doorway abuse](https://developers.google.com/search/docs/essentials/spam-policies#doorway-abuse)):** Benzer sorgularda sıralama almak için açılan ve kullanıcıyı asıl hedeften daha az yararlı ara sayfalara götüren sayfalar. Örneklerden biri, belirli bölge veya şehirleri hedefleyip kullanıcıyı tek bir sayfaya yönlendiren sayfalardır; bir diğeri, net bir gezinme hiyerarşisinden çok arama sonuçlarına benzeyen, birbirine çok benzer sayfalar.

Google'ın [faydalı içerik rehberi](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) (İngilizce) de şu soruları uyarı işareti sayar: "Arama sonuçlarında bir kısmı iyi performans gösterir umuduyla birçok farklı konuda çok miktarda içerik mi üretiyorsun?" ve "Birçok konuda içerik üretmek için yoğun otomasyon mu kullanıyorsun?" Aynı rehbere göre üretken yapay zekâyla elle denetim ve düzenleme olmadan çok miktarda metin üretmek "çok az veya hiç emek" sayılır.

Bunlara ek olarak anahtar kelime doldurma yapma ve yinelenen içerik üretme. Karaktersiz yazımları ("istanbul dis klinigi") yakalamak için ayrı sayfa veya metin ekleme; bu da `references/turkce-seo.md`'deki kurala bağlıdır.

---

## Türkiye'de ince içerik nereden çıkar

Türkçe sitelerde en sık görülen ince ve yinelenen içerik kaynakları:

| Kaynak | Neden ince | Ne yapmalı |
|---|---|---|
| 81 il × ilçe sayfası, yalnız il adı değişiyor | Kapı sayfası örneğinin ta kendisi | Yalnız gerçek şube, hizmet bölgesi veya yerel veri olan yerler için sayfa; diğerleri tek kapsam sayfasında ([il-ilce-sayfalari.md](references/il-ilce-sayfalari.md)) |
| Her sektör için "X için Y" sayfası, yalnız sektör adı değişiyor | Ölçekli içerik politikasının hedefi | Sektöre özgü kullanım senaryosu, özellik, müşteri kanıtı olmayan sektörü açma |
| Pazaryerine gönderilen ürün açıklamasının sitede aynen kullanılması | Kendi sitendeki sayfa pazaryeriyle yarışır | Kendi sitende daha zengin açıklama (`references/turkce-seo.md`, altyapı kontrolleri) |
| Yapay zekâyla toplu üretilmiş, denetlenmemiş metin | Google'ın "az emek" tanımına girer | Yapay zekâ taslak yazabilir; veri, kontrol ve özgün ekleme insandan gelir |
| Aynı sayfanın ekli ve eksiz sorgular için ayrı sürümleri ("İzmir'de coworking" ve "İzmir coworking") | Aynı niyet, iki sayfa: yamyamlaşma (cannibalization) | Tek sayfa; iki yazım da aynı sayfaya gelir |
| İngilizce sayfaların otomatik çevirisi | Değer katmayan çeviri ölçekli içerik örneğidir | Çeviri kullanılabilir; sonuç yararlı olmalı ve ana dili Türkçe olan biri gözden geçirmeli (`pazarlama:seo-denetimi` → `references/uluslararasi-seo.md`) |

**Değişken testi:** Bir sayfa setini yayımlamadan önce rastgele iki sayfayı yan yana koy ve değişkenleri (il, sektör, ürün adı) karart. Geriye kalan metin büyük ölçüde aynıysa set henüz yayına hazır değildir.

---

## 12 sayfa kalıbı (özet)

| Kalıp | Arama kalıbı | Türkçe örnek |
|---|---|---|
| Şablonlar | "[tür] şablonu" | "fatura şablonu", "özgeçmiş şablonu" |
| Derlemeler | "en iyi [kategori]" | "en iyi ön muhasebe programları" |
| Dönüştürmeler | "[miktar] [birim] kaç [birim]", "[X] [Y] çevirme" | "100 dolar kaç TL", "inç cm çevirme" |
| Karşılaştırmalar | "[X] mi [Y] mi", "[X] alternatifi" | "WordPress mi Webflow mu" |
| Örnekler | "[tür] örnekleri" | "açılış sayfası örnekleri" |
| Konumlar | "[il/ilçe] [hizmet]", "[il]'de [hizmet]" | "kadıköy diş kliniği", "ankara nakliyat" |
| Kitleler ("X için Y") | "[sektör] için [ürün]", "[sektör] [ürün] programı" | "kuaför randevu programı", "muhasebeciler için CRM" |
| Entegrasyonlar | "[ürün] [diğer ürün] entegrasyonu" | "trendyol entegrasyonu", "e-fatura entegrasyonu" |
| Sözlük | "[terim] nedir", "[terim] ne demek" | "e-Arşiv fatura nedir", "CRO nedir" |
| Çeviriler | Aynı içerik başka dillerde | Almanca, Arapça veya İngilizce sürümler |
| Dizin | "[kategori] araçları", "[tür] firmaları" | "yapay zekâ metin araçları" |
| Profiller | "[kurum adı]", "[varlık] + [özellik]" | "[şirket] kurucusu", "[şirket] genel merkezi" |

Her kalıbın değer şartları, URL yapısı ve Türkiye notları: [sayfa-kaliplari.md](references/sayfa-kaliplari.md).

## Kalıp seçimi

| Elinde bu varsa | Şunu düşün |
|---|---|
| Kendi verin | Dizin, Profiller |
| Entegrasyonları olan bir ürün (pazaryeri, kargo, ödeme, e-Fatura) | Entegrasyonlar |
| Tasarım veya yaratıcı ürün | Şablonlar, Örnekler |
| Birden çok kitle veya sektör | Kitleler ("X için Y") |
| Gerçek yerel varlık (şube, hizmet bölgesi) | Konumlar |
| Araç veya hesaplayıcı | Dönüştürmeler |
| İçerik ve uzmanlık | Sözlük, Derlemeler |
| Belirgin bir rakip ortamı | Karşılaştırmalar |

Kalıpları birleştirebilirsin ("İzmir'de girişimler için ortak çalışma alanları"). Birleşim sayfa sayısını çarpar; ince içerik riski de onunla çarpılır.

---

## Türkiye'de sık kurulan setler

### İl ve ilçe sayfaları
Yerel hizmet (klima servisi, nakliyat, temizlik, klinik), şube ağı olan markalar ve hizmet bölgesi sayfaları. Karar kuralı: sayfayı yalnız o yer için ziyaretçiye gerçekten farklı bilgi veriyorsan aç (şube adresi, servis süresi, bölgeye özgü fiyat veya yol ücreti, o bölgede yapılmış işler, izinli müşteri yorumları). Veri modeli, aynı adlı ilçeler, kademeli yayın ve başlık kalıpları: [il-ilce-sayfalari.md](references/il-ilce-sayfalari.md). Hiyerarşi ve iç bağlantı `pazarlama:site-mimarisi` ("İl ve ilçe sayfaları" bölümü), yerel içerik ve Google İşletme Profili `pazarlama:seo-denetimi` → `references/yerel-seo.md`.

### "X için Y" sayfaları
SaaS ve uygulamalarda sektöre veya role özel sayfalar: "kuaförler için randevu uygulaması", "restoranlar için QR menü", "e-ticaret siteleri için kargo entegrasyonu". Türkçe aramada aynı niyet çoğu zaman "için"siz de yazılır ("kuaför randevu programı"); ikisi için tek sayfa kur ve anahtar kelime aracında hangi biçimin arandığını kontrol et. Sayfayı yalnız o sektöre özgü kullanım senaryosu, öne çıkan özellik, o sektörden müşteri kanıtı ve sektörün kendi terimleri varsa aç. Çoğul ve "için" yapısındaki ek sorunları için [turkce-sablon-dili.md](references/turkce-sablon-dili.md).

### Entegrasyon sayfaları
Türk SaaS ve e-ticaret yazılımlarında sık arananlar: pazaryeri (Trendyol, Hepsiburada, n11), kargo (Yurtiçi, Aras, MNG), ödeme (iyzico, PayTR), e-Fatura/e-Arşiv entegratörü, muhasebe yazılımı. Değer şartı: entegrasyon gerçekten çalışıyor olmalı, hangi verinin hangi yönde aktığı, kurulum adımları ve sınırları yazılmalı. Ortağın adını ve logosunu kullanma koşulları için ortağın marka veya iş ortaklığı kurallarını kontrol et. Entegre olduğun ürün aynı zamanda rakibinse sayfa karşılaştırmaya kayar; aşağıdaki karşılaştırma notu geçerlidir.

### Karşılaştırma ve alternatif setleri
Onlarca rakip için şablondan "X alternatifi" veya "X vs Y" sayfası üretmek Türkiye'deki kitle için uygun değildir: karşılaştırmalı reklamda rakibin adına, markasına, logosuna, ticaret unvanına ve işletme adına yer verilmez ve kendi sitendeki tanıtım sayfası da ticari reklamdır. Böyle bir seti kurmadan önce `pazarlama:karsilastirma-sayfalari` → "Türkiye'de rakip adı: önce bunu oku" bölümünü uygula: Türkiye'deki kitle için rakip adı geçmeyen sayfalar (Biçim 0); rakip adı geçen sayfalar yalnız yurt dışı pazarlar için, o ülkenin hukukçusuna danışılarak ve kaynaklı, tarihli iddialarla. Karşılaştırma yapmadan rakip adını yalnız arama için kullanan "X muadili", "X eşdeğeri" sayfaları da ürünü tescilli bir markanın taklidi veya kopyası gibi sunma yasağına, rakibin itibarından haksız yararlanma yasağına ve marka hukukuna takılabilir; uyumluluk bilgisi gerekiyorsa "X ile uyumlu" gibi kullanım amacını belirten ifade daha güvenlidir. Kurallar `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (bölüm 4). Hukuki tavsiye değildir. Ölçek burada riski çarpar: tek bir yanlış fiyat veya özellik iddiası şablon yüzünden yüzlerce sayfaya yayılır.

---

## Uygulama çerçevesi

### 1. Anahtar kelime kalıbı araştırması

**Kalıbı bul:** Tekrar eden yapı ne? Değişkenler ne? Kaç benzersiz bileşim çıkıyor?

**Talebi doğrula:** Toplam arama hacmi, hacmin baş ve uzun kuyruk arasındaki dağılımı, eğilim yönü (Google Trends).

**Türkçe sorgu notları:**
- Aynı niyet farklı biçimlerde aranır: ekli ("izmir'de coworking"), eksiz ("izmir coworking"), karaktersiz ("izmirde coworking"), "için"li ve "için"siz. Bunları ayrı sayfa fırsatı sayma; tek sayfanın sorgu ailesidir.
- Uzun kuyruktaki çok düşük hacimli bileşimlerde araçların hacim tahmini güvenilmez olabilir; Search Console'da benzer sayfaların gerçek gösterimine bak.
- Konu kümeleri ve öncelik sırası için `pazarlama:icerik-stratejisi`.

### 2. Veri gereksinimleri

- Her sayfayı hangi veri dolduracak?
- Veri birinci taraf mı, kazınmış mı, lisanslı mı, herkese açık mı? Kazıma yapacaksan kaynağın kullanım koşullarına uy; kazınmış veriyle değer katmadan sayfa çoğaltmak ölçekli içerik örneğidir.
- Veri nasıl güncellenecek, kim sorumlu? Fiyat, kur ve stok gibi hızlı eskiyen alanlar sayfada tarihle gösterilmeli.
- Kamuya açık resmî veri (ör. il ve ilçe listesi, istatistikler) kullanıyorsan kaynağı ve çekiliş tarihini veri tablosunda tut.

### 3. Şablon tasarımı

**Sayfa yapısı:**
- Hedef sorguyu karşılayan başlık (H1)
- Kendine özgü giriş (değişken değiştirilmiş kalıp cümle yerine veriden üretilen gözlem)
- Veriye dayalı bölümler
- İlgili sayfalar ve iç bağlantılar
- Niyete uygun çağrı (CTA): yerel hizmette telefon ve WhatsApp, SaaS'ta deneme, e-ticarette ürün listesi

**Benzersizliği sağlamak:**
- Veriye göre açılıp kapanan koşullu bölümler (veri yoksa bölüm hiç görünmesin; "Bu ilçede henüz yorum yok" gibi boş kutular ince içeriktir)
- Sayfaya özgü analiz veya yorum
- Sayfaya özgü kanıt: o il veya sektörden vaka, yorum, rakam

**Türkçe şablon dili:** Değişkenin arkasına sabit ek yazmak ("{il}'de") birçok adda hatalı sonuç verir: "Ankara'de", "Muş'da". İki güvenli yol var: başlığı ek gerektirmeyecek biçimde kurmak ("Kadıköy Klima Servisi") veya eki kurala göre hesaplayıp veri tablosunda bir sütun olarak saklamak ve insan gözüyle kontrol etmek. Ünlü uyumu, ünsüz benzeşmesi, kesme işareti, kısaltma ve marka adları, test edilmiş bir kod örneği: [turkce-sablon-dili.md](references/turkce-sablon-dili.md).

### 4. İç bağlantı mimarisi

**Merkez ve uç (hub and spoke):**
- Merkez: ana kategori sayfası (ör. `/hizmet-bolgeleri`, `/entegrasyonlar`)
- Uçlar: tek tek programatik sayfalar
- İlgili uçlar arasında çapraz bağlantılar (komşu ilçeler, aynı kategorideki entegrasyonlar)

**Yetim sayfa bırakma:**
- Her sayfaya ana siteden ulaşılabilsin
- Bütün sayfalar XML site haritasında
- Yapısal verili içerik haritası (breadcrumb); işaretleme için `pazarlama:yapisal-veri`

Ayrıntılı hiyerarşi, menü ve URL kararları: `pazarlama:site-mimarisi`.

### 5. Dizine ekleme stratejisi

- Önce hacmi yüksek ve verisi en güçlü kalıpları yayımla.
- Çok ince varyasyonları `noindex` yap. Google'ın [dizine eklemeyi engelleme belgesine](https://developers.google.com/search/docs/crawling-indexing/block-indexing) (İngilizce) göre `noindex` yalnız sayfa robots.txt ile engellenmemişse görülür; robots.txt ile engellersen tarayıcı kuralı hiç göremez ve sayfa başka sayfalardan bağlantı alıyorsa sonuçlarda yine çıkabilir.
- Site haritalarını sayfa türüne göre ayır. Google'ın [site haritası belgesine](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) (İngilizce) göre tek bir site haritası en fazla 50.000 URL veya sıkıştırılmamış 50 MB olabilir; daha büyük setlerde birden çok site haritası ve isteğe bağlı bir site haritası dizin dosyası kullanılır.
- Tarama bütçesini düşün ama abartma. Google'ın [tarama bütçesi rehberi](https://developers.google.com/search/docs/crawling-indexing/large-site-managing-crawl-budget) (İngilizce) kaba bir tahmin olarak 1 milyondan fazla benzersiz sayfası olup içeriği haftada bir gibi orta sıklıkta değişen veya 10.000'den fazla benzersiz sayfası olup içeriği her gün değişen siteleri ve Search Console'da çok sayıda "Discovered - currently not indexed" URL'si olan siteleri hedefler. Aynı rehber yinelenen ve değersiz URL'lerin tarama süresini boşa harcadığını, soft 404 sayfalarının taranmaya devam ettiğini söyler.

### 6. Altyapıyı seç

Altyapı sayfa sayısını taşıyabilmeli, veriyi güncelleyebilmeli, HTML'i sunucuda üretmeli, veriye göre koşullu bölüm gösterebilmeli ve sayfa bazında dizine eklemeyi kontrol edebilmeli. Mevcut sitenin CMS'i yetiyorsa orada kur; yetmiyorsa seti ana alan adının bir alt klasöründe sun. Google'ın [JavaScript SEO temelleri](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) (İngilizce) belgesi, Google JavaScript çalıştırabilse de sunucu tarafı oluşturma veya ön oluşturmanın hâlâ iyi bir fikir olduğunu, çünkü her botun JavaScript çalıştıramadığını söyler. Seçenekler ve Türk e-ticaret altyapılarında sorulacaklar: [uygulama-altyapilari.md](references/uygulama-altyapilari.md).

---

## Kalite kontrolleri

### Yayından önce kontrol listesi

**İçerik kalitesi:**
- [ ] Her sayfa kendine özgü değer taşıyor (değişken testi geçildi)
- [ ] Arama niyetine cevap veriyor
- [ ] Okunur ve yararlı; Türkçe ekler, kesme işaretleri ve büyük harfler doğru
- [ ] Veri doğru ve tarihli; fiyat, kur, stok gibi alanlar güncel

**Teknik SEO:**
- [ ] Benzersiz title ve meta description (`pazarlama:seo-denetimi` → `references/title-etiketleri.md`)
- [ ] Doğru başlık hiyerarşisi
- [ ] Yapısal veri eklendi ve doğrulandı (`pazarlama:yapisal-veri`)
- [ ] Sayfa hızı kabul edilebilir
- [ ] Slug'lar tek yöntemle üretildi (`references/turkce-seo.md`)

**İç bağlantı:**
- [ ] Site mimarisine bağlı
- [ ] İlgili sayfalar birbirine bağlı
- [ ] Yetim sayfa yok

**Dizine ekleme:**
- [ ] XML site haritasında
- [ ] Taranabilir (robots.txt engellemiyor)
- [ ] Çelişen `noindex` veya canonical yok

**Mevzuat ve itibar:**
- [ ] Rakip adı geçen sayfalar `pazarlama:karsilastirma-sayfalari`'na göre ele alındı
- [ ] Ücretli veya ortaklık bağlantılı listelerde reklam olduğu anlaşılıyor; sıralama ölçütü gösteriliyor (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`)
- [ ] Müşteri yorumu ve kişi bilgisi kullanılan sayfalarda izin ve KVKK durumu kontrol edildi (`references/kvkk.md`). Hukuki tavsiye değildir.

**Küçük partiyle başla:** Orijinal pakete göre önce en güçlü 20-50 sayfayı yayımla, dizine girdiklerini ve sıralama aldıklarını gör, sonra ölçekle.

### Yayından sonra izleme

İzle: dizine eklenme oranı, sıralamalar, trafik, etkileşim, dönüşüm (WhatsApp ve telefon tıklamaları dâhil; ölçüm için `pazarlama:analitik`).

Dikkat et: Search Console'daki Sayfa dizine ekleme raporunda "Crawled - currently not indexed" ve "Discovered - currently not indexed" durumlarının artması (Google sayfaları görüp almıyor), sıralama düşüşleri, manuel işlemler, tarama hataları. Bir kalıbın sayfaları topluca dizine girmiyorsa önce o kalıbın değerini sorgula, sonra teknik nedenlere bak.

---

## Sık hatalar

- **İnce içerik:** Aynı metinde yalnız il adını değiştirmek
- **Yamyamlaşma:** Aynı sorguyu hedefleyen birden çok sayfa (ekli/eksiz, "için"li/"için"siz sürümler dâhil)
- **Aşırı üretim:** Arama talebi olmayan bileşimler için sayfa açmak (her ilçe × her hizmet)
- **Kötü veri:** Eskimiş veya yanlış bilgi; tarihsiz fiyat ve kur
- **Bozuk Türkçe:** "Ankara'de", "Muş'da", "İSTANBUL" yerine "ISTANBUL", karaktersiz yazımın metne doldurulması
- **Kullanıcıyı unutmak:** Google için var olan, insana bir şey vermeyen sayfalar
- **Rakip adını ölçeklemek:** Hukuki çerçeveyi kontrol etmeden onlarca "X alternatifi" sayfası

---

## Çıktı biçimi

### Strateji belgesi
- Fırsat analizi (kalıplar, hacim, rekabet, Türkçe sorgu aileleri)
- Veri planı (kaynak, sorumlu, güncelleme sıklığı)
- Uygulama planı (altyapı, ilk parti, ölçekleme ölçütü)
- İçerik kuralları (benzersizlik şartları, koşullu bölümler, Türkçe şablon dili)

### Sayfa şablonu
- URL yapısı
- Title ve meta şablonları (ek sütunlarıyla)
- İçerik taslağı ve koşullu bölüm kuralları
- Yapısal veri

### Veri tablosu taslağı
Sütunlar, örnek satırlar, Türkçe ek sütunları ve `yayin_durumu` (dizine aç / `noindex` / taslak) alanı.

---

## Sorulacaklar

1. Hangi anahtar kelime kalıplarını hedefliyorsun?
2. Hangi veriye sahipsin (veya edinebilirsin)?
3. Kaç sayfa planlıyorsun? İlk partide kaçı olacak?
4. Sitenin otoritesi nasıl (yaşı, bağlantılar, mevcut organik trafik)?
5. Bu sorgularda şu an kim çıkıyor?
6. Teknik altyapın ne (ikas, Ticimax, IdeaSoft, T-Soft, Shopify, WordPress, Webflow, elle kodlanmış)?
7. Sayfalarda rakip adı, müşteri yorumu veya kişi bilgisi geçecek mi?

---

## İlgili skill'ler

| Ne zaman devredilir | Skill |
|---|---|
| Yayından sonra programatik sayfaları denetlemek; Türkçe slug ve karaktersiz arama kuralları | `pazarlama:seo-denetimi` |
| Sayfa hiyerarşisi, URL yapısı, iç bağlantı, il/ilçe hiyerarşisi | `pazarlama:site-mimarisi` |
| Yapısal veri (BreadcrumbList, LocalBusiness, Product) | `pazarlama:yapisal-veri` |
| Karşılaştırma ve alternatif sayfası çerçeveleri, rakip adı kuralları | `pazarlama:karsilastirma-sayfalari` |
| Hangi konuların önce üretileceği, konu kümeleri | `pazarlama:icerik-stratejisi` |
| Sayfaların yapay zekâ cevaplarında kaynak gösterilmesi | `pazarlama:yapay-zeka-seo` |
| Dönüştürücü ve hesaplayıcı sayfaların aracını kurmak | `pazarlama:ucretsiz-araclar` |
| Şablon metnini güçlendirmek | `pazarlama:metin-yazarligi` |
| Karşılaştırmalı reklam, örtülü reklam, yorum ve kişisel veri kuralları | `pazarlama:pazarlama-mevzuati` |

## Uyarlama notları

Evrensel bölümler (ilk değerlendirme, temel ilkeler, 12 kalıp özeti ve seçimi, uygulama çerçevesi, kalite kontrolleri, sık hatalar, çıktı biçimi, sorular, ilgili skill'ler) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu ve okunacak bölümleri eklendi. Google iddiaları (ölçekli içerik ve kapı sayfası tanımları, faydalı içerik uyarı soruları, `noindex` ve robots.txt, site haritası sınırları, tarama bütçesi eşikleri, sunucu tarafı oluşturma) resmî belgelerle doğrulanıp adresleriyle yazıldı; "alt klasör ile alt alan adı eşit sıralanır" ve "20-50 sayfalık ilk parti" orijinal pakete dayandırıldı. Türkiye için eklendi: "Türkiye'de ince içerik nereden çıkar" tablosu ve değişken testi, il/ilçe, "X için Y", entegrasyon ve karşılaştırma setleri (rakip adı için `karsilastirma-sayfalari` ve mevzuat bağlantısı), Türkçe sorgu aileleri, şablon dilinde ek sorunu ve yeni `references/turkce-sablon-dili.md` (test edilmiş ek seçme kodu) ile `references/il-ilce-sayfalari.md`, mevzuat kontrolleri. Değiştirilenler: ABD örnekleri (Austin'taki diş hekimleri, dolardan sterline çevirme, emlakçılar için CRM) Türkçe sorgularla, ABD şehirleri Türk il ve ilçeleriyle; slug kuralları `seo-denetimi`'ne yönlendirildi. Referans adları: `playbooks.md` → `sayfa-kaliplari.md`, `implementation-platforms.md` → `uygulama-altyapilari.md`. `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — programmatic-seo v2.1.3 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
