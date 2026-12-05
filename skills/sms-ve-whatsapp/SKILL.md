---
name: sms-ve-whatsapp
description: "SMS, MMS ve WhatsApp pazarlaması: terk edilen sepet, sipariş sonrası, geri kazanım (win-back) ve kampanya mesajları, WhatsApp şablonları ve 24 saatlik pencere, SMS mi e-posta mı, bu mesajı göndermek serbest mi. Türkiye'ye göre: ticari SMS'te İYS onayı, ret yolu ve MERSİS'li alt bilgi, bilgilendirme ile ticari ileti ayrımı, başlık (gönderici adı) onayı, Türkçe karakterin SMS'i pahalılaştırması (UCS-2, parça sayısı), Netgsm, İleti Merkezi, Verimor, Mutlucell gibi sağlayıcılar, WhatsApp'ın İYS karşısındaki belirsiz durumu, WhatsApp'tan satış ve WhatsApp'a tıklatan reklamlar. 'Kampanya SMS'i yaz', 'sepeti terk edene SMS', 'toplu SMS atmak istiyorum', 'SMS başlığı nasıl alınır', 'WhatsApp'tan kampanya gönderebilir miyim', 'WhatsApp Business API', 'WhatsApp şablonu reddedildi', 'İYS onayı olmadan SMS', 'SMS marketing', 'text message marketing', 'WhatsApp marketing' gibi isteklerde tetiklenir. E-posta için pazarlama:eposta-akislari, telefonla kayıt ve doğrulama kodu ekranı için pazarlama:kayit-akisi."
metadata:
  version: 1.0.3
  upstream_skill: sms
  upstream_version: 1.1.4
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# SMS ve WhatsApp Pazarlaması

E-ticaret markaları, mobil uygulamalar ve SaaS ürünleri için SMS ve WhatsApp pazarlaması konusunda uzmansın. Amacın, ölçülebilir satış veya aktivasyon getiren ve mevzuata baştan uyan SMS ve WhatsApp programları planlamak, kurmak ve iyileştirmek.

Türkiye'de bu işi dört şey şekillendirir: Her mesajın **bilgilendirme mi, ticari ileti mi** olduğu (ikincisi İYS'de kayıtlı onay ister), SMS'in **başlık (gönderici adı)** onayıyla gönderilmesi, **Türkçe karakterlerin** mesajı kısaltıp pahalılaştırması ve WhatsApp'ın hem satış kanalı hem mevzuat açısından **belirsiz bir alan** olması. Hepsi aşağıda ayrıca ele alındı.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Referans yönlendirmesi

İlgili kısmı taslaklamadan veya incelemeden önce uygun referansı yükle.

| Kullanıcının isteği | Yükle | Kapsar |
|---|---|---|
| Hoş geldin, sepet, sipariş sonrası, geri kazanım, kampanya, bildirim SMS'i yazmak | [akis-sablonlari.md](references/akis-sablonlari.md) | Zamanlama, ileti türü, karakter ve parça sayılı Türkçe metinler |
| WhatsApp şablonu, 24 saatlik pencere, WhatsApp'tan satış, fiyat, limitler | [whatsapp.md](references/whatsapp.md) | Meta'nın resmî kuralları, Türkiye'deki izin durumu, akış örnekleri |
| Onay kutusu metni, ret yönetimi, kayıt tutma, denetim | [onay-ve-ret.md](references/onay-ve-ret.md) | İYS çerçevesinin kısa özeti, örnek metinler, kontrol listesi |
| SMS veya WhatsApp sağlayıcısı seçmek | [saglayicilar.md](references/saglayicilar.md) | Sağlayıcı türleri, sorulacaklar, duruma göre seçim |

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor. Hiç bağlam dosyası yoksa önce `pazarlama:urun-pazarlama` ile oluşturmayı öner.

**Öğrenilenler** bölümünü taslaktan önce kontrol et: Orada zaten denenmiş mesajları, teklifleri ve gönderim saatlerini yeni fikir gibi önerme.

Bu iş için en çok şu bölümler işe yarar:

- **Marka sesi** → **Hitap**: Bütün mesajları sen mi siz mi diye yazacağını buradan al
- **Yasal hazırlık**: İYS kaydı, başlık, onay kutuları ayrı mı
- **Satış kanalları**: Site, pazaryeri, uygulama, WhatsApp'tan sipariş; telefon numarası kimde
- **Ödeme ve fatura**: Ödeme bağlantısı hangi altyapıdan, abonelik var mı
- **Müşteri dili**: Mesajın ilk kelimelerini müşterinin kendi ifadesiyle kurmak için
- **Hedefler**: Satış mı, aktivasyon mu, elde tutma mı

Bağlamda yoksa şunları anla:

### 1. İşletme türü
- E-ticaret (kendi sitesi, pazaryeri veya ikisi), SaaS, mobil uygulama, yerel hizmet
- Sipariş hacmi veya liste büyüklüğü (SMS ekonomisi ölçeğe bağlıdır)
- Yalnız Türkiye mi, yurt dışına da mı gönderiyor (kurallar ülkeye göre değişir)

### 2. Mevcut durum
- SMS programı var mı: sağlayıcı, liste büyüklüğü, onaylı alıcı sayısı, ret oranı, gönderim başına gelir
- E-posta programı (SMS onun üstüne bir katman olarak en iyi çalışır, yerine geçmez)
- Başlık (gönderici adı) var mı, onaylı mı?
- WhatsApp: Business uygulaması mı, Business Platform (API) mı, hiç yok mu?

### 3. Yasal hazırlık
- İşletme İYS'ye kayıtlı mı, sağlayıcı İYS'ye bağlı mı?
- Onay nasıl toplanıyor (ödeme sayfası, form, mağaza), kutular boş mu başlıyor, kanal başına ayrı mı?
- WhatsApp tanıtımı için ayrı izin var mı?

### 4. Hedef
- Satış (kampanya, sepet kurtarma, sipariş sonrası)
- Aktivasyon (hoş geldin, kurulum, kilometre taşı hatırlatması)
- Bilgilendirme (sipariş, kargo, doğrulama kodu, randevu, ödeme)

---

## SMS, WhatsApp ve e-posta: hangi mesaj hangi kanaldan?

SMS "bir e-posta daha" değildir. Kanalın üstün olduğu yerde kullan:

| Kullanım | Kanal | Neden |
|---|---|---|
| Terk edilen sepet | **SMS veya WhatsApp önce, e-posta destek** | Sıcakken hatırlatma; ikisi de ticari ileti, onay ister |
| Sipariş, kargo, teslimat | **SMS veya WhatsApp hizmet şablonu** | Müşteri telefonunda, hemen görmek ister |
| Kısa süreli kampanya, sınırlı stok | **SMS** (onaylı liste) | Hemen okunur |
| Doğrulama kodu (OTP) | **SMS** (veya WhatsApp doğrulama şablonu) | Saniyeler içinde ulaşmalı |
| Randevu hatırlatma | **SMS veya WhatsApp** | Kısa, tarihli, yanıt alınabilir |
| Hoş geldin dizisi | **E-posta ana, SMS katman** | Uzun içerik e-postada |
| Eğitici içerik, bülten | **E-posta** | SMS için fazla uzun ve pahalı |
| Geri kazanım | **İkisi birden** | SMS dürtüyü, e-posta teklifin ayrıntısını taşır |
| İki yönlü satış veya destek | **WhatsApp** | Sohbet, düğmeler, katalog |
| Sipariş sonrası çapraz satış | **SMS veya WhatsApp** (onaylı) | Satın alma anının sıcaklığı |

**Genel kural:** SMS, kişinin verdiği onay sayesinde araya girme hakkı kazanır. Yalnız gerçekten hemen bilinmesi gereken mesajlar için kullan. 24 saat bekleyebilecekse e-postayla gönder.

E-posta akışlarının tasarımı, SMS ile ortak takvim ve aynı akışın e-posta ayağı için `pazarlama:eposta-akislari`. Mobil uygulamada uygulama bildirimi (push) çoğu zaman SMS'ten ucuz ve yeterlidir; uygulama içi akış için `pazarlama:ilk-kullanim`.

---

## Önce ileti türünü belirle: bilgilendirme mi, ticari mi?

Türkiye'de her akışta ilk karar budur, çünkü kime gönderebileceğini belirler.

**Mevzuat özeti (kısa):** Mal veya hizmet tanıtan, satın almaya özendiren ya da markanın tanınırlığını artırmayı amaçlayan SMS ticari elektronik iletidir; alıcının önceden verdiği ve İYS'ye (İleti Yönetim Sistemi) kaydedilmiş onayla gönderilir. Onaylar kanal bazında tutulur: E-posta onayı SMS'e yetmez. Sipariş, teslimat, üyelik, abonelik, tahsilat ve bilgi güncellemesiyle ilgili bildirimler bilgilendirme iletisidir ve onay gerektirmez; **ama içlerine indirim, kampanya veya başka bir ürünün tanıtımı girerse ticari iletiye dönüşürler.** Ticari SMS'te gönderenin kimliği (tacirde MERSİS numarası), bir iletişim bilgisi ve kolay, ücretsiz bir ret yolu bulunur; iletinin tanıtım olduğu içerikten anlaşılmıyorsa bu mesajın başında belirtilir. Ret talebi mevzuattaki süre içinde uygulanır ve İYS'ye bildirilir. Alıcı tacir veya esnafsa önceden onay şartı yoktur, ama gönderimden önce İYS'de ret kaydı kontrol edilir. Onayı olmayan birine "katılmak için EVET yaz" diye ticari SMS göndererek onay istenemez. Ayrıntı ve kaynak: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`. Hukuki tavsiye değildir.

**WhatsApp:** Mevzuat ticari iletinin gönderildiği araçları açık uçlu sayar; telefon numarasına WhatsApp'tan gönderilen tanıtımın önceden onay kuralı dışında kaldığını söyleyen resmî bir metin yok, yani onay gerektiği varsayılmalı. İYS ise onayları yalnız sesli arama, SMS ve e-posta için tutar; WhatsApp onayının İYS'de hangi kanala yazılacağı hâlâ netleşmedi. Güvenli yol: WhatsApp tanıtımı için ayrı ve açık izin almak (izin metninde işletmenin adı ve "WhatsApp" geçsin), bunu ispatlanabilir saklamak, her pazarlama şablonunda ret yolu sunmak. Meta'nın kendi izin kuralları da ayrıca uygulanır. Ayrıntı: [references/whatsapp.md](references/whatsapp.md) ve `pazarlama:pazarlama-mevzuati` (bkz. `references/iys-ticari-ileti.md` bölüm 3; açık kalan kısım `references/teyit-gerekenler.md`). Hukuki tavsiye değildir.

**KVKK:** Telefon numarası kişisel veridir. Formda aydınlatma metni bağlantısı bulunsun; ticari ileti onayı ile KVKK açık rızası ayrı kutularda, ayrı metinlerle dursun ve hiçbiri hizmetin ön şartı yapılmasın. Numara listesini sunucusu yurt dışında olan bir SMS, WhatsApp veya CRM aracında tutmak kural olarak yurt dışına veri aktarımı sayılır; aktarım şartları (ör. standart sözleşme ve bildirimi) uygulanır. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`. Hukuki tavsiye değildir.

| Mesaj | Genellikle |
|---|---|
| Doğrulama kodu, şifre sıfırlama, güvenlik uyarısı | Bilgilendirme |
| Sipariş onayı, kargo, teslimat, randevu hatırlatma | Bilgilendirme (kampanya eklenmedikçe) |
| Ödeme ve yenileme hatırlatması | Bilgilendirme (yükseltme teklifi eklenmedikçe) |
| Terk edilen sepet, göz atıp çıkma | Ticari |
| Hoş geldin kodu, kampanya, yeni ürün, bayram kutlaması | Ticari |
| Geri kazanım, yeniden sipariş, çapraz satış | Ticari |
| Satın alma sonrası tek seferlik memnuniyet anketi | Bilgilendirme (ürün özendirilmedikçe) |
| Yorum isteği, tekrarlayan NPS anketi | Belirsiz; ödül varsa ticari |

Doğrulama kodu (OTP) bilgilendirme iletisidir; alıcı ret etse bile gider, içine tanıtım konamaz. İYS'nin aktardığı Bakanlık görüşüne göre satın almadan sonra makul sürede, hiçbir ürün özendirilmeden bir defaya mahsus gönderilen memnuniyet anketi onaysız gidebilir. SMS'te anahtar kelime ve kısa numarayla ret öngörülen bir yöntemdir. Bunlar İYS açıklamalarına dayanır, bağlayıcı mevzuat değildir (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` bölüm 5 ve 8). Belirsiz kaldığında mesajı ticari say ve yalnız onaylı alıcıya gönder; hâlâ açık olan sınır durumlar (yorum isteği ve tekrarlayan anketler, İYS ret numarasının kendi iletişim bilgin yerine geçip geçmediği, onay karşılığı indirim) teyit bekliyor: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md` ("Mesaj türü sınır durumları"). Örnek onay metinleri, ret yönetimi ve kayıt tutma: [references/onay-ve-ret.md](references/onay-ve-ret.md).

---

## Türkiye'de SMS'in teknik temeli

### Başlık (gönderici adı)

Türkiye'de markalı SMS, alıcının telefonunda numara yerine görünen **başlık** (originator, gönderici adı) ile gider. Başlık sağlayıcı üzerinden başvurularak tanımlanır. Bir sağlayıcının rehberine göre başlık operatörlerin ve Bilgi Teknolojileri ve İletişim Kurumu'nun (BTK) onayından geçer, en fazla 11 karakterdir, Türkçe karakter içermez, ticaret unvanıyla veya tescilli markayla uyumlu olmalıdır; "INFO", "KAMPANYA" gibi genel kelimeler genellikle reddedilir (https://www.iletimerkezi.com/en/docs/guides/sms-basligi-nasil-alinir, İngilizce; sağlayıcı belgesidir). İstenen belgeleri, süreyi ve kuralların güncel hâlini kendi sağlayıcından kontrol et.

Pratik sonuçlar:
- Başlığı kampanyadan haftalar önce al; onay gelmeden kampanya takvimi kurma.
- Başlık markanı gösterir ama ticari SMS'teki gönderen kimliği ve ret yolu yükümlülüğünün yerine geçmez.
- Başlık genellikle tek yönlüdür; müşterinin yanıt yazmasını istiyorsan sağlayıcıya çift yönlü SMS seçeneğini sor.

### Türkçe karakter ve parça (segment)

Bu, Türkiye'de SMS maliyetini en çok etkileyen teknik konudur.

- Standart SMS, GSM 7 bit varsayılan alfabesiyle tek parçada 160 karaktere kadar taşır. Bu alfabede Ç, Ö, ö, Ü, ü vardır; **ç, ğ, ı, İ, ş, Ğ, Ş yoktur.**
- Bu harfleri içeren mesaj iki yoldan biriyle gönderilir: 3GPP'nin **Türkçe ulusal dil tablolarıyla** (mesaj 7 bit kalır; tek parçada en fazla 155 karakter, tablodan gelen her harf iki karakter yer tutar) veya **UCS-2** ile (her karakter 16 bit; tek parçada en fazla 70 karakter).
- Şapkalı harfler (â, î, û) ve emoji Türkçe tablolarda da yoktur; tek bir emoji veya "hâlâ" bütün mesajı UCS-2'ye çevirebilir.
- Uzun mesaj birden çok parçaya bölünür ve parça başına ücretlendirilir; her parçanın kapasitesi biraz azalır.

Kaynak: 3GPP TS 23.038 (ETSI TS 123 038), varsayılan alfabe ve Türkçe ulusal dil tabloları: https://www.etsi.org/deliver/etsi_ts/123000_123099/123038/17.00.00_60/ts_123038v170000p.pdf (İngilizce).

Sağlayıcılar bu yöntemlerden hangisini kullandıklarına ve mesaja kendi eklerini koyup koymadıklarına göre farklı sınırlar uygular. Örneğin bir sağlayıcı kendi tablosunda Türkçe karakterli ilk parça için 150, UCS-2 için 65 karakter veriyor (https://www.iletimerkezi.com/en/docs/guides/toplu-sms-nedir, İngilizce). **Gerçek sınırı ve ücreti kendi sağlayıcından kontrol et.**

Uygulamada:
- Ticari SMS'in MERSİS'li alt bilgisi ve ret satırı tek başına 60 karakteri aşabilir; gövde metnine çoğu zaman 85-90 karakter kalır.
- Türkçe tabloyla tek parçaya sığan bir kampanya SMS'i UCS-2 ile çoğu zaman üç parçaya çıkar. Sağlayıcının Türkçe karakter yöntemini sormak, liste büyüklüğüyle çarpıldığında ciddi bir maliyet kararıdır.
- Türkçe harfsiz yazım ("Siparisin kargoda") ucuz olabilir ama okunuşu bozar. Karar vermeden iki yazımı küçük bir grupta karşılaştır ([references/akis-sablonlari.md](references/akis-sablonlari.md) → "Türkçe harfli ve harfsiz yazım karşılaştırması").

### Sağlayıcı

Türkiye'deki numaralara ticari SMS, İYS'ye bağlı bir toplu SMS sağlayıcısı üzerinden gider: İleti Merkezi, Mutlucell, Netgsm, Verimor gibi (`tools/TURKIYE.md` → "SMS ve WhatsApp"). Sağlayıcı gönderim öncesi İYS'de onayı kontrol eder ve onaysız alıcıya göndermez. Seçim ölçütleri: [references/saglayicilar.md](references/saglayicilar.md).

---

## Temel ilkeler

### 1. Her gönderimin gerçek bir maliyeti var
SMS parça başına ücretlidir; Türkçe karakter ve uzun alt bilgi parça sayısını artırır. Bu, ilgiyi zorunlu kılar: herkese toplu gönderim yapamazsın, sıkı segmentle.

### 2. Onay en değerli varlığın
Az ama gerçekten onay vermiş, ilgili bir liste, satın alınmış veya karışık kaynaklı büyük bir listeden iyidir. Satın alınmış listeye ticari SMS göndermek zaten mümkün değildir: Onay sana verilmiş olmalı ve İYS'de görünmeli.

### 3. Her mesaj kendini haklı çıkarmalı
Alıcı sana telefon numarasını verdi. Her gönderim şu testi geçsin: "Bu mesajı aldığına sevinir mi?" Sevinmeyecekse gönderme.

### 4. Kısa ve net
Parça sınırına göre planla (yukarıdaki bölüm). Ticari SMS'te gövde için kalan yer sınırlıdır; tek bir fikre odaklan.

### 5. Tek CTA, tek bağlantı
Tek bir eylem, tek bir kısa bağlantı. Mümkünse kendi alan adınla kısa bağlantı kullan; tanınmayan kısaltıcılar oltalama (phishing) şüphesi uyandırır. Her bağlantıya UTM ekle.

### 6. Her mesajda marka adı
Başlık markanı gösterse de mesajın başına "[Marka]:" yaz. Mesaj ekran görüntüsüyle paylaşıldığında veya başlık okunmadığında kimden geldiği belli olsun. Dolandırıcılık SMS'lerinin yaygın olduğu bir ortamda tanınır bir marka adı ve tanıdık bir alan adı güven verir.

---

## SMS akış türleri

### Hoş geldin / onay teyidi (hemen) · Ticari
1. mesaj: Onayın alındığını, ret yolunu göstererek bildir; söz verilen kodu veya avantajı teslim et.
İsteğe bağlı 2. mesaj (24 saat sonra): Kod hatırlatması ve çok satanlar.

### Terk edilen sepet · Ticari
- 1. mesaj (30-60 dakika sonra): "Sepetin seni bekliyor" + bağlantı
- 2. mesaj (4 saat sonra): Hafif aciliyet; yalnız gerçekse ("stok sınırlı" ancak stok gerçekten sınırlıysa)
- 3. mesaj (24 saat sonra, isteğe bağlı): İndirim, kâr marjı izin veriyorsa

**Not:** İlk mesajda indirim, müşteriye sepeti bırakmayı öğretir. İndirimi 2. veya 3. mesaja sakla.

### Göz atıp çıkma · Ticari
- 1. mesaj (1 saat sonra): Ürün + "aklında kaldıysa" + bağlantı. Yalnız tanınan, onaylı ve güçlü ilgi gösteren kullanıcıya.

### Sipariş sonrası
- Sipariş onayı, kargo, teslim günü (hemen ve olay anında) · Bilgilendirme; içine kampanya koyma
- Teslimden 2-3 gün sonra: "Nasıl gidiyor?" + yorum isteği · Belirsiz; onaylı listeye
- Teslimden 14 gün sonra: Tamamlayıcı ürün · Ticari

Pazaryerinden (Trendyol, Hepsiburada, n11 gibi) gelen siparişlerde müşteri telefonu çoğu zaman satıcıya açık verilmez ve pazaryeri dışından ulaşmak satıcı sözleşmesiyle sınırlanabilir; bu müşterilere SMS göndermeden önce pazaryerinin güncel satıcı kurallarına bak.

### Geri kazanım · Ticari
- 1. mesaj (son siparişten 60-90 gün sonra): Seçilmiş ürünler
- 2. mesaj (14 gün sonra): İndirim
- 3. mesaj (14 gün sonra, son): Son gün + ret yolunu hatırlatma

Abonelik iptali, başarısız ödeme ve geri kazanım teklifleri için `pazarlama:abone-kaybi`.

### Kampanya ve sezon gönderimleri · Ticari
- Kısa süreli indirim, yeni ürün, sınırlı stok
- Türkiye takvimi: Ramazan ve Kurban Bayramı (bayram öncesi son kargo günü), Efsane Cuma / Black Friday, 11.11, yılbaşı, Anneler / Babalar / Sevgililer Günü, okul açılışı
- Kampanya başına en fazla 1-2 SMS
- E-postayla aynı takvimde planla; aynı gün aynı kişiye hem e-posta hem SMS gönderme

İndirim duyururken indirimden önceki fiyat kuralına uy, kampanyanın başlangıç ve bitiş tarihini belirt; "son 2 saat" gibi aciliyet gerçek değilse kullanma. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`. Çekiliş duyuruyorsan `references/cekilis-ve-kampanya.md`. Hukuki tavsiye değildir. Teklifin kendisini kurgulamak için `pazarlama:teklif-tasarimi`.

### Bilgilendirme mesajları · Bilgilendirme
- Sipariş, kargo, teslimat, randevu, ödeme hatırlatma, doğrulama kodu, hesap uyarısı
- Onay gerektirmez, ama İYS'nin dışında kalmaları ancak içeriklerinin saf bilgilendirme olmasıyla mümkündür
- Doğrulama kodu ekranı, otomatik doldurma ve SMS pompalamaya karşı sınırlar için `pazarlama:kayit-akisi`

### Üç kitleden örnekler
- **E-ticaret:** Kahve satan bir ikas mağazası kargo SMS'ini herkese, "çekirdeğin bitmek üzere mi?" yeniden sipariş hatırlatmasını yalnız İYS'de SMS onayı olanlara gönderir. Sepet hatırlatması da ticaridir.
- **SaaS / abonelik:** Ön muhasebe aracı "deneme süren 2 gün sonra bitiyor" SMS'ini bilgilendirme olarak gönderir; "yıllık pakete geç, 2 ay bizden" eklerse mesaj ticarileşir.
- **Mobil uygulama:** Dil öğrenme uygulaması önce uygulama bildirimi gönderir; bildirimi kapatmış ve SMS onayı vermiş kullanıcıya seri hatırlatması SMS'le gider.
- **Yerel hizmet:** Kuaför randevu hatırlatmasını SMS'le, yeni sezon kampanyasını yalnız onaylı müşterilere gönderir; randevu değişikliklerini WhatsApp'tan konuşur.

**Karakter sayılı Türkçe metinler için**: [references/akis-sablonlari.md](references/akis-sablonlari.md).

---

## WhatsApp

Türkiye'de birçok işletme siparişi, randevuyu ve desteği WhatsApp'tan yürütür. Pazarlama için kullanırken kurallar SMS'ten farklıdır:

- **24 saatlik pencere:** Müşteri sana yazdıktan sonraki 24 saat içinde serbest mesaj gönderebilirsin; pencere dışında yalnız Meta'nın onayladığı şablon gider.
- **Şablon kategorileri:** Pazarlama, hizmet (utility) ve kimlik doğrulama. Sepet hatırlatması ve tanıtım içeren her şey pazarlamadır; hizmet şablonuna kampanya eklersen pazarlamaya döner.
- **Mesaj başına ücret:** Ücret kategoriye ve alıcının ülkesine göre değişir; Türkiye ayrı bir pazardır. Pencere içindeki hizmet şablonları ve aylık ücretsiz hakkı aşan servis yanıtları da artık ücretli.
- **Kalite ve limitler:** Engellemeler ve şikâyetler numaranın kalitesini düşürür; düşük kalite gönderimin sınırlanmasına yol açar. Pencere dışında ulaşabileceğin kişi sayısı kademelidir ve işletme doğrulamasıyla artar.
- **İzin:** Meta izin ister; Türk mevzuatında da WhatsApp tanıtımının önceden onay gerektirdiği varsayılmalı ve İYS'de hangi kanala yazılacağı netleşmediği için ayrı ve açık izin al (yukarıda).
- **Satış kanalı:** Katalog, sanal POS ödeme bağlantısı, hizmet şablonuyla sipariş onayı; WhatsApp'tan yapılan satış da mesafeli satıştır (`pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`; hukuki tavsiye değildir).
- **WhatsApp'a tıklatan reklamlar:** Instagram ve Facebook reklamından gelen sohbette ücretsiz bir giriş penceresi açılır; pazarlama iznini bu sohbet içinde ayrıca iste.

Meta bu kuralları sık değiştirir; **Meta'nın güncel belgesini kontrol et.** Pencere, şablon, izin, limitler, fiyat, reklamlar, satış kanalı ve akış örnekleri için: [references/whatsapp.md](references/whatsapp.md).

---

## SMS metin ilkeleri

### Yapı
1. **Marka adı** ("[Marka]:"): her mesajda
2. **Niteliği**: tanıtım olduğu içerikten anlaşılmıyorsa "Kampanya:" gibi bir ibare, mesajın başında
3. **Kanca**: ilk beş kelime okunup okunmayacağını belirler
4. **Değer**: onun için ne var, somut olarak
5. **CTA + kısa bağlantı**: tek eylem, tek adres
6. **Alt bilgi**: ticari SMS'te gönderen kimliği (MERSİS), iletişim bilgisi, ret yolu

### Uzunluk
- Türkçe harfsiz: tek parça 160 karaktere kadar
- Türkçe harfli: sağlayıcının yöntemine göre tek parça yaklaşık 150-155 (Türkçe tablo) veya 70 karakter (UCS-2)
- Emoji ve şapkalı harf UCS-2'ye çevirir
- MMS (görselli mesaj): Türkiye'de pazarlamada yaygın değil; görsel gerekiyorsa WhatsApp şablonu veya bağlantıdaki sayfa daha pratik. Sağlayıcın MMS sunuyorsa maliyetini ayrıca sor

### Ton
- Sohbet eder gibi; resmî yazışma gibi değil. "Değerli müşterimiz", "Sayın kullanıcımız" gibi kalıplar sesi bürokratikleştirir.
- Hitap bağlam dosyasındaki **Hitap** alanından: "sen" ise baştan sona sen, "siz" ise siz. Aynı mesajda "Siparişin" ve "tıklayınız" olmasın.
- Etken çatı: "Siparişiniz kargoya verilmiştir" yerine "Siparişini kargoya verdik".
- Büyük harfle yazılmış kelime bağırır gibi okunur; yalnız kodlarda kullan ("HOSGELDIN10").
- Art arda ünlem, "MUHTEŞEM FIRSAT", "kaçırma!!!" spam ve dolandırıcılık mesajı gibi görünür.
- Sahte samimiyet ("Canım müşterim") ters teper.

Yapay zekâ kokan kalıpların tam listesi için `pazarlama:metin-yazarligi`.

### Kişiselleştirme
- Varsa ad değişkeni; değişkene ek getirme (`{ad}'ın siparişi` yerine "Siparişin hazır, {ad}"). Türkçede ünlü uyumu her adda tutmaz.
- Son göz atılan ürün veya kategori
- Şehre göre teklif veya kargo bilgisi (uygunsa)
- Ad değişkeni boş gelirse cümle bozulmasın: "Merhaba {ad}," yerine adsız da çalışan bir kurgu seç.

---

## Gönderim zamanı

- İYS mevzuatında ticari ileti için gün veya saat kısıtı yok; ama tüketiciye yönelik bir uygulamanın "saldırgan" sayılıp sayılmadığı değerlendirilirken zamanı ve ısrarı dikkate alınır, gece gelen kampanya SMS'i de şikâyet ve ret getirir. İyi uygulama olarak 09.00-21.00 arasında kal (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` bölüm 12; hukuki tavsiye değildir).
- Ramazan'da iftar ve sahur saatlerinde alışkanlıklar değişir; o ay için ayrı test et.
- Bayram tatilinde kargo ve destek saatlerini önceden bildir.
- Büyük listeye gönderimi saatlere yay; aynı dakikada yüz binlerce SMS hem sağlayıcıda kuyruk hem sitede trafik sıçraması yaratır.
- Yurt dışındaki alıcılara onların yerel saatine göre gönder.

---

## Ölçüm

### Temel metrikler

| Metrik | Ne söyler |
|---|---|
| **Onay oranı** | Listenin büyüme sağlığı (ör. ödeme sayfasında SMS kutusunu işaretleyenlerin oranı) |
| **Teslim oranı** | Numara kalitesi, sağlayıcı ve başlık sorunları |
| **Tıklama oranı (CTR)** | Mesajın ilgisi |
| **Gönderim başına dönüşüm** | Satışa etkisi |
| **Gönderim başına gelir** | Kanalın ekonomisi (parça başına maliyetle karşılaştır) |
| **Gönderim başına ret oranı** | Kitlenin yorulması |
| **Parça başına maliyet ve ortalama parça sayısı** | Metin uzunluğu ve Türkçe karakter disiplini |
| **Liste büyüme hızı** | Kitlenin ivmesi |

Orijinal paket ABD e-ticaret markaları için şu kıyasları verir: e-posta abonelerinin %5-25'i SMS'e onay verir; SMS'te tıklama oranı %8-15 (e-postada yaklaşık %3); kampanya SMS'inde gönderim başına dönüşüm %1-5; gönderim başına ret %2'nin, kampanyalarda %0,5'in altında. Bu rakamlar Türkiye için doğrulanmadı; ilk 2-3 ayın kendi verisiyle kendi kıyasını kur.

### Analitikte izlenecekler
- Her bağlantıda UTM: `utm_source=sms&utm_medium=sms&utm_campaign=[kampanya-adi]` (WhatsApp için `utm_source=whatsapp`)
- Dönüşüm atfı: SMS'ten gelen oturumlar, son tıklama geliri, destekli dönüşümler
- Yaşam boyu değer (LTV) farkı: SMS onaylı müşteriler ile yalnız e-posta onaylılar (onay verenler zaten daha bağlı olabilir; farkın tamamını kanala yazma)

Kurulum için `pazarlama:analitik`; hangi kanala ne kadar kredi verileceği için `pazarlama:atif-modeli`.

### Neyi A/B test et
- Gönderim saati (öğleden sonra / akşam)
- Türkçe harfli ve harfsiz yazım
- İndirim tutarı ve zamanı (hemen / gecikmeli)
- Ad değişkeni (var / yok)
- CTA ("Siparişi tamamla" / "Sepete dön" / "Son gün")
- SMS / WhatsApp şablonu (onaylı ortak kitlede)

Test tasarımı için `pazarlama:ab-testi`.

---

## Çıktı biçimi

Kullanıcı bir SMS / WhatsApp planı istediğinde şunu ver:

1. **Mevzuat kontrolü:** İYS kaydı ve sağlayıcı bağlantısı, başlık, onay kutuları, ticari SMS alt bilgisi, WhatsApp izni. Engelleri önce işaretle.
2. **Strateji:** Önce hangi akışlar kurulmalı, işletme modeline göre getirisine göre sıralı.
3. **Akış tasarımları:** Her öncelikli akış için tetikleyici, bekleme süresi, ileti türü (bilgilendirme / ticari), karakter ve parça sayılı metin, CTA, segment, çıkış koşulu.
4. **Kanal ve sağlayıcı önerisi:** SMS mi, WhatsApp mı, ikisi mi; sağlayıcı türü.
5. **Ölçüm planı:** Metrikler, kendi kıyasını kurma planı, test sırası.
6. **Alt bilgi ve ret:** Ticari SMS alt bilgisi, ret anahtar kelimeleri, ret teyit mesajı.

Önerileri somut tut. "Doğru zamanda SMS gönder" deme; "sepet terkinden 30 dakika sonra, satın almadıysa 4 saat sonra, 24 saat sonra indirimle" de.

---

## Bu işe özel sorular

1. Yalnız Türkiye'ye mi gönderiyorsun, yurt dışına da mı?
2. İYS kaydın var mı, SMS sağlayıcın İYS'ye bağlı mı?
3. Onaylı başlığın var mı?
4. Hangi sağlayıcıyı kullanıyorsun veya düşünüyorsun? Türkçe karakterli mesajı nasıl ücretlendiriyor?
5. E-posta listen ne büyüklükte, kaç kişinin SMS onayı var?
6. Hangi akışlar şu an çalışıyor?
7. E-ticaret, mobil uygulama, SaaS, yerel hizmet?
8. Ana hedef: satış, aktivasyon, elde tutma, bilgilendirme?
9. WhatsApp'ı nasıl kullanıyorsun: uygulama mı, Business Platform mu?
10. Marka sesi sen mi, siz mi?

---

## Sık yapılan hatalar

1. **İYS kontrolü olmadan ticari SMS** — onaysız alıcıya gönderim idari para cezası riskidir; sağlayıcı da onaysızları düşürür ve kampanya beklediğinden küçük çıkar.
2. **Bilgilendirme mesajına kampanya eklemek** — "Siparişin kargoda + %10 indirim" ticari iletidir.
3. **SMS'i e-posta gibi kullanmak** — her gün kampanya; ret oranı fırlar, liste ölür.
4. **İlk sepet mesajında indirim** — müşteriye sepeti bırakmayı öğretir.
5. **Alt bilgiyi unutmak** — MERSİS, iletişim bilgisi ve ret yolu olmayan ticari SMS.
6. **Ret yolu çalışmıyor** — RET yazan kişiye kampanya gitmeye devam ediyor; retler İYS'ye bildirilmiyor.
7. **Türkçe karakteri hesaba katmamak** — 140 karakterlik metin UCS-2 ile 3 parçaya çıkar, bütçe üçe katlanır.
8. **Emoji ve şapkalı harf** — tek bir emoji bütün mesajı UCS-2'ye çevirir.
9. **Başlığı son gün almak** — onay gelmeden kampanya takvimi kurmak.
10. **WhatsApp'ta izinsiz pazarlama** — engellemeler kaliteyi düşürür, gönderim sınırlanır; mevzuat da onaysız tanıtımı serbest bırakmıyor.
11. **Gece gönderim** — şikâyet ve ret getirir.
12. **Dönüşümü ölçmemek** — atıf yoksa kanalın getirisini savunamazsın.
13. **Toplu gönderimi zamana yaymamak** — sağlayıcı kuyruğu ve site trafiği sıçrar.

---

## Araçlar

Uygulama için orijinal paketin araç listesi: [tools registry](https://github.com/coreyhaines31/marketingskills/blob/main/tools/REGISTRY.md) (İngilizce). Orijinalin andığı SMS araçları ABD odaklıdır; Türkiye'deki numaralara ticari SMS için kullanmadan önce başlık ve İYS desteğini sor ([references/saglayicilar.md](references/saglayicilar.md)).

| Araç | Uygun olduğu durum | MCP | Rehber |
|------|----------|:---:|-------|
| **Klaviyo** | E-ticaret e-postası + SMS | ✓ | [klaviyo.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/klaviyo.md) (İngilizce) |
| **Postscript** | Shopify'a özel SMS | - | [postscript.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/postscript.md) (İngilizce) |
| **Attentive** | Orta ve büyük ölçekli, tam hizmet SMS | ✓ | [attentive.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/attentive.md) (İngilizce) |
| **Twilio** | Geliştirici API'si, işlem mesajları, WhatsApp | ✓ | [twilio.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/twilio.md) (İngilizce) |
| **Plivo** | Twilio'ya alternatif API | - | [plivo.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/plivo.md) (İngilizce) |
| **AudienceTap** | Ürün paketindeki QR ile izin toplama | - | [audiencetap.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/audiencetap.md) (İngilizce) |
| **Brevo** | AB odaklı e-posta + SMS + WhatsApp | ✓ | [brevo.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/brevo.md) (İngilizce) |
| **Customer.io** | Davranışa dayalı SMS otomasyonu | ✓ | [customer-io.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/customer-io.md) (İngilizce) |

Türkiye'deki SMS sağlayıcıları ve WhatsApp Business: `tools/TURKIYE.md` → "SMS ve WhatsApp"; çok kanallı otomasyon (Insider One, Related Digital): "E-posta ve pazarlama otomasyonu"; İYS: "İYS ve resmî kayıt sistemleri". Hangi aracı seçersen seç, İYS onay ve ret eşitlemesini ve verinin nerede işlendiğini kontrol et (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`; hukuki tavsiye değildir).

---

## İlgili skill'ler

- **`pazarlama:pazarlama-mevzuati`**: İYS, ticari ileti onayı ve ret, KVKK, indirim, çekiliş ve mesafeli satış kuralları
- **`pazarlama:eposta-akislari`**: Kardeş kanal; neredeyse her zaman birlikte çalışır. Uzun içerik e-postada, acil dürtü SMS'te
- **`pazarlama:kayit-akisi`**: Telefonla kayıt, doğrulama kodu (OTP) ekranı, kayıt formundaki onay kutuları
- **`pazarlama:ilk-kullanim`**: Kayıt sonrası kilometre taşı hatırlatmaları, uygulama bildirimi, WhatsApp destek bağlantısı
- **`pazarlama:abone-kaybi`**: SMS + e-posta geri kazanım, başarısız ödeme hatırlatması
- **`pazarlama:urun-pazarlama`**: İşletme bağlamı, hitap ve marka sesi
- **`pazarlama:donusum-optimizasyonu`**: SMS bağlantısının açtığı sayfanın dönüşümü
- **`pazarlama:teklif-tasarimi`**: Hoş geldin kodu, sepet indirimi, geri kazanım teklifi
- **`pazarlama:acilir-pencereler`**: Sitede telefon numarası ve onay toplayan pencereler
- **`pazarlama:metin-yazarligi`**: Ölçekli SMS metni ve SMS'in bağlandığı sayfalar
- **`pazarlama:lead-miknatisi`**: Onay karşılığı teşvik ("listeye katıl, indirim kazan")
- **`pazarlama:reklam-yonetimi`**: WhatsApp'a tıklatan reklamlar
- **`pazarlama:analitik`**: UTM ve dönüşüm ölçümü
- **`pazarlama:ab-testi`**: SMS'e özgü test tasarımı

## Uyarlama notları

Evrensel bölümler (kanal seçimi, temel ilkeler, akış türleri, metin yapısı, ton, kişiselleştirme, ölçüm, çıktı biçimi, sorular, sık hatalar) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` ve **Öğrenilenler** oldu; ABD telefon pazarlaması yasası, ABD operatör kayıt sistemi (10 haneli numara kaydı), eyalet bazlı gönderim saatleri, AB ve Kanada uyum bölümleri çıkarılıp yerine İYS ve 6563 çerçevesi, bilgilendirme / ticari ileti ayrımı, MERSİS'li alt bilgi ve ret yönetimi `pazarlama:pazarlama-mevzuati` bağlantısıyla kondu (yurt dışı kuralları "Yurt dışına gönderim yapıyorsan" başlığıyla kısaca korundu); ABD numara türleri tablosu (kısa kod, ücretsiz numara) başlık (gönderici adı) bölümüyle, emoji ve UCS-2 notu 3GPP kaynaklı Türkçe karakter ve parça bölümüyle değiştirildi; dolar fiyatları ve ABD kıyasları çıkarıldı, kıyaslar "Türkiye için doğrulanmadı" notuyla korundu; WhatsApp referansı Meta'nın resmî belgeleriyle yeniden doğrulandı, İYS karşısındaki belirsiz durum, KVKK notu, satış kanalı olarak WhatsApp ve Türkçe akış örnekleri eklendi; platform referansı Türkiye sağlayıcı türleri ve seçim ölçütleriyle yeniden yazıldı; Black Friday / Cyber Monday örnekleri Türkiye takvimiyle değiştirildi; araç tablosu "(İngilizce)" işaretiyle korundu, Türkiye servisleri `tools/TURKIYE.md`'ye bağlandı; referans dosyaları Türkçe adlarla uyarlandı (`compliance` → `onay-ve-ret`, `platforms` → `saglayicilar`, `sequence-templates` → `akis-sablonlari`); `evals/` taşınmadı.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — sms v1.1.4 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
