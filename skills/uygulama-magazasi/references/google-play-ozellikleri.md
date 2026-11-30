# Google Play: Resmî Özellikler ve Kurallar

Bu dosyada iki tür bilgi var:

- **Kasım 2026'da kontrol edildi:** Yanında resmî Google bağlantısı olan maddeler o tarihte support.google.com veya developer.android.com'dan okundu.
- **Orijinal paketten:** İşaretli maddeler orijinal İngilizce paketin Mart 2026'da Google kaynaklarından aktardığı değerlerdir; bu uyarlamada yeniden doğrulanmadı.

Google politikaları sık günceller. Yayından önce aynı sayfaların güncel hâline bak. Bütün kaynaklar İngilizcedir.

## İçindekiler

- Karakter sınırları
- Meta veri politikası
- Türkçe yerelleştirme
- Ekran görüntüleri ve görseller
- Önizleme videosu
- Mağaza sayfası deneyleri
- Özel mağaza sayfaları
- Promosyon içeriği
- Android vitals eşikleri
- Puan, yorum ve cevaplar
- Arama sıralaması

## Karakter sınırları

Kaynak: https://support.google.com/googleplay/android-developer/answer/9859152

| Alan | Sınır | Aramada kullanılır mı? | Not |
|---|---|---|---|
| Uygulama adı | 30 karakter | Evet (en güçlü sinyal) | |
| Kısa açıklama | 80 karakter | Evet | Sayfada kullanıcının ilk gördüğü metin |
| Uzun açıklama | 4.000 karakter | Evet | Bütün metin okunur |
| Geliştirici adı | 64 karakter (orijinal paketten) | Kısmen | Adla aynı emoji/büyük harf kuralları |

Google'a göre bu sınırlar karakter türünden bağımsız en üst sınırlardır; Türkçe harfler fazladan yer kaplamaz.

Google ayrıca ad, kısa açıklama veya uzun açıklamada tekrarlayan ya da alakasız anahtar kelime kullanımının uygulamanın askıya alınmasına yol açabileceğini söylüyor.

## Meta veri politikası

Kaynak: https://support.google.com/googleplay/android-developer/answer/9898842

**Ad, simge ve geliştirici adı:**

- Ad en fazla 30 karakter
- Mağaza performansı veya sıralama iddiası yok ("Yılın uygulaması", "#1", "Best of Play 20XX")
- Fiyat veya promosyon metni ya da görseli yok ("%10 indirim", "50 TL iade")
- Google Play programlarına atıf yok ("Editörün Seçimi", "Yeni")
- Simgede yanıltıcı sembol yok
- Emoji, ifade simgesi veya tekrarlanan özel karakter yok
- Marka adının parçası değilse TAMAMI BÜYÜK HARF yok

**Açıklama:**

- Tekrarlayan veya alakasız anahtar kelime ve atıf yok; "gelmiş geçmiş en iyi oyun" gibi yanıltıcı iddia yok
- Kaynağı belirtilmemiş veya isimsiz kullanıcı yorumu yok
- Uygulamaların veya markaların veri karşılaştırması ihlal örneği olarak geçiyor; ünlü adı veya marka logosu izinsiz kullanılmaz

Orijinal paket, eylem çağrılarının ("Hemen indir", "Şimdi güncelle") ad ve kısa açıklamada yasak olduğunu aktarıyor; bu sayfada bu konuda bir ifade bulamadık. Ekran görüntülerinde eylem çağrısından kaçınılması ise görsel rehberinde açıkça yazıyor (aşağıda). Güvenli yol: adda ve kısa açıklamada eylem çağrısı kullanma.

## Türkçe yerelleştirme

Kaynak: https://support.google.com/googleplay/android-developer/answer/9859152

- Yüklemede varsayılan dil İngilizce (ABD, en-US). Uygulama bilgilerinin çevirilerini, dile özel ekran görüntüleri ve görsellerle birlikte ekleyebilirsin.
- Kendi çevirini eklemezsen Google Play sayfayı Google Translate ile otomatik çevrilmiş hâliyle veya varsayılan dilde gösterebilir. Google kendi hazırladığın çeviriyi öneriyor.
- Kullanıcının dil tercihi eklediğin dillerle eşleşirse yerelleştirilmiş görselleri görür.

Türkiye'deki kullanıcı için Türkçe (tr-TR) sayfayı elle yaz; makine çevirisini bırakma.

## Ekran görüntüleri ve görseller

Kaynak: https://support.google.com/googleplay/android-developer/answer/9866151

**Ekran görüntüleri:**

- Her cihaz türü için en fazla 8
- Telefon: 2-8 adet; büyük ekranlar (Chromebook, tablet): en az 4
- Yayın için farklı cihaz türlerinde toplam en az 2 ekran görüntüsü
- Telefon ve tablet: en kısa kenar en az 320 piksel, en uzun kenar en fazla 3840 piksel; uzun kenar kısa kenarın 2,3 katını geçemez
- Biçim: JPEG veya 24 bit PNG (saydamlık yok)
- Eylem çağrısı ekleme
- Görsel ve marka yazılarını pazara ve dile göre yerelleştir

**Öne çıkan görsel (feature graphic):**

- 1024 × 500 piksel; JPEG veya 24 bit PNG (saydamlık yok)
- Google Play performansı veya sıralaması ima eden içerik yok
- Çabuk eskiyen, zamana bağlı içerikten kaçın

**Simge:**

- 512 × 512 piksel, 32 bit PNG (saydamlıklı), en fazla 1024 KB

Orijinal paketten: önerilen telefon boyutu 1080 × 1920 (dikey), dosya başına en fazla 8 MB; Wear OS için 1:1, Android TV için 16:9.

## Önizleme videosu

Kaynak: https://support.google.com/googleplay/android-developer/answer/9866151

- Sayfaya YouTube adresiyle bir önizleme videosu eklenir (oynatma listesi veya kanal adresi değil)
- Video satır içinde sessiz olarak 30 saniyeye kadar otomatik oynayabilir
- Videoda reklam kapalı olmalı; gizlilik ayarı herkese açık veya liste dışı olmalı, gizli olmamalı; yaş sınırlı video kullanılmaz
- Farklı pazarlar için yerelleştirilmiş video önerilir

Videonun açılışı sessiz izlenince de anlaşılmalı: Türkçe ekran yazılarıyla, ilk saniyelerde ana faydayı göster. Otomatik oynatma cihaza, ayarlara, ağa ve yerleşime bağlıdır; dokunarak oynatma oranı bütün görüntülenmeyi ölçmez. Videonun işe yarayıp yaramadığına mağaza sayfası deneyi ve kendi dönüşüm verinle karar ver.

## Mağaza sayfası deneyleri (A/B, orijinal paketten)

- **Varyant:** Deney başına en fazla 3 (kontrol hariç)
- **Test edilebilen:** Simge, öne çıkan görsel, ekran görüntüleri, video, kısa açıklama, uzun açıklama
- **Aynı anda:** Varsayılan görseller için birden fazla deney yok
- **Kitle:** Yalnız oturum açmış Google Play kullanıcıları
- **Ölçüt:** İlk kez yükleyenler ve bir gün sonra uygulamayı tutanlar
- **Süre:** En az 7 gün (hafta içi/hafta sonu farkı için)
- **Yerelleştirilmiş deney:** Aynı anda en fazla 5 dilde

Türkçe sayfa için yerelleştirilmiş deney kur; İngilizce varsayılan sayfadaki deneyin sonucunu Türkiye'ye taşıma.

## Özel mağaza sayfaları

Kasım 2026'da kontrol edildi (https://support.google.com/googleplay/android-developer/answer/9867158):

- Uygulama başına en fazla **50** sayfa
- Hedefleme: ülke/bölge (bir ülke aynı anda tek bir sayfayla hedeflenir), belirli arama kelimeleriyle gelen kullanıcılar, uygulamayı kaldıranlar, reklam trafiği
- Her sayfada ad, simge, açıklamalar ve görseller değiştirilebilir; iletişim bilgileri, gizlilik politikası ve kategori bütün sayfalarda aynı kalır

Türkiye için kullanım örnekleri: yurt dışında da yayındaysan Türkiye'ye özel sayfa; Google Ads uygulama kampanyası için ayrı sayfa; uygulamayı silenlere "yenilikler" odaklı geri dönüş sayfası.

## Promosyon içeriği (LiveOps, orijinal paketten)

| Tür | Açıklama | Süre |
|---|---|---|
| Teklifler | İndirim, ücretsiz öğe, paket | En fazla 28 gün |
| Etkinlikler | Süreli uygulama içi etkinlik | Süre sınırı olmalı |
| Büyük güncelleme | Önemli yeni özellikler | En fazla 1 hafta |
| Ortak çalışma (oyunlar) | Oyunlar veya markalar arası iş birliği | Değişir |

- Standart inceleme için başlangıçtan **en az 4 gün** önce gönder
- Öne çıkarılma talebi için **en az 14 gün** önce gönder
- Google'ın aktardığı etki: öne çıkarılma sırasında keşif kaynaklı edinimler iki katın üzerinde

Teklif içeriğinde indirim oranı veya "eski fiyat" gösteriyorsan indirimli satış kurallarına uy: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`. Hukuki tavsiye değildir.

## Android vitals eşikleri

Kasım 2026'da kontrol edildi (https://developer.android.com/topic/performance/vitals):

| Ölçüt | Genel (cihazların ortalaması) | Telefon modeli başına |
|---|---|---|
| Kullanıcının fark ettiği çökme oranı | %1,09 | %8 |
| Kullanıcının fark ettiği ANR oranı | %0,47 | %8 |
| Aşırı kısmi uyanık tutma (wake lock) | %5 | - |

- Uygulama bir eşiği aşarsa Play görünürlüğü azaltabilir ve sayfada kullanıcıya uyarı gösterebilir.
- Play, son 28 günün verisine bakar; göstergeleri her gün 28 günlük ortalamayla kontrol eder.
- Bellek kullanımı ve kod optimizasyonu eşikleri için Google, görünürlük etkisinin Şubat 2027'den itibaren başlayabileceğini duyurdu.

Kullanıcılarının bir kısmı eski veya giriş segmenti Android telefon kullanıyorsa model başına eşiği aşan cihazları Play Console'da ayrıca izle; genel ortalama iyi görünürken tek bir yaygın model sorun çıkarabilir.

## Puan, yorum ve cevaplar

Kasım 2026'da kontrol edildi:

- Her kullanıcı yorumuna bir herkese açık cevap yazabilirsin; cevabı istediğin zaman düzenleyebilirsin. Önerilen cevaplar yalnız İngilizce yorumlar için var. Cevap verdiğinde kullanıcıya anlık bildirim ve e-posta gider; kullanıcı puanını veya yorumunu istediği zaman güncelleyebilir. Puan dağılımı ülke/bölgeye göre ayrılabilir. Kaynak: https://support.google.com/googleplay/android-developer/answer/138230
- Cevap kuralları: Yoruma açık, değerli ve doğru biçimde cevap ver; taciz edici, nefret içeren, küçümseyen içerik yok; talep veya tanıtım yapma; müstehcen içerik ve küfür yok (aynı kaynak).
- Uygulama içi puan isteme (In-App Review API): Kullanıcı yeterince deneyim kazandıktan sonra iste; aşırı isteme. Kartı göstermeden önce veya gösterirken "Uygulamayı beğendin mi?" ya da "5 yıldız verir misin?" gibi soru sorma. Kartın tasarımını değiştirme, üstüne katman koyma. Google gösterim sıklığına kota uygular ve kotanın değeri haber verilmeden değişebilir; bu yüzden API'yi bir düğmeye bağlama. Kaynak: https://developer.android.com/guide/playcore/in-app-review
- Puan veya yorum karşılığında ödül ya da teşvik sunma; zorla açılan pencere ve sahte yorum için ödeme yasak. Kaynak: https://support.google.com/googleplay/android-developer/answer/9898684

Türkçe cevap kalıpları için bkz. [yorum-yonetimi.md](yorum-yonetimi.md).

## Arama sıralaması (orijinal paketten)

Orijinal paketin Google kaynaklarına dayanarak sıraladığı etkenler:

1. **Meta veri uyumu:** En büyük ağırlık adda. Ad, kısa açıklama ve uzun açıklama birlikte okunur.
2. **Uygulama kalitesi:** Android vitals (çökme, ANR)
3. **Puan ve yorumlar:** Yıldız ortalaması ve yorum metni
4. **Yükleme hacmi ve hızı**
5. **Etkileşim ve elde tutma**
6. **Güncelleme sıklığı**
7. **Yerelleştirme:** Bölgeye göre kelime ve görsel uyarlaması

Kaynaklar: https://support.google.com/googleplay/android-developer/answer/4448378 , https://support.google.com/googleplay/android-developer/answer/9898842 , https://developer.android.com/topic/performance/vitals
