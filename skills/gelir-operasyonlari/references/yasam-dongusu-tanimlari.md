# Yaşam Döngüsü Aşama Tanımları

Lead yaşam döngüsü aşamaları için eksiksiz şablonlar, iş türüne göre MQL ölçütleri, SLA'lar, ret ve geri dönüşüm akışları.

## İçindekiler
- Aşama şablonları
- İş türüne göre MQL ölçüt şablonları
- SLA şablonları
- Lead reddi ve geri dönüşüm
- Giden satış aşamaları

---

## Aşama şablonları

### Abone

**Giriş ölçütü:**
- Bloga, bültene veya içerik güncellemelerine kaydoldu
- Şirket bilgisi gerekmez

**Çıkış ölçütü:**
- Form veya zenginleştirme yoluyla şirket bilgisi verir
- Bir oturumda 3 veya daha fazla sayfa gezer
- Form arkasındaki bir içeriği indirir

**Sahibi:** Pazarlama (otomatik)

**Girişte yapılanlar:**
- Bülten besleme akışına ekle (bültene kaydolurken verilen e-posta onayıyla; onay İYS'ye kaydedilir)
- İlgi puanını izlemeye başla

---

### Lead

**Giriş ölçütü:**
- Adı, e-postası ve şirketi belli bir kişi
- Form, zenginleştirme veya içe aktarmadan gelebilir; WhatsApp veya telefonla gelen talepler de buraya girer

**Çıkış ölçütü:**
- MQL eşiğine ulaşır (uyum + ilgi)
- Pazarlama veya SDR tarafından elle nitelendirilir

**Sahibi:** Pazarlama

**Girişte yapılanlar:**
- Kişi verisini yalnız puanlama ve yönlendirme için gereken alanlarla zenginleştir (şirket büyüklüğü, sektör, rol)
- Puanlamaya başla
- İlgili besleme akışına ekle (yalnız İYS'de e-posta onayı varsa veya alıcı tacir/esnafsa ve ret kontrolü yapıldıysa)
- Kaynağı ve toplama tarihini kaydet

---

### MQL (pazarlama nitelikli lead)

**Giriş ölçütü:**
- Uyum puanı eşiğini VE ilgi puanı eşiğini karşılar
- VEYA yüksek niyetli bir eylemde bulunur (demo talebi, fiyat sayfası + form)

**Çıkış ölçütü:**
- Satış kabul eder (SQL olur)
- Satış reddeder (ret koduyla besleme akışına geri döner)
- SLA içinde cevap yok (yöneticiye taşınır)

**Sahibi:** Pazarlama → satış (devir)

**Girişte yapılanlar:**
- Atanan satış temsilcisine anında bildirim
- 4 saatlik SLA ile takip görevi
- Pazarlama besleme dizilerini duraklat
- Satışa bağlam olsun diye son etkinlikleri kayda geçir

---

### SQL (satış nitelikli lead)

**Giriş ölçütü:**
- Satış temsilcisi nitelendirme görüşmesi yaptı
- Bütçe, yetki, ihtiyaç ve zamanlamadan en az 2'si doğrulandı

**Çıkış ölçütü:**
- Tahmini değeriyle fırsat açıldı
- Elendi (ret koduyla geri dönüşüme gider)

**Sahibi:** Satış (SDR veya AE)

**Girişte yapılanlar:**
- CRM'de yaşam döngüsü aşamasını güncelle
- SDR nitelendirdiyse AE'ye bildir
- Görüşme hâlâ başlamadıysa satış dizisini başlat (kanal onayı ve ret kontrolüyle)

---

### Fırsat

**Giriş ölçütü:**
- CRM'de resmî fırsat kaydı açıldı
- Anlaşma değeri, kapanış tarihi ve aşama atandı

**Çıkış ölçütü:**
- Kazanıldı veya kaybedildi

**Sahibi:** Satış (AE)

**Girişte yapılanlar:**
- Satış hattı raporlamasına ekle
- Anlaşma görevlerini oluştur (teklif, demo vb.)
- Anlaşma kapanmaya yakınsa müşteri başarısına haber ver

---

### Müşteri

**Giriş ölçütü:**
- Kazanılan anlaşma
- İmzalı sözleşme veya sipariş onayı, ödeme şartları belirlendi
- Fatura bilgileri eksiksiz (bkz. [turkiye-crm-ve-uyum.md](turkiye-crm-ve-uyum.md))

**Çıkış ölçütü:**
- Ayrılır, büyür veya yeniler

**Sahibi:** Müşteri başarısı / hesap yönetimi

**Girişte yapılanlar:**
- Fatura bilgilerini muhasebeye veya ERP programına aktar
- Başlangıç (onboarding) dizisini başlat
- Müşteri başarısı yöneticisi ata
- Başlangıç görüşmesini planla
- Bütün satış dizilerinden çıkar

Başlangıç iletileri ürünün kullanımına ilişkin bilgilendirme olabilir; içine tanıtım veya yeni ürün teklifi koyarsan ticari iletiye dönüşür (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`, onay gerektirmeyen iletiler; hukuki tavsiye değildir).

---

### Savunucu

**Giriş ölçütü:**
- Memnuniyet puanı (NPS) 9-10 veya etkin tavsiye davranışı
- Başarı hikâyesine, müşteri yorumuna veya tavsiye programına katılmayı kabul etti

**Çıkış ölçütü:**
- Programa katılımı sürer

**Sahibi:** Müşteri başarısı + pazarlama

**Girişte yapılanlar:**
- Savunucu programına ekle
- Başarı hikâyesi veya yorum iste
- Tavsiye programına davet et
- Pazarlama kampanyalarında öne çıkar (izinle; adın, fotoğrafın ve yorumun kullanılması için açık rıza ayrıca alınır: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`)

---

## İş türüne göre MQL ölçüt şablonları

Aşağıdaki her eşik yalnız kendi puan tablosuna uyar. [puanlama-modelleri.md](puanlama-modelleri.md) farklı ağırlık ve eşiklerle daha ayrıntılı örnek modeller ve eşiği kendi kazanılan anlaşma verinden belirlemek için test grubu yöntemini verir; bu yöntem her iki örnek sayı setinden de iyidir.

### Ürün odaklı büyüme (PLG): ör. ekip planı satan SaaS veya mobil uygulama

**Uyum puanı (%40 ağırlık):**

| Özellik | Puan |
|---------|------|
| Şirket büyüklüğü 10-500 kişi | +15 |
| Şirket büyüklüğü 500-5000 kişi | +20 |
| Hedef sektör | +10 |
| Karar verici rol | +15 |
| Tamamlayıcı bir araç kullanıyor (ör. entegre olduğun muhasebe programı) | +10 |

**İlgi puanı (%60 ağırlık), ürün kullanımına ağırlık ver:**

| Sinyal | Puan |
|--------|------|
| Ücretsiz hesap açtı | +15 |
| Başlangıç adımlarını tamamladı | +20 |
| Temel özelliği 3+ kez kullandı | +25 |
| Ekip arkadaşı davet etti | +20 |
| Kullanım sınırına takıldı | +15 |
| Fiyat sayfasını ziyaret etti | +10 |

**MQL eşiği:** 65 puan

---

### Satış odaklı (kurumsal)

**Uyum puanı (%60 ağırlık), uyuma ağırlık ver:**

| Özellik | Puan |
|---------|------|
| Şirket büyüklüğü 500+ kişi | +20 |
| Hedef sektör | +15 |
| Direktör ve üstü ünvan | +20 |
| Bütçe yetkisi doğrulandı | +15 |
| Rakip ürün kullanıyor | +10 |

**İlgi puanı (%40 ağırlık):**

| Sinyal | Puan |
|--------|------|
| Demo istedi | +25 |
| Webinara katıldı | +10 |
| Teknik doküman (whitepaper) indirdi | +10 |
| Fiyat sayfasını 2+ kez ziyaret etti | +15 |
| Satış e-postasıyla etkileşime girdi | +10 |

**MQL eşiği:** 70 puan

---

### Orta segment (dengeli): ör. bayi ve toptan sipariş alan e-ticaret markası

**Uyum puanı (%50 ağırlık):**

| Özellik | Puan |
|---------|------|
| Şirket büyüklüğü 50-1000 kişi (veya şube/mağaza sayısı hedef aralıkta) | +15 |
| Hedef sektör | +10 |
| Müdür ve üstü ünvan | +15 |
| Hedef bölge | +10 |

**İlgi puanı (%50 ağırlık):**

| Sinyal | Puan |
|--------|------|
| Demo veya toptan fiyat listesi talebi | +25 |
| Deneme kaydı veya bayi başvurusu | +20 |
| Fiyat sayfası ziyareti | +10 |
| İçerik indirme (2+) | +10 |
| E-posta tıklaması (3+) | +10 |
| Webinara katılım | +10 |

**MQL eşiği:** 60 puan

---

## SLA şablonları

Aşağıdaki süreler orijinal paketin başlangıç önerileridir; kendi ekip kapasitene ve mesai düzenine göre ayarla.

### MQL'den SQL'e SLA

| Metrik | Hedef | Üst kademeye taşıma |
|--------|-------|---------------------|
| İlk temas denemesi | 4 iş saati içinde | 4. saatte satış müdürüne uyarı |
| Nitelendirme kararı | 48 saat içinde | 48. saatte kendiliğinden üst kademeye |
| Randevu (nitelendiyse) | 5 iş günü içinde | Haftalık satış hattı toplantısında işaret |

### SQL'den fırsata SLA

| Metrik | Hedef | Üst kademeye taşıma |
|--------|-------|---------------------|
| İhtiyaç görüşmesi yapıldı | SQL'den sonra 3 iş günü içinde | AE müdürüne uyarı |
| Fırsat açıldı | SQL'den sonra 5 iş günü içinde | Satış hattı toplantısında işaret |

### Fırsattan kapanışa SLA

| Metrik | Hedef | Üst kademeye taşıma |
|--------|-------|---------------------|
| Teklif iletildi | Demodan sonra 5 iş günü içinde | AE müdürüne uyarı |
| Anlaşma aşamada bekliyor | O aşamanın ortalama süresinin 2 katı | Satış hattı toplantısında işaret |
| Kapanış tarihi 2+ kez ertelendi | Hemen | Tahmin gözden geçirmesi gerekir |

İş günü hesabında resmî tatilleri ve bayramları (Ramazan ve Kurban Bayramı her yıl kayar) takvime işle; yoksa bayram arifesinde gelen lead'ler sahte SLA ihlali üretir.

---

## Lead reddi ve geri dönüşüm

### Ret kodları

| Kod | Neden | Geri dönüşüm eylemi |
|-----|-------|---------------------|
| **UYUM-01** | Şirket çok küçük | Besleme; şirket büyürse yeniden puanla |
| **UYUM-02** | Yanlış sektör | Arşivle; geri dönüştürme (saklama planına göre sil veya anonimleştir) |
| **UYUM-03** | Yanlış rol / yetkisi yok | Besleme; şirket içi değişiklikleri izle |
| **ILGI-01** | 3 denemeden sonra cevap yok | 90 gün sonra beslemeye geri dönüştür |
| **ILGI-02** | İlgili ama zamanlama kötü | Beslemeye geri dönüştür; 60 gün sonra yeniden temas |
| **NIT-01** | Bütçe yok | 90 gün sonra beslemeye geri dönüştür |
| **NIT-02** | Rakibi kullanıyor, sözleşmesi sürüyor | Geri dönüştür; sözleşme yenilemesinden önce tetikle |
| **NIT-03** | Gerçek bir proje değil | Arşivle; geri dönüştürme |
| **RET-01** | İletişim istemiyor (İYS'de ret veya açık ret) | Bütün dizilerden çıkar; engel listesi; ret İYS'ye bildirilir |

Ret kodu bir otomatik puandan değil, bir insanın kararından gelsin. Bu, puanlamanın kişiyi kendiliğinden dışlaması riskini azaltır (bkz. SKILL.md, KVKK notu).

### Geri dönüşüm akışı

1. Satış MQL'i ret koduyla reddeder
2. CRM yaşam döngüsü aşamasını "Geri dönüşüm" yapar
3. Lead geri dönüşüm besleme dizisine girer (ilk beslemeden farklı)
4. İlgi puanı başlangıç değerine döner (uyum puanı korunur)
5. Lead yeniden ilgi gösterip MQL eşiğini geçerse "Geri dönüşmüş MQL" işaretiyle satışa yeniden yönlendirilir
6. Geri dönüşmüş MQL'lerin dönüşüm oranı ayrı izlenir

### Geri dönüşüm besleme dizisi

- **Sıklık:** İki haftada veya ayda bir (ilk beslemeden seyrek)
- **İçerik:** Sektör içgörüleri, başarı hikâyeleri, ürün güncellemeleri
- **Süre:** 6 ay; etkileşim yoksa arşivle ve saklama planını uygula
- **Yeniden MQL tetikleyicisi:** Yüksek niyetli eylem (demo talebi, fiyat sayfasına dönüş)

Besleme dizisinin her iletisi ticari iletidir: yalnız e-posta onayı İYS'de kayıtlı olanlara veya ret kontrolü yapılmış tacir/esnafa gönder. Akış tasarımı `pazarlama:eposta-akislari`'nda.

---

## Giden satış aşamaları

Giden satış kişileri gelen lead yaşam döngüsüne uymaz: bir formda "dönüşmezler" ve çoğu hiç cevap vermez. Onları kendi aşamalarında izle ki giden satış hattı "Lead" içinde kaybolmasın ve cevaplar gözden kaçmasın.

| Aşama | Giriş | Çıkış | Sahibi |
|-------|-------|-------|--------|
| **Hedeflendi** | Giden satış listesine eklendi: uyum kontrol edildi, e-posta doğrulandı, katman atandı, tacir/esnaf dayanağı ve İYS ret kontrolü yapıldı | Diziye alındı veya atlandı | SDR / giden satış sorumlusu |
| **Dizide** | İlk temas gönderildi | Herhangi bir cevap, dizi bitti veya ret | SDR / giden satış sorumlusu |
| **Cevap verdi** | Herhangi bir kanaldan gerçek kişi cevabı | Bir iş günü içinde sınıflandırıldı | SDR |
| **Olumlu** | Cevap ilgi gösteriyor veya bilgi istiyor | Randevu alındı veya 14 gün sessiz kaldı | SDR |
| **Randevu alındı** | Takvim daveti kabul edildi | Görüşme yapıldı veya gelmedi | SDR → AE |
| **Görüşme yapıldı** | Görüşme gerçekleşti | Fırsata nitelendi veya geri dönüştü | AE |
| **Fırsat** | Nitelendi (gelenle aynı tanım) | Kazanıldı veya kaybedildi | AE |
| **Şimdi değil** | Daha sonra yazılmasını istedi | Hatırlatma tarihi geldi → Hedeflendi'ye döner | SDR |
| **Engellendi** | Ret etti (İYS'de veya cevapta), adres geri döndü, saldırgan, müşteri veya rakip | Hiç (yeniden onay verirse hariç) | Sistem |

**Her giden satış kişisinde tutulacak alanlar** (toplantıların kaynağı görülsün ve diziler karşılaştırılsın diye):
- Kaynak liste ve veri sağlayıcı, toplama tarihi
- Listeye almaya neden olan sinyal (tür ve tarih)
- Katman
- Cevabı getiren dizi ve adım
- Cevabın kanalı (e-posta, LinkedIn, telefon, WhatsApp, diğer)
- Cevap türü (bkz. `pazarlama:soguk-eposta` → `references/cevap-yonetimi.md`)
- Tacir/esnaf dayanağı ve kaynağı, İYS ret kontrol tarihi
- Son doğrulama tarihi ve sonucu

**Devir SLA'sı:** Olumlu cevaplara mesai saatinde dakikalar içinde bir insan dönsün ve bu ilk cevapta görüşme önerilsin. SDR'nin aldığı randevular, hesap özeti ve tüm yazışmayla birlikte AE'ye devredilir.

**Giden ile gelen çakışır.** Giden satış kişisi bir form doldurur veya kaydolursa giden satış geçmişini ve sahibini koru, gelen eylemi kaydet. Gelen iş akışının kişiyi yeniden atamasına ve konuşmanın ortasında besleme dizisini yeniden başlatmasına izin verme. Formda verdiği yeni onayları (ör. e-posta izni) ise İYS'ye ve kayda işle.
