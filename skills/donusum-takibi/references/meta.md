# Meta (Facebook ve Instagram)

## A bölümü: sıfırdan kurulum

İçindekiler:
1. Veri kümesini oluştur ve Piksel Kimliğini al
2. Temel kodu kur (GTM yolu veya doğrudan yapıştırma)
3. Lead olayını dönüşüm anında tetikle (e-ticarette Purchase)
4. Test Etkinlikleri ile test et
5. Etkinlik Eşleştirme Kalitesi ve Conversions API (dürüst tavan)
6. Doğrulama ve sık arızalar

Bu rehber nasıl kullanılır: Kullanıcının Meta hesabına genellikle giriş yapamazsın; bu yüzden reklam hesabı adımları yönlendirmeyle yürür. Kullanıcıya tam tıklamaları ver ve ne gördüğünü bildirmesini iste. Web sitesi ve GTM adımlarını erişimin varsa çoğu zaman kendin yapabilirsin. Arayüz adları Türkçe arayüze göre yaklaşık karşılıklarıyla, gerektiğinde İngilizcesi parantezde verilmiştir; kullanıcının ekranı farklıysa yolu sırayla izle ve ne gördüğünü sor.

Terimler: Meta piksel kapsayıcısının adını değiştirdi. Eskiden "bir piksel" denen şey artık Etkinlik Yöneticisi'nde (Events Manager) bir veri kümesinin (dataset) içinde yaşar. Web sitesi etiketinin adı hâlâ Meta Pixel'dir ve kimlik aynı biçimde çalışır; Veri Kümesi Kimliği ile Piksel Kimliği'ni aynı sayı olarak düşün.

Türkiye'de bir şart her adımın önünde durur: **Meta Pixel, ziyaretçi çerez bandında reklam çerezlerine onay vermeden çalışmamalı** (SKILL.md, KVKK bölümü; ayrıntı `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`, hukuki tavsiye değildir). GTM'de Google dışı etiketlerin yerleşik onay kontrolü yoktur; aşağıdaki etiketlere "ek onay kontrolü" olarak `ad_storage` ekle veya bandın kendi tetikleyicisine bağla.

### 1. Veri kümesini oluştur

**1. adım: Etkinlik Yöneticisi'ni aç**
- Amaç. Kullanıcıyı veri kümelerinin oluşturulduğu ve listelendiği ekrana götürmek.
- Yap. Kullanıcıdan business.facebook.com adresine gitmesini, sol menüde Tüm araçlar'a tıklamasını ve Etkinlik Yöneticisi'ni açmasını iste. Sol üst köşede doğru işletme portföyünün seçili olduğunu doğrulasın.
- Beklenen. Boş ya da mevcut veri kümelerini listeleyen bir Veri kaynakları paneli. Kullanıcıdan orada zaten olan veri kümesi adlarını ve kimliklerini okumasını iste.
- Hata olursa. İşletme portföyü olmayan kişisel bir reklam hesabına düşerse reklam kampanyalarının sahibi olan hesabı kullanmalıdır. Bu site için zaten bir veri kümesi varsa onu kullan ve 2. adımı atla. Aynı site için ikinci bir veri kümesi oluşturmak veriyi böler ve yinelenen kurulumlara kapı açar. Türk altyapılarında panelde zaten bir Piksel Kimliği girilmişse ([e-ticaret-altyapilari.md](e-ticaret-altyapilari.md)) onun hangi veri kümesine ait olduğunu da sor.

**2. adım: Veri kümesini oluştur**
- Amaç. Olayları alan ve Piksel Kimliği'ni üreten kapsayıcıyı oluşturmak.
- Yap. Yeşil Veri bağla (Connect data) düğmesine tıkla, Web'i seç, sonra Bağla'ya tıkla. Veri kümesine web sitesinin adını ver (ör. "magaza.example.com web sitesi") ve oluşturma akışını bitir. Meta "Conversions API ve Meta Pixel" mi "Yalnız Meta Pixel" mi diye sorarsa şimdilik Yalnız Meta Pixel'i seç. Kodu doğrudan kuracağın için iş ortağı entegrasyonu tekliflerini reddet.
- Beklenen. Veri kaynakları'nda yeni bir veri kümesi.
- Hata olursa. Veri bağla düğmesi yoksa kullanıcının rolünde izin eksiktir. İşletme portföyünde Yönetme erişimi gerekir veya bir yönetici veri kümesini onun için oluşturabilir. Akış bir iş ortağı entegrasyonu ekranına zorlarsa genellikle altta bir atlama veya "elle yap" bağlantısı vardır.

**3. adım: Piksel Kimliğini al**
- Amaç. Kodların ihtiyaç duyduğu kimliği tam olarak almak.
- Yap. Yeni veri kümesini aç ve Ayarlar sekmesine tıkla. Kullanıcıdan Veri Kümesi Kimliği'ni kopyalayıp sana yapıştırmasını iste.
- Beklenen. 15-16 haneli bir sayı.
- Hata olursa. Kullanıcı kısa veya harf içeren bir şey yapıştırırsa yanlış alanı (çoğu zaman işletme kimliğini) kopyalamıştır. Veri Kümesi Kimliği Ayarlar'ın üstündedir. 2 veri kümesi varsa bir şey bağlamadan önce reklam kampanyalarının hangisine optimize ettiğini doğrula.

### 2. Temel kodu kur

Temel kod Meta'nın betiğini her sayfada yükler ve PageView kaydeder. Henüz lead kaydetmez. 1 kurulum yolu seç, asla ikisini birden değil. Çift kurulum yinelenen olayların en yaygın nedenidir. Türk altyapısının panelinde Meta Pixel alanı doluysa temel kod zaten yükleniyordur; ikinci bir temel kod ekleme.

Standart temel kod budur. YOUR_PIXEL_ID yerine (iki yerde) 3. adımdaki kimliği koy.

```html
<!-- Meta Pixel base code -->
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
<noscript><img height="1" width="1" style="display:none"
src="https://www.facebook.com/tr?id=YOUR_PIXEL_ID&ev=PageView&noscript=1"
/></noscript>
```

**4. adım: GTM ile kur (A yolu)**
- Amaç. Temel kodu Google Tag Manager üzerinden her sayfada yüklemek.
- Yap. tagmanager.google.com'da sitenin kapsayıcısını aç. Etiketler'e, sonra Yeni'ye tıkla. Adını "Meta Pixel - Temel Kod" koy. Etiket Yapılandırması'nda Özel HTML'i seç ve yukarıdaki kodu noscript bloğu olmadan yapıştır (GTM JavaScript ile eklediği için noscript kısmı orada bir şey yapmaz). Gelişmiş ayarlar, Onay ayarları altında ek onay olarak `ad_storage` iste ya da bandın onay olayına bağlı bir tetikleyici kullan. Tetikleme'de Tüm Sayfalar'ı seç. Kaydet, sonra Gönder ve Yayımla'ya tıkla.
- Beklenen. Etiketi listeleyen yeni bir yayımlanmış kapsayıcı sürümü. Onay verildikten sonra canlı sitenin herhangi bir sayfasında tarayıcının Ağ sekmesi connect.facebook.net'e bir istek gösterir; onay verilmeden göstermez.
- Hata olursa. Klasik eksik, yayımlamadan kaydetmektir. GTM Önizleme etiketi gösterir ama Gönder'e tıklanana kadar canlı site sessiz kalır. Diğeri, site temasında veya bir eklentide (ya da altyapı panelinde) zaten ikinci bir temel kodun olmasıdır; bu sonra Meta Ads Data Advisor'da (eski adı Pixel Helper) "piksel birden çok kez etkinleştirildi" olarak görünür. Tam 1 tane tut.

**5. adım: Site başlığına yapıştır (B yolu)**
- Amaç. Temel kodu GTM olmadan site genelinde yüklemek.
- Yap. Noscript dâhil kodun tamamını platformun özel kod ayarıyla sitenin genel başlık alanına yapıştır (ör. Webflow Site ayarları, Özel kod; WordPress'te bir başlık kodu eklentisi; Framer Site ayarları, Özel Kod). Her sayfada yüklenmeli, yalnız form sayfasında değil. Türkiye'de kodu doğrudan yapıştırmak onay şartını kendiliğinden karşılamaz; çerez bandının (CMP) kod engelleme özelliğiyle bağla veya bandın onay sonrası yüklediği betik olarak ekle.
- Beklenen. Herhangi bir sayfanın kaynağında doğru kimlikle `fbq('init'` görünür ve onaydan sonra Ağ sekmesi connect.facebook.net'in yüklendiğini gösterir.
- Hata olursa. Kod site geneli ayar yerine tek bir sayfanın ayarına yapıştırıldıysa teşekkür sayfaları ve diğer giriş noktaları takip edilmez. Gövdeye (body) yapıştırılan kod çalışır ama geç tetiklenir ve bazı olayları kaçırır; platform izin veriyorsa başlığa taşı.

### 3. Lead olayını dönüşüm anında tetikle

Temel kod tek başına önemli hiçbir şeyi ölçmez. `fbq('track', 'Lead')` çağrısının tam olarak form gönderildiği anda çalışması gerekir.

Özel bir ad değil, standart Lead olayını kullan. Meta ilk kez görülen özel olay adlarını hesap sahibi onaylayana kadar engellenmiş olarak bekletir ve özel adların kampanyaların optimize edebilmesi için ek bir özel dönüşüm sarmalayıcısına ihtiyacı vardır. Lead her yerde hemen çalışır. Meta'nın [standart olaylar listesi](https://developers.facebook.com/docs/meta-pixel/reference) (İngilizce) Lead, Contact, Schedule, CompleteRegistration, Purchase, AddToCart, InitiateCheckout ve ViewContent gibi olayları içerir; WhatsApp düğmesi tıklaması için standart `Contact` olayını, randevu için `Schedule` olayını değerlendir (`pazarlama:analitik` ile aynı anlamda). Bu skill, her form aracını izleyip gerçek gönderim anında standart bir dataLayer olayı gönderen algılama kodları taşır. Standart adlar [`../assets/gtm-recipes/event-map.json`](../assets/gtm-recipes/event-map.json) ve [`../assets/snippets/README.md`](../assets/snippets/README.md) içindedir. Örneğin Typeform kodu `typeform_form_submitted` gönderir. Önce kullanıcının form aracı için algılama kodunu veya GTM tarifini kur, sonra o olayı aşağıdaki 2 adımdan biriyle Meta'ya bağla.

**6. adım: GTM ile, bir Özel Olay tetikleyicisi ve bir Lead etiketi**
- Amaç. Standart dataLayer olayı her göründüğünde Lead olayını tetiklemek.
- Yap. GTM'de Tetikleyiciler'e, sonra Yeni'ye tıkla. Özel Olay'ı seç ve Olay adını aracın standart olayı yap, örneğin `typeform_form_submitted` (kendininkini `event-map.json` dosyasında bul). Tetikleyiciyi buna uygun adlandır. Sonra Etiketler'e, Yeni'ye tıkla, Özel HTML'i seç ve tam olarak bunu yapıştır. Az önce oluşturduğun tetikleyiciyi ve temel koddaki onay ayarını ekle, kaydet, Gönder ve Yayımla.

```html
<script>
  fbq('track', 'Lead');
</script>
```

- Beklenen. GTM Önizleme'de bir test form gönderimi soldaki zaman çizelgesinde standart olayı ve Tetiklenen Etiketler altında Lead etiketini gösterir.
- Hata olursa. Önizleme olayı gösteriyor ama etiket tetiklenmiyorsa tetikleyicinin Olay adı dataLayer dizesiyle karakter karakter eşleşmiyordur. Yeniden yazmak yerine `event-map.json` dosyasından kopyala. Olayın kendisi Önizleme'de hiç görünmüyorsa algılama kodu veya tarif kurulmamıştır ya da form aracı yanlış belirlenmiştir.

**7. adım: GTM olmadan: küçük bir dataLayer izleyicisi**
- Amaç. Algılama kodu olayını gönderdiğinde Lead olayını düz koddan tetiklemek.
- Yap. Bu skill'in kodları dönüşümleri `dataLayer.push` ile duyurur; bu yüzden bu sarmalayıcıyı Meta temel kodundan sonra site başlığına yapıştır. Olay adını kullanıcının aracına göre `event-map.json` dosyasından değiştir.

```html
<script>
(function () {
  var EVENT_NAME = 'typeform_form_submitted'; // your tool's event name

  window.dataLayer = window.dataLayer || [];
  var originalPush = window.dataLayer.push;
  window.dataLayer.push = function () {
    for (var i = 0; i < arguments.length; i++) {
      var entry = arguments[i];
      if (entry && entry.event === EVENT_NAME && typeof fbq === 'function') {
        fbq('track', 'Lead');
      }
    }
    return originalPush.apply(window.dataLayer, arguments);
  };
})();
</script>
```

- Beklenen. Bir test gönderiminde Ağ sekmesi `ev=Lead` içeren bir facebook.com/tr isteği gösterir.
- Hata olursa. Hiçbir şey tetiklenmiyorsa yükleme sırasını kontrol et. Bu sarmalayıcı, temel kod `fbq`'yu tanımladıktan sonra ve form gönderilmeden önce çalışmalıdır; bu yüzden 3 parçayı da (temel kod, sarmalayıcı, algılama kodu) başlıkta tut. Onay verilmediyse `fbq` tanımlı olmaz ve sarmalayıcı bilerek hiçbir şey göndermez. Lead gönderim başına iki kez tetikleniyorsa sitede hem bu sarmalayıcı hem aynı işi yapan bir GTM etiketi vardır. Birini tut.

### E-ticaret: Purchase olayı

Satın almada olay `Purchase` olur ve Meta'nın [standart olaylar belgesine](https://developers.facebook.com/docs/meta-pixel/reference) (İngilizce) göre `value` ve `currency` zorunludur (Advantage+ katalog reklamlarında ayrıca `contents` veya `content_ids`). Türkiye'de para birimi `TRY`, tutar sayı olarak; kataloğa bağlı ürün kimlikleri katalogdaki kimlik türüyle (stok kodu veya ürün kimliği) aynı olmalı. Tarayıcıdan ve sunucudan aynı satın alma gidecekse dördüncü argümanda olay kimliği taşı:

```html
<script>
  fbq('track', 'Purchase',
    { value: 1249.90, currency: 'TRY', content_ids: ['URUN-123'], content_type: 'product' },
    { eventID: 'SIPARIS-10045' });
</script>
```

Bu etiket teşekkür sayfasına varışta değil, sunucu siparişi ödendi olarak işaretlediyse ve sipariş daha önce takip edilmediyse çalışmalı (PayTR/iyzico ödeme onayı; [donusum-anlari.md](donusum-anlari.md), 4.1). Altyapının panel entegrasyonu Purchase'ı zaten gönderiyorsa bunu ekleme ([e-ticaret-altyapilari.md](e-ticaret-altyapilari.md)).

### 4. Test Etkinlikleri ile test et

**8. adım: Canlı test yap**
- Amaç. Olayların Meta'ya gerçek zamanlı ulaştığını izlemek.
- Yap. Kullanıcıdan Etkinlik Yöneticisi'ni açmasını, veri kümesini açmasını ve Test Etkinlikleri sekmesine tıklamasını iste. Formun olduğu sayfanın adresini girip açma düğmesine tıklasın. Açılan yeni sekmede çerez bandında onay versin ve formda bir test kaydı göndersin. İsterse önce, sayfada neyin tetiklendiğini gösteren bir rozet ekleyen Meta Ads Data Advisor Chrome eklentisini kursun.
- Beklenen. Sayfa yüklenirken bir PageView satırı, gönderimden birkaç saniye sonra bir Lead satırı görünür. Sağlıklı bir Lead doğru Piksel Kimliği'ni gösterir, gönderim başına tam bir kez gelir ve tarayıcıdan alındı olarak işaretlenir. Meta Ads Data Advisor doğru kimlikle 1 piksel gösterir ve PageView ile Lead'i listeler.
- Hata olursa. PageView geliyor ama Lead hiç gelmiyorsa dönüşüm anı bağlanmamıştır (6. veya 7. adıma dön ve algılama kodunun kurulu olduğunu doğrula). Gönderim başına 2 Lead satırı görünüyorsa çift kurulum vardır. Hiçbir şey görünmüyorsa genellikle test tarayıcısında reklam engelleyici çalışıyordur veya çerez bandında onay verilmemiştir; normal bir pencerede bandı kabul ederek yeniden dene. Reddederek de bir kez dene: bu durumda hiçbir şey görünmemeli.

### 5. Etkinlik Eşleştirme Kalitesi ve Conversions API

Etkinlik Eşleştirme Kalitesi (Event Match Quality, EMQ), Meta'nın her olayı gerçek bir kişiyle ne kadar iyi eşleştirebildiğini gösteren 1-10 arası puanıdır. Kullanıcı bunu Etkinlik Yöneticisi'nde Lead olayının kartını açıp Ayrıntıları görüntüle'ye tıklayarak görür. Puanlar yavaş güncellenir; değişikliklerden sonra 24-48 saat bekle.

Yukarıda kurulan gibi yalnız tarayıcıdan gelen bir Lead tipik olarak 3-5 puan alır. Bu bozuk değil, beklenen bir şeydir. Yalnız çerez ve tarayıcı sinyallerini (`_fbp` ve `_fbc` çerezleri, IP, tarayıcı bilgisi) taşır, müşteri bilgisi taşımaz. (Bu puanlar uygulayıcıların aktardığı rakamlardır, Meta yayımlamaz.) EMQ'yu yükseltmek, lead'in gerçek bilgilerini (karma alınmış e-posta ve telefon gibi) gelişmiş eşleştirme veya Conversions API ile göndermeyi gerektirir. Önce Etkinlik Yöneticisi'nde otomatik gelişmiş eşleştirmeyi aç (ücretsiz; yalnız reklam onayı verenlerde çalışacak şekilde); CAPI sonraki adımdır, seçenekler [sunucu-tarafi.md](sunucu-tarafi.md) içinde.

Türkiye için eşleştirme verisi biçimi, Meta'nın [müşteri bilgisi parametreleri belgesine](https://developers.facebook.com/docs/marketing-api/conversions-api/parameters/customer-information-parameters) (İngilizce) göre: e-posta baştaki ve sondaki boşluklar kırpılıp küçük harfe çevrilerek, telefon simgeler, harfler ve baştaki sıfırlar atılıp ülke koduyla (`905XXXXXXXXX`) karma alınır; ikisi için de karma zorunludur. `fbc`, `fbp`, IP adresi ve tarayıcı bilgisi karma alınmaz. Karma alınmış veri de kişisel veridir; aydınlatma metninde ele al ve yalnız reklam onayı olan ziyaretçiler için gönder.

Conversions API (CAPI) aynı olayları sunucudan sunucuya gönderir; reklam engelleyiciler ve Safari'nin çerez sınırları ona dokunamaz ve EMQ'yu yükselten müşteri bilgilerini ekleyebilir. Piksel ve CAPI birlikte çalışırken her şeyin üstünde bir kural vardır. İkisinden de gönderilen her gerçek dönüşüm aynı `event_id` ve `event_name` değerini paylaşmalıdır, çünkü Meta yalnız bu ikiliye göre tekilleştirir ([tekilleştirme belgesi](https://developers.facebook.com/docs/marketing-api/conversions-api/deduplicate-pixel-and-server-events), İngilizce). Uyuşmayan kimlikler her lead'in iki kez sayılması demektir; "lead" ile "Lead" farklı adlardır. Sağlıklı bir ikili Test Etkinlikleri'nde Tekilleştirildi (Deduplicated) olarak işaretli 1 satır gösterir. E-ticarette olay kimliği olarak sipariş numarasını kullan; PayTR/iyzico bildirimi işleyicisinden giden CAPI olayı ile tarayıcıdaki Purchase aynı numarayı taşımalı.

Dürüst sınır. CAPI'yi kendin kurmak bir sunucu veya ücretli bir aracı, bir erişim anahtarı (access token), normalize edilmiş müşteri verisinin SHA-256 karmasını ve pikselle `event_id` eşgüdümünü gerektirir. Bu bir kopyala-yapıştır kurulumunun ötesindedir; bu yüzden bu kararı doğaçlama yapmak yerine [sunucu-tarafi.md](sunucu-tarafi.md) üzerinden yürüt. Türk altyapılarının bir kısmı panelde CAPI anahtarı alanı sunar ([e-ticaret-altyapilari.md](e-ticaret-altyapilari.md)); önce ona bak.

Her durumda beklentiyi kur. Kusursuz yapılandırılmış bir tarayıcı tarafı kurulum bile kitleye göre genellikle dönüşümlerin %10-30'unu reklam engelleyicilere, Safari çerez sınırlarına ve tarayıcının reklam tıklamasına bağlayamadığı cihazlar arası yolculuklara kaybeder. Çerez bandında onay vermeyenler bunun üstüne eklenir. Ayrıntılar ve büyüklükler [rakam-farklari.md](rakam-farklari.md) içinde.

### Doğrulama

Geçerli her kontrolü çalıştır. Hepsi gözlenebilir, tahmin yok.

- Test Etkinlikleri her test gönderiminde tam 1 Lead (e-ticarette 1 Purchase) satırı gösterir; asla 0 veya 2 değil.
- Tarayıcının Ağ sekmesi gönderimde `ev=Lead` içeren ve 2xx dönen bir facebook.com/tr isteği gösterir; çerez bandında reddedildiğinde hiç istek yoktur.
- Meta Ads Data Advisor tam 1 piksel gösterir ve kimliği 3. adımdaki Veri Kümesi Kimliği ile eşleşir.
- 24-48 saat içinde veri kümesinin Genel Bakış sekmesi Lead olayını sıfırdan büyük bir sayıyla gösterir.
- Reklam Yöneticisi'nde bir kampanyayı düzenlerken Lead olayı dönüşüm hedefi olarak seçilebilir.
- Purchase'ta: olay `currency: TRY` ve sayı olarak `value` taşır; aynı siparişin tarayıcı ve sunucu olayları Tekilleştirildi olarak görünür.

### Sık arızalar

Yukarıdaki kontrollerden biri başarısız olursa veya olaylar kurulumdan sonra tuhaf davranırsa bu dosyanın B bölümüne göre teşhis et (piksel anatomisi, tıklama kimliği yaşam döngüsü ve M1-M12 arıza biçimleri).

## B bölümü: teşhis referansı

Orijinal paketin uygulayıcı derlemesidir; resmî Meta belgesiyle doğrulananların adresi satır içinde verilmiştir, diğerlerini güncel belgeyle kontrol et.

**Teşhis sekmesini okumak.** Meta burada ne Genel Bakış'ın ne Test Etkinlikleri'nin göstereceği sorunları gösterir. Kullanıcının bildirdiğini yorumlamadan önce bilmeye değer iki davranış:

- **Sorunlar zamanla görünümden çıkar.** Meta bir sorunu ertesi gün yeniden algılamazsa onu **Etkin**'den **Daha önce algılandı**'ya taşır. Yani "teşhis sekmesi temiz" sorunun düzeldiği anlamına gelmez; yalnız henüz yeniden görülmediği anlamına gelebilir. Daha önce algılandı'ya da bakmalarını iste.
- **Tekilleştirme yalnız eksik kimlikte değil, biçimde de bozulur.** Tarayıcının `ord-123`, sunucunun `ord_123` göndermesi bir uyuşmazlıktır; büyük-küçük harf farkı da öyle. Belirti, iki kaynağın da görünüşte doğru yapılandırıldığı hâlde ikiye katlanan dönüşümlerdir; rakamlar yanlış çıkana kadar başarılı bir kurulum gibi görünür.

### Piksel anatomisi
- Betik kaynağı: `connect.facebook.net/en_US/fbevents.js`
- Başlatma: `fbq('init', '<15-16 haneli kimlik>')`; gelişmiş eşleştirme ikinci argüman olarak `{em:..., ph:...}` ekler
- Olaylar: `fbq('track', 'Lead')` standart; `fbq('trackCustom', 'X')`; tekilleştirmeye hazır olan dördüncü argüman `{eventID: '...'}` ekler
- Noscript: `facebook.com/tr?id=<piksel>&ev=PageView&noscript=1`
- Kesin kanıt: `facebook.com/tr/?id=<piksel>&ev=<olay>` adresine 2xx dönen istek
- Konsol: `typeof fbq === 'function'`

### Tıklama kimliğinin yaşam döngüsü
- Her reklam tıklamasına `?fbclid=` eklenir → piksel birinci taraf çerez `_fbc` = `fb.1.<zamanDamgasıMs>.<fbclid>` yazar (kâğıt üstünde 90 gün). Yalnız piksel, fbclid varken açılış sayfasında yüklenirse oluşur.
- `_fbp` = tarayıcı kimliği çerezi, ilk ziyarette yazılır (90 gün).
- Zinciri kıranlar: Safari ITP JavaScript çerezlerini 7 günle, fbclid gibi bilinen takip parametreleri taşıyan adreslerde 24 SAATLE sınırlar; reklam engelleyiciler fbclid'i siler; yönlendirme zincirleri sorgu parametrelerini düşürür; açılışta pikseli engelleyen çerez bandı = hiç `_fbc` yok. Ziyaretçi onayı açılış sayfasında değil sonraki bir sayfada verirse fbclid adreste artık olmayabilir ve `_fbc` hiç yazılmaz (çıkarım); onay verildiğinde pikselin aynı sayfada hemen yüklendiğini ve adresin fbclid'i koruduğunu test et.
- Kaybolan `_fbc` = dönüşüm atıfsız gelir → organik görünür; ROAS eksik raporlanır.

### Arıza biçimleri
- **M1. Temel kod eksik/yüklenmiyor** (ÇOK YAYGIN): Etkinlik Yöneticisi'nde hiç etkinlik yok. DOM'da `fbq`/`connect.facebook.net` ara; Ağ sekmesinde `/tr`.
- **M2. Yanlış piksel kimliği / yanlış Business Manager** (YAYGIN): piksel başkasının veri kümesine (eski ajans) gönderiyor. `/tr?id=` değerini Etkinlik Yöneticisi > Veri Kaynakları ile karşılaştır.
- **M3. Pikseli engelleyen çerez bandı** (çerez bandı olan sitelerde ÇOK YAYGIN): sen test ederken çalışır (onay verdin), canlı hacim trafiğin küçük bir bölümüdür. Gizli pencerede onay vermeden test et. Kabul oranının düşüklüğü bir arıza değildir; reddedenler sayılmaz ve sayılmamalıdır.
- **M4. Lead olayı gönderimde hiç tetiklenmiyor** (ÇOK YAYGIN, lead toplamanın 1 numaralı arızası): (a) yalnız temel kod kurulu, Lead çağrısı yok; (b) tıklamada tetikleniyor ama sayfa /tr tamamlanmadan yönleniyor; (c) iframe yerleşimleri, gönderim üçüncü taraf alan adında oluyor; (d) GTM tetikleyicisi değişen bir CSS seçiciye bağlı; (e) SPA/çok adımlı, teşekkür bir rota değişikliği.
- **M5. Yeni özel olaylar "Meta tarafından engellendi"** (ARA SIRA): ilk kez görülen özel olay adları sahibi onaylayana kadar engelli bekletilir. Etkinlik Yöneticisi > Ayarlar > Etkinlik Engellemeyi Yönet. Engel kaldırıldıktan sonra etkinleşmesi yaklaşık 20 dakika.
- **M6. Yinelenen olaylar** (ÇOK YAYGIN): iki kurulum (tema + GTM + eklenti; Türk altyapılarında panel alanı + GTM); hem tıklama HEM teşekkür sayfası tetikleniyor; eşleşen `event_id` olmadan Piksel + CAPI. Meta YALNIZ `event_name` + `event_id` ile tekilleştirir. Büyük-küçük harf uyuşmazlığı ("lead" ile "Lead"), yeniden üretilen kimlikler, tekrar kullanılan kimlikler tekilleştirmeyi bozar. Sağlıklı bir ikili Test Etkinlikleri'nde "Tekilleştirildi" işaretli tek satır gösterir. Türkiye'de ek neden: tekrarlanan PayTR bildirimleri veya 3D Secure dönüşünde yeniden yüklenen teşekkür sayfası ([donusum-anlari.md](donusum-anlari.md), 4.1-4.2).
- **M7. CAPI geliyor ama Etkinlik Eşleştirme Kalitesi düşük** (ÇOK YAYGIN): EMQ 1-10; etkenler sırayla: karma e-posta, karma telefon (ülke koduyla), fbc, fbp, IP+tarayıcı bilgisi, ad/posta kodu, external_id. Kişisel veri normalizasyondan (küçük harf, kırpma) sonra SHA-256 ile karma alınmalıdır. Eksik telefon veya aktarılmamış `_fbp`/`_fbc` puanı düşürür. Olay kartı > Ayrıntıları Görüntüle'ye bak; değişikliklerden sonra 24-48 saat bekle.
- **M8. CAPI tesisat arızaları** (YAYGIN): süresi dolmuş anahtar, yanlış veri kümesi kimliği, 7 günden eski `event_time` reddi ([sunucu olayı parametreleri](https://developers.facebook.com/docs/marketing-api/conversions-api/parameters/server-event), İngilizce: `event_time` gönderimden en çok 7 gün önce olabilir), eksik `action_source` (zorunlu), hiç `user_data` yok. `test_event_code` ile Test Etkinlikleri'ni kullan. Havale/EFT veya kapıda ödemede satın almayı tahsilatta gönderiyorsan 7 günlük sınırı aşabilirsin.
- **M9. Meta Ads Data Advisor uyarıları**: "yüklenmedi" = fbevents.js engellendi; "birden çok kez etkinleştirildi" = yineleme; "çok uzun sürdü" = yönlendirmede kayboldu; "yeni alan adı veri gönderiyor" = ele geçirilmiş piksel (Trafik İzinleri ile düzelt).
- **M10. Tarayıcı/cihaz kaybı** (YAPISAL): kitleye göre genellikle form arka ucunun %10-30 altında; en kötüsü iOS. CAPI'nin temel gerekçesi.
- **M11. iOS14/AEM mirası** (büyük ölçüde çözüldü): orijinal pakete göre 8 olay sınırı ve alan adı doğrulama şartı kaldırıldı (Mayıs 2023'te duyuruldu); AEM sekmesi 2025 ortası civarında Etkinlik Yöneticisi'nden çıktı. Kalan: modellenmiş/gecikmeli iOS dönüşümleri.
- **M12. Özel olay Reklam Yöneticisi'nde seçilemiyor** (ARA SIRA): özel adlar üzerinde optimize etmek için özel dönüşüm sarmalayıcısı gerekir. Standart `Lead` olayını tercih et.

### Meta CAPI şartları
Orijinal pakete göre Meta'nın ayrı Offline Conversions API'si 14 Mayıs 2025'te kapandı; çevrimdışı ve CRM olayları artık `action_source` ile Conversions API üzerinden gider ([sunucu-tarafi.md](sunucu-tarafi.md)).

Veri Kümesi Kimliği + erişim anahtarı (Etkinlik Yöneticisi > Ayarlar), `graph.facebook.com/v*/{dataset_id}/events` adresine POST. Gerekenler: `event_name`, `event_time` (≤7 gün), `action_source`, `event_id` (tekilleştirme için önerilir), en az 1 tanımlayıcılı `user_data` (e-posta/telefon küçük harfe çevrilip kırpılmış SHA-256; fbp/fbc/IP/tarayıcı bilgisi ham). Purchase'ta `custom_data` içinde `value` ve `currency: "TRY"`. Küçük işletme için zorluk: sunucu kodu veya ücretli aracı, `event_id` eşgüdümü, karma kuralları, anahtar yönetimi, tekilleştirme doğrulaması. Erişim anahtarını koda yazma; ortam değişkeninde veya gizli bilgi yöneticisinde tut.

### Test araçları
Test Etkinlikleri (tarayıcı + `test_event_code` ile sunucu, tekilleştirme durumunu gösterir), Meta Ads Data Advisor eklentisi, Etkinlik Yöneticisi Teşhis sekmesi.

Türkiye uyarlamasında eklenen resmî Meta belgeleri yukarıda satır içinde verilmiştir. Orijinal paketin Meta kaynakları dâhil ortak kaynak listesi [diger-platformlar.md](diger-platformlar.md) dosyasının sonundadır.
