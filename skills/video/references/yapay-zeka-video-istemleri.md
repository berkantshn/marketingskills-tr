# Yapay Zekâ Video İstemi Rehberi

Yapay zekâ video modelleri (Veo, Runway, Kling, Pika) için etkili istem (prompt) yazma.

İstem örnekleri orijinal paketteki hâliyle İngilizce bırakıldı; Türkçe istemle de deneyip sonuçları karşılaştırabilirsin. Modelin videoya koyduğu yazı ve konuşma Türkçe olacaksa her kareyi harf harf, sesi kulakla kontrol et; Türkçe ekran yazısını sonradan katman olarak eklemek daha güvenlidir.

---

## İstem yapısı

Güçlü bir video istemi şu formülü izler:

```
[Özne] + [Eylem] + [Kamera hareketi] + [Görsel stil] + [Işık/hava] + [Teknik özellikler]
```

### Kullanıma göre örnek istemler

**Ürün için açılış sahnesi (hero shot):**
```
A sleek laptop on a minimal white desk, screen glowing with a dashboard UI,
camera slowly orbits 180 degrees around the desk,
soft volumetric lighting from the left, shallow depth of field,
cinematic commercial aesthetic, 4K
```

**Yaşam tarzı ara görüntüsü (B-roll):**
```
A woman in a modern co-working space smiling while looking at her phone,
natural window light, candid documentary feel,
camera handheld with subtle movement, warm color grading
```

**Soyut / marka:**
```
Flowing liquid gold particles forming the shape of a network graph,
dark background, particles catch light as they move,
slow-motion macro photography style, dramatic rim lighting
```

**SaaS açıklayıcı sahnesi:**
```
An overhead shot of a team around a conference table pointing at charts,
camera slowly pushes in, bright modern office,
clean corporate style, even lighting, 1080p
```

**E-ticaret ürün sahnesi (bu uyarlamanın örneği):**
```
A handmade ceramic coffee cup on a rustic wooden table by a sunny window,
steam rising slowly, camera dolly in from medium to close-up,
warm morning light, soft shadows, lifestyle product photography style
```

Türkiye'ye özgü bir ortam istiyorsan (çay bardağı, sokak, çarşı) modelin klişeye kaçabileceğini, tanınan gerçek mekânları da uydurabileceğini unutma; tanınan bir mekân gerekiyorsa stok görüntü kullan veya kendin çek.

---

## Kamera hareketi sözlüğü

Bu terimleri kullan; video modelleri anlıyor (istemde İngilizcesini yaz):

| Terim | Etkisi |
|------|--------|
| **Static** (sabit) | Kilitli kamera, hareket yok |
| **Pan left/right** | Kamera yatay döner |
| **Tilt up/down** | Kamera dikey döner |
| **Dolly in/out** | Kamera özneye yaklaşır / uzaklaşır |
| **Orbit** | Kamera öznenin çevresinde döner |
| **Tracking shot** (takip) | Kamera hareket eden özneyi izler |
| **Crane/aerial** (vinç/havadan) | Kamera yükselir veya alçalır |
| **Handheld** (elde) | Hafif sarsıntı, belgesel hissi |
| **Zoom** | Mercek yakınlaştırması (dolly'den farklı) |
| **Slow push** (yavaş itiş) | Yavaş dolly in; gerilim veya odak kurar |

---

## Stil anahtar kelimeleri

### Sinematik
- "cinematic color grading"
- "anamorphic lens flare"
- "shallow depth of field"
- "film grain"
- "35mm film"

### Reklam / kurumsal
- "clean commercial lighting"
- "bright and airy"
- "professional corporate aesthetic"
- "even, diffused lighting"

### Belgesel
- "handheld documentary style"
- "natural lighting"
- "candid, unposed"
- "observational camera"

### Sosyal medya / akım
- "vertical 9:16"
- "fast-paced cuts"
- "bold text overlays" (Türkçe yazıyı modele yazdırma; sonradan ekle)
- "high contrast, saturated colors"

---

## Modele özel ipuçları

Sürüme bağlı sınırlar sık değişir; kontrol edilmiş değerler SKILL.md'deki model tablosunda (orijinal pakete göre, 2026-11-19).

### Veo (Google)

- Videoyla birlikte ses üretir; istediğin sesi istemde tarif et. Türkçe konuşma üretimi bu uyarlamada doğrulanmadı; Türkçe dış ses gerekiyorsa ayrı ekle.
- Klipler 4, 6 veya 8 saniye; her isteme tek çekim yaz
- Ayrıntılı, betimleyici istemlerle iyi çalışır
- En-boy oranını belirt (9:16 veya 16:9)
- İlk kareyi, ilk ve son kareyi veya başvuru görsellerini kabul eder

### Runway

- Kamera hareketini kesin belirt
- Görselden video bir başvuru karesiyle çalışır; bir tane ver
- Var olan görüntüyü yeniden stillendirmek veya düzenlemek için videodan videoya modelini kullan
- İstemleri kısa ve belirli tut

### Kling

- Çoğu modelden uzun tek klip (Runway'in listesine göre Kling 4.0'da 30 saniyeye kadar)
- Uzun, kesintisiz bir çekime uyar
- Ses klip ile birlikte üretilir
- Uzun klipte az özneli, sade sahneler daha iyi tutarlı kalır

### Pika

- Hızlı deneme ve yineleme için bir uygulama
- Durağan görsellere hareket ekler
- Kısa kliplere uyar
- Kamera hareketi üzerinde daha az denetim

Model ipuçları orijinal pakete göredir.

---

## Sık istem hataları

| Hata | Neden işe yaramaz | Çözüm |
|---------|-------------|-----|
| "Uygulamamızı kullanan bir kişi" | Fazla belirsiz, görsel ayrıntı yok | Kişiyi, ortamı, ışığı, kamerayı tarif et |
| Yazı veya logo istemek | Yapay zekâ okunur yazıyı üretemez; Türkçe harfleri daha da bozar | Yazıyı sonradan Hyperframes/CapCut ile ekle |
| "Viral olsun" | Görsel bir talimat değil | İstediğin görsel stili tarif et |
| Çok uzun istemler (200+ kelime) | Model odağını kaybeder | 50-100 kelimede tut, belirli ol |
| Kamera yönü yok | Rastgele veya durağan kamera | Hareketi ya da "static" kelimesini her zaman yaz |
| Tek başına "realistic" | Yeterince belirli değil | "Photorealistic, natural lighting, shot on RED camera" |
| Gerçek bir kişiyi veya markayı istemek | Kişilik hakkı, telif ve marka riski | Hayalî kişi ve markasız nesne tarif et (SKILL.md, "Gerçek kişiler, ses klonlama ve müzik") |

---

## İstem iş akışı

1. **Önce örnek bul:** istediğin görünüme benzeyen gerçek bir video bul
2. **Tarif et:** özne, eylem, kamera, stil ve hava olarak parçala
3. **3-4 varyasyon üret:** aynı fikir, farklı açı veya stil
4. **En iyisinde yinele:** sonuca göre istemi incelt
5. **Birleştir:** yapay zekâ görüntüsünü kodla eklenen yazı ve katmanlarla birleştir

---

## En-boy oranları

İstemde veya üretim ayarlarında her zaman belirt:

| Platform | Oran | Çözünürlük |
|----------|-------|-----------|
| YouTube | 16:9 | 1920x1080 veya 3840x2160 |
| TikTok/Reels/Shorts | 9:16 | 1080x1920 |
| Instagram akışı | 1:1 veya 4:5 | 1080x1080 veya 1080x1350 |
| Web sitesi açılış videosu | 16:9 | 1920x1080 |
| LinkedIn | 16:9 veya 1:1 | 1920x1080 |

Tablo orijinal pakete göredir. Platformların güncel sınırları: `pazarlama:sosyal-medya` → `references/platform-sinirlari.md`; dikey videoda güvenli alan: `pazarlama:reklam-kreatifi` → `references/dikey-video-ozellikleri.md`.

---

## Maliyeti düşürmek

- **Düşük çözünürlükte yinele:** yalnız son sürümü yükselt
- **Taslakta ucuz modeli kullan:** orijinal pakete göre Kling saniye başına en ucuzlardan; son sürüm için Veo/Runway'e geç. Fiyatlar sık değişir; satıcının sayfasına bak.
- **Görselden video:** başvuru karesi vermek üretim kredisinden tasarruf ettirir ve daha iyi sonuç verir
- **Benzer istemleri toplu çalıştır:** modeller çoğu zaman hacim indirimi sunar (orijinal pakete göre)
- **Sakla ve yeniden kullan:** ara görüntü klipleri birden çok videoda kullanılabilir
