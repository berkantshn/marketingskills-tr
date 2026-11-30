# X Algoritması: "Sana Özel" Akışı Nasıl Sıralanır

X'teki "Sana Özel" (For You) akışının gönderileri nasıl seçip sıraladığı ve bunun paylaşım alışkanlığına etkisi. Bu dosyadaki işleyiş bilgisi, xAI'nin GitHub'da yayımladığı resmî açık kaynak depoya dayanır: [xai-org/x-algorithm](https://github.com/xai-org/x-algorithm) (İngilizce; deponun kendi tanımı: "X'teki Sana Özel akışını çalıştıran algoritma"). Depo 2026-11-30'da okundu; son güncelleme 2026-11-25 (commit `52d4598`).

**Kaynak notu:** Her kural iki etiketten birini taşır. **[resmî depo]**: mekanizma deponun README'sinde veya kodunda görülüyor. **[orijinal pakete göre]**: sayı veya büyüklük orijinal paketin ikincil analizlerden aktardığı bilgidir, depoda doğrulanmadı. Depo sık güncellenir; buradaki sayılar okuma tarihindeki hâlidir. Bir kurala dayanmadan önce depodaki "Notable Updates" bölümüne bak.

Orijinal paket, ağırlık değerlerinin yayımlanmadığını söyler. Depo Ağustos 2026 güncellemesiyle ağırlıkları [`home-mixer/params/param.rs`](https://github.com/xai-org/x-algorithm/blob/main/home-mixer/params/param.rs) dosyasına ekledi; README'ye göre bu dosyadaki varsayılanlar üretimdeki ana değerlere düzenli olarak eşitlenir. Bu yüzden aşağıdaki bazı kurallar orijinal paketten farklıdır.

## İçindekiler
- Sıralama nasıl çalışır (bir dakikada)
- Puanlanan sinyaller
- Paylaşım kuralları
- Erişimi ne düşürür
- Hesabının durumunu görmek
- Sınırlar

---

## Sıralama nasıl çalışır (bir dakikada) [resmî depo]

1. **Aday gönderiler iki yerden gelir:** takip edilen hesapların yeni gönderileri (Thunder) ve takip edilmeyen hesaplardan makine öğrenmesiyle bulunan gönderiler (Phoenix retrieval, SimClusters, popüler gönderiler listesi). İkisi aynı modelle birlikte sıralanır; yani yalnız takipçilerinin akışında değil, seni takip etmeyenlerin akışında da yarışırsın.
2. **Puanlamadan önce filtreler çalışır:** aynı gönderinin kopyaları, **48 saatten eski** gönderiler, izleyicinin kendi gönderileri, engellenen veya sessize alınan hesaplar, **sessize alınan kelimeler**, daha önce gösterilmiş veya sunulmuş gönderiler, izleyicinin erişemeyeceği abonelere özel gönderiler.
3. **Phoenix modeli her eylem için ayrı bir olasılık tahmin eder:** tek bir "kalite puanı" değil, beğeni, yanıt, paylaşım, takip, okuma süresi gibi birçok ayrı tahmin.
4. **Son puan, bu olasılıkların ağırlıklı toplamıdır.** Olumlu eylemler pozitif, olumsuz eylemler (ilgilenmiyorum, sessize al, engelle, bildir, okumadan geç) negatif ağırlık taşır.
5. **README'ye göre üç düzeltme uygulanır:** aynı yazarın ilk gönderisinden sonraki her gönderisi azalan bir çarpanla küçülür (yazar çeşitliliği); takip edilmeyen hesapların gönderileri ile takip edilen hesapların yanıt ve yeniden paylaşımları 1'in altında bir çarpanla indirilir; gösterimi belirli bir eşiğin altındaki yeni yazarlar yukarı taşınır.
6. **Görünürlük ayrı karar verilir:** Sıralama düzeni belirler; bir gönderinin gösterilip gösterilmeyeceğine ayrı bir görünürlük filtresi, izleyicinin engelleme ve sessize alma kararlarına ve diğer sistemlerin gönderiye ve hesaba eklediği etiketlere (ör. spam sınıflandırıcıları, beğeniye göre engelleme ve şikâyet oranı) bakarak karar verir.

Model izleyicilerin etkileşim geçmişinden öğrenir; elle tasarlanmış bir "kalite" ölçütü yoktur. Algoritmayı doğrudan kandıramazsın; tahmin ettiği **davranışları** hedeflersin: okumak için durmak, bir arkadaşa göndermek, yazarı takip etmek, sohbete katılmak. İyi anlatılmış bir hikâye tam olarak bunları üretir. Aşağıdaki kurallar dağıtımı ayarlar; etkileşimi hikâye kazanır.

## Puanlanan sinyaller [resmî depo]

README'deki listeye göre model şu eylemlerin olasılığını tahmin eder:

| Grup | Sinyaller |
|---|---|
| Etkileşim | Beğeni, yanıt, yeniden paylaşım, alıntı, paylaşım, **DM ile paylaşım**, **bağlantıyı kopyalayarak paylaşım** |
| Tıklama | Gönderi, profil, bağlantı, fotoğrafı büyütme, video açma, alıntılanan gönderi |
| Dikkat | Nitelikli video izlenmesi, okuma (dwell), okuma süresi, tıklama sonrası okuma süresi, videoya devam süresi, profil ziyaret süresi |
| Yazar | Yazarı takip etme |
| Olumsuz | İlgilenmiyorum, yazarı sessize alma, engelleme, bildirme, okumadan geçme |

**Ağırlıkları okurken dikkat:** `param.rs` açıklamasına ve README'ye göre ağırlıklar ham etkileşim sayılarını değil, **tahmin edilen olasılıkları** çarpar ve bir eylemin ağdaki olağan sıklığını da yansıtır (bildirme, beğeniden çok daha nadir olduğu için ağırlığı büyüktür). Bu yüzden ağırlık oranlarını "bir bildirim N beğeniyi siler" veya "bir DM paylaşımı N beğeniye eşittir" diye okuma; depo bu yorumu açıkça yanlış sayar. Güvenli sonuç şudur: hangi davranışların **pozitif ağırlıkla** puanlandığı ve hangilerinin şu an **sıfır** olduğu.

**2026-11-25 itibarıyla `param.rs`'te dikkat çeken varsayılanlar:**
- Paylaşım, DM ile paylaşım, bağlantı kopyalayarak paylaşım, yanıt, alıntı ve yazarı takip pozitif ağırlıkta.
- **Profil tıklaması, profil ziyaret süresi, video açma ve nitelikli video izlenmesi ağırlıkları 0.** Bu sinyaller tahmin ediliyor ama şu an puana eklenmiyor.
- Nitelikli video izlenmesi için asgari video süresi parametresi 10.000 ms (10 saniye). Ağırlık 0 olduğu sürece bu eşik puanı etkilemez.

Bu değerler deneylerle değişir; kurala çevirmeden önce dosyanın güncel hâline bak.

## Paylaşım kuralları

1. **İlk kelimelerde belirli bir iddiayla aç.** Okuma süresi ve "okumadan geçme" ayrı sinyallerdir [resmî depo]; Ekim 2026 güncellemesiyle model okuma süresini daha iyi tahmin ediyor ve aday bulma, sonuna kadar okunan gönderileri de öne çıkaracak biçimde eğitiliyor [resmî depo]. "İlk 8 kelime" eşiği [orijinal pakete göre]. Isınma cümlesi yazma; kanca gönderinin kendisidir.

2. **Gönderilerini aralıklı paylaş.** Aynı yazarın bir akış yanıtındaki her ek gönderisi azalan çarpanla küçülür [resmî depo]; art arda paylaşılan gönderiler birbirinin erişimini yer. "Orijinal gönderiler arasında ~60 dakika" [orijinal pakete göre].

3. **Konuyu baştan adlandır.** İzleyicinin takip ettiği konular sorguya eklenir ve konuya göre filtre vardır [resmî depo]. "İlk 10 kelimede konu" [orijinal pakete göre]. Belirsiz düşünce paylaşımları doğru kitleye yönlenmez.

4. **Birine gönderilmek için yaz.** Paylaşım, DM ile paylaşım ve bağlantıyı kopyalayarak paylaşım üç ayrı pozitif sinyaldir [resmî depo]. Her gönderi için test: "Biri bunu bir arkadaşına veya WhatsApp grubuna gönderir mi?" Bağlantı kopyalanıp WhatsApp gibi başka yerlere taşınabilir; oraya tek başına anlaşılır biçimde gidecek gönderiler yaz.

5. **Alıntıyı yorumla birlikte kullan.** Alıntı ve alıntılanan gönderiye tıklama ayrı terimlerdir [resmî depo]. Bir şey ekleyerek alıntılamak, düz yeniden paylaşımdan iyidir.

6. **Takip edilmek için yaz.** Yazarı takip etmek ayrı ve pozitif bir sinyaldir [resmî depo]. Yabancı birine "bundan daha fazlasını görmek istiyorum" dedirten gönderi, "hah, güzelmiş" dedirtenden iyidir.

7. **Profil yine önemli, ama puan için değil.** Orijinal paket profil tıklamasının puanlandığını söyleyip güçlü biyografi ve sabitlenmiş gönderi önerir. Güncel `param.rs`'te profil tıklaması ve profil ziyaret süresi ağırlıkları 0 [resmî depo]. Biyografi ve sabitlenmiş gönderi yine de ziyaretçiyi takipçiye çevirir; takip pozitif sinyaldir. Gerekçe değişti, öneri kaldı.

8. **Belirli şeyleri adlandır.** Sessize alınan kelimeler gönderiyi puanlamadan önce eler [resmî depo]. Jenerik etkileşim yemi ve öfke kelimelerinin sık sessize alındığı, belirli adların ise nadiren alındığı [orijinal pakete göre]. Belirlilik konuya yönlendirmeyi de kolaylaştırır (kural 3).

9. **Videoyu izlenme süresi için kur.** Orijinal paket "video asgari süreyi geçmezse video puanı almaz, eşik ~8 sn" der. Güncel depoda nitelikli video izlenmesi ağırlığı 0 ve süre parametresi 10 sn [resmî depo]; yani bugün bu kural puanı değiştirmiyor. Okuma ve izleme süresi sinyalleri ise duruyor. Altyazı ekle; videonun çoğunun sessiz izlendiği [orijinal pakete göre].

10. **İlk dakikalarda orada ol.** Gelen yanıtlara cevap vermek yeni etkileşim üretir ve sohbet sinyallerini besler. "İlk 30 dakika" [orijinal pakete göre]. Başında durabileceğin saatte paylaş; zamanlayıcıyı buna göre kur.

## Erişimi ne düşürür

- **Sessize alınan kelimeler:** Puanlamadan önce eleme [resmî depo].
- **Tahmin edilen olumsuz eylemler:** Gönderin insanların engellediği, sessize aldığı veya "ilgilenmiyorum" dediği içeriğe benziyorsa, kimse bir şey yapmadan önce puanı düşer [resmî depo]. Etkileşim yemi yalnız insanları rahatsız etmez, modellenen bir olumsuzluktur.
- **Art arda paylaşım:** Yazar çeşitliliği çarpanı (kural 2) [resmî depo].
- **Eski ve tekrar eden içerik:** 48 saatten eski gönderiler ve daha önce gösterilmiş gönderiler elenir [resmî depo]. Her mevsimde geçerli bir içeriği tekrar kullanacaksan yeni bir gönderi olarak, aralık bırakarak paylaş.
- **Hesap ve gönderi etiketleri:** Spam ve benzeri sınıflandırıcıların etiketleri görünürlük filtresine girer; bazı kurallar gönderiyi yalnız takip etmeyenlere öneri olarak gösterilirken düşürür [resmî depo]. Toplu otomatik etkileşim, satın alınmış takipçi ve koordineli paylaşım bu riski büyütür.

## Hesabının durumunu görmek

README'ye göre X, hesabına ve gönderilerine görünürlüğü etkileyen etiketlerin toplu istatistiklerini gösteren deneme aşamasında bir şeffaflık aracı sunuyor: [Under the Hood](https://x.com/i/jf/under_the_hood) (erişim kademeli açılıyor). Eylül 2026 güncellemesine göre rapor, hukuki bir talep nedeniyle bir gönderinin bir ülkede gösterilmediğini ve hangi ülke olduğunu da içeriyor [resmî depo]. Marka hesabının erişimi açıklanamayan biçimde düştüyse önce buraya bak.

## Sınırlar

- **Bu dosya yalnız "Sana Özel" akışını anlatır.** Arama, "Takip edilenler" akışı ve reklam dağıtımı ayrı sistemlerdir.
- **Hızla eskir.** Depo düzenli güncellenir ve deneyler küçük bir trafik dilimine farklı değerlerle çalışır. Bu dosyayı uzun süre sonra okuyorsan [depoyu](https://github.com/xai-org/x-algorithm) kontrol etmeden sayıları güncel sayma.
- **Kurallar X'e özgüdür.** Genel ilkeler (kanca başta, belirlilik, yanıtlarda orada olmak) diğer platformlara taşınır; mekanik ayrıntılar (yazar çeşitliliği çarpanı, 48 saat filtresi, ağırlıklar) taşınmaz.
- Karakter ve medya sınırları için [platform-sinirlari.md](platform-sinirlari.md), X stratejisinin bütünü için [platformlar.md](platformlar.md).
