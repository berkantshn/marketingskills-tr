# Türkçe İlk Kullanım Metni Örnekleri

İlk kullanımda kullanılabilecek hazır Türkçe metinler: hoş geldin, kontrol listesi, boş ekran, hata mesajı, ön izin ekranı ve geri dönüş. Her örnek "sen" ve "siz" hitabıyla verilir. Hitabı `.agents/urun-pazarlama.md` dosyasındaki **Marka sesi** → **Hitap** alanından al ve bütün ekranda, bildirimde ve e-postada aynı hitabı kullan. Hitap belirlenmemişse kullanıcıya iki sürümü kısaca göster ve seçmesini iste.

## Yazım ilkeleri

- **Kısa ve somut yaz.** "Platformumuzun sunduğu tüm imkânları keşfetmeye hazır mısınız?" yerine "İlk faturanızı 2 dakikada oluşturun".
- **Çeviri kokan kalıplardan kaçın:** "sadece X değil, aynı zamanda Y", "X'in gücünü keşfedin", "yolculuğunuza başlayın", "hayatınızı kolaylaştıracak", art arda ünlem, gereksiz emoji.
- **Hitabı karıştırma.** Başlıkta "sen", düğmede "siz" olmasın. Düğmelerde emir kipi hitapla uyumlu olsun: "Ekle" / "Ekleyin".
- **Değişkene ek getirme.** `{ad}'a`, `{şehir}'de` gibi kalıplar ünlü uyumunu bozar ("Kars'a" doğru, "{şehir}'a" her şehirde doğru olmaz). Cümleyi değişken eksiz kalacak biçimde kur: "Teslimat şehri: {şehir}".
- **Türkçe büyük harfe dikkat.** Dil ayarı Türkçe değilse "i" → "I", "ı" → "I" olur; başlıkları büyük harfle yazdırıyorsan Türkçe dil ayarıyla çevir.
- **Ne olduğunu, nedenini, ne yapılacağını söyle.** Özellikle hata ve boş ekranda.
- **Sahte aciliyet kurma.** "Son 2 saat!" gibi ifadeleri yalnız gerçek bir süre varsa kullan.

## Hoş geldin ekranı

| Sen | Siz |
|---|---|
| Hoş geldin. Önce tek bir şey yapalım: ilk faturanı oluştur. | Hoş geldiniz. Önce tek bir şey yapalım: ilk faturanızı oluşturun. |
| Sana nasıl yardımcı olabileceğimizi anlamak için 2 soru soracağız. | Size nasıl yardımcı olabileceğimizi anlamak için 2 soru soracağız. |
| Bu uygulamayı en çok ne için kullanacaksın? | Bu uygulamayı en çok ne için kullanacaksınız? |

Hoş geldin formunda kişisel veri topluyorsan aydınlatma metni bağlantısı ve (gerekiyorsa) açık rıza kutusu ayrı durur; ticari ileti izni de ayrı bir kutudur ve boş başlar. Örnek:

```
[ ] Kampanya ve yeniliklerden e-posta ile haberdar olmak istiyorum.
    (İsteğe bağlı. İstediğin zaman vazgeçebilirsin.)

Kişisel verilerinin nasıl işlendiğini Aydınlatma Metni'nde bulabilirsin.
```

Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` ve `references/iys-ticari-ileti.md`. Hukuki tavsiye değildir; kutu metnini hukukçuna kontrol ettir.

## Kontrol listesi

**Başlık:**

| Sen | Siz |
|---|---|
| Hesabını hazırlayalım | Hesabınızı hazırlayalım |
| 5 adımda satışa hazırsın | 5 adımda satışa hazırsınız |
| Neredeyse bitti: 1 adım kaldı | Neredeyse bitti: 1 adım kaldı |

**Maddeler:**

| Sen | Siz |
|---|---|
| İlk ürününü ekle (1 dk) | İlk ürününüzü ekleyin (1 dk) |
| Trendyol mağazanı bağla | Trendyol mağazanızı bağlayın |
| Ekip arkadaşını davet et | Ekip arkadaşınızı davet edin |
| Çalışma saatlerini gir | Çalışma saatlerinizi girin |
| Randevu bağlantını bir müşterine gönder | Randevu bağlantınızı bir müşterinize gönderin |
| e-Arşiv bağlantısını kur (Bunu sonra da yapabilirsin) | e-Arşiv bağlantısını kurun (Bunu daha sonra da yapabilirsiniz) |

**Tamamlanınca:**

| Sen | Siz |
|---|---|
| Hepsi tamam. İlk siparişin geldiğinde sana haber vereceğiz. | Hepsi tamam. İlk siparişiniz geldiğinde size haber vereceğiz. |

**Kapatma bağlantısı:** "Listeyi gizle" (her iki hitapta da aynı kalabilir).

## Boş ekranlar

**E-ticaret / pazaryeri satıcı aracı, ürün listesi:**

| Sen | Siz |
|---|---|
| Henüz ürün eklemedin | Henüz ürün eklemediniz |
| Ürünlerini ekleyince stok, fiyat ve pazaryeri satışlarını burada tek listede göreceksin. | Ürünlerinizi eklediğinizde stok, fiyat ve pazaryeri satışlarını burada tek listede göreceksiniz. |
| [İlk ürününü ekle] [Excel'den içe aktar] | [İlk ürününüzü ekleyin] [Excel'den içe aktarın] |

**SaaS / ön muhasebe, müşteri listesi:**

| Sen | Siz |
|---|---|
| Müşteri listen boş | Müşteri listeniz boş |
| Müşterini bir kez kaydet, faturada her seferinde vergi numarasını yeniden yazma. | Müşterinizi bir kez kaydedin, faturada vergi numarasını her seferinde yeniden yazmayın. |
| [Müşteri ekle] [Örnek verilerle göz at] | [Müşteri ekleyin] [Örnek verilerle göz atın] |

**Mobil uygulama, kayıtlı antrenmanlar:**

| Sen | Siz |
|---|---|
| Burada tamamladığın antrenmanlar görünecek | Burada tamamladığınız antrenmanlar görünecek |
| İlki sadece 10 dakika. | İlki yalnızca 10 dakika. |
| [İlk antrenmanı başlat] | [İlk antrenmanı başlatın] |

**Arama sonucu boş (Türkçe karakter notu):** Arama "ı/i", "ş/s", "ğ/g", "ç/c", "ö/o", "ü/u" farkını tolere etmiyorsa, sonuç bulunamadığında karaktersiz yazımı da dene ve öner.

| Sen | Siz |
|---|---|
| "cicek" için sonuç bulamadık. "Çiçek" mi demek istedin? | "cicek" için sonuç bulamadık. "Çiçek" mi demek istediniz? |

## Hata mesajları

| Durum | Sen | Siz |
|---|---|---|
| Vergi numarası | Vergi numarası 10 haneli olmalı. Şahıs şirketiysen 11 haneli T.C. kimlik numaranı yazabilirsin. | Vergi numarası 10 haneli olmalıdır. Şahıs şirketiyseniz 11 haneli T.C. kimlik numaranızı yazabilirsiniz. |
| IBAN | IBAN "TR" ile başlamalı ve 26 karakter olmalı. Boşluklu yazabilirsin, biz düzeltiriz. | IBAN "TR" ile başlamalı ve 26 karakter olmalıdır. Boşluklu yazabilirsiniz, biz düzeltiriz. |
| Telefon | Numarayı başında 0 olmadan, 10 hane olarak yaz: 5XX XXX XX XX | Numarayı başında 0 olmadan, 10 hane olarak yazın: 5XX XXX XX XX |
| Bağlantı hatası | Pazaryeri şu an cevap vermiyor. Girdiklerin kayıtlı; birkaç dakika sonra tekrar dene. | Pazaryeri şu an yanıt vermiyor. Girdiğiniz bilgiler kayıtlı; birkaç dakika sonra tekrar deneyin. |
| API anahtarı | Bu anahtar çalışmadı. Satıcı panelindeki "Entegrasyon" bölümünden kopyaladığından emin ol. | Bu anahtar çalışmadı. Satıcı panelindeki entegrasyon bölümünden kopyaladığınızdan emin olun. |
| Dosya içe aktarma | 3 satırda fiyat boş olduğu için 47 üründen 44'ü eklendi. [Eksik satırları gör] | 3 satırda fiyat boş olduğu için 47 üründen 44'ü eklendi. [Eksik satırları görün] |

Kötü örnekler: "Geçersiz giriş.", "Bir hata oluştu.", "Hata kodu 422", "Lütfen geçerli bir değer giriniz!!"

Pazaryeri panellerindeki menü adları değişebilir; hata metnine yazmadan önce güncel paneli kontrol et.

## Ön izin ekranı (bildirim)

Sistemin izin penceresinden önce gösterilen kendi ekranın. Kullanıcı "Şimdi değil" derse sistem penceresini açma. Platform kuralları için SKILL.md'deki "İzin istemek" bölümü.

| Sen | Siz |
|---|---|
| Siparişin kargoya verilince haber verelim mi? | Siparişiniz kargoya verildiğinde haber verelim mi? |
| Randevundan bir gün önce hatırlatalım mı? | Randevunuzdan bir gün önce hatırlatalım mı? |
| Günlük dersini kaçırmaman için akşam 20.00'de hatırlatalım mı? Saati sonra değiştirebilirsin. | Günlük dersinizi kaçırmamanız için akşam 20.00'de hatırlatalım mı? Saati daha sonra değiştirebilirsiniz. |
| [Evet, haber ver] [Şimdi değil] | [Evet, haber verin] [Şimdi değil] |

Hizmetle ilgili bildirim (sipariş, randevu, ders hatırlatması) ile tanıtım bildirimini aynı izin cümlesinde birleştirme. Tanıtım bildirimi göndereceksen bunu ayrı ve açık bir seçenek olarak sun.

## Geri dönüş

| Sen | Siz |
|---|---|
| Tekrar hoş geldin. Kaldığın yer: ilk faturan taslakta bekliyor. | Tekrar hoş geldiniz. Kaldığınız yer: ilk faturanız taslakta bekliyor. |
| [Faturayı tamamla] [Baştan başla] | [Faturayı tamamlayın] [Baştan başlayın] |

## Kutlama

| Sen | Siz |
|---|---|
| İlk faturan hazır. Müşterine e-posta veya WhatsApp ile gönderebilirsin. | İlk faturanız hazır. Müşterinize e-posta veya WhatsApp ile gönderebilirsiniz. |
| İlk siparişin panele düştü. Bundan sonra bütün pazaryerlerini buradan izleyebilirsin. | İlk siparişiniz panele düştü. Bundan sonra bütün pazaryerlerini buradan izleyebilirsiniz. |

Kutlama kısa olsun ve hemen bir sonraki anlamlı adımı göstersin; konfeti ve ünlem yağmuru yerine somut sonuç.
