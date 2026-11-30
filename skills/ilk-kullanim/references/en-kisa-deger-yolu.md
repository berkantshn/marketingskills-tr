# En Kısa Değer Yolu

**En kısa değer yolu** (orijinalde Minimum Path to Value, MPTV): Kullanıcının emin bir karar verecek *kadar* değeri yaşamasını sağlayan en az adımlı yol.

Bu, *herhangi bir* değere giden en hızlı yol da değildir, bütün özellikleri gezdiren tur da. Kullanıcının "evet, bu bana göre" demesine yetecek kadar ikna edici bir ana giden en kısa rotadır. Geri kalan her şey bekler.

## Az adım neden kazanır: Hick yasası

**Hick yasası:** Karar vermenin süresi ve zahmeti, seçeneklerin sayısı ve karmaşıklığıyla birlikte artar. İlk kullanımdaki her adım, her form alanı ve her seçenek yeni bir karardır. Daha çok karar, daha çok tereddüt ve daha çok terk demektir.

En kısa değer yolu, Hick yasasının ilk kullanıma bilinçli uygulanmasıdır: Yolu, değere ulaşmak için gereken en az karara indir.

## Terkin gerçeği

Sandığından çok daha az zamanın ve sabrın var. Orijinal paketin aktardığı genel verilere göre (kaynak belirtilmemiş, Türkiye'ye özgü değil):

- **Ücretsiz denemeye kaydolanların %40-60'ı tek oturumdan sonra bırakıyor** ve bir daha dönmüyor.
- **Deneme terklerinin %75-80'i ilk gün içinde gerçekleşiyor.**

Kalma ya da bırakma kararı neredeyse hemen verilir. İlk oturumda değere ulaşılmazsa kullanıcıların çoğu çoktan gitmiştir. En kısa değer yolu, pencere bu kadar dar olduğu için vardır. Bu oranları hedef değil uyarı say; kendi ürününde ilk gün ve ilk hafta terkini ölç.

## Süreç: envanter → çıkar → yeniden kur

En kısa değer yolunu üç turda kurarsın (veya düzeltirsin):

1. **Envanter çıkar.** Kayıt ile değer arasındaki *her* adımı listele: her ekran, form alanı, tıklama, onay, izin penceresi ve boş ekran. Eksiksiz ve dürüst ol. Çoğu ekip kendi adım sayısını yarı yarıya eksik tahmin eder.

2. **Gerekli olmayanı çıkar.** Her adım için sor: Kullanıcı değere ulaşmak için bunu *şu an* yapmak *zorunda* mı? Değilse çıkar, sonraya at, önceden doldur veya atlanabilir yap. Varsayılan karar çıkarmaktır. Ayarlar, profil tamamlama, ileri seçenekler ve "bilsen iyi olur" eğitimleri ilk değer için neredeyse hiçbir zaman zorunlu değildir.

   Türkiye'de sık görülen ve çoğu zaman sonraya atılabilecek adımlar: e-Fatura / e-Arşiv başvurusu ve mali mühür, vergi levhası yükleme, pazaryeri API anahtarı alma, banka veya kargo firması entegrasyonu, ayrıntılı firma unvanı ve adres bilgisi. Bunlar gerçekten gerekliyse bile ilk değeri örnek veri, taslak veya test siparişiyle göster, resmî adımı kontrol listesine koy.

3. **Yeniden kur ve tekrarla.** Yolu yalnız elenmeden kalan adımlarla, önce değer gelecek sırada yeniden kur. Sonra ölç ve tekrarla: İlk kurulum bir hipotezdir, bitiş çizgisi değil. Kullanıcıların hâlâ nerede takıldığını izle ve yeniden kes.

## Örnek kalıplar

Değere giden yolu ünlü biçimde kısa olan küresel ürünler:

| Ürün | Kalıp |
|---|---|
| **Stripe** (küresel geliştirici ürünü örneği; ödeme altyapısı önerisi değil) <!-- abd-bilincli --> | Orijinal pakete göre **~7 satır kodla** çalışan bir ödeme entegrasyonu ve **~%60 aktivasyon**: hesap ayrıntılarından önce değer (gerçek bir tahsilat). |
| **Calendly** | Paylaşılabilir, çalışan bir randevu bağlantısına **3 adımlık** kurulum. Değer, hemen gönderebileceğin bir bağlantıdır. |
| **Notion** | **Kademeli açılım** (progressive disclosure): neredeyse boş başlar, özellikleri ancak kullanıcı ihtiyaç duydukça gösterir. İlk değere (yazılmış bir sayfa) giden yol çok kısadır; derinlik sonra açılır. |

Üçünde ortak kalıp: gerçek, kullanılabilir bir sonuca hızla ulaştır, karmaşıklığı istenene kadar sakla.

Türkiye'den aynı mantıkla kurgulanabilecek örnekler:

- **Randevu uygulaması (kuaför, klinik, eğitmen):** Hizmet adı ve çalışma saatleri girilir girilmez randevu bağlantısı hazırdır; ilk değer bu bağlantının WhatsApp'tan bir müşteriye gönderilmesidir.
- **Ön muhasebe uygulaması:** e-Arşiv bağlantısı kurulmadan önce taslak fatura oluşturup PDF olarak görmek.
- **Pazaryeri satıcı aracı:** Tek bir pazaryerini bağlayıp son siparişlerin panelde listelenmesi; ikinci pazaryeri ve stok eşitleme sonra.
- **Mobil fitness uygulaması:** Üç soruluk hedef seçiminden sonra hemen ilk 10 dakikalık antrenman; profil fotoğrafı, boy-kilo ayrıntıları ve bildirim izni sonra.

## Uygulama

- Önce değer anını (aha anı, bkz. SKILL.md) tanımla. En kısa değer yolu, *o* ana giden yoldur.
- İyileştirmeden önce bugünkü adımlarını say. Envanterini çıkarmadığın şeyi çıkaramazsın.
- Kalan her adımı, zorunlu olduğu kanıtlanana kadar suçlu say.
- Her yeniden kurulumdan sonra adım tamamlama oranını ve değere ulaşma süresini ölç; terk verileri, hata payının tek oturum olduğunu söylüyor.
