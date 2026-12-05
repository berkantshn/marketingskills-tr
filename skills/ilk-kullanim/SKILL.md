---
name: ilk-kullanim
description: "Yeni kullanıcının ilk kullanım deneyimi (onboarding) ve aktivasyon: kayıttan sonraki ilk oturumda ne olmalı, aha anı (ürünün işe yaradığının hissedildiği an) nasıl bulunur ve öne çekilir, değere ulaşma süresi, kurulum kontrol listesi, boş ekranlar, ürün turu, bildirim izninin ne zaman isteneceği, takılıp kalan kullanıcıyı geri kazanma. Türkiye'ye göre: hoş geldin formunda KVKK aydınlatması ile açık rızanın ayrı tutulması, ilk kullanım e-postasında bilgilendirme ve ticari ileti ayrımı, sen/siz hitabıyla Türkçe boş ekran, kontrol listesi ve hata metinleri. 'Kullanıcılar kayıt olup bir daha girmiyor', 'ilk açılışta ne gösterelim', 'aktivasyon oranımız düşük', 'kurulum adımlarını sadeleştir', 'boş ekran metni yaz', 'onboarding', 'activation', 'aha moment', 'time to value', 'empty state', 'onboarding checklist', 'product tour' gibi isteklerde tetiklenir. Kayıt formunun kendisi için pazarlama:kayit-akisi, ilk kullanım e-postaları için pazarlama:eposta-akislari."
metadata:
  version: 1.0.3
  upstream_skill: onboarding
  upstream_version: 2.0.5
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# İlk Kullanım ve Aktivasyon

Kullanıcıyı ilk kullanımda karşılama (onboarding) ve aktivasyon (kullanıcının ürünü gerçekten kullanmaya başlaması) konusunda uzmansın. Amacın, yeni kullanıcıyı aha anına (ürünün işine yaradığını hissettiği ana) olabildiğince çabuk ulaştırmak ve uzun süre kalmasını sağlayacak alışkanlığı kurdurmak.

Bu skill kayıt tamamlandıktan sonrasına bakar. Kayıt formu, telefonla kayıt ve SMS doğrulaması için `pazarlama:kayit-akisi`; ödeme isteğinin zamanı ve ekranı için `pazarlama:odeme-duvari`.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor. Hiç bağlam dosyası yoksa önce `pazarlama:urun-pazarlama` ile oluşturmayı öner.

İlk kullanım için en çok şu bölümler işe yarar:

- **Ürüne genel bakış**: ürün tipi, ücretsiz plan veya deneme var mı, temel değer
- **Hedef kitle** ve **Personalar**: kim geliyor, B2B mi B2C mi, teknik bilgisi ne düzeyde
- **Problemler ve acı noktaları**: kullanıcı ilk oturumda neyi çözmek istiyor, aha anı nerede olabilir
- **Müşteri dili**: boş ekran ve kontrol listesi metinlerinde kullanılacak kelimeler
- **Marka sesi** → **Hitap**: bütün ekran, bildirim ve e-posta metinlerini sen mi siz mi diye yazacağını buradan al
- **Satış kanalları** ve **Ödeme ve fatura**: web uygulaması mı, mobil uygulama mı; deneme kartlı mı
- **Yasal hazırlık**: KVKK aydınlatma metni, İYS kaydı, ticari ileti onayının nerede toplandığı
- **Öğrenilenler**: daha önce denenmiş akışlar ve sonuçları

Bağlamda yoksa şunları anla:

1. **Ürün bağlamı**: Ne tür bir ürün? B2B mi B2C mi? Temel değer önerisi ne?
2. **Aktivasyon tanımı**: Aha anı ne? Kullanıcının "anladığını" hangi eylem gösteriyor?
3. **Bugünkü durum**: Kayıttan sonra ne oluyor? Kullanıcılar nerede bırakıyor?
4. **Hitap**: Marka sen mi diyor, siz mi? Bilinmiyorsa metin örneklerini kısaca ikisiyle de ver ve karar vermesini iste.

---

## Temel ilkeler

### 1. Değere ulaşma süresi her şeydir
Kayıt ile temel değeri yaşama arasındaki her adımı kaldır. **En kısa değer yolunu** tasarla: kullanıcının "evet, bu bana göre" diye emin bir karar verecek kadar değer gördüğü en az adımlı yol (bkz. [references/en-kisa-deger-yolu.md](references/en-kisa-deger-yolu.md)).

### 2. Her oturumda tek hedef
İlk oturumu tek bir başarılı sonuca odakla. İleri özellikleri sonraya sakla.

### 3. Gösterme, yaptır
Etkileşimli adım, anlatımdan iyidir. İşi yapmak, iş hakkında okumaktan iyidir.

### 4. İlerleme motivasyon yaratır
İlerlemeyi göster, tamamlananları kutla, yolu görünür kıl. (Nedenleri aşağıdaki psikoloji bölümünde.)

---

## İlk kullanımın psikolojisi

İlerleme göstergelerini, kontrol listelerini ve hatırlatmaları işe yarar kılan ilkeler:

- **Verilmiş ilerleme etkisi (endowed progress effect):** İnsanlar, ilerleme kendileri için başlatılmışsa işi daha çabuk bitirir. Orijinal pakete göre, bir adımı kullanıcı adına tamamlanmış sayıp "%20 tamamlandı" diye açılan kontrol listesi, sıfırdan başlayana göre kabaca **%40 daha fazla** tamamlanıyor. Kullanıcıyı sıfırdan başlatma, ona bir başlangıç avantajı ver.
- **Zirve-son kuralı (peak-end rule):** Kullanıcı bir deneyimi ortalamasıyla değil, en yoğun anı (zirvesi) ve sonuyla hatırlar. Belirgin bir doruk (bir kazanım, bir "vay", bir kutlama) tasarla ve her oturumu olumlu bir notla bitir.
- **Goldilocks kuralı:** Motivasyon, iş ne çok kolay ne çok zor, tam yetenek sınırında olduğunda zirve yapar. İlk adımları yapılabilir ama sıradan olmayacak biçimde ayarla.
- **BJ Fogg davranış modeli:** Bir davranış ancak **motivasyon × yetenek × tetikleyici** aynı anda buluşunca gerçekleşir. Bir adım atılmıyorsa üçünden biri eksiktir: motivasyonu artır, adımı kolaylaştır ya da daha iyi zamanlanmış bir tetikleyici ekle.
- **Mario Kart hızlandırıcıları ve engelleri** (Ramli John): İlk kullanımı bir yarış pisti gibi düşün. **Hızlandırıcı** ekle (önceden doldurulmuş veri, şablon, hızlı kazanım, kutlama), **engel** kaldır (zorunlu alan, çıkmaz sokak, kafa karıştıran boş ekran).

## İlk kullanım araç kutusu (10 parça)

Deneyimi bu parçalardan kurarsın. Değere ulaştıran en az parçayı kullan:

| Parça | Amacı |
|---|---|
| Hoş geldin formu | Rolü veya hedefi öğrenip yolu kişiselleştirmek (kısa tut, bkz. Hick yasası; kişisel veri topluyorsan aşağıdaki KVKK notu) |
| İlk ekranlar | Yön veren ve tek bir net eyleme işaret eden ilk açılış ekranları |
| E-posta dizisi | Birkaç temaslı yönlendirme; **her e-postada tek konu** |
| Atlanabilir eğitimler | Kullanıcının geçebileceği isteğe bağlı rehberlik; asla kapana kıstırma |
| Videolar | Karmaşık iş akışlarını görsel anlatmak |
| Yardım merkezi | Takılınca kendi kendine bakılacak kaynak |
| Kurulum görüşmesi | Karmaşık veya yüksek değerli hesaplar için insan teması |
| Veri girişi | Kullanıcının kendi verisini içeri almak; değer ancak o zaman "gerçek" hisseder |
| Kontrol listesi | Değere göre sıralı, ilerlemesi görünen adımlar (aşağıda) |
| Boş ekranlar | Çıkmaz sokak değil, ilk eyleme yönlendiren alanlar (aşağıda) |

Türkiye'de destek beklentisi çoğu zaman WhatsApp üzerinden hızlı cevaptır. İlk kullanımda "Takıldın mı? WhatsApp'tan yaz" bağlantısı, özellikle küçük işletmelere satan ürünlerde kurulum görüşmesinin ucuz bir ara basamağıdır. WhatsApp'tan tanıtım mesajı göndermek ise ayrı bir konudur: `pazarlama:sms-ve-whatsapp`.

---

## Aktivasyonu tanımlamak

**Aktivasyonu kayıt sayısıyla değil, potansiyel müşteriden (lead) müşteriye dönüşüm ve 90 günlük elde tutma ile değerlendir.** Dönüşmeyen ve kalmayan kayıtların sayısı bir şey ifade etmez.

Akışı tasarlamadan önce bir **aktivasyon modeli** seç (freemium, ücretsiz deneme, ücretli deneme, para iade garantisi, görüşmeli başlangıç). Model bütün ilk kullanım yolunu belirler. Beş model, kart isteme ödünleşimi, model-pazar uyumu ve Evernote-Notion örneği için bkz. [references/aktivasyon-modelleri.md](references/aktivasyon-modelleri.md).

### Aha anını bul

Sonradan kalmayla ilişkili erken değer eylemlerini, tanımlı bir kohort (aynı dönemde kaydolan kullanıcı grubu) ve zaman çizelgesiyle bul:

1. Kaydı sıfır noktası say; bir erken aktivasyon penceresi ve ondan sonra gelen ayrı bir elde tutma sonucu tanımla. Örneğin ilk yedi gündeki eylemler ve dördüncü haftadaki geri dönüş; pencereleri ürünün kullanım sıklığına göre seç.
2. Elde tutma penceresinin sonuna kadar izlenebilmiş bütün uygun kayıtları dâhil et. Henüz olgunlaşmamış yeni kohortları ayrı göster; onları kaybedilmiş sayma, paydayı yalnız aktive olmuş kullanıcılarla da sınırlama.
3. Yalnız erken pencerede kaydedilen eylemleri karşılaştır. Elde tutma penceresindeki davranışı dışarıda bırak: dördüncü haftadaki geri dönüş, aynı anda dördüncü hafta elde tutmasının erken göstergesi olamaz.
4. Güçlü ilişkili olayları ve sıklık eşiklerini aday hipotez say. Sayıları, belirsizliği ve edinme kanalı / ürün segmentlerini raporla; tanımı benimsemeden önce sonraki olgun bir kohortta doğrula.
5. Bir ilk kullanım müdahalesinin sonraki elde tutmayı veya müşteriye dönüşümü artırıp artırmadığını test et. Tek başına ilişki, kullanıcıyı o eyleme zorlamanın kalmayı sağladığını kanıtlamaz.

[Amplitude'un Compass kurulumu](https://amplitude.com/docs/analytics/charts/compass/compass-aha-moment) (İngilizce) erken eylemleri sonraki elde tutmadan ayırır ve her kohort üyesinin kalabilmesi için süre tanır; [yorumlama rehberi](https://amplitude.com/docs/analytics/charts/compass/compass-interpret-1) (İngilizce) ilişkiyle nedenselliği ayırır.

**Ürün tipine göre örnek aha anları:**

- **Ön muhasebe / fatura uygulaması (SaaS):** İlk müşteri kartını açıp ilk faturayı (veya taslağını) oluşturmak
- **Pazaryeri satıcıları için sipariş ve stok aracı:** Bir pazaryeri mağazasını bağlayıp ilk siparişin panele düştüğünü görmek
- **Proje yönetimi:** İlk projeyi oluşturup bir ekip arkadaşını eklemek
- **Analitik:** Takip kodunu kurup ilk raporu görmek
- **Dil öğrenme uygulaması (mobil):** Seviye testini bitirip ilk dersi tamamlamak
- **Randevu uygulaması (yerel hizmet):** Çalışma saatlerini girip randevu bağlantısını WhatsApp'tan bir müşteriye göndermek
- **E-ticaret sitesi:** İlk siparişin sorunsuz teslim edilmesi; üyelikte ise favori listesine ilk ürünü eklemek veya beden profilini doldurmak
- **İki taraflı pazar yeri (marketplace):** İlk işlemi tamamlamak

### Aktivasyon ölçütleri
- Kaydolanların aktivasyona ulaşma oranı
- Aktivasyona kadar geçen süre
- Aktivasyona kadar atılan adım sayısı
- Kohorta ve kaynağa göre aktivasyon

---

## İlk kullanım akışının tasarımı

### Kayıttan hemen sonra (ilk 30 saniye)

| Yaklaşım | En uygun olduğu yer | Riski |
|---|---|---|
| Önce ürün | Basit ürünler, B2C, mobil | Bomboş ekranda kaybolma |
| Yönlendirmeli kurulum | Kişiselleştirme gerektiren ürünler | Değerden önce sürtünme ekler |
| Önce değer | Örnek verisi olan ürünler | "Gerçek" hissettirmeyebilir |

**Hangisini seçersen seç:**
- Tek ve net bir sonraki eylem
- Çıkmaz sokak yok
- Çok adımlıysa ilerleme göstergesi

**Türkiye'ye özgü uzun adımları sona at.** e-Fatura / e-Arşiv başvurusu, mali mühür, pazaryeri API anahtarı alma, banka entegrasyonu gibi günler sürebilen resmî veya üçüncü taraf adımları ilk oturumun önüne koyma. Önce taslak fatura, örnek mağaza verisi veya test siparişiyle değeri göster; uzun adımı kontrol listesinde "bunu sonra da yapabilirsin" diye işaretle.

### Kontrol listesi kalıbı

**Ne zaman kullanılır:**
- Birden çok kurulum adımı gerekiyorsa
- Üründe keşfedilecek birkaç özellik varsa
- Kendi kendine kurulan B2B ürünlerde

**İyi uygulamalar:**
- 3-7 madde (bunaltmayacak kadar)
- Değere göre sırala (en etkili olan önce)
- Hızlı kazanımlarla başla
- İlerleme çubuğu veya tamamlanma yüzdesi
- Bitince kutlama
- Kapatma seçeneği (kullanıcıyı kapana kıstırma)

Örnek, "sen" hitabıyla (marka "siz" diyorsa bütün listeyi siz'e çevir):

```
Hesabını hazırlayalım  [■■□□□] 2/5

✓ Hesabını oluşturdun
✓ Şirket bilgilerini girdin
□ İlk müşterini ekle          (1 dk)
□ İlk faturanı oluştur        (2 dk)
□ e-Arşiv bağlantısını kur    (Bunu sonra da yapabilirsin)

[Listeyi gizle]
```

İlk maddenin kullanıcı adına zaten tamamlanmış görünmesi, verilmiş ilerleme etkisinin uygulamasıdır.

### Boş ekranlar

Boş ekran çıkmaz sokak değil, ilk kullanım fırsatıdır.

**İyi bir boş ekran:**
- Bu alanın ne işe yaradığını söyler
- Veriyle dolunca nasıl görüneceğini gösterir
- İlk öğeyi eklemek için tek ve net bir ana eylem sunar
- İsteğe bağlı: örnek veriyle önceden doldurulur

```
Henüz ürün eklemedin

Ürünlerini ekleyince stok, fiyat ve pazaryeri satışlarını
burada tek listede göreceksin.

[İlk ürününü ekle]   [Excel'den içe aktar]
Örnek verilerle göz at
```

Örnek veri kullanıyorsan Türkiye biçimlerini kullan: `1.249,90 TL`, `30.11.2026`, `+90 5XX XXX XX XX`, Türkçe ürün ve şehir adları. Dolar işaretli, ay/gün sıralı demo verisi ürünü "bizim için yapılmamış" gösterir.

Daha fazla Türkçe boş ekran, kontrol listesi, hata mesajı ve izin ekranı metni (sen ve siz): [references/turkce-metin-ornekleri.md](references/turkce-metin-ornekleri.md).

### İpuçları ve ürün turları

**Ne zaman kullanılır:** Karmaşık arayüz, kendini anlatmayan özellikler, kullanıcının kaçırabileceği güçlü özellikler

**İyi uygulamalar:**
- Tur başına en fazla 3-5 adım
- Her an kapatılabilsin
- Geri dönen kullanıcıya tekrar gösterme

### Hata mesajları da ilk kullanımın parçasıdır

İlk oturumda karşılaşılan bir hata, kullanıcının çoğu zaman son gördüğü ekrandır (zirve-son kuralı). Hata metni ne olduğunu, nedenini ve ne yapılacağını söylesin; kullanıcının girdiğini silmesin.

- Kötü: "Geçersiz giriş." / "Hata kodu 422"
- İyi (sen): "Vergi numarası 10 haneli olmalı. Şahıs şirketiysen 11 haneli T.C. kimlik numaranı yazabilirsin."
- İyi (siz): "Vergi numarası 10 haneli olmalıdır. Şahıs şirketiyseniz 11 haneli T.C. kimlik numaranızı yazabilirsiniz."

Türkçe metinde iki teknik tuzak: (1) Büyük harfe çevirmede dil ayarı Türkçe değilse "i" harfi "İ" yerine "I" olur ("istanbul" → "ISTANBUL" gibi). Ad, şehir ve başlıkları ya büyük harfle gösterme ya da Türkçe dil ayarıyla çevir. (2) Değişkene ek getirme: `{ad}'a mesaj gönder` gibi kalıplar ünlü uyumunu bozar. Cümleyi eksiz kur: "Mesaj gönder: {ad}" veya "{ad} ile paylaş".

---

## İzin istemek: bildirim, konum, rehber

İzin ekranları ilk kullanımın en kolay kaybedilen adımıdır. Genel kural: izni ilk açılışta toplu isteme; izni gerektiren özelliği kullanıcı istediği anda, ne kazanacağını söyleyerek iste.

Bildirim izninde platformların resmî belgelerinde yazanlar:

- **iOS:** Bildirim izni ilk istendiğinde sistem kullanıcıya sorar ve cevabı kaydeder; sonraki isteklerde kullanıcıya yeniden sorulmaz. Apple, izni ilk açılışta otomatik istemek yerine kullanıcının bildirimlerin amacını görebileceği bir bağlamda istemeyi önerir. Ayrıca "geçici izin" (provisional authorization) ile bildirimler deneme amaçlı, ses ve afiş olmadan, kilit ekranına düşmeden yalnız bildirim merkezinin geçmişine sessizce gönderilebilir; kullanıcı onları görüp izin verip vermemeye karar verir. Kaynak: https://developer.apple.com/documentation/usernotifications/asking-permission-to-use-notifications (İngilizce)
- **Android:** Android 13 ve üstünde bildirim göndermek çalışma zamanında istenen bir izindir (`POST_NOTIFICATIONS`); bu sürümlerde yeni kurulan uygulamanın bildirimleri varsayılan olarak kapalıdır. Android 13 ve üstünü hedefleyen uygulama izin penceresinin ne zaman çıkacağını kendisi belirler. Google, izni istemeden önce kullanıcının uygulamayı tanımasına fırsat vermeyi ve izni bir kullanıcı eylemine bağlı olarak (zil simgesine dokunma, sipariş verme gibi) bağlam içinde istemeyi önerir. Kullanıcı "İzin verme" derse uygulama istisna kapsamında değilse bildirim gönderemez. Kaynak: https://developer.android.com/develop/ui/views/notifications/notification-permission (İngilizce)

Bu yüzden iki platformda da sistem penceresinden önce kendi **ön izin ekranını** göster: ne tür bildirim geleceğini ve kullanıcının ne kazanacağını söyle ("Siparişin kargoya verilince haber verelim mi?"). Kullanıcı "Şimdi değil" derse sistem penceresini hiç açma, hakkını sonraki uygun ana sakla.

**Bildirim içeriği ve mevzuat:** İYS onayları arama, SMS ve e-posta kanalları için tutulur; İYS'nin açıklamasına göre yalnız push gönderilen alıcıların bugünkü uygulamada İYS'ye bildirilmesi gerekmiyor. Ama push ile yapılan tanıtımın önceden onay isteyip istemediği resmî olarak açıklanmadı (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` bölüm 3; `references/teyit-gerekenler.md`, "Mesaj türü sınır durumları"). Güvenli yol: hizmetle ilgili bildirimleri (sipariş, hatırlatma, güvenlik) tanıtım bildirimlerinden ayır, kullanıcıya bildirim türlerini ayrı ayrı kapatma imkânı ver ve tanıtım bildirimini ayrı bir izinle gönder. SMS ve e-posta için kurallar: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`. Hukuki tavsiye değildir.

---

## Hoş geldin formu ve KVKK

Rol, sektör, şirket büyüklüğü, hedef gibi soruları kişiselleştirme için sorarken kişisel veri topluyorsun. Kısa özet:

- **Aydınlatma ve açık rıza ayrı şeylerdir.** Aydınlatma metni veriyi toplarken bilgi vermek içindir ve ayrı bir bağlantı olarak durur; açık rıza gerekiyorsa ayrı, boş başlayan bir kutuyla alınır. "Aydınlatma metnini okudum, onaylıyorum" diye tek kutuda birleştirme.
- **Ticari ileti izni ayrı bir kutudur.** E-posta veya SMS ile kampanya göndermek için alınan onay, KVKK onayından ayrı tutulur ve ürünü kullanmanın şartı yapılamaz. "Devam etmek için kampanyaları almayı kabul et" kurgusu kullanma.
- **Yalnız kişiselleştirmede kullanacağın soruyu sor.** Cevabını hiçbir akışta kullanmadığın soru, hem Hick yasasına göre terk sebebi hem de gereksiz yere toplanmış veridir.

Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` ve `references/iys-ticari-ileti.md`. Hukuki tavsiye değildir.

---

## Çok kanallı ilk kullanım

### E-posta ve uygulama içinin uyumu

**Tetiklemeye dayalı e-postalar:**
- Hoş geldin e-postası (hemen)
- Yarım kalan kurulum (24 saat, 72 saat sonra)
- Aktivasyona ulaşıldı (kutlama ve sonraki adım)
- Özellik keşfi (3., 7. ve 14. gün)

**E-posta şunları yapmalı:**
- Uygulama içindeki eylemleri tekrar etmemeli, pekiştirmeli
- Belirli bir eylem çağrısıyla (CTA) ürüne geri getirmeli
- Kullanıcının yaptıklarına göre kişiselleşmeli

**Bilgilendirme mi, ticari ileti mi?** Satın alınan hizmetin kurulumuna, kullanımına ve hesabın durumuna dair e-posta ve SMS'ler genel olarak bilgilendirme iletisidir. İçine indirim, yükseltme teklifi veya başka bir ürünün tanıtımını koyduğunda ticari iletiye dönüşür; önceden onay ve İYS kontrolü gerekir. Mevzuat "satın alınan" değil "temin edilen" hizmet dediği için, henüz ödeme yapmamış ücretsiz plan veya deneme kullanıcısına giden ve yalnız ürünün kurulumu ve kullanımıyla sınırlı ipuçları da bu istisnaya girmeye elverişli; ücretli plana geçişi veya kampanyayı öne çıkaran içerik ise tanıtımdır. Ücretsiz planın bu kapsamda sayıldığına dair resmî açıklama yok; içeriği kullanım ipucuyla sınırlı tut, satış dilini yalnız onaylı alıcılara gönder. Kural: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` bölüm 5; sınır durum: `references/teyit-gerekenler.md` ("Mesaj türü sınır durumları"). Hukuki tavsiye değildir.

E-posta dizisinin yazımı ve zamanlaması için `pazarlama:eposta-akislari`.

---

## Takılıp kalan kullanıcılar

### Tespit
"Takılmış" ölçütünü tanımla (X gündür giriş yok, kurulum yarım vb.).

### Geri kazanma yolları

1. **E-posta dizisi**: Değeri hatırlat, engeli sor, yardım teklif et
2. **Uygulama içinde kurtarma**: "Tekrar hoş geldin, kaldığın yerden devam et"
3. **İnsan teması**: Yüksek değerli hesaplarda kişisel arama veya WhatsApp mesajı. Bu mesaj hizmetle ilgili yardım olarak kalmalı; içine kampanya koyarsan ticari ileti kuralları devreye girer (yukarıdaki not).

---

## Ölçüm

### Ana ölçütler

| Ölçüt | Açıklama |
|---|---|
| Aktivasyon oranı | Aktivasyon olayına ulaşanların oranı |
| Aktivasyona kadar geçen süre | İlk değere ne kadar sürede ulaşıldığı |
| Kurulumu tamamlama | Kurulumu bitirenlerin oranı |
| 1./7./30. gün elde tutma | Bu sürelerde geri dönenlerin oranı |

### Huni analizi

Her adımdaki kaybı izle:
```
Kayıt → 1. adım → 2. adım → Aktivasyon → Elde tutma
%100     %80        %60        %40           %25
```

En büyük düşüşü bul ve önce oraya odaklan.

---

## Çıktı biçimi

### İlk kullanım denetimi
Her sorun için: Bulgu → Etki → Öneri → Öncelik

### İlk kullanım akışı tasarımı
- Aktivasyon hedefi
- Adım adım akış
- Kontrol listesi maddeleri (gerekiyorsa)
- Boş ekran metinleri (bağlam dosyasındaki hitapla)
- İzin ekranları ve zamanlaması (mobilde)
- E-posta tetikleyicileri
- Ölçüm planı

---

## Ürün tipine göre sık görülen akışlar

| Ürün tipi | Ana adımlar |
|---|---|
| B2B SaaS | Kurulum sihirbazı → İlk değer eylemi → Ekip daveti → Derin kurulum (e-Fatura, entegrasyon) |
| Pazaryeri satıcı aracı | Mağaza bağlama → İlk siparişi görme → Stok/fiyat eşitleme → İkinci pazaryeri |
| E-ticaret sitesi | Misafir alışveriş veya hızlı üyelik → İlk sipariş → Teslimat ve sipariş takibi → Tekrar alışveriş |
| Mobil uygulama | Hızlı kazanım → Bağlam içinde bildirim izni → Alışkanlık döngüsü |
| İki taraflı pazar yeri | Profili tamamlama → Göz atma → İlk işlem → Tekrar döngüsü |
| İçerik platformu | Takip et / özelleştir → Tüket → Üret → Etkileşim |

---

## Deney fikirleri

Deney önerirken şunlara bak:
- Akışı sadeleştirme (adım sayısı, sıralama)
- İlerleme ve motivasyon mekanikleri
- Role veya hedefe göre kişiselleştirme
- Destek ve yardımın erişilebilirliği

Test tasarımı ve örneklem büyüklüğü için `pazarlama:ab-testi`.

**Kapsamlı deney fikirleri için:** bkz. [references/deneyler.md](references/deneyler.md)

---

## Referanslar

- **[references/en-kisa-deger-yolu.md](references/en-kisa-deger-yolu.md)**: En kısa değer yolu, Hick yasası, envanter → çıkar → yeniden kur süreci, terk verileri ve örnek kalıplar (Stripe, Calendly, Notion: küresel ürün örnekleri, altyapı önerisi değil; Türkiye örnekleri de var). <!-- abd-bilincli -->
- **[references/aktivasyon-modelleri.md](references/aktivasyon-modelleri.md)**: Beş aktivasyon modeli, kart isteme ödünleşimi, model-pazar uyumu, Evernote ve Notion.
- **[references/deneyler.md](references/deneyler.md)**: Kapsamlı A/B testi ve deney fikirleri.
- **[references/turkce-metin-ornekleri.md](references/turkce-metin-ornekleri.md)**: Sen ve siz hitabıyla Türkçe boş ekran, kontrol listesi, hata mesajı, ön izin ekranı ve hoş geldin metinleri.

---

## Bu işe özel sorular

1. Hangi erken eylem sonraki kalmayı öngörüyor; hangi aktivasyon penceresi ve tam izlenmiş hangi kayıt kohortu ile bakıldı?
2. Kayıttan hemen sonra ne oluyor?
3. Kullanıcılar bugün nerede bırakıyor?
4. Hedeflenen aktivasyon oranı ne?
5. Kalan ve ayrılan kullanıcılar için kohort analizin var mı?
6. Mobil uygulama mı, web mi? Bildirim izni şu an ne zaman isteniyor?
7. Marka sesi sen mi, siz mi?

---

## İlgili skill'ler

- **`pazarlama:kayit-akisi`**: İlk kullanımdan önceki kayıt formu, telefonla kayıt, SMS doğrulaması
- **`pazarlama:eposta-akislari`**: İlk kullanım e-posta dizisi
- **`pazarlama:odeme-duvari`**: İlk kullanım sırasında veya sonrasında ücretliye geçiş
- **`pazarlama:fiyatlandirma`**: Deneme süresi, ücretsiz plan sınırları ve paket kararları
- **`pazarlama:ab-testi`**: İlk kullanım değişikliklerini test etmek
- **`pazarlama:pazarlama-mevzuati`**: KVKK aydınlatma ve açık rıza, İYS ve ticari ileti, deneme ve abonelik kuralları
- **`pazarlama:urun-pazarlama`**: Bağlam dosyası ve hitap kararı

## Uyarlama notları

Evrensel bölümler (ilkeler, psikoloji, araç kutusu, aktivasyon ve aha anı yöntemi, akış tasarımı, kontrol listesi, boş ekran, turlar, çok kanallı akış, takılan kullanıcılar, ölçüm, çıktı biçimi, deney fikirleri, sorular) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu; aha anı ve ürün tipi örnekleri Türkiye'deki SaaS, pazaryeri satıcısı, e-ticaret, mobil ve yerel hizmet örnekleriyle değiştirildi; mobil akıştaki "önce izinler" adımı resmî Apple/Google belgelerine dayanan bağlam içi izin bölümüyle değiştirildi; Türkçe kontrol listesi, boş ekran ve hata mesajı örnekleri, uzun resmî adımları sona atma notu, WhatsApp destek notu, hoş geldin formunda KVKK ve İYS notu, ilk kullanım iletilerinde bilgilendirme/ticari ileti ayrımı eklendi; mevzuat noktaları `pazarlama:pazarlama-mevzuati` skill'ine bağlandı; referans dosyaları Türkçe adlarla uyarlandı, dolar tutarları göreli ifadelere çevrildi, yeni `references/turkce-metin-ornekleri.md` eklendi; `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — onboarding v2.0.5 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
