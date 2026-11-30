# Rakamlar neden hiç tutmaz

Her tutarsızlık sorusunda ("GA4 ile Google Ads tutmuyor", "Meta, Google'dan fazla gösteriyor") ve bir kurulumun sonunda beklenti kurmak için bunu yükle. Orijinal pakette Ağustos 2026'da derlendi, iade bölümü Eylül 2026'da. Satıcı iddiaları [SATICI] diye işaretli. Kitle oranlarının çoğu ABD veya küresel çalışmalardan gelir; Türkiye için doğrulanmış bir karşılığı yoktur, kendi hesabının açığını ölç.

**Kayıpları geri kazanmak.** Birinci taraf bir yükleyici alan adından sunucu tarafı gönderim, reklam engelleyici payının bir kısmını kurtarır, çünkü birçok engelleme listesi bilinen üçüncü taraf izleyici alan adlarını hedefler ve sitenin kendi alt alan adı bunlardan biri değildir (varsayılan yükleyiciler yine listede engellenir; bkz. 2.3). Her dönüşümle lead'in kimliğini (karma alınmış e-posta ve telefon) tarayıcıdan (web için Gelişmiş Dönüşümler, Meta gelişmiş eşleştirme) veya bir sunucudan göndermek, ITP ve cihazlar arası payın çoğunu kurtarır, çünkü platform tıklama kimliği gitmiş olsa bile dönüşümü tıklayan oturum açmış kişiyle eşleştirebilir. Onay reddi istisnadır. Hiçbir yöntem onu kurtarmaz ve kurtarmamalıdır. Dürüst seçenek karşılaştırması `sunucu-tarafi.md` içinde.

## 0. Temel çerçeve: GA4 ve Google Ads ASLA tutmaz, bu normaldir

Teşhisten önce beklentiyi kur. Kusursuz bir kurulumun bile ayrışma nedenleri:
1. **Tarih ataması**: Ads dönüşümleri tıklama tarihine, GA4 dönüşüm tarihine yazar. Dönüşümler Ads'e tıklamadan 90 güne kadar sonra işlenir; yakın tarihli Ads aralıkları geriye dönük büyür.
2. **Atıf modeli**: Ads yalnız kendi tıklamalarına kredi verir; GA4 veriye dayalı atıf (DDA) TÜM kanallara böler. GA4 ücretli aramaya her zaman daha az dönüşüm verir.
3. **Görüntüleme sonrası / etkileşim sonrası / cihazlar arası**: Ads, GA4'ün göremediği görüntüleme sonrası ve cihazlar arası dönüşümleri sayar. Meta 1 günlük görüntülemeyi ve (2026) etkileşim sonrasını sayar.
4. **Sayım kuralları**: Her biri / Bir (Ads), Tümü / İlk (Meta), olay başına / oturum başına (GA4).
5. **Modelleme**: Consent Mode ile Ads ve GA4 her biri KENDİ modelleme motorunu çalıştırır.
6. **İşleme gecikmesi**: GA4 24-48 saat; GA4→Ads aktarımları +1-3 gün. 3 günden yeni biten pencereleri asla karşılaştırma.
7. **Saat dilimi/para birimi uyuşmazlıkları** gün sınırlarını kaydırır. Türkiye'de üç yer de aynı olmalı: GA4 mülkü, reklam hesabı (Türkiye saati, TRY) ve sipariş sistemi. Reklam hesabı farklı para biriminde açıldıysa dönüşüm değerleri kurla çevrilir ve sipariş toplamıyla birebir tutmaz.

**Normal ve bozuk**: Ads ile GA4 arasında %10-30 fark normaldir. Şu durumlarda araştır: fark %40'ın üstünde, yön tersine dönmüş, fark birden değişmiş veya bir platform sıfır gösteriyor.

## 1. Platformlar arası doğal nedenler (beklenti kurma)
- Tıklama tarihi ile dönüşüm tarihi defterleri; uzun döngülerde yakın pencerenin tüm farkı
- Atıf modelinin kapsamı; normal %10-30'un bir parçası
- Görüntüleme/etkileşim sonrası + cihazlar arası; Display/Video/PMax harcamasıyla değişir
- Atıf pencereleri: Google Ads 1-90 gün tıklama (varsayılan 30); Meta en çok 7 gün tıklama / 1 gün görüntüleme (2026 sonrası: yalnız link tıklamaları); 10. günde gelen bir lead Google için vardır, Meta için görünmezdir
- Sayım yöntemi uyuşmazlıkları
- **GA4 aktarımı + yerel etiket ikisi de Birincil = 2 kata kadar çift sayım** (çözüm: birini İkincil yap; Birincil olarak yerel etiketi tercih et: daha hızlıdır, Gelişmiş Dönüşümleri ve görüntüleme sonrasını destekler; aktarımlar 1-3 gün gecikmeli gelir)
- Modellenmiş dönüşümler: onay modu modellemesi, ülke ve alan adı grubu başına 7 günde yaklaşık 700 reklam tıklaması ister; eşiğin altında modellenmiş tamamlama olmaz, çoğu KOBİ sitesi hiç uygun olmaz. Onay veren kullanıcılar ortalamadan 2-5 kat fazla dönüşür, bu yüzden ekstrapolasyon fazla düzeltir.
- GA4 eşikleme ve kardinalite satırları gizler: (other), (not set); yaklaşık %5-10 raporlama kaybı [SATICI]

## 2. Ortamdan gelen eksik sayım (takip doğru kurulu, yine veri kaybediyor)

### 2.1 Çerez bandının GTM/gtag'i tamamen engellemesi
- Belirti: CMP'nin devreye girdiği tarihte TÜM metriklerde sert düşüş. AB'de ve KVKK'ya uyum için bant kuran Türk sitelerinde görülür.
- Mekanizma: CMP, onay verilene kadar gtm.js/gtag.js'i engeller (betik engelleme, Consent Mode değil). Bandı görmezden gelen veya reddeden herkes görünmez olur.
- Doğrula: gizli pencere, banda dokunma, Ağ sekmesinde gtm.js/collect isteklerine bak; CMP kurulum tarihini trafik grafiğinin üstüne koy.
- Çözüm seçenekleri: bu düşüş, onay vermeyeni ölçmemenin doğal sonucudur ve KVKK açısından temkinli kurulum budur. Google'ın onay modunun "gelişmiş" uygulaması (etiketler yüklenir, reddedildiğinde çerezsiz sinyaller gider, modelleme mümkün olur) bir kısmını geri getirir, ama onay vermeyen ziyaretçinin bazı verilerinin Google'a gitmesi demektir; Türkiye'de bunu seçmeden önce `pazarlama:analitik` (Consent Mode bölümü) ve `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` (hukuki tavsiye değildir).
- Büyüklük: bazı çalışmalarda Almanya/Fransa'da %25'in altında kabul, ABD'de %80'in üstü; katı AB pazarlarında yaklaşık %55'e varan kayıp. Türkiye için doğrulanmış bir kabul oranı yok; CMP'nin kendi raporundan oku.

### 2.2 Consent Mode v2'nin yanlış uygulanması (sessiz Google Ads katili)
- Belirti: tıklamalar ve harcama sürerken Ads dönüşümleri çöker (bir gecede %90 düşüş belgelenmiştir).
- Mekanizma: bant çalışıyor görünür ama ad_user_data/ad_personalization değerlerini hiç iletmez → Google dönüşümleri atar. Temmuz 2025'ten itibaren daha sıkı uygulandığı yaygın olarak aktarılır (resmî bir Google duyurusu değil).
- Doğrula: GTM Önizleme Onay (Consent) sekmesi; gcs/gcd parametreleri; Google teşhisleri 48-72 saat gecikir.
- Büyüklük: düzeltme sonrası kaybedilen atfın yalnız yaklaşık %40'ı modellemeyle kurtarılabilir.

### 2.3 Reklam engelleyiciler / gizlilik eklentileri / Brave
- Küresel kullanıcıların yaklaşık %29,5'i reklam engelleyici kullanıyor (2025 2. çeyrek GWI); ABD'de yaklaşık %32,5. Yazılımcı/SaaS kitleleri %40-60, B2B yazılım %30-50, finans %25-35, tüketici e-ticareti %15-25 [SATICI tahminleri]. Türkiye için doğrulanmış bir oran yok.
- GTM kapsayıcısını engellemek içindeki HER etiketi aynı anda susturur.
- Doğrula: form eklentisi/CRM lead sayısını (e-ticarette sipariş sistemindeki ödenmiş sipariş sayısını) platform dönüşümleriyle karşılaştır.
- Varsayılan yükleyicili sGTM YİNE listede engellenir; özel yükleyici gerekir. Asla tamamen düzeltilemez.

### 2.4 Safari ITP
- JavaScript ile yazılan birinci taraf çerezleri (_ga, _gcl_aw, _fbp, _fbc) 7 günle sınırlanır; açılış adresinde bilinen takip parametreleri (gclid/fbclid) varsa 24 SAATLE sınırlanır; CNAME gizleme tespit edilir ve sınırlanır.
- Belirti: artan "doğrudan" (direct) dönüşümler; geri gelen Safari kullanıcılarının yeni sayılması; 7 günden uzun karar döngülerinde atıf kaybı. B2B, finans ve ev hizmetleri lead toplamasını sert vurur.
- Çözüm: kendi sunucundan HTTP Set-Cookie ile yazılan çerezler muaftır (400 güne kadar) = sunucu tarafı gerekçesi. İstemci tarafı hafifletme: ilk temasta atfı gizli alanlarla CRM'e yakala.
- Büyüklük: Safari, ABD/Avustralya lead trafiğinin yaklaşık %20-30'u. Türkiye'de payı kendi GA4 tarayıcı ve cihaz raporundan oku.

### 2.5 Firefox ETP / Edge İzleme Önleme
- Firefox standart modda Meta pikselini varsayılan olarak engeller, katı/gizli modda GA'yı; Edge Dengeli modu ziyaret edilmemiş sitelerin izleyicilerini engeller. Trafiğin %5-10'u; üçüncü taraf piksellerde yoğunlaşır.

### 2.6 iOS ekosistemi (lead toplamaya özgü)
- ATT uygulama içi tanımlayıcıları sınırlar (Meta/TikTok uygulama içi tarayıcı tıklamaları); iCloud Özel Geçiş (Private Relay) IP'yi gizler (eşleştirmeyi zayıflatır); iOS 17+ Bağlantı İzleme Koruması (Link Tracking Protection) Mail/Mesajlar/gizli tarama içinde tıklama kimliklerini siler; Meta uygulama içi tarayıcı + ITP _fbp/_fbc ömrünü kısaltır.
- Net sonuç: iOS lead'leri orantısız biçimde "doğrudan/atanmamış" görünür; Meta iOS'ta modellemeye dayanır. Kısmi çözüm: formdan karma alınmış e-postayla CAPI/gelişmiş dönüşümler.
- Türkiye notu: Instagram ve TikTok uygulama içi tarayıcıları burada da önemlidir; ödeme ve 3D Secure akışını uygulama içi tarayıcıda ayrıca dene (bkz. 3.6).

### 2.7 Cihazlar arası yolculuklar
- Reklama bir cihazda (genellikle telefon) tıklanır, dönüşüm başka bir cihazda (genellikle masaüstü) tamamlanır. Tıklama kimliği çerezi ilk cihazdadır; dönüşen tarayıcının bildirecek bir şeyi yoktur ve dönüşüm atfedilmemiş düşer.
- En çok düşünülerek yapılan satın almaları ve araştırmanın mobilde yapılıp formun masada doldurulduğu B2B lead toplamayı vurur.
- Çözüm: dönüşümle kimlik gönder (tarayıcı Gelişmiş Dönüşümleri veya Meta gelişmiş eşleştirme ile ya da CAPI ile sunucudan karma e-posta ve telefon), böylece platform onu tıklayan oturum açmış kullanıcıyla eşleştirir. Google ve Meta kendi oturum açılmış cihazlar arası grafiklerini de çalıştırır; toplamlarının GA4'ünkini aşmasının bir nedeni budur.
- Yalnız tıklama kimliğiyle düzeltilemez; tarayıcı kimlik seçenekleri etiket tetiklendiğinde, sunucu gönderimleri tetiklenmediğinde yardım eder. Sayfadan görünmez.

## 3. Site düzeyindeki nedenler
### 3.1 gclid/fbclid'i silen yönlendirmeler
- http→https, www'siz→www, sondaki eğik çizgi, taşımalar, kısa vitrin adresleri, coğrafi yönlendirmeler, alan adları arası atlamalar. Ads "Web sitesi yönlendirmeleri tıklama verilerini kaybediyor" uyarısı gösterebilir.
- Doğrula: `curl -I "https://son-adres?gclid=TEST123"` ile zinciri izle; açılıştan sonra _gcl_aw'a bak; Ads tıklamaları ile GA4 google/cpc oturumları arasındaki açık.
- Çözüm: sorgu dizelerini koru (Apache QSA, Nginx $is_args$args) veya reklamları son adrese yönlendir. Etkilenen yollarda %100 kayıp.

### 3.2 Otomatik etiketlemenin kapalı olması veya adresin istemci tarafında yeniden yazılması
- GA4 ücretli trafiği google/organic gösterir; ilk yüklemede sorgu parametrelerini silen çatılar/yönlendiriciler (ör. Angular).

### 3.3 SPA / teşekkür sayfasının aslında hiç "yüklenmemesi"
- Sanal rota = sayfa yüklemesi yok = sayfa görüntüleme adresi tetikleyicileri hiç çalışmaz. Ayrıca sayfa içi başarı mesajlı AJAX formlar hiç sayfa değiştirmez. İkincil: başıboş bir yönlendiren atfı sıfırlar; bayat dataLayer değerleri.
- Çözüm: Geçmiş Değişikliği (History Change) tetikleyicileri veya gönderim başarısında yazılımcının gönderdiği bir dataLayer olayı. İkili sonuç: etkilenen form için %100 eksik.

### 3.4 Üçüncü taraf/iframe formlar (Typeform, Calendly, HubSpot...)
- Üst sayfadaki GTM farklı kaynaklı iframe'in içini göremez; içerideki olaylar sağlayıcının alan adına aittir; alan adları arası yönlendirme akışları atfı sıfırlar (kendi kendine yönlendirme, self-referral).
- Çözüm: sağlayıcının postMessage geri çağrıları → dataLayer; yönlendiren hariç tutmaları; veya sağlayıcı webhook'u → sunucu tarafı dönüşüm.

### 3.5 Yinelenen dönüşümler (fazla sayım)
- İki kez kurulu etiket (GTM + koda gömülü, eklenti + elle, iki kapsayıcı, altyapı paneli entegrasyonu + GTM); teşekkür sayfasının yenilenmesi/yer imi/geri tuşu; Sayım=Her biri; GA4 aktarımı + yerel etiket ikisi de Birincil; tarayıcı + sunucu arasında event_id tekilleştirmesi yok; ödeme kuruluşunun tekrarlanan bildirimlerinin her birinde dönüşüm gönderilmesi.
- Doğrula: GTM Önizleme'de çift tetiklenme; teşekkür sayfasını yenile; kardeş dönüşüm işlemleri; Meta tekilleştirme teşhisleri; sipariş başına kaç gönderim yapıldığını sunucu kaydından say.
- Korumalar: GA4 aynı `transaction_id` ile gelen satın alma olaylarını tekilleştirir; boş `transaction_id=""` gönderme, çünkü GA4 boş kimlikli tüm satın almaları tekilleştirir ve eksik sayar ([işlem kimlikleriyle yinelenen önemli etkinlikleri azaltma](https://support.google.com/analytics/answer/12313109), İngilizce). Google Ads aynı dönüşüm işleminde aynı işlem kimliğini yinelenen sayar ([işlem kimliği](https://support.google.com/google-ads/answer/6386790), İngilizce). Meta `event_name` + `event_id` eşleşmesiyle 48 saat içinde tekilleştirir ([tekilleştirme](https://developers.facebook.com/docs/marketing-api/conversions-api/deduplicate-pixel-and-server-events), İngilizce).

### 3.6 3D Secure ve ödeme sayfası dönüşü (Türkiye'de sık)
- Belirti: ödeme sistemi veya sipariş paneli GA4/reklam platformundan belirgin biçimde çok satın alma gösterir; GA4'te satın almaların kaynağı bir banka veya ödeme kuruluşu alan adı görünür.
- Mekanizma: müşteri banka doğrulama sayfasından sonra teşekkür sayfasına hiç dönmeyebilir (sekmeyi kapatır, bağlantı kopar, uygulama içi tarayıcı yönlendirmeyi bozar); dönüş başka bir alan adından geldiği için GA4 oturumu ve kaynağı yeniden başlatabilir. Teşekkür sayfasına gelinmesi ödemenin onaylandığını da göstermez: PayTR belgesine göre `merchant_ok_url` sayfasına gelindiğinde ödeme henüz onaylanmamış olabilir ([PayTR 1. adım](https://dev.paytr.com/en/iframe-api/iframe-api-1-adim), İngilizce).
- Doğrula: sipariş sistemindeki ödenmiş siparişleri GA4 `purchase` ve reklam platformu satın almalarıyla aynı gün ve saat dilimiyle karşılaştır; GA4 trafik edinme raporunda ödeme ve banka alan adlarını ara.
- Çözüm: satın almayı ödeme kuruluşunun sunucu bildiriminden say ve sunucudan gönder (`donusum-anlari.md`, 4.1); ödeme ve banka alan adlarını GA4 istenmeyen yönlendirmeler listesine ekle (`pazarlama:analitik` → `references/ga4-kurulumu.md`); tarayıcı tarafı tutulacaksa aynı `transaction_id`/`event_id` ile.

## 4. "Dönüşüm var ama gelen kutusunda lead yok" ve tersi
### 4.1 Dönüşüm var, (gerçek) lead yok
- Bot form gönderimleri (etiket dürüstçe tetiklenir): anlamsız adlar, boş mesajlar, yaklaşık %100 dönüşüm oranlı aynı arama terimleri, hiç geri arama olmadan %20-30 dönüşüm oranları
- Arama Ağı İş Ortakları dolandırıcılığı (bir denetimde şüpheli dönüşümlerin yarısı gösterimlerin yaklaşık %5'inden geldi); PMax'in düşük kaliteli yerleşimleri
- Hariç tutulmamış test gönderimleri; çift sayım; e-posta teslim hatası (takibi suçlamadan önce form aracının KENDİ kayıt listesine bak); görüntüleme sonrası ile tıklama beklentisinin karıştırılması
- Çözümler: Arama Ağı İş Ortaklarını kapat, reCAPTCHA/bal küpü (honeypot) alanı, IP hariç tutmaları, yalnız CRM'de nitelikli olan lead'lerin teklifi eğitmesi için çevrimdışı aktarım
### 4.2 Gelen kutusunda lead var, dönüşüm yok
- Reklam engelleyici / onay / ITP; teşekkür sayfası hiç yüklenmiyor / iframe; gclid silinmiş (dönüşüm organik görünür); takip edilmeyen yoldan gelen lead (telefon, e-posta cevabı, sohbet, WhatsApp); atıf penceresi dolmuş; İkincil veya farklı bir işlem olarak kaydedilmiş; raporlama gecikmesi

## 5. Sunucu tarafı: ne kurtarır, kendin yapmak neden zor
- Satıcı iddiaları [HEPSİ SATICI]: Meta'nın sık alıntılanan kendi CAPI rakamı: %19 ek atfedilmiş satın alma, sonuç başına %13 düşük maliyet. Stape örnekleri: %46 daha fazla raporlanan Google Ads dönüşümü (Square), %38 atıf kurtarma. Üst sınır olarak kabul et.
- Gerçek kurtarmanın mekanizmaları: tam ömürlü HTTP birinci taraf çerezleri (7 gün/24 saat ITP yerine); birinci taraf alt alan adından sunum BAZI engelleme listelerini atlatır (varsayılan sGTM yükleyicileri yine engellenir); sunucudan sunucuya gönderim tarayıcı engellemesinden etkilenmez.
- Kıyas noktası değil, uygulayıcı rakamı: AB dışındaki lead toplamada yalnız istemci tarafı takibin form veritabanı/CRM'e göre yaklaşık %30 eksik saydığı aktarılmıştır; AB ve teknik kitlelerde daha kötü. Bunu alıntılamak yerine hesabın kendi açığını ölç (CRM veya sipariş sistemi ile platform).
- Kendin-yap sGTM neden zor: GCP üretim ortamı aylık yaklaşık 90 ABD doları ve üstü ya da barındırmalı yıllık faturayla aylık 17 ABD dolarından (Stape Pro), Business için yıllık faturayla aylık 83 ABD doları; özel alt alan adı + DNS; her etiketi sunucu tarafında yeniden kurmak; 50-120 yazılımcı saati kurulum [SATICI, üst uç]; sessiz bozulma ("dönüşümler kimse fark etmeden 72 saat önce kararır"); onay sunucu tarafında da geçerlidir (reddeden kullanıcılar için tetiklemek KVKK riski doğurur; `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`, hukuki tavsiye değildir).

## 6. Büyüklük tablosu

| Neden | Yön | Büyüklük | Düzeltme sınıfı |
|---|---|---|---|
| Tıklama tarihi / dönüşüm tarihi | Ads daha erken | yakın pencerenin tüm farkı | Doğal |
| Atıf modeli kapsamı | GA4 daha düşük | %10-30'un bir kısmı | Doğal |
| Görüntüleme/etkileşim sonrası | Ads/Meta daha yüksek | görüntülü reklamla değişir | Doğal |
| GA4 aktarımı + etiket ikisi Birincil | Ads şişer | 2 kata kadar | Ayarlar |
| Yinelenen etiketler / yenileme / tekrarlanan ödeme bildirimi | Şişer | duruma göre | İstemci tarafı / sunucu kodu |
| Onayla tamamen engelleme | Hepsi düşer | %55'e kadar (AB); Türkiye için ölç | Temkinli kurulumun doğal sonucu; gelişmiş onay modu hukuki değerlendirmeyle |
| Bozuk Consent Mode v2 | Ads çöker | %90'a kadar; ~%40 kurtarılabilir | İstemci tarafı |
| Reklam engelleyiciler | Hepsi düşer | küresel ~%30; B2B/yazılımcı %40-60 | Sunucu tarafı (kısmi) |
| Safari ITP | → doğrudan | Safari payı × 7 günden uzun dönüşenler | Sunucu tarafı |
| Cihazlar arası yolculuklar | → atfedilmemiş | mobil reklam payına göre değişir | Kimlik verisi (tarayıcı kimlik seçenekleri veya sunucu tarafı) |
| Firefox/Edge | Pikseller düşer | trafiğin %5-10'u | Sunucu tarafı (kısmi) |
| gclid'i silen yönlendirmeler | Ads → 0 | etkilenen yolun %100'ü | İstemci tarafı |
| SPA/iframe teşekkür sayfası | → 0 | ikili | İstemci tarafı |
| 3D Secure dönüşü kaybı | Satın almalar düşer, kaynak bozulur | dönmeyen ödeme oranı kadar | Sunucu tarafı (ödeme bildirimi) |
| Bot/spam doldurmalar | Dönüşüm > lead | yarıya varabilir | İstemci tarafı |
| Pencere uyuşmazlığı | Meta < Google | yavaş döngülü lead'ler | Doğal |

## 7. İade asimetrisi (e-ticaret)

Platformlar, iade edilen bir satın almanın dönüşüm olmaktan çıkıp çıkmadığı konusunda anlaşamaz:

- **Google Ads** dönüşüm düzeltmelerini destekler. Yeniden belirtme (restate) değeri değiştirir (kısmi iade), geri çekme (retract) dönüşümü tamamen kaldırır. Düzeltmeler gclid ve gbraid ile çalışır, wbraid ile çalışmaz; genellikle bir order_id gerekir; 54 gün içinde yapılmalıdır (teklifin kullanması için 7 gün içinde) ve tek seferliktir: geri çekilmiş bir dönüşüm bir daha düzeltilemez.
- **GA4**'te transaction_id'ye bağlı standart bir `refund` olayı vardır.
- **Meta** belgelenmiş bir iade mekanizması sunmaz; gönderilmiş bir Purchase sayılmış kalır.

İki pratik sonuç. Birincisi, Google'ı düzenli düzelten ve GA4'e iade gönderen bir mağaza, Meta ROAS'ını Google ROAS'ından yapısal olarak yüksek gösterir; bu bir takip hatası değil, platform asimetrisidir. İkincisi, neredeyse kimse düzeltmeleri hiç bağlamaz, bu yüzden iade oranı yüksek her mağazada her platformun ROAS'ı kabaca iade oranı kadar şişiktir ve "iadeler herhangi bir yerde düzeltiliyor mu?" sorusu, cevabı genellikle "hayır" olan bir denetim sorusudur. Türkiye'de buna cayma hakkıyla dönen siparişler, teslimde reddedilen kapıda ödemeli siparişler ve parası gelmeyen havale/EFT siparişleri de girer (sipariş anında `purchase` gönderiliyorsa).

Ana kaynaklar (orijinal paketin listesi, İngilizce): support.google.com/google-ads/answer/7457111 (tutarsızlık etkenleri), /10548233 (onay modellemesi), /15629968 (yönlendirmeler); nicelookingdata.com; seresa.io; ppcpanos.com; ppc.land CMv2 uygulaması; cookieyes.com onay eğilimleri; introtrace.com reklam engelleyici istatistikleri; simoahava.com reklam engelleyici ölçümü; dataunlocker.com sGTM ve engelleyiciler; stape.io (ITP, faydalar, tutarsızlıklar) [SATICI]; convert.com ETP/ITP; cardinalpath.com iOS17 LTP; adnanagic.com gclid; analyticsmania.com SPA; webeminence.com spam dönüşümler; jonloomer.com Meta atfı 2026; clickport.io veri kaybı [SATICI]; hallam.agency özel yükleyiciler. Türkiye eklemeleri: yukarıdaki satır içi Google, Meta ve PayTR bağlantıları.
