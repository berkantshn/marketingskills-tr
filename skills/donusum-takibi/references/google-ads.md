# Google Ads

## A bölümü: sıfırdan kurulum

Bir form veya randevu aracını Google Ads'e bağlamak için adım adım kurulum. Ajan genellikle kullanıcının reklam hesabına giriş yapamaz; bu yüzden hesap adımlarında tam olarak nereye tıklanacağını ve neyin geri bildirileceğini söyler. Web sitesi ve GTM adımlarını çoğu zaman kendisi yapabilir.

Arayüz adları Türkçe arayüze göre yaklaşık karşılıklarıyla, gerektiğinde İngilizcesi parantezde verilmiştir. Kullanıcının arayüz dili farklıysa veya Google bir menüyü yeniden adlandırdıysa yolu sırayla izle ve ekranda ne gördüğünü sor.

**İçindekiler**
- Başlamadan önce (A yolu veya B yolu seçimi)
- A yolu, Google Tag Manager ile (1-5. adımlar, önerilen)
- B yolu, Google Tag Manager olmadan (6-8. adımlar)
- 9. adım, otomatik etiketleme kontrolü (iki yol için de)
- Gelişmiş Dönüşümler notu, e-ticaret ve Türkiye notları, doğrulama ve sık arızalar

### Başlamadan önce

Üç şeye ihtiyacın var:

- Google Ads hesabına erişim (kullanıcıda vardır, sen yönlendirirsin).
- Kullanılan form veya randevu aracı. Bu skill'de 22 form ve randevu aracı için algılama tarifleri ve 4 evrensel kalıp (telefon tıklaması, dosya indirme, teşekkür sayfası ve genel AJAX formları) vardır. Standart dataLayer olay adlarıyla tam liste [`../assets/gtm-recipes/event-map.json`](../assets/gtm-recipes/event-map.json) ve [`../assets/snippets/README.md`](../assets/snippets/README.md) içindedir. Örnek: Gravity Forms `gravity_form_submitted` gönderir. Desteklenen araçlar: Acuity Scheduling, Cal.com, Calendly, Contact Form 7, Divi Forms, Elementor Forms, Fluent Forms, Formidable Forms, Forminator, Framer Forms, Gravity Forms, HubSpot Forms, Jotform, Ninja Forms, Squarespace Forms, Tally, Typeform, Webflow Forms, Wix Forms, Wix Bookings, WPForms ve WS Form.
- Kurulum yolu kararı. Sitenin sayfa kaynağında `GTM-` ile başlayan bir kapsayıcı kodu ara veya kullanıcıya sor. GTM kuruluysa A yolunu, değilse B yolunu kullan. İkisini asla birlikte yapma; bu çift sayar.

Bir şey kurmadan önce hızlı bir yineleme ön kontrolü de yap. Sayfa kaynağını çek ve mevcut bir `AW-` kimliği, bir `gtag('event', 'conversion'` çağrısı ya da GTM kapsayıcısında mevcut bir Google Ads dönüşüm etiketi ara. Türk e-ticaret altyapılarında panelin kendi Google Ads veya "dönüşüm kodu" alanlarına da bak ([e-ticaret-altyapilari.md](e-ticaret-altyapilari.md)). Aynı gerçek eylem zaten takip ediliyorsa üstüne ikinci bir kurulum ekleme; mevcut olanı düzelt veya değiştir. Bir form için iki etiket, klasik fazla sayım kurulumudur.

Parçaların nasıl birleştiğini kullanıcıya şöyle anlatabilirsin:

1. Algılama kodu formu izler ve biri gerçekten gönderdiği anda bir dataLayer olayı gönderir.
2. Google Ads dönüşüm etiketi bu olayı duyar ve Dönüşüm Kimliği (Conversion ID) ile Dönüşüm Etiketi'ni (Conversion Label) kullanarak bir dönüşüm bildirir.
3. Conversion Linker (A yolu) veya Google etiketi (B yolu), otomatik etiketleme açıkken Google'ın reklam adreslerine eklediği tıklama kimliği gclid'i saklar.
4. Google dönüşümü saklanan tıklama kimliğiyle eşleştirir ve dönüşüm, onu kazandıran kampanyanın altında görünür.

Akış yarıda takılmasın diye kullanıcıdan yol boyunca toplanacak değerler:

- Dönüşüm Kimliği ve Dönüşüm Etiketi (2. adım).
- Otomatik etiketlemenin açık olup olmadığı (9. adım).
- Doğrulama sorgulandığında dönüşüm işleminin Durum sütununda ne yazdığı.

### A yolu, Google Tag Manager ile (önerilen)

Son durum: dinlemeyi ve tetiklemeyi tamamen GTM yapar, sitenin koduna hiçbir şey yapıştırılmaz. Kullanıcı 1. ve 2. adımları Google Ads hesabında yapar ve 2 değeri geri bildirir. GTM erişimi varsa 3-5. adımları ajan genellikle kendisi yapabilir; yoksa kullanıcıyı adım adım yönlendirir.

**1. adım: Google Ads'te dönüşüm işlemini oluştur**
- **Amaç.** Google Ads'in gönderimleri kaydedeceği bir Web sitesi dönüşüm işlemi oluşturmak.
- **Yap.** Kullanıcıdan Google Ads'e giriş yapmasını, sol menüde Hedefler simgesine, sonra Dönüşümler'e, sonra Özet'e, sonra + Dönüşüm işlemi oluştur'a (eski hesaplarda + Yeni dönüşüm işlemi) tıklamasını iste. Web sitesi'ni seçsin. Google web sitesi adresini isteyip siteyi tararsa "kod olmadan otomatik" önerilerini atlasın ve dönüşüm işlemini elle eklemeyi seçsin. Kategoriyi potansiyel müşteri formu gönderme (Submit lead form) yapsın (Acuity Scheduling, Cal.com, Calendly veya Wix Bookings için randevu alma (Book appointment)), "Lead formu gönderildi" gibi açık bir ad versin, değeri kapalı bıraksın veya her dönüşüm için aynı değeri kullansın, sayımı Bir (One) olarak ayarlasın ve kaydetsin.
- **Beklenen.** Yeni işlem Hedefler, Dönüşümler, Özet altında "Doğrulanmamış" (Unverified) durumuyla görünür. Bu aşamada bu durum normaldir.
- **Hata olursa.** Kullanıcı Hedefler menüsü olmayan sadeleştirilmiş bir ekran görüyorsa hesap Akıllı Mod'dadır (Smart Mode) ve önce uzman moduna geçirilmelidir. Sunulan tek seçenek sayfa ziyaretlerini adrese göre takip etmekse "kod olmadan otomatik" yoluna girilmiştir; bu gerçek gönderimleri değil sayfa yüklemelerini sayar. Geri dön ve işlemi elle ekle.

**2. adım: Dönüşüm Kimliğini ve Dönüşüm Etiketini al**
- **Amaç.** Etiketin ihtiyaç duyduğu 2 değeri almak: Dönüşüm Kimliği (AW- sonrasındaki rakamlar) ve Dönüşüm Etiketi.
- **Yap.** Kullanıcıdan Özet tablosunda yeni dönüşüm işleminin adına tıklamasını, "Etiket kurulumu" (Tag setup) bölümüne inmesini ve "Google Tag Manager'ı kullan" seçeneğine tıklamasını iste. Orada gösterilen Dönüşüm Kimliği ve Dönüşüm Etiketi'ni sana okusun. "Etiketi kendiniz yükleyin" seçeneği aynı 2 değeri kodun içinde gösterir: `AW-` sonrasında ve `send_to` içindeki eğik çizginin ardında.
- **Beklenen.** Yalnız rakamlardan oluşan bir Dönüşüm Kimliği (ör. 123456789) ve büyük-küçük harf karışık kısa bir Dönüşüm Etiketi (ör. AbCdEfGhIj).
- **Hata olursa.** "Etiket kurulumu" bölümü yoksa işlem genellikle adres tabanlı veya içe aktarılmış bir işlem olarak oluşturulmuştur ve etiketi yoktur. 1. adıma göre elle yeniden oluştur. Okunan kimlik AW- ile başlıyorsa bu öneki at; script de senin yerine atar.

**3. adım: İçe aktarma dosyasını oluştur**
- **Amaç.** Aracın algılama etiketini, Google Ads dönüşüm etiketini ve bir Conversion Linker etiketini birleştiren tek bir GTM kapsayıcı dosyası üretmek.
- **Yap.** Araç kısa adını [`../assets/gtm-recipes/event-map.json`](../assets/gtm-recipes/event-map.json) dosyasından, 2 değeri 2. adımdan koyarak şunu çalıştır: `python3 ../scripts/build_recipe.py --tool {tool} --send google-ads --conversion-id {id} --conversion-label {label} -o import-me.json`. Script yalnız Python standart kütüphanesini kullanır ve her klasörden çalışabilir; yollar script dosyasına göre çözülür.
- **Beklenen.** Script "wrote import-me.json" yazar ve hangi dataLayer olayını algıladığını, nereye gönderdiğini söyler.
- **Hata olursa.** `--tool` için "invalid choice" hatası araç kısa adının yanlış yazıldığını veya desteklenmediğini gösterir; `event-map.json` içindeki 26 adı kontrol et. Eksik `--conversion-id` veya `--conversion-label` şikâyeti, 2. adımın değerlerinin verilmediği anlamına gelir.
- **Yalnız Acuity.** Acuity ikinci bir dosya ister. [`../assets/snippets/acuity-scheduling-field.html`](../assets/snippets/acuity-scheduling-field.html) içeriğini, `SITES` alanına sitenin kendi adresini yazarak Acuity'nin Custom Conversion Tracking alanına (Integrations, sonra Custom Conversion Tracking) yapıştır; yoksa hiçbir randevu sayfaya ulaşmaz. Acuity bu alanı paket ve hediye çeki satın almalarında da çalıştırır; bu yüzden yalnız `acuity_type` değeri `appointment` olan olayları say.

**4. adım: Dosyayı GTM'ye içe aktar**
- **Amaç.** 3 etiketi ve tetikleyicilerini, oradaki hiçbir şeye dokunmadan sitenin mevcut GTM kapsayıcısına yüklemek.
- **Yap.** Google Tag Manager'da sitenin kapsayıcısını aç, Yönetici'ye (Admin), sonra Kapsayıcıyı İçe Aktar'a (Import Container) tıkla. import-me.json dosyasını seç, Mevcut çalışma alanını (genellikle Default Workspace) seç, Birleştir'i (Merge), sonra çakışan etiketleri, tetikleyicileri ve değişkenleri yeniden adlandır seçeneğini seç. Önizleme penceresini incele ve Onayla'ya tıkla.
- **Beklenen.** Önizleme penceresi kabaca 3 eklenen etiket ve 1 eklenen tetikleyici listeler, silme yoktur. Onaydan sonra çalışma alanında yeni etiketler görünür.
- **Hata olursa.** Kapsayıcıda zaten bir Conversion Linker etiketi varsa içe aktarma yeniden adlandırılmış bir kopya oluşturur. Birini tut, diğerini sil. Önizleme silme gösteriyorsa dur; Birleştir yerine Üzerine yaz (Overwrite) seçilmiştir.

**5. adım: Önizle, test et, yayımla**
- **Amaç.** Canlıya almadan önce etiketlerin gerçek bir gönderimde tetiklendiğini kanıtlamak.
- **Yap.** GTM'de Önizleme'ye (Preview) tıkla, formun olduğu sayfaya bağlan, çerez bandında onay ver ve bir test kaydı gönder (canlı bir sitede göndermeden önce kullanıcıya sor). Tag Assistant penceresinde soldaki zaman çizelgesinde aracın olayını (ör. `gravity_form_submitted`) bul ve "Google Ads Conversion" etiketinin bu olayda tetiklendiğini doğrula. Sonra GTM'ye dön, Gönder'e (Submit), sonra Yayımla'ya (Publish) tıkla.
- **Beklenen.** Algılama olayı her gönderimde tam bir kez görünür ve dönüşüm etiketi Tetiklendi (Fired) olarak görünür.
- **Hata olursa.** Algılama olayı hiç görünmüyorsa form başka bir alan adından gelen bir iframe içinde olabilir veya araç tahmini yanlıştır. [`../assets/snippets/README.md`](../assets/snippets/README.md) içindeki tabloyla yeniden kontrol et. Olay iki kez görünüyorsa algılama kodu iki kez kurulmuştur (hem site başlığına yapıştırılmış hem GTM'ye aktarılmış); birini kaldır. Etiket onay verilmeden önce tetikleniyorsa dur ve önce onay kurulumunu düzelt (SKILL.md, KVKK bölümü).

### B yolu, Google Tag Manager olmadan

Son durum: platformun özel kod ayarı üzerinden sitenin `<head>` bölümünde 3 kod parçası durur: algılama kodu, Google etiketi ve dönüşümü tetikleyen küçük bir dinleyici. GTM hesabı gerekmez.

**6. adım: Dönüşüm işlemini oluştur ve kimlikleri al**
- **Amaç.** A yolundakiyle aynı: bir dönüşüm işlemi ile onun Dönüşüm Kimliği ve Dönüşüm Etiketi.
- **Yap.** Yukarıdaki 1. ve 2. adımları aynen izle. Etiket kurulumu ekranında burada doğal seçim "Etiketi kendiniz yükleyin"dir; iki değer de gösterdiği kodun içindedir.
- **Beklenen.** "Doğrulanmamış" durumunda bir dönüşüm işlemi ve not edilmiş kimlik ve etiket.
- **Hata olursa.** 1. ve 2. adımlardaki hata biçimlerinin aynısı.

**7. adım: Algılama kodunu kur**
- **Amaç.** Sitenin her gönderimi bir dataLayer olayı olarak duyurmasını sağlamak.
- **Yap.** Bu skill'deki eşleşen `../assets/snippets/{tool}.js` dosyasını kopyala ve platformun özel kod ayarını kullanarak (ör. WordPress başlık betikleri, Webflow özel kod, Framer özel kod; Türk altyapılarında panelin "özel script" veya "site izleme kodu" alanı) sitenin `<head>` bölümünde bir `<script>` etiketinin içine yapıştır.
- **Beklenen.** Bir test gönderiminden sonra tarayıcı konsolunda `window.dataLayer.filter(e => e.event)` çalıştırınca aracın olayı (ör. `typeform_form_submitted`) tam bir kez görünür.
- **Hata olursa.** dataLayer'da hiçbir şey yoksa kod formun bulunduğu sayfada değildir veya yanlış aracın kodu kullanılmıştır. Olay iki kez tetikleniyorsa kod iki kez kurulmuştur.
- **Yalnız Acuity.** 3. adımdaki Acuity notu burada da geçerlidir: `acuity-scheduling-field.html` dosyası Acuity'nin Custom Conversion Tracking alanına, `SITES` alanında sitenin adresiyle yapıştırılır ve yalnız `acuity_type` değeri `appointment` olan olaylar sayılır.

**8. adım: Google etiketini ve dönüşüm dinleyicisini ekle**
- **Amaç.** Google'ın etiketini yüklemek ve algılama olayı her göründüğünde bir dönüşüm tetiklemek.
- **Yap.** Algılama kodu yerindeyken bunu sitenin `<head>` bölümüne yapıştır. `AW-XXXXXXXXX` yerine AW- artı Dönüşüm Kimliği'ni, `YYYYYYYYYYY` yerine Dönüşüm Etiketi'ni, `TOOL_EVENT_NAME` yerine [`../assets/gtm-recipes/event-map.json`](../assets/gtm-recipes/event-map.json) içindeki standart olay adını koy. Türkiye'de bu kodu onay yönetim platformuna (CMP) bağlamadan veya Consent Mode varsayılanları ondan önce ayarlanmadan yapıştırma (SKILL.md, KVKK bölümü; Consent Mode kurulumu `pazarlama:analitik` → `references/gtm-kurulumu.md`).

```html
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-XXXXXXXXX"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'AW-XXXXXXXXX');
</script>

<!-- Conversion listener. Fires when the detection event is pushed -->
<script>
  (function () {
    window.dataLayer = window.dataLayer || [];
    var originalPush = window.dataLayer.push;
    window.dataLayer.push = function (obj) {
      var result = originalPush.apply(this, arguments);
      if (obj && obj.event === 'TOOL_EVENT_NAME') {
        gtag('event', 'conversion', {
          'send_to': 'AW-XXXXXXXXX/YYYYYYYYYYY'
        });
      }
      return result;
    };
  })();
</script>
```

- **Beklenen.** Bir test gönderiminde tarayıcının Ağ (Network) sekmesinde, kimliği ve etiketi taşıyan, `/pagead/conversion/` içeren bir googleadservices.com veya google.com isteği.
- **Hata olursa.** Dönüşüm isteği yoksa genellikle bir yer tutucu değiştirilmemiştir (sayfa kaynağında XXXXXXXXX ara) veya olay adı standart adla birebir eşleşmez. 400 benzeri bir cevap çoğu zaman etiketin yanlış olduğunu gösterir.

### Otomatik etiketleme kontrolü (iki yol için de)

**9. adım: Otomatik etiketlemenin açık olduğunu doğrula**
- **Amaç.** Her reklam tıklamasının, Google'ın bir dönüşümü reklama bağlamak için kullandığı gclid'i taşıdığından emin olmak. Bu olmadan etiketlenmiş dönüşümler reklama atfedilemez.
- **Yap.** Kullanıcıdan Google Ads'te Yönetici simgesine, sonra Hesap ayarları'na, sonra Otomatik etiketleme bölümüne tıklamasını ve reklamdan tıklanan adresin etiketlenmesini sağlayan kutunun işaretli olduğunu doğrulamasını iste. İşaretli değilse işaretlesin ve Kaydet'e tıklasın.
- **Beklenen.** Kutu işaretli. Kendi reklamlarından birine tıklayınca `?gclid=` içeren bir adrese varılır.
- **Hata olursa.** Kutu açık ama açılış adreslerinde gclid yoksa site bir yönlendirmeyle adres parametrelerini siliyordur. Aşağıdaki B bölümündeki tıklama kimliği zinciri kontrollerine ve [denetim-rehberi.md](denetim-rehberi.md) dosyasına bak.

### Gelişmiş Dönüşümler (Enhanced Conversions)

Bu kurulum dönüşümü kaydeder ama lead'in e-postasını onunla birlikte göndermez. Google'ın [Gelişmiş Dönüşümler belgesine](https://support.google.com/google-ads/answer/9888656) (İngilizce) göre özellik, e-posta, ad, adres ve telefon gibi birinci taraf müşteri verisini SHA256 ile tek yönlü karma alıp dönüşümle gönderir; web için olanı sitede olan dönüşümleri, potansiyel müşteriler için olanı (for leads) siteden gelen lead'in site dışında kapanan satışını ölçer. Ücretsiz sonraki adım tarayıcı tarafıdır: dönüşüm işleminde Gelişmiş Dönüşümleri aç ve kullanıcı tarafından sağlanan veriyi GTM'de (otomatik algılama, CSS seçici veya dataLayer değişkeni) ya da Google etiketinde sağla. Etiketle aynı engelleyici ve çerez kayıplarına uğrar. Tarayıcının e-postayı engelleyiciler veya iframe'ler yüzünden göremediği yerde alternatif sunucu tarafı yollardır (bir yükleyici, yönetilen bir araç veya kendi arka ucundan gönderim); eşleşme kalitesi hesap için önemliyse [sunucu-tarafi.md](sunucu-tarafi.md) dosyasına bak.

Türkiye notları:

- **Telefon biçimi.** Telefonu karma almadan önce ülke koduyla uluslararası biçime getir (`+905XXXXXXXXX`); başındaki `0`'lı yerel yazım (`05XX...`) ve boşluklar eşleşmeyi bozar. E-postayı küçük harfe çevir ve boşlukları kırp.
- **Kişisel veri.** Karma alınmış e-posta ve telefon kişisel veridir; yalnız reklam onayı veren ziyaretçiler için gönder ve aydınlatma metninde ele al (SKILL.md, KVKK bölümü; ayrıntı `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`, hukuki tavsiye değildir).

### E-ticaret: satın alma dönüşümü

Lead kurulumu yukarıdakidir; satın almada üç fark var.

- **Değer ve para birimi.** Satın alma dönüşümünde değer ve para birimi her siparişle gönderilir. Türkiye'de `'currency': 'TRY'`, tutar sayı olarak (`1249.90`; "1.249,90 TL" değil). Google'ın [dönüşüm değerleri belgesine](https://support.google.com/google-ads/answer/13064032) (İngilizce) göre hesap para biriminden farklı bir para birimiyle bildirilen değerler raporlarda günlük ortalama kurla hesabın para birimine çevrilir; bu yüzden para birimini her zaman açıkça gönder. KDV ve kargonun dâhil olup olmadığına bir kez karar ver ve her göndericide aynı tut.
- **İşlem kimliği.** Sipariş numarasını `transaction_id` olarak gönder; Google Ads aynı işlem kimliğiyle gelen yinelenen dönüşümleri ayıklar ([işlem kimliği belgesi](https://support.google.com/google-ads/answer/6386790), İngilizce). Boş kimlik gönderme.
- **Ödeme onayı.** Satın almayı PayTR veya iyzico ödemeyi onayladıktan sonra say; teşekkür sayfasına varış onay değildir (SKILL.md, "Türkiye'de satın alma"; [donusum-anlari.md](donusum-anlari.md), 4.1). Havale/EFT ve kapıda ödemede sipariş anında sayıyorsan, gelmeyen ödemeleri ve reddedilen kapıda ödemeleri aşağıdaki dönüşüm düzeltmeleriyle geri al.

**Dönüşüm düzeltmeleri (iadeler ve iptaller).** Google'ın [dönüşüm düzeltmeleri belgesine](https://support.google.com/google-ads/answer/7686280) (İngilizce) göre bir dönüşümün değeri yeniden belirtilebilir (restate; kısmi iade) veya dönüşüm tamamen geri çekilebilir (retract; tam iade, gelmeyen havale, reddedilen kapıda ödeme). Düzeltmeler 54 gün içinde yapılabilir; otomatik teklifin kullanacağı düzeltmeler için dönüşümün ilk kaydından sonra 7 gün vardır ve belge düzeltmeyi asıl dönüşümden en az 24 saat sonra yüklemeyi önerir. Tanımlayıcı olarak sipariş numarası (işlem kimliği) önerilir; olmuyorsa gclid ile dönüşüm zamanı kullanılır, asıl dönüşüm gbraid ile geldiyse yalnız sipariş numarası işe yarar. Geri çekilmiş bir dönüşüm bir daha düzeltilemez ve bu denemede hata mesajı da çıkmaz. Altyapı ayrıntıları ve kim neyi geri alır: [e-ticaret-altyapilari.md](e-ticaret-altyapilari.md).

### Doğrulama

Yalnız gözlenebilir kontroller, sırayla:

1. **Tag Assistant.** tagassistant.google.com'u aç, siteye bağlan, çerez bandında onay ver, bir test gönder ve Google Ads dönüşüm etiketinin algılama olayında tetiklendiğini doğrula.
2. **Durum sütunu.** Hedefler, Dönüşümler, Özet'te işlem önce "Doğrulanmamış" görünür. Orijinal pakete göre bu 48 saate kadar (bazen 72) normaldir; sonra "Dönüşümler kaydediliyor" (Recording conversions) durumuna geçmelidir. Bundan sonra "Yakın zamanda dönüşüm yok" (No recent conversions) yine sağlıklı ama sessiz bir etiket demektir. Durum adları arayüzde değişebilir; ekranda görüneni aşağıdaki tabloyla eşleştir.
3. **Sorun giderme bağlantısı.** Takılı bir "Doğrulanmamış" veya "Etiket etkin değil" (Tag inactive) durumunun üzerine gelince siteye karşı Tag Assistant'ı başlatan bir sorun giderme bağlantısı çıkar ([Tag Assistant ile sorun giderme](https://support.google.com/google-ads/answer/10989978), İngilizce). En kötüsünü varsaymadan önce onu kullan.
4. **Gerçek reklam tıklaması testi.** Web sitesi dönüşümleri yalnız bir reklam tıklamasından sonra sayılır. Çıplak bir test gönderimi etiketin tetiklendiğini kanıtlar ama dönüşüm olarak görünmez. Canlı bir reklama tıkla, gönder, ertesi gün kontrol et.
5. **3 gün kuralı.** Bitişi 3 günden yakın bir rapor aralığına asla hüküm verme. Dönüşümler tıklama tarihine işlenir ve geç gelmeye devam eder; yakın tarihli toplamlar her zaman geriye dönük büyür.
6. **Yineleme taraması.** Özet tablosunda bu gerçek eylem için yalnız 1 Birincil (Primary) dönüşüm işlemi olduğunu doğrula. Aynı form için içe aktarılmış bir GA4 önemli etkinliği de Birincil'se birini İkincil'e (Secondary) indir; yoksa teklif her lead'i iki kez sayar (ayrıntı aşağıda B bölümünde). Türk altyapılarında panel entegrasyonunun da ayrı bir satın alma dönüşümü gönderip göndermediğine bak.
7. **Beklentiyi kur.** Kusursuz bir tarayıcı tarafı kurulum bile kitleye göre genellikle dönüşümlerin %10-30'unu reklam engelleyicilere, Safari çerez sınırlarına ve cihazlar arası yolculuklara (telefonda tıklanıp dizüstünde dönüşülen) kaybeder. Bu açık bir hata değil, ortamdan gelir. Çerez bandında onay vermeyenler bunun üstüne eklenir ve hiçbir yöntemle kurtarılmaz. Bkz. [rakam-farklari.md](rakam-farklari.md).

### Sık arızalar

Kurulumdan sonra ters giden her şey için (Doğrulanmamış'ta takılı durumlar, Etiket etkin değil tarihleri, çift sayım, dönüşümleri öldüren onay modu, gclid'in silinmesi) aşağıdaki B bölümündeki arıza kataloğunu izle.

## B bölümü: teşhis referansı

Orijinal paket bu bölümü Ağustos 2026'da Google Ads Yardım belgelerinden, uygulayıcı bloglarından (Analytics Mania, Adalysis, Adnan Agic, PPC Land, Cometly, TagFly, Elevar, ConversionTracking.io) ve topluluk tartışmalarından derledi. Resmî belgeyle doğrulanmış maddelerde adres satır içinde verilmiştir; geri kalanlar uygulayıcı bilgisidir, güncel resmî belgeyle kontrol et.

**Düzeltme dosyaları.** Sıfırdan kurulum adımları yukarıdaki A bölümündedir. Eksik veya yanlış tetikleyiciler genellikle bu skill'in test edilmiş dosyalarıyla düzeltilir: `../assets/snippets/`, `../assets/gtm-recipes/`; bunları `../scripts/build_recipe.py` birleştirir ve kimlikleri ekler.

### B.1: Teşhis ekranları (önce bunlara, bu sırayla bak)

#### 1.1 Dönüşüm işlemi durumu - Hedefler > Dönüşümler > Özet

Her dönüşüm işleminin "Durum" sütunu en değerli tek teşhis sinyalidir. Tanımlar Google'ın [durum sorun gidericisine](https://support.google.com/google-ads/troubleshooter/13455130) (İngilizce) ve orijinal pakete dayanır:

| Durum | Anlamı | Sonuç |
|---|---|---|
| **Doğrulanmamış** (Unverified) | Google bu işlem için etiketin tetiklendiğini hiç görmedi. Kurulumdan sonraki birkaç saat (48 saate kadar) normaldir; günlerce sürüyorsa etiket hiç kurulmamıştır, yanlış kimlik veya etiket taşır ya da kimsenin gitmediği bir sayfada tetiklenir | Bozuk kurulum: etiket bir kez bile tetiklenmedi |
| **Dönüşümler kaydediliyor** (Recording conversions) | Etiket görüldü ve son 7 günde dönüşüm kaydedildi | Sağlıklı |
| **Yakın zamanda dönüşüm yok** (No recent conversions) | Etiket algılanıyor ama son 7 günde sıfır dönüşüm | Etiket çalışıyor; ya gerçekten dönüşüm olmadı, ya hacim düşük ya da olay kodunun olduğu sayfaya ulaşılamıyor. Bozuk olduğu kesin değil |
| **Etiket etkin değil** / **Etkin değil** (Tag inactive / Inactive) | Google etiketi artık görmüyor VE 7 gündür dönüşüm yok. Arayüz son algılanma ve son dönüşüm tarihini gösterir | Etiket belli bir tarihte kaldırıldı veya bozuldu; site yenilemeleri, GTM yayımları, eklenti güncellemeleriyle ilişkilendir |
| **Dikkat gerekiyor** (Needs attention) | Etkin ama hataları var (çoğu zaman Gelişmiş Dönüşümler veri sorunları) | Kısmen çalışıyor; Teşhis'i aç |
| **Kaldırıldı** (Removed) | Dönüşüm işlemi hesapta silindi veya devre dışı bırakıldı | İşlemi yeniden etkinleştir |

**Yukarıdaki tablonun kaçırdığı üç durum daha.** Her biri yukarıdakilerden farklı bir şey söyler:

- **Yanlış yapılandırılmış** (Misconfigured). Bir kurulum hatası veya bozuk bir etiket yüzünden dönüşümler *tamamen* kaydedilmez oldu. En acil durum budur ve Doğrulanmamış ile aynı değildir: Doğrulanmamış hiç görülmedi, Yanlış yapılandırılmış çalışıyordu ve artık çalışmıyor demektir.
- **Dönüşüm bekleniyor** (Awaiting conversions). 7 gündür dönüşüm yok; işlem 48 saatten kısa süre önce oluşturulduysa, kampanyalar duraklatıldıysa veya trafik bir dönüşüm üretemeyecek kadar azsa beklenir. Kampanyaların çalışıp çalışmadığına bakmadan bundan etiket sorunu teşhisi koyma.
- **Kaldırıldı (silindi veya arşivlendi).** Yukarıdaki devre dışı "Kaldırıldı" satırından farklıdır: işlem elle silinmiş veya arşivlenmiştir. Hiçbir şey bozuk değildir; biri bunu bilerek yaptı, belki önceki bir ajans. Yeniden oluşturmadan önce sor.

Orijinal pakete göre Google bu yeni durum adlarını bazı eski adların yerine kullanmaya başladı; hangi adların görüneceği hesaba göre değişebilir. Kullanıcının ekranında gördüğü adı sor.

Bunlardan ayrı olarak Etiket Teşhisi (Tag Diagnostics) etiketleri mükemmel / iyi / dikkat gerekiyor / acil diye derecelendirir ve Gelişmiş Dönüşümler için üç ayrı teşhis raporu vardır (web etiketi, web API'si ve potansiyel müşteriler). "Teşhis bir sorun var diyor" diyen kullanıcı bunlardan herhangi birini kastediyor olabilir; yorumlamadan önce hangi ekrana baktığını sor.

Etiket etkin değil durumundaki **son algılanma tarihi** bozulmayı tarihler; "o tarihte sitede, GTM'de veya eklentilerde ne değişti?" diye sor. Türkiye'de listeye ödeme kuruluşu veya altyapı teması değişikliğini ve çerez bandı kurulumunu da ekle.

#### 1.2 Yerleşik sorun giderme akışı / Tag Assistant
"Doğrulanmamış", "Etiket etkin değil" veya "Dikkat gerekiyor" durumunun üzerine gelince Google Tag Assistant'ı (tagassistant.google.com) başlatan bir **Sorun gider** bağlantısı çıkar.

#### 1.3 Teşhis sekmesi (Gelişmiş Dönüşümler)
Hedefler > Özet > Teşhis: Mükemmel / İyi / Dikkat gerekiyor / Yakın tarihli veri yok / Acil derecelendirmesi, ayrıca uyarılar (eksik user_data alanları, biçim hataları, düşük eşleşme oranı).

#### 1.4 Otomatik etiketleme ayarı
Yönetici > Hesap ayarları > Otomatik etiketleme: gclid atfı ve her türlü çevrimdışı veya CRM aktarımı için AÇIK olmalı.

#### 1.5 Diğer hesap düzeyi ekranlar
- "Google etiketinizi yönetin" (Maintain your Google tag): "web sitesi yönlendirmeleri tıklama verilerini kaybediyor" uyarısını gösterir.
- Dönüşüm işlemi ayarları: sayım (Bir/Her biri), tıklama sonrası dönüşüm penceresi, atıf modeli, Birincil/İkincil. Google'ın [dönüşüm pencereleri belgesine](https://support.google.com/google-ads/answer/3123169) (İngilizce) göre tıklama penceresinin varsayılanı 30 gündür; dönüşüm kaynağına göre 90 güne kadar ayarlanabilir.
- Kampanya tablolarında Segment > Dönüşümler > Dönüşüm işlemi: sayıları HANGİ işlemin ürettiğini gösterir (çift sayımı yakalar).
- "Dönüşüm zamanına göre" (by conv. time) sütunları: dönüşümler aksi hâlde dönüşüm tarihine değil tıklama tarihine göre raporlanır.

### B.2: Etiketin anatomisi

#### 2.1 Google etiketi (gtag.js)
```html
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-XXXXXXXXXX"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'AW-XXXXXXXXXX');
</script>
```
Kimlikler: `AW-` Google Ads, `G-` GA4, `GTM-` kapsayıcı, `DC-` Floodlight. Yalnız `G-`/`GTM-` olan bir sayfa, Ads dönüşümleri GTM üzerinden çalışıyorsa yine çalışıyor olabilir; eksik demeden önce kapsayıcının içeriğine bak.

#### 2.2 Olay kodu
```html
gtag('event', 'conversion', {'send_to': 'AW-XXXXXXXXXX/AbCdEfGhIj0123456789', 'value': 1249.90, 'currency': 'TRY', 'transaction_id': 'SIPARIS-10045'});
```
`send_to` = `AW-DÖNÜŞÜM_KİMLİĞİ/DÖNÜŞÜM_ETİKETİ`. Lead dönüşümünde `value` ve `transaction_id` atlanabilir. Google "sayfa yükleme" (teşekkür sayfası) veya "tıklama" (`gtag_report_conversion(url)`) türevleri sunar.

#### 2.3 GTM kalıbı
Başlıkta `GTM-XXXXXXX` kodu + noscript iframe. İçinde: bir Google Ads Dönüşüm İzleme etiketi (kimlik + etiket) ve Tüm Sayfalar'da bir Conversion Linker etiketi.

#### 2.4 Bir dönüşümün tetiklendiğini kanıtlayan ağ istekleri
- Klasik istek: `googleadservices.com/pagead/conversion/{ID}/?...label={LABEL}`
- Onaya duyarlı yollar: `google.com/pagead/1p-conversion/...` ve `.../ccm/collect`
- `gcs` parametresi onay durumunu taşır (`G111` verildi, `G100` reddedildi); `gcd` Consent Mode v2 durumudur. İstekte `gcs=G100`, dönüşümün en iyi ihtimalle modellendiği, kaydedilmediği anlamına gelir.

#### 2.5 gclid'in yaşam döngüsü
1. Otomatik etiketleme tıklama anında `?gclid=` ekler (iOS ve gizlilik bağlamlarında `gbraid`/`wbraid`).
2. gclid, etiketli sayfaya kadar her yönlendirmeden sağ çıkmalıdır.
3. Google etiketi / Conversion Linker onu birinci taraf çerezlerde saklar: `_gcl_aw` (gclid), `_gcl_gb` (wbraid/gbraid), `_gcl_dc` (dclid). Linker TÜM sayfalarda, dönüşüm etiketlerinden önce tetiklenmelidir. Bu çerezler reklam çerezidir; onay yoksa yazılmaz.
4. Olay kodu çerezi okur ve istekle birlikte gönderir.
5. Çevrimdışı aktarımda Google, tıklamadan 90 günden sonra yüklenen dönüşümleri içe aktarmaz ([GCLID ile çevrimdışı dönüşümler](https://support.google.com/google-ads/answer/7012522), İngilizce). Dönüşüm ayrıca işlemin tıklama penceresine (varsayılan 30 gün) düşmelidir.

Zincir testi: `acilissayfasi?gclid=TEST123` adresini ziyaret et → yönlendirmelerden sağ çıktığını doğrula → çerezlerde TEST123 içeren `_gcl_aw` var mı bak (çerez bandında onay verdikten sonra) → formu gönder → Ağ sekmesinde dönüşüm isteğini ara.

### B.3: Arıza kataloğu

Yaygınlık etiketleri (ÇOK YAYGIN, YAYGIN, ARA SIRA, NADİR) orijinal paketin uygulayıcı derlemesinden gelir.

#### A kategorisi - Etiket eksik veya hiç tetiklenmiyor
- **A1. Etiket hiç kurulmamış / yanlış sayfalarda** (ÇOK YAYGIN): durum Doğrulanmamış'ta takılı; harcama var, hiç dönüşüm yok. Açılış VE teşekkür sayfası kaynağında `AW-`/`GTM-` ara.
- **A2. Yenileme, taşıma, tema veya eklenti güncellemesinde etiket kaldırılmış** (ÇOK YAYGIN): Kaydediliyor'du, şimdi Etiket etkin değil; dönüşümler bir tarihte düz çizgiye iner. Son algılanma tarihini yayımlarla ilişkilendir. Türk altyapılarında tema değişikliği veya panelde entegrasyon alanının boşaltılması aynı izi bırakır.
- **A3. GTM değişiklikleri hiç yayımlanmamış** (ÇOK YAYGIN): etiketler yalnız yayımlanmamış bir çalışma alanı taslağında var. GTM Sürümler'e bak.
- **A4. Yanlış Dönüşüm Kimliği veya Etiketi** (YAYGIN): GTM Önizleme etiketin tetiklendiğini gösterir, Ads hiçbir şey kaydetmez. GTM'deki değerleri işlemin Etiket kurulumu ekranıyla karakter karakter karşılaştır.
- **A5. Yanlış hesabın etiketi / MCC karışıklığı** (ARA SIRA, ajanslara özgü): dönüşümler önceki bir ajansın hesabına düşer veya MCC hesaplar arası takip çakışır. Sayfadaki AW- kimliğini hesabın dönüşüm takip kimliğiyle karşılaştır.
- **A6. Etiketi engelleyen performans/önbellek katmanları** (ARA SIRA): Cloudflare Rocket Loader/APO, WP Rocket JS geciktirme, CSP engelleri. Konsol hataları; googletagmanager.com'a istek yok.

#### B kategorisi - Etiket tetikleniyor ama dönüşüm anı kaçıyor (lead denetimlerinin kalbi)
- **B1. GTM Form Gönderimi tetikleyicisi tetiklenmiyor** (ÇOK YAYGIN): standart gönderim olayı olmayan AJAX formlar, yanlış ayarlanmış doğrulama/koşullar, bozuk dataLayer. Düzeltme: teşekkür sayfası görüntüleme, başarı mesajında Öğe Görünürlüğü, platform geri çağrısı veya dataLayer gönderimi.
- **B2. Form farklı kaynaklı bir iframe içinde** (ÇOK YAYGIN): Typeform, Calendly, HubSpot, Jotform. Üst sayfadaki GTM gönderimleri göremez; iframe üst sayfanın `_gcl_aw` çerezini göremez. Düzeltme: postMessage dinleyicileri, sağlayıcının birinci taraf teşekkür sayfasına yönlendirmesi ya da gclid'i gizli alana yakalayıp sunucu tarafı aktarım.
- **B3. Dönüşüm, istek tamamlanmadan yönlenen bir sayfada tetikleniyor** (YAYGIN): tarayıcı isteği yolda öldürür. Düzeltme: teşekkür sayfasında tetikleme veya gtag_report_conversion geri çağrısı. Türkiye'de ödeme sayfasındaki "Öde" düğmesinde tetiklenen etiket hem bu sorunu yaşar hem de onaylanmamış ödemeleri sayar.
- **B4. Teşekkür sayfası adresi değişmiş / tetikleyici uyuşmuyor** (ÇOK YAYGIN): tetikleyici `/tesekkurler` ile eşleşiyor, sayfa `/tesekkur` olmuş; sondaki eğik çizgi veya sorgu dizesi "eşittir" koşullarını bozuyor.
- **B5. Hiç teşekkür sayfası yok, sayfa içi başarı mesajı** (YAYGIN): Öğe Görünürlüğü tetikleyicisi veya sağlayıcı geri çağrısı gerekir.
- **B6. Fazla sayım: yanlış sayfa / her görüntülemede / çift kurulum** (YAYGIN): kod her sayfada; teşekkür sayfası yenilemesi yeniden sayıyor (sayım = Her biri); hem elle yazılmış gtag HEM GTM etiketi tetikleniyor; web sitesi etiketi VE içe aktarılmış GA4 önemli etkinliği ikisi de Birincil. Türkiye'de ek olarak: altyapı paneli entegrasyonu + GTM etiketi, ve 3D Secure dönüşünde POST'la yeniden yüklenen teşekkür sayfası ([donusum-anlari.md](donusum-anlari.md), 4.2).

#### C kategorisi - Tıklama kimliği / atıf zinciri kopuk
- **C1. Otomatik etiketleme kapalı** (YAYGIN): etiket doğrulanmış, dönüşümler sıfıra yakın; açılış adreslerinde gclid yok; GA4 Ads trafiğini organik gösteriyor.
- **C2. gclid yönlendirmelerde siliniyor** (ÇOK YAYGIN, görünmez): http→https, www'suz→www, sondaki eğik çizgi, coğrafi yönlendirmeler, kısaltıcılar. Test: `curl -IL "https://acilissayfasi?gclid=TEST123"` ve her adımı izle. Düzeltme: reklamlarda son adresi kullan veya sorgu dizelerini aktar (Apache QSA, Nginx `$is_args$args`).
- **C3. Conversion Linker eksik** (GTM kurulumlarında YAYGIN): `_gcl_aw` çerezi yok; özellikle Safari'de ağır eksik sayım.
- **C4. Alan adları arası yolculuk** (YAYGIN): `_gcl_aw` ilk alan adına bağlıdır. Düzeltme: Linker'ın alan adları arası bağlantısı veya gclid'i adreste taşımak. Ödeme kuruluşunun barındırdığı ödeme sayfasında satın alma etiketini kendi alan adındaki onaylanmış sayfaya veya sunucuya taşı.
- **C5. gclid bozulmuş** (NADİR): CMS veya betikler gclid'i küçük harfe çeviriyor veya kesiyor; Google bunu farklı bir kimlik sayar.
- **C6. Test yolunda reklam tıklaması yok** (YAYGIN yanlış alarm): web sitesi dönüşümleri yalnız reklam tıklamasından sonra sayılır. Doğrudan test gönderimleri Ads'te hiç görünmez.

#### D kategorisi - Onay ve gizlilik
- **D1. Consent Mode yanlış yapılandırılmış** (çerez bandı kuran sitelerde ÇOK YAYGIN): bant (CMP) kurulduktan sonra dönüşümler belirgin biçimde düşer (orijinal paket AEA/Birleşik Krallık deneyiminde %30-90 aktarır); bant, kabulden sonra `ad_storage`/`ad_user_data` değerlerini hiç "granted" yapmıyordur. Doğrula: Tag Assistant Onay (Consent) sekmesi; kabulden sonra da süren `gcs=G100`. Orijinal pakete göre Google'ın `ad_user_data` ve `ad_personalization` şartı AEA trafiği içindir (kapsamı güncel Google belgesinden kontrol et); Türkiye AEA'da değildir, ama Türkiye'de onay şartı KVKK'dan gelir, bu yüzden onay kurulumu yine gereklidir (SKILL.md, KVKK bölümü; `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`, hukuki tavsiye değildir). Consent Mode kurulumu `pazarlama:analitik` → `references/gtm-kurulumu.md`.
- **D2. Onay reddi trafiği + modelleme boşlukları**: reddedilen dönüşümler düşer veya modellenir; Ads ve GA4 ayrı ayrı modeller. Adres aktarımı (`url_passthrough: true`) kısmen kurtarır; Türkiye'de açmadan önce hukukçuya danış.
- **D3. Reklam engelleyici / ITP taban kaybı** (HER ZAMAN VAR): kitleye göre genellikle %10-30 istemci tarafında hiç takip edilmez. Gelişmiş Dönüşümler / sunucu tarafı ile hafiflet.

#### E kategorisi - Hesap yapılandırması
- **E1. İşlem İkincil'e ayarlı** (ÇOK YAYGIN karışıklık): yalnız "Tüm dönüşümler"de sayılır, "Dönüşümler"de sayılmaz; Akıllı Teklif'i yönlendirmez. Tersi: aynı olay için iki Birincil = çift sayım.
- **E2. Dönüşüm penceresi çok kısa / gecikme yanlış okunuyor** (YAYGIN): dönüşümler tıklama tarihine geriye yazılır; yakın günler geriye dönük dolar; işlem saatlerden 72 saate kadar sürer (gbraid/wbraid); GA4 aktarımları +1-2 gün. Son 3 güne hüküm verme.
- **E3. Her biri ile Bir** (YAYGIN): lead'ler Bir olmalı; satın almalar Her biri olur ama yinelemeler işlem kimliğiyle ayıklanmalı.
- **E4. Kampanya düzeyi hedef dışlamaları**: kampanya, işlemi dışlayan özel hedefler kullanıyor.

#### F kategorisi - GA4'ten aktarılan dönüşümler
- **F1. GA4 önemli etkinliği aktarılmamış** (ÇOK YAYGIN): önemli etkinlik olarak işaretlenmemiş, hiç aktarılmamış, hesaplar bağlı değil veya veri paylaşımı kapalı. Aktarım yalnız ileriye doğru sayar.
- **F2. GA4 ve Ads rakamları "tutmuyor"** (SÜREKLİ, hata değil): tıklama tarihi ile olay tarihi, ikisi de Birincil olunca çift sayım, farklı atıf modelleri, Ads'in görüntüleme sonrası ve cihazlar arası sayması, ayrı onay modellemesi, gecikme, saat dilimi. %10-30 ayrışma normaldir. Her işlem için TEK bir doğru kaynak seç; diğerini İkincil'e indir. Ayrıntı [rakam-farklari.md](rakam-farklari.md).

#### G kategorisi - Çevrimdışı / CRM aktarımları ve Gelişmiş Dönüşümler
- **G1. Yükleme hataları**: "tanımlayıcılar çok eski" (tıklamadan 90 günden sonra), "tıklama çok yeni" (yaklaşık 6 saat bekle), "geçersiz dönüşüm zamanı" (saat dilimi hataları; Türkiye saatini `+03:00` ile açıkça yaz), "bilinmeyen tıklama" (bozuk gclid, Excel bozması, yanlış hesap, tıklama anında otomatik etiketleme kapalı), "dönüşüm işlemi bulunamadı" (kaynağı tıklamalardan içe aktarma olmalı), karma alınmamış veya kötü biçimlenmiş kullanıcı verisi (küçük harfli e-postalar, E.164 telefonlar, SHA-256). Google'ın yardım sayfalarına göre çevrimdışı dönüşüm ve potansiyel müşteriler için gelişmiş dönüşüm yüklemeleri Data Manager API'ye taşınıyor; yükleme yolunu kurmadan önce [güncel belgeye](https://support.google.com/google-ads/answer/7012522) bak.
- **G2. gclid CRM'e hiç yakalanmamış** (ÇOK YAYGIN kök arıza): gizli alan yok, ya da yalnız adresten okunuyor (çok sayfalı yolculuklarda kaybolur; `_gcl_aw` çerezinden oku), çok adımlı formlar onu düşürüyor. gclid'i CRM'de saklamak da kişisel veri işlemedir; aydınlatma metninde ele al.
- **G3. Web için Gelişmiş Dönüşümler user_data sağlamıyor** (YAYGIN): özellik açık ama user_data eşlemesi yok; bozuk CSS seçiciler; biçim hataları. Tag Assistant'ın istekte karma alınmış `em`/`pn` gösterdiğini doğrula.
- **G4. Potansiyel müşteriler için Gelişmiş Dönüşümler yanlış yapılandırılmış** (YAYGIN): etiket gönderim anında karma alınmış e-posta/telefonu yakalamalı; sonra aynı biçimde normalize edilmiş tanımlayıcılar yüklenmeli. Arıza noktaları: koşullar kabul edilmemiş, yanlış işlem kaynağı, normalize edilmemiş yüklemeler.
- **G5. Potansiyel müşteri formu öğeleri (Google'da barındırılan)**: dönüşümler kendiliğinden sayılır; webhook veya CRM entegrasyonu teslim etmedikçe lead'ler Ads'te 30 gün kalır. Web sitesi etiketleri bunlar için önemsizdir.

#### H kategorisi - Telefon araması dönüşümleri
Google yönlendirme numarası veya web sitesi arama dönüşümleri (numara değiştirme). Arızalar: numara görsel olarak gömülü veya farklı biçimde yazılmış, bu yüzden değişim başarısız (Türkiye'de `0 (212) ...`, `0212 ...`, `+90 212 ...` gibi farklı yazımlar); çağrı takip araçları Google'ın kodundan sonra numarayı değiştiriyor; asgari arama süresi filtreleri. Google yönlendirme numaralarının Türkiye'de kullanılabilir olup olmadığını güncel Google belgesinden kontrol et. WhatsApp tıklaması için evrensel kalıplar ve [donusum-anlari.md](donusum-anlari.md).

### B.4: Yaygınlık sıralaması
1. Etiket/tetikleyici gerçek form akışında hiç tetiklenmiyor (B1/B2/B4)
2. Site değişikliklerinden sonra etiket kaldırılmış veya GTM yayımlanmamış (A2/A3)
3. İkincil ve Birincil / sütunun yanlış okunması (E1)
4. Çerez bandı sonrası Consent Mode yanlış yapılandırması (D1)
5. gclid zinciri kopuk (C1-C3)
6. Yanlış kimlik/etiket veya yanlış hesap (A4/A5)
7. GA4 aktarımı karışıklığı ve uyuşmazlık paniği (F1/F2)
8. Zamanlama yanlış okumaları (E2)
9. Çift sayım (B6)
10. Çevrimdışı / Gelişmiş Dönüşüm aktarım arızaları (G1-G4); hacmi düşük, vaka başına karmaşıklığı en yüksek

### B.5: Önerilen denetim sırası
1. Önce hesap ekranları: durumlar + son algılanma tarihleri; Birincil/İkincil; sayımlar; pencereler; otomatik etiketleme; kampanya hedefleri; Teşhis; işleme göre segment
2. Tarih ilişkilendirmesi: düz çizgi tarihi ile yayımlar / GTM sürümleri / çerez bandı kurulumları / ödeme veya altyapı değişiklikleri
3. Sayfa kaynağı: açılış + teşekkür sayfalarında AW-/GTM-; yinelemeler; onay varsayılanları; altyapı paneli entegrasyonları
4. Canlı yürüyüş: `?gclid=TEST` → yönlendirmeden sağ çıkma → (onaydan sonra) `_gcl_aw` → gönderim → dönüşüm isteği + gcs değeri; Tag Assistant
5. Atıf arka ucu: GA4 bağlantısı/aktarımı; CRM'de gclid yakalama; yükleme hataları; Gelişmiş Dönüşüm teşhisi
6. Ancak ondan sonra "takip sağlam, kampanya dönüşüm getirmiyor" sonucuna var

Ana kaynaklar (orijinal paketin listesi, İngilizce): support.google.com/google-ads (yanıtlar 7548399, 15629968, 13321563, 11956168, 15713840, 10989978), analyticsmania.com (28 neden; form tetikleyicileri; conversion linker), adalysis.com en sık 10 hata, adnanagic.com gclid yönlendirmeleri, ppc.land consent mode v2 uygulaması, nicelookingdata.com GA4 ve Ads, conversiontracking.io iframe'ler, cometly.com, tagfly.io, freak.marketing etkin olmayan etiketler, playhouse.digital gclid gizli alanı, pemavor.com çevrimdışı aktarımlar. Türkiye uyarlamasında eklenen resmî Google belgeleri yukarıda satır içinde verilmiştir.
