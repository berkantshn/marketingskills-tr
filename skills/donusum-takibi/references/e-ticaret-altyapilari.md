# E-ticaret altyapıları: Türk altyapıları, Shopify, WooCommerce ve diğerleri

Dönüşüm bir satın almaysa ve mağaza bir altyapı üzerinde çalışıyorsa bunu yükle. Her altyapıda şu an gerçekten neyin çalıştığını, neyin yakın zamanda çalışmayı bıraktığını (tarihleriyle, çünkü "takibim öldü" sorusunun cevabı giderek daha sık bir takvimdedir) ve altyapıdan bağımsız olarak her mağazaya uygulanan mekanikleri anlatır.

Türk altyapıları için kural: bir özellik yalnız altyapının resmî yardım veya uygulama sayfasında yazıyorsa, adresiyle birlikte yazıldı. Yazmayan her şey için sonda "Altyapıya sorulacaklar" listesi var. Paneller ve uygulamalar sık değişir; kullanıcıya bir özelliği söylemeden önce bağlantıyı aç ve güncel olduğunu kontrol et.

## Her mağazanın paylaştığı mekanikler

Sipariş kaydı tek doğru kaynaktır. Aşağıdakilerin hepsi onu düzgün kullanmaktan çıkar.

- **Türkiye'de "sipariş oluştu" ile "ödendi" ayrıdır.** Kartlı ödemede satın almayı PayTR veya iyzico ödemeyi onayladıktan sonra say; müşterinin "başarılı" sayfasına dönmesi onay değildir ve 3D Secure dönüşünde o sayfa hiç yüklenmeyebilir (SKILL.md, "Türkiye'de satın alma"; [donusum-anlari.md](donusum-anlari.md), 4.1-4.2). Havale/EFT ve kapıda ödemede satın almanın sipariş anında mı tahsilatta mı sayılacağına `pazarlama:analitik` ile aynı kararla karar ver (4.3). Hazır bir altyapı entegrasyonu kullanılıyorsa ilk soru şudur: satın alma olayı hangi anda gidiyor?
- **Tekilleştirme isteğe bağlı değil, zorunludur.** Neredeyse her e-ticaret kurulumu aynı satın alma için iki göndericiyle biter (bir tarayıcı pikseli ve bir sunucu olayı, ya da altyapının panel entegrasyonu ve birinin sonradan eklediği GTM etiketi veya uygulama). İkisi de tetiklenir, ikisi de sayar, ciro ikiye katlanır. Her gönderici çifti satın alma başına ortak bir olay kimliği paylaşmalıdır (Meta `event_id` + olay adıyla tekilleştirir; GA4 ve Google Ads `transaction_id` ile) ya da göndericilerden biri kaldırılmalıdır. Fazla sayımı denetlerken herhangi bir etikete dokunmadan önce göndericilerin envanterini çıkar. Sipariş numarasını kimlik olarak kullan ve boş kimlik gönderme.
- **Değer doğruluğu, güvenin sessizce öldüğü yerdir.** Bildirilen değerin KDV ve kargoyu içerip içermediğine, kupon indiriminin düşülüp düşülmediğine ve taksit vade farkının eklenip eklenmediğine bir kez karar ver, her göndericide aynen uygula ve para birimini kontrol et (`TRY`, tutar sayı olarak: `1249.90`). Çok dövizli mağazalar bir platforma alışverişçinin gördüğü para birimini, diğerine mağaza para birimini bildirebilir; bu ROAS'ı aynı anda iki yönde yanlış yapar.
- **Ürün kimlikleri ürün feed'iyle eşleşmelidir.** Dinamik yeniden pazarlama ve Alışveriş kampanyaları satın alma ürün verisini ürün feed'iyle birleştirir (Türkiye'de Google Alışveriş reklamlarının nerede gösterildiği için `pazarlama:reklam-yonetimi` → "Google Alışveriş, Merchant Center ve PMax (Türkiye)" bölümü). Eşleşmeyen kimlikler (feed ana ürün kimliğini taşırken varyant kimliği göndermek ya da tersi; stok kodu yerine sistem kimliği) birleşmeyi sessizce bozar; kampanyalar daha az veriyle çalışmaya devam eder ve hiçbir şey hata vermez. Türk altyapılarının Meta entegrasyonlarında bu bir ayardır (aşağıda IdeaSoft örneği).
- **Platformlar yalnız satın almada değil, hunide optimize eder.** Ürün görüntüleme, sepete ekleme ve ödemeye başlama teklifi ve yeniden pazarlamayı besler. Yalnız satın alma gönderen bir kurulum çalışır ama algoritmaları aç bırakır.
- **Onay her göndericide geçerlidir.** Altyapının panelinden gelen pikseller de reklam etiketleridir; ziyaretçi çerez bandında onay vermeden çalışmamalıdır ve sunucudan giden olaylar onayı aşmaz (SKILL.md, KVKK bölümü; `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`, hukuki tavsiye değildir). Panel entegrasyonunun altyapının çerez bandına bağlı olup olmadığını sor.
- **İadeler bir ayar değil, bir asimetridir.** Google Ads dönüşüm düzeltmelerini destekler: Google'ın [belgesine](https://support.google.com/google-ads/answer/7686280) (İngilizce) göre kısmi iadede değer yeniden belirtilir, tam iadede dönüşüm geri çekilir; düzeltmeler 54 gün içinde yapılabilir, otomatik teklifin kullanması için ilk kayıttan sonraki 7 gün içinde yapılmalıdır, tanımlayıcı olarak sipariş numarası önerilir ve geri çekilmiş bir dönüşüm bir daha düzeltilemez. GA4'ün standart bir `refund` olayı vardır. Meta bir iade mekanizması belgelemez. Türkiye'de buna reddedilen kapıda ödemeli siparişler ve gelmeyen havaleler de girer. Neredeyse kimse bunların hiçbirini bağlamaz; bu yüzden "iadeler bir yerde düzeltiliyor mu?" meşru bir denetim sorusudur ve olağan cevabı hayırdır. Sonuçları [rakam-farklari.md](rakam-farklari.md) içinde; Google Ads tarafı [google-ads.md](google-ads.md) içinde.

## Türk e-ticaret altyapıları

### Hepsine uygulanan yaklaşım

1. **Önce panelin ne gönderdiğini öğren.** Bu altyapıların çoğu panelde GA4, Google Ads, Meta veya özel kod alanları sunar. Doluysa takip zaten çalışıyordur; GTM'den aynı hedefe ikinci bir satın alma göndericisi ekleme. Sayfa kaynağında görünen kimlikler panelden mi, temadan mı, GTM'den mi geliyor ayır.
2. **Satın alma anını öğren.** Panel entegrasyonunun satın almayı sipariş tamamlama sayfasında mı, ödeme onayından sonra mı, sunucudan mı gönderdiğini resmî sayfa yazmıyorsa altyapıya sor. Havale/EFT ve kapıda ödemeli siparişlerde aynı sayfanın açılıp açılmadığını ayrıca sor; açılıyorsa satın alma o anda sayılır ve iptaller düzeltme ister.
3. **Test siparişini ödeme kuruluşunun test ortamıyla ver** ve her hedefte sipariş başına tam bir satın alma gördüğünü doğrula (GA4 DebugView, Meta Test Etkinlikleri, Google Ads için ertesi gün).
4. **Yetmeyen yeri tamamla.** Panel entegrasyonu bir hedefi veya anı kapsamıyorsa eksik kalanı, mevcut göndericiyle aynı kimlikleri kullanarak tamamla ([sunucu-tarafi.md](sunucu-tarafi.md)).

### ikas

ikas yardım merkezinde doğrulananlar:

- **Meta Pixel ve Conversions API.** [Facebook Pixel sayfasına](https://support.ikas.com/what-is-the-facebook-pixel-and-how-is-it-connected-to-ikas) (İngilizce) göre bağlantılar Satış Kanalı > Eklentiler > Web Analitiği ve Takip Araçları (Sales Channel > Extensions > Web Analytics & Tracking Tools) altındadır: "Facebook Pixel Code" alanına Etkinlik Yöneticisi'ndeki Veri Kümesi Kimliği, "Facebook Conversion API" alanına Etkinlik Yöneticisi > Ayarlar > Conversions API'den üretilen erişim anahtarı girilir. Sayfa Etkinlik Yöneticisi'nde otomatik web sitesi eşleştirmesinin açık, "kodsuz otomatik olay takibi"nin kapalı olmasını ve izin verilen alan adları listesine mağaza alan adının eklenmesini önerir.
- **GA4.** [GA4 sayfasına](https://support.ikas.com/what-is-google-analytics-4-and-how-is-it-connected-to-ikas) (İngilizce) göre aynı menüde "Google Analytics 4.0 ID" alanına ölçüm kimliği (G-...) girilir.
- **Sayfaların yazmadıkları:** CAPI ile hangi olayların gönderildiği, piksel ve CAPI arasında `event_id` tekilleştirmesi, GA4'e gönderilen e-ticaret olayları ve satın almanın hangi anda gönderildiği, Google Ads dönüşüm takibi ve GTM. Bunları aşağıdaki listeyle ikas'a sor; Meta Test Etkinlikleri'nde bir test siparişinin "Tekilleştirildi" satırı gösterip göstermediğine bak.

### Ticimax

Ticimax'in kendi sitesindeki [GA4 rehberine](https://www.ticimax.com/blog/google-analytics-4-rehberi) göre Ticimax'in GA4 entegrasyonu e-ticaret sitesini GA4 hesabına "tek tuşla" bağlar ve ölçüm kimliği admin panelinden veya Tag Manager aracılığıyla eklenebilir. Bulduğumuz resmî sayfalar panel menüsünün yolunu, gönderilen e-ticaret olaylarını, Meta Pixel veya Conversions API desteğini, Google Ads dönüşüm takibini ve satın almanın gönderilme anını yazmıyor. Bunlar için Ticimax'in panel içi yardım dokümanlarına bak veya destek ekibine aşağıdaki listeyi sor; üçüncü taraf blog anlatımlarını kesin bilgi diye aktarma.

### IdeaSoft

IdeaSoft yardım merkezinde doğrulananlar:

- **Meta Conversions API.** [CAPI sayfasına](https://www.ideasoft.com.tr/yardim/facebook-conversion-api-facebook-capi-ne-ise-yarar-nasil-kurulur/) göre Ayarlar > Genel Ayarlar > Pazarlama ve Analiz Araçları altındaki Facebook Conversion API satırında Bağla'ya tıklanır; form Facebook CAPI Token, Pixel ID, Katalog Ürün ID Tipi ve isteğe bağlı Test Kodu alanlarını içerir. Sayfa anahtarın ve Piksel Kimliği'nin aynı piksele ait olması gerektiğini, katalog ürün kimliği türünün Facebook kataloğundakiyle (ör. stok kodu) aynı seçilmesi gerektiğini ve piksel ile CAPI birlikte çalışınca Facebook'un iki kaydı eşleştirip tek olay saydığını yazar; hangi tekilleştirme anahtarının kullanıldığını yazmaz.
- **Sipariş Takibi & Dönüşüm Kodu.** [Bu alanın sayfasına](https://www.ideasoft.com.tr/yardim/siparis-takibi-donusum-kodu/) göre eklenen kod yalnız siparişin tamamlandığı sayfada çalışır ve kodda `{orderId}`, `{total}`, `{tax}`, `{cargo}`, ürün değişkenleri ve `{orderCouponCode}` gibi yer tutucular kullanılabilir; örnekler para birimini `'TRY'` olarak yazar. Menü yolu iki yardım sayfasında farklı anlatılıyor (SEO Ayarları ve Özel Script Kodları); kullanıcının panelinde alan adını ara.
- **Google Ads satın alma dönüşümü.** [Google Ads sipariş dönüşümü sayfasına](https://www.ideasoft.com.tr/yardim/google-ads-siparis-donusum-takibi/) göre genel Google etiketi "Site İzleme & Remarketing Kodu", satın alma olay kodu "Sipariş Takibi & Dönüşüm Kodu", sepete ekleme kodu "Ürün Takip Kodu" alanına eklenir; satın alma kodunda `transaction_id: '{orderId}'`, `value: {total}`, `currency: 'TRY'` kullanılır. Sayfa aynı Google etiketinin mağazaya birden fazla kez eklenmemesi gerektiğini de vurgular.
- **Sayfaların yazmadıkları:** sipariş tamamlama sayfasının kartlı ödemede onaydan sonra mı açıldığı, havale/EFT ve kapıda ödemeli siparişlerde açılıp açılmadığı, `{total}` değerinin KDV ve kargoyu içerip içermediği (ayrı `{tax}` ve `{cargo}` yer tutucuları var), çerez bandıyla bağlantı ve Gelişmiş Dönüşümler. Bunları IdeaSoft'a sor ve değer kararını bu yer tutucularla açıkça kur.

### T-Soft

T-Soft'un resmî uygulama mağazası T-Soft Apps'te doğrulananlar:

- **Meta Pikseli uygulaması.** [Uygulama sayfasına](https://tsoftapps.com/uygulama/9/facebook-pixel) göre T-Soft tarafından geliştirilir ve vitrindeki sayfa, kategori, arama ve ürün görüntüleme olaylarını, sepete ekleme, istek listesine ekleme, sipariş başlatma, ödeme bilgisi ve satın alma olaylarını, üyelik tamamlama olayını ve giriş yapmış üyeler için gelişmiş eşleştirme bilgisini gönderir. Conversions API ayrı bir uygulamadır; sayfaya göre iki uygulama aynı olay kimliğini paylaşır ve aynı olay iki kez sayılmaz. T-Soft Çerez Kullanım Uyarısı kuruluysa piksel, ziyaretçi pazarlama çerezlerine izin verene kadar izinsiz modda tutulabilir.
- **Google Global Site Etiketi uygulaması.** [Uygulama sayfasına](https://tsoftapps.com/uygulama/129/gtag) göre T-Soft tarafından geliştirilir; ürün listesi, ürün görüntüleme, sepet, ödeme adımları ve satın alma olaylarını GA4'e gönderir, satın almaları dönüşüm kimliği ve etiketiyle Google Ads dönüşümü olarak bildirir, satın almayı sipariş numarası, vergi, kargo ve kuponla gönderir, isteğe bağlı olarak giriş yapmış üyenin bilgilerini gelişmiş dönüşümler için iletir. T-Soft Çerez Kullanım Uyarısı kuruluysa Google izin modu ziyaretçinin çerez tercihine göre ayarlanabilir.
- **Sayfaların yazmadıkları:** satın almanın ödeme onayından sonra mı gönderildiği, havale/EFT ve kapıda ödemede ne olduğu, değerin KDV ve kargoyu içerip içermediği ve Google tarafında sunucu tarafı gönderim. T-Soft'un [yardım merkezine](https://help.tsoft.com.tr/) bak veya destek ekibine sor. Bu uygulamalar kuruluyken aynı kimlikleri GTM'ye de ekleme.

### Shopify'ı Türkiye'den kullanmak

- **Ödeme.** Shopify'ın [desteklenen ülkeler listesinde](https://help.shopify.com/en/manual/payments/shopify-payments/supported-countries) (İngilizce) Türkiye yok; yani Türkiye'deki bir Shopify mağazası Shopify Payments yerine üçüncü taraf bir ödeme sağlayıcısı kullanır. iyzico'nun resmî bir [Shopify rehberi](https://docs.iyzico.com/en/platforms/shopify) (İngilizce) ve Shopify App Store'da iyzico tarafından yayımlanan bir ödeme uygulaması vardır. Başka bir sağlayıcı kullanılıyorsa onun resmî belgesine bak.
- **Satın alma anı.** Shopify'ın [checkout_completed belgesine](https://shopify.dev/docs/api/web-pixels-api/standard-events/checkout_completed) (İngilizce) göre olay her ödeme için bir kez, genellikle Teşekkürler sayfasında tetiklenir; satın alma sonrası teklif (upsell) varsa ilk teklif sayfasında tetiklenir ve tetiklenmesi gereken sayfa yüklenemezse hiç tetiklenmez. Belge ödeme sağlayıcısının sayfasına yönlenen ödemeleri ayrıca anlatmıyor; iyzico veya başka bir sağlayıcıyla test modunda bir sipariş verip olayın ödeme onayından sonra ve tek kez geldiğini doğrula.
- **Para birimi.** Mağaza para birimi TL ise platformlara `TRY` gider; Shopify Markets ile başka para birimlerinde satış yapılıyorsa her göndericinin alışverişçinin para birimini mi mağaza para birimini mi gönderdiğini kontrol et.
- Geri kalan her şey aşağıdaki Shopify bölümündeki gibidir.

### Altyapıya sorulacaklar

Resmî sayfası bir konuyu yazmıyorsa altyapının destek ekibine (veya panel içi yardıma) bunları sor; cevapları "bildirildi" olarak kaydet:

1. Panelde hangi entegrasyon alanları var: GA4, Google Ads, Meta Pixel, Meta Conversions API, TikTok, Google Tag Manager, özel kod alanları?
2. Her entegrasyon hangi olayları, hangi adlarla gönderiyor (GA4 e-ticaret olay adları mı, Meta standart olayları mı)?
3. Satın alma olayı ne zaman gidiyor: sipariş oluşunca mı, PayTR/iyzico ödeme onayından sonra mı, sunucudan mı? Havale/EFT ve kapıda ödemeli siparişlerde?
4. Teşekkür sayfası yenilenince, geri tuşuyla dönülünce veya 3D Secure dönüşünde satın alma yeniden gönderiliyor mu?
5. `transaction_id` sipariş numarası mı? Piksel ve CAPI aynı `event_id`'yi mi kullanıyor?
6. Değer KDV dâhil mi, kargo dâhil mi, kupon düşülmüş mü, taksit vade farkı ekli mi? Para birimi `TRY` mi, çok dövizli satışta hangisi?
7. Ürün kimliği olarak ne gönderiliyor (stok kodu, ürün kimliği, varyant kimliği) ve ürün feed'i ile katalog aynı türü mü kullanıyor?
8. Panel etiketleri altyapının çerez bandına bağlı mı; Google Consent Mode sinyali gönderiliyor mu; onay vermeyen ziyaretçide sunucu tarafı olay gidiyor mu?
9. Sunucu tarafı gönderim varsa veri hangi ülkede işleniyor ve erişim anahtarı nerede saklanıyor?
10. İptal ve iadelerde GA4 `refund` veya Google Ads dönüşüm düzeltmesi gönderiliyor mu?
11. Özel kod alanları hangi sayfalarda çalışıyor ve hangi yer tutucular (sipariş numarası, tutar, vergi, kargo) kullanılabiliyor?
12. Tema ve altyapı güncellemeleri nerede duyuruluyor? ("Birden duran" takibi tarihlemek için.)

## Shopify

### Kullanımdan kaldırma takvimi (her denetimde önce buna bak)

Shopify, insanların on yıl boyunca takip kodu yapıştırdığı yerleri kaldırdı. Shopify'ın [sipariş durumu betik etiketleri belgesine](https://shopify.dev/docs/apps/build/online-store/script-tag-deprecation/order-status) (İngilizce) göre:

| Tarih | Ne durdu |
|---|---|
| 1 Şubat 2025 | Uygulamalar sipariş durumu sayfasını (veya hepsini) kapsayan betik etiketleri artık oluşturamaz |
| 28 Ağustos 2025 | **Plus mağazalarında** betik etiketleri Sipariş durumu sayfasında çalışmayı bıraktı |
| **26 Ağustos 2026** | Aynı durma **diğer tüm mağazalar** için |
| 1 Mart 2027 | Tüm sayfaları kapsayan betik etiketleri mağaza vitrininde bu tarihe kadar çalışır (sonraki dalga) |

Orijinal pakete göre (Eylül 2026'da Shopify'ın geliştirici belgeleriyle kontrol edildi) Teşekkürler ve Sipariş durumu sayfalarındaki Additional Scripts alanı da aynı tarihlerde durdu ve geçişi yapmamış mağazalar otomatik yükseltmeyle geçirildi; ayrıca 1 Ekim 2026'dan itibaren uygulamalar mağaza vitrini betik etiketleri oluşturamaz veya güncelleyemez (mevcutlar 1 Mart 2027'ye kadar çalışır). Bu ikisini yukarıdaki belgede doğrulayamadık; güncel Shopify belgesiyle kontrol et.

Arıza sessizdir. Ödeme çalışır, teşekkür sayfası görünür; yalnız etiketler gitmiştir. **Takibi Ağustos 2026 sonunda "birden duran" her Shopify mağazası başka her şeyden önce bunun için kontrol edilmelidir.** Bir dakikalık kontrol: kaybolan etiket ödeme sayfasının Additional Scripts alanında mıydı, yoksa sipariş sayfalarını özelleştiren bir uygulamadan mı geliyordu? İnternetteki takip rehberlerinin çoğu hâlâ ölü yöntemi öğretir; yakın tarihli görünen bir rehberi izleyen kullanıcı bugün zaten bozuk bir kurulum yapabilir.

### Şu an ne çalışıyor

- **Önce hazır kanallar.** Orijinal pakete göre Google & YouTube kanalı Google etiketini kurar, satın alma dönüşüm takibini yapılandırır ve ödeme verisinin karmasıyla Gelişmiş Dönüşümler gönderir. Satın almalar (yalnız "Checkout completed") ayrıca Google'ın Data Manager'ı üzerinden sunucudan sunucuya aktarılır, etiketle tekilleştirilir ve aktarım uygulamayla otomatik açılır. Facebook & Instagram kanalı "Enhanced" veya "Maximum" veri paylaşımı ayarında satın almaları CAPI ile sunucudan gönderir. Hedefleri Google Ads ve Meta olan bir mağaza için bu eksiksiz, ücretsiz ve Shopify'ın bakımını yaptığı bir yoldur; dürüst öneri onunla başlamaktır. Türkiye'deki mağazada veri paylaşımı ayarını yükseltmeden önce KVKK açısından değerlendir (SKILL.md, KVKK bölümü). Diğer seçenekler ve üçüncü taraf bir aracın ücretini ne zaman hak ettiği (başka hedefler, huni derinliği, parametre kontrolü, ajansın çoklu mağaza ihtiyaçları) için [sunucu-tarafi.md](sunucu-tarafi.md).
- **Geri kalan her şey için web pikselleri.** Özel pikseller yönetim panelinde Ayarlar, sonra Müşteri etkinlikleri (Customer events) altında eklenir ve standart olaylara abone olur (`page_viewed`, `product_viewed`, `product_added_to_cart`, `checkout_started`, `checkout_completed`). Uygulamalar uygulama piksellerini aynı API üzerinden gönderir. Orijinal pakete göre kendi takip kodunu ödeme sayfası ve sipariş sayfaları boyunca çalıştırmanın desteklenen tek yolu budur.
- **Hata ayıklamadan önce korumalı alanı (sandbox) bil.** Pikseller korumalı alanda çalışır (özel pikseller gevşek, uygulama pikselleri sıkı bir korumalı alanda), tarayıcı API'lerine erişim denetimlidir. Tam sayfa erişimi varsayan betikler bir pikselin içinde temada olduğundan farklı davranabilir. Bir etiket pikselde yanlış davranıyorsa etiketin yanlış olduğunu varsaymadan önce platformun piksele özgü kurulum belgesine bak.
- **Ödeme olaylarına güvenilir.** `checkout_completed` platformun kendi sipariş akışında tetiklenir; "onaylanmış başarıda tetikle" kuralı yapısı gereği sağlanır ve lead toplamadaki başarıyı çıkarma sorunu burada yoktur. Türkiye'de tek ek kontrol, yukarıdaki üçüncü taraf ödeme sağlayıcısıyla test siparişidir.

### Bir Shopify mağazasını denetlemek

1. Bozulmayı yukarıdaki takvimle tarihle.
2. Göndericilerin envanterini çıkar: bağlı hazır kanallar, kurulu uygulama pikselleri, tanımlı özel pikseller, eski tema kodu. Shopify'da fazla sayım neredeyse her zaman bunlardan ikisinin aynı satın alma için tekilleştirmesiz tetiklenmesidir.
3. Gönderici başına değer ayarlarını kontrol et (KDV ve kargo dâhil mi hariç mi, alışverişçinin para birimi mi mağaza para birimi mi).
4. Politika izin veriyorsa ödeme sağlayıcısının test modunda veya gerçek düşük tutarlı bir test siparişiyle doğrula ve sonra iade et (iadenin Meta'ya ulaşmayacağını not ederek).

## WooCommerce ve WordPress

### İki ödeme sayfası, iki davranış

WooCommerce şu an iki ödeme sayfası mimarisiyle geliyor ve takip tavsiyesi mağazanın hangisini çalıştırdığına göre ayrılmalıdır. Klasik kısa kod (shortcode) ödeme sayfası PHP şablonlarıyla oluşur ve on yıllık eklentilerin dayandığı kancaları ve jQuery olaylarını tetikler. Blocks ödeme sayfası (orijinal pakete göre WooCommerce 8.3'ten beri yeni kurulumlarda varsayılan) React ile oluşur ve bunların çoğunu tetiklemez; bu da eski takip eklentilerini ve elle yazılmış jQuery dinleyicilerini sessizce bozar. Ödeme sayfasını yenileyip takibini kaybeden bir mağaza genellikle bu çizgiyi geçmiştir.

Sürüm değişiklikleri burada da önemlidir. Orijinal pakete göre WooCommerce 10.9 (23 Haziran 2026) Store API taslak sipariş oluşturmayı siparişi verme anına yaklaştırdı. WooCommerce'in notları bunun bir şeyi bozduğunu söylemiyor, ama ödeme sırasında siparişin erken var olmasını bekleyen bir entegrasyon onu kaçırabilir (çıkarım). Bir WooCommerce sitesinin takibi durduğunda o hafta neyin güncellendiğini sor; cevap çoğu zaman sürüm notlarındadır.

### Şu an ne çalışıyor

- **Sayfaya değil siparişe bağlan.** Sunucu tarafı sipariş kancaları (`woocommerce_payment_complete` ve sayfa tarafı tamamlayıcısı olarak `woocommerce_thankyou`) hangi ödeme sayfası oluşursa oluşsun tetiklenir. Bunlara bağlı her şey iki mimaride de ve her ön yüz yenilemesinde ayakta kalır. Bu, sipariş kaydını okumanın en saf biçimidir. Türkiye'de: iyzico veya PayTR eklentisinin ödeme bildirimini işledikten sonra siparişi "ödendi" yapıp yapmadığını (yani `woocommerce_payment_complete`'in onaydan sonra tetiklenip tetiklenmediğini) eklentinin belgesinden veya bir test ödemesiyle doğrula. Havale/EFT ve kapıda ödemede sipariş "beklemede" veya "işleniyor" durumunda kalır; satın almayı hangi durumda sayacağını belirle.
- **Teşekkür sayfasını koru.** Teşekkür adresi yenilenir, yer imine eklenir, yeniden ziyaret edilir. Üretim düzeyindeki kalıp, bir sipariş için takip ilk kez tetiklendiğinde sipariş meta verisine bir "takip edildi" işareti yazmak ve yeniden tetiklemeden önce onu kontrol etmektir; böylece her sipariş tam bir kez sayılır. Böyle bir koruması olmayan her teşekkür sayfası tabanlı etiket fazla sayar. 3D Secure dönüşünde sayfa POST ile yeniden yüklenebildiği için Türkiye'de bu koruma zorunludur.
- **Eklenti yolu.** Google ve Meta için resmî platform eklentileri vardır; bağımsız eklentiler (Conversion Bridge, WooCommerce, Easy Digital Downloads ve onlarca form ve üyelik eklentisini kapsayan güncel bir çoklu entegrasyon örneğidir) WordPress ekosisteminde algılamayı ve gönderimi üstlenir. Sunucu tarafı kapsam eklentiden eklentiye değişir ve sürümler arasında kayar; bu yüzden bir eklentinin sunucu tarafında gerçekten ne gönderdiğini varsaymak yerine güncel belgesinden doğrula. Eklentinin gönderdiği her şeye aynı sipariş kancası ve tekilleştirme kuralları uygulanır. Eklentinin çerez bandı eklentisiyle (onay) uyumlu olup olmadığını da kontrol et.
- **Önbellek gerçek bir arıza biçimidir.** Agresif sayfa önbelleği, dinamik takibi bozan bayat ödeme ve teşekkür sayfası işaretlemesi sunabilir. Takip oturum açıkken çalışıp oturum kapalıyken başarısız oluyorsa önbellekten şüphelen.
- **Easy Digital Downloads** aynı yapıyı kendi kancalarıyla izler (sipariş yaşam döngüsü için `edd_update_payment_status`, iadeler için `edd_refund_order`).

### Bir WooCommerce mağazasını denetlemek

1. Hangi ödeme sayfası, klasik mi Blocks mu? Sonraki her şey buna bağlıdır.
2. Yakın zamanda ne güncellendi (WooCommerce çekirdeği, takip eklentisi, tema, ödeme eklentisi)?
3. Satın alma olayı nereden çıkıyor: sayfa şablonu, eklenti veya sipariş kancası? Sayfa kaynaklı takip çift tetiklenme ve önbellek kontrollerini alır; kanca kaynaklı takip çoğunlukla tekilleştirme ve değer kontrolleri ister.
4. Shopify'daki gibi gönderici envanteri ve değer kontrolleri.

## Diğer altyapılar, kısaca

- **BigCommerce, Squarespace Commerce, Wix Stores** ve benzeri barındırılan sepetler, ne kadar betik erişimi ve hangi hazır entegrasyonları sundukları bakımından farklıdır ve ayrıntıları bu dosyanın dondurmaya çalışmayacağı kadar sık değişir. Yukarıdaki ortak mekanikleri uygula (platformun sunduğu sipariş onaylandı anını belirle, göndericilerin envanterini çıkar, tekilleştir, değeri doğrula), platformun desteklediği takip yüzeyi için güncel belgesine bak ve "piksel kimliğini yapıştır" alanlarını tüm olağan kayıplarıyla tarayıcı tarafı say. Türk altyapıları için yukarıdaki "Altyapıya sorulacaklar" listesi bu platformlar için de işe yarar.
- **Özel yazılım mağazalar** en zor değil en temiz durumdur. Arka uç siparişi zaten bilir; dönüşümleri ödeme kuruluşunun bildirim işleyicisinden (PayTR Bildirim URL'si, iyzico Auth 3DS cevabı, Ödeme Formu sonuç sorgusu veya webhook; [donusum-anlari.md](donusum-anlari.md), 4.1) ya da sipariş onayı işleyicisinden platform API'leri veya sunucu tarafı bir kapsayıcı ([sunucu-tarafi.md](sunucu-tarafi.md)) üzerinden gönder, açılışta yakalanan tıklama kimliklerini ekle ve aynı zamanda tetiklenen her tarayıcı pikseline karşı tekilleştir. "Onaylanmış başarıda tetikle" kuralını sağlamak kolaydır ve arada hiçbir altyapı yoktur.
