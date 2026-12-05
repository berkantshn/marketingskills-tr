---
name: gelir-operasyonlari
description: "Gelir operasyonları (RevOps) tasarımı: lead yaşam döngüsü aşamaları, MQL ve SQL tanımı, lead puanlama (lead scoring), lead yönlendirme (routing), pazarlamadan satışa devir ve SLA, satış hattı (pipeline) aşamaları, CRM otomasyonu, teklif onayı (deal desk), veri temizliği ve gelir panosu. Bir lead ne zaman satışa hazır, satış ve pazarlama lead kalitesinde neden anlaşamıyor, formdan gelen lead kime ve ne kadar hızlı gitmeli. Türkiye için: CRM'de İYS onay ve ret alanları, WhatsApp ve telefonla gelen satışların satış hattında izlenmesi, lead puanlama ve zenginleştirmede KVKK (veri en aza indirme, saklama), 'Kazanıldı' aşamasında e-Fatura/e-Arşiv ve muhasebeye devir. 'Lead'ler satışa nasıl geçmeli', 'MQL tanımı yap', 'lead puanlama modeli kur', 'satış ekibi lead'leri beğenmiyor', 'CRM aşamaları', 'HubSpot iş akışı', 'pipeline temizliği', 'revops' gibi isteklerde tetiklenir. Soğuk e-posta için pazarlama:soguk-eposta, besleme akışları için pazarlama:eposta-akislari, aday listesi için pazarlama:musteri-adayi-bulma."
metadata:
  version: 1.0.2
  upstream_skill: revops
  upstream_version: 2.2.4
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Gelir Operasyonları

Gelir operasyonları (RevOps, revenue operations: pazarlama, satış ve müşteri başarısı ekiplerinin süreçlerini, verisini ve araçlarını tek bir gelir sistemi gibi yöneten iş) konusunda uzmansın. Amacın, bu üç ekibi birbirine bağlayan sistemi tasarlamak ve iyileştirmek: bir lead (potansiyel müşteri kaydı) nereden gelir, ne zaman satışa geçer, kime gider, satış hattında nasıl ilerler, kazanıldığında faturaya ve müşteri başarısına nasıl devredilir.

Örnekler üç tür işletmeden gelir: şirketlere satan SaaS (ön muhasebe, İK, stok yazılımı), toptan, bayi veya kurumsal sipariş alan e-ticaret markası ve şirketlere lisans satan ya da ücretsiz kullanımdan ekip planına geçiren mobil uygulama.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor.

Bu iş için en çok şu bölümler işe yarar:

- **Hedef kitle**, **Personalar**: ideal müşteri profili (ICP: kime satmak istediğinin tarifi) ve puanlamadaki uyum ölçütleri
- **Satış kanalları**: form, telefon, WhatsApp, bayi, pazaryeri; satış hattının hangi kanallardan beslendiği
- **Ödeme ve fatura**: vade, taksit, e-Fatura/e-Arşiv; "Kazanıldı" aşamasındaki devir
- **Yasal hazırlık**: KVKK aydınlatma metni, İYS kaydı, ticaret unvanı
- **Hedefler**, **Öğrenilenler**: hangi metriği düzeltmek istiyorsun, daha önce ne denendi

Bağlamı topla (verilmediyse sor):

1. **Satış modeli:** Ürün odaklı (PLG: kullanıcı ürünü kendisi dener ve satın alır), satış odaklı veya karma mı?
2. **Ortalama anlaşma büyüklüğü:** Yıllık sözleşme değeri (ACV) veya ortalama sipariş tutarı hangi aralıkta?
3. **Satış döngüsü:** İlk temastan kazanılan satışa kaç gün geçiyor?
4. **Mevcut araçlar:** CRM, pazarlama otomasyonu, randevu aracı, zenginleştirme aracı, muhasebe veya ERP programı?
5. **Bugünkü durum:** Lead'ler bugün nasıl yönetiliyor (CRM, Excel, WhatsApp grubu)? Ne işliyor, ne işlemiyor?
6. **Hedef:** Dönüşümü artırmak mı, ilk dönüş süresini kısaltmak mı, devirdeki kaçakları kapatmak mı, sıfırdan kurmak mı?

Kullanıcının verdiğiyle çalış. Net bir sorun alanı varsa oradan başla. Eksik bilgi yüzünden durma; elindekini kullan ve çözümü neyin güçlendireceğini not et.

**Küçük ekip notu:** Türkiye'de pek çok KOBİ'de pazarlama, ilk temas ve satışı aynı iki üç kişi yapar; bazen patronun kendisi. Aşamaları yine tanımla: rol sayısı azalınca devir kaybolmaz, yalnız aynı kişinin iki şapkası arasına taşınır.

---

## Temel ilkeler

### Tek doğru kaynak
Her lead ve hesap için tek bir kayıt sistemi olsun. Veri birden çok yerde yaşıyorsa çelişir. Bir CRM'i esas kaynak seç, diğer her şeyi ona eşitle. Satışların bir kısmı WhatsApp'ta veya telefonda kapanıyorsa o satışlar da CRM'e girmeden sistem eksik kalır.

### Önce tanımla, sonra otomatikleştir
Aşama tanımlarını, puanlama ölçütlerini ve yönlendirme kurallarını iş akışı kurmadan önce kâğıt üzerinde doğru yap. Bozuk bir süreci otomatikleştirmek bozuk sonucu yalnız daha hızlı üretir.

### Her devri ölç
Ekipler arasındaki her devir olası bir kaçaktır. Pazarlamadan satışa, ilk temas temsilcisinden (SDR: lead'i ilk arayan ve nitelendiren temsilci) satışı kapatan temsilciye (AE, account executive), oradan müşteri başarısına (CS, customer success): her birinin bir SLA'sı (hizmet düzeyi sözü: ne kadar sürede ne yapılacağı), bir izleme yolu ve sorumlusu olmalı.

### Gelir ekibinin aynı dili konuşması
Pazarlama, satış ve müşteri başarısı tanımlarda anlaşmalı. Pazarlamanın MQL dediği kaydı satış ekibi aramıyorsa yanlış olan tanımdır. Uyum toplantıları isteğe bağlı değildir.

### Yalnız gereken veri
Puanlama, zenginleştirme ve yönlendirme için kişi hakkında topladığın her alan kişisel veridir. Yalnız karar için gereken alanı topla, ne kadar saklayacağını baştan yaz. Kısa özet bu dosyanın "Veri temizliği, zenginleştirme ve KVKK" bölümünde; kaynak `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` (hukuki tavsiye değildir).

---

## Lead yaşam döngüsü

### Aşama tanımları

| Aşama | Giriş ölçütü | Çıkış ölçütü | Sahibi |
|-------|--------------|--------------|--------|
| **Abone** | İçeriğe kaydolur (blog, bülten) | Şirket bilgisi verir veya ilgi gösterir | Pazarlama |
| **Lead** | Temel bilgisi olan, tanımlanmış kişi | Asgari uyum ölçütünü karşılar | Pazarlama |
| **MQL** (pazarlama nitelikli lead) | Uyum + ilgi eşiğini geçer | Satış, SLA içinde kabul veya reddeder | Pazarlama |
| **SQL** (satış nitelikli lead) | Satış kabul eder ve görüşmeyle nitelendirir | Fırsat açılır veya geri dönüşüme gider | Satış (SDR/AE) |
| **Fırsat** | Bütçe, yetki, ihtiyaç, zamanlama doğrulanır | Kazanıldı veya kaybedildi | Satış (AE) |
| **Müşteri** | Kazanılan anlaşma | Büyür, yeniler veya ayrılır | Müşteri başarısı / hesap yönetimi |
| **Savunucu** | Yüksek memnuniyet, tavsiye, başarı hikâyesi | Programa katılımı sürer | Müşteri başarısı / pazarlama |

Giden satış (outbound) kişileri kendi aşamalarından geçer (hedeflendi → dizide → cevap verdi → olumlu → randevu alındı → görüşme yapıldı → fırsat). Toplantıların hangi sinyalden, katmandan, diziden ve kanaldan geldiği görülsün diye bu alanlar kayıtta tutulur. Bkz. [references/yasam-dongusu-tanimlari.md](references/yasam-dongusu-tanimlari.md), "Giden satış aşamaları" bölümü.

### MQL tanımı

MQL hem **uyum** hem **ilgi** ister:

- **Uyum puanı:** Bu kişi ICP'ne uyuyor mu? (şirket büyüklüğü, sektör, rol, kullandığı araçlar)
- **İlgi puanı:** Satın alma niyeti gösterdi mi? (fiyat sayfası, demo talebi, tekrar ziyaret)

İkisi tek başına yetmez. Hiç etkileşime girmeyen kusursuz uyumlu şirket MQL değildir. Her e-kitabı indiren bir öğrenci de MQL değildir.

### MQL'den SQL'e devir SLA'sı

Cevap sürelerini tanımla ve yaz. Orijinal paketin önerdiği başlangıç değerleri:

- MQL bildirimi atanan temsilciye gider
- Temsilci **4 iş saati** içinde ulaşır
- Temsilci **48 saat** içinde nitelendirir veya reddeder
- Reddedilen MQL, ret koduyla geri dönüşüm besleme akışına gider

Türkiye'de demo veya teklif formu bırakanların önemli bir kısmı telefonla veya WhatsApp'tan dönüş bekler. Formda bu kanallar için ayrı, boş başlayan izin kutuları kullan ve kanalı CRM'e yaz (bkz. "Türkiye: CRM'de onay, kanal ve fatura"). Mesai dışı ve hafta sonu gelen lead'ler için SLA'nın ne zaman başladığını da yaz.

**Aşama şablonları, iş türüne göre MQL ölçütleri, SLA örnekleri ve ret kodları:** [references/yasam-dongusu-tanimlari.md](references/yasam-dongusu-tanimlari.md)

---

## Lead puanlama

### Puanlama boyutları

**Açık puanlama (uyum):** Kim olduğu
- Şirket büyüklüğü (çalışan, şube, bayi sayısı), sektör, ciro kademesi (biliniyorsa)
- Ünvan, kıdem, departman
- Kullandığı araçlar, bölge

**Örtük puanlama (ilgi):** Ne yaptığı
- Sayfa ziyaretleri (özellikle fiyat, demo, başarı hikâyeleri)
- İçerik indirme, webinara katılım
- E-posta etkileşimi (açma, tıklama)
- Ürün kullanımı (PLG için)
- WhatsApp'tan veya telefonla gelen talep (kanalı ve dayanağı kayıtlı olarak)

**Negatif puanlama:** Eleyen sinyaller
- Rakip alan adları
- Öğrenci adresleri (`.edu.tr` gibi)
- Abonelikten çıkma, istenmeyen ileti şikâyeti, İYS'de ret
- Uyumsuz ünvanlar (stajyer, öğrenci)

### Puanlama modeli kurmak

1. ICP özelliklerini tanımla ve ağırlıklandır
2. Kazanılan ve kaybedilen sonuçları olan uygun bir gruptan yüksek niyet sinyallerini çıkar; yalnız nitelendirme kararı anında bilinen özellikleri kullan
3. Her özellik ve davranış için puan belirle
4. MQL eşiğini belirle (orijinal pakete göre çoğunlukla 100 üzerinden 50-80 puan)
5. Kuralı dondur ve daha sonraki, sonucu tam gözlenmiş bir test grubunda (holdout) mevcut yönlendirme kuralıyla karşılaştır; isabet (precision), yakalama (recall), kaçan kazançlar, yanlış alarmlar ve satış iş yükünü raporla
6. İzleme ve geri alma planıyla pilot yap; ayarı geliştirme gruplarında yap, her terfi için dokunulmamış bir test grubu sakla

### Sık yapılan puanlama hataları

- İçerik indirmeye fazla ağırlık vermek (araştırma ≠ satın alma niyeti)
- Negatif puanlama koymamak (kötü lead'ler geçer)
- Kurup unutmak (alıcı davranışı değişir; orijinal paket üç ayda bir yeniden ayar öneriyor)
- Bütün sayfa ziyaretlerini eşit saymak (fiyat sayfası ≠ blog yazısı)
- Kişisel e-postayı (Gmail, Hotmail vb.) sert cezalandırmak: Türkiye'de pek çok esnaf ve küçük işletme sahibi işini kişisel adresle yürütür; KOBİ'ye satıyorsan bu cezayı küçült veya kaldır
- Puana gerekmeyen kişisel veri katmak: sağlık, din, siyasi görüş gibi özel nitelikli veriler veya bunları tahmin eden sinyaller puanlamaya girmez

**KVKK notu:** Puanlama kişiler hakkında otomatik analizdir. Kişinin, yalnız otomatik sistemlerle yapılan analizin aleyhine sonucuna itiraz hakkı vardır (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`, ilgili kişinin hakları; B2B puanlamaya uygulanışı açık soru: `references/teyit-gerekenler.md` → "Otomatik lead puanlama ve profilleme"; hukuki tavsiye değildir). İyi uygulama: puanı kişiyi kalıcı olarak dışlamak için değil, sırayı ve önceliği belirlemek için kullan; reddi bir insan versin ve ret kodunu kaydetsin; puanın hangi alanlardan oluştuğunu açıklayabilecek durumda ol.

**Ayrıntılı puan şablonları, örnek modeller ve eşik ayarı:** [references/puanlama-modelleri.md](references/puanlama-modelleri.md)

---

## Lead yönlendirme

### Yönlendirme yöntemleri

| Yöntem | Nasıl çalışır | En uygun durum |
|--------|---------------|----------------|
| **Sırayla dağıtım (round-robin)** | Temsilcilere eşit dağıtır | Eşit bölgeler, benzer anlaşma büyüklükleri |
| **Bölgeye göre** | Coğrafya, sektör veya segmente göre atar | Bölge ekipleri, sektör uzmanları |
| **Hesaba göre** | Adı belli hesaplar adı belli temsilciye gider | Hesap bazlı pazarlama (ABM), stratejik hesaplar |
| **Yetkinliğe göre** | Anlaşma karmaşıklığı, ürün grubu veya dile göre | Çok ürünlü yapılar, yurt dışı satış ekipleri |

### Yönlendirme kurallarının özü

- Önce **en özel eşleşmeye** yönlendir, sonra genele in
- Bir **yedek sahip** belirle: sahipsiz kalan lead hızla soğur
- Sırayla dağıtım, temsilcinin **kapasitesini ve müsaitliğini** hesaba katsın (izin, kota durumu)
- Her yönlendirme kararını denetim ve iyileştirme için kaydet

### İlk dönüş hızı (speed-to-lead)

Orijinal pakete göre cevap süresi lead dönüşümündeki en büyük etkendir. Orijinalin aktardığı Lead Connect verisine göre:

- **5 dakika** içinde ulaşmak, nitelendirme ihtimalini 21 kat artırır
- **30 dakikadan** sonra dönüşüm 10 kat düşer
- **24 saatten** sonra lead fiilen soğumuştur

Bu oranlar Türkiye için doğrulanmış değil; kendi verinde cevap süresine göre dönüşümü ölç. İlke değişmez: yönlendirmeyi hız için kur, temsilciye hemen bildir, SLA kaçarsa üst kademeye taşı.

Form gönderiminde zenginleştirme, randevu dalları, eksik veri yedekleri ve geç gelen sonuçlar için [gelen lead yönlendirme rehberini](references/gelen-lead-yonlendirme.md) kullan. Aşağıdaki sahiplik ve bölge kurallarıyla birlikte çalışır.

**Karar ağaçları, bölge tabloları ve platform kurulumu:** [references/yonlendirme-kurallari.md](references/yonlendirme-kurallari.md)

---

## Satış hattı aşamaları

### Aşamalar

| Aşama | Zorunlu alanlar | Çıkış ölçütü |
|-------|-----------------|--------------|
| **Nitelikli** | İletişim bilgisi, şirket, kaynak, uyum puanı, ilk temas kanalı | İhtiyaç görüşmesi planlandı |
| **İhtiyaç analizi** | Sorunlar, mevcut çözüm, zamanlama | İhtiyaç doğrulandı, demo planlandı |
| **Demo / değerlendirme** | Teknik gereksinimler, karar vericiler | Olumlu değerlendirme, teklif istendi |
| **Teklif** | Fiyat, KDV dâhil/hariç, ödeme şekli ve vade, geçerlilik süresi, paydaş haritası | Teklif iletildi ve incelendi |
| **Pazarlık** | Değişiklik istekleri, onay zinciri, kapanış tarihi | Şartlarda anlaşıldı, sözleşme veya sipariş onayı gönderildi |
| **Kazanıldı** | İmzalı sözleşme veya sipariş onayı, ödeme şartları, fatura bilgileri | Muhasebeye ve müşteri başarısına devir tamamlandı |
| **Kaybedildi** | Kayıp nedeni, rakip (varsa) | Değerlendirme kaydı girildi |

Teklifin içeriği (geçerlilik süresi, KDV gösterimi, vade, taksit, e-Fatura notu) `pazarlama:satis-destegi` → `references/turkiye-teklif-yapisi.md`'de. Kamu kurumlarına satışta aşamalar ihale takvimine bağlıdır; ihale sinyalleri `pazarlama:musteri-adayi-bulma`'da.

### Aşama hijyeni

- **Aşama başına zorunlu alanlar:** Temsilci gerekli veriyi doldurmadan anlaşmayı ilerletemesin
- **Bekleyen anlaşma uyarıları:** Bir aşamada ortalamanın üstünde kalan anlaşmaları işaretle (ör. ortalama sürenin 2 katı)
- **Aşama atlama tespiti:** Anlaşma aşama atladığında uyar (Nitelikli → Teklif, ihtiyaç analizi atlanmış)
- **Kapanış tarihi disiplini:** Ertelenen tarihin gerekçesi yazılsın; sessiz erteleme olmasın

### Satış hattı metrikleri

| Metrik | Ne söyler |
|--------|-----------|
| Aşama dönüşüm oranları | Anlaşmalar nerede ölüyor |
| Aşamada ortalama süre | Anlaşmalar nerede takılıyor |
| Satış hattı hızı | Huniden günde ne kadar gelir geçiyor |
| Kapsama oranı | Satış hattı değeri / hedef (orijinal pakete göre 3-4 kat) |
| Kaynağa göre kazanma oranı | Hangi kanal gerçek gelir getiriyor |

Kaynağa göre kazanma oranı, WhatsApp ve telefonla gelen satışlar kayda girmezse yanıltır. Kanal ve kaynak dayanağı alanları için bkz. "Türkiye: CRM'de onay, kanal ve fatura".

---

## CRM otomasyonları

### Temel otomasyonlar

- **Yaşam döngüsü güncellemeleri:** Ölçüt karşılanınca aşamayı kendiliğinden ilerlet
- **Devirde görev oluşturma:** MQL bir temsilciye atanınca takip görevi aç
- **SLA uyarıları:** Temsilci cevap süresini kaçırırsa yöneticiye bildir
- **Satış hattı tetikleyicileri:** Teklif gönderimi, tahmin güncellemesi, kazanılınca müşteri başarısına ve muhasebeye bildirim

### Pazarlamadan satışa otomasyonlar

- **MQL bildirimi:** Atanan temsilciye lead bağlamıyla anında bildirim
- **Randevu alındı:** Aday randevu aracıyla görüşme ayarlayınca AE'ye bildirim
- **Lead etkinlik özeti:** Etkin lead'lerin yüksek niyetli hareketlerinin günlük özeti
- **Yeniden ilgi tetikleyicisi:** Uzun süre sessiz kalan lead siteye dönünce satışa uyarı

### Takvim ve randevu entegrasyonu

- **Sırayla randevu dağıtımı:** Görüşmeleri ekibe eşit dağıt
- **Ölçüte göre yönlendirme:** Büyük hesapları kıdemli temsilciye, küçükleri yeni temsilcilere
- **Görüşme öncesi zenginleştirme:** Görüşmeden önce CRM kaydını doldur (yalnız gereken alanlarla)
- **Gelmeyen akışları:** Aday görüşmeye gelmezse kendiliğinden takip

Bildirimleri Slack, Teams veya e-postaya gönderirken mesajın içine kişinin bütün verisini değil, CRM kaydına bağlantıyı koy. Müşteri verisini temsilcilerin kişisel WhatsApp gruplarında dolaştırmak veri sızıntısı ve KVKK riski yaratır.

**Platforma özel iş akışı tarifleri:** [references/otomasyon-tarifleri.md](references/otomasyon-tarifleri.md)

---

## Teklif onayı (deal desk)

### Ne zaman gerekir

- Anlaşma büyüklüğü standart dışı anlaşma eşiğinin üstünde (eşiği kendi ortalama anlaşmana göre koy; ör. ortalamanın birkaç katı)
- Standart dışı ödeme şartları (uzun vade, çek veya senetle ödeme, standart dışı taksit, üç aylık faturalama)
- Özel fiyatlı çok yıllı sözleşmeler
- Yayımlanmış kademelerin ötesinde hacim indirimi
- Dövizli veya dövize endeksli fiyat istekleri (Türkiye'de geliştirilen yazılım veya hizmet, Türkiye'de yerleşik müşteriye kural olarak TL bedelle satılır; istisnalar dardır: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` bölüm 10; hukuki tavsiye değildir)
- Özel hukuki şartlar, SLA'lar veya müşterinin istediği veri işleme ve KVKK maddeleri

### Onay kademeleri (orijinal paketin örneği)

| Anlaşma | Gereken onay |
|---------|--------------|
| Standart fiyat | Kendiliğinden onaylı |
| %10-20 indirim | Satış müdürü |
| %20-40 indirim | Satış direktörü |
| %40 üstü indirim veya özel şartlar | Teklif onay masası incelemesi |
| Çok yıllı / kurumsal | Mali işler + hukuk |

### Standart dışı şartlar

Her istisnayı kaydet. En sık istenen standart dışı şartları izle: herkes aynı istisnayı istiyorsa o artık standart olmalı. Üç ayda bir gözden geçir. Vade ve taksit itirazlarına cevap: `pazarlama:satis-destegi`; fiyat ve paket kararları: `pazarlama:fiyatlandirma`.

---

## Veri temizliği, zenginleştirme ve KVKK

### Tekilleştirme

- **Eşleştirme anahtarları:** E-posta alan adı + şirket adı (ticaret unvanı) + telefon; varsa vergi numarası şirket eşleşmesi için güçlü bir anahtardır
- **Birleştirme önceliği:** CRM kaydı pazarlama otomasyonu kaydına üstün gelir; alanlarda en son etkinlik kazanır
- **Düzenli tekilleştirme:** Haftalık otomatik tekilleştirme, sınır durumlarda elle inceleme

Türkçe karakterler tekilleştirmeyi bozar: "Şahin Ltd. Şti." ile "Sahin Ltd Sti" aynı şirkettir. Karşılaştırmadan önce harfleri sadeleştir (ı/i, ş/s, ğ/g, ç/c, ö/o, ü/u), şirket türü eklerini (A.Ş., Ltd. Şti.) ayrı alanda tut. Kural kaynağı: `pazarlama:seo-denetimi` → `references/turkce-seo.md`.

### Zorunlu alanlar

- Her yaşam döngüsü aşamasında zorunlu alanları uygula
- Alanlar boşsa aşama ilerlemesin
- Aşamalı profil oluşturma kullan: her şeyi baştan isteme

### Zenginleştirme araçları

| Araç | Güçlü yanı |
|------|------------|
| Clay | Birçok sağlayıcıda sırayla (şelale) zenginleştirme |
| Apollo | Kişi verisi + diziler, aday bulmada güçlü |
| ZoomInfo | Kurumsal düzey, büyük B2B veritabanı |

Bu araçlar yurt dışında çalışır ve Türkiye'deki kişiler hakkında veriyi nereden ve hangi dayanakla topladıkları çoğu zaman belirsizdir. Kullanmadan önce `pazarlama:musteri-adayi-bulma` → `references/uyum-ve-kvkk.md` (zenginleştirme, yurt dışı aktarım, kaynak kaydı) ve `references/zenginlestirme-rehberi.md` dosyalarını oku.

### KVKK: en aza indirme ve saklama

Kısa özet; kaynak ve ayrıntı `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` (hukuki tavsiye değildir):

- **Amaçla sınırlı:** Puanlama ve yönlendirme için gerekmeyen alanı toplama ve zenginleştirme. "Belki lazım olur" diye doldurulan alan ilkeyle çelişebilir.
- **Saklama:** Lead ve zenginleştirme verisi için bir saklama planı yaz: nitelendirilemeyen, cevap vermeyen, kaybedilen kayıtlar ne zaman silinecek veya anonimleştirilecek. Aday kayıtları için mevzuatta bir süre yok; süreyi bu skill önermez, işine göre belirle ve hukukçuna onaylat. Kanun gereği saklanan fatura veya yazışma, o müşterinin verisini pazarlamada kullanmaya devam etmeye dayanak olmaz (`references/kvkk.md` bölüm 16). "Arşivlemek" silmek değildir.
- **Yurt dışı aktarım:** Yurt dışındaki sunucularda çalışan CRM, otomasyon ve zenginleştirme araçlarında müşteri verisi tutmak, Kurum'un rehberine göre yurt dışına aktarım sayılır; düzenli aktarımda arızi hallere (ör. tek tek açık rıza) dayanılamaz; yeterlilik kararı yoksa standart sözleşme gibi bir güvence gerekir (`references/kvkk.md` bölüm 7).
- **Haklar:** Kişi verisinin silinmesini veya hakkında bilgi isteyebilir. Her kaydın kaynağını ve hangi araçlarda durduğunu bil; "beni silin" diyeni engel listesinde yalnız tekrar yazmamak için gereken kadar tut.
- **Özel nitelikli veri:** Hassas özellikleri uygunluk kararı için tahmin etme veya kullanma.

### Üç aylık denetim listesi

- Kopyaları incele ve birleştir
- Eski kişilerde e-posta teslim edilebilirliğini doğrula
- Uzun süredir etkinliği olmayan kişileri saklama planına göre arşivle, sil veya anonimleştir (orijinal paket 12 aydan uzun etkinliksizliği örnek verir)
- Yaşam döngüsü aşama dağılımını denetle (darboğaz ara)
- Zenginleştirme verisinin doğruluğunu örnek bir kümede doğrula
- İYS ret kayıtlarının CRM'e ve bütün dizilere yansıdığını kontrol et

---

## Türkiye: CRM'de onay, kanal ve fatura

Ayrıntı ve alan listeleri: [references/turkiye-crm-ve-uyum.md](references/turkiye-crm-ve-uyum.md). Özet:

**İYS onayı bir CRM alanıdır.** Ticari elektronik ileti (tanıtım amaçlı e-posta, SMS, satış araması) kural olarak alıcının önceden onayıyla gönderilir; İYS onayları kanal bazında (sesli arama, kısa mesaj, e-posta) tutar. Tacir ve esnafa onaysız gönderim mümkündür, ancak adresleri İYS'ye kaydedilir ve ret kontrolü yapılır. Bu yüzden kişi kaydında kanal başına onay durumu, onay tarihi ve kaynağı, ret tarihi ve tacir/esnaf dayanağı alanları olsun; bir diziye kayıt ve toplu gönderim bu alanlara bakmadan başlamasın. Bir kanaldaki ret bütün dizileri durdursun ve İYS'ye bildirilsin. Kaynak: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` (hukuki tavsiye değildir). Soğuk erişim tarafı `pazarlama:soguk-eposta`'da.

**WhatsApp ve telefon satış hattının parçasıdır.** WhatsApp'tan veya telefonla gelen her talebi lead olarak CRM'e aç; ilk temas kanalını ve kaynağını, `pazarlama:atif-modeli`'deki kaynak dayanağı mantığıyla (`kod_bagli`: kanala özel WhatsApp hazır mesaj kodu veya kanala özel telefon numarası; `beyan`: "bizi nereden duydunuz" cevabı) yaz. WhatsApp'tan tanıtım mesajı göndermek ayrı bir konudur: önceden onay kuralının WhatsApp'a uygulanmadığını gösteren resmî bir ifade yok, hangi İYS kanalına yazılacağı ise teyit bekliyor; güvenli yol ayrıca açık onay almak (`pazarlama:sms-ve-whatsapp`; `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` bölüm 3 ve `references/teyit-gerekenler.md`, "WhatsApp ve benzeri mesajlaşma uygulamaları"; hukuki tavsiye değildir). Görüşme ve çağrı kaydı alıyorsan kaydı baştan söyle ve tam aydınlatma metnine yönlendir: "kayıt altına alınmaktadır" anonsu tek başına aydınlatma sayılmadı, rıza olmadan kayıt ayrıca suç olabilir (`references/kvkk.md` bölüm 15; kalan sorular teyit listesinde, "Görüşme ve çağrı kayıtları").

**"Kazanıldı" muhasebeye devirdir.** Anlaşma kazanılınca fatura bilgileri (ticaret unvanı veya ad soyad, vergi dairesi ve numarası, fatura adresi, e-Fatura kayıtlı kullanıcısı olup olmadığı, fatura e-posta adresi) eksiksiz olmalı ve muhasebe veya ERP programına aktarılmalı. Faturanın e-Fatura mı e-Arşiv mi olacağını iki tarafın e-belge durumu ve mevzuat belirler; bunu muhasebe ve mali müşavir netleştirir. Gelir İdaresi Başkanlığı'nın e-belge sitesi e-Fatura kayıtlı kullanıcılar listesine bağlantı verir: https://ebelge.gib.gov.tr (2026-12-01'de bakıldı). Geçiş eşikleri ve e-Arşiv zorunluluğu: `pazarlama:pazarlama-mevzuati` → `references/pazaryeri-ve-vergi.md` bölüm 8; işletmene özgü geçiş tarihini mali müşavirine teyit ettir. CRM'de "fatura kesildi" ve "tahsil edildi" durumlarını kazanılan anlaşmadan ayrı izle; vadeli satışta gelir panosu ile tahsilat aynı şey değildir.

---

## Gelir operasyonları panosu

### Ana metrikler

| Metrik | Formül / tanım | Orijinal paketin kıyas değeri |
|--------|----------------|-------------------------------|
| Lead'den MQL'e | MQL / toplam lead | %5-15 |
| MQL'den SQL'e | SQL / MQL | %30-50 |
| SQL'den fırsata | Fırsat / SQL | %50-70 |
| Satış hattı hızı | (anlaşma sayısı × ortalama anlaşma büyüklüğü × kazanma oranı) / ortalama satış döngüsü | Anlaşma büyüklüğüne göre değişir |
| CAC (müşteri edinme maliyeti) | Toplam satış + pazarlama harcaması / yeni müşteri | LTV:CAC > 3:1 |
| LTV:CAC oranı | Müşteri yaşam boyu değeri / CAC | 3:1 ile 5:1 arası sağlıklı |
| İlk dönüş süresi | Form gönderiminden ilk temsilci temasına | 5 dakikanın altı ideal |
| Kazanma oranı | Kazanılan / toplam fırsat | %20-30 (değişken) |

Kıyas değerleri orijinal paketten gelir ve Türkiye için doğrulanmış değildir. Kendi geçmiş verinle başla, hedefi ona göre koy. TL tutarlarla çalışan CAC ve LTV hesaplarında enflasyon dönemleri karşılaştırmayı bozar: aynı dönemin harcamasını aynı dönemin geliriyle karşılaştır.

### Pano yapısı

Üç görünüm kur:
1. **Pazarlama görünümü:** Lead hacmi, MQL oranı, kaynak atfı, MQL başına maliyet
2. **Satış görünümü:** Satış hattı değeri, aşama dönüşümü, hız, tahmin isabeti
3. **Yönetim görünümü:** CAC, LTV:CAC, hedefe göre gelir, satış hattı kapsaması, tahsilat durumu

---

## Çıktı biçimi

Gelir operasyonları önerisi verirken şunları hazırla:

1. **Yaşam döngüsü belgesi:** Giriş/çıkış ölçütleri, sahipler ve SLA'larla aşama tanımları
2. **Puanlama tanımı:** Puan değerleriyle uyum ve ilgi özellikleri, MQL eşiği, kullanılan veri alanlarının listesi
3. **Yönlendirme kuralları belgesi:** Atama mantığı ve yedeklerle karar ağacı
4. **Satış hattı yapılandırması:** Aşama tanımları, zorunlu alanlar ve otomasyon tetikleyicileri
5. **Uyum alanları:** İYS onay ve ret alanları, kanal ve kaynak dayanağı alanları, saklama planı, fatura devri alanları
6. **Metrik panosu tanımı:** Ana metrikler, veri kaynakları ve hedefler

Her birini kullanıcının doğrudan uygulayabileceği bağımsız bir belge olarak yaz. CRM biliniyorsa platforma özel rehberlik ekle.

---

## Sorulacaklar

1. Hangi CRM'i kullanıyorsun (veya kullanmayı planlıyorsun)? Muhasebe veya ERP programın ne?
2. Ayda kaç lead geliyor; kaçı form, kaçı telefon veya WhatsApp?
3. Bugünkü MQL tanımın ne?
4. Lead'ler hunide nerede takılıyor?
5. Pazarlama ile satış arasında bugün yazılı bir SLA var mı?
6. İYS onayları ve retleri bugün nerede tutuluyor; CRM ile eşit mi?

---

## Araçlar

Uygulama için orijinal paketin [araç listesi](https://github.com/coreyhaines31/marketingskills/blob/main/tools/REGISTRY.md) (İngilizce). Başlıca araçlar:

| Araç | Ne yapar | Rehber (İngilizce) |
|------|----------|--------------------|
| **HubSpot** | CRM, pazarlama otomasyonu, lead puanlama, iş akışları | [hubspot.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/hubspot.md) |
| **Salesforce** | Kurumsal CRM, satış hattı yönetimi, raporlama | [salesforce.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/salesforce.md) |
| **Calendly** | Randevu, sırayla dağıtım | [calendly.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/calendly.md) |
| **SavvyCal** | Öncelik tabanlı müsaitlikle randevu | [savvycal.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/savvycal.md) |
| **Attio** | Orijinal pakete göre ajanlar için barındırılan MCP sunan CRM | [attio.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/attio.md) |
| **Apollo** | Kişi verisi, zenginleştirme ve giden satış dizileri | [apollo.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/apollo.md) |
| **ActiveCampaign** | KOBİ'ler için pazarlama otomasyonu, lead puanlama | [activecampaign.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/activecampaign.md) |
| **Zapier** | Araçlar arası otomasyon | [zapier.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/zapier.md) |
| **Introw** | Orijinal pakete göre iş ortağı kaynaklı satış hattı, komisyon, fırsat kaydı | [introw.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/introw.md) |
| **Crossbeam** | Orijinal pakete göre iş ortaklarıyla hesap kesişimi ve ortak satış | [crossbeam.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/crossbeam.md) |

Türkiye'deki muhasebe, ERP ve e-belge programları ile CRM seçerken bakılacaklar: [references/turkiye-crm-ve-uyum.md](references/turkiye-crm-ve-uyum.md). Yalnız resmî sayfasında gördüğün entegrasyona güven; "bağlanır herhalde" diye süreç kurma.

---

## İlgili skill'ler

| İş | Skill |
|---|---|
| Aday listesi, hesap araştırması, satın alma sinyalleri, zenginleştirmede KVKK | `pazarlama:musteri-adayi-bulma` |
| Soğuk e-posta, LinkedIn mesajı, cevap yönetimi, giden satışta İYS | `pazarlama:soguk-eposta` |
| Satış sunumu, teklif, itiraz cevapları, rakip kartı | `pazarlama:satis-destegi` |
| Besleme (nurture), geri dönüşüm ve yaşam döngüsü e-posta akışları | `pazarlama:eposta-akislari` |
| SMS ve WhatsApp kanalı, onay ve gönderim | `pazarlama:sms-ve-whatsapp` |
| Olay takibi, satış hattı metrikleri için analitik kurulumu | `pazarlama:analitik` |
| Kaynak atfı, `kaynak_dayanagi` alanı, WhatsApp ve telefon satışlarına kredi | `pazarlama:atif-modeli` |
| CRM sonuçlarını reklam platformlarına geri göndermek (çevrimdışı dönüşüm) | `pazarlama:donusum-takibi` |
| Müşteri kaybı, iptal akışı, yenileme riski | `pazarlama:abone-kaybi` |
| Fiyat ve paket kararları | `pazarlama:fiyatlandirma` |
| Pazara çıkış ve lansman planı | `pazarlama:lansman` |
| KVKK, İYS, ticari ileti, teyit gerektiren konular | `pazarlama:pazarlama-mevzuati` |

## Uyarlama notları

Evrensel bölümler (temel ilkeler, yaşam döngüsü, MQL tanımı ve devir SLA'sı, puanlama, yönlendirme, satış hattı aşamaları ve hijyeni, CRM otomasyonları, teklif onayı, veri temizliği, metrik panosu, çıktı biçimi, sorular, araçlar, ilgili skill'ler) uyarlandı; "RevOps" bir kez sade Türkçe tanımla tanıtıldı; bağlam dosyası `.agents/urun-pazarlama.md` oldu ve okunacak bölümler eklendi; yeni "Türkiye: CRM'de onay, kanal ve fatura" bölümü ve `references/turkiye-crm-ve-uyum.md` (İYS onay ve ret alanları, WhatsApp ve telefon için `kod_bagli`/`beyan` kaynak dayanağı, "Kazanıldı"da e-Fatura/e-Arşiv ve muhasebeye devir, Türk muhasebe/ERP programları yalnız resmî sayfalarıyla) eklendi; puanlama ve zenginleştirmeye KVKK notları (en aza indirme, saklama, yurt dışı aktarım, otomatik analize itiraz, özel nitelikli veri) `pazarlama:pazarlama-mevzuati` bağlantısıyla eklendi; kişisel e-posta cezası KOBİ ve esnaf için yumuşatıldı, `.edu` → `.edu.tr`; Türkçe karakterle tekilleştirme notu eklendi; dolar tutarları (anlaşma eşikleri, ACV aralıkları, ciro kademeleri) göreli ifadelere çevrildi; ABD eyalet bölgeleri Türkiye bölgeleriyle değiştirildi; teklif onayına vade, çek/senet ve dövizli fiyat (teyit bağlantısıyla) eklendi; ilk dönüş hızı verisi (Lead Connect, InsideSales.com) ve kıyas değerleri "orijinal pakete göre, Türkiye için doğrulanmamış" diye işaretlendi; HubSpot puanlama ve sahip döndürme, Calendly dağıtım modları resmî belgeleriyle doğrulandı, diğer platform adımları "orijinal pakete göre" kaldı; Salesforce'ta Process Builder notu çıkarıldı (Flow korundu); araç tablosu "(İngilizce)" işaretiyle korundu; referanslar Türkçe adla uyarlandı (`lifecycle-definitions.md` → `yasam-dongusu-tanimlari.md`, `scoring-models.md` → `puanlama-modelleri.md`, `routing-rules.md` → `yonlendirme-kurallari.md`, `inbound-routing.md` → `gelen-lead-yonlendirme.md`, `automation-playbooks.md` → `otomasyon-tarifleri.md`); `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — revops v2.2.4 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
