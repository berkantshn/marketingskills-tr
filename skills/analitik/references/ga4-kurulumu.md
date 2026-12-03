# GA4 Kurulum Rehberi

Google Analytics 4 için ayrıntılı kurulum rehberi. Google'a dair her bilgi resmi yardım veya geliştirici belgesine dayanır, adresi satır içindedir (hepsi İngilizce). GA4 arayüzü Türkçe kullanılıyorsa menü adları farklı görünebilir; bu dosyada İngilizce menü adı parantez içinde verilir.

## İçindekiler
- Yapılandırma (veri akışları, gelişmiş ölçüm olayları, önerilen olaylar)
- Özel olaylar (gtag.js, Google Tag Manager)
- E-ticaret kodu (TRY)
- Önemli etkinlikler (key events)
- Özel boyutlar ve metrikler
- GA4 sınırları
- Kitleler
- Hata ayıklama (DebugView, gerçek zamanlı raporlar, sık sorunlar)
- Veri kalitesi (iç trafik, istenmeyen yönlendirmeler, alanlar arası ölçüm, oturum ayarları)
- Google Ads bağlantısı

## Yapılandırma

### Veri akışları

- Her platform için bir akış (web, iOS, Android).
- Otomatik ölçüm için gelişmiş ölçümü (enhanced measurement) aç.
- Mülk ayarlarında raporlama saat dilimini Türkiye, para birimini Türk lirası (TRY) seç.
- Veri saklama süresini ayarla: standart mülkte kullanıcı ve olay düzeyindeki veri için 2 veya 14 ay seçilebilir. Bu ayar standart toplu raporları değil, yalnız keşifleri (explorations) ve huni raporlarını etkiler; geçmişe dönük huni analizi yapacaksan 14 ay seç ([veri saklama](https://support.google.com/analytics/answer/7667196)). Saklama süresini KVKK aydınlatma metnindeki süreyle tutarlı tut (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`; hukuki tavsiye değildir).
- Google Signals'ı (cihazlar arası ölçüm ve reklam özellikleri) yalnız reklam onayını doğru kurduysan aç.

### Gelişmiş ölçüm olayları (otomatik)

| Olay | Ne zaman | Ayar |
|-------|-------------|---------------|
| page_view | Her sayfa yüklemesi veya tarayıcı geçmişi değişimi | Otomatik, kapatılamaz |
| scroll | Sayfanın yaklaşık %90'ına ilk kez inildiğinde | Açılıp kapatılabilir |
| click | Dış alan adına giden link tıklaması (`outbound: true`); alanlar arası ölçüme eklenen alan adları hariç | Açılıp kapatılabilir |
| view_search_results | Yapılandırılmış arama sorgu parametresi olan arama sonuç sayfası | Sorgu parametrelerini yapılandır |
| video_start, video_progress, video_complete | Gömülü YouTube videosunun başlaması, ilerlemesi (%10, 25, 50, 75) ve bitmesi | Açılıp kapatılabilir; JS API desteği gerekir |
| file_download | PDF, ofis belgesi, arşiv, medya gibi dosya linkleri | Yaygın uzantılar |
| form_start, form_submit | Oturumda bir formla ilk etkileşim; form gönderimi | Açılıp kapatılabilir |

Filtrelerde ve tetikleyicilerde bu adları aynen kullan. "Outbound clicks", "site search" ve "video engagement" gibi seçenek etiketleri otomatik olay adı değildir. Videoda başlama, ilerleme ve bitişi ayrı raporla; üçünü toplamak bir izlemeyi birden çok kez sayar. Eski etiket adlarından biriyle kurulmuş özel bir olay kendi kurulumunu ister. Beklemeye başlamadan önce açık seçenekleri ve gelen parametreleri DebugView'da doğrula.

**Türk siteleri için site içi arama:** GA4 varsayılan olarak `q`, `s`, `search`, `query` ve `keyword` parametrelerini arar. Sitenin arama adresi `?ara=`, `?arama=` veya `?kelime=` gibi Türkçe bir parametre kullanıyorsa bunu ayarlara ekle; yoksa `view_search_results` hiç gelmez.

Kaynak: [gelişmiş ölçüm olayları](https://support.google.com/analytics/answer/9216061).

`form_start` ve `form_submit` her formda güvenilir çalışmayabilir (özellikle JavaScript ile gönderilen formlarda); önemli formlar için kendi `form_submitted` olayını dataLayer'dan gönder ve otomatik olanla çift saymadığından emin ol.

### Önerilen olaylar

Mümkün olduğunda Google'ın önceden tanımlı olaylarını kullan; hazır raporlara girerler ([önerilen olaylar](https://support.google.com/analytics/answer/9267735)):

**Tüm mülkler:**
- login, sign_up
- share
- search

**E-ticaret** ([e-ticaret ölçümü](https://developers.google.com/analytics/devguides/collection/ga4/ecommerce)):
- view_item_list, select_item
- view_item
- add_to_cart, add_to_wishlist, view_cart, remove_from_cart
- begin_checkout, add_shipping_info, add_payment_info
- purchase, refund
- view_promotion, select_promotion

**Oyunlar:**
- level_up, unlock_achievement
- post_score, spend_virtual_currency

### Olay adlandırma kuralları

Olay adları büyük-küçük harfe duyarlıdır (`my_event` ile `My_Event` iki ayrı olaydır), harfle başlamalı ve yalnız harf, rakam ve alt çizgi içermelidir; ayrılmış adlar ve önekler kullanılamaz ([olay adlandırma kuralları](https://support.google.com/analytics/answer/13316687)). Türkçe karakter kullanma.

---

## Özel olaylar

### gtag.js ile

```javascript
// Önerilen olay (planındaki signup_completed, GA4'ün sign_up olayına eşlenir)
gtag('event', 'sign_up', {
  'method': 'email',
  'plan': 'free'
});

// Kullanıcı özellikleri
gtag('set', 'user_properties', {
  'user_type': 'premium',
  'plan_name': 'pro'
});

// User ID (giriş yapmış kullanıcılar için; kendi sistemindeki anlamsız kimlik,
// e-posta veya telefon değil)
gtag('config', 'G-XXXXXXXXXX', {
  'user_id': 'USER_ID'
});
```

### Google Tag Manager ile (dataLayer)

```javascript
// İç olay adı; GTM'deki bir GA4 olay etiketi bunu GA4'e sign_up olarak gönderir
dataLayer.push({
  'event': 'signup_completed',
  'method': 'email',
  'plan': 'free'
});

// Kullanıcı özellikleri
dataLayer.push({
  'user_id': '12345',
  'user_type': 'premium'
});
```

---

## E-ticaret kodu (TRY)

Google'ın [olay referansına](https://developers.google.com/analytics/devguides/collection/ga4/reference/events#purchase) göre `purchase` olayında:
- `transaction_id` zorunludur ve yinelenen satın alma olaylarını önlemeye yardım eder.
- `value` gönderiyorsan `currency` gelir metriklerinin doğru hesaplanması için gereklidir; `currency` üç harfli ISO 4217 kodudur: Türk lirası için `TRY`.
- `value`, `items` içindeki ürünlerin (`price` × `quantity`) toplamıdır; kargo ve vergi `value`'ya katılmaz, `shipping` ve `tax` ile ayrı gönderilir.
- Her üründe `item_id` veya `item_name` zorunludur.

### gtag.js

```javascript
gtag('event', 'purchase', {
  'transaction_id': 'T12345',
  'value': 1249.90,            // ürün toplamı; kargo ve vergi hariç
  'shipping': 49.90,           // kargo ücreti ayrı
  'currency': 'TRY',
  'payment_type': 'kredi-karti',   // özel parametre (Türk e-ticareti için)
  'installment_count': 3,          // özel parametre; 1 = tek çekim
  'items': [{
    'item_id': 'SKU123',
    'item_name': 'Deri Sırt Çantası',
    'item_category': 'Çanta',
    'price': 1249.90,
    'quantity': 1
  }]
});
```

### GTM (dataLayer)

```javascript
// Önceki e-ticaret nesnesini temizle; aynı sayfada birden çok e-ticaret olayı
// olduğunda değerlerin birbirine karışmasını önler
dataLayer.push({ ecommerce: null });
dataLayer.push({
  'event': 'purchase',
  'payment_type': 'kredi-karti',   // özel parametreler ecommerce nesnesinin dışında;
  'installment_count': 3,          // GA4 olay etiketine olay parametresi olarak ekle
  'ecommerce': {
    'transaction_id': 'T12345',
    'value': 1249.90,
    'currency': 'TRY',
    'items': [{
      'item_id': 'SKU123',
      'item_name': 'Deri Sırt Çantası',
      'price': 1249.90,
      'quantity': 1
    }]
  }
});
```

Her e-ticaret olayından önce `ecommerce: null` gönderme kalıbı Google'ın Tag Manager e-ticaret örneklerinde yer alır ([e-ticaret ölçümü, Tag Manager](https://developers.google.com/analytics/devguides/collection/ga4/ecommerce?client_type=gtm)).

Fiyatlar KDV dâhil gösteriliyorsa `tax` parametresini göndermek zorunlu değildir; KDV'yi ayrı raporlamak istiyorsan gönder ve hangi yolu seçtiğini ölçüm planına yaz.

**Fiyatı sayı olarak gönder:** `1249.90` doğru; `"1.249,90"` veya `"1.249,90 TL"` yanlış. Türkçe biçimde nokta binlik, virgül ondalık ayırıcıdır; JavaScript bunu tersine okur. Sayfadaki metinden fiyat okuman gerekiyorsa [gtm-kurulumu.md](gtm-kurulumu.md) → "Özel JavaScript değişkenleri".

**Altyapı entegrasyonu:** ikas, Ticimax, IdeaSoft, T-Soft, Shopify gibi altyapıların panelinde hazır GA4 bağlantısı varsa önce onun hangi olayları ve hangi parametreleri gönderdiğini DebugView'da gör. Hazır entegrasyon açıkken aynı olayları GTM ile de gönderirsen her satın alma iki kez sayılır. Özel parametreleri (taksit, ödeme yöntemi) hazır entegrasyon göndermiyorsa ya altyapının belgesine bak ya da hazır entegrasyonu kapatıp tüm e-ticaret ölçümünü tek yoldan kur.

---

## Önemli etkinlikler (key events)

GA4'te iş için özellikle önemli bir eylemi ölçen olaya önemli etkinlik (key event) denir. Google Ads'te dönüşüm, GA4'teki önemli bir etkinlikten oluşturulabilir ([önemli etkinlikler](https://support.google.com/analytics/answer/9267568)).

### Oluşturma

1. **Olayı topla:** Olayın GA4'e geldiğinden emin ol.
2. **Önemli etkinlik olarak işaretle:** Yönetici (Admin) → Önemli etkinlikler (Key events).
3. **Sayım yöntemini seç** ([sayım yöntemi](https://support.google.com/analytics/answer/13366706)):
   - **Her olayda bir kez** (Once per event, Google'ın önerdiği): her tetiklenme sayılır. Satın almalar için.
   - **Oturum başına bir kez** (Once per session, eski yöntem): bir oturumda kaç kez tetiklenirse tetiklensin bir sayılır. Potansiyel müşteri formu ve kayıt gibi eylemlerde tercih edilebilir.
   - Sayım yöntemini değiştirmek yalnız ileriye dönük etkiler, geçmiş veriyi değiştirmez.
4. **Google Ads'e aktar:** Dönüşüm odaklı teklif için. Ayrıntı: `pazarlama:donusum-takibi`.

### Değer

```javascript
gtag('event', 'purchase', {
  'transaction_id': 'T12345',
  'value': 1249.90,
  'currency': 'TRY'
});
```

Potansiyel müşteri formu gibi geliri olmayan olaylarda ortalama değeri kendi satış verinden hesapla; tahmini değeri gerçek gelirle aynı raporda toplama.

---

## Özel boyutlar ve metrikler

### Ne zaman

**Özel boyutlar:**
- Segmentlemek veya filtrelemek istediğin özellikler
- Kullanıcı nitelikleri (paket türü, sektör)
- İçerik nitelikleri (yazar, kategori)
- Türk e-ticareti: ödeme yöntemi (`payment_type`), taksit sayısı (`installment_count`), fatura türü (`invoice_type`)

**Özel metrikler:**
- Toplanacak sayısal değerler
- Puanlar, sayılar, süreler

### Kurulum adımları

1. Yönetici (Admin) → Veri görüntüleme (Data display) → Özel tanımlar (Custom definitions)
2. Boyut veya metrik oluştur
3. Kapsam seç:
   - **Olay (Event):** Olay başına (content_type, payment_type)
   - **Kullanıcı (User):** Kullanıcı başına (account_type)
   - **Ürün (Item):** Ürün başına (item_category)
4. Parametre adını gir (olay parametresiyle birebir aynı olmalı)

Özel boyut, tanımlandığı andan itibaren veri toplar; geçmiş olaylar için doldurulmaz. Özel parametreyi göndermeye başladığın gün tanımını da yap.

### Örnekler

| Boyut | Kapsam | Parametre | Açıklama |
|-----------|-------|-----------|-------------|
| Kullanıcı türü | Kullanıcı | user_type | Ücretsiz, deneme, ücretli |
| Ödeme yöntemi | Olay | payment_type | kredi-karti, havale-eft, kapida-odeme |
| Taksit sayısı | Olay | installment_count | 1, 3, 6... |
| Ürün kategorisi | Ürün | item_category | E-ticaret kategorisi |

---

## GA4 sınırları

Standart mülk için ([olay toplama sınırları](https://support.google.com/analytics/answer/9267744), [özel tanım sınırları](https://support.google.com/analytics/answer/14240153)):

| Sınır | Değer |
|---|---|
| Olay adı uzunluğu | 40 karakter |
| Olay başına parametre | 25 |
| Parametre adı uzunluğu | 40 karakter |
| Parametre değeri uzunluğu | 100 karakter (`page_title` 300, `page_referrer` 420, `page_location` 1000) |
| Olay başına ürün düzeyinde özel parametre | 27 (önerilen ürün parametrelerine ek olarak) |
| Farklı olay adı | Web akışında sınır yok; uygulama akışında uygulama kullanıcısı başına 500 |
| Kullanıcı özelliği | Mülk başına 25; adı 24, değeri 36 karakter |
| User ID uzunluğu | 256 karakter |
| Özel boyut | Olay kapsamlı 50, kullanıcı kapsamlı 25, ürün kapsamlı 10 |
| Özel metrik | 50 |

Karakter sınırları için not: Türkçe ürün adları ve sayfa başlıkları uzun olabilir; 100 karakteri aşan parametre değerleri kısaltılır. Uzun ürün adını parametreye koyacaksan kısalt veya `item_id` ile eşleştir.

---

## Kitleler

### Oluşturma

Yönetici (Admin) → Veri görüntüleme (Data display) → Kitleler (Audiences)

**Kullanım alanları:**
- Yeniden pazarlama kitleleri (Google Ads'e aktarma; reklam kişiselleştirme onayı veren ziyaretçilerle sınırlıdır)
- Segment analizi
- Olay tetikleyen kitleler

### Kitle örnekleri

**Yüksek niyetli ziyaretçiler:**
- Fiyat sayfasını gördü
- Dönüşüm yapmadı
- Son 7 günde

**Sepeti terk edenler:**
- `begin_checkout` var, `purchase` yok
- Son 3 günde

**Etkileşimli kullanıcılar:**
- 3+ oturum
- Veya toplam 5+ dakika etkileşim

**Satın alanlar:**
- Purchase olayı
- Hariç tutmak için (aynı ürünü yeni alana reklam göstermemek)

---

## Hata ayıklama

### DebugView

Önce hata ayıklama modunu aç ([DebugView](https://support.google.com/analytics/answer/7201382)):
- Tag Assistant (tagassistant.google.com) veya GTM önizleme modu ile
- gtag.js'te: `gtag('config', 'G-XXXXXXXXXX', { 'debug_mode': true });`
- GTM'de: Google etiketinde (tüm olaylar) veya olay etiketinde (yalnız o olay) `debug_mode` parametresini `true` yap

Hata ayıklamayı kapatmak için parametreyi tamamen kaldır; `false` yapmak kapatmaz.

Görüntüleme: Yönetici (Admin) → Veri görüntüleme (Data display) → DebugView

Çerez onayı vermediysen kendi testinde de olaylar eksik görünebilir; test ederken bantta onay ver ve ayrıca "Reddet" senaryosunu ayrı dene.

### Gerçek zamanlı raporlar

Son 30 dakikadaki olayları kontrol et: Raporlar → Gerçek zamanlı.

### Sık sorunlar

**Olaylar görünmüyor:**
- Önce DebugView'a bak
- gtag veya GTM çalışıyor mu
- Onay durumu: `analytics_storage` reddedilmiş mi
- Filtre hariç tutmaları

**Parametre değerleri eksik:**
- Özel boyut oluşturulmamış
- Parametre adı uyuşmuyor
- Veri hâlâ işleniyor (standart mülkte günlük veri için tipik işleme süresi 12 saattir; [veri tazeliği](https://support.google.com/analytics/answer/11198161))

**Önemli etkinlikler kaydedilmiyor:**
- Olay önemli etkinlik olarak işaretlenmemiş
- Olay adı birebir aynı değil (büyük-küçük harf dâhil)
- Sayım yöntemi (oturum başına mı, her olayda mı)

**Satın alma tutarları yanlış:**
- `currency` eksik veya `TL` yazılmış (`TRY` olmalı)
- Tutar metin olarak (`"1.249,90"`) gönderilmiş
- Altyapı entegrasyonu ve GTM birlikte gönderiyor (çift sayım)

---

## Veri kalitesi

### İç trafik

Yönetici (Admin) → Veri akışları (Data streams) → [Akış] → Etiket ayarlarını yapılandır (Configure tag settings) → İç trafiği tanımla (Define internal traffic)

**Hariç tut:**
- Ofis IP adresleri
- Geliştirici trafiği
- Test ortamları

### İstenmeyen yönlendirmeler (ödeme sayfaları ve 3D Secure)

Türkiye'de kartlı ödemede ziyaretçi çoğu zaman ödeme altyapısının veya bankanın 3D Secure sayfasına gidip siteye geri döner. Bu alan adları ayarlanmazsa dönüş ziyareti ve satın alma, kendi reklam kampanyana değil ödeme altyapısına veya bankaya atfedilir.

Google'ın [istenmeyen yönlendirmeler belgesine](https://support.google.com/analytics/answer/10327750) göre: Yönetici (Admin) → Veri akışları (Data streams) → Web → [Akış] → Etiket ayarlarını yapılandır (Configure tag settings) → Tümünü göster (Show all) → İstenmeyen yönlendirmeleri listele (List unwanted referrals). Akış başına en fazla 50 koşul eklenebilir. Eşleşen olaylara `ignore_referrer` eklenir ve o alan adı trafik kaynağı olarak gösterilmez; ancak alan adını listeye eklemeden önce oradan gelmiş kullanıcıların sonraki oturumları hâlâ ona atfedilebilir.

Listeye eklenecek alan adlarını kendi verinden bul: Raporlar → Edinme → Trafik edinme'de oturum kaynağı olarak ödeme altyapısının (iyzico, PayTR, Param vb.) veya banka alan adlarının görünüp görünmediğine bak. Bankaların 3D Secure alan adları çok sayıdadır ve değişebilir; listeyi tahminle değil gözleme göre oluştur, düzenli kontrol et.

### Alanlar arası ölçüm

Birden çok alan adın aynı oturumu paylaşacaksa (ör. ayrı bir ödeme alan adı veya blog):

1. Yönetici (Admin) → Veri akışları (Data streams) → [Akış] → Etiket ayarlarını yapılandır (Configure tag settings)
2. Alan adlarını yapılandır (Configure your domains)
3. Oturumu paylaşması gereken tüm alan adlarını listele

### Oturum ayarları

Yönetici (Admin) → Veri akışları (Data streams) → [Akış] → Etiket ayarlarını yapılandır (Configure tag settings)

- Oturum zaman aşımı (varsayılan 30 dakika)
- Etkileşimli oturum süresi (varsayılan 10 saniye)

### Kişisel veri sızıntısı

Google'ın politikaları, kişiyi tanımlayabilecek verinin Analytics'e gönderilmesini yasaklar; URL'ler, sayfa başlıkları, arama kutuları ve form alanları en sık sızıntı yerleridir ([kişisel veriden kaçınma](https://support.google.com/analytics/answer/6366371)). Türk sitelerinde sık rastlananlar: sipariş takip sayfası adresinde telefon veya e-posta, "şifremi unuttum" bağlantısında e-posta, arama kutusuna yazılan T.C. kimlik numarası. Bunları göndermeden önce adres ve parametrelerden temizle.

---

## Google Ads bağlantısı

### Bağlama

1. Yönetici (Admin) → Ürün bağlantıları (Product links) → Google Ads bağlantıları
2. Google Ads'te otomatik etiketlemeyi (auto-tagging) aç
3. Önemli etkinlikleri Google Ads'e dönüşüm olarak aktar

### Kitle aktarımı

GA4'te oluşturulan kitleler Google Ads'te yeniden pazarlama ve hariç tutma için kullanılabilir. Bu kitleler reklam kişiselleştirme (`ad_personalization`) onayına bağlıdır; onay vermeyen ziyaretçiler kitleye katkı vermez. Onay kurulumu: [gtm-kurulumu.md](gtm-kurulumu.md) → "Onay yönetimi". Bu kitlelerle yapılan yeniden pazarlama hedefli reklamdır: mevzuat, reklamın hangi ölçütlerle gösterildiğine ve bunun nasıl değiştirilebileceğine dair kolay erişilebilir bilgi istiyor ve platformda reklam veren işletme bu bilgilendirmeden kendisinin sorumlu olduğunu varsaymalı. Platformun "Bu reklamı neden görüyorum?" aracının yeterli olup olmadığı hâlâ açık; güvenli yol hedefleme ölçütlerini ve platformun reklam tercihleri sayfasının bağlantısını gizlilik ve çerez metninde de göstermek (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` bölüm 9; hukuki tavsiye değildir).

Dönüşümlerin Google Ads'e doğru aktarılması, gelişmiş dönüşümler ve sunucu tarafı ölçüm için `pazarlama:donusum-takibi`.
