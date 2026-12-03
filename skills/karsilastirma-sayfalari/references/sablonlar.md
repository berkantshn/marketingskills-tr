# Karşılaştırma Sayfaları İçin Bölüm Şablonları

Karşılaştırma ve alternatif sayfalarının her bölümü için kullanıma hazır şablonlar. Köşeli parantezli her değer gerçek, kaynaklı ve tarihli bir bilgiyle doldurulur; doldurulamayan satır sayfadan çıkar.

Rakip adı geçen şablonlar (`[Rakip]`) yalnız yurt dışı pazarlara yazılan sayfalar içindir; Türkiye'deki kitleye yönelik tanıtım sayfasında rakibin adına, markasına, logosuna, ticaret unvanına ve işletme adına yer verilmez. Önce `SKILL.md`'deki "Türkiye'de rakip adı: önce bunu oku" bölümünü uygula: karşılaştırmalı reklam kuralları `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`; hukuki tavsiye değildir. Yurt dışı sayfayı o ülkenin hukukunu bilen bir hukukçuya göster.

## İçindekiler
- Kısa özet
- Paragrafla karşılaştırma (yalnız tablo değil)
- Özellik karşılaştırması
- Fiyat karşılaştırması
- Hizmet ve destek karşılaştırması
- Kimin için bölümü
- Geçiş bölümü
- Sosyal kanıt bölümü
- Kaynak ve tarih notu
- Rakip adı geçmeyen sayfa şablonu
- Karşılaştırma tablosu iyi uygulamaları (onay işaretinin ötesi, kategoriye göre düzen, puanlar)

## Kısa özet

Her sayfaya göz gezdirenler için kısa bir özetle başla:

```markdown
**Kısaca:** [Rakip], [güçlü yan] konusunda öne çıkıyor; [sınır] konusunda zorlanabiliyor.
[Ürünün], [odak noktan] için tasarlandı ve [temel fark] sunuyor.
[Rakibin ideal kullanım durumu] ise [Rakip]'i, [senin ideal kullanım durumun] ise [Ürünün]'ü seç.
```

Türkçe ekleri marka adına kesme işaretiyle ve ünlü uyumuna göre bağla; şablondaki `'i` ve `'ü` yalnız yer tutucudur.

---

## Paragrafla karşılaştırma (yalnız tablo değil)

Her ana boyut için bir paragraf yaz:

```markdown
## Özellikler

[Rakip], [özellik yaklaşımının tarifi] sunuyor.
Güçlü olduğu yer [belirli güçlü yan]; bu, [kullanım durumu] için iyi çalışıyor.
Öte yandan [sınır], [kullanıcı türü] için zorlayıcı olabiliyor.

[Ürünün] farklı bir yol izliyor: [senin yaklaşımın].
Bunun anlamı [fayda]; buna karşılık [dürüst takas].
[Belirli ihtiyacı] olan ekipler çoğu zaman bunu daha verimli buluyor.
```

"Zorlayıcı olabiliyor" gibi yumuşak ifadeler bile bir kaynağa dayanmalı (rakibin belgesi, kendi denemen, tarih aralığı verilmiş yorum temaları).

---

## Özellik karşılaştırması

Onay işaretlerinin ötesine geç:

```markdown
## Özellik karşılaştırması

### [Özellik kategorisi]

**[Rakip]**: [bu işi nasıl yaptığının 2-3 cümlelik tarifi]
- Güçlü yanlar: [belirli]
- Sınırlar: [belirli; kaynağıyla]

**[Ürünün]**: [2-3 cümlelik tarif]
- Güçlü yanlar: [belirli]
- Sınırlar: [belirli]

**Sonuç:** [senaryo] ise [Rakip]'i seç. [senaryo] ise [Ürünün]'ü seç.
```

---

## Fiyat karşılaştırması

```markdown
## Fiyat

| | [Rakip] | [Ürünün] |
|---|---|---|
| Ücretsiz plan | [ayrıntı] | [ayrıntı] |
| Başlangıç paketi | [tutar] TL / kullanıcı / ay | [tutar] TL / kullanıcı / ay |
| İşletme paketi | [tutar] TL / kullanıcı / ay | [tutar] TL / kullanıcı / ay |
| Kurumsal | Teklifle | Teklifle |
| Yıllık ödeme indirimi | [ayrıntı] | [ayrıntı] |
| Taksit / havale indirimi | [ayrıntı] | [ayrıntı] |

Fiyatlar KDV dâhildir. [Rakip] fiyatları [Ay YYYY] itibarıyla [Rakip]'in herkese açık fiyat sayfasından alınmıştır.

**Pakete neler dâhil:** [Rakip]'in [paket adı] paketi [özellikler] içerirken
[Ürünün]'ün [paket adı] paketi [özellikler] içeriyor.

**Toplam maliyet:** Kullanıcı başı fiyatın ötesinde [gizli maliyetler,
eklentiler, kurulum] da hesaba katılmalı. [Rakip], [X] için ayrıca ücret alıyor;
[Ürünün] ise [Y]'yi temel pakete dâhil ediyor.

**Değer karşılaştırması:** 10 kişilik bir ekip için yıllık toplam (KDV dâhil)
[Rakip]'te yaklaşık [tutar] TL, [Ürünün]'de [tutar] TL; aradaki temel fark [ne aldığın].
```

Türkiye notları:

- **KDV:** Tüketiciye yönelik fiyat gösteriminde vergiler dâhil toplam fiyat esastır (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`, fiyat bölümü). B2B sayfalarda KDV hariç fiyat veriyorsan bunu her satırda açıkça yaz ve iki tarafı aynı biçimde göster.
- **Döviz:** Rakip avro veya dolarla fiyatlanıyorsa TL karşılığının hangi tarihte, hangi kurla hesaplandığını yaz ve kurun değişebileceğini belirt. Döviz fiyatını kendi tercihine göre yuvarlama.
- **Mutlak tutar eskir:** Enflasyon nedeniyle tutarlar hızla eskir. Oranlar ve göreli ifadeler ("aynı paket için yaklaşık iki katı") daha uzun dayanır; mutlak tutar yazıyorsan tarih şarttır.
- **İndirim:** "Rakipten %30 daha ucuz" bir karşılaştırmalı fiyat iddiasıdır, belge ve tarih ister. Kendi indirimini anlatıyorsan `references/indirim-ve-fiyat.md`.

---

## Hizmet ve destek karşılaştırması

```markdown
## Hizmet ve destek

| | [Rakip] | [Ürünün] |
|---|---|---|
| Türkçe destek | [var / görülmedi, tarih] | [ayrıntı] |
| Belgeler ve yardım merkezi | [dil, kapsam] | [dil, kapsam] |
| Yanıt süresi | [yayımlanmış taahhüt varsa] | [taahhüdün] |
| Destek kanalları | [telefon, WhatsApp, e-posta, canlı destek] | [liste] |
| Çalışma saatleri | [ayrıntı] | [ayrıntı] |
| Kurulum ve eğitim | [sundukları] | [sundukların] |
| Atanmış müşteri temsilcisi | [hangi pakette] | [hangi pakette] |

**Destek kalitesi:** [Kaynak: Şikayetvar marka sayfası, G2/Capterra yorumları,
kendi araştırman; tarih aralığı] göre [Rakip]'in desteği hakkında en sık geçen temalar:
[temalar].

[Ürünün] [destek yaklaşımın] sunuyor: [yanıt süresi, Türkçe destek, kurulum yardımı
gibi belirli fark].
```

Yorum temalarını sayfada tema düzeyinde ve tarih aralığıyla anlat; tek tek şikâyet alıntılama, yorum yazanın adını verme. Şikayetvar'ın tanımı gereği şikâyet topladığını, bu yüzden genel memnuniyeti göstermediğini unutma.

---

## Kimin için bölümü

```markdown
## Kimler [Rakip]'i seçmeli

[Rakip] şu durumlarda doğru seçim:
- [belirli kullanım durumu veya ihtiyaç]
- [ekip türü veya büyüklüğü]
- [iş akışı veya gereksinim]
- [bütçe veya öncelik]

**İdeal [Rakip] müşterisi:** [1-2 cümlelik persona tarifi]

## Kimler [Ürünün]'ü seçmeli

[Ürünün] şu ekipler için tasarlandı:
- [belirli kullanım durumu veya ihtiyaç]
- [ekip türü veya büyüklüğü]
- [iş akışı veya gereksinim]
- [öncelik veya değer]

**İdeal [Ürünün] müşterisi:** [1-2 cümlelik persona tarifi]
```

---

## Geçiş bölümü

```markdown
## [Rakip]'ten geçiş

### Neler taşınıyor
- [Veri türü]: [ne kadar kolay, varsa çekinceler]
- [Veri türü]: [ne kadar kolay, varsa çekinceler]

### Neler yeniden kurulmalı
- [Öğe]: [neden ve ne kadar emek]
- [Öğe]: [neden ve ne kadar emek]

### Geçiş desteği

[Geçiş desteği ayrıntıları] sunuyoruz:
- [Ücretsiz veri aktarma aracı / bizim yaptığımız tam geçiş]
- [Belgeler / geçiş rehberi]
- [Beklenen süre]
- [Geçiş sırasında destek]

### Geçen müşteriler ne diyor

> "[Geçen bir müşterinin alıntısı]"
> — [Ad Soyad], [Ünvan], [Şirket]
```

Veri aktarımında kişisel veri taşınıyorsa (müşteri listesi, randevu geçmişi) aktarımın KVKK açısından nasıl yapılacağını belirsiz bırakma: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` (hukuki tavsiye değildir).

---

## Sosyal kanıt bölümü

Rakipten geçenlere odaklan:

```markdown
## Müşteriler ne diyor

### [Rakip]'ten geçenler

> "[Neden geçtiklerini ve sonucu anlatan belirli alıntı]"
> — [Ad Soyad], [Ünvan], [Şirket]

> "[Başka bir alıntı]"
> — [Ad Soyad], [Ünvan], [Şirket]

### Geçişten sonraki sonuçlar
- [Şirket], [belirli sonuç] elde etti
- [Şirket], [ölçüt]'ü [miktar] azalttı
```

Türkiye notları:

- Ad, ünvan, şirket ve fotoğrafla verilen alıntı kişisel veridir. Kullanım için aydınlatma yap ve ayrı, ispatlanabilir açık rıza al; müşteri verisini habersiz reklamda kullanmak Kurul kararlarında cezalandırıldı ve bu kullanım için meşru menfaati yeterli bulan karar yok: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` bölüm 3 ve `references/teyit-gerekenler.md` (hukuki tavsiye değildir).
- Yorumlar satın alması doğrulanmış müşterilerden gelmeli ve kaynaktaki genel tabloyu yansıtmalı (`references/reklam-ve-etkileyici.md`, tüketici yorumları bölümü).
- Sonuç rakamları ("%40 daha az zaman") müşterinin kendi verisine dayanmalı; müşteriden onaylı yazılı bir kaynak sakla.
- İzin yoksa alıntıyı rol ve sektörle anonimleştir ("İzmir'de üç şubeli bir kuaför salonu"), ama sonucu yine uydurma.

---

## Kaynak ve tarih notu

Her karşılaştırma sayfasının sonuna koy:

```markdown
---

**Bu karşılaştırma hakkında:** Bu sayfa [Şirket] tarafından hazırlanmıştır.
[Rakip] hakkındaki bilgiler [Gün Ay YYYY] tarihinde [Rakip]'in herkese açık
[fiyat sayfası, yardım belgeleri] ve [deneme hesabı] üzerinden derlenmiştir.
Fiyatlar ve özellikler değişebilir; güncel bilgi için [Rakip]'in kendi sitesine bakın.
Bir hata görürseniz [iletişim sayfası bağlantısı] üzerinden bize bildirin;
inceleyip düzeltiriz.
```

---

## Rakip adı geçmeyen sayfa şablonu

Türkiye'deki kitle için varsayılan biçim (Biçim 0):

```markdown
# [Kategori] seçerken dikkat edilecek [N] ölçüt

**Kısaca:** [Kategori] seçiminde en çok [ölçüt 1], [ölçüt 2] ve [ölçüt 3] belirleyici.
[Ekip türü] için [seçenek türü], [başka ekip türü] için [başka seçenek türü] daha uygun.

## Ne zaman değiştirmek gerekir
- [Okurun yaşadığı belirli sorun]
- [Belirli sorun]

## Seçim ölçütleri
### 1. [Ölçüt: ör. fiyat modeli ve KDV]
[Neden önemli, nasıl kontrol edilir]
### 2. [Ölçüt: ör. Türkçe destek]
### 3. [Ölçüt: ör. e-Fatura ve muhasebe entegrasyonu]
### 4. [Ölçüt: ör. veri taşıma ve dışa aktarma]

## Seçenek türleri
| Tür | Kimin için uygun | Dikkat edilecek nokta |
|---|---|---|
| [Masaüstü programlar] | [ayrıntı] | [ayrıntı] |
| [Bulut tabanlı abonelikler] | [ayrıntı] | [ayrıntı] |
| [Tablo veya defterle takip] | [ayrıntı] | [ayrıntı] |

## [Ürünün] nerede güçlü
[Doğrulanabilir iddialar; ölçülebilir üstünlük iddiası varsa belgesi]

## Başka bir programdan geçiş
[Genel geçiş adımları; hangi dosya biçimlerini içe aldığın]

[Eylem çağrısı]
```

Seçenek türlerini anlatırken tek bir rakibi tanıtacak kadar ayrıntılı tarif verme.

---

## Karşılaştırma tablosu iyi uygulamaları

### Onay işaretinin ötesi

Bunun yerine:

| Özellik | Biz | Rakip |
|---------|-----|-------|
| Özellik A | ✓ | ✓ |
| Özellik B | ✓ | ✗ |

Bunu yap:

| Özellik | Biz | Rakip |
|---------|-----|-------|
| Özellik A | [ayrıntıyla] tam destek | Temel destek, [sınır] |
| Özellik B | [belirli yetenek] | Mevcut değil (yardım belgesine göre, [Ay YYYY]) |
| Özellik C | [belirli yetenek] | Fiyat sayfasında listelenmiyor ([Ay YYYY] itibarıyla) |

"Mevcut değil" ifadesini yalnız rakibin belgeleri veya bir deneme bunu doğruladığında yaz. Kanıt yalnız sitesinin bundan söz etmemesiyse bunu olduğu gibi söyle.

### Kategoriye göre düzen

Özellikleri anlamlı kategorilerde topla:
- Temel işlevler
- Ekip çalışması
- Entegrasyonlar (Türkiye'de sık: pazaryerleri, e-Fatura/e-Arşiv, ödeme altyapıları, kargo firmaları)
- Güvenlik ve uyum
- Destek ve hizmet

### Puanlar

| Kategori | Biz | Rakip | Not |
|----------|-----|-------|-----|
| Kullanım kolaylığı | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | [kısa not] |
| Özellik derinliği | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | [kısa not] |

**Türkiye uyarısı:** Kendi verdiğin yıldızlar öznel bir değerlendirmedir; karşılaştırmalı reklamda karşılaştırmanın objektif ve doğrulanabilir özellikler üzerinden yapılması istenir. Rakip adı geçen bir sayfada öznel puan tablosu yayımlama. Puan gerekiyorsa bağımsız bir yorum sitesindeki ortalamayı kaynak, yorum sayısı ve tarihle ver ("[site]: 4,5 / 5, [sayı] yorum, [Ay YYYY]"). Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (hukuki tavsiye değildir).
