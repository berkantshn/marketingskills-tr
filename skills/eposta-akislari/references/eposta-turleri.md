# E-posta Türleri

Yaşam döngüsü ve kampanya e-postaları için kapsamlı rehber. Denetim listesi ve uygulama başvurusu olarak kullan.

Her türün yanında **ileti türü** satırı var. Bilgilendirme iletisi onay gerektirmez; ticari elektronik ileti yalnız İYS'de onayı kayıtlı alıcılara gider (tacir ve esnafta onay şartı yoktur ama İYS'de ret kaydı kontrol edilir). Bilgilendirme iletisine indirim, kampanya veya başka bir ürünün tanıtımı eklenirse ileti ticarileşir. Etiketler genel eğilimdir; sınır durumda hukukçuna danış. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`. Hukuki tavsiye değildir.

## İçindekiler
- İlk kullanım e-postaları (yeni kullanıcı dizisi, yeni müşteri dizisi, kritik adım hatırlatması, yeni kullanıcı daveti)
- Elde tutma e-postaları (ücretli pakete geçiş, üst pakete geçiş, yorum isteği, önleyici destek, kullanım raporu, NPS anketi, tavsiye programı)
- Fatura e-postaları (yıllık plana geçiş, başarısız ödeme kurtarma, iptal anketi, yaklaşan yenileme hatırlatması)
- Kullanım e-postaları (günlük/haftalık/aylık özet, olay ve kilometre taşı bildirimleri)
- Geri kazanım e-postaları (süresi biten denemeler, iptal eden müşteriler)
- Kampanya e-postaları (aylık özet/bülten, sezon kampanyaları, ürün güncellemeleri, sektör haberleri, fiyat değişikliği)
- E-posta denetim listesi

## İlk kullanım e-postaları

### Yeni kullanıcı dizisi
**Tetikleyici**: Kullanıcı kaydolur (ücretsiz veya deneme)
**Amaç**: Kullanıcıyı etkinleştirmek, aha anına götürmek
**Tipik dizi**: 14 günde 5-7 e-posta
**İleti türü**: Kullanım yardımı bilgilendirme; yükseltme önerisi ticari

- E-posta 1: Hoş geldin + tek sonraki adım (hemen)
- E-posta 2: Hızlı kazanım / başlangıç (1. gün)
- E-posta 3: Ana özellik (3. gün)
- E-posta 4: Başarı hikâyesi / sosyal kanıt (5. gün)
- E-posta 5: Hal hatır + yardım teklifi (7. gün)
- E-posta 6: İleri düzey ipucu (10. gün)
- E-posta 7: Yükseltme önerisi veya sonraki kilometre taşı (14. gün)

**Temel ölçütler**: Aktivasyon oranı, özellik benimseme

---

### Yeni müşteri dizisi
**Tetikleyici**: Kullanıcı ücretli pakete geçer
**Amaç**: Satın alma kararını pekiştirmek, benimsemeyi artırmak, erken churn'ü (abone kaybını) azaltmak
**Tipik dizi**: 14 günde 3-5 e-posta
**İleti türü**: Çoğunlukla bilgilendirme (satın alınan hizmetin kullanımı)

- E-posta 1: Teşekkür + sırada ne var (hemen)
- E-posta 2: Tam değeri almak için kurulum kontrol listesi (2. gün)
- E-posta 3: Ücretli özellikler için ipuçları (5. gün)
- E-posta 4: Benzer bir müşterinin başarı hikâyesi (7. gün)
- E-posta 5: Hal hatır + destek kaynakları (14. gün)

**Önemli nokta**: Yeni kullanıcı dizisinden farklıdır; karar verdiler. Dönüşüme değil, pekiştirmeye ve genişlemeye odaklan.

---

### Kritik kurulum adımı hatırlatması
**Tetikleyici**: Kullanıcı belirli bir süre sonra kritik bir kurulum adımını tamamlamadı
**Amaç**: Yüksek değerli eylemin tamamlanmasını sağlamak
**Biçim**: Tek e-posta veya 2-3 e-postalık mini dizi
**İleti türü**: Bilgilendirme

**Örnek tetikleyiciler**:
- 48 saat sonra hâlâ entegrasyonu (ör. pazaryeri mağazası, e-Arşiv) bağlamadı
- 3 gün sonra hâlâ ekip arkadaşı davet etmedi
- 24 saat sonra hâlâ profilini tamamlamadı

**Metin yaklaşımı**:
- Neye başladığını hatırlat
- Bu adımın neden önemli olduğunu anlat
- Kolaylaştır (adımı tamamlayacağı yere doğrudan bağlantı)
- Takıldıysa yardım teklif et

---

### Yeni kullanıcı daveti
**Tetikleyici**: Mevcut kullanıcı bir ekip arkadaşını davet eder
**Amaç**: Davet edilen kişiyi etkinleştirmek
**Alıcı**: Davet edilen kişi
**İleti türü**: Davet, mevcut bir kullanıcının talebiyle gider; tanıtım eklenmemeli. Davet edilenin henüz seninle bir ilişkisi olmadığı için sınır durumdur; hatırlatma sayısını az tut. Teyit bekliyor: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md` ("Mesaj türü sınır durumları").

- E-posta 1: Davet edildin (hemen)
- E-posta 2: Kabul edilmediyse hatırlatma (2. gün)
- E-posta 3: Son hatırlatma (5. gün)

**Metin yaklaşımı**:
- Daveti gönderenin adını kullan
- Neye katıldığını anlat
- Daveti kabul etmek için tek CTA
- Sosyal kanıt isteğe bağlı

---

## Elde tutma e-postaları

### Ücretli pakete geçiş
**Tetikleyici**: Ücretsiz kullanıcı etkin kullanım gösteriyor veya deneme bitiyor
**Amaç**: Ücretsizden ücretliye dönüştürmek
**Tipik dizi**: 3-5 e-posta
**İleti türü**: Ticari (deneme bitiş tarihini bildiren sade bir hatırlatma bilgilendirme sayılabilir)

**Tetikleyici seçenekleri**:
- Zamana bağlı (denemenin 10., 12., 14. günü)
- Davranışa bağlı (kullanım sınırına ulaştı, ücretli özelliği denedi)
- Etkileşime bağlı (çok aktif ücretsiz kullanıcı)

**Dizi yapısı**:
- Değer özeti: Ne başardı
- Özellik karşılaştırması: Neyi kaçırıyor
- Sosyal kanıt: Kimler yükseltti
- Aciliyet: Deneme bitiyor, sınırlı süreli teklif (gerçekse)
- Son: Son hatırlatma + kolay yol

Uygulama içi yükseltme ekranları için `pazarlama:odeme-duvari`.

---

### Üst pakete geçiş
**Tetikleyici**: Kullanıcı paket sınırlarına yaklaşıyor veya üst paketteki özellikleri kullanmaya çalışıyor
**Amaç**: Bir üst pakete geçirmek
**Biçim**: Tek e-posta veya 2-3 e-postalık dizi
**İleti türü**: Ticari. "Kotanın %90'ını doldurdun" bildirimi tek başına bilgilendirmedir; "üst pakete geç" önerisi eklenince ticarileşir.

**Tetikleyici örnekleri**:
- Kullanıcı sayısı sınırının %80'i doldu
- Depolama veya kullanım sınırının %90'ı doldu
- Üst paket özelliğini kullanmaya çalıştı
- Yoğun kullanıcı davranışı

**Metin yaklaşımı**:
- Büyümesini takdir et (olumlu çerçeve)
- Üst paketin neyi açtığını göster
- Değeri maliyete göre sayıyla göster (TL, KDV dâhil)
- Kolay yükseltme yolu

---

### Yorum isteği
**Tetikleyici**: Müşteri kilometre taşı (30/60/90. gün, önemli bir başarı, çözülmüş destek talebi)
**Amaç**: G2, Capterra, App Store, Google Play, Google İşletme Profili veya pazaryeri yorumlarında sosyal kanıt üretmek
**Biçim**: Tek e-posta
**İleti türü**: Belirsiz. Satın almadan sonra tek seferlik, tanıtımsız memnuniyet anketi İYS'nin aktardığı Bakanlık görüşüne göre onaysız gidebilir; platformda yorum bırakma isteği bu görüşte açıkça yer almıyor. Güvenli yol: onaylı listeye göndermek ya da onaysızlara tanıtımsız tek bir istekle yetinmek. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` bölüm 5, `references/teyit-gerekenler.md` ("Mesaj türü sınır durumları").

**En iyi zamanlama**:
- Olumlu bir destek deneyiminden sonra
- Ölçülebilir bir sonuca ulaştıktan sonra
- Yenilemeden sonra
- Fatura sorunu veya hatadan sonra DEĞİL

**Metin yaklaşımı**:
- Müşteri olduğu için teşekkür et
- Mümkünse somut değeri veya kilometre taşını an
- Yorumların neden önemli olduğunu anlat (başkalarının karar vermesine yardım eder)
- Yorum sayfasına doğrudan bağlantı
- Kısa tut; bu bir rica

Yorumu yalnız ürünü satın alanların yapabilmesi ve yorumların seçilmeden yayınlanması gibi kurallar için `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (hukuki tavsiye değildir).

---

### Önleyici destek
**Tetikleyici**: Zorlanma belirtileri (kullanımda düşüş, başarısız işlemler, hata alma)
**Amaç**: Risk altındaki kullanıcıyı kurtarmak, deneyimi iyileştirmek
**Biçim**: Tek e-posta
**İleti türü**: Bilgilendirme (satış önerisi eklenmedikçe)

**Tetikleyici örnekleri**:
- Kullanım haftadan haftaya belirgin düştü
- Bir işlemi birkaç kez denedi, başaramadı
- Yardım sayfalarını tekrar tekrar açtı
- Aynı kurulum adımında takılı kaldı

**Metin yaklaşımı**:
- Gerçek ilgi tonu
- Veri izin veriyorsa somut ol: "X'i birkaç kez denediğini gördük"
- Doğrudan yardım teklif et (yalnız yardım sayfası bağlantısı değil)
- Destek ekibinden veya müşteri başarısı sorumlusundan kişisel
- Satış yok, yalnız yardım

Risk sinyalleri ve elde tutma stratejisi için `pazarlama:abone-kaybi`.

---

### Kullanım raporu
**Tetikleyici**: Zamana bağlı (haftalık, aylık, çeyreklik)
**Amaç**: Değeri göstermek, etkileşimi artırmak, churn'ü azaltmak
**Biçim**: Tek e-posta, düzenli
**İleti türü**: Bilgilendirme (raporun altına kampanya bloğu koyarsan ticarileşir)

**İçerik**:
- Ana ölçütler ve etkinlik özeti
- Önceki dönemle karşılaştırma
- Başarılar ve kilometre taşları
- İyileştirme önerileri
- Daha fazlasını keşfetmeye hafif CTA

**Örnekler**:
- "Bu ay 14 faturayı zamanında tahsil ettin"
- "Ekibin bu ay 38 sipariş paketledi"
- "Bu ay 22 gün antrenman yaptın"

**Önemli nokta**: Kendini iyi hissettirsin ve sağlanan değeri hatırlatsın.

---

### NPS anketi
**Tetikleyici**: Zamana bağlı (çeyreklik) veya olaya bağlı (kilometre taşı sonrası)
**Amaç**: Memnuniyeti ölçmek, tavsiye edenleri ve kötüleyenleri belirlemek
**Biçim**: Tek e-posta
**İleti türü**: Belirsiz. İYS'nin aktardığı Bakanlık görüşü yalnız satın almadan sonra, makul sürede ve bir defaya mahsus gönderilen tanıtımsız memnuniyet anketini onaysız sayıyor; çeyreklik gibi tekrarlayan NPS anketleri bu görüşün kapsamında açıkça yok. Güvenli yol: tekrarlayan anketi onaylı listeye göndermek, sınır durumda hukukçuna sormak. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` bölüm 5, `references/teyit-gerekenler.md` ("Mesaj türü sınır durumları").

NPS (Net Promoter Score, tavsiye puanı): "Bizi bir arkadaşına tavsiye etme olasılığın 0-10 arası kaç?" sorusuna dayanan ölçüt.

**İyi uygulamalar**:
- Basit tut: önce yalnız NPS sorusu
- Puana göre "neden" için takip formu
- Kişisel gönderen (kurucu, genel müdür, müşteri başarısı sorumlusu)
- Geri bildirimi nasıl kullanacağını söyle

**Puana göre takip**:
- Tavsiye edenler (9-10): Teşekkür + yorum veya tavsiye isteği
- Pasifler (7-8): 10 olması için ne gerektiğini sor
- Kötüleyenler (0-6): Sorunu anlamak için kişisel iletişim

---

### Tavsiye programı
**Tetikleyici**: Müşteri kilometre taşı, yüksek NPS puanı veya kampanya
**Amaç**: Tavsiye getirmek
**Biçim**: Tek e-posta veya dönemsel hatırlatmalar
**İleti türü**: Ticari

**İyi zamanlama**:
- Olumlu NPS cevabından sonra
- Müşteri bir sonuca ulaştıktan sonra
- Yenilemeden sonra
- Sezon kampanyalarında

**Metin yaklaşımı**:
- Başarısını hatırlat
- Tavsiye teklifini açıkça anlat
- Paylaşmayı kolaylaştır (kişiye özel bağlantı)
- Hem onun hem davet ettiği kişinin ne kazanacağını göster

Program tasarımı için `pazarlama:tavsiye-programi`.

---

## Fatura e-postaları

Başarısız ödeme kurtarma (dunning), iptal akışı ve iptal anketinin tasarımı `pazarlama:abone-kaybi` skill'inde ayrıntılı olarak var: Türkiye'deki ret nedenleri, iyzico/PayTR ve App Store / Google Play kurtarma süreçleri, Türkçe hatırlatma şablonları. Burada yalnız akış içindeki yerleri özetleniyor.

### Yıllık plana geçiş
**Tetikleyici**: Aylık abonenin yenileme zamanı veya kampanya
**Amaç**: Aylıktan yıllığa geçirmek (yaşam boyu değeri artırmak, churn'ü azaltmak)
**Biçim**: Tek e-posta veya 2 e-postalık dizi
**İleti türü**: Ticari

**Değer önerisi**:
- Tasarrufu TL olarak hesapla
- Varsa ek faydalar
- Bugünkü fiyatı sabitleme mesajı (Türkiye'de zamların sık olduğu dönemlerde güçlü bir gerekçedir)
- Tek tıkla geçiş

**En iyi zamanlama**:
- Aylık yenileme tarihine yakın
- Yıl sonu / yeni yıl
- 3-6 aylık sadakatten sonra
- Zam duyurusu (eski fiyatı sabitleme fırsatı)

Fiyat ve paket kurgusu için `pazarlama:fiyatlandirma`.

---

### Başarısız ödeme kurtarma
**Tetikleyici**: Ödeme alınamaz
**Amaç**: Geliri kurtarmak, müşteriyi tutmak
**Tipik dizi**: 7-14 günde 3-4 e-posta
**İleti türü**: Bilgilendirme (içine indirim kodu koyma)

Dizi yapısı, Türkiye'ye özgü ret nedenleri (kart limiti, internet alışverişine kapalı kart, 3D Secure) ve Türkçe şablonlar: `pazarlama:abone-kaybi`.

---

### İptal anketi
**Tetikleyici**: Kullanıcı aboneliğini iptal eder
**Amaç**: Nedeni öğrenmek, kurtarma fırsatı
**Biçim**: Tek e-posta (hemen), uygulama içi anketi atlayanlara
**İleti türü**: Belirsiz; Bakanlık görüşü satın alma sonrası tek seferlik anketten söz ediyor, iptal sonrası anketi açıkça kapsamıyor. Tanıtımsız ve tek seferlik tut; anketin yanına geri dönüş teklifi eklenince ticari (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` bölüm 5)

Anket seçenekleri ve nedene göre teklif eşlemesi: `pazarlama:abone-kaybi`. İptal onayı ayrıca kalıcı bir yolla (e-posta) bildirilmeli; anket bu onayın yerine geçmez.

---

### Yaklaşan yenileme hatırlatması
**Tetikleyici**: Yenilemeden belirli gün önce (yıllık planlarda yaygın olarak 14 veya 30 gün)
**Amaç**: Sürpriz tahsilat olmasın, genişleme fırsatı
**Biçim**: Tek e-posta
**İleti türü**: Bilgilendirme (paket yükseltme önerisi eklenirse ticari)

**İçerik**:
- Yenileme tarihi ve tutarı (KDV dâhil)
- Yenilemenin neleri kapsadığı
- Ödeme bilgisini veya paketi nasıl güncelleyeceği, nasıl iptal edeceği
- Fiyat veya özelliklerde değişiklik (varsa)

Belirli süreli bir aboneliğin tüketicinin onayı olmadan kendiliğinden aynı süre uzaması mevzuatta sınırlanmıştır; yıllık plan için bu e-posta yalnız hatırlatma değil, açık onay isteme yeri olabilir. Dijital abonelikte yenilemeden önce ayrıca bildirim gönderme yükümlülüğü yok; belirli süreli planda yükümlülük süre bitmeden onay almaktır. Aylık planın durumu hâlâ açık. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` bölüm 7. Hukuki tavsiye değildir.

---

## Kullanım e-postaları

### Günlük / haftalık / aylık özet
**Tetikleyici**: Zamana bağlı
**Amaç**: Etkileşimi artırmak, değeri göstermek
**Biçim**: Tek e-posta, düzenli
**İleti türü**: Bilgilendirme

**Sıklığa göre içerik**:
- **Günlük**: Bildirimler, kısa istatistikler (yoğun kullanılan ürünlerde)
- **Haftalık**: Etkinlik özeti, öne çıkanlar, öneriler
- **Aylık**: Kapsamlı rapor, başarılar, hesaplanabiliyorsa yatırım getirisi

**Yapı**:
- Bir bakışta ana ölçütler
- Dikkat çeken başarılar
- Etkinlik dökümü
- Öneriler / sırada ne denenebilir
- Ayrıntıya inmek için CTA

**Kişiselleştirme**: Gerçek kullanımına dayanmalı. Boş rapor, hiç rapor olmamasından kötüdür.

---

### Olay ve kilometre taşı bildirimleri
**Tetikleyici**: Belirli bir başarı veya olay
**Amaç**: Kutlamak, etkileşimi sürdürmek
**Biçim**: Olay başına tek e-posta
**İleti türü**: Bilgilendirme

**Kilometre taşı örnekleri**:
- İlk [eylem] tamamlandı
- 10. / 100. [şey] oluşturuldu
- Hedefe ulaşıldı
- Ekip iş birliği kilometre taşı
- Kullanım serisi

**Metin yaklaşımı**:
- Kutlama tonu, ama ünlem yağmuru değil
- Somut başarı
- Bağlam (öncekiyle veya başkalarıyla kıyas)
- Sırada ne var / sonraki kilometre taşı

---

## Geri kazanım e-postaları

Her ikisi de ticaridir; yalnız onaylı alıcılara gider.

### Süresi biten denemeler
**Tetikleyici**: Deneme dönüşüm olmadan bitti
**Amaç**: Dönüştürmek veya yeniden etkileşim
**Tipik dizi**: 30 günde 3-4 e-posta

**Dizi yapısı**:
- E-posta 1 (bitişten 1 gün sonra): Deneme bitti, kaçırdıkların bunlar
- E-posta 2 (7. gün): Seni ne durdurdu? (geri bildirim topla)
- E-posta 3 (14. gün): Teşvik teklifi (indirim, uzatılmış deneme)
- E-posta 4 (30. gün): Son temas, kapı açık

**Segmentasyon**: Deneme sırasındaki etkileşime göre farklı yaklaşım:
- Yüksek etkileşim: Dönüşümün önündeki sürtünmeyi kaldır
- Düşük etkileşim: Yeni bir başlangıç ve daha fazla kurulum desteği öner
- Hiç etkileşim yok: Ne olduğunu sor, tanıtım veya görüşme öner

---

### İptal eden müşteriler
**Tetikleyici**: İptalden sonra geçen süre (30, 60, 90 gün)
**Amaç**: Kaybedilen müşteriyi geri kazanmak
**Tipik dizi**: 90 güne yayılmış 2-3 e-posta

**Dizi yapısı**:
- E-posta 1 (30. gün): Gittiğinden beri ne değişti
- E-posta 2 (60. gün): [Yaygın neden]i çözdük
- E-posta 3 (90. gün): Geri dönüş için özel teklif

**Metin yaklaşımı**:
- Suçluluk yükleme, yalvarma
- Gerçek güncellemeler ve iyileştirmeler
- Biliniyorsa iptal nedenine göre kişiselleştir
- Geri dönüşü kolaylaştır

**Önemli nokta**: İptal nedenleri giderildiyse geri dönme olasılıkları daha yüksektir. İptal eden müşteri ticari ileti onayını da geri çekmiş olabilir; göndermeden önce İYS'de güncel durumu kontrol et.

---

## Kampanya e-postaları

Bu bölümdeki e-postaların hepsi ticaridir.

### Aylık özet / bülten
**Tetikleyici**: Zamana bağlı (aylık)
**Amaç**: Etkileşim, marka görünürlüğü, içerik dağıtımı
**Biçim**: Tek e-posta, düzenli

**İçerik karışımı**:
- Ürün güncellemeleri ve ipuçları
- Müşteri hikâyeleri
- Eğitici içerik
- Şirket haberleri
- Sektör içgörüleri

**İyi uygulamalar**:
- Tutarlı gönderim günü ve saati
- Kolay taranan biçim
- Farklı içerik türleri
- Tek ana CTA odağı
- Abonelikten çıkılması sorun değil; listeyi sağlıklı tutar

---

### Sezon kampanyaları
**Tetikleyici**: Takvim olayları
**Amaç**: Zamanında bir teklifle dönüşüm sağlamak
**Biçim**: Kampanya patlaması (2-4 e-posta)

**Türkiye'deki yaygın fırsatlar**:
- Ramazan ve Kurban Bayramı (tarihler her yıl kayar)
- Efsane Cuma / Black Friday (Kasım), 11.11
- Yılbaşı (yeni başlangıç, yıllık planlama)
- Sevgililer Günü, Anneler Günü, Babalar Günü
- Okul açılışı, yaz sezonu
- Sektöre özel dönemler (ör. muhasebe yazılımında beyanname dönemleri)
- Kurumsal müşteride yıl sonu bütçe dönemi

**Dizi yapısı**:
- Duyuru: Teklifin açıklanması
- Hatırlatma: Kampanyanın ortasında
- Son gün: Bitişten önce

İndirim duyurusunda indirim öncesi fiyat kuralı ile başlangıç ve bitiş tarihi zorunluluğu: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`. Çekiliş duyurusu: `references/cekilis-ve-kampanya.md`. Hukuki tavsiye değildir.

---

### Ürün güncellemeleri
**Tetikleyici**: Yeni özellik yayını
**Amaç**: Benimseme, etkileşim, ivme göstermek
**Biçim**: Büyük her yayın için tek e-posta
**İleti türü**: Müşterinin kullandığı hizmetteki değişikliği bildiriyorsa bilgilendirmeye yakın; yeni ücretli özelliği tanıtıyorsa ticari

**İçerik**:
- Ne yeni (açık ve sade)
- Neden önemli (yalnız özellik değil, fayda)
- Nasıl kullanılır (doğrudan bağlantı)
- Kim istedi (topluluğa teşekkür)

**Segmentasyon**: İlgiye göre hedeflemeyi düşün:
- En çok fayda görecek kullanıcılar
- Özelliği isteyen kullanıcılar
- Önce yoğun kullanıcılar (beta hissi için)

---

### Sektör haberleri özeti
**Tetikleyici**: Zamana bağlı (haftalık veya aylık)
**Amaç**: Düşünce liderliği, etkileşim, marka değeri
**Biçim**: Derlenmiş bülten

**İçerik**:
- Seçilmiş haberler ve bağlantılar
- Senin yorumun
- Okur için ne anlama geldiği
- Ürününün nasıl yardımcı olduğu

**En uygun olduğu yer**: Müşterilerin sektör gelişmelerini önemsediği B2B ürünler (ör. e-ticaret satıcıları için pazaryeri komisyon ve kural değişiklikleri).

---

### Fiyat değişikliği
**Tetikleyici**: Fiyat değişikliği duyurusu
**Amaç**: Şeffaf iletişim, churn'ü en aza indirmek
**Biçim**: Tek e-posta (büyük değişikliklerde dizi)
**İleti türü**: Mevcut aboneye sözleşme koşullarındaki değişikliği bildiren e-posta bilgilendirmedir; yanına başka paket tanıtımı eklenirse ticarileşir

**Zaman çizelgesi**:
- Değişiklikten 30-60 gün önce duyuru
- 14 gün önce hatırlatma
- 7 gün önce son bildirim

**Metin yaklaşımı**:
- Açık, doğrudan, şeffaf
- Nedenini anlat (sunulan değer, artan maliyetler)
- Mümkünse mevcut müşteriye eski fiyatı bir süre koru
- Seçenek sun (yıllık plana geçip fiyat sabitleme, paket düşürme, iptal)

**Önemli**: Zam bile olsa dürüstlük ve önceden haber güven kurar. Türkiye'de zamlar sık olduğundan duyuru dili zamanla müşterinin gözünde bir alışkanlığa dönüşür; her seferinde aynı kalıp cümleyi kullanma. Abonelikte koşul değişikliği tüketiciye fesih hakkı doğurabilir. Mevzuat zam için asgari bir bildirim süresi koymuyor (yukarıdaki çizelge iyi uygulamadır); güvenli yol artışı yürürlükten makul süre önce e-postayla bildirmek, artış yöntemini sözleşmede açık yazmak ve kabul etmeyene cezasız, kolay iptal sunmak: `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` bölüm 14 (hukuki tavsiye değildir). Zam iletişimi için `pazarlama:fiyatlandirma`.

---

## E-posta denetim listesi

Mevcut e-posta programını denetlemek için kullan.

### Temel
- [ ] Her akış bilgilendirme veya ticari olarak etiketlenmiş
- [ ] Ticari akışlar yalnız İYS'de onayı olanlara gidiyor
- [ ] Ret bağlantısı her ticari e-postada var ve ret İYS'ye bildiriliyor
- [ ] Bilgilendirme e-postalarında kampanya bloğu yok
- [ ] SPF, DKIM, DMARC kurulu; tek tıkla abonelikten çıkma çalışıyor
- [ ] Hitap (sen/siz) bütün akışlarda aynı

### İlk kullanım
- [ ] Yeni kullanıcı dizisi
- [ ] Yeni müşteri dizisi
- [ ] Kritik kurulum adımı hatırlatmaları
- [ ] Yeni kullanıcı davet dizisi

### Elde tutma
- [ ] Ücretli pakete geçiş dizisi
- [ ] Üst pakete geçiş tetikleyicileri
- [ ] Yorum isteği (doğru zamanda)
- [ ] Önleyici destek
- [ ] Kullanım raporları
- [ ] NPS anketi
- [ ] Tavsiye programı e-postaları

### Fatura
- [ ] Yıllık plana geçiş kampanyası
- [ ] Başarısız ödeme kurtarma dizisi
- [ ] İptal anketi ve iptal onayı
- [ ] Yaklaşan yenileme hatırlatmaları

### Kullanım
- [ ] Günlük / haftalık / aylık özetler
- [ ] Önemli olay bildirimleri
- [ ] Kilometre taşı kutlamaları

### Geri kazanım
- [ ] Süresi biten deneme dizisi
- [ ] İptal eden müşteri dizisi

### Kampanyalar
- [ ] Aylık özet / bülten
- [ ] Türkiye takvimine göre sezon kampanyası planı
- [ ] Ürün güncellemesi duyuruları
- [ ] Fiyat değişikliği iletişimi

### E-ticarete özel
- [ ] Sipariş onayı, kargo ve teslimat e-postaları
- [ ] Terk edilen sepet dizisi
- [ ] Sipariş sonrası kullanım ve yorum isteği
- [ ] Sarf ürünlerde yeniden sipariş hatırlatması
