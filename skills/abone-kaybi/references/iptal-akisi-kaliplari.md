# İptal Akışı Kalıpları

İş tipine, fatura dönemine, satış kanalına ve segmente göre ayrıntılı iptal akışı kalıpları. Bütün kalıplar aynı sınırın içinde çalışır: İptal, üye olunan yoldan daha zor olamaz ve teklif iptali engelleyemez (`pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`; hukuki tavsiye değildir).

Ekran metinleri "sen" hitabıyla yazıldı. Marka "siz" diyorsa bütün akışı siz'e çevir.

---

## İş tipine göre iptal akışı

### Bireysel müşteri / kendi kendine hizmet (B2C, self-serve SaaS)

Hacim yüksek, temas düşük. Akış insan müdahalesi olmadan çalışmalı.

**Akış:**
```
İptal düğmesi → Çıkış anketi (tek soru) → Nedene göre teklif → Onay → İptal sonrası
```

**Özellikler:**
- Tamamen otomatik
- Kısa: en fazla 2-3 ekran
- Bir teklif + bir yedek; seçenek menüsü değil
- Mobile göre tasarlanmış (iptallerin önemli kısmı telefondan)
- Her adımda açık bir "İptale devam et"

**Orijinal pakete göre tipik kurtarma oranı:** %20-30

**Örnek akış (aylık abonelikli bir verimlilik uygulaması):**
1. "Ana neden ne?" → 6 seçenek
2. "Çok pahalı" seçildi → "3 ay boyunca %25 indirim (3 ayda toplam X TL tasarruf)"
3. Reddetti → "Ya da Başlangıç paketine geç (aylık fiyatın yaklaşık yarısı)"
4. Reddetti → İptal onayı: ne zaman biteceği, erişim ve iade durumu açıkça yazılı

### Ekip planları (B2B)

Hacim düşük, kayıp büyük. Birebir temas maliyetine değer.

**Akış:**
```
İptal düğmesi → Çıkış anketi → Teklif veya müşteri başarısı ekibinden görüşme önerisi → Onay → İptal sonrası
```

**Özellikler:**
- Belirli bir gelirin üstündeki hesapları müşteri başarısı ekibine bildir
- Ekibe etkisini göster ("8 ekip arkadaşın erişimini kaybedecek")
- Kurumsal hesaplarda yöneticiyle görüşme öner
- Karar süresi uzundur; "görüşme planla" bir kurtarma seçeneği olabilir
- İptal yetkisini hesap sahibine veya yöneticiye ver (her ekip üyesine değil)

**Orijinal pakete göre tipik kurtarma oranı:** %30-45 (birebir temas nedeniyle daha yüksek)

**Gelire göre yönlendirme:**

Orijinal pakette en büyük hesaplarda kendi kendine iptal kapatılıp görüşme şart koşuluyor. Türkiye'de bunu yapma: Tüketici için iptalin kayıttan zor olamayacağı kuralı açık. İşi için abonelik alan şirket kural olarak tüketici sayılmaz ve ilişki sözleşmeye göre yürür; ama karma kullanımda (hem iş hem kişisel) ölçüt belirsiz, bunu hukukçuna sor (`pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` bölüm 15; hukuki tavsiye değildir). Güvenli yol, iptali her kademede açık tutup görüşmeyi yanında önermektir.

| Hesabın aylık geliri (ortalama hesaba göre) | İptal akışı |
|-------------|-------------|
| Ortalamanın altı | Teklifli otomatik akış |
| Ortalamanın 1-5 katı | Otomatik akış + müşteri başarısı ekibine takip bildirimi |
| Ortalamanın 5-20 katı | Otomatik akış + iptal tamamlanırken görüşme önerisi |
| Ortalamanın 20 katından fazla | İptal açık kalır; aynı gün yöneticiden kişisel arama veya e-posta |

### Ücretsiz plan (freemium) olan ürünler

Ücretliden ücretsiz plana dönen kullanıcı aslında gitmiyor, paket düşürüyor. Psikoloji farklı.

**Akış:**
```
İptal düğmesi → "Ücretsiz plana geç?" önerisi → Çıkış anketi (hâlâ iptal ediyorsa) → Teklif → Onay
```

**Özellikler:**
- İlk seçenek olarak ücretsiz planı göster (bu bir teklif değil, doğal yol)
- Ücretsizde neyi koruyup neyi kaybedeceğini göster
- Buradaki "kurtarma", kullanıcıyı tamamen kaybetmek yerine ücretsizde tutmaktır
- Ücretsiz plana düşenleri ileride yeniden yükseltme kampanyaları için izle (`pazarlama:odeme-duvari`)

### E-ticaret abonelik kutuları ve düzenli teslimat

Kahve, mama, bebek bezi, kozmetik gibi düzenli teslimatlarda iptalin en sık nedeni "ürün birikti" veya "bu ay ihtiyacım yok" cevabıdır.

- İlk seçenek olarak teslimat aralığını uzatma (ör. ayda birden iki ayda bire) ve bir teslimatı atlama
- Ürün veya gramaj değiştirme
- Kargo sorunu yaşayan müşteriye farklı kargo firması veya teslimat noktası seçeneği
- Bu seçenekleri iptal düğmesinin yanında sun; iptal düğmesini bunların arkasına saklama

---

## Satış kanalına göre: uygulama içi abonelik

App Store ve Google Play aboneliğinde iptali mağaza yönetir. Senin akışın kullanıcı mağazanın ekranına gitmeden önce devreye girebilir, onun yerine geçemez.

**Apple** (kaynak: https://developer.apple.com/app-store/subscriptions/, İngilizce):
- Apple, kullanıcının iptal edebileceği sistem abonelik yönetim ekranına erişimi her zaman kolay tutmanı istiyor.
- İptal edene geri kazanım teklifi veya ayrılma nedenlerini soran bir anket sunabileceğini söylüyor.
- Otomatik yenilemeyi kapatmış ama süresi henüz bitmemiş aboneye uygulama içinde elde tutma teklifi gösterilebilir. Apple ayrıca eski aboneler için geri kazanım (win-back) teklifleri sunuyor; bunları uygun kullanıcılara App Store'da veya uygulamada Apple gösteriyor.

**Google Play** (kaynak: https://developer.android.com/google/play/billing/lifecycle/subscriptions, İngilizce):
- Abonelik dondurma (pause) varsayılan olarak açık; Play Console'dan kapatılabilir.
- Dondurma mevcut fatura döneminin sonunda başlar. Bu sürede kullanıcı aboneliğe erişemez ve yenileme ücreti ödemez. Seçilebilen süreler planın fatura dönemine göre değişir (aylık planlarda 1-3 ay).

**İkisi için de:**
- Uygulamadaki "Aboneliği yönet / iptal et" bağlantısı mağazanın yönetim ekranına gitsin.
- Uygulama metninde mağazanın sunmadığı bir iade sözü verme; iade talepleri mağazanın akışıyla işler (`pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`; hukuki tavsiye değildir).
- Mağazanın sunucu bildirimleriyle otomatik yenilemenin kapatıldığını yakala; elde tutma teklifini o anda, uygulama içinde göster.

---

## Fatura dönemine göre

### Aylık aboneler

- Fiyata daha duyarlı, bağlılık daha kısa
- İndirim teklifleri iyi çalışır (2-3 ay için %20-30)
- Dondurma etkilidir (1-2 ay)
- Alternatif olarak indirimli yıllık plan öner

**Teklif sırası:**
1. İndirim (neden = fiyat)
2. Dondurma (neden = kullanmıyorum / geçici)
3. Yıllık plana geçiş (kullanıyor ama fiyata duyarlı)

### Yıllık aboneler

- Bağlılık yüksek; iptal nedenleri genellikle daha güçlü
- Birebir iletişim daha anlamlı (yaşam boyu değer daha yüksek)

**Teklif sırası:**
1. Kalan dönemi dondurma (neden geçiciyse)
2. Plan ayarı + sonraki yenilemede kredi
3. Müşteri başarısı ekibinden birebir görüşme
4. Daha düşük pakete geçiş

**İade:** Orijinal paket, kalan süreye göre kısmi iadeyi bir cömertlik tercihi olarak anlatıyor. Türkiye'de tüketici aboneliğinde iptal sonrası ödenen tutarın kalan kısmının iadesi ve iptalin ne zaman uygulanacağı mevzuatta düzenlenmiş; iadeyi bir teklif veya ayrıcalık gibi sunma, iade sürecini hukukçunla birlikte kur (`pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`, `references/reklam-ve-etkileyici.md`; hukuki tavsiye değildir). İade deneyimi kötü olan müşteri, Şikayetvar'da ve mağaza yorumlarında en yüksek sesli eleştirmenin olur.

**Yenileme:** Yıllık planın tüketicinin onayı olmadan kendiliğinden bir yıl daha uzaması mevzuatta sınırlanmıştır. Yenilemeden önce açık onay almak hem güvenli yol hem de güçlü bir elde tutma anıdır: yıl boyunca alınan değeri özetleyen bir yenileme iletisi gönder (`references/tuketici-ve-abonelik.md`).

---

## Teklif kalıpları

### İndirim merdiveni

En büyük indirimle başlama. Kademeli ilerle:

```
İptal tıklaması → %15 indirim → Hâlâ iptal → %25 indirim → Hâlâ iptal → Bırak gitsin
```

**Kurallar:**
- Bir iptal oturumunda en fazla 2 indirim teklifi
- %30'u geçme (daha yükseği "iptal et, indirim al" davranışını öğretir)
- İndirimi süreli tut (2-3 ay, sonra normal fiyat); bitince hangi fiyata döneceğini baştan yaz
- İndirim kabul edip normal fiyata dönünce yine iptal edene aynı teklifi tekrar sunma
- Merdivenin her basamağında "İptale devam et" görünür kalsın; merdiven iptali uzatan bir engele dönüşmesin

### Dondurma

Dondurma çoğu zaman indirimden iyidir, çünkü ürünün değerini düşürmez.

| Ayar | Öneri |
|---------|---------------|
| Süre seçenekleri | 1 ay, 2 ay, 3 ay |
| Varsayılan seçim | 1 ay (en kısa) |
| En uzun süre | 3 ay (daha uzunlardan geri dönüş az) |
| Dondurma sırasında | Veriyi koru, erişimi kapat |
| Yeniden başlama | 7 gün önceden bildirerek otomatik başlat |
| Tekrar dondurma | 12 ayda bir kez |

Dondurma sonunda tahsilat yeniden başlayacağı için başlangıç tarihi ve tutar dondurma ekranında ve bildirimde açıkça yazsın.

**Yeniden başlama iletileri:**
- -7. gün: "Dondurman 7 gün sonra bitiyor. Bu arada neler yaptığımıza bir bak."
- -1. gün: "Yarın aboneliğin yeniden başlıyor, X TL tahsil edilecek. Seni bekleyenler şunlar."
- 0. gün: "Tekrar hoş geldin! Yeniliklere kısa bir tur."

Bu iletiler aboneliğin durumunu bildirdiği sürece bilgilendirme iletisidir. İçine kampanya veya başka ürün tanıtımı koyarsan ticari iletiye dönüşür (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`; hukuki tavsiye değildir).

### Paket düşürme

Birden fazla planı olan üründe paket düşürme en güçlü kurtarmadır:

```
┌─────────────────────────────────────────┐
│  Gitmeden önce paketini ihtiyacına      │
│  göre ayarlamaya ne dersin?             │
│                                         │
│  Şu an: Pro (aylık X TL)                │
│                                         │
│  ┌─────────────────────────────────┐    │
│  │ Başlangıç'a geç (aylık Y TL)    │    │
│  │                                 │    │
│  │ ✓ Kalır: Projeler, entegrasyon  │    │
│  │ ✗ Gider: Gelişmiş raporlar,     │    │
│  │          ekip özellikleri       │    │
│  │                                 │    │
│  │ [Başlangıç'a geç]               │    │
│  └─────────────────────────────────┘    │
│                                         │
│  [Hayır, iptale devam et]               │
└─────────────────────────────────────────┘
```

**İyi uygulamalar:**
- Neyin kalacağını ve neyin gideceğini tam olarak göster
- Hızlı taramak için onay ve çarpı işaretleri kullan
- Düşük pakette de veriyi koru
- Paket düşürene en az 30 gün yükseltme ekranı gösterme

### Rakibe geçen müşteri

İptal nedeni "başka bir araca geçiyorum" ise:

1. **Hangi rakip olduğunu sor** (isteğe bağlı, zorlama)
2. **Karşılaştırma göster** (varsa; bkz. `pazarlama:karsilastirma-sayfalari`)
3. **Geçiş teklifi ver** ("3 ay boyunca onların fiyatından alırsın")
4. **Geri bildirim görüşmesi iste** ("Neyi eksik yaptığımızı anlamak için 15 dakika")

Bu veri ürün ve pazarlama ekipleri için altın değerindedir. Rakip hakkında doğrulanamayan karşılaştırma yapma; karşılaştırmalı reklam kuralları için `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (hukuki tavsiye değildir).

---

## İptal sonrası deneyim

İptalden sonra olanlar şunları etkiler:
- Geri kazanım ihtimali
- Ağızdan ağıza yayılma
- Yorumların tonu (Şikayetvar, mağaza yorumları, Google Yorumları)

### Onay sayfası

```
Aboneliğin iptal edildi.

Bundan sonra:
• Erişimin [tarih] tarihinde sona eriyor
• İade durumu: [iade tutarı ve ne zaman yapılacağı / iade yoksa nedeni]
• Verilerin [süre] boyunca saklanacak; istersen şimdi dışa aktarabilir
  veya silinmesini isteyebilirsin
• Aboneliğini istediğin zaman hesap ayarlarından yeniden başlatabilirsin

[Aboneliğimi yeniden başlat]

Geri bildirimin için teşekkürler. Seni yeniden görmek isteriz.
```

İptal onayını ekranda bırakma, e-postayla da gönder. Feshin tüketiciye yazılı veya kalıcı bir yolla bildirilmesi mevzuatta satıcının yükümlülüğü olarak geçer (`pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`; hukuki tavsiye değildir).

### İptal sonrası iletişim

| Zaman | Eylem | İleti türü |
|--------|--------|--------|
| Hemen | Erişimin bitiş tarihini içeren onay e-postası | Bilgilendirme |
| 1. gün | (Hiçbir şey; ısrarcı görünme) | — |
| 7. gün | Genel deneyim hakkında kısa memnuniyet anketi | Tanıtım içermesin; abonelik bittiği için güvenli yol yalnız onayı olanlara göndermek (sınır durum: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md` ("Mesaj türü sınır durumları")) |
| 30. gün | Son yenilikleri anlatan "neler değişti" iletisi | Ticari ileti |
| 60. gün | İptal nedeni çözüldüyse o nedene özel ileti | Ticari ileti |
| 90. gün | Özel teklifle son geri kazanım denemesi | Ticari ileti |

Aboneliği biten kişiye gönderilen yenilik ve geri kazanım iletileri ticari iletidir: yalnız o kanalda İYS'de onayı olan kişiye gönder, her iletide ret yolu olsun (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`; hukuki tavsiye değildir). Ayrıntılı geri kazanım e-posta dizileri için `pazarlama:eposta-akislari`.

---

## Segmentasyon kuralları

En etkili iptal akışları farklı müşterilere farklı teklif gösterir.

### Segment boyutları

| Boyut | Neden önemli |
|-----------|---------------|
| Plan / aylık gelir | Yüksek değerli müşteriye birebir iletişim |
| Abonelik süresi | Uzun süreli müşteriye daha cömert teklif |
| Kullanım düzeyi | Yoğun kullanıcıyla uykudaki kullanıcıya farklı mesaj |
| Fatura dönemi | Aylık ve yıllık farklı yaklaşım ister |
| Önceki kurtarmalar | Tekrar iptal edene aynı indirimi yeniden sunma |
| Ödeme kanalı | Web (iyzico/PayTR) ve mağaza abonelerinde akış farklı |
| İptal nedeni | Hangi teklifin gösterileceğini belirler (temel eşleme) |

### Segmente özel akışlar

**Yeni müşteri (30 günden kısa):**
- Henüz aktive olmamış. Kurtarma indirim değil, ilk kullanım desteğidir.
- Teklif: Ücretsiz kurulum görüşmesi, kurulum yardımı, uzatılmış deneme
- Sor: "Neyi başarmayı umuyordun?" (eksik olanı öğren)
- Aktivasyon için `pazarlama:ilk-kullanim`

**Fiyat yüzünden ayrılan aktif müşteri:**
- Ürünü seviyor ama maliyeti gerekçelendiremiyor.
- Teklif: İndirim, yıllık plana geçiş, paket düşürme
- Kurtarma ihtimali yüksek

**Uykudaki müşteri (30 günden uzun süredir giriş yok):**
- Seni unutmuş. İndirim onu geri getirmez.
- Teklif: Dondurma, "ne değişti?" konuşması
- Kurtarma ihtimali düşük; asıl amaç nedeni öğrenmek

**Rakibe geçen yoğun kullanıcı:**
- Bilinçli olarak başka bir şey seçiyor.
- Teklif: Rakiple fiyat eşleme, geri bildirim görüşmesi, yol haritası
- Kurtarma ihtimali orta; nedene bağlı

---

## Uygulama kontrol listesi

### 1. aşama: Temel (1. hafta)
- [ ] İptal akışı ekle (anket + 1 teklif + onay)
- [ ] İptal adımlarını kayıt adımlarıyla kıyasla; iptal daha zor olmasın
- [ ] Çıkış anketini 5-7 neden kategorisiyle kur
- [ ] Her nedene bir teklif eşle (basit 1:1 eşleme)
- [ ] İptal nedenlerini ve kurtarma oranını analitikte izle
- [ ] İptal onay e-postasını kur
- [ ] Kart son kullanma uyarılarını aç

### 2. aşama: İyileştirme (2-4. hafta)
- [ ] Yedek teklifler ekle (her neden için birincil + ikincil)
- [ ] Dondurma seçeneği ekle
- [ ] Ödeme hatırlatma dizisini kur (10 gün içinde 4 ileti)
- [ ] Yeniden deneme mantığını kur (altyapının özelliği veya kendi takvimin; bkz. `basarisiz-odeme-kurtarma.md`)
- [ ] Yüksek gelirli hesaplar için müşteri başarısı bildirimi ekle

### 3. aşama: İleri (2. ay ve sonrası)
- [ ] Kullanım sinyallerinden sağlık puanı kur (bkz. `saglik-puani.md`)
- [ ] Önleyici müdahale tetikleyicilerini kur
- [ ] İndirim oranlarını ve teklif türlerini A/B testiyle dene
- [ ] Akışları plan, süre ve kullanıma göre segmentle
- [ ] İptal sonrası geri kazanım dizisini kur (yalnız İYS onayı olanlara)
- [ ] Kohort analizi: kanala, plana, süreye göre churn

---

## Türkiye'de uyulması gerekenler (kısa özet)

Ayrıntı, kaynak ve doğrulama tarihi `pazarlama:pazarlama-mevzuati` referanslarındadır. Bu bilgiler hukuki tavsiye değildir.

**Abonelik iptali** (`references/tuketici-ve-abonelik.md`):
- Tüketici aboneliğini e-posta veya uygulama içi kayıt gibi kalıcı bir yolla feshedebilir.
- Fesih için sözleşmenin kurulduğu yoldan daha ağır veya feshi zorlaştıran bir yöntem belirlenemez. İnternetten üye olunan aboneliği yalnız telefonla iptal ettirmek bu kurala aykırıdır.
- Fesih taleplerini alan sistem kesintisiz açık tutulur; teklif ekranı veya akış hata verse bile iptal gerçekleşmeli.
- Feshin gerçekleştiği tüketiciye yazılı veya kalıcı bir yolla bildirilir; iptal sonrası iade ve sürelerle ilgili kurallar referans dosyasındadır.
- Teklifler serbesttir ama "İptale devam et" her adımda açık ve görünür olmalı.

**Kişisel veriler** (`references/kvkk.md`):
- Kişinin verisinin silinmesini veya yok edilmesini isteme hakkı vardır; başvuruyu cevaplamak için bir süreç kur.
- İptalden sonra verinin ne kadar saklanacağını onay sayfasında ve aydınlatma metninde açıkça yaz.
- Hesap silinmeden önce veri dışa aktarma imkânı sun.

**İptal sonrası iletişim** (`references/iys-ticari-ileti.md`):
- Yenilik ve geri kazanım iletileri ticari iletidir; önceden onay ve İYS kontrolü ister.
- İptal onayı ve iade bilgisi gibi bilgilendirme iletilerinde tanıtım yapılmaz.

**Genel iyi uygulamalar:**
- İptali tamamlamanın açık bir yolu her zaman olsun
- İptal düğmesini asla gizleme (karanlık kalıp)
- Kurtarma akışı hata verse bile iptali işle
- İptali e-postayla onayla
