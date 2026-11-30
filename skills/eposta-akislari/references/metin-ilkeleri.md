# E-posta Metni İlkeleri

## İçindekiler
- Yapı
- Biçim
- Ton ve hitap
- Uzunluk
- CTA: düğme mi bağlantı mı
- Kişiselleştirme (birleştirme alanları, dinamik içerik, tetiklenen e-postalar)
- Türkçeye özgü teknik noktalar
- Segmentasyon (davranışa, aşamaya, profile göre)
- Test ve iyileştirme (neyi test etmeli, nasıl, ölçülecekler)

## Yapı

1. **Kanca**: İlk satır dikkati çeker
2. **Bağlam**: Bu neden onu ilgilendiriyor
3. **Değer**: Faydalı içerik
4. **CTA**: Şimdi ne yapmalı
5. **Kapanış**: İnsani, sıcak bir bitiş

## Biçim

- Kısa paragraflar (1-3 cümle)
- Bölümler arasında boşluk
- Kolay taranması için madde işaretleri
- Kalın yazı az ve yerinde
- Önce mobil (çoğu e-posta telefonda okunur)

## Ton ve hitap

- Sohbet eder gibi, resmî yazışma gibi değil
- Birinci kişi ("biz" veya kişisel gönderende "ben") ve okura doğrudan hitap
- Etken çatı
- Markanın sesine uy ama samimiyete yaslan
- Sesli oku: insan gibi mi duruyor?

**Hitap kararı.** Bağlam dosyasındaki **Marka sesi** → **Hitap** alanı ne diyorsa bütün akış öyle yazılır. Kanala göre bilinçli bir fark varsa (ürün e-postalarında "sen", kurumsal tekliflerde "siz") o da bağlam dosyasında yazılıdır. Hitap belirlenmemişse ilk e-postayı iki sürümle göster ve kullanıcıya seçtir. Hitap seçimi ve ses profili: `pazarlama:urun-pazarlama` → `references/marka-sesi.md`.

**Hitap tutarlılığı kontrolü:**
- Konu satırı, önizleme, gövde, düğme ve alt bilgi aynı hitapta mı?
- Düğmede emir kipi hitapla uyumlu mu? ("Başla" / "Başlayın")
- Otomatik gelen sistem metinleri (abonelikten çıkma sayfası, tercih merkezi, e-posta aracının hazır alt bilgisi) aynı hitapta mı? Çoğu araç bunları "siz" ile hazır getirir.

**Gönderen adı.** "Marka" veya "Kişi, Marka" biçimi ("Destek Ekibi, Marka" gibi). Yanıtlanamayan `noreply` adresi yerine yanıt verilebilen bir adres kullan; okurun e-postaya yazdığı cevaplar en değerli geri bildirim kaynaklarından biridir.

## Uzunluk

- Kısa genellikle daha iyidir
- Bilgilendirme e-postası: 50-125 kelime
- Eğitici e-posta: 150-300 kelime
- Hikâye anlatan e-posta: 300-500 kelime
- Uzunsa iyi olmak zorunda

Türkçe eklemeli bir dil olduğu için aynı içerik İngilizceden daha az kelimeyle yazılır; aralıkları üst sınır gibi oku.

## CTA: düğme mi bağlantı mı

- Düğme: Ana eylem, yüksek görünürlük
- Bağlantı: İkincil eylemler, metin içinde
- E-posta başına tek ve net ana CTA
- Düğme metni: eylem + sonuç ("Siparişini takip et", "Raporunu gör")
- "Tıklayınız", "Buraya tıklayın", "Detaylı bilgi" gibi ne olacağını söylemeyen metinlerden kaçın

---

## Kişiselleştirme

### Birleştirme alanları (merge fields)
- Ad (boşsa yedek; aşağıya bak)
- Şirket adı (B2B)
- İlgili veri (kullanım, paket, son sipariş vb.)

### Dinamik içerik
- Segmente göre
- Davranışa göre
- Aşamaya göre

### Tetiklenen e-postalar
- Bir eyleme bağlı gönderimler
- Zamana bağlı gönderimlerden daha ilgilidir
- Örnekler: Özellik kullanıldı, kilometre taşına ulaşıldı, hareketsizlik

---

## Türkçeye özgü teknik noktalar

**Ad boşsa.** İngilizcedeki "Hi there" karşılığı olarak "Merhaba," yeterli. "Merhaba {ad}," alanı boş kalırsa "Merhaba ," görünür; e-posta aracında yedek değeri tanımla ya da adsız selam kullan. "Değerli Müşterimiz" yedeği sesi resmîleştirir.

**Hanım / Bey.** "Siz" hitabında "{ad} Hanım", "{ad} Bey" yaygındır, ama cinsiyeti addan tahmin etme. Veri yoksa "Merhaba {ad}" yeterince saygılıdır.

**Değişkene ek getirme.** `{ad}'ın siparişi`, `{şehir}'de` gibi kalıplar ünlü uyumunu bozar. Cümleyi değişken eksiz kalacak biçimde kur: "Siparişin hazır, {ad}" veya "Teslimat şehri: {şehir}". Ürün ve marka adları için de aynısı: "[Ürün]'ü neden yaptık" yerine "Bu ürünü neden yaptık".

**Büyük harf.** Konu satırını büyük harfle yazdırıyorsan Türkçe dil ayarıyla çevir; aksi hâlde "i" → "I" olur ("INDIRIM" değil "İNDİRİM"). Tamamen büyük harfli konu satırı zaten bağırır ve spam filtresine yakalanma riskini artırır.

**Karakter kodlaması.** Türkçe karakterlerin (ç, ğ, ı, İ, ö, ş, ü) konu satırında ve önizlemede bozulmadığını test gönderimiyle kontrol et. Özellikle eski e-posta araçları ve CSV ile içe aktarılan listelerde "Ä±" gibi bozulmalar görülür; dosyayı UTF-8 olarak kaydet.

**Tarih, saat, tutar.** "5 Aralık Cuma", "20.00", "1.249,90 TL" biçimlerini kullan. Tutarlar KDV dahil yazılır.

---

## Segmentasyon stratejileri

### Davranışa göre
- Tıklayanlar ve tıklamayanlar
- Aktifler ve hareketsizler
- Satın alanlar ve sepette bırakanlar
- Açanlar ve açmayanlar (açılma verisinin güvenilirliği sınırlıdır; aşağıya bak)

### Aşamaya göre
- Deneme ve ücretli
- Yeni ve eski müşteri
- Etkileşimde olan ve risk altındaki

### Profile göre
- Sektör / rol (B2B)
- Kullanım amacı / hedef
- Şirket büyüklüğü
- Satış kanalı (web, pazaryeri, uygulama)

### Onay durumuna göre
- Ticari ileti onayı olanlar: tüm akışlar
- Onayı olmayanlar: yalnız bilgilendirme akışları
- Tacir/esnaf: onay şartı yok, İYS'de ret kaydı kontrol edilir

Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`. Hukuki tavsiye değildir.

---

## Test ve iyileştirme

### Neyi test etmeli
- Konu satırları (en yüksek etki)
- Gönderim saatleri
- E-posta uzunluğu
- CTA'nın yeri ve metni
- Kişiselleştirme düzeyi
- Dizi zamanlaması
- Hitap (sen / siz), yalnız marka bu kararı henüz vermediyse

### Nasıl test etmeli
- Bir seferde tek değişkeni A/B testi yap
- Yeterli örneklem
- İstatistiksel anlamlılık
- Öğrenilenleri bağlam dosyasının **Öğrenilenler** bölümüne yaz

Test tasarımı için `pazarlama:ab-testi` (henüz yayımlanmadıysa orijinal paketteki `ab-testing`).

### Ölçülecekler
- Açılma oranı: Apple Mail Gizlilik Koruması (2021'den beri) açılmaları şişirir; bunu başka listelerle kıyaslama, kendi listende eğilim olarak izle
- Tıklama oranı (orijinal paketin kıyası: %2-5)
- Abonelikten çıkma oranı (orijinal paketin kıyası: %0,5'in altı)
- Spam şikâyet oranı: Gmail ve Yahoo toplu gönderici kuralları %0,3'ün altını şart koşar, Google %0,1'in altını önerir (bkz. SKILL.md → "Teslim edilebilirlik")
- Dönüşüm oranı (dizinin hedefine özel)
- E-posta başına gelir (varsa)
- Ret sayısı ve İYS'ye bildirilme süresi (mevzuattaki süreyi aşmıyor olmalı)

Kıyaslar orijinal paketin genel gözlemleridir; Türkiye için kendi başlangıç çizgini oluştur.
