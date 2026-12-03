# Kitle Hedefleme

Büyük reklam platformlarında ayrıntılı hedefleme stratejileri. Hatırlatma: kitle bilgisinin çoğu artık hedefleme filtresine değil kreatife gider (SKILL.md'deki platform tablosu); bu dosya filtre tarafının nasıl kurulacağını anlatır.

## İçindekiler
- Türkiye'de kitle hedeflemenin hukuki çerçevesi
- Google Ads kitleleri (Arama, Demand Gen/YouTube)
- Meta kitleleri (Temel, Özel, Benzer)
- LinkedIn kitleleri
- TikTok kitleleri
- X (Twitter) kitleleri
- Kitle büyüklüğü
- Yeniden hedefleme stratejileri
- Hariç tutma stratejisi

## Türkiye'de kitle hedeflemenin hukuki çerçevesi

Kısa özet, ayrıntı ve kaynak `pazarlama:pazarlama-mevzuati` içinde; hukuki tavsiye değildir:

- **Müşteri listesi yüklemek** (e-posta, telefon) kişisel veri işlemektir: platformun karma (hash) alması veriyi anonim yapmaz, liste kişisel veri olarak kalır; platform yurt dışındaysa yükleme yurt dışına aktarımdır. Yüklemenin hangi hukuki sebebe dayanacağı hâlâ açık; güvenli yol bu amaç için aydınlatma yapıp ayrı açık rıza almak ve rıza vermeyenleri listeden çıkarmaktır (`references/kvkk.md` bölüm 7 ve 14).
- **Hedefli reklamcılık:** davranış, konum veya demografiye dayalı kişiye özel reklamda, reklamın hangi ölçütlerle gösterildiğine ve bunun nasıl değiştirileceğine dair bilgi verilmesi ve çocuklara profillemeye dayalı hedefli reklam yapılmaması gibi kurallar var. Meta ve Google gibi platformlar bu yükümlülüğün sayıldığı aktörler arasında değil; platformda hedefli reklam veren işletme bilgilendirmeden kendisinin sorumlu olduğunu varsaymalı. Platformun "Bu reklamı neden görüyorum?" aracının bunu karşılayıp karşılamadığı hâlâ açık; güvenli yol, reklamın yönlendirdiği sayfada veya gizlilik ve çerez metninde hedefleme ölçütlerini ve platformun reklam tercihleri sayfasının bağlantısını göstermek. `references/reklam-ve-etkileyici.md` bölüm 9 ve `references/teyit-gerekenler.md`.
- **Piksel ve çerezle oluşturulan kitleler** çerez onayına bağlıdır; onay vermeyen ziyaretçi yeniden pazarlama listesine girmemeli. Teknik kurulum: `pazarlama:donusum-takibi`.

## Google Ads kitleleri

### Arama kampanyası hedeflemesi

**Anahtar kelimeler:**
- Tam eşleme: [kelime]; en isabetli, düşük hacim
- Sıralı eşleme: "kelime"; orta isabet ve hacim
- Geniş eşleme: kelime; en yüksek hacim, akıllı teklifle kullan

Türkçe karakterli ve karaktersiz yazımlar, ekler ve negatiflerin yakın varyasyonları kapsamaması için [google-arama-rehberi.md](google-arama-rehberi.md).

**Kitle katmanlama:**
- Kitleleri önce "gözlem" modunda ekle
- Performansı kitleye göre incele
- İyi performans gösterenleri "hedefleme" moduna al

**Arama ağı için yeniden pazarlama listeleri (RLSA):**
- Terimlerini arayan eski ziyaretçilere daha yüksek teklif ver
- Geri dönen arayanlara farklı reklam göster
- Dönüşenleri yeni müşteri kampanyalarından hariç tut

### Demand Gen ve YouTube hedeflemesi

Google'a göre görüntülü reklam kampanyaları 2026'dan itibaren aşamalı olarak Demand Gen'e taşınıyor; yeni görüntülü kampanyalar ileride yalnız Demand Gen içinde açılabilecek ([Google Ads: Demand Gen'e geçiş](https://support.google.com/google-ads/answer/17051545), İngilizce). Aşağıdaki kitle türlerinin hangi kampanya türünde kullanılabildiğini hesabında kontrol et.

**Özel kitleler (arama davranışından):**
- Son arama davranışına dayanır
- Dönüşen anahtar kelimelerinden oluştur
- Yüksek niyetli, yeni müşteri bulmak için iyi

**Pazardaki kitleler:**
- Çözüm araştıran kişiler
- Google tarafından hazır
- İsabet için demografiyle katmanla

**Yakın ilgi kitleleri:**
- İlgi alanları ve alışkanlıklara dayanır
- Bilinirlik için daha uygun
- Geniştir ama alakasız olanlar hariç tutulabilir

**Müşteri Eşleştirme (Customer Match):**
- E-posta/telefon listesi yükle
- Mevcut müşterileri yeniden hedefle veya hariç tut
- Google'a göre liste üyelikleri 540 gün sonra düşer; listenin uygun kalması için bu süre içinde en az 100 üyenin eklenmesi veya güncellenmesi gerekir ([Google Ads: Customer Match](https://support.google.com/google-ads/answer/6379332), İngilizce). Listeyi düzenli yenile.

**Benzer kitleler artık yok:** Google, benzer kitleleri ("similar segments") 2023'te hedefleme ve raporlamada üretmeyi bıraktı ([Search Ads 360 yardımı](https://support.google.com/sa360/answer/13388565), İngilizce). Yerlerinde optimize edilmiş hedefleme ([Google Ads](https://support.google.com/google-ads/answer/12463119), İngilizce) ve Demand Gen'de benzer segmentler (Lookalike segments) var ([Google Ads](https://support.google.com/google-ads/answer/13541369), İngilizce). Her ikisinde de kaynak listen bir *sinyaldir*; en iyi sonucu yüksek değerli müşterilerden oluşan bir liste verir.

---

## Meta kitleleri

### Temel kitleler (ilgi/demografi)

**İlgi hedefleme ipuçları:**
- Geniş başla, algoritmanın optimize etmesine izin ver (Andromeda döneminde ilgi yığmak çoğu zaman zarar veriyor, bkz. [meta-andromeda-rehberi.md](meta-andromeda-rehberi.md))
- İsabet gerekiyorsa ilgileri VE mantığıyla katmanla
- Mevcut müşterileri her zaman hariç tut

**Demografik hedefleme:**
- Yaş ve cinsiyet (ürüne özgüyse)
- Konum (il, ilçe veya bir nokta çevresinde yarıçap; yerel işletmede hizmet verdiğin alanla sınırla)
- Dil (Türkiye'de Türkçe; turistik bölgelerde ve ihracatta ek diller)
- Eğitim ve iş (verisi artık sınırlı)

**Davranış hedefleme:**
- Satın alma davranışı
- Cihaz kullanımı
- Seyahat kalıpları
- Hayat olayları

Hangi seçeneklerin Türkiye'de ve hangi reklam kategorisinde kullanılabildiğini Reklam Yöneticisi'nde kontrol et; Meta zamanla ayrıntılı hedefleme seçeneklerini kaldırıp birleştiriyor.

### Özel hedef kitleler

**Web sitesi ziyaretçileri:**
- Meta'ya göre varsayılan saklama süresi 30 gündür; kitle küçükse 180 güne çıkarmayı deneyebilirsin ([Meta: web sitesi özel hedef kitle büyüklüğü](https://www.facebook.com/business/help/237515166435276), İngilizce)
- Belirli sayfa ziyaretçileri (ürün, sepet, ödeme, fiyat)
- Sitede geçirilen süre eşikleri
- Sıklık (X kez ziyaret etti)

**Müşteri listesi:**
- E-posta/telefon yükle (telefonu `+90` ile uluslararası biçimde)
- Eşleşme oranı orijinal pakete göre genellikle %30-70; Türkiye'de telefon numarası e-postadan daha iyi eşleşebilir, kendi listenle ölç
- Düzenli yenile

**Etkileşim kitleleri:**
- Video izleyenler (%25, %50, %75, %95)
- Sayfa/profil ile etkileşenler
- Form açanlar
- Instagram ile etkileşenler
- WhatsApp'a tıklatan reklamlarda sohbet başlatanlar (kullanılabilirliği kontrol et)

**Uygulama etkinliği:**
- Uygulamayı yükleyenler
- Uygulama içi olaylar
- Satın alma olayları

### Benzer hedef kitleler (Lookalike)

Meta'ya göre benzer kitle için kaynakta en az 100 kişi gerekir, 1.000-5.000 kişilik bir kaynak önerilir; kaynak kitledeki kişiler benzer kitleden çıkarılır ve konum artık benzer kitleyi oluştururken değil, reklam setinin konum ayarından gelir ([Meta: benzer hedef kitle oluşturma](https://www.facebook.com/business/help/465262276878947), İngilizce). Benzer kitleler bazı finansal ürün, iş ve konut reklamlarında sınırlı veya kullanılamaz (aynı sayfa).

**Kaynak kalitesi önemli:**
- Tüm müşterileri değil, yaşam boyu değeri yüksek müşterileri kullan
- Satın alanlar > lead'ler > tüm ziyaretçiler
- E-ticarette iade edenleri kaynaktan çıkar

**Büyüklük (orijinal pakete göre):**
- %1: en benzer, en küçük erişim
- %1-3: çoğu durum için iyi denge
- %3-5: daha geniş, ölçek için iyi
- %5-10: çok geniş, yalnız bilinirlik

**Katmanlama:**
- Başta benzer kitle + ilgi = daha fazla isabet
- Ölçeklerken yalnız benzer kitleyi test et
- Kaynak kitleyi hariç tut (Meta bunu zaten yapıyor; müşteri listesi ayrıca hariç tutulmalıysa ekle)

---

## LinkedIn kitleleri

LinkedIn B2B'de Türkiye'de de kullanılıyor, ama kitleler ABD'ye göre küçüktür; aşağıdaki kombinasyonları uygulamadan önce Kampanya Yöneticisi'ndeki tahmini kitle büyüklüğüne bak. Türkiye'de B2B karar vericilerin bir kısmına Instagram ve WhatsApp üzerinden de ulaşılır. LinkedIn işletme ayrıntıları: [linkedin-b2b-rehberi.md](linkedin-b2b-rehberi.md).

### Göreve dayalı hedefleme

**Ünvanlar:**
- Belirli ol ("Pazarlama" değil "Pazarlama Direktörü")
- LinkedIn ünvanları normalleştirir ama doğrula; Türkiye'de aynı rol Türkçe ve İngilizce ünvanlarla yazılır ("Satın Alma Müdürü" / "Procurement Manager"), ikisini de ekle
- İlgili ünvanları birlikte ekle
- Alakasız ünvanları hariç tut

**İş fonksiyonları:**
- Ünvanlardan geniş
- Kıdemle birleştir
- Bilinirlik kampanyaları için iyi

**Kıdem düzeyleri:**
- Giriş, Kıdemli, Yönetici, Direktör, Başkan Yardımcısı, Üst Yönetici, Ortak
- İsabet için fonksiyonla katmanla

**Yetenekler:**
- Kişinin kendi beyanı, daha az güvenilir
- Teknik roller için iyi
- Genişleme katmanı olarak kullan

### Şirkete dayalı hedefleme

**Şirket büyüklüğü:**
- 1-10, 11-50, 51-200, 201-500, 501-1000, 1001-5000, 5000+
- B2B için ana filtre

**Sektör:**
- Şirket sınıflandırmasına dayanır
- Geniş olabilir, diğer ölçütlerle katmanla

**Şirket adları (hesap bazlı pazarlama):**
- Hedef şirket listesini yükle
- Orijinal pakete göre en az 300 şirket öneriliyor; Türkiye'de bir sektördeki şirket sayısı buna yetmeyebilir, listeyi komşu sektörlerle genişlet
- Eşleşme oranı değişir; Türkçe şirket adlarını ünvan ekleriyle (A.Ş., Ltd. Şti.) ve LinkedIn sayfasındaki adla karşılaştır

**Şirket büyüme hızı:**
- Hızlı işe alım = bütçe var
- Zamanlama için iyi sinyal

### İyi çalışan kombinasyonlar

| Kullanım | Hedefleme kombinasyonu |
|----------|------------------------|
| Kurumsal satış | Şirket büyüklüğü 1000+ + Başkan Yardımcısı/Üst Yönetici + Sektör |
| KOBİ satışı | Şirket büyüklüğü 11-200 + Yönetici/Direktör + Fonksiyon |
| Geliştirici araçları | Yetenekler + İş fonksiyonu + Şirket türü |
| Hesap bazlı pazarlama | Şirket listesi + Karar verici ünvanları |
| Geniş bilinirlik | Sektör + Kıdem + Coğrafya |

---

## TikTok kitleleri

### Hedefleme seçenekleri:
- Demografi (yaş, cinsiyet, konum)
- İlgi alanları (TikTok kategorileri)
- Davranışlar (video etkileşimleri)
- Cihaz (iOS/Android, bağlantı türü)
- Özel kitleler (piksel, müşteri dosyası)
- Benzer kitleler

### İyi uygulamalar:
- Orijinal pakete göre kitle genç ağırlıklı (çoğunlukla 18-34); Türkiye'deki yaş dağılımını TikTok Reklam Yöneticisi'ndeki tahmini kitleyle kontrol et
- İlgi hedeflemesi geniştir
- Kreatif hedeflemeden daha önemli
- Geniş hedeflemeyle algoritmanın optimize etmesine izin ver
- 18 yaş altına yönelik reklam seçenekleri sınırlıdır; Türkiye'de çocuklara profillemeye dayalı hedefli reklam yapılamaz (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`)

---

## X (Twitter) kitleleri

### Hedefleme seçenekleri:
- Takipçi benzerleri (X hesabının takipçilerine benzer hesaplar)
- İlgi kategorileri
- Anahtar kelimeler (gönderilerde)
- Sohbet konuları
- Etkinlikler
- Özel kitleler (kendi listelerin)

### İyi uygulamalar:
- İlgili hesapların takipçi benzerleri iyi çalışır
- Anahtar kelime hedeflemesi süren sohbetleri yakalar
- Orijinal pakete göre BGBM LinkedIn/Meta'dan düşük
- Daha az isabetli, bilinirlik için daha iyi
- Türkiye'de X daha çok haber ve gündem mecrası; gündem hızla değiştiği için reklamın yanına çıkacak içerik riskini (marka güvenliği) izle

---

## Kitle büyüklüğü

Orijinal paketin (ABD pazarı için) verdiği değerler:

| Platform | Önerilen asgari | İdeal aralık |
|----------|-----------------|--------------|
| Google Arama | Ayda 1.000+ arama | 5.000-50.000 |
| Google Demand Gen/Görüntülü | 100.000+ | 500 bin - 5 milyon |
| Meta | 100.000+ | 500 bin - 10 milyon |
| LinkedIn | 50.000+ | 100 bin - 500 bin |
| X | 50.000+ | 100 bin - 1 milyon |
| TikTok | 100.000+ | 1 milyon+ |

Türkiye'de ulusal satış yapan bir e-ticaret işletmesi için Meta ve TikTok'ta bu aralıklara ulaşmak kolaydır; tek ilçede hizmet veren yerel işletme ve niş B2B için zordur. Küçük kitlede daha az reklam seti, daha geniş yarıçap ve daha uzun değerlendirme penceresi kullan.

Çok dar = pahalı, yavaş öğrenme
Çok geniş = boşa harcama, düşük alaka

## Yeniden hedefleme stratejileri

### Huniye göre yaklaşım

| Huni aşaması | Kitle | Mesaj | Amaç |
|--------------|-------|-------|------|
| Üst | Blog okuyanlar, video izleyenler | Eğitici, sosyal kanıt | Değerlendirmeye taşımak |
| Orta | Fiyat/özellik sayfası ziyaretçileri | Vaka çalışmaları, demolar, müşteri yorumları | Karara taşımak |
| Alt | Sepeti terk edenler, deneme kullanıcıları | Aciliyet (gerçek olan), itiraz karşılama, taksit ve kargo bilgisi | Dönüştürmek |

Sahte aciliyet ("son 2 ürün" doğru değilse) Türkiye'de yanıltıcı reklam sayılabilir (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`; hukuki tavsiye değildir).

### Yeniden hedefleme pencereleri (pratisyen değerleri)

| Aşama | Pencere | Sıklık sınırı |
|-------|---------|---------------|
| Sıcak (sepet/deneme) | 1-7 gün | Daha yüksek olabilir |
| Ilık (önemli sayfalar) | 7-30 gün | Haftada 3-5 |
| Soğuk (herhangi bir ziyaret) | 30-90 gün | Haftada 1-2 |

### Kurulacak hariç tutmalar
- Mevcut müşteriler (ek satış yoksa) ve yakın zamanda dönüşenler (7-14 günlük pencere)
- Hemen çıkan ziyaretçiler (<10 sn)
- Alakasız sayfalar (kariyer, destek, iade talebi)

### Aynı teklifle değil, FARKLI tekliflerle yeniden hedefle

Alışılmış yeniden hedefleme, almayanlara aynı ürünü veya teklifi tekrar gösterir. Orijinal paketin aktardığı Sabri Suby ilkesi: **birinin almamasının bir numaralı nedeni, teklifin ona uygun olmamasıdır.** Aynı şeyi daha sert göstermek işe yaramaz. Bunun yerine kataloğundaki **farklı** ürün, hizmet veya tekliflerle yeniden hedefle:
- Protein tozuna tıkladı, almadı → kreatinle yeniden hedefle (bambaşka kategori)
- Bir lead mıknatısını indirdi, görüşme ayarlamadı → ilgili bir konuda başka bir lead mıknatısıyla
- Fiyat sayfasını gördü, kaydolmadı → ücretsiz bir analiz veya değerlendirmeyle

Orijinal pakete göre bunun etkisi çoğu zaman çarpıcıdır (aynı kitlede ROAS'ın katlandığı örnekler aktarılıyor); kendi hesabında test et.

### Dört bileşenli yeniden hedefleme çerçevesi

Yeniden hedefleme katmanını aynı anda çalışan şu 4 reklam türüyle kur:

1. **İtiraz karşılayan reklam:** almamanın en sık nedenlerine doğrudan cevap verir. Bunları bulmak için dönüşmeyen lead'leri ara (telefon veya WhatsApp) ve nedenini sor; kelimesi kelimesine itirazlar bu reklamın başlığı olur. Arama yapmadan önce İYS ve ticari ileti kurallarını kontrol et (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`).
2. **Kanıt karuseli:** ilk reklamının iddialarını destekleyen müşteri yorumları ve kanıtlardan oluşan çok görselli karusel.
3. **Diğer teklifler kampanyası:** diğer ürün veya hizmetlerin için en iyi performans gösteren reklamlar, tek bir kampanya bütçesinde, aynı kitleye.
4. **Önce değer veren analiz/değerlendirme reklamı:** görüşmeyi ücretsiz bir değerle sarar. Satın alsalar da almasalar da işe yarar bir şeyle ayrılırlar; etkileşim sürtünmesi düşer.

Bu dördü birlikte, huni üstü reklamdan dönüşmeyen aynı kitleyi yeniden hedefleyerek bütün huninin ROAS'ını yükseltir.

---

## Hariç tutma stratejisi

Her zaman hariç tut:
- Mevcut müşteriler (ek satış amacı yoksa)
- Yakın zamanda dönüşenler (7-14 gün)
- Hemen çıkan ziyaretçiler (<10 saniye)
- Çalışanlar (şirket veya e-posta listesiyle)
- Alakasız sayfa ziyaretçileri (kariyer, destek, iade talebi sayfaları)
- Rakipler (tanımlanabiliyorsa)
- E-ticarette son siparişini iade edenler veya iade sürecindekiler (yeniden pazarlama mesajı yanlış zamana denk gelir)
