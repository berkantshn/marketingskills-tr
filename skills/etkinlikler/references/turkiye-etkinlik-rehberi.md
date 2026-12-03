# Türkiye Etkinlik Rehberi: Fuar Takvimi, Kayıt ve Stantta Veri, Fotoğraf, Çekiliş, Şablonlar

Bu dosya, etkinlik pazarlamasının Türkiye'ye özgü uygulama ayrıntılarını toplar. Mevzuat noktaları kısa özettir; ayrıntı ve kaynak `pazarlama:pazarlama-mevzuati` skill'indedir ve buradaki hiçbir metin hukuki tavsiye değildir. Örnek form metinlerini kendi aydınlatma metnine ve hukukçunun görüşüne göre uyarla.

## İçindekiler

1. Fuar ve etkinlik takvimi kaynakları
2. Kayıt formu: alanlar, aydınlatma, ticari ileti onayı
3. Stantta veri: QR form, kartvizit, yaka kartı tarama, organizatörün listesi
4. Hatırlatma ve takip iletileri
5. Fotoğraf, video ve kayıt
6. Çekiliş, hediye ve ücretli etkinlik
7. Türkçe şablonlar (sen/siz)
8. Açık sorular

## 1. Fuar ve etkinlik takvimi kaynakları

- **TOBB Fuar Takvimi:** TOBB Fuarlar Müdürlüğü yurt içi fuarların yıllık takvimini yayımlar ve yıl içinde günceller ([2027 takvimi](https://fuarlar.tobb.org.tr/FuarTakvimi/2027); [Fuarlar Müdürlüğü ana sayfası](https://fuarlar.tobb.org.tr/), 2026-12-01'de bakıldı). Takvimde fuar adı, başlangıç ve bitiş tarihi, konu, ürün ve hizmet grupları, tür (uluslararası, ulusal, mahalli; genel veya ihtisas), fuar yeri, şehir ve düzenleyici bulunur. Kendi sektörünün konu etiketleriyle süz, ardından her fuarın kendi resmî sitesine git.
- **Ticaret Bakanlığı, Fuarlar:** Destek kapsamına alınan sektörel nitelikli yurt içi fuarların ve yurt dışı fuarların listeleri, fuar mevzuatı ve fuar organizatörleri sayfaları Bakanlığın İhracat → Fuarlar bölümünde yayımlanır ([örnek sayfa](https://ticaret.gov.tr/ihracat/fuarlar/2017-2025-yillarinda-destek-kapsamina-alinan-sektorel-nitelikli-yurt-ici-fuarlar), 2026-12-01'de bakıldı). Destekten kimin, hangi koşulla ve ne kadar yararlanacağını bu skill söylemez; güncel mevzuattan ve ilgili kurumdan kontrol et.
- **Fuarın kendi sitesi ve düzenleyici:** Tarih, saat, salon planı, stant fiyatları, katılımcı firma kataloğu, ziyaretçi kaydı ve sponsorluk paketleri için tek güvenilir kaynak. Tarihler değişebilir; bu skill fuar tarihi vermez ve uydurmaz.
- **Diğer etkinlikler:** Sektör derneklerinin, ticaret ve sanayi odalarının, teknoparkların ve meslek kuruluşlarının etkinlik sayfaları; konferanslar için düzenleyicinin sitesi. Bir etkinliğin varlığını ve tarihini her zaman resmî sayfasından doğrula.

Takvimi `pazarlama:icerik-stratejisi` içindeki Türkiye içerik takvimiyle birleştir: fuar öncesi rehber içerik, fuar sırasında canlı paylaşım, fuar sonrası özet.

## 2. Kayıt formu: alanlar, aydınlatma, ticari ileti onayı

**Alanlar:** Yalnız gerçekten kullanacağın veriyi sor. Webinar için ad ve e-posta çoğu zaman yeter; satış ekibi gerçekten kullanacaksa şirket ve ünvan; SMS hatırlatması göndereceksen telefon (isteğe bağlı). T.C. kimlik numarası, doğum tarihi gibi alanlar etkinlik kaydı için gerekmez. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` (amaçla bağlantılı, sınırlı ve ölçülü veri).

**Formun altı (örnek yapı):**

```
[ ] (Zorunlu değil) [Şirket adı]'nın ürün, kampanya ve etkinliklerinden
    e-posta ile haberdar olmak istiyorum.
[ ] (Zorunlu değil) Aynı konularda SMS almak istiyorum.

Kişisel verileriniz etkinlik kaydınızı yürütmek amacıyla işlenir.
Ayrıntılar: [Aydınlatma metni bağlantısı]
```

Kurallar:

- Ticari ileti onay kutuları **önceden işaretlenmemiş** olur ve kayıt bu onaya bağlanmaz; onay vermeyen de etkinliğe kaydolabilir.
- Onay kanal bazında tutulur (e-posta, SMS, sesli arama); her kanal için ayrı kutu kullan. Alınan onayları İYS'ye kaydet.
- Aydınlatma metni ile açık rıza (gerekiyorsa) ayrı ayrı yapılır; "okudum, onaylıyorum" diye tek kutuda birleştirme.
- Aydınlatmada verinin aktarılacağı yerleri an: webinar platformu, e-posta servisi, CRM, varsa ortak düzenleyici. Bu araçlar yurt dışındaysa yurt dışı aktarım kuralları devreye girer.
- Ortak webinarda iki şirket için ayrı onay kutuları kullan; bir şirkete verilen onayla ortak şirket tanıtım gönderemez (`pazarlama:ortak-pazarlama`).

Ayrıntı: `references/kvkk.md` (aydınlatma, açık rıza, yurt dışı aktarım), `references/iys-ticari-ileti.md` (onay nasıl alınır, kanal bazında onay).

## 3. Stantta veri: QR form, kartvizit, yaka kartı tarama, organizatörün listesi

| Kaynak | Risk | Güvenli kurgu |
|---|---|---|
| **Stanttaki QR form** | Düşük (sen tasarlarsın) | Kısa form + aydınlatma bağlantısı + ayrı onay kutuları; görüşme notunu CRM'e ekle |
| **Elden alınan kartvizit** | Kişi iletişim bilgisini verdi ama tanıtım iletisine onay vermedi | Kartviziti alırken onay iste ve kaydet; onay yoksa yalnız konuşulan konuyla sınırlı kişisel takip. Tacir istisnasının sınırları belirsiz (bkz. bölüm 8) |
| **Yaka kartı tarama** | Taranan veri organizatörün kayıt sisteminden gelir; aydınlatmanın sponsorları kapsayıp kapsamadığını bilmiyorsun | Organizatöre aşağıdaki soruları yazılı sor; net değilse tanıtım iletisi için kullanma |
| **Organizatörün verdiği katılımcı listesi** | Bir veri aktarımıdır; hukuki sebebi ve aydınlatması organizatöre bağlı | Aynı soruları sor; liste yerine onaylı tarama veya sponsor için ayrı onay sorusu iste |
| **"Kartvizitini at, kazan" kavanozu** | Hem çekiliş izni hem kişisel veri konusu | Çekiliş yapacaksan izin; yoksa şartı taşıyan herkese hediye. Aydınlatmayı kavanozun yanında göster |

**Organizatöre sorulacaklar (yazılı):**

1. Katılımcılara, verilerinin sponsorlara ve stant açan firmalara aktarılacağı kayıt sırasında anlatıldı mı? Aydınlatma metninin bir örneğini paylaşır mısınız?
2. Aktarım hangi hukuki sebebe dayanıyor (ör. ayrı ve isteğe bağlı açık rıza)?
3. Katılımcılardan sponsorlar adına ticari ileti onayı alındı mı, alındıysa hangi şirket ve kanal için?
4. Tarama cihazı veya uygulaması hangi veriyi aktarıyor (ad, ünvan, şirket, e-posta, telefon)? Veri nerede tutuluyor?
5. Katılımcı veri silinmesini isterse süreç nasıl işleyecek?

Cevaplar net değilse taranan veriyi yalnız "bu kişiyle konuştuk" kaydı olarak kullan ve tanıtım iletisi göndermeden önce onay al. Ayrıntı: `references/kvkk.md`, `references/iys-ticari-ileti.md` (tacir ve esnafa gönderim).

## 4. Hatırlatma ve takip iletileri

| İleti | İçerik | Kime |
|---|---|---|
| Kayıt onayı ve takvim bağlantısı | Yalnız etkinlik bilgisi | Kaydolan herkese |
| Bir gün, bir saat, beş dakika önce hatırlatma | Yalnız etkinlik bilgisi ve katılım bağlantısı; teklif ve indirim yok | Kaydolan herkese (bilgilendirme iletisine girmeye elverişli; bkz. bölüm 8) |
| Kayıt bağlantısı ("kaçırdıysan izle") | Kaydın kendisi | Kaydolan herkese; teklif eklenecekse yalnız onaylılara |
| Teklif, kampanya, satış takibi, besleme | Tanıtım | Yalnız ticari ileti onayı İYS'de kayıtlı olanlara (veya açıkça uygulanan tacir istisnasıyla) |
| SMS hatırlatma | Yalnız etkinlik bilgisi | Telefonunu bu amaçla verenlere; tanıtım SMS'i için SMS onayı |

Tanıtım içeren iletide gönderenin kimliği (tacirde ticaret unvanı ve MERSİS numarası), erişilebilir bir iletişim bilgisi ve kolay ret yolu bulunur; ret talebi gelince gönderim durdurulur. Ayrıntı: `references/iys-ticari-ileti.md` (iletide zorunlu bilgiler, ret hakkı). SMS akışları için `pazarlama:sms-ve-whatsapp`, e-posta akışları için `pazarlama:eposta-akislari`.

## 5. Fotoğraf, video ve kayıt

Kontrol listesi:

- [ ] Kayıt sayfasında ve aydınlatmada etkinlikte fotoğraf ve video çekileceği, kaydın nerede yayımlanacağı yazıyor
- [ ] Girişte görünür bir bilgilendirme var
- [ ] Çekilmek istemeyenler için bir yol var (ör. farklı renk yaka kartı veya çıkartma) ve fotoğrafçı bunu biliyor
- [ ] Tanıtımda öne çıkacak kişilerden (yakın plan fotoğraf, video yorum, müşteri hikâyesi) ayrı ve ispatlanabilir izin alındı
- [ ] Konuk konuşmacıyla kaydın ve sunumun nerede, hangi süreyle ve hangi biçimlerde (tam kayıt, kısa video, yazılı döküm) kullanılacağı yazılı olarak anlaşıldı
- [ ] Fotoğrafçı veya video ekibiyle çekimlerin kullanım hakları yazılı sözleşmede tek tek sayıldı
- [ ] Etkinlikte ve kayıtta kullanılan müzik için izin veya lisans var
- [ ] Webinar kaydında katılımcıların görüntüsü, sesi ve sohbet mesajları yayımlanacak sürümden çıkarıldı veya izinleri alındı
- [ ] Çocukların katıldığı etkinliklerde görüntü kullanımı için ayrıca temkinli davranılıyor (bkz. bölüm 8)

Ayrıntı: `references/telif-ve-marka.md` (fotoğraf, video, müzik ve kişilerin görüntüsü; iznin yazılı olması), `references/kvkk.md` (reklamda müşterinin adı, fotoğrafı ve yorumu). Kaydın sosyal medyada kullanımı için `pazarlama:sosyal-medya`, video kurgusu için `pazarlama:video`.

## 6. Çekiliş, hediye ve ücretli etkinlik

- **Kurayla hediye** (stantta çekiliş, webinar katılımcıları arasında kura, "kaydol, kazan"): Katılım ücretsiz olsa da kural olarak Milli Piyango İdaresi izni gerekir ve izin alınmadan tanıtımı yapılamaz. İzinli çekilişin duyurularında zorunlu ibareler bulunur. Ayrıntı: `references/cekilis-ve-kampanya.md`.
- **Şartı taşıyan herkese hediye** (demoyu izleyen herkese hediye, ilk 100 kayda kitap): Kura olmadığı için çekiliş kapsamının dışındadır; yine de "ilk 100" gibi bir sınır koyduysan gerçek olmalı.
- **Yarışma** (en iyi soruya ödül, hackathon): Kazananın kura yerine önceden ilan edilen şartlara göre seçildiği yarışmalar ayrı değerlendirilir; şartları baştan yaz. Milli Piyango İdaresi satışı artırmaya yönelik "en çok işlem yapan kazanır" kurgusunu yarışma saymıyor ve çekiliş izni istiyor; "en çok kayıt getiren kazanır" gibi kurguların durumu açık soru (`references/teyit-gerekenler.md`, "Şarta bağlı tavsiye yarışmaları"), güvenli yol şartı sağlayan herkese ödül vermek. Ayrıntı: `references/cekilis-ve-kampanya.md` bölüm 4 (izin gerekmeyen durumlar).
- **Ücretli etkinlik ve bilet:** Fiyatı tüm vergiler dâhil TL olarak göster; indirim duyurusunda indirim kuralları geçerlidir (`references/indirim-ve-fiyat.md`). İnternetten bilet satışında ön bilgilendirme, cayma hakkı ve istisnaları için `references/tuketici-ve-abonelik.md`; etkinlik biletlerine özgü noktalar mevzuat skill'inde açık soru (bkz. bölüm 8).
- **Erken kayıt ve kontenjan:** "Son 20 koltuk" veya "erken kayıt cuma bitiyor" gerçek olmalı; gerçeğe aykırı aciliyet haksız ticari uygulamadır (`references/reklam-ve-etkileyici.md`, sahte aciliyet).

## 7. Türkçe şablonlar (sen/siz)

Hitabı `.agents/urun-pazarlama.md` içindeki **Marka sesi → Hitap** alanına göre seç. B2B ve kurumsal kitlede çoğu zaman "siz", genç tüketici ve topluluk kitlesinde çoğu zaman "sen". Bir akış içinde karıştırma. Tanıtım içeren şablonlarda gönderen kimliği ve ret yolu satırlarını silme.

### Webinar daveti (e-posta, siz; onaylı listeye)

```
Konu: [Tarih] canlı yayın: [Somut sonuç] için [sayı] adım

Merhaba [Ad],

[Kitle] olarak [sorun] sizin de gündeminizdeyse, [gün] saat [saat]'te
45 dakikalık canlı bir yayın yapıyoruz.

Neler göreceksiniz:
- [Sonuç 1]
- [Sonuç 2]
- [Sonuç 3]

Konuşmacı: [Ad Soyad], [kısa güvenilirlik cümlesi].

Canlı katılamayacaksanız da kaydolun; kaydı e-posta ile gönderelim.

[Ücretsiz kaydolun]

[İmza]
---
[Ticaret unvanı] · MERSİS: [numara] · [iletişim bilgisi]
Bu e-postaları almak istemiyorsanız: [Ret bağlantısı]
```

### Webinar daveti (e-posta, sen; onaylı listeye)

```
Konu: Perşembe canlıdayız: [somut sonuç]

Merhaba [Ad],

[Sorun] seni de uğraştırıyorsa perşembe saat [saat]'te 45 dakikalığına
canlıdayız. [Ad] bunu [kanıt] ile nasıl çözdüğünü adım adım gösterecek.

Kısaca:
- [Sonuç 1]
- [Sonuç 2]

Gelemeyecek olsan da kaydol, kaydı sana gönderelim.

[Yerini ayırt]
---
[Ticaret unvanı] · MERSİS: [numara] · [iletişim bilgisi]
Bu e-postaları istemiyorsan: [Ret bağlantısı]
```

### Kayıt onayı (siz)

```
Konu: Kaydınız alındı: [Webinar adı], [tarih] [saat]

Merhaba [Ad],

[Webinar adı] için kaydınız tamam.

Tarih: [gün, tarih], [saat] (Türkiye saati)
Katılım bağlantısı: [bağlantı]
Takviminize ekleyin: [Google Takvim] · [Outlook] · [.ics]

Yayından önce bir soru sormak isterseniz bu e-postayı cevaplamanız yeterli.
```

### Bir gün önce hatırlatma (sen)

```
Konu: Yarın [saat]'te: [webinar adı]

Merhaba [Ad],

Yarın [saat]'te görüşüyoruz. Küçük bir ipucu: [yayında anlatılacak
içgörüden tek cümle]. Geri kalanı canlıda.

Katılım bağlantısı: [bağlantı]
```

### Beş dakika önce (SMS, bilgilendirme; teklif yok)

```
[Marka]: [Webinar adı] 5 dk sonra başlıyor. Katılım: [kısa bağlantı]
```

### Gelmeyenlere kayıt (siz)

```
Konu: Sizi göremedik, kayıt burada

Merhaba [Ad],

Dünkü yayına katılamadınız; kaydı [gün] akşamına kadar izleyebilirsiniz:
[Kayıt bağlantısı]

En çok soru alan bölüm [dakika]. dakikada: [konu].
```

(Bu e-postaya teklif ekleyeceksen yalnız ticari ileti onayı olanlara gönder ve gönderen kimliği ile ret satırlarını ekle.)

### Fuar öncesi görüşme talebi (siz)

```
Konu: [Fuar adı]'nda 15 dakika?

Merhaba [Ad] Bey/Hanım,

[Şirketinizin yakın zamanda yaptığı somut iş] haberini gördüm. Geçen
çeyrekte benzer durumdaki [sayı] firmanın [sonuç] elde etmesine yardım ettik.

[Fuar adı]'nda [salon/stant] standındayız. [Gün] saat [saat]'te standımızda
veya kafede 15 dakika görüşebilir miyiz? Size uymuyorsa önereceğiniz saate
göre ayarlarım.

[Ad Soyad], [Ünvan], [Şirket]
```

Tanımadığın kişiye gönderilen tanıtım amaçlı e-postada ticari ileti kuralları (tacir ve esnaf istisnası, ret hakkı) için `references/iys-ticari-ileti.md`; soğuk e-posta yazımı için `pazarlama:soguk-eposta`.

### Fuar sonrası takip, sıcak görüşme (siz)

```
Konu: [Fuar adı]'ndaki görüşmemiz: [konuşulan konu]

Merhaba [Ad] Bey/Hanım,

Dün standımızda [konuşulan sorun] üzerine konuşmuştuk; özellikle
[söyledikleri somut ayrıntı] dikkatimi çekti.

Konuştuğumuz gibi [sonraki adım: demo, teklif, tesis ziyareti] için
[iki somut zaman seçeneği] uygun mu? Takvimimden de seçebilirsiniz: [bağlantı]

[Ad Soyad]
```

### İş yemeği daveti (siz)

```
Konu: [Etkinlik] sırasında küçük bir akşam yemeği, [tarih]

Merhaba [Ad] Bey/Hanım,

[Etkinlik] haftasında, [tarih] akşamı [semt]'te [sayı] [rol] ile küçük
bir akşam yemeği düzenliyoruz. Gündem tek: [konu]. Sunum yok, satış yok.

Masada [saygın konuk adı ve kısa tanımı] da olacak.

Katılabilirseniz bu e-postayı cevaplamanız yeterli; kontenjan [sayı] kişi.
```

Ramazan'da bu davet iftar yemeği olarak düzenlenebilir; saati iftar vaktine göre yaz.

## 8. Açık sorular

Aşağıdaki noktalar `pazarlama:pazarlama-mevzuati` skill'inde tamamen netleşmemiş, açık soru olarak duruyor ya da ayrıca ele alınmamış. Bu konularda kesin hüküm verme, güvenli yolu öner ve kullanıcıyı hukukçuya yönlendir:

- **Etkinlik kayıt onayı, hatırlatma ve kayıt iletilerinin türü** (bilgilendirme mi, ticari ileti mi): kişinin kendi kaydına bağlı bu işlevsel iletiler onay gerektirmeyen bilgilendirme iletilerine girmeye elverişli, içlerine tanıtım eklenemez (`references/iys-ticari-ileti.md` bölüm 5); ücretsiz etkinliğin bu kapsamda sayıldığına dair resmî açıklama yok: `references/teyit-gerekenler.md`, "Mesaj türü sınır durumları" (etkinlik kaydı ve hatırlatmalar alt maddesi). Güvenli yol: hatırlatmalarda tanıtım yapmamak.
- **Kartvizit ve yaka kartıyla alınan iletişim bilgisine gönderim:** tacir ve esnaf istisnasının sınırları `references/teyit-gerekenler.md`, "Tacir/esnaf istisnasının sınırları"; verinin kendisi "Etkinlik ve fuarda katılımcı verisi". Güvenli yol: onay almak.
- **Organizatörün sponsorlara katılımcı verisi aktarması:** hukuki sebep ve aydınlatma organizatöre bağlı; `references/kvkk.md` genel ilkeleri anlatıyor; etkinlik özelindeki soru `references/teyit-gerekenler.md`, "Etkinlik ve fuarda katılımcı verisi".
- **Webinar kaydını ve konuk konuşmacının içeriğini yeniden yaymak:** konuğun konuşması eser sayılabilir ve yalnız canlı yayın için alınan izin sonradan kesit, reklam veya ücretli içerik kullanımını kendiliğinden kapsamaz; görüntülü kayıtta resim için ayrıca rıza gerekir (`references/telif-ve-marka.md` bölüm 13). Hazırlıksız sohbetin eser sayılıp sayılmadığı gibi kalan noktalar: `references/teyit-gerekenler.md`, "Telif ve marka hakları (FSEK/SMK)" ve "Görüşme ve çağrı kayıtları".
- **Etkinlik fotoğraflarında katılımcıların görüntüsü ve müşteri yorumunun reklamda kullanılması:** `references/teyit-gerekenler.md`, "Müşteri adı, fotoğrafı ve yorumunun reklamda kullanılmasında hukuki sebep" ve "Telif ve marka hakları (FSEK/SMK)" (etkinlik fotoğraf ve videoları alt maddesi).
- **Çocukların katıldığı etkinlikler:** `references/teyit-gerekenler.md`, "Pazarlamada özel nitelikli kişisel veri ve çocuklar".
- **Etkinlik biletleri:** spor müsabakası biletini yetkili yerler dışında satmak suçtur; spor dışı etkinliklerde yeniden satış ve bilet botlarına özgü hüküm bulunamadı (`references/sektorel-kisitlar.md` bölüm 17; `references/teyit-gerekenler.md`, "Diğer sektör soruları"); internetten satılan etkinlik biletinde cayma hakkı istisnası `references/tuketici-ve-abonelik.md` (cayma hakkının istisnaları); ücretli webinar, atölye ve mesleki etkinliklere uygulanıp uygulanmadığı `references/teyit-gerekenler.md`, "Etkinlik biletlerinde, ücretli webinar ve atölyede cayma hakkı".
- **Kamu görevlilerini etkinliğe davet, ağırlama ve hediye:** kamu görevlilerine hediye verilmemesi temel ilkedir; herkese dağıtılan sembolik tanıtım ürünleri gibi istisnalar vardır ve ihalede rekabeti veya ihale kararını etkileyecek davranış yasaktır (`references/sektorel-kisitlar.md` bölüm 17). İhale sürecine özgü bir "sessiz dönem" kuralı bulunamadı ve hediye kuralının güncel metni açık soru: `references/teyit-gerekenler.md`, "Diğer sektör soruları".
