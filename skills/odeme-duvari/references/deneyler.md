# Ödeme Duvarı Deney Fikirleri

Ödeme duvarını iyileştirmek için A/B testi ve deney fikirlerinin kapsamlı listesi. Kazananı yalnız dönüşüme göre seçme; ziyaretçi başına gelire, iadeye ve yükseltme sonrası churn'e de bak. Test tasarımı için `pazarlama:ab-testi`.

## İçindekiler
- Tetikleme ve zamanlama deneyleri (ne zaman gösterilir, tetikleme türü)
- Tasarım deneyleri (yerleşim ve biçim, değerin sunumu, görsel öğeler)
- Fiyat sunumu deneyleri (fiyat gösterimi, plan seçenekleri, indirim ve teklifler)
- Metin ve mesaj deneyleri (başlıklar, eylem çağrıları, itirazlara cevap)
- Deneme ve dönüşüm deneyleri (deneme yapısı, deneme bitişi, yükseltme yolu)
- Kişiselleştirme deneyleri (kullanıma göre, segmente göre)
- Sıklık ve kullanıcı deneyimi deneyleri (sıklık sınırı, kapatma davranışı)

## Tetikleme ve zamanlama deneyleri

### Ne zaman gösterilir
- Tetikleme zamanı: aha anından sonra mı, özelliği denediği anda mı
- Erken deneme hatırlatması (bitime 7 gün kala) ile geç hatırlatma (1 gün kala)
- X işlem tamamlandıktan sonra mı, X gün geçtikten sonra mı
- Farklı etkileşim eşiklerinde yumuşak hatırlatmalar
- Yalnız zamana bağlı tetikleme ile kullanım örüntüsüne bağlı tetikleme

### Tetikleme türü
- Sert kapı (ilerleyemez) ile yumuşak kapı (önizleme + teklif)
- Ana tetikleyici olarak özellik kilidi mi, kullanım limiti mi
- Bağlam içi pencere ile ayrı bir yükseltme sayfası
- Bant (banner) hatırlatması ile açılır pencere (modal)
- Ücretsiz plan sayfalarında çıkış niyeti (exit-intent) teklifi

---

## Tasarım deneyleri

### Yerleşim ve biçim
- Tam ekran ödeme duvarı ile üstte açılan pencere
- Sade, eylem çağrısına odaklı ekran ile özellik dolu ekran
- Tek plan gösterimi ile plan karşılaştırması
- Görsel/önizleme içeren ile yalnız metin
- Masaüstünde dikey ile yatay yerleşim

### Değerin sunumu
- Özellik listesi ile fayda cümleleri
- Kaybedeceklerini göstermek (kayıptan kaçınma) ile kazanacaklarını göstermek
- Kullanıma göre kişiselleştirilmiş değer özeti
- Önce/sonra gösterimi
- Yatırım getirisi hesaplayıcısı veya değerin rakamla ifadesi ("ayda yaklaşık 6 saat kazanırsın")

### Görsel öğeler
- Ürün ekran görüntüsü veya önizleme eklemek
- Kısa tanıtım videosu veya GIF
- İllüstrasyon ile ürün görseli
- Hareketli ile durağan ekran
- İlerleme gösterimi (kullanıcının şimdiye kadar yaptıkları)

---

## Fiyat sunumu deneyleri

### Fiyat gösterimi
- Aylık, yıllık veya ikisi birden (geçiş düğmesiyle)
- Yıllık plandaki tasarrufu TL tutarı olarak mı, yüzde olarak mı göstermek
- Günlük fiyat çerçevesi ("günde bir çay parası"). Faturalanacak gerçek tutar ve dönem yine en belirgin fiyat bilgisi olarak kalmalı
- Deneme sonrası fiyatı göstermek ile "Ücretsiz başla"yı öne çıkarmak. Teklif ödeme bilgisi istiyor ve sonunda ücretli plana dönüyorsa bu koşul ana mesajda yazılmalı ve teklife "ücretsiz deneme" denmemeli: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`, `references/tuketici-ve-abonelik.md` bölüm 12 (hukuki tavsiye değildir)
- Fiyatı belirgin göstermek ile tıklanana kadar geri planda tutmak
- Yıllık planda taksit seçeneğini göstermek (toplam tutarla birlikte) ile göstermemek (web'den ödemede)

### Plan seçenekleri
- Tek önerilen plan ile birden çok paket
- Hedef plana "En çok tercih edilen" rozeti (gerçek veriye dayanıyorsa)
- Görünen plan sayısı (2 ile 3)
- Kurumsal/özel teklif paketini göstermek ile gizlemek
- Aboneliğin yanında tek seferlik satın alma (ömür boyu erişim) seçeneği. "Ömür boyu" ifadesi kimin ömrü ve kapsamı yazılmadıkça yanıltıcı sayılabilir; "ürün yayında kaldığı sürece" gibi sınırı teklifin kendisinde yaz (`references/tuketici-ve-abonelik.md` bölüm 16)

### İndirim ve teklifler

İndirimi yeni alıcılara kalıcı bir fiyat kesintisi olarak değil, bağlılığı veya gerçek bir anı ödüllendirdiği yerde test et (edinme indirimlerinin neden geri teptiği için `pazarlama:teklif-tasarimi`). Her geri sayım gerçek bir bitiş tarihini yansıtmalı. İndirim oranı veya üstü çizili fiyat gösteriyorsan indirimli satış kurallarına uy: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` (hukuki tavsiye değildir).

- Yıllık plan fiyatının sunumu (taahhüt indirimi; aylık karşılığı ile faturalanan tutar)
- Gerçek bir döneme bağlı süreli teklif (Efsane Cuma / Black Friday, Yılbaşı, Ramazan, okul açılışı veya deneme bitişi) ile teklifsiz
- Ücretsiz kullanım süresine göre sadakat indirimi
- Bir üst pakete geçen mevcut ücretli kullanıcılara yükseltme indirimi
- Arkadaşını getirene indirim (tavsiye programı için `pazarlama:tavsiye-programi`)
- Riski üstlenme (memnuniyet garantisi, uzatılmış deneme) ile indirim. Tüketicinin kanundan gelen cayma ve iptal haklarını kendi "garantin" gibi sunma: `references/reklam-ve-etkileyici.md`

---

## Metin ve mesaj deneyleri

### Başlıklar
- Faydaya odaklı ("Sınırsız proje oluştur") ile özelliğe odaklı ("Pro özelliklerine eriş")
- Soru biçimi ("Daha fazlasına hazır mısın?") ile düz cümle
- Aciliyete dayalı ("Çalışmalarını kaybetme") ile değere dayalı
- Kullanıcının adı veya kullanım verisiyle kişiselleştirilmiş başlık
- Sosyal kanıtlı başlık ("10.000'den fazla Pro kullanıcısına katıl"; yalnız gerçek rakamla)

### Eylem çağrıları (CTA)
- "Ücretsiz denemeyi başlat" ile "Şimdi yükselt" ile "Pro ile devam et" ("deneme" dili yalnız kart istemeyen ve süre sonunda kendiliğinden biten denemede; kart alıp ücretli plana geçiren kurgu için aşağıdaki nota bak)
- Birinci tekil şahıs ("Denememi başlat") ile ikinci şahıs ("Denemeni başlat" / "Denemenizi başlatın")
- Değere özgü ("Sınırsızı aç") ile genel ("Yükselt")
- Aciliyet eklemek ("Bugün yükselt") ile baskısız
- Fiyatı düğmenin içine yazmak ile ayrı göstermek

### İtirazlara cevap
- Para iade garantisi mesajı eklemek (yasal cayma hakkından ayrı, gerçekten sunduğun bir taahhütse)
- "İstediğin zaman iptal et" ifadesini öne çıkarmak (iptal gerçekten kolaysa)
- Ödeme ekranına kısa SSS: "Fatura kesiyor musunuz?", "İptal edince verilerim ne olur?", "Fiyat ne zaman güncelleniyor?"
- Kilitlenen özelliğe özgü itirazlara cevap
- Ekrana canlı destek veya WhatsApp destek hattı eklemek

---

## Deneme ve dönüşüm deneyleri

### Deneme yapısı
- 7 ile 14 ile 30 günlük deneme
- Deneme için kart istemek ile istememek
- Tam erişimli deneme ile sınırlı özellikli deneme
- Etkin kullanıcılara deneme uzatma teklifi
- Süresi dolmuş veya ayrılmış kullanıcılara ikinci deneme

Kart bilgisi alıp süre sonunda kendiliğinden ücretli aboneliğe geçiren kurgulara "ücretsiz deneme" demek Reklam Kurulu kararlarında yanıltıcı bulundu; "İlk ay ücretsiz, sonra aylık X TL" gibi aboneliğin başladığını açıkça söyleyen dil ve önceden seçili olmayan plan seçimi kullanılır. Cayma hakkının bu kurguya uygulanışı (onayın biçimi, cayma süresinin başladığı an) hâlâ teyit bekliyor: `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` bölüm 5 ve 12, `references/teyit-gerekenler.md` (hukuki tavsiye değildir).

### Deneme bitişi
- Geri sayımın görünürlüğü (her zaman ile yalnız sona yakın)
- Hatırlatma e-postası, SMS veya bildirim: sıklık ve zamanlama. Hatırlatma yalnız abonelik durumunu bildirirse bilgilendirme iletisidir; içine kupon veya kampanya koyarsan ticari ileti olur ve onay ister: `references/iys-ticari-ileti.md`
- Süre dolunca ek süre (grace period) tanımak ile hemen ücretsiz plana düşürmek
- İndirimli "son şans" teklifi (gerçek bir bitiş tarihiyle)
- Duraklatma seçeneği ile hemen iptal

### Yükseltme yolu
- Ödeme ekranından tek dokunuşla yükseltme ile ayrı ödeme sayfası
- Geri dönen kullanıcılar için kayıtlı ödeme bilgisi (web'de altyapının kart saklama özelliğiyle)
- Birden çok ödeme yöntemi (kart, taksit, havale/EFT, uygulama içi satın alma)
- Aylık ve yıllık yanında üç aylık plan
- Tek kullanıcıdan ekibe geçiş için ekip davet akışı

---

## Kişiselleştirme deneyleri

Davranışa göre kişiselleştirilmiş **fiyat** gösteriyorsan (yalnız metin değil), bunun kişiselleştirilmiş fiyat olduğunu güncel fiyatla birlikte belirtmen gerekir. Test grubuna atama çerez, cihaz, konum veya üyelik geçmişi gibi kişisel verilere dayanıyorsa bu kural fiyat testlerine de uygulanır; hiç kişisel veri kullanmayan tamamen rastgele atamanın durumu hâlâ teyit bekliyor: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` bölüm 5, `references/indirim-ve-fiyat.md` bölüm 8 (hukuki tavsiye değildir).

### Kullanıma göre
- Ödeme ekranı metnini kullanılan özelliklere göre kişiselleştirmek
- En çok kullanılan ücretli özellikleri öne çıkarmak
- Kullanım istatistiği göstermek ("50 proje oluşturdun")
- Davranışa göre plan önermek
- Kullanıcı segmentine göre değişen özellik vurgusu

### Segmente göre
- Yoğun kullanıcılar ile ara sıra kullananlar için farklı ekran
- Kurumsal (B2B) ile bireysel (B2C) mesaj farkı
- Sektöre özel değer önerileri (ör. e-ticaret satıcısı, muhasebe bürosu, ajans)
- Role göre özellik vurgusu
- Trafik kaynağına göre mesaj (reklam, pazaryeri, içerik üreticisi bağlantısı)

---

## Sıklık ve kullanıcı deneyimi deneyleri

### Sıklık sınırı
- Oturum başına gösterim sayısı
- Kapatıldıktan sonra bekleme süresi (saat ile gün)
- Zamanla artan aciliyet ile sabit mesaj
- Her özellik için ayrı ekran ile birleştirilmiş tek ekran
- Büyük bir etkileşimden sonra yeniden gösterme kuralları

### Kapatma davranışı
- "Belki sonra" ile "Hayır, teşekkürler" ile "Yarın hatırlat"
- Neden almadığını sormak
- Alternatif sunmak (daha düşük paket, yıllık indirim)
- Kapatırken kısa anket
- Samimi ile nötr ret metni (suçluluk duygusuna oynayan metin kullanma)
