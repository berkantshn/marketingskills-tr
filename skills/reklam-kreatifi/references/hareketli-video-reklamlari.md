# Hareketli Video Reklamları (Yüzsüz, Tamamen Üretilmiş)

> Biçimi Borja ([@borjafat](https://x.com/borjafat)) yaygınlaştırdı; açık kaynaklı `super-video-maker` hareketli kolaj tarifi [Bomx](https://github.com/Bomx/super-video-maker-skill)'e ait (İngilizce). Orijinal paket yöntemi kendi sözleriyle yeniden anlatıp çok stilli bir kütüphane ve uçtan uca üretim derslerini ekledi; bu dosya onun Türkçe uyarlamasıdır.

Yalnız bir konseptten 15-45 saniyelik yüzsüz bir video reklam veya açıklayıcı video üret: stilize bir afiş karesi (görsel modeli) → hafif hareketle canlandırma (görselden videoya model) → seslendirme (metinden sese) → kelime zamanlı altyazı. Çekim yok, sunucu yok, kurgucu yok. Orijinal pakete göre bitmiş video başına API maliyeti birkaç dolar, toplam süre yaklaşık 15 dakika; güncel fiyat için [uretken-araclar.md](uretken-araclar.md)'deki sağlayıcı sayfalarına bak.

Biçim, fikri *durağan karenin* taşıdığı (her vuruşta düz anlamlı, hafifçe gerçeküstü tek bir görsel) ve *hareketin* yalnız onu nefes aldırdığı için çalışır. Hikâyeyi videoya anlattırma isteğine direnç göster: bu film yapımı değil, canlandırılmış afiş tasarımıdır.

## Ne zaman kullanılır?

- Konsept/açıklayıcı reklamlar: somutlaşmış tek fikir ("Müşteri listen bir çekmece dolusu kâğıt")
- Huninin üstü için sosyal video (9:16 Reels/Shorts/TikTok, 4:5 ve 1:1 akış)
- Ayırt edici ve markaya ait bir stilin hazır UGC'yi yendiği marka-satış karışımları
- **Uygun değil:** demo/kanıt reklamları (ekran kaydı kazanır), müşteri yorumu/UGC biçimleri, kanıt olarak gerçek ürün çekimi gerektiren her şey

## Üretim hattı (sağlayıcıdan bağımsız)

1. **Senaryo:** 3-6 vuruş, 20-45 saniyelik dış ses. Her vuruşta tek fikir. Sakin ve belirli olan, abartıyı yener. Tek bir çağrı satırıyla bitir.
2. **Afiş kareleri:** her vuruşa bir tane, bir *stil formülüyle* (aşağıda). 1. vuruşu üret, onayla, sonra sonraki her vuruşa başvuru görseli olarak ver ki set tek bir seri gibi okunsun. Bozuk çıkan etiket yazısını daha kısa bir ifadeyle yeniden üreterek düzelt.
3. **Canlandır:** onaylanan her kareyi görselden videoya bir modelle canlandır (vuruş başına 5-8 saniye). Hareket karedeki nesnelere aittir; kompozisyon değişmemelidir.
4. **Dış ses + altyazı:** tek ve kesintisiz bir metinden sese kaydı, kelime zaman damgalarıyla yazıya dök (whisper gibi bir konuşma tanıma aracıyla), vuruşları cümle sınırlarında kes, 2-3 kelimelik altyazı gruplarını videoya göm (Türkçede gruplar çoğu zaman 1-2 kelimeye iner: [dikey-video-ozellikleri.md](dikey-video-ozellikleri.md), "Türkçe ekran yazısı ve altyazı").
5. **Birleştir:** vuruşları dış ses aralıklarına göre kırpıp uç uca ekle (boşluğu doldurmak için son kareyi tut), ses yüksekliğini `I=-16:TP=-1.5:LRA=11` hedefine normalleştir, yerleşim başına oranla dışa aktar.

**Sağlayıcı seçenekleri** (orijinal pakete göre; her birleşim çalışır, tarif modelden bağımsızdır; güncel model adları, sınırlar ve fiyatlar için [uretken-araclar.md](uretken-araclar.md)):

| Aşama | Tek anahtarlı Gemini yolu | Alternatifler |
|---|---|---|
| Afiş kareleri | Nano Banana Pro (`gemini-3-pro-image`), burada etiket tipografisi için | GPT Image, Flux, Ideogram |
| Hareket | Veo 3.1 Fast görselden videoya (orijinal pakete göre 1080p için 8 saniyelik klip gerekir) | Seedance (fal.ai üzerinden), Kling, Runway |
| Dış ses | Gemini metinden sese (sakin sesler: Charon, Kore) | ElevenLabs, OpenAI metinden sese |
| Altyazı | whisper kelime zamanlaması + PIL/ASS ile gömme | CapCut, platformun otomatik altyazısı |

**Türkçe seslendirme:** Gemini'nin metinden sese belgesi desteklenen diller arasında Türkçeyi sayıyor ve Charon ile Kore'yi hazır sesler arasında listeliyor ([Google AI Studio: konuşma üretimi](https://aistudio.google.com/docs/speech-generation), İngilizce). Diğer araçların Türkçe desteği [uretken-araclar.md](uretken-araclar.md)'de. Bir sesin Türkçeyi doğal okuyup okumadığını kulakla dene: vurgu, özel adlar ve sayılar ("3 taksit", "%20") en sık takıldığı yerlerdir; sayıları gerekirse yazıyla ver.

## Stil kütüphanesi

Denenmiş beş görünüm. Her biri yuvaları doldurulan bir istem formülüdür; hesabın tanınır bir görsel kimlik kurması için kampanya başına TEK stil kullan. Beşi de iyi canlanır.

İstem formülleri orijinal paketteki hâliyle İngilizce bırakıldı; Türkçe istemle de deneyip sonuçları karşılaştırabilirsin. Afişteki `<LABEL>` yazısı Türkçe olabilir, ama görsel modelleri Türkçe harfleri (ğ, ş, ı, İ) bozabilir: etiketi kısa tut, her kareyi harf harf kontrol et; bozuluyorsa etiketi kareye sonradan yazı katmanı olarak ekle.

### A. Serigrafi kolaj (editoryal, belgesel enerjisi)

> Flat screen-print collage poster, single saturated `<COLOR>` background, subtle newsprint grain. Centerpiece: a black-and-white halftone cutout of `<SUBJECT DOING THE LITERAL CONCEPT>`, treated as a paper sticker with a thin white die-cut outline, slightly torn edges, and a soft drop shadow. Visible halftone dot texture, vintage editorial photo feel, grayscale subject. Accent cutouts: 2–4 flat shapes (cream circle sun, black zigzag, scattered dots). A torn-paper label near the bottom with the words "`<LABEL>`" in bold condensed uppercase newspaper type. Matte printed risograph aesthetic, limited palette. No gradients, no glow, no 3D, no photorealism, no extra text.

### B. Düz vektör açıklayıcı (temiz, teknolojik, sınırsızca markalanabilir)

> Flat vector explainer illustration in the style of a premium animated science channel: a friendly simplified `<SUBJECT>`, bold flat shapes with clean rounded edges, solid `<BRAND COLOR>` background, limited palette of `<2-3 ACCENTS>`, flat geometric accents, soft long shadows, completely flat 2D design. A clean rectangular banner near the bottom reads "`<LABEL>`" in bold geometric sans-serif uppercase. No outlines, no 3D, no photorealism, no texture, no extra text.

### C. Kâğıt diorama (sıcak, dokunsal, özenli el işi)

> Layered papercraft diorama: `<SUBJECT>`, every element hand-cut from colored construction paper with visible paper thickness and real drop shadows between layers, `<COLOR>` paper background with cut-paper accents, tactile handmade craft feel with slightly imperfect scissor cuts. A cut-paper banner near the bottom reads "`<LABEL>`" in chunky cut-out paper letters. Soft studio lighting on the paper layers. No digital gradients, no photorealistic humans, no extra text.

### D. Pop art çizgi roman (gürültülü, kaydırmayı durduran, kampanyaya uygun)

> Vintage pop-art comic panel: `<SUBJECT>`, bold black ink outlines, Ben-Day halftone dots shading, flat process colors (`<PALETTE>`), comic starburst accents, thick panel border, aged newsprint paper texture. A comic caption box near the bottom reads "`<LABEL>`" in bold comic lettering. 1960s printed comic aesthetic, slight ink misregistration. No 3D, no photorealism, no gradients, no extra text.

### E. Kil animasyonu (sevimli, akışı güçlü biçimde böler)

> Stop-motion claymation scene: a charming handmade plasticine `<SUBJECT>`, visible fingerprints and clay texture, `<COLOR>` clay backdrop and floor, chunky clay props, warm soft studio lighting like a stop-motion film set, shallow depth of field. A small clay sign near the bottom reads "`<LABEL>`" in hand-molded clay letters. Handcrafted miniature feel. No 2D illustration, no photorealistic humans, no extra text.

## Markaya uyarlanabilen stiller (belirteç tabanlı)

Yukarıdaki beş görünüm *karakterlidir*: kendi paletini dayatır. Bu ikinci katman *önce markadır*: her stil *yuvalarla* tanımlanır, böylece herhangi bir şirketin tasarım belirteçleri yerine oturur ve çıktı o markanın kendi tasarım sistemi gibi okunur.

**Marka yuvaları sözleşmesi.** Üretmeden önce bunları markanın kılavuzundan çöz (`.agents/marka.md` veya `.agents/tasarim.md`; yoksa `.agents/urun-pazarlama.md`):

- `FIELD`: nötr zemin (markanın beyazı/kırık beyazı veya koyu rengi)
- `INK`: çizim/yazı rengi (markanın grisi/kömür rengi, siyaha yakın)
- `ACCENT`: idareli kullanılan TEK marka rengi veya geçişi (bir çizgi, bir ışın, bir kare)
- `TYPE FEEL`: markanın tipografik sesi ("temiz modern grotesk tırnaksız", "geometrik tırnaksız", "eş aralıklı altyazı")
- Markaya özgü kısıtlar (ör. "geçişler yalnız kenarlarda, dolguda asla")

Vurgu rengini gerçekten kıt tut: kare başına tek öğe. Bunları üretilmiş değil tasarlanmış gösteren şey bu kıtlıktır.

### F. Tek çizgi editoryal (en evrensel markalanabilen)

> Minimal editorial monoline illustration poster: `<SUBJECT>`, drawn entirely in elegant thin single-weight `<INK>` lines on a clean `<FIELD>` background, the style of a premium tech company blog illustration. Sparse composition with generous whitespace, a few small monoline accent details, and ONE restrained `<ACCENT>` element: `<a thin accent underline sweep / a small accent arc>`. A small caption near the bottom reads "`<LABEL>`" in `<TYPE FEEL>`, `<INK>`, letterspaced uppercase, with a thin `<ACCENT>` underline. Precise, technical, refined. No fills except the single accent, no gradients, no 3D, no photorealism, no texture, no extra text.

### G. İsviçre tipografisi (görselin kendisi yazı; yazı tipi ve rengi olan her marka için)

> Swiss International Typographic Style poster: the words "`<LABEL>`" set enormous in a bold `<TYPE FEEL>`, `<INK>` on a `<FIELD>` background, filling the upper two thirds with tight leading and cropped edges. A small black-and-white photographic cutout of `<SUBJECT>` sits on a thin baseline grid in the lower third, aligned to an asymmetric grid with one thin `<ACCENT>` rule line and a small `<ACCENT>` square as the only color. Visible faint grid lines, precise margins, mathematical composition. Flat, printed, matte. No gradients, no 3D, no decoration, no extra text beyond the label and one small letterspaced caption line.

### H. Tel ışıltı (karanlık sunum sahnesi; geliştirici aracı ve koyu tema markaları)

> Dark minimal tech-keynote poster: `<SUBJECT>` rendered as an elegant thin light-gray wireframe line drawing on a near-black `<FIELD>` background with subtle film grain. From `<the focal object>` emanates a soft narrow beam of glowing `<ACCENT>` gradient light, the only color, feathered and atmospheric. Faint thin concentric geometric guide circles. A caption near the bottom reads "`<LABEL>`" in `<TYPE FEEL>`, light gray, letterspaced uppercase, with a hairline gradient rule beneath it. Restrained, premium, technical. No photorealism, no 3D render look, no busy elements, no extra text.

### I. İki tonlu serigrafi (fotoğraf markaları; iki belirteçten editoryal vuruş)

> Bold duotone screenprint photo poster: a dramatic photograph of `<SUBJECT>`, reproduced as a two-color screenprint — `<INK>` for the shadows and `<ACCENT>` for the highlights — on an off-white `<FIELD>` paper background with visible coarse halftone grain and slight ink misregistration. Strong diagonal composition, the figure large and cropped. A wide solid `<INK>` bar near the bottom carries the words "`<LABEL>`" reversed out in bold condensed `<TYPE FEEL>` uppercase, with a small `<ACCENT>` square bullet. Editorial poster energy, matte printed feel. No gradients beyond the duotone, no 3D, no extra text.

**Bu katmanın hareket notları:** F ve G çizim hareketleriyle canlanır (çizgiler uzar, vurgu kendini çizer, yazı birkaç piksel yerine oturur); H ışın nabzı ve yavaş tel kafes dönüşü hissiyle; I gren titreşimi ve yavaş yaklaşmayla. Aynı katı kurallar geçerli: hareket var olan öğelere aittir, kompozisyon asla değişmez.

## Hareket istemi formülü

> Subtle living-`<style>` motion of the existing elements only. `<ONE literal motion tied to the concept: the pile inflates / the arrow creeps higher / the megaphone trembles with each shout>`. `<Secondary ambient motion: accents drift, gentle push-in>`. Every element that is visible now is the only thing that ever appears; the composition stays exactly as it is. Everything stays `<style descriptor: a flat printed collage / flat 2D vector / cut paper / printed comic / handmade clay>`. No camera whip, no scene change, no morphing, no added text.

## Zor yoldan öğrenilenler

- **Video modelleri kareye uzanan fotoğraf gerçekliğinde "yapımcı elleri" eklemeye bayılır**, özellikle bastırma/tutma hareketlerinde; *olumsuz istemler durumu kötüleştirir* ("no hands" dikkati tam oraya çeker). Ellerden hiç söz etme; hareketi nesnelere ait olarak tarif et ve "the composition stays exactly as it is" ifadesini ekle.
- **Her klibin son 2 saniyesini mutlaka kontrol et:** araya giren nesneler ve stil kayması orada görünür. Öncesinden kırp veya yeniden üret; "gerçekleşmiş" bir kareyi asla yayınlama.
- **Vuruş başına tek baskın hareket.** Akış hızında iki hareket kaos gibi okunur.
- **Metinden sese ile konuşma tanıma benzer sesli kelimelerde anlaşamaz.** Türkçede yazıya dökümde de sık hata çıkar: bitişik veya ayrı "de/da", şapkalı harfler ("hala" / "hâlâ"), ekli özel adlar ("Kadıköy'de"). Altyazıyı gömmeden önce yazıya dökülen metni senaryoyla karşılaştır; çağrıda sesi karıştırılamayacak kelimeler seç.
- **Altyazıları etiket bandından uzak tut** (altyazı yüksekliğin yaklaşık %60'ında, etiket yaklaşık %80'inde). İki altyazı grubunun asla üst üste binmemesini sağla; uzun grupları sığacak kadar küçült. 9:16'da her şey [dikey-video-ozellikleri.md](dikey-video-ozellikleri.md)'deki güvenli bantta kalmalı.
- **Reklama özgü:** marka/etiketi afişin kendisine koy (sessiz otomatik oynatmada ayakta kalır), konsepti 1. vuruşta öne çıkar (3 saniyelik kanca afişin kendisidir) ve 9:16 + 4:5 + 1:1'i aynı vuruşlardan, kırparak değil, her oran için kareleri yeniden üreterek dışa aktar.

## Mevzuat ve platform kuralları

- Tamamen yapay karakterler bir gerçek kişinin görüntüsünü kullanmaz, bu yüzden benzerlik ve UGC açıklaması sorunu doğurmaz; ama platformların yapay zekâ içerik etiketleme kurallarını kontrol et (orijinal pakete göre Meta ve TikTok yapay zekâyla üretilmiş medyayı etiketliyor; güncel politikayı yayından önce platformun kendi sayfasında doğrula).
- Dış seste istatistik veya müşteri yorumu uydurma; her iddiayı dayanaklı girdilere bağla. Yapay zekâyla üretilmiş bir sahneyi gerçek ürün kanıtı veya gerçek müşteri deneyimi gibi sunma; reklam yanıltıcı olmamalı. Ayrıntı `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (hukuki tavsiye değildir).
- Gerçek bir kişinin sesini (ünlü, sunucu, müşteri) izinsiz klonlama veya taklit etme. İzinli klonda da izni yazılı al ve dil, mecra ve süreyi ayrı ayrı yaz; dijital kopyayla kişinin ürünü kullanıyor veya tavsiye ediyor izlenimini vermek ayrıca yasak (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` bölüm 13, `references/telif-ve-marka.md` bölüm 13; hukuki tavsiye değildir).
