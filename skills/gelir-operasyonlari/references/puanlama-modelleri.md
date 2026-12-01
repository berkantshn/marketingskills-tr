# Lead Puanlama Modelleri

Ayrıntılı puanlama şablonları, iş türüne göre örnek modeller ve eşik ayarı.

## İçindekiler
- Puanlamada kullanılacak veri (KVKK)
- Açık puanlama şablonu (uyum)
- Örtük puanlama şablonu (ilgi)
- Negatif puanlama sinyalleri
- Örnek puanlama modelleri
- Eşik ayarı

---

## Puanlamada kullanılacak veri (KVKK)

Puan tablosuna yazdığın her alan kişi hakkında işlediğin bir veridir. Kısa özet, kaynak `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` (hukuki tavsiye değildir):

- **Gereken alanla sınırla.** Puanı gerçekten değiştiren ve kazanılan anlaşmalarla ilişkisi gösterilen alanları kullan; işe yaramadığı anlaşılan alanı modelden ve zenginleştirme isteğinden çıkar.
- **Şirket verisini kişi verisine tercih et.** Çalışan sayısı, sektör, şube sayısı gibi şirket özellikleri çoğu zaman kişi hakkında ayrıntıdan daha güçlü ve daha az risklidir.
- **Özel nitelikli veri yok.** Sağlık, din, siyasi görüş gibi verileri ve bunları dolaylı tahmin eden sinyalleri puanlamaya katma (`references/teyit-gerekenler.md` → "Pazarlamada özel nitelikli kişisel veri ve çocuklar").
- **Davranış verisi çerez onayına bağlıdır.** Sayfa ziyareti ve e-posta etkileşimi gibi ilgi sinyalleri, çoğu zaman pazarlama çerezleri ve izleme pikselleriyle toplanır. Onay vermeyen ziyaretçinin davranışı puana girmez; bu, puanlarda sistematik bir boşluk yaratır, modeli değerlendirirken hesaba kat.
- **İtiraz edilebilir olsun.** Kişinin, yalnız otomatik analizin aleyhine sonucuna itiraz hakkı vardır. Puanı sıralama ve önceliklendirme için kullan; reddi insan versin; puanın hangi alanlardan oluştuğunu kayıtta tut.
- **Saklama.** Puan geçmişi ve olay verisi de saklama planının parçasıdır.

---

## Açık puanlama şablonu (uyum)

### Şirket özellikleri

| Özellik | Ölçüt | Puan |
|---------|-------|------|
| **Şirket büyüklüğü** | 1-10 çalışan | +5 |
| | 11-50 çalışan | +10 |
| | 51-200 çalışan | +15 |
| | 201-1000 çalışan | +20 |
| | 1000+ çalışan | +15 (kurumsal odaklıysan +25) |
| **Sektör** | Birincil hedef sektör | +20 |
| | İkincil hedef sektör | +10 |
| | Hedef dışı sektör | 0 |
| **Ciro kademesi** | Kendi ICP'ne göre en küçük kademe | +5 |
| | İkinci kademe | +10 |
| | Üçüncü kademe | +15 |
| | En büyük kademe | +20 |
| **Bölge** | Birincil pazar | +10 |
| | İkincil pazar | +5 |
| | Hedef dışı pazar | 0 |

Türkiye'de halka açık olmayan şirketlerin cirosu çoğu zaman bilinmez ve zenginleştirme araçlarındaki tahminler zayıf olabilir. Ciro yerine çalışan sayısı, şube veya mağaza sayısı, bayi ağı büyüklüğü gibi doğrulanabilir ölçütleri kullan. Ciro kademesi kullanacaksan TL sınırlarını enflasyon nedeniyle her ayar döneminde gözden geçir.

### Kişi özellikleri

| Özellik | Ölçüt | Puan |
|---------|-------|------|
| **Ünvan** | Üst yönetim (genel müdür, şirket sahibi, CTO, CMO) | +25 |
| | Direktör / genel müdür yardımcısı | +20 |
| | Müdür | +15 |
| | Yönetici / ekip lideri | +10 |
| | Uzman | +5 |
| **Departman** | Birincil satın alan departman | +15 |
| | Yakın departman | +5 |
| | İlgisiz departman | 0 |
| **Kıdem** | Karar verici | +20 |
| | Etkileyici | +10 |
| | Son kullanıcı | +5 |

KOBİ'lerde karar çoğu zaman şirket sahibindedir ve ünvanı "Yönetici", "Kurucu" ya da hiç yazılmamış olabilir. Ünvan alanı boşsa şirket büyüklüğüyle birlikte yorumla.

### Teknoloji özellikleri

| Özellik | Ölçüt | Puan |
|---------|-------|------|
| **Kullandığı araçlar** | Tamamlayıcı araç (ör. entegre olduğun muhasebe programı, e-ticaret altyapısı) | +15 |
| | Rakip ürün | +10 (kategoriyi tanıyor) |
| | Senin yerine geçtiğin araç (ör. Excel ile takip) | +20 |
| **Teknoloji olgunluğu** | Bulut ve SaaS ağırlıklı | +10 |
| | Kurulu, eski yazılımlar | +5 |

---

## Örtük puanlama şablonu (ilgi)

Orijinal pakette sinyallerin zamanla eriyen (decay) puanları haftalık veya aylık eksilir. Platformun bunu nasıl desteklediğine bak: örneğin HubSpot'un puanlama aracında ilgi ve birleşik puanlar için puan eritme açılabilir ve olayın üzerinden geçen süreye göre 1, 3, 6 veya 12 aylık aralıklarla uygulanır; olay kurallarına zaman aralığı filtresi de eklenebilir ([HubSpot puanlama aracı](https://knowledge.hubspot.com/scoring/understand-the-lead-scoring-tool), İngilizce, 2026-12-01'de bakıldı). Haftalık eritme bu durumda zaman aralığı filtresiyle kurulur.

### Yüksek niyet sinyalleri

| Sinyal | Puan | Eritme |
|--------|------|--------|
| **Demo talebi** | +30 | Yok |
| **Fiyat sayfası ziyareti** | +20 | Haftada -5 |
| **Ücretsiz deneme kaydı** | +25 | Yok |
| **Satışla iletişim formu** | +30 | Yok |
| **WhatsApp veya telefonla fiyat/teklif sorusu** (kayda girmiş) | +30 | Yok |
| **Başarı hikâyesi sayfası (2+)** | +15 | 2 haftada -5 |
| **Karşılaştırma sayfası ziyareti** | +15 | Haftada -5 |
| **ROI hesaplayıcısı kullanımı** | +20 | 2 haftada -5 |

### Orta niyet sinyalleri

| Sinyal | Puan | Eritme |
|--------|------|--------|
| **Webinar kaydı** | +10 | Ayda -5 |
| **Webinara katılım** | +15 | Ayda -5 |
| **Teknik doküman indirme** | +10 | Ayda -5 |
| **Blog ziyareti (haftada 3+)** | +10 | 2 haftada -5 |
| **E-posta tıklaması** | Tıklama başına +5 | Ayda -2 |
| **E-posta açma (3+)** | +5 | Ayda -2 |
| **Sosyal medya etkileşimi** | +5 | Ayda -2 |

### Düşük niyet sinyalleri

| Sinyal | Puan | Eritme |
|--------|------|--------|
| **Tek blog ziyareti** | +2 | Ayda -2 |
| **Bülten açma** | +2 | Ayda -1 |
| **Tek e-posta açma** | +1 | Ayda -1 |
| **Yalnız ana sayfa ziyareti** | +1 | Haftada -1 |

### Ürün kullanım sinyalleri (PLG)

| Sinyal | Puan | Eritme |
|--------|------|--------|
| **Hesap açtı** | +15 | Yok |
| **Başlangıç adımlarını tamamladı** | +20 | Yok |
| **Temel özelliği kullandı (3+ kez)** | +25 | Etkinsiz her ay -5 |
| **Ekip arkadaşı davet etti** | +25 | Yok |
| **Kullanım sınırına takıldı** | +20 | Ayda -10 |
| **Veri dışa aktardı** | +10 | Ayda -5 |
| **Entegrasyon bağladı** (ör. muhasebe programı, pazaryeri, ödeme kuruluşu) | +15 | Yok |
| **5+ gün günlük etkin** | +20 | Etkinsiz her 2 haftada -10 |

---

## Negatif puanlama sinyalleri

| Sinyal | Puan | Not |
|--------|------|-----|
| **Rakip alan adı** | -50 | İnceleme için kendiliğinden işaretle |
| **Öğrenci adresi** (`.edu.tr` veya öğrenci alan adları) | -30 | Bazı durumlarda yine geçerli olabilir |
| **Kişisel e-posta** (Gmail, Hotmail, Yandex vb.) | -10 | Kurumsal satışta anlamlı; KOBİ ve esnafa satıyorsan küçült veya kaldır |
| **E-postalardan çıkma** | -20 | İlgi puanını düşür; ilgili diziler durur |
| **İYS'de ret** | Puanlamadan çıkar | O kanaldan ticari ileti gitmez; bütün dizileri durdur |
| **Kalıcı geri dönme (hard bounce)** | -50 | Puanlamadan çıkar |
| **İstenmeyen ileti şikâyeti** | -100 | Bütün dizilerden çıkar |
| **Ünvan: Öğrenci/Stajyer** | -25 | Satın alma yetkisi düşük |
| **Ünvan: Danışman** | -10 | Bir müşterisi için değerlendiriyor olabilir; mali müşavirler ise iyi bir yönlendirme kanalı olabilir |
| **90 gündür site ziyareti yok** | -15 | Puan eritme |
| **Geçersiz telefon numarası** | -10 | Veri kalitesi sinyali |
| **Yalnız kariyer sayfası ziyaretçisi** | -30 | Büyük ihtimalle iş arıyor |

---

## Örnek puanlama modelleri

### Model 1: PLG SaaS veya mobil uygulama (düşük anlaşma büyüklüğü, kendi kendine satın alma ağırlıklı)

**Ağırlık: %30 uyum / %70 ilgi (ürün kullanımına ağırlık ver)**

**Uyum ölçütleri:**
- Şirket büyüklüğü 10-500: +15
- Hedef sektör: +10
- Müdür ve üstü rol: +10
- Tamamlayıcı araç kullanıyor: +10

**İlgi ölçütleri:**
- Ücretsiz hesap açtı: +15
- Başlangıç adımlarını tamamladı: +20
- Temel özelliği 3+ kez kullandı: +25
- Ekip arkadaşı davet etti: +25
- Kullanım sınırına takıldı: +20
- Fiyat sayfası ziyareti: +15

**Negatif:**
- Kişisel e-posta: -10 (KOBİ hedefliyorsan kaldır)
- 14 gündür giriş yok: -15
- Rakip alan adı: -50

**MQL eşiği: 60 puan**
**Yeniden ayar: Aylık** (yüksek hacim, hızlı geri bildirim)

---

### Model 2: Kurumsal, satış odaklı (yüksek anlaşma büyüklüğü)

**Ağırlık: %60 uyum / %40 ilgi (bu büyüklükte uyum kritik)**

**Uyum ölçütleri:**
- Şirket büyüklüğü 500+: +20
- Büyük ciro kademesi veya geniş şube/bayi ağı: +15
- Hedef sektör: +15
- Direktör ve üstü ünvan: +20
- Karar verici doğrulandı: +15
- Rakip kullanıyor: +10

**İlgi ölçütleri:**
- Demo talebi: +30
- Birden çok paydaş etkileşimde: +20
- Yönetici webinarına katıldı: +15
- ROI rehberi indirdi: +10
- Fiyat sayfasını 2+ kez ziyaret etti: +15

**Negatif:**
- Şirket çok küçük (<100): -30
- Yalnız uzman düzeyinde kişi: -15
- Rakip alan adı: -50

**MQL eşiği: 75 puan**
**Yeniden ayar: Üç ayda bir** (uzun satış döngüsü, küçük örneklem)

---

### Model 3: Orta segment, karma (orta anlaşma büyüklüğü; ör. bayi ve toptan sipariş alan e-ticaret markası)

**Ağırlık: %50 uyum / %50 ilgi (dengeli)**

**Uyum ölçütleri:**
- Şirket büyüklüğü 50-1000 (veya hedef aralıkta mağaza sayısı): +15
- Hedef sektör: +10
- Müdür-direktör ünvanı: +15
- Hedef bölge: +10
- Tamamlayıcı araç kullanıyor: +10

**İlgi ölçütleri:**
- Demo, deneme veya toptan fiyat listesi talebi: +25
- Fiyat sayfası ziyareti: +15
- Başarı hikâyesi indirme: +10
- Webinara katılım: +10
- E-posta etkileşimi (3+ tıklama): +10
- Blog ziyareti (5+ sayfa): +10

**Negatif:**
- Kişisel e-posta: -10 (esnaf ve küçük mağazalara satıyorsan kaldır)
- 30 gündür etkileşim yok: -10
- Rakip alan adı: -50
- Öğrenci/stajyer ünvanı: -25

**MQL eşiği: 65 puan**
**Yeniden ayar: Üç ayda bir**

---

## Eşik ayarı

### İlk eşiği belirlemek

1. **Önce kararı ve sonucu tanımla.** Örneğin uygun bir lead'i ilk nitelendirme incelemesinde puanla ve sonraki 90 gün içinde kazanılmasını tahmin et. Satış döngüne uygun bir süre kullan. MQL'e hiç terfi etmemiş lead'ler dâhil bütün uygun lead grubunu seç; kazanılan ve kaybedilen sonuçları tut, sonucu henüz belli olmayanları gözlem süreleri dolana kadar ayrı tut.
2. **Özellikleri karar anındaki hâliyle yeniden kur.** Yalnız o anda mevcut olan özellikleri ve olayları, CRM'in onları gerçekten aldığı zamanla kullan. Bugünkü CRM değerleri ve lead'in tüm geçmiş etkinliği tarihsel anlık görüntü değildir. Puanlama kesim anından sonra olan aşama değişikliklerini, kapanış durumunu, başlangıç adımlarını ve ekip arkadaşı davetlerini dışarıda bırak. Kesim anından önceki ürün olayları geçerli PLG sinyalleridir. Geçmiş yoksa ileriye dönük anlık görüntü topla ve geriye dönük değerlendirmeyi eksik diye etiketle.
3. **Ayardan önce böl.** Ağırlıkları geliştirmek ve eşiği seçmek için önceki grupları kullan; daha sonraki, sonucu tam gözlenmiş bir grubu dokunulmamış test grubu olarak ayır. Geliştirme grubunun sonuç etiketleri, test grubundaki ilk nitelendirme kararından önce olgunlaşmış ve mevcut olmalı; sonuç pencereleri bu eğitim kesimini aşan grupları dışarıda bırak veya ertele. Aynı hesaba ait kişi ve anlaşmaların bölümler arasında sızmasına izin verme. Test grubunu değerlendirmeden önce özellik kurallarını, ağırlıkları ve eşiği dondur; bunları asla onun sonuçlarına göre ayarlama. Bkz. [veri sızıntısı rehberi](https://scikit-learn.org/stable/common_pitfalls.html#data-leakage) ve [zaman sıralı doğrulama](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html) (İngilizce).
4. **Eşiği maliyet ve satış kapasitesine göre seç.** Geliştirme verisinde isabeti (işaretlenen lead'ler içinde kazanılanlar), yakalamayı (bütün kazananlar içinde işaretlenenler), yanlış alarmları, kaçan kazançları ve iş yükünü mevcut yönlendirme kuralıyla karşılaştır. Kazanılanların %80'ini yakalamak tek başına yararlı bir eşik göstermez: satışın kaç kazanmayan lead'le uğraşacağı hakkında bir şey söylemez.
5. **Dondurulmuş kuralı test grubunda değerlendir.** Grup tarihlerini, kesim ve sonuç süresini, uygun ve sonuçlanmış sayıları, isabet/yakalamayı, yanlış pozitif/negatif sayılarını ve etiketli varsayımlar altında beklenen inceleme maliyetini veya katkıyı raporla. Aynı topluluğu mevcut kuralla karşılaştır. Küçük veya eksik gruplar sonuç vermez; geriye dönük bir puan, ek gelirin kanıtı değildir. Geniş kullanıma almadan önce izleme ve geri alma planıyla pilot yap.

**Sızıntı örneği (temsilî):** Bir lead nitelendirme anında 20 puandır; müşteri olduktan sonra başlangıç adımları için 20, ekip arkadaşı davet ettiği için 25 puan daha kazanır. Bugünkü kaydı puanlamak 65 verir ve 60 puanlık eşiği geçiyor gibi görünür. Nitelendirme anındaki gerçek puan 20'dir; sonradan gelen 45 puan, kuralın bu kazancı yakalayacağını iddia etmek için kullanılamaz.

[HubSpot'un puanlama belgesi](https://knowledge.hubspot.com/scoring/understand-the-lead-scoring-tool) (İngilizce) uyum, ilgi ve birleşik puanları; mevcut kayıt özelliklerini ve zaman aralığı filtreli olayları puanlamayı anlatır. Bu ürün özellikleri, geçmişteki bir nitelendirme kararında neyin bilindiğini kendiliğinden yeniden kurmaz.

### Ayar sıklığı

| İş türü | Yeniden ayar sıklığı | Neden |
|---------|----------------------|-------|
| PLG / yüksek hacim | Aylık | Hızlı geri bildirim, bol veri |
| Orta segment | Üç ayda bir | Orta uzunlukta döngü |
| Kurumsal | Üç ila altı ayda bir | Uzun döngü, küçük örneklem |

### Ayar adımları

1. **Uygun grubu karar anı görüntüleri ve olgunlaşmış sonuçlarla yeniden kur;** eşiğin altındaki lead'leri de dâhil et. Yalnız MQL verisi, dışarıda kalan lead'lerdeki kaçan kazançları ölçemez.
2. **Dondurulmuş modeli gerçek sonuçlarla ve mevcut yönlendirme kuralıyla** aynı toplulukta karşılaştır. İsabeti, yakalamayı, yanlış pozitif/negatifleri ve satış iş yükünü örneklem büyüklükleriyle raporla.
3. **Ağırlık ve eşik değişikliklerini yalnız geliştirme verisinde öner.** Pazar kaymasını eksik geçmişten, değişen tanımlardan ve geciken sonuç etiketlerinden ayır.
4. **Adayı terfiden önce yeni, daha sonraki bir test grubunda doğrula.** Bir değişikliği seçmek için kullanılan test grubu geliştirme verisine dönüşür; bir sonraki karar için dokunulmamış başka bir grup sakla.
5. **Modeli sürümle ve karar kaydını koru:** özellik kesim kuralları, grup tarihleri, ağırlıklar, eşik, sonuçlar, sorumlu ve geri alma planı. Değişiklikleri satışa duyur ve pilotu izle.

### Modelin yeniden ayar istediğini gösteren işaretler

- MQL'den SQL'e kabul oranı %30'un altına düşer
- Satış MQL'leri sürekli "hazır değil" diye reddeder
- Yüksek puanlılar dönüşmez, düşük puanlılar dönüşür
- MQL hacmi gelirle orantısız artar
- Son ayardan beri yeni ürün veya pazar değişikliği oldu
- Çerez onay oranı değişti (ilgi sinyallerinin kapsamı da değişir)
