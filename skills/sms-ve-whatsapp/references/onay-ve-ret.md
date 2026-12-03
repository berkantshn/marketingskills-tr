# SMS ve WhatsApp İçin Onay ve Ret

Orijinal paketteki uyum (compliance) referansının Türkiye uyarlaması: kim kime ne gönderebilir, onay metni nasıl yazılır, ret nasıl işlenir, hangi kayıt tutulur. Kuralların kaynaklı ve ayrıntılı hâli `pazarlama:pazarlama-mevzuati` skill'inde; burada kısa özet ve uygulama örnekleri var.

> Bu bir uygulama rehberidir, hukuki tavsiye değildir. Büyük listelerde veya gelirin önemli kısmı SMS ve WhatsApp'tan geliyorsa kurulumu bir hukukçuya kontrol ettir.

## İçindekiler
- Türkiye'deki çerçeve (kısa özet)
- Bilgilendirme mi, ticari mi?
- Onay metni örnekleri
- Ticari SMS'te bulunması gerekenler
- Ret yönetimi
- Kayıt tutma
- WhatsApp'ın belirsiz durumu
- Yurt dışına gönderim yapıyorsan
- Denetime hazır kontrol listesi

---

## Türkiye'deki çerçeve (kısa özet)

Mal veya hizmet tanıtan, satın almaya özendiren ya da markanın tanınırlığını artırmayı amaçlayan SMS ticari elektronik iletidir. 6563 sayılı Kanun ve Ticari İletişim ve Ticari Elektronik İletiler Hakkında Yönetmelik'e göre:

- Ticari SMS, alıcının **önceden verdiği onayla** gönderilir ve onay **İYS'ye** (İleti Yönetim Sistemi) kaydedilir. İYS'de onayı görünmeyen bireysel alıcıya ticari SMS gönderilmez. İYS dışında alınan onay, mevzuattaki süre içinde İYS'ye işlenmezse geçersiz sayılır.
- Onaylar kanal bazında tutulur: sesli arama, SMS, e-posta. E-posta onayı SMS göndermeye yetmez.
- Alıcı **tacir veya esnafsa** önceden onay şartı yoktur, ama gönderimden önce İYS'de ret kaydı kontrol edilir. Kamu kurumları, kamu yararına çalışan dernekler ve bazı vakıflar ticari işletme işletseler bile tacir sayılmaz; onlara onaysız gönderim yapma. Şahıs işletmesi sahibinin kişisel numarası, serbest meslek erbabı ve çalışana verilen şirket hattı gibi sınır durumlar hâlâ belirsizdir; belirsizse onay al (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` bölüm 6).
- Gönderim aracı bir toplu SMS sağlayıcısı üzerinden yapılıyorsa, sağlayıcı da gönderimden önce İYS'de onayı kontrol eder ve onaysız alıcıya göndermez. Sağlayıcı başkası adına onay toplayamaz.
- **Onay, ticari SMS göndererek istenemez.** "Kampanyalarımızdan haberdar olmak için EVET yazın" türünden bir SMS'in kendisi yasaktır.
- Ticari iletilerde İYS mevzuatında **saat kısıtı** yok; ama tüketiciye yönelik uygulamanın saldırgan sayılıp sayılmadığı değerlendirilirken zamanı ve ısrarı dikkate alınır. Gece gönderimden kaçınmak iyi uygulamadır (`references/iys-ticari-ileti.md` bölüm 12).
- Telefon numarası **kişisel veridir**: aydınlatma metni, ticari ileti onayından ayrı tutulan KVKK açık rızası (gerekiyorsa) ve yurt dışı sunuculu araçlarda aktarım şartları için `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`.

Ayrıntı ve kaynak: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`, `references/kvkk.md`, `references/teyit-gerekenler.md`. Hukuki tavsiye değildir.

Bu çerçeve, orijinal paketteki ABD telefon pazarlaması yasasının, ABD operatör kayıt sisteminin ve eyalet bazlı gönderim saatlerinin yerini alır. Türkiye'de operatör kaydı yerine başlık (gönderici adı) onayı vardır: SKILL.md → "Başlık (gönderici adı)".

---

## Bilgilendirme mi, ticari mi?

| Mesaj | Genellikle | Dikkat |
|---|---|---|
| Doğrulama kodu (OTP), şifre sıfırlama, güvenlik uyarısı | Bilgilendirme | İçine kampanya koyma |
| Sipariş onayı, kargo, teslimat | Bilgilendirme | "Siparişin yolda, sıradakine %10 indirim" ticaridir |
| Randevu hatırlatma | Bilgilendirme | "Randevuna gelirken bu ayın kampanyası..." ticaridir |
| Ödeme, yenileme, fatura hatırlatma | Bilgilendirme | Yükseltme teklifi eklenince ticari |
| Terk edilen sepet, göz atıp çıkma | Ticari | Alışverişe özendirir |
| Hoş geldin kodu, kampanya, yeni ürün, bayram kutlaması | Ticari | Markayı öne çıkaran kutlama da ticaridir |
| Satın alma sonrası tek seferlik memnuniyet anketi | Bilgilendirme | İYS'nin aktardığı Bakanlık görüşüne dayanır; makul sürede, bir defa ve hiçbir ürün özendirilmeden. Ankete kupon eklenince ticari |
| Yorum isteği, tekrarlayan NPS anketi | Belirsiz | Yorum karşılığı indirim varsa ticari; belirsizse onaylı listeye gönder |
| Geri kazanım, yeniden sipariş hatırlatması | Ticari | |

Doğrulama kodu alıcı ret etse bile gönderilmeye devam eder; ret yalnız tanıtım iletileri içindir. Bu ve anket satırı İYS açıklamalarına dayanır, bağlayıcı mevzuat değildir (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` bölüm 5). Belirsiz kaldığında güvenli yol, mesajı ticari sayıp yalnız onaylı alıcıya göndermektir. Hâlâ açık sınır durumların listesi: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md` ("Mesaj türü sınır durumları"). Ret eden müşteri bilgilendirme mesajlarını almaya devam eder.

---

## Onay metni örnekleri

Her örnekte kutu **boş başlar**; satın alma veya üyelik bu onaya bağlanmaz; KVKK aydınlatma metni bağlantısı ayrıca yer alır. Metni telefon alanının ve gönder düğmesinin hemen yanına koy, sayfanın altına gömme.

**Ödeme sayfası (e-ticaret):**

> [ ] [Marka]'nın kampanya ve indirimleri hakkında SMS almak istiyorum. İstediğim zaman ücretsiz olarak çıkabilirim.

**SMS kulübü açılır penceresi veya formu:**

> Telefon numaranı bırak, kampanyaları ilk sen duy. Ayda birkaç SMS gönderiyoruz; her mesajdaki ret yoluyla istediğin zaman çıkabilirsin.
> [ ] [Marka]'dan kampanya SMS'i almayı kabul ediyorum.
> Kişisel verilerinin nasıl işlendiği: [Aydınlatma metni]

**Uygulama veya SaaS kayıt formu:**

> [ ] Yeni özellikler, kampanyalar ve ipuçları hakkında SMS almak istiyorum.
> [ ] Yeni özellikler, kampanyalar ve ipuçları hakkında e-posta almak istiyorum.

Kanal başına ayrı kutu, hangi kanalda onay alındığını İYS'ye doğru işlemeyi kolaylaştırır.

**WhatsApp (ayrı izin):** [whatsapp.md](whatsapp.md) → "İzin ve ret".

Uygulama notları:

- Onay elektronik ortamda (İYS dışında) alındıysa, alındığını ret yolunu da göstererek alıcıya bildir. Hoş geldin SMS'i bu işi görebilir ([akis-sablonlari.md](akis-sablonlari.md) → "Hoş geldin / onay teyidi").
- Onay, üyelik veya satış sözleşmesinin içine konuyorsa ayrı başlık ve okunur büyüklük gibi biçim şartları vardır; bu kurguyu kullanacaksan mevzuat referansına bak.
- Onay karşılığında indirim vermek ("SMS listesine katıl, %10 indirim kazan") yaygın bir kurgudur. Alışverişin kendisi ise onaya bağlanamaz: Onay vermeyen de aynı ürünü satın alabilmeli. Bu kurguyu kullanmadan önce hukukçuna danış.
- Kayıt formundaki form ve onay kutularının tasarımı için `pazarlama:kayit-akisi` (Türkçe form metinleri dâhil).

---

## Ticari SMS'te bulunması gerekenler

- **İçerik onaya uygun:** Kampanya SMS'i onayı verene kampanya; başka bir konuda onay verdiyse o konu.
- **Gönderen kimliği:** Tacirde MERSİS numarası ve ticaret unvanı; SMS gibi sınırlı alanlarda tacir için MERSİS numarası yeterli. Esnafta ad-soyad ile kimlik veya vergi numarası.
- **Erişilebilir bir iletişim bilgisi.**
- **Ret yolu:** Kolay ve ücretsiz, iletinin geldiği kanaldan kullanılabilir. SMS'te genellikle sağlayıcının verdiği numaraya "RET" yazıp göndermek.
- **Niteliği:** İleti tanıtım olduğu içerikten anlaşılmıyorsa SMS'in başında "kampanya", "tanıtım" gibi bir ibare.
- **Promosyon şartları:** İndirim veya hediye varsa açıkça yazılır; geçerlilik süresi ve şartlar kısa bağlantı gibi kolay erişilen bir yolla verilir. Çekiliş duyuruyorsan `pazarlama:pazarlama-mevzuati` → `references/cekilis-ve-kampanya.md`.

Başlık (gönderici adı) markanı gösterse de bu unsurların yerini tutmaz. Örnek alt bilgi ve karakter maliyeti: [akis-sablonlari.md](akis-sablonlari.md) → "Ticari SMS alt bilgisi".

Kaynak: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`. Hukuki tavsiye değildir.

---

## Ret yönetimi

**Anahtar kelimeler.** "RET" sağlayıcıların yaygın kullandığı kelimedir. Müşteriler bunun yerine "İPTAL", "DUR", "STOP", "ÇIK", "İSTEMİYORUM" da yazabilir; çift yönlü SMS kullanıyorsan bunları da ret say. Büyük-küçük harf ve Türkçe karakter farkını (iptal / İPTAL / IPTAL) yakala.

**Ret sonrası:**
- Göndermeyi mevzuattaki süre içinde durdur; en iyisi hemen, otomatik.
- Reti mevzuattaki süre içinde İYS'ye bildir. İYS'ye entegre sağlayıcı bunu kendisi yapıyorsa nasıl yaptığını teyit et.
- Kişiyi bütün ticari SMS akışlarından (kampanya, sepet, geri kazanım) çıkar; bilgilendirme mesajları devam eder.
- Kişi İYS ekranından da ret edebilir. Ret kaydını gönderim öncesi İYS'den okuyarak yakala; kendi listene güvenme.

**İsteğe bağlı teyit mesajı** (tek bir kez; içine kampanya koyma):

```text
[Marka]: Kampanya SMS'lerinden çıkarıldın. Sipariş bilgilerin gelmeye devam edecek.
```

**Yapma:**
- Reti giriş yapmaya, siteye gitmeye veya ücretli bir numaraya SMS atmaya bağlama.
- "Gerçekten çıkmak istiyor musun?" diye ikinci bir mesaj gönderme.
- Ret edene "son bir fırsat" kampanyası gönderme.

---

## Kayıt tutma

İspat yükü gönderendedir. Her onay için sakla:

- Onayın alındığı tarih ve saat
- Kaynak (form adı, sayfa adresi, mağaza içi tablet, uygulama ekranı)
- Kişiye gösterilen onay metninin tam hâli (metin sonradan değişirse eski sürümleri de)
- Kanal (SMS, e-posta, arama, WhatsApp)
- İYS'ye işlendiği tarih
- Ret varsa tarihi ve yolu

Kayıtların ne kadar süre saklanacağı mevzuatta belirlenmiştir; süre için `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`. Hukuki tavsiye değildir.

---

## WhatsApp'ın belirsiz durumu

Mevzuat ticari iletinin gönderildiği araçları açık uçlu sayar; telefon numarasına WhatsApp'tan gönderilen tanıtımın önceden onay kuralı dışında kaldığını söyleyen resmî bir metin yok, yani onay gerektiği varsayılmalı. İYS'nin kanalları ise sesli arama, SMS ve e-postadır; WhatsApp onayının İYS'de hangi kanala yazılacağı ve İYS kontrolünün nasıl yapılacağı hâlâ netleşmedi. Güvenli yol: WhatsApp tanıtımı için ayrı ve açık izin almak, izin metninde işletmenin adını ve WhatsApp'ı anmak, izni ispatlanabilir saklamak, ret yolunu her pazarlama şablonunda sunmak. Meta'nın kendi izin kuralları da ayrıca uygulanır. Ayrıntı: [whatsapp.md](whatsapp.md) ve `pazarlama:pazarlama-mevzuati` (bkz. `references/iys-ticari-ileti.md` bölüm 3; açık kalan kısım `references/teyit-gerekenler.md`). Hukuki tavsiye değildir.

---

## Yurt dışına gönderim yapıyorsan

Yabancı numaralara SMS veya WhatsApp gönderiyorsan alıcının ülkesinin kuralları da uygulanır. AB'de ve Birleşik Krallık'ta GDPR ve elektronik iletişim kuralları açık ve ayrı onay ister; ABD'de federal yasa ve operatör kaydı, Kanada'da ayrı bir istenmeyen ileti yasası vardır. Orijinal paketin uyum referansı bu ülkeleri ayrıntılı anlatır (İngilizce): https://github.com/coreyhaines31/marketingskills/blob/main/skills/sms/references/compliance.md . Birden çok ülkeye gönderiyorsan:

- Her abonenin hangi ülke kuralıyla onay verdiğini kaydet.
- En sıkı kuralı varsayılan yap.
- Alıcının yerel saatine göre gönder.
- O ülkede yerleşik bir hukukçuya danış.

---

## Denetime hazır kontrol listesi

- [ ] İşletme İYS'ye kayıtlı; SMS sağlayıcısı İYS entegrasyonlu
- [ ] Başlık (gönderici adı) onaylı ve ticaret unvanı veya tescilli markayla uyumlu
- [ ] Onay kutuları boş başlıyor, kanal başına ayrı, satın almaya bağlı değil
- [ ] Onay metni telefon alanının yanında; aydınlatma metni bağlantısı var
- [ ] Elektronik ortamda alınan onay İYS'ye zamanında işleniyor ve alıcıya bildiriliyor
- [ ] Her ticari SMS'te gönderen kimliği, iletişim bilgisi ve ret yolu var
- [ ] Bilgilendirme mesajlarında kampanya yok
- [ ] Ret anahtar kelimeleri (RET ve varyantları) çalışıyor; ret İYS'ye bildiriliyor
- [ ] Gönderim öncesi İYS kontrolü her kampanyada yapılıyor
- [ ] Onay kayıtları (zaman, kaynak, metin, kanal) saklanıyor
- [ ] WhatsApp tanıtımı için ayrı izin var
- [ ] Yurt dışı sunuculu araçlar için KVKK aktarım değerlendirmesi yapıldı
- [ ] Ret yolu üç ayda bir gerçek bir telefondan denenip çalıştığı doğrulanıyor
