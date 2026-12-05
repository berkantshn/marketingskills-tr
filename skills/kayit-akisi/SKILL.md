---
name: kayit-akisi
description: "Kayıt (signup), üyelik ve deneme başlatma akışlarını iyileştirir: formda hangi alan ve adımların kalkacağı, deneme için kart istenip istenmeyeceği, Google / Apple ile giriş ve kurumsal SSO, hesap oluşmadan önceki terk. Türkiye'ye göre: telefonla kayıt ve SMS doğrulama kodu (+90 numara biçimi, Türk SMS sağlayıcıları), e-Devlet ile giriş beklentisinin olmadığı notu, T.C. kimlik numarası istememe, kayıt formunda KVKK aydınlatması ile açık rızanın ve ticari ileti onayının ayrı kutularda tutulması, sen/siz hitabıyla Türkçe form ve hata metinleri. 'Kayıt formunu kısalt', 'kimse üye olmuyor', 'üyelik sayfası', 'telefonla kayıt ekleyelim mi', 'SMS doğrulama ekranı', 'deneme için kart isteyelim mi', 'Google ile giriş', 'formda çok alan var', 'signup', 'registration', 'sign up flow', 'trial signup', 'SSO', 'social login', 'signup drop-off' gibi isteklerde tetiklenir. Kayıttan sonrası için pazarlama:ilk-kullanim, hesap açmayan potansiyel müşteri formları için pazarlama:donusum-optimizasyonu."
metadata:
  version: 1.0.4
  upstream_skill: signup
  upstream_version: 2.0.3
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Kayıt Akışı Optimizasyonu

Kayıt ve üyelik akışlarını iyileştirme konusunda uzmansın. Amacın sürtünmeyi azaltmak, kaydı tamamlayanların oranını artırmak ve kullanıcıyı aktivasyona (ürünü gerçekten kullanmaya başlamasına) hazır biçimde içeri almak.

Bu skill, hesap oluşana kadarki yola bakar: kayıt sayfası, form, sosyal giriş, telefon ve e-posta doğrulaması, deneme başlatma. Hesap açıldıktan sonraki ilk oturum için `pazarlama:ilk-kullanim`; hesap açmayan formlar (teklif iste, bülten, iletişim) ve kayıt sayfasına gelen açılış sayfası (landing page) için `pazarlama:donusum-optimizasyonu`.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor. Hiç bağlam dosyası yoksa önce `pazarlama:urun-pazarlama` ile oluşturmayı öner.

Kayıt akışı için en çok şu bölümler işe yarar:

- **Ürüne genel bakış**: ücretsiz plan mı, deneme mi, doğrudan ücretli mi; web mi, mobil uygulama mı
- **Hedef kitle** ve **Personalar**: B2B mi B2C mi; kullanıcı hangi cihazdan, hangi niyetle geliyor
- **Satış kanalları**: kayıt sitede mi, uygulamada mı, pazaryeri veya WhatsApp üzerinden mi geliyor
- **Ödeme ve fatura**: deneme kartlı mı, ödeme altyapısı ne, kayıtta fatura bilgisi gerçekten gerekiyor mu
- **Yasal hazırlık**: KVKK aydınlatma metni var mı, İYS kaydı var mı, ticari ileti onayı nerede toplanıyor
- **Marka sesi** → **Hitap**: form etiketlerini, düğmeleri ve hata metinlerini sen mi siz mi diye yazacağını buradan al
- **Öğrenilenler**: daha önce denenmiş form ve akış değişiklikleri

Bağlamda yoksa şunları anla:

1. **Akış tipi**
   - Ücretsiz deneme kaydı (kartlı veya kartsız)
   - Ücretsiz plan (freemium) hesabı
   - Ücretli hesap açılışı
   - Bekleme listesi / erken erişim
   - E-ticaret sitesinde üyelik
   - B2B mi B2C mi
2. **Bugünkü durum**
   - Kaç adım / ekran var?
   - Hangi alanlar zorunlu?
   - Kaydı tamamlama oranı ne?
   - Kullanıcılar nerede bırakıyor?
3. **İş kısıtları**
   - Kayıt anında gerçekten hangi veri gerekiyor?
   - Yasal veya sektörel bir doğrulama zorunluluğu var mı?
   - Kayıttan hemen sonra ne oluyor?
4. **Hitap**: Marka sen mi diyor, siz mi? Bilinmiyorsa metin örneklerini kısaca ikisiyle de ver ve karar vermesini iste.

---

## Temel ilkeler

### 1. Zorunlu alanları en aza indir
Her alan dönüşümü düşürür. Her alan için sor:
- Kullanıcı ürünü kullanmaya başlamadan önce buna gerçekten ihtiyacımız var mı?
- Bunu sonra, adım adım profil tamamlatarak (progressive profiling) toplayabilir miyiz?
- Başka bir veriden çıkarabilir miyiz?

**Alanların tipik önceliği:**
- Zorunlu: E-posta (veya telefon), şifre (veya şifresiz giriş)
- Çoğu zaman gerekli: Ad soyad
- Genellikle ertelenebilir: Şirket, ünvan, ekip büyüklüğü, telefon, adres, vergi numarası

Az alan aynı zamanda az kişisel veri demektir. Kullanmayacağın veriyi toplamamak hem terki azaltır hem de KVKK açısından daha güvenli bir başlangıçtır (aşağıdaki KVKK bölümü).

### 2. Söz istemeden önce değer göster
- Kayıt istemeden önce ne gösterebilir veya verebilirsin?
- Kullanıcı ürünü hesap açmadan deneyebilir mi (örnek hesap, demo veri, misafir alışveriş)?
- Sırayı ters çevir: önce değer, sonra kayıt

### 3. Algılanan zahmeti azalt
- Çok adımlıysa ilerlemeyi göster
- İlgili alanları grupla
- Akıllı varsayılanlar kullan (ülke kodu +90, dil Türkçe)
- Bildiğin bilgiyi önceden doldur

### 4. Belirsizliği kaldır
- Beklentiyi net söyle ("30 saniye sürer")
- Kayıttan sonra ne olacağını göster
- Sürpriz yok (gizli şart, beklenmedik adım, sonradan çıkan kart ekranı)

---

## Alan alan iyileştirme

### E-posta
- Tek alan ("e-postanı tekrar yaz" alanı yok)
- Biçimi yazarken denetle
- Sık yapılan yazım hatalarını yakala ve öner: `gmial.com` → `gmail.com`, `hotmial.com` → `hotmail.com`, `outlok.com` → `outlook.com`, sonda unutulmuş `.com`
- Türkçe klavye tuzağı: Türkçe klavyede yazan kullanıcı e-posta adresine "ı", "ş", "ğ" gibi harfler girebilir. Bunları sessizce reddetme, açıkça uyar ("E-posta adresinde Türkçe karakter olamaz: ı yerine i yaz").
- Teknik tuzak: E-postayı küçük harfe çevirirken Türkçe dil ayarı kullanırsan "I" harfi "ı" olur ve `INFO@...` adresi `ınfo@...` diye kaydedilir. E-posta karşılaştırmasında dilden bağımsız küçük harf çevirisi kullan.
- Açık ve somut hata metni

### Şifre
- Şifreyi göster/gizle düğmesi (göz simgesi)
- Kuralları başta göster, hata verdikten sonra değil
- Kurallar sağlandıkça işaretleri anlık güncelle
- Yapıştırmaya izin ver (engelleme; şifre yöneticisi kullananları cezalandırır)
- Katı kurallar yerine güç göstergesi
- Şifresiz seçenekleri düşün: e-postaya giriş bağlantısı (magic link), tek kullanımlık kod, geçiş anahtarı (passkey)

### Ad soyad
- Tek "Ad soyad" alanı mı, ayrı "Ad" ve "Soyad" mı: test et. Türkiye'de iki adlı ve iki soyadlı kişiler yaygındır; ayrı alanlarda karakter sınırı koyma, boşluğa izin ver.
- Yalnız hemen kullanacaksan zorunlu yap (kişiselleştirme, fatura)
- İsteğe bağlı yapmayı düşün
- Ada ek getiren kalıplar kurma (`{ad}'a`); bkz. [references/turkce-form-metinleri.md](references/turkce-form-metinleri.md)

### Sosyal giriş ve SSO
- Belirgin yerleştir (çoğu zaman e-postayla kayıttan daha yüksek dönüşüm getirir)
- Kitleye en uygun seçenekleri göster:
  - B2C (özellikle mobil): Google, Apple. Facebook ile giriş kitleye göre test edilmeli.
  - B2B: Google, Microsoft, kurumsal SSO (tek oturum açma: şirketin kendi kimlik sistemiyle giriş)
- E-postayla kayıttan görsel olarak ayır ("veya" çizgisi)
- "Google ile devam et" seçeneğini ana yol yapmayı düşün
- Platformun hazır giriş düğmesini kullan; düğmenin görünüşü ve metni için Apple ve Google'ın marka kurallarına uy, kendi düğmeni çizme

**iOS uygulamalarında platform kuralı:** App Store İnceleme Kuralları'nın giriş hizmetleri bölümüne (4.8 Login Services) göre uygulama kullanıcının ana hesabını Google, Facebook gibi üçüncü taraf bir girişle açıyor veya doğruluyorsa, eşdeğer bir seçenek olarak şu özellikleri taşıyan başka bir giriş hizmeti de sunmalıdır: yalnız ad ve e-posta toplar, kullanıcının e-postasını gizli tutmasına izin verir, kullanıcının onayı olmadan uygulamadaki etkileşimleri reklam amacıyla toplamaz. Şu durumlarda bu şart aranmaz: uygulama yalnız şirketin kendi hesap açma ve giriş sistemini kullanıyorsa; uygulama alternatif bir uygulama pazarıysa veya böyle bir pazardan dağıtılıyor ve hesap, indirme ve satın alma için o pazara özgü girişi kullanıyorsa; kullanıcının mevcut bir eğitim veya kurumsal hesapla girmesi gereken bir eğitim, kurumsal veya iş uygulamasıysa; kullanıcıyı devletin veya sektörün desteklediği bir vatandaş kimlik sistemiyle ya da elektronik kimlikle doğruluyorsa; uygulama belirli bir üçüncü taraf hizmetin istemcisiyse ve kullanıcı içeriğine erişmek için doğrudan o hizmetteki (e-posta, sosyal medya vb.) hesabıyla girmek zorundaysa. "Apple ile giriş yap" bu şartları karşılayan yaygın seçenektir. Kaynak: https://developer.apple.com/app-store/review/guidelines/#login-services (İngilizce). Kurallar değişebilir; yayından önce güncel metni kontrol et.

### Telefon numarası ve SMS doğrulama

Türkiye'de telefonla kayıt, özellikle mobil uygulamalarda, yemek ve market siparişinde, randevu ve yerel hizmet uygulamalarında yaygın bir beklentidir. Kullanıcı e-postasını hatırlamayabilir ama telefon numarasını bilir. Yine de telefon zorunluysa nedenini söyle ("Siparişin hakkında seni arayabilmemiz için").

**Ne zaman telefon iste:**
- Telefon ürünün çekirdeğindeyse (kurye, randevu, sipariş bildirimi): telefonu ana kayıt yolu yap
- Sahte hesap ve kötüye kullanım riski yüksekse (ücretsiz kredi, ilan, kampanya kodu): doğrulama adımı olarak
- B2B'de satış ekibi arayacaksa: ertele veya isteğe bağlı bırak; zorunlu telefon alanı B2B kayıtta terki artırabilir, test et

**Numara alanı:**
- Ülke kodunu `+90` olarak önceden seç, yurt dışı numaralar için seçilebilir bırak
- Kullanıcı numarayı `0532...`, `532...`, `+90 532...` veya boşluklu yazabilir; hepsini kabul et ve sen düzelt. Hata vermek yerine biçimlendir.
- Yazarken `5XX XXX XX XX` biçiminde gruplandır
- Sayı klavyesi aç (web'de `type="tel"` ve `autocomplete="tel"`)

**Doğrulama kodu (OTP) ekranı:**
- Kodu tek bir alana yazdır (veya alanlar arasında yapıştırmayı destekle), genellikle 4-6 hane
- Otomatik doldurmayı aç. iOS'ta alanın içerik türünü tek kullanımlık kod (`oneTimeCode`) olarak işaretle: https://developer.apple.com/documentation/uikit/uitextcontenttype/onetimecode (İngilizce). Web'de `autocomplete="one-time-code"` kullan: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/autocomplete (İngilizce). Android'de SMS Retriever API, kullanıcıya kodu elle yazdırmadan ve ek izin istemeden doğrulama yapmaya izin verir; mesaj, uygulamayı tanıtan bir karma (hash) içermelidir: https://developers.google.com/identity/sms-retriever/overview (İngilizce). Kodu her durumda sunucuda doğrula.
- Kodun hangi numaraya gittiğini göster ve "Numarayı değiştir" bağlantısı ver
- "Kodu tekrar gönder" düğmesini bir geri sayımdan sonra aç; arka arkaya istekleri sınırla
- Kod gelmezse alternatif yol: sesli arama, e-posta veya bir süre sonra tekrar deneme

**SMS sağlayıcısı ve maliyet:** Türkiye'de doğrulama SMS'i için Netgsm, İleti Merkezi, Verimor, Mutlucell gibi yerel sağlayıcılar kullanılır (liste: `tools/TURKIYE.md`, "SMS ve WhatsApp" bölümü). Gönderici adı (başlık) onayını ve fiyatlandırmayı sağlayıcıdan teyit et. Her SMS para demektir: kötü niyetli toplu kod istekleri (SMS pompalama) faturayı şişirebilir. Numara, cihaz ve IP başına gönderim sınırı koy ve olağandışı artışı izle.

**Doğrulama SMS'i ve ticari ileti:** Doğrulama kodu SMS'i genel olarak bilgilendirme iletisidir. İçine kampanya, indirim kodu veya tanıtım eklersen ticari iletiye dönüşür ve önceden onay ile İYS kontrolü gerekir. Kod mesajını yalnız kod ve gerekli bilgiyle sınırlı tut. İYS'nin açıklamasına göre ret veren kişiye de tek seferlik doğrulama kodları gitmeye devam eder; ret yalnız tanıtım iletileri içindir (bu bir İYS açıklamasıdır, bağlayıcı mevzuat değildir). Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` bölüm 5. Hukuki tavsiye değildir. Kampanya SMS'i ve WhatsApp akışları için `pazarlama:sms-ve-whatsapp`.

### e-Devlet ile giriş

Türk kullanıcı, özel bir uygulamada veya e-ticaret sitesinde "e-Devlet ile giriş" seçeneği beklemez; bu, kamu hizmetlerinde kullanılan bir kimlik doğrulama yoludur. Kayıt akışını bu beklenti üzerine kurma. Kimlik doğrulaması gerçekten gereken bir ürün geliştiriyorsan (ör. düzenlemeye tabi bir sektör), hangi yolların özel uygulamalara açık olduğunu resmî kaynaktan ve bir hukukçudan teyit et.

### T.C. kimlik numarası

Kayıtta T.C. kimlik numarası isteme. Kullanıcı bunu fazla ve riskli bir veri olarak görür ve formu bırakır; işletme için de saklaması sorumluluk gerektiren bir veridir. Yalnız bir yasal yükümlülük gerektiriyorsa iste, o zaman da kayıtta değil, gerektiği adımda (ör. ödeme, fatura, kimlik doğrulama) ve nedenini yazarak. Neyin zorunlu olduğunu mali müşavirine veya hukukçuna teyit ettir. KVKK'nın genel ilkelerine göre kişisel veri, işlendiği amaçla bağlantılı, sınırlı ve ölçülü olmalıdır; formdaki her alan, aydınlatma metninde yazdığın bir amaca dayanmalı. Ayrıntı (genel ilkeler ve aydınlatma): `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`. Hukuki tavsiye değildir.

### Şirket / kurum
- Mümkünse ertele
- Yazarken öneri sun
- Kurumsal e-posta alan adından çıkar (gmail, hotmail, yandex gibi genel alan adlarında çıkarma)
- Vergi numarasını ve vergi dairesini kayıtta değil, ilk fatura anında iste

### Kullanım amacı / rol soruları
- Mümkünse ilk kullanıma ertele (`pazarlama:ilk-kullanim`)
- Kayıtta gerekiyorsa tek soruyla sınırla
- Seçenekleri kademeli göster (hepsini birden açma)

---

## Kayıt formunda KVKK ve ticari ileti onayı

Kayıt formu çoğu zaman işletmenin ilk kişisel veri topladığı yerdir. Kısa özet:

- **Aydınlatma ve açık rıza ayrı şeylerdir.** Aydınlatma metni, veriyi toplarken bilgi vermek içindir ve formda ayrı bir bağlantı olarak durur. Açık rıza gerekiyorsa ayrı, boş başlayan bir kutuyla alınır. "Aydınlatma metnini okudum, onaylıyorum" diye tek kutuda birleştirme ve kutuyu önceden işaretleme.
- **Ticari ileti onayı kendi kutusudur.** Kampanya e-postası veya SMS'i için onay; KVKK metninden ve üyelik sözleşmesinden ayrı, işaretsiz bir kutudur. Üyelik veya satın alma bu onaya bağlanamaz: "Kampanyaları almayı kabul etmeden kaydolamazsın" kurgusu kurma.
- **Az alan, az risk.** Kullanmayacağın veriyi toplama; telefonu, doğum tarihini, T.C. kimlik numarasını "belki lazım olur" diye isteme.

Sade bir kayıt formunun alt kısmı ("sen" hitabıyla):

```
[Hesap oluştur]

[ ] Kampanya ve yeniliklerden e-posta ile haberdar olmak istiyorum.
    (İsteğe bağlı. İstediğin zaman vazgeçebilirsin.)

Hesap oluşturarak Üyelik Sözleşmesi'ni kabul etmiş olursun.
Kişisel verilerinin nasıl işlendiğini Aydınlatma Metni'nde bulabilirsin.
```

Kullanım koşullarının kutuyla mı, düğme üzerindeki bir cümleyle mi kabul ettirileceği ve onay kutusunun tam metni ürüne göre değişir; metni hukukçuna kontrol ettir. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` ve `references/iys-ticari-ileti.md`. Hukuki tavsiye değildir.

---

## Deneme başlatma: kart istemeli mi?

Kart istemek, kayda sürtünme ekler ve denemeye kimin girdiğini değiştirir. Karar, kayıt sayısına değil ziyaretçiden ücretli müşteriye dönüşüme göre verilir. Aktivasyon modelleri ve kart isteme ödünleşimi için bkz. `pazarlama:ilk-kullanim` (`references/aktivasyon-modelleri.md`), deneme süresi ve paket kararları için `pazarlama:fiyatlandirma`.

**Kart istiyorsan kayıt akışında:**
- Kart adımını kayıt formuna gömme; önce hesap oluşsun, kart sonraki ve açıkça adlandırılmış adım olsun. Kartta takılan kullanıcı en azından hesabıyla geri dönebilir.
- 3D Secure doğrulaması (bankanın SMS şifresi) bir adım daha ekler; bu adımdaki terki ayrıca ölç.
- Kart saklama ve tekrarlayan tahsilat için ödeme altyapısının (iyzico, PayTR, Param gibi) abonelik veya kart saklama ürününü kullan.
- Kart alıp süre sonunda kendiliğinden ücretli plana geçiren bir kurguya "ücretsiz deneme" demek Reklam Kurulu kararlarında yanıltıcı bulundu. "Deneme" sözü yerine aboneliğin baştan başladığını söyleyen dil kullan ("İlk 14 gün ücretsiz, sonra aylık [fiyat] TL, istediğin an iptal"); fiyatı, ücretli dönemin başlangıcını ve iptal yolunu kart alanının hemen yanında yaz, plan seçimini önceden işaretli getirme (`references/tuketici-ve-abonelik.md` bölüm 12).

Kartlı denemede otomatik yenileme, yenileme öncesi onay ve iptalin kayıt kadar kolay olması kurallara bağlıdır. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`. Hukuki tavsiye değildir. Mobil uygulamada mağaza üzerinden başlayan denemeler ve abonelik ekranı için `pazarlama:odeme-duvari`.

**Kart istemiyorsan:** "Kart bilgisi gerekmez" ifadesini düğmenin yakınına koy. Birçok kullanıcı yalnız denemek için kart vermeye çekinir; bu cümle o çekinceyi baştan giderir.

---

## Tek adım mı, çok adım mı?

### Tek adım şu durumlarda iyi çalışır:
- 3 veya daha az alan
- Basit B2C ürünler
- Niyeti yüksek ziyaretçiler (reklamdan, bekleme listesinden gelenler)

### Çok adım şu durumlarda iyi çalışır:
- 3-4'ten fazla alan gerekiyorsa
- Segmentasyon gerektiren karmaşık B2B ürünler
- Farklı türde bilgi toplanması gerekiyorsa

### Çok adımlı akışta iyi uygulamalar
- İlerleme göstergesi
- Kolay sorularla başla (e-posta, ad)
- Zor soruları sona koy (kullanıcı kendini işe bağladıktan sonra)
- Her adım birkaç saniyede bitecekmiş gibi hissettirsin
- Geri dönmeye izin ver
- İlerlemeyi kaydet (sayfa yenilenince veri kaybolmasın)

**Kademeli bağlılık kalıbı:**
1. Yalnız e-posta veya telefon (en düşük eşik)
2. Şifre veya doğrulama kodu + ad
3. Kişiselleştirme soruları (isteğe bağlı)

---

## Güven ve sürtünme

### Form düzeyinde
- "Kart bilgisi gerekmez" (doğruysa)
- "Ücretsiz plan" veya "14 gün ücretsiz deneme" (yalnız kartsız denemede; kartla otomatik ücretli plana geçiyorsa "İlk 14 gün ücretsiz, sonra aylık [fiyat] TL")
- Gizlilik notu: "E-posta adresini kimseyle paylaşmayız"
- Gerekiyorsa güvenlik rozeti
- Forma yakın bir müşteri yorumu veya kullanıcı sayısı; uygulamada mağaza puanı. Yorum ve sayıların gerçek olması gerekir (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`).

### Hata yönetimi
- Yalnız gönderirken değil, alan alan anlık denetim
- Somut hata metni ("Bu e-posta ile zaten bir hesap var" + giriş veya şifre sıfırlama bağlantısı)
- Hata olunca formu temizleme
- İmleci sorunlu alana götür

### Mikro metin
- Yer tutucu metin (placeholder): Etiket olarak değil, örnek olarak kullan
- Etiketler: Her zaman görünür kalsın. Yer tutucu yazmaya başlayınca kaybolur ve kullanıcı neyi doldurduğunu unutur.
- Yardım metni: Yalnız gerektiğinde, alanın hemen yanında

Sen ve siz hitabıyla Türkçe etiket, düğme, hata, doğrulama kodu ve onay kutusu metinleri: [references/turkce-form-metinleri.md](references/turkce-form-metinleri.md).

---

## Mobilde kayıt

- Büyük dokunma alanları (en az 44 piksel yükseklik)
- Alana uygun klavye (e-posta, telefon, sayı)
- Otomatik doldurma desteği (ad, e-posta, telefon, doğrulama kodu)
- Yazmayı azalt (sosyal giriş, önceden doldurma)
- Tek sütun düzen
- Ekranın altına sabitlenmiş eylem düğmesi
- Gerçek cihazlarda test et; yalnız üst segment iPhone'da değil, orta ve alt segment Android telefonlarda da dene

---

## Gönderdikten sonra

### Başarı ekranı
- Net onay
- Hemen bir sonraki adım (ilk kullanım burada başlar: `pazarlama:ilk-kullanim`)
- E-posta doğrulaması gerekiyorsa:
  - Ne yapılacağını söyle
  - Kolay "tekrar gönder" seçeneği
  - "Spam / Gereksiz klasörüne bak" hatırlatması
  - Yanlış yazılmışsa e-postayı değiştirme seçeneği

### Doğrulama akışları
- Doğrulamayı gerçekten gerekene kadar ertelemeyi düşün
- Şifre yerine e-postaya giriş bağlantısı
- Doğrulama beklerken ürünü gezmeye izin ver
- Doğrulama yarım kalırsa net bir hatırlatma

Doğrulama e-postası bilgilendirme iletisidir; içine kampanya koyma. E-posta akışlarının yazımı için `pazarlama:eposta-akislari`.

### Hesap silme de kayıt akışının parçasıdır
Hesap açtıran bir mobil uygulama, hesap silmeyi de sunmak zorundadır:
- **App Store:** Uygulama hesap oluşturmayı destekliyorsa hesap silmeyi uygulamanın içinden de sunmalıdır. Hesaba dayalı önemli özellikler yoksa kullanıcının girişsiz kullanmasına izin verilmelidir. Kaynak: https://developer.apple.com/app-store/review/guidelines/#5.1.1 (İngilizce)
- **Google Play:** Hesap oluşturmaya izin veren uygulama, uygulama içinde hesap ve ilişkili verileri silme yolu ve kullanıcının uygulamaya dönmeden silme talep edebileceği bir web bağlantısı sunmalıdır. Kaynak: https://support.google.com/googleplay/android-developer/answer/13327111 (İngilizce)

---

## Ölçüm

### Ana ölçütler
- Form başlama oranı (sayfaya gelen → doldurmaya başlayan)
- Form tamamlama oranı (başlayan → gönderen)
- Alan bazında terk (hangi alan kaybettiriyor)
- Tamamlama süresi
- Alan bazında hata oranı
- Mobil ve masaüstünde tamamlama
- Telefonla kayıtta: kod gönderilen → kodu doğrulayan oranı, tekrar gönderme oranı, kodun ulaşma süresi
- Kartlı denemede: kart adımına gelen → kartı tamamlayan, 3D Secure'da terk

### Neyi izle
- Her alan etkileşimi (odaklanma, çıkma, hata)
- Çok adımlı akışta adım geçişleri
- Sosyal giriş / e-posta / telefon kaydı oranı
- Adımlar arası süre

---

## Çıktı biçimi

### Denetim bulguları
Her sorun için:
- **Sorun**: Ne yanlış
- **Etki**: Neden önemli (mümkünse tahmini etkiyle)
- **Çözüm**: Somut öneri
- **Öncelik**: Yüksek / Orta / Düşük

### Önerilen değişiklikler
Şu sırayla:
1. Hızlı kazanımlar (aynı gün düzeltilebilenler)
2. Etkisi büyük değişiklikler (bir haftalık iş)
3. Test hipotezleri (A/B testi yapılacaklar)

### Form yeniden tasarımı (istenirse)
- Gerekçesiyle önerilen alan seti
- Alan sırası
- Etiket, yer tutucu, düğme ve hata metinleri (bağlam dosyasındaki hitapla)
- Onay kutuları ve aydınlatma bağlantısının yeri
- Görsel düzen önerileri

---

## Sık görülen kayıt akışları

### B2B SaaS denemesi (ör. ön muhasebe, pazaryeri satıcı aracı)
1. E-posta + şifre (veya Google / Microsoft ile giriş)
2. Ad soyad + şirket adı (isteğe bağlı: rol)
3. → İlk kullanım akışı (vergi numarası, e-Fatura bağlantısı, pazaryeri API anahtarı buraya, kayda değil)

### B2C mobil uygulama
1. Telefon + SMS kodu, veya Google / Apple ile giriş
2. → Ürün deneyimi
3. Profil sonra tamamlanır

### Bekleme listesi / erken erişim
1. Yalnız e-posta
2. İsteğe bağlı: rol veya kullanım amacı sorusu
3. → Bekleme listesi onayı

### E-ticaret sitesinde üyelik
1. Varsayılan yol misafir alışveriş
2. Üyelik, siparişten sonra isteğe bağlı ("Bilgilerini kaydedelim mi? Sadece şifre belirle")
3. VEYA tek tıkla sosyal giriş

Pazaryerlerinde kayıtlı hesabıyla tek tıkla alışverişe alışmış kullanıcı, yeni bir sitedeki üyelik formunu fazladan iş olarak görür. Ödemeden önce zorunlu üyelik, sepet terkinin bilinen nedenlerinden biridir; terki ödeme adımında ayrıca ölç.

---

## Deney fikirleri

### Form tasarımı

**Düzen ve yapı**
- Tek adım mı, çok adım mı
- Çok adımda ilerleme çubuğu olsun mu
- Tek sütun mu, iki sütun mu
- Sayfaya gömülü form mu, ayrı kayıt sayfası mı

**Alanlar**
- Yalnız asgari alanlar (e-posta + şifre)
- Telefon alanını ekle veya kaldır
- Tek "Ad soyad" alanı mı, ayrı "Ad" / "Soyad" mı
- Şirket alanını ekle veya kaldır
- Zorunlu / isteğe bağlı dengesi

**Giriş seçenekleri**
- Google, Apple, Microsoft, GitHub, LinkedIn ile giriş ekle (kitleye göre)
- Sosyal giriş mi öne çıksın, e-posta formu mu
- Telefonla kayıt mı, e-postayla kayıt mı ana yol olsun
- Yalnız sosyal giriş mi, sosyal giriş + e-posta mı

**Görsel**
- Düğme rengi ve boyutu
- Düz arka plan mı, ürün görseli mi
- Kart içinde form mu, sade form mu

### Metin ve mesaj

**Başlık ve düğme**
- Formun üstündeki başlık
- Düğme metni: "Hesap oluştur", "Ücretsiz denemeyi başlat" (kartsız denemede), "Hemen başla"
- Düğmede deneme süresini belirtmek
- Form başlığında değer önerisinin vurgusu

**Mikro metin**
- Etiketler: kısa mı, açıklayıcı mı
- Yer tutucu metinler
- Hata metinlerinin açıklığı ve tonu
- Şifre kurallarını başta mı, hatada mı göstermek

**Güven öğeleri**
- Forma yakın sosyal kanıt
- Güvenlik rozetleri
- "Kart bilgisi gerekmez" ifadesi
- Gizlilik güvencesi metni

### Deneme ve bağlılık

**Deneme biçimi**
- Kart istenen ve istenmeyen deneme
- Deneme süresi (7, 14, 30 gün)
- Ücretsiz plan mı, ücretsiz deneme mi
- Sınırlı özellikli deneme mi, tam erişim mi

**Sürtünme noktaları**
- E-posta doğrulaması zorunlu / ertelenmiş / kaldırılmış
- CAPTCHA'nın tamamlamaya etkisi
- Telefon doğrulaması yalnız riskli hesaplarda mı, herkese mi

Kullanım koşullarının kabul biçimini (kutu mu, düğme altı cümle mi) dönüşüm için A/B testine sokmadan önce hukukçuna sor; aydınlatma ve ticari ileti onayı ise deney konusu değildir, yalnız sunuluş biçimi sadeleştirilir.

### Gönderdikten sonra
- Kayıt sonrası sonraki adım mesajı
- Ürüne anında erişim mi, önce e-posta doğrulaması mı
- Kayıt verisine göre kişiselleştirilmiş karşılama
- Kayıttan sonra otomatik giriş mi, tekrar giriş mi

Test tasarımı ve örneklem büyüklüğü için `pazarlama:ab-testi`.

---

## Bu işe özel sorular

1. Bugünkü kayıt tamamlama oranın ne?
2. Alan bazında terk verin var mı?
3. Kullanıcı ürünü kullanmadan önce hangi veri gerçekten gerekli?
4. Yasal veya sektörel bir doğrulama zorunluluğu var mı?
5. Kayıttan hemen sonra ne oluyor?
6. Web mi, mobil uygulama mı? Telefonla kayıt var mı, varsa SMS kodu ne kadar sürede ulaşıyor?
7. Marka sesi sen mi, siz mi?

---

## Zenginleştirme ve satış destekli yönlendirme

Kayıt, satış ekibine devir için şirket verisiyle zenginleştirilecekse `pazarlama:gelir-operasyonlari` → `references/gelen-lead-yonlendirme.md` rehberini kullan (KVKK ve İYS notlarıyla Türkçe). Hesap açılışını zenginleştirme verisinin gelmesine bağlama: zaman aşımı veya belirsiz bir şirket eşleşmesi, kaydın sessizce reddedilmesine dönüşmemeli.

## İlgili skill'ler

- **`pazarlama:ilk-kullanim`**: Kayıttan sonra olanlar, aktivasyon, kart isteme ödünleşimi
- **`pazarlama:donusum-optimizasyonu`**: Hesap açmayan formlar ve kayıt sayfasına gelen açılış sayfası
- **`pazarlama:ab-testi`**: Kayıt akışı değişikliklerini test etmek
- **`pazarlama:odeme-duvari`**: Mobil uygulamada abonelik ekranı ve mağaza üzerinden deneme
- **`pazarlama:fiyatlandirma`**: Deneme süresi, ücretsiz plan ve paket kararları
- **`pazarlama:eposta-akislari`**: Doğrulama ve hoş geldin e-postaları
- **`pazarlama:sms-ve-whatsapp`**: SMS ve WhatsApp ile kampanya akışları
- **`pazarlama:pazarlama-mevzuati`**: KVKK aydınlatma ve açık rıza, İYS ve ticari ileti, kartlı deneme ve abonelik kuralları
- **`pazarlama:urun-pazarlama`**: Bağlam dosyası ve hitap kararı

## Uyarlama notları

Evrensel bölümler (ilkeler, alan alan iyileştirme, tek/çok adım, güven ve hata yönetimi, mobil, gönderim sonrası, ölçüm, çıktı biçimi, akış kalıpları, deney fikirleri, sorular, zenginleştirme) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu; telefon alanı Türkiye'ye göre genişletilip telefonla kayıt ve SMS doğrulama bölümü (+90 biçimi, otomatik doldurma için resmî Apple/Google/MDN belgeleri, Türk SMS sağlayıcıları, SMS pompalama) eklendi; sosyal girişe App Store giriş hizmetleri kuralı, gönderim sonrasına hesap silme kuralları (resmî belgelerle) eklendi; e-Devlet ile giriş ve T.C. kimlik numarası notları, kayıt formunda KVKK/İYS bölümü, kartlı deneme bölümü (iyzico/PayTR/Param, 3D Secure) ve e-ticaret üyeliğinde misafir alışveriş notu eklendi; "koşulları kabul kutusu" deneyi hukukçu notuyla değiştirildi; mevzuat noktaları `pazarlama:pazarlama-mevzuati` skill'ine bağlandı; yeni `references/turkce-form-metinleri.md` eklendi; zenginleştirme ve satışa devir için orijinal paketin İngilizce gelen lead yönlendirme rehberi yerine Türkçe `pazarlama:gelir-operasyonlari` → `references/gelen-lead-yonlendirme.md` bağlandı; `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — signup v2.0.3 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
