# Olay Kütüphanesi

İş türüne ve bağlama göre ölçülecek olayların kapsamlı listesi. Olay ve özellik adları İngilizce bırakıldı: GA4'ün önerilen olaylarıyla ve yazılım ekiplerinin alışkanlığıyla uyuşurlar. Karaktersiz Türkçe adlar kullanacaksan (`satin_alma_tamamlandi`) tümünü öyle yap, iki dili karıştırma. Türkçe karakter kullanma.

## İçindekiler
- Tanıtım sitesi olayları (gezinme ve etkileşim, CTA ve form, dönüşüm)
- Ürün/uygulama olayları (ilk kullanım, temel kullanım, hata ve destek, mobil uygulama)
- Gelir olayları (fiyat ve ödeme, abonelik yönetimi)
- E-ticaret olayları (göz atma, sepet, ödeme, satın alma sonrası)
- Türk e-ticaretine özgü olaylar (ödeme yöntemi, taksit, kapıda ödeme, havale/EFT, kargo)
- B2B / SaaS'a özgü olaylar (ekip ve iş birliği, entegrasyon, hesap)
- Olay özellikleri (parametreler)
- Huni olay sıraları

## Tanıtım sitesi olayları

### Gezinme ve etkileşim

| Olay adı | Açıklama | Özellikler |
|------------|-------------|------------|
| page_view | Sayfa yüklendi (zenginleştirilmiş) | page_title, page_location, content_group |
| scroll_depth | Kullanıcı belirli bir derinliğe kaydırdı | depth (25, 50, 75, 100) |
| outbound_link_clicked | Dış siteye tıklama | link_url, link_text |
| internal_link_clicked | Site içi tıklama | link_url, link_text, location |
| video_played | Video başladı | video_id, video_title, duration |
| video_completed | Video bitti | video_id, video_title, duration |

GA4'ün gelişmiş ölçümü bunların bir kısmını kendi adlarıyla (`scroll`, `click`, `video_start`) toplar; aynı şeyi ikinci kez özel olayla ölçme. Ayrıntı: [ga4-kurulumu.md](ga4-kurulumu.md).

### CTA ve form etkileşimleri

| Olay adı | Açıklama | Özellikler |
|------------|-------------|------------|
| cta_clicked | Harekete geçirici düğme tıklandı | button_text, cta_location, page |
| form_started | Kullanıcı formu doldurmaya başladı | form_name, form_location |
| form_field_completed | Alan dolduruldu | form_name, field_name (alanın adı, girilen değer değil) |
| form_submitted | Form başarıyla gönderildi | form_name, form_location |
| form_error | Form doğrulaması başarısız | form_name, error_type |
| resource_downloaded | Kaynak indirildi | resource_name, resource_type |
| whatsapp_clicked | WhatsApp düğmesine tıklandı | location, page |
| phone_clicked | Telefon numarasına tıklandı (`tel:` linki) | location, page |

WhatsApp ve telefon tıklamaları Türk sitelerinde, özellikle yerel hizmet işletmelerinde, sık bir dönüşüm yoludur. Tıklama, görüşmenin gerçekleştiği anlamına gelmez; "potansiyel iletişim" diye raporla.

### Dönüşüm olayları

| Olay adı | Açıklama | Özellikler |
|------------|-------------|------------|
| signup_started | Kayıt başlatıldı | source, page |
| signup_completed | Kayıt tamamlandı | method, plan, source |
| demo_requested | Demo formu gönderildi | company_size, industry |
| contact_submitted | İletişim formu gönderildi | inquiry_type |
| quote_requested | Teklif istendi | service_type, city |
| newsletter_subscribed | E-posta listesine kayıt | source, list_name |
| trial_started | Ücretsiz deneme başladı | plan, source |

Bülten ve ticari ileti izinlerinde olay, izin kaydının yerini tutmaz: onayın kendisi İYS'ye ve kendi kayıtlarına işlenir (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`, hukuki tavsiye değildir).

---

## Ürün/uygulama olayları

### İlk kullanım (onboarding)

| Olay adı | Açıklama | Özellikler |
|------------|-------------|------------|
| signup_completed | Hesap oluşturuldu | method, referral_source |
| onboarding_started | İlk kullanım başladı | - |
| onboarding_step_completed | Adım tamamlandı | step_number, step_name |
| onboarding_completed | Tüm adımlar bitti | steps_completed, time_to_complete |
| onboarding_skipped | Kullanıcı ilk kullanımı atladı | step_skipped_at |
| first_key_action_completed | "Aha" anına ulaşıldı | action_type |

### Temel kullanım

| Olay adı | Açıklama | Özellikler |
|------------|-------------|------------|
| session_started | Uygulama oturumu başladı | session_number |
| feature_used | Özellik kullanıldı | feature_name, feature_category |
| action_completed | Temel eylem tamamlandı | action_type, count |
| content_created | Kullanıcı içerik oluşturdu | content_type |
| content_edited | Kullanıcı içeriği düzenledi | content_type |
| content_deleted | Kullanıcı içeriği sildi | content_type |
| search_performed | Uygulama içi arama | query, results_count |
| settings_changed | Ayar değişti | setting_name, new_value |
| invite_sent | Kullanıcı başkasını davet etti | invite_type, count |

Arama sorgusunu (`query`) gönderiyorsan kullanıcıların arama kutusuna telefon, e-posta veya T.C. kimlik numarası yazabileceğini unutma; bu desenleri göndermeden önce temizle.

### Hata ve destek

| Olay adı | Açıklama | Özellikler |
|------------|-------------|------------|
| error_occurred | Hata yaşandı | error_type, error_message, page |
| help_opened | Yardım açıldı | help_type, page |
| support_contacted | Destek talebi | contact_method (whatsapp, telefon, e-posta, canli-destek), issue_type |
| feedback_submitted | Geri bildirim verildi | feedback_type, rating |

### Mobil uygulama

GA4 uygulama veri akışında bazı olaylar kendiliğinden toplanır; örneğin `first_open` (kurulum veya yeniden kurulumdan sonra ilk açılış) ve `in_app_purchase` (App Store veya Google Play üzerinden yapılan uygulama içi satın alma, ilk abonelik dâhil) ([otomatik toplanan olaylar](https://support.google.com/analytics/answer/9234069), İngilizce). Bunları özel adla yeniden ölçme; eksik kalanları ekle:

| Olay adı | Açıklama | Özellikler |
|------------|-------------|------------|
| paywall_viewed | Ödeme duvarı gösterildi | paywall_id, placement |
| push_permission_responded | Bildirim izni sorusu cevaplandı | granted (bool) |
| app_rating_prompted | Mağaza puanı istendi | trigger |

Ödeme duvarı ölçümü için `pazarlama:odeme-duvari`, mağaza sayfası için `pazarlama:uygulama-magazasi`.

---

## Gelir olayları

### Fiyat ve ödeme

| Olay adı | Açıklama | Özellikler |
|------------|-------------|------------|
| pricing_viewed | Fiyat sayfası görüldü | source |
| plan_selected | Paket seçildi | plan_name, billing_cycle (aylik, yillik) |
| checkout_started | Ödeme başladı | plan, value, currency |
| payment_info_entered | Ödeme bilgisi girildi | payment_method |
| purchase_completed | Satın alma başarılı | plan, value, currency, transaction_id |
| purchase_failed | Satın alma başarısız | error_reason, plan |

`purchase_failed` için `error_reason` değerini ödeme altyapısının hata koduna göre sınıflandır (yetersiz bakiye, 3D Secure doğrulanmadı, kart limiti, banka reddi). 3D Secure kaynaklı başarısızlıkların payı, ödeme sayfası iyileştirmesinin en somut göstergelerinden biridir (`pazarlama:donusum-optimizasyonu`).

### Abonelik yönetimi

| Olay adı | Açıklama | Özellikler |
|------------|-------------|------------|
| trial_started | Deneme başladı | plan, trial_length |
| trial_ended | Deneme bitti | plan, converted (bool) |
| subscription_upgraded | Paket yükseltildi | from_plan, to_plan, value |
| subscription_downgraded | Paket düşürüldü | from_plan, to_plan |
| subscription_cancelled | İptal edildi | plan, reason, tenure |
| subscription_renewed | Yenilendi | plan, value |
| billing_updated | Ödeme yöntemi değişti | - |
| payment_retry_failed | Yenileme ödemesi alınamadı | attempt_number, error_reason |

Başarısız yenileme ödemelerinin kurtarılması için `pazarlama:abone-kaybi`.

---

## E-ticaret olayları

Aşağıdaki adlar araçtan bağımsız bir ölçüm planı içindir. GA4'e gönderirken Google'ın önerilen e-ticaret olaylarına eşle: `product_viewed` → `view_item`, `product_list_viewed` → `view_item_list`, `product_added_to_cart` → `add_to_cart`, `cart_viewed` → `view_cart`, `checkout_started` → `begin_checkout`, `shipping_info_entered` → `add_shipping_info`, `payment_info_entered` → `add_payment_info`, `purchase_completed` → `purchase`, `refund_completed` → `refund` ([e-ticaret ölçümü](https://developers.google.com/analytics/devguides/collection/ga4/ecommerce), İngilizce).

### Göz atma

| Olay adı | Açıklama | Özellikler |
|------------|-------------|------------|
| product_viewed | Ürün sayfası görüldü | product_id, product_name, category, price |
| product_list_viewed | Kategori/liste görüldü | list_name, products[] |
| product_searched | Arama yapıldı | query, results_count |
| product_filtered | Filtre uygulandı | filter_type, filter_value |
| product_sorted | Sıralama uygulandı | sort_by, sort_order |

### Sepet

| Olay adı | Açıklama | Özellikler |
|------------|-------------|------------|
| product_added_to_cart | Ürün eklendi | product_id, product_name, price, quantity |
| product_removed_from_cart | Ürün çıkarıldı | product_id, product_name, price, quantity |
| cart_viewed | Sepet sayfası görüldü | cart_value, items_count |
| free_shipping_threshold_shown | Ücretsiz kargo eşiğine kalan tutar gösterildi | remaining_value |

### Ödeme

| Olay adı | Açıklama | Özellikler |
|------------|-------------|------------|
| checkout_started | Ödeme başladı | cart_value, items_count |
| checkout_step_completed | Adım tamamlandı | step_number, step_name |
| shipping_info_entered | Teslimat bilgisi girildi | shipping_method, city (il; açık adres değil) |
| payment_info_entered | Ödeme bilgisi girildi | payment_method |
| coupon_applied | Kupon kullanıldı | coupon_code, discount_value |
| purchase_completed | Sipariş verildi | transaction_id, value, currency, items[] |

### Satın alma sonrası

| Olay adı | Açıklama | Özellikler |
|------------|-------------|------------|
| order_confirmed | Onay sayfası görüldü | transaction_id |
| refund_requested | İade talebi başladı | transaction_id, reason |
| refund_completed | İade tamamlandı | transaction_id, value |
| review_submitted | Ürün yorumu yapıldı | product_id, rating |

`refund_requested` için `reason` değerlerini sabit bir listeden seç (beden uymadı, hasarlı geldi, beklentiyi karşılamadı, cayma). İade nedenleri ürün sayfası ve beden tablosu iyileştirmesine doğrudan veri sağlar.

---

## Türk e-ticaretine özgü olaylar

Türk ödeme sayfasında taksit, havale/EFT ve kapıda ödeme gibi seçenekler GA4'ün önerilen olaylarında ayrı olarak yoktur. Bunları önerilen olayların parametreleriyle ve birkaç özel olayla ölç. Değerleri harf çevirisiyle, küçük harf ve tireyle yaz; listeyi ölçüm planında sabitle.

| Olay adı | Ne zaman | Özellikler | Not |
|---|---|---|---|
| `add_payment_info` (önerilen) | Ödeme yöntemi seçildi | `payment_type`: `kredi-karti`, `banka-karti`, `havale-eft`, `kapida-odeme`, `dijital-cuzdan` | `payment_type` GA4'ün önerdiği parametredir |
| `installment_selected` (özel) | Kullanıcı taksit seçeneğini değiştirdi | `installment_count` (1 = tek çekim), `installment_total`, `currency` | Taksit tablosunun gerçekten kullanılıp kullanılmadığını gösterir |
| `add_shipping_info` (önerilen) | Kargo seçildi | `shipping_tier`: `standart`, `ayni-gun`, `ertesi-gun`, `magazadan-teslim` | `shipping_tier` GA4'ün önerdiği parametredir |
| `purchase` (önerilen) | Sipariş kesinleşti | `transaction_id`, `value`, `currency: "TRY"`, `items`, ek olarak özel `payment_type`, `installment_count`, `payment_status` | Aşağıdaki "satın alma ne zaman" kararına bak |
| `bank_transfer_confirmed` (özel, sunucu) | Havale/EFT parası hesaba geçti | `transaction_id`, `value`, `currency` | Havale siparişlerinin tahsilat oranını ölçer |
| `cod_refused` (özel, sunucu) | Kapıda ödemeli sipariş teslimde reddedildi | `transaction_id`, `value`, `currency`, `reason` | Kapıda ödeme gelirini gerçeğe yaklaştırır |
| `invoice_type_selected` (özel) | Bireysel veya kurumsal fatura seçildi | `invoice_type`: `bireysel`, `kurumsal` | B2B siparişleri ayırmak için |

**Satın alma ne zaman sayılır? Karar ver ve yaz:**

| Ödeme yöntemi | Önerilen sayım anı | Neden |
|---|---|---|
| Kart (3D Secure dâhil) | Ödeme altyapısı (iyzico, PayTR, Param vb.) başarılı ödemeyi sunucuna bildirdiğinde | Teşekkürler sayfası yenilenebilir, 3D dönüşü yarıda kalabilir |
| Havale/EFT | Ya sipariş anında `payment_status: bekliyor` ile, ya para geldiğinde | İkisi de savunulabilir; karışık uygulama raporu bozar |
| Kapıda ödeme | Sipariş anında `payment_status: kapida` ile; ret olursa `refund` veya `cod_refused` | Reklam optimizasyonu sipariş anını ister, gelir raporu teslimi |
| Uygulama içi satın alma | Mağazanın (App Store, Google Play) işlemi onaylamasıyla | GA4 uygulama akışında `in_app_purchase` kendiliğinden toplanır |

Aynı sipariş hem tarayıcıdan hem sunucudan gönderiliyorsa ikisinde de aynı `transaction_id` kullan; GA4 bu parametreyi yinelenen satın almaları önlemek için kullanır ([olay referansı: purchase](https://developers.google.com/analytics/devguides/collection/ga4/reference/events#purchase), İngilizce). Reklam platformlarına aktarım ve çift sayım ayrıntısı: `pazarlama:donusum-takibi` (henüz yayımlanmadıysa orijinal paketteki `conversion-tracking`).

**Fiyat ve vergi:** GA4'te `value`, ürünlerin (`price` × `quantity`) toplamıdır; kargo ve vergi `value`'ya katılmaz, ayrı `shipping` ve `tax` parametreleriyle gönderilir (aynı belge). Türkiye'de tüketiciye gösterilen fiyat vergiler dâhil olduğundan (`pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`; hukuki tavsiye değildir), `price` değerinin KDV dâhil mi hariç mi gönderileceğine karar ver, yaz ve sipariş sistemindeki rakamla tutarlı tut. Taksitli satışta vade farkı varsa `value` peşin fiyatla mı vade farkıyla mı gönderilecek, onu da yaz.

---

## B2B / SaaS'a özgü olaylar

### Ekip ve iş birliği

| Olay adı | Açıklama | Özellikler |
|------------|-------------|------------|
| team_created | Yeni ekip/kuruluş oluşturuldu | team_size, plan |
| team_member_invited | Davet gönderildi | role, invite_method |
| team_member_joined | Üye daveti kabul etti | role |
| team_member_removed | Üye çıkarıldı | role |
| role_changed | Yetkiler güncellendi | user_id, old_role, new_role |

### Entegrasyon olayları

| Olay adı | Açıklama | Özellikler |
|------------|-------------|------------|
| integration_viewed | Entegrasyon sayfası görüldü | integration_name |
| integration_started | Kurulum başladı | integration_name |
| integration_connected | Bağlantı kuruldu | integration_name (ör. e-fatura, muhasebe, pazaryeri) |
| integration_disconnected | Entegrasyon kaldırıldı | integration_name, reason |

### Hesap olayları

| Olay adı | Açıklama | Özellikler |
|------------|-------------|------------|
| account_created | Yeni hesap | source, plan |
| account_upgraded | Paket yükseltme | from_plan, to_plan |
| account_churned | Hesap kapandı | reason, tenure, mrr_lost |
| account_reactivated | Geri dönen müşteri | previous_tenure, new_plan |

---

## Olay özellikleri (parametreler)

### Eklenecek standart özellikler

**Kullanıcı bağlamı:**
```
user_id: "12345"            // kendi sistemindeki anlamsız kimlik; e-posta veya telefon değil
user_type: "free" | "trial" | "paid"
account_id: "acct_123"
plan_type: "baslangic" | "pro" | "kurumsal"
```

**Oturum bağlamı:**
```
session_id: "sess_abc"
session_number: 5
page: "/fiyatlar"
referrer: "https://www.google.com.tr"
```

**Kampanya bağlamı:**
```
source: "google"
medium: "cpc"
campaign: "efsane-cuma-2026"
content: "hero-cta"
```

**Ürün bağlamı (e-ticaret):**
```
product_id: "SKU123"
product_name: "Ürün Adı"
category: "Kategori"
price: 1249.90               // sayı; ondalık ayırıcı nokta, binlik ayırıcı yok
quantity: 1
currency: "TRY"
```

Özellik değerlerinde (ürün adı, kategori) Türkçe karakter sorun değildir; sorun olan, olay ve özellik **adlarında** ve UTM değerlerinde Türkçe karakterdir.

**Zaman:**
```
timestamp: "2026-11-15T10:30:00+03:00"   // Türkiye saati (UTC+3)
time_on_page: 45
session_duration: 300
```

Raporlama saat dilimini mülk ayarlarında Türkiye olarak seç; sunucu tarafından gelen olaylarda UTC ile Türkiye saatini karıştırma, yoksa gece yarısına yakın siparişler yanlış güne düşer.

---

## Huni olay sıraları

### Kayıt hunisi
1. signup_started
2. signup_step_completed (e-posta)
3. signup_step_completed (şifre)
4. signup_completed
5. onboarding_started

### Satın alma hunisi (SaaS)
1. pricing_viewed
2. plan_selected
3. checkout_started
4. payment_info_entered
5. purchase_completed

### E-ticaret hunisi
1. product_viewed
2. product_added_to_cart
3. cart_viewed
4. checkout_started
5. shipping_info_entered
6. payment_info_entered (ödeme yöntemi ve taksit seçimiyle)
7. purchase_completed

Kartla ödemede 6 ile 7 arasında bankanın 3D Secure sayfası vardır; bu adımdaki kaybı ayrı görmek için sunucu tarafında "3D'ye gönderildi" ve "3D'den döndü" kayıtlarını tut.

### Mobil uygulama abonelik hunisi
1. first_open
2. onboarding_completed
3. paywall_viewed
4. trial_started
5. in_app_purchase (ücretli ilk dönem) veya deneme sonrası ilk yenileme (mağazanın sunucu bildirimiyle)
