# Türkçe Ses ve Altyazı

Türkçe pazarlama videosunda dış ses (voiceover), metinden sese (TTS), avatar sesi ve altyazı için uygulama rehberi. Bu dosya Türkiye uyarlamasıyla eklendi; orijinal pakette karşılığı yok.

Araçların Türkçe desteği yalnız satıcının resmî sayfasıyla doğrulandığı yerde yazıldı (bağlantılar İngilizce). Listede olmak doğal okuma garantisi değildir; her aracı kendi senaryonla kulakla dene.

---

## 1. Dış ses için hangi yol?

| Yol | Neye uyar | Dikkat |
|---|---|---|
| **Kendi sesin veya kurucunun sesi** | Samimi kurucu içeriği, kısa sosyal video | Sessiz bir oda ve iyi bir mikrofon; tek seferde değil cümle cümle kaydet |
| **Seslendirme sanatçısı** | Reklam, marka filmi, uzun açıklayıcı | Sözleşmede kullanım alanı (organik, reklam, TV), süre ve bölge açık yazılsın; sesle yapay zekâ üretimi veya başka dile aktarma düşünülüyorsa o da ayrıca yazılsın (bkz. bölüm 6) |
| **Metinden sese (TTS)** | Demo anlatımı, sık güncellenen eğitim videoları, toplu sürümler | Telaffuzu dinleyerek kontrol et (bölüm 3) |
| **Avatarın sesi** | Avatar videosu | Dudak senkronunu ve Türkçe vurguyu kısa bir denemeyle kontrol et |
| **Video çeviri / dublaj** | Var olan videonun başka dilde sürümü | Çeviriyi bir anadil konuşuruna okut; yasal ifadeleri ayrıca kontrol ettir |

---

## 2. Türkçe desteği resmî belgeyle doğrulanan araçlar

**Ses araçları (metinden sese):** ElevenLabs, OpenAI metinden sese, Cartesia Sonic, Gemini metinden sese, Google Cloud Text-to-Speech ve Amazon Polly. Kaynaklar, model ve ses adları tek yerde: `pazarlama:reklam-kreatifi` → `references/uretken-araclar.md` ("Türkçe desteği resmî belgeyle doğrulanan ses araçları"). Bu skill o tabloyu tekrar etmez.

**Avatar ve video çeviri araçları (bu uyarlamada, 2026-11-30):**

| Araç | Türkçe | Kaynak |
|---|---|---|
| **HeyGen sesleri** | Ses dilleri listesinde Türkçe var | [HeyGen: Voice, Languages We Support](https://help.heygen.com/en/articles/11391932-voice-languages-we-support) (İngilizce) |
| **HeyGen video çeviri** | Video çeviri listesinde "Turkish (Türkiye)" var; sayfa yalnız sesli çeviri ile dudak senkronlu çeviri arasında seçim olduğunu söylüyor | [HeyGen: Video Translation, Languages We Support](https://help.heygen.com/en/articles/11391941-video-translation-languages-we-support) (İngilizce) |
| **Synthesia** | Türkçe metinden sese sayfası var; Türkçe dış ses için kendi sesini klonlamak Enterprise planı gerektiriyor (aynı sayfa) | [Synthesia: Turkish Text to Speech](https://www.synthesia.io/features/ai-voice-generator/turkish) (İngilizce) |

**Doğrulanmayanlar:** Veo, Kling, Seedance gibi sesli video modellerinin Türkçe konuşma üretip üretmediği; Synthesia avatarlarının Türkçe dudak senkronu; Descript, Opus Clip, CapCut ve Captions.ai'nin Türkçe döküm kalitesi. Bunlar için kendi denemeni yap; Türkçe diyalog gerekiyorsa sessiz video üretip Türkçe sesi yukarıdaki araçlardan biriyle eklemek daha denetimlidir.

---

## 3. Türkçe telaffuz denetimi

Her yeni araçta veya seste aynı kısa deneme senaryosunu çalıştır. İçinde şunlar olsun: bir özel ad (ürün veya şehir), bir yabancı marka adı, bir fiyat, bir yüzde, bir kısaltma ve bir indirim kodu.

Sık takılan yerler ve çözümleri:

| Takılan yer | Örnek | Sese giden metinde |
|---|---|---|
| Sayılar ve fiyatlar | "1.250,90 TL" | "bin iki yüz elli lira doksan kuruş" ya da yuvarla |
| Yüzde | "%20 indirim" | "yüzde yirmi indirim" |
| Kısaltmalar | "KDV dâhil", "SMS" | Okunuşa göre yaz ya da açık hâlini kullan |
| Yabancı marka ve özel adlar | "Bluetooth'u", ürün adın | Aracın telaffuz sözlüğü veya fonetik yazım özelliği varsa kullan; yoksa okunuşa yakın yaz |
| Şapkalı ve benzer kelimeler | "hâlâ" / "hala" | Doğru yazımı kullan; ses yanlış okursa cümleyi değiştir |
| Taksit, tarih, saat | "3 taksit", "14:30" | "üç taksit", "on dört otuz" |
| İndirim kodu | "BAHAR25" | Harf harf veya hece hece okunacak biçimde ayrıca yaz; ekranda da göster |

Altyazıda rakam kalabilir; yalnız sese giden metni okunuşa çevir. İki metni karıştırmamak için senaryoyu iki sütunla tut: "ekranda" ve "seste".

**Hitap:** dış ses, ekran yazısı ve altyazı aynı hitabı kullanmalı ("sen" veya "siz"; `.agents/urun-pazarlama.md` → Marka sesi → Hitap).

**Süre tahmini:** Orijinal paket metinden ses yokken saniyede yaklaşık 12 karakter tahmin etmeyi öneriyor. Türkçe için bunu yalnız başlangıç tahmini say; ilk klipleri `ffprobe` ile ölçüp zamanlamayı ona göre düzelt.

---

## 4. Türkçe altyazı

### Karakter seti ve yazı tipi

- Altyazı dosyalarını (SRT, VTT, ASS) **UTF-8** kaydet; başka bir kodlamada ğ, ş, ı, İ bozulur.
- Gömülü altyazıda yazı tipinin Türkçe glifleri içerdiğini dene: "Iğdır'da İşçi Şükrü ğ ş ı İ ç ö ü" gibi bir satırı çıktı alıp bak. Eksik glif varsa tarayıcı veya kurgu aracı başka bir yazı tipine geçer ve kare göze batar.
- Büyük harfe çeviren araçlarda "i" harfi "I" olabilir. Kodla videoda sayfaya `lang="tr"` ver; tasarım araçlarında büyük harfi kendin yaz. Ayrıntı: `pazarlama:reklam-kreatifi` → `references/dikey-video-ozellikleri.md` ("Türkçe ekran yazısı ve altyazı").

### Satır uzunluğu ve okuma hızı

Netflix'in Türkçe altyazı rehberi şunları öngörüyor ([Netflix: Turkish Timed Text Style Guide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215342858-Turkish-Timed-Text-Style-Guide), İngilizce):

- En çok iki satır
- Yazı boyutu, ekrana yaklaşık 42 karakter sığacak biçimde
- Okuma hızı yetişkin içerikte saniyede en çok 17, çocuk içeriğinde en çok 13 karakter (işitme engelliler için altyazıda sırasıyla 20 ve 17)
- Birden dokuza kadar sayılar yazıyla, daha büyükleri rakamla
- Türkçeleşmemiş yabancı kelime ve özel adlara gelen ekler kesme işaretiyle ("Bluetooth'u")

Bu bir dizi ve film platformunun standardıdır, pazarlama videosu için bağlayıcı değildir. Yatay videoda (YouTube, web sitesi, eğitim) üst sınır olarak kullan. Fiyat, yüzde ve süre gibi pazarlamada önemli sayıları okunurluk için rakamla yazmak bu uyarlamanın önerisidir.

**Kısa dikey videoda** (Reels, TikTok, Shorts) altyazı başka bir türdür: bir-iki kelimelik gruplar, kelimeyle eşzamanlı, güvenli alanın içinde. Kurallar: `pazarlama:reklam-kreatifi` → `references/dikey-video-ozellikleri.md`.

### Gömülü altyazı mı, ayrı dosya mı?

| | Gömülü (videonun içine yakılmış, "açık altyazı") | Ayrı dosya (SRT/VTT, "kapalı altyazı") |
|---|---|---|
| **Nerede** | Sosyal medya akışı, reklam, WhatsApp'tan paylaşılan video | YouTube, web sitesi oynatıcısı, eğitim platformu |
| **Artısı** | Her oynatıcıda aynı görünür; stil markaya göre tasarlanır; sesi kapalı izleyene kesin ulaşır | İzleyici açıp kapatabilir; birden çok dil eklenebilir; düzeltmek için videoyu yeniden çıkarmak gerekmez; metin ayrı bir dosya olarak durduğu için başka araçlarca da okunabilir |
| **Eksisi** | Hata düzeltmek yeniden çıktı demek; tek dil | Platform stili; bazı akışlarda gösterilmeyebilir |

Pratik kural: ana kopyayı altyazısız sakla; gömülü altyazılı sürümü ve SRT/VTT dosyasını ondan üret. Böylece bir yazım hatası tek yerde düzelir.

**SRT örneği** (UTF-8):

```
1
00:00:00,000 --> 00:00:02,400
Faturalarını tek yerde topla.

2
00:00:02,400 --> 00:00:05,100
Ay sonunda tek tıkla
muhasebecine gönder.
```

### Otomatik altyazı ve döküm

- YouTube'un otomatik altyazı dilleri arasında Türkçe var; YouTube otomatik altyazıların her zaman gözden geçirilmesini ve yanlış yazılan yerlerin düzeltilmesini söylüyor ([YouTube Yardım: otomatik altyazı](https://support.google.com/youtube/answer/6373554), İngilizce).
- Konuşmadan metne araçlar Türkçede en çok şuralarda yanılır: ı/i ve ş/s, bitişik veya ayrı "de/da" ve "ki", ekli özel adlar ("Trendyol'da", "İzmir'e"), marka ve ürün adları, şapkalı harfler. Yakmadan önce dökümü senaryoyla satır satır karşılaştır.
- YouTube'a kendi düzeltilmiş SRT/VTT dosyanı yüklemek, otomatik altyazıyı düzeltmekten çoğu zaman hızlıdır.

### Erişilebilirlik

İşitme engelli izleyiciler için önemli sesleri köşeli parantezle yaz ("[müzik]", "[bildirim sesi]"), birden çok konuşmacı varsa kimin konuştuğunu belirt. Ekrandaki önemli yazıyı (fiyat, kod, adres) sesle de söyle ki görme engelli izleyici kaçırmasın.

---

## 5. Çok dilli sürümler

- **Türkçeden başka dile** (yurt dışına satış yapıyorsan) ve **başka dilden Türkçeye** (global bir ürünün Türkiye sürümü) çeviride, yapay zekâ dublajını yayımlamadan önce o dilin anadil konuşuruna izlet.
- Dudak senkronlu çeviri konuşan kafada etkileyicidir, ama Türkçe cümleler İngilizceden uzun olabildiği için çeviri hızlanmış veya sıkışmış duyulabilir; senaryoyu çeviri için kısalt.
- Fiyat, kampanya koşulu ve yasal uyarı içeren cümleleri otomatik çeviriye bırakma; her pazarın kendi kuralı vardır. Türkiye için: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` ve `references/indirim-ve-fiyat.md` (hukuki tavsiye değildir).

---

## 6. Ses, yüz ve klonlama hakları

Gerçek bir kişinin sesini veya yüzünü kullanmak, klonlamak ya da çevirmek; müzik lisansı; yurt dışındaki araçlara kişisel veri yüklemek için SKILL.md'deki "Gerçek kişiler, ses klonlama ve müzik" bölümüne ve `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` dosyasına bak (hukuki tavsiye değildir). Kısaca: izin yazılı, kapsamı belirli ve ispatlanabilir olsun; video çeviri bir kişinin sesini yeni bir dilde konuşturduğu için bu kullanım da iznin kapsamında açıkça yer alsın. Metnin çeviri izni seslendirmeyi kendiliğinden kapsamaz ve seslendirme sanatçısının ayrı icracı hakkı vardır; sözleşmede yazılmayan yapay zekâ dil aktarımının izne girip girmediği belirsizdir (`pazarlama:pazarlama-mevzuati` → `references/telif-ve-marka.md` bölüm 13).
