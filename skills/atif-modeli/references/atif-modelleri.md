# Atıf Modelleri: Hesabıyla, Örnekle

Tek bir müşteri yolculuğu üzerinde kurala dayalı altı model ve veriye dayalı atfın kara kutu olmadan açıklaması. Kullanıcı iki modelin neden farklı sonuç verdiğini anlamak istediğinde veya savunulabilir bir model seçmesi gerektiğinde bu dosyayı kullan.

**Platformlarda kullanılabilirlik:** Google Ads'te yalnız son tıklama ve veriye dayalı model kaldı; ilk tıklama, doğrusal, zamanla azalma ve pozisyona dayalı modeller artık desteklenmiyor, bunları kullanan dönüşüm işlemleri veriye dayalı modele yükseltildi ([Google Ads atıf modelleri](https://support.google.com/google-ads/answer/6259715), İngilizce). GA4'te bu dört model Kasım 2023'ten beri yok; seçenekler veriye dayalı atıf, ücretli ve organik son tıklama ve Google ücretli kanalları son tıklamadır ([GA4 atıf modelleri](https://support.google.com/analytics/answer/10596866), İngilizce). Bu dosyadaki tabloyu **kavram** olarak ve kendi verinde (CRM, veri ambarı, birinci taraf yolculuk kaydı) hesaplayabileceğin modeller olarak kullan; Google arayüzündeki açılır menü seçenekleri olarak değil.

## Örnek yolculuk

Kurgusal bir B2B SaaS alıcısının 100.000 TL'lik yıllık sözleşmeye giden yolu (tutar yalnız hesabı kolaylaştırmak için yuvarlak seçildi): 38 günde beş temas.

| # | Gün | Temas | Hikâyedeki rolü |
|---|---|---|---|
| T1 | 0 | LinkedIn reklamı (ücretli sosyal) | Seni ilk kez gördü, farkındalık oluştu |
| T2 | 5 | Organik blog yazısı (organik arama) | Öğrenmek için geri geldi, ilgi oluştu |
| T3 | 12 | Yeniden hedefleme reklamı (ücretli sosyal) | Karar aşamasının ortasında hatırlatıldı |
| T4 | 30 | Marka araması (ücretli arama, marka) | Harekete geçmeye hazırdı, adını aradı |
| T5 | 38 | Doğrudan giriş → demo talebi (doğrudan) | Dönüştü |

Bütün mesele şu: **krediyi hangi temasın alacağı tamamen modele bağlıdır ve her model 100.000 TL'nin nereden geldiğine dair farklı bir hikâye anlatır.**

## Kurala dayalı altı model, uygulanmış hâli

100.000 TL'lik sözleşmenin her kurala göre dağılımı (son doğrudan olmayan tıklama, Doğrudan'ı atlayan bir son temas türevidir):

| Temas | Kanal | İlk temas | Son temas | Son doğrudan olmayan | Doğrusal | Zamanla azalma | Pozisyona dayalı (U) |
|---|---|---|---|---|---|---|---|
| T1 | Ücretli sosyal | **100.000** | 0 | 0 | 20.000 | 1.460 | **40.000** |
| T2 | Organik | 0 | 0 | 0 | 20.000 | 2.395 | 6.667 |
| T3 | Ücretli sosyal | 0 | 0 | 0 | 20.000 | 4.791 | 6.667 |
| T4 | Ücretli arama (marka) | 0 | 0 | **100.000** | 20.000 | 28.475 | 6.666 |
| T5 | Doğrudan | 0 | **100.000** | 0 | 20.000 | **62.879** | **40.000** |

*(Tutarlar TL. Zamanla azalma 7 günlük yarı ömür kullanır: ağırlık = 0,5^(dönüşümden önceki gün / 7), sonra toplamı 1 olacak şekilde ölçeklenir. Paylar yaklaşık %1,5 / %2,4 / %4,8 / %28,5 / %62,9; tutarlar toplamı 100.000 olacak şekilde yuvarlandı. 38 günlük yolculukta kredi son iki temasta yoğunlaşır; uzun döngülerde zamanla azalmanın neredeyse son temas gibi davranmasının nedeni budur. Pozisyona dayalı model 40/40/20'dir; %20, T2-T4 arasında eşit bölünür ve yuvarlama farkı T4'e yazıldı.)*

**Farkı oku:**
- **İlk temas** her şeyi **LinkedIn reklamına** verir. Ücretli sosyalin talep yarattığını savunmak için iyidir, satışı neyin kapattığını görmez.
- **Son temas** her şeyi **Doğrudan**'a verir. Doğrudan aslında "bilmiyoruz" demektir, her şeyin atıldığı çekmecedir (bkz. SKILL.md "Kör noktalar"). Huninin üstü bütçesinin kesilmesi böyle olur.
- **Son doğrudan olmayan tıklama** krediyi **marka aramasına** verir. Oysa marka araması, LinkedIn reklamı ve blog talebi yarattığı için oldu. Kapanıştaki marka tıklamasına kredi vermek, başka bir kanalın yarattığı talep için kendi markana kredi vermektir.
- **Doğrusal** krediyi eşit dağıtır. Beşinin de önemli olduğunu dürüstçe söyler, ama neyi keseceğine karar vermek için işe yaramaz: her şey eşit önemli görünür.
- **Zamanla azalma** yakın temasları kayırır. Kısa döngülerde makuldür, burada her şeyi başlatan LinkedIn reklamına az kredi verir.
- **Pozisyona dayalı** model **iki ucu** (keşif ve kapanış) öne çıkarır. B2B için çoğu zaman en savunulabilir tek modeldir, çünkü "bu fırsatı ne yarattı" ve "ne kapattı" gerçekten verdiğin iki karardır.

**Kullanıcıya verilecek ders:** **ilk temas ve son temas yan yana** raporla. LinkedIn ile Doğrudan arasındaki fark asıl içgörüdür: ücretli sosyalin sonradan doğrudan ve marka araması olarak görünen talep yarattığını söyler. Bunu tek bir sayı yakalayamaz; iki sayı arasındaki aralık yakalar.

**Aynı ders e-ticarette:** Instagram reklamını gören biri birkaç gün sonra arkadaşının WhatsApp'tan attığı bağlantıyla siteye gelir, ertesi gün marka adını arayıp alışveriş yapar. Son temas raporunda Instagram yoktur; ilk temas ancak aynı cihazda çerez kaldıysa onu görür. WhatsApp paylaşımı hiçbir modelde görünmez (bkz. [turkiye-kanallari.md](turkiye-kanallari.md)).

## Veriye dayalı (algoritmik, Shapley) atıf, sade anlatımla

Veriye dayalı atıf (Google'ın DDA'sı, çoğu çok temaslı atıf aracı) sabit bir kural kullanmaz. Karşı olgu sorusunu sorar: **her temas dönüşüm olasılığını gerçekte ne kadar değiştiriyor?** Resmî motoru işbirlikçi oyun teorisindeki **Shapley değeridir**.

Sade anlatımı:

- Her temas, dönüşümü üreten takımın bir "oyuncusu" sayılır.
- Dönüşen ve dönüşmeyen **tüm** yolculuklara bakılır.
- Bir temas için, o temasın olduğu yolculukların dönüşüm oranı, olmadığı benzer yolculuklarınkiyle, diğer temasların olası tüm birleşimlerinde karşılaştırılır.
- Temasın kredisi = bu birleşimlerin hepsindeki **ortalama marjinal katkısı**.

Yani yeniden hedefleme temasının olduğu yolculuklar, olmayan benzerlerinden belirgin biçimde daha sık dönüşüyorsa yeniden hedefleme gerçek kredi kazanır. Bir kanal eklemek hiçbir şeyi değiştirmiyorsa, her yolculukta görünse bile kredisi sıfıra yakın olur.

**Ne zaman değer:**
- **Hacmin** varsa: karşı olgular istikrar için yeterli dönüşüm ister. Google Ads'te tüm dönüşüm işlemleri hacimden bağımsız olarak veriye dayalı atfa uygundur ve çoğu işlem için varsayılan modeldir; ancak Google kaliteli sonuç için 30 günde desteklenen ağlarda **en az 200 dönüşüm ve 2.000 reklam etkileşimi** öneriyor, daha az veride modelin örüntüleri daha az isabetle bulduğunu söylüyor ([Google Ads veriye dayalı atıf](https://support.google.com/google-ads/answer/6394265), İngilizce). Bu düzeyin altında veriye dayalı model çoğu zaman son tıklamaya benzer. Google/GA4'te veri azsa: son tıklamayı kullan (veya gürültülü DDA'yı kabul et). Kendi verinde: pozisyona dayalı modeli ya da ilk ve son temas yan yana gösterimi tercih et.
- Yolculukların **çoğunlukla dijital ve izlenebilirse**: Shapley yalnız kendisine verilen temasları tartabilir. Mağaza ziyaretleri, telefon ve WhatsApp konuşmaları, karanlık sosyal ve çerezi kaybolan temaslar ona görünmez. Tavsiyeyle büyüyen bir B2B işinde DDA kendinden emin ama yanlış sonuç verir. Beyana dayalı atıfla birlikte kullan (SKILL.md "Beyana dayalı atıf").

**Dürüst sınırları:**
- **Kara kutu:** Finans yöneticisine LinkedIn'in neden %23 aldığını açıklamak zordur. "Model öyle diyor" tek başına zayıf bir bütçe gerekçesidir.
- **Nedensellik değil, birliktelik:** Dönüşümle birlikte görüleni modeller, dönüşüme neden olanı değil. Artımsallık testleri (bkz. [olcum-yaklasimlari.md](olcum-yaklasimlari.md)) DDA'nın iddiasını doğrulamak için vardır.
- **Çöp girerse çöp çıkar:** İzlemedeki her kör noktayı devralır. Yolculukların yarısı "doğrudan" ise DDA yarı kör veri üzerinde krediyi kendinden emin biçimde bölüştürüyordur. Çerez onayı vermeyen ziyaretçiler de bu kör alana girer.

## Seçim: kısa karar rehberi

- **Kısa döngü, az temas, düşük hacim** (çoğu Türk KOBİ'si) → son doğrudan olmayan tıklama + beyana dayalı anket ("Bizi nereden duydunuz?"). Fazla modelleme yapma.
- **Uzun B2B döngüsü, belirgin keşif ve kapanış anları** → **kendi yolculuk verinde** ana model olarak pozisyona dayalı, yanında ilk ve son temas. (Google Ads model seçicisinde böyle bir seçenek yok.)
- **Yüksek hacim, çoğunlukla dijital, günlük bütçe kararı gerekiyor** → veriye dayalı, düzenli aralıklarla artımsallık testiyle doğrulanmış.
- **Satışın önemli kısmı WhatsApp, telefon, mağaza veya pazaryerinde** → hiçbir kullanıcı bazlı modele tek başına güvenme; toplam satış görünümü, benzersiz kodlar, beyana dayalı atıf ve kontrol gruplu testler (bkz. [turkiye-kanallari.md](turkiye-kanallari.md)).
- **Çevrimdışı ve marka ağırlıklı, gerçek bütçe** → kullanıcı bazlı modele dayanma; MMM + artımsallık (bkz. [olcum-yaklasimlari.md](olcum-yaklasimlari.md)).

Her durumda: **bir model seç, tutarlı kal ve model dışı bir kontrolle eşleştir.** Bir kanalı iyi göstermek için model değiştirmek, tüm atıf çalışmasına güveni kaybetmenin en hızlı yoludur.
