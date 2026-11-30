# SMS ve WhatsApp Sağlayıcısı Seçimi

Orijinal paketteki platform referansının Türkiye uyarlaması. Orijinal, ABD'de çalışan SMS pazarlama platformlarını (Klaviyo SMS, Postscript, Attentive, Twilio vb.) fiyatlarıyla karşılaştırır; bunların çoğu Türkiye'deki numaralara İYS kontrollü ticari SMS göndermek için kurulmamıştır. Burada sağlayıcı adı değil, **seçim ölçütleri** öne çıkar; Türkiye'deki sağlayıcıların listesi `tools/TURKIYE.md` → "SMS ve WhatsApp" bölümündedir.

> Fiyat ve özellikler sık değişir; bu dosya fiyat vermez. Karar vermeden önce sağlayıcının güncel sayfasına ve sözleşmesine bak.

## İçindekiler
- Türkiye'de sağlayıcı türleri
- Sağlayıcıya sorulacaklar
- Duruma göre seçim
- Orijinal paketteki platformlar
- Kurulum kontrol listesi

---

## Türkiye'de sağlayıcı türleri

| Tür | Örnek (bkz. `tools/TURKIYE.md`) | Uygun olduğu durum |
|---|---|---|
| **Toplu SMS sağlayıcısı** (panel + API) | İleti Merkezi, Mutlucell, Netgsm, Verimor | Kampanya SMS'i, doğrulama kodu, sipariş bildirimleri; İYS kontrolü ve başlık başvurusu sağlayıcı üzerinden |
| **E-ticaret altyapısının hazır entegrasyonu** | ikas, IdeaSoft, Ticimax gibi altyapıların SMS sağlayıcısı entegrasyonları (hangi sağlayıcıyla çalıştığını altyapının yardım sayfasından kontrol et) | Sipariş ve kargo bildirimleri, basit sepet hatırlatması; kod yazmadan |
| **Çok kanallı pazarlama otomasyonu** | Insider One, Related Digital (SMS ve WhatsApp desteğini kendi sayfalarından kontrol et) | E-posta, SMS, bildirim ve WhatsApp'ı aynı müşteri profiliyle ve davranışa bağlı akışlarla yönetmek |
| **WhatsApp çözüm ortağı (BSP)** | Meta'nın çözüm ortakları; bazı SMS sağlayıcıları da sunar | WhatsApp şablonları, sohbet otomasyonu, temsilci paneli |
| **Uluslararası API** | Twilio, Infobip, Sinch gibi | Birden çok ülkeye gönderim, ürüne gömülü SMS; Türkiye'deki başlık ve İYS süreçlerini nasıl yürüttüklerini ayrıca sor |

Çoğu işletme ikisini birlikte kullanır: Bildirimler için altyapının entegrasyonu veya toplu SMS sağlayıcısı, kampanya akışları için otomasyon platformu.

---

## Sağlayıcıya sorulacaklar

**Mevzuat ve başlık**
- İYS entegrasyonu var mı? Gönderim öncesi onay kontrolünü ve gelen retlerin İYS'ye bildirilmesini kendisi yapıyor mu?
- Ticari ve bilgilendirme gönderimlerini ayrı mı işaretliyor? Tacir/esnaf alıcı türünü destekliyor mu?
- Başlık (gönderici adı) başvurusunu o mu yürütüyor? Hangi belgeleri istiyor, ne kadar sürüyor? Bir sağlayıcının rehberi örnek olarak burada: https://www.iletimerkezi.com/en/docs/guides/sms-basligi-nasil-alinir (sağlayıcı belgesi; kuralları kendi sağlayıcından teyit et).
- Ret anahtar kelimesini ve ret numarasını nasıl sağlıyor? Gelen ret SMS'ini sana webhook veya raporla iletiyor mu?

**Teknik**
- Türkçe karakterli mesajı hangi yöntemle gönderiyor (Türkçe ulusal dil tablosu mu, UCS-2 mi)? Parça başına karakter sınırları ve ücretlendirme ne? Mesaja kendisi bir ek koyuyor mu?
- Çift yönlü SMS (müşterinin yanıt yazabilmesi) var mı, hangi numarayla?
- API, webhook, teslim raporu; e-ticaret altyapına ve CRM'ine hazır entegrasyon
- Gönderim hızı sınırı ve toplu gönderimi zamana yayma (throttling)
- Doğrulama kodu için öncelikli hat, SMS pompalamaya karşı sınırlama

**Veri ve KVKK**
- Veri Türkiye'de mi işleniyor, yurt dışında mı? Veri işleyen sözleşmesi imzalanıyor mu? (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`; hukuki tavsiye değildir)

**Ticari**
- Fiyat parça başına mı, mesaj başına mı? Paket ve kontör süresi doluyor mu?
- Başlık, numara veya aylık platform ücreti var mı?
- Sözleşme süresi ve çıkış koşulları

---

## Duruma göre seçim

| Durum | Önerilen yol | Neden |
|---|---|---|
| Hazır altyapıda e-ticaret, ilk SMS adımları | Altyapının SMS entegrasyonu + toplu SMS sağlayıcısı | Sipariş ve kargo bildirimleri kodsuz kurulur |
| E-ticaret, sepet ve geri kazanım akışları önemli | Çok kanallı otomasyon platformu | Davranışa bağlı tetikleyici, e-postayla ortak profil |
| SaaS, ürün içi olaylara bağlı SMS | Toplu SMS sağlayıcısının API'si veya uluslararası API | Olay tetikleyicileri kendi sisteminde |
| Mobil uygulama | Önce uygulama bildirimi; SMS yalnız doğrulama ve kritik bildirim için | SMS pahalı; ticari SMS İYS onayı ister |
| Yerel hizmet (kuaför, klinik, kurs) | Toplu SMS paneli + WhatsApp Business uygulaması | Randevu hatırlatma SMS'le, yazışma WhatsApp'ta |
| WhatsApp'tan satış ve destek | WhatsApp çözüm ortağı | Şablonlar, temsilci paneli, katalog |
| Birden çok ülkeye gönderim | Uluslararası API + Türkiye için yerel sağlayıcı | Ülke kurallarını ayrı ayrı yönetmek |

---

## Orijinal paketteki platformlar

Orijinal paket ABD odaklı şu platformları anlatır (İngilizce rehberler SKILL.md → "Araçlar" tablosunda): Klaviyo SMS (Klaviyo e-postasıyla birlikte), Postscript (Shopify'a özel), Attentive (tam hizmet), Twilio ve Plivo (geliştirici API'si), AudienceTap (ürün paketine QR ile izin), Brevo (AB odaklı e-posta + SMS), SimpleTexting (küçük işletme), Customer.io (davranışa dayalı otomasyon).

Türkiye'deki numaralara ticari SMS göndermek için bunlardan birini düşünüyorsan önce şunları sor: Türkiye'de başlık başvurusu yapabiliyor mu, İYS kontrolünü yapıyor mu, Türkçe karakteri nasıl ücretlendiriyor. Yurt dışına satış yapıyorsan bu platformlar o pazarlar için uygun olabilir.

---

## Kurulum kontrol listesi

Hangi sağlayıcıyı seçersen seç:

- [ ] İşletmenin İYS kaydı tamam; sağlayıcı İYS'ye bağlı
- [ ] Başlık onaylı; ticaret unvanı veya tescilli markayla uyumlu
- [ ] Ticari ve bilgilendirme gönderimleri ayrı tanımlı
- [ ] Ret anahtar kelimesi ve numarası çalışıyor; retler İYS'ye gidiyor
- [ ] Türkçe karakter yöntemi ve parça sınırları biliniyor; şablonlar buna göre kısaltıldı
- [ ] Teslim raporları ve tıklama takibi (UTM) çalışıyor
- [ ] Toplu gönderim zamana yayılıyor
- [ ] Gece kampanya gönderimi kapalı
- [ ] Onay kayıtları (zaman, kaynak, metin) saklanıyor
- [ ] Veri işleyen sözleşmesi ve yurt dışı aktarım değerlendirmesi yapıldı
