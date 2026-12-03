# Döngü Korkulukları ve Mevzuat

> Bu bilgiler hukuki tavsiye değildir; uygulamadan önce bir hukukçuya danış.

Döngüler bir takvimle çalışır; çoğu zaman müşteri verisine dokunur, bazen para harcar veya markanın adına konuşur. Bu dosya, kendi başına çalışan döngülerin zarar vermesini önleyen güvenlik kurallarını bir araya getirir. Gönderen, harcayan, yayımlayan veya kişisel veriye dokunan her döngüye uygula.

Mevzuatın kaynağı ve güncel ayrıntısı (madde numaraları, süreler, ceza tutarları) yalnız `pazarlama:pazarlama-mevzuati` skill'indedir. Burada yazmayan bir sayıyı veya kuralı tahmin etme.

## İki kademeli eylem modeli

Döngünün yapabileceği her eylemi sınıflandır:

**1. kademe: kendi başına güvenli.** Döngü bunları gözetimsiz yapabilir: veri okumak, analiz etmek, karşılaştırmak, puanlamak, **taslak hazırlamak** ve işi incelemeye **sunmak** (onay kuyruğuna koymak).

**2. kademe: onaya bağlı.** Varsayılan olarak insan kontrol noktası ister: para **harcamak**, **bütçe kaydırmak**, ileti **göndermek**, herhangi bir şeyi herkese açık **yayımlamak**, kayıt **silmek**, canlı hesap ayarlarını **değiştirmek**.

2. kademedeki bir eylem, her seferinde insan kontrolü olmadan yalnız şu iki şart birlikte sağlanınca çalışabilir: kullanıcı buna **açıkça izin vermiştir** *ve* eylem tavanlar ile bir izin listesiyle sınırlanmıştır (aşağıda). Bu yoksa döngü taslağı hazırlar, insan onaylar.

**Ret ve engel listesi istisnası.** Bir kişi ileti almak istemediğini söylediğinde onu engel listesine eklemek beklemez: ajan bunu kendi başına ve hemen yapar, çünkü reddi uygulamak yasal bir zorunluluktur. Reddin İYS'ye bildirilmesini ajan kuyruğa alır, bildirimin yapıldığını bir insan doğrular (`pazarlama:soguk-eposta` → `references/cevap-yonetimi.md`). Kayıt *silmek* ise onaya bağlı kalır.

## Harcama korkulukları (reklam yorgunluğu, arama reklamları, yeniden hedefleme, genişleme)

- **Kesin tavan:** döngünün hiçbir koşulda aşamayacağı günlük veya haftalık harcama tavanı; tavana yaklaşınca dur ve haber ver. Tavanı hesabın para biriminde ve TL olarak yaz; kur ve enflasyon nedeniyle her çeyrek gözden geçir.
- **Çalışma başına değişiklik sınırı:** bir çalışmada kaydırılabilecek bütçeyi sınırla (ör. en çok %20); böylece tek bir yanlış okuma her şeyi yeniden dağıtamaz.
- **İzin listesi:** yalnız belirtilen hesaplar ve kampanyalar kendi başına değişikliğe açıktır; diğer her şey onaya sunulur.
- **Yön korkuluğu:** ücretli değişiklikleri yalnız tıklama oranına veya edinme maliyetine göre değil, gelire ve ROAS'a göre değerlendir. Bir ara ölçütü iyileştirirken geliri kaybettirme.
- **İnsan onayı:** yeni kampanya açmak, bütçe tavanını yükseltmek, teklif stratejisini değiştirmek ve rakip markasıyla ilgili her değişiklik insan onayından geçer. Rakip markası ve arama reklamı kuralları için `pazarlama:pazarlama-mevzuati` → `references/pazaryeri-ve-vergi.md` ve `references/reklam-ve-etkileyici.md`; hesap düzeyindeki kesin duruşlar için `pazarlama:reklam-yonetimi` → `references/denetim-korkuluklari.md`.

## Yayımlama ve gönderim korkulukları (e-posta, SMS, WhatsApp, sosyal medya, basın, topluluk, yorumlar)

- **Varsayılan onay kuyruğudur.** Herkese açık veya dışarı giden her şey için taslak ve insan onayı. Otomatik *taslak* serbesttir; otomatik *yayımlama* açık izin olmadan yapılmaz.
- **Hacim tavanları:** çalışma başına ve alıcı başına sınırlar; döngü bir listeyi tek seferde boğamaz, bir kanala aşırı gönderi yapamaz.
- **Önce engel listesi:** her gönderimden önce engel listesini, ret kayıtlarını ve İYS durumunu kontrol et.
- **Tespit ve kullanım koşullarının olduğu yerde otomatik gönderi yok:** markanın sosyal medya gönderileri, basına yapılan öneriler ve topluluk cevapları insana sunulur (bot tespiti ve marka riski). LinkedIn kendi Kullanıcı Sözleşmesi'nde otomasyonu yasaklar; ayrıntı `pazarlama:soguk-eposta` → `references/linkedin-erisimi.md`.

## Türkiye mevzuatı: hangi kural hangi döngüye

Her kuralı yönettiği döngülerle eşleştir. Kısa özettir; kaynak ve ayrıntı ilgili referans dosyasındadır.

### Ticari elektronik ileti ve İYS

**Hangi döngüler:** yaşam döngüsü e-postası yenileme, yeniden etkileşim, kayıp sinyali, deneme dönüşüm, başarısız ödeme kurtarma, tavsiye dürtme, ilk kullanım ve SMS veya WhatsApp gönderen her döngü. Kaynak: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`.

- Tanıtım içeren e-posta, SMS ve sesli arama ticari elektronik iletidir; alıcının önceden onayı gerekir ve onay İYS'de görünmelidir. Gönderimden önce kanal bazında İYS kontrolü yap.
- Bilgilendirme iletileri (devam eden abonelik, tahsilat, satın alma ve teslimat bildirimleri) onay gerektirmez, ama içlerinde ürün veya hizmet tanıtılamaz. Başarısız ödeme hatırlatmasına indirim kodu veya ürün önerisi eklemek iletiyi ticari iletiye çevirir.
- Her ticari iletide gönderenin kimliği, erişilebilir bir iletişim bilgisi ve aynı kanaldan kolay, ücretsiz ret yolu bulunur. Ret gelince gönderim mevzuattaki süre içinde durur ve ret İYS'ye bildirilir.
- Onay, tanıtım iletisi gönderilerek istenemez. Bir döngü "izin verirseniz kampanyalarımızı göndereceğiz" diye toplu ileti atamaz.
- İptal sonrası "geri dön, indirim" türü geri kazanım iletisi ve başka paket öneren ödeme hatırlatması tanıtımdır, onay ister (`references/iys-ticari-ileti.md` bölüm 5). Ücretsiz plan kullanıcısına giden kurulum ve ipucu iletileri, terk edilen sepet hatırlatması, tekrarlayan yorum ve memnuniyet istekleri ve WhatsApp ile tanıtım gibi sınır durumlar teyit listesindedir (`references/teyit-gerekenler.md` → "Mesaj türü sınır durumları"). Döngü bunları kesin hükümle "bilgilendirme" saymaz; güvenli yol onaylı alıcılara göndermek veya uygulama içi mesaj kullanmaktır.

### Soğuk B2B erişim

**Hangi döngüler:** sinyal tarama, cevap sınıflandırma, gönderim alan adı sağlığı, dizi değerlendirme, cevaplardan genişleme ve geri bağlantı adayı bulma döngüsündeki erişim e-postaları. Kurallar `pazarlama:soguk-eposta` → `references/ticari-ileti-ve-kvkk.md`'de.

- Soğuk erişim yalnız tacir veya esnafa yapılır; tacir/esnaf istisnası, adreslerin gönderimden önce İYS'ye kaydedilmesine ve alıcının ret durumunun kontrol edilmesine bağlıdır. Tüketiciye onaysız tanıtım e-postası gönderilmez.
- **Ajan bu kontroller yapılmadan hiçbir gönderimi kendiliğinden başlatmaz.** Her alıcı için tacir/esnaf dayanağı, kaynak, İYS kayıt ve kontrol tarihi kayıtlı değilse ileti onay kuyruğunda kalır. Bu kaydın ispat için yeterliliği teyit listesindedir (`references/teyit-gerekenler.md` → "Otomatik (ajan) gönderim sistemlerinde kayıt ve ispat").
- Şahıs işletmesi sahibinin kişisel adresi, adı belli bir çalışanın iş adresi, tahmin edilen adresler ve LinkedIn mesajları gibi net olmayan durumlarda güvenli yol `pazarlama:soguk-eposta`'daki tablodadır; döngü bu durumları insana sunar.
- Bir kişiden gelen ret bütün kanallarda (e-posta, LinkedIn, telefon) geçerli sayılır.

### KVKK (kişisel veriye dokunan her döngü)

**Hangi döngüler:** kayıp sinyali, sinyal tarama ve zenginleştirme, sosyal dinleme, marka anılma, müşterinin sesi, yorum toplama, PQL ve yükseltme niyeti, yeniden hedefleme temizliği. Kaynak: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`.

- Veriyi belirli ve meşru bir amaçla, amaçla bağlantılı, sınırlı ve ölçülü işle; toplandığı amacın dışında kullanma (destek kaydını reklam hedeflemesine çevirmek gibi).
- Pazarlama amaçlı işlemenin hangi hukuki sebebe dayanacağı ayrıca değerlendirilir. Kurul kararlarına göre ticari ileti onayı ile KVKK açık rızası ayrı kutularda, ayrı metinlerle alınır ve hiçbiri hizmetin ön şartı yapılmaz (`references/kvkk.md` bölüm 3); pazarlama iletisinde meşru menfaatin yetip yetmediği teyit listesindedir (`references/teyit-gerekenler.md` → "Ticari ileti onayı ile KVKK açık rızasının ilişkisi").
- Aydınlatma yapılmış olmalı; silme ve bilgi taleplerini döngü kendi başına cevaplamaz, insana iletir.
- Yurt dışındaki analiz, e-posta, zenginleştirme ve CRM araçlarına veri göndermek yurt dışına aktarım sayılabilir; dayanağını belirle.
- Herkese açık paylaşımları, yorumları ve şikâyetleri kullanıcı adıyla toplamanın ve kişileri puanlamanın sınırı teyit listesindedir (`references/teyit-gerekenler.md` → "Herkese açık paylaşım, yorum ve şikâyetleri toplamak"). Dinleme döngüleri konuyu ve markayı izler, kişi profili biriktirmez.
- Karma (hash) alınmış müşteri listesi de kişisel veridir ve yurt dışındaki platforma yüklemek aktarımdır (`references/kvkk.md` bölüm 14); yüklemenin hukuki sebebi teyit listesindedir (`references/teyit-gerekenler.md` → "Müşteri verisini reklam platformlarına göndermek ve ziyaretçi tanımlama"); yeniden hedefleme döngüsü liste yüklemesini insan onayına bağlar.

### Reklam, etkileyici ve tüketici yorumları

**Hangi döngüler:** yorum ve kullanıcı içeriği toplama, yorum sitesi yönetimi, tavsiye dürtme, üretici keşif, başarı hikâyesi bulma, sosyal medya gönderileri. Kaynak: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`.

- Reklam olduğu anlaşılmalı; örtülü reklam yasaktır. Ödül, indirim veya ürün karşılığında yapılan paylaşımlarda ilişki açıkça belirtilir.
- Müşteri yorumunu, adını veya fotoğrafını yalnız izinle kullan: Kurul bu kullanım için meşru menfaati yeterli bulmadı, güvenli yol aydınlatma ve ayrı açık rızadır (`references/kvkk.md` bölüm 3). Kişinin herkese açık platformda kendi paylaştığı yorumun durumu teyit listesindedir (`references/teyit-gerekenler.md` → "Müşteri adı, fotoğrafı ve yorumunun reklamda kullanılmasında hukuki sebep").
- Sahte yorum yazma veya yazdırma. Reklamda kullanılan yorumlar kaynak mecradaki genel tabloyu yansıtmalı ve satın alması doğrulanmış kişilerden gelmeli; yalnız olumluları seçerek yanıltıcı tablo çizme. Teşviki olumlu yoruma veya yüksek puana bağlama; koşulsuz teşvikin serbest olup olmadığı teyit listesindedir (`references/teyit-gerekenler.md` → "Gerçek yorumlar için teşvik").

### Kampanya, indirim, abonelik ve düzenlenmiş sektörler

- İndirim veya üstü çizili fiyat yayımlayan döngüler (fiyat sayfası deneyi, kampanya dönemi döngüleri): `references/indirim-ve-fiyat.md`. Kişisel veriye dayanan fiyat farkı kişiselleştirilmiş fiyat kuralına tabidir (`references/indirim-ve-fiyat.md` bölüm 8); tamamen rastgele fiyat testleri teyit listesindedir (`references/teyit-gerekenler.md` → "Rastgele fiyat testleri").
- Çekiliş veya yarışma başlatan döngüler: `references/cekilis-ve-kampanya.md`; çekilişi döngü başlatmaz, insan kurar.
- Abonelik, iptal ve yenileme dokunan döngüler (başarısız ödeme kurtarma, genişleme, kayıp sinyali): `references/tuketici-ve-abonelik.md`. İptali zorlaştıran bir adım ekleme.
- Düzenlenmiş sektörler (bahis, kripto, sağlık, alkol ve tütün, finans, sigorta): döngü içerik yayımlamadan veya ileti göndermeden önce `references/sektorel-kisitlar.md` kontrolü insan onayına bağlanır.

### Platform kullanım koşulları

**Hangi döngüler:** sosyal dinleme, topluluk etkileşim, yorum sitesi yönetimi ve kazımaya dayanan her döngü.

- Hız sınırlarına ve otomasyon kurallarına uy; yorum platformlarının ve pazaryerlerinin cevap politikalarına uy; yasaklandığı yerde kazıma veya otomatik eylem yapma.
- Pazaryeri mağazasında soru ve yorum cevapları pazaryerinin satıcı kurallarına bağlıdır; döngü cevap taslağı hazırlar, gönderimi satıcı paneli kurallarına göre bir insan yapar.

Bir döngü onayı, izni veya kullanım koşullarına uygunluğu doğrulayamıyorsa durma koşulu **harekete geçmemektir**: işi bir insana sunar.

## Kişisel verinin durum dosyalarında tutulması

- Döngünün **durum** dosyasına veya **çalışma günlüğüne** ham kişisel veri (ad, e-posta, telefon) yazma; iç kimlik numarası veya karma (hash) değer kullan. Karma değeri de kişiyle eşleştirilebildiği sürece kişisel veri gibi koru.
- Kararı vermek için gereken en az kişisel veriyi çek; durum dosyasında biriktirme.
- Dışa aktarımları ve taslakları, amaçlanmadıkça paylaşılan veya eşitlenen klasörlerde tutma.

## Her zaman insana gidenler

Bunlar izin ne olursa olsun hiçbir zaman tamamen kendi başına çalışmaz:

- Olumsuz veya kriz niteliğinde marka anılmaları; şikâyetlere (Şikayetvar, pazaryeri yorumları, sosyal medya) ve hukuki, tıbbi veya finansal hassasiyetteki konulara verilecek cevaplar.
- Gündem yakalama açıları ([dongu-katalogu.md](dongu-katalogu.md) → "Gündem yakalama döngüsü" içindeki eleme listesine göre); her öneri veya gönderi insan onayından geçer.
- Yüksek değerli veya stratejik hesaplar (kurumsal müşteriler, kaybedilme riskindeki önemli markalar).
- **Gelirde** veya **reklam harcamasında** anormallik: hemen bildir, kendi kendine düzeltme.
- Veri silecek veya büyük bir kitleye tek seferde ulaşacak her şey.
- KVKK ilgili kişi başvuruları (silme, bilgi talebi) ve İYS ret bildiriminin doğrulanması.
- Düzenlenmiş bir sektöre dokunan içerik ve iletiler.

## Kapatma anahtarı

Takvimli her döngünün elle kapatılabilen bir anahtarı olmalı ve **bütün** döngüleri hızla nasıl durduracağını bilmelisin (takvimi veya cron'u kapatmak ya da döngü gövdelerinin kontrol ettiği genel bir bayrak). Bunu döngülerin zamanlandığı yere yaz. Claude Code'da oturum içi görevler `CronDelete` ile tek tek iptal edilir; `CLAUDE_CODE_DISABLE_CRON=1` ortam değişkeni zamanlayıcıyı tamamen kapatır (https://code.claude.com/docs/en/scheduled-tasks, İngilizce). Bulut ve masaüstü görevlerini kendi yönetim ekranlarından durdur. Hızla durduramadığın döngü bir risktir.

## Yayına almadan önce korkuluk listesi

Gönderen, harcayan, yayımlayan veya kişisel veriye dokunan bir döngüyü zamanlamadan önce:

- [ ] Her eylem 1. kademe (kendi başına) veya 2. kademe (onaya bağlı) diye sınıflandı.
- [ ] 2. kademe eylemler onaya sunuluyor ya da açık izin + tavanlar + izin listesiyle sınırlı.
- [ ] Harcama döngülerinde kesin tavan ve çalışma başına değişiklik sınırı var.
- [ ] Gönderim döngüleri engel listesini, ret kayıtlarını ve İYS durumunu kontrol ediyor ve hacim tavanları var.
- [ ] Ticari ileti, KVKK, reklam ve platform kuralları karşılanıyor; belirsiz durumda varsayılan "harekete geçme".
- [ ] Soğuk erişimde her alıcının tacir/esnaf dayanağı ve İYS kaydı kayıtlı.
- [ ] Durum dosyalarında ve günlüklerde ham kişisel veri yok.
- [ ] Her zaman insana giden durumlar bir insana yönleniyor.
- [ ] Belgelenmiş bir kapatma anahtarı var.
