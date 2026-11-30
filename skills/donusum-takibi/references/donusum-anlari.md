# Dönüşüm anları: her araç başarıyı nasıl bildirir

Dönüşüm anını belirlemek veya teşhis etmek için bunu yükle. 1. bölüm lead (müşteri adayı) toplama sorunudur: başarı bir tarayıcı sinyalinden çıkarılmak zorundadır ve her araç bunu farklı bildirir. Bu bölümde (A) form işleyişi, (B) statik sayfa kaynağı, (C) başsız tarayıcı (headless browser) ve (D) kod tabanı üzerinden çalışırken aranabilecek birebir metinler var. 2. bölüm bu skill'in test edilmiş algılayıcı (detector) taşıdığı anları, 3. bölüm uzun kuyruğu anlatır. 4. bölüm e-ticarettir; orada sorun büyük ölçüde yoktur, ama Türkiye'de ödeme altyapısının bildirimi ve 3D Secure dönüşü ayrı dikkat ister.

**Düzeltme dosyaları.** Burada bir bulgu eksik veya yanlış bir algılama kancasını (hook) gösteriyorsa, düzeltme çoğu zaman bu skill'de zaten vardır. 22 form ve randevu aracı ile 4 evrensel kalıp için (toplam 26) test edilmiş dinleyiciler `../assets/snippets/` (yapıştırılacak JS) ve `../assets/gtm-recipes/detect/` (içe aktarılabilir GTM kapsayıcıları) klasörlerindedir. İkisi de `../assets/gtm-recipes/event-map.json` dosyasındaki standart dataLayer olay adlarını gönderir (ör. `gravity_form_submitted`, `typeform_form_submitted`, `calendly_event_scheduled`). Teşhisi bu adlarla birebir yap, düzeltmeyi bu dosyaları kurarak yap.

## 1. Lead toplama

### A. Form gönderiminin işleyişi

#### A.1 Dört temel kalıp

| Kalıp | Ne olur | Takip neden bozulur | Doğru kanca |
|---|---|---|---|
| Klasik POST + yönlendirme | Sunucu 302 ile /tesekkurler sayfasına yollar | Teşekkür sayfasında etiket varsa çalışır. Riskler: teşekkür sayfasına doğrudan girilebilmesi (sahte dönüşüm), orada etiket olmaması, yönlendirmede parametrelerin düşmesi | Teşekkür sayfası adresinde sayfa görüntüleme tetikleyicisi |
| AJAX/fetch + sayfa içi başarı mesajı | JS gönderimi yakalar, adres hiç değişmez | Sayfa görüntüleme olmaz; hedef sayfaya dayalı takip sessizce SIFIR sayar. 1 numaralı hata | Başarı geri çağrısında (callback) dataLayer push; başarı mesajında Öğe Görünürlüğü (Element Visibility); platformun kendi olayları |
| Üçüncü taraf iframe yerleşimi | Form, sağlayıcının alan adında bir iframe içinde | Üst sayfadaki GTM iframe'in içini göremez; iframe üst sayfanın çerezlerini okuyamaz; içerideki takip sağlayıcının alan adına yazılır | Sağlayıcı olayları için postMessage dinleyicisi; sağlayıcıdan kendi alan adındaki teşekkür sayfasına yönlendirme; sağlayıcı webhook'u → sunucu tarafı |
| Harici işlemciye yönlendirme | Barındırılan ödeme sayfası (iyzico, PayTR ödeme formu; yurt dışında Stripe Checkout), tam sayfa Calendly, formspree.io, formsubmit.co, Netlify Forms | Dönüşüm senin kontrol etmediğin bir alan adında tamamlanır | İşlemcinin başarı sonrası kendi alan adındaki /tesekkurler sayfasına yönlendirmesi; yoksa webhook veya bildirim → sunucu tarafı API'ler |

İşi zorlaştıran durumlar: çok adımlı formlar (yalnız son adım dönüşümdür; adım olayları gönderim sanılır; atıf betikleri yalnız 1. adımda çalışır); açılır pencere (pop-up) veya modal formlar (sayfa yüklenirken DOM'da yoktur; olay yetkilendirmesi (delegation) veya "DOM değişikliklerini izle" seçili Öğe Görünürlüğü gerekir); adres değişmeden tam sayfa yenilenen onaylar (varsayılan WPForms/Gravity AJAX'sız gönderimi; tek kanca onay div'idir).

#### A.2 Araç araç katalog (birebir metinler)

**Typeform**: iframe. Yerleşim: `embed.typeform.com/next/embed.js`; nitelikler `data-tf-live=`, `data-tf-widget=`; iframe kaynağı `form.typeform.com/to/<id>`. Üst sayfa `https://form.typeform.com` kaynağından `event.data.type === "form-submit"` olan mesaj olayları alır (ayrıca "form-started", "form-screen-changed"); yükte `formId` vardır. Embed SDK: {formId, responseId} ile `onSubmit` geri çağrısı. Alternatif: Ending ekranından kendi alan adındaki teşekkür sayfasına yönlendirme.

**Calendly**: iframe. Betik `assets.calendly.com/assets/external/widget.js`; `<div class="calendly-inline-widget" data-url=...>`. Üst sayfaya `e.data.event` değeri `"calendly."` ile başlayan mesajlar gelir: profile_page_viewed, event_type_viewed, date_and_time_selected, **event_scheduled** (dönüşüm budur). Yükte yalnız event.uri + invitee.uri vardır, e-posta YOKTUR (gelişmiş dönüşümler için invitee API'si veya ön doldurma yakalaması gerekir). Dikkat: date_and_time_selected randevu alındı demek değildir.

**Cal.com**: iframe. Cal.com'un yerleşim kodu (sayfa içi, açılır pencere, kayan düğme) `https://app.cal.com` üzerinden, düz iframe olarak yapıştırılmış bir randevu sayfası `https://cal.com` üzerinden yüklenir. Yeni randevu, çerçevenin kendi kaynağından üst sayfaya `{originator: 'CAL', type: 'bookingSuccessfulV2', data: {uid, eventTypeId, status, ...}}` gönderir. `cal-com.js` her randevu için bir kez `bookingSuccessfulV2` üzerinde tetiklenir; yalnız sayfadaki bir Cal.com iframe'inden gelen mesajı kabul eder ve her çerçeveye yalnız adresinin başladığı kaynak için güvenir, böylece iki kurulum da çalışır. Yeniden planlamalar sayılmaz; katılımcının adını ve e-postasını taşıyan eski `bookingSuccessful` olayı hiç kullanılmaz. Sahibin onaylaması gereken randevular hemen `booking_status` `PENDING` ile tetiklenir; yalnız onaylıları saymak için `ACCEPTED` koşulu ekle. Kendi sunucusunda barındırılan Cal.com kapsanmaz. Orijinal pakete göre 15 Ekim 2026'da dört kurulumda da (sayfa içi, açılır pencere, kayan düğme, düz iframe) gerçek randevularla canlı denenmiştir.

**Acuity Scheduling**: iframe; Acuity sayfaya hiçbir şey söylemez (yerleşim betiği yalnız boyut mesajları gönderir). Custom Conversion Tracking alanı (Integrations, sonra Custom Conversion Tracking) her randevudan sonra HTML'i `conversion-tracking-sandbox.acuityinnovation.com` üzerindeki, sayfanın iki kat altındaki bir korumalı alan (sandbox) çerçevesinde `%id%`, `%type%`, `%appointmentType%` ve `%price%` doldurulmuş olarak çalıştırır. Bu, aşağıdaki 3. kurulum biçiminin (kodun yarısı sağlayıcının aracına girer) hazır örneğidir. `acuity-scheduling-field.html` o alana girer ve bu dört değeri sitenin kendi adresine gönderir (o adresi `SITES` içine yaz, yoksa hiçbir şey sayılmaz); sitedeki `acuity-scheduling.js` yalnız sayfa içindeki HTTPS `acuityinnovation.com` çerçevelerini, her randevu kimliği için bir kez kabul eder. Acuity alanda yaklaşık 2 KB tutar, kod yaklaşık 1 KB'tır. Yeniden planlamalar sayılmaz. Paket ve hediye çeki satın alımları da tetiklenir; `acuity_type` eşittir `appointment` filtresi ekle. `%email%` okuyup `"*"` hedefine gönderen yaygın kodlar, ziyaretçinin e-postasını üst pencerede hangi site açıksa ona yollar. Bu kod adı, e-postayı ve telefonu hiç okumaz. Orijinal pakete göre 15 Ekim 2026'da reCAPTCHA nedeniyle elle yapılmış iki gerçek randevuyla canlı denenmiş, reddedilen bir e-posta hiçbir şey saydırmamıştır.

**HubSpot Forms**: İKİ türü var, İKİSİNE de bak:
- Eski v2: `js.hsforms.net/forms/embed/v2.js` + `hbspt.forms.create({portalId, formId})`; çoğunlukla sayfa İÇİNDE çizilir. Pencere mesaj olayları: `event.data.type === 'hsFormCallback'`, `event.data.eventName` ∈ onFormReady | onFormSubmit | **onFormSubmitted** (bunu kullan, başarı sonrası) | onFormFailedValidation; `event.data.id` = form GUID.
- Yeni v4: `js.hsforms.net/forms/embed/<portalId>.js` + `<div class="hs-form-frame" data-form-id=...>`; IFRAME içinde çizilir. Pencerede gerçek DOM olayları: `hs-form-event:on-ready`, **`hs-form-event:on-submission:success`**, `:failed`, `:on-interaction:navigate`; `event.detail.formId`; yardımcı `window.HubSpotFormsV4` (getConversionId() içerir).
- Not: `js.hs-scripts.com/<portalId>.js` HubSpot'un genel izleme betiğidir; varlığı reklam dönüşüm takibi olduğu anlamına gelmez.
- `hubspot-forms.js` ikisini de kapsar ve yalnız `form_id` ile `hubspot_form_submitted` gönderir, lead'in bilgilerini asla göndermez. Güncel editörle yapılmış ve güncel yerleşim kodlu formda `hs-form-event:on-submission:success` olayını yalnız `HubSpotFormsV4.getFormFromEvent` formu ve örneği doğruladığında, her dönüşüm kimliği için bir kez sayar. Eski editörle yapılmış ve v2.js yerleşimli formda yalnız sayfanın kendi penceresinden gelen `onFormSubmitted` mesajını sayar; ardından başarısız olan gönderimlerde de tetiklenen `onFormSubmit` olayını asla saymaz. Farklı kaynaklı (cross-origin) iframe içindeki eski formlar sayılmaz, çünkü mesajları bir forma bağlanamaz. Eski `hbspt.forms.create()` koduyla yerleştirilmiş güncel editör formu daha önceki bir denemede aynı başarı olayını göndermiş ama 15 Ekim kontrollerine girmemiştir; çok adımlı formlar, bir sayfada birden çok form, gönderim sonrası yönlendirme ve açılır pencere formları test edilmemiştir. HubSpot'un bot filtresinin Spam'e ayırdığı gönderimler de sayılır, çünkü HubSpot onlar için de başarı olayı gönderir. Orijinal pakete göre 15 Ekim 2026'da güncel ve eski editör formlarında, 16 Ekim'de de bir yeniden deneme düzeltmesinden sonra canlı denenmiş; HubSpot'un Submissions listesi olaylarla bire bir tutmuştur.

**Jotform**: iframe (`form.jotform.com/<id>` veya betik `form.jotform.com/jsform/<id>`). Başarılı gönderimden sonra Jotform'un iframe ve betik yerleşimleri üst sayfaya `{action: 'submission-completed', formID}` mesajı gönderir (orijinal pakete göre Ekim 2026'da ikisinde de canlı denendi; Jotform desteği bunu anlatır ama resmî olarak belgelemez); `jotform.js` bunu dinler. Tam kaynak kodu yerleşimi hiçbir mesaj göndermez. Thank You → yönlendirme ayarı iframe'den çıkar, ÜST pencereyi senin adresine götürür ve alan değerleriyle benzersiz {id} parametresini ekleyebilir; en sağlam yöntem yönlendirmedir. Jotform oluşturucusunun içine yapıştırılan etiketler jotform.com alan adında çalışır (yanlış bağlam).

**Contact Form 7 (WordPress)**: her zaman AJAX. document üzerinde kabarcıklanan (bubbling) DOM olayları (düz addEventListener çalışır): **`wpcf7mailsent`** (başarı, bunu kullan), wpcf7submit, wpcf7invalid, wpcf7spam, wpcf7mailfailed. `event.detail` içinde contactFormId ve inputs (ad/değer dizisi; gelişmiş dönüşümler için kullanılabilir) vardır.

**Gravity Forms (WordPress)**: Onay türleri: Text (varsayılan), Page, Redirect. AJAX yerleşimle: document üzerinde jQuery olayı **`gform_confirmation_loaded`** (formId argümanıyla); jQuery ile tetiklenir, addEventListener ile YAKALANAMAZ. Çok sayfalı: gform_page_loaded. AJAX'sız + Text onayı: aynı adrese tam yenileme; olay yok, yeni sayfa görüntüleme yok; tek kanca Öğe Görünürlüğü ile `.gform_confirmation_message` / `#gform_confirmation_wrapper_<id>`. Redirect onayı → klasik kalıp.

**WPForms (WordPress)**: varsayılan AJAX'sız POST + yenileme, aynı adreste onay `.wpforms-confirmation-container-full`; isteğe bağlı AJAX jQuery **`wpformsAjaxSubmitSuccess`** olayını tetikler. Onay türleri: Message / Show Page / Go to URL.

**Elementor Pro Forms (WordPress)**: AJAX; document üzerinde jQuery ile tetiklenen **`submit_success`**: `jQuery(document).on('submit_success', fn)`. Düz addEventListener bunu YAKALAMAZ (denetimlerde sık bulgu). Formu evt.target.id tanımlar. Açılır pencere formları açılınca eklenir; document düzeyindeki yetkilendirme yine yakalar. İsteğe bağlı Redirect eylemi → klasik kalıp.

**Webflow**: yerel formlar `.w-form` içinde `<form data-name=...>`; AJAX gönderim; başarıda form gizlenir, kardeş **`div.w-form-done`** görünür; hata `.w-form-fail`. Varsayılan olarak dataLayer olayı da adres değişikliği de YOK. Kancalar: .w-form-done üzerinde Öğe Görünürlüğü, özel dinleyici veya yönlendirme ayarı.

**Framer**: React formları, sayfa içi başarı değişimi, sayfa geçişi yok, hazır GTM olayı yok. Özel dinleyici, öğe gözlemi veya yönlendirmeyle takip et. Framer UTM/GCLID değerlerini form alanlarına kendisi yazabilir (yerleşik özellik).

**Squarespace**: varsayılan AJAX + sayfa içi mesaj. 7.1 Form bloğu sayfanın içinde çizilir (iframe yok) ve `/api/form/SaveFormSubmission` ile kaydeder; kararı Squarespace sunucusu verir (204 kaydedildi, 400 alan hatası, 401 başarısız reCAPTCHA), bu yüzden gönder tıklaması tek başına asla dönüşüm değildir. `squarespace-forms.js` yalnız Squarespace kaydı onayladıktan sonra, sayfa görüntüleme başına form başına bir kez tetiklenir; yönlendirmeli formlarda da çalışır. Lightbox formlarını, 7.0 formlarını, mağaza ve üyelik formlarını kapsamaz. Orijinal pakete göre 15 Ekim 2026'da sayfa içi, yönlendirmeli ve ortak sayfa formlarında Chromium, WebKit ve Firefox'ta canlı denenmiştir. Diğer seçenekler: yönlendirme adresi veya yalnız başarılı gönderimden sonra kod ekleyip çalıştıran "Post-Submit HTML" alanı (fiilen bir dönüşüm kancası; Squarespace JavaScript ve kod eklemeyi Core ve üstü planlara açar, form belgeleri bu alan için ayrı bir sınır yazmaz).

**Wix**: AJAX + sayfa içi başarı; takip Wix'in kendi panel entegrasyonlarıyla (form gönderim dönüşümünü kendisi tetikler) veya Velo `wixWindow.trackEvent` ile. Wix'in yapısında ham GTM DOM dinleyicileri güvenilmezdir. "Wix + elle yapıştırılmış piksel" = gönderim olayı olmaması riski yüksek.

**WhatsApp düğmesi (Türkiye'de sık)**: `wa.me/` veya `api.whatsapp.com/send` linkine tıklama. Bu skill'de hazır bir algılayıcı yok; GTM'de bu adreslere giden linklerde "Yalnız Bağlantılar" (Just Links) tıklama tetikleyicisi kur ve `pazarlama:analitik` ile aynı olay adını kullan (`whatsapp_clicked`). `phone-click` gibi bu da niyeti sayar, başlamış bir sohbeti değil; reklam platformunda Birincil (Primary) dönüşüm yapmadan önce bunu kullanıcıya söyle.

### B. Statik algılama imzaları (çekilen HTML ve satır içi JS'te ara)

| Teknoloji | Aranacak metin | Notlar |
|---|---|---|
| gtag.js | `googletagmanager.com/gtag/js?id=` ; `gtag('config'` ; `window.dataLayer` | `G-` yalnız GA4, `AW-` Google Ads. Çerezler: _ga, _gcl_au, _gcl_aw |
| Google Ads dönüşümü | `AW-` ; `gtag('event', 'conversion'` ; `'send_to': 'AW-` | Hiçbir yerde send_to olayı olmayan AW- config = yalnız yeniden pazarlama; dönüşüm yalnız GTM'de olabilir |
| GTM | `GTM-` ; `googletagmanager.com/gtm.js?id=` ; noscript `ns.html?id=` | GTM'nin olması dönüşüm etiketinin olduğu anlamına gelmez (bkz. B.2) |
| Meta Pixel | `connect.facebook.net/en_US/fbevents.js` ; `fbq('init'` ; `fbq('track'` ; `facebook.com/tr?id=` | Yalnız Lead/özel olaylar dönüşümdür; çıplak PageView değildir. Çerezler _fbp, _fbc |
| TikTok | `analytics.tiktok.com/i18n/pixel/events.js` ; `ttq.load(` ; `ttq.track(` | Çerez _ttp |
| LinkedIn | `_linkedin_partner_id` ; `snap.licdn.com/li.lms-analytics/insight.min.js` ; `px.ads.linkedin.com/collect?pid=` | Çerez li_fat_id |
| Microsoft UET | `bat.bing.com/bat.js` ; `window.uetq` ; `UET({ti:` | Çerezler _uetsid, _uetvid |
| Yandex Metrica | `mc.yandex.ru/metrika/tag.js` ; `ym(` | Türkiye'de bazı sitelerde bulunur; reklam dönüşüm etiketi değildir |
| Cookiebot | `consent.cookiebot.com/uc.js` ; `data-cbid=` | CMP'ler (onay yönetim platformları) etiketleri onaydan önce engelleyebilir |
| OneTrust | `cdn.cookielaw.org` ; `otSDKStub.js` ; `OptanonWrapper` | Çerez OptanonConsent |
| CookieYes | `cdn-cookieyes.com/client_data/` | |
| Diğer CMP'ler | `app.usercentrics.eu` ; `cmp.osano.com` ; `app.termly.io/embed` ; `complianz` ; `klaro` | Türk sitelerinde altyapının kendi çerez bandı veya yerli bir CMP de olabilir; adını sayfa kaynağından oku |
| Consent Mode | `gtag('consent', 'default'` ; `'ad_storage'` | Reddedildi varsayılanı + CMP bağlantısı yok = sessiz kayıp |
| sGTM / Stape | `gtm.js`/`/gtag/js` dosyasının Google DIŞI bir alan adından yüklenmesi (load., sgtm., ss., data., track., metrics. gibi alt alan adları); `server_container_url` ; `transport_url` ; özel yükleyici = rastgele yollu, kendi alan adında bir betik | Çalışma anında FPID çerezi güçlü bir sGTM işaretidir; GA istekleri `<altalanadi>/g/collect` adresine gider |
| Form yerleşimleri | `embed.typeform.com` ; `form.typeform.com/to/` ; `assets.calendly.com` ; `calendly-inline-widget` ; `js.hsforms.net/forms/embed/` ; `hbspt.forms.create` ; `hs-form-frame` ; `form.jotform.com` | Yerleşim var + yalnız sayfa görüntüleme etiketleri = büyük olasılıkla bozuk |
| WordPress form eklentileri | `wp-content/plugins/contact-form-7/` ; `wpcf7` ; `gform_wrapper` ; `wpforms-` ; `elementor-form` | §A'daki hangi olayı bekleyeceğini söyler |
| Diğer analitik | `cdn.segment.com` ; `plausible.io/js` ; `posthog` ; `static.hotjar.com` ; `clarity.ms/tag` | Bağlam |
| Atıf yakalama | formlarda `utm_source`/`gclid` adlı gizli alanlar; üçüncü taraf atıf yakalama betikleri | Atıf yakalama girişimi |

#### B.1 Statik çekimin SÖYLEYEMEDİKLERİ
1. Olayların gönderimde gerçekten tetiklenip tetiklenmediği (bağlantı, yarış durumları, JS hataları)
2. Çerez bandının onay vermeyenlerde etiketleri engelleyip engellemediği
3. GTM'nin içinde ne olduğu (kapsayıcıyı çekene kadar; B.2)
4. Sayfa başına sunucu tarafında eklenen etiketler (/tesekkurler türevlerini de çek)
5. Sunucu tarafı dönüşümler (CAPI, çevrimdışı yüklemeler, ödeme bildiriminden giden gönderimler): görünmezdir; sGTM işaretlerine bak veya kod tabanını iste

#### B.2 GTM kapsayıcısını hesap erişimi OLMADAN okumak
Kapsayıcı herkese açık bir JS dosyasıdır: `https://www.googletagmanager.com/gtm.js?id=GTM-XXXXXXX` adresini çek. İçinde tüm yapılandırma olan `{"resource":{"macros":[...], "tags":[...], "predicates":[...], "rules":[...]}}` vardır. Aranacaklar:
- `"function":"__awct"` → Google Ads dönüşüm etiketi VAR; yakınındaki `vtp_conversionId`/`vtp_conversionLabel` = tam AW kimliği ve etiketi (label)
- `__gaawe` GA4 olay etiketi; `__gaawc`/`__googtag` yapılandırma; `__sp` Ads yeniden pazarlama; `__flc` Floodlight; `__html` Özel HTML (piksel/CAPI yapıştırıcısı); `__cvt_` özel şablonlar (Facebook/TikTok/Stape)
- Tetikleyiciler: `__fsl` form gönderim dinleyicisi; `__cl`/`__lcl` tıklamalar; `__evl` öğe görünürlüğü; `__hl` geçmiş değişikliği (SPA)
- Koşullar (predicates): `"arg1":"gtm.formSubmit"`, `"arg1":"typeform_submit"` gibi özel olay adları; dönüşüm etiketinin tam olarak hangi dataLayer olayını beklediğini söyler. Sonra sayfanın bu olayı gerçekten gönderdiğini doğrula.
- **GTM yapılandırma hatalarını YOKLUK olarak gösterir; yayımlanmış bir kapsayıcıyı okurken anlaşılması gereken en önemli şey budur.** Hatalı yapılandırılmış bir etiket bozuk etiket olarak yayımlanmaz; hiç yayımlanmaz. Kapsayıcının geri kalanı normal derlenirken bir etiketin `gtm.js` içinden kaybolmasının doğrulanmış nedenleri:
  - etiket **duraklatılmış** (paused)
  - **zorunlu bir alan boş** (dönüşüm etiketi (label) boş bir Ads etiketi)
  - **bir alanda geçersiz değer var** (dönüşüm kimliği yalnız rakamlar yerine `AW-123123123` olarak yapıştırılmış)
  - etikete **tetikleyici bağlanmamış**

  Tersini kurmaya çalışıp başaramayarak da doğrulandı: GTM para birimi alanı boş bir dönüşüm etiketini ve ölçüm kimliği boş bir GA4 olay etiketini yayımlamaz. Bunlar yayımlanmış bir kapsayıcıda asla bulamayacağın hatalardır, çünkü kapsayıcı onları içeremez. Kullanıcı bunlardan birini gerektiren bir belirti anlatıyorsa, etiket ya yayımlanmamış, ya duraklatılmış ya da hiç kaydedilmemiştir.

  Yani `__awct` yoksa **canlı bir dönüşüm etiketi yoktur**. Bu, hiç etiket olmadığı anlamına gelmez ve etiketi kurmuş birine "etiketin yok" demeyi asla haklı çıkarmaz. Bu nedenlerin her biri dışarıdan görünmez; onları yalnız API ayırt eder (bkz. `denetim-rehberi.md` içindeki kapsayıcı erişimi notu). "Etiket orada, şu an bakıyorum" diye ısrar eden kullanıcının çoğu zaman doğru söylemesinin nedeni de budur.

- **Duraklatılmış etiketler burada görünmez ve `__paused` bir tuzaktır.** GTM duraklatılmış etiketi işaretlemek yerine yayımlanan kapsayıcıdan tamamen çıkarır. Diğer her şeyi aynı iki kapsayıcıda doğrulandı: canlı olanda `__awct`, dönüşüm kimliği ve etiketi var; duraklatılmışta üçü de yok.
  **`__paused:1` değerini kanıt sayma.** Bu değer GTM'nin iç etiket türü listesinin parçası olarak `__tl`, `__tg` ve `__ytl` ile birlikte her kapsayıcıda bulunur. GTM'de bir etiket türünün var olduğunu söyler, bu kapsayıcıda duraklatılmış bir etiket olduğunu değil. Test edilen bir ajan doğru cevaba tam olarak bunu yanlış okuyarak ulaştı; bu teşhis değil şanstır ve bir sonraki kapsayıcıda kendinden emin bir yanlış cevap üretir.
  Kullanıcı bir etiket olduğuna inanıyor ve sen bulamıyorsan, **canlı** etiket olmadığını söyle, olası neden olarak duraklatmayı an ve API ile doğrula (bkz. `denetim-rehberi.md`). Bunu asla `gtm.js` içinde gözlemlediğin bir şey gibi sunma.
- Tüm dosyada `AW-`, `conversionLabel` ve piksel kimliklerini ara. Hiçbir eşleşme yoksa sayfa ne vaat ederse etsin kapsayıcıda dönüşüm etiketi YOKTUR.

#### B.3 Mevcut algılayıcılar nasıl çalışır
Wappalyzer/BuiltWith: betik kaynakları, HTML, JS global değişkenleri ve çerezler üzerinde düzenli ifade veritabanı. Tag Assistant: canlı sayfayı izler, çalışan etiketleri ve istek parametrelerini gösterir. Meta Ads Data Advisor (eski adı Pixel Helper): fbq durumunu ve gözlenen /tr isteklerini denetler. Başsız tarayıcı karşılığı: ağı izle ve `fbq.getState()` değerlendir.

### C. Dinamik kontroller (başsız tarayıcı / Playwright)

Sayfa yükleme turu; istekleri kaydet ve eşleştir:

| Sağlayıcı | İstek imzası |
|---|---|
| GA4 | `google-analytics.com/g/collect`, `analytics.google.com/g/collect`, `region1.google-analytics.com/g/collect` (v=2&tid=G-...&en=<olay>) veya birinci taraf sGTM alan adında /g/collect |
| Google Ads | `googleads.g.doubleclick.net/pagead/viewthroughconversion/<id>/`, `googleadservices.com/pagead/conversion/<id>/`, `google.com/pagead/1p-conversion/` |
| Meta | `facebook.com/tr` (id=<piksel>&ev=<olay>; gönderimde ev=Lead) |
| TikTok | `analytics.tiktok.com/api/v2/pixel` |
| LinkedIn | `px.ads.linkedin.com/collect?pid=` |
| Microsoft | `bat.bing.com/action/0?ti=` |

Kontroller:
1. **Onay kapısı**: hiçbir etkileşim olmadan yükle; onaydan önce hangi istekler gidiyor? gcs=/gcd= değerlerine bak. CMP'de kabul ettikten sonra yeniden çalıştır. KVKK açısından beklenen: reddedilmiş veya henüz seçilmemiş durumda reklam isteği gitmemesi (bkz. SKILL.md, KVKK bölümü).
2. **Çalışma anı durumu**: `window.dataLayer` dökümü, `typeof google_tag_manager`, `fbq.getState()`, `typeof ttq`, `window.uetq`, `window.HubSpotFormsV4`.
3. **Gönderim benzetimi** (hazırlık ortamı veya test olarak işaretlenmiş veri): önce §A dinleyicilerini bağla (mesaj olayları, wpcf7mailsent, submit_success/gform_confirmation_loaded için jQuery kancaları), doldur ve gönder; şunları doğrula: (a) dataLayer olayı gönderildi, (b) dönüşüm türünde ağ isteği gitti, (c) başarı deneyimi sınıflandırıldı (adres değişimi mi sayfa içi değişim mi). window.dataLayer'ı önce ve sonra karşılaştır.
4. **Teşekkür sayfasına doğrudan giriş**: /tesekkurler adresini doğrudan aç; dönüşüm etiketleri çıplak yüklemede tetikleniyor mu? (sahte dönüşüm riski)
5. **postMessage koklama**: yerleşimlerle etkileşmeden önce `window.addEventListener('message', m => log(m.origin, m.data))` ekle.

### D. Kod tabanında aranacaklar

Varlık:
```
grep -rn "gtag("  "GTM-"  "googletagmanager"  "dataLayer"  "fbq("  "ttq\."  "_linkedin_partner_id\|licdn"  "uetq\|bat.bing"
grep -rn "@next/third-parties\|GoogleTagManager\|GoogleAnalytics\|sendGTMEvent\|sendGAEvent"
grep -rn "react-gtm-module\|react-ga4\|nextjs-google-analytics"
grep -rn "analytics.track\|segment\|posthog.capture\|plausible("
```
Dönüşüm bağlantısı (genellikle eksik olan kısım):
```
grep -rn "send_to"
grep -rn "'event', 'conversion'\|\"event\", \"conversion\""
grep -rn "generate_lead\|form_submit\|formSubmit"
grep -rn "onSubmit\|handleSubmit"   # sonra her işleyiciyi OKU:
#   başarı dalında (await fetch sonrası) gtag/fbq/dataLayer.push var mı?
#   tehlike işareti: fetch('/api/contact') → setSubmitted(true), takip çağrısı yok
grep -rn "router.push\|redirect(" -- **/contact* **/form*
```
SPA hata biçimleri: GA4/GTM bir kez yüklenmiş, geçmiş değişikliği takibi yok; next/script yanlış strateji; etiketler yalnız bir düzende (layout); teşekkür sayfasına istemci tarafında geçildiği için ilk yükleme Sayfa Görüntüleme tetikleyicisi hiç çalışmıyor.

Sunucu tarafı:
```
grep -rn "graph.facebook.com"                                   # Meta CAPI
grep -rn "google-analytics.com/mp/collect\|api_secret"          # GA4 Measurement Protocol
grep -rn "googleads\|ConversionUploadService\|ClickConversion"  # Ads çevrimdışı dönüşümler
grep -rn "gclid\|wbraid\|gbraid\|fbclid\|msclkid\|li_fat_id"    # tıklama kimliği yakalama
grep -rn "utm_source" -- **/*form*                              # gizli alan yakalama
grep -rn "merchant_oid\|callback\|bildirim"                     # PayTR bildirim işleyicisi
grep -rn "paymentConversationId\|iyziEventType\|callbackUrl"    # iyzico geri dönüş ve webhook
```
Çapraz kontrol: kodda gönderilen dataLayer olay adları, çekilen gtm.js kapsayıcısındaki koşul metinleriyle BİREBİR aynı olmalı; uyuşmazlık (kodda `formSubmitted`, GTM'de `form_submit`) tam ve sessiz bir arızadır.

## 2. Hazır algılayıcılar: test edilmiş kod ve içe aktarılabilir GTM tarifi

Bunlardan herhangi biri için herhangi bir hedefe birleşik kapsayıcı üret:

```
python3 ../scripts/build_recipe.py --tool <slug> --send <google-ads|ga4|meta|linkedin|tiktok|microsoft> [kimlikler] -o import-me.json
```

| Kısa ad (slug) | Araç | An | dataLayer olayı |
|---|---|---|---|
| `acuity-scheduling` | Acuity Scheduling | toplantı randevusu | `acuity_appointment_scheduled` |
| `cal-com` | Cal.com | toplantı randevusu | `calcom_booking_successful` |
| `calendly` | Calendly | toplantı randevusu | `calendly_event_scheduled` |
| `contact-form-7` | Contact Form 7 | form gönderimi | `contact_form_7_submitted` |
| `divi-forms` | Divi Forms | form gönderimi | `divi_form_submitted` |
| `elementor-forms` | Elementor Forms | form gönderimi | `elementor_form_submitted` |
| `fluent-forms` | Fluent Forms | form gönderimi | `fluent_forms_submitted` |
| `formidable-forms` | Formidable Forms | form gönderimi | `formidable_forms_submitted` |
| `forminator` | Forminator | form gönderimi | `forminator_form_submitted` |
| `framer-forms` | Framer Forms | form gönderimi | `framer_form_submitted` |
| `gravity-forms` | Gravity Forms | form gönderimi | `gravity_form_submitted` |
| `hubspot-forms` | HubSpot Forms | form gönderimi | `hubspot_form_submitted` |
| `jotform` | Jotform | form gönderimi | `jotform_form_submitted` |
| `ninja-forms` | Ninja Forms | form gönderimi | `ninja_forms_submitted` |
| `squarespace-forms` | Squarespace Forms | form gönderimi | `squarespace_form_submitted` |
| `tally` | Tally | form gönderimi | `tally_form_submitted` |
| `typeform` | Typeform | form gönderimi | `typeform_form_submitted` |
| `webflow-forms` | Webflow Forms | form gönderimi | `webflow_form_submitted` |
| `wix-forms` | Wix Forms | form gönderimi | `wix_form_submitted` |
| `wix-scheduling` | Wix Bookings | randevu alındı | `wix_appointment_scheduled` |
| `wpforms` | WPForms | form gönderimi | `wpforms_form_submitted` |
| `ws-form` | WS Form | form gönderimi | `ws_form_submitted` |

**Algılama güveni.** Bunların çoğu aracın kendi başarı olayında veya onaylanmış bir başarı durumunda tetiklenir; bu kesindir. `acuity-scheduling` yalnız Acuity'nin randevudan sonra çalıştırdığı kod bildirdiğinde tetiklenir; bu yüzden o kodun Acuity'ye de girilmesi gerekir ve tetikleyici `acuity_type` değerini `appointment` ile sınırlamazsa paket ve hediye çeki satın alımlarını da sayar. `cal-com`, sahibin onayını bekleyen ve `booking_status` `PENDING` olarak işaretli randevuları da sayar. `hubspot-forms`, HubSpot'un bot filtresinin Spam'e ayırdığı gönderimleri de sayar. `framer-forms`, Framer'ın kendi form uç noktası isteğe başarıyla cevap verdiğinde tetiklenir. `squarespace-forms` yalnız Squarespace kaydı kendi başarı işaretleriyle veya kayıt isteğiyle onayladığında tetiklenir, gönder tıklamasında asla. `wix-forms`, Wix'in kendi teşekkür mesajı formun içinde göründüğünde tetiklenir; Wix bunu yalnız kayıt saklandıktan sonra gösterir. Sayfa içi teşekkür mesajlı güncel Wix formlarını kapsar; eski Wix iletişim formlarını veya gönderimden sonra başka sayfaya giden formları kapsamaz.

## Evrensel kalıplar

Bunlar son çare değildir. İkisi, bütün iş kategorileri için doğru birincil cevaptır.

| Kısa ad | Kapsadığı | Notlar |
|---|---|---|
| `phone-click` | `tel:` linkine tıklama | **En az takip edilen dönüşüm budur.** Tesisatçı, diş hekimi, çatı ustası, avukat, klima servisi için dönüşüm *telefon aramasının kendisidir* ve form yoktur. Cevaplanmış aramayı değil niyeti sayar; cevaplanmış arama kesinliği gerekiyorsa çağrı takip numarası kullan |
| `thank-you-page` | Onay sayfasına varış | Baştaki yol listesini düzenle. Geçmiş değişikliklerini izleyerek tek sayfa uygulamalarını (SPA) da kapsar; bu önemlidir, çünkü React veya Next sitesi sayfa görüntülemesiz adres değiştirir ve teşekkür sayfası tetikleyicisi sessizce sıfır sayar. E-ticarette bu kalıbı ödeme sonucu için kullanma (4. bölüm) |
| `generic-ajax-form` | AJAX gönderiminden sonra sayfa içi başarı | Bilinmeyen form araçlarının uzun kuyruğu. Yalnız gönderimde tetiklenmeyi reddeder: bir başarı sinyali bekler, görünür bir doğrulama hatası çıkarsa vazgeçer. Adlandırılmış algılayıcıdan zayıftır; varsa her zaman onu tercih et |
| `file-download` | Belge veya medya linkine tıklama | Fiyat listeleri, kataloglar, teknik föyler. GA4 bunu zaten kendisi toplar; sinyale Google Ads veya Meta'da ihtiyacın varsa kullan, onlar toplamaz |

## 3. Uzun kuyruk

**Kimseye aracının desteklenmediğini söyleme.** Her dönüşüm anı aşağıdaki kurulum biçimlerinden birine girer ve evrensel kalıplar adlandırılmış algılayıcısı olmayan araçları kapsar. Bu araçların bir kısmının kendi platformundan gelen hazır sunucu tarafı entegrasyonları vardır ve oradaki yönetilen araçlar onları hazır tetikleyici olarak kapsayabilir; ikisi de `sunucu-tarafi.md` içinde. "Kod yok" yalnızca bu skill'in ücretsiz tarayıcı tarafı algılayıcısının henüz olmadığı anlamına gelir.

**1. biçim, sayfa dinleyicisi** (28): ActiveCampaign, Kit, AWeber, Mailchimp, Klaviyo, Marketo, Pipedrive, Duda, Avada, Beaver Builder, GoHighLevel, Unbounce, Instapage, Leadpages, Paperform, Fillout, Formstack, Zoho Forms, HelloBar, OptinMonster, ConvertBox, Thrive Leads, HubSpot Meetings, Chili Piper, Intercom, Crisp, Tawk.to, Drift.

**2. biçim, WordPress ama form gönderimi değil** (6): LearnDash, LearnPress, Tutor LMS, Paid Memberships Pro, Ultimate Member, Easy Digital Downloads.

**3. biçim, iki parçalı kurulum** (2): Pardot, Salesforce Web-to-Lead.

**4. biçim, dönüşüm başkasının alan adında** (5): Kajabi, Teachable, Thinkific, ThriveCart, ClickFunnels ödeme sayfası. Türkiye'de buna altyapının veya ödeme kuruluşunun barındırdığı ödeme sayfaları da girer (4. bölüm).

## Kurulum biçimleri

Hangisinin geçerli olduğunu bul, sonra uygula.

**1. biçim. Sayfa dinleyicisi işe yarar.** Araç sayfanın içinde çizilir ve gözlenebilir bir şey yayar: kendi JS olayı, bir başarı geri çağrısı veya beliren bir başarı öğesi. `generic-ajax-form` kullan ya da hazır kodlardan birini örnek alarak adlandırılmış bir algılayıcı yaz.

**2. biçim. Aynı alan adı, ama an bir form gönderimi değil.** Kursa kayıt, üyelik, kurs tamamlama. Genellikle bağlanacak bir gönderim olayı yoktur. Kayıt sonrası adreste `thank-you-page` kullan ya da varsa platform kancasını.

**3. biçim. Kodun yarısı sağlayıcının kendi aracına girmeli.** Klasik Pardot formları bir Salesforce alan adından sunulan iframe'lerdir, üst sayfadaki hiçbir şey içlerini göremez. Çözüm, sağlayıcının kendi teşekkür veya tamamlama alanına yapıştırılan ve üst sayfaya mesaj gönderen kod ile onu yakalayan bir dinleyicidir. Hazır örnek `acuity-scheduling` (Acuity'nin Custom Conversion Tracking alanına `acuity-scheduling-field.html` girer, mesajı `acuity-scheduling.js` yakalar). Kullanıcıyı sağlayıcının ekranında adım adım yönlendir; yalnız kodla çözülmez.

**3b biçimi. Anı yalnız arka uç biliyor.** SaaS kaydı, oluşturulan hesap, bir API'nin aldığı lead. Hiç tarayıcı olayı yoktur, bu yüzden ne bir kod ne bir GTM tarifi yardımcı olur. Arka uç bildirmelidir (doğrudan platform API'leri veya bir arka uç olayını tarayıcının tıklama kimlikleriyle eşleştiren yönetilen bir araç; bkz. `sunucu-tarafi.md`) ve tıklama kimliği tarayıcı oturumundan ayrıca taşınmalıdır. E-ticaret satın almaları bu biçime girmez; 4. bölüme ve [e-ticaret-altyapilari.md](e-ticaret-altyapilari.md) dosyasına gider.

**4. biçim. Dönüşüm kullanıcının sahip olmadığı bir alan adında olur.** Kajabi, Teachable, Thinkific, ThriveCart, barındırılan ödeme sayfaları. Bazıları ödeme sayfası takip kodu alanı sunar, yani bir piksel tetiklenebilir. **Karşıya geçemeyen şey tıklama kimliğidir**, çünkü kullanıcının kendi alan adındaki bir çerezdedir ve sağlayıcının alan adından okunamaz. Satış, tıklamasız kaydedilir; reklam platformu onu atfedemez.

Bunu açıkça söyle. Bu bir yapılandırma hatası değildir ve hiçbir kod düzeltmez. Seçenekler, sağlayıcı destekliyorsa alanlar arası bağlantı (cross-domain linking) ya da tanımlayıcıyı sunucudan sunucuya taşıyan sunucu tarafı yakalamadır (`sunucu-tarafi.md`). Bu, skill'deki sunucu tarafı takip için en güçlü gerçek gerekçedir; bu yüzden önerinin varsayılmak yerine en dikkatli biçimde hak edilmesi gereken yer de burasıdır.

## Hiçbiri uymuyorsa

1. **Gönderimden sonra ne olduğunu sor.** Yeni adrese yönlendirme mi, sayfa içi mesaj mı, görünür hiçbir şey mi? Bu cevap tek başına biçimi seçer.
2. **Sayfaya bak.** Yukarıdaki A bölümü dört gönderim kalıbını ve nasıl ayırt edileceklerini anlatır.
3. **Platformun bunu zaten yapıp yapmadığına bak.** Hazır entegrasyonlar, anı ve hedefi kapsadıkları yerde ücretsizdir ve platform tarafından bakılır (`sunucu-tarafi.md`). Önce hazır yolu sun, sonra diğer seçenekleri yanında göster.
4. **Ancak ondan sonra** `generic-ajax-form` veya `thank-you-page` kullan.

Burada listelenmeyen bir araç için çalışan bir algılayıcı yaparsan orijinal pakete katkı olarak göndermeye değer.

## 4. E-ticaret anları

Yukarıdaki çıkarım sorunu satın almalarda büyük ölçüde yoktur, çünkü bir sipariş kaydı vardır. Platformun kendi onaylanmış sipariş yüzeyini kullan, çıkarımı yeniden kurma:

- **Shopify:** web pikseli üzerinden `checkout_completed` veya bunu senin yerine yapan hazır bir kanal. "Onaylanmış başarıda tetikle" kuralı yapısı gereği sağlanır.
- **WooCommerce:** sunucu tarafı sipariş kancaları (`woocommerce_payment_complete`, `woocommerce_thankyou`); yenilemelerin asla çift saymaması için sipariş meta verisinde "takip edildi" işareti.
- **Easy Digital Downloads:** sipariş yaşam döngüsü için `edd_update_payment_status`.
- **Sağlayıcının alan adındaki barındırılan ödeme sayfaları** (Kajabi, Teachable, ThriveCart ve benzerleri) yukarıdaki 4. biçimdir: piksel tetiklenebilir ama tıklama kimliği alan adları arasında geçemez; bu bir yapılandırma hatası değil, yapısal bir sınırdır.
- **Türk e-ticaret altyapıları** (ikas, Ticimax, IdeaSoft, T-Soft vb.): birçoğu panelde GA4, Google Ads veya Meta için entegrasyon alanları sunabilir. Hangisinin olduğunu altyapının panelinden ve yardım sayfasından kontrol et, açık olanların neyi gönderdiğini öğren; aynı satın alma için GTM'den ikinci bir gönderici ekleme. Altyapıya özel ayrıntılar (resmî yardım sayfalarında doğrulananlar ve altyapıya sorulacaklar listesi) [e-ticaret-altyapilari.md](e-ticaret-altyapilari.md) içindedir.
- **Özel yazılım mağazalar:** an, ödeme kuruluşunun sunucuya gönderdiği bildirim veya sipariş onayı işleyicisidir. Hiçbir şeyin çıkarılmasına gerek yoktur.

### 4.1 Kartla ödemede satın alma ne zaman sayılır (PayTR, iyzico)

Türkiye'deki kartlı ödemelerde müşterinin "başarılı" sayfasına dönmesi, ödemenin onaylandığı anlamına gelmez. Satın almayı yalnız ödeme kuruluşunun sunucuna bildirdiği veya senin sunucunun sorgulayıp doğruladığı sonuçtan say. Aşağıdakiler yalnız resmî geliştirici belgelerinde yazanlardır (İngilizce sürümler):

- **PayTR iFrame API:** Belgeye göre başarılı ödeme sonrası yönlendirilen `merchant_ok_url` sayfasına gelindiğinde ödeme henüz onaylanmamış olabilir; sipariş bu sayfada değil, "Bildirim URL" (Callback URL) sayfasında onaylanır veya iptal edilir ([1. adım](https://dev.paytr.com/en/iframe-api/iframe-api-1-adim)). Her ödemenin sonucu (`status`: `success` veya `failed`) `merchant_oid`, `total_amount` (100 ile çarpılmış) ve `hash` alanlarıyla Bildirim URL'ye POST edilir; `hash` doğrulanmalı ve cevap düz metin `OK` olmalıdır. PayTR `OK` alamazsa yeniden dener, yani aynı ödeme için birden çok bildirim gelebilir; belgeye göre yalnız ilk bildirim dikkate alınmalı, tekrarlar `merchant_oid` ile ayıklanmalıdır ([2. adım](https://dev.paytr.com/en/iframe-api/iframe-api-2-adim)).
- **iyzico 3D Secure (API):** Banka doğrulamasından sonra iyzico tarayıcıyı `callbackUrl` adresine `status`, `paymentId`, `conversationId` ve `mdStatus` ile POST eder; ödeme, satıcının ardından yaptığı Auth 3DS çağrısıyla kesinleşir ([3DS uygulaması](https://docs.iyzico.com/en/payment-methods/api/3ds/3ds-implementation)).
- **iyzico Ödeme Formu (Checkout Form):** iyzico `callbackUrl` adresine bir `token` gönderir; ödeme ayrıntıları için bu token ile ikinci bir sorgu yapılmalıdır ([CF sonuç sorgulama](https://docs.iyzico.com/en/payment-methods/checkoutform/cf-implementation/cf-retrieve)).
- **iyzico webhook:** 3DS'li ve 3DS'siz doğrudan ödemeler, ödeme formu ve abonelik işlemleri için bildirim gönderir; imza `X-IYZ-SIGNATURE-V3` başlığıyla doğrulanır ve hesapta imza özelliğinin açılması gerekir ([webhook](https://docs.iyzico.com/en/advanced/webhook)). Yeniden deneme davranışını belgeden ve iyzico'dan teyit et.

Bundan çıkan kural: **satın alma olayının kaynağı sunucudaki "ödendi" durumudur.** Tarayıcıdaki teşekkür sayfası etiketi tutulacaksa, sayfa yalnız sunucu siparişi ödendi olarak işaretlediyse ve bu sipariş daha önce takip edilmediyse `purchase` göndermeli (sayfanın HTML'i veya dataLayer'ı sunucudaki sipariş durumundan üretilir). Tarayıcıdan ve sunucudan aynı sipariş gönderiliyorsa ikisi aynı `transaction_id` (GA4, Google Ads) ve aynı `event_id` (Meta CAPI) değerini taşımalıdır. Tekrarlanan bildirimlerin ikinci kez dönüşüm göndermemesi için sipariş kaydında "dönüşüm gönderildi" işareti tut.

### 4.2 3D Secure dönüşü neden tarayıcı etiketini bozar

- Müşteri bankanın doğrulama sayfasından sonra sekmeyi kapatabilir veya bağlantısı kopabilir; ödeme başarılı olur ama teşekkür sayfası hiç yüklenmez. Yalnız tarayıcıya dayalı kurulumda bu satış hiç sayılmaz.
- Dönüş bankanın veya ödeme kuruluşunun alan adından gelir; GA4 bunu yeni bir yönlendiren (referral) olarak görüp oturumu ve kaynağı bozabilir. İstenmeyen yönlendirmeler listesi için `pazarlama:analitik` → `references/ga4-kurulumu.md`.
- Dönüş bir POST ile gelir; kullanıcı sayfayı yenilerse veya geri tuşuyla dönerse teşekkür sayfası etiketi yeniden çalışabilir. `transaction_id` ve sunucudaki "takip edildi" işareti bu yüzden zorunludur.
- Bazı kurulumlarda ödeme formu bir iframe içindedir (ör. PayTR iFrame API); dönüşüm anı yine iframe'in içinde değil sunucudadır.

### 4.3 Havale/EFT ve kapıda ödeme

Kart dışı ödemelerde sipariş anı ile para anı ayrıdır. `pazarlama:analitik` ile aynı kararı ver ve yaz: `purchase` sipariş anında mı, tahsilatta mı gönderilecek. Sipariş anında gönderiyorsan reddedilen kapıda ödeme ve gelmeyen havale için düzeltme gerekir: GA4'te `refund`, Google Ads'te dönüşüm düzeltmesi (geri çekme); Meta için belgelenmiş bir iade yolu yoktur, bu yüzden ret oranı yüksek kapıda ödemeli bir mağaza Meta'yı yapısal olarak şişirir (`rakam-farklari.md`, 7. bölüm). Tahsilatta gönderiyorsan gecikmenin reklam platformlarının kabul ettiği süreleri aşıp aşmadığını platform belgelerinden kontrol et.

Tam altyapı ayrıntısı, kullanımdan kaldırma takvimi ve ortak e-ticaret mekanikleri (çift sayım önleme, değer doğruluğu, ürün feed'leri, iadeler) [e-ticaret-altyapilari.md](e-ticaret-altyapilari.md) içindedir.

Ana kaynaklar (orijinal paketin listesi, İngilizce): contactform7.com/dom-events; docs.gravityforms.com gform_confirmation_loaded; developer.calendly.com parent-window notifications; typeform.com/developers/embed/callbacks; developers.hubspot.com global form events (v4) + legacydocs (v2); developers.google.com/tag-platform/devguides/existing; simoahava.com container snippet internals; conversiontracking.io Jotform/Typeform/iframe rehberleri; analyticsmania.com platform bazlı GTM rehberleri; trackingchef.com form takibi dizisi; dumbdata.co dinleyiciler; freak.marketing Squarespace; framer.com UTM/Ads ID yardımı; stape.io özel yükleyici belgeleri; wappalyzer kaynağı. Türkiye eklemeleri: dev.paytr.com ve docs.iyzico.com (yukarıdaki satır içi bağlantılar).
