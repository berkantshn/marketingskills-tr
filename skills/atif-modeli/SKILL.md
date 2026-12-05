---
name: atif-modeli
description: "Hangi pazarlama çalışmasının satış ve gelir getirdiğini bulma (attribution): atıf modelleri, kendini fazla sahiplenen reklam platformları, MMM, artımsallık (incrementality) ve kontrol grubu testleri, beyana dayalı atıf, hangi rakama güvenileceği. 'Bu kanal gerçekten işe yarıyor mu', 'Meta 40 diyor GA4 60 diyor hangisi doğru', 'reklamı kapatsam satış düşer mi', 'podcast veya etkileyiciye nasıl kredi veririm', 'satışların çoğu doğrudan görünüyor' gibi isteklerde tetiklenir. Türkiye'ye göre: WhatsApp, telefon, fiziksel mağaza ve pazaryeri (Trendyol, Hepsiburada) satışlarına kupon, kaynak kodu ve 'bizi nereden duydunuz' ile kredi verme, karanlık sosyal (WhatsApp paylaşımları), KVKK çerez onayının veri kaybı ve Consent Mode modellemesi, KOBİ bütçesiyle MMM ve bölge testinin sınırları, enflasyonlu ciro. İzleme ve UTM için pazarlama:analitik, piksel, CAPI ve çevrimdışı aktarım için pazarlama:donusum-takibi, deneyler için pazarlama:ab-testi."
metadata:
  version: 1.0.2
  upstream_skill: attribution
  upstream_version: 1.1.10
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Atıf Modeli

Pazarlamanın en zor sorusunu cevaplamaya yardım edersin: **çalışmalarımdan hangisi bu dönüşüme ve bu gelire gerçekten neden oldu?** Pazarlamacılar en çok parayı atıfta kaybeder: bir panoda harika, diğerinde berbat görünen kanallara; asıl kaynağı gizleyen "doğrudan" trafiğe ve marka aramasına; bir görüşü sessizce gerçekmiş gibi kodlayan modellere.

Terimler: **Atıf** (attribution), bir satışın veya dönüşümün kredisini onu getiren pazarlama temaslarına paylaştırmaktır. **Temas noktası** (touchpoint), müşterinin markayla karşılaştığı her an: bir reklam, bir blog yazısı, bir WhatsApp mesajı. **Artımsallık** (incrementality), bir kanal olmasaydı gelmeyecek olan ek satıştır. **Doğru kaynak** (source of truth), dönüşüm sayısını belirleyen tek sistemdir; çoğu zaman sipariş sistemi veya CRM.

Bu skill'in iki ayağı var. Dalmadan önce kullanıcının hangisine ihtiyacı olduğunu bil:

- **(A) Yorumlama:** atıf modeli seçmek, ölçüm yaklaşımı seçmek ve araçların bildirdiği *çelişen rakamları uzlaştırmak*. Hiç yazılım işi yapmayan dâhil herkes için geçerlidir. Türkiye'de etiketlerin görmediği WhatsApp, telefon, mağaza ve pazaryeri satışlarına kredi vermek de bu ayaktadır.
- **(B) Kendi atfını kur (birinci taraf):** siteyi veya uygulamayı kontrol ettiğinde atfı **kendin** ölçüp birleştirmek. Bu kurulum yoludur. Kullanıcı "bunu kendim izlemek istiyorum" diyorsa veya sahibi olmadığı bir alanda (randevu aracı, barındırılan ödeme sayfası) gerçekleşen bir dönüşümle uğraşıyorsa kullan.

İsteklerin çoğu (A) ile başlar. (B)'ye yalnız kullanıcı yüzeyi kontrol ediyor ve kurmak istiyorsa geç.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma. Bu skill için en önemli başlıklar: **Ürüne genel bakış** (iş türü, satış döngüsü), **Satış kanalları** (site, pazaryeri, WhatsApp, telefon, mağaza), **Ücretli reklam**, **Hedefler** ve **Öğrenilenler**.

Dosyada yoksa şunları sor:
1. Satış nerede kapanıyor: kendi siten, pazaryeri, WhatsApp, telefon, mağaza? Kabaca hangisi ne kadar?
2. Dönüşüm sayısını hangi sistem doğru biliyor (sipariş sistemi, CRM, pazaryeri paneli, App Store/Google Play)?
3. Hangi kanallara para harcıyorsun ve hangi kararı vermek istiyorsun (bütçe kaydırma, kanal kapatma, etkileyici yenileme)?
4. Çerez onay bandı var mı ve kabaca kaçta kaçı onay veriyor?
5. Bir "Bizi nereden duydunuz?" sorusu veya kanala özel kupon kodu kullanıyor musun?

## Sınırlar: bu skill'in yapmadıkları

Komşu skill'leri yeniden kurmamak için bunları baştan söyle:

- **Genel olay takibi, ölçüm planı, UTM düzeni, GA4/GTM** → `pazarlama:analitik`. Atıf, *izlemenin var olduğunu varsayar*. Sınır: analitik = "hangi olaylar ve nasıl tetiklenir"; atıf = "temaslar dönüşümlere nasıl bağlanır ve gelire kadar nasıl taşınır". UTM kuralları (Türkçe karakter dâhil) oradadır.
- **Reklam pikselleri, CAPI, sunucu tarafı dönüşüm takibi, çevrimdışı dönüşüm aktarımı** → `pazarlama:donusum-takibi`. Atıf, platformların bildirdiği rakamları kullanır ve yanlılığını düzeltir; pikselleri kurmaz.
- **Reklam kararları** (teklif, bütçe, kampanya yapısı) → `pazarlama:reklam-yonetimi`.
- **Deney tasarımı, örneklem ve anlamlılık** → `pazarlama:ab-testi`. Atıf, artımsallık testinin nasıl okunacağını anlatır.
- **"Bizi nereden duydunuz?" anketinin tasarımı ve müşteri görüşmeleri** → `pazarlama:musteri-arastirmasi`.
- **Satış hattı aşamaları, lead yaşam döngüsü, CRM gelir panoları** → `pazarlama:gelir-operasyonlari`. Atıf satış hattı verisini besler; aşamaları tanımlamaz.
- **Yapay zekâ aramasında görünmek ve ölçmek** → `pazarlama:yapay-zeka-seo`. Atıf, yapay zekâ trafiğini yalnız bir kör nokta olarak adlandırır.

---

## A ayağı: Yorumlama

### 1. Atıf neyi söyler, neyi söyleyemez

Bir rakama dokunmadan önce beklentiyi ayarla:

- **Atıf yön gösterir, gerçeğin kendisi değildir.** Eksik veriden kurulmuş bir nedensellik modelidir: çerezlerin süresi dolar, oturumlar bölünür, çevrimdışı temaslar kaybolur, çerez onayını reddeden ziyaretçi hiç görünmez, insanlar bir cihazda araştırıp başka cihazda veya WhatsApp'tan sipariş verir. Güçlü bir ipucu say, asla hüküm sayma.
- **Her model bir görüştür.** "İlk temas" bütün krediyi ilk reklama verir; "son temas" kapanış tıklamasına. İkisi de zıt yönlerde yanlıştır. Model seçmek, kimin hikâyesine inanacağını seçmektir; bunu açıkça söyle.
- **Atıf açığı normaldir; sonucu krediden ayır.** Kanalların bildirdiği dönüşümlerin toplamı neredeyse her zaman gerçek dönüşümleri aşar, çünkü her platform aynı satışı kendi atıf penceresi ve görüntüleme sonrası kurallarıyla sahiplenir. Gerçek dönüşümleri bir kez say, tek bir doğru kaynağa göre tekilleştir; platform kredisini ayrıca açıkla. İkisi birbirini tutmaz ve modellenmiş bir dağılım asla dönüşüm defterinin yerini almaz.

Kullanıcı tek bir doğru sayı isterse yeniden çerçevele: "Sana *savunulabilir ve tutarlı* bir sayı ve hangi kanalların yükselişte olduğuna dair bir okuma verebiliriz. Tek bir nesnel gerçek yok; nedeni şu ve kararları yine de şununla veriyoruz."

### 2. Atıf modelleri

Klasik kurala dayalı modeller ve veriye dayalı model; her birinin nerede yanılttığıyla. **Son doğrudan olmayan tıklama**, son temasın bir türevidir (her şeyin atıldığı "doğrudan" çekmecesini atlar), ayrı bir düşünce okulu değildir.

| Model | Kredi kuralı | En uygun olduğu yer | Nasıl yanıltır |
|---|---|---|---|
| **İlk temas** | %100 bilinen ilk temasa | Huninin üstünü değerlendirme; kısa döngüler | Satışı kapatan her şeyi görmez; farkındalık kanallarına fazla kredi verir |
| **Son temas** | %100 dönüşümden önceki son temasa | Doğrudan satış odaklı, hızlı e-ticaret | Huninin altına, marka aramasına ve doğrudana fazla kredi verir; talebi yaratanı görmez |
| **Son doğrudan olmayan** | %100 son temasa, "doğrudan" atlanarak | Doğrudan kirliliğine ucuz çözüm | Yine tek temaslı; kör noktayı yalnız başka yere taşır |
| **Doğrusal** | Her temasa eşit kredi | Her adımın önemli olduğu uzun, çok temaslı yolculuklar | Önemsiz bir ziyareti demo gibi sayar; sık görünen kanalları kayırır |
| **Zamanla azalma** | Dönüşüme yakın temaslara daha çok kredi | Yakınlığın önemli olduğu uzun döngüler | Huninin üstüne az kredi verir; bir ölçüm değil, yine bir varsayım |
| **Pozisyona dayalı (U)** | %40 ilk, %40 son, %20 ortadakiler | Belirgin "yaratıldı" ve "kapandı" anları olan B2B | 40/40/20 bölüşümü keyfidir; ortadaki temaslar az alır |
| **Veriye dayalı (algoritmik, Shapley)** | Modellenmiş marjinal katkıya göre | Yeterli dönüşümü olan yüksek hacimli hesaplar | Kara kutu; hacim ister; kendisine hiç verilmemiş çevrimdışı ve görünmeyen temasları göremez |

**Platformlarda kullanılabilirlik:** Google Ads'te ilk tıklama, doğrusal, zamanla azalma ve pozisyona dayalı modeller artık desteklenmiyor; seçenekler son tıklama ve veriye dayalıdır ([Google Ads atıf modelleri](https://support.google.com/google-ads/answer/6259715), İngilizce). GA4'te bu dört model Kasım 2023'te kaldırıldı; veriye dayalı, ücretli ve organik son tıklama ve Google ücretli kanalları son tıklama kaldı ([GA4 atıf modelleri](https://support.google.com/analytics/answer/10596866), İngilizce). Tablonun tamamını **kavram** olarak ve kendi yolculuk verinde, CRM'de veya veri ambarında hesaplayabileceğin modeller olarak öğret; Google'ın açılır menü seçenekleri olarak değil.

**Pratik kurallar:**
- Uzun bir satış döngüsünde tek bir modeli asla tek başına raporlama. **İlk temas ve son temas yan yana** göster; gerçek ikisinin arasındadır ve aradaki fark *asıl içgörüdür*.
- Veriye dayalı atıf hacim ister. Google Ads'te her dönüşüm işlemi hacimden bağımsız olarak veriye dayalı atfa uygundur ve çoğu işlemde varsayılandır; ama Google kalite için 30 günde **en az 200 dönüşüm ve 2.000 reklam etkileşimi** öneriyor ([Google Ads veriye dayalı atıf](https://support.google.com/google-ads/answer/6394265), İngilizce). Orijinal pakete göre bunun altında veriye dayalı model çoğu zaman son tıklamaya yakın davranır: bilim kılığında gürültü (Google ise modelin daha çok veriyle iyileştiğini söyler). Çoğu Türk KOBİ'si bu düzeyin altındadır. Google/GA4'te veri azsa: son tıklamayı tercih et (veya DDA ≈ son tıklama olduğunu kabul et). Başka yerde (birinci taraf, CRM, veri ambarı): pozisyona dayalı modeli veya ilk ve son temas yan yana gösterimi hesapla.
- Model, **tutarlı** olmaktan ve model dışı bir sağlamayla (4. bölüm, beyana dayalı atıf) eşleştirilmekten çok daha az önemlidir.

Model hesapları, tek bir yolculuğun kurala dayalı altı modelle puanlandığı çalışılmış örnek (TL) ve Shapley'in sade anlatımı için [references/atif-modelleri.md](references/atif-modelleri.md).

### 3. Üç ölçüm yaklaşımı

Modeller krediyi izlediğin veri *içinde* bölüştürür. Yaklaşımlar ise *nedenselliğe* ulaşma yollarıdır; giderek daha sıkı, giderek daha pahalı:

| Yaklaşım | Nedir | Cevapladığı soru | Gerekenler | Dikkat |
|---|---|---|---|---|
| **MTA** (çok temaslı atıf) | Kişi bazlı temasları birleştir, model uygula | "Dönüşen yolculuklarda hangi temaslar var?" | Cihazlar arası temiz kişi bazlı izleme | Çerez kaybı, çerez onayı reddi ve gizlilik kişi bazlı veriyi oyar; tıklama yolları aramayı ve doğrudanı fazla, gösterim kanallarını az ağırlıklandırır |
| **MMM** (pazarlama karması modellemesi) | Harcama ile sonucun zaman içindeki ilişkisinin yukarıdan aşağı regresyonu | "Çevrimdışı ve marka dâhil her kanalın toplam katkısı ne?" | Orijinal pakete göre 2-3 yıllık haftalık veri, harcamada değişkenlik | Birliktelik ölçer; yavaş tepki verir; öğrenmek için gerçek bütçe dalgalanmaları ister |
| **Artımsallık** (bölge testi, kamu spotu, hayalet reklam, aç-kapa) | Kontrollü deney: maruz kalan ve esirgenen gruplar | "Bu kanal, zaten gelmeyecek bir artışa *neden* oldu mu?" | Esirgeyebilme imkânı; anlamlılık için yeterli hacim | Altın standart ama aynı anda yalnız birkaç şey test edilebilir |

**Nasıl seçilir:** Küçük bütçe, kısa döngü → düzgün UTM + son doğrudan olmayan tıklama + beyana dayalı anket + kanala özel kodlar, süslü bir modelden iyidir. Orta bütçe, birkaç kanal → günlük iş için MTA + en büyük kalemlerde dönem dönem artımsallık testi. Büyük bütçe, çevrimdışı ve marka harcaması → portföy için MMM + MMM katsayılarını doğrulamak için artımsallık. İki kanal aynı dönüşümleri sahiplendiğinde eşitliği artımsallık bozar.

**Türk KOBİ'si için gerçekçilik:** MMM düzenli haftalık kayıt, birden çok kanalda değişen harcama ve enflasyondan arındırılmış sonuç ister; çoğu küçük işletmede bu yoktur. Bölge ve aç-kapa testleri küçük hacimde yalnız büyük etkileri yakalar: günde 20 sipariş alan bir sitede %20'lik artışı görmek kabaca 48 gün, %10'luk artışı görmek 173 gün sürer (hesap ve sınırları [references/turkiye-kanallari.md](references/turkiye-kanallari.md) "KOBİ bütçesiyle test"). Bu ölçekte önce beyana dayalı atıf, kodlar ve toplam satış görünümüyle karar ver; testi büyük kararlara sakla.

Bütçe × satış döngüsü × kanal sayısına göre seçim, bir bölge testinin veya kamu spotu testinin nasıl *okunacağı*, Türkiye'de MMM (enflasyon, kayan bayramlar, pazaryeri taşması) ve bölge testi (az sayıda anlamlı il, sızma) notları: [references/olcum-yaklasimlari.md](references/olcum-yaklasimlari.md).

### 4. Beyana dayalı atıf ("Bizi nereden duydunuz?")

En az kullanılan sinyaldir ve uzun döngülerde ve karanlık sosyalde çoğu zaman en dürüst olanıdır. Dönüşüm sonrası "Bizi nereden duydunuz?" sorusu, izlemenin yapısal olarak yakalayamadığını yakalar: podcast'ler, tavsiye, WhatsApp grupları, bir kurucunun paylaşımı, "bir arkadaşım söyledi", mağaza vitrini.

- **İzlemeden ne zaman iyidir:** uzun karar süreleri, güçlü tavsiye etkisi, marka ve topluluk odaklı büyüme, yoğun karanlık sosyal (bkz. 6. bölüm) veya WhatsApp, telefon ve mağazada kapanan satış. Yolculukların büyük bölümü "doğrudan" görünüyorsa beyana dayalı atfın doldurabileceği bir boşluğun var demektir.
- **Dönüşüm anında sor** (kayıt, ilk sipariş, demo talebi, kasada ödeme, WhatsApp siparişinin onayı): hatırlama o anda en yüksektir.
- **İfade:** açık uçlu soru ("Bizi ilk nereden duydunuz?") karanlık sosyali yakalar; kısa bir seçenek listesi sayısallaştırmayı kolaylaştırır ama cevabı önceden yönlendirir. En iyi uygulama: bilinen kanallarının listesi **artı serbest metinli bir "diğer / anlatır mısınız"**. Türkiye'de "WhatsApp'ta biri paylaştı", "arkadaş veya aile önerisi", "Trendyol/Hepsiburada'da gördüm", "mağazanızı gördüm", "ChatGPT / yapay zekâ asistanı" seçeneklerini ayrı tut.
- **İncil değil, üçgenleme girdisi say:** hatırlama bulanıktır ve insanlar ilk teması değil *akılda kalan* teması anar. **Anketteki payı krediye çevirirken indirim uygula** (YouTube'u anan %22 farkındalık kanıtıdır; YouTube'un dönüşümlerin %22'sini hak ettiği iddiası değildir). Bir dağılım kuralı yazmadan önce artımsallık veya platform farklarıyla eşleştir.
- **Kişisel veri:** Cevabı müşteri kaydına bağlıyorsan bu kişisel veri işlemedir; aydınlatma metninde amacı belirt. Kısa özet: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` (hukuki tavsiye değildir).
- Anket ve görüşme tasarımının ayrıntısı `pazarlama:musteri-arastirmasi`'nda. Kurulum tarafında bu, CRM'e veya analitiğe kişi özelliği olarak yazılan bir form alanıdır: B ayağına ve [references/birinci-taraf-takip.md](references/birinci-taraf-takip.md) dosyasına bak.

### 5. Çelişen kaynakları uzlaştırmak

Atıf işlerinin çoğunun arkasındaki istek: **"Google 50 diyor, Meta 40 diyor, GA4 60 diyor, sipariş sistemim 35 diyor; hangisi doğru?"** Hiçbiri. Çerçeve şu.

**Her kaynak sistematik olarak nasıl yanılır:**

| Kaynak | Neye doğru yanlı | Çünkü |
|---|---|---|
| **Reklam platformları** (Google, Meta, TikTok, LinkedIn) | *Kendini* fazla sayar | Kendi penceresinde görüntüleme sonrası + tıklama dönüşümlerini sahiplenir; her platform aynı satışı sayar; iyi görünmek ister |
| **GA4 / web analitiği** | Son doğrudan olmayan tıklama | Cihaz değişimini, çerezi engellenen ve onay vermeyen kullanıcıları kaybeder; bilinmeyeni doğrudana atar; 3D Secure dönüşü ayarlanmamışsa ödeme sayfasını kaynak sanar |
| **CRM / sipariş sistemi** | Satış temsilcisinin yazdığı veya formun yakaladığı | İnsan girişi, üzerine yazılan lead kaynağı, dijital izi olmayan çevrimdışı satışlar |
| **Pazaryeri paneli** | Pazaryerinin kendi reklamı ve kuralı | Yalnız pazaryeri içindeki satışı görür; dış reklamın etkisini hiç bilmez |
| **WhatsApp/telefon satış kaydı** | Kaydı tutanın sorduğu ve yazdığı | Kaynak sorulmazsa boş kalır; kod silinmiş olabilir |
| **Beyana dayalı anket** | *Akılda kalan* temas | Hatırlama yanlılığı; yeniden hedefleme gibi sıkıcı ama gerçek temasları az sayar |

**Nasıl üçgenlenir:**
1. **Dönüşüm sayısı için tek bir doğru kaynak seç:** genellikle sipariş sistemin, CRM'in veya arka ucun (paranın gerçek olduğu sistem); pazaryeri satışları için satıcı paneli, ayrı satırda. Diğer her şey o dönüşümlerin *nereden geldiğini* açıklar; *kaç tane* olduğunu yeniden tanımlayamaz.
2. **Platformları asla toplama.** Google ve Meta aynı dönüşümü sahipleniyorsa iki dönüşümün yoktur; iki sahibi olan bir dönüşümün vardır. Doğru kaynak toplamına göre tekilleştir.
3. **Mutlak eşleşmeyi değil, yön birliğini oku.** Her kaynak bu çeyrek ücretli aramanın yükseldiğini ve organiğin düştüğünü söylüyorsa, iki rakam tutmasa bile bu eğilim güvenilirdir.
4. **Platformlar aynı dönüşümler için çekiştiğinde eşitliği beyana dayalı atıfla, risk bir testi haklı çıkardığında artımsallıkla boz.** Platform ile GA4 arasındaki farkı bir çarpan kuralına **çevirme** ("Meta, GA4'ün iki katını sahipleniyor" ≠ "Meta'yı ikiyle çarp"); pencereleri ve görüntüleme sonrası sayımı incele, sonra her düzeltmeyi artımsallığa dayandır.
5. **Açığı bekle ve bütçeye koy.** Şöyle raporla: "Platformlar N diyor; doğrulayabildiğimiz M; fark fazla sahiplenme + görüntüleme sonrası + izlenemeyen; en iyi dağılımımız şu."
6. **Üçgenlemeyi yapabildiğinde kurala dönüştür:** bir kanal için kontrol grubu sonucun veya güvenilir bir anket aralığın olduğunda, ham MTA'yı gerçek saymak yerine raporlamada belgelenmiş bir **kanal düzeyinde düzeltme** uygula (test dönemi için krediyi doğrudandan veya marka aramasından az kredi alan kanala kaydır). Ayrıntı [references/olcum-yaklasimlari.md](references/olcum-yaklasimlari.md).

Çıktı, ondalığına kadar sahte bir uzlaşma değil; güven düzeyleriyle dürüst bir dağılımdır.

### 6. Kör noktalar

Dönüşümlerin saklandığı ve gerçek kanalların zayıf göründüğü yerler:

- **Doğrudan:** her şeyin atıldığı çekmece. Yer imleri ve yazılarak girilen adresler evet; ama kaybolan yönlendirenler, uygulamadan siteye geçişler, karanlık sosyal ve izlemenin düşürdüğü her temas da. Büyük bir doğrudan payı gerçek doğrudan ziyaretleri, tekrar gelen kullanıcıları ve ölçüm kaybını birlikte içerebilir. İzleme hatası saymadan önce bileşimine bak.
- **Marka araması:** başka yerde keşfedip adını Google'da aratanlar. Son temas krediyi ücretli veya organik *marka* aramasına verir; asıl etken onları aramaya iten şeydir. Marka ve marka dışı aramayı ayır, yoksa huninin üstünün bütçesini kesersin.
- **Karanlık sosyal:** yönlendiren bilgisi taşımayan paylaşımlar. Türkiye'de başta WhatsApp grupları ve sohbetleri, Instagram DM'leri, Telegram, ekran görüntüleri, podcast'ler ve bültenler. İzlemeye yapısal olarak görünmez; beyana dayalı atıf (4. bölüm), kendi paylaşım düğmelerindeki UTM ve tavsiye kodları görmenin yollarıdır ([references/turkiye-kanallari.md](references/turkiye-kanallari.md)). Payını tahmin etme; kendi verinden çıkar.
- **Etiketlerin dışındaki satış:** WhatsApp ve telefonla kapanan siparişler, mağaza satışları, pazaryeri satışları. Reklamın bu satışlara etkisi hiçbir platform raporunda görünmez (7. bölüm).
- **Çerez onayını reddedenler:** onay vermeyen ziyaretçinin yolculuğu analitikte ve reklam platformlarında eksik veya hiç görünmeyebilir (8. bölüm).
- **Yapay zekâ trafiği:** asistanlar ve yapay zekâ aramaları alıcıları giderek daha çok etkiliyor, sonra onları marka aramasıyla veya doğrudan gönderiyor; yapay zekâ teması analitikte görünmez. Adını koy ve derin işi `pazarlama:yapay-zeka-seo`'ya devret.

Doğrudan ve marka araması baskınsa en yaygın açıklama, huninin üstünün çalıştığı ama atfın bunu gizlediğidir. Hüküm vermeden önce doğrula: mevcut müşterileri, kaybolan yönlendirenleri (3D Secure dönüşü dâhil) ve çevrimdışı keşfi ele, sonra beyana dayalı atfa bak veya bir artımsallık testi yap. Pazarlamada iki yönde de en sık yapılan yanlış okumadır; kanıtın hangisini desteklediğini söyle.

### 7. Türkiye: etiketlerin görmediği satışlara kredi vermek

İzleme yoksa kanıt topla ve her kaydın yanına kanıtın türünü yaz (yolculuk bağlantılı, kod bağlantılı, beyana dayalı):

- **WhatsApp:** her kanal için ayrı hazır mesajlı `wa.me` bağlantısı (mesajda kısa bir kaynak kodu), sipariş kapanınca kaynağı satış kaydına yazma; tıkla-WhatsApp reklamlarında "konuşma" ile "sipariş" ayrımı.
- **Telefon:** kanala özel numara, arama sonunda tek soru, reklamdan gelen aramalar için `pazarlama:donusum-takibi`.
- **Mağaza:** kasada tek soru, kanala özel kupon, basılı malzemede UTM'li QR kod, birden çok ilde mağaza varsa bölge testi.
- **Pazaryeri:** haftalık toplam satış görünümü (site + her pazaryeri + mağaza + WhatsApp/telefon), pazaryeri içi reklam raporunu dış reklamla toplamama, satıcı paneli destekliyorsa kanala özel kupon, ürün düzeyinde karşılaştırma. Listeleme ve pazaryeri reklamı: `pazarlama:pazaryeri-listeleme`.
- **Çevrimdışı satışı reklam platformuna geri göndermek:** Google Ads'te tıklama kimliğiyle (GCLID) çevrimdışı dönüşüm aktarımı ([Google Ads belgesi](https://support.google.com/google-ads/answer/7012522), İngilizce), Meta'da çevrimdışı olayların Conversions API üzerinden gönderimi (orijinal pakete göre; `pazarlama:donusum-takibi` → `references/meta.md`); kurulum `pazarlama:donusum-takibi`. Müşteri e-posta ve telefonunu (karma alınmış olsa bile) platforma göndermek aydınlatma, hukuki sebep ve yurt dışı aktarım sorusudur: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` (hukuki tavsiye değildir).
- **Kodlar kredi verir, neden göstermez:** kupon kodları kupon sitelerine ve WhatsApp indirim gruplarına sızar; kodla gelen satış "atfedilmiş" satıştır, artımsal olduğunu ancak kontrol gruplu test gösterir. Kupon ve indirim kuralları `references/indirim-ve-fiyat.md`, etkileyici kodlarında reklam açıklaması `references/reklam-ve-etkileyici.md` (`pazarlama:pazarlama-mevzuati`, hukuki tavsiye değildir).

Ayrıntılı yöntemler, karanlık sosyal ve KOBİ bütçesiyle test hesabı: [references/turkiye-kanallari.md](references/turkiye-kanallari.md).

### 8. KVKK, çerez onayı ve kaybolan veri

Onay bandında "Reddet" diyen ziyaretçi için analitik ve reklam etiketleri ya hiç çalışmaz ya da çerezsiz çalışır. Atfa etkisi:

- **Sayım eksilir:** GA4 ve platformlar onay vermeyenlerin satışlarını göremeyebilir. Doğru kaynak (sipariş sistemi) bundan etkilenmez; bu yüzden toplamı hep oradan al.
- **Kanal karışımı bozulur:** onay oranı cihaza, tarayıcıya ve trafik kaynağına göre farklı olabilir. GA4'teki satın almalar sipariş sisteminin %62'siyse (kurgusal örnek), her kanalı 1/0,62 ile çarpmak doğru değildir; onay oranı düşük kanallar daha çok eksik görünür. Haftalık "GA4 satın alma ÷ sipariş sistemi" oranını **izleme kapsamı** olarak izle; ani değişiklikler çoğu zaman bir ayar veya bant değişikliğidir.
- **Consent Mode modellemesi her hesapta çalışmaz:** Google'a göre GA4'ün davranış modellemesi, onay vermeyen kullanıcıların davranışını onay verenlerden makine öğrenmesiyle tahmin eder; ama mülkün en az 7 gün boyunca günde en az 1.000 `analytics_storage='denied'` olayı ve son 28 günün en az 7'sinde günde en az 1.000 onaylı kullanıcısı olmalıdır; bu şartlar uygunluğu garanti etmez, modelleme yalnız kullanıcı, oturum ve yeni kullanıcı sayılarına uygulanır ve kitleler, BigQuery dışa aktarımı gibi özelliklerde yoktur ([GA4 davranış modellemesi](https://support.google.com/analytics/answer/11161109), İngilizce). Google Ads'in onay modu dönüşüm modellemesi için ülke ve alan adı grubu başına 7 günde 700 reklam tıklaması eşiği vardır ve modellenen dönüşümler "Dönüşümler" sütununa karışır ([Google Ads onay modu modellemesi](https://support.google.com/google-ads/answer/10548233), İngilizce). Çoğu KOBİ bu eşiklerin altındadır; modellenmiş veri beklemeden sipariş sistemine dayan.
- **Platform rakamında modellenmiş pay olabilir:** Google Ads'teki dönüşümlerin bir kısmı modellenmiş olabilir; uzlaştırmada bunu "gözlenen" saymamak için platform belgesine bak.
- **Temel mi gelişmiş mi:** Onay modu kurulumu, temel ve gelişmiş uygulama arasındaki seçim ve Türkiye için öneri `pazarlama:analitik`'te. Onay ve çerez kuralları için kısa özet: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`; reklam pikselleri ve benzeri teknolojilerdeki belirsizlik için `references/teyit-gerekenler.md` ("Reklam pikselleri ve benzeri teknolojiler"; hukuki tavsiye değildir).

### 9. İş türüne göre çatallanma

Varsayılanlar keskin biçimde değişir. Özet burada; tam planlar [references/is-turune-gore.md](references/is-turune-gore.md) dosyasında.

- **B2B SaaS (uzun döngü, satış destekli):** yolculuklar haftalar ve aylar sürer, birden çok kişiyi kapsar; tek temaslı modeller çok yanıltır. **CRM'i doğru kaynak** yap, **ilk temas + pozisyona dayalı** modeli yan yana kullan, **demo ve kayıtta beyana dayalı atfa** güçlü yaslan ve asıl skor tablosu olarak **satış hattı ve gelir** atfını kullan (→ `pazarlama:gelir-operasyonlari`). Fuar, satış görüşmesi gibi çevrimdışı temaslar MTA'yı en zayıf, beyanı en güçlü kılar.
- **E-ticaret (kısa döngü, self-servis):** hızlı yolculuklar, yüksek hacim, ücretli sosyal ve aramada yoğunlaşan harcama. **Platform getirisine bak ama güvenme** (iOS izleme izni ve modellenmiş dönüşümler şişirir); doğru kaynak sipariş sistemi, pazaryeri satışları ayrı satırda; harcama önemli büyüklüğe ulaşınca **MMM**, en büyük kanallarda **bölge testi ve aç-kapa testi**, pikselin kaçırdığını yakalamak için **satın alma sonrası anket**. Hızlı alınan ürünlerde son temas savunulabilir; gerçek bütçeyi MMM ve artımsallıkla dağıt.
- **Pazaryeri ağırlıklı satıcı:** kullanıcı bazlı atıf neredeyse işe yaramaz; toplam satış görünümü, kupon ve aç-kapa testi.
- **Mobil uygulama:** iOS'ta izleme izni olmadan kişi bazlı yolculuk büyük ölçüde kaybolur; Android'de Install Referrer, iOS'ta Apple'ın AdAttributionKit'i; toplam düzeyde düşün (resmî bağlantılar dosyada).

---

## B ayağı: Kendi atfını kur (birinci taraf)

Kullanıcı **siteyi veya uygulamayı kontrol ediyorsa** ve atfı kendisi ölçmek istiyorsa kullan; özellikle dönüşüm **sahibi olmadığı bir alanda** gerçekleşiyorsa (SavvyCal, Calendly, Cal.com randevusu, barındırılan bir ödeme sayfası). Orijinal pakete göre bu ayak gerçek üretim kurulumlarına dayanır; kod kalıplarıyla tam rehber [references/birinci-taraf-takip.md](references/birinci-taraf-takip.md) dosyasında. Özü:

### Kimlik grafiği

Birinci taraf atıf tek bir fikirdir: **anonim gezinmeyi sonraki dönüşüme bağla.**

1. Ziyaretçi anonim gelir; analitik aracın ona **anonim bir `distinct_id`** atar ve olaylarına **ilk temas özelliklerini** (`$initial_referrer`, `$initial_utm_*`) işler. (Türkiye'de bu, ziyaretçinin analitik onayına bağlı olabilir; bkz. 8. bölüm.)
2. Dönüşümde (kayıt, randevu, satın alma) sabit bir kimlikle **`identify()`** çağırırsın. Bu, anonim geçmişi bilinen bir kişiyle **birleştirir**; ilk temas artık dönüşüme kadar taşınır. Kimlik olarak mümkünse iç kullanıcı kimliğini (UUID) kullan; GA4'te kullanıcı kimliği kişiyi tanımlatacak bilgi içeremez.
3. Her dönüşüm olayı artık ilk temas kanalına göre kırılabilir. Bütün oyun bu.

### `identify()` boşluğunu kapatmak

En yaygın birinci taraf hatası: **hiçbir şey `identify()` çağırmıyor**, dönüşümler gezinme geçmişine hiç bağlanmıyor ve her müşteri hiçlikten çıkmış gibi görünüyor. (Orijinal paket bu çerçeveyi Tessa Kriesel'in PostHog yaklaşımından uyarlar.) Çözüm, her gerçek dönüşümde identify çağırmaktır. **Önce denetle:** birçok SaaS uygulaması kayıtta zaten tanımlama yapıyor; çalışanı yeniden kurma. Tanımlanmamış *belirli* dönüşümleri bul ve yalnız onları kapat.

### Üçüncü taraf alandaki dönüşümleri birleştirmek

**Önce daha basit yol:** iyzico veya PayTR ile ödeme alıyorsan sipariş kaydı ödeme başlamadan senin sunucunda oluşur ve sonuç sunucuna bildirim olarak gelir. Anonim kimliği ve ilk temas UTM'lerini ödeme başlarken kendi sipariş kaydına yaz, bildirim gelince birleştirmeyi ve satın alma olayını sunucudan gönder; veri ödeme sağlayıcısına hiç gitmez (bildirim ayrıntısı: `pazarlama:donusum-takibi`).

Gerçek mekanizma gereken tek durum, kaydı senin sunucunda başlamayan ve kontrol etmediğin bir alanda tamamlanan dönüşümdür (randevu aracı, form aracı):

1. **Tıklama anında**, yakalama aşamasında çalışan bir bağlantı süsleyici, ziyaretçinin anonim `distinct_id`'sini aracın **meta veri aktarımıyla** giden adrese ekler (ör. `?metadata[ph_distinct_id]=<id>`). Belge düzeyinde tek bir dinleyici her düğmeyi kapsar.
2. Üçüncü taraf araç bu meta veriyi saklar ve **webhook**'unda geri gönderir.
3. **Webhook işleyicin** bir **kimlik birleştirmesi** (randevu e-postası `distinct_id`, taşınan anonim kimlik `$anon_distinct_id` olarak `$identify`) ve bir **dönüşüm olayı** gönderir; randevuyu pazarlama yolculuğuna geri bağlar.

### Korumalar (atlama)

- **Anonimlik koruması, şüphede gönderme.** Yalnız *anonim* kimliği taşı. `identify()` sonrasında mevcut kimlik kullanıcının e-postası veya UUID'si olur; bunu üçüncü taraf bir adrese sızdırmak veya onunla birleştirmek profilleri bozar (A kişisinin e-postası randevu alan başka birine katılır) ve kişisel veri sızdırır. Kişisel veriye benzeyen kimlikleri (`@` içeren) reddet, uzunluğu sınırla ve kimlik belirsizse **hiçbir şey gönderme**. Uygulama UUID ile tanımlıyorsa `@` kontrolü yerine `distinct_id === device_id` testini kullan.
- **İlk temas veri kalitesi.** Yönlendirmeler gerçek ilk temasın üzerine yazar. Giriş ve ödeme yönlendirenlerini (`accounts.google.com`, iyzico, PayTR ve bankaların 3D Secure sayfaları), kendi alt alan adlarını ve geliştirme adreslerini (`localhost`) yönlendiren sınıflandırmasından çıkar. GA4'te bu "istenmeyen yönlendirmeler" ayarıdır ([GA4 belgesi](https://support.google.com/analytics/answer/10327750), İngilizce). Çoğu zaman kod değil ayar değişikliğidir ve emeğe göre en çok güven kazandıran düzeltmedir.
- **Alt alan adları arası birleştirme.** Pazarlama sitesinden alt alan adındaki uygulamaya geçişte tek analitik projesi ve alt alan adları arası çerez paylaşılmalı, yoksa yolculuk geçişte kopar. **Birleştirme canlıda doğrulanana kadar sıfıra yakın rakamlar bekle**; boş veriye paniğe kapılma, bu sürede dar kullanılan bir kampanya penceresi yedeği kullan ve birleştirme öncesi kayıtları geriye dönük doldur (ayrıntı rehberde).

### Raporlama ve CRM'e son adım

İlk kazanç tek bir içgörüdür: **dönüşüm olayının ilk temas kanalına göre kırılımı** (`$initial_utm_source` / `$initial_referring_domain`) ve gelirle birleştirildiğinde **kanal → dönüşüm → gelir**. Araçtaki ilk temas / son temas ayarını kontrol et (birçoğu varsayılan olarak son temas kullanır; birinci taraf atıf `$initial_*` ister).

Ama ilk temas tek başına 2. bölümdeki çok temaslı modelleri çalıştıramaz. Yalnız `$initial_*`'ı değil, **sıralı tam temas yolunu sakla**; böylece kurulum yolu yorumlama yolunu besler ve kendi yolculuklarını pozisyona dayalı, doğrusal veya zamanla azalan modelle kendin puanlayabilirsin.

**Son adım: CRM'e yaz** (orijinal pakette Tessa Kriesel'in üretim iyileştirmesi). Analitik aracındaki bir kırılım bir rapordur; satış ve yaşam döngüsü ekipleri *kayda yazılmış* atıfla hareket eder. Bir **`kaynak` alanını `kaynak_guveni` ve `kaynak_dayanagi`** (yolculuk bağlantılı, kod bağlantılı, beyana dayalı, kampanya penceresi yedeği) ile birlikte eşitle, ortam bilgisinden bir **ücretli-ücretsiz ayrımı** ekle ve B2B'de **hesaba topla** (yalnız kişiye değil: bir şirket karışık iş ve kişisel e-postalı birkaç kişidir). Satış hattı ve yaşam döngüsünün bunu nasıl *kullanacağı* `pazarlama:gelir-operasyonlari`'nın işidir.

Kalıp araçtan bağımsızdır: tanımla + birleştir PostHog, Segment, Amplitude'da ve GA4'te user-id ile vardır; üçüncü taraf birleştirmesi meta veri aktarımı + webhook sunan her araçla çalışır. Çalışılmış örnek PostHog + SavvyCal'dır (global örnek): [references/birinci-taraf-takip.md](references/birinci-taraf-takip.md).

---

## Çıktı biçimi

Veri yığını değil, bir **atıf değerlendirmesi** teslim et:

```markdown
# Atıf Değerlendirmesi: [tarih, GG.AA.YYYY]

## Soru
[Bu hangi kararı besliyor; ör. "gelecek çeyreğin bütçesi nereye gitmeli?"]

## Doğru kaynak
[Dönüşüm sayısını hangi sistem belirliyor ve neden; pazaryeri ve WhatsApp/telefon satışları hangi satırda]

## Her kaynak ne diyor
| Kanal | Platformun bildirdiği | GA4 | Sipariş sistemi / CRM | Kod veya numara | Beyan | Bizim okumamız |
|-------|----------------------|-----|----------------------|-----------------|-------|----------------|
[Doğru kaynağa göre tekilleştirilmiş; toplanmamış]

## Model karşılaştırması (uzun döngüler için)
[İlk temas ve son temas yan yana; aradaki fark asıl içgörü]

## Güven ve boşluklar
[Atıf açığı, izleme kapsamı (GA4 ÷ sipariş sistemi), çerez onayı kaybı, kör noktalar, göremediklerimiz]

## Öneri
[Güven düzeyleriyle dağılım kararı; yapmaya değer eşitlik bozucu test ve bu hacimle yakalanabilecek en küçük etki]
```

Kanıtı tarihle yaz ve **Öğrenilenler** bölümüne (`.agents/urun-pazarlama.md`) test sonucunu ve kanal düzeltme kuralını ekle; bir sonraki değerlendirme aynı kuralla başlasın.

## Araç entegrasyonları

Uygulama için orijinal paketin araç listesi: [tools registry](https://github.com/coreyhaines31/marketingskills/blob/main/tools/REGISTRY.md) (İngilizce). Türkiye'de kullanılan analitik ve reklam servisleri: `tools/TURKIYE.md` → "Analitik ve reklam".

| Araç | Uygun olduğu durum | MCP | Rehber |
|------|----------|:---:|-------|
| **PostHog** | Birinci taraf atıf, tanımla/birleştir, huniler | ✓ | [posthog.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/posthog.md) (İngilizce) |
| **GA4** | Web analitiği, model karşılaştırma, user-id ile birleştirme | ✓ | [ga4.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/ga4.md) (İngilizce) |
| **Dub** | Kısa bağlantı ve tıklama atfı | - | [dub-co.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/dub-co.md) (İngilizce) |
| **Segment** | Müşteri veri platformu; identify/track çağrılarını her hedefe yönlendirme | - | [segment.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/segment.md) (İngilizce) |
| **HubSpot** | CRM lead kaynağı ve beyana dayalı alanlar | ✓ | [hubspot.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/hubspot.md) (İngilizce) |
| **Salesforce** | Gelirin doğru kaynağı olarak CRM | ✓ | [salesforce.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/salesforce.md) (İngilizce) |
| **Supermetrics** | Platform rakamlarını uzlaştırmak için tek yerde toplama | ✓ | [supermetrics.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/supermetrics.md) (İngilizce) |
| **RB2B** | B2B site ziyaretçilerini tanıma (ABD odaklı; Türkiye'de KVKK açısından değerlendir) | - | [rb2b.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/rb2b.md) (İngilizce) |
| **Robyn / Meridian** | Açık kaynak MMM | - | [Robyn](https://facebookexperimental.github.io/Robyn/), [Meridian](https://developers.google.com/meridian) (İngilizce) |

Küçük işletmede bu araçların çoğuna gerek yoktur: sipariş sistemi, haftalık bir tablo (kanal harcaması, site + pazaryeri + WhatsApp/telefon + mağaza satışı, kupon kullanımı, "nereden duydunuz" cevapları) ve düzgün UTM'li GA4 çoğu kararı taşır.

---

## İlgili skill'ler

| İhtiyaç | Skill |
|---|---|
| Olay takibi, ölçüm planı, UTM, GA4/GTM, Consent Mode kurulumu; atıftan **önce** yapılır | `pazarlama:analitik` |
| Reklam pikselleri, CAPI, sunucu tarafı ve çevrimdışı dönüşüm aktarımı, ödeme bildirimi | `pazarlama:donusum-takibi` |
| Teklif, bütçe ve kampanya kararları | `pazarlama:reklam-yonetimi` |
| Kontrollü deneyler, örneklem, anlamlılık; artımsallık düşüncesinin site içi değişikliklere uygulanması | `pazarlama:ab-testi` |
| "Bizi nereden duydunuz?" anketi ve müşteri görüşmeleri | `pazarlama:musteri-arastirmasi` |
| Satış hattı aşamaları, lead yaşam döngüsü, CRM gelir raporu; atıf onu besler | `pazarlama:gelir-operasyonlari` |
| Yapay zekâ aramasının atıf kör noktası | `pazarlama:yapay-zeka-seo` |
| Pazaryeri listeleme ve pazaryeri reklamı | `pazarlama:pazaryeri-listeleme` |
| WhatsApp ve SMS kanalı, onaylar | `pazarlama:sms-ve-whatsapp` |
| Tavsiye kodları ve ortaklık atfı | `pazarlama:tavsiye-programi` |
| Mobil uygulama mağazası ve yükleme dönüşümü | `pazarlama:uygulama-magazasi` |
| KVKK, çerez onayı, indirim ve kupon, etkileyici açıklaması | `pazarlama:pazarlama-mevzuati` |

## Uyarlama notları

Evrensel bölümler (iki ayak, sınırlar, atıf neyi söyler, modeller tablosu, üç ölçüm yaklaşımı, beyana dayalı atıf, kaynakları uzlaştırma, kör noktalar, iş türüne göre çatallanma, birinci taraf kimlik grafiği, identify boşluğu, üçüncü taraf birleştirmesi, korumalar, raporlama ve CRM son adımı, çıktı biçimi, araçlar, ilgili skill'ler) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu; Google Ads ve GA4'teki model kaldırma (GA4'te Kasım 2023) ve veriye dayalı atfın 200 dönüşüm / 2.000 etkileşim önerisi resmî belgelerle 2026-11-30'da yeniden doğrulandı, orijinaldeki eski 3.000/300 eşiği çıkarıldı; yeni bölümler: "Türkiye: etiketlerin görmediği satışlara kredi vermek" (WhatsApp hazır mesaj kodu resmî WhatsApp belgesiyle, telefon, mağaza, pazaryeri, çevrimdışı aktarım), "KVKK, çerez onayı ve kaybolan veri" (Consent Mode modelleme eşikleri yalnız Google'ın GA4 ve Google Ads belgelerinden), Türk KOBİ'si için MMM ve test gerçekçiliği; karanlık sosyal WhatsApp ağırlıklı yeniden yazıldı, payı uydurulmadı; mobil uygulama ve pazaryeri satıcısı iş türleri eklendi (Android Install Referrer ve Apple ATT/AdAttributionKit resmî belgeleriyle); birinci taraf rehberine iyzico/PayTR için sunucu tarafı sipariş kaydı yolu, GA4 User-ID'nin kişisel veri yasağı, 3D Secure ve ödeme alan adlarının istenmeyen yönlendirme olarak çıkarılması, `kod_bagli` dayanağı ve KVKK notu eklendi; kod parçalarında yalnız yorumlar Türkçeleştirildi, örnek e-postalar `example.com` oldu; dolar tutarları TL'ye (çalışılmış yolculuk 100.000 TL, Python ile yeniden hesaplandı) veya tutarsız ifadelere çevrildi, "altı haneli aylık harcama" eşiği kaldırıldı; Kickstarter dönemi DTC markaları örneği "orijinal pakete göre, global örnek" diye işaretlendi; MMM araçları (Robyn, Meridian) resmî sayfalarıyla, Google'ın bölge deneyi çalışmaları research.google sayfalarıyla verildi, GeoLift'in resmî sayfası açılamadığı için "orijinal pakete göre" kaldı; 2-3 yıllık veri şartı, PostHog Marketing Analytics varsayılanı ve Cal.com meta verisi "orijinal pakete göre" işaretlendi; Calendly parametreleri resmî yardım sayfasıyla doğrulandı; RB2B için KVKK uyarısı eklendi; Tessa Kriesel'e yapılan atıflar korundu; referanslar Türkçe adlarla uyarlandı (`attribution-models` → `atif-modelleri`, `measurement-paradigms` → `olcum-yaklasimlari`, `by-business-type` → `is-turune-gore`, `first-party-tracking` → `birinci-taraf-takip`), yeni `turkiye-kanallari.md` eklendi (bölge testi ve KOBİ örnekleri Python ile hesaplandı); `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — attribution v1.1.10 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
