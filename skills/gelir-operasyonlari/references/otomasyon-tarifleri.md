# Otomasyon Tarifleri

HubSpot, Salesforce, randevu araçları ve araçlar arası otomasyon için platforma özel iş akışı tarifleri. Tarifler orijinal paketten gelir; menü ve özellik adları sürüme ve pakete göre değişir, kurmadan önce platformun güncel belgesine bak. Türkiye için eklenen adımlar (İYS kontrolü, fatura devri, WhatsApp ve telefon kaydı) her tarifte ayrıca belirtildi.

## İçindekiler
- HubSpot iş akışı tarifleri
- Salesforce Flow karşılıkları
- Calendly / SavvyCal entegrasyon desenleri
- Zapier ile araçlar arası desenler

**Bildirimlerde veri:** Slack, Teams veya e-posta bildirimlerine kişinin bütün verisini değil, adını ve CRM kaydının bağlantısını koy. Kanal bildirimleri çok kişiye gider ve çoğu zaman yurt dışındaki sunucularda saklanır (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`; hukuki tavsiye değildir).

---

## HubSpot iş akışı tarifleri

### 1. MQL bildirimi ve atama

**Ad:** MQL bildirimi ve görev oluşturma
**Tetikleyici:** Kişinin "Lifecycle Stage" özelliği "Marketing Qualified Lead" olarak değişti
**Eylemler:**
1. Kişi sahibini satış ekibi içinde döndür (sırayla dağıtım; uygun kullanıcı yoksa sahip atanmaz, yedek sahip adımı ekle: [yonlendirme-kurallari.md](yonlendirme-kurallari.md))
2. Kişi sahibine lead bağlamıyla şirket içi e-posta bildirimi gönder
3. Görev oluştur: "[Kişi adı] ile takip": 4 saat içinde
4. #satis-uyarilari Slack kanalına bildirim gönder
5. "MQL takip" dizisine kaydet (HubSpot Sequences kullanılıyorsa; yalnız ilgili kanalda İYS onayı varsa veya alıcı tacir/esnafsa ve ret kontrolü yapıldıysa)
**Sonuç:** Her MQL anında, net bir SLA ile atanır
**Not:** Kayıt ölçütünde zaten bir temsilcinin sahip olduğu lead'leri hariç tut

---

### 2. MQL SLA'sının üst kademeye taşınması

**Ad:** MQL SLA ihlali uyarısı
**Tetikleyici:** Kişinin "Lifecycle Stage" özelliği "MQL" VE "son temastan bu yana gün" 0,5'ten büyük (12 saat)
**Eylemler:**
1. Kişi sahibine şirket içi e-posta: "SLA uyarısı: [Kişi adı] ile henüz iletişime geçilmedi"
2. 24 saat sonra hâlâ etkinlik yoksa → satış müdürüne uyarı
3. 48 saat sonra hâlâ etkinlik yoksa → ekip bir yeniden atama kuralında anlaştıysa kişi sahibini döndürerek yeniden ata; anlaşmadıysa yöneticiyi uyar ve sahibi koru (bkz. [gelen-lead-yonlendirme.md](gelen-lead-yonlendirme.md))
4. Yeni sahip için görev oluştur: "Acil: [Kişi adı] ile iletişime geç; SLA ihlali nedeniyle yeniden atandı"
**Sonuç:** Hiçbir MQL 48 saatten uzun süre bekletilmez
**Not:** Son etkinlik türü "Arama" veya "Toplantı" olan kişileri hariç tut (zaten temas kurulmuş). WhatsApp'tan yapılan temasları da etkinlik olarak kaydet; kaydetmezsen bu kişiler sahte SLA ihlali üretir

---

### 3. Puan güncellemesi ve MQL'e terfi

**Ad:** Puan eşiğinde otomatik MQL
**Tetikleyici:** Kişinin puan özelliği 65'e eşit veya büyük (HubSpot'un puanlama aracında puan özelliği adı kurulumuna göre değişir: [HubSpot puanlama aracı](https://knowledge.hubspot.com/scoring/understand-the-lead-scoring-tool), İngilizce)
**Eylemler:**
1. Yaşam döngüsü aşamasını "Marketing Qualified Lead" yap
2. "MQL tarihi"ni bugün yap
3. Pazarlama besleme iş akışlarından çıkar
4. MQL bildirimi iş akışını tetikle (tarif 1)
**Sonuç:** Lead'ler puan eşiğine ulaşınca kendiliğinden MQL'e terfi eder
**Not:** Mevcut müşteriler, rakipler ve İYS'de bütün kanallarda ret etmiş kişiler için engel listesi ekle

---

### 4. Randevu alındı bildirimi

**Ad:** AE'ye randevu alındı uyarısı
**Tetikleyici:** Kişi için toplantı etkinliği kaydedildi (Calendly veya HubSpot toplantıları üzerinden)
**Eylemler:**
1. Kişi sahibine toplantı ayrıntılarıyla şirket içi e-posta gönder
2. "Son randevu tarihi" özelliğini bugün yap
3. Yaşam döngüsü aşaması "Lead" ise "MQL" yap
4. Görev oluştur: "[Kişi adı] ile görüşmeye hazırlan": görüşmeden 1 saat önce
5. #toplantilar Slack kanalına bildirim gönder
**Sonuç:** AE'ler her görüşmeye tam bağlamla hazırlanır
**Not:** Bildirim e-postasına son sayfa görüntülemelerini ve içerik indirmelerini ekle

---

### 5. Kazanılınca müşteri başarısına ve muhasebeye devir

**Ad:** Müşteri başlangıç ve fatura tetikleyicisi
**Tetikleyici:** Anlaşma aşaması "Closed Won" olarak değişti
**Eylemler:**
1. İlgili kişinin yaşam döngüsü aşamasını "Customer" yap
2. "Müşteri başlangıç tarihi"ni bugün yap
3. Fatura alanlarının dolu olduğunu kontrol et (ticaret unvanı veya ad soyad, vergi dairesi ve numarası, fatura adresi, e-Fatura kayıtlı kullanıcısı mı, fatura e-postası); eksikse AE'ye görev aç ve devri durdur
4. Muhasebeye bildirim gönder veya muhasebe/ERP programıyla resmî bir entegrasyon varsa cari hesap kaydını oluştur (bkz. [turkiye-crm-ve-uyum.md](turkiye-crm-ve-uyum.md))
5. Kişi sahibini segment/bölgeye göre müşteri başarısı ekibinden birine ata
6. Müşteri başarısı için görev oluştur: "[Şirket adı] ile başlangıç görüşmesi planla": 2 iş günü içinde
7. Kişiyi "Müşteri başlangıcı" e-posta dizisine kaydet
8. Müşteri başarısı yöneticisine şirket içi bildirim gönder
9. Bütün satış dizilerinden çıkar
**Sonuç:** Satıştan müşteri başarısına ve muhasebeye kesintisiz devir
**Not:** Müşteri başarısı bildirimine anlaşma notlarını, sözleşme değerini, vade ve ödeme şeklini, önemli paydaşları ekle. Başlangıç dizisinde tanıtım içeriği varsa ticari iletidir: onay veya tacir/esnaf ret kontrolü gerekir

---

### 6. Bekleyen anlaşma uyarısı

**Ad:** Satış hattı hijyeni: bekleyen anlaşma tespiti
**Tetikleyici:** Anlaşmanın "mevcut aşamada geçen gün" özelliği [o aşamanın ortalamasının 2 katı]ndan büyük
**Eylemler:**
1. Anlaşma sahibine şirket içi e-posta: "Bekleyen anlaşma: [Anlaşma adı] [X] gündür [Aşama]da"
2. Görev oluştur: "[Anlaşma adı]nı güncelle veya kapat": 3 iş günü içinde
3. 7 gün içinde güncelleme yoksa → satış müdürüne uyarı
4. "Bekleyen anlaşmalar" pano listesine ekle
**Sonuç:** Satış hattı temiz, tahmin isabetli kalır
**Not:** Eşikleri aşamaya göre ayarla (orijinal paketin örneği: ihtiyaç analizi 14 gün, teklif 10 gün, pazarlık 21 gün). Bayram ve yılbaşı dönemlerinde eşikleri geçici olarak gevşet

---

### 7. Reddedilen lead'in beslemeye dönüşü

**Ad:** MQL'in beslemeye geri dönüşümü
**Tetikleyici:** Kişinin "Satış ret nedeni" özelliği dolu (herhangi bir değer)
**Eylemler:**
1. Yaşam döngüsü aşamasını "Geri dönüşüm" yap
2. İlgi puanını başlangıç değerine döndür (uyum puanını koru)
3. "Geri dönüşmüş lead beslemesi" dizisine kaydet (daha seyrek; e-posta onayı veya tacir/esnaf ret kontrolüyle)
4. "Geri dönüşüm tarihi"ni bugün yap
5. Yeniden kayıt tetikleyicisi kur: puan eşiği yeniden aşılırsa MQL iş akışını yeniden tetikle
**Sonuç:** Reddedilen lead'ler satış hattını tıkamadan ikinci bir şans alır
**Not:** Geri dönüşenden MQL'e dönüşüm oranını ayrı bir metrik olarak izle. Ret nedeni "iletişim istemiyor" ise beslemeye değil engel listesine gönder

---

### 8. Lead etkinlik özeti

**Ad:** Günlük lead etkinlik özeti
**Tetikleyici:** Zamanlanmış: her gün yerel saatle 08.00
**Eylemler:**
1. Kişileri filtrele: yaşam döngüsü aşaması "SQL" veya "Opportunity" VE son 24 saatte site etkinliği var
2. Her kişi sahibine kendi lead'lerinin etkinliğini içeren özet e-posta gönder
3. İçerik: gezilen sayfalar, indirilen içerikler, açılan/tıklanan e-postalar
**Sonuç:** Temsilciler güne hangi lead'lerin etkin olduğunu bilerek başlar
**Not:** Yalnız anlamlı etkinliği olan lead'leri ekle (tek ana sayfa ziyaretini çıkar). Site etkinliği yalnız çerez onayı veren ziyaretçiler için görünür

---

### 9. İYS ret kaydının yayılması (Türkiye eki)

**Ad:** Ret → bütün dizileri durdur
**Tetikleyici:** Kişinin herhangi bir kanaldaki İYS onay durumu "ret" oldu veya kişi bir iletiye "listeden çıkarın" diye cevap verdi
**Eylemler:**
1. İlgili kanaldaki bütün dizi ve kampanya kayıtlarını durdur (cevapla gelen genel retlerde bütün kanalları)
2. "Ret tarihi" ve "ret kanalı" alanlarını doldur
3. Ret kişiye doğrudan geldiyse (e-posta cevabı, telefon) İYS'ye bildirim görevi oluştur
4. Kişiyi reklam hedef kitlesi eşitlemelerinden çıkar
**Sonuç:** Ret, mevzuattaki süre içinde bütün araçlara yayılır
**Not:** Süreler ve bildirim kuralı `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` (hukuki tavsiye değildir). Ret, gönderilmesi zorunlu bilgilendirme iletilerini (fatura, sözleşme bildirimi) durdurmaz

---

## Salesforce Flow karşılıkları

Orijinal pakete göre; nesne ve alan adlarını kendi kurulumuna göre uyarla.

### 1. MQL bildirimi ve atama (Salesforce Flow)

**Tür:** Record-Triggered Flow
**Nesne:** Lead
**Tetikleyici:** Lead'in "Status" alanı "MQL" olarak değişti
**Flow adımları:**
1. Get Records: Bir sonraki müsait temsilci için "Temsilci Ataması" özel nesnesini sorgula
2. Update Records: Lead sahibini atanan temsilci yap
3. Create Records: Görev oluştur: "MQL ile iletişime geç: {Lead.Name}", son tarih = ŞİMDİ + 4 saat
4. Action: Yeni lead sahibine e-posta uyarısı gönder
5. Update Records: "Temsilci Ataması"nın son atama zamanını güncelle
**Not:** Sırayla dağıtım durumunu yönetmek için özel bir "Temsilci Ataması" nesnesi kullan

### 2. SLA'nın üst kademeye taşınması (Salesforce Flow)

**Tür:** Scheduled-Triggered Flow
**Zamanlama:** Mesai saatinde 4 saatte bir
**Flow adımları:**
1. Get Records: Status = "MQL" VE LastActivityDate < BUGÜN - 1 olan lead'ler
2. Decision: Lead 48 saatten eski ve etkinliksiz mi?
   - EVET → Yöneticiyi uyar ve acil görev oluştur; bir sonraki temsilciye yalnız kararlaştırılmış bir yeniden atama kuralı varsa ata
   - HAYIR → Mevcut sahibe hatırlatma e-postası gönder
**Not:** İlk atamadaki anlık uyarıları da Flow ile kur

### 3. Satış hattı aşama otomasyonu (Salesforce Flow)

**Tür:** Record-Triggered Flow
**Nesne:** Opportunity
**Tetikleyici:** Stage alanı güncellendi
**Flow adımları:**
1. Decision: Hangi aşamaya geçti?
2. Her aşama için:
   - **İhtiyaç analizi:** "İhtiyaç anketini tamamla" görevi oluştur
   - **Demo:** "Demo ortamını hazırla" görevi oluştur
   - **Teklif:** "Teklifi gönder" görevi + anlaşma standart dışı anlaşma eşiğinin üstündeyse teklif onay masasına uyarı
   - **Kazanıldı:** Fatura alanlarını kontrol et; müşteri başarısına devri tetikle (Case oluştur, müşteri başarısı sahibi ata, hoş geldin e-postası gönder) ve muhasebeye bildir
   - **Kaybedildi:** "Kayıp nedenini kaydet" görevi + kazanma-kaybetme raporuna ekle

### 4. Bekleyen anlaşma tespiti (Salesforce Flow)

**Tür:** Scheduled-Triggered Flow
**Zamanlama:** Her gün 07.00
**Flow adımları:**
1. Get Records: Days_In_Stage > Stage_SLA_Threshold olan açık fırsatlar
2. Sonuçlar üzerinde döngü:
   - Görev oluştur: "Bekleyen anlaşmayı güncelle: {Opportunity.Name}"
   - Fırsat sahibine e-posta gönder
   - Days_In_Stage > eşiğin 2 katı ise → sahibin yöneticisine e-posta gönder
3. Pano görünürlüğü için "Bekliyor" özel alanını true yap

---

## Calendly / SavvyCal entegrasyon desenleri

### Sırayla randevu dağıtımı

**Calendly kurulumu:**
1. Uygun bütün temsilcilerle bir ekip etkinlik türü oluştur
2. Dağıtım: Calendly'nin sırayla dağıtımında iki mod vardır. "Maximize for availability" en az bir ekip üyesi müsaitse saat sunar ve müsait olanı atar; öncelik yıldızlarıyla kimin önce atanacağı ayarlanabilir. "Optimize for equal distribution" toplantı sayılarını izler ve ötekilerden üç veya daha fazla toplantı önde olan ekip üyesinin müsaitliğini gizler; bu, toplam randevu sayısını düşürebilir ([Calendly: sırayla dağıtıma genel bakış](https://calendly.com/help/round-robin-distribution-overview), İngilizce, 2026-12-01'de bakıldı)
3. Müsaitlik: Her temsilci kendi takvimini yönetir
4. Ara: Görüşmelerden önce ve sonra 15 dk (orijinal paketin önerisi)
5. En kısa bildirim süresi: 4 saat (son dakika randevularını önlemek için, orijinal paketin önerisi)

**CRM entegrasyonu:**
1. Randevuda Calendly webhook'u tetiklenir
2. Davetlinin e-postasını CRM kişisiyle eşleştir
3. Kişi varsa → görüşmeyi kişi sahibine ata (sahibi varsa sırayla dağıtımı geçersiz kıl)
4. Kişi yeniyse → lead oluştur, yönlendirme kurallarıyla ata, görüşmeyi kaydet
5. Yaşam döngüsü aşamasını MQL yap (randevu = yüksek niyet)

Randevu formunda telefon numarası istiyorsan bunu yalnız görüşme için mi, tanıtım araması için de mi kullanacağını aydınlatma metninde yaz; tanıtım için ayrı onay al.

### SavvyCal kurulumu

**Orijinal pakete göre Calendly'ye karşı avantajları:**
- Öncelik tabanlı randevu (belirli saat aralıklarını tercih etme)
- Takvim katmanları (ekip müsaitliğini tek görünümde gösterme)
- Temsilci başına kişiselleştirilmiş randevu bağlantıları

**Entegrasyon deseni:**
1. Öncelik kurallarıyla bir ekip randevu bağlantısı oluştur
2. Randevuda webhook → Zapier/Make → CRM
3. Kişiyi eşleştir veya oluştur, sahip ata, görev oluştur
4. Görüşme hazırlık materyalleriyle onay gönder

### Ölçüte göre görüşme yönlendirme

```
Randevu formu gönderildi
├─ Şirket büyüklüğü > 500? (form alanı)
│  ├─ EVET → Kurumsal AE takvimine yönlendir
│  └─ HAYIR ↓
├─ Mevcut müşteri mi? (CRM sorgusu)
│  ├─ EVET → Hesap sahibinin takvimine yönlendir
│  └─ HAYIR ↓
└─ SDR ekibi arasında sırayla dağıt
```

### Gelmeyen akışı

**Tetikleyici:** Görüşme saati geçti + 30 dakika içinde görüşme notu kaydedilmedi
**Eylemler:**
1. Planlanan görüşme saatinden sonra 30 dakika bekle
2. Kontrol: Arama veya görüşme kaydedildi mi?
   - EVET → İşlem yok
   - HAYIR → Adaya "Sizi kaçırdık" e-postası gönder (yeni saat önerisi; tanıtım ekleme)
3. Görev oluştur: "[Kişi adı] ile yeni saat belirle": bir sonraki iş günü
4. İkinci kez gelmezse → kişiyi işaretle ve yöneticiyi uyar

---

## Zapier ile araçlar arası desenler

### 1. Yeni lead → CRM + Slack + görev

**Tetikleyici:** Yeni form gönderimi (Typeform, HubSpot, Webflow, kendi sitenin formu)
**Eylemler:**
1. CRM'de kişiyi oluştur/güncelle; formdaki izin kutularını (e-posta, SMS, arama, WhatsApp) ayrı alanlara yaz
2. Zenginleştirme sağlayıcınla zenginleştir (HubSpot Breeze, Clay, Apollo veya benzeri; yalnız gereken alanlar, KVKK notu için [gelen-lead-yonlendirme.md](gelen-lead-yonlendirme.md))
3. Slack #yeni-leadler kanalına kayıt bağlantısıyla bildirim gönder
4. Proje yönetim aracında görev oluştur (Asana, Linear)

### 2. WhatsApp veya telefon talebi → CRM (Türkiye eki)

**Tetikleyici:** WhatsApp Business'ta yeni konuşma veya santral/çağrı kaydında yeni arama (kullandığın aracın resmî entegrasyonu veya webhook'u varsa; yoksa temsilcinin elle kayıt açması)
**Eylemler:**
1. Telefon numarasını CRM kişisiyle eşleştir veya yeni lead oluştur
2. İlk temas kanalını (WhatsApp / telefon) ve kaynak dayanağını yaz: hazır mesaj kodu veya kanala özel numara varsa `kod_bagli`, müşteri söylediyse `beyan`, yoksa "bilinmiyor" (`pazarlama:atif-modeli`)
3. Yönlendirme kurallarıyla ata ve SLA görevini başlat
**Not:** Konuşma içeriğini CRM'e topluca kopyalama; yalnız satış için gereken özeti yaz. Görüşme kaydını baştan söyle ve tam aydınlatma metnine yönlendir; "kayıt altına alınmaktadır" anonsu tek başına aydınlatma sayılmadı (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md` bölüm 15). Ses kaydının saklama süresi gibi kalan sorular: `references/teyit-gerekenler.md`, "Görüşme ve çağrı kayıtları" (hukuki tavsiye değildir)

### 3. Randevu alındı → CRM + hazırlık e-postası

**Tetikleyici:** Yeni Calendly/SavvyCal randevusu
**Eylemler:**
1. CRM kişisini bul veya oluştur
2. Yaşam döngüsü aşamasını MQL yap
3. Atanan temsilciye hazırlık e-postası gönder (CRM bağlantısı, LinkedIn profili, son etkinlik)
4. Görüşme öncesi görev oluştur

### 4. Anlaşma kazanıldı → başlangıç ve fatura

**Tetikleyici:** CRM'de anlaşma aşaması "Kazanıldı" oldu
**Eylemler:**
1. Müşteri başarısı aracında müşteri kaydı oluştur (Vitally, Gainsight, ChurnZero veya kullandığın araç)
2. Muhasebe/ERP programına fatura bilgilerini aktar (resmî entegrasyon veya API varsa) ya da muhasebeye fatura talebi görevi aç
3. Başlangıç proje şablonuna ekle
4. E-posta aracıyla hoş geldin e-postası gönder
5. Slack kanalı oluştur: #musteri-[sirket-adi]
6. Slack'te müşteri başarısı ekibine bildir

### 5. Puan eşiği → araçlar arası eşitleme

**Tetikleyici:** CRM'de lead puanı MQL eşiğini geçti
**Eylemler:**
1. Pazarlama otomasyonu platformunda durumu güncelle
2. Yeniden hedefleme kitlesine ekle (Meta, Google Ads): karma (hash) alınmış e-posta veya telefon listesi anonim sayılmaz, kişisel veri olarak kalır ve yurt dışındaki platforma yüklemek yurt dışına aktarımdır. Yüklemenin hangi hukuki sebebe dayanacağı açık soru; güvenli yol bu amaç için aydınlatma yapıp ayrı açık rıza almak ve rıza vermeyenleri listeden çıkarmak (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md` bölüm 14; `references/teyit-gerekenler.md`, "Müşteri verisini reklam platformlarına göndermek ve ziyaretçi tanımlama"; hukuki tavsiye değildir). Kurulum: `pazarlama:donusum-takibi`
3. SDR erişim dizisini tetikle (kanal onayı ve ret kontrolüyle)
4. Olayı analitiğe kaydet (Mixpanel, Amplitude; kişisel veri göndermeden)

### 6. SLA ihlali → çok kanallı uyarı

**Tetikleyici:** CRM görevi gecikti (MQL takip görevi)
**Eylemler:**
1. Temsilciye Slack'ten doğrudan mesaj gönder
2. Temsilciye e-posta gönder
3. 2+ saat geciktiyse → yöneticiye Slack'ten doğrudan mesaj
4. 4+ saat geciktiyse → yalnız kararlaştırılmış bir yeniden atama kuralı varsa CRM'de yeniden ata (CRM'e geri webhook ile); yoksa yöneticiye taşı

### 7. Haftalık satış hattı özeti

**Tetikleyici:** Zamanlama: her pazartesi 08.00
**Eylemler:**
1. CRM'den satış hattı özetini sorgula (toplam değer, yeni anlaşmalar, bekleyen anlaşmalar, beklenen kapanışlar, faturası kesilip tahsil edilmeyenler)
2. Özet olarak biçimlendir
3. Slack #satis-ekibi kanalına gönder
4. Satış yönetimine e-posta özeti gönder
