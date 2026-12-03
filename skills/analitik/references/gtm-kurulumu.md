# Google Tag Manager Kurulum Rehberi

Google Tag Manager (GTM) ile ölçüm kurulumu için ayrıntılı rehber. Google'a dair bilgiler resmi belgeye dayanır, adresi satır içindedir (hepsi İngilizce). GTM arayüzü Türkçe kullanılıyorsa menü adları farklı görünebilir; bu dosyada İngilizce adlar parantez içinde verilir.

## İçindekiler
- Kapsayıcı yapısı (etiketler, tetikleyiciler, değişkenler)
- Adlandırma kuralları
- dataLayer kalıpları
- Sık etiket yapılandırmaları (Google etiketi, GA4 olay etiketi, Meta Pixel)
- Onay yönetimi (Consent Mode, temel ve gelişmiş uygulama, onay kontrolleri)
- Önizleme ve hata ayıklama
- Çalışma alanları ve sürümler
- İleri kalıplar (etiket sıralama, istisnalar, özel JavaScript değişkenleri, TL fiyat okuma)

## Kapsayıcı yapısı

### Etiketler (tags)

Etiketler, tetiklendiğinde çalışan kod parçalarıdır.

**Sık etiket türleri:**
- Google etiketi (Google tag: GA4'ün temel kurulumu)
- Google Analytics: GA4 olayı (özel olaylar)
- Google Ads dönüşümü
- Meta Pixel
- TikTok Pixel, LinkedIn Insight Tag
- Yandex Metrica (şablon veya özel HTML)
- Özel HTML (diğer pikseller ve araçlar için)

### Tetikleyiciler (triggers)

Tetikleyiciler etiketin ne zaman çalışacağını belirler.

**Hazır tetikleyiciler:**
- Onay başlatma (Consent Initialization): diğer tüm etiketlerden önce çalışır, onay bandı için
- Başlatma (Initialization)
- Sayfa görüntüleme: Tüm sayfalar, DOM hazır, Pencere yüklendi
- Tıklama: Tüm öğeler, Yalnız linkler
- Form gönderimi
- Kaydırma derinliği
- Zamanlayıcı
- Öğe görünürlüğü

**Özel tetikleyiciler:**
- Özel olay (Custom Event, dataLayer'dan)
- Tetikleyici grupları (birden çok koşul)

### Değişkenler (variables)

Değişkenler dinamik değerleri yakalar.

**Yerleşik (gerektikçe aç):**
- Click Text, Click URL, Click ID, Click Classes
- Page Path, Page URL, Page Hostname
- Referrer
- Form Element, Form ID

**Kullanıcı tanımlı:**
- Veri katmanı (dataLayer) değişkenleri
- JavaScript değişkenleri
- Arama tabloları (lookup tables)
- RegEx tabloları
- Sabitler

---

## Adlandırma kuralları

### Önerilen biçim

```
[Tür] - [Açıklama] - [Ayrıntı]

Etiketler:
GA4 - Event - Signup Completed
GA4 - Google Tag - Base
Meta - Pixel - PageView
HTML - WhatsApp Widget

Tetikleyiciler:
Click - CTA Button
Submit - Teklif Formu
View - Fiyat Sayfasi
Custom - signup_completed
Consent - Analytics Granted

Değişkenler:
DL - user_id
JS - Current Timestamp
LT - Campaign Source Map
```

Etiket, tetikleyici ve değişken adlarında Türkçe karakter sorun çıkarmaz ama ekipte herkesin aynı biçimde yazabilmesi için karaktersiz yazmak daha pratiktir. Asıl önemli olan, dataLayer'daki olay adlarının ve parametre adlarının karaktersiz olmasıdır.

---

## dataLayer kalıpları

### Temel yapı

```javascript
// Başlat (<head> içinde, GTM'den önce)
window.dataLayer = window.dataLayer || [];

// Olay gönder
dataLayer.push({
  'event': 'event_name',
  'property1': 'value1',
  'property2': 'value2'
});
```

### Sayfa yükleme verisi

```javascript
// Sayfa yüklenirken ayarla (GTM kapsayıcısından önce)
window.dataLayer = window.dataLayer || [];
dataLayer.push({
  'pageType': 'product',
  'contentGroup': 'urunler',
  'user': {
    'loggedIn': true,
    'userId': '12345',       // anlamsız kimlik; e-posta veya telefon değil
    'userType': 'premium'
  }
});
```

### Form gönderimi

```javascript
document.querySelector('#teklif-formu').addEventListener('submit', function() {
  dataLayer.push({
    'event': 'form_submitted',
    'formName': 'teklif',
    'formLocation': 'footer'
  });
});
```

`submit` olayı, doğrulaması başarısız formda da çalışabilir. Mümkünse `form_submitted` olayını sunucunun "başarılı" cevabından sonra gönder. Form alanlarının değerlerini (ad, telefon, e-posta) dataLayer'a koyma.

### Düğme tıklaması

```javascript
document.querySelector('.cta-button').addEventListener('click', function() {
  dataLayer.push({
    'event': 'cta_clicked',
    'ctaText': this.innerText,
    'ctaLocation': 'hero'
  });
});
```

### WhatsApp düğmesi

```javascript
document.querySelectorAll('a[href*="wa.me"], a[href*="api.whatsapp.com"]').forEach(function(link) {
  link.addEventListener('click', function() {
    dataLayer.push({
      'event': 'whatsapp_clicked',
      'location': this.dataset.location || 'unknown'
    });
  });
});
```

Linkin adresinde telefon numarası olur; `link_url` değerini olduğu gibi gönderme, yalnız konumu gönder.

### E-ticaret olayları

```javascript
// Ürün görüntüleme
dataLayer.push({ ecommerce: null }); // Öncekini temizle
dataLayer.push({
  'event': 'view_item',
  'ecommerce': {
    'currency': 'TRY',
    'value': 1249.90,
    'items': [{
      'item_id': 'SKU123',
      'item_name': 'Deri Sırt Çantası',
      'price': 1249.90,
      'item_category': 'Çanta',
      'quantity': 1
    }]
  }
});

// Sepete ekleme
dataLayer.push({ ecommerce: null });
dataLayer.push({
  'event': 'add_to_cart',
  'ecommerce': {
    'currency': 'TRY',
    'value': 1249.90,
    'items': [{
      'item_id': 'SKU123',
      'item_name': 'Deri Sırt Çantası',
      'price': 1249.90,
      'quantity': 1
    }]
  }
});

// Ödeme yöntemi seçimi (Türk e-ticareti)
dataLayer.push({ ecommerce: null });
dataLayer.push({
  'event': 'add_payment_info',
  'ecommerce': {
    'currency': 'TRY',
    'value': 1249.90,
    'payment_type': 'kapida-odeme',
    'items': [{ 'item_id': 'SKU123', 'item_name': 'Deri Sırt Çantası', 'price': 1249.90, 'quantity': 1 }]
  }
});

// Taksit seçimi (özel olay)
dataLayer.push({
  'event': 'installment_selected',
  'installment_count': 6,
  'installment_total': 1312.40,
  'currency': 'TRY'
});

// Satın alma
dataLayer.push({ ecommerce: null });
dataLayer.push({
  'event': 'purchase',
  'payment_type': 'kredi-karti',
  'installment_count': 6,
  'ecommerce': {
    'transaction_id': 'T12345',
    'value': 1249.90,
    'currency': 'TRY',
    'shipping': 49.90,
    'items': [{
      'item_id': 'SKU123',
      'item_name': 'Deri Sırt Çantası',
      'price': 1249.90,
      'quantity': 1
    }]
  }
});
```

`ecommerce: null` kalıbı Google'ın Tag Manager e-ticaret örneklerinden gelir ([e-ticaret ölçümü, Tag Manager](https://developers.google.com/analytics/devguides/collection/ga4/ecommerce?client_type=gtm)). `payment_type`, Google'ın `add_payment_info` için önerdiği parametredir; `installment_count` ve `installment_total` özel parametredir ve GA4'te özel boyut/metrik olarak tanımlanmalıdır ([ga4-kurulumu.md](ga4-kurulumu.md)).

Satın alma olayını "teşekkürler" sayfasında değil, ödeme altyapısının başarılı ödeme bildirimine göre üret (sayfayı sunucu bu bildirime göre çizsin ya da olay sunucudan gitsin). Ayrıntı: `pazarlama:donusum-takibi`.

---

## Sık etiket yapılandırmaları

### Google etiketi (GA4 temel kurulumu)

GTM'de GA4'ün temel kurulumu Google etiketiyle (Google tag) yapılır ([GTM'de Google etiketi](https://support.google.com/tagmanager/answer/9442095)).

**Ayarlar:**
- Etiket kimliği: GA4 ölçüm kimliği (`G-` ile başlar)
- Gerekirse yapılandırma parametreleri (ör. `debug_mode` yalnız testte)

**Tetikleyici:** Başlatma - Tüm Sayfalar (Initialization - All Pages)

### GA4 olay etiketi

**Etiket türü:** Google Analytics: GA4 olayı (GA4 Event)

**Ayarlar:**
- Ölçüm kimliği
- Olay adı: `{{Event}}` veya sabit ad (ör. iç adı `signup_completed` olan olay için `sign_up`)
- Olay parametreleri: dataLayer'dan gelen parametreler (`payment_type`, `installment_count` gibi özel parametreleri buraya tek tek ekle)
- E-ticaret olaylarında "E-ticaret verilerini gönder" (Send Ecommerce data) seçeneği, kaynak: Data Layer

**Tetikleyici:** Olay adıyla eşleşen özel olay (Custom Event)

### Meta Pixel - temel

**Etiket türü:** Özel HTML (veya Topluluk Şablon Galerisi'ndeki resmi şablon)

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

**Tetikleyici:** Tüm sayfalar. **Ek onay kontrolü:** `ad_storage` (aşağıdaki "Onay yönetimi"). Özel HTML etiketi onay modunu kendiliğinden okumaz; ek onay kontrolü olmadan reddeden ziyaretçide de çalışır.

### Meta Pixel - olay

**Etiket türü:** Özel HTML

```html
<script>
  fbq('track', 'Lead', {
    content_name: '{{DL - form_name}}'
  });
</script>
```

**Tetikleyici:** Özel olay - form_submitted. **Ek onay kontrolü:** `ad_storage`.

Meta tarafındaki kurulum, Conversions API ve çift sayımın önlenmesi için `pazarlama:donusum-takibi`.

---

## Onay yönetimi

### Önce yasal çerçeve

Reklam ve davranışsal reklam çerezleri açık rıza ister ve rıza çerezden önce alınır. Birinci taraf analitik çerezleri için KVKK Çerez Rehberi'nin bağlayıcı olmayan, koşullu bir görüşü vardır; Kişisel Verileri Koruma Kurulu kararları ise analitik dâhil kesinlikle gerekli olmayan çerezlerde önceden açık rıza istiyor. Bu çelişki ve verinin Google'a gitmesi nedeniyle GA4'ü de onaydan sonra tam ölçümle çalıştırmak temkinli varsayılandır. Reklam pikselleri Rehber'in kapsamı dışındadır; güvenli yol, onları reklam çerezleriyle aynı rızaya bağlamaktır. Ayrıntı ve kaynak: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` ve `references/teyit-gerekenler.md`. Bu bilgiler hukuki tavsiye değildir.

### Consent Mode (onay modu) kodu

Google'ın [onay modu kurulum belgesine](https://developers.google.com/tag-platform/security/guides/consent) göre varsayılan onay durumu her sayfada, ölçüm verisi gönderen tüm komutlardan önce ayarlanmalıdır; sıra bozulursa varsayılanlar işlemez. Onay modu seçimleri saklamaz; seçim yapıldığı anda `update` komutu çağrılmalıdır.

```javascript
// 1) Varsayılan durum: her şey reddedilmiş (Google etiketinden ÖNCE çalışmalı)
window.dataLayer = window.dataLayer || [];
function gtag(){dataLayer.push(arguments);}
gtag('consent', 'default', {
  'ad_storage': 'denied',
  'ad_user_data': 'denied',
  'ad_personalization': 'denied',
  'analytics_storage': 'denied',
  'wait_for_update': 500   // bant geç yükleniyorsa etiketlerin bekleyeceği süre (ms)
});

// 2) Ziyaretçi bantta seçim yaptığında (CMP bu fonksiyonu çağırır)
function onayGuncelle(analitik, reklam) {
  gtag('consent', 'update', {
    'analytics_storage': analitik ? 'granted' : 'denied',
    'ad_storage': reklam ? 'granted' : 'denied',
    'ad_user_data': reklam ? 'granted' : 'denied',
    'ad_personalization': reklam ? 'granted' : 'denied'
  });
}
```

Bant "Analitik" ve "Reklam/pazarlama" seçeneklerini ayrı sunuyorsa bunları ayrı onay türlerine bağla; tek "Kabul et" hepsini açar, "Reddet" hepsini kapalı bırakır. Ziyaretçinin seçimi CMP tarafından saklanır ve sonraki sayfalarda varsayılandan hemen sonra `update` ile yeniden uygulanır. Belge, `region` parametresiyle (ISO 3166-2 kodları) bölgeye göre farklı varsayılan tanımlamaya da izin verir; Türkiye'deki ziyaretçiler için varsayılanı "reddedildi" dışında bir değere çekme.

`ad_user_data` ve `ad_personalization` onay modunun ikinci sürümüyle (v2) eklendi; eski kurulumda yalnız `ad_storage` ve `analytics_storage` varsa ikisini de ekle (aynı belge).

### Temel ve gelişmiş uygulama

[Onay modu kavramları belgesine](https://developers.google.com/tag-platform/security/concepts/consent-mode) göre:

| | Temel (basic) | Gelişmiş (advanced) |
|---|---|---|
| Onaydan önce | Google etiketleri yüklenmez | Etiketler yüklenir, varsayılan "reddedildi" ile çerezsiz ölçüm sinyalleri gönderir |
| Reddedilirse | Google'a hiç veri gitmez | Çerezsiz sinyaller gitmeye devam eder |
| Kabul edilirse | Etiketler yüklenir, tam ölçüm | Tam ölçüm |

**Öneri:** KVKK açısından en az riskli seçenek temel uygulamadır. Gelişmiş uygulamada onay vermeyen ziyaretçinin bazı verileri de Google'a gider; bunun KVKK'ya uygunluğu doğrulanmış değildir. Gelişmiş uygulamayı hukukçunla birlikte karar vererek seç (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`; hukuki tavsiye değildir).

### GTM'de kurulum adımları

GTM'nin [onay ayarları belgesine](https://support.google.com/tagmanager/answer/10718549) göre:

1. **Onay genel bakışını aç:** Kapsayıcı ayarlarında (Container Settings) "Onay genel bakışı" (Consent Overview) seçeneğini etkinleştir; tüm etiketlerin onay ayarlarını tek ekranda görürsün.
2. **Onay bandını kur:** CMP'nin etiketini (veya şablonunu) "Onay başlatma" (Consent Initialization) tetikleyicisiyle çalıştır. Bu tetikleyici, Başlatma tetikleyicileri dâhil diğer tüm etiketlerden önce çalışır. Varsayılan `default` komutu burada verilir.
3. **Her etiketin onay ayarını kontrol et:**
   - **Yerleşik onay kontrolleri** (Built-in consent checks): Google etiketleri onay durumuna göre davranışını kendiliğinden değiştirir.
   - **Ek onay kontrolleri** (Additional consent checks): Yerleşik kontrolü olmayan etiketlere (Meta, TikTok, Yandex Metrica, Hotjar, özel HTML) gerekli onay türünü ekle: analitik araçları için `analytics_storage`, reklam pikselleri için `ad_storage`.
4. **Temel uygulama için:** Google etiketlerini de yalnız ilgili onay verildikten sonra çalışacak şekilde ayarla (ek onay kontrolü veya CMP'nin "onay verildi" olayına bağlı tetikleyici).
5. **Test et:** Önizleme modunda üç senaryoyu dene: bant hiç tıklanmadan gezinme, "Reddet", "Kabul et". Her birinde hangi etiketin çalıştığını ve "Consent" sekmesindeki durumu kontrol et.

Türk e-ticaret altyapılarının bir kısmı kendi çerez bandını ve hazır GA4/Meta entegrasyonunu sunar. Bu durumda bandın onay modunu (`default` ve `update`) gerçekten gönderip göndermediğini ve hazır entegrasyonların "Reddet" sonrasında durup durmadığını önizleme ve tarayıcı ağ sekmesiyle kendin doğrula; altyapının belgesinde yazmıyorsa destek ekibine sor.

---

## Önizleme ve hata ayıklama

### Önizleme modu

1. GTM'de "Önizle" (Preview) düğmesine tıkla
2. Site adresini gir
3. Tag Assistant hata ayıklama ekranı açılır

**Kontrol edilecekler:**
- Bu olayda çalışan etiketler
- Çalışmayan etiketler (ve nedeni)
- Değişkenler ve değerleri
- dataLayer içeriği
- Onay (Consent) sekmesi: varsayılan ve güncellenmiş durumlar

### Hata ayıklama ipuçları

**Etiket çalışmıyor:**
- Tetikleyici koşulları
- dataLayer gönderimi gerçekleşiyor mu
- Etiket sıralaması
- Onay durumu: ek onay kontrolü etiketi bekletiyor olabilir

**Değişken değeri yanlış:**
- dataLayer yapısı
- Değişken yolu (iç içe nesneler)
- Zamanlama (veri henüz oluşmamış olabilir)

**Birden çok tetiklenme:**
- Tetikleyicinin tekliği
- Yinelenen etiketler
- Etiket tetikleme seçenekleri
- Altyapının hazır entegrasyonu aynı olayı ayrıca gönderiyor mu

---

## Çalışma alanları ve sürümler

### Çalışma alanları

Ekip çalışması için çalışma alanlarını (workspaces) kullan:
- Canlı sürüm için varsayılan çalışma alanı
- Büyük değişiklikler için ayrı çalışma alanları
- Hazır olunca birleştir

### Sürüm yönetimi

**İyi uygulamalar:**
- Her sürüme açıklayıcı bir ad ver
- Değişiklikleri açıklayan notlar ekle
- Yayımlamadan önce değişiklikleri gözden geçir
- Canlı sürümü not et

**Sürüm notu örneği:**
```
v15: Satın alma ve taksit ölçümü eklendi
- Yeni etiket: GA4 - Event - Purchase
- Yeni etiket: GA4 - Event - Installment Selected
- Yeni tetikleyici: Custom - purchase
- Yeni değişkenler: DL - transaction_id, DL - value, DL - installment_count
- Onay: tüm yeni etiketlerde analytics_storage kontrolü
- Test: Chrome, Safari, Android, Instagram uygulama içi tarayıcı; Kabul et ve Reddet senaryoları
```

---

## İleri kalıplar

### Etiket sıralama

**Etiketleri sırayla çalıştırmak için:**
Etiket yapılandırması → Gelişmiş ayarlar → Etiket sıralaması (Tag Sequencing)

**Kullanım alanları:**
- Temel kurulum etiketi olay etiketlerinden önce
- Piksel başlatma takipten önce
- Dönüşümden sonra temizlik

### İstisnalar

**Tetikleyici istisnaları:** Etiketin çalışmasını engeller:
- Belirli sayfaları hariç tut
- İç trafiği hariç tut
- Test sırasında hariç tut

### Özel JavaScript değişkenleri

```javascript
// URL parametresini al
function() {
  var params = new URLSearchParams(window.location.search);
  return params.get('campaign') || '(not set)';
}

// Çerez değeri al
function() {
  var match = document.cookie.match('(^|;) ?user_id=([^;]*)(;|$)');
  return match ? match[2] : null;
}

// Biçimlendirilmiş metni değil, makinenin okuyacağı tutarı oku.
// Örnek: <span class="product-price" data-price="1234.56">1.234,56 TL</span>
function() {
  var el = document.querySelector('.product-price');
  var raw = el ? el.getAttribute('data-price') : null;
  if (raw === null || !/^(?:0|[1-9][0-9]*)(?:\.[0-9]+)?$/.test(raw)) return null;
  var amount = Number(raw);
  return isFinite(amount) ? amount : null;
}
```

**TL fiyat okuma:** Parasal ölçümde tutarı ve para birimini uygulamanın dataLayer'ından almayı tercih et. DOM'dan okumak zorundaysan uygulamaya `data-price` özelliğini biçimlendirilmemiş, negatif olmayan, ana para biriminde (TL, kuruş değil) ondalık sayı olarak yazdır; para birimini (`TRY`) ayrı ver. Tutarı veya para birimini görünen metinden çıkarma: Türkçe biçimde nokta binlik, virgül ondalık ayırıcıdır; `parseFloat("1.234,56")` sonucu `1.234` olur; yani 1.234,56 TL'lik ürün yaklaşık 1,23 TL diye ölçülür. Eksik veya geçersiz tutar `null` döner; bu durumda parasal olayı gönderme veya önce sorunu bul. `0`'ı yalnız gerçekten ücretsiz ürün için kullan.

### Kendi sitende onay durumunu okumak

Etiketlerin dışında (ör. kendi yazdığın bir sohbet aracı veya ısı haritası betiği) onaya bağlı çalışması gereken kod varsa CMP'nin sunduğu olayı veya fonksiyonu kullan; onay modunun iç durumunu tahminle okumaya çalışma. Kullandığın CMP'nin geliştirici belgesine bak.
