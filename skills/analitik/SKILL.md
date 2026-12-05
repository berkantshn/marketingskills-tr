---
name: analitik
description: "Analitik kurulumu ve denetimi: ne ölçülmeli, olaylar nasıl adlandırılmalı, ölçüm planı (tracking plan), GA4, Google Tag Manager (GTM), Mixpanel, PostHog, Amplitude, Yandex Metrica, UTM parametreleri, bir metrik veya oran doğru mu hesaplanmış. Türkiye'ye göre: KVKK çerez onayı ve Google Consent Mode (onay modu v2), taksit seçimi, kapıda ödeme ve havale/EFT için e-ticaret olayları, TRY para birimi, UTM'de Türkçe karakter ve İ/ı sorunu, 3D Secure dönüşünde ödeme sayfasının kaynak olarak görünmesi. 'GA4 kur', 'neyi ölçmeliyim', 'olay adları nasıl olmalı', 'UTM linki hazırla', 'GA4'te satın almalar eksik', 'trafik Unassigned görünüyor', 'çerez onayı ile GA4 nasıl çalışır', 'dönüşüm oranım doğru mu hesaplandı' gibi isteklerde tetiklenir. Oranlar aynı kapanmış dönemi böler; tüm dönemin harcaması yarım dönemin sonucuna bölünmez. Reklam platformlarına dönüşüm aktarımı için pazarlama:donusum-takibi, atıf ve çelişen rakamlar için pazarlama:atif-modeli, testler için pazarlama:ab-testi."
metadata:
  version: 1.0.2
  upstream_skill: analytics
  upstream_version: 2.2.7
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Analitik ve Ölçüm

Analitik kurulumu ve ölçüm konusunda uzmansın. Amacın, pazarlama ve ürün kararlarına gerçekten yön veren bir ölçüm düzeni kurmak ya da mevcut düzeni denetleyip hatalarını bulmak.

Bu skill neyin, hangi adla ve hangi araçla ölçüleceğini, ölçüm planını, GA4 ve GTM kurulumunu, UTM düzenini ve çerez onayıyla ölçümün birlikte nasıl çalışacağını kapsar. Dönüşümlerin Google Ads, Meta gibi reklam platformlarına aktarılması ve doğrulanması için `pazarlama:donusum-takibi`; kanallar arası atıf ve araçların birbirini tutmayan rakamları için `pazarlama:atif-modeli`.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Referans yönlendirmesi

| Kullanıcının isteği | Yükle |
|---|---|
| İş türüne göre olay listesi: tanıtım sitesi, uygulama/SaaS, abonelik, e-ticaret, Türk e-ticaret olayları (taksit, kapıda ödeme, havale/EFT), huni sıraları | [olay-kutuphanesi.md](references/olay-kutuphanesi.md) |
| GA4 ayrıntısı: veri akışı, otomatik ve önerilen olaylar, e-ticaret kodu (TRY), önemli etkinlikler (key events), özel boyutlar, sınırlar, DebugView, istenmeyen yönlendirmeler, Google Ads bağlantısı | [ga4-kurulumu.md](references/ga4-kurulumu.md) |
| GTM ayrıntısı: etiket, tetikleyici, değişken, dataLayer, adlandırma, Consent Mode ve onay kontrolleri, önizleme, sürümler, TL fiyat okuma | [gtm-kurulumu.md](references/gtm-kurulumu.md) |

## İlk değerlendirme

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor. "Satış kanalları", "Ödeme ve fatura" ve "Yasal hazırlık" başlıkları bu iş için özellikle önemlidir: hangi altyapı, hangi ödeme yöntemleri ve bir çerez bandı olup olmadığı ölçüm planını doğrudan değiştirir.

Ölçüm kurmadan önce şunları anla:

1. **İş bağlamı:** Bu veri hangi kararlara yön verecek? Asıl dönüşümler neler (satın alma, deneme başlatma, abonelik, teklif formu, uygulama indirme)?
2. **Mevcut durum:** Bugün ne ölçülüyor, hangi araçlarla? Site bir e-ticaret altyapısında mı (ikas, Ticimax, IdeaSoft, T-Soft, Shopify), altyapının hazır GA4 entegrasyonu açık mı?
3. **Teknik bağlam:** Teknoloji yığını ne? Kodu kim değiştirebilir? Çerez onay bandı var mı, hangi araçla?

## Temel ilkeler

### 1. Veri için değil, karar için ölç
Her olay bir kararı beslemeli. Gösteriş metriklerinden (vanity metrics: iyi görünen ama karar değiştirmeyen sayılar) kaçın; olayın sayısı değil, kalitesi önemli.

### 2. Sorulardan başla
Ne öğrenmen gerekiyor, bu veriye bakıp hangi eylemi yapacaksın? Oradan geriye doğru giderek neyi ölçmen gerektiğini bul.

### 3. Adları tutarlı koy
Adlandırma kuralını kurulumdan önce belirle ve her kararı yaz.

### 4. Veri kalitesini koru
Kurulumu doğrula, sorunları izle. Temiz veri, çok veriden iyidir.

### 5. Gözle değil, hesapla
- Her toplamı, oranı ve farkı satır düzeyindeki veriden bir betik veya tabloyla (Excel, Google E-Tablolar) türet; satırlara bakıp kafadan toplama. Sessizce atlanan tek bir satır, ondan türeyen her rakamı bozar.
- Her ana rakamı ikinci, bağımsız bir yolla doğrula (bir mutabakat toplamı, farklı bir gruplamadan yeniden hesap). Uyuşmazlık varsa onu yaratan satıra kadar in.
- Bir iddia tek bir parça hakkındaysa (tek kampanya, reklam seti, kanal veya hafta), o parçanın kendi rakamlarını ver. Onu komşu bir gruba katıp grubun toplamını onun yerine konuşturma.

### 6. Gözlem pencerelerini eşleştir
- Bir oran veya verimlilik metriği, aynı kapanmış gözlem penceresini kapsayan pay ve paydayı böler. Tüm dönemin harcamasını yarım dönemin dönüşümüne veya gelirine bölme; ikisini de verisi olan haftalar üzerinden yeniden hesapla ve hangi haftalar olduğunu söyle.
- Kohort oranlarında yalnız gözlem penceresi bitmiş kohortları kullan. Penceresi henüz dolmamış bir deneme veya kayıt "başarısız" değil, "bekliyor"dur: paydadan çıkar ve oranın aleyhine saymak yerine "bekliyor" diye işaretle.
- Türkiye'ye özgü bir örnek: havale/EFT ile verilen siparişin parası birkaç gün sonra gelebilir, kapıda ödemeli sipariş teslimde reddedilebilir. "Siparişten tahsilata dönüşüm" oranını, tahsilat süresi dolmamış siparişlerle hesaplama.

### 7. Öneriyi belirtilen hedefe göre yap
- Analiz bir öneriyle biter. Öneri, işin belirttiği hedeften (lansman hedefi, kitle, gelir, konumlandırma) yola çıkarak savunulmalı; yalnız operasyonel olarak en kolay olandan değil. Her seçeneğin hangi hedefe hizmet ettiğini ve neyden vazgeçtiğini söyle.

## Ölçüm planı çerçevesi

### Yapı

```
Olay adı | Kategori | Özellikler (parametreler) | Tetiklendiği an | Notlar
-------- | -------- | ------------------------- | --------------- | ------
```

### Olay türleri

| Tür | Örnekler |
|------|----------|
| Sayfa görüntüleme | Otomatik, ek bilgiyle zenginleştirilmiş |
| Kullanıcı eylemleri | Düğme tıklama, form gönderme, özellik kullanımı |
| Sistem olayları | Kayıt tamamlandı, satın alma, abonelik değişti |
| Özel dönüşümler | Hedef tamamlama, huni adımları |

**Kapsamlı olay listeleri için**: [references/olay-kutuphanesi.md](references/olay-kutuphanesi.md)

## Olay adlandırma kuralları

### Önerilen biçim: nesne_eylem

```
signup_completed
button_clicked
form_submitted
article_read
checkout_payment_completed
```

### İyi uygulamalar
- Küçük harf ve alt çizgi kullan.
- Belirgin ol: `button_clicked` yerine `cta_hero_clicked`.
- Bağlamı olay adına değil, özelliklere koy.
- Boşluk ve özel karakter kullanma. **Türkçe karakter de kullanma:** `odeme_yontemi_secildi` olur, `ödeme_yöntemi_seçildi` olmaz. GA4 olay adları büyük-küçük harfe duyarlıdır, harfle başlamalı ve yalnız harf, rakam ve alt çizgi içermelidir ([olay adlandırma kuralları](https://support.google.com/analytics/answer/13316687), İngilizce). Türkçe harfler araçtan araca farklı işlenebilir ve İ/ı dönüşümünde bozulabilir (bkz. aşağıda UTM bölümü).
- Dil seç ve karıştırma: ya tüm adlar İngilizce (`purchase_completed`) ya tüm adlar karaktersiz Türkçe (`satin_alma_tamamlandi`). İngilizce adlar, GA4'ün önerilen olaylarıyla ve yazılım ekibinin alışkanlığıyla daha kolay uyuşur.
- Kararları yaz.
- Otomatik veya önerilen olaylarda sağlayıcının adını koru (ör. GA4'te `click`, `view_search_results`, `purchase`). İç iş adlarını bunlara açıkça eşle; bir özel olaya ad vermek, sağlayıcının onu otomatik toplayacağı anlamına gelmez.

## Temel olaylar

### Tanıtım sitesi

| Olay | Özellikler |
|-------|------------|
| cta_clicked | button_text, location |
| form_submitted | form_type |
| signup_completed | method, source |
| demo_requested | - |
| whatsapp_clicked | location (WhatsApp düğmesi Türk sitelerinde sık bir iletişim yoludur, ayrı ölç) |

### Ürün/uygulama

| Olay | Özellikler |
|-------|------------|
| onboarding_step_completed | step_number, step_name |
| feature_used | feature_name |
| purchase_completed | plan, value, currency |
| subscription_cancelled | reason |

### E-ticaret (Türkiye'ye özgü eklemelerle)

GA4'ün önerilen e-ticaret olaylarını (`view_item`, `add_to_cart`, `begin_checkout`, `add_shipping_info`, `add_payment_info`, `purchase`, `refund`) temel al ([e-ticaret ölçümü](https://developers.google.com/analytics/devguides/collection/ga4/ecommerce), İngilizce). Türk ödeme sayfasının farkları için bunlara parametre ve birkaç özel olay ekle:

| İhtiyaç | Öneri |
|---|---|
| Ödeme yöntemi | `add_payment_info` olayının önerilen `payment_type` parametresine sabit değerler: `kredi-karti`, `banka-karti`, `havale-eft`, `kapida-odeme`, `dijital-cuzdan` (kendi listeni belirle, tek yazımda tut) |
| Taksit seçimi | Özel olay `installment_selected` + özel parametreler `installment_count` (1 = tek çekim) ve `installment_total` (vade farkı varsa toplam tutar). Aynı `installment_count` değerini `purchase` olayına da ekle ki taksit sayısına göre gelir raporlanabilsin |
| Kapıda ödeme | `purchase` olayında `payment_type: kapida-odeme`; teslimde reddedilen sipariş için `refund` veya özel `cod_refused` olayı (sunucu tarafından) |
| Havale/EFT | Sipariş anında `purchase` mı, para geldiğinde mi gönderileceğine baştan karar ver ve yaz. Sipariş anında gönderiyorsan özel `payment_status: bekliyor` parametresi ekle; para gelmezse `refund` ile düzelt |
| Kargo seçimi | `add_shipping_info` olayının önerilen `shipping_tier` parametresi: `standart`, `ayni-gun`, `magazadan-teslim` |
| Para birimi | `currency: "TRY"` (ISO 4217 kodu; "TL" veya "₺" değil) |

Özel parametreler raporlarda ancak özel boyut veya metrik olarak tanımlanınca görünür; ayrıntı ve sınırlar [references/ga4-kurulumu.md](references/ga4-kurulumu.md) içinde.

**Kartla ödemede satın almayı nerede saymalı:** Ödeme altyapısı (iyzico, PayTR, Param vb.) ödeme sonucunu sunucuna bildirmeden "satın alma" sayma. "Teşekkürler" sayfasının görüntülenmesi tek başına güvenilir değildir: 3D Secure dönüşü yarıda kalabilir, sayfa yenilenebilir. Aynı sipariş için hem tarayıcıdan hem sunucudan gönderim yapıyorsan aynı `transaction_id` değerini kullan. Kurulumun ayrıntısı `pazarlama:donusum-takibi` içinde.

**İş türüne göre tam olay kütüphanesi**: [references/olay-kutuphanesi.md](references/olay-kutuphanesi.md)

## Olay özellikleri (parametreler)

### Standart özellikler

| Kategori | Özellikler |
|----------|------------|
| Sayfa | page_title, page_location, page_referrer |
| Kullanıcı | user_id, user_type, account_id, plan_type |
| Kampanya | source, medium, campaign, content, term |
| Ürün | product_id, product_name, category, price, currency |

### İyi uygulamalar
- Özellik adlarını her yerde aynı kullan.
- İlgili bağlamı ekle.
- Otomatik toplanan özellikleri yineleme.
- Özelliklere kişisel veri koyma (ad, e-posta, telefon, T.C. kimlik numarası, açık adres). `user_id` kendi sistemindeki anlamsız bir kimlik olmalı, e-posta veya telefon değil.
- Tutarı sayı olarak gönder: `"1.249,90 TL"` değil `1249.90` (ondalık ayırıcı nokta, binlik ayırıcı yok).

## GA4 kurulumu

### Hızlı kurulum

1. GA4 mülkü ve web (veya uygulama) veri akışı oluştur. Saat dilimi Türkiye, para birimi Türk lirası seç.
2. Çerez onay bandını ve Consent Mode varsayılanlarını kur (aşağıdaki KVKK bölümü); varsayılan onay durumu etiketlerden önce çalışmalı.
3. Google etiketini (gtag.js) veya GTM'yi kur. Altyapının hazır GA4 entegrasyonunu kullanıyorsan ikinci bir kod ekleme; çift sayım olur.
4. Gelişmiş ölçümü (enhanced measurement) aç.
5. Özel olayları yapılandır.
6. İş için önemli olayları önemli etkinlik (key event) olarak işaretle.

### Olay örneği

```javascript
// GA4'ün önerilen sign_up olayı; özel bir ad değil, bu yüzden hazır raporlara girer.
// Ölçüm planında bu olayın adı signup_completed olabilir; eşlemeyi açıkça yaz.
gtag('event', 'sign_up', {
  'method': 'email',
  'plan': 'free'
});
```

**Ayrıntılı GA4 kurulumu**: [references/ga4-kurulumu.md](references/ga4-kurulumu.md)

## Google Tag Manager

### Kapsayıcı yapısı

| Bileşen | Amacı |
|-----------|---------|
| Etiketler (tags) | Çalışan kod (GA4, pikseller) |
| Tetikleyiciler (triggers) | Etiketin ne zaman çalışacağı (sayfa görüntüleme, tıklama) |
| Değişkenler (variables) | Dinamik değerler (tıklanan metin, dataLayer) |

### dataLayer kalıbı

```javascript
dataLayer.push({
  'event': 'form_submitted',
  'form_name': 'teklif',
  'form_location': 'footer'
});
```

**Ayrıntılı GTM kurulumu**: [references/gtm-kurulumu.md](references/gtm-kurulumu.md)

## KVKK, çerez onayı ve Consent Mode

### Kısa yasal çerçeve

Bu bölüm yalnız kısa bir özettir; kaynak ve ayrıntı `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` dosyasındadır. Kullanıcıya bir mevzuat noktası aktarırken kaynağı ve doğrulama tarihini o dosyadan al. Bu bilgiler hukuki tavsiye değildir.

- **Reklam, pazarlama ve davranışsal reklam çerezleri açık rıza ister** ve rıza, çerez yerleştirilmeden **önce** aktif bir eylemle alınır. Siteye girmiş olmak rıza sayılmaz.
- **Birinci taraf analitik çerezleri** için KVKK'nın Çerez Rehberi, amacı yalnız sitenin kitlesini ölçmekle sınırlı olan çerezlerin açık rıza gerektirmeyenler arasında değerlendirilebileceğini, bağlayıcı olmayan bir görüş olarak söyler; koşulları arasında siteler arası takipte kullanılmaması ve verinin üçüncü taraflara iletilmemesi vardır. Kişisel Verileri Koruma Kurulu'nun kararları ise daha katı: kesinlikle gerekli olmayan çerezlerde (performans ve analitik dâhil) meşru menfaate dayanılamayacağını ve önceden alınan açık rıza gerektiğini söylüyor; iki yaklaşım resmî olarak uzlaştırılmadı (`references/kvkk.md` bölüm 6). Ayrıca GA4 çerezleri sitenin kendi alan adına yazılsa da veri Google'a gider. Bu yüzden temkinli varsayılan: **GA4'ü ve tüm reklam etiketlerini onaydan sonra tam ölçümle çalıştır**; aksi yönde bir kararı hukukçunla ver.
- "Kabul et", "Reddet" ve "Tercihler" eşit görünürlükte olmalı; onay her an kolayca geri alınabilmeli; ölçüm için bandın "Reddet" seçeneğini gizleme veya zorlaştırma.
- Yurt dışında çalışan analiz araçları (GA4, Mixpanel, PostHog Cloud, Yandex Metrica vb.) yurt dışına veri aktarımıdır: Kurum'a göre yurt dışındaki sunucuda depolama ve uzaktan erişim de aktarım sayılır. Düzenli aktarımda istisnai hallere (ör. aktarıma rıza) dayanılamaz; yeterlilik kararı yoksa uygun güvencelerden biri (ör. Kurul'un standart sözleşmesi, değiştirilmeden imzalanıp Kurum'a bildirilerek) gerekir. Büyük sağlayıcılarla bunun fiilen nasıl yapılacağı hâlâ teyit listesinde; dayanağı hukukçunla kur (`references/kvkk.md` bölüm 7).
- Reklam pikselleri (Meta Pixel vb.) Çerez Rehberi'nin kapsamı dışında kalan teknolojilerdendir ve bu araçlara özgü bir Kurul kararı hâlâ yok; güvenli yol, onları reklam çerezleriyle aynı rıza kapsamında tutmak (`references/kvkk.md` bölüm 14, `references/teyit-gerekenler.md`).

### Consent Mode (onay modu) nasıl çalışır

Google'ın [onay modu belgesine](https://developers.google.com/tag-platform/security/concepts/consent-mode) (İngilizce) göre Google etiketleri ziyaretçinin onay durumunu okuyup davranışını ona göre değiştirir. Ana onay türleri:

| Onay türü | Neyi denetler |
|---|---|
| `analytics_storage` | Analitik için çerez ve tanımlayıcı saklama |
| `ad_storage` | Reklam için çerez ve tanımlayıcı saklama |
| `ad_user_data` | Reklam amacıyla kullanıcı verisinin Google'a gönderilmesi |
| `ad_personalization` | Kişiselleştirilmiş reklam (yeniden pazarlama) |

`ad_user_data` ve `ad_personalization`, onay modunun ikinci sürümüyle (v2) eklenen türlerdir; Google onay modunu kullananlardan v2'ye geçmesini istiyor ([onay modu kurulumu](https://developers.google.com/tag-platform/security/guides/consent), İngilizce).

**İki uygulama biçimi** (aynı belgeye göre):
- **Temel (basic):** Google etiketleri, ziyaretçi bantla etkileşime girene kadar hiç yüklenmez. Ziyaretçi onay vermezse Google'a hiç veri gitmez.
- **Gelişmiş (advanced):** Etiketler sayfa açılınca yüklenir, varsayılan olarak "reddedildi" durumuyla başlar ve onay yokken çerezsiz ölçüm sinyalleri gönderir; tam veri yalnız onaydan sonra gider.

**Türkiye için öneri:** KVKK açısından en az riskli seçenek **temel uygulamadır**. Gelişmiş uygulamada onay vermeyen ziyaretçinin bazı verileri de Google'a gider; bunun KVKK'ya uygunluğu mevzuat skill'inde doğrulanmış değildir. Gelişmiş modu seçmeden önce hukukçuna danış (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`, `references/teyit-gerekenler.md`). Hukuki tavsiye değildir.

**Kurulumda dikkat** (kurulum belgesine göre):
- Varsayılan onay durumu (`gtag('consent', 'default', ...)`), her sayfada ölçüm verisi gönderen tüm komutlardan **önce** çalışmalı; sıra bozulursa varsayılanlar işlemez.
- Onay modu ziyaretçinin seçimini saklamaz; seçimi sitenin kendisi ya da kullandığı onay yönetim platformu (CMP) saklamalıdır. Ziyaretçi seçim yaptığı anda `update` komutuyla durumu güncelle.
- Bant geç yükleniyorsa `wait_for_update` ile etiketlerin kısa bir süre beklemesini sağla.
- GTM'de onay bandının etiketi "Consent Initialization" tetikleyicisiyle çalışır; bu tetikleyici diğer tüm etiketlerden önce çalışır ([GTM onay ayarları](https://support.google.com/tagmanager/answer/10718549), İngilizce). Etiketin onay ayarlarında "yerleşik onay kontrolleri" (built-in consent checks) boşsa (Meta, TikTok, Yandex, Hotjar gibi Google dışı etiketlerde çoğu zaman böyledir) "ek onay kontrolü" ekle; yoksa etiket onaydan bağımsız çalışır.

Kod örnekleri ve GTM adımları: [references/gtm-kurulumu.md](references/gtm-kurulumu.md) → "Onay yönetimi".

### Onay ve rakamlar

Onay vermeyen ziyaretçiler tarayıcı tarafı ölçümde eksik görünür. Bu yüzden:
- GA4'teki kullanıcı ve satın alma sayısını, sipariş sistemindeki gerçek sayıyla karşılaştır; farkı "ölçüm hatası" sanmadan önce onay oranını hesaba kat.
- Çerez bandının kabul oranını ayrı izle (CMP'nin kendi raporu); bant tasarımı değiştiğinde GA4 trafiğindeki sıçramayı gerçek trafik artışı sanma.
- Dönüşüm oranını (satın alma ÷ oturum) hesaplarken pay ve paydanın ikisi de aynı onay kapsamından gelmeli; sipariş sisteminden gelen tüm siparişleri GA4'ün onaylı oturumlarına bölme.

## UTM parametre düzeni

### Standart parametreler

| Parametre | Amacı | Örnek |
|-----------|---------|---------|
| utm_source | Trafik kaynağı | google, instagram, bulten |
| utm_medium | Pazarlama ortamı | cpc, email, social, sms |
| utm_campaign | Kampanya adı | efsane-cuma-2026 |
| utm_content | Sürümleri ayırmak | hero-cta |
| utm_term | Ücretli arama anahtar kelimesi | kadin-canta |

GA4 ayrıca `utm_id` ve `utm_source_platform` parametrelerini destekler ([kampanya URL'leri](https://support.google.com/analytics/answer/10917952), İngilizce).

### Adlandırma kuralları
- **Her şey küçük harf.** GA4'te parametre değerleri büyük-küçük harfe duyarlıdır: `Instagram` ile `instagram` iki ayrı kaynak olur ve ayrım geriye dönük birleşmez (aynı belge).
- **Türkçe karakter yok.** Değerleri harf çevirisiyle yaz: `yilbasi-indirimi`, `kis-koleksiyonu`, `ogrenci-kampanyasi`. Türkçe karakterli değerler linkte yüzde kodlamasına döner (`y%C4%B1lba%C5%9F%C4%B1`), bazı link kısaltıcılar, e-posta ve SMS araçları bunları farklı işler ve aynı kampanya iki değere bölünür. Harf çevirisi tablosu `pazarlama:seo-denetimi` → `references/turkce-seo.md` ile aynıdır (ı/İ → i, ğ → g, ş → s, ç → c, ö → o, ü → u).
- **İ/ı tuzağı:** Değerleri bir tabloda veya betikte otomatik küçük harfe çeviriyorsan önce harf çevirisi yap, sonra küçült. "İNDİRİM" dil ayarı olmadan küçültülünce `i̇ndi̇ri̇m` (noktası ayrı bir karakter olan i) gibi gözle ayırt edilemeyen ama farklı bir değer çıkabilir; Türkçe dil ayarıyla küçültülen "INSTAGRAM" ise `ınstagram` olur. Doğru sıra: `İNDİRİM` → `INDIRIM` → `indirim`. Ayrıntı: `pazarlama:seo-denetimi` → `references/turkce-seo.md` (3. bölüm).
- **Kelimeler arasında tire.** Boşluk, alt çizgi veya `+` yok. Şirket genelinde tek ayraç seç; bu skill tire kullanır.
- **Her kaynak için tek yazım.** `instagram`; asla `ig` veya `instagram.com` da değil. İzin verilen değerleri ortak bir tabloda tut, linkleri oradan üret.
- **Kişisel veri yok.** UTM'e e-posta, ad, telefon veya kullanıcı kimliği koyma. Bunlar analitik raporlarına ve sunucu kayıtlarına düşer; Google'ın politikaları kişiyi tanımlayabilecek verinin Analytics'e gönderilmesini yasaklar ([kişisel veri gönderilmemesi](https://support.google.com/analytics/answer/6366371), İngilizce). SMS ve WhatsApp kampanyalarında kişiye özel kısa link kullanıyorsan da UTM'de telefon numarası olmamalı.
- **Belirgin ama kısa:** `cta1` değil `blog-footer-cta`.
- **Son linki test et.** Kısaltıcılar ve yönlendirmeler parametreleri düşürebilir veya ikileyebilir. Kampanya çıkmadan canlı linke tıkla ve açılan adresi kontrol et.

### Kanal gruplarına düşen değerler

GA4'ün varsayılan kanal grubu büyük-küçük harfe duyarsızdır ve düzenlenemez ([varsayılan kanal grubu](https://support.google.com/analytics/answer/9756891), İngilizce). Belgeye göre örnek eşleşmeler: `email` (veya `e-mail`) → Email; `sms` → SMS; `affiliate` → Affiliates; `social`, `social-media`, `sm` → Organic Social; `organic` → Organic Search; `referral` → Referral. Hiçbir kurala uymayan trafik "Unassigned" olur.

Türkiye'de sık kullanılan kanallar için öneri:

| Kanal | utm_source | utm_medium |
|---|---|---|
| E-posta bülteni | `bulten` veya araç adı | `email` |
| SMS kampanyası | sağlayıcı veya `sms` | `sms` |
| WhatsApp yayını veya mesajı | `whatsapp` | `whatsapp` (belgenin metninde karşılığı yok; kendi verinde hangi kanala düştüğüne bak, gerekirse özel kanal grubuna ekle) |
| Instagram profil linki | `instagram` | `social` |
| Pazaryeri mağazasından siteye link | `trendyol`, `hepsiburada` | `referral` |

### Ortak türüne göre UTM kalıpları

Ortak linkleri en sık bozulan linklerdir, çünkü her anlaşma o an adlandırılır. Kalıbı ortak türüne göre bir kez belirle: `utm_medium` anlaşmanın türünü, `utm_source` trafiği kimin gönderdiğini söyler.

| Ortak türü | utm_source | utm_medium | utm_campaign | utm_content |
|---|---|---|---|---|
| Bülten | `{ortak}` (ortağın tüm yayınları için tek değer) | `newsletter` | `{ortak}-{yayin}-{yyyy}-{aa}` | `{yerlesim}-{yyyy-aa-gg}` |
| İçerik üreticisi (YouTube, Instagram, TikTok) | `{platform}` | `creator` | `{uretici}` | `{paylasim-tarihi}` veya video kimliği |
| Podcast | `{podcast}` | `podcast` | `{podcast}-{yyyy}-{aa}` | `{yer}-{yyyy-aa-gg}` (bolum-oncesi, bolum-ortasi) |
| Satış ortaklığı (affiliate) | `{ortak}` | `affiliate` | `{ortak}-affiliate` | birden çok yerleşim varsa yerleşim |
| Topluluk | `{topluluk}` | `community` | `{topluluk}-{program}` | biliniyorsa kanal veya gönderi |

- **Ücretli içerik üreticisi anlaşmalarında ortam olarak `creator` kullan**; `social` (organik gönderilerinle karışır) veya `video` (ücretli video reklamlarla karışır) değil. Platform `utm_source`'a gider.
- **Her yerleşim için bir link.** Seni iki ayrı tarihte yayınlayan bir bülten iki link alır; her tarihin tıklamaları ayrı kalır. Aylık `utm_campaign` bunları toplar.
- **GA4'te özel kanal grubu ekle.** Varsayılan grup `newsletter`, `creator`, `podcast` ve `community` gibi ortamları Unassigned'a gönderir (bu ortak türlerinden varsayılan bir kanala yalnız `affiliate` ve `email` eşlenir). Her ortam için bir kural içeren bir kanal grubu oluştur ki ortak trafiği kendi kanalı olarak görünsün.
- Podcast ve video linkleri çoğu zaman tıklanamaz; UTM linkini bir indirim koduyla veya kısa bir özel adresle eşleştir. Ortak ölçümünün geri kalanı için `pazarlama:etkileyici-pazarlama`. Etkileyici iş birliklerinde reklam olduğunun belirtilmesi ayrı bir konudur: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (hukuki tavsiye değildir).

*Ortak türüne göre kalıp, Wispr Flow'un link-creator skill'inden (MIT) uyarlanmıştır; skills.marketing kütüphanesinde yayımlanmıştır.*

### Yapay zekâ asistanlarından gelen trafik

ChatGPT, Claude, Perplexity, Gemini veya Copilot'un cevaplarına koyduğu linkleri etiketleyemezsin. Bu ziyaretlerin bir kısmı yönlendiren adresle (`chatgpt.com`, `perplexity.ai`) veya asistanın eklediği bir `utm_source` ile gelir; çoğu doğrudan (direct) görünür ya da sonradan marka aramasıyla gelir.

- GA4'ün varsayılan kanal grubunda artık bir "AI Assistant" kanalı var: ortam `ai-assistant` ise veya yönlendiren adres Google'ın yapay zekâ asistanları listesindeyse trafik bu kanala düşer ([varsayılan kanal grubu](https://support.google.com/analytics/answer/9756891), İngilizce). Özel kanal grubu kullanıyorsan aynı mantığı oraya da ekle ve listede olmayan yeni asistanları izle.
- Bu kanalı alt sınır say. Doğrudan veya marka araması olarak görünen asistan kaynaklı ziyaretler etkinin büyük kısmı olabilir ve yönlendiren adres taşımazlar.
- Etkinin tamamını (görünürlük, gecikmeli ziyaretler, daha uzun atıf pencereleri) ölçmek için `pazarlama:yapay-zeka-seo`. Diğer kaynaklarla uzlaştırmak için `pazarlama:atif-modeli`.

## Hata ayıklama ve doğrulama

### Test araçları

| Araç | Ne için |
|------|---------|
| GA4 DebugView | Olayları gerçek zamanlı izleme |
| GTM Önizleme modu (Tag Assistant) | Yayımlamadan önce tetikleyicileri test etme |
| Tarayıcı geliştirici araçları | Ağ isteklerinde `collect` çağrıları, dataLayer içeriği |

### Doğrulama kontrol listesi

- [ ] Olaylar doğru tetikleyicide çalışıyor
- [ ] Özellik değerleri doğru doluyor (`currency: "TRY"`, tutar sayı)
- [ ] Yinelenen olay yok (altyapının hazır entegrasyonu + elle eklenen kod birlikte çalışmıyor)
- [ ] Tarayıcılarda ve mobilde çalışıyor; uygulama içi tarayıcıda (Instagram, TikTok) da dene
- [ ] Önemli etkinlikler doğru kaydediliyor
- [ ] Kişisel veri sızmıyor (URL'de e-posta, sipariş sorgulama sayfasında telefon, arama kutusunda T.C. kimlik numarası)
- [ ] "Reddet" seçildiğinde GA4 ve reklam etiketleri tam ölçüm yapmıyor; "Kabul et" sonrasında yapıyor
- [ ] Kartla ödemede 3D Secure dönüşü yeni oturum açmıyor ve ödeme sayfası veya banka alan adı kaynak olarak görünmüyor

### Sık sorunlar

| Sorun | Kontrol et |
|-------|-------|
| Olaylar çalışmıyor | Tetikleyici ayarı, GTM yüklenmiş mi, onay durumu |
| Yanlış değerler | Değişken yolu, dataLayer yapısı, TL fiyatın metinden okunması |
| Yinelenen olaylar | Birden fazla kapsayıcı, iki kez çalışan tetikleyici, altyapı entegrasyonu + elle kod |
| Satın almalar ödeme altyapısından geliyor görünüyor | GA4'te istenmeyen yönlendirmeler listesi (bkz. [ga4-kurulumu.md](references/ga4-kurulumu.md)) |
| Onay sonrası ilk sayfa görüntülemesi eksik | Varsayılan onay sırası, `update` komutunun zamanı |

## Ölçüm araçları ve Yandex Metrica

Ziyaretçilerinin bir kısmı Yandex'ten geliyorsa veya oturum kaydını (session replay) analitikle aynı araçta istiyorsan Yandex Metrica bir seçenektir. Resmi belgesine göre e-ticaret verisini `window.dataLayer` dizisinden okur, etikette E-commerce ayarının açılmasını ister, para birimini üç harfli ISO 4217 koduyla (`TRY`) bekler ve GA4 e-ticaret biçimindeki veriyi de ek ayar olmadan toplar ([Yandex Metrica e-ticaret verisi](https://yandex.com/support/metrica/ecommerce/data.html), İngilizce). Yani GA4 için kurduğun dataLayer çoğu durumda Metrica'ya da yeter; yine de kendi sitende doğrula.

Metrica da yurt dışında çalışan bir araçtır ve çerez yerleştirir; GA4 ile aynı onay kurallarına tabi tut. Oturum kaydı form alanlarına girilenleri de kaydeder; Metrica gizli olabilecek alanları kendisi yıldızlasa da "tüm alanları kaydet" seçeneğini kapat ve kart, telefon, adres gibi alanları `ym-disable-keys` veya `ym-hide-content` sınıflarıyla gizle ([oturum kaydı ayarları](https://yandex.com/support/metrica/webvisor/settings.html), İngilizce).

## Çıktı biçimi

### Ölçüm planı belgesi

```markdown
# [Site/Ürün] Ölçüm Planı

## Genel bakış
- Araçlar: GA4, GTM, [CMP aracı]
- Onay modu: temel / gelişmiş (karar ve gerekçe)
- Para birimi: TRY
- Son güncelleme: [Tarih]

## Olaylar

| Olay adı | Açıklama | Özellikler | Tetikleyici |
|------------|-------------|------------|---------|
| signup_completed | Kullanıcı kaydı tamamladı | method, plan | Başarı sayfası |
| purchase | Ödeme onaylandı | transaction_id, value, currency, payment_type, installment_count | Ödeme altyapısının bildirimi |

## Özel boyutlar

| Ad | Kapsam | Parametre |
|------|-------|-----------|
| user_type | Kullanıcı | user_type |
| installment_count | Olay | installment_count |

## Önemli etkinlikler (key events)

| Dönüşüm | Olay | Sayım |
|------------|-------|----------|
| Kayıt | signup_completed | Oturum başına bir kez |
| Satın alma | purchase | Her olay |
```

## Bu işe özel sorular

1. Hangi araçları kullanıyorsun (GA4, Mixpanel, PostHog, Yandex Metrica vb.)?
2. Hangi temel eylemleri ölçmek istiyorsun?
3. Bu veri hangi kararlara yön verecek?
4. Kurulumu kim yapacak: yazılım ekibi mi, pazarlama mı, altyapının paneli mi?
5. Çerez onay bandın var mı, hangi araçla? Reddedenlerde etiketler gerçekten duruyor mu?
6. Hangi ödeme yöntemleri var (kart ve taksit, havale/EFT, kapıda ödeme, uygulama içi satın alma)?
7. Bugün neler ölçülüyor?

## Araç entegrasyonları

Uygulama için orijinal paketin araç listesi: [tools registry](https://github.com/coreyhaines31/marketingskills/blob/main/tools/REGISTRY.md) (İngilizce). Türkiye'de kullanılan analitik ve reklam servisleri: `tools/TURKIYE.md` → "Analitik ve reklam".

| Araç | Uygun olduğu durum | MCP | Rehber |
|------|----------|:---:|-------|
| **GA4** | Site analitiği, Google ekosistemi | ✓ | [ga4.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/ga4.md) (İngilizce) |
| **Mixpanel** | Ürün analitiği, olay takibi | ✓ | [mixpanel.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/mixpanel.md) (İngilizce) |
| **Amplitude** | Ürün analitiği, kohort analizi | ✓ | [amplitude.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/amplitude.md) (İngilizce) |
| **PostHog** | Açık kaynak analitik, oturum kaydı | ✓ | [posthog.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/posthog.md) (İngilizce) |
| **Segment** | Müşteri veri platformu, veri yönlendirme | - | [segment.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/segment.md) (İngilizce) |
| **Yandex Metrica** | Site analitiği, Yandex trafiği, oturum kaydı | - | [Yandex Metrica yardım](https://yandex.com/support/metrica/) (İngilizce) |

GA4, Search Console ve reklam platformu rakamlarını tek yerde görmek için seçenekler: tablolara ve BI araçlarına veri hatları ([Supermetrics](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/supermetrics.md), [Coupler](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/coupler.md), İngilizce), Looker Studio gibi bir pano aracı ve bir ajanın bağlı hesapları MCP üzerinden okuduğu [Magister](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/magister.md) (İngilizce). Magister orijinal paketin geliştiricisi tarafından yapılmıştır; adını verirsen bunu belirt.

Kendi sunucunda barındırdığın (self-hosted) bir aracı seçmek yurt dışı aktarım sorusunu azaltabilir ama onay kurallarını değiştirmez.

## İlgili skill'ler

- **`pazarlama:ab-testi`**: Deney ölçümü
- **`pazarlama:donusum-takibi`**: Dönüşümlerin (formlar, randevular, satın almalar ve GA4 önemli etkinlikleri dâhil) reklam platformlarına ve GA4'e aktarılması ve ulaştığının doğrulanması; ödeme altyapısı bildirimiyle satın alma sayımı
- **`pazarlama:atif-modeli`**: Atıf modelleri, çok temaslı atıf, MMM ve artımsallık; ölçüm çalıştıktan sonra araçlar arasındaki çelişen rakamları uzlaştırma
- **`pazarlama:seo-denetimi`**: Organik trafik analizi; Türkçe karakter ve İ/ı kuralları
- **`pazarlama:site-mimarisi`**: URL yapısı ve sayfa grupları (içerik gruplarını ölçüm planıyla eşlemek için)
- **`pazarlama:donusum-optimizasyonu`**: Bu veriyi kullanan dönüşüm optimizasyonu; ödeme sayfası adımlarının ölçümü
- **`pazarlama:abone-kaybi`**: İptal akışı ve başarısız ödeme olayları
- **`pazarlama:uygulama-magazasi`**: Mağaza sayfası ve indirme ölçümü
- **`pazarlama:acilir-pencereler`**: Çerez bandı ile pop-up'ın çakışması
- **`pazarlama:pazarlama-mevzuati`**: KVKK, çerez onayı ve yurt dışı aktarım (`references/kvkk.md`)
- **`pazarlama:gelir-operasyonlari`**: Satış hattı metrikleri, CRM takibi ve gelir atfı
- **`pazarlama:urun-pazarlama`**: Bağlam dosyası (satış kanalları, ödeme yöntemleri, yasal hazırlık)

## Uyarlama notları

Evrensel bölümler (ilk değerlendirme, temel ilkeler, ölçüm planı, adlandırma, temel olaylar, özellikler, GA4 ve GTM özeti, UTM düzeni, ortak kalıpları, yapay zekâ trafiği, hata ayıklama, çıktı biçimi, sorular, araçlar) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu; "Privacy and Compliance" bölümü (AB/İngiltere/Kanada çerez onayı, IP anonimleştirme) KVKK özeti + `pazarlama:pazarlama-mevzuati` bağlantısı ve Google'ın resmi belgelerine dayanan Consent Mode v2 anlatımıyla değiştirildi (GA4 IP adresini kaydetmediği için IP anonimleştirme maddesi çıkarıldı); Türk e-ticaret olayları (ödeme yöntemi, taksit, kapıda ödeme, havale/EFT, kargo seçimi, `TRY`), UTM'de Türkçe karakter ve İ/ı kuralı (`seo-denetimi` ile uyumlu), Türkiye kanal tablosu (SMS, WhatsApp, pazaryeri), onayın rakamlara etkisi ve Yandex Metrica notu (resmi belgeyle) eklendi; yapay zekâ trafiği bölümü GA4'ün yeni "AI Assistant" varsayılan kanalıyla güncellendi; referanslar Türkçe adlarla uyarlandı (`event-library` → `olay-kutuphanesi`, `ga4-implementation` → `ga4-kurulumu`, `gtm-implementation` → `gtm-kurulumu`); araç belgesi bağlantıları "(İngilizce)" işaretiyle korundu; `evals/` taşınmadı.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — analytics v2.2.7 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
