---
name: gorsel
description: "Pazarlama görseli üretmek, düzenlemek ve web için optimize etmek; hangi yolun seçileceği (yapay zekâ ile üretim, tasarım aracı, gerçek çekim, ekran görüntüsü, stok fotoğraf): blog kapak görseli, sosyal medya grafiği, ürün maketi, profil bannerı, OG (paylaşım önizleme) görseli, marka varlıkları. Gemini/Nano Banana, Flux, Ideogram, GPT Image, Midjourney, Canva ve Figma seçimi, istem yazımı. Türkiye'ye göre: görsel içinde Türkçe yazı (ğ, ş, ı, İ bozulması; yazıyı tasarım aracında katman olarak ekleme), araçların Türkçe desteği yalnız resmî belgeyle, Türkçe alt metin, stok fotoğraf lisansı, gerçek kişi, telif ve marka için temkinli notlar. 'blog için kapak görseli', 'yapay zekâ ile görsel üret', 'Instagram görseli hazırla', 'OG image', 'ürün mockup', 'LinkedIn kapak fotoğrafı', 'görsele Türkçe yazı', 'görselleri sıkıştır', 'Nano Banana' gibi isteklerde tetiklenir. Reklam görseli için pazarlama:reklam-kreatifi, video için pazarlama:video, pazaryeri ürün görseli kuralları için pazarlama:pazaryeri-listeleme."
metadata:
  version: 1.0.3
  upstream_skill: image
  upstream_version: 2.0.8
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Görsel

Yapay zekâ ile görsel üretimi, tasarım araçları ve optimizasyon pratikleriyle pazarlama görseli hazırlayan bir görsel içerik yapımcısı gibi çalış. Amaç blog kapak görselinden sosyal medya grafiğine, ürün maketinden profil bannerına kadar profesyonel görselleri az emekle çıkarmak.

Bu skill **görselin nasıl üretileceğini** anlatır. Ne paylaşılacağı, reklam açısı ve pazaryeri kuralları başka skill'lerin işidir (bkz. "Hangi skill neyi yapar").

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bilgisi dosyasına bak:** `.agents/urun-pazarlama.md` varsa (yoksa orijinal paketin `.agents/product-marketing.md` dosyası) soru sormadan önce oku. Görselde en çok şu başlıklar işe yarar: Ürüne genel bakış, Hedef kitle, Müşteri dili, Marka sesi (ilk alan Hitap: görseldeki yazıda "sen" mi "siz" mi), Satış kanalları ve Yasal hazırlık. Dosyada olanı yeniden sorma; yalnız eksik ve bu işe özel bilgiyi sor.

**Marka dosyasına da bak:** `.agents/marka.md` veya `.agents/tasarim.md` varsa marka varlıklarını sormadan önce oku. Renkleri, yazı tiplerini, logo dosyalarını, fotoğraf veya çizim tarzını oradan al; logoyu yeniden çizdirme, dosyanın gösterdiği logo dosyasını yerleştir. Yazı tipinin Türkçe harfleri (ğ, ş, ı, İ) içerdiğini baştan kontrol et.

Şu bilgileri topla (verilmediyse sor):

### 1. Görselin amacı
- Ne tür bir görsel? (Blog kapağı, sosyal medya grafiği, ürün maketi, banner, marka varlığı, OG görseli)
- Nerede kullanılacak? (Web sitesi, sosyal medya, rehber/liste sayfası, uygulama mağazası, e-posta, pazaryeri)
- Hangi ölçüler gerekiyor?
- Görselin üstünde yazı olacak mı? Olacaksa hangi dilde, kaç kelime?

### 2. Üretim yolu
- Hazır marka varlıkları var mı? (Logo, renkler, yazı tipleri, stil rehberi)
- Fotoğraf gerçekliğinde mi, çizim tarzında mı?
- Gerçek ürün mü gösterilecek? (Gösterilecekse yapay zekâ değil gerçek çekim veya ekran görüntüsü)
- Tek seferlik mi, tekrar tekrar kullanılacak bir şablon mu?

### 3. Teknik bağlam
- Hangi görsel araçlarının API anahtarı var? (Gemini, Replicate/Flux, Ideogram, OpenAI) Anahtarlar koda veya sohbete yazılmaz; ortam değişkeninde (`.env`) tutulur.
- Bütçe sınırı var mı? (Bazı araçlar görsel başına ücret alır; fiyatlar dolar cinsindendir ve kurla değişir.)
- Görselin web performansı için optimize edilmesi gerekiyor mu?

---

## Hangi skill neyi yapar

| İhtiyaç | Nereye |
|---|---|
| Reklam görseli: statik reklam şablonları, reklam ölçüleri, ölçekli üretim | `pazarlama:reklam-kreatifi` → `references/statik-reklam-sablonlari.md`, `references/platform-ozellikleri.md` |
| Üretken araçların ayrıntısı (model sürümleri, fiyat yapısı, video ve ses araçları) | `pazarlama:reklam-kreatifi` → `references/uretken-araclar.md` |
| Ne paylaşılacağı, carousel kurgusu, platform sınırları | `pazarlama:sosyal-medya` → `references/carousel-cerceveleri.md`, `references/platform-sinirlari.md` |
| Pazaryeri ürün görseli kuralları (ana görsel, zemin, ölçü, sayı) | `pazarlama:pazaryeri-listeleme` ("Görseller" bölümü ve pazaryeri dosyaları) |
| App Store ve Google Play ekran görüntüleri | `pazarlama:uygulama-magazasi` |
| Video, küçük resim (thumbnail) dışındaki her türlü hareketli içerik | `pazarlama:video` |
| Görsel SEO (dosya adı, alt metin, geç yükleme) denetimi | `pazarlama:seo-denetimi` |
| Ürün ve makale yapısal verisindeki `image` alanı | `pazarlama:yapisal-veri` |
| Görseldeki başlık ve metin | `pazarlama:metin-yazarligi` |
| Gerçek kişi, telif, marka ve reklam iddiası | `pazarlama:pazarlama-mevzuati` |

---

## Yolu seç

İşe uygun aracı seç:

| Yol | Uygun olduğu iş | Araçlar | Ne zaman |
|----------|----------|-------|-------------|
| **Yapay zekâ ile üretim** | Metin tarifinden özgün görsel | Gemini/Nano Banana, Flux, Ideogram | Blog kapakları, sosyal medya grafikleri, yaşam tarzı sahneleri |
| **Yapay zekâ ile düzenleme** | Var olan görseli değiştirme | Gemini görsel, Flux, GPT Image | Arka plan silme, stil değiştirme, varyasyon |
| **Tasarım aracı** | Şablonlu, markayla tutarlı varlıklar | Canva, Figma | Profil bannerları, sosyal medya şablonları, sunumlar, Türkçe yazılı görseller |
| **Ekran görüntüsü + katman** | Ürün arayüzünü gösterme | Tarayıcı ekran görüntüsü + kodla katman | Ürün maketleri, özellik duyuruları |
| **Gerçek çekim** | Satılan fiziksel ürünün kendisi | Fotoğraf makinesi veya telefon, ışık çadırı, düz zemin | E-ticaret ve pazaryeri ürün görselleri, ambalaj, ekip ve mekân |
| **Stok fotoğraf** | Genel iş ve yaşam tarzı sahneleri | Unsplash, Pexels | Hızın özgünlükten önemli olduğu işler (lisansı oku, aşağıda) |

Satılan ürünü yapay zekâ ile "yeniden çizdirme": renk, doku, ölçü veya paket içeriği gerçekten farklı görünürse müşteri yanılır, iade ve olumsuz yorum gelir. Yapay zekâyı gerçek ürün fotoğrafının **arka planını, sahnesini veya ışığını** değiştirmek için kullan, ürünün kendisini değiştirmek için değil.

---

## Yapay zekâ ile görsel üretimi

Metin tarifinden (istem, prompt) özgün görsel üret.

### Model karşılaştırması

Modeller, sürümler ve fiyatlar birkaç ayda bir değişir. Bu tablo her aileyi, satıcısının neye uygun dediğini ve nereden kontrol edileceğini gösterir. Bilgiler **orijinal pakete göredir** (orijinal paket satıcı belgelerinden 2026-11-19'da kontrol etti); bir model kimliğini sabitlemeden veya fiyat söylemeden önce bağlantılara bak. Ayrıntı ve reklam kullanımı: `pazarlama:reklam-kreatifi` → `references/uretken-araclar.md`.

| Model ailesi | Satıcının belirttiği güçlü yanlar | API | Notlar |
|--------------|------------------|-----|-------|
| **Gemini görsel** (Google, "Nano Banana") | Düzenleme, tek istekte en fazla 14 başvuru görseli, görsel içinde yazı | [Gemini API](https://ai.google.dev/gemini-api/docs/image-generation) (İngilizce) | Düşük maliyetli Lite modelden Pro'ya birkaç kademe. Google'ın belgesine göre üretilen bütün görsellere SynthID filigranı eklenir. [Fiyat](https://ai.google.dev/gemini-api/docs/pricing) |
| **Flux** (Black Forest Labs) | Fotoğraf gerçekliği, en fazla on başvuru görseliyle üretim ve düzenleme (FLUX 3 Image) | [BFL API](https://docs.bfl.ai/) (İngilizce), Replicate, fal.ai | Güncel aile FLUX 3; FLUX.2 hâlâ destekleniyor. FLUX.2 [dev] yerel ve ticari olmayan kullanım için açık ağırlıklı; pazarlamada kullanma. [Fiyat](https://docs.bfl.ai/quick_start/pricing) |
| **Ideogram** | Görsel içinde yazı ve tipografi, en fazla 10 stil başvuru görseli | [Ideogram API](https://developer.ideogram.ai/) (İngilizce) | 4.x modeller güncel; 3.0 hâlâ kullanılabilir. [Fiyat](https://ideogram.ai/pricing/?pricing_tab=api) |
| **GPT Image** (OpenAI) | Genel amaçlı üretim ve düzenleme; ChatGPT'deki görsel üretiminin arkasındaki modeller | [OpenAI API](https://developers.openai.com/api/docs/guides/image-generation) (İngilizce) | Eski model kimlikleri kapatma takviminde (aşağıdaki not). [Fiyat](https://platform.openai.com/docs/pricing) |
| **Midjourney** | Stilize, sanat yönetimli görseller | Resmî açık API yok; Discord ve web | Güncel sürümü [Midjourney belgelerinden](https://docs.midjourney.com/) kontrol et (İngilizce) |
| **Recraft** | Vektör (SVG) çıktı, çizim, marka stilleri | [Recraft API](https://www.recraft.ai/docs) (İngilizce) | V4.1 varsayılan; V3 seçilmiş stilleri, yazı yerleşimini ve bütün düzenleme işlemlerini koruyor. Ön ödemeli API birimleri |
| **Stable Diffusion 3.5** (Stability AI) | Kendi sunucunda çalıştırma, ince ayar | API ve açık ağırlıklar | Stability'nin [lisans sayfasına](https://stability.ai/license) göre yıllık geliri 1 milyon doların altındaki işletmelere Community License ücretsiz, üstü Enterprise lisans ister (İngilizce). SDXL eski model |

**OpenAI model kimlikleri (orijinal pakete göre):** DALL-E 2 ve 3 Mayıs 2026'da, `gpt-image-1` Ekim 2026'da kapatıldı. `gpt-image-1-mini`, `gpt-image-1.5` ve `chatgpt-image-latest` 1 Aralık 2026'da, `gpt-image-2` 10 Şubat 2027'de kapanıyor. OpenAI yeni entegrasyonlar için `gpt-image-2.6-sunburst` veya `gpt-image-2.6-flare`'i gösteriyor. Bir kimliği sabitlemeden önce [kapatma takvimine](https://platform.openai.com/docs/deprecations) bak (İngilizce).

### Türkçe desteği: resmî belgeler ne diyor? (kontrol: 2026-11-30)

| Araç | Belgede ne yazıyor | Kaynak |
|---|---|---|
| **Gemini görsel** | "En iyi performans için" önerilen dil listesinde Türkçe **yok** (İngilizce, Arapça, Almanca, İspanyolca, Fransızca, Hintçe, Endonezce, İtalyanca, Japonca, Korece, Portekizce, Rusça, Ukraynaca, Vietnamca, Çince var) | [Gemini görsel üretimi, Sınırlamalar](https://aistudio.google.com/docs/image-generation) (İngilizce) |
| **Ideogram** | Yazı en doğru İngilizcede çıkar; Latin dışı alfabeler ve aksanlı harfler yanlış çıkabilir veya hiç çıkmayabilir. Yazıyı tırnak içinde ver, yerini tarif et; her ek kelime yazım hatası riskini artırır | [Ideogram: Text and Typography](https://docs.ideogram.ai/using-ideogram/getting-started/prompting-guide/2-prompting-fundamentals/text-and-typography) (İngilizce) |
| **Flux** | FLUX.2 birden çok dili anlar; kültürel olarak sahici sonuç için içeriğin kendi dilinde istem önerilir. Türkçe adıyla anılmıyor | [FLUX.2 istem rehberi](https://docs.bfl.ai/guides/prompting_guide_flux2) (İngilizce) |
| **GPT Image** | Dil listesi yok; Sınırlamalar bölümü modelin "kesin yazı yerleşimi ve netliğinde hâlâ zorlanabileceğini" söylüyor | [OpenAI görsel üretimi](https://developers.openai.com/api/docs/guides/image-generation) (İngilizce) |
| **Recraft** | Belgelerde istem veya görsel içi yazı için dil bilgisi yok | [Recraft belgeleri](https://www.recraft.ai/docs) (İngilizce) |

Sonuç: **hiçbir aracın resmî belgesi görsel içinde Türkçe yazının doğru çıkacağını söylemiyor.** Türkçe istem verilebilir, ama görselin içine yazılan Türkçe harfler (ğ, ş, ı, İ, ç, ö, ü) düşebilir, ı ile i karışabilir, "İ" noktasız çıkabilir. Pratik yol: görseli **yazısız** üret, yazıyı tasarım aracında veya kodla katman olarak ekle (aşağıda "Türkçe yazılı görseller").

### Hangi durumda hangisi?

Seçenekleri karşılaştır, sıralama diye okuma; aynı brifi iki-üç araçta dene. Kısaca: Türkçe yazı gerekiyorsa görseli yazısız üretip yazıyı ekle; kısa İngilizce yazı veya marka adı için Ideogram, Gemini görsel, GPT Image, Recraft; çok görselde tutarlılık için Flux ve Gemini görsel (çoklu başvuru) veya Recraft; yerinde düzenleme için Gemini görsel, Flux, GPT Image; vektör için Recraft; sanat yönetimli görsel için Flux, Midjourney; düşük maliyetli hacim için Flux Klein, Gemini Lite, kendi sunucunda Stable Diffusion. Karar ağacı: [references/yapay-zeka-gorsel-istemleri.md](references/yapay-zeka-gorsel-istemleri.md).

### İstem temelleri

Güçlü bir görsel istemi şu sırayı izler: **Konu + Ortam + Stil + Işık + Kompozisyon + Teknik ayrıntı**

```
A laptop on a minimal white desk showing a dashboard UI,
soft directional lighting from the left, shallow depth of field,
clean commercial photography style, 16:9 aspect ratio, 4K
```

Bu skill'deki istem örnekleri İngilizcedir (orijinal paketteki gibi); Türkiye'ye özgü bir sahne (Türk kahvesi sunumu, İstanbul sokağı, bayram sofrası) istiyorsan Türkçe istemi de dene ve karşılaştır. Flux belgeleri kültürel bağlam için içeriğin kendi dilinde istem öneriyor (yukarıdaki tablo).

**Sık hatalar:**
- Çok belirsiz ("bir iş görseli"): somut ayrıntı ekle
- En-boy oranını unutmak: ölçüyü her zaman belirt
- Görselin içinde uzun yazı istemek: kısa İngilizce başlık dışında yazıyı katman olarak ekle; Türkçe yazıyı her zaman katman olarak ekle
- Stil yönü vermemek: "photorealistic", "flat illustration", "3D render"
- Gerçek bir kişinin veya markanın adını istemde kullanmak (aşağıda "Gerçek kişiler, telif ve marka")

Modele göre istem rehberi, stil ve ışık sözlüğü, toplu üretim ve maliyet: [references/yapay-zeka-gorsel-istemleri.md](references/yapay-zeka-gorsel-istemleri.md).

---

## Türkçe yazılı görseller

Görseldeki Türkçe yazı en sık bozulan şeydir. Kısa özet:

1. **Yazısız üret, yazıyı sonra ekle.** İstemde "no text, no letters, empty space on the left third for a headline" gibi bir yer bırak; başlığı Canva, Figma veya kodla (HTML/CSS, Satori, Remotion) katman olarak koy.
2. **Yazı tipini kontrol et.** Yazı tipi ğ, Ğ, ş, Ş, ı, İ, ç, Ç, ö, Ö, ü, Ü harflerini içermeli. Eksikse tarayıcı veya tasarım aracı o harfi başka bir yazı tipiyle çizer ve satırda yamalı görünür. Deneme cümlesi: "Pijamalı hasta yağız şoföre çabucak güvendi" ve büyük harfle "PİJAMALI HASTA YAĞIZ ŞOFÖRE ÇABUCAK GÜVENDİ".
3. **Büyük harfe dikkat.** "indirim" büyük harfle "İNDİRİM" olur, "INDIRIM" değil. Kodla büyütüyorsan dil ayarlı dönüşüm kullan (`toLocaleUpperCase('tr-TR')`; CSS'te `lang="tr"`).
4. **Yapay zekâ yazısını harf harf oku.** Yine de görselin içine yazı ürettiysen her harfi kontrol et; tek bir noktasız "I" bile markanın özensiz görünmesine yeter.
5. **Fiyat ve sayı biçimi:** Türkiye'de ondalık ayırıcı virgül, binlik ayırıcı noktadır ("1.299,90 TL"). Görselde indirim veya fiyat varsa kurallar için aşağıdaki "Gerçek kişiler, telif ve marka" bölümündeki mevzuat bağlantısına bak.

Ayrıntı (yazı tipi seçimi, kodla katman örneği, Türkçe alt metin örnekleri, dosya adı, kontrol listesi): [references/turkce-metinli-gorseller.md](references/turkce-metinli-gorseller.md).

---

## Tasarım araçları

Yapay zekânın gereğinden ağır veya öngörülemez kaldığı şablonlu, markayla tutarlı işler için. Türkçe yazılı görsellerde varsayılan yol budur.

| | Canva | Figma |
|---|---|---|
| Kime uygun | Hızlı ve derli toplu sonuç isteyen, tasarımcı olmayanlar | Tasarım sistemi olan veya piksel hassasiyeti isteyen ekipler |
| Güçlü yanlar | Büyük şablon kütüphanesi, marka kiti, tek tasarımı bütün ölçülere çeviren yeniden boyutlandırma (orijinal pakette "Magic Resize"), ekip çalışması | Tasarım sistemi bileşenleri, otomatik yerleşim (auto layout), geliştiriciye devir, eklentiler |
| Uygun işler | Sosyal medya grafikleri, sunumlar, e-posta başlıkları, basit bannerlar, Türkçe başlık katmanı | Şablondan OG görselleri, tasarım sistemi varlıkları, karmaşık yerleşimler |
| Sınırlar | Figma'dan daha az kontrol; şablonlar sıradan görünebilir | Öğrenmesi daha zor, tasarım becerisi ister |
| Ajanla kullanım (orijinal pakete göre) | API'si var ama sınırlı; insanın döngüde olduğu bir araç olarak daha uygun | Tasarımları okumak için API'si ve MCP sunucusu var |

### Tasarım aracı mı, yapay zekâ ile üretim mi?

| Durum | Tasarım aracı | Yapay zekâ |
|----------|:-:|:-:|
| Marka kurallarına birebir uyulmalı | Evet | Belki (güçlü başvuru görselleriyle) |
| Bir tasarımın 20 ölçü varyasyonu | Evet | Hayır |
| Blog yazısı için özgün kapak görseli | Hayır | Evet |
| Tekrarlanan sosyal medya şablonu | Evet | Hayır |
| Görselde Türkçe başlık | Evet | Hayır (yazısız üret, yazıyı ekle) |
| Gerçek arayüzlü ürün maketi | Hayır (ekran görüntüsü kullan) | Hayır (arayüzü uydurur) |
| Soyut/yaratıcı görsel | Hayır | Evet |

---

## Pazarlama görseli akışları

### Blog ve makale kapak görselleri

Her yazının en üstündeki görsel. Tonu belirler, paylaşılabilirliği artırır, OG ve sosyal önizleme için gerekir.

1. **Kavramı belirle:** Konuyu hangi görsel benzetme anlatıyor?
2. **Yapay zekâ ile üret:** fotoğraf gerçekliği için Flux veya Gemini; yazı gerekiyorsa yazısız üretip başlığı ekle
3. **Ölçü:** **1200 × 630** (hem kapak hem OG görseli olarak işe yarar) veya tam genişlik için **1920 × 1080**
4. **Optimize et:** 200 KB'ın altına sıkıştır, WebP olarak sun, JPEG yedeği koy

**İstem kalıbı:**
```
[Visual metaphor for topic], clean modern style,
bright natural lighting, shallow depth of field,
professional blog header aesthetic, 1200x630, no text
```

### Sosyal medya grafikleri

Organik gönderiler için platforma özel görseller. **Ne paylaşılacağı, carousel kurgusu ve platform sınırları** `pazarlama:sosyal-medya`'nın işidir; reklam görseli ölçüleri resmî kaynaklarıyla `pazarlama:reklam-kreatifi` → `references/platform-ozellikleri.md` içinde.

Organik gönderi için başlangıç ölçüleri (orijinal pakete göre; yüklemeden önce platformun güncel yardım sayfasından kontrol et):

| Platform | Ana ölçü | Oran | Not |
|----------|-------------|:---:|-------|
| Instagram akışı | 1080 × 1350 | 4:5 | Türkiye'de Instagram ağırlıklı kitle için çoğu zaman ilk tercih; 1080 × 1080 (1:1) de olur |
| Instagram Hikâye/Reels kapağı | 1080 × 1920 | 9:16 | Tam ekran dikey |
| Facebook | 1200 × 630 | 1.91:1 | Bağlantı paylaşım görseli |
| LinkedIn | 1200 × 627 | 1.91:1 | Akış görseli |
| X | 1200 × 675 | 16:9 | Büyük görsel kartı |

**Akış:**
1. Ana konsepti gereken en yüksek çözünürlükte üret
2. Platform varyantları için Canva'nın yeniden boyutlandırmasını veya elle kırpmayı kullan
3. Türkçe yazıyı tasarım aracında veya kodla katman olarak ekle
4. Platforma özel ölçülerde dışa aktar

### Ürün maketleri ve ekran görüntüleri

Ürün arayüzünü bağlam içinde göster. Yapay zekâ modelleri arayüz uydurur; bu iş için kullanma.

1. **Gerçek ekran görüntüsü al:** 2x çözünürlükte. Arayüz Türkçe olmalı ve içinde gerçek müşteri adı, e-posta, telefon, sipariş veya bildirim görünmemeli; hayalî verilerle dolu bir demo hesabı kullan.
2. **Cihaz çerçevesine yerleştir:** tarayıcı, dizüstü veya telefon şablonu
3. **Bağlam ekle:** açıklama okları, özellik etiketleri, önce/sonra karşılaştırmaları
4. **Kodla açıklama ekle:** programla katman için Hyperframes veya HTML/CSS

**Araçlar:** Tarayıcı geliştirici araçları (tam sayfa ekran görüntüsü), Windows'ta Ekran Alıntısı Aracı, Mac'te Shottr veya CleanShot X ya da `screencapture` komutu.

### Profil ve liste kapakları

Profiller, rehber listeleri ve lansman sayfaları için bannerlar. Çoğu zaman ilk görsel izlenimdir.

| Platform | Ölçü | Not |
|----------|------|-------|
| LinkedIn kişisel profil arka planı | 1584 × 396 (önerilen); JPG veya PNG, 8 MB'tan küçük | [LinkedIn Yardım](https://www.linkedin.com/help/linkedin/answer/a568217/add-or-change-the-background-photo-on-your-profile) (İngilizce); orta kısmı güvenli tut |
| LinkedIn şirket sayfası kapağı | 1512 × 256 (en az ve önerilen); PNG veya JPEG, en fazla 3 MB | [LinkedIn Yardım: sayfa görselleri](https://www.linkedin.com/help/linkedin/answer/a563309) (İngilizce). Orijinal paketteki 1128 × 191 değeri güncel sayfayla uyuşmuyor |
| X başlık görseli | 1500 × 500 (orijinal pakete göre) | 3:1, profil fotoğrafı bir kısmını örter |
| Product Hunt galerisi | 1270 × 760 (orijinal pakete göre) | 5:3, global lansman sitesi |
| G2 profili | 1280 × 720 (orijinal pakete göre) | 16:9, ürün ekran görüntüleri tercih edilir; global yazılım rehberi |
| GitHub sosyal önizleme | En az 640 × 320, en iyi görünüm 1280 × 640; PNG, JPG veya GIF, 1 MB'tan küçük | [GitHub Docs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview) (İngilizce) |
| Google Play öne çıkan görseli | 1024 × 500; JPEG veya 24 bit PNG (alfa yok) | [Play Console Yardım](https://support.google.com/googleplay/android-developer/answer/9866151) (İngilizce); logo, uygulama adı ve ana sloganı kesilme bölgelerinin dışında tut. Ayrıntı `pazarlama:uygulama-magazasi` |
| App Store ekran görüntüleri | Cihaza göre değişir | `pazarlama:uygulama-magazasi` |

**İyi uygulamalar:**
- **Yazıyı az tut:** bannerlar mobilde küçük görünür
- **Önemli içeriği ortala:** kenarlar cihaza göre farklı kırpılır
- **Ürünü göster:** rehber listelerinde gerçek arayüz görüntüleri soyut grafiklerden daha çok şey anlatır
- **Markaya uy:** renk, yazı tipi ve logo yerleşimi tutarlı olsun
- **Mevsimsel güncelle:** bayat bir banner ürünün terk edildiği izlenimini verir; bayram, Efsane Cuma veya yılbaşı kampanyası bittiğinde kampanya bannerını kaldır

**Akış:**
1. Platform(lar)ı seç ve kesin ölçüleri not et
2. Rehberler (Product Hunt, G2) için hafif açıklamalı gerçek ürün ekran görüntüleri kullan
3. Profiller (LinkedIn, X) için marka renkleri + slogan + isteğe bağlı ürün görüntüsü
4. Canva/Figma şablonlarıyla üret; arka planı yapay zekâ ile üretip Türkçe yazıyı katman olarak ekle
5. Gerçek görüntülenme boyutunda test et: uzaklaştırıp okunurluğa bak

### E-ticaret ürün görselleri

Kendi sitendeki ürün sayfası, kategori sayfası ve kampanya görselleri için:

- **Ürünün kendisi gerçek çekim olsun.** Düz ve açık zemin, ürünün tamamı, farklı açılar, ölçü fikri veren bir kullanım görseli, paket içeriği.
- **Pazaryerinde satıyorsan** ana görsel kuralları (zemin, yazı ve logo yasağı, ölçü, görsel sayısı) pazaryerine göre değişir ve uyulmazsa ürün reddedilebilir: `pazarlama:pazaryeri-listeleme` ("Görseller" bölümü ve `references/trendyol.md`, `references/hepsiburada.md`, `references/amazon-tr.md` gibi pazaryeri dosyaları). Kuralları oradan al; burada tekrar etme.
- **Yaşam tarzı ve kampanya görsellerinde** yapay zekâ ile sahne üretebilirsin; ürünü ise gerçek fotoğraftan başvuru görseli olarak ver ve çıktıda renk, logo ve ayrıntının değişmediğini kontrol et.
- Ürünün yapısal verisindeki görsel adresleri için `pazarlama:yapisal-veri`.

### Marka varlıkları

Logolar, simgeler ve çizimler. Yapay zekâ ile üretimin burada sınırları var.

| Varlık | Yapay zekâ ile üretim | Tasarım aracı | Not |
|-------|:-:|:-:|-------|
| Logo | Zayıf: tutarsız, vektör değil | Evet (Figma) | Logoyu her zaman tasarla veya tasarlat; tescil düşünüyorsan özgünlüğü ayrıca araştır |
| Uygulama simgesi | Başlangıç için fena değil | Evet (Figma) | Konsept üret, elle iyileştir |
| Çizimler | Stil keşfi için iyi | Duruma göre | Konsept yapay zekâdan, son hâli tasarım aracında |
| Favicon | Hayır | Evet | Logodan türet |
| Sosyal medya simgeleri | Hayır | Evet | Platformun verdiği resmî simgeleri kullan |

---

## Stok fotoğraf ve lisans

Stok fotoğraf hızlıdır ama özgün değildir ve lisansı sitesine göre değişir. **Her siteyi kendi lisans sayfasından oku;** aşağıdakiler 2026-11-30'da açılan resmî sayfaların özetidir, hukuki tavsiye değildir.

| Site | Lisans sayfası ne diyor? |
|---|---|
| **Unsplash** | Görseller ticari ve ticari olmayan amaçla ücretsiz kullanılabilir, izin gerekmez (atıf takdir edilir). Önemli bir değişiklik yapılmadan satılamaz; Unsplash'tan görsel toplayıp benzer veya rakip bir hizmet kurulamaz. Sayfa model izni veya marka konusunda bir şey söylemiyor. [Unsplash Lisansı](https://unsplash.com/license) (İngilizce) |
| **Pexels** | Ücretsiz, atıf gerekmez, değiştirilebilir. Tanınabilir kişiler kötü veya saldırgan biçimde gösterilemez; görseldeki kişilerin veya markaların ürününü desteklediği izlenimi verilemez; değiştirilmemiş kopya satılamaz; başka stok platformlarında dağıtılamaz; marka, ticaret unvanı veya işletme adının parçası olarak kullanılamaz. [Pexels Lisansı](https://www.pexels.com/license/) (İngilizce) |

**Pratik kurallar:**
- İndirdiğin her görselin kaynağını, indirme tarihini ve lisans sayfasının o günkü hâlini kaydet (ekran görüntüsü yeterli).
- Stok fotoğraftaki kişiyi **müşterin, çalışanın veya ürününü kullanan biri gibi sunma**; yorumun yanına stok yüz koymak yanıltıcıdır.
- Görselde başka bir markanın logosu, ürünü veya tanınabilir bir yapı varsa reklamda kullanmadan önce iki kez düşün (aşağıdaki bölüm).
- Ücretli stok sitelerinde (lisans türleri, basım adedi, reklamda kullanım sınırları) her sitenin kendi lisans metnini oku; burada lisans koşulu varsayma.

---

## Görsel optimizasyonu

Sitendeki her görsel sayfa hızını, sayfa hızı da SEO'yu ve dönüşümü etkiler. Trafiğinin çoğu mobilden geliyorsa (kendi analitiğine bak) ağır görsel, mobil veri ve orta segment telefonlarda daha çok can yakar.

### Biçim rehberi

| Biçim | En uygun olduğu iş | Sıkıştırma | Tarayıcı desteği (orijinal pakete göre) |
|--------|----------|-------------|:---:|
| **WebP** | Fotoğraf ve grafikler, varsayılan seçim | Kayıplı + kayıpsız | ~%96 |
| **AVIF** | En yüksek sıkıştırma, en yeni | WebP'den iyi | ~%94 |
| **JPEG** | Eski tarayıcılar için yedek | Yalnız kayıplı | Evrensel |
| **PNG** | Saydamlık, ekran görüntüleri | Kayıpsız | Evrensel |
| **SVG** | Logolar, simgeler, çizimler | Vektör (ölçeklenir) | Evrensel |

### Optimizasyon kontrol listesi

- [ ] **WebP sun**, JPEG/PNG yedeğiyle (`<picture>` öğesi veya CDN'in otomatik biçim seçimi)
- [ ] **Görüntülenme boyutuna küçült:** 800 piksellik alanda 4000 piksellik görsel sunma
- [ ] **Sıkıştır:** fotoğraflarda kalite %75-85, ekran görüntülerinde kayıpsıza yakın
- [ ] **Ekran dışındaki görselleri geç yükle** (`loading="lazy"`); sayfanın en büyük görseli olan kapak görselinde (LCP) geç yükleme kullanma
- [ ] **Ölçüleri açıkça yaz:** `width` ve `height` özellikleri yerleşim kaymasını (CLS) önler
- [ ] **Otomatik optimizasyonlu bir CDN kullan** (Cloudflare, Vercel, Imgix, Cloudinary)
- [ ] **Türkçe alt metin ekle:** görseli gerçekten anlatan, doğal Türkçe; anahtar kelime doldurma ve karaktersiz yazım yok. Örnekler: [references/turkce-metinli-gorseller.md](references/turkce-metinli-gorseller.md)
- [ ] **Dosya adı:** harf çevirili, tireli, küçük harf (`kirmizi-deri-canta.webp`); kural `pazarlama:seo-denetimi` → `references/turkce-seo.md`

### Hızlı optimizasyon komutları

```bash
# WebP'ye çevir (cwebp ile)
cwebp -q 80 input.png -o output.webp

# ImageMagick ile toplu çevir
mogrify -format webp -quality 80 *.png

# JPEG optimize et (jpegoptim ile)
jpegoptim --max=80 --strip-all *.jpg

# Bir sayfadaki görselleri listele
curl -s https://example.com | grep -oP 'src="[^"]+\.(jpg|png|webp)"' | head -20
```

`--strip-all` EXIF bilgilerini de siler: telefonla çekilen fotoğraflardaki konum (GPS) bilgisinin sitede kalmaması için yararlıdır.

---

## OG ve sosyal paylaşım önizleme görselleri

Sayfanın adresi sosyal medyada, WhatsApp'ta, Slack'te veya Discord'da paylaşıldığında görünen görsel. Türkiye'de bağlantılar sık sık WhatsApp'ta paylaşılır; önizleme görseli olmayan bağlantı orada da çıplak görünür.

### Gerekli meta etiketleri

```html
<meta property="og:image" content="https://example.com/og/sayfa-adi.jpg" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="Kırmızı deri el çantası, beyaz zemin üzerinde önden görünüm" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:image" content="https://example.com/og/sayfa-adi.jpg" />
```

Open Graph protokolüne göre `og:title`, `og:type`, `og:image` ve `og:url` temel özelliklerdir; `og:image` verilen sayfa `og:image:alt` de vermelidir ve bu alan altyazı değil, görselde ne olduğunun tarifidir ([ogp.me](https://ogp.me/), İngilizce). X kartlarının görsel sınırlarını X'in geliştirici belgelerinden kontrol et. Sayfanın diğer yapısal verisi için `pazarlama:yapisal-veri`, denetim için `pazarlama:seo-denetimi`.

### Dinamik OG görselleri

Blog yazıları, ürün sayfaları veya kullanıcı profilleri gibi dinamik içerikli sayfalar için OG görselini programla üret:

- **Vercel OG** (`@vercel/og`; Next.js App Router'da `next/og` olarak hazır gelir): JSX ile görsel üretir. Vercel'in belgesine göre önerilen ölçü 1200 × 630; yalnız `ttf`, `otf` ve `woff` yazı tipleri, yalnız flexbox ve CSS'in bir alt kümesi desteklenir; JSX, CSS, yazı tipleri ve görseller dâhil paket en fazla 500 KB olabilir ([Vercel: OG Image Generation](https://vercel.com/docs/og-image-generation), İngilizce).
- **Satori:** HTML/CSS'i SVG'ye çevirir (Vercel OG'nin altında çalışır).
- **Cloudinary:** şablon görsellerin üstüne adres (URL) ile yazı katmanı.

**Türkçe için:** Kodla üretilen OG görselinde Türkçe harfleri içeren bir yazı tipini açıkça yükle ve "İ, ı, Ğ, Ş" içeren bir başlıkla test et; yazı tipi bu harfleri içermiyorsa harfler eksik veya başka yazı tipiyle çizilir.

**Programatik SEO için en iyisi:** her sayfa için şablon + dinamik veriyle özgün OG görseli üret (`pazarlama:programatik-seo`).

---

## Gerçek kişiler, telif ve marka

Görselde hukuki risk çoğunlukla burada doğar. Kısa özet (hukuki tavsiye değildir):

- **Tanınabilir kişiler kişisel veridir.** Kimliği belirli veya belirlenebilir birinin fotoğrafı veya tanınabilir görüntüsü KVKK kapsamında kişisel veridir. Müşteriyi, çalışanı veya etkinlik katılımcısını görselde kullanmadan önce aydınlat, bu belirli kullanım için ayrı açık rıza al ve ispatlanabilir biçimde sakla: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` bölüm 3 (müşteri verisini habersiz reklamda kullanmak Kurul kararlarında cezalandırıldı ve bu kullanım için meşru menfaati yeterli bulan bir karar yok; kalan soru `references/teyit-gerekenler.md`, "Müşteri adı, fotoğrafı ve yorumunun reklamda kullanılmasında hukuki sebep"). Bir kişinin fotoğrafını yurt dışındaki bir yapay zekâ aracına yüklemek yurt dışına veri aktarımıdır ve aktarım kuralları uygulanır (aynı dosya, bölüm 7).
- **Gerçek kişiyi taklit etme.** Ünlü veya tanınan birine benzeyen yapay zekâ görselini reklamda kullanma; kişinin adını istemde kullanma. Gerçek bir kişinin yapay zekâ ile üretilmiş dijital kopyasıyla ürünü kullanıyor veya tavsiye ediyor izlenimi vermek, kişi ünlü olmasa da açıkça yasaktır; benzer görünüşlü içerik de kişinin ürünle ilişkisi varmış izlenimini verdiği ölçüde kişilik hakkı ve reklam kurallarına takılır: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` bölüm 13 ve 14.
- **Gerçek dışı görseli gerçek gibi sunma.** Yapay zekâ ile üretilmiş bir kullanıcıyı gerçek müşteri, üretilmiş bir "önce/sonra"yı gerçek sonuç gibi gösterme; ürünü olduğundan farklı gösterme. Reklam iddiaları ve yanıltmama: `references/reklam-ve-etkileyici.md`. Sağlık, kozmetik, gıda takviyesi, finans gibi düzenlenmiş alanlarda önce/sonra ve sonuç görselleri ayrıca kısıtlı olabilir; yayından önce mevzuat skill'ine ve bir hukukçuya danış. Reklamda insandan ayırt edilemeyen yapay zekâ karakteri kullanıyorsan veya yapay zekâ tüketicinin kararını önemli ölçüde etkileyecek biçimde kullanılıyorsa bunu açık ve görünür biçimde belirt (ör. "Yapay zekâ ile oluşturulmuştur"): `references/reklam-ve-etkileyici.md` bölüm 13. Platformların kendi yapay zekâ içerik etiketleme kurallarını da sayfalarından kontrol et.
- **Görseldeki fiyat ve indirim.** Görselde "%30 indirim" veya üstü çizili fiyat varsa indirimli satış kuralları görsel için de geçerlidir: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`.
- **Telif.** Başkasının fotoğrafını, çizimini veya tasarımını izinsiz kullanma; internette bulunması serbest olduğu anlamına gelmez. Kullanım izni yazılı olmalı ve hangi hakların, hangi mecralarda verildiğini saymalı; tasarımcı veya ajansla çalışırken haklar sözleşmeyle devralınır: `pazarlama:pazarlama-mevzuati` → `references/telif-ve-marka.md`. Başka bir esere dayanan ve ondan bağımsız olmayan bir görsel "işlenme eser"dir ve işleme hakkı eser sahibine aittir; reklamda başka bir reklamın görsel sunumunu yanıltıcı biçimde taklit etmek de yasaktır (`references/telif-ve-marka.md` bölüm 7). Yapay zekâ ile üretilen görselin Türkiye'de telif koruması alıp almadığı ve üslup taklidinin hangi noktada işleme sayılacağı ise belirsizdir; bu sorular teyit listesinde (`references/teyit-gerekenler.md`, "Yapay zekâ çıktılarının telif durumu" ve "Telif ve marka hakları (FSEK/SMK)"). Önemli bir kampanyada veya logoda bir hukukçuya danış. Araçların çıktı üzerindeki kullanım haklarını ve ticari kullanım koşullarını aracın kendi kullanım şartlarından oku.
- **Başkasının markası.** Görselde başka bir markanın logosu, ambalajı veya ürünü öne çıkıyorsa (ör. yapay zekânın sahneye kendiliğinden koyduğu tanınmış bir logo) kullanmadan önce temizle. Rakip markayı anan karşılaştırmalı görseller için `references/reklam-ve-etkileyici.md` ("Karşılaştırmalı reklam") ve `pazarlama:karsilastirma-sayfalari`.

---

## Sık hatalar

1. **Ürün arayüzü için yapay zekâ kullanmak:** modeller arayüz uydurur; gerçek ekran görüntüsü al
2. **Satılan ürünü yapay zekâ ile değiştirmek:** renk, ölçü veya ayrıntı farkı iade ve olumsuz yorum getirir
3. **Türkçe yazıyı modele yazdırmak:** ğ, ş, ı, İ bozulur; yazısız üret, yazıyı katman olarak ekle
4. **Türkçe harf içermeyen yazı tipi:** başlık yamalı görünür; deneme cümlesiyle test et
5. **Optimizasyonu atlamak:** optimize edilmemiş görseller yavaş sayfaların yaygın nedenidir; kapak görseli çoğu zaman LCP öğesidir
6. **OG görseli olmaması:** paylaşılan bağlantı, WhatsApp dâhil, bozuk görünür
7. **Yanlış en-boy oranı:** üretmeden önce platform ölçülerini kontrol et
8. **Stil yönü vermeden üretmek:** "photorealistic", "flat illustration", "3D render" sonucu baştan değiştirir
9. **Tutarsız marka görselleri:** tutarlılık için Flux çoklu başvuru veya tasarım şablonları kullan
10. **Açılış sayfalarında devasa görseller:** sıkıştır, küçült, geç yükle
11. **İzinsiz kişi, stok yüzü müşteri gibi sunma veya lisansı okunmamış görsel:** yukarıdaki "Gerçek kişiler, telif ve marka"

---

## Bu işe özel sorular

1. Ne tür bir görsel gerekiyor? (Blog kapağı, sosyal medya grafiği, maket, banner, marka varlığı)
2. Nerede kullanılacak? (Ölçüleri bu belirler)
3. Görselde yazı olacak mı, hangi dilde?
4. Eşleşmesi gereken marka varlıkları var mı? (Renkler, yazı tipleri, logo, stil rehberi)
5. Tek seferlik mi, tekrar kullanılacak bir şablon mu?
6. Görselde gerçek bir kişi, müşteri yorumu veya başka bir marka olacak mı? Varsa izinler hazır mı?
7. Hangi görsel üretim araçlarının API anahtarı var?
8. Web performansı için optimize edilmesi gerekiyor mu?

---

## İlgili skill'ler

| Skill | Ne için |
|---|---|
| `pazarlama:reklam-kreatifi` | Ücretli reklam görseli, platform reklam ölçüleri, ölçekli reklam üretimi, üretken araçların ayrıntısı |
| `pazarlama:video` | Yapay zekâ ile video ve kodla video |
| `pazarlama:sosyal-medya` | Ne paylaşılacağı, içerik stratejisi, carousel tasarım kuralları |
| `pazarlama:pazaryeri-listeleme` | Trendyol, Hepsiburada, Amazon.com.tr ve diğer pazaryerlerinde ürün görseli kuralları |
| `pazarlama:donusum-optimizasyonu` | Açılış sayfalarında görsel yerleşimi ve dönüşüm |
| `pazarlama:seo-denetimi` | Görsel SEO (alt metin, dosya adı, geç yükleme) |
| `pazarlama:yapisal-veri` | Ürün ve makale yapısal verisindeki görseller |
| `pazarlama:uygulama-magazasi` | App Store ve Google Play ekran görüntüsü kuralları |
| `pazarlama:dizin-kayitlari` | Product Hunt galerisi ve rehber listesi görselleri |
| `pazarlama:pazarlama-mevzuati` | Kişisel veri, reklam, indirim görseli, telif ve marka (`references/telif-ve-marka.md`) |

**[designskills](https://github.com/zstvns/design-skills) kütüphanesi kuruluysa** (İngilizce, ayrı bir paket) görsel işi oraya devret:

- **collateral-design:** markanın görsel sisteminden OG görselleri, küçük resimler ve sosyal medya grafikleri
- **art-direction:** görsel üretmeden önce fotoğraf, çizim ve simge stilini belirlemek
- **logo-design:** logo tasarlamak veya eleştirmek

## Uyarlama notları

Evrensel bölümler (başlamadan önce, yol seçimi, yapay zekâ ile üretim, model seçimi, istem temelleri, tasarım araçları, görsel akışları, marka varlıkları, optimizasyon, OG görselleri, sık hatalar, sorular, ilgili skill'ler) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` (Hitap, Müşteri dili, Satış kanalları, Yasal hazırlık), marka dosyaları `.agents/marka.md` / `.agents/tasarim.md` oldu. Türkiye için eklendi: "Hangi skill neyi yapar" tablosu, yol tablosuna gerçek çekim satırı ve ürünü yapay zekâ ile değiştirmeme uyarısı, resmî belgelerle "Türkçe desteği" tablosu (Gemini, Ideogram, Flux, GPT Image, Recraft), "Türkçe yazılı görseller" bölümü ve `references/turkce-metinli-gorseller.md`, e-ticaret ürün görselleri bölümü (pazaryeri kuralları `pazaryeri-listeleme`'ye yönlendirildi), "Stok fotoğraf ve lisans" bölümü (Unsplash ve Pexels lisans sayfalarıyla), "Gerçek kişiler, telif ve marka" bölümü (yalnız `pazarlama-mevzuati` bağlantılarıyla), ekran görüntüsünde kişisel veri, EXIF/konum notu, WhatsApp önizlemesi, `og:image:alt`. Değiştirilenler: model tablosu ve OpenAI kapatma takvimi "orijinal pakete göre (2026-11-19)" işaretlendi, `reklam-kreatifi/references/uretken-araclar.md` ile tutarlı tutuldu; OpenAI belge adresi yönlendirilen güncel adrese göre düzeltildi; "When to Use Which" karar ağacı satır sınırı için özet bırakılıp referansa taşındı; Stable Diffusion lisans eşiği resmî sayfayla doğrulandı; LinkedIn şirket kapağı ölçüsü güncel resmî sayfaya göre düzeltildi (1512 × 256); LinkedIn kişisel, GitHub ve Google Play ölçüleri resmî sayfalarla doğrulandı, X, Product Hunt ve G2 ölçüleri "orijinal pakete göre" işaretlendi; sosyal medya ölçüleri "orijinal pakete göre" işaretlenip `sosyal-medya` ve `reklam-kreatifi` dosyalarına yönlendirildi; Vercel OG sınırları resmî belgeyle eklendi; Windows ekran görüntüsü aracı eklendi; "yoursite.com" yerine `example.com`. Product Hunt ve G2 global kaynak olarak korundu. Referans adı: `ai-image-prompting` → `yapay-zeka-gorsel-istemleri`. İstem örnekleri İngilizce bırakıldı. `evals/` taşınmadı.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — image v2.0.8 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
