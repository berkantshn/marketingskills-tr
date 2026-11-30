# Dikey Kısa Video: Üretim Kuralları ve Üretici Biçimleri

TikTok, Instagram Reels ve YouTube Shorts için her 9:16 videonun altındaki platform zanaatı katmanı (iyi bir fikrin akışla karşılaştığında ayakta kalıp kalmayacağını belirleyen kısıtlar) ve büyüme ile ücretli reklamda düzenli olarak iyi giden, katmanlara ayrılmış bir üretici/UGC ve kurucu biçimleri kütüphanesi.

1. Bölüm (üretim kuralları) bu skill'in ürettiği **her** dikey video için geçerlidir: [sohbet-gorunumlu-video-reklamlar.md](sohbet-gorunumlu-video-reklamlar.md)'deki sohbet videoları, [hareketli-video-reklamlari.md](hareketli-video-reklamlari.md)'deki hareketli reklamlar ve aşağıdaki üretici biçimleri. 2. Bölüm biçim kütüphanesidir.

---

## 1. Bölüm: Dikey video kuralları

### Tuval

- **9:16, 1080 × 1920, 30 kare/sn, MP4** her üç platformda da güvenli bir ana dosyadır. Meta'nın reklam rehberi Reels ve Hikâyeler için 9:16'da 1440 × 2560 piksel öneriyor ([Meta reklam rehberi: Instagram Reels](https://www.facebook.com/business/ads-guide/update/video/instagram-reels)); Meta ana hedefse aynı kompozisyonu bu çözünürlükte dışa aktarabilirsin (aşağıdaki piksel değerlerini 4/3 ile çarp).
- TikTok akış içi reklamda dikey 9:16'yı öneriyor; en az 540 × 960, en fazla 500 MB ([TikTok: açık artırmalı akış içi reklam özellikleri](https://ads.tiktok.com/help/article/tiktok-auction-in-feed-ads), İngilizce).
- Google'a göre YouTube Shorts reklamlarına en uygun biçim 9:16 dikey videodur; yatay video da yayınlanır ama Shorts'ta üstü ve altı bulanık görünür ([Google Ads: YouTube Shorts reklamları, öğe özellikleri](https://support.google.com/google-ads/answer/16041697?hl=en), İngilizce).
- Herhangi bir çözünürlük veya yöndeki kaynak görüntü kırpılarak tuvali doldurur (`object-fit: cover`); karışık kaynak çözünürlükleri sorun değildir.

### Süre

| Platform | Resmî bilgi | Kaynak |
|---|---|---|
| YouTube Shorts | Reklam videosu en fazla 3 dakika olabilir ama Shorts akışında yalnız ilk 60 saniyesi oynar; 60 saniyenin altı öneriliyor, eylem odaklı reklamda 10-30 saniye | [Google Ads: YouTube Shorts reklamları](https://support.google.com/google-ads/answer/16041697?hl=en), İngilizce |
| TikTok | Açık artırmalı akış içi reklamda (Spark dışı) en fazla 10 dakika; rezervasyonlu akış içi reklamda 5-60 saniye, öneri 9-15 saniye | [TikTok: açık artırmalı akış içi](https://ads.tiktok.com/help/article/tiktok-auction-in-feed-ads), [rezervasyonlu akış içi](https://ads.tiktok.com/help/article/tiktok-reservation-in-feed-ads-reach-frequency?lang=en), İngilizce |
| Instagram Reels ve Hikâyeler | Ölçü ve metin önerileri Meta'nın reklam rehberinde; süre sınırı yerleşime ve reklam türüne göre değişir, Reklam Yöneticisi'nde kontrol et | [Meta reklam rehberi: Instagram Reels](https://www.facebook.com/business/ads-guide/update/video/instagram-reels) |

### Güvenli alanlar (en çok atlanan kısıt)

Platform arayüzü karenin kenarlarını kapatır: eylem sütunu (beğen, yorum, paylaş), altyazı yığını, müzik düğmesi ve hesap satırı videonun *üstüne* biner. Bu bantlara düşen yazı veya önemli görsel kapanır.

**Resmî değerler:**
- **Meta (Hikâyeler ve Reels):** metin, logo ve önemli öğeleri üstün yaklaşık %14'ünden, altın yaklaşık %35'inden ve yanların yaklaşık %6'sından uzak tut ([Meta reklam rehberi: Instagram Reels](https://www.facebook.com/business/ads-guide/update/video/instagram-reels)). 1080 × 1920 tuvalde bu üstte yaklaşık 270, altta yaklaşık 672, yanlarda yaklaşık 65 pikseldir.
- **TikTok:** güvenli alanın boyutu videonun yönüne, reklam altyazısının uzunluğuna ve ek etkileşim öğelerine göre değişir; TikTok indirilebilir güvenli alan dosyaları veriyor ve önizlemeyle canlı sürüm arasında küçük farklar olabileceğini söylüyor ([TikTok: açık artırmalı akış içi](https://ads.tiktok.com/help/article/tiktok-auction-in-feed-ads), İngilizce). Sabit bir piksel değeri yok; dosyayı indirip üst üste koy.
- **YouTube Shorts:** Google sağ paneldeki beğen, beğenme, yorum ve paylaş düğmelerini ve Performance Max'te 3. saniyede beliren çağrı düğmesini anlatıyor ama sayısal bir güvenli alan vermiyor (yukarıdaki Shorts sayfası). Önizlemede kontrol et.

**Orijinal paketin platformlar arası en kötü durum bandı** (uygulayıcı kaynağından, TikTok ve Reels arayüzlerinin üst üste konmasıyla; resmî değer değil): 1080 × 1920'de üstte 220, altta 500, solda ve sağda 180 piksel boş. Sağdaki 180 eylem sütunu için, soldaki simetri için.

**Pratik bant (bu skill'in varsayılanı):** iki listenin büyüğünü al. Üstte **270**, altta **672**, yanlarda **180** piksel boş bırak; geriye y = 270 ile y = 1248 arasında, ortalanmış **720 × 978**'lik bir yazı bandı kalır. Bütün altyazıları ve işi taşıyan görselleri bu bandın içine yerleştir. Yalnız TikTok'a gidecek bir videoda alt boşluğu TikTok'un güvenli alan dosyasına göre daraltabilirsin. Büyük bir yayından önce güvenli alan katmanıyla önizle; arayüzler uygulama güncellemeleriyle kayar, değerleri ara ara yeniden doğrula.

### Altyazı stili (klasik TikTok görünümü)

Beyaz dolgu, siyah kontur, **arka plan kapsülü yok**: reklam gibi değil, organik gibi okunan yerli görünüm.

```css
color: #fff;
font-family: "TikTok Sans", sans-serif;  /* veya ona yakın değişken bir tırnaksız yazı tipi; göm, yüklü olduğunu varsayma */
font-weight: 700;
paint-order: stroke fill;                  /* konturu dolgunun arkasına al: harfler keskin kalır */
-webkit-text-stroke: 8px #000;
text-shadow: 0 2px 10px rgba(0, 0, 0, 0.35);
```

- **Altyazılar duraktır:** giriş/çıkış geçişi yok. Altyazı kendi penceresinin ilk karesinde tam görünür ve penceresi video parçasıyla birebir eşleşir (aynı başlangıç, aynı bitiş). Hareketli altyazı "bir marka yapmış" diye okunur.
- **Banda sığacak biçimde boyutlandır.** Yaklaşık 58 pikselden başla ve metin güvenli banda sığana kadar yaklaşık 2'şer piksel küçült; alt sınır yaklaşık 26 piksel (orijinal pakete göre). Sığdırma kutusunu bandın yüksekliğine göre ayarla (orijinalin 1200'lük bandında yaklaşık 1150; yukarıdaki 978'lik bantta daha küçük). Bandı asla taşırma, harfi ortasından kesme. Uzun, duvar gibi kanca metinleri *desteklenen* bir girdidir, hata değil; yalnız küçülürler. Yazı tipi gerçekten yüklendikten sonra (`document.fonts.ready`) yeniden ölç ki boyutlandırma yedek yazı tipine değil gerçek yazı tipine göre yapılsın.

### Türkçe ekran yazısı ve altyazı

- **Harfleri kontrol et.** Kullandığın yazı tipinde ç, ğ, ı, İ, ö, ş, ü glifleri olmalı; yoksa tarayıcı o harfi yedek yazı tipinden çizer ve kelimenin ortasında yazı tipi değişir. Her yazı tipini bu harfleri içeren bir deneme cümlesiyle önizle ("Işığı söndür, çağrıyı şimdi gör").
- **Büyük harf dönüşümü dile bağlıdır.** CSS'te `text-transform: uppercase` Türkçe kurala yalnız öğede `lang="tr"` varsa uyar ("i" → "İ"); yoksa "INDIRIM" çıkar. Kodla büyük harfe çeviriyorsan dil duyarlı işlev kullan veya metni baştan büyük harfle yaz. "ı" ve "i" küçük harfe dönüşte de karışır.
- **Kelimeler eklerle uzar.** İngilizce şablonlardaki 2-3 kelimelik altyazı grupları Türkçede çoğu zaman 1-2 kelimeye iner; uzun bir kelimeyi ("kullanabileceğiniz") tek satıra sığdırmak için yazı boyutu küçülür. Kelimeyi heceden bölme (`hyphens: none`); gerekirse cümleyi kısalt.
- **Okuma süresini sesli okuyarak ver.** Her altyazı grubunu en az bir kez rahatça sesli okunabileceği kadar ekranda tut; hızlı kurguda anlamı taşıyan kelimeyi (fiyat, ürün adı) ayrı bir gruba koy. Sabit bir "saniyede kelime" kuralı yerine taslağı sessiz izleyen birine göster.
- **Otomatik altyazıyı düzelt.** Konuşmadan metne araçlar Türkçede ş/s, ı/i ve özel ad eklerinde ("Trendyol'da", "İzmir'e") hata yapabilir; yakmadan önce metni senaryoyla satır satır karşılaştır. Altyazı dosyalarını (SRT, ASS) UTF-8 kaydet.
- **Hitap ve büyük harf kuralı** reklam metniyle aynı: aynı videoda sen/siz karışmaz; tamamı büyük harf kancada "İ" kontrolü yapılır.

### Ses varsayılanları (organik ve gömülü müzik kararı)

- **Klip seslerini varsayılan olarak kapat; sesi tek bir müzik parçası taşısın.** Klip başına ses isteğe bağlıdır (ör. üreticinin sesini tam bırak, ara görüntüyü sustur).
- **Müziği son yaklaşık 0,8 saniyede kıs:** sessizliğe sert kesme bozuk gibi okunur.
- **Organik karar:** organik TikTok/Reels'te çoğu zaman **müzik gömmeden** paylaş ve trend sesi *uygulama içinde* ekle (orijinal pakete göre platform algoritması yerli/trend sesi ödüllendiriyor; uygulama içi ses başkaları tarafından da bulunup eklenebiliyor). Ücretli reklamda ve yerli ses ekleyemediğin her yerde **müziği göm**. Bu tek karar organik erişimi belirgin biçimde etkiler.
- **Ticari kullanım hakkı:** reklamda yalnız ticari kullanıma açık müzik kullan (platformun ticari müzik kütüphanesi veya lisanslı kütüphane). Organik paylaşımda kullanılabilen popüler bir şarkı, ücretli reklamda hak sahibinden ayrıca lisans ister.

### Belirlenimcilik (kodla üretiyorsan)

Çıktılar yeniden üretilebilir olmalı: çıktı alırken saat (`Date.now()`), `Math.random()` veya ağ isteği yok. Aynı girdi → her seferinde aynı MP4. (Remotion, Hyperframes veya bir ffmpeg hattı için de geçerli; çerçeve seçimi için `pazarlama:video` (henüz yayımlanmadıysa orijinal paketteki `video`).)

---

## 2. Bölüm: Üretici biçimleri kütüphanesi

Büyüme ve ücretli reklamda düzenli olarak iyi giden, UGC ve içerik üreticisi odaklı kısa video biçimleri. Her biri senaryo değil, bir *yapıdır*: kendi görüntünü ve kancanı ver. Hepsi 1. Bölüme uyar.

**Katmanlar** bir biçimi tek eksende sıralar: soğuk bir reklamı *yeni kitlelere ölçekler* mi (tek boynuzlu ölçekleyici), yoksa yalnız *huninin orta ve alt kısmındakileri dönüştürür* mü (yardımcı oyuncu)? **S** = hem soğukta ölçeklenen hem ağır eğitim taşıyan nadir biçimler. **A** = iyi ölçeklenir. **B** = doğru koşullarda sağlam yardımcı oyuncu. **C** = duruma bağlı veya operasyonu zor (hak, belirli yetenek ya da gerçekten yakalamaktansa canlandırmak daha iyi). Katmanlar arasında *portföy* kur; her biçimin ölçeklenmesini bekleme. Uygulayıcıların yorumuna göre (Meta'nın değil) Meta'nın dağıtımı persona temelli çalıştığı için üretici önde olan biçimler (konuşkan anlatıcı, soruşturma, otorite, VSL) üst sıralarda: personalara zaten takip ettikleri üreticiler üzerinden doğal yoldan ulaşıyorlar. 51 biçimin tam haritası için [meta-kreatif-bicimleri.md](meta-kreatif-bicimleri.md), katman ve portföy mantığı için `pazarlama:reklam-yonetimi` → `references/meta-karar-sistemi.md`.

**Bütün üretici biçimleri için Türkiye kuralı:** içerik üreticisinin hesabından veya üreticinin yüzüyle yayınlanan her reklamda paylaşımın reklam olduğu ilk bakışta anlaşılmalı; "Reklam" veya "Tanıtım" ibaresi diğer etiketlerden önce gelir. Sorumluluk reklam verende de; sözleşmeye yaz, yayından önce kontrol et. Ayrıntı `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (hukuki tavsiye değildir).

### Biçim 1: Tepki + demo (sert kesme) · A

**Biçim:** kanca altyazılı üretici tepki klibi → **sert kesme** → uygulama/ürün demosunun ekran kaydı. Toplam yaklaşık 9-12 saniye.

```
[ tepki · ~3 sn · kanca altyazısı ] → [ demo · tam uzunluk · isteğe bağlı sonuç altyazısı ]
```

- **Ne zaman:** gerçek hissettiren bir üretici tepkin (veya bulabileceğin) ve net bir demon var. Uygulamalar ve araçlar için UGC'nin iş atı.
- **Kanca altyazısı** tepki parçasının üstünde durur ve bütün satışı yapar; reklam odur. Ürün iddiası gibi değil, tepkinin iç sesi gibi yaz ("tam sipariş verecektim, uygulama beni vazgeçirdi").
- **Mekanizma sert kesmedir:** geçiş yok. Tepki dikkati kazanır, kesme karşılığı verir. Demonun üstündeki isteğe bağlı ikinci altyazı sonucu oturtur ("bu ay 12 dürtüsel alışverişten vazgeçtim"; gerçek kullanıcı verisiyse).
- Kaynak: girdi darboğazı gerçek UGC tepkileridir; biçim tepkinin samimiyeti kadar iyidir.

### Biçim 2: "Gevezelik yok" bölünmüş ekran öğretici · B

**Biçim:** sessiz, hızlı bir öğretici. Tam ekran giriş → **50/50 bölünmüş ekran** (bir yarıda yazma/eylem, öbür yarıda canlı sonuç), adım altyazıları iki yarının birleştiği çizgide. "...ama gevezelik yok" vaadi = saf değer, konuşma yok.

```
[ giriş · tam ekran · kanca ] → [ bölünmüş: girdi | çıktı · birleşim çizgisinde sıralı adım altyazıları ]
```

- **Ne zaman:** *göstermenin* anlatmaktan iyi olduğu nasıl yapılır videoları: kurulum akışları, istem anlatımları, araç öğreticileri. Satış noktası sessizliktir (insanlar sessiz izler; "gevezelik yok" yüksek niyetlileri süzer).
- **Adımları altyazılar taşır:** sıralı, durağan, her vuruşa bir tane, iki yarı da görünür kalsın diye birleşim çizgisinde. 1. Bölümdeki gibi boyutlandır.
- Dış ses yok; yalnız müzik (organik ses notuna bak). Temposu sıkı olsun; ölü an izlenme süresini öldürür.

### Biçim 3: Yeşil perde tepkisi · A

**Biçim:** bir video tam ekran oynar; üretici **arka planından kesilip** (yeşil perde veya bölütleme) üstüne bindirilir ve alttaki içeriğe tepki verir ya da onun üstüne anlatır. İsteğe bağlı olarak ortada başlar, sonra küçülüp köşeye çekilir ve alttaki video sahneyi alır.

```
[ tam ekran video (ör. ekran kaydı / başka bir paylaşım) + kesilmiş üretici katmanı · isteğe bağlı kanca yazısı ]
```

- **Ne zaman:** bir trende, bir ekran kaydına veya kendi ürününe tepki: TikTok'un yerli "şuna bir tepki vereyim" biçimi. Yorum gibi okunur; algoritma ve izleyici bunu organik sayar.
- **İki ses birlikte olabilir** (alttaki video + üretici); varsayılan susturma kuralının istisnası, çünkü tepki sesi asıl şeydir.
- İmza vuruşu köşeye çekilmedir (üretici varlığını göstermek için büyük başlar, sonra içeriğe yer açmak için küçülür).
- **Türkiye notu:** başkasının paylaşımını reklamda göstermek hak sahibinin iznini ister; rakibin paylaşımına tepki veriyorsan rakibin adı, logosu ve ayırt edici unsurları görünmez (karşılaştırmalı reklam kuralı).

### Biçim 4: Konuşkan anlatıcı (yapper) · A

**Biçim:** tek bir üretici doğrudan kameraya konuşur ve ürününe varan kişisel bir hikâye anlatır. Kesme gerekmez; reklam hikâyenin *kendisidir*. Yaklaşık 20-60 saniye.

```
[ kameraya konuşan üretici · önce kanca cümlesi · kişisel hikâye → çözüm olarak ürün ]
```

- **Ne zaman:** *doğru* üreticin (izleyicinin bir basamak üstünde okunan, heyecanlı ve belirli konuşan biri) ve gerçek bir anlatı yayı olan *yazılı* bir hikâyen var. Tutturması zor (üretici + senaryo + mekân birlikte çalışmalı) ama tuttuğunda soğuk kitlede ölçeklenir.
- **Mekanizma:** ürün iddiasıyla değil güçlü bir görüş veya hikâye kancasıyla aç ("Bu uygulamayı üç kez iptal etmeye çalıştım"). Yapı: kanca → hikâye → dönüm noktası olarak ürünün girişi; asla özellik listesi. Altyazılar açık (1. Bölüm stili); düşük prodüksiyonlu mekân (araba, yürüyüş, tek bir köşe) yerli okunur. Düz enerji öldürür; biçimi sunuş taşır.
- Darboğaz oyuncu seçimidir: biçim yanlış senaryodan çok yanlış üreticide batar.

### Biçim 5: Amatör soruşturma · A

**Biçim:** bir üretici izleyici adına ürününü, nişini veya bir soruyu "soruşturur": yerleri gezer, seçenekleri karşılaştırır, iddiaları test eder. Keşif yayı izlenme motorudur.

```
[ üretici soruyu kurar · gidip araştırır (gerçek görüntü) · bulgu olarak ürününe varır ]
```

- **Ne zaman:** ürünün karşılaştırmada kazanıyor veya incelemeye dayanıyor; soruşturma tavsiyeyi iddia etmek yerine hak eder. Reklam değil içerik gibi oynadığı için soğukta ölçeklenir.
- **Mekanizma:** gerçek bir soru kur ("Uzatılmış garanti gerçekten değer mi?"), üretici kamerada emek versin, ürünün bir sponsor yuvası olarak değil *soruşturmanın vardığı sonuç* olarak çıksın. Gerçek dünya çekimi (mekânlar, karşılaştırmalar) inandırıcılıktır.
- **Türkiye notu:** karşılaştırılan rakip mağazaların, ürünlerin ve tabelaların adı, logosu ve ambalajı görüntüde seçilmesin (buğula veya kadraj dışında bırak). Mağaza içinde çekim için izin al; görüntüdeki kişiler için aşağıdaki sokak röportajı notuna bak.

### Biçim 6: Davut ile Golyat · A

**Biçim:** markayı büyük bir sektöre, yerleşik bir oyuncuya veya bozuk bir düzene (Golyat) karşı mazlum (Davut) olarak konumla. İzleyicinin seni desteklemek istediği bir hikâye.

```
[ Golyat'ı adlandır (kötü adam / bozuk alışkanlık) · markanın ona karşı mücadelesi · neden kazandığın / nasıl farklı olduğun ]
```

- **Ne zaman:** gerçek bir karşıtın var: hantal bir yerleşik oyuncu, insanları kazıklayan bir sektör alışkanlığı, seninkinden kötü bir kategori varsayılanı. Hikâye izleyiciye kazanmanı *istetir*.
- **Mekanizma:** Golyat'ı somut, riski duygusal yap; markanın kuruluş anı ("bunu kurduk çünkü X bozuktu") onu besler. Kurucu sunumuyla doğal olarak eşleşir. Gerçek olmayan bir kötü adam üretme; biçim gerçek bir karşıtla yaşar ya da ölür.
- **Türkiye notu:** Golyat'ı adıyla, logosuyla veya tanınır ambalajıyla değil, kategori ya da alışkanlık olarak an ("kavrum tarihi yazmayan paketler", "kullanıcı başına ücret alan programlar").

### Biçim 7: Otorite · A

**Biçim:** belgeli bir uzman (mühendis, diyetisyen, mali müşavir, usta) ürünü uzmanlığının gücüyle sunar veya önerir.

```
[ kamerada uzman (ünvanı açık) · alanındaki problem · bu ürünün neden doğru cevap olduğu ]
```

- **Ne zaman:** güvenin kapı olduğu, çok rekabetçi nişler (takviye, cilt bakımı, sağlık, düzenlenmiş her şey); ünvanın UGC'nin yapamadığı iknayı yaptığı yerler. Üretici UGC'sinin ötesinde doğrulama ve kreatif çeşitliliği ekler.
- **Mekanizma:** uzman gerçek, iddialar doğru ve kanıtlı olmalı; bu biçim mevzuat riskine en yakın olanıdır. Sağlık, tıp ve finans iddialarını hukuk incelemesinden geçir; ünvan uydurma, uzmanın ağzına söz koyma. Skill'in dayanaklı girdiler kurallarına sıkı sıkıya uyar.
- **Türkiye notu:** hekim, diş hekimi, eczacı gibi sağlık meslek mensuplarının reklamda yer alması ayrıca sıkı kurallara bağlıdır; uzmanı ve iddiayı yayından önce bir hukukçuya kontrol ettir.

### Biçim 8: VSL (video satış mektubu) · S

**Biçim:** satmadan önce öğreten uzun (60 saniyeden birkaç dakikaya) doğrudan satış videosu: problem → mekanizma → kanıt → teklif.

```
[ kanca + problem · neden oluyor (mekanizma) · çözüm + kanıt · teklif + çağrı ]
```

- **Ne zaman:** satış *önceden eğitim* istiyor: sağlık, zindelik, spor, finans; alıcının dönüşmeden önce mekanizmayı anlaması gereken her şey. Hem soğukta ölçeklenen hem ağır öğretim taşıyan nadir biçimlerden; bu yüzden S katmanı.
- **Mekanizma:** zanaat senaryodadır: sıkı bir problem kancası, inandırıcı bir mekanizma, üst üste kanıt ve net bir teklif. İzlenme vuruş vuruş kurulur (açık döngüler, senaryonun ortasında yeni bir olgu ekleyen dönüşler). Baştan sona altyazı; gerçek bir kişi de ara görüntü üstüne dış ses de çalışır. Önce bir yazı disiplinidir; senaryoya yatırım yap.
- **Uzunluk notu:** YouTube Shorts akışında yalnız ilk 60 saniye oynar (yukarıdaki Süre tablosu); uzun VSL'yi Shorts için ayrıca kısalt.

### Biçim 9: Yeşil perde yorumu · A

**Biçim:** üretici tam kare görsellerin (ekran görüntüleri, ürün çekimleri, grafikler, bir web sayfası) *üstüne* konuşur; eğitici bir görüşü andığı görselle eşleştirir. (3. biçimdeki tepkiden farklı: bu bir paylaşıma tepki değil, *öğreten* bir katman.)

```
[ kesilmiş üretici + arkasında tam kare başvuru görselleri · ekrandakiyle eşleşen eğitici anlatım ]
```

- **Ne zaman:** giyim ve şeyi *anlatırken göstermenin* yalnız konuşmaktan iyi olduğu eğitici açılı her şey. Yorum/öğretim gibi okunur; dağıtım bunu organik sayar.
- **Mekanizma:** arka plan görselini anlatımın her vuruşuna göre değiştir (görsel her zaman o anki noktayı göstersin). Üreticinin sesi taşır; görüşü gerçekten faydalı tut, kılık değiştirmiş bir satış konuşması değil.
- **Türkiye notu:** arkada rakibin sayfası veya ürünü görünecekse karşılaştırmalı reklam kuralı uygulanır (ad, logo, ayırt edici unsur yok).

### Biçim 10: Konuşma · B

**Biçim:** gerçek bir alışveriş içinde iki kişi (röportaj, diyalog, karşılıklı konuşma); ürün konuşmanın içinde doğal olarak çıkar.

```
[ konuşan iki kişi · gerçek bir soru/cevap alışverişi · ürün diyaloğun parçası olarak girer ]
```

- **Ne zaman:** gerçek hissettiren bir ikili dinamik kurabiliyorsun ve ürün doğal bir konuşma anına oturuyor. Sağlam yardımcı oyuncu; soğukta ölçeklendiğinden çok dönüştürür.
- **Mekanizma:** uygulaması zor; kimya ve doğallık her şeydir, ezber kokan diyalog öldürür. En iyisi, alışverişin gerçek bir itirazı ortaya çıkarıp akış içinde cevapladığı hâldir.

### Biçim 11: Düet / tepki · C (hak gerekir)

**Biçim:** başka bir üreticinin videosuna tepki ver, düet yap veya ekle (stitch): yorumun onun klibinin yanında veya ardından.

```
[ özgün üreticinin klibi · ona cevap veren tepkin / düetin / eklemen ]
```

- **Ne zaman:** cevap vermeye değer belirli bir paylaşım var ve yeni kitle cepleri açıyor. Duruma bağlı.
- **Mekanizma:** özgün üreticinin görüntüsünü ücretli reklamda kullanmak için **hak almalısın**; operasyonel kapı kreatif değil, budur. Temizlenmiş hak yoksa reklam olarak yayınlama.

### Biçim 12: ASMR · C

**Biçim:** duyuları öne çıkaran, sesin yönettiği video (tıklatma, kutu açma, uygulama, doku); ürün duyusal nesnedir.

```
[ yakın plan duyusal eylem · ürün önde · sesi ASMR taşır (dış ses yok) ]
```

- **Ne zaman:** duyusal deneyimin cazibenin *kendisi* olduğu evcil hayvan, güzellik, yiyecek veya dokunsal ürünler. Duruma bağlı ve doğru ASMR üreticisini ister.
- **Mekanizma:** varsayılan susturma kuralını bozar (asıl şey sestir), temiz kaydet. Gerçekten ASMR çeken bir yetenek ister; genel bir üretici duyusal zanaatı taklit edemez.

### Biçim 13: Sokak röportajı · C ("çoğu zaman canlandırmak daha iyi")

**Biçim:** sokaktaki insanlara sorular (gerçek veya yeniden kurgulanmış), ürününe veya kategori sorusuna içten tepkileri yakalar.

```
[ sokak kurulumu · yoldan geçenlere soru · içten cevaplar → senin açın ]
```

- **Ne zaman:** senaryosuz halk tepkisinin inandırıcılığını istiyorsun. Duruma bağlı ve dürüstçe yakalaması operasyonel olarak ağır.
- **Mekanizma:** dürüst yakalama zahmetli (izin formları, boşa giden çekimler, hava, şans); bu yüzden biçim çoğu zaman aynı görsel dille **kurgulanıp canlandırılırsa** daha iyi olur: canlandırma daha hızlı, kontrol edilebilir ve aynı okunur. Canlandırırsan iddiaları gerçek tut (dayanaklı girdiler yine geçerli) ve canlandırmayı gerçek bir müşteri deneyimi gibi sunma.
- **Türkiye notu:** tanınabilir yüz ve ses kişisel veridir; görüntüsü ve sesi reklamda kullanılan herkesten bu kullanım için açık rıza al ve ispatlanabilir biçimde sakla, arka planda kalan tanınabilir kişileri buğula. Ayrıntı `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` (hukuki tavsiye değildir).

### Kurucu / organik vlog yapıları

**Kurucunun yönettiği video reklamları** ve organik görünümlü marka içeriği için dört anlatı yapısı (Oren John) kurucuya *söyleyecek* bir şey verir; bir çekim ve kurgu sistemi de üretimi hızlandırır. Bunlar ayrı bir katman değildir; konuşkan anlatıcı, soruşturma veya vlog videosunun *içindeki* hikâye yayıdır. Kurucu içeriği çoğu zaman bir markanın *ilk* kazananıdır: markayı *neden* kurduğunu anlatmak aynı problemi yaşayan alıcıyla kendiliğinden bağ kurar.

**Dört yapı (yayı seç, sonra ona göre çek):**
- **Kahramanın yolculuğu:** işletmede ne oluyorsa şu yaydan geçir: problem → arka plan → deneme → başarısızlık → aydınlanma → atılım → merak uyandıran son. Yeniden çerçeveleme olaylardan daha önemlidir. *Daha az* paylaşmanı sağlar; insanlar yolculuğu takip ettiği için haftada bir harika hikâye-vlog günlük içeriği yenebilir. (Bu yay için ham durumu *yalnız taslak için* bir dil modelinden geçirmek sorun değil: marka/persona bağlamını ver, 60-90 saniyelik bir kahramanın yolculuğu taslağı iste, sonra kelimeleri kendin yaz.)
- **Hesap:** kaldıraç olarak para: maliyet dökümü veya sabit bütçe meydan okuması ("Meta reklamlarına [tutar] TL harcadım. İşte dökümü."). *Beklenmedik ucuzluk* pahalıdan iyi gider; karşılanabilirlik sorusu içten merak yaratır. Lüksü kanca yapma; ölçeklenmez ve gösteriş gibi okunur. Tutarlar gerçek ve tarihli olsun.
- **Parlak nesne:** izleyicinin görmediği ve senin *erişimin* olan görsel olarak yeni bir şeye çapa at (atölyen, bir makine, bir zanaat süreci, bir fuar). Parayı veya lüksü asla parlak nesne yapma.
- **Uzmanlıkla niş rehberi:** gerçek dünyayı mesleki merceğinden anlat ("bir iç mimar olarak bundan kaçınırdım", mağazada çekilmiş). *Öğrenen* bakış açısı da çalışır; yalnız hangisi olduğunu dürüstçe söyle. Herkes arabasında konuşurken dışarı çıkmak kısa yoldur.

**Üç çekimli çekim sistemi** (yukarıdakilerin hepsini hızlandırır):
- Her anı **üç biçimde çek: yakın / orta / geniş (0,5x)**; her andan en çok kullanılabilir görüntüyü al.
- **Yalnız 2-3 saniyelik klipler:** çok sayıda küçük klip, asla uzun dolaşan çekimler yok (zaman çizelgesinde kolay birleşir).
- **Hareket kuralı:** konu hareket ediyorsa telefonu sabit tut; hiçbir şey hareket etmiyorsa yavaş bir yaklaşma veya yana kayma ekle.
- Önce etkinliği yap, sonunda (yaklaşık 5 dakika) geri dönüp 10-12 şeyin üç açısını topla; daha az bölünürsün.
- Her gezi için telefonda tek klasör; tek en iyi **"kanca çekimini" favorilere ekle** ki açılış önceden seçilmiş olsun. Kendinden **en az 5 çekim** al; hikâyeyi birbirine bağlayan sensin.

**0,5-1 saniyelik kesme formülü** (kurgu): her çekim **0,5-1 saniye**; 45 saniyelik bir dış ses yaklaşık 45 tane bir saniyelik çekime dönüşür. Önce dış sesi/konuşma kaydını al, klipleri altına diz, sırala, kırp. Orijinal pakete göre CapCut'ta veya Instagram'ın Edits uygulamasında kes; Premiere/DaVinci'ye uzanma. Bu kesme temposu 1. biçimdeki sert kesmenin vlog hızındaki kuzenidir ve görüntünün yavaş değil enerjik okunmasını sağlar.

---

*Dikey video kuralları (güvenli alan bandı, altyazı tarifi, otomatik boyutlandırma, organik ve gömülü ses) ile ilk üç üretici biçimi, orijinal pakete göre Daniel Hangan'ın `reelclaw-templates` projesinden damıtıldı (HeyGen'in HyperFrames'i üzerine kurulu; TikTok Sans, SIL OFL 1.1 lisansıyla dağıtılıyor); kalıplar kaynağıyla anıldı, kod alınmadı. Katmanlı biçim kütüphanesi (konuşkan anlatıcı, soruşturma, Davut ile Golyat, otorite, VSL ve katman mantığı) Dara Denney'nin Meta kreatif türleri sıralamasından; kurucu/organik vlog yapıları, üç çekimli çekim sistemi ve 0,5-1 saniyelik kesme formülü Oren John'un vlog ve konuşma rehberlerinden uyarlandı; kaynaklar anıldı, anlatım yeniden yazıldı. Güvenli alan sayıları resmî değerlerle uygulayıcı bandının birleşimidir; güncel uygulama arayüzüne göre yeniden doğrula. Bunları üretmek için çerçeve ve araç seçimi: `pazarlama:video` (henüz yayımlanmadıysa orijinal paketteki `video`).*
