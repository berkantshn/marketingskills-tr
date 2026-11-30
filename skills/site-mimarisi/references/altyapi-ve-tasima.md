# Altyapı Seçimi ve Taşıma

Sitenin nerede kurulacağı, mevcut siteye yeni sayfaların nasıl ekleneceği ve arama trafiğini kaybetmeden altyapının nasıl değiştirileceği. Kullanıcı hangi site kurucuyu, e-ticaret altyapısını veya içerik yönetim sistemini (CMS) seçeceğini soruyorsa, mevcut siteye bölüm veya açılış sayfaları eklemek istiyorsa ya da taşıma planlıyorsa bu dosyayı yükle.

Mimari (sayfalar, hiyerarşi, URL'ler, iç bağlantılar) önce gelir ve altyapıya bağlı değildir. Planladığın mimariyi taşıyabilecek altyapıyı seç; tersini yapma.

## İçindekiler
- Nerede kurulacağını seçmek
- Seçenekler
- Türk e-ticaret altyapılarında URL ve yönlendirme
- Mevcut siteye sayfa eklemek
- Trafiği kaybetmeden taşımak

---

## Nerede kurulacağını seçmek

Bir altyapı adı vermeden önce bunları sor. Cevaplar seçenekleri genellikle iki üçe indirir.

1. **Yayından sonra siteyi kim düzenleyecek?** Tasarımcı mı, koda hiç dokunmayan bir pazarlamacı mı, yazılımcı mı, bir yapay zekâ ajanı mı? Tasarımcının yönettiği site için en iyi altyapı, yazılımcının yönettiği site için nadiren en iyisidir.
2. **Site ne yapmalı?** Tanıtım sitesi, blog veya kaynak kütüphanesi, veriden üretilen çok sayıda sayfa, mağaza, giriş yapılan ürün ekranları? Tanıtım odaklı site kurucular ilk üçünü iyi yapar; mağaza ve uygulama genellikle başka bir yerde durur, siteye bağlantı veya vekil sunucuyla eklenir.
3. **Kaç sayfa, hangi veriden?** Elle kurulan birkaç düzine sayfa neredeyse her yerde olur. Yüzlerce veya binlerce şablon sayfa, buna yetecek öğe sınırı olan bir CMS veya veritabanı ister (`pazarlama:programatik-seo`, henüz yayımlanmadıysa orijinal paketteki `programmatic-seo`).
4. **Neye bağlanmalı?** Türkiye'de e-ticaret için sık gereken bağlantılar: ödeme kuruluşu (iyzico, PayTR, Param vb.), kargo firmaları, pazaryeri entegrasyonu (Trendyol, Hepsiburada, n11), e-Fatura/e-Arşiv entegratörü, muhasebe yazılımı, SMS ve İYS, WhatsApp. SaaS ve içerik sitesinde: CRM, formlar, analitik, randevu, reklam pikselleri, ürünün kendi giriş ekranı. Editöre kapılmadan önce önemli bağlantıları kontrol et.
5. **Ne kadar bağımlılık kabul edilebilir?** Kodu ve içeriği dışa aktarıp başka yerde barındırabilir misin? Hazır (barındırılan) altyapılar taşınabilirliği kolaylık karşılığında verir.
6. **Gerçek büyüklükte maliyeti ne?** Site başına, kullanıcı başına, CMS öğesi başına ve kullanıma göre fiyatlar site büyüdükçe hızla ayrışır. Bir yıl sonra ihtiyaç duyacağın paketi fiyatla. Yabancı para birimiyle faturalanan altyapılarda kur değişimi maliyeti TL olarak artırabilir; ödeme ve fatura koşullarını (KDV, fatura tipi) satın almadan önce sor.

## Seçenekler

Aşağıdaki nitelendirmeler orijinal paketin 2026-10 değerlendirmesidir; bağlanmadan önce güncel paketleri ve sınırları kontrol et.

| Seçenek | Nedir | İyi uyduğu durum | Dikkat |
|---|---|---|---|
| **Türk e-ticaret altyapıları** (ikas, Ticimax, IdeaSoft, T-Soft) | Barındırma, mağaza, ödeme ve yerel entegrasyonlarla gelen hazır e-ticaret altyapıları | Türkiye'ye satış yapan mağazalar; yerel ödeme, kargo, pazaryeri ve e-Fatura bağlantısını tek panelde isteyenler | URL kalıbı, şablon esnekliği ve dışa aktarma altyapıya göre değişir; aşağıdaki "Altyapıya sorulacaklar" listesini kullan |
| **Shopify** | Uluslararası hazır e-ticaret altyapısı, geniş uygulama mağazası | Yurt dışına da satan veya global uygulama ekosistemi isteyen mağazalar | Ürün ve koleksiyon adresleri sabit yollarla gelir (aşağıya bak); yerel ödeme ve entegrasyonları uygulamalarla kontrol et |
| **WordPress** (WooCommerce ile mağaza) | Açık kaynak CMS, en büyük eklenti ekosistemi; kendi sunucunda veya yönetilen barındırmada | İçerik ağırlıklı siteler, tam sahiplik, WordPress deneyimi olan ekipler | Eklenti yığılması, güvenlik ve güncelleme yükü; performans barındırmaya ve temaya bağlı |
| **Webflow** | Olgun görsel site kurucu ve CMS, barındırmayla | Tasarımcının yönettiği tanıtım siteleri, zengin CMS içeriği, ince görsel kontrol | Pakete göre CMS öğe sınırları; e-ticaret ve çok dillilik eklenti olarak gelir; düzenli kalması tasarım becerisi ister |
| **Framer** | Tasarım odaklı görsel site kurucu, CMS ve hızlı yayımlama | Tasarımcı veya pazarlamacının yönettiği şık tanıtım siteleri ve lansmanlar | CMS öğe sınırları pakete göre değişir; gereken entegrasyonları kontrol et |
| **Wix Studio, Squarespace** | Barındırma, mağaza ve randevu uygulamalarıyla hepsi bir arada şablonlu site kurucular | Barındırma, satış ve randevuyu tek yerde isteyen küçük işletmeler ve ajanslar | Kod ve yapı üzerinde daha az kontrol; dışarı taşımak daha zor |
| **Açılış sayfası araçları** (Unbounce, Instapage, Leadpages) | Kampanya sayfası kurucular, genellikle A/B testiyle; Leadpages küçük işletme için çok sayfalı site de kurar | Ücretli trafik açılış sayfaları; Leadpages'te küçük siteler | Unbounce ve Instapage sayfaları genellikle tüm siteyi değil, bir alt alan adını veya ayrı sistemi barındırır |
| **Yapay zekâ temelli site platformları** (Ploy ◆, Flint ve benzerleri) | Bir yapay zekâ ajanının siteyi sohbetle kurduğu, düzenlediği ve işlettiği barındırılan site kurucular | Tanıtım sayfalarını bir ajanın kurup sürekli iyileştirmesini isteyen ekipler; çoğu zaman mevcut sitenin yanında yol yönlendirmesiyle | Genç ürünler; barındırma sağlayıcıya bağlı; bağlanmadan önce dışa aktarma ve koda erişimi kontrol et |
| **Yapay zekâ uygulama üreticileri** (Lovable, v0, Bolt) | Komuttan kod üreten uygulama oluşturucular | Prototipler, ürün arayüzleri, etkileşimli araçlar | Tanıtım sitesinden çok uygulama için; CMS, SEO ve yazılımcı olmayanların düzenlemesi ek iş ister |
| **Elle kodlanmış** (Next.js, Astro ve benzerleri; Vercel, Netlify veya Cloudflare üzerinde) | Kendi kod tabanın ve barındırman | Tam kontrol ve taşınabilirlik, yazılımcının yönettiği siteler, ürüne sıkı bağlı siteler | Başsız (headless) CMS eklenmezse her değişiklik yazılımcı ister; performans ve SEO temelleri sende |
| **Başsız CMS + çatı** (Sanity, Contentful, Storyblok ve elle kodlanmış ön yüz) | İçerik CMS'te, sunum kodda | Yazılım desteği olan büyük içerik operasyonları, birden çok ön yüz | İki sistem işletilir; yeni sayfa türleri için pazarlamacı yazılımcıya bağımlı |

◆, bu skill'in uyarlandığı orijinal deponun [Doğrulanmış İş Ortağı](https://github.com/coreyhaines31/marketingskills/blob/main/tools/REGISTRY.md#verified-partners) (İngilizce) işaretidir: tavsiye değil, açıklamadır. Bir cevapta ◆ işaretli bir aracı anarsan, bu skill'in geldiği deponun Doğrulanmış İş Ortağı olduğunu söyle ve yanında bir alternatif adı ver. Ploy ayrıntıları [entegrasyon rehberinde](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/ploy.md) (İngilizce). Türk altyapılarının listesi: `tools/TURKIYE.md` → "E-ticaret altyapısı".

**Tek doğru cevap nadiren vardır.** Yukarıdaki cevaplara uyan iki üç seçenekten kısa bir liste öner, aralarındaki seçimi neyin belirleyeceğini söyle ve mevcut altyapıyı da yarışta tut. Mevcut site çalışıyor ve sorun içerik veya yapıdaysa altyapı değiştirmek çoğu zaman çözdüğünden fazlasına mal olur.

## Türk e-ticaret altyapılarında URL ve yönlendirme

Aşağıdaki bilgiler yalnız altyapının kendi yardım veya ürün sayfasında yazanlardır (2026-11-30'da kontrol edildi). Panel menü adları ve özellikler değişebilir; işlem öncesinde bağlantıdaki güncel sayfayı aç.

| Altyapı | Resmi sayfada yazan | Kaynak |
|---|---|---|
| **ikas** | Panelde eski ve yeni adres tek tek eklenerek 301 (kalıcı) veya 302 (geçici) yönlendirme kurulur; çok sayıda yönlendirme CSV ile içe aktarılabilir. Tam adres değil, yalnız alan adından sonraki yol yazılır (`/iletisim` gibi). **Özel karakter içeren slug'lar için panelde yönlendirme desteklenmiyor.** Yönlendirmelerin alan adı bağlanmadan önce kurulması öneriliyor | [ikas destek: 301/302 yönlendirme](https://support.ikas.com/how-to-set-up-301/302-redirects) (İngilizce) |
| **IdeaSoft** | Yönlendirme, uygulamalardan kurulan "301 URL Yönlendirme" uygulamasıyla yapılır; tekil yönlendirme ve hazır Excel şablonuyla (ESKI-URL / YENI-URL sütunları) toplu yönlendirme var. Şablonun kendin oluşturulmaması, sütun başlıklarının değiştirilmemesi isteniyor; hatalı satırlar "Hata Kayıtları"nda görünür. Adresler eğik çizgiyle başlayan yol olarak yazılır | [IdeaSoft yardım: 301 URL yönlendirmesi](https://www.ideasoft.com.tr/yardim/301-url-yonlendirmesi-nasil-yapilir/) |
| **Ticimax** | 301 yönlendirme paneli; yönlendirmeler Excel ile toplu yapılabilir, dışa ve içe aktarılabilir. 404 veren bağlantılar listelenip buradan yönlendirilebilir. Ürün ve kategori bağlantıları panelden düzenlenebilir | [Ticimax SEO özellikleri](https://www.ticimax.com/ticimax-seo/) (ürün tanıtım sayfası) |
| **T-Soft** | URL'ler otomatik oluşturulur, elle veya toplu değiştirilebilir; eski bağlantı güncellendiğinde otomatik 301 yönlendirme kurulduğu, 301'lerin elle ve toplu da yönetilebildiği belirtiliyor | [T-Soft SEO özellikleri](https://www.tsoft.com.tr/arama-motoru-optimizasyonu) (ürün tanıtım sayfası) |
| **Shopify** | Yönlendirmeler CSV ile içe ve dışa aktarılabilir. Yalnız kırık (404 veren) adreslerden yönlendirme yapılabilir. `/products`, `/collections`, `/collections/all` gibi sabit Shopify yollarından ve `/apps`, `/cart`, `/orders`, `/shop` gibi öneklerden yönlendirme yapılamaz. Adres değiştiğinde yönlendirme oluşturulabileceği yazıyor; kendiliğinden kurulduğu söylenmiyor | [Shopify yardım: URL yönlendirmeleri](https://help.shopify.com/en/manual/online-store/menus-and-links/url-redirect) (İngilizce) |

**Bu tablodan çıkan pratik sonuçlar:**
- Türkçe karakterli URL'leri olan bir siteden ikas'a geçiyorsan, bu eski adreslerin yönlendirmesini ikas panelinden kuramayabilirsin. Taşıma öncesinde trafik ve bağlantı alan Türkçe karakterli URL'leri listele ve ikas destek ekibine nasıl ele alınacağını sor. (ikas belgesi bu slug'ların SEO değeri olmadığını söylüyor; trafik ve dış bağlantı alan sayfalar için bunu kendi verinle kontrol et.)
- Standart Shopify vitrininde ürün ve koleksiyon adresleri Shopify'ın sabit yollarının (`/products`, `/collections`) altında oluşur. Eski sitedeki `/kategori/urun` adreslerinden yeni adreslere yönlendirme kurulabilir; ama Shopify'ın yönlendirme sayfasına göre yönlendirme yalnız bozuk adreslerden kurulur ve bu sabit yolları kullanan adreslerden yönlendirme kurulamaz ([Shopify: URL yönlendirmeleri](https://help.shopify.com/en/manual/online-store/menus-and-links/url-redirect), İngilizce, 2026-11-30'da okundu). Standart vitrinde bu yolları başka bir kalıba çeviren bir ayar olduğunu varsayma; URL planını buna göre yap ve emin değilsen Shopify desteğine sor.
- Ticimax ve T-Soft için kaynak, yardım belgesi değil ürün tanıtım sayfasıdır. Toplu yükleme dosya biçimini ve sınırlarını panel içi yardımdan veya destek ekibinden doğrula.

### Altyapıya sorulacaklar (kontrol listesi)

Yukarıdaki tabloda olmayan bir altyapıda veya tabloda yazmayan bir konuda, altyapının güncel yardım belgesine veya destek ekibine şunları sor. Cevabı alamadığın maddeyi "doğrulanmadı" diye not et; varsayımla plan yapma.

- [ ] Kategori ve ürün URL kalıbı nedir? Ürün adresinde kategori yolu var mı, kaldırılabiliyor mu?
- [ ] Slug elle düzenlenebiliyor mu? Ürün veya kategori adı değişince slug kendiliğinden değişiyor mu?
- [ ] Slug değişince eski adrese otomatik 301 kuruluyor mu?
- [ ] Panelden tekil ve toplu 301 yönlendirme yapılabiliyor mu? Toplu yükleme hangi dosya biçiminde, satır sınırı var mı?
- [ ] Türkçe karakterli eski URL'lerden yönlendirme kurulabiliyor mu?
- [ ] Parametreli eski URL'lerden (`?id=123`) yönlendirme yapılabiliyor mu?
- [ ] Kategori derinliği sınırı var mı? Bir ürün birden çok kategoride olabiliyor mu, canonical hangisini gösteriyor?
- [ ] Filtre ve sıralama sayfalarında canonical ve `noindex` ayarlanabiliyor mu?
- [ ] Marka, kampanya ve içerik (blog) sayfaları için ayrı URL yapısı var mı?
- [ ] Title, meta description, canonical, robots.txt ve site haritası panelden düzenlenebiliyor mu?
- [ ] İçerik haritası ve BreadcrumbList işaretlemesi tema tarafından üretiliyor mu?
- [ ] Yasal sayfalar (aydınlatma metni, çerez politikası, mesafeli satış sözleşmesi, ön bilgilendirme formu, iade) için hazır sayfa veya sözleşme alanı var mı, ödeme adımında nasıl gösteriliyor?
- [ ] Ürün, kategori, müşteri ve sipariş verisi dışa aktarılabiliyor mu (altyapıdan ayrılırken)?
- [ ] Çok dilli veya çok ülkeli mağaza için dil klasörü ve hreflang desteği var mı?

## Mevcut siteye sayfa eklemek

Çoğu zaman iş yeni bir site değil, var olan bir siteye yeni bölüm eklemektir: blog, açılış sayfaları, kaynak kütüphanesi, veriden üretilen sayfalar. Bu sayfaların nerede duracağı daha çok işletme kararıdır. Orijinal paket, Google'ın sıralama açısından alt klasör ile alt alan adı arasında doğuştan bir tercihi olmadığını aktarır; yine de alt klasör, bölümü ana sitenin yapısı, site haritası ve iç bağlantılarıyla daha az emekle bir arada tutar.

| Yaklaşım | Nasıl çalışır | SEO etkisi | Ne zaman |
|---|---|---|---|
| **Aynı altyapı** | Bölüm mevcut sitenin CMS'inde kurulur | En iyisi: alan adının otoritesini ve iç bağlantıları paylaşır | Mevcut altyapı sayfa türünü ve sayısını taşıyabiliyorsa |
| **Ters vekil sunucuyla (reverse proxy) alt klasör** | `example.com/blog` başka bir sistemden bir vekil sunucu veya uç yönlendirici üzerinden sunulur (Cloudflare Workers, Vercel veya Netlify yeniden yazma kuralları, Nginx veya bir platformun kendi yönlendirme kuralları) | Sayfalar tam işlenmiş, canonical'ı ana alan adını gösteren ve ana siteden bağlantı alan sayfalarsa aynı altyapıdaki sayfalar gibi davranır | Bölüm için başka bir araç daha iyiyse ve ana alan adının yapısını ve bağlantılarını paylaşması isteniyorsa |
| **Alt alan adı** | `blog.example.com` veya `kampanya.example.com` başka bir sistemde | Pratikte alt alan adı kendi iç bağlantılarını ve site haritasını ister; iki site arasındaki bağlantılar daha önemli hâle gelir | Kampanya açılış sayfaları, dizine eklenmesi istenmeyen ücretli trafik sayfaları veya vekil sunucu kurulumuna değmeyecek durumlar |
| **Ayrı alan adı** | Bölüm için yeni bir alan adı | Sıfırdan başlar | Nadiren; gerçekten ayrı bir marka için |

Hazır e-ticaret altyapılarında ters vekil sunucu kurmak çoğu zaman mümkün değildir veya desteklenmez; önce altyapının kendi blog veya içerik modülünün yetip yetmediğine bak, sonra altyapıya sor.

**Ters vekil sunucu kontrol listesi:**
- Vekil üzerinden sunulan sayfalar canonical etiketlerinde, site haritasında ve Open Graph adreslerinde kaynak sunucunun değil ana alan adının adresini gösterir.
- Varlık yolları (CSS, JS, görseller, yazı tipleri) da yönlendirilir; yoksa sayfalar bozulur.
- Kaynak sunucu (örneğin `origin.example.com`) ayrıca dizine eklenmez: ana makine adına göre koru (parola, IP izin listesi veya yalnız kaynak ana makine adında ayarlanan `X-Robots-Tag: noindex` üst bilgisi). Sonra vekil üzerinden gelen canlı yanıtların HTML'inde veya üst bilgilerinde `noindex` olmadığını doğrula; kaynak sunucunun tamamına konmuş bir `noindex` vekilden olduğu gibi geçip canlı siteyi dizinden düşürebilir. Yalnız `robots.txt` ile engellemek dizine eklenmeyi önlemez ([Google: robots.txt'ye giriş](https://developers.google.com/search/docs/crawling-indexing/robots/intro), İngilizce).
- Analitik ve çerez onayı iki sistemde de çalışır ve tek alan adı için yapılandırılır. Çerez bandı ve onay kayıtları iki sistemde tutarlı olmalı: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` (hukuki tavsiye değildir).
- Canlı yönlendirmeyi değiştirmeden önce bir test alt alan adında dene.

Bazı barındırılan platformlar yönlendiriciyi kendisi sağlar. Örneğin Ploy ◆ alan adının önünde yol önekine göre yönlendirme yapar (en fazla 20 kural); böylece kendi sayfaları bir alt klasörde sunulurken geri kalan her şey mevcut kaynak sunucuya aktarılır. Bu, sağlayıcının uç sunucusunu bütün alan adının önüne koyar; tartılacak bedel budur.

## Trafiği kaybetmeden taşımak

Altyapı taşıma bir SEO olayıdır. Taşıma sonrası trafik kayıplarının çoğu yeni altyapının kendisinden değil, yönlendirmesiz değişen URL'lerden, kaybolan meta verilerden ve kırık iç bağlantılardan gelir. Google'ın süreci: [URL değişikliğiyle site taşıma](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) ve [yönlendirmeler](https://developers.google.com/search/docs/crawling-indexing/301-redirects) (İngilizce).

**Önce:**
1. **Mevcut siteyi tara** (Screaming Frog, Sitebulb veya altyapının dışa aktarımı) ve her URL'yi, title'ı, meta description'ı, canonical'ı, H1'i ve durum kodunu kaydet. Taşımadan sonra eski panele erişim kapanabilir; bu listeyi önceden al.
2. **Önemli sayfaları çıkar:** Search Console ve analitikten tıklama, gösterim, dönüşüm ve dış bağlantıya göre en önemli sayfalar. En çok özeni bunlar alır.
3. **Mümkünse URL'leri koru.** En güvenli taşıma yalnız altyapıyı değiştirir, başka hiçbir şeyi değil. Yeni altyapı URL kalıbını değiştirmeye zorluyorsa (yukarıdaki tablo) her eski URL'yi yenisine eşle.
4. **İçe aktarmanın neyi taşıdığını kontrol et.** Birçok içe aktarma içeriği taşır ama yolları, meta verileri, yönlendirmeleri veya yapısal veriyi taşımaz. E-ticarette ayrıca: ürün varyantları ve görseller, yorumlar, müşteri hesapları ve sipariş geçmişi, kupon ve kampanyalar. Eksik kalanı yeniden kurmayı planla.
5. **Yönlendirme haritasını hazırla:** her eski URL'den en yakın yeni karşılığına bire bir 301. Her şeyi ana sayfaya yönlendirme. Haritayı yeni altyapının toplu yükleme biçiminde (CSV veya Excel şablonu) hazırla.
6. **Entegrasyonları yeniden kurmayı planla (e-ticaret):** ödeme kuruluşu, kargo, pazaryeri entegrasyonu, e-Fatura/e-Arşiv, muhasebe, SMS ve İYS, reklam ve analitik etiketleri. Ödeme ve sipariş akışını canlıya geçmeden test et.
7. **Yasal sayfaları ve onayları taşı:** aydınlatma metni, çerez politikası ve çerez bandı, mesafeli satış sözleşmesi ve ön bilgilendirme formu yeni altyapıda da yerinde ve ödeme adımında çalışıyor olmalı. Müşteri verisini yeni altyapıya aktarmak bir veri işleme faaliyetidir; aydınlatma metninde değişmesi gereken bir şey olup olmadığına bak: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` ve `references/tuketici-ve-abonelik.md` (hukuki tavsiye değildir).

**Yayına geçişte:**
- Yönlendirmeleri geçişle aynı anda devreye al (ikas belgesi, yönlendirmelerin alan adı bağlanmadan önce kurulmasını öneriyor).
- Yeni site haritasını gönder; eski site haritasını bir süre erişilebilir tut ki arama motorları yönlendirmeleri görsün.
- En önemli sayfaları tek tek kontrol et: içerik, title, meta, canonical, yapısal veri ve 200 durum kodu.
- Analitiğin, dönüşüm takibinin, formların, sepetin ve ödemenin çalıştığını doğrula (`pazarlama:lansman`, henüz yayımlanmadıysa orijinal paketteki `launch`; ölçüm için `pazarlama:analitik`).

**Sonra:**
- İki hafta boyunca her gün, sonra haftalık olarak Search Console'da 404'leri ve kapsam düşüşlerini izle. Eksik yönlendirmeleri çıktıkça düzelt. Altyapı kendi 404 raporunu sunuyorsa (örn. Ticimax'in SEO sayfasında anılan 404 bağlantı listesi) onu da izle.
- Trafiği sayfa bazında taşıma öncesindeki aynı dönemle karşılaştır. Birkaç haftalık düşüş olağan olabilir; belirli sayfalarda kalıcı düşüş genellikle eksik bir yönlendirme veya kaybolan içerik demektir. Kampanya dönemlerinin (Efsane Cuma, bayramlar) karşılaştırmayı bozmamasına dikkat et; taşımayı da mümkünse yoğun satış dönemine denk getirme.
- İç bağlantıları yönlendirmeye güvenmek yerine yeni URL'lere güncelle.
- Pazaryeri ve reklam hesaplarındaki ürün bağlantılarını, Google İşletme Profili'ndeki site adresini ve e-posta şablonlarındaki bağlantıları güncelle.
