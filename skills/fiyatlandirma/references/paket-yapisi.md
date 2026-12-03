# Paket Yapısı ve Paketleme

## İçindekiler
- Kaç paket?
- İyi-Daha İyi-En İyi çerçevesi
- Paketleri ayırma stratejileri
- Örnek paket yapısı
- Personaya göre paketleme (fiyat personalarını belirlemek, personaya göre paketleme)
- Freemium mu, ücretsiz deneme mi? (freemium ne zaman, deneme ne zaman, karma yaklaşımlar)
- Kurumsal fiyatlandırma (özel fiyat ne zaman eklenir, kurumsal paketin öğeleri, kurumsal fiyat stratejileri)

## Kaç paket?

**2 paket:** Sade, net bir seçim
- Uygun olduğu yer: Küçük işletme ile kurumsal ayrımının net olduğu durum
- Risk: Masada para bırakabilir

**3 paket:** Sektör standardı
- İyi paket = Giriş noktası
- Daha iyi paket = Önerilen (en iyiye göre çapalanır)
- En iyi paket = Yüksek değerli müşteriler

**4+ paket:** Daha ince ayrım
- Uygun olduğu yer: Müşteri büyüklüklerinin çok geniş bir aralığa yayıldığı durum
- Risk: Karar felci, karmaşıklık

---

## İyi-Daha İyi-En İyi çerçevesi

**Giriş paketi (İyi):**
- Amaç: Giriş engelini kaldırmak
- İçerik: Temel özellikler, sınırlı kullanım
- Fiyat: Düşük, erişilebilir
- Hedef: Küçük ekipler, almadan önce denemek isteyenler

**Önerilen paket (Daha İyi):**
- Amaç: Müşterilerin çoğunun yerleştiği yer
- İçerik: Tam özellik, makul limitler
- Fiyat: "Çapa" fiyatın
- Hedef: Büyüyen ekipler, ciddi kullanıcılar

**Premium paket (En İyi):**
- Amaç: Yüksek değerli müşterileri yakalamak
- İçerik: Her şey, gelişmiş özellikler, daha yüksek limitler
- Fiyat: Premium (çoğu zaman "Daha İyi"nin 2-3 katı)
- Hedef: Büyük ekipler, yoğun kullanıcılar, kurumlar

---

## Paketleri ayırma stratejileri

**Özellik kapısı:**
- Temel özellikler bütün paketlerde
- Gelişmiş özellikler üst paketlerde
- Özelliklerin değer farkı netse işe yarar

**Kullanım limitleri:**
- Aynı özellikler, farklı limitler
- Üst paketlerde daha çok kullanıcı, depolama, API çağrısı, sipariş
- Değer kullanımla büyüyorsa işe yarar

**Destek düzeyi:**
- E-posta desteği → öncelikli destek → size özel müşteri başarı temsilcisi
- Kurulumu karmaşık ürünlerde işe yarar
- Türkiye'de telefon ve WhatsApp desteği de bir basamak olarak kullanılır

**Erişim ve özelleştirme:**
- API erişimi, SSO, kendi markanla kullanım
- Kurumsal ayrım için işe yarar

---

## Örnek paket yapısı

Fiyatlar giriş paketinin katı olarak verildi. Enflasyonlu ortamda paketleri oranlarla tasarlamak, güncellemede oranları koruyup yalnız tabanı değiştirmeyi kolaylaştırır.

```
┌────────────────┬─────────────────┬─────────────────┬─────────────────┐
│                │ Başlangıç       │ Pro             │ İşletme         │
│ Fiyat (aylık)  │ 1x              │ ~2,7x           │ ~7x             │
├────────────────┼─────────────────┼─────────────────┼─────────────────┤
│ Kullanıcı      │ 5'e kadar       │ 20'ye kadar     │ Sınırsız        │
│ Proje          │ 10              │ Sınırsız        │ Sınırsız        │
│ Depolama       │ 5 GB            │ 50 GB           │ 500 GB          │
│ Entegrasyon    │ 3               │ 10              │ Sınırsız        │
│ Raporlar       │ Temel           │ Gelişmiş        │ Özel            │
│ Destek         │ E-posta         │ Öncelikli       │ Özel temsilci   │
│ API erişimi    │ ✗               │ ✓               │ ✓               │
│ SSO            │ ✗               │ ✗               │ ✓               │
│ Denetim kaydı  │ ✗               │ ✗               │ ✓               │
└────────────────┴─────────────────┴─────────────────┴─────────────────┘
```

Fiyat sayfasında her fiyatın yanına KDV dâhil mi hariç mi olduğunu yaz.

**E-ticaret yazılımı örneği:** Paketleri aylık sipariş sayısına, pazaryeri entegrasyonu sayısına ve e-Fatura/e-Arşiv entegrasyonuna göre ayırmak yaygındır.

**Mobil uygulama örneği:** Genellikle ücretsiz sürüm + tek bir premium abonelik; premium içinde aylık ve yıllık seçenek, bazen ömür boyu erişim. "Ömür boyu" sunuyorsan kimin ömrü olduğunu ve sınırını (ör. "uygulama yayında kaldığı sürece") teklifte açıkça yaz; sınırsız süre algısı yaratan ifade yanıltıcı sayılabilir: `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` bölüm 16. Paket sayısını artırmak yerine dönem seçeneklerini net göster. Uygulama içi yükseltme ekranı için `pazarlama:odeme-duvari`.

---

## Personaya göre paketleme

### Fiyat personalarını belirlemek

Farklı müşterilerin şunları farklıdır:
- Ödeme isteği
- Özellik ihtiyaçları
- Satın alma süreçleri
- Değer algısı

**Şunlara göre segmentle:**
- Şirket büyüklüğü (tek kişilik işletme → KOBİ → kurumsal)
- Kullanım durumu (pazarlama, satış, destek)
- Uzmanlık (yeni başlayan → yoğun kullanıcı)
- Sektör (bütçe alışkanlıkları farklı)

### Personaya göre paketleme

**Adım 1: Personaları tanımla**

| Persona | Büyüklük | İhtiyaç | Ödeme isteği | Fiyat (Serbest çalışanın katı) |
|---------|----------|---------|--------------|--------------------------------|
| Serbest çalışan | 1 kişi | Temel özellikler | Düşük | 1x |
| Küçük ekip | 2-10 | Ekip çalışması | Orta | ~2,5x |
| Büyüyen şirket | 10-50 | Ölçek, entegrasyonlar | Daha yüksek | ~8x |
| Kurumsal | 50+ | Güvenlik, destek | Yüksek | Özel teklif |

**Adım 2: Özellikleri personalara eşle**

| Özellik | Serbest çalışan | Küçük ekip | Büyüyen | Kurumsal |
|---------|-----------------|------------|---------|----------|
| Temel özellikler | ✓ | ✓ | ✓ | ✓ |
| Ekip çalışması | — | ✓ | ✓ | ✓ |
| Entegrasyonlar | — | Sınırlı | Tam | Tam |
| API erişimi | — | — | ✓ | ✓ |
| SSO/SAML | — | — | — | ✓ |
| Denetim kaydı | — | — | — | ✓ |
| Özel sözleşme | — | — | — | ✓ |

**Adım 3: Her personanın değerine göre fiyatla**
- Her segment için ödeme isteğini araştır
- Yaygınlaşmayı engellemeden değeri yakalayan fiyatlar koy
- Segmente özel açılış sayfaları (landing page) düşün

---

## Freemium mu, ücretsiz deneme mi?

### Freemium ne zaman

**Freemium şu durumlarda işe yarar:**
- Üründe yayılma (viral) veya ağ etkisi var
- Ücretsiz kullanıcılar değer sağlıyor (içerik, veri, tavsiye)
- Pazar büyük ve dönüşüm yüzdesi hacim getiriyor
- Ücretsiz kullanıcıya hizmetin ek maliyeti düşük
- Yükseltmeyi tetikleyecek net özellik veya kullanım limitleri var

**Freemium riskleri:**
- Ücretsiz kullanıcılar hiç dönüşmeyebilir
- Ürünün değer algısını düşürür
- Ödeme yapmayan kullanıcılar için destek maliyeti
- Fiyatı sonradan artırmak zorlaşır

### Ücretsiz deneme ne zaman

**Ücretsiz deneme şu durumlarda işe yarar:**
- Ürünün değerini göstermesi zaman alıyor
- Kurulum ve ilk kullanım emek istiyor
- Birden çok kişinin karar verdiği B2B satış
- Yüksek fiyat noktaları
- Ürün bir kez kurulunca bırakılmıyor

**Deneme için iyi uygulamalar:**
- Basit ürünlerde 7-14 gün
- Karmaşık ürünlerde 14-30 gün
- Tam erişim (özellik kısıtlı değil)
- Net bir geri sayım ve hatırlatmalar
- Kartı baştan isteyip istememenin dengesi

**Kartı baştan istemek:**
- Denemeden ücretliye dönüşüm daha yüksek (ABD kaynaklarında %40-50'ye karşı %15-25; kendi verinle doğrula)
- Deneme sayısı daha düşük
- Daha nitelikli adaylar

Türkiye'de kartı baştan istemek ayrıca güven sorusu doğurur ("kartımı girersem iptal edebilir miyim?"). Kart bilgisi alıp süre sonunda kendiliğinden ücretli aboneliğe geçiren bir kurguya "ücretsiz deneme" demek Reklam Kurulu kararlarında yanıltıcı bulundu; "deneme" sözü kullanmadan aboneliğin baştan başladığını, ücretsiz dönemin bitiş tarihini, sonrasında çekilecek tutarı ve iptal yolunu ödeme düğmesinden önce açıkça yaz ve plan seçimini önceden işaretli getirme. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` bölüm 12. Cayma hakkının ücretsiz dönemden ücretli döneme geçişte nasıl işleyeceği hâlâ teyit bekliyor (`references/teyit-gerekenler.md`, "Deneme süreleri ve cayma istisnası"). Hukuki tavsiye değildir.

### Karma yaklaşımlar

**Freemium + deneme:**
- Sınırlı özellikli ücretsiz paket
- Premium özelliklerin denemesi
- Örnek: Zoom (40 dakikalık ücretsiz toplantı, Pro denemesi)

**Ters deneme (reverse trial):**
- Tam erişimle başla
- Deneme bitince ücretsiz pakete düş
- Örnek: Kullanıcı premium değeri görür, hazır olana kadar sınırlarla yaşar

---

## Kurumsal fiyatlandırma

### Özel fiyat ne zaman eklenir

Şu durumlarda "Satış ekibiyle görüşün" ekle:
- Anlaşma büyüklüğü, self-servis en üst paketin yıllık tutarının birkaç katını aşıyorsa
- Müşteriler özel sözleşme istiyorsa
- Kurulum ve ilk kullanım desteği gerekiyorsa
- Güvenlik ve uyum gereksinimleri varsa
- Satın alma birimi süreçleri devredeyse

Türkiye'de kurumsal satın almada ayrıca şunlar beklenir: resmî teklif belgesi, e-Fatura, ödeme vadesi (ör. fatura tarihinden itibaren belirli gün sayısı), çok yıllı sözleşmelerde fiyat güncelleme maddesi (ör. TÜFE gibi bir endekse bağlı yıllık güncelleme). Türkiye'de geliştirilen yazılımı veya SaaS'ı Türkiye'de yerleşik bir şirkete döviz cinsinden veya dövize endeksli bedelle satamazsın; bedel TL olur, istisnalar yurt dışında üretilen yazılım gibi dar durumlardır. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` bölüm 10; işine uyan istisna için mali müşavire danış (hukuki tavsiye değildir).

### Kurumsal paketin öğeleri

**Olmazsa olmazlar:**
- SSO/SAML
- Denetim kayıtları
- Yönetici kontrolleri
- Çalışma süresi taahhüdü (SLA)
- Güvenlik sertifikaları (ör. ISO 27001)
- KVKK açısından veri işleme sözleşmesi ve verinin nerede tutulduğu bilgisi (kurallar için `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`)

**Değer katanlar:**
- Size özel destek / müşteri başarı temsilcisi
- Özel kurulum ve ilk kullanım
- Eğitim oturumları
- Özel entegrasyonlar
- Yol haritasında öncelikli söz hakkı

### Kurumsal fiyat stratejileri

**Ölçekte kullanıcı başı fiyat:**
- Büyük ekiplere hacim indirimi
- Örnek: 100 kullanıcının üstünde kullanıcı başı fiyat standart fiyatın yaklaşık üçte ikisine iner

**Platform ücreti + kullanım:**
- Erişim için sabit taban ücret
- Eşiklerin üstünde kullanım bazlı ücret
- Örnek: Aylık sabit platform ücreti + belirli bir aylık kotanın üstündeki her API çağrısı için birim ücret

**Değere dayalı sözleşmeler:**
- Fiyat müşterinin gelirine veya sonuçlarına bağlı
- Örnek: İşlem hacminin yüzdesi, gelir paylaşımı
