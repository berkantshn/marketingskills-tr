# Lead Yönlendirme Kuralları

Karar ağaçları, platforma özel kurulumlar, bölge yönlendirmesi, hesap bazlı yönlendirme ve ilk dönüş hızı.

## İçindekiler
- Yönlendirme karar ağacı
- Sırayla dağıtım (round-robin) kurulumu
- Bölge yönlendirmesi
- Adı belli hesap / ABM yönlendirmesi
- İlk dönüş hızı (speed-to-lead)

---

## Yönlendirme karar ağacı

Yönlendirme mantığını bu şablonla çıkar:

```
Yeni lead geldi
│
├─ Mevcut müşteri veya adı belli hedef hesap mı?
│  ├─ EVET → Hesap sahibine yönlendir
│  └─ HAYIR ↓
│
├─ Anlaşma büyüklüğü muhtemelen kurumsal eşiğin üstünde mi? (şirket büyüklüğü + sektöre göre)
│  ├─ EVET → Kurumsal satış ekibine yönlendir
│  └─ HAYIR ↓
│
├─ Ekip kullanımı olan bir PLG kaydı mı?
│  ├─ EVET → PLG satış uzmanına yönlendir
│  └─ HAYIR ↓
│
├─ Lead bir bölgeyle eşleşiyor mu?
│  ├─ EVET → Bölge sahibine yönlendir
│  └─ HAYIR ↓
│
└─ Varsayılan: Müsait temsilciler arasında sırayla dağıt
   └─ Müsait temsilci yoksa: 1 saatlik SLA ile ekip kuyruğuna ata
```

Ağacı kendi işine göre uyarla. Ana ilke: **önce en özel eşleşmeye yönlendir, sonra genele in.**

WhatsApp ve telefonla gelen talepler de aynı ağaçtan geçsin. Talep bir temsilcinin kişisel telefonuna düşüyorsa önce CRM'e kayıt açılmasını, sonra yönlendirmeyi zorunlu kıl; yoksa bu lead'ler hiçbir rapora girmez.

---

## Sırayla dağıtım (round-robin) kurulumu

### Temel kurallar

1. Lead'leri uygun temsilciler arasında eşit dağıt
2. İzinde, kapasitesi dolu veya satış hattı tıka basa olan temsilcileri atla
3. Kota durumuna göre ağırlıklandır (kotasının altındakilere hafif öncelik)
4. Dağıtım sayacını haftalık veya aylık sıfırla
5. Her atamayı denetim için kaydet

### HubSpot'ta sırayla dağıtım

HubSpot'un iş akışlarında **"Rotate record to owner"** eylemi, kayıtları ücretli Sales veya Service Hub kullanıcılarına sahip olarak atar; varsayılan olarak seçili ekip veya kullanıcılar arasında eşit böler. Lead ve anlaşmaları iş akışıyla döndürmek için Sales Hub Professional veya Enterprise aboneliği gerekir. Döndürülecek uygun kullanıcı yoksa kayda sahip atanmaz; bu yüzden ayrı bir yedek sahip adımı kur. HubSpot sahip alanını Salesforce ile eşitliyorsan eylem beklendiği gibi çalışmayabilir ([HubSpot: iş akışlarıyla kayıt sahibi atama ve döndürme](https://knowledge.hubspot.com/workflows/assign-and-rotate-record-owners-using-workflows), İngilizce, 2026-12-01'de bakıldı).

Orijinal pakete göre tipik kurulum:
- Tetikleyici: Kişinin "Lifecycle Stage" özelliği "MQL" oldu
- Eylem: Kişi sahibini seçili kullanıcılar arasında döndür
- Atamadan sonra bekleme + görev oluşturma ekle

**İş akışıyla özel döndürme** (orijinal pakete göre):
1. "Döndürme sayacı" adında özel bir sayı özelliği oluştur
2. İş akışı tetikleyicisi: Yeni MQL oluştu
3. Sayaç değerine göre dallan (her temsilci için 0, 1, 2...)
4. Kişi sahibini ilgili temsilci yap
5. Sayacı artır (en büyük değerde sıfırla)
6. SLA son tarihli takip görevi oluştur

### Salesforce'ta sırayla dağıtım

Orijinal pakete göre; menü adları sürüme göre değişebilir, güncel Salesforce belgesine bak.

**Lead atama kurallarıyla (Lead Assignment Rules):**
1. Setup → Feature Settings → Marketing → Lead Assignment Rules
2. Kural girdilerini öncelik sırasıyla oluştur (en özel olan önce)
3. Sırayla dağıtım için atama kuralı + özel mantık kullan

**Gelişmiş yönlendirme için Flow:**
1. Lead oluşturulunca çalışan bir Record-Triggered Flow oluştur
2. Get Records: Bir sonraki müsait temsilci için özel "Temsilci Sırası" nesnesini sorgula
3. Decision: Temsilcinin müsaitliğini, kapasitesini, bölgesini kontrol et
4. Update Records: Lead sahibini ata
5. Create Task: SLA'lı takip görevi
6. "Temsilci Sırası"nı son atamayı izleyecek şekilde güncelle

---

## Bölge yönlendirmesi

### Coğrafyaya göre (Türkiye örneği)

| Bölge | Kapsam | Atanan ekip |
|-------|--------|-------------|
| İstanbul | İstanbul (gerekirse Avrupa ve Anadolu yakası ayrı) | İstanbul ekibi |
| Marmara ve Trakya | İstanbul dışındaki Marmara illeri | Marmara ekibi |
| Ege ve Akdeniz | İzmir, Antalya, Muğla, Adana ve çevresi | Güney-Batı ekibi |
| İç Anadolu | Ankara, Konya, Kayseri, Eskişehir ve çevresi | Ankara ekibi |
| Karadeniz, Doğu ve Güneydoğu Anadolu | Kalan iller | Bölge ekibi veya uzaktan satış |
| Yurt dışı | Türkiye dışı | Yurt dışı / ihracat ekibi |

Bölgeyi formdaki il alanından al; IP'den tahmin edilen konum (VPN, mobil bağlantı, şirketin merkez ağı) yanıltıcı olabilir. Uzaktan satış yapan ekiplerde coğrafya yerine segment ve sektör çoğu zaman daha anlamlıdır.

### Şirket büyüklüğüne göre

| Segment | Şirket büyüklüğü | Ekip |
|---------|------------------|------|
| Küçük işletme | 1-50 çalışan | İç satış (telefon, WhatsApp, görüntülü görüşme) |
| Orta segment | 51-500 çalışan | Orta segment AE'leri |
| Kurumsal | 501-5000 çalışan | Kurumsal AE'ler |
| Stratejik | 5000+ çalışan | Stratejik hesap ekibi |

### Sektöre göre

| Dikey | Sektörler | Uzman |
|-------|-----------|-------|
| Teknoloji | SaaS, BT hizmetleri, donanım | Teknoloji dikey temsilcisi |
| Finans | Banka, sigorta, fintek | Finans dikey temsilcisi |
| Sağlık | Hastane, ilaç, sağlık teknolojisi | Sağlık dikey temsilcisi |
| Perakende ve e-ticaret | Mağaza zincirleri, pazaryeri satıcıları | Perakende temsilcisi |
| Genel | Diğer hepsi | Genel havuz (sırayla dağıtım) |

Finans, sağlık gibi düzenlenmiş sektörlere satışta müşteriye giden materyal ve reklam için ek kısıtlar olabilir: `pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` (hukuki tavsiye değildir).

### Karma bölge modeli

Daha isabetli atama için birden çok boyutu birleştir:

```
Lead geldi
├─ Şirket büyüklüğü > 1000?
│  ├─ EVET → Kurumsal ekip
│  │  └─ Coğrafyaya göre alt yönlendirme
│  └─ HAYIR ↓
├─ Sektör = Sağlık veya Finans?
│  ├─ EVET → Dikey uzman
│  └─ HAYIR ↓
└─ Genel havuzda sırayla dağıtım
   └─ Bölge tercihine göre ağırlıklı
```

---

## Adı belli hesap / ABM yönlendirmesi

### Kurulum

1. **Hedef hesap listesini tanımla** (orijinal pakete göre çoğunlukla 50-500 hesap)
2. **CRM'de hesap sahiplerini ata** (hesap başına 1 temsilci)
3. **Eşleştirme mantığı:** Hedef hesabın alan adından gelen her lead hesap sahibine gider
4. **Eşleştirme kuralları:**
   - E-posta alan adı eşleşmesi (birincil)
   - Şirket adında bulanık eşleşme (ikincil, elle inceleme ister; Türkçe karakterleri ve "A.Ş.", "Ltd. Şti." eklerini sadeleştirerek karşılaştır)
   - Vergi numarası eşleşmesi (varsa, en güvenilir şirket anahtarı)
   - IP'den şirket tanıma (üçüncül, anonim ziyaretçiler için)

IP'den şirket veya kişi tanıyan araçlar KVKK ve çerez onayı açısından belirsizdir: şirket düzeyinde tanımayı tercih et, kişi düzeyinde tanıma kullanacaksan onay, aydınlatma ve hukukçu görüşü olmadan başlama (`pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Müşteri verisini reklam platformlarına göndermek ve ziyaretçi tanımlama"; hukuki tavsiye değildir).

### ABM yönlendirme kuralları

| Katman | Hesap türü | Yönlendirme | Cevap SLA'sı |
|--------|------------|-------------|--------------|
| Katman 1 | En önemli 20 stratejik hesap | Adı belli sahip, anında bildirim | 1 saat |
| Katman 2 | İlk 100 hedef hesap | Adı belli sahip, standart bildirim | 4 saat |
| Katman 3 | Hedef sektör / büyüklük eşleşmesi | Bölge veya sırayla dağıtım | Aynı iş günü |

### Aynı hesaptan birden çok kişi

Aynı hesaptan birden çok kişi etkileşime girdiğinde:
- Bütün kişileri **aynı hesap sahibine** yönlendir
- Yeni giren kişileri sahibine bildir
- Hesap düzeyinde ilgi puanını izle (bütün kişilerin toplamı)
- Bir hesaptan 3+ kişi etkileşime girince "satın alma komitesi" uyarısı tetikle

---

## İlk dönüş hızı (speed-to-lead)

### Cevap süresinin dönüşüme etkisi (orijinal pakete göre)

| Cevap süresi | Göreli nitelendirme oranı | Not |
|--------------|---------------------------|-----|
| 5 dakikanın altı | **21 kat** daha olası | Altın standart |
| 5-10 dakika | 10 kat daha olası | Hâlâ güçlü |
| 10-30 dakika | 4 kat daha olası | Çoğu iş için kabul edilebilir |
| 30 dakika - 1 saat | 2 kat daha olası | En iyi uygulamanın altında |
| 1-24 saat | Taban | Sektör ortalaması |
| 24+ saat | Tabandan %60 düşük | Lead fiilen soğumuş |

Kaynak (orijinal paketin aktardığı): Lead Connect, InsideSales.com. Veri bu pakette yeniden doğrulanmadı ve Türkiye pazarından değildir; Türkiye için kendi cevap süresi-dönüşüm verini çıkar.

### İlk dönüş hızını uygulamak

1. **Anında bildirim:** MQL oluşunca temsilciye anlık bildirim + e-posta
2. **Sayaçlı otomatik görev:** 5 dakikalık SLA geri sayımıyla görev oluştur
3. **Üst kademe zinciri:**
   - 5 dk: Asıl temsilci uyarılır
   - 15 dk: Yedek temsilci uyarılır
   - 30 dk: Yönetici uyarılır
   - 1 saat: Lead, ekipte kararlaştırılmış bir yeniden atama kuralı varsa bir sonraki müsait temsilciye geçer; yoksa yönetici uyarılır ve sahip korunur (bkz. [gelen-lead-yonlendirme.md](gelen-lead-yonlendirme.md))
4. **Ölç ve raporla:** Gerçek cevap sürelerini haftalık izle; hızlı dönenleri takdir et

### İlk dönüş hızı otomasyonu

**Tetikleyici:** Yeni MQL oluştu
**Eylemler:**
1. Yönlendirme kurallarıyla temsilciye ata (anında)
2. Temsilciye anlık bildirim + e-posta gönder
3. Görev oluştur: "[Lead adı] ile iletişime geç: 5 dk SLA"
4. SLA sayacını başlat
5. 15 dk içinde etkinlik kaydı yoksa → yedek temsilciyi uyar
6. 30 dk içinde etkinlik yoksa → yöneticiyi uyar
7. 60 dk içinde etkinlik yoksa → kararlaştırılmış kural varsa sırayla dağıtımla yeniden ata

**Hangi kanaldan dönülecek:** Lead'in formda izin verdiği kanaldan dön (telefon, WhatsApp, e-posta). Henüz hiçbir şey satın almamış kişiye satış amaçlı dönüş onaysız bilgilendirme istisnasına girmez ve "beni arayın" talebinin tek başına onay sayılıp sayılmadığı net değildir (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` bölüm 4); güvenli yol, formda her kanal için ayrı ve boş başlayan izin kutusu kullanmak ve onayı kayda geçirmektir (bkz. [turkiye-crm-ve-uyum.md](turkiye-crm-ve-uyum.md)).

### İlk dönüş hızını ölçmek

Bunları haftalık izle:
- **İlk temasa ortalama süre** (MQL oluşumundan ilk aramaya, mesaja veya e-postaya)
- **İlk temasa medyan süre** (uç değerlerden daha az etkilenir)
- **SLA içinde ulaşılan lead yüzdesi** (orijinal paketin hedefi: %90+)
- **Günün saatine göre ulaşma oranı** (kapsama boşluklarını bul; mesai dışı ve hafta sonu ayrı)
- **Cevap süresine göre dönüşüm oranı** (hızın getirisini kendi verinle kanıtla)
