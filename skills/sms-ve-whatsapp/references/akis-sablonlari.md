# SMS Akış Şablonları

Başlıca SMS akışları için zamanlama, segment ve metin şablonları. Metinler "sen" hitabıyla yazıldı; marka "siz" diyorsa bütün akışı siz'e çevir. WhatsApp şablonları için [whatsapp.md](whatsapp.md).

## Önce okuma notları

**Yer tutucular.** `[Marka]` gönderici adı (başlık) dışında metnin içinde de geçen marka adı, `{ad}` alıcının adı, `[link]` kısa bağlantı, `[ürün]` ürün adı, `[alt bilgi]` ticari SMS alt bilgisidir. Karakter sayıları şu varsayımla hesaplandı: `[Marka]` 8, `{ad}` 6, `[link]` 20, `[ürün]` 12 karakter; `[alt bilgi]` aşağıdaki örnek metnin kendisi.

**Ticari SMS alt bilgisi.** Ticari iletide gönderenin kimliği (tacirde MERSİS numarası), bir iletişim bilgisi ve kolay, ücretsiz bir ret yolu bulunur; iletinin tanıtım olduğu içerikten anlaşılmıyorsa bu mesajın başında belirtilir. Örnek alt bilgi:

```text
MERSIS:0000000000000000 Ret için RET yaz, XXXX numarasına gönder
```

Bu satır tek başına 64 karakter tutar, yani 160 karakterlik bir parçanın yarıya yakınını yer. Ret numarasını ve ret anahtar kelimesini sağlayıcın verir; metni sağlayıcının önerdiği biçime uydur. Kurallar: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`. Hukuki tavsiye değildir.

**İleti türü etiketi.** Her mesajın yanında yazıyor: **Bilgilendirme** onay gerektirmez; **Ticari** yalnız İYS'de SMS onayı olan alıcıya gider. Bilgilendirme mesajına indirim kodu veya başka bir ürünün tanıtımını eklersen mesaj ticarileşir.

**Karakter ve parça.** Her şablonun altındaki satırda karakter sayısı ve parça tahmini var. Türkçe harflerden ç, ğ, ı, İ, ş, Ş, Ğ GSM 7 bit varsayılan alfabesinde yok (Ç, Ö, ö, Ü, ü var); bu harfleri içeren mesaj ya Türkçe ulusal dil tablosuyla ya da UCS-2 ile gönderilir. Tahminler şu üst sınırlarla yapıldı: Türkçe harfsiz 160, Türkçe tabloyla 155 (tablodan gelen her harf iki karakter sayılır), UCS-2 ile 70 karakter; birden çok parçada her parçanın kapasitesi biraz düşer. Sağlayıcın kendi eklerini ve farklı sayım kurallarını uygulayabilir; gerçek parça sayısını sağlayıcının panelinden doğrula. Ayrıntı: SKILL.md → "Türkçe karakter ve parça (segment)".

Aşağıdaki ticari şablonların hepsi Türkçe tabloyla tek parçaya sığacak biçimde kısaltıldı; aynı metinler UCS-2 ile gönderilirse çoğu üç parçaya çıkar. Bu yüzden sağlayıcına ilk soracağın şey Türkçe karakterli mesajı hangi yöntemle gönderdiği ve nasıl ücretlendirdiğidir.

## İçindekiler
- Hoş geldin / onay teyidi
- Terk edilen sepet (e-ticaret)
- Göz atıp çıkma
- Sipariş sonrası
- Geri kazanım (uzun süredir alışveriş yapmayan)
- Kampanya ve sezon gönderimleri
- Bilgilendirme ve hesap bildirimleri
- Yeniden etkileşim (SMS'lere tepki vermeyen)
- Yeniden sipariş (sarf ürünler)
- SaaS ve mobil uygulama örnekleri
- Türkçe harfli ve harfsiz yazım karşılaştırması
- Tüm akışlar için segment kuralları

---

## Hoş geldin / onay teyidi

### Mesaj 1: Hemen (onay alındıktan sonra) · Ticari

Elektronik ortamda alınan ticari ileti onayının alındığını, ret yolunu da göstererek alıcıya bildirmen gerekir. Hoş geldin SMS'i bu bildirimi de taşıyabilir. Onayı bu mesajla isteme: onayı olmayan birine "katılmak için EVET yaz" diye ticari SMS göndermek yasaktır.

```text
[Marka]: Listemize hoş geldin. İlk sipariş kodun: HOSGELDIN10 [link]
MERSIS:0000000000000000 Ret için RET yaz, XXXX numarasına gönder
```
*≈148 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 3 parça*

### Mesaj 2: 24 saat sonra (isteğe bağlı) · Ticari

```text
[Marka]: HOSGELDIN10 kodun 48 saat daha geçerli: [link] [alt bilgi]
```
*≈135 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 3 parça*

---

## Terk edilen sepet (e-ticaret)

Yalnız SMS onayı olan ve sepette ürün bırakan kişiye gider. Sepet hatırlatması bilgilendirme değil, ticari iletidir: Alışverişe özendirir.

### Mesaj 1: Terkten 30-60 dakika sonra · Ticari

```text
[Marka]: {ad}, sepetin seni bekliyor: [link] [alt bilgi]
```
*≈126 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 2 parça*

### Mesaj 2: 4 saat sonra (satın almadıysa) · Ticari

```text
[Marka]: Sepetindeki [ürün] 24 saat senin için ayrıldı: [link] [alt bilgi]
```
*≈148 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 3 parça*

"Ayrıldı" yalnız gerçekten stok ayırıyorsan doğrudur; ayırmıyorsan "sepetin kayıtlı" de. Sahte aciliyet hem güveni hem kampanya kurallarını zedeler (`pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`; hukuki tavsiye değildir).

### Mesaj 3: 24 saat sonra (satın almadıysa, kâr marjı izin veriyorsa) · Ticari

```text
[Marka]: Sepetine özel %10 indirim: SEPET10. Yarın 23.59'a kadar: [link] [alt bilgi]
```
*≈152 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 3 parça (sınırda: marka adı veya bağlantı biraz uzarsa Türkçe tabloyla da 2 parça olur)*

**Notlar:**
- İndirimi 1. mesaja koyma; müşteriye sepeti bırakmayı öğretir. Varsa 2. veya 3. mesaja sakla.
- Sepet tutarı düşük olanları ve sürekli sepet bırakıp indirim bekleyenleri indirimli mesajdan çıkar.
- Satın alma, ret veya 48 saat dolunca akış durur.
- İndirimin başlangıç ve bitiş zamanını ve şartlarını belirt; şartlar için kısa bağlantı yeterli olabilir.

---

## Göz atıp çıkma

### Mesaj 1: Göz attıktan 1 saat sonra · Ticari

```text
[Marka]: [ürün] aklında kaldıysa bir kez daha bak: [link] [alt bilgi]
```
*≈143 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 3 parça*

**Notlar:**
- Yalnız güçlü ilgi sinyalinde tetikle (aynı ürüne birkaç kez bakmak, ürün sayfasında uzun kalmak).
- Bu arada başka bir ürün satın aldıysa gönderme.
- Kişi giriş yapmamışsa telefon numarasını nereden bildiğini düşün: Bu akış yalnız tanınan ve onaylı kullanıcıda çalışır.

---

## Sipariş sonrası

### Mesaj 1: Satın alır almaz · Bilgilendirme

```text
[Marka]: 10245 numaralı siparişini aldık. Kargoya verince buradan haber vereceğiz. Takip: [link]
```
*≈111 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 2 parça*

### Mesaj 2: Kargoya verildiğinde · Bilgilendirme

```text
[Marka]: Siparişin kargoda. Tahmini teslim: 12 Mart. Takip: [link]
```
*≈81 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 2 parça*

### Mesaj 3: Teslim günü · Bilgilendirme

```text
[Marka]: Siparişin bugün teslim edilecek. Sorun olursa bu bağlantıdan yaz: [link]
```
*≈96 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 2 parça*

### Mesaj 4: Teslimden 2-3 gün sonra · Ticari veya belirsiz

```text
[Marka]: [ürün] nasıl gidiyor? Yorumunu bekliyoruz: [link] [alt bilgi]
```
*≈144 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 3 parça*

Yorum isteği tek başına sınırda kalır; içine "yorum yaz, %15 indirim kazan" eklersen açıkça ticaridir. Belirsizse yalnız onaylı alıcıya gönder. Yalnız "memnun kaldın mı?" diye soran, hiçbir ürünü özendirmeyen tek seferlik memnuniyet anketi ise İYS'nin aktardığı Bakanlık görüşüne göre onaysız gidebilir; platformda yorum bırakma isteği bu görüşün kapsamında açıkça yer almıyor (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` bölüm 5; hukuki tavsiye değildir).

### Mesaj 5: Teslimden 14 gün sonra (çapraz satış) · Ticari

```text
[Marka]: [ürün] ile birlikte en çok alınan ürünler burada: [link] [alt bilgi]
```
*≈151 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 3 parça*

**Kural:** Kargo ve teslimat mesajına kupon, kampanya veya ürün önerisi ekleme. "Siparişin yolda, bir sonrakine %10 indirim" bilgilendirme mesajını ticari iletiye çevirir ve onayı olmayan alıcıya gönderilemez.

---

## Geri kazanım (uzun süredir alışveriş yapmayan)

### Mesaj 1: Son siparişten 60-90 gün sonra · Ticari

```text
[Marka]: {ad}, yeni ürünlerden senin için seçtiklerimiz: [link] [alt bilgi]
```
*≈145 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 3 parça*

### Mesaj 2: 14 gün sonra (satın almadıysa) · Ticari

```text
[Marka]: GERIDON15 koduyla %15 indirim, 7 gün geçerli: [link] [alt bilgi]
```
*≈141 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 3 parça*

### Mesaj 3: 14 gün sonra (son, satın almadıysa) · Ticari

```text
[Marka]: GERIDON15 bu gece bitiyor. İstemezsen ret yolu altta. [link] [alt bilgi]
```
*≈149 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 3 parça*

**Notlar:**
- 3. mesajdan sonra tepki yoksa en az 90 gün kampanya SMS'i gönderme.
- İki tam geri kazanım döngüsünde tepki vermeyeni aktif SMS listesinden çıkar.
- Abonelik iptali ve geri kazanım teklifleri için `pazarlama:abone-kaybi`.

---

## Kampanya ve sezon gönderimleri

Kampanya başına en fazla 1-2 SMS. Aynı gün aynı kişiye hem e-posta hem SMS gönderme; e-postayla aynı takvimde planla (`pazarlama:eposta-akislari`).

### Tek günlük kampanya (11.11 gibi) · Ticari

```text
[Marka]: 11.11'e özel %25 indirim, kod ONBIR25. Gece biter: [link] [alt bilgi]
```
*≈146 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 3 parça*

### Yeni ürün / sınırlı stok · Ticari

```text
[Marka]: Yeni sezon geldi, SMS listesine bir gün erken: [link] [alt bilgi]
```
*≈142 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 3 parça*

### Efsane Cuma / Black Friday (2 mesaj) · Ticari

Mesaj 1, başlangıç günü:

```text
[Marka]: Efsane Cuma'da seçili ürünlerde %50'ye varan indirim: [link] [alt bilgi]
```
*≈149 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 3 parça*

Mesaj 2, son gün akşamüstü:

```text
[Marka]: Efsane Cuma indirimleri bu gece 23.59'da bitiyor: [link] [alt bilgi]
```
*≈145 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 3 parça*

"%50'ye varan" diyorsan bu oranda indirimli ürün gerçekten bulunmalı; indirimden önceki fiyat kuralı ve kampanya tarihleri için `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` (hukuki tavsiye değildir).

### Bayram · Ticari

```text
[Marka]: Bayram öncesi son kargo 12 Mart. Hediye fikirleri: [link] [alt bilgi]
```
*≈146 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 3 parça*

Markanı öne çıkaran bayram kutlaması da ticari ileti sayılır; yalnız onaylı alıcıya gönder.

---

## Bilgilendirme ve hesap bildirimleri

### Sipariş onayı · Bilgilendirme

```text
[Marka]: 10245 numaralı siparişin onaylandı. Tutar: 1.249,90 TL. Takip: [link]
```
*≈93 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 2 parça*

### Randevu hatırlatma (yerel hizmet) · Bilgilendirme

```text
[Marka]: Yarın saat 14.30 randevun var. Değiştirmek için: [link]
```
*≈79 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 2 parça*

### Doğrulama kodu (OTP) · Bilgilendirme

```text
[Marka] doğrulama kodun: 482913. 3 dakika geçerli. Kodu kimseyle paylaşma.
```
*≈75 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 2 parça*

Kod ekranının tasarımı, otomatik doldurma ve SMS pompalamaya karşı sınırlar için `pazarlama:kayit-akisi`.

### Hesap uyarısı · Bilgilendirme

```text
[Marka]: Hesabına yeni bir cihazdan giriş yapıldı. Sen değilsen şifreni değiştir: [link]
```
*≈103 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 2 parça*

### Ödeme hatırlatma (abonelik) · Bilgilendirme

```text
[Marka]: Aboneliğinin ödemesi alınamadı. Kartını güncellemek için: [link]
```
*≈88 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 2 parça*

Başarısız ödeme kurtarma akışının tamamı için `pazarlama:abone-kaybi`.

---

## Yeniden etkileşim (SMS'lere tepki vermeyen)

60 günden uzun süredir hiçbir SMS'e tıklamayan onaylı aboneler için.

### Mesaj 1: Yumuşak dönüş · Ticari

```text
[Marka]: {ad}, bu ay neler yeni, bir bak: [link] [alt bilgi]
```
*≈130 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 2 parça*

### Mesaj 2: Tercihi sor (tepki yoksa) · Ticari

```text
[Marka]: SMS istemiyorsan aşağıdan çıkabilirsin. Kalırsan ayda en fazla 2 mesaj. [alt bilgi]
```
*≈146 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 3 parça*

Tepki yoksa 60 gün gönderme, sonra aktif listeden çıkar. "Kalmak için EVET yaz" kurgusu onaylı alıcıda sorun değildir, ama onayı olmayan birine bu yolla onay istenemez.

---

## Yeniden sipariş (sarf ürünler)

Kullanım süresi tahmin edilebilen ürünler için (kahve, mama, kozmetik, vitamin).

### Mesaj 1: Beklenen bitişten birkaç gün önce · Ticari

```text
[Marka]: [ürün] bitiyor mu? Yeniden sipariş: [link] [alt bilgi]
```
*≈137 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 3 parça*

### Mesaj 2: 7 gün sonra (sipariş yoksa) · Ticari

```text
[Marka]: Yeniden siparişine %10 indirim: TEKRAR10 [link] [alt bilgi]
```
*≈136 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 3 parça*

---

## SaaS ve mobil uygulama örnekleri

### Deneme bitiyor (SaaS) · Bilgilendirme

```text
[Marka]: Deneme süren 2 gün sonra bitiyor. Verilerin hesabında kalır. Paketleri gör: [link]
```
*≈106 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 2 parça*

Bu mesaj deneme durumunu bildirir. "Yıllık pakete geç, 2 ay bizden" eklenirse ticarileşir. Mevzuat "satın alınan" değil "temin edilen" hizmetten söz ettiği için deneme kullanıcısına giden, ürünün kullanımıyla sınırlı ileti bilgilendirme sayılmaya elverişli; ama bunu teyit eden bir Bakanlık açıklaması yok ve ücretli plana geçişi öne çıkaran içerik tanıtıma döner. Deneme süresi kartla otomatik ücretli plana geçiyorsa bu mesaj yaklaşan ücretlendirmeyi açıkça söylemeli; kart alınmadıysa "Paketleri gör" bağlantısını çıkarmak ya da mesajı yalnız onaylı alıcıya göndermek daha güvenli (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` bölüm 5; hukuki tavsiye değildir).

### Kurulum tamamlanmadı (SaaS) · Bilgilendirme

```text
[Marka]: İlk faturanı kesmene bir adım kaldı: şirket bilgilerini gir. Devam et: [link]
```
*≈101 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 2 parça*

### Uzun süredir açılmayan uygulama (mobil) · Ticari

```text
[Marka]: 21 günlük serin bozulmasın, bugünün dersi 5 dakika: [link] [alt bilgi]
```
*≈147 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 3 parça*

Mobil uygulamada önce uygulama bildirimini (push) dene; SMS daha pahalıdır ve ticari içerikte İYS onayı ister. Uygulama içi akış için `pazarlama:ilk-kullanim`.

---

## Türkçe harfli ve harfsiz yazım karşılaştırması

Aynı mesajın iki yazımı:

```text
[Marka]: Sepetindeki ürünler seni bekliyor. Kaldığın yerden devam et: [link]
```
*≈91 karakter, Türkçe harfli · Türkçe tabloyla 1, UCS-2 ile 2 parça*

```text
[Marka]: Sepetindeki ürünler seni bekliyor. Kaldigin yerden devam et: [link]
```
*≈91 karakter, Türkçe harfsiz · 1 parça*

İkinci yazımda yalnız "Kaldığın" değişti: ü, ö ve büyük Ç varsayılan alfabede olduğu için olduğu gibi kalabilir; ç, ğ, ı, İ, ş, Ş, Ğ değişir. Şapkalı harfler (â, î, û) ne varsayılan alfabede ne de 3GPP'nin Türkçe tablolarında var; "Hâlâ" gibi tek bir kelime bütün mesajı UCS-2'ye çevirebilir. Kampanya metninde "hala" yazmak yerine cümleyi bu kelimeye gerek kalmayacak biçimde kur.

Harfsiz yazım daha ucuz olabilir ama okunuşu bozar ve bazı okurlara özensiz gelir. Seçim yapmadan önce:

- Sağlayıcının Türkçe karakterli mesajı nasıl gönderdiğini ve parça başına nasıl ücretlendirdiğini sor.
- Toplam maliyet farkını hesapla (liste büyüklüğü × parça farkı).
- Tıklama ve ret oranını iki yazımla küçük bir grupta karşılaştır.
- Seçtiğin yazımı bütün akışlarda tutarlı kullan. Ünlü uyumu gibi ek sorunları da düşün: `{ad}` gibi değişkene ek getirme (`{ad}'ın siparişi` yerine "Siparişin hazır, {ad}").

---

## Tüm akışlar için segment kuralları

- Aktif bir akıştaki kişiyi aynı gün kampanya SMS'inden çıkar (çift gönderim yok).
- Ret eden herkesi bütün ticari SMS'lerden hemen çıkar ve reti İYS'ye bildir; bilgilendirme mesajları (sipariş, ödeme) devam eder.
- Ticari gönderimden önce her seferinde İYS onay durumunu kontrol et (aracı sağlayıcı da kontrol eder ama listeni temiz tut).
- Sıklık sınırı: Yeni abonede haftada 1-2, alışmış abonede haftada en fazla 3-4 kampanya SMS'i ile başla; ret oranına göre ayarla.
- Gece kampanya gönderme. İYS mevzuatında saat kısıtı yok, ama tüketiciye yönelik uygulamanın saldırgan sayılıp sayılmadığı değerlendirilirken zamanı ve ısrarı dikkate alınır; gece gelen kampanya SMS'i de şikâyet ve ret getirir. İyi uygulama olarak 09.00-21.00 aralığında kal; Ramazan'da iftar ve sahur saatlerini düşün (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` bölüm 12; hukuki tavsiye değildir).
- İndirimle alışveriş yapan kişiye 14 gün kampanya SMS'i gönderme.
