# ASO Denetim Raporu Şablonu

Bütün ASO denetim raporlarında bu yapıyı kullan. Raporu kullanıcının hitabıyla (sen/siz) ve sade Türkçeyle yaz.

---

## Başlık

```
# ASO Denetimi: {Uygulama adı}
**Mağaza:** {Apple App Store / Google Play / Huawei AppGallery}
**Vitrin ve dil:** {Türkiye, Türkçe}
**Bağlantı:** {sayfa adresi}
**Denetim tarihi:** {tarih}
**Marka kademesi:** {Baskın / Yerleşik / Meydan okuyan} — {tek satırlık gerekçe}
**Toplam puan:** {puan}/100 (Not: {A/B/C/D/F})
```

---

## Puan kartı

```
| Boyut | Puan | Not | Ana sorun |
|-------|------|-----|-----------|
| Ad ve alt başlık | X/10 | {not} | {tek satır özet} |
| Açıklama | X/10 | {not} | {tek satır özet} |
| Görseller | X/10 | {not} | {tek satır özet} |
| Puan ve yorumlar | X/10 | {not} | {tek satır özet} |
| Meta veri ve güncellik | X/10 | {not} | {tek satır özet} |
| Dönüşüm sinyalleri | X/10 | {not} | {tek satır özet} |
| **TOPLAM** | **{ağırlıklı}/100** | **{not}** | |
```

Boyut başına not ölçeği: 9-10 = A, 7-8 = B, 5-6 = C, 3-4 = D, 1-2 = F

---

## İlk 3 hızlı kazanım

Bir saatten kısa süren, etkisi en yüksek değişiklikler:

```
### 1. {Eylem fiili}: {somut değişiklik}
**Etki:** {Yüksek/Orta} | **Emek:** {<15 dk / <30 dk / <1 saat}
**Şu an:** {mevcut hâli}
**Öneri:** {birebir yeni metin, karakter sayısıyla}
**Neden:** {etkisini anlatan tek cümle}

### 2. ...
### 3. ...
```

---

## Ayrıntılı bulgular

### Ad ve alt başlık

```
**Mevcut ad:** "{ad}" ({X}/30 karakter)
**Mevcut alt başlık / kısa açıklama:** "{alt başlık}" ({X}/30 veya /80 karakter)

**Bulunan sorunlar:**
- {sorun 1}
- {sorun 2}

**Önerilen ad:** "{yeni ad}" ({X}/30 karakter) — {gerekçe}
**Önerilen alt başlık:** "{yeni alt başlık}" ({X}/30 veya /80 karakter) — {gerekçe}
**Önerilen anahtar kelime alanı (Apple):** "{kelime,kelime,...}" ({X}/100 bayt; Türkçe harfler 2 bayt sayıldı)
```

### Açıklama

```
**İlk 3 satır (katlanmadan önce):**
> {alıntı}

**Bulunan sorunlar:**
- {sorun 1}
- {sorun 2}

**Anahtar kelime yoğunluğu (yalnız Google Play):** %{X} — hedef: %2-3
**Öne çıkan kelimeler:** {kelime1} ({X} kez), {kelime2} ({X} kez), ...
**Eksik değerli kelimeler:** {kelime1}, {kelime2}, ...

**Önerilen ilk 3 satır:**
> {yeniden yazılmış metin}
```

### Görseller

```
**Ekran görüntüleri:** {sayı} ({mağaza} aramada ilk {3/hepsini} gösterir)
**Önizleme videosu:** {Var/Yok}
**Simge:** {değerlendirme}
**Öne çıkan görsel (Google Play):** {Var/Yok}
**Dil:** {Görseller Türkçe mi, TL mi}

**Ekran görüntüsü denetimi:**
1. {1. ekran görüntüsü} — {uygun/sorun}
2. {2. ekran görüntüsü} — {uygun/sorun}
...

**Öneriler:**
- {somut görsel değişikliği 1}
- {somut görsel değişikliği 2}
```

### Puan ve yorumlar

```
**Ortalama puan (Türkiye vitrini):** {X,X} yıldız ({sayı} puan)
**Son yorumların havası:** {Olumlu/Karışık/Olumsuz}
**Sık şikâyetler:** {tema1}, {tema2}
**Geliştirici cevapları:** {Var, düzenli / Ara sıra / Yok}; {Türkçe mi, hitap tutarlı mı}
**Şikayetvar'da aynı temalar:** {Var/Yok/Bakılmadı}

**Öneriler:**
- {somut eylem 1}
- {somut eylem 2}
```

### Meta veri ve güncellik

```
**Son güncelleme:** {tarih} ({X gün/ay önce})
**Yerelleştirme:** {diller}; Türkçe {elle yazılmış / makine çevirisi / yok}
**Kategori:** {mevcut kategori}
**Uygulama içi etkinlik / LiveOps:** {Var/Yok}

**Öneriler:**
- {somut eylem 1}
- {somut eylem 2}
```

### Dönüşüm sinyalleri

```
**Fiyat modeli:** {Ücretsiz / Freemium / Ücretli}
**Uygulama içi satın alma sayısı:** {sayı}; fiyatlar {TL}
**İndirme (Google Play):** {aralık}
**Görünür sosyal kanıt:** {ödül, basın, rozet — ya da "yok"}

**Öneriler:**
- {somut eylem 1}
- {somut eylem 2}
```

---

## Anahtar kelime önerileri

```
| Kelime | Yazım varyantı | Gerekçe | Nereye | Öncelik |
|--------|----------------|---------|--------|---------|
| {kelime} | {Türkçe karaktersiz / ekli hâli / yok} | {neden bu kelime} | {ad/alt başlık/açıklama/anahtar kelime alanı} | {Yüksek/Orta/Düşük} |
| ... | ... | ... | ... | ... |
```

Not: Ücretli ASO aracı olmadan kesin arama hacmi bilinemez. Bu öneriler kategori analizine, rakip metinlerine, mağaza arama önerilerine ve anlamsal uygunluğa dayanır. Türkçe karaktersiz yazımların mağazada ayrı eşleşip eşleşmediği test edilmeden bilinmez (bkz. [turkce-anahtar-kelime.md](turkce-anahtar-kelime.md)). Hacim verisi için AppTweak, Sensor Tower, MobileAction veya AppFollow gibi araçlarla doğrula; araçların Türkiye vitrinini ve Türkçe kelimeleri destekleyip desteklemediğini kontrol et.

---

## Rakip karşılaştırması (varsa)

```
| Ölçüt | {Senin uygulaman} | {Rakip 1} | {Rakip 2} |
|-------|-------------------|-----------|-----------|
| Addaki kelimeler | ... | ... | ... |
| Puan (Türkiye) | ... | ... | ... |
| Ekran görüntüleri | ... | ... | ... |
| Video | ... | ... | ... |
| Açıklamadaki kelimeler | ... | ... | ... |
| Son güncelleme | ... | ... | ... |
| Toplam ASO puanı | ... | ... | ... |
```

---

## Öncelikli eylem planı

Etkiye göre (yüksekten düşüğe), emeğe göre gruplanmış:

```
### Bu hafta (hızlı kazanımlar)
1. {eylem} — {beklenen etki}
2. {eylem} — {beklenen etki}

### Bu ay (orta emek)
3. {eylem} — {beklenen etki}
4. {eylem} — {beklenen etki}

### Önümüzdeki çeyrek (yüksek emek)
5. {eylem} — {beklenen etki}
6. {eylem} — {beklenen etki}
```

---

## Sınırlar

Bu bölümü her raporda yaz:

> **Bu denetimin ücretli ASO aracı olmadan ölçemedikleri:**
>
> - Kesin anahtar kelime arama hacmi ve zorluk puanları
> - Geçmiş anahtar kelime sıralamaları
> - İndirme ve gelir tahminleri
> - Apple anahtar kelime alanının içeriği (herkese açık değil)
> - Sayfa dönüşüm oranı (yalnız uygulama sahibi panelde görür)
> - Önceki A/B testlerinin sonuçları
> - Türkçe karaktersiz yazımların mağazada nasıl eşleştiği (yalnız test ile görülür)
>
> Bu veriler için AppTweak, Sensor Tower, MobileAction gibi araçlara bakılabilir; fiyatlarını ve Türkiye desteğini güncel sitelerinden kontrol et.
