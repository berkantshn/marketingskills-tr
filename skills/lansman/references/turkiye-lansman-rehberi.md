# Türkiye'de Lansman Rehberi

`SKILL.md`'deki "Bekleme listesi ve erken erişim", "Lansman zamanlaması" ve "Türk girişim medyası ve toplulukları" bölümlerinin ayrıntısı. Mevzuat özetleri bilgi amaçlıdır, hukuki tavsiye değildir; kaynak ve ayrıntı `pazarlama:pazarlama-mevzuati` referans dosyalarındadır.

## İçindekiler
- Geri sayım planı
- Bekleme listesi: form, onay ve davet dalgaları
- Beta kullanıcılarından kanıt toplamak
- Türk girişim medyası: kapılar ve sınırlar
- Product Hunt ile Türkiye lansmanını birlikte planlamak

---

## Geri sayım planı

Tarihi lansman günü (L) olarak al ve geriye say. Süreler örnektir; ekip büyüklüğüne göre sıkıştır veya uzat.

| Ne zaman | İş |
|---|---|
| L - 8 hafta | Hazırlık kapısı (SLC). Tarihi Türkiye takvimine göre kontrol et: bayram tatili, köprü günleri, yaz ortası, yılbaşı haftası, 11.11 ve Efsane Cuma, millî bayram ve anma günleri. Bayram tarihlerini Diyanet İşleri Başkanlığı takviminden ve resmî tatil kararından doğrula |
| L - 6 hafta | Bekleme listesi sayfası yayında: aydınlatma metni, ayrı ve işaretsiz ticari ileti onayı, İYS aktarımı. Yasal sayfalar (mesafeli satış, ön bilgilendirme, iptal yolu) taslakta |
| L - 4 hafta | Beta davetleri dalgalar hâlinde. Türk girişim medyası ve sektör yayınları listesi; topluluklarda katkı vermeye başla (duyuru değil) |
| L - 2 hafta | Lansman varlıkları (ekran görüntüleri, demo videosu), duyuru metinleri ([duyuru-sablonlari.md](duyuru-sablonlari.md)), basın notu. Lansman indirimi, hediye veya çekiliş varsa mevzuat kontrolü; çekiliş izni gerekiyorsa başvuru bu tarihten çok önce yapılmış olmalı |
| L - 1 hafta | Site yayına alma kontrolü ([site-yayina-alma-kontrolu.md](site-yayina-alma-kontrolu.md)); ödeme akışı gerçek işlemle denendi; destek ekibi hazır sorular listesiyle bilgilendirildi |
| L | Bekleme listesine davet, onaylılara duyuru e-postası, blog, sosyal medya, uygulama içi duyuru, basına haber notu; Product Hunt kullanılıyorsa Türkiye saatiyle sabahtan ertesi sabaha nöbet |
| L + 1-14 gün | Gelen geri bildirimi topla, ilk kullanım e-postalarını izle, haberleri ve yorumları takip et, özet e-postada lansmanı yeniden an |

Ramazan ayı boyunca içerik tüketim saatleri ve gündem değişir; dönemsel içerik mantığı için `pazarlama:icerik-stratejisi` → `references/turkiye-icerik-takvimi.md`. Dinî ve millî günleri satış baskısı için kullanma.

---

## Bekleme listesi: form, onay ve davet dalgaları

### Form

- **Alanlar:** Davet için gereken en az bilgi. Çoğu zaman e-posta yeterlidir; SMS ile davet edeceksen telefon. B2B'de şirket adı segmentlemeye yarar ama zorunlu yapma.
- **Aydınlatma:** Formun yanında aydınlatma metnine bağlantı. Metin; veri sorumlusunu, verinin hangi amaçla işleneceğini, kimlere aktarılabileceğini, toplama yöntemini ve hukuki sebebini ve kişinin haklarını anlatır. Aydınlatma ile açık rıza aynı onay kutusunda birleştirilmez. `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`.
- **Ticari ileti onayı:** Ayrı, boş gelen, isteğe bağlı bir kutu. Kayıt veya erken erişim bu onaya bağlanmaz. Elektronik ortamda alınan onay İYS'ye kaydedilir; kaydedilmeyen onay geçersiz sayılır. Onayın alındığı kullanıcıya bildirilir. `references/iys-ticari-ileti.md`.
- **Araçlar:** Form, e-posta ve bekleme listesi araçlarının çoğu yurt dışında barındırılır; bu yurt dışına veri aktarımıdır (`references/kvkk.md` → yurt dışına aktarım). Türkiye'deki servisler için `tools/TURKIYE.md`.
- **Çift doğrulama:** Kayıttan sonra "e-postanı doğrula" bağlantısı göndermek yanlış veya başkasına ait adresleri ayıklar; doğrulama iletisine tanıtım ekleme.

Form metni örneği: [duyuru-sablonlari.md](duyuru-sablonlari.md) → 5.

### Sıra ve tavsiye

"Arkadaşını davet et, sırada öne geç" kurgusu bekleme listesini büyütür ama iki noktaya dikkat:

- Arkadaşa giden davetin türü ve arkadaşın iletişim bilgisinin hangi hukuki sebeple işleneceği belirsizdir. Güvenli yol: kullanıcının kendi paylaştığı bir bağlantı (sistemin arkadaşa doğrudan ileti göndermemesi). Ayrıntı: `pazarlama:tavsiye-programi`.
- Sıradaki yer gerçek olmalı. "Önünde 3.214 kişi var" sayısı uydurmaysa yanıltıcı reklam riskidir (`references/reklam-ve-etkileyici.md`).

### Davet dalgaları

- Listeyi dalgalar hâlinde aç (ör. her hafta listenin %5-10'u). Her dalgadan sonra ilk kullanım verisine bak, sorun varsa dur.
- Önce en uygun profilleri davet et (hedef kitleye en çok benzeyenler, en çok etkileşimde bulunanlar).
- Davet edilip gelmeyenlere bir hatırlatma yeterli; daha fazlası tanıtım iletisine döner ve onay ister.
- Tam lansmanda listede kalan herkese tek bir "artık herkese açık" iletisi; tanıtım içeriyorsa yalnız onaylılara.
- Listeden silinmek isteyen olursa sil ve ret talebini İYS'ye işle.

### Bekleme listesi çekilişi ve hediyeleri

- "Kaydolanlar arasından 3 kişiye ömür boyu üyelik" kurayla belirlendiği için çekiliştir ve kural olarak Milli Piyango İdaresi izni gerektirir. Yasak değildir; izinle yapılır.
- "İlk 100 kayda 3 ay ücretsiz" gibi şartı karşılayan herkese verilen ödül kura sayılmaz.
- Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/cekilis-ve-kampanya.md` (hukuki tavsiye değildir).

---

## Beta kullanıcılarından kanıt toplamak

- Beta kullanıcısının yorumunu adıyla, fotoğrafıyla veya şirket adıyla lansman sayfasında kullanmak için ayrıca izin al; kullanım konusunu açıkça anlat ve izni sakla. Hangi hukuki sebebin yeterli olduğu tam net değildir; güvenli yol açık rızadır (`references/kvkk.md`).
- Yorumu değiştirme, olumsuzları gizleyerek tablo çizme. Reklamda kullanılan tüketici yorumları için satın alma doğrulaması aranır (`references/reklam-ve-etkileyici.md` → tüketici yorumları). Ürünü ücretsiz betada kullanmış, hiç satın almamış birinin sözünü reklamda veya lansman sayfasında kullanmanın bu kural karşısındaki durumu net değildir; güvenli yol, betadan ücretliye geçmiş müşterilerin yorumlarını kullanmak veya alıntıyı "beta kullanıcısı" diye açıkça işaretleyip kullanmadan önce hukukçuya sormaktır.
- Rakam kullanacaksan ölçülmüş olsun ("beta süresince 120 kullanıcı"), tahmin olmasın.
- Görüşme ve anket yöntemi: `pazarlama:musteri-arastirmasi`.

---

## Türk girişim medyası: kapılar ve sınırlar

Resmî sayfalarında görülenler (2026-12-01):

- **Webrazzi** ([webrazzi.com](https://webrazzi.com)): Başlığında kendini "Girişimler, Teknoloji, Dijital" diye tanımlıyor; Insights içerikleri, raporlar ve kendi etkinlikleri var. Ana sayfada "Girişiminizi Tanıtın" bağlantısı (webrazzi.com/girisim-formu), "Katkıda Bulun" (konuk yazar) bağlantısı, reklam ve iletişim sayfaları bulunuyor. Formun ve konuk yazar sayfasının içeriği otomatik erişimle açılamadı; koşullarını sayfada kendin oku.
- **Egirisim** ([egirisim.com](https://egirisim.com)): Kendini "Girişimcilik ve teknoloji odaklı yeni nesil medya. 2012'den beri girişim ekosisteminin gündemindeyiz." diye tanımlıyor. [İletişim sayfasındaki](https://egirisim.com/iletisim/) formda "Haber / basın bülteni" ve "Girişimimi eklemek istiyorum" konu seçenekleri ve ayrı bir "Girişim başvurusu" bağlantısı var.
- **Startups.watch** ([startups.watch](https://startups.watch)): Kendini Türkiye'deki ve Türk kurucuların dünyadaki girişimlerini kapsayan bir veri platformu olarak tanımlıyor. "For Startups" menüsünde "Add Startup" (girişim ekleme) ve "Claimed Profile(s)" (sahiplenilen profiller) seçenekleri var. Bir haber sitesi değil, veri platformudur: profilin doğru ve güncel olması yatırımcı ve basın araştırmalarında görünürlüğü etkiler.

Diğer teknoloji yayınları (ör. ShiftDelete.Net) ve adresleri: `tools/TURKIYE.md` → "Girişim medyası ve dizinleri". Sektörüne özel dergiler ve haber siteleri çoğu zaman genel girişim medyasından daha nitelikli alıcı getirir.

**Sınırlar:**

- Form veya başvuru haber garantisi değildir; yayın haber değerine kendisi karar verir.
- Haber değeri: yeni ürünün çözdüğü somut sorun, yatırım, tanınmış bir müşteri, kendi verinden çıkan bir bulgu. "Yeni sürüm yayında" tek başına çoğu zaman haber değildir.
- Ücretli içerik ve sponsorlu yazı reklam olduğu anlaşılacak biçimde yayımlanır; haber görünümlü ilan örtülü reklam riskidir. `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (hukuki tavsiye değildir).
- Gazeteci iletişim bilgisi kişisel veridir; toplu e-posta listesi kurmadan önce `pazarlama:halkla-iliskiler` (henüz yayımlanmadıysa orijinal paketteki `public-relations`) ve `references/kvkk.md`.
- Haberi lansman gününe yetiştirmek istiyorsan notu birkaç gün önce gönder ve yayın tarihini (ambargo) açıkça yaz; ambargoya uyulup uyulmayacağı yayının kararıdır.

---

## Product Hunt ile Türkiye lansmanını birlikte planlamak

- Product Hunt lansmanı Pasifik saatiyle gece yarısından hemen sonra başlar; Türkiye saatiyle sabah 10:01 (ABD yaz saati) veya 11:01 (ABD kış saati) ve ertesi sabaha kadar sürer. Kaynak ve diğer kurallar: `SKILL.md` → "Product Hunt lansmanı".
- Kitle farklıdır: Product Hunt global erken benimseyenleri, Türk medyası ve toplulukları Türkiye'deki müşteriyi getirir. Türkiye'ye satıyorsan asıl lansmanı Türkçe kanallarda yap; Product Hunt'ı İngilizce arayüzün ve global kitlenin hazır olduğu bir güne koy.
- İkisini aynı güne koymak ekibi iki ayrı yorum akışı arasında böler. Küçük ekipte ayrı günler daha yönetilebilir.
- Product Hunt'ta oy istemek ve oya bağlı hediye platform kuralına aykırıdır; Türkiye'de kurayla ödül ayrıca izne bağlıdır. Paylaşırken "deneyip yorum yazar mısın" de.
- Liste hazırlığı ve diğer global lansman siteleri: `pazarlama:dizin-kayitlari` (henüz yayımlanmadıysa orijinal paketteki `directory-submissions`).
