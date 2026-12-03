# Kanal Kanal İçerik Çözümlemesi

6. aşamanın tamamı: bir şirketin en iyi gönderilerinin ortak yanını bulmak ve bunu kullanıcının yeniden kullanabileceği formüllere çevirmek. Bu dosya şirketin kendi yayımladıklarına bakar. Başkalarının şirket hakkında söyledikleri 2. aşamanın "Sosyal medya ve üreticiler" satırına aittir. Tek bir gönderinin neden yayıldığını çözmek için `pazarlama:sosyal-medya` → `references/tersine-cozme.md`.

## İçindekiler
- Örneklem
- Üçe bölmek
- Görselleri okumak
- Kanal kontrol listeleri
- Yazım
- Görsel karşılaştırma sayfaları

---

## Örneklem

- **Hesaplar:** yalnız hedefin sitesinden bağlantı verilen veya biyografisi siteye dönen hesaplar. Site veya basın bağlantı veriyorsa kurucuların kişisel hesapları da sayılır (yalnız iş sıfatıyla yaptıkları paylaşımlar).
- **Dönem:** kanal başına son 180 günden en fazla 100 gönderi. Çekim tarihiyle `buyume-analizleri/<rakip-kisa-ad>/<kanal>/gonderiler.csv` dosyasına kaydet.
- **Oturma süresi:** 10 günden genç gönderileri atla; rakamları hâlâ hareket ediyor.
- **Kaynak:** ScrapeCreators veya Apify sosyal medya aktörleri (bkz. [veri-kaynaklari.md](veri-kaynaklari.md)). LinkedIn elle okunur. Kullanım koşullarına uy.

| Kanal | Her gönderiyi neyle puanla |
|---|---|
| YouTube | İzlenme (uzun videoları ve Shorts'u ayrı puanla) |
| TikTok | İzlenme; eşitlikte kaydetme ve paylaşma |
| Instagram | Beğeni + yorum (varsa Reels için izlenme) |
| X | Görüntülenme |
| LinkedIn | Tepki + yorum |
| Reddit | Puan |

Hedef bir WhatsApp veya Telegram kanalı da yürütüyorsa, oradaki gönderilerde karşılaştırılabilir bir puan olmayabilir (gösterilen tepki veya görüntülenme sayısı varsa onu kullan). Puan yoksa gönderileri listele, sıralama yapma.

## Üçe bölmek

Kodla, gönderileri tek kanal içinde sırala ve üçe böl. Üst üçte biri alt üçte birle kıyasla; ortadakini dışarıda bırak, çünkü karşıtlığı bulanıklaştırır. Puanları kanallar arasında asla kıyaslama: zayıf bir TikTok gönderisi çoğu zaman güçlü bir LinkedIn gönderisinden yüksek puan alır.

Bir kanalda 24'ten az oturmuş gönderi varsa rakamlarıyla listele ve kalıp ilan etme.

## Görselleri okumak

Üst üçte birdeki her gönderinin ve alt üçte birden aynı sayıda gönderinin küçük resmini, kapağını veya ilk slaytını tek seferde indir. TikTok ve Instagram medya bağlantılarının süresi saatler içinde dolar. Her dosyayı anlatmadan önce aç.

- Görselin gösterdiği **Gözlem**dir. Neden işe yarayabileceği **Çıkarım**dır.
- İnmeyen dosya "okunmadı" olur. Bir görseli asla açıklamasından veya başlığından anlatma.

## Kanal kontrol listeleri

### YouTube
- **Başlık:** kelime sayısı, sayı veya TL tutarı, birinci tekil şahıs, soru, köşeli parantez veya etiket, vaat
- **Küçük resim:** yüz ve ifadesi, üzerindeki yazı (kelime sayısı), ürün veya sonuç, bölünmüş ekran veya önce/sonra, baskın renk, logo
- **Eşleşme:** küçük resim başlığı mı tekrarlıyor, ikinci bir fikir mi ekliyor?
- **Biçim:** Shorts ve uzun video, süre, seri mi tek tek mi

### TikTok
- **Kapak:** hangi kare ve üzerindeki yazı
- **Açılış:** açıklamanın ilk satırı ve ilk saniyelerdeki ekran yazısı
- **Biçim:** konuşan kafa, ekran kaydı, slayt gösterisi, skeç, yeşil perde, düet veya birleştirme (stitch)
- **Ses:** trend olan mı, özgün mü
- Süre, etiket sayısı, paylaşım ritmi

### Instagram
- **Karışım:** Reels, carousel ve tek görsel; hangisi kazanıyor
- **Kapak veya ilk slayt:** başlık büyüklüğü, kelime sayısı, şablon
- **Carousel'ler:** slayt sayısı ve son slaytın ne istediği
- **Açıklama:** "devamı"ndan önce görünen satır
- **Izgara:** tekrar eden renkler, yazı tipi, çerçeveler, logo konumu
- **İş birliği etiketi:** ücretli iş birliği etiketi veya "reklam" ibaresi kullanılıyor mu (etkileyici gönderilerinde). Türkiye'de içerikte, diğer etiketlerden önce "Reklam" veya "Tanıtım" ibaresi gerekir; "#işbirliği" ve platformun ücretli ortaklık etiketi tek başına yetmez. Rakip yalnız platform etiketi kullanıyorsa bunu model alma: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` bölüm 7

### X
- "Daha fazla göster"den önce görünen **ilk satır** ve toplam uzunluk
- **Dizi mi tek gönderi mi**
- **Medya:** yok, ürün ekran görüntüsü, grafik veya ölçüt kartı, video, caps
- **Hesap:** kurucu mu marka mı, hangisi daha iyi performans gösteriyor
- En iyi gönderilerin rakam paylaşıp paylaşmadığı (gelir, kullanıcı, büyüme)

### LinkedIn
- "Daha fazlasını gör"den önce görünen **ilk iki satır**
- **Biçim:** yalnız metin, görsel, belge carousel'i, video
- Görsellerde insan mı ürün mü
- Şirket sayfası mı çalışan gönderileri mi, çalışan gönderileri şirketin LinkedIn reklamlarıyla örtüşüyor mu

### Reddit
- **Başlık kalıbı:** soru, hikâye, "şunu yaptım..."
- Alt topluluklar, metin ve bağlantı gönderileri
- Hesabın kimin için çalıştığını söyleyip söylemediği

## Yazım

Kanal başına:

- **Kazananların ortak yanı:** üç-beş özellik, her biri iki üçte birde de sayılmış ("üst 10 küçük resmin 7'sinde yüz var, alttakilerin 1'inde"). Sayılar Gözlemdir; neden Çıkarımdır.
- **Marka üslubu:** her gönderide süren şey: görsellerden okunan hex değerleriyle adlandırılmış renkler, yazı tipi, şablonlar, logo yerleşimi, tekrar eden seriler.
- **Formüller:** en iyi başlıkların, kapakların veya açılışların arkasındaki iki-üç doldurulabilir şablon, her biri gerçek bir örnekle; ör. "[Sayı] [kitle] [sonuç] için [ürün] kullanıyor. Nasıl mı?"
- **Ne değişti:** tarihler izin veriyorsa kırılma noktasından önce ve sonra.

Hedefin metinlerini ve görsellerini birebir kopyalama; formülü ve yapıyı al, kendi içeriğini üret. Türkçe metinlerde yapay zekâ kokusu kontrolü için `pazarlama:metin-yazarligi` → `references/yapay-zeka-kokusu.md`.

## Görsel karşılaştırma sayfaları

Kanal başına tek bir görsel: üstte üst üçte bir, altındaki satırda alt üçte birden örneklem, her biri puanı ve tarihiyle etiketli. İddia edilen bir kalıbı birinin kontrol etmesinin en hızlı yolu budur. İndirilen dosyalardan kur (ör. ffmpeg'in `tile` süzgeciyle) ve yazıda bağlantısını ver.
