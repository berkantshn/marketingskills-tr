# Türkçe Kayıt Formu Metinleri

Kayıt akışında kullanılabilecek hazır Türkçe metinler: başlık, etiket, düğme, hata mesajı, doğrulama kodu ekranı, e-posta doğrulama ekranı ve onay kutuları. Her örnek "sen" ve "siz" hitabıyla verilir. Hitabı `.agents/urun-pazarlama.md` dosyasındaki **Marka sesi** → **Hitap** alanından al ve kayıt sayfasında, SMS'te ve doğrulama e-postasında aynı hitabı kullan. Hitap belirlenmemişse kullanıcıya iki sürümü kısaca göster ve seçmesini iste.

## Yazım ilkeleri

- **Kısa ve somut yaz.** "Platformumuza katılarak ayrıcalıklı dünyamızı keşfedin" yerine "Ücretsiz hesabını 30 saniyede aç".
- **Çeviri kokan kalıplardan kaçın:** "sadece X değil, aynı zamanda Y", "yolculuğunuza başlayın", "hayatınızı kolaylaştıracak", art arda ünlem, gereksiz emoji.
- **Hitabı karıştırma.** Başlıkta "sen", düğmede "siz" olmasın. Düğmede emir kipi hitapla uyumlu olsun: "Hesap oluştur" / "Hesap oluşturun". Kısa düğmelerde ("Devam", "Kaydol") iki hitapta aynı kalabilir.
- **Değişkene ek getirme.** `{ad}'a`, `{numara}'ya` gibi kalıplar ünlü uyumunu bozar. Cümleyi değişken eksiz kalacak biçimde kur: "Kodu gönderdiğimiz numara: {numara}".
- **Türkçe büyük harfe dikkat.** Dil ayarı Türkçe değilse "i" → "I" olur; düğmeleri büyük harfle yazdırıyorsan Türkçe dil ayarıyla çevir. E-posta adresini ise Türkçe dil ayarıyla küçük harfe çevirme ("I" → "ı" olur).
- **Ne olduğunu, nedenini, ne yapılacağını söyle.** Özellikle hata metinlerinde.
- **Kullanıcının yazdığını silme.** Hata olduğunda form dolu kalsın.

## Başlık ve düğme

| Sen | Siz |
|---|---|
| Ücretsiz hesabını aç | Ücretsiz hesabınızı açın |
| 14 gün ücretsiz dene. Kart bilgisi gerekmez. | 14 gün ücretsiz deneyin. Kart bilgisi gerekmez. |
| [Hesap oluştur] | [Hesap oluşturun] |
| [Ücretsiz denemeyi başlat] | [Ücretsiz denemeyi başlatın] |
| Zaten hesabın var mı? [Giriş yap] | Zaten hesabınız var mı? [Giriş yapın] |

Sosyal giriş düğmelerinde Apple'ın ve Google'ın hazır düğme bileşenlerini ve marka kurallarını kullan; düğme metnini kendin yazma. Ayırıcı: "veya".

## Etiket ve yer tutucu

Etiket her zaman görünür kalır, yer tutucu yalnız örnek verir.

| Alan | Etiket | Yer tutucu (örnek) |
|---|---|---|
| Ad soyad | Ad soyad | (gerekmez; etiket yeterli) |
| E-posta | E-posta | ornek@example.com |
| Telefon | Cep telefonu | 5XX XXX XX XX |
| Şifre | Şifre | (boş bırak; kuralları alanın altında göster) |
| Şirket | Şirket adı (isteğe bağlı) | Örnek Tekstil Ltd. Şti. |

İsteğe bağlı alanları "(isteğe bağlı)" diye işaretle; zorunlu alanlara yıldız koymak yerine isteğe bağlı olanları belirtmek formu daha sakin gösterir.

**Şifre kuralları (anlık işaretlenen):**

| Sen | Siz |
|---|---|
| ✓ En az 8 karakter | ✓ En az 8 karakter |
| □ En az bir rakam | □ En az bir rakam |
| Şifren güçlü görünüyor. | Şifreniz güçlü görünüyor. |

## Hata mesajları

| Durum | Sen | Siz |
|---|---|---|
| E-posta biçimi | Bu e-posta adresi eksik görünüyor. "@" ve alan adını kontrol et. | Bu e-posta adresi eksik görünüyor. "@" işaretini ve alan adını kontrol edin. |
| Yazım hatası önerisi | gmial.com mu yazdın? gmail.com olarak düzeltelim mi? [Düzelt] | gmial.com mu yazdınız? gmail.com olarak düzeltelim mi? [Düzelt] |
| Türkçe karakter | E-posta adresinde Türkçe karakter olamaz. "ı" yerine "i" yazmayı dene. | E-posta adresinde Türkçe karakter olamaz. "ı" yerine "i" yazmayı deneyin. |
| Kayıtlı e-posta | Bu e-posta ile zaten bir hesap var. [Giriş yap] veya [Şifreni sıfırla] | Bu e-posta ile zaten bir hesap var. [Giriş yapın] veya [Şifrenizi sıfırlayın] |
| Telefon | Numarayı 10 hane olarak yaz: 5XX XXX XX XX. Başındaki 0'ı yazsan da olur, biz düzeltiriz. | Numarayı 10 hane olarak yazın: 5XX XXX XX XX. Başındaki 0'ı yazsanız da olur, biz düzeltiriz. |
| Şifre kısa | Şifre en az 8 karakter olmalı. Şu an 6 karakter. | Şifre en az 8 karakter olmalıdır. Şu an 6 karakter. |
| Bağlantı hatası | Şu an hesabını oluşturamadık. Bilgilerin duruyor; birkaç saniye sonra tekrar dene. | Şu an hesabınızı oluşturamadık. Bilgileriniz duruyor; birkaç saniye sonra tekrar deneyin. |

Kötü örnekler: "Geçersiz giriş.", "Bir hata oluştu.", "Lütfen geçerli bir e-posta giriniz!!", "Hata kodu 409"

Kayıtlı e-posta uyarısı, bir adresin sistemde olup olmadığını herkese gösterir. Güvenlik açısından hassas bir üründe (finans, sağlık) bunun yerine "Bu adrese bir bağlantı gönderdik" gibi her durumda aynı kalan bir mesaj kullanmayı değerlendir.

## SMS doğrulama kodu

**Kod ekranı:**

| Sen | Siz |
|---|---|
| Telefonuna gelen 6 haneli kodu yaz | Telefonunuza gelen 6 haneli kodu yazın |
| Kodu gönderdiğimiz numara: +90 5XX XXX XX XX [Numarayı değiştir] | Kodu gönderdiğimiz numara: +90 5XX XXX XX XX [Numarayı değiştirin] |
| Kod gelmedi mi? 0:45 sonra tekrar gönderebilirsin. | Kod gelmedi mi? 0:45 sonra tekrar gönderebilirsiniz. |
| [Kodu tekrar gönder] [Beni arayın, kodu sesli söyleyin] | [Kodu tekrar gönderin] [Beni arayın, kodu sesli söyleyin] |
| Kod yanlış. Son gelen SMS'teki kodu yaz; eski kodlar geçersiz olur. | Kod yanlış. Son gelen SMS'teki kodu yazın; eski kodlar geçersiz olur. |
| Kodun süresi doldu. Yeni kod gönderelim mi? | Kodun süresi doldu. Yeni kod gönderelim mi? |

**SMS metni:** Kısa tut, kodu başa koy, ürün adını yaz ve kodu kimseyle paylaşmama uyarısı ekle. Kampanya, indirim kodu veya bağlantı ekleme; ekleyince ileti ticari iletiye dönüşür (bkz. SKILL.md, "Doğrulama SMS'i ve ticari ileti").

```
482913 Ornekapp doğrulama kodundur. Kodu kimseyle paylaşma; ekibimiz bu kodu senden asla istemez.
```

Android'de SMS Retriever API kullanıyorsan mesajın sonuna uygulamanı tanıtan karma (hash) eklenir; biçim için SKILL.md'deki resmî belge bağlantısına bak.

## E-posta doğrulama ekranı

| Sen | Siz |
|---|---|
| E-postanı kontrol et | E-postanızı kontrol edin |
| ornek@example.com adresine bir doğrulama bağlantısı gönderdik. | ornek@example.com adresine bir doğrulama bağlantısı gönderdik. |
| Birkaç dakika içinde gelmezse Spam veya Gereksiz klasörüne bak. | Birkaç dakika içinde gelmezse Spam veya Gereksiz klasörüne bakın. |
| [Tekrar gönder] [E-postayı değiştir] | [Tekrar gönderin] [E-postayı değiştirin] |
| Bu arada hesabını gezebilirsin. | Bu arada hesabınızı gezebilirsiniz. |

## Onay kutuları ve aydınlatma

Aydınlatma metni bağlantı olarak durur; açık rıza gerekiyorsa ayrı ve boş başlayan bir kutuyla alınır; ticari ileti onayı da ayrı ve boş başlayan bir kutudur ve kayıt bu onaya bağlanmaz.

**Sen:**

```
[ ] Kampanya ve yeniliklerden e-posta ve SMS ile haberdar olmak istiyorum.
    (İsteğe bağlı. İstediğin zaman vazgeçebilirsin.)

Hesap oluşturarak Üyelik Sözleşmesi'ni kabul etmiş olursun.
Kişisel verilerinin nasıl işlendiğini Aydınlatma Metni'nde bulabilirsin.
```

**Siz:**

```
[ ] Kampanya ve yeniliklerden e-posta ve SMS ile haberdar olmak istiyorum.
    (İsteğe bağlıdır. İstediğiniz zaman vazgeçebilirsiniz.)

Hesap oluşturarak Üyelik Sözleşmesi'ni kabul etmiş olursunuz.
Kişisel verilerinizin nasıl işlendiğini Aydınlatma Metni'nde bulabilirsiniz.
```

Yapma:

```
[✓] Aydınlatma Metni'ni okudum, kişisel verilerimin işlenmesine ve
    kampanya iletileri gönderilmesine onay veriyorum.  (zorunlu)
```

Bu örnek aydınlatmayı rızayla ve ticari ileti onayıyla tek kutuda birleştiriyor, kutuyu önceden işaretliyor ve kaydı onaya bağlıyor. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` ve `references/iys-ticari-ileti.md`. Hukuki tavsiye değildir; kutu ve sözleşme metnini hukukçuna kontrol ettir.

## Kartlı deneme adımı

| Sen | Siz |
|---|---|
| Aboneliğin bugün başlıyor; ilk 14 gün ücretsiz. 14 günün sonunda aylık [fiyat] TL kartından çekilir. İstediğin zaman Hesap > Abonelik bölümünden iptal edebilirsin. | Aboneliğiniz bugün başlıyor; ilk 14 gün ücretsiz. 14 günün sonunda aylık [fiyat] TL kartınızdan çekilir. İstediğiniz zaman Hesap > Abonelik bölümünden iptal edebilirsiniz. |
| Bankan doğrulama için SMS şifresi gönderebilir. | Bankanız doğrulama için SMS şifresi gönderebilir. |

Fiyatı, yenileme dönemini ve iptal yolunu ödeme düğmesinin hemen yanında göster. Kart alıp kendiliğinden ücretli plana geçen bu kurguda "deneme" sözünü kullanma: Reklam Kurulu bu kurgulara "ücretsiz deneme" denmesini yanıltıcı buldu; aboneliğin başladığını açıkça yazan dil aykırı bulunmadı. Bu yüzden kartlı adımda "Ücretsiz denemeyi başlat" düğmesi yerine "Aboneliği başlat" gibi bir düğme kullan. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` bölüm 12 (otomatik yenileme ve iptal kuralları da orada). Hukuki tavsiye değildir.
