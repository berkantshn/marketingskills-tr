# Yapay Zekâ Görsel İstemi Rehberi

Yapay zekâ görsel modelleri (Gemini görsel, Flux, Ideogram, GPT Image, Midjourney) için etkili istem (prompt) yazma.

İstem örnekleri orijinal paketteki hâliyle İngilizce bırakıldı. Türkiye'ye özgü bir sahne istiyorsan Türkçe istemi de dene ve sonuçları karşılaştır. Görselin içinde Türkçe yazı olacaksa yazıyı modele yazdırma; görseli yazısız üret, yazıyı sonradan katman olarak ekle: [turkce-metinli-gorseller.md](turkce-metinli-gorseller.md).

Model adları, sürümler ve özellikler **orijinal pakete göredir** (2026-11-19'da satıcı belgelerinden kontrol edildi). Araçların Türkçe desteğiyle ilgili resmî belgeler SKILL.md'deki "Türkçe desteği" tablosunda; araçların reklam kullanımı ve fiyat yapısı `pazarlama:reklam-kreatifi` → `references/uretken-araclar.md` içinde.

---

## Hangi durumda hangisi? (karar ağacı)

Bunlar karşılaştırılacak seçeneklerdir, sıralama değil. Aynı brifi iki-üç araçta dene ve çıktıya bakarak karar ver.

```
Görselde yazı/başlık gerekiyor mu?
├── Evet, Türkçe → görseli yazısız üret, yazıyı Canva/Figma'da veya kodla ekle
├── Evet, kısa İngilizce veya marka adı → Ideogram, Gemini görsel, GPT Image, Recraft gibi seçenekler
└── Hayır ↓

Birçok görselde ürün/marka tutarlılığı gerekiyor mu?
├── Evet → Flux ve Gemini görsel (çoklu başvuru), Recraft (marka stilleri) gibi seçenekler
└── Hayır ↓

Var olan bir görseli yerinde düzenlemek mi gerekiyor?
├── Evet → Gemini görsel, Flux, GPT Image gibi seçenekler
└── Hayır ↓

Vektör / çizim tarzı marka varlığı mı gerekiyor?
├── Evet → Recraft (SVG çıktı), Midjourney (stilize raster) gibi seçenekler
└── Hayır ↓

Sanat yönetimli, çok cilalı görsel mi gerekiyor?
├── Evet → Flux, Midjourney gibi seçenekler
└── Hayır ↓

Düşük maliyetle çok sayıda görsel mi gerekiyor?
└── Flux'ın Klein kademesi, Gemini'nin Lite görsel modeli, Stable Diffusion (kendi sunucunda) gibi seçenekler
```

---

## İstem yapısı

Güçlü bir görsel istemi şu formülü izler:

```
[Subject] + [Setting/context] + [Visual style] + [Lighting] + [Composition] + [Technical specs]
```

Yani: konu + ortam/bağlam + görsel stil + ışık + kompozisyon + teknik ayrıntı.

### Kullanım alanına göre örnek istemler

**Blog kapağı: SaaS ürünü**
```
A clean workspace with a laptop displaying a colorful analytics dashboard,
minimalist desk with a coffee cup and notebook,
bright natural window lighting from the right,
shallow depth of field, commercial photography style,
1200x630, high resolution, no text
```
Ekrandaki arayüz uydurma olur; ürününü göstermek istiyorsan ekranı boş bırakıp gerçek ekran görüntüsünü sonradan yerleştir.

**Sosyal medya grafiği: duyuru**
```
Abstract flowing gradient in deep purple and electric blue,
geometric shapes forming a network pattern,
dramatic rim lighting on edges,
modern tech aesthetic, clean and minimal,
1080x1350, vibrant colors, empty space in the center for a headline, no text
```
Duyuru başlığını ("Yeni özellik: Toplu fatura") tasarım aracında ekle.

**E-ticaret yaşam tarzı sahnesi (Türkiye bağlamı)**
```
A handmade copper Turkish coffee set on a wooden table by a sunny window,
steam rising from a small cup, soft morning light,
warm editorial photography, shallow depth of field,
4:5 aspect ratio, no text, no logos
```
Satılan ürünün kendisi bu sahnede gerçek fotoğraftan başvuru görseli olarak verilmeli; yalnız istemle üretilen bir set senin ürünün değildir.

**Ürün kullanım sahnesi**
```
A person in a modern office smiling while looking at a tablet,
the tablet screen is blank and facing away from the camera,
warm candid photography, natural lighting,
medium shot, shallow depth of field, editorial style
```
Üretilmiş kişiyi gerçek müşteri gibi sunma (SKILL.md, "Gerçek kişiler, telif ve marka").

**Mobil uygulama duyurusu**
```
A smartphone held in one hand against a soft pastel background,
the screen is plain white for a later screenshot overlay,
studio lighting, centered composition, 9:16 aspect ratio, no text
```
Ekrana gerçek, Türkçe arayüzlü ekran görüntüsünü sonradan yerleştir.

**Profil bannerı: kurumsal**
```
Wide panoramic abstract background in navy blue and teal,
subtle geometric grid pattern with soft gradient,
clean corporate aesthetic, muted lighting,
1584x396, no text, space for logo overlay on left third
```

**Rehber listesi: Product Hunt (global lansman sitesi)**
```
Product screenshot on a clean gradient background,
soft shadow underneath, slight 3D perspective tilt,
modern SaaS product presentation style,
1270x760, bright and professional
```
Burada ekran görüntüsü gerçek olmalı; model yalnız arka planı ve sunumu üretir.

---

## Stil anahtar kelimeleri

### Fotoğraf gerçekliği
- "commercial photography" (ticari fotoğraf)
- "shot on Canon EOS R5" (belirli bir kamera hissi)
- "editorial style" (dergi/editoryal)
- "natural lighting" (doğal ışık)
- "shallow depth of field" (sığ alan derinliği, arka plan bulanık)

### Sade/kurumsal
- "clean modern aesthetic"
- "minimal design"
- "professional corporate style"
- "bright and airy" (aydınlık ve ferah)
- "white background"

### Çizim
- "flat vector illustration" (düz vektör çizim)
- "isometric 3D render" (izometrik 3B)
- "hand-drawn sketch style" (el çizimi)
- "watercolor illustration" (suluboya)
- "line art" (çizgi çizim)

### Soyut/marka
- "flowing gradient" (akışkan renk geçişi)
- "geometric pattern"
- "abstract data visualization"
- "particle effects"
- "holographic iridescent" (yanardöner)

### Teknoloji/SaaS
- "dark mode UI aesthetic"
- "neon accent lighting"
- "glassmorphism" (buzlu cam etkisi)
- "futuristic minimal"
- "developer-focused"

---

## Işık anahtar kelimeleri

| Terim | Etkisi | En uygun olduğu iş |
|------|--------|----------|
| **Natural light** (doğal ışık) | Sıcak, doğal his | Yaşam tarzı, editoryal |
| **Studio lighting** (stüdyo ışığı) | Eşit, kontrollü | Ürün çekimleri |
| **Rim lighting** (kenar ışığı) | Kenarlarda parlama, dramatik | Kapak görselleri, soyut |
| **Soft directional** (yumuşak yönlü) | Hafif gölgeler, derinlik | Blog başlıkları |
| **Volumetric** (hacimsel) | Işık huzmeleri, atmosferik | Dramatik, sinematik |
| **Flat/even** (düz/eşit) | Gölgesiz, temiz | Simgeler, şemalar |
| **Golden hour** (altın saat) | Sıcak turuncu tonlar | Yaşam tarzı, dış mekân |
| **High key** | Aydınlık, az gölge | Sade, kurumsal |

---

## Kompozisyon anahtar kelimeleri

| Terim | Etkisi | En uygun olduğu iş |
|------|--------|----------|
| **Rule of thirds** (üçte bir kuralı) | Konu merkez dışında | Editoryal, yaşam tarzı |
| **Centered** (ortalanmış) | Konu ortada | Ürün çekimleri, simgeler |
| **Wide/panoramic** (geniş) | Geniş görüş | Bannerlar, başlıklar |
| **Close-up/macro** (yakın çekim) | Ayrıntıya odak | Doku, ürün ayrıntısı |
| **Bird's eye/overhead** (kuşbakışı) | Yukarıdan görünüm | Masa düzenleri, flat lay |
| **Negative space** (boş alan) | Yazı katmanına yer | Blog başlıkları, bannerlar, Türkçe başlık eklenecek görseller |
| **Symmetrical** (simetrik) | Dengeli, resmî | Kurumsal, lüks |

Türkçe başlık ekleyeceğin her görselde boş alanı istemde açıkça iste: "empty space on the left third for a headline, no text".

---

## Modele özel ipuçları (orijinal pakete göre)

### Gemini görsel (Google)

- Pazarlama görselleri için genel amaçlı bir seçenek
- **Görsel düzenlemeyi** destekler: var olan görseli yükle, değişikliği tarif et
- Görsel içinde yazı çizer; kısa başlıklarla sınırlı tut. Google'ın belgesindeki "en iyi performans" dil listesinde Türkçe yok; Türkçe yazıyı katman olarak ekle
- En iyi çıktı için "high resolution" belirt
- Ayrıntılı, betimleyici istemlerle iyi çalışır
- Gemini API üzerinden çağrılır; tek istekte en fazla 14 başvuru görseli alır
- Google'ın belgesine göre üretilen bütün görsellere SynthID filigranı eklenir ([Gemini görsel üretimi](https://aistudio.google.com/docs/image-generation), İngilizce)

### Flux (Black Forest Labs)

- Seçilmesinin ana nedeni **çoklu başvuru görseli**: ürün ekran görüntülerini, marka varlıklarını veya stil başvurularını yükle (FLUX 3 Image'da en fazla on)
- Bir görsel setinde **marka tutarlılığı** için uygun
- Son varlıklar için FLUX 3 Image, taslaklar için bir Klein kademesi. FLUX.2 [dev] yalnız yerel ve ticari olmayan kullanım için açık ağırlıklı; pazarlama görselinde kullanma
- Klein kademeleri yüksek hacimli toplu işlerde düşük maliyetli seçenek ([BFL fiyatlandırma](https://docs.bfl.ai/quick_start/pricing), İngilizce)
- Başvuru görselleriyle stil aktarımı, istemdeki stil kelimelerinden daha güçlü
- İstemler diğer modellerden kısa olabilir; işin çoğunu başvurular yapar
- BFL'nin FLUX.2 rehberine göre model birden çok dili anlar ve kültürel olarak sahici sonuç için içeriğin kendi dilinde istem önerilir; yazı istiyorsan kelimeleri tırnak içinde ver ([FLUX.2 istem rehberi](https://docs.bfl.ai/guides/prompting_guide_flux2), İngilizce)

### Ideogram

- Ana farkı **güçlü yazı çizimi**
- Görselde başlık, slogan veya marka adı gerektiğinde kullan
- Marka tutarlılığı için stil başvuruları (API ile en fazla 10 görsel)
- "Magic Prompt" ile istemi otomatik zenginleştirir; kapatılmadıkça istemi yeniden yazar, bu yüzden yazıyı tırnak içinde ver ve çıktıyı kontrol et
- Güvenilirlik için yazıyı 3-5 kelimeyle sınırla
- Ideogram'ın kendi belgesine göre yazı en doğru İngilizcede çıkar, aksanlı harfler yanlış çıkabilir veya hiç çıkmayabilir ([Text and Typography](https://docs.ideogram.ai/using-ideogram/getting-started/prompting-guide/2-prompting-fundamentals/text-and-typography), İngilizce). Türkçe başlık için bile ilk tercih katman olmalı

### GPT Image (OpenAI)

- OpenAI yeni entegrasyonlar için `gpt-image-2.6-sunburst` veya `gpt-image-2.6-flare`'i gösteriyor (2026-11-19'da kontrol edildi). Eski kimlikler kapatma takviminde; birini sabitlemeden önce OpenAI'ın kapatma sayfasına bak
- ChatGPT ile bütünleşik: sohbet ederek görsel üretme
- Ayrıntılı istemleri izlemede iyi
- Yazı çizer; başlığına güvenmeden önce test et. OpenAI'ın belgesindeki Sınırlamalar bölümü modelin kesin yazı yerleşimi ve netliğinde hâlâ zorlanabileceğini söylüyor ([OpenAI görsel üretimi](https://developers.openai.com/api/docs/guides/image-generation), İngilizce)
- İstemi otomatik yeniden yazar; tam istediğinden sapabilir
- ChatGPT arayüzünden hızlı tek seferlik işler için uygun
- API, ChatGPT arayüzünden daha fazla kontrol verir

### Midjourney

- Stilize, sanat yönetimli çıktılarıyla bilinir
- Resmî API yok: Discord veya web arayüzü
- **Ajanla kullanıma uygun değil:** yalnız elle yaratıcı keşif için
- Stil bayrakları: daha az stilize için `--style raw`, en-boy oranı için `--ar 16:9`
- Kesin kontrolden çok sanat yönetiminin önemli olduğu kapak görselleri için uygun
- Yazı çizimi sürümler boyunca gelişti ama yazıya odaklı modellerden daha zor kontrol edilir; güncel sürümün notlarına bak

---

## Sık istem hataları

| Hata | Neden işe yaramaz | Çözüm |
|---------|-------------|-----|
| "A professional image" | Görsel ayrıntı yok | Konu, ortam, stil ve ışığı tarif et |
| Görselde uzun paragraf | Modeller paragraf çizemez | En fazla 3-5 kelime; yazıyı sonradan ekle |
| Görselde Türkçe yazı | ğ, ş, ı, İ düşer veya karışır | "no text" iste, Türkçe yazıyı katman olarak ekle |
| "Make it look good" | Uygulanabilir değil | Stili belirt: "commercial photography, bright" |
| 200 kelimeyi aşan istemler | Model odağını kaybeder | 40-80 kelime, kapsamlı değil belirgin |
| En-boy oranı yok | Rastgele çıktı boyutu | Ölçü veya oranı her zaman belirt |
| "Logo in bottom right" | Yerleşim güvenilmez | Logoyu sonradan ekle |
| "Make it viral" | Görsel bir talimat değil | İstediğin estetiği tarif et |
| Arayüz ekran görüntüsü istemek | Yapay zekâ arayüz uydurur | Gerçek ekran görüntüsü al |
| Gerçek kişi veya marka adı | Kişilik hakkı ve marka riski, çoğu araçta içerik filtresi | Genel tarif kullan ("a woman in her thirties") |

---

## Toplu üretim akışı

Tutarlı stilde çok sayıda görsel gerektiğinde (bir blog serisi veya sosyal medya kampanyası gibi):

1. Farklı stil istemleriyle **3-4 deneme görseli üret**
2. Markaya uyuma göre **kazanan stili seç**
3. **Tam istemi** şablon olarak kaydet
4. **Flux çoklu başvurusunu kullan:** kazanan görseli stil başvurusu olarak yükle
5. Aynı stil, farklı konularla **toplu üret**
6. **Sonradan işle:** Türkçe yazı katmanlarını, logoları ekle, platform ölçülerine kırp

---

## En-boy oranları hızlı başvurusu

Ölçüler orijinal pakete göredir; LinkedIn ve GitHub değerleri resmî sayfalarla SKILL.md'deki "Profil ve liste kapakları" tablosunda. Yüklemeden önce platformun güncel sayfasını kontrol et.

| Kullanım | Oran | Piksel | Not |
|----------|-------|--------|-------|
| Blog kapağı / OG görseli | 1.91:1 | 1200 × 630 | Web'de yaygın standart |
| Tam genişlik kapak | 16:9 | 1920 × 1080 | Site başlıkları |
| Instagram akışı | 1:1 | 1080 × 1080 | Kare |
| Instagram akışı (dikey) | 4:5 | 1080 × 1350 | Ekranda daha çok yer |
| Hikâye / Reels | 9:16 | 1080 × 1920 | Dikey tam ekran |
| LinkedIn kişisel kapak | 4:1 | 1584 × 396 | Kişisel profil |
| X başlık görseli | 3:1 | 1500 × 500 | Profil bannerı |
| Product Hunt galerisi | 5:3 | 1270 × 760 | Lansman sayfası (global) |
| GitHub sosyal önizleme | 2:1 | 1280 × 640 | Depo bağlantı kartı |

---

## Maliyet optimizasyonu

Fiyatlar dolar cinsindendir ve kurla değişir; bütçe çıkarmadan önce satıcının fiyat sayfasına bak.

- **Önce düşük kalitede yinele:** taslak için bir Klein kademesi veya Gemini'nin düşük maliyetli modeli, son hâl için üst kademe (FLUX.2 [dev] yalnız yerel ve ticari olmayan denemeler içindir)
- **Uzun istem yerine başvuru görseli kullan:** Flux çoklu başvurusu daha az denemeyle daha tutarlı sonuç verir
- **Benzer istekleri topla:** bütün blog kapaklarını aynı oturumda, aynı stille üret
- **Önbelleğe al ve yeniden kullan:** soyut arka planlar, desenler ve dokular birçok görselde kullanılabilir
- **Yeniden üretmek yerine sonradan işle:** kırpma, yazı katmanı ve renk ayarını yeni görsel üretmek yerine kodla veya tasarım aracında yap
