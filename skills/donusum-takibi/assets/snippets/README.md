# Algılama kodları

Bu klasördeki her dosya belirli bir aracın dönüşüm anını algılar ve bir dataLayer olayı gönderir. Bunlar `../gtm-recipes/detect/` içindeki GTM tariflerinde gelen test edilmiş dinleyicilerin aynısıdır; Google Tag Manager kullanmayan siteler için düz JavaScript olarak verilir.

**Bir kodu birine iletmek (ajanlar dâhil).** Dosyayı oku ve içeriğini başlığıyla birlikte, olduğu gibi ver. En üstteki `/*! ... */` bloğu kodun gönderdiği olayın adını verir; sonraki her şey bu ada bağlıdır. Bir kodu asla hafızadan yeniden yazma. Kod dosyaları İngilizce yorumlar içerir ve değiştirilmeden kopyalanmıştır.

## Nasıl kurulur

Bunlardan BİRİNİ seç, asla ikisini birden değil:

1. **GTM yok**: kodu sitenin `<head>` bölümüne, web sitesi platformunun özel kod ayarıyla bir `<script>` etiketinin içine yapıştır.
2. **GTM var**: bu klasörü tamamen atla ve `../gtm-recipes/detect/` içinden eşleşen tarifi içe aktar. Aynı kod, 2 tıklamada kurulum.

Kod yalnız dönüşümü algılar ve duyurur. Bir yere gerçekten kaydetmek için bir şeyin gönderdiği dataLayer olayını dinlemesi gerekir: bir GTM etiketi (bkz. `../gtm-recipes/send/`), olaya bağlanmış koda gömülü bir `gtag()` çağrısı veya sunucu tarafı bir izleyici. Bu dinleyici reklam veya analitik etiketiyse, çerez bandında ziyaretçinin onayına bağlı olmalıdır (KVKK; bkz. SKILL.md). Kodların kendisi çerez yazmaz (bazıları sayfa geçişinde sessionStorage işareti kullanır) ve lead'in kişisel verisini göndermez (aşağıdaki `phone-click.js` notuna bak).

## Standart olay adları

Bu adlar yük taşır. SKILL.md'deki denetim yolları tam olarak bu metinleri kontrol eder ve GTM tarifleri tam olarak bu metinlerde tetiklenir. Bir olayın adını değiştirirsen sonraki hiçbir şey tetiklenmez.

| Araç | Kod | An | dataLayer olayı |
|---|---|---|---|
| Acuity Scheduling | sitede `acuity-scheduling.js`, Acuity'de `acuity-scheduling-field.html` | Toplantı randevusu | `acuity_appointment_scheduled` |
| Cal.com | `cal-com.js` | Toplantı randevusu | `calcom_booking_successful` |
| Calendly | `calendly.js` | Toplantı randevusu | `calendly_event_scheduled` |
| Contact Form 7 | `contact-form-7.js` | Form gönderimi | `contact_form_7_submitted` |
| Divi Forms | `divi-forms.js` | Form gönderimi | `divi_form_submitted` |
| Elementor Forms | `elementor-forms.js` | Form gönderimi | `elementor_form_submitted` |
| Fluent Forms | `fluent-forms.js` | Form gönderimi | `fluent_forms_submitted` |
| Formidable Forms | `formidable-forms.js` | Form gönderimi | `formidable_forms_submitted` |
| Forminator | `forminator.js` | Form gönderimi | `forminator_form_submitted` |
| Framer Forms | `framer-forms.js` | Form gönderimi | `framer_form_submitted` |
| Gravity Forms | `gravity-forms.js` | Form gönderimi | `gravity_form_submitted` |
| HubSpot Forms | `hubspot-forms.js` | Form gönderimi | `hubspot_form_submitted` |
| Jotform | `jotform.js` | Form gönderimi | `jotform_form_submitted` |
| Ninja Forms | `ninja-forms.js` | Form gönderimi | `ninja_forms_submitted` |
| Squarespace Forms | `squarespace-forms.js` | Form gönderimi | `squarespace_form_submitted` |
| Tally | `tally.js` | Form gönderimi | `tally_form_submitted` |
| Typeform | `typeform.js` | Form gönderimi | `typeform_form_submitted` |
| Webflow Forms | `webflow-forms.js` | Form gönderimi | `webflow_form_submitted` |
| Wix Forms | `wix-forms.js` | Form gönderimi | `wix_form_submitted` |
| Wix Bookings | `wix-scheduling.js` | Randevu alındı | `wix_appointment_scheduled` |
| WPForms | `wpforms.js` | Form gönderimi | `wpforms_form_submitted` |
| WS Form | `ws-form.js` | Form gönderimi | `ws_form_submitted` |

Dört evrensel kalıp, hiçbir form aracına ait olmayan anları kapsar:

| Kalıp | Kod | An | dataLayer olayı |
|---|---|---|---|
| Telefon araması tıklaması | `phone-click.js` | Arama niyeti | `phone_click` |
| Dosya indirme | `file-download.js` | Dosya indirme | `file_download` |
| Teşekkür sayfası | `thank-you-page.js` | Onay sayfası | `thank_you_page_view` |
| Genel AJAX formu | `generic-ajax-form.js` | Form gönderimi | `form_submitted` |

Bu tablonun makine tarafından okunabilir sürümü `../gtm-recipes/event-map.json` dosyasıdır.

`thank-you-page.js` e-ticarette ödeme sonucunu ölçmek için uygun değildir: Türkiye'de kartlı ödemede başarılı sayfasına gelinmesi ödemenin onaylandığı anlamına gelmez ve 3D Secure dönüşünde bu sayfa hiç yüklenmeyebilir. Satın almayı ödeme kuruluşunun bildiriminden say (`../../references/donusum-anlari.md`, 4. bölüm).

## Her kod ne kadar emin

Her kod onaylanmış bir başarıda tetiklenmez. Bazı araçlar hiçbir başarı sinyali vermez; bu yüzden kod bir gönderimde veya tıklamada kurulur ve ya başarıyı sayfanın sonraki davranışından çıkarır ya da denemeyi sayar. Üç kademe:

- **Yerel başarı olayı**: aracın kendisi başarılı bir gönderimi duyurur (bir JS olayı, geri çağrı veya postMessage). Doğrulama hataları ve sunucu tarafı retler onu asla tetiklemez.
- **Gönderimden sonra DOM'dan çıkarım**: kod gönderimde veya tıklamada kurulur, sonra yalnız aracın başarı arayüzü göründüğünde (veya bir onay sayfası yüklendiğinde) ve görünür bir hata yoksa tetiklenir. Güçlüdür, ama araç işaretlemesini (markup) değiştirirse kırılır.
- **Gönderim/tıklama tabanlı en iyi çaba**: kod gönderimin veya tıklamanın kendisinde tetiklenir. Sunucu tarafı retler, spam engellemeleri ve CAPTCHA başarısızlıkları yine sayılır. Doğruluk önemliyse teşekkür sayfası yönlendirmesi artı `thank-you-page.js` ile eşleştir.

| Kod | Sinyal türü | Tam sinyal |
|---|---|---|
| `acuity-scheduling.js` | Yerel başarı olayı | Acuity'nin her randevudan sonra `conversion-tracking-sandbox.acuityinnovation.com` üzerindeki Custom Conversion Tracking korumalı alan çerçevesinde çalıştırdığı ve `%id%`, `%type%`, `%appointmentType%` ile `%price%` değerlerini sitenin kendi adresine gönderen `acuity-scheduling-field.html` dosyasından gelen bir mesaj; yalnız sayfa içindeki, alan kodunun kendi `source` adını ve sürümünü taşıyan bir HTTPS `acuityinnovation.com` çerçevesinden kabul edilir; randevu kimliği başına bir kez. Yeniden planlamalar sayılmaz. Paket ve hediye çeki satın alımları da tetiklenir; `acuity_type` eşittir `appointment` filtresi ekle |
| `cal-com.js` | Yerel başarı olayı | `originator` değeri `CAL` olan `bookingSuccessfulV2` postMessage'ı; yalnız sayfadaki bir Cal.com iframe'inden ve yalnız adresinin başladığı kaynaktan kabul edilir (Cal.com'un sayfa içi, açılır pencere ve kayan düğme yerleşimleri için `https://app.cal.com`, düz iframe'deki randevu sayfası için `https://cal.com`); randevu UID'si başına bir kez. Yeniden planlamalar ve katılımcının adını ve e-postasını taşıyan eski `bookingSuccessful` asla sayılmaz. Sahibin onayını gerektiren bir randevu hemen `booking_status` `PENDING` ile tetiklenir. Kendi sunucusunda barındırılan Cal.com kapsanmaz |
| `calendly.js` | Yerel başarı olayı | `https://calendly.com` kaynaklı `calendly.event_scheduled` postMessage'ı; yalnız bağlı bir `iframe[src^="https://calendly.com/"]` öğesinden ve yalnız etkinlik ve davetli `scheduled_events` URI'leri aynı etkinliği gösterdiğinde kabul edilir; etkinlik ve davetli çifti başına bir kez |
| `contact-form-7.js` | Yerel başarı olayı | sayısal form kimliği olan bir CF7 formunda `wpcf7mailsent` DOM olayı; tek bir denemenin üst üste binen istekleri (form hâlâ `submitting` durumundayken tekrarlanan `wpcf7beforesubmit`) bir kez sayılır |
| `divi-forms.js` | Gönderimden sonra DOM'dan çıkarım | Divi'nin cevabı `form.et_pb_contact_form` öğesini kaldırdıktan sonra bir `.et_pb_contact_form_container` öğesinin `.et-pb-contact-message.et_pb_success_message` göstermesi; `.et_pb_contact_error_meesage` (Divi'nin yazımıyla) veya `.et_contact_error` olmadan; mesaj düğümü başına bir kez |
| `elementor-forms.js` | Yerel başarı olayı | kimliği, `New Form` dışında bir adı veya bir widget `data-id` değeri olan bir `form.elementor-form` öğesinden `document` üzerinde jQuery `submit_success`; her olay bir kez sayılır |
| `fluent-forms.js` | Yerel başarı olayı | bir Fluent formu ve bir `response` nesnesi taşıyan jQuery `fluentform_submission_success`; Fluent tek bir başarıyı üç olayla gönderdiği için yanıt nesnesi ve form başına bir kez |
| `formidable-forms.js` | Yerel başarı olayı (AJAX); gönderimden sonra DOM'dan çıkarım (AJAX'sız) | jQuery `frmFormComplete` / `frmBeforeFormRedirect`, yanıt nesnesi başına bir kez; AJAX'sız: gönderim sayfadan çıkarken bir sessionStorage işareti bırakır, sonra 60 sn içinde sonraki sayfa `#frm_form_<id>_container` içinde `.frm_message` gösterir veya form kaybolmuş olarak aynı sitede yol değişir; `.frm_error` / `.frm_blank_field` işaretleri olmadan |
| `forminator.js` | Yerel başarı olayı (AJAX); gönderimden sonra DOM'dan çıkarım (AJAX'sız) | bir `form.forminator-custom-form` öğesinden jQuery `forminator:form:submit:success`, her olay bir kez; AJAX'sız: dönen sayfada `forminator_ajax` içermeyen bir formun içinde görünür `.forminator-response-message.forminator-success`, form başına bir kez |
| `framer-forms.js` | Gönderimden sonra DOM'dan çıkarım | Framer'ın kendi form isteği: `api.framer.com/forms/v1/forms/<id>/submit` adresine giden bir `fetch` POST'unun her başarılı (OK) cevabı bir kez tetiklenir (kod `window.fetch`'i sarar, bu yüzden gönderimden önce yüklenmeli); önceki 60 sn içindeki capture aşamalı bir `submit` veya geçerli bir Framer formunda Enter yalnız `form_name` değerini sağlar, birden çok form beklemedeyse boş bırakılır |
| `gravity-forms.js` | Yerel başarı olayı; gönderimden sonra DOM'dan çıkarım (`gform.utils` içermeyen sürümler) | `success`, `is_valid`, `submission_type` `submit`, `is_spam` false ve pozitif `entry_id` içeren `gform/ajax/post_ajax_submission` sonucu, form ve kayıt kimliği başına bir kez (kod AJAX'sız ve iframe gönderimlerini Gravity'nin AJAX'ına çevirir); eski sürümler: gönderim veya `gform_submit_button_` tıklaması, sonra jQuery `gform_confirmation_loaded`, AJAX iframe'inin geri gönderimi veya görünür bir `gform_confirmation_message_<id>`, ya da yenilemeden sonra 60 sn içinde doğrulama hatası olmadan o formun onayı; deneme başına bir kez |
| `hubspot-forms.js` | Yerel başarı olayı | güncel editör formlarında HubSpot'un `hs-form-event:on-submission:success` DOM olayı, yalnız `HubSpotFormsV4.getFormFromEvent` olayın adını verdiği formu ve örneği döndürdüğünde, HubSpot dönüşüm kimliği başına bir kez sayılır; eski editör formlarında (v2.js `hbspt.forms.create`) sayfanın kendi penceresinden gönderilen `onFormSubmitted` içeren bir `hsFormCallback` mesajı; ardından başarısız olan gönderimlerde de tetiklenen `onFormSubmit` asla sayılmaz. Yalnız `form_id` gönderir. Farklı kaynaklı iframe içindeki eski formlar sayılmaz. HubSpot'un bot filtresinin Spam'e ayırdığı gönderimler yine HubSpot'un başarı olayını tetikler, bu yüzden sayılır |
| `jotform.js` | Yerel başarı olayı | `https://form.jotform.com` veya `https://submit.jotform.com` kaynaklı `{action: 'submission-completed', formID}` postMessage'ı; yalnız `form.jotform.com/<id>` adresi form kimliğiyle eşleşen, sayfadaki bir iframe'den kabul edilir; sayfa yenilenene kadar iframe başına bir kez. Iframe ve betik yerleşimlerini kapsar, tam kaynak kodu yerleşimini kapsamaz |
| `ninja-forms.js` | Yerel başarı olayı | boş `errors`, `halt` yok, geri çağrınınkiyle eşleşen bir `form_id` ve kaydedilmiş bir kayıt kimliği (`actions.save.sub_id`; bu yüzden formun Record Submission eylemi olmalı) içeren Radio `forms` kanalı `submit:response`; kayıt kimliği başına bir kez, DOM yedeği yok |
| `squarespace-forms.js` | Gönderimden sonra DOM'dan çıkarım | bir Squarespace 7.1 Form bloğunda (`form.react-form-contents`) gönderim, ardından deneme başladığında görünmeyen ilk başarı işareti (`react-form-contents--submitted`, bir `.form-submission-text` mesajı veya düğmenin `success` sınıfı) ya da Squarespace'in kendi `/api/form/SaveFormSubmission` isteğine resource timing'den okunan 2xx cevap (Chromium ve Firefox durumunu gösterir, Safari göstermez; yalnız etrafında başka form gönderilmemişse sayılır) veya yönlendirmeli bir form sayfadan çıkarken bunlardan biri; 400 veya 401'de, doldurulmuş bir spam karşıtı alanda veya tek bir forma bağlanamayan bir kayıtta asla; sayfa görüntüleme başına form başına bir kez. Lightbox formları, 7.0 formları ve mağaza ve üyelik formları kapsanmaz |
| `tally.js` | Yerel başarı olayı | `https://tally.so` kaynaklı `Tally.FormSubmitted` postMessage'ı; yalnız aynı form kimliği için yüklenmiş bir `tally.so/embed`, `/r` veya `/popup` iframe'inden, bir gönderim `id` değeri ve bir `fields` dizisiyle kabul edilir; form ve gönderim kimliği başına bir kez |
| `typeform.js` | Yerel başarı olayı | `formId` ve `responseId` taşıyan, https `typeform.com` kaynaklı `form-submit` postMessage'ı; yalnız `/to/<formId>` adresi eşleşen, sayfadaki bir Typeform iframe'inden kabul edilir; form ve yanıt kimliği başına bir kez |
| `webflow-forms.js` | Gönderimden sonra DOM'dan çıkarım | `.w-form` içindeki bir formda gönderim, ardından 30 sn içinde `.w-form-done` görünür hâle gelir ya da Webflow'un kendi form durumu `success === true` ile bir yönlendirme gösterir (jQuery `ajaxComplete` üzerinde kontrol edilir); yeni görünen bir `.w-form-fail` veya zaman aşımı iptal eder, yeniden gönderim bekleyen izlemenin yerine geçer |
| `wix-forms.js` | Gönderimden sonra DOM'dan çıkarım | güncel bir Wix formunun `[data-hook="submit-button"]` düğmesine tıklama, ardından 60 sn içinde Wix'in kendi teşekkür mesajının (`[data-hook="submit-form-success-message"]`) o formun içine eklenmesi; ikinci tıklama aynı izlemeyi yeniler. Eski Wix iletişim formları ve gönderimden sonra yönlendiren formlar kapsanmaz |
| `wix-scheduling.js` | Yerel başarı olayı | Teşekkür sayfasında Wix'in site analitiği akışından (`window.wixDevelopersAnalytics.register`) gelen `Purchase`; yalnız bir satır öğesinin `catalogReference.appId` değeri Wix Bookings (`13d21c63-b5ec-5912-8397-c3a5ddb27a97`) olduğunda sayılır, böylece aynı sayfadaki Wix Stores siparişleri sayılmaz; sipariş kimliği başına bir kez, `booking_id` olarak gönderilir. Wix olayı geç gelen bir dinleyiciye tekrar oynatmaz, bu yüzden kodu her sayfaya yükle. Wix onu Teşekkür sayfası yüklendikten birkaç saniye sonra gönderir (testte 3 ile 13,5 saniye arası), daha erken ayrılan ziyaretçi sayılmaz |
| `wpforms.js` | Yerel başarı olayı (AJAX); gönderimden sonra DOM'dan çıkarım (AJAX'sız) | jQuery `wpformsAjaxSubmitSuccess` ardından yeni bir `#wpforms-confirmation-<id>` düğümü (düğüm başına bir kez) veya `wpformsAjaxSubmitBeforeRedirect`; AJAX'sız: istemci doğrulama hatası olmadan gönderimden sonraki 10 sn içinde sayfadan çıkmak bir sessionStorage işareti saklar, sonra 120 sn içinde sonraki sayfa `#wpforms-confirmation-<id>` veya farklı bir yol gösterir; `.wpforms-error` / `[aria-invalid]` işaretleri olmadan |
| `ws-form.js` | Yerel başarı olayı | sayısal form kimliği olan bir `form.wsf-form` üzerinde jQuery `wsf-submit-success`; aynı form ve örnek için 2 sn içindeki tekrarlar bir kez sayılır |
| `phone-click.js` | Gönderim/tıklama tabanlı en iyi çaba | bir `a[href^="tel:"]` öğesine tıklama (arama niyeti, tamamlanmış arama değil) |
| `file-download.js` | Gönderim/tıklama tabanlı en iyi çaba | indirilebilir bir dosya uzantısına giden linke tıklama |
| `thank-you-page.js` | Gönderimden sonra DOM'dan çıkarım | sayfa yolu yapılandırılmış bir onay yoluyla başlar; yenileme veya geri/ileri dönüşü, `COUNT_EVERY_VIEW` true değilse yeniden sayılmaz |
| `generic-ajax-form.js` | Gönderimden sonra DOM'dan çıkarım | gönderimden sonraki 7 sn içinde görünür bir doğrulama hatası olmadan bir başarı mesajının belirmesi |

**Acuity notu.** Acuity Scheduling'in iki dosyasına da ihtiyacı vardır, çünkü kodun yarısı Acuity'nin içine girer. Acuity bir randevu hakkında sayfaya hiçbir şey söylemez. Sunduğu şey bir Custom Conversion Tracking alanıdır ve oraya yapıştırılanı her randevudan sonra `conversion-tracking-sandbox.acuityinnovation.com` üzerindeki bir korumalı alan çerçevesinde çalıştırır.

1. `acuity-scheduling-field.html` dosyasını Acuity'de o alana yapıştır (Integrations, sonra Custom Conversion Tracking) ve `SITES` içine kendi web sitenin adresini yaz, yoksa hiçbir şey sayılmaz. Acuity alanda yaklaşık 2 KB tutar, bu dosya yaklaşık 1,3 KB'tır.
2. `acuity-scheduling.js` dosyasını siteye kur veya GTM tarifini içe aktar.

Alan kodu `%id%`, `%type%`, `%appointmentType%` ve `%price%` değerlerini sitenin kendi adresine gönderir ve ziyaretçinin adını, e-postasını veya telefonunu asla okumaz. Dinleyici yalnız sayfa içindeki HTTPS `acuityinnovation.com` çerçevelerini, randevu kimliği başına bir kez kabul eder. Yeniden planlamalar sayılmaz. Paket ve hediye çeki satın alımları da tetiklenir; yalnız randevuları saymak için tetikleyiciye `acuity_type` eşittir `appointment` ekle. `appointment_type` işletmenin hizmete verdiği addır; bir sağlık hizmetini adlandırıyorsa reklam platformlarına iletme (sağlık verisi KVKK'da özel nitelikli kişisel veridir; `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`, hukuki tavsiye değildir). Orijinal pakete göre 15 Ekim 2026'da, Acuity'nin randevu formunda reCAPTCHA olduğu için elle yapılmış iki gerçek randevuyla canlı denetimden geçti ve reddedilen bir e-posta hiçbir şey saydırmadı.

**Jotform notu.** Form başına tek yöntem kullan: ya `thank-you-page.js` ile teşekkür yönlendirmesi ya bu kod, asla ikisi birden değil. Bu kod Jotform'un, sayfaya bir tamamlama mesajı gönderdiği iframe ve betik yerleşimlerini kapsar ve ikisinde de canlı denetimden geçti; Jotform doğrulamasının reddettiği bir gönderim dâhil. Böyle bir mesaj göndermeyen tam kaynak kodu yerleşimini kapsamaz; orada yönlendirmeyi kullan. Ödemeli, çok sayfalı, kaydet-ve-devam-et ve captcha'lı formlar test edilmedi; onlar için de yönlendirmeyi tercih et.

**`phone-click.js` için kişisel veri notu.** Tıklanan numarayı (`phone_number`) ve link metnini (`link_text`) dataLayer'a gönderir ve herhangi bir etiket bunları iletebilir. İşletmenin kendi yayımlanmış numaraları için sorun değildir. Bir sayfa ziyaretçiye özel numaralar gösteriyorsa (bir hesap sayfası, CRM'den çekilen "temsilciniz" numarası) kurmadan önce bu iki alanı gönderimden çıkar.

## Bir kodun çalıştığını doğrulamak

Formun bulunduğu sayfada tarayıcı konsolunu aç, bir test kaydı gönder ve kodun gönderdiği olayın adını (yukarıda listeli) yerine koyarak `window.dataLayer.filter(e => e.event === 'THE_EVENT_NAME')` çalıştır. `includes('submit')` ile filtreleme: randevular, telefon tıklamaları, indirmeler ve teşekkür sayfaları dâhil form dışı her anı sessizce kaçırır. Aracın olayı her gönderimde tam bir kez görünmelidir. Aynı kodun iki kurulumu (ör. head'e yapıştırılmış VE GTM'ye içe aktarılmış) tek bir korumayı paylaşır, bu yüzden çift tetiklenmez. Çift kaydın birkaç olası nedeni vardır: farklı adlarla iki algılayıcı, aracın aynı başarı mesajını iki kez göndermesi veya aynı form için ayrı bir dinleyici. İki algılayıcı dinliyorsa birini kaldır.

Aynı algılayıcılar, bu skill'in uyarladığı ConversionKit araç setinde farklı adlarla da bulunur. Yalnız tek bir kaynaktan kur; ikisini birden çalıştıran bir site dönüşümleri iki kez sayabilir.

---

*Bu skill'deki algılama kodları ve GTM tarifleri, açık kaynak [ConversionKit conversion-tracking araç setinden](https://github.com/ConversionKit/conversion-tracking) (MIT, İngilizce) uyarlanmıştır; araç setinin bakımını, orijinal deponun Doğrulanmış İş Ortağı (Verified Partner) olan Converly'nin ◆ arkasındaki ekip yapar. O ekip bunları aynı MIT lisansıyla, tarafsız adlandırmayla orijinal pakete katkı olarak vermiştir.*
