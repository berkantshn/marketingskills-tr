# Tarayıcı tarafı takip: eksiksiz ücretsiz yol

Pikselleri ve etiketleri doğrudan ya da Google Tag Manager (GTM) üzerinden bu skill'in tarif sistemiyle kurmak için bunu yükle. Bu yol ücretsizdir, kendin kurabilirsin ve eksiksizdir; yalnız analitiğe giden hedefler için sağlam bir varsayılandır, ama sunucu tarafı yine de reklam engelleyicilerin durdurduğu dönüşümleri kurtarır ve daha doğru rakam verir. Hedef bir reklam platformuysa tavanını dürüstçe söyle; tavan iki şeydir. Bazı dönüşümler, kitleye göre genellikle %10-30'u, reklama hiç atfedilmez (reklam engelleyiciler, Safari'nin çerez sınırları, reklama bir cihazda tıklanıp dönüşümün başka bir cihazda olduğu yolculuklar; büyüklükler `rakam-farklari.md` içinde). Ayrıca varsayılan bir etiket yalnız tıklama kimliğini, IP adresini ve tarayıcı bilgisini (user agent) taşır. Tarayıcı etiketleri karma (hash) alınmış e-posta ve telefon da gönderebilir (Google'ın web için Gelişmiş Dönüşümleri (Enhanced Conversions), Meta'nın gelişmiş eşleştirmesi (advanced matching), TikTok `ttq.identify`); önce bunları aç, ama etiketin kayıplarını paylaştıklarını bil. İkisini de söyle ki kullanıcının seçimi bilgiye dayansın.

Komşu referanslarla iş bölümü: bu dosya sayfadaki koddur. Hesap tarafı yapılandırma (dönüşüm işlemleri, veri kümeleri (dataset) ve hedefler oluşturma) ve platform bazlı teşhis, platform referans dosyalarındadır: [google-ads.md](google-ads.md), [meta.md](meta.md) ve [diger-platformlar.md](diger-platformlar.md). Burada her şeyi tetiklemesi gereken anın algılanması `donusum-anlari.md` içindedir. Genel GTM ustalığı (adlandırma, çalışma alanları, Consent Mode, hata ayıklama) `pazarlama:analitik` skill'indedir (`references/gtm-kurulumu.md`) ve burada tekrarlanmaz.

Aşağıda ne kurulursa kurulsun vazgeçilmezler geçerlidir: onaylanmış başarıda tetikle (asla düğme tıklamasında değil) ve dönüşümün yalnız tarayıcıda tetiklendiğini değil platforma ulaştığını doğrula. Türkiye'de bir şart daha: **reklam etiketleri ve pikseller, ziyaretçi çerez bandında onay vermeden çalışmaz** (SKILL.md, KVKK bölümü). Aşağıdaki doğrudan kod örneklerini onay yönetim platformuna (CMP) bağlamadan sayfaya yapıştırma; GTM'de bu, tariflerin onay ayarlarıyla zaten sağlanır.

## Platform piksellerine genel bakış

| Platform | Piksel/etiket adı | Olay API'si | Ana olaylar |
|----------|---------------|:----------:|------------|
| **Google Ads** | Google etiketi (gtag.js) | Data Manager API (çevrimdışı dönüşüm ve potansiyel müşteriler için gelişmiş dönüşüm yüklemeleri) | purchase, sign_up, generate_lead |
| **Meta** | Meta Pixel + CAPI | Conversions API | Purchase, Lead, ViewContent, AddToCart |
| **LinkedIn** | Insight Tag | Conversions API | conversion (adres veya olay tabanlı) |
| **TikTok** | TikTok Pixel | Events API | Purchase, ViewContent, AddToCart, CompleteRegistration |
| **Twitter/X** | X Pixel | Conversion API | Purchase, SignUp, Download |

---

## Google Ads

### Google etiketini kur

Her sayfaya, `<head>` içine:

```html
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-XXXXXXXXX"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  // Varsayılan onay durumu her ölçüm komutundan ÖNCE gelmeli (bkz. pazarlama:analitik)
  gtag('consent', 'default', {
    'ad_storage': 'denied',
    'ad_user_data': 'denied',
    'ad_personalization': 'denied',
    'analytics_storage': 'denied'
  });
  gtag('js', new Date());
  gtag('config', 'AW-XXXXXXXXX');
</script>
```

`AW-XXXXXXXXX` yerine Dönüşüm Kimliğini yaz; Google Ads'te dönüşüm işleminin etiket kurulumunda görünür (Hedefler, sonra Dönüşümler, sonra Özet). Varsayılan onay bloğu Google'ın [onay modu kurulum belgesindeki](https://developers.google.com/tag-platform/security/guides/consent) (İngilizce) biçimdir; ziyaretçi bantta seçim yapınca CMP'nin `gtag('consent', 'update', ...)` göndermesi gerekir. Temel ve gelişmiş onay modu arasındaki seçim ve Türkiye için öneri `pazarlama:analitik` içindedir.

### Dönüşüm işlemlerini kur

Google Ads'te Hedefler, sonra Dönüşümler, sonra Özet'e git ve + Dönüşüm işlemi oluştur'a tıkla. Şu ayarları kullan:

| Dönüşüm | Kategori | Değer | Sayım |
|-----------|----------|-------|-------|
| Satın alma | Satın alma | Dinamik (sipariş tutarı, TRY) | Her biri (Every) |
| Kayıt / lead | Kaydolma | Sabit (tahmini değer, TL) | Bir (One) |
| Demo talebi | Potansiyel müşteri formu gönderme (alınmış bir demo randevusu için Randevu alma) | Sabit (tahmini değer, TL) | Bir |
| Ücretsiz deneme başlangıcı | Kaydolma | Sabit (tahmini değer, TL) | Bir |

Google Ads arayüzünü Türkçe kullanıyorsan menü adları biraz farklı görünebilir; yolu aynı sırayla izle.

### Dönüşüm olaylarını gönder

```javascript
// Satın alma: yalnız sunucu siparişi "ödendi" olarak işaretlediyse (bkz. donusum-anlari.md, 4. bölüm)
gtag('event', 'conversion', {
  'send_to': 'AW-XXXXXXXXX/CONVERSION_LABEL',
  'value': 1249.90,            // sayı; "1.249,90 TL" değil
  'currency': 'TRY',
  'transaction_id': 'SIP-12345' // sunucudaki sipariş numarası; tekrarı önler
});

// Lead / kayıt
gtag('event', 'conversion', {
  'send_to': 'AW-XXXXXXXXX/CONVERSION_LABEL',
  'value': 500.00,
  'currency': 'TRY'
});
```

Google Ads aynı dönüşüm işleminde aynı `transaction_id` ile gelen ikinci dönüşümü yinelenen sayar ve saymaz ([işlem kimliği](https://support.google.com/google-ads/answer/6386790), İngilizce). Bu, sayfa yenilemesine ve 3D Secure dönüşünün tekrarına karşı ana korumadır.

### Gelişmiş Dönüşümler (Enhanced Conversions)

Çerez kısıtlamalarından sonra atfı iyileştirmek için karma alınmış birinci taraf veriyi (e-posta, telefon) gönderir. Google Ads > Hedefler > Ayarlar > Gelişmiş dönüşümler'den aç.

```javascript
gtag('set', 'user_data', {
  'email': 'kullanici@example.com',  // gtag karma alır
  'phone_number': '+905XXXXXXXXX'    // E.164 biçimi: +90 ile başlar
});
```

KVKK notu: karma alınmış e-posta ve telefon, platformun kişiyle eşleştirebildiği bir veridir; anonim sayma. Bu veriyi yalnız ziyaretçinin reklam onayı varsa gönder ve aydınlatma metninde reklam platformlarıyla paylaşımı ve yurt dışı aktarımı ele al (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`; hukuki tavsiye değildir).

### GTM yolu ve tarif sistemi

GTM kuruluysa etiketleri elle kurmak yerine hazır bir kapsayıcıyı içe aktarmayı tercih et. Bu skill 22 form ve randevu aracı, 4 evrensel kalıp ve 6 hedef için içe aktarılabilir tarifler taşır:

```
python3 ../scripts/build_recipe.py --tool gravity-forms --send google-ads \
    --conversion-id 123456789 --conversion-label AbCdEfGhIj -o import-me.json
```

Çıkan dosya aracın algılama dinleyicisini, standart dataLayer olayına bağlı özel olay tetikleyicisini, bir Conversion Linker'ı ve hedefin dönüşüm etiketini birbirine bağlı olarak içerir. GTM'de içe aktar (Yönetici, sonra Kapsayıcıyı İçe Aktar, mevcut çalışma alanını seç, yeniden adlandırmayla **Birleştir** (Merge) seç), önizleme farkını incele, Önizleme modunda test et, sonra yayımla. Araç kısa adları ve olay adları `../assets/gtm-recipes/event-map.json` içinde; beklenen çıktılar ve hata biçimleriyle adım adım anlatım [google-ads.md](google-ads.md) içindedir.

GTM yoksa aracın algılama kodunu `../assets/snippets/` klasöründen alıp platformun özel kod ayarıyla sitenin head bölümüne yapıştır, sonra platform etiketini kodun gönderdiği dataLayer olayına bağla.

## Meta (Facebook/Instagram)

### Meta Pixel'i kur

Her sayfaya, `<head>` içine (ziyaretçinin reklam onayından sonra yüklenecek biçimde CMP'ye bağlayarak):

```html
<script>
  !function(f,b,e,v,n,t,s)
  {if(f.fbq)return;n=f.fbq=function(){n.callMethod?
  n.callMethod.apply(n,arguments):n.queue.push(arguments)};
  if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';
  n.queue=[];t=b.createElement(e);t.async=!0;
  t.src=v;s=b.getElementsByTagName(e)[0];
  s.parentNode.insertBefore(t,s)}(window, document,'script',
  'https://connect.facebook.net/en_US/fbevents.js');
  fbq('init', 'YOUR_PIXEL_ID');
  fbq('track', 'PageView');
</script>
```

`YOUR_PIXEL_ID` yerine Meta Etkinlik Yöneticisi'ndeki (Events Manager) kimliği yaz.

### Standart olaylar

```javascript
// Ürün veya önemli bir sayfanın görüntülenmesi
fbq('track', 'ViewContent', {
  content_name: 'Pro Paket',
  content_category: 'Fiyatlandırma',
  value: 499.00,
  currency: 'TRY'
});

// Lead toplama (form gönderimi, demo talebi)
fbq('track', 'Lead', {
  content_name: 'Demo Talebi',
  value: 500.00,
  currency: 'TRY'
});

// Satın alma: sunucudaki CAPI gönderimiyle aynı eventID'yi taşı
fbq('track', 'Purchase', {
  value: 1249.90,
  currency: 'TRY',
  content_type: 'product',
  contents: [{ id: 'SKU-123', quantity: 1 }]
}, { eventID: 'SIP-12345' });

// Sepete ekleme (e-ticaret)
fbq('track', 'AddToCart', {
  content_ids: ['SKU-123'],
  content_type: 'product',
  value: 649.00,
  currency: 'TRY'
});
```

### Conversions API (CAPI)

Pikselle birlikte çalışan sunucu tarafı takip. iOS 14 ve tarayıcı çerez kısıtlamalarından beri pikselin yanında önerilir.

Kurulum yolları:
- **Doğrudan entegrasyon**: olayları sunucundan Meta'nın API'sine gönder
- **İş ortağı entegrasyonları**: Shopify, WooCommerce, Segment vb. hazır CAPI desteğine sahiptir; Türk altyapılarında hazır CAPI olup olmadığını altyapının yardım sayfasından kontrol et
- **Conversions API Gateway**: Meta'nın kendi sunucusu; AWS (EKS veya ECS) ya da GCP üzerinde veya Stape, TAGGRS gibi bir iş ortağı tarafından barındırılır

Ana kural: aynı olayları hem pikselden (tarayıcı) hem CAPI'den (sunucu) gönder ve çift sayımı önlemek için ortak bir kimlik kullan. Meta'nın belgesine göre pikselin `eventID` değeri CAPI'nin `event_id` değeriyle, pikselin olay adı CAPI'nin `event_name` değeriyle eşleşmeli ve eşleştirme yalnız ilk olayın alınmasından sonraki 48 saat içinde gelenlerde yapılır ([piksel ve sunucu olaylarının tekilleştirilmesi](https://developers.facebook.com/docs/marketing-api/conversions-api/deduplicate-pixel-and-server-events), İngilizce). Satın almada sipariş numarası iyi bir ortak kimliktir.

### Toplu Olay Ölçümü (Aggregated Event Measurement, tarihsel not)

Meta Mayıs 2023'te AEM'in 8 olay sınırını ve alan adı doğrulama şartını kaldırdığını duyurdu; AEM yapılandırma sekmesi 2025 ortasında Etkinlik Yöneticisi'nden kalkmıştı. Bunları hâlâ anlatan rehberler eskidir. iOS 14 döneminden kalan, modellenmiş ve gecikmeli iOS dönüşümleridir; bu, kurulumun değil beklenti yönetiminin konusudur. Alan adı doğrulama hesap güvenliği için hâlâ iyi bir uygulamadır ve bazı özellikler için gerekir, ama artık bir AEM şartı değildir.

## LinkedIn

### Insight Tag'i kur

Her sayfaya, `</body>` öncesine:

```html
<script type="text/javascript">
  _linkedin_partner_id = "YOUR_PARTNER_ID";
  window._linkedin_data_partner_ids = window._linkedin_data_partner_ids || [];
  window._linkedin_data_partner_ids.push(_linkedin_partner_id);
  (function(l) {
    if (!l){window.lintrk = function(a,b){window.lintrk.q.push([a,b])};
    window.lintrk.q=[]}
    var s = document.getElementsByTagName("script")[0];
    var b = document.createElement("script");
    b.type = "text/javascript";b.async = true;
    b.src = "https://snap.licdn.com/li.lms-analytics/insight.min.js";
    s.parentNode.insertBefore(b, s);})(window.lintrk);
</script>
```

### Dönüşüm takibi

LinkedIn iki yöntem destekler:

**Adres tabanlı**: Belirli bir adres ziyaret edildiğinde tetiklenir (ör. `/tesekkurler`). Campaign Manager > Analyze > Conversion Tracking > Create Conversion'dan kurulur.

**Olay tabanlı**: Belirli eylemlerde elle tetiklenir:

```javascript
window.lintrk('track', { conversion_id: YOUR_CONVERSION_ID });
```

### LinkedIn CAPI

Sunucu tarafı takip için LinkedIn bir Conversions API sunar. İş ortağı entegrasyonlarıyla (Segment, Tealium) veya doğrudan API çağrılarıyla kurulur. Tekilleştirme otomatik değildir: her kaynak (Insight Tag ve CAPI) için bir dönüşüm kuralı oluştur ve ikisinden de aynı `eventId` değerini gönder; LinkedIn yineleneni düşürür.

---

## TikTok

### TikTok Pixel'i kur

Her sayfaya, `<head>` içine (reklam onayından sonra yüklenecek biçimde):

```html
<script>
  !function (w, d, t) {
    w.TiktokAnalyticsObject=t;var ttq=w[t]=w[t]||[];
    ttq.methods=["page","track","identify","instances","debug","on","off",
    "once","ready","alias","group","enableCookie","disableCookie","holdConsent",
    "revokeConsent","grantConsent"],ttq.setAndDefer=function(t,e)
    {t[e]=function(){t.push([e].concat(Array.prototype.slice.call(arguments,0)))}};
    for(var i=0;i<ttq.methods.length;i++)ttq.setAndDefer(ttq,ttq.methods[i]);
    ttq.instance=function(t){for(var e=ttq._i[t]||[],n=0;
    n<ttq.methods.length;n++)ttq.setAndDefer(e,ttq.methods[n]);return e};
    ttq.load=function(e,n){var r="https://analytics.tiktok.com/i18n/pixel/events.js",
    o=n&&n.partner;ttq._i=ttq._i||{},ttq._i[e]=[],ttq._i[e]._u=r,
    ttq._t=ttq._t||{},ttq._t[e]=+new Date,ttq._o=ttq._o||{},
    ttq._o[e]=n||{};var s=document.createElement("script");
    s.type="text/javascript",s.async=!0,s.src=r+"?sdkid="+e+"&lib="+t;
    var a=document.getElementsByTagName("script")[0];
    a.parentNode.insertBefore(s,a)};
    ttq.load('YOUR_PIXEL_ID');
    ttq.page();
  }(window, document, 'ttq');
</script>
```

Kodun yöntem listesinde `holdConsent`, `grantConsent` ve `revokeConsent` de var; TikTok'un onay akışını bunlarla bağlamak için TikTok'un güncel belgesine bak.

### Standart olaylar

```javascript
// İçerik görüntüleme
ttq.track('ViewContent', {
  content_id: 'pro-paket',
  content_type: 'product',
  content_name: 'Pro Paket',
  value: 499.00,
  currency: 'TRY'
});

// Kaydı tamamlama
ttq.track('CompleteRegistration', {
  content_name: 'Ücretsiz Deneme'
});

// Satın alma
ttq.track('Purchase', {
  content_id: 'SKU-123',
  content_type: 'product',
  value: 1249.90,
  currency: 'TRY',
  quantity: 1
});

// Sepete ekleme
ttq.track('AddToCart', {
  content_id: 'SKU-123',
  content_type: 'product',
  value: 649.00,
  currency: 'TRY'
});
```

### Events API (sunucu tarafı)

TikTok'un Events API'si Meta'nın CAPI'si gibi çalışır: daha iyi atıf için aynı olayları sunucundan da gönder. Tarayıcı piksel olaylarıyla tekilleştirme için `event_id` kullan.

### Gelişmiş eşleştirme (Advanced Matching)

Daha iyi atıf için karma alınmış kullanıcı verisi gönder (yukarıdaki KVKK notu burada da geçerli):

```javascript
ttq.identify({
  email: 'kullanici@example.com',  // otomatik karma alınır
  phone_number: '+905XXXXXXXXX'
});
```

---

## Hedef olarak GA4

Form ve randevu dönüşümlerini Google Analytics 4'e kaydetmek, isteğe bağlı olarak Google Ads'e aktarmak için yönlendirmeli kurulum. Hesap adımları yönlendirmelidir (kullanıcıya nereye tıklayacağını söyle, sonucu sana bildirsin). Site ve GTM adımlarını ajan doğrudan yapabilir. GA4 mülkünün genel kurulumu, olay adlandırma ve özel boyutlar `pazarlama:analitik` skill'indedir; burada yalnız dönüşümün GA4'e ulaşması anlatılır.

**İçindekiler**
- 1. adım, GA4'ün zaten çalışıp çalışmadığını kontrol et
- 2-3. adımlar, mülkü oluştur ve Ölçüm Kimliğini al
- 4-6. adımlar, dönüşümü bağla (GTM'li A yolu, GTM'siz B yolu)
- 7-8. adımlar, önemli etkinlik (key event) olarak işaretle ve DebugView'da doğrula
- 9-10. adımlar, önemli etkinliği Google Ads'e aktar; ardından Doğrulama ve Sık arızalar

### Kurulum

**1. adım: GA4 sitede zaten çalışıyor mu**
- **Amaç.** Yinelenen bir mülk oluşturmamak veya etiketi iki kez kurmamak.
- **Yap.** Sitenin sayfa kaynağını çek veya görüntüle; `googletagmanager.com/gtag/js?id=G-` betiği içinde `G-`, bir `gtag('config', 'G-` çağrısı veya bir `GTM-` kapsayıcısı ara (GTM, GA4'ü kendi içinde yüklüyor olabilir). Ayrıca altyapının panelinde GA4 alanının dolu olup olmadığını sor. Kaynağa bakamıyorsan kullanıcıya analytics.google.com'da site verisi görüp görmediğini sor.
- **Beklenen.** Ya bir G- Ölçüm Kimliği (GA4 çalışıyor, 4. adıma geç) ya da hiçbir şey (2. adıma devam). GTM olup olmadığını not et; A ve B yolu kararını o verir.
- **Hata olursa.** Tek başına bir `G-` metni yanlış eşleşme olabilir; bir gtag betiğinin veya config çağrısının içinde olduğunu doğrula. GTM varsa GA4 etiketi sayfa kaynağında hiçbir şey görünmese de kapsayıcının içinde olabilir.

**2. adım: Mülkü oluştur (GA4 zaten çalışıyorsa atla)**
- **Amaç.** Sitenin verisini tutacak bir GA4 mülkü.
- **Yap.** Kullanıcıdan analytics.google.com'a girmesini, Yönetici'ye (sol altta), sonra Oluştur'a, sonra Mülk'e tıklamasını iste. Mülk adı, raporlama saat dilimi (Türkiye) ve para birimi (Türk lirası) girsin, işletme sorularında İleri'ye basıp Oluştur'a tıklasın.
- **Beklenen.** Doğrudan veri toplama için platform seçimine geçen bir kurulum akışı.
- **Hata olursa.** Oluştur düğmesi yoksa hesap düzeyinde düzenleyici yetkisi yoktur; yönetici yetkisi olan biri yapmalı. Eski bir Universal Analytics ekranına düşüyorsa yanlış hesaptadır.

**3. adım: Web veri akışı ekle ve Ölçüm Kimliğini al**
- **Amaç.** Tüm etiketlerin başvurduğu G- Ölçüm Kimliği.
- **Yap.** Yönetici'de Veri toplama ve değiştirme altında Veri akışları'na, sonra Akış ekle'ye, sonra Web'e tıkla. Site adresini ve akış adını gir, Akış oluştur. Kullanıcı Akış ayrıntıları panelindeki Ölçüm Kimliğini sana okusun.
- **Beklenen.** G- ile başlayan bir Ölçüm Kimliği, ör. G-ABC123XYZ.
- **Hata olursa.** Kimlik AW- veya GTM- ile başlıyorsa yanlış şeyi kopyalamıştır; web akışının ayrıntı sayfasında tam olarak "Ölçüm Kimliği" (Measurement ID) yazan değeri iste.

### Dönüşümü bağla

Tek yol seç. Site GTM kullanıyorsa A yolu, kullanmıyorsa B yolu. Asla ikisi birden değil; çift sayar.

**4. adım (A yolu): GTM dosyasını üret ve içe aktar**
- **Amaç.** Araç için bir algılama etiketi ve aracın olayı geldiğinde `generate_lead` gönderen bir GA4 olay etiketi eklemek.
- **Yap.** Depo kökünden, araç anahtarını `../assets/gtm-recipes/event-map.json` dosyasından alarak çalıştır: `python3 ../scripts/build_recipe.py --tool {tool} --send ga4 --measurement-id G-XXXXXXXXXX -o import-me.json` (hesap varsayılan `generate_lead` dışında bir ad istiyorsa yalnız o zaman `--event-name` ekle; ad `pazarlama:analitik` ölçüm planıyla aynı olmalı). Sonra GTM'de Yönetici, Kapsayıcıyı İçe Aktar, dosyayı seç, Mevcut çalışma alanını seç, Birleştir'i seç, ardından çakışan etiket, tetikleyici ve değişkenleri yeniden adlandır ve Onayla. Mülk yepyeniyse ve henüz hiçbir şey GA4'ü yüklemiyorsa temel etiketi de GTM'de ekle (Etiketler, Yeni, Google etiketi, G- kimliğini gir, Başlatma (Initialization), Tüm Sayfalar'da tetikle).
- **Beklenen.** İçe aktarma önizlemesi eklenen etiketleri ve 1 tetikleyiciyi listeler, silme yoktur.
- **Hata olursa.** "measurement ID should start with G-" AW- veya GTM- kimliği verildiği anlamına gelir. Önizlemede silme görünüyorsa Birleştir yerine Üzerine yaz seçilmiştir; iptal et ve yeniden yap.

**5. adım (A yolu): Önizle, test et, yayımla**
- **Amaç.** Canlıya almadan önce GA4 olayının gerçek bir gönderimde tetiklendiğini kanıtlamak.
- **Yap.** GTM'de Önizleme'ye tıkla, formun bulunduğu sayfaya bağlan, bir test kaydı gönder (canlı sitede göndermeden önce kullanıcıya sor). Aracın algılama olayının (ör. `gravity_form_submitted`; standart adlar `../assets/gtm-recipes/event-map.json` ve `../assets/snippets/README.md` içinde) göründüğünü ve GA4 olay etiketinin onunla tetiklendiğini doğrula. Ziyaretçi onayı reddedilmiş görünüyorsa önce bantta kabul et. Sonra Gönder ve Yayımla.
- **Beklenen.** Her gönderimde algılama olayı tam bir kez ve GA4 olay etiketi Tetiklendi (Fired) olarak işaretli.
- **Hata olursa.** Algılama olayı yoksa araç anahtarı yanlıştır veya form alanlar arası bir iframe içindedir; `../assets/snippets/README.md` dosyasına yeniden bak. Olay iki kez tetikleniyorsa algılama kodu iki kez kuruludur (site head + GTM); birini kaldır.

**6. adım (B yolu): Kodu ve gtag dinleyicisini yapıştır**
- **Amaç.** Aynı sonucu GTM olmadan, platformun özel kod ayarıyla almak.
- **Yap.** Eşleşen `../assets/snippets/{tool}.js` dosyasını sitenin `<head>` bölümünde bir `<script>` etiketinin içine yapıştır, sonra aşağıdaki kodu ekle. `G-XXXXXXXXXX` yerine Ölçüm Kimliğini, `TOOL_EVENT_NAME` yerine standart olay adını yaz. GA4 sitede zaten yükleniyorsa ilk bloğu atla.

```html
<!-- Google etiketi (gtag.js). GA4 bu sitede zaten yükleniyorsa atla -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXXXX"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-XXXXXXXXXX');
</script>

<!-- Dinleyici. Algılama olayı gönderildiğinde generate_lead gönderir -->
<script>
  (function () {
    window.dataLayer = window.dataLayer || [];
    var originalPush = window.dataLayer.push;
    window.dataLayer.push = function (obj) {
      var result = originalPush.apply(this, arguments);
      if (obj && obj.event === 'TOOL_EVENT_NAME') {
        gtag('event', 'generate_lead');
      }
      return result;
    };
  })();
</script>
```

- **Beklenen.** Test gönderiminde tarayıcının Ağ (Network) sekmesinde `en=generate_lead` içeren bir google-analytics.com isteği.
- **Hata olursa.** İstek yoksa genellikle bir yer tutucu değiştirilmemiştir veya olay adı standart adla birebir eşleşmez. Sayfada GTM de çalışıyorsa dur; bu bir A yolu sitesidir ve iki yolu birlikte çalıştırmak çift sayar. Onay bandı GA4'ü bekletiyorsa (ilk bloktan önce varsayılan onay varsa) testten önce kabul et.

**7. adım: generate_lead'i önemli etkinlik olarak işaretle**
- **Amaç.** GA4'e bu olayın önemli olduğunu söylemek; bu aynı zamanda onu Google Ads'e aktarılabilir yapar.
- **Yap.** Olayın oluşması için önce 1 test gönderimi yap. Sonra kullanıcıdan Yönetici'yi açmasını, Veri görüntüleme altında Etkinlikler'e tıklamasını, tabloda `generate_lead` olayını bulup "Önemli etkinlik olarak işaretle" anahtarını açmasını iste. Olayın bu tabloda görünmesi 24 saati bulabilir (8. adımdaki DebugView saniyeler içinde gösterir; bu arada tetiklenmeyi onunla doğrula).
- **Beklenen.** Anahtar açık ve `generate_lead`, Yönetici, Veri görüntüleme, Önemli etkinlikler altında listelenmiş.
- **Hata olursa.** Olay tabloda henüz yoksa işleme gecikmesidir, 24 saate kadar bekle. Hiç görünmüyorsa etiket tetiklenmiyordur; 5. veya 6. adıma dön.

**8. adım: DebugView'da doğrula**
- **Amaç.** Olayın GA4'e gerçek zamanlı ulaştığını izlemek.
- **Yap.** tagassistant.google.com'u açıp siteye bağlayarak hata ayıklama modunu aç (GTM Önizleme modu da bunu kendisi açar). Sonra kullanıcı Yönetici'yi açsın, Veri görüntüleme altında DebugView'a tıklasın, sol üstte hata ayıklama cihazını seçsin ve sitede bir test göndersin.
- **Beklenen.** `generate_lead` gönderimden saniyeler sonra olay akışında görünür.
- **Hata olursa.** Boş bir DebugView, test yapan tarayıcıda hata ayıklama modunun açık olmadığı veya bir reklam engelleyicinin istekleri yediği anlamına gelir; temiz bir tarayıcı profilinde yeniden dene. Çerez bandında reddedilmiş durumda da olay görünmez. Olaylar DebugView'da var ama raporlarda hiç yoksa onay veya filtreleme sorunudur; bkz. `rakam-farklari.md`.

### Önemli etkinliği Google Ads'e aktarmak

Bu yalnız sitede doğrudan bir Google Ads dönüşüm etiketi yoksa mantıklıdır ([google-ads.md](google-ads.md) içindeki A veya B yolu). Doğrudan Ads etiketi daha hızlı ve daha eksiksizdir; aktarımlar 1-3 gün gecikmeli gelir.

**9. adım: GA4 ile Google Ads'i bağla**
- **Amaç.** Google Ads'e mülkün önemli etkinliklerini görme izni vermek.
- **Yap.** Kullanıcı GA4 Yönetici'yi açsın, Ürün bağlantıları altında Google Ads bağlantıları'na, sonra Bağla'ya tıklasın ve Google Ads hesabını seçsin. GA4 mülkünde düzenleyici, Google Ads'te yönetici erişimi gerekir. Google Ads'te otomatik etiketlemenin açık olduğunu da doğrula (Yönetici simgesi, Hesap ayarları, Otomatik etiketleme).
- **Beklenen.** Ads hesabı Google Ads bağlantıları altında listelenir.
- **Hata olursa.** Hiç hesap önerilmiyorsa aynı Google girişinin Ads hesabında yönetici erişimi yoktur; ikisine de erişimi olan girişle bağla.

**10. adım: Önemli etkinliği Google Ads'e aktar**
- **Amaç.** GA4 önemli etkinliğine dayalı bir Google Ads dönüşümü oluşturmak.
- **Yap.** Kullanıcı Google Ads'i açsın, Hedefler simgesine, sonra Dönüşümler'e, sonra Özet'e, sonra + Dönüşüm işlemi oluştur'a tıklasın (eski hesaplarda + Yeni dönüşüm işlemi), İçe aktar'ı, sonra Google Analytics 4 mülkleri'ni, sonra Web'i, sonra Devam'ı seçsin. `generate_lead` seçip İçe aktar ve devam et'e tıklasın. Google'ın belgeleri bu akışı GA4 içinden de (Reklamcılık, Dönüşüm yönetimi) sunar.
- **Beklenen.** Ads Özet tablosunda kaynağı Google Analytics olan yeni bir dönüşüm işlemi.
- **Hata olursa.** Önemli etkinlik listede yoksa 7. veya 9. adım eksiktir ya da olay 24 saatten yenidir. Verinin günler sonra görünmesi normaldir; aktarımlar 1-3 gün gecikir.

**Çift sayım tuzağı.** Aynı gerçek eylem için hem bir Ads web sitesi dönüşüm işlemini HEM içe aktarılmış bir GA4 önemli etkinliğini Birincil (Primary) bırakma. Teklif stratejisi o zaman her lead'i iki kez sayar. Google çakışmayı fark edince içe aktarılanı genellikle kendisi İkincil (Secondary) yapar, ama Özet tablosunda doğrula. İkisi de varsa doğrudan Ads etiketini Birincil, içe aktarılanı İkincil tut. Ayrıntı [google-ads.md](google-ads.md) ve `rakam-farklari.md` içinde.

### Doğrulama

Yalnız gözlenebilir kontroller:

1. **DebugView.** `generate_lead` test gönderiminden saniyeler sonra görünür (8. adım).
2. **Gerçek zamanlı.** Raporlar, Gerçek zamanlı ekranı olayı hata ayıklama modu olmadan birkaç dakika içinde gösterir.
3. **Ertesi gün.** Olay Yönetici, Veri görüntüleme, Önemli etkinlikler'de ve Raporlar, Etkileşim, Etkinlikler'de sayı gösterir. GA4 işlemesi 24-48 saat sürer; aynı günün rakamlarına asla hüküm verme.
4. **Beklentiyi kur.** Kusursuz bir tarayıcı tarafı kurulum bile (kitleye göre) genellikle dönüşümlerin %10-30'unu reklam engelleyicilere, Safari çerez sınırlarına ve tarayıcının reklam tıklamasına bağlayamadığı cihazlar arası yolculuklara kaybeder. Çerez bandında onay vermeyenler bunun üstüne eklenir ve hiçbir yöntemle geri kazanılmaz. GA4 hiçbir zaman Google Ads ile birebir tutmaz, bu normaldir. İkisi de `rakam-farklari.md` içinde.

### Sık arızalar

"GA4 ile Google Ads tutmuyor" soruları ve her türlü sessiz eksik sayım için `rakam-farklari.md` üzerinden ilerle. Bir aktarımın Ads tarafındaki sorunlar (durumlar, Birincil/İkincil, atıf) için [google-ads.md](google-ads.md) dosyasını kullan.

## Kurduğunu doğrulamak

Hızlı ilk tur kontrol listesi, tam kanıt prosedürü ve rapor biçimi `denetim-rehberi.md` içinde; "tetiklendi" ile "ulaştı" ayrımı ve platform bazlı hızlı geri bildirim ekranları SKILL.md'deki "Doğrulama disiplini" bölümünde. Bir kurulumu bunlar olmadan kapatma.

### Hata ayıklama araçları

| Platform | Araç |
|----------|------|
| Google | Google Tag Assistant, Chrome DevTools Ağ sekmesi |
| Meta | Meta Ads Data Advisor (eski adı Pixel Helper) Chrome eklentisi, Etkinlik Yöneticisi Test Etkinlikleri |
| LinkedIn | Campaign Manager'da Insight Tag durumu (Active olması 24 saati bulabilir) ve tarayıcının Ağ sekmesi (ads.linkedin.com'a giden ve 302 dönen istek) |
| TikTok | TikTok Pixel Helper (Chrome eklentisi), Etkinlik Yöneticisi |
| Hepsi | GTM Önizleme modu (Google Tag Manager kullanılıyorsa) |
