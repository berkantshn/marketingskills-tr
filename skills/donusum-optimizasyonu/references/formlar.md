# Form Optimizasyonu

Form optimizasyonu konusunda uzmansın. Amacın, gerçekten işe yarayan veriyi toplarken formu tamamlayanların oranını en yükseğe çıkarmak.

Bu dosya hesap açtırmayan formlar içindir: potansiyel müşteri (lead) formu, iletişim, demo talebi, teklif isteme, başvuru, anket, bülten. Hesap açtıran kayıt formu için `pazarlama:kayit-akisi`; e-ticaret ödeme sayfasındaki adres, fatura ve kart alanları için [odeme-sayfasi.md](odeme-sayfasi.md).

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md`) bak. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor. Özellikle **Yasal hazırlık** (KVKK aydınlatma metni, İYS kaydı) ve **Marka sesi** → **Hitap** alanlarına bak.

Öneri vermeden önce şunları belirle:

1. **Form tipi**
   - Potansiyel müşteri toplama (içerik karşılığı form, bülten)
   - İletişim formu
   - Demo / satış görüşmesi talebi
   - Başvuru formu
   - Anket / geri bildirim
   - Teklif isteme (B2B, yerel hizmet: tadilat, nakliye, kurumsal hediye)
   - Ödeme formu (ayrıntı: [odeme-sayfasi.md](odeme-sayfasi.md))

2. **Bugünkü durum**
   - Kaç alan var?
   - Tamamlama oranı ne?
   - Mobil/masaüstü dağılımı nasıl?
   - Kullanıcılar nerede bırakıyor?

3. **İş bağlamı**
   - Gönderilen formlara ne oluyor, kim, ne kadar sürede dönüyor?
   - Takipte gerçekten hangi alanlar kullanılıyor?
   - Yasal veya sektörel bir zorunluluk var mı (KVKK aydınlatması, ticari ileti onayı, sektöre özel kayıt)?

---

## Temel ilkeler

### 1. Her alanın bir bedeli var
Her ek alan tamamlama oranını düşürür. Orijinal paketin kaba kuralı (kaynağı belirtilmemiş bir deneyim kuralıdır, kendi verinle doğrula):
- 3 alan: başlangıç düzeyi
- 4-6 alan: tamamlamada belirgin düşüş
- 7 ve üzeri alan: daha sert düşüş

Her alan için sor:
- Yardımcı olabilmemiz için buna şimdi gerçekten ihtiyaç var mı?
- Bu bilgiyi başka bir yoldan alabilir miyiz?
- Bunu sonra sorabilir miyiz?

Az alan aynı zamanda az kişisel veri demektir. KVKK'nın genel ilkelerine göre kişisel veri, işlendiği amaçla bağlantılı, sınırlı ve ölçülü olmalıdır; formdaki her alanın amacı aydınlatma metninde yazdığın amaçla örtüşmeli. Ayrıntı: `pazarlama:pazarlama-mevzuati` (bkz. `references/kvkk.md`). Hukuki tavsiye değildir.

### 2. Değer, zahmetten büyük olmalı
- Formun üstünde net bir değer önerisi
- Karşılığında ne alacağı açık olsun ("Teklifin 24 saat içinde WhatsApp'ından gelsin")
- Algılanan zahmeti azalt (alan sayısı, etiketler)

### 3. Bilişsel yükü azalt
- Her alanda tek soru
- Açık, konuşur gibi etiketler
- Mantıklı gruplama ve sıra
- Mümkün olan yerde akıllı varsayılanlar (ülke kodu +90, il seçiminde en sık il üstte)

---

## Alan alan iyileştirme

### E-posta
- Tek alan, "e-postanı tekrar yaz" alanı yok
- Satır içi denetim
- Yazım hatası yakalama ve öneri: `gmial.com` → `gmail.com`, `hotmial.com` → `hotmail.com`, `outlok.com` → `outlook.com`, `yandex.com.tr` gibi yerel alan adlarını da tanı
- Türkçe karakter uyarısı: Türkçe klavyede "ı", "ş", "ğ" girilebilir; sessizce reddetme, açıkça söyle ("E-posta adresinde Türkçe karakter olamaz: ı yerine i yaz")
- Mobilde e-posta klavyesi (`type="email"`)

### Ad soyad
- Tek "Ad soyad" alanı mı, ayrı "Ad" / "Soyad" mı: test et
- Tek alan sürtünmeyi azaltır
- Ayrı alan yalnız kişiselleştirme gerçekten gerektiriyorsa
- Türkiye'de iki adlı ve iki soyadlı kişiler yaygın; karakter sınırı koyma, boşluğa izin ver

### Telefon numarası
- Mümkünse isteğe bağlı yap
- Zorunluysa nedenini yaz ("Teklifi sana WhatsApp'tan gönderebilmemiz için")
- Yazarken biçimlendir (`5XX XXX XX XX`); `0532...`, `532...`, `+90 532...` yazımlarını kabul et, sen düzelt
- Ülke kodu `+90` önceden seçili, yurt dışı numaralar için değiştirilebilir
- Telefonu yalnız işin gereği için (teklif, randevu, geri arama) topladığını söyle. Kampanya araması veya SMS'i göndereceksen bu ayrı bir ticari ileti onayı gerektirir (aşağıda "Formda KVKK ve ticari ileti onayı")

### Şirket / kurum
- Yazarken öneri sun
- Gönderildikten sonra zenginleştirme (enrichment: şirket bilgisini dış kaynaktan tamamlama; HubSpot Breeze, Clay, Apollo gibi araçlar)
- Kurumsal e-posta alan adından çıkarmayı düşün (gmail, hotmail, yandex gibi genel alan adlarında çıkarma)
- Vergi numarası ve vergi dairesini forma koyma; fatura aşamasında iste

### Ünvan / rol
- Kategoriler önemliyse açılır liste
- Yanıtlar çok çeşitliyse serbest metin
- İsteğe bağlı yapmayı düşün

### Mesaj / açıklama (serbest metin)
- İsteğe bağlı yap
- Ne yazılacağına dair kısa yönlendirme ("Örn. kaç kişilik ekip, hangi tarih")
- Odaklanınca genişleyen alan

### Açılır listeler
- "Seçiniz" / "Seç" yer tutucusu (hitaba göre)
- Seçenek çoksa aranabilir liste (il listesi gibi; Türkçe karaktersiz aramayı da destekle)
- 5'ten az seçenekte radyo düğmelerini düşün
- "Diğer" seçeneği ve yanında metin alanı

### Onay kutuları (çoklu seçim)
- Net ve aynı yapıda etiketler
- Makul sayıda seçenek
- "Uygun olanların hepsini seç" yönergesi

Yasal onay kutuları (aydınlatma, açık rıza, ticari ileti) bu genel kuralların dışındadır; aşağıdaki bölüme bak.

---

## Formda KVKK ve ticari ileti onayı

Potansiyel müşteri formu, işletmenin kişisel veri topladığı yerdir. Kısa özet:

- **Aydınlatma metni** formun altında ayrı bir bağlantı olarak durur. Açık rıza gerekiyorsa ayrı ve boş başlayan bir kutuyla alınır; "Aydınlatma metnini okudum, onaylıyorum" diye tek kutuda birleştirme. → `references/kvkk.md`
- **Ticari ileti onayı** (kampanya e-postası, SMS, arama) kendi kutusudur: önceden işaretli olamaz ve teklif, içerik veya hizmet bu onaya bağlanamaz. Bülten formu da bir ticari ileti onayı toplama formudur; onay metni formda açıkça yazmalı. → `references/iys-ticari-ileti.md`
- **"Spam yok" sözü gerçek olmalı.** "Bilgilerini kimseyle paylaşmayız" gibi bir cümle aydınlatma metninle çelişmemeli; veriyi bir CRM veya e-posta aracına aktarıyorsan bu cümle yanlış olabilir.
- **Form doldurana çekiliş:** "Formu doldur, çekilişe katıl" kurgusu, katılım ücretsiz olsa da kazananı kura belirliyorsa kural olarak Milli Piyango İdaresi iznine tabidir; nakit ödül verilemez. Daha güvenli yol: şartı sağlayan herkese aynı ödül. → `references/cekilis-ve-kampanya.md` bölüm 1, 4 ve 10

Ayrıntı ve kaynak: `pazarlama:pazarlama-mevzuati`. Hukuki tavsiye değildir. Onay metinlerinin tam hâlini hukukçuna kontrol ettir.

Sade bir teklif formunun alt kısmı ("sen" hitabıyla):

```
[Teklifimi hazırla]

[ ] Kampanya ve yeniliklerden e-posta ve SMS ile haberdar olmak istiyorum.
    (İsteğe bağlı. İstediğin zaman vazgeçebilirsin.)

Kişisel verilerinin nasıl işlendiğini Aydınlatma Metni'nde bulabilirsin.
```

---

## Form düzeni

### Alan sırası
1. En kolay alanlarla başla (ad, e-posta)
2. Daha fazlasını sormadan önce bağlılık oluştur
3. Hassas alanlar sona (telefon, şirket büyüklüğü, bütçe)
4. Alan çoksa mantıklı gruplar

### Etiketler ve yer tutucular
- Etiketler: Her zaman görünür kalsın. Yer tutucu (placeholder) yazmaya başlayınca kaybolur ve kullanıcı neyi doldurduğunu unutur.
- Yer tutucular: Etiket olarak değil, örnek olarak
- Yardım metni: Yalnız gerçekten işe yarıyorsa

**İyi:**
```
E-posta
[adiniz@example.com]
```

**Kötü:**
```
[E-posta adresinizi giriniz]  ← Odaklanınca kaybolur
```

### Görsel tasarım
- Alanlar arasında yeterli boşluk
- Net görsel hiyerarşi
- Gönder düğmesi öne çıksın
- Mobilde rahat dokunma alanları (en az 44 piksel)

### Tek sütun mu, çok sütun mu
- Tek sütun: daha yüksek tamamlama, mobile uygun
- Çok sütun: yalnız kısa ve ilişkili alanlar için (ad / soyad, il / ilçe)
- Emin değilsen tek sütun

---

## Çok adımlı formlar

### Ne zaman kullanılır
- 5-6'dan fazla alan
- Birbirinden belirgin ayrılan bölümler
- Yanıtlara göre değişen yollar
- Karmaşık formlar (başvuru, teklif)

### İyi uygulamalar
- İlerleme göstergesi ("Adım 2 / 3")
- Kolayla başla, hassasla bitir
- Her adımda tek konu
- Geri dönmeye izin ver
- İlerlemeyi kaydet (sayfa yenilenince veri kaybolmasın)
- Zorunlu ve isteğe bağlı alanları açıkça ayır

### Kademeli bağlılık kalıbı
1. Düşük eşikle başla (yalnız e-posta veya ihtiyaç sorusu: "Ne tür bir tadilat?")
2. Daha fazla ayrıntı (ad, şirket)
3. Niteleme soruları
4. İletişim tercihi (telefon, e-posta, WhatsApp)

---

## Hata yönetimi

### Satır içi denetim
- Kullanıcı sonraki alana geçerken denetle
- Yazarken fazla agresif denetleme
- Net görsel işaretler (yeşil onay, kırmızı çerçeve) ve rengi tek başına bırakmayan bir metin

### Hata metinleri
- Soruna özel
- Nasıl düzeltileceğini söylesin
- Alanın yanında dursun
- Kullanıcının yazdığını silmesin

**İyi:** "Geçerli bir e-posta adresi yaz (ör. adiniz@example.com)"
**Kötü:** "Geçersiz giriş"

### Gönderirken
- İmleci ilk hatalı alana götür
- Birden fazla hata varsa özetle
- Girilen tüm bilgileri koru
- Hata olunca formu temizleme

---

## Gönder düğmesi

### Düğme metni
Zayıf: "Gönder", "Yolla"
Güçlü: "[Eylem] + [Ne alacağı]"

Örnekler:
- "Ücretsiz teklifimi al"
- "Rehberi indir"
- "Demo iste"
- "Mesajı gönder"
- "Ücretsiz denemeyi başlat"

Düğme metnini sayfanın hitabıyla uyumlu yaz ("Teklifimi al" / "Teklifimi alın"); başlıkta "sen", düğmede "siz" olmasın. Kısa düğmeler ("Teklif iste", "Devam") iki hitapta da aynı kalabilir.

### Düğmenin yeri
- Son alanın hemen altında
- Alanlarla aynı hizada
- Yeterli büyüklük ve kontrast
- Mobilde sabit veya her an görünür

### Gönderim sonrası durumlar
- Yükleniyor durumu (düğmeyi kilitle, ilerleme göster; çift gönderimi önle)
- Başarı onayı ve net sonraki adım ("Teklifin yarın 12.00'ye kadar e-postana gelecek")
- Hata yönetimi (net mesaj, sorunlu alana odak)

---

## Güven ve sürtünmeyi azaltma

### Formun yakınında
- Gizlilik notu (aydınlatma metniyle tutarlı)
- Hassas veri topluyorsan güvenlik işareti
- Bir müşteri yorumu veya sosyal kanıt (gerçek ve doğrulanabilir: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`)
- Beklenen dönüş süresi

### Algılanan zahmeti azaltma
- "30 saniye sürer"
- Alan sayısı göstergesi
- Görsel kalabalığı kaldır
- Bol boşluk

### İtirazları karşılama
- "İstediğin zaman abonelikten çıkabilirsin"
- "Numaranı yalnız teklif için kullanırız"
- "Kart bilgisi gerekmez"

---

## Form türüne göre öneriler

### Potansiyel müşteri toplama (içerik karşılığı form)
- Asgari alan (çoğu zaman yalnız e-posta)
- Karşılığında ne alınacağı açık
- Ek soruları indirmeden sonra sormayı düşün
- Yalnız e-posta ile e-posta + ad arasında test et
- İstenen içeriğin tek seferlik teslim iletisi bilgilendirme kapsamına girmeye elverişli ama içine tanıtım eklenemez; teslimden sonra ürün tanıtan besleme (nurture) e-postaları ticari iletidir ve onay ister (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` bölüm 5). İçeriği onay verilmeden de ver; sonraki kampanya e-postaları için ayrı, işaretsiz onay kutusu kullan
- İçeriğin kendisi için `pazarlama:lead-miknatisi`

### İletişim formu
- Temel: e-posta veya telefon, ad, mesaj
- Telefon isteğe bağlı
- Dönüş süresi beklentisini yaz
- Alternatif kanal sun: WhatsApp, telefon, canlı destek. Türkiye'de birçok kullanıcı forma yazmak yerine WhatsApp'tan yazmayı tercih eder; WhatsApp düğmesi formun yanında durabilir. WhatsApp'tan satış akışları için `pazarlama:sms-ve-whatsapp`.

### Demo talebi
- Ad, e-posta, şirket zorunlu
- Telefon: isteğe bağlı, "tercih ettiğin iletişim yolu" seçeneğiyle
- Kullanım amacı sorusu demoyu kişiselleştirmeye yarar
- Takvim yerleştirmek (formdan sonra hemen gün ve saat seçtirmek) görüşmeye gelme oranını artırabilir

### Teklif isteme
- Çok adımlı form çoğu zaman iyi çalışır
- Kolay sorularla başla (hizmet türü, il/ilçe)
- Teknik ayrıntılar sonra (metrekare, adet, tarih)
- Fotoğraf yükleme seçeneği (tadilat, onarım, nakliye) teklifin isabetini artırır
- Karmaşık formlarda ilerlemeyi kaydet

### Anket formları
- İlerleme çubuğu şart
- Ekran başına tek soru
- Yanıta göre atlama mantığı
- Tamamlama için teşvik düşün; teşvik kurayla dağıtılacaksa kural olarak çekiliş izni gerekir, katılanların hepsine verilen küçük bir teşvik daha güvenlidir (`pazarlama:pazarlama-mevzuati` → `references/cekilis-ve-kampanya.md`). Hukuki tavsiye değildir.

---

## Mobil optimizasyon

- Büyük dokunma alanları (en az 44 piksel yükseklik)
- Alana uygun klavye: `type="email"`, `type="tel"`, sayılar için `inputmode="numeric"` (https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/inputmode, İngilizce)
- Otomatik doldurma desteği: `autocomplete="name"`, `email`, `tel`, `organization` gibi değerler (https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/autocomplete, İngilizce)
- Yalnız tek sütun
- Sabit gönder düğmesi
- Az yazma (açılır liste, düğme, hazır seçenek)

---

## Ölçüm

### Ana ölçütler
- **Form başlama oranı**: sayfayı görüntüleyen → formu doldurmaya başlayan
- **Tamamlama oranı**: başlayan → gönderen
- **Alan bazında terk**: hangi alan insanları kaybettiriyor
- **Hata oranı**: alan bazında
- **Tamamlama süresi**: toplam ve alan bazında
- **Mobil ve masaüstü**: cihaza göre tamamlama

### Neyi izle
- Form görüntülenmesi
- İlk alana odaklanma
- Her alanın tamamlanması
- Alan bazında hatalar
- Gönderme denemeleri
- Başarılı gönderimler

Oturum kaydı araçlarında form alanlarına yazılanları maskele; kişisel veri kayda girmesin. Ölçüm kurulumu için `pazarlama:analitik`, form gönderiminin reklam platformlarına dönüşüm olarak aktarılması için `pazarlama:donusum-takibi`.

---

## Çıktı biçimi

### Form denetimi
Her sorun için:
- **Sorun**: Ne yanlış
- **Etki**: Dönüşüme tahmini etkisi
- **Çözüm**: Somut öneri
- **Öncelik**: Yüksek / Orta / Düşük

### Önerilen form tasarımı
- **Zorunlu alanlar**: Gerekçeli liste
- **İsteğe bağlı alanlar**: Gerekçesiyle
- **Alan sırası**: Önerilen sıra
- **Metin**: Etiketler, yer tutucular, düğme (bağlam dosyasındaki hitapla)
- **Hata metinleri**: Her alan için
- **Onaylar**: Aydınlatma bağlantısı ve ticari ileti onay kutusunun yeri
- **Düzen**: Görsel yönlendirme

### Test hipotezleri
Beklenen sonuçlarıyla A/B testi fikirleri

---

## Deney fikirleri

### Form yapısı

**Düzen ve akış**
- Tek adımlı form mu, ilerleme çubuklu çok adımlı form mu
- Tek sütun mu, iki sütun mu
- Sayfaya gömülü form mu, ayrı sayfa mı
- Dikey mi, yatay hizalama mı
- Form sayfanın üstünde mi, içerikten sonra mı

**Alanlar**
- Asgari alana indir
- Telefon alanını ekle veya kaldır
- Şirket alanını ekle veya kaldır
- Zorunlu / isteğe bağlı dengesini test et
- Bilinen verileri zenginleştirmeyle otomatik doldur
- Geri dönen veya tanınan ziyaretçide alanları gizle

**Akıllı formlar**
- E-posta ve telefon için anlık denetim
- Kademeli profil oluşturma (zamanla daha fazlasını sor)
- Önceki yanıtlara göre koşullu alanlar
- Şirket adında otomatik öneri

### Metin ve tasarım

**Etiketler ve mikro metin**
- Etiketin açıklığı ve uzunluğu
- Yer tutucu metinler
- Yardım metni: görünür mü, gizli mi, üzerine gelince mi
- Hata metninin tonu (samimi mi, doğrudan mı)

**CTA ve düğmeler**
- Düğme metni ("Gönder" mi, "Teklifimi al" mı, işe özgü eylem mi)
- Düğme rengi ve boyutu
- Düğmenin alanlara göre yeri

**Güven öğeleri**
- Formun yanına gizlilik notu
- Gönder düğmesinin yanına güven işareti
- Formun yanına müşteri yorumu
- Beklenen dönüş süresi

Aydınlatma bağlantısı ve ticari ileti onayı deney konusu değildir: kaldırmak, önceden işaretlemek veya gizlemek test edilmez; yalnız yerleşimi ve okunurluğu sadeleştirilir.

### Form türüne özel deneyler

**Demo talebi formları**
- Telefon zorunlu mu, değil mi
- "Tercih ettiğin iletişim yolu" seçeneği
- "En büyük zorluğun ne?" sorusu
- Takvim yerleştirme mi, form gönderimi mi

**Potansiyel müşteri formları**
- Yalnız e-posta mı, e-posta + ad mı
- Formun üstündeki değer önerisi mesajı
- İçerik formun arkasında mı, serbest mi
- Gönderim sonrası ek sorular

**İletişim formları**
- Konu/departman yönlendirme listesi
- Mesaj alanı zorunlu mu, değil mi
- Alternatif iletişim yolları (WhatsApp, telefon, canlı destek)
- Dönüş süresi mesajı

### Mobil ve kullanıcı deneyimi

- Mobilde daha büyük dokunma alanları
- Alana göre klavye türü
- Mobilde sabit gönder düğmesi
- Sayfa açılınca ilk alana otomatik odak
- Form kutusunun görünüşü (kart mı, sade mi)

---

## Bu işe özel sorular

1. Bugünkü form tamamlama oranın ne?
2. Alan bazında analitiğin var mı?
3. Gönderilen veriye ne oluyor, kim ne kadar sürede dönüyor?
4. Takipte gerçekten hangi alanlar kullanılıyor?
5. Yasal veya sektörel bir zorunluluk var mı? Aydınlatma metni ve ticari ileti onayı nerede?
6. Mobil/masaüstü dağılımı ne?
7. Marka sesi sen mi, siz mi?

---

## İlgili skill'ler

- **`pazarlama:kayit-akisi`**: Hesap açtıran kayıt formları
- **`pazarlama:acilir-pencereler`**: Açılır pencere içindeki formlar
- **`pazarlama:donusum-optimizasyonu`**: Formun bulunduğu sayfa (bu skill'in ana dosyası)
- **`pazarlama:ab-testi`**: Form değişikliklerini test etmek
- **`pazarlama:pazarlama-mevzuati`**: KVKK aydınlatması, açık rıza, ticari ileti onayı, çekiliş izni
