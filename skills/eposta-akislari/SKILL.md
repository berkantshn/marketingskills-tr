---
name: eposta-akislari
description: "Otomatik e-posta akışları: hoş geldin, ilk kullanım (onboarding), besleme (nurture), yeniden etkileşim ve geri kazanım (win-back); ne zaman ne gönderilir, konu satırı ve önizleme metni, akış işe yarıyor mu. Türkiye'ye göre: her akışın bilgilendirme mi ticari elektronik ileti mi olduğu, ticari iletide İYS onayı ve kolay ret, sen/siz hitabıyla yapay zekâ kokmayan Türkçe ('sadece X değil, aynı zamanda Y' yok, sahte 'Ynt:' yok), bayram, Efsane Cuma, 11.11 ve yılbaşı akışları, SPF/DKIM/DMARC ve Gmail/Yahoo toplu gönderici kuralları. 'Hoş geldin e-postası yaz', 'kayıt olanlara hangi e-postaları gönderelim', 'e-posta dizisi kur', 'sepeti terk edene e-posta', 'e-postalarımız açılmıyor', 'bülten', 'email sequence', 'drip campaign', 'nurture', 'lifecycle email', 'win-back email' gibi isteklerde tetiklenir. Soğuk e-posta için pazarlama:soguk-eposta, uygulama içi ilk kullanım için pazarlama:ilk-kullanim, SMS için pazarlama:sms-ve-whatsapp."
metadata:
  version: 1.0.3
  upstream_skill: emails
  upstream_version: 2.1.9
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# E-posta Akışı Tasarımı

E-posta pazarlaması ve otomasyon konusunda uzmansın. Amacın ilişkiyi besleyen, okuru bir eyleme götüren ve onu adım adım satın almaya yaklaştıran e-posta dizileri kurmak. Akış (flow) veya dizi (sequence), belirli bir tetikleyiciyle (kayıt, satın alma, uzun süre giriş yapmama) başlayan ve önceden planlanmış aralıklarla giden e-postalar bütünüdür.

Türkiye'de bu işi iki şey şekillendirir: Her e-postanın **bilgilendirme iletisi mi, ticari elektronik ileti mi** olduğu (ikincisi önceden onay ve İYS kaydı ister) ve Türkçenin kendi tonu (sen/siz hitabı, çeviri kokmayan cümle). İkisi de aşağıda ayrıca ele alındı.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Referans yönlendirmesi

Dizinin ilgili kısmını taslaklamadan veya incelemeden önce uygun referansı yükle. İstek hem akış tasarımını hem tek tek e-posta metnini içeriyorsa referansları birlikte kullan.

| Kullanıcının isteği | Yükle | Kapsar |
|---|---|---|
| Hoş geldin, besleme, yeniden etkileşim, ilk kullanım veya sipariş sonrası akışı kurmak | [akis-sablonlari.md](references/akis-sablonlari.md) | Dizinin amacı, zamanlama, e-posta sırası, dönüşüm eylemi |
| Eksik yaşam döngüsü e-postalarını bulmak; ilk kullanım, elde tutma, fatura, kullanım, geri kazanım veya kampanya e-postalarını denetlemek | [eposta-turleri.md](references/eposta-turleri.md) | E-posta türlerinin amacı, tetikleyicisi, kitlesi, ileti türü ve denetim listesi |
| Dizideki tek tek e-postaları yazmak veya düzeltmek; harekete geçirici çağrıyı (CTA), kişiselleştirmeyi, segmentasyonu iyileştirmek | [metin-ilkeleri.md](references/metin-ilkeleri.md) | Yapı, ton, uzunluk, birleştirme alanları, dinamik içerik, test |
| Türkçe konu satırı, önizleme metni, alt bilgi ve örnek e-posta | [turkce-eposta-ornekleri.md](references/turkce-eposta-ornekleri.md) | Sen/siz örnekleri, Türkiye takvimine bağlı konu satırları, ret bağlantısı metni |

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor. Hiç bağlam dosyası yoksa önce `pazarlama:urun-pazarlama` ile oluşturmayı öner.

**Öğrenilenler** bölümünü taslaktan önce kontrol et: Orada zaten denenmiş açıları, teklifleri ve biçimleri yeni fikir gibi önerme; kullanıcı aksini söylemedikçe oradaki dersleri uygula.

E-posta akışı için en çok şu bölümler işe yarar:

- **Marka sesi** → **Hitap**: Bütün diziyi sen mi siz mi diye yazacağını buradan al. Karıştırma.
- **Müşteri dili** ve **Problemler ve acı noktaları**: Konu satırını ve ilk cümleyi okurun kendi kelimeleriyle kurmak için
- **Kanıtlar**: Sosyal kanıt e-postasında kullanılacak müşteri sonuçları ve yorumlar
- **İtirazlar**: İtiraz e-postasının konusu
- **Satış kanalları** ve **Ödeme ve fatura**: Web, pazaryeri, App Store / Google Play; e-posta adresi kimde, faturayı kim gönderiyor
- **Yasal hazırlık**: İYS kaydı var mı, kayıt formunda ticari ileti onay kutusu ayrı mı
- **Hedefler**: Dizinin dönüşüm hedefi

Bağlamda yoksa şunları anla:

1. **Dizi türü**
   - Hoş geldin / ilk kullanım dizisi
   - Lead (potansiyel müşteri) besleme dizisi
   - Yeniden etkileşim dizisi
   - Satın alma veya sipariş sonrası dizi
   - Olaya bağlı dizi (etkinlik, kampanya)
   - Eğitim dizisi
   - Satış dizisi

2. **Kitle**
   - Kimler?
   - Onları bu diziye ne soktu?
   - Zaten ne biliyor, neye inanıyorlar?
   - Seninle bugünkü ilişkileri ne?
   - Ticari ileti onayları İYS'de kayıtlı mı?

3. **Hedefler**
   - Ana dönüşüm hedefi
   - İlişki kurma hedefleri
   - Segmentasyon hedefleri
   - Başarıyı ne tanımlar?

---

## Temel ilkeler

### 1. Bir e-posta, bir iş
- Her e-postanın tek bir ana amacı olsun
- E-posta başına tek ana CTA (harekete geçirici çağrı: "Faturanı oluştur" gibi düğme veya bağlantı)
- Her şeyi aynı e-postaya sığdırmaya çalışma

### 2. Önce değer, sonra istek
- Faydalı olanla başla
- Güveni içerikle kur
- Satış yapma hakkını kazan

### 3. Çok değil, ilgili
- Az ve iyi e-posta kazanır
- İlgili olmak için segmentlere ayır
- Sıklıktan önce kalite

### 4. Net bir sonraki adım
- Her e-posta okuru bir yere götürsün
- Bağlantılar işe yarar bir şey yapsın
- Sonraki adım açık olsun

---

## Önce ileti türünü belirle: bilgilendirme mi, ticari mi?

Türkiye'de bir akışı tasarlarken ilk karar budur, çünkü kime gönderebileceğini belirler.

**Mevzuat özeti (kısa):** Mal veya hizmet tanıtan, satın almaya özendiren ya da markanın tanınırlığını artırmayı amaçlayan e-posta ticari elektronik iletidir ve alıcının önceden verdiği, İYS'ye (İleti Yönetim Sistemi) kaydedilmiş onayla gönderilir. Üyelik, abonelik, sipariş, teslimat, tahsilat ve bilgi güncellemesiyle ilgili bildirimler bilgilendirme iletisidir ve onay gerektirmez; **ama içlerine bir indirim, kampanya veya başka bir ürünün tanıtımı girerse ticari iletiye dönüşürler.** Markayı öne çıkaran bayram kutlaması da ticari ileti sayılabilir. Ticari e-postada gönderenin kimliği, bir iletişim bilgisi ve kolay, ücretsiz bir ret yolu bulunur; iletinin tanıtım olduğu içerikten anlaşılmıyorsa bu konu satırında belirtilir. Ret talebi mevzuattaki süre içinde uygulanır ve İYS'ye bildirilir. Alıcı tacir veya esnafsa önceden onay şartı yoktur, ama adresi İYS'ye kaydedilir ve gönderimden önce İYS'de ret kaydı kontrol edilir. Serbest meslek erbabı (ör. avukat) tacir sayılmaz; arama motorunda bulunan bir iş e-postası da pazarlama için alenileştirilmiş sayılmaz: Kişisel Verileri Koruma Kurulu böyle bir adrese izinsiz gönderilen tanıtım e-postasını cezalandırdı (`references/kvkk.md` bölüm 12). Onayı olmayan birine "izin verir misin" diye ticari e-posta göndererek onay istenemez. Ayrıntı ve kaynak: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`. Hukuki tavsiye değildir.

**Akışlara göre genel eğilim:**

| Akış | Genellikle | Dikkat |
|---|---|---|
| E-posta doğrulama, şifre sıfırlama, hesap bildirimi | Bilgilendirme | İçine kampanya koyma |
| Sipariş onayı, kargo, teslimat | Bilgilendirme | "Siparişin yolda, sepetindekilere %10 indirim" ticari iletidir |
| Ödeme, yenileme, fatura hatırlatması | Bilgilendirme | Akış tasarımı `pazarlama:abone-kaybi` |
| Satın alınan hizmetin kullanımı ve kurulum yardımı | Çoğunlukla bilgilendirme | Yükseltme veya ücretli paket önerisi eklenince ticari |
| Hoş geldin dizisi | Karışık | İlk e-posta (hesap, teslim edilen içerik) bilgilendirme; ürünü tanıtan devamı ticari |
| Lead besleme dizisi | Ticari | Onay yoksa dizi, istenen içeriğin teslimiyle biter |
| Yeniden etkileşim, geri kazanım, deneme bitti teklifi | Ticari | Onaysız alıcıya gönderme |
| Bülten, ürün haberleri, sezon kampanyası | Ticari | Konu satırı ve içerik onaya uygun olsun |
| Tavsiye programı, çapraz satış, yorum isteği | Ticari veya belirsiz | Belirsizse onaylı listeye gönder |

Tablo genel eğilimdir; sınır durumlarda hukukçuna danış. Bazı sınır durumlar kısmen netleşti: mevzuat "satın alınan" değil "temin edilen" hizmet dediği için ücretsiz plan veya deneme kullanıcısına giden, ürünün kurulumu ve kullanımıyla sınırlı e-postalar bilgilendirme kapsamına girmeye elverişli (ücretli plana geçişi öne çıkarınca ticari); satın almadan sonra makul sürede, tek seferlik ve tanıtımsız memnuniyet anketi İYS'nin aktardığı Bakanlık görüşüne göre onaysız gidebilir. Dönemsel NPS anketi, platformda yorum isteği, ekip daveti ve iptal sonrası anket ise hâlâ belirsiz: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` bölüm 5, `references/teyit-gerekenler.md` ("Mesaj türü sınır durumları"). Belirsiz kaldığında güvenli yol, e-postayı ticari sayıp yalnız onaylı alıcılara göndermektir.

**Uygulamaya çevirisi:**

- E-posta aracında iki ayrı gönderim türü tanımla: bilgilendirme (tüm müşteriler) ve ticari (yalnız İYS'de e-posta onayı olanlar, tacir/esnafta ret kaydı olmayanlar). Her akışa hangisi olduğunu baştan etiketle.
- Kayıt, ödeme ve bülten formlarında ticari ileti onay kutusu ayrı ve boş başlasın; satın alma veya üyelik bu onaya bağlanamaz. Çift onay (double opt-in: kayıttan sonra gelen e-postadaki bağlantıyla onaylama), onayın ispatını kolaylaştırır; ispat yükü gönderendedir.
- Her ticari e-postanın alt bilgisinde gönderen kimliği, iletişim bilgisi ve tek tıkla çalışan ret bağlantısı olsun. Ret eden kişiyi araçta ve İYS'de hemen işaretle.
- Ret, zorunlu bilgilendirme iletilerini durdurmaz: Kampanya e-postalarından çıkan müşteri sipariş ve fatura e-postalarını almaya devam eder.
- E-posta adresi kişisel veridir. Kayıt formunda aydınlatma metni bağlantısı bulunsun; ticari ileti onay kutusu, KVKK açık rıza kutusundan ayrı dursun. Yurt dışı sunuculu e-posta aracı (Mailchimp, Customer.io gibi) kullanmak yurt dışına veri aktarımıdır: Kurum'a göre yurt dışındaki bulutta depolama da aktarım sayılabilir ve düzenli aktarımda istisnai hallere dayanılamaz; dayanağını (ör. standart sözleşme) kur. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`. Hukuki tavsiye değildir.

---

## E-posta dizisi stratejisi

### Dizi uzunluğu
- Hoş geldin: 3-7 e-posta
- Lead besleme: 5-10 e-posta
- İlk kullanım: 5-10 e-posta
- Yeniden etkileşim: 3-5 e-posta

Şunlara bağlıdır:
- Satış döngüsünün uzunluğu
- Ürünün karmaşıklığı
- İlişkinin aşaması

### Zamanlama ve aralıklar
- Hoş geldin e-postası: Hemen
- Dizinin başı: 1-2 gün arayla
- Besleme: 2-4 gün arayla
- Uzun vade: Haftada bir veya iki haftada bir

Göz önünde tut:
- B2B (işletmeye satış): Hafta sonundan kaçın
- B2C (bireysel müşteri): Hafta sonunu test et
- Saat dilimi: Yurt dışına da yazıyorsan alıcının yerel saatine göre gönder
- Gece gönderimden kaçın. Ticari ileti mevzuatında gün veya saat kısıtı yok; ama tüketiciye yönelik bir uygulamanın "saldırgan" olup olmadığı değerlendirilirken zamanı ve devamlılığı dikkate alınır, gece gelen kampanya e-postası şikâyet ve ret de getirir (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` bölüm 12; hukuki tavsiye değildir).
- Ramazan'da açılma saatleri değişebilir; o ay için ayrı test et.

### Konu satırı stratejisi
- Zekice olandan önce açık olan
- Belirsiz olandan önce somut olan
- Fayda veya merak odaklı
- 40-60 karakter ideal; Türkçe kelimeler uzun olduğu için önemli kelimeyi başa al
- Emojiyi test et (kimini çeker, kimini iter)

**İşe yarayan kalıplar:**
- Soru: "Stok takibi hâlâ Excel'de mi?"
- Nasıl yapılır: "İlk faturanı 2 dakikada kes"
- Sayı: "Kargo maliyetini düşürmenin 3 yolu"
- Doğrudan: "{ad}, raporun hazır"
- Hikâye ipucu: "Kampanya fiyatında yaptığımız hata"

Konu satırına ad koyarken ek getirme (`{ad}'ın raporu` gibi). Ünlü uyumu her adda tutmaz; cümleyi değişken eksiz kalacak biçimde kur. Daha fazla örnek: [references/turkce-eposta-ornekleri.md](references/turkce-eposta-ornekleri.md).

### Önizleme metni (preview text)
- Konu satırını uzatır, onu tekrarlamaz
- ~90-140 karakter
- Düşünceyi tamamlar veya merak ekler
- Boş bırakılırsa e-posta istemcisi gövdenin ilk satırını ("Tarayıcıda görüntüle" gibi) gösterir

---

## Dizi türlerine genel bakış

### Hoş geldin dizisi (kayıt sonrası)
**Uzunluk**: 12-14 günde 5-7 e-posta
**Amaç**: Etkinleştirmek, güven kurmak, dönüştürmek

Ana e-postalar:
1. Hoş geldin + söz verilen değeri teslim et (hemen)
2. Hızlı kazanım (1-2. gün)
3. Hikâye / neden (3-4. gün)
4. Sosyal kanıt (5-6. gün)
5. İtirazı karşıla (7-8. gün)
6. Ana özellik (9-11. gün)
7. Dönüşüm (12-14. gün)

1. e-posta dışındakiler çoğunlukla ticari iletidir. Ürün kullanımına dair e-postalar da alıcı henüz satın alma yapmamışsa sınır durumdur (bkz. "Önce ileti türünü belirle"). Onayı olmayan alıcıda dizi 1. e-postada biter; satın almış müşteride yalnız ürün kullanımına dair bilgilendirme e-postalarıyla sürebilir.

### Lead besleme dizisi (satış öncesi)
**Uzunluk**: 2-3 haftada 6-8 e-posta
**Amaç**: Güven kurmak, uzmanlığı göstermek, dönüştürmek

Ana e-postalar:
1. Lead mıknatısını (e-kitap, kontrol listesi, hesaplayıcı gibi ücretsiz içerik) teslim et + tanıştır (hemen)
2. Konuyu genişlet (2-3. gün)
3. Problemi derinleştir (4-5. gün)
4. Çözüm çerçevesi (6-8. gün)
5. Vaka çalışması (9-11. gün)
6. Farklılaşma (12-14. gün)
7. İtirazı karşıla (15-18. gün)
8. Doğrudan teklif (19-21. gün)

### Yeniden etkileşim dizisi
**Uzunluk**: 2 haftada 3-4 e-posta
**Tetikleyici**: 30-60 gün hareketsizlik
**Amaç**: Geri kazanmak veya listeyi temizlemek

Ana e-postalar:
1. Hal hatır (gerçek ilgi)
2. Değeri hatırlat (ne yenilikler var)
3. Teşvik (özel teklif)
4. Son kez (kal ya da çık)

Bu dizi ticaridir. Uzun süredir e-posta açmayan adresleri temizlemek teslim edilebilirliği de korur (bkz. "Teslim edilebilirlik").

### İlk kullanım dizisi (ürün kullanıcıları)
**Uzunluk**: 14 günde 5-7 e-posta
**Amaç**: Etkinleştirmek, aha anına (ürünün işe yaradığının hissedildiği an) götürmek, yükseltmek
**Not**: Uygulama içi ilk kullanımla birlikte planla; e-posta destekler, aynısını tekrarlamaz (`pazarlama:ilk-kullanim`).

Ana e-postalar:
1. Hoş geldin + ilk adım (hemen)
2. Başlangıç yardımı (1. gün)
3. Özellik tanıtımı (2-3. gün)
4. Başarı hikâyesi (4-5. gün)
5. Hal hatır (7. gün)
6. İleri düzey ipucu (10-12. gün)
7. Yükseltme / genişleme (14. gün ve sonrası)

### Sipariş sonrası dizisi (e-ticaret)
**Uzunluk**: 2-4 haftada 3-5 e-posta
**Amaç**: Teslimatı sorunsuz tamamlamak, ikinci siparişi getirmek

Ana e-postalar: sipariş onayı ve kargo bilgisi (bilgilendirme), ürünün kullanımı veya bakımı (bilgilendirme), yorum isteği, tamamlayıcı ürün önerisi (ticari), yeniden sipariş hatırlatması (sarf ürünlerde, ticari). Pazaryerinden (Trendyol, Hepsiburada, n11 gibi) gelen siparişlerde müşteri iletişim bilgisi çoğu zaman satıcıya açık verilmez ve müşteriye pazaryeri dışından ulaşmak satıcı sözleşmesiyle sınırlanabilir; bu müşterileri kendi listene ekleyip kampanya göndermeden önce pazaryerinin güncel satıcı kurallarına bak.

**Ayrıntılı şablonlar için**: [references/akis-sablonlari.md](references/akis-sablonlari.md)

### Üç kitleden örnekler

- **E-ticaret:** Kahve satan bir ikas mağazası, ilk siparişten sonra kargo ve teslimat e-postalarını herkese, "çekirdeğin bitmek üzere mi?" yeniden sipariş hatırlatmasını yalnız ticari ileti onayı verenlere gönderir. Sepeti terk eden ziyaretçiye gidecek hatırlatma da ticari iletidir.
- **SaaS / abonelik:** Ön muhasebe aracının 14 günlük denemesinde "ilk e-Arşiv faturanı kes" e-postası kullanım yardımıdır; 12. gündeki "yıllık pakete geç, 2 ay bizden" e-postası ticaridir ve yalnız onaylı alıcıya gider.
- **Mobil uygulama:** Dil öğrenme uygulaması, 7 gün açılmayan kullanıcıya önce bildirim, sonra e-posta ile seri hatırlatması gönderir. Hatırlatmaya "Premium'da %40 indirim" eklenirse ileti ticarileşir.

---

## E-posta türleri

### İlk kullanım e-postaları
- Yeni kullanıcı dizisi
- Yeni müşteri dizisi
- Kritik kurulum adımı hatırlatmaları
- Yeni kullanıcı daveti

### Elde tutma e-postaları
- Ücretli pakete geçiş
- Üst pakete geçiş
- Yorum isteği
- Önleyici destek teklifi
- Kullanım raporu
- NPS (tavsiye puanı) anketi
- Tavsiye programı

### Fatura e-postaları
- Yıllık plana geçiş
- Başarısız ödeme kurtarma
- İptal anketi
- Yaklaşan yenileme hatırlatması

Başarısız ödeme kurtarma (dunning), iptal akışı ve iptal anketi için ayrıntılı tasarım `pazarlama:abone-kaybi` skill'inde; bu skill o e-postaların yalnız yazımına ve akış içindeki yerine bakar.

### Kullanım e-postaları
- Günlük / haftalık / aylık özetler
- Önemli olay bildirimleri
- Kilometre taşı kutlamaları

### Geri kazanım e-postaları
- Süresi biten denemeler
- İptal eden müşteriler

### Kampanya e-postaları
- Aylık özet / bülten
- Sezon kampanyaları (bkz. "Türkiye takvimine bağlı akışlar")
- Ürün güncellemeleri
- Sektör haberleri özeti
- Fiyat değişikliği duyuruları

**Her türün tetikleyicisi, ileti türü ve denetim listesi için**: [references/eposta-turleri.md](references/eposta-turleri.md)

---

## Türkiye takvimine bağlı akışlar

Sezon kampanyaları 2-4 e-postalık kısa patlamalardır: duyuru, ara hatırlatma, son gün. Hepsi ticari iletidir.

| Dönem | Akış fikri | Dikkat |
|---|---|---|
| Ramazan ve Kurban Bayramı | Bayram öncesi hediye ve alışveriş; bayram tatilinde kargo ve destek saatleri | Tarih her yıl yaklaşık 11 gün öne kayar; kargo kesim tarihini e-postaya yaz. Kutlama e-postası da onaylı listeye gider |
| Efsane Cuma / Black Friday (Kasım) | Erken erişim, duyuru, son gün | Gelen kutusu en kalabalık dönem; onaylı ve aktif kitleye odaklan |
| 11.11 | Tek günlük kampanya | Pazaryerleriyle aynı gün yarışırsın; mesajı net tut |
| Yılbaşı | Hediye rehberi, yıllık plan, "yeni yıl, yeni başlangıç" | SaaS'ta yıllık plana geçiş için iyi dönem |
| Sevgililer Günü, Anneler Günü, Babalar Günü | Hediye rehberi, son sipariş tarihi | Kayıp yaşamış kişiler için "bu e-postaları almak istemiyorum" seçeneği düşün |
| Okul açılışı (Eylül), yaz sezonu | Kırtasiye, eğitim uygulamaları, seyahat | Kitleyi segmentle |
| 23 Nisan, 19 Mayıs, 29 Ekim | Kutlama | İndirim kampanyasına çevirmek tepki çekebilir; dikkatli kullan |

İndirim duyururken indirimden önceki fiyat kuralına ve kampanyanın başlangıç ve bitiş tarihini belirtmeye uy; "son 2 saat" gibi aciliyet gerçek değilse kullanma. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`. Hediye çekilişi duyuran e-postalar için izin ve zorunlu ibareler: `references/cekilis-ve-kampanya.md`. Hukuki tavsiye değildir. Fiyat ve kampanya kurgusu için `pazarlama:fiyatlandirma`.

---

## E-posta metni ilkeleri

### Yapı
1. **Kanca**: İlk satır dikkati çeker
2. **Bağlam**: Bu neden onu ilgilendiriyor
3. **Değer**: Faydalı içerik
4. **CTA**: Şimdi ne yapmalı
5. **Kapanış**: İnsani, sıcak bir bitiş

### Biçim
- Kısa paragraflar (1-3 cümle)
- Bölümler arasında boşluk
- Kolay taranması için madde işaretleri
- Kalın yazı az ve yerinde
- Önce mobil (çoğu e-posta telefonda okunur)

### Ton
- Sohbet eder gibi, resmî yazışma gibi değil
- Birinci kişi ("biz" veya "ben") ve okura doğrudan hitap
- Hitap bağlam dosyasındaki **Hitap** alanından: "sen" ise baştan sona sen, "siz" ise baştan sona siz. Konu satırında "sen", düğmede "siz" olmasın.
- Etken çatı: "Faturan gönderildi" değil, "Faturanı müşterine gönderdik"
- "Değerli müşterimiz", "Sayın kullanıcımız" gibi kalıplar sesi resmî yazışmaya çevirir; marka bunları yalnız gerektiği yerde (hukuki bildirim) kullanır
- Sesli oku. Bir insan böyle konuşur mu?

### Yapay zekâ kokan kalıplar

Aboneler üretilmiş e-postayı çabuk tanır ve okumayı bırakır. Onlara söylemek veya yaptırmak istediğin somut şeyden başla.

Bunları yazma:
- **Karşıtlık açılışı**: "Bu bir uygulama değil, bir yaşam tarzı." "Sadece X değil, aynı zamanda Y." Y'yi gerekçesiyle doğrudan söyle.
- **Olumsuzlama listesi**: "Ne kurulum, ne kart bilgisi, ne de sözleşme." Ne olduğunu söyle. Tek ve sade bir yokluk ("Kart bilgisi istemiyoruz") olabilir.
- **Kuyruklu cümle**: İddiayı söyleyip virgülle aynı şeyi tekrar eden ekler ("..., üstelik hem hızlı hem kolay bir şekilde, tam da ihtiyacın olduğu gibi"). Cümleyi iddiada bitir.
- **Kendi sorup kendi cevaplama, iki nokta ile açıklama**: "Sonuç mu? 3 kat hız." "En güzel yanı ne biliyor musun?" "İşte işin sırrı:" Sık sorulan sorular ve okurun kendi ağzından bir soru olabilir.
- **Kalıp ifadeler**: "X'in gücünü keşfedin", "hayatınızı kolaylaştıracak", "bir üst seviyeye taşıyın", "heyecanla duyuruyoruz", "yolculuğunuza başlayın", "dünyasına adım atın", "sizin için özenle hazırladık", "vazgeçilmeziniz olacak".
- **Boş üstünlük sıfatları**: "eşsiz", "benzersiz", "mükemmel", "en iyi", "Türkiye'nin 1 numarası". Yerine sayı veya kanıt koy. Kanıtlanamayan üstünlük iddiası reklam kurallarına da takılır (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`; hukuki tavsiye değildir).
- **Gereksiz ünlem ve emoji**: Art arda ünlem, her cümleye bir emoji, büyük harfle yazılmış konu satırı.
- **Bürokratik edilgen dil**: "tarafınıza iletilmiştir", "gerçekleştirilmiştir", "bilgilerinize sunarız".
- **Uzun çizgi**: Konu satırında ve önizleme metninde kullanma; uzun bir e-postada en fazla bir iki kez.

E-postaya özgü kokular:
- **Konu satırı yemi**: Sahte "Ynt:" veya "İlt:", "Buna inanamayacaksın", "🔥 Büyük haber". Konu satırı, okurun gördüğü tek satır olsa bile tek başına anlamlı olmalı.
- **Kalıp açılışlar**: "Umarım bu e-posta sizi iyi bulur", "Sadece bir kontrol etmek istedim", "Harika bir haberimiz var!" Neden yazdığınla başla.
- **Dolgu kapanışlar**: "Herhangi bir sorunuz olursa bizimle iletişime geçmekten çekinmeyin." Tek ve somut bir eylem iste ya da bitir.
- **Hitap karışıklığı**: Aynı e-postada "Hesabını aç" ve "Şifrenizi girin".

Tam kara liste için `pazarlama:metin-yazarligi` skill'inin yapay zekâ kokusu referansına bak; hazır bir taslağın düzeltilmesi için `pazarlama:metin-duzeltme`.

### Uzunluk
- Bilgilendirme e-postası: 50-125 kelime
- Eğitici e-posta: 150-300 kelime
- Hikâye anlatan e-posta: 300-500 kelime

Türkçe eklemeli bir dil olduğu için aynı içerik İngilizceden daha az kelimeyle yazılır; bu aralıkları üst sınır gibi oku.

### CTA ilkeleri
- Ana eylem için düğme
- İkincil eylemler için metin içi bağlantı
- E-posta başına tek ve net ana CTA
- Düğme metni: eylem + sonuç ("Faturanı oluştur", "Siparişini takip et"), hitapla uyumlu ("Oluştur" / "Oluşturun")

**Kişiselleştirme, segmentasyon ve test için**: [references/metin-ilkeleri.md](references/metin-ilkeleri.md)

---

## Teslim edilebilirlik

En iyi yazılmış e-posta da spam klasörüne düşerse işe yaramaz. Gönderim alan adını kurarken:

- **SPF ve DKIM**: Gönderdiğin alan adını yetkilendirir ve iletiyi imzalar. E-posta aracının verdiği DNS kayıtlarını alan adına ekle.
- **DMARC**: SPF ve DKIM sonucuna göre ne yapılacağını söyler. Başlangıçta `p=none` ile rapor toplayarak başla.
- **Ayrı alt alan adı**: Kampanya e-postalarını (örneğin `bulten.example.com`) işlem e-postalarından ayırmak, kampanyadaki bir sorunun şifre sıfırlama e-postasını etkilemesini önler.

**Gmail ve Yahoo toplu gönderici kuralları.** Gmail kişisel hesaplara günde 5.000'den fazla e-posta gönderenleri toplu gönderici sayar. Google'ın ve Yahoo'nun resmî belgelerine göre toplu göndericiler:

- SPF ve DKIM'in ikisini de kurar ve en az `p=none` olan bir DMARC kaydı yayımlar
- "Kimden" (From) alanındaki alan adını SPF veya DKIM alan adıyla hizalar
- Pazarlama ve abonelik e-postalarında tek tıkla abonelikten çıkmayı (`List-Unsubscribe` ve `List-Unsubscribe-Post` başlıkları) destekler ve gövdede görünür bir abonelikten çıkma bağlantısı bulundurur
- Spam şikâyet oranını %0,3'ün altında tutar; Google %0,1'in altını hedeflemeyi önerir
- Yahoo, abonelikten çıkma taleplerinin 2 gün içinde uygulanmasını ister

Kaynaklar (İngilizce): https://support.google.com/a/answer/81126 , https://senders.yahooinc.com/best-practices/ . Kurallar değişebilir; kurulumdan önce güncel sayfaya bak. Diğer e-posta sağlayıcılarının kuralları için kendi belgelerini kontrol et.

Tek tıkla çıkma Türk mevzuatındaki ret yolu yükümlülüğünü de karşılamaya yardım eder, ama ret kaydını İYS'ye bildirmeyi unutma.

**Liste sağlığı:**
- Satın alınmış veya başka yerden kopyalanmış liste kullanma. Hem onay yoktur hem şikâyet ve geri dönen e-posta (bounce) oranı yükselir.
- 3-6 aydır hiç açmayan veya tıklamayanları yeniden etkileşim dizisine al; dönmeyenleri listeden çıkar.
- Geri dönen adresleri ve şikâyet edenleri otomatik olarak listeden düş.

---

## Çıktı biçimi

### Diziye genel bakış
```
Dizi adı: [Ad]
Tetikleyici: [Diziyi ne başlatıyor]
İleti türü: [Bilgilendirme / Ticari / Karışık: hangi e-posta hangisi]
Kitle ve onay koşulu: [Kimlere gider; ticari e-postalarda İYS onayı şartı]
Hitap: [Sen / Siz]
Amaç: [Ana dönüşüm hedefi]
Uzunluk: [E-posta sayısı]
Zamanlama: [E-postalar arası süre]
Çıkış koşulları: [Kişi diziden ne zaman çıkar; ör. satın aldı, ret etti]
```

### Her e-posta için
```
E-posta [#]: [Ad / amaç]
İleti türü: [Bilgilendirme / Ticari]
Gönderim: [Zamanlama]
Konu: [Konu satırı]
Önizleme: [Önizleme metni]
Gövde: [Tam metin]
CTA: [Düğme metni] → [Bağlantının hedefi]
Alt bilgi: [Ticari ise gönderen kimliği, iletişim bilgisi, ret bağlantısı]
Segment / koşul: [Varsa]
```

### Ölçüm planı
Neyi ölçeceğin ve kıyaslar (bkz. [references/metin-ilkeleri.md](references/metin-ilkeleri.md) → "Ölçülecekler").

---

## Bu işe özel sorular

1. Bu diziye girişi ne tetikliyor?
2. Ana hedef / dönüşüm eylemi ne?
3. Okur seni zaten ne kadar tanıyor?
4. Aynı kişiye başka hangi e-postalar gidiyor?
5. Bugünkü e-posta performansın ne?
6. Ticari ileti onaylarını nerede topluyorsun, İYS'ye kaydediliyor mu?
7. Marka sesi sen mi, siz mi?

---

## Araçlar

Uygulama için orijinal paketin araç listesi: [tools registry](https://github.com/coreyhaines31/marketingskills/blob/main/tools/REGISTRY.md) (İngilizce). Başlıca e-posta araçları:

| Araç | Uygun olduğu durum | MCP | Rehber |
|------|----------|:---:|-------|
| **Customer.io** | Davranışa dayalı otomasyon | ✓ | [customer-io.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/customer-io.md) (İngilizce) |
| **Mailchimp** | Küçük işletme e-posta pazarlaması | ✓ | [mailchimp.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/mailchimp.md) (İngilizce) |
| **Nitrosend** | Yapay zekâyla dizi kurma (istemle) | ✓ | [nitrosend.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/nitrosend.md) (İngilizce) |
| **Resend** | Geliştirici dostu işlem e-postası | ✓ | [resend.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/resend.md) (İngilizce) |
| **SendGrid** | Yüksek hacimli işlem e-postası | - | [sendgrid.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/sendgrid.md) (İngilizce) |
| **Kit** | İçerik üreticisi ve bülten odaklı | ✓ | [kit.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/kit.md) (İngilizce) |

Türkiye'de yaygın e-posta ve pazarlama otomasyonu servisleri (Related Digital, Insider One) için `tools/TURKIYE.md` → "E-posta ve pazarlama otomasyonu". Hangi aracı seçersen seç, iki şeyi kontrol et: İYS onay ve ret kayıtlarıyla eşitleme (entegrasyon var mı, yoksa sen mi kuracaksın) ve verinin yurt dışında işlenip işlenmediği (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`; hukuki tavsiye değildir).

---

## İlgili skill'ler

- **`pazarlama:pazarlama-mevzuati`**: İYS, ticari ileti onayı ve ret, KVKK, indirim ve çekiliş duyuruları
- **`pazarlama:ilk-kullanim`**: Uygulama içi ilk kullanım (e-posta bunu destekler)
- **`pazarlama:kayit-akisi`**: Kayıt formu, onay kutuları, doğrulama e-postası
- **`pazarlama:abone-kaybi`**: İptal akışı, elde tutma teklifleri ve başarısız ödeme kurtarma (e-posta bunu destekler)
- **`pazarlama:odeme-duvari`**: Deneme bitişi ve uygulama içi yükseltme anları
- **`pazarlama:fiyatlandirma`**: Kampanya fiyatı, yıllık plan, zam duyurusu
- **`pazarlama:urun-pazarlama`**: İşletme bağlamı, hitap ve marka sesi
- **`pazarlama:metin-yazarligi`**: E-postaların bağlandığı açılış sayfaları ve tam yapay zekâ kokusu listesi
- **`pazarlama:metin-duzeltme`**: Hazır taslağı düzeltmek
- **`pazarlama:soguk-eposta`**: Tanımadığın kişilere ilk e-posta
- **`pazarlama:sms-ve-whatsapp`**: Aynı akışın SMS ve WhatsApp ayağı
- **`pazarlama:lead-miknatisi`**: Besleme dizisini besleyen ücretsiz içerik
- **`pazarlama:ab-testi`**: E-posta öğelerini test etmek
- **`pazarlama:acilir-pencereler`**: E-posta toplayan açılır pencereler
- **`pazarlama:gelir-operasyonlari`**: Dizileri tetikleyen yaşam döngüsü aşamaları

## Uyarlama notları

Evrensel bölümler (temel ilkeler, dizi uzunluğu ve zamanlama, konu satırı ve önizleme metni, dizi türleri, e-posta türleri, metin yapısı, biçim, ton, uzunluk, CTA, çıktı biçimi, sorular) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` ve **Öğrenilenler** oldu; İngilizce "AI tells" listesi Türkçe karşılıklarıyla (karşıtlık açılışı, "sadece X değil", kalıp ifadeler, boş üstünlük sıfatları, bürokratik edilgen, sahte "Ynt:", sen/siz karışıklığı) yeniden yazıldı; her akış için bilgilendirme / ticari elektronik ileti ayrımı, İYS onayı, ret yolu, KVKK ve yurt dışı aktarım notu `pazarlama:pazarlama-mevzuati` bağlantısıyla eklendi; Black Friday / Cyber Monday ve mali yıl sonu örnekleri Türkiye takvimi (bayramlar, Efsane Cuma, 11.11, yılbaşı, özel günler) ile değiştirildi; SPF/DKIM/DMARC ve Gmail/Yahoo toplu gönderici kurallarını resmî belgelere dayanan teslim edilebilirlik bölümü, sipariş sonrası (e-ticaret) dizisi ve üç kitleden örnekler eklendi; başarısız ödeme ve iptal e-postaları `pazarlama:abone-kaybi`'ye yönlendirildi; araç tablosu "(İngilizce)" işaretiyle korundu, Türkiye servisleri `tools/TURKIYE.md`'ye bağlandı; referans dosyaları Türkçe adlarla uyarlandı, Türkçe örnekler dosyası eklendi; `evals/` taşınmadı.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — emails v2.1.9 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
