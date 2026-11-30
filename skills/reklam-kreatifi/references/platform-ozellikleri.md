# Platform Özellikleri

Reklam platformlarının karakter sınırları, biçim şartları ve iyi uygulamaları. Sınırlar platformların resmî sayfalarından 2026-11-30'da kontrol edildi; resmî sayfayla doğrulanamayanlar "orijinal pakete göre" diye işaretli. Platformlar bunları sık değiştirir: şüphede bağlantıdaki güncel sayfaya ve reklam yöneticisindeki önizlemeye bak.

## Türkçe metin nasıl sayılır?

- Google'a göre yalnız çift genişlikli dillerde (Korece, Japonca, Çince) her karakter 2 sayılır; Türkçe bunlardan değildir, **ç, ğ, ı, İ, ö, ş, ü birer karakterdir** ([Google Ads: duyarlı arama ağı reklamları](https://support.google.com/google-ads/answer/7684791?hl=tr)). TikTok da yarım genişlikli karakterleri 1, Çince/Japonca/Korece karakterleri 2 sayar (aşağıdaki TikTok sayfası). LinkedIn sınırlarına boşluklar, emoji ve noktalama dâhildir.
- Bayt sayan araç kullanma: UTF-8'de Türkçe harfler 2 bayttır. Karakter sayan bir işlev kullan (elektronik tabloda `UZUNLUK`/`LEN`, Python'da `len()`); kopyala-yapıştırla gelen metni saymadan önce NFC biçimine çevir. Ayrıntı ve sayılmış RSA örneği: `pazarlama:reklam-yonetimi` → `references/rsa-cikti-kurallari.md`.
- Boşluk, rakam, `%`, `|`, `&` ve TL simgesi birer karakter sayılır; gövde metnindeki adresler sınırdan düşer.
- **Dinamik anahtar kelime ekleme** (`{KeyWord:varsayılan}`) sınırı aşabilir ve Türkçe ekleri bozabilir ("{KeyWord:kahve}'yi" gibi ek gelen yerlerde kullanma); güvenli varsayılan yaz.
- Kesin kontrol her zaman platformun kendi sayacı ve önizlemesidir.

---

## Google Ads

### Duyarlı arama ağı reklamları (RSA)

| Alan | Sınır | Adet | Not |
|---|---|---|---|
| Başlık | 30 karakter | En az 3, en fazla 15 | Klasik başlık konumunda en fazla 3 başlık birlikte görünebilir |
| Açıklama | 90 karakter | En az 2, en fazla 4 | Her reklamda en az bir başlık ve bir açıklama seçilir |
| Yol 1 ve yol 2 | 15'er karakter | İsteğe bağlı | Alan adından sonra görünür; Türkçe karaktersiz yaz (`kahve-cekirdegi`) |
| Son URL | Sınır yok | Zorunlu | Açılış sayfası |

Kaynak: [Google Ads: duyarlı arama ağı reklamları](https://support.google.com/google-ads/answer/7684791?hl=tr).

**Birleşim kuralları:**
- Sabitlenmemiş her başlık her konumda görünebilir; başlıklar tek başına da, herhangi bir birleşimde de anlamlı olmalı.
- Sabitlenen başlık veya açıklama yalnız o konumda görünür. Google sabitlemeyi çoğu reklamveren için önermiyor ve reklam gücünü etkileyebileceğini söylüyor; her reklamda görünmesi gereken metin (marka kuralı, zorunlu bilgi) için başlık 1-2 veya açıklama 1 konumuna sabitle (aynı sayfa).

**15 başlıklık karışım önerisi (orijinal pakete göre):**
- 3-4 anahtar kelime odaklı (arama niyetine uyan, Türkçe ekiyle doğal)
- 3-4 fayda odaklı (ne elde edecekleri)
- 2-3 sosyal kanıt (sayılar, ödüller, müşteriler; yalnız belgeliyse)
- 2-3 çağrı odaklı (yapılacak eylem)
- 1-2 farklılaştırıcı (rakip adı vermeden neden sen)
- 1 marka adı başlığı

Türkiye'ye özgü fayda yuvaları: taksit ("Peşin fiyatına 3 taksit"), kargo eşiği, aynı gün kargo, havale/EFT indirimi, kapıda ödeme, hızlı kurulum, yerel hizmette ilçe adı. Yalnız gerçekten sunuluyorsa yaz.

**4 açıklamalık karışım önerisi (orijinal pakete göre):** 1 fayda + kanıt, 1 özellik + sonuç, 1 sosyal kanıt + çağrı, 1 teklif/aciliyet + çağrı (varsa ve gerçekse).

RSA üretirken bütün zorunlu çıktı kuralları (reklam grubu yapısı, negatif listesi, site bağlantıları, öz denetim): `pazarlama:reklam-yonetimi` → `references/rsa-cikti-kurallari.md`.

### Performance Max

| Alan | Sınır | Adet |
|---|---|---|
| Başlık | 30 karakter; en az biri 15 karakter veya daha kısa | 3-15 (Google 11 veya daha fazlasını öneriyor) |
| Uzun başlık | 90 karakter | 1-5 (öneri 2 veya daha fazla) |
| Açıklama | 90 karakter | 2-5 (öneri 4 veya daha fazla) |
| İşletme adı | 25 karakter | Alan adınla veya yasal olarak doğrulanmış işletme adınla eşleşmeli |
| Görsel | Yatay 1.91:1 (öneri 1200 × 628), kare 1:1 (öneri 1200 × 1200), dikey 4:5 (öneri 960 × 1200) | |

Kaynak: [Google Ads: Performance Max öğe özellikleri](https://support.google.com/google-ads/answer/17091269?hl=tr).

### Duyarlı görüntülü reklamlar

Orijinal pakete göre metin alanları PMax'a benzer (başlık 30, uzun başlık 90, açıklama 90, işletme adı 25 karakter). Güncel sınırı [Google Ads: duyarlı görüntülü reklamlar](https://support.google.com/google-ads/answer/6363750?hl=tr) sayfasından ve reklam oluşturma ekranından kontrol et. Google'a göre en yaygın Google Ads görsel ölçüleri 1200 × 628 (yatay 1.91:1) ve 1200 × 1200 (kare 1:1) ([Google Ads: görsel öğe özellikleri](https://support.google.com/google-ads/answer/13676244?hl=tr)).

---

## Meta reklamları (Facebook ve Instagram)

Meta'nın reklam rehberi her yerleşim için ayrı sayfa tutar; aşağıdakiler başlıca yerleşimler. Rehberdeki metin değerleri **öneridir**: uzun metin "devamını gör" ile kesilir, reklam reddedilmez.

| Yerleşim | Oran ve çözünürlük | Ana metin | Başlık | Kaynak |
|---|---|---|---|---|
| Facebook akışı, görsel | 4:5, 1440 × 1800 piksel (en az 600 × 750); JPG veya PNG, en fazla 30 MB | 50-150 karakter | 27 karakter | [Meta reklam rehberi: Facebook akışı görseli](https://www.facebook.com/business/ads-guide/update/image/facebook-feed) |
| Facebook akışı, video | 4:5, 1440 × 1800 piksel; en fazla 4 GB | 50-150 karakter | 27 karakter | [Meta reklam rehberi: Facebook akışı videosu](https://www.facebook.com/business/ads-guide/update/video/facebook-feed) |
| Instagram Hikâyeler, video | 9:16, 1440 × 2560 piksel; en fazla 4 GB | 125 karakter | | [Meta reklam rehberi: Instagram Hikâyeler](https://www.facebook.com/business/ads-guide/update/video/instagram-story) |
| Instagram Reels, video | 9:16, 1440 × 2560 piksel; en fazla 4 GB | 44 karakter | | [Meta reklam rehberi: Instagram Reels](https://www.facebook.com/business/ads-guide/update/video/instagram-reels) |

**9:16 güvenli alan (Hikâyeler ve Reels):** Meta, metin, logo ve diğer önemli kreatif öğeleri üstün yaklaşık **%14'ünden**, altın yaklaşık **%35'inden** ve yanların yaklaşık **%6'sından** uzak tutmayı öneriyor; bu alanları profil simgesi ve çağrı düğmesi kapatabilir (yukarıdaki Hikâyeler ve Reels sayfaları). 1440 × 2560 karede bu, üstte yaklaşık 360, altta yaklaşık 900, yanlarda yaklaşık 86 piksel eder.

**Orijinal pakete göre** (Meta'nın yerleşim sayfalarında yazmıyor; Reklam Yöneticisi'nde kontrol et): ana metin üst sınırı 2.200, başlık ve açıklama üst sınırı 255 karakter; açıklama alanı bazı yerleşimlerde hiç görünmez; anında form (lead) reklamlarında karşılama başlığı 60, karşılama açıklaması 360, gizlilik politikası metni 200 karakter.

**Yerleşime göre notlar:**
- **Akış:** bütün alanlar görünür; en görünür alan ana metindir. Kancayı ilk satıra koy.
- **Hikâyeler ve Reels:** metin videonun üstüne biner; Reels'te önerilen ana metin çok kısa (44 karakter), asıl mesajı ekran yazısına taşı.
- **WhatsApp'a tıklatan reklamlar:** tıklayan kişi doğrudan işletmeyle WhatsApp sohbetine gider ([Meta: WhatsApp'a tıklatan reklamlar](https://www.facebook.com/business/help/447934475640650), İngilizce). Metin "satın al" yerine sohbete çağırmalı ("Bedenini yaz, stoğu hemen söyleyelim"); sohbetin ilk mesajı reklamdaki vaadi sürdürmeli. Mesajlaşma kuralları: `pazarlama:sms-ve-whatsapp`.

**İyi uygulamalar:**
- Kancayı ana metnin ilk satırına koy; uzun ana metinde okunurluk için satır boşluğu kullan.
- Emoji işe yarayabilir ama test et; orijinal pakete göre reklam başına 1-2'yi geçme, B2B'de madde başı emoji kullanma.
- Soru işe yarayabilir; okurun kendi ihtiyacına dair olsun.
- Başlık net bir çağrı veya değer ifadesi olsun; çağrı düğmesi Meta'nın sabit listesinden seçilir, metindeki çağrı düğmenin eylemiyle aynı olmalı.
- Instagram ağırlıklı Türkiye kitlesinde ilk tercih çoğu zaman 9:16 Reels/Hikâyeler ve 4:5 akış ikilisidir; aynı konsepti iki orana ayrı düzenle (tek görseli kırpma).

---

## LinkedIn reklamları

### Tek görselli reklam

| Alan | Öneri | Üst sınır | Not |
|---|---|---|---|
| Giriş metni | 150 karakter (kesilmemek için) | 3.000 karakter | Boşluk, emoji ve noktalama dâhil |
| Başlık | 70 karakter | 200 karakter | LinkedIn'in sayfasında lead formlu reklam için verilir |
| Açıklama | 100 karakter | 300 karakter | Aynı; site adresine yönlendiren reklamda Campaign Manager önizlemesine bak |
| Görsel | Yatay 1.91:1 (1200 × 628, önerilen), kare 1:1 (1200 × 1200), dikey 4:5 (720 × 900, önerilen) | JPG, PNG veya GIF; 5 MB | 401 pikselden dar görseller küçük resim olarak görünür |

Kaynak: [LinkedIn: tek görselli reklam özellikleri](https://www.linkedin.com/help/lms/answer/a426534), İngilizce. Orijinal paketteki "giriş metni en fazla 600" bilgisi bu belgeyle uyuşmadığı için güncellendi (`pazarlama:reklam-yonetimi` ile aynı).

### Dönen (carousel) reklam

| Alan | Sınır |
|---|---|
| Giriş metni | Kesilmemek için 150 karakter önerilir; üst sınır 255 |
| Kart başlığı | İki satırı geçince kesilir |
| Kart sayısı | En az 2, en fazla 10 |
| Görsel | Önerilen 1080 × 1080, 1:1 |

Kaynak: [LinkedIn: dönen reklam özellikleri](https://www.linkedin.com/help/lms/answer/88137), İngilizce.

**Orijinal pakete göre** (resmî sayfayla doğrulanmadı; Campaign Manager'da kontrol et): mesaj reklamında konu satırı 60, mesaj gövdesi 1.500, çağrı düğmesi 20 karakter; metin reklamında başlık 25, açıklama 75 karakter.

**LinkedIn'e özgü yönergeler:**
- Profesyonel ama sıkıcı olmayan ton; hitap (sen/siz) sektöre ve bağlam dosyasındaki "Marka sesi"ne göre.
- Kitlenin tanıdığı mesleki dili kullan (muhasebeciye "mutabakat", İK'ya "bordro").
- İstatistik ve veri noktaları iyi çalışır; adı geçen müşteri ve logo için izin al.
- Tüketici tarzı abartıdan ("Muhteşem!", "İnanılmaz!") kaçın.
- Meslektaşın birinci ağızdan referansı etkilidir; yalnız gerçek ve izinliyse.
- İşletme ayrıntıları: `pazarlama:reklam-yonetimi` → `references/linkedin-b2b-rehberi.md`.

---

## TikTok reklamları

### Akış içi (In-Feed) reklamlar

| Alan | Değer | Kaynak |
|---|---|---|
| Reklam metni (altyazı) | En fazla 4 satır görünür; aşan kısım "See more" (devamını gör) ile kapanır. TikTok, Çince/Japonca/Korece dışındaki dillerde metni **100 karakter** içinde tutmayı öneriyor. Spark Ads'te organik paylaşımdan çekilen altyazı en fazla 150 karakter | [TikTok: rezervasyonlu akış içi reklam özellikleri](https://ads.tiktok.com/help/article/tiktok-reservation-in-feed-ads-reach-frequency?lang=en), İngilizce |
| Hesap (görünen) adı | Tek satır; Çince/Japonca/Korece dışında en fazla 20 karakter | [TikTok: açık artırmalı akış içi reklam özellikleri](https://ads.tiktok.com/help/article/tiktok-auction-in-feed-ads), İngilizce |
| Video | Dikey 9:16 önerilir (en az 540 × 960); yatay 16:9 ve kare 1:1 de olur; en fazla 500 MB | Aynı sayfa |
| Süre | Açık artırmalı akış içi reklamda en fazla 10 dakika; rezervasyonlu akış içi reklamda 5-60 saniye, öneri 9-15 saniye | İki sayfa |
| Güvenli alan | Altyazı uzunluğuna, yönlendirmeye ve ek etkileşim öğelerine göre değişir; altyazı uzadıkça güvenli alan küçülür. TikTok'un güvenli alan dosyasını indir ve önizlemede kontrol et | Aynı sayfalar |

Spark Ads'te altyazı, hesap adı ve içerik organik paylaşımdan gelir; reklamveren çağrı düğmesini ekler. Etkileyici içeriğiyle Spark Ads kullanıyorsan paylaşımın reklam olduğu açıkça anlaşılmalı (SKILL.md, "İddialar ve mevzuat").

**TikTok'a özgü yönergeler (orijinal pakete göre):**
- Yerli (native) görünen içerik cilalı reklamdan iyi çalışır.
- İzleyip izlemeyeceklerine ilk iki saniye karar verir.
- Trend sesleri ve biçimleri kullan; ticari kullanım hakkı olan ses kütüphanesinden seç.
- Ekran yazısı şarttır; çoğu kişi sessiz izler.
- Yalnız dikey video (9:16) planla.

---

## X (Twitter) reklamları

**Orijinal pakete göre** (X'in [reklam kreatif özellikleri](https://business.x.com/en/help/campaign-setup/creative-ad-specifications) sayfası kontrol sırasında otomatik erişime kapalıydı; yayından önce sayfayı ve reklam yöneticisini kontrol et): gönderi metni 280 karakter, web sitesi kartı başlığı 70 karakter, kart açıklaması 200 karakter.

**X'e özgü yönergeler (orijinal pakete göre):**
- Sohbet havasında, gündelik ton; kısa cümleler.
- Gönderi başına tek net mesaj.
- Hashtag en fazla 1-2 (reklamda hiç olmaması çoğu zaman daha iyi).
- Değerlendirme aşamasındaki içerikte gönderi dizileri (thread) işe yarayabilir.
- Türkiye'de X daha çok haber ve gündem mecrasıdır; gündeme atlayan reklamda markanın kriz anlarında sessiz kalma kuralı olsun.

---

## Pazaryeri içi reklamlar

Trendyol, Hepsiburada, n11, Amazon.com.tr gibi pazaryerlerinin kendi reklam ürünleri (ürün ve mağaza reklamları) vardır; görsel ve metin kuralları satıcı panelindeki güncel yardım sayfasından alınır, burada sabit yazılmaz. Ürün kartı ve marj tarafı: `pazarlama:pazaryeri-listeleme` (Türkiye'ye özel skill; henüz yayımlanmadıysa `pazarlama:pazarlama-mevzuati` → `references/pazaryeri-ve-vergi.md`).

---

## Çok platformlu uyarlama

Aynı anda birden çok platform için yazarken en kısıtlı alandan başla:

1. **Meta başlığı** (öneri 27) ve **Google arama başlığı** (30): mesajı en sıkı hâline zorlar.
2. **Instagram Reels ana metni** (öneri 44): kanca ve tek fayda.
3. **TikTok reklam metni** (öneri 100) ve **Meta akış ana metni** (50-150): kanca + değer önerisi.
4. **LinkedIn giriş metni** (öneri 150): bağlam ve kanıt ekle.

Bu kademeli yaklaşım ana mesajın her yerde çalışmasını sağlar, sonra yer veren platformlarda zenginleştirir.

### Örnek kademe (hayalî kahve markası; uzunluklar betikle sayıldı)

| Alan | Metin | Karakter |
|---|---|---|
| Meta başlığı (≤27 öneri) | Siparişten sonra kavrulur | 25 |
| Google başlığı (≤30) | Taze kavrulmuş kahve çekirdeği | 30 |
| Reels ana metni (≤44 öneri) | Kavrum tarihi paketin üstünde, bak ve seç. | 42 |
| TikTok metni (≤100 öneri) | Marketteki çekirdeğin ne zaman kavrulduğunu biliyor musun? Bizimkinde tarih paketin üstünde. | 92 |
| LinkedIn giriş metni (≤150 öneri) | Ofis kahvesi için aylık abonelik: çekirdek siparişten sonra kavrulur, kavrum tarihi her pakette yazılı, fatura şirket adına kesilir. | 132 |

Teklifler (abonelik, kurumsal fatura) yalnız gerçekten sunuluyorsa yazılır.
