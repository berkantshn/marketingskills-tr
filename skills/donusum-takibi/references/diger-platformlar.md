# LinkedIn, TikTok, Microsoft ve diğerleri

## A bölümü: sıfırdan kurulum

İçindekiler:
1. Başlamadan önce (üçü için de geçerli)
2. LinkedIn Ads (Insight Tag ve dönüşüm kuralları)
3. Microsoft Ads (UET etiketi ve dönüşüm hedefleri)
4. TikTok Ads (piksel ve form olayları)
5. Doğrulama ve sık arızalar

Başlamadan önce. Kullanıcının reklam hesaplarına genellikle giriş yapamazsın; bu yüzden hesap adımları yönlendirmeyle yürür. Tam tıklamaları ver ve ne gördüklerini sor. Web sitesi ve GTM adımlarını erişimin varsa kendin yapabilirsin. Dönüşüm anları bu skill'in, gerçek gönderim anında standart dataLayer olayları gönderen algılama kodlarından gelir. Adlar [`../assets/gtm-recipes/event-map.json`](../assets/gtm-recipes/event-map.json) ve [`../assets/snippets/README.md`](../assets/snippets/README.md) içindedir (örneğin Typeform `typeform_form_submitted` gönderir). Arayüz adları İngilizce arayüze göredir, gerektiğinde Türkçe karşılığı yanında; kullanıcının ekranı farklıysa yolu sırayla izle ve ne gördüğünü sor.

Beklentiyi baştan bir kez kur. Kusursuz bir tarayıcı tarafı kurulum bile kitleye göre genellikle dönüşümlerin %10-30'unu reklam engelleyicilere, Safari çerez sınırlarına ve tarayıcının reklam tıklamasına bağlayamadığı cihazlar arası yolculuklara kaybeder. Bkz. [rakam-farklari.md](rakam-farklari.md).

Türkiye'de iki ortak şart her platform için geçerlidir:

- **Onay.** LinkedIn Insight Tag, TikTok Pixel ve Microsoft UET reklam etiketleridir; ziyaretçi çerez bandında reklam çerezlerine onay vermeden çalışmamalıdır (SKILL.md, KVKK bölümü; ayrıntı `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`, hukuki tavsiye değildir). GTM'de bu etiketlerin yerleşik onay kontrolü yoktur; her birine "ek onay kontrolü" olarak `ad_storage` ekle veya bandın onay olayına bağla.
- **Değer ve para birimi.** Satın alma veya değerli lead gönderiyorsan para birimini açıkça yaz (`TRY`), tutarı sayı olarak gönder ve KDV/kargo kararını diğer platformlarla aynı tut. Her platformun desteklenen para birimleri listesinde `TRY` olduğunu güncel belgesinden kontrol et.

### LinkedIn Ads

LinkedIn menü adlarını kademeli olarak değiştiriyor. Yeni hesaplar sol menüde Data, eskiler Analyze gösterir. Kullanıcı bir ekranı birinin altında bulamazsa ötekine baksın. LinkedIn reklamları çoğu zaman B2B kampanyalarında anlam taşır; tüketiciye satan bir mağazada önce orada gerçekten kampanya çalışıp çalışmadığını sor.

**1. adım: Insight Tag'i oluştur**
- Amaç. Site geneli etiketi ve onun İş Ortağı Kimliği'ni (Partner ID) üretmek.
- Yap. Campaign Manager'da kullanıcıdan sol menüde Data'ya, sonra Signals Manager'a tıklamasını, Sources catalog bölümüne inip Insight Tag'e tıklamasını iste (eski hesaplarda Analyze, sonra Insight Tag). Sonra İş Ortağı Kimliği'ni almak için "I will use a tag manager" ya da kodun tamamını almak için "I will install the tag myself" seçeneğini seçsinler. İş Ortağı Kimliği'ni veya kodu sana yapıştırmalarını iste.
- Beklenen. Kısa sayısal bir İş Ortağı Kimliği ya da `_linkedin_partner_id` içeren bir kod bloğu.
- Hata olursa. Ne Data ne Analyze seçeneği gösteriyorsa kullanıcının Campaign Manager rolü fazla sınırlıdır (Account Manager veya üstü gerekir). Zaten bir etiket varsa onu kullan. Bir sayfada yalnız 1 Insight Tag çalışabilir.

**2. adım: Etiketi kur**
- Amaç. Insight Tag'i her sayfada yüklemek.
- Yap. GTM ile, LinkedIn Insight topluluk şablonunu (veya tam kodlu bir Özel HTML etiketini) kullanarak yeni bir etiket oluştur, İş Ortağı Kimliği'ni gir, onay ayarını ekle, tetikleyiciyi Tüm Sayfalar yap, sonra Gönder ve Yayımla. GTM olmadan, tam kodu her sayfada sitenin genel alt bilgisine, kapanış body etiketinin hemen önüne yapıştır ve çerez bandının kod engelleme özelliğine bağla.
- Beklenen. Onaydan sonra herhangi bir sayfada Ağ sekmesi snap.licdn.com ve px.ads.linkedin.com/collect isteklerini gösterir.
- Hata olursa. Yalnız açılış sayfasına kurulursa yeniden pazarlama ve sayfa tabanlı dönüşümler geri kalan her şeyi sessizce kaçırır; site geneli olmalıdır. İstekler hiç görünmüyorsa bir çerez bandı veya içerik engelleyici snap.licdn.com'u durduruyordur.

**3. adım: Dönüşüm kuralını oluştur**
- Amaç. LinkedIn'e neyin lead sayılacağını söylemek.
- Yap. Kullanıcıdan Analyze'a, sonra Conversion tracking'e (bazı hesaplarda Data veya Measurement altında) ve Create conversion'a tıklamasını iste. Ad versin, tür olarak Lead'i seçsin ve nasıl algılanacağını seçsin. Olaya özel bir dönüşümü veya teşekkür sayfası adresiyle eşleşen bir sayfa yükleme kuralını tercih et. Adres kuralıysa `/tesekkurler` gibi kararlı bir yol parçasında "contains" (içerir) seç. Exact match (tam eşleşme) kullanma. LinkedIn açılış adreslerine kendi parametrelerini (`li_fat_id` dâhil) ekler ve tam eşleşme kuralları bunlarda kırılır.
- Beklenen. Yeni kural Conversion tracking'de listelenir.
- Hata olursa. Tam eşleşme kuralları, geri kalan her şey çalışsa bile hiçbir şey kaydetmez; bu, LinkedIn'e özgü en büyük arızadır. "contains /tesekkurler" alt sayfalarla da eşleşir; bu yüzden çift sayan çakışan kurallara bak.

**4. adım: Kuralı kampanyalarla ilişkilendir**
- Amaç. Dönüşümlerin gerçekten kaydedilmesini sağlamak. LinkedIn'in kritik tuzağı budur.
- Yap. Oluşturma akışının son adımında, Create'e tıklamadan önce dönüşümün uygulanacağı kampanyaları işaretle. Mevcut kurallarda dönüşümü aç ve ilişkili kampanyalarını düzenle.
- Beklenen. Dönüşümün satırı 1 veya daha fazla ilişkili kampanya gösterir.
- Hata olursa. Kampanya ilişkisi olmayan bir kural hiçbir uyarı vermeden sonsuza dek hiçbir şey kaydetmez. LinkedIn'in [Conversions API belgesi](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/ads-reporting/conversions-api) (İngilizce) de dönüşümlerin yalnız ilişkilendirildikleri kampanyalara atfedilebildiğini söyler. LinkedIn 0 dönüşüm gösterdiğinde önce ilişkilendirmeye bak.

Test gerçeği. Bir LinkedIn dönüşümünü yalnız gerçek bir reklam tıklaması üretebilir. Reklam önizlemeleri, doğrudan ziyaretler ve test gönderimleri asla sayılmaz. Gizli pencerede gerçek bir reklam tıklamasıyla, çerez bandında onay vererek test et ve görünmesi için 24 saate kadar bekle.

### Microsoft Ads

Microsoft Ads'in (Bing) Türkiye'deki payı için doğrulanmış bir oran yok; kullanıcı orada kampanya çalıştırıyorsa kur, çalıştırmıyorsa bu bölümü atla.

**1. adım: UET etiketini al**
- Amaç. Etiket kimliğini ve kodunu bulmak.
- Yap. Kullanıcıdan sol menüde Conversions'a, sonra UET tag'e tıklamasını iste (eski düzenlerde Tools, sonra Conversion tracking). Yeni hesaplarda genellikle otomatik oluşturulmuş bir etiket vardır. Action sütununda View tag'e tıklayarak kodu görsünler ve etiket kimliğini sana yapıştırsınlar.
- Beklenen. Sayısal bir etiket kimliği ve bat.bing.com/bat.js'e başvuran bir kod bloğu.
- Hata olursa. Listede etiket yoksa Create UET tag'e tıkla ve siteye göre adlandır. Birden çok etiket varsa hesabın hedeflerinin hangisini kullandığını doğrula ve yalnız onu kur.

**2. adım: Etiketi kur**
- Amaç. UET'yi teşekkür sayfası dâhil her sayfada yüklemek.
- Yap. GTM ile, yerleşik Microsoft Advertising Universal Event Tracking şablonuyla bir etiket oluştur, etiket kimliğini gir, Tüm Sayfalar'da tetikle, Gönder ve Yayımla. GTM olmadan, kodu sitenin genel başlığına yapıştır.
- Beklenen. Onaydan sonra Ağ sekmesi bat.bing.com/bat.js'in yüklendiğini ve bat.bing.com/action/0'a bir işaret (beacon) gittiğini gösterir.
- Hata olursa. Yalnız açılış sayfalarındaki etiket teşekkür sayfasını kaçırır; hedef adresi hedefleri asla tetiklenmez. Tema veya eklenti güncellemelerinin etiketi sessizce kaldırması yaygındır; site değişikliklerinden sonra yeniden kontrol et.

**3. adım: Bir dönüşüm hedefi oluştur**
- Amaç. Herhangi bir şeyin sayılmasını sağlamak. Microsoft'un 1 numaralı arızası, hedefi olmadan kurulmuş bir UET etiketidir; bir hedef olmadan hiçbir şey sayılmaz.
- Yap. Kullanıcıdan Conversions'a, sonra Conversion goals'a, sonra Create'e tıklamasını iste. Tür olarak Website'ı, sonra ya bir Destination URL hedefi (teşekkür sayfası) ya da bir Event hedefi seçsinler. Adres hedeflerinde `/tesekkurler` gibi kısa, kararlı bir parçayla "Contains" kullan, asla Equals değil; sondaki eğik çizgiler, https türevleri ve eklenen parametreler tam eşleşmeleri bozar. Event hedeflerinde action ve category değerleri büyük-küçük harfe duyarlıdır ve `uetq.push` çağrısıyla birebir eşleşmelidir.
- Beklenen. Hedef önce Unverified (Doğrulanmamış) etiket durumuyla listelenir.
- Hata olursa. Oluşturulmuş ama günlerce Unverified'da takılı bir hedef, etiketin hiç tetiklenmediği anlamına gelir (2. adıma dön). Çalışan bir etiketle "No recent conversions" genellikle adres kuralının gerçek teşekkür adresiyle eşleşmediğini gösterir; karakter karakter karşılaştır.

**4. adım: Lead anını tetikle ve doğrula**
- Amaç. Dönüşüm olayını göndermek ve kurulumu kanıtlamak.
- Yap. Hedef adresi hedefinde, form teşekkür sayfasına yönlendiriyorsa başka bir şey gerekmez. Aksi hâlde [`../assets/gtm-recipes/event-map.json`](../assets/gtm-recipes/event-map.json) içindeki standart dataLayer olayında, `window.uetq = window.uetq || []; uetq.push('event', 'submit_lead_form', {});` içeren bir GTM Özel HTML etiketiyle özel bir olay tetikle ve bu action dizesiyle birebir eşleşen bir Event hedefi oluştur. Sonra UET Tag Helper Chrome eklentisini kur, siteyi yükle ve eklentiyi aç.
- Beklenen. UET Tag Helper "This UET tag is set up correctly" bildirir ve bir test gönderimi eklentide özel olayı artı bir bat.bing.com/action/0 isteği gösterir.
- Hata olursa. Eklenti gerçek zamanlıdır ama hedef durumu arayüzü 24 saate kadar geride kalır; eklenti yeşilken geride kalan bir panele panik yapma. Olay tetikleniyor ama hedef 0'da kalıyorsa genellikle gönderim ile hedef arasında büyük-küçük harf uyuşmazlığı vardır.

### TikTok Ads

**1. adım: Pikseli oluştur**
- Amaç. Web veri kaynağını oluşturmak ve piksel kimliğini almak.
- Yap. Kullanıcıdan TikTok Ads Manager'ı açmasını, Tools'a, sonra Events Manager'a gitmesini iste. Connect Data Source'a tıklasın, Web'i seçsin, web sitesi adresini girsin ve Manual Setup'ı seçsin (iş ortağı entegrasyonunu değil). Pikseli oluşturup adlandırsınlar, sonra piksel kimliğini ve kodu sana yapıştırsınlar.
- Beklenen. Events Manager'da kimliği ve analytics.tiktok.com'a başvuran kurulum koduyla listelenen bir piksel.
- Hata olursa. Sitenin platformu listede yokken iş ortağı entegrasyonu akışını seçmek çıkmaza girer. Geri çık ve Manual Setup'ı kullan. Zaten var olan bir piksel kopyalanmamalı, kullanılmalıdır. Türk altyapısının panelinde TikTok alanı varsa önce orada hangi kimliğin girili olduğuna bak.

**2. adım: Temel kodu kur**
- Amaç. Pikseli site genelinde, sayfanın başlarında yüklemek.
- Yap. GTM ile, topluluk galerisindeki resmî TikTok Pixel şablonunu piksel kimliğiyle kullan, onay ayarını ekle, Tüm Sayfalar'da tetikle, Gönder ve Yayımla. GTM olmadan, kodu sitenin genel başlığının yukarılarına yapıştır ve çerez bandına bağla.
- Beklenen. Onaydan sonra Ağ sekmesi her sayfada analytics.tiktok.com'un yüklendiğini gösterir.
- Hata olursa. Betik geç yüklendiğinde TikTok "code not installed in header" uyarısı verir ve kuyruktaki olaylar düşer. Başlıkta yukarı taşı. Hiç istek yoksa bir çerez bandı veya engelleyici vardır.

**3. adım: Form olayını tetikle**
- Amaç. Lead anını bildirmek. Bu skill'in tarifleri `SubmitForm` gönderir. TikTok'un [güncellenen standart olaylar rehberine](https://ads.tiktok.com/help/article/how-to-adopt-tiktoks-updated-standard-events?lang=en) (İngilizce) göre `SubmitForm`'un yeni adı `Lead`, `CompletePayment`'ın yeni adı `Purchase`'tır; eski adlar arka uçta otomatik dönüştürülür ve süresiz desteklenir, yeni kurulumlar için yeni adlar önerilir. `ClickButton` ve `PlaceAnOrder` ise kullanımdan kalkıyor (2027'de kapanacak). Hesap kayıtları için `CompleteRegistration` kullan.
- Yap. GTM'de `event-map.json` içindeki standart dataLayer olayı için bir Özel Olay tetikleyicisi oluştur ve `ttq.track('SubmitForm');` içeren bir betikli Özel HTML etiketi ekle (yeni kurulumda `ttq.track('Lead');` de olur; ikisinden birini seç, ikisini birden gönderme). GTM olmadan, [meta.md](meta.md) içinde gösterilen aynı dataLayer izleyicisi kalıbını (7. adım, küçük dataLayer izleyicisi) `fbq` yerine `ttq.track('SubmitForm')` çağırarak kullan.
- Beklenen. Bir test gönderiminde, olayı taşıyan bir analytics.tiktok.com isteği.
- Hata olursa. Olay adı yazım hataları veya eski adlar sessizce hiçbir şey kaydetmez; adı tam olarak kopyala. Etiket tetikleniyor ama TikTok'a hiçbir şey ulaşmıyorsa temel kod olay tetiklendikten sonra yüklenmiştir.
- **E-ticaret.** Satın almada `ttq.track('Purchase', { value: 1249.90, currency: 'TRY', content_id: 'URUN-123' }, { event_id: 'SIPARIS-10045' });` biçimini kullan ve yalnız PayTR/iyzico ödeme onayından sonra gönder ([donusum-anlari.md](donusum-anlari.md), 4.1). Altyapının panel entegrasyonu zaten gönderiyorsa ikinci bir gönderici ekleme.

**4. adım: Test et**
- Amaç. Olayların TikTok'a ulaştığını doğrulamak.
- Yap. Kullanıcıdan Events Manager'ı açmasını, pikseli seçmesini ve siteyi yükleyip bir test kaydı gönderirken Test Events özelliğini kullanmasını iste. TikTok Pixel Helper Chrome eklentisi sayfa düzeyinde bir okuma verir; Diagnostics sekmesi kurulum uyarılarını gösterir.
- Beklenen. Yüklemede Pageview, sonra her gönderimde bir kez SubmitForm (veya Lead), Diagnostics uyarısı yok.
- Hata olursa. Olaylar Pixel Helper'da görünüyor ama Events Manager'da görünmüyorsa genellikle piksel kimliği yanlıştır. Yinelenen olay satırları olay etiketinin 2 kurulumu demektir.

Lead kalitesi notu. TikTok, potansiyel müşteri kampanyaları için pikseli Events API ile eşleştirmeyi güçlü biçimde öne çıkarır ve bu anahtarlar ve karma işlemleriyle sunucu tarafı bir iştir, yapıştırılacak bir kod değil. Kullanıcı isterse [sunucu-tarafi.md](sunucu-tarafi.md) üzerinden yürüt.

### Doğrulama

Hepsi gözlenebilir, platform bazında:

- LinkedIn. Insight Tag gerçek trafikten sonra Signals Manager'da etkin görünür (24 saate kadar bekle). Dönüşüm kuralı ilişkili kampanyaları listeler. Gerçek bir reklam tıklaması ve ardından bir test gönderimi 24 saat içinde Campaign Manager'da görünür.
- Microsoft. UET Tag Helper her önemli sayfada yeşil gösterir. Bir gönderim bir bat.bing.com/action/0 isteği üretir. Hedefin durumu ilk gerçek dönüşümden sonra Unverified'dan Recording'e geçer.
- TikTok. Test Events her gönderimde tam 1 SubmitForm (veya Lead) gösterir, Pixel Helper doğru piksel kimliğini bildirir ve Diagnostics başlık veya kapsam uyarısı göstermez.
- Hepsi. Çerez bandında reddettiğinde hiçbir reklam etiketi isteği gitmez.

### Sık arızalar

Bir kontrol başarısız olursa veya rakamlar sonra yanlış görünürse bu dosyanın B bölümündeki platform bazlı arıza kataloglarına göre teşhis et (LinkedIn L1-L8, Microsoft B1-B9, TikTok T1-T10, ayrıca platformlar arası özet tablo).

## B bölümü: teşhis referansı

Orijinal paketin uygulayıcı derlemesidir; resmî belgeyle doğrulananların adresi satır içinde verilmiştir, diğerlerini güncel belgeyle kontrol et.

### LinkedIn teşhisi

#### Insight Tag anatomisi
- `_linkedin_partner_id = "1234567"` değişkeni; betik `snap.licdn.com/li.lms-analytics/insight.min.js`
- Noscript: `px.ads.linkedin.com/collect/?pid=<id>&fmt=gif`
- Olay dönüşümleri: `window.lintrk('track', { conversion_id: 12345678 })`
- Konsol: `window._linkedin_data_partner_ids`, `typeof window.lintrk`

#### Tıklama kimliği
- Enhanced Conversion Tracking açıkken (yeni etiketlerde varsayılan açık) `li_fat_id` eklenir; birinci taraf `li_fat_id` çerezinde 30 gün saklanır. CAPI'de idType: `LINKEDIN_FIRST_PARTY_ADS_TRACKING_UUID`; karma e-postadan sonra en güçlü eşleşme anahtarı.
- Tarayıcı eşleşmesi aksi hâlde oturum açmış LinkedIn oturumuna (üçüncü taraf çerezler) bağlıdır; çerez engellemeyle kötüleşir, üye olmayan trafik hiç eşleşmez.

#### Arıza biçimleri
- **L1. Etiket kurulmamış/doğrulanmamış** (ÇOK YAYGIN)
- **L2. Yanlış iş ortağı kimliği veya conversion_id uyuşmazlığı** (YAYGIN)
- **L3. Dönüşüm kuralı adres eşleştirme yanlış yapılandırması** (ÇOK YAYGIN, LinkedIn'e özgü en büyük neden): "Exact", LinkedIn'in kendi `li_fat_id`'i DÂHİL eklenen parametrelerde kırılır; "Starts with" + protokol http/https'te kırılır; etiket adres parametrelerinin SIRASINI DEĞİŞTİREBİLİR. Kararlı yol parçalarında "contains" kullan. Türkçe karakterli adreslerde (`/teşekkürler`) kodlanmış biçim (`%C5%9F`) eşleşmeyi bozabilir (çıkarım); yol adlarında ASCII tercih et.
- **L4. Dönüşüm bir kampanyaya bağlı değil** (YAYGIN, LinkedIn'e özgü): ilişkilendirilmemiş dönüşüm kuralları HİÇBİR ŞEY kaydetmez.
- **L5. Üye eşleşmesi bağımlılığı ve test tuzakları** (YAYGIN yanlış alarm): reklam önizleme tıklamaları asla dönüşmez; reklamveren hesabına giriş yapmışken test bastırılır; 2-24 saat gecikme. Gizli pencerede gerçek reklam tıklamasıyla test et; 24 saat bekle.
- **L6. Çakışan adres kurallarıyla çift sayım** (ARA SIRA): "contains /tesekkurler" alt sayfalarla da eşleşir.
- **L7. CSP / reklam engelleyici / yinelenen etiketler** (YAYGIN): CSP snap.licdn.com + px.ads.linkedin.com'a izin vermeli; sayfa başına yalnız BİR Insight Tag.
- **L8. SPA rota değişiklikleri takip edilmiyor** (YAYGIN): rota değişikliklerinde `window.lintrk('track')` çağır.

#### LinkedIn CAPI
LinkedIn'in [Conversions API belgesine](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/ads-reporting/conversions-api) (İngilizce) göre: önce bir dönüşüm kuralı oluşturulur, kampanyalarla ilişkilendirilir, sonra olaylar `/conversionEvents` uç noktasına gönderilir. Dönüşüm zamanı son 90 gün içinde olmalıdır. Kullanıcı tanımlayıcıları arasında `SHA256_EMAIL`, `LINKEDIN_FIRST_PARTY_ADS_TRACKING_UUID` (li_fat_id), IP adresi, ad-soyad, `externalIds` ve lead formu yanıtı vardır; güncel API sürümlerinde karma alınmış telefon (`SHA256_PHONE`, ülke koduyla, yalnız rakam) da eklenmiştir. Olayda bir `eventId` taşınır ve değer `conversionValue` içinde para birimi koduyla (`currencyCode`) gönderilir. Orijinal pakete göre küçük işletmeye uygun yol, Campaign Manager > Signals Manager > Direct API'den alınan süresi dolmayan bir anahtardır; Developer Portal yolu onaylı uygulama ve inceleme ister (yavaş). B2B gerçeği: kişisel ve iş e-postası uyuşmazlığı eşleşme oranlarını sınırlar (Türkiye'de de lead formlarında kişisel e-posta yaygındır). Resmî bir tarayıcı test eklentisi yok; Campaign Manager durumunu ve ağ kontrollerini kullan.

### TikTok teşhisi

#### Piksel anatomisi
- Global `ttq`; betik `analytics.tiktok.com/i18n/pixel/events.js`
- `ttq.load('<id>')`, `ttq.page()`, `ttq.track('SubmitForm'|'Lead'|'Contact'|'Purchase')`
- Gelişmiş eşleştirme: `ttq.identify({email, phone_number})`

#### Tıklama kimliği
- `ttclid` → birinci taraf `ttclid` çerezi. `_ttp` tarayıcı kimliği. Orijinal pakete göre TikTok piksel çerezleri 13 ayda dolar. Events API eşleşmesinde en güçlü sinyal ttclid, ikincisi `_ttp`. fbclid ile aynı silinme riskleri.

#### Arıza biçimleri
- **T1. Temel kod eksik / yanlış kimlik** (ÇOK YAYGIN)
- **T2. "Code not installed in header"** (YAYGIN): çok geç yükleniyor, kuyruktaki olaylar düşüyor
- **T3. Lead yanlış anda tetikleniyor / parametreler eksik** (YAYGIN): yönlendirme yarışı, GTM seçici sorunları
- **T4. "First-party cookies not found"** (ARA SIRA): piksel ayarlarında kapalı
- **T5. Gelişmiş Eşleştirme biçim hataları** (YAYGIN): e-posta küçük harf, telefon ülke koduyla uluslararası biçimde (`+905XXXXXXXXX`); aksi hâlde sessizce işe yaramaz
- **T6. Onay/reklam engelleyici bastırması** (ÇOK YAYGIN): kitleye göre genellikle %10-30 kayıp; onay reddi bunun üstüne eklenir ve kurtarılmaz
- **T7. Piksel ile Events API arasında tekilleştirme yanlış yapılandırılmış** (YAYGIN): TikTok'un [tekilleştirme belgesine](https://ads.tiktok.com/help/article/event-deduplication) (İngilizce) göre piksel ve Events API aynı piksel kimliği ve olay adıyla aynı `event_id`'yi paylaşmalıdır; ilk olaydan sonraki 48 saat içinde gelen yinelemeler ayıklanır. Sipariş numarası iyi bir `event_id`'dir.
- **T8. Events API kimlik doğrulama/yük arızaları** (YAYGIN): süresi dolmuş anahtar, bozuk zaman damgaları, karma alınmamış kişisel veri
- **T9. SPA gezinmesi takip edilmiyor** (YAYGIN): rota değişikliklerinde `ttq.page()` çağır
- **T10. Eski/yanlış yazılmış olay adları** (ARA SIRA)

#### Events API
Piksel kodu + kendi kendine alınan erişim anahtarı (LinkedIn'den kolay). `event_id` piksel ile aynı; e-posta küçük harfli SHA-256; telefon uluslararası biçimde SHA-256; ham IP + tarayıcı bilgisi; ttclid adresten/çerezden. Test araçları: TikTok Pixel Helper eklentisi, Test Events sekmesi, Diagnostics sekmesi. Erişim anahtarını koda yazma; ortam değişkeninde tut.

### Microsoft Ads (UET) teşhisi

#### UET anatomisi
- Betik `bat.bing.com/bat.js`; global kuyruk `window.uetq`; etiket kimliği `{ti:"XXXXXXXX"}`
- Özel olaylar: `window.uetq.push('event', 'action', {event_category, event_label, event_value})`; satın almada gelir ve para birimi parametrelerinin (`revenue_value`, `currency: 'TRY'`) güncel adını Microsoft belgesinden kontrol et
- İşaretler: `bat.bing.com/action/0?ti=...`

#### Tıklama kimliği
- MSCLKID otomatik etiketlemesi varsayılan açık (Settings > Account level options); `msclkid=` → birinci taraf `_uetmsclkid` çerezi (~90 gün); `_uetsid` oturum, `_uetvid` ziyaretçi (13 ay). Silinme riskleri: yönlendirmeler, alan adları arası (elle taşınmalı).

#### Arıza biçimleri
- **B1. "UET kurulu = dönüşümler takip ediliyor" yanılgısı** (ÇOK YAYGIN, Microsoft'un 1 numaralı arızası): UET yalnız ham etkinliği kaydeder; bir dönüşüm hedefi oluşturulana kadar HİÇBİR ŞEY sayılmaz.
- **B2. Hedef adresi hedefi hiç eşleşmiyor** (ÇOK YAYGIN): sondaki eğik çizgiler, http/https, büyük-küçük harf, .html, eklenen parametreler, Türkçe karakterlerin kodlanmış biçimi. "Contains" kullan.
- **B3. Hedef durumu çözücü**: Unverified (henüz etkinlik yok, 24 saat bekle) / Tag inactive (24 saattir istek yok) / InactiveDueToTagUnavailable (izin değişikliği) / No recent conversions (kural eşleşmiyor) / Recording. Arayüz 24 saate kadar geride kalır; UET Tag Helper gerçek zamanlıdır.
- **B4. Olay hedefinde büyük-küçük harf duyarlılığı** (YAYGIN): action/category/label eşleşmesi büyük-küçük harfe duyarlıdır.
- **B5. Etiket yalnız açılış sayfalarında / tema güncellemesiyle kaldırılmış** (YAYGIN): teşekkür dâhil site geneli olmalı.
- **B6. GTM yanlış yapılandırması** (YAYGIN)
- **B7. Onay modu açığı**: Microsoft'un [duyurusuna](https://about.ads.microsoft.com/en/blog/post/march-2025/providing-user-consent-signals-on-your-microsoft-campaigns-by-may-5-2025) (İngilizce) göre açık onay sinyali şartı 5 Mayıs 2025'ten beri Avrupa Ekonomik Alanı, Birleşik Krallık ve İsviçre'den gelen ziyaretçiler için uygulanıyor. Türkiye bu listede yok, ama Türkiye'de onay şartı KVKK'dan gelir; bu yüzden UET'yi onaya bağla. Orijinal pakete göre temel modda reddedilen dönüşümler TAMAMEN KAYBOLUR (Google'ın aksine modelleme yok) ve GTM kullanıcıları UET etiketinin "Consent settings" anahtarıyla Google Consent Mode'u devralabilir; bu açıkça etkinleştirilmelidir.
- **B8. Yinelenen UET etiketleri** (ARA SIRA)
- **B9. Hedefleri Google'dan ayarlamadan kopyalamak** (ARA SIRA): içe aktarılan kampanyalar çalışan takibi içe aktarmaz.

#### Sunucu tarafı
Orijinal pakete göre (Ekim 2026'da kontrol edildi) Microsoft'un bir Conversions API'si (UET CAPI) var. Mevcut olduğu yerde kendi kendine kurulur; anahtar UET etiketi ayarlarından alınır (etiketi düzenle, Use Conversions API'yi seç, sonra Copy Token), ama Microsoft'un yardım sayfası henüz her hesapta olmadığını söylüyor. `eventTime` değeri son 7 gün içinde olan web, CRM, çevrimdışı ve uygulama olaylarını, toplu gönderimde 1.000'e kadar alır. İkisi aynı etikette aynı `eventId` ve `eventName` gönderdiğinde UET'ye karşı tekilleştirir (UET'nin `event_id`'si). Aksi hâlde: CRM'e yakalanmış msclkid ile çevrimdışı dönüşüm aktarımları veya karma e-posta/telefonla UET gelişmiş dönüşümleri. Arıza: msclkid gizli alana hiç yakalanmamış veya otomatik etiketleme kapalı. Test: UET Tag Helper eklentisi (yeşil/sarı/kırmızı), bat.bing.com/action/0 istekleri, hedefin Tracking Status'u. Hesapta CAPI olup olmadığını güncel Microsoft belgesinden kontrol et.

### Platformlar arası özet

| | Meta | LinkedIn | TikTok | Microsoft |
|---|---|---|---|---|
| Betik sunucusu | connect.facebook.net | snap.licdn.com | analytics.tiktok.com | bat.bing.com |
| İşaret (beacon) | facebook.com/tr | px.ads.linkedin.com/collect | analytics.tiktok.com | bat.bing.com/action/0 |
| Global | fbq | lintrk, _linkedin_data_partner_ids | ttq | uetq |
| Tıklama kimliği → çerez | fbclid → _fbc (90 gün; ITP 24 saat/7 gün) | li_fat_id → li_fat_id (30 gün) | ttclid → ttclid (13 ay) | msclkid → _uetmsclkid (~90 gün) |
| Tarayıcı kimliği | _fbp (90 gün) | üye çerezleri (üçüncü taraf) | _ttp (13 ay) | _uetvid (13 ay) |
| Tekilleştirme anahtarı | event_name + event_id | Insight Tag ve CAPI'nin paylaştığı eventId, kaynak başına bir dönüşüm kuralı | event_id + ad, 48 saat | hedef düzeyi; CAPI'de eventId + eventName |
| Sunucu tarafı | CAPI (anahtar, karma em/ph, event_id) | CAPI (Direct API anahtarı, e-posta/li_fat_id) | Events API (anahtar, em/ph, ttclid) | Conversions API (UET etiketinden anahtar, henüz yayılıyor) veya msclkid ile çevrimdışı aktarım |
| Test aracı | Test Etkinlikleri + Meta Ads Data Advisor (eski adı Pixel Helper) | Yalnız Campaign Manager durumu | Test Events + Pixel Helper | UET Tag Helper |

Tablodaki çerez süreleri ve yaygınlık bilgisi orijinal paketin uygulayıcı derlemesidir; tekilleştirme satırının Meta, LinkedIn ve TikTok kısmı yukarıda bağlantısı verilen resmî belgelerle uyumludur.

Her denetimde evrensel kontroller: çerez bandı (kabul ve ret testi; reddedince hiçbir reklam isteği gitmemeli); kitleye göre genellikle %10-30 reklam engelleyici kaybı; işaretten önce yönlendirme yarışı; iframe yerleşimleri; SPA rotaları; temel etiketi olmayan teşekkür sayfası; yinelenen kurulumlar (Türk altyapılarında panel alanı + GTM); yanlış hesap/kimlik; adres kuralı uyuşmazlıkları; test hijyeni (gizli pencere, gerçek reklam tıklamaları, 24 saatlik gecikmeler).

Ana kaynaklar (orijinal paketin listesi, İngilizce): trackingplan.com meta pixel; watsspace.com tekilleştirme; niblin.com EMQ; ego-digital.io _fbc; measureschool.com; jonloomer.com AEM; bluefroganalytics.com LinkedIn; jacobfilipp.com LinkedIn; b2linked.com ep38; learn.microsoft.com LinkedIn CAPI + tıklama kimlikleri; benly.ai TikTok; admanage.ai TikTok helper; ads.tiktok.com çerezler; conversios.io UET; mbadv.agency Microsoft UET; help.ads.microsoft.com. Türkiye uyarlamasında eklenen resmî belgeler yukarıda satır içinde verilmiştir.
