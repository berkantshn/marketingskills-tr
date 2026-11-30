# Apple App Store: Resmî Özellikler ve Kurallar

Bu dosyada iki tür bilgi var:

- **Kasım 2026'da kontrol edildi:** Yanında resmî Apple bağlantısı olan maddeler o tarihte developer.apple.com'dan okundu.
- **Orijinal paketten:** İşaretli maddeler orijinal İngilizce paketin Mart 2026'da Apple kaynaklarından aktardığı değerlerdir; bu uyarlamada yeniden doğrulanmadı.

Apple sınırları ve kuralları sık değiştirir. Yayından önce aynı sayfaların güncel hâline bak. Bütün kaynaklar İngilizcedir.

## İçindekiler

- Karakter sınırları
- Anahtar kelime alanı
- Türkiye vitrini ve yerelleştirme
- Ekran görüntüleri
- Önizleme videosu
- Özel ürün sayfaları
- Ürün sayfası testleri
- Uygulama içi etkinlikler
- Puan ve yorumlar
- Meta veri ret nedenleri

## Karakter sınırları

| Alan | Sınır | Aramada kullanılır mı? | Not |
|---|---|---|---|
| Uygulama adı | En az 2, en fazla 30 karakter | Evet | Dile göre yerelleştirilir |
| Alt başlık | 30 karakter | Evet | Başka uygulamaya atıf ve doğrulanamayan iddia yok |
| Anahtar kelimeler | 100 bayt | Evet (gizli) | Her kelime ikiden fazla karakter |
| Açıklama | 4.000 karakter | Hayır | Düz metin, HTML desteklenmez |
| Tanıtım metni | 170 karakter | Hayır | Yeni sürüm göndermeden değiştirilebilir |
| Yenilikler | 4.000 karakter | Hayır | İlk sürümde yok, sonraki her sürümde zorunlu |
| Uygulama içi satın alma adı | 35 karakter (orijinal paketten) | Öne çıkarılan satın almalar aramada görünebilir | |
| Uygulama içi satın alma açıklaması | 55 karakter (orijinal paketten) | Hayır | |
| Uygulama içi etkinlik adı | 30 karakter (orijinal paketten) | Orijinal pakete göre evet | |
| Etkinlik kısa açıklaması | 50 karakter (orijinal paketten) | Orijinal pakete göre evet | |
| Etkinlik uzun açıklaması | 120 karakter (orijinal paketten) | Hayır | |

Kaynaklar: https://developer.apple.com/help/app-store-connect/reference/app-information/app-information (ad, alt başlık), https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information (anahtar kelime, açıklama, tanıtım metni, yenilikler), https://developer.apple.com/app-store/search/ (aramada kullanılan alanlar).

## Anahtar kelime alanı

Apple'ın söyledikleri (https://developer.apple.com/app-store/search/ ve https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information):

- Alan 100 bayt; App Store Connect başvuru sayfası "100 bayta kadar" diyor, arama rehberi "100 karakter" diye anlatıyor. Bayt sınırını esas al.
- Terimler virgülle ayrılır, virgülden sonra boşluk yok. Kelime öbeğinin içinde boşluk kullanılabilir. Örnek: `tarif,yemek,diyet listesi`
- Ad ve şirket adı zaten aranır; anahtar kelimede tekrarlama. Ad, alt başlık veya kategoride geçen kelimeleri tekrarlama.
- Eklediğin kelimenin çoğulunu ekleme; Apple bunları tekrar sayıyor (İngilizce örnek: "climb", "climbs").
- Çok genel terimler ("app", "game"), dolgu kelimeleri, kendi markan değilse # veya @ gibi özel karakterler, rakip uygulama adları, izinsiz marka, ünlü adı ve korumalı ifadeler, alakasız terimler kullanılmaz.
- Tanıtım metni sıralamayı etkilemez; anahtar kelime göstermek için kullanılmamalı.

**Türkçe harfler ve bayt:** UTF-8 kodlamada ı, ğ, ş, ç, ö, ü gibi harfler birer bayt değil ikişer bayt tutar. "öğrenci" 7 harf ama 9 bayttır. App Store Connect sayacıyla kontrol et ve hesaplarını bayt üzerinden yap. Türkçe karaktersiz yazımların bayt tasarrufu ve eşleşme testi için bkz. [turkce-anahtar-kelime.md](turkce-anahtar-kelime.md).

## Türkiye vitrini ve yerelleştirme

- Apple'ın App Store yerelleştirme tablosunda Türkiye için varsayılan dil İngilizce (Birleşik Krallık), ek desteklenen dil Türkçe olarak listeleniyor. Kaynak: https://developer.apple.com/help/app-store-connect/reference/app-store-localizations
- Apple'a göre kullanıcıya gösterilen dil; bulunduğu yerin App Store dili, cihaz dili, eklediğin diller ve App Store Connect'teki birincil dil gibi etkenlere bağlı (aynı kaynak).
- Birincil dil, bir ülke veya bölge için yerelleştirilmiş meta veri vermediğinde gösterilen dildir; istediğin zaman değiştirilebilir. Kaynak: https://developer.apple.com/help/app-store-connect/reference/app-information/app-information
- Bir vitrinde hangi dillerin aramada birlikte kullanıldığını Apple belgelemiyor. ASO çevrelerinde Türkiye vitrininde İngilizce (Birleşik Krallık) ve Türkçe anahtar kelime alanlarının birlikte arandığı görüşü yaygındır; bu bir gözlemdir, kendi verinle sına.

## Ekran görüntüleri (orijinal paketten)

| Cihaz | Zorunlu mu? | Adet | Boyut (dikey) |
|---|---|---|---|
| 6,9" iPhone | **Zorunlu** | 1-10 | 1260 × 2736 |
| 13" iPad | **Zorunlu** (iPad destekleniyorsa) | 1-10 | 2064 × 2752 |
| Mac | Varsa | 1-10 | 2880 × 1800'e kadar (16:10) |
| Apple Watch | Varsa | 1-10 | Modele göre |
| Apple TV | Varsa | 1-10 | 1920 × 1080 veya 3840 × 2160 |
| Apple Vision Pro | Varsa | 1-10 | 3840 × 2160 |

- Biçim: JPEG, PNG
- Apple, zorunlu temel boyutlardan küçük cihazlara otomatik ölçekler
- Apple'a göre aramada puanla birlikte en fazla üç ekran görüntüsü veya önizleme gösterilebilir (platforma ve görsel yönüne göre). Kaynak: https://developer.apple.com/app-store/search/

Ekran görüntüsü üzerindeki yazıların Haziran 2025'ten beri aramada kullanıldığı ASO araç sağlayıcılarının gözlemidir; Apple'ın arama rehberinde bu konuda bir ifade yok.

## Önizleme videosu (orijinal paketten)

- **Adet:** Uygulama başına en fazla 3
- **Süre:** 15-30 saniye
- **En büyük dosya:** 500 MB
- **Kodek:** H.264 (10-12 Mbps, 30 fps'e kadar) veya ProRes 422 HQ
- **Ses:** Stereo, 256 kbps AAC veya PCM, 44,1/48 kHz
- **Biçim:** .mov, .m4v, .mp4
- **Davranış:** Ürün sayfasında sessiz otomatik oynar

Videonun ilk saniyeleri sessiz izlenir; Türkçe ekran yazısı (altyazı değil, ekrana gömülü kısa başlık) kullan.

## Özel ürün sayfaları

Kasım 2026'da kontrol edildi (https://developer.apple.com/app-store/custom-product-pages/):

- iPhone ve iPad için varsayılan sayfaya ek en fazla **70** sayfa yayımlanabilir.
- Her sayfada ekran görüntüleri, tanıtım metni ve önizleme videoları değiştirilebilir; sayfanın her yerelleştirmesi için ayrı eklenebilir.
- Sayfaya anahtar kelime atanabilir; bu durumda sayfa o aramalarda varsayılan sayfa yerine çıkabilir. Seçilen kelimeler sayfanın amacına uymalı ve her kelime birleşimi tek bir sayfaya ait olmalı.
- Sayfa meta verisi incelemeye gönderilir; bu, uygulama güncellemesinden bağımsız yapılabilir.
- Derin bağlantılar iOS 18 / iPadOS 18 ve sonrasında desteklenir.

Türkiye için kullanım örnekleri: Instagram reklamından gelen kitleye ayrı sayfa, sınav dönemi için eğitim uygulamasında "YKS hazırlık" sayfası, bayram dönemi için yemek tarifi uygulamasında "bayram menüsü" sayfası.

Orijinal paketin aktardığı performans verisi için bkz. [kiyaslar.md](kiyaslar.md).

## Ürün sayfası testleri (A/B, orijinal paketten)

- **Varyant:** Orijinale karşı en fazla 3
- **Test edilebilen:** Simge, ekran görüntüleri, önizleme videoları
- **Test edilemeyen:** Ad, alt başlık, açıklama, anahtar kelimeler
- **Aynı anda:** Uygulama başına 1 test
- **En uzun süre:** 90 gün
- **Simge koşulu:** Bütün simge varyantları yayımlanmış uygulama paketinde bulunmalı
- **Güven:** Apple %90 eşiğini öneriyor (Bayesçi yöntem)
- Başlamış test değiştirilemez

Türkiye vitrini küçük bir trafik üretir; test uzun sürebilir. Tek seferde tek büyük değişikliği test et. Test tasarımı için `pazarlama:ab-testi` (henüz yayımlanmadıysa orijinal paketteki `ab-testing`).

## Uygulama içi etkinlikler (orijinal paketten)

- **Onaylı:** App Store Connect'te aynı anda en fazla 15
- **Yayında:** App Store'da aynı anda en fazla 10
- **Süre:** Etkinlik başına en fazla 31 gün
- **Ön tanıtım:** Başlangıçtan en fazla 14 gün önce
- **Rozet türleri:** Challenge, Competition, Live Event, Major Update, New Season, Premiere, Special Event

**Etkinlik kartı görseli:** 16:9, en az 1920 × 1080, en fazla 3840 × 2160
**Etkinlik ayrıntı görseli:** 9:16, en az 1080 × 1920, en fazla 2160 × 3840

**Uygun olmayan:** Tekrarlayan günlük görevler, yeni içerik olmadan yalnız fiyat indirimi, genel bilinirlik kampanyaları.

Türkiye takvimi için ana skill'deki "Türkiye takvimi" bölümüne bak.

## Puan ve yorumlar

Kasım 2026'da kontrol edildi (https://developer.apple.com/app-store/ratings-and-reviews/):

- Sistemin puan isteme penceresi 365 günde en fazla üç kez gösterilebilir. Sistem daha az da gösterebilir (orijinal paketten).
- İsteği kullanıcının memnun olduğu anda yap (bir işi, seviyeyi bitirdiğinde); yaptığı işi bölme.
- App Store Connect'ten, ne zaman yazılmış olursa olsun bütün yorumlara cevap verebilirsin. Cevap verdiğinde yorumu yazana bildirim gider ve yorumunu güncelleyebilir. Cevabını istediğin zaman düzenleyebilirsin; yalnız son hâli görünür.
- Özet puan her ülke vitrinine özeldir. Yeni sürümde sıfırlanabilir; Apple bunu idareli kullanmayı öneriyor ve sıfırlamanın yazılı yorumları silmediğini belirtiyor.

Türkçe cevap kalıpları için bkz. [yorum-yonetimi.md](yorum-yonetimi.md).

## Meta veri ret nedenleri

Apple App Store İnceleme Kuralları'ndan (https://developer.apple.com/app-store/review/guidelines/). 2.3.7, 2.3.10 ve 2.3.12 Kasım 2026'da okundu; diğerleri orijinal paketten, numaraları güncel kurallardan kontrol et.

| Kural | Ret nedeni |
|---|---|
| 2.3.1 | Gizli özellikler, yanıltıcı pazarlama, yanlış fiyat |
| 2.3.2 | Uygulama içi satın almaları açıklamada/ekran görüntülerinde belirtmemek |
| 2.3.3 | Uygulamayı kullanımda göstermeyen ekran görüntüleri (yalnız açılış/giriş ekranı) |
| 2.3.4 | Uygulama dışı içerik kullanan önizleme videoları |
| 2.3.5 | Yanlış kategori |
| 2.3.7 | Meta veriyi marka adları, popüler uygulama adları, fiyat bilgisi veya alakasız ifadelerle doldurmak; ad en fazla 30 karakter; alt başlıkta başka uygulamaya atıf veya doğrulanamayan iddia |
| 2.3.8 | Her yaşa uygun olmayan meta veri |
| 2.3.10 | Başka mobil platformların veya alternatif uygulama mağazalarının adı, simgesi, görseli ("Android", "Google Play", "AppGallery") |
| 2.3.12 | Önemli değişikliklerde genel geçer "Yenilikler" metni; basit hata düzeltmeleri genel açıklamayla geçebilir |
| 2.3.13 | Yanlış uygulama içi etkinlik meta verisi |

Ayrıca Apple, ücretli, teşvikli, süzülmüş veya sahte geri bildirimle yorumları ya da sıralamayı manipüle etmeye çalışanı geliştirici programından çıkarabileceğini söylüyor (İnceleme Kuralları, "Business" bölümü girişi).
