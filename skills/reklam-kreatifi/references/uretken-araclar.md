# Reklam Kreatifi İçin Üretken Yapay Zekâ Araçları

Reklam görsellerini ölçekte üretmek için yapay zekâ görsel üreticileri, video üreticileri, ses araçları ve kodla video çerçeveleri.

**Bu dosyadaki bilgiler nasıl okunmalı?** Model adları, sürümler, klip süreleri ve fiyat yapıları **orijinal pakete göredir**; orijinal paket bunları satıcıların belgelerinden **2026-11-19**'da kontrol etti, bu uyarlamada yeniden doğrulanmadı. Bu alanda araçlar birkaç ayda bir değişir: bir model kimliğini sabitlemeden veya bütçe çıkarmadan önce satır içindeki resmî bağlantıya bak. **Türkçe desteği** yalnız satıcının resmî sayfasında doğrulanabildiği yerde yazıldı (kontrol: 2026-11-30); yazmayan araçlarda Türkçeyi kendi dil listesinden kontrol et. Fiyatlar dolar cinsindendir ve kurla değişir; burada tutar verilmedi.

---

## Hangi ihtiyaçta hangi araç kategorisi?

| İhtiyaç | Araç kategorisi | Seçenekler (sıralama değil) |
|---|---|---|
| Statik reklam görselleri (banner, sosyal) | Görsel üretimi | GPT Image, Gemini görsel, Flux, Ideogram |
| Üstünde yazı olan reklam görselleri | Görsel üretimi (yazı yazabilen) | Ideogram, Gemini görsel, Recraft |
| Kısa video reklamlar (6-30 sn) | Video üretimi | Veo, Kling, Runway, Seedance |
| Dış sesli video reklamlar | Video üretimi + ses | Veo (yerleşik ses) veya Runway + ElevenLabs |
| Reklam için seslendirme | Ses üretimi | ElevenLabs, OpenAI metinden sese, Cartesia, Google Cloud TTS, Amazon Polly |
| Çok dilli reklam sürümleri | Ses üretimi | ElevenLabs, Cartesia |
| Marka sesinin klonlanması | Ses üretimi | ElevenLabs, Resemble AI |
| Ürün maketleri ve varyasyonları | Görsel üretimi + başvuru görselleri | Flux (çoklu başvuru görseli) |
| Ölçekte şablonlu video reklamlar | Kodla video | Remotion, Hyperframes |
| Kişiselleştirilmiş video (ad, veri) | Kodla video | Remotion, Hyperframes |
| Markayla tutarlı varyasyonlar | Görsel üretimi + stil başvuruları | Flux, Ideogram, Gemini görsel |

**Türkçe yazı ve ses için genel kural:** görsel modelleri görselin içine yazılan Türkçe harfleri (ğ, ş, ı, İ) bozabilir, video modelleri Türkçe konuşmayı doğal seslendirmeyebilir. Her çıktıyı harf harf ve kulakla kontrol et; görsel içi yazı bozuluyorsa yazıyı sonradan katman olarak ekle (kodla video veya tasarım aracı). Altyazı ve büyük harf kuralları: [dikey-video-ozellikleri.md](dikey-video-ozellikleri.md).

**Telif, kişilik hakkı ve gerçek kişi:** üretilen görselde veya seste gerçek bir kişiyi (ünlü, müşteri, çalışan) izinsiz canlandırma; bir başka markanın logosunu, ambalajını veya ürününü ürettirme. Yapay zekâyla üretilmiş bir sahneyi gerçek ürün kanıtı veya gerçek müşteri deneyimi gibi sunma. Türkiye'de insandan ayırt edilemeyen yapay zekâ karakterlerinde ve tüketicinin kararını önemli ölçüde etkileyen yapay zekâ kullanımında bunun açıkça belirtilmesi zorunlu; gerçek bir kişinin dijital kopyasıyla ürünü kullanıyor veya tavsiye ediyor izlenimi vermek yasak (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` bölüm 13 ve 14; hukuki tavsiye değildir). Ses veya yüz klonlamayı özel nitelikli veri gibi ele al ve kişinin bu amaç için ayrı, yazılı açık rızasını al (`references/kvkk.md` bölüm 11). Yapay zekâ çıktısının telif durumu hâlâ belirsiz; logo ve ana kampanya görseli gibi önemli varlıklarda insan katkısını belgele (`references/telif-ve-marka.md` bölüm 7). Platformların yapay zekâ içerik etiketleme kurallarını yayından önce kontrol et.

---

## Görsel üretimi

### Gemini görsel ("Nano Banana", Google)

Google'ın Gemini API üzerinden sunulan görsel üretim modelleri.

**Uygun olduğu işler:** reklam görselleri, ürün görselleri, kısa yazılı görseller, var olan görsellerin düzenlenmesi
**API:** Gemini API (Google AI Studio, Vertex AI)
**Fiyat:** görsel başına, model kademesine ve çözünürlüğe göre ([fiyatlandırma](https://ai.google.dev/gemini-api/docs/pricing), İngilizce)

**Belgelerin anlattıkları (orijinal pakete göre):**
- Görsel içinde yazı (logo, başlık)
- Görsel düzenleme: var olan bir görseli istemle değiştirme
- Tek istekte en fazla 14 başvuru görseli
- Düşük maliyetli Lite modelden Pro'ya birkaç kademe

**Reklam kreatifinde kullanımı:** metin tarifinden sosyal medya reklam görseli; ürün maketi varyasyonları; var olan reklam görsellerini düzenleme (arka plan değiştirme, renk değiştirme); başlığı içine gömülü görseller (Türkçe harfleri kontrol et).

**Çağırırken:** orijinal pakete göre Google'ın belgeleri görsel üretimi için artık Interactions API'yi (`POST /v1beta/interactions`) gösteriyor ve `gemini-2.5-flash-image` modelini eski model olarak işaretliyor. Buraya sabitlenmiş bir örnek yerine güncel isteği ve model kimliğini belgeden kopyala.

**Belgeler:** [Gemini görsel üretimi](https://ai.google.dev/gemini-api/docs/image-generation) (İngilizce)

---

### Flux (Black Forest Labs)

BFL'nin kendi API'si, Replicate ve fal.ai üzerinden erişilen görsel modelleri.

**Uygun olduğu işler:** fotoğraf gerçekliğinde görseller, markayla tutarlı varyasyonlar, çoklu başvurulu üretim
**API:** BFL API, Replicate, fal.ai
**Fiyat:** orijinal pakete göre FLUX 3 Image çözünürlüğe göre görsel başına, FLUX.2 megapiksel başına ([fiyatlandırma](https://docs.bfl.ai/quick_start/pricing), İngilizce)

**Model dizisi (orijinal pakete göre):**

| Model | Nedir? |
|-------|------------|
| FLUX 3 Image | Güncel aile; en fazla on başvuru görseli alır |
| FLUX 3 Image Klein | Güncel ailenin düşük maliyetli kademesi |
| FLUX.2 [pro], [max], [flex], [klein] | Önceki aile, hâlâ destekleniyor |
| FLUX.2 [dev] | Yerel ve ticari olmayan kullanım için açık ağırlıklar; barındırılan API yok |

**Belgelerin anlattıkları (orijinal pakete göre):** reklamlar arasında tutarlı kimlik için çoklu başvuru görseli; aynı ürünün farklı bağlamlarda tutarlı görünmesi; başvuru görsellerinden stil aktarımı.

**Reklam kreatifinde kullanımı:** tutarlı ürün/kişi kimliğiyle 50'den fazla varyasyon; bağlam içinde ürün görselleri (uygulamanın farklı cihazlarda görünümü); başvuru görselleriyle marka varlıklarına stil eşleştirme; hızlı A/B görsel varyasyonları. **FLUX.2 [dev]** ticari olmayan kullanım içindir; reklamda kullanma.

**Belgeler:** [BFL API](https://docs.bfl.ai/), [Replicate Flux](https://replicate.com/black-forest-labs) (İngilizce)

---

### Ideogram

Görsel içindeki yazıya ve tipografiye odaklanan görsel modelleri.

**Uygun olduğu işler:** yazılı banner'lar, markalı grafikler, başlıklı sosyal reklam görselleri
**API:** Ideogram API, Runware
**Fiyat:** görsel başına, model ve kalite kademesine göre ([fiyatlandırma](https://ideogram.ai/pricing/?pricing_tab=api), İngilizce)

**Belgelerin anlattıkları (orijinal pakete göre):**
- Belirtilen odak: görseldeki yazı ve tipografi
- Stil başvuruları (API ile en fazla 10 görsel), stil hazır ayarları ve renk paletleri
- Kapatılmadıkça istemi otomatik yeniden yazan Magic Prompt (Türkçe başlığın değişmemesi için başlığı tırnak içinde ver ve çıktıyı kontrol et)
- 4.x modeller güncel; 3.0 hâlâ kullanılabilir

**Reklam kreatifinde kullanımı:** başlığı doğrudan görselin içinde olan banner'lar; markalı yazı katmanlı sosyal medya grafikleri; tutarlı tipografiyle birden çok tasarım varyasyonu; her yineleme için tasarımcı gerektirmeyen tanıtım malzemeleri.

**Belgeler:** [Ideogram API](https://developer.ideogram.ai/), [Ideogram](https://ideogram.ai/) (İngilizce)

---

### Diğer görsel araçları

| Araç | Uygun olduğu işler | API durumu | Notlar (orijinal pakete göre) |
|------|------|------------|-------|
| **GPT Image** (OpenAI) | Genel görsel üretimi ve düzenleme | Resmî API | DALL-E 2 ve 3, Mayıs 2026'da kapatıldı. Güncel model kimliğini [OpenAI belgelerinden](https://platform.openai.com/docs/guides/image-generation) al (İngilizce) |
| **Recraft** | Vektör (SVG) çıktı ve çizim | Resmî API | Varsayılan model V4.1 |
| **Midjourney** | Stilize, sanat yönetimli görseller | Resmî açık API yok | Discord ve web; resmî olmayan API'ler var ama hesap kapatma riski taşır |
| **Stable Diffusion** | Kendi sunucunda, özelleştirilebilir | Açık ağırlıklar | GPU altyapısı olan ekipler için; model lisansını ticari kullanım için kontrol et |

---

## Video üretimi

Orijinal paket bu bölümdeki modelleri, sınırları ve fiyatları 2026-11-19'da kontrol etti; satıcının kendi belgesi açılmadığında bilginin hangi listeden geldiğini yazdı. Klip uzunluğu planlamadan önce bağlantılara bak. Video modellerinin Türkçe konuşma üretip üretmediği bu uyarlamada doğrulanmadı; Türkçe diyalog veya dış ses gerekiyorsa sessiz video üretip Türkçe sesi aşağıdaki ses araçlarından biriyle eklemek daha denetimlidir.

### Google Veo

Google'ın video üretim modelleri.

**Uygun olduğu işler:** dikey veya yatay, üretilmiş sesli kısa klipler
**API:** Google Cloud (Vertex AI); Runway API gibi üçüncü taraflar da barındırıyor
**Fiyat:** saniye başına, modele göre ([Google Cloud fiyatlandırması](https://cloud.google.com/vertex-ai/generative-ai/pricing), İngilizce)

**Belgelerin anlattıkları (orijinal pakete göre):**
- Veo 3.1 ve Veo 3.1 Fast Google Cloud'da genel kullanımda (`veo-3.1-generate-001`, `veo-3.1-fast-generate-001`)
- 4, 6 veya 8 saniyelik klipler; daha uzun reklamlar birkaç klipten birleştirilir
- 9:16 ve 16:9; 720p ve 1080p, standart modelde ayrıca 4K
- Ses üretimi, metinden videoya, görselden videoya, ilk ve son kare, uzatma, başvuru görselleri
- Gemini API'deki Veo 3.1 önizleme modelleri 22 Ekim 2026'da kapatıldı; Google'ın Gemini API belgeleri artık sesli 3-15 saniyelik klipler üreten Gemini Omni Flash'ı gösteriyor

**Reklam kreatifinde kullanımı:** kısa klipler üretip 15-30 saniyelik reklamlar birleştirmek; TikTok, Reels ve Shorts için dikey video reklamlar; üretilmiş sesli ürün klipleri; aynı istemin farklı stillerde varyasyonları.

**Belgeler:** [Vertex AI'da Veo](https://cloud.google.com/vertex-ai/generative-ai/docs/video/overview), [Gemini API video](https://ai.google.dev/gemini-api/docs/video) (İngilizce)

---

### Kling (Kuaishou)

Ses ve başvuru girdileriyle video üretimi.

**Uygun olduğu işler:** daha uzun tek klipler, görselden videoya, sesli klipler
**API:** Kling'in geliştirici platformu; Runway ve fal.ai gibi üçüncü taraflar da barındırıyor
**Fiyat:** saniye başına, model ve çözünürlüğe göre; çağırdığın sağlayıcıdan kontrol et

**Kontrol edilebilenler** (orijinal pakete göre Runway'in model listesinden; Kling'in kendi geliştirici belgeleri açılmadı):
- Kling 4.0: 720p veya 1080p'de, sesli, 3-30 saniyelik klipler
- Kling 3.0: 4K'ya kadar, 3-15 saniyelik klipler
- Girdi olarak metin, kareler ve görsel veya video başvuruları

**Reklam kreatifinde kullanımı:** daha uzun, tek çekim ürün klipleri; eş zamanlı sesli marka videoları; ürün görsellerini video reklama canlandırmak.

**Belgeler:** [Kling AI geliştirici](https://kling.ai/dev/model/video) (İngilizce)

---

### Runway

Video üretimi ve düzenleme; API'si başka laboratuvarların modellerini de barındırıyor.

**Uygun olduğu işler:** metinden ve görselden videoya, var olan görüntüyü düzenleme, tek API üzerinden birkaç modeli karşılaştırma
**API:** Runway API
**Fiyat:** kredi temelli, modele göre saniye başına ([API fiyatlandırması](https://docs.dev.runwayml.com/guides/pricing/), İngilizce)

**Belgelerin anlattıkları (orijinal pakete göre):**
- Metinden ve görselden videoya Gen-4.5, görselden videoya Gen-4 Turbo, videodan videoya düzenleme için Aleph
- Aynı API üzerinden Veo, Kling ve Seedance dâhil başka laboratuvarların modelleri
- Süre, çözünürlük ve denetim özellikleri modele göre değişir; çekim planlamadan önce model sayfasına bak

**Reklam kreatifinde kullanımı:** bir başvuru karesinden video reklam; var olan görüntüyü marka estetiğine göre yeniden stillemek; aynı brifi tek anahtarla birkaç modelden geçirmek.

**Belgeler:** [Runway API](https://docs.dev.runwayml.com/) (İngilizce)

---

### Seedance (ByteDance)

Sesi ve videoyu birlikte üreten ve birkaç tür başvuru alan ByteDance modelleri.

**Uygun olduğu işler:** tek geçişte üretilen sesli klipler; görsel, video ve ses başvurularıyla yönlendirilen üretim
**API:** BytePlus ModelArk (resmî); Runway, Replicate ve fal.ai gibi üçüncü taraflar da barındırıyor
**Fiyat:** saniye başına, model ve çözünürlüğe göre; çağırdığın sağlayıcıdan kontrol et

**Kontrol edilebilenler (orijinal pakete göre):**
- ByteDance, Seedance 2.0'ı metin, görsel, ses ve video girdi ve başvurularını kabul eden ortak ses-video üretimi olarak tanımlıyor
- Seedance 2.5, BytePlus'ta 2.0'ın yanında listeleniyor; Runway'in listesine göre klip başına en fazla 30 saniye ve 4K'ya kadar çözünürlük
- 2.0 için düşük maliyetli Fast ve Mini kademeleri var

**Reklam kreatifinde kullanımı:** tek geçişte eş zamanlı dış ses ve ses efektli video reklamlar; çoklu başvurulu üretim (ürün görselleri, marka varlıkları, stil başvuruları); düşük maliyetli kademelerle video konseptlerinde hızlı yineleme.

**Belgeler:** [Seedance](https://seed.bytedance.com/en/seedance2_0) (İngilizce)

---

### Higgsfield

Kamera hareketi denetimi etrafında kurulmuş bir video üretim uygulaması.

**Uygun olduğu işler:** fikrin kamera hareketi olduğu sosyal video reklamlar
**Platform:** [higgsfield.ai](https://higgsfield.ai/), web ve mobil. Orijinal pakete göre açık bir API belirtilmiyor; sitesi Claude için bir MCP bağlayıcısı listeliyor

**Sitenin anlattıkları (orijinal pakete göre):**
- Etiket olarak seçilen kamera hareketleri (sabit, elde, yakınlaştırma, kaydırma)
- Var olan bir videonun açısını, ışığını ve kamerasını değiştiren bir düzenleme odası
- Cinema Studio: üretim başına en fazla bir dakika, 4K
- Uygulamanın içinde başka laboratuvarların modelleri

**Reklam kreatifinde kullanımı:** bilinçli kamera hareketli sosyal medya video reklamları; ürün görsellerini dinamik videoya canlandırmak; tek bir çekimin farklı kamera stilleriyle varyasyonları.

---

### Video araçları karşılaştırması (orijinal pakete göre, 2026-11-19)

| Araç | Klip uzunluğu | Ses | API | Uygun olduğu işler |
|------|-------------|-------|-----|------|
| **Veo 3.1** | 4, 6 veya 8 sn | Üretilir | Google Cloud; üçüncü taraflar | Dikey veya yatay, sesli kısa klipler |
| **Kling 4.0** | 3-30 sn (Runway'in listesi) | Dâhil | Kling; üçüncü taraflar | Daha uzun tek klipler |
| **Runway Gen-4.5** | Belgeye bak | Belgeye bak | Resmî | Başvuru karesinden üretim, videodan videoya düzenleme |
| **Seedance 2.5** | En fazla 30 sn (Runway'in listesi) | Videoyla birlikte üretilir | BytePlus; üçüncü taraflar | Çoklu başvurulu üretim |
| **Higgsfield** | En fazla 1 dk (Cinema Studio) | Siteye bak | Belirtilmemiş | Kamera hareketi denetimi |

---

## Ses üretimi

Video reklamlara gerçekçi dış ses eklemek, ürün demolarına anlatım koymak veya kodla üretilen videolara ses üretmek için. Bu araçlar reklam senaryosunu doğal sesli bir ses kaydına çevirir.

### Ses araçları ne zaman gerekir?

Orijinal pakete göre birçok video üreticisi (Veo, Kling, Seedance) artık yerleşik ses içeriyor. Ayrı ses aracını şunlar gerektiğinde kullan:

- **Sessiz videoya dış ses:** sessiz yapay zekâ kliplerine veya kodla üretilen şablonlara ses kaydı eklemek
- **Marka sesi tutarlılığı:** bütün reklamlar için belirli bir sesi klonlamak (yalnız sesin sahibinin izniyle)
- **Türkçe ve çok dilli sürümler:** aynı reklam senaryosu birçok dilde
- **Senaryo yinelemesi:** videoyu yeniden çekmeden dış sesi yeniden kaydetmek
- **Hassas denetim:** tam zamanlama, duygu ve tempo

### Türkçe desteği resmî belgeyle doğrulanan ses araçları (2026-11-30)

| Araç | Türkçe | Kaynak |
|---|---|---|
| **ElevenLabs** | Multilingual v2, v3 ve v4 modellerinin dil listelerinde Türkçe var | [ElevenLabs: modeller](https://elevenlabs.io/docs/models) (İngilizce) |
| **OpenAI metinden sese** | Desteklenen diller arasında Türkçe var | [OpenAI: metinden sese](https://developers.openai.com/api/docs/guides/text-to-speech) (İngilizce) |
| **Cartesia Sonic** | Güncel model `sonic-3.6`, 44 dil; Türkçe listede | [Cartesia: TTS modelleri](https://docs.cartesia.ai/build-with-cartesia/tts-models/latest) (İngilizce) |
| **Gemini metinden sese** | Desteklenen diller tablosunda Türkçe var | [Google AI Studio: konuşma üretimi](https://aistudio.google.com/docs/speech-generation) (İngilizce) |
| **Google Cloud Text-to-Speech** | `tr-TR` sesleri var (Chirp3-HD, Wavenet ve Standard) | [Google Cloud: desteklenen sesler](https://docs.cloud.google.com/text-to-speech/docs/list-voices-and-types) (İngilizce) |
| **Amazon Polly** | `tr-TR`: Filiz (standart) ve Burcu (nöral) | [Amazon Polly: kullanılabilir sesler](https://docs.aws.amazon.com/polly/latest/dg/available-voices.html) (İngilizce) |

Listede olmak doğal okuma garantisi değildir: aynı kısa Türkçe senaryoyu (bir özel ad, bir sayı, bir fiyat ve bir indirim kodu içeren) iki-üç araçta dene ve kulakla seç.

---

### ElevenLabs

Ses üretimi ve ses klonlama platformu.

**Uygun olduğu işler:** dış ses, marka sesi klonlama, çok dilli sürümler
**API:** akış destekli REST API
**Fiyat:** aylık kredili planlar; orijinal pakete göre metinden sese karakter başına yaklaşık 1 kredi ([fiyatlandırma](https://elevenlabs.io/pricing), İngilizce)

**Belgelerin anlattıkları:**
- Türkçe dâhil, v4 modellerinde 90'dan fazla dil; Multilingual v2'de 29 dil ([modeller sayfası](https://elevenlabs.io/docs/models))
- Kısa bir klipten (anında) veya daha uzun kayıtlardan (profesyonel) ses klonlama (orijinal pakete göre)
- Gerçek zamanlı üretim için akış; hazır seslerden oluşan bir ses kütüphanesi (orijinal pakete göre)

**Reklam kreatifinde kullanımı:** video reklamlar için dış ses kayıtları; izinli bir marka sözcüsünün sesini bütün reklam varyasyonlarında kullanmak; tek senaryodan birçok dilde reklam; farklı ses stillerini A/B test etmek (otoriter, samimi, aceleci).

**API örneği:**
```bash
curl -X POST "https://api.elevenlabs.io/v1/text-to-speech/{voice_id}" \
  -H "xi-api-key: $ELEVENLABS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Ay sonu faturaları tek klasörde. On dört gün ücretsiz dene.",
    "model_id": "eleven_multilingual_v2",
    "voice_settings": {"stability": 0.5, "similarity_boost": 0.75}
  }' --output dis-ses.mp3
```

API anahtarını koda yazma; ortam değişkeninde (`.env`) tut. Orijinal pakete göre `eleven_multilingual_v2` API'nin varsayılan modeli; satıcının [modeller sayfası](https://elevenlabs.io/docs/models) kalite için daha yeni `eleven_v4`'ü ve düşük gecikme için `eleven_v4_turbo`'yu listeliyor. Örnekteki "ücretsiz deneme" yalnız gerçekse yazılır.

**Belgeler:** [ElevenLabs API](https://elevenlabs.io/docs/api-reference/text-to-speech/convert) (İngilizce)

---

### OpenAI metinden sese

OpenAI API'deki metinden sese.

**Uygun olduğu işler:** OpenAI API'yi zaten kullanıyorsan hızlı dış ses ve taslaklar
**API:** OpenAI API (GPT modelleriyle aynı SDK)
**Fiyat:** [OpenAI fiyatlandırması](https://platform.openai.com/docs/pricing) (İngilizce)

**Belgelerin anlattıkları:**
- Desteklenen diller arasında Türkçe ([metinden sese rehberi](https://developers.openai.com/api/docs/guides/text-to-speech))
- **Kapanış tarihi:** `tts-1`, `tts-1-hd` ve `gpt-4o-mini-tts` 6 Ocak 2027'de kapanıyor (aynı sayfa). Bunların üzerine kurmadan önce rehberde yerine geçen modele bak.
- Orijinal pakete göre: hazır sesler (rehber 13 tane sayıyor), konuşmacının onay kaydı ve eşleşen bir örnekle oluşturulan özel sesler, gerçek zamanlı akış

**Reklam kreatifinde kullanımı:** taslak ve test sürümleri için hızlı dış ses; yüksek hacimli anlatım; klonlanmış bir sese yatırım yapmadan önce reklam sesinin ön denemesi.

---

### Cartesia Sonic

Gerçek zamanlı uygulamalar için kurulmuş ses üretimi.

**Uygun olduğu işler:** gerçek zamanlı ve etkileşimli ses, akış
**API:** REST + WebSocket akışı
**Fiyat:** ücretsiz kademe ve kredili ücretli planlar ([fiyatlandırma](https://cartesia.ai/pricing), İngilizce)

**Belgelerin anlattıkları:**
- Güncel model `sonic-3.6`, Türkçe dâhil 44 dil ([Cartesia: TTS modelleri](https://docs.cartesia.ai/build-with-cartesia/tts-models/latest))
- Orijinal pakete göre: anında ve profesyonel ses klonlama, işaretleme etiketi olmadan metnin duygusal bağlamını izleyen tempo ve tonlama, gerçek zamanlı akış API'si

**Reklam kreatifinde kullanımı:** kreatif yineleme sırasında gerçek zamanlı reklam önizlemesi; dinamik anlatımlı etkileşimli demo videoları; klonlanmış marka sesiyle dış ses.

---

### Voicebox (açık kaynak)

Kendi bilgisayarında çalışan, arkasında birkaç açık metinden sese motoru olan ücretsiz bir ses sentezi stüdyosu.

**Uygun olduğu işler:** karakter başına maliyetsiz ses klonlama; bilgisayardan çıkmaması gereken gizli veya lansman öncesi malzeme
**API:** `http://127.0.0.1:17493` adresinde yerel REST API
**Fiyat:** ücretsiz (MIT lisansı); tamamen kendi bilgisayarında çalışır

**Projenin anlattıkları (orijinal pakete göre):** Qwen3-TTS, Chatterbox ve Kokoro dâhil sekiz metinden sese motoru; motorlar genelinde 23 dil (bazı motorlar yalnız İngilizce; Türkçeyi projenin dil listesinden kontrol et); kısa ses örneklerinden klonlama; konuşma kurmak için çok kanallı zaman çizelgesi düzenleyicisi; Apple Silicon, NVIDIA ve AMD'de GPU hızlandırma; bulut bağımlılığı yok.

**Reklam kreatifinde kullanımı:** izinli bir marka sözcüsünün sesini bütün varyasyonlarda kullanmak; karakter maliyeti olmadan toplu dış ses; içerik gizli veya lansman öncesiyse yerel üretim; ücretli bir servise geçmeden ses varyasyonlarını denemek.

**API örneği:**
```bash
curl -X POST http://127.0.0.1:17493/generate \
  -H "Content-Type: application/json" \
  -d '{"text": "Faturaları elle girmeyi bırak.", "profile_id": "abc123", "language": "tr"}'
```

`"language": "tr"` yalnız seçtiğin motor Türkçeyi destekliyorsa çalışır.

**Kurulum:** macOS ve Windows için masaüstü uygulamaları [voicebox.sh](https://voicebox.sh) adresinde; Linux için kaynaktan derleme:
```bash
git clone https://github.com/jamiepine/voicebox.git
cd voicebox && make setup && make dev
```

**Belgeler:** [GitHub](https://github.com/jamiepine/voicebox) (İngilizce)

---

### Diğer ses araçları

| Araç | Uygun olduğu işler | Satıcının söyledikleri (orijinal pakete göre) | Site |
|------|------|------------------------|------|
| **Resemble AI** | Kurum içinde kalması gereken kurumsal ses işi | Kurum içi, konteynerli kurulum | [resemble.ai](https://www.resemble.ai/) |
| **WellSaid Labs** | Ticari kullanım için lisanslı sesler | Onay vermiş, ücreti ödenmiş seslendirme sanatçılarının kaydettiği sesler; 55'ten fazla dil ve aksan | [wellsaid.io](https://www.wellsaid.io/) |
| **Fish Audio** | Duygu denetimli ses klonlama | Kısa örnekten klonlama, duygu etiketleri, 30'dan fazla dil | [fish.audio](https://fish.audio/) |
| **Murf AI** | Teknik olmayan ekipler | Tarayıcı tabanlı stüdyo, 200'den fazla ses, 35'ten fazla dil | [murf.ai](https://murf.ai/) |
| **Google Cloud TTS** | Google Cloud kullanan ekipler | Google Cloud'un parçası; `tr-TR` sesleri var (yukarıdaki tablo) | [Google TTS](https://cloud.google.com/text-to-speech) |
| **Amazon Polly** | AWS kullanan ekipler | SSML denetimi; `tr-TR` sesleri var (yukarıdaki tablo) | [Amazon Polly](https://aws.amazon.com/polly/) |

Bu tablodaki ilk dört aracın Türkçe desteğini kendi sitelerinden kontrol et.

---

### Ses aracı seçenekleri (ihtiyaca göre)

Bunlar değerlendirilecek seçeneklerdir, sıralama değil. Kısa bir Türkçe senaryoyu iki-üç araçta dene ve kulakla karar ver; her satıcının güncel fiyatını ve dil listesini kontrol et.

```
Reklam için dış ses mi lazım?
├── Belirli bir marka sesini klonla (izinle) → ElevenLabs, Cartesia, Fish Audio, Resemble AI (kurum içi) gibi seçenekler
├── Türkçe ve çok dilli (aynı reklam, birçok dil) → ElevenLabs, Cartesia, Google Cloud TTS gibi seçenekler
├── Ücretsiz / açık kaynak / yerel → Voicebox gibi seçenekler (Türkçe motor desteğini kontrol et)
├── Zaten OpenAI API'de → OpenAI metinden sese (model kapanış tarihine dikkat)
├── Zaten Google Cloud veya AWS'de → Google Cloud TTS, Amazon Polly
├── Seslendirme sanatçısına ücret ödenen lisanslı ses → WellSaid Labs gibi seçenekler
└── Gerçek zamanlı / etkileşimli → Cartesia Sonic gibi seçenekler
```

### Akış: ses + video

```
1. Reklam senaryosunu yaz (metin için bu skill)
2. Dış sesi bir metinden sese aracıyla üret (Türkçe okunuşu dinleyerek kontrol et)
3. Videoyu üret veya kodla çıkar:
   a. Sessiz video (yapay zekâyla üretilmiş veya kodla çıkarılmış) → ses kaydını üstüne koy
   b. Ya da yerleşik sesli Veo/Seedance kullan (ayrı dış ses yok; Türkçe konuşmayı kontrol et)
4. Ayrı katmanlıyorsan ffmpeg ile birleştir:
   ffmpeg -i video.mp4 -i dis-ses.mp3 -c:v copy -c:a aac cikti.mp4
5. Varyasyonlar üret (farklı senaryolar, sesler veya diller)
```

---

## Kodla video

Şablonlu, veri güdümlü video reklamlar için videoyu istemden değil koddan üret. Her seferinde benzersiz video üreten yapay zekâ video üreticilerinin aksine, kodla video çerçeveleri şablonlardan ve veriden belirlenimci, markaya birebir uyan video çıkarır. Yaygın iki seçenek **Remotion** (React bileşenleri) ve **Hyperframes** (HTML dosyaları). Farkları ve seçim için `pazarlama:video`; lisans ve güncel özellikler için projelerin belgeleri ([remotion.dev](https://www.remotion.dev/docs), [hyperframes.heygen.com](https://hyperframes.heygen.com/introduction), İngilizce). Remotion'un ticari kullanım lisans koşullarını şirket büyüklüğüne göre belgesinden kontrol et.

**Uygun olduğu işler:** şablonlu reklam varyasyonları, kişiselleştirilmiş video, markayla tutarlı üretim

### Reklam için neden kodla video?

| Yapay zekâ video üreticileri | Kodla video |
|---------------------|----------|
| Her seferinde benzersiz çıktı | Belirlenimci, piksel piksel aynı |
| İsteme dayalı, daha az denetim | Her karede tam kod denetimi |
| Markayı birebir tutturmak zor | Birebir marka renkleri, yazı tipleri, boşluklar |
| Tek tek üretim | Veriden yüzlercesini toplu çıkarma |
| Dinamik veri ekleme yok | Ad, fiyat, istatistikle kişiselleştirme |
| Türkçe yazı bozulabilir | Türkçe yazı yazı tipinin çizdiği gibi |

### Reklam kreatifinde kullanım örnekleri

**1. Dinamik ürün reklamları**
Bir JSON ürün dizisi ver ve her biri için benzersiz bir video reklam çıkar. Remotion örneği (aynı şablon Hyperframes'te HTML kompozisyonu olarak da çalışır):

```tsx
// Ürün reklamları için sadeleştirilmiş Remotion bileşeni
export const ProductAd: React.FC<{
  productName: string;
  price: string;      // ör. "1.299,90 TL" (KDV dâhil; biçimi veride hazırla)
  imageUrl: string;
  tagline: string;
}> = ({productName, price, imageUrl, tagline}) => {
  return (
    <AbsoluteFill lang="tr" style={{backgroundColor: '#fff'}}>
      <Img src={imageUrl} style={{width: 400, height: 400}} />
      <h1>{productName}</h1>
      <p>{tagline}</p>
      <div className="price">{price}</div>
      <div className="cta">Hemen incele</div>
    </AbsoluteFill>
  );
};
```

`lang="tr"`, CSS büyük harf dönüşümünün "i" → "İ" kuralına uymasını sağlar. Fiyatı veride Türkiye biçimiyle (binlik nokta, ondalık virgül, KDV dâhil) hazırla; indirimli fiyat gösteriyorsan indirim kuralları `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` (hukuki tavsiye değildir).

**2. Video varyasyonlarını A/B test etmek**
Aynı şablonu farklı başlık, çağrı veya renk şemalarıyla çıkar:

```tsx
const variations = [
  {headline: "Bugün kargo bedava", cta: "Fırsatı gör", theme: "aciliyet"},
  {headline: "Kavrum tarihi paketin üstünde", cta: "Çeşitleri incele", theme: "fayda"},
  {headline: "Siparişten sonra kavrulur", cta: "Şimdi dene", theme: "farklilik"},
];
// Bütün varyasyonları programla çıkar
```

Örnek başlıklar hayalîdir; teklifler yalnız gerçekse yazılır.

**3. Kişiselleştirilmiş tanışma videoları**
Soğuk erişim veya satış için alıcıya adıyla seslenen videolar. Kişinin adı ve şirket bilgisi kişisel veridir; hangi veriyle, hangi hukuki dayanakla ve hangi kanaldan gönderdiğini `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` ve `references/iys-ticari-ileti.md` ile kontrol et (hukuki tavsiye değildir).

**4. Sosyal reklam toplu üretimi**
Aynı içeriği her oranda, oran başına ayrı bir kompozisyonla (yerleşimle) çıkar:
- akış için 4:5 veya 1:1
- Hikâyeler/Reels/TikTok/Shorts için 9:16
- YouTube için 16:9

Her oran kendi yerleşimini ister: bir Hyperframes dosyası yalnız kendi oranında çıktı verir ve 9:16 için kadrajlanmış bir ürün fotoğrafı 16:9'da kırpılır. Her boyutun en yakın karesinde kesilmiş ürün, logo veya yazı olup olmadığını kontrol et ([Hyperframes kılavuzu](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/hyperframes.md#product-photos), İngilizce).

### Kodla reklam kreatifi akışı

```
1. Şablonu tasarla, oran başına bir yerleşim (ya da bir yapay zekâ ajanına yazdır)
2. Veri şemasını tanımla (ürünler, başlıklar, çağrılar, görseller, TL fiyatlar)
3. Veri dizisini şablona ver
4. Bütün varyasyonları toplu çıkar ve her boyutta kareleri kontrol et (Türkçe harfler dâhil)
5. Reklam platformuna yükle
```

### Başlarken

Remotion komutları aşağıda; Hyperframes kurulumu için `pazarlama:video`.

```bash
# Yeni bir Remotion projesi oluştur
npx create-video@latest

# Tek bir video çıkar
npx remotion render src/index.ts MyComposition out/video.mp4

# Veriden toplu çıkar
npx remotion render src/index.ts MyComposition --props='{"data": [...]}'
```

---

## Doğru aracı seçmek

### İhtiyaca göre seçenekler

Önce yaklaşımı seç (kodla mı, yapay zekâ üretimiyle mi), sonra aracı. Listelenen araçlar değerlendirilecek seçeneklerdir, sıralama değil: modeller hızlı değişir, aynı brifi iki-üç araçtan geçirip çıktıyı karşılaştır, güncel sürümleri ve fiyatları satıcı sitesinden kontrol et.

```
Video reklam mı lazım?
├── Şablonlu, veri güdümlü (aynı yapı, farklı veri)
│   └── Kodla video (Remotion, Hyperframes; bkz. pazarlama:video)
├── İstemden benzersiz kreatif (keşif)
│   ├── Klipte diyalog/dış ses → Veo, Kling, Seedance gibi seçenekler (Türkçe konuşmayı kontrol et; gerekirse ayrı Türkçe dış ses)
│   ├── Sahneler arası tutarlılık → başvuru görseli alan modeller (Veo, Seedance, Kling)
│   ├── Doğrudan dikey (9:16) çıktı → Veo gibi seçenekler
│   ├── Düşük maliyetle yüksek hacim → Veo, Kling ve Seedance'in Fast, Lite veya Mini kademeleri
│   └── Sinematik kamera işi → Higgsfield, Kling gibi seçenekler
└── İkisi birden → ana kreatif için yapay zekâ üretimi, varyasyonlar için kodla video

Görsel reklam mı lazım?
├── Görselin içinde yazı/başlık → Ideogram, Gemini görsel, Recraft gibi seçenekler (Türkçe harfleri kontrol et)
├── Varyasyonlar arasında ürün tutarlılığı → Flux ve Gemini görsel (çoklu başvuru)
├── Var olan görsellerde hızlı yineleme → Gemini görsel, GPT Image gibi seçenekler
├── Cilalı son varlıklar → Flux, Midjourney gibi seçenekler
└── Düşük maliyetle yüksek hacim → Flux'ın Klein kademesi, Gemini'nin Lite görsel modeli
```

### 100 reklam varyasyonu için maliyet karşılaştırması

Yaklaşımları karşılaştırmak için kaba büyüklük mertebesi tahminleri; teklif değil. Tutarlar orijinal paketin 2026-11-19'da satıcı fiyat sayfalarından yaptığı hesaptır, dolar cinsindendir ve kurla değişir. Bütçe çıkarmadan önce her satıcının fiyat sayfasını kontrol et.

| Yaklaşım | Araç | Yaklaşık maliyet (orijinal pakete göre) |
|----------|------|-----------------|
| 100 statik görsel | Bir görsel API'si | Birkaç dolardan birkaç on dolara |
| 100 × 15 saniyelik video | Runway API üzerinden Veo 3.1 Fast | Birkaç yüz dolar |
| 100 × 15 saniyelik video | Kodla video (şablonlu) | Yalnız çıktı alma işlem gücü (kendi sunucunda); lisans koşullarını kontrol et |
| 10 ana video + 90 şablonlu | Veo + kodla video | Birkaç on dolar + çıktı süresi |

### Ölçekli reklam üretimi akışı

1. **Ana kreatifi yapay zekâyla üret** (Nano Banana, Flux, Veo): yüksek kalite, keşif
2. **Kazanan kreatif kalıplarına göre şablonları kodla kur** (Remotion veya Hyperframes)
3. **Varyasyonları veriden toplu üret** (ürünler, başlıklar, çağrılar, TL fiyatlar)
4. **Yinele:** yeni açılar için yapay zekâ araçları, ölçek için kodla şablonlar

Bu karma yaklaşım yapay zekâ üreticilerinin kreatif keşfini kodla çıktının tutarlılığı ve ölçeğiyle birleştirir.

---

## Platform görsel ölçüleri

Reklam görseli üretirken doğru ölçüleri iste; ölçüyü istemin içine yaz ki sonradan kırpmak veya yeniden boyutlandırmak gerekmesin. Değerler ve kaynakları [platform-ozellikleri.md](platform-ozellikleri.md)'de; özet:

| Platform | Yerleşim | Oran | Önerilen ölçü | Kaynak |
|----------|-----------|-------------|-----------------|---|
| Meta (Facebook) akış | Tek görsel | 4:5 | 1440 × 1800 | [Meta reklam rehberi](https://www.facebook.com/business/ads-guide/update/image/facebook-feed) |
| Meta Hikâyeler / Reels | Dikey | 9:16 | 1440 × 2560 | [Meta reklam rehberi: Reels](https://www.facebook.com/business/ads-guide/update/video/instagram-reels) |
| Google (PMax, görüntülü) | Yatay | 1.91:1 | 1200 × 628 | [Google Ads: görsel öğeler](https://support.google.com/google-ads/answer/13676244?hl=tr) |
| Google (PMax, görüntülü) | Kare | 1:1 | 1200 × 1200 | Aynı sayfa |
| Google (PMax) | Dikey | 4:5 | 960 × 1200 | [Google Ads: PMax öğe özellikleri](https://support.google.com/google-ads/answer/17091269?hl=tr) |
| LinkedIn akış | Yatay / kare / dikey | 1.91:1 / 1:1 / 4:5 | 1200 × 628 / 1200 × 1200 / 720 × 900 | [LinkedIn: tek görselli reklam](https://www.linkedin.com/help/lms/answer/a426534) (İngilizce) |
| TikTok akış | Dikey | 9:16 | En az 540 × 960 (bu skill'in varsayılan ana dosyası 1080 × 1920) | [TikTok: akış içi reklam](https://ads.tiktok.com/help/article/tiktok-auction-in-feed-ads) (İngilizce) |
| YouTube Shorts | Dikey | 9:16 | Sayfada ölçü yok; bu skill'in varsayılan ana dosyası 1080 × 1920 | [Google Ads: Shorts reklamları](https://support.google.com/google-ads/answer/16041697?hl=en) (İngilizce) |
| X akış / kart | Yatay | 16:9 / 1.91:1 | 1200 × 675 / 800 × 418 (orijinal pakete göre; resmî sayfaya erişilemedi) | |

Dikey videolarda güvenli alanlar: [dikey-video-ozellikleri.md](dikey-video-ozellikleri.md).
