# Platform Sınırları

Her büyük sosyal platformda hashtag sayısı, karakter sınırı, "devamı" kesme noktası ve süre sınırları için hızlı başvuru.

**Kaynak kuralı:** Bir değerin yanında resmî yardım veya geliştirici sayfası varsa o değer o sayfadan 2026-11-30'da okundu. "Orijinal pakete göre" yazan değerler resmî sayfada bulunamadı veya sayfa açılamadı; yayına çıkmadan önce uygulamanın içinde dene veya güncel yardım sayfasını kontrol et. Platformlar bu sınırları sık değiştirir. "Önerilen" satırları uygulayıcı önerisidir, platform kuralı değil.

---

## Türkçe metinde sayım

- **Türkçe harfler bir karakter sayılır.** X'in sayım kuralında Latin harfleri bir karakterdir; X'in açık kaynak `twitter-text` yapılandırmasında ç, ğ, ı, İ, ö, ş, ü'yü de kapsayan aralık tek ağırlıklıdır ([X: karakter sayımı](https://docs.x.com/fundamentals/counting-characters), [twitter-text v3 yapılandırması](https://github.com/twitter/twitter-text/blob/master/config/v3.json), İngilizce).
- **X'te emoji ve ₺ işareti iki karakter sayılır.** Bütün emojiler 2 sayılır; ₺ (U+20BA) tek ağırlıklı aralıkların dışında kaldığı için yapılandırmadaki varsayılan ağırlıkla 2 sayılır. Sınırda yazıyorsan "TL" yaz.
- **Bağlantı:** X'te her geçerli bağlantı uzunluğundan bağımsız olarak 23 karakter sayılır (aynı sayfa).
- **TikTok geliştirici API'si** karakteri UTF-16 birimiyle sayar ([TikTok Content Posting API](https://developers.tiktok.com/doc/content-posting-api-reference-direct-post), İngilizce); emoji çoğu zaman 2 birim tutar.
- **Hashtag ve bahsetmeler** karakter sınırına dâhildir.
- **Hashtag'de Türkçe karakter:** Kitle hem "#ankaradakahvalti" hem "#ankaradakahvaltı" yazabilir; hangisinin kullanıldığına uygulamanın arama ekranından bak, birini seç ve tutarlı kullan. Karaktersiz yazım kuralları için `pazarlama:seo-denetimi` → `references/turkce-seo.md`.

---

## Instagram

| Öğe | Sınır |
|---|---|
| En çok hashtag | 5 (gönderi başına; Türkçe yardım sayfası: "Bir gönderide en fazla 5 etiket kullanabilirsiniz") ([Instagram'da hashtag kullanımı](https://www.facebook.com/help/instagram/351460621611097)) |
| Önerilen hashtag | 3-5 |
| En çok açıklama karakteri | 2.200 (Meta geliştirici belgesi, API ile paylaşım için) ([Instagram Graph API: medya](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media), İngilizce) |
| "Devamı"ndan önce görünen | ~125 karakter (orijinal pakete göre) |
| Carousel | En çok 20 görsel veya video (aynı geliştirici belgesi) |
| Reels oranı | 1,91:1 ile 9:16 arası; en az 30 kare/sn ve 720 piksel ([Reels yükleme kalitesi](https://www.facebook.com/help/instagram/1038071743007909)) |
| Reels süresi | API ile en çok 15 dakika, en az 3 saniye (aynı geliştirici belgesi); uygulama içi üst sınır için uygulamayı veya güncel yardım sayfasını kontrol et |

> Aynı geliştirici belgesi API ile paylaşılan açıklamada hâlâ "30 hashtag" yazıyor; uygulama içinde geçerli olan yardım sayfasındaki 5 sınırıdır. API ile zamanlıyorsan da 5'i aşma.

---

## Facebook

| Öğe | Sınır |
|---|---|
| En çok hashtag | Resmî sınır bulunamadı |
| Önerilen hashtag | 1-2 |
| En çok gönderi karakteri | 63.206 (orijinal pakete göre) |
| Etkileşim için ideal | 40-80 karakter (orijinal pakete göre) |

---

## TikTok

| Öğe | Sınır |
|---|---|
| En çok hashtag | 5 (orijinal pakete göre, Ağustos 2025'ten beri) |
| Önerilen hashtag | 3-5 |
| En çok açıklama karakteri | Uygulama içinde 4.000 (orijinal pakete göre); API ile paylaşımda en çok 2.200 UTF-16 birimi ([TikTok Content Posting API](https://developers.tiktok.com/doc/content-posting-api-reference-direct-post), İngilizce) |
| "Devamı"ndan önce görünen | ~150 karakter (orijinal pakete göre) |

> TikTok'un tüketici yardım sayfaları otomatik okunamadı. Zamanlama aracıyla paylaşıyorsan API sınırı (2.200) geçerlidir; uzun açıklamayı uygulamadan yaz.

---

## LinkedIn

| Öğe | Sınır |
|---|---|
| En çok hashtag | Resmî sınır bulunamadı |
| Önerilen hashtag | 3-5 |
| En çok gönderi karakteri | 3.000 ([LinkedIn: gönderi paylaşma](https://www.linkedin.com/help/linkedin/answer/a528176), İngilizce) |
| "Devamı"ndan önce görünen | ~210 karakter (orijinal pakete göre) |
| Belge gönderisi | En çok 100 MB ve 300 sayfa; PPT, PPTX, DOC, DOCX, PDF ([LinkedIn: belge yükleme](https://www.linkedin.com/help/linkedin/answer/a518909), İngilizce) |

---

## X

| Öğe | Sınır |
|---|---|
| En çok hashtag | Resmî sınır bulunamadı |
| Önerilen hashtag | 1-2 |
| En çok gönderi karakteri | 280 ([X: karakter sayımı](https://docs.x.com/fundamentals/counting-characters), İngilizce); Premium abonelerde 25.000 (orijinal pakete göre; X yardım sayfası otomatik okunamadı) |
| Bağlantı | 23 karakter (aynı sayfa) |
| "Devamı"ndan önce görünen | 280 karakterlik gönderinin tamamı |

---

## YouTube

| Öğe | Sınır |
|---|---|
| Hashtag | 60'tan fazla hashtag olan videoda YouTube bütün hashtag'leri yok sayar; aşırı etiketleme videonun aramadan veya yüklemelerden kaldırılmasına yol açabilir ([YouTube: hashtag](https://support.google.com/youtube/answer/6390658), İngilizce) |
| Önerilen hashtag | 3-5 |
| En çok başlık karakteri | 100 ([YouTube: video ayarları](https://support.google.com/youtube/answer/57404), İngilizce); kesilmeden görünen ~70 (orijinal pakete göre) |
| En çok açıklama karakteri | 5.000 (aynı sayfa) |
| "Daha fazla göster"den önce görünen | ~100 karakter (orijinal pakete göre) |
| Shorts | En çok 3 dakika, dikey; en yüksek çözünürlük 1080p ([YouTube Shorts](https://support.google.com/youtube/answer/10059070), İngilizce) |

> YouTube'a göre en ilgi çekici bulunan en çok üç hashtag başlığın yanında görünür, hepsi açıklamada kalır (aynı hashtag sayfası). Orijinal paket "15'ten fazla hashtag'de hepsi yok sayılır" diyor; güncel resmî sayfa bu eşiği 60 olarak veriyor. Shorts için 1-5 hashtag yeter (orijinal pakete göre).

---

## Pinterest

| Öğe | Sınır |
|---|---|
| En çok hashtag | Pin başına 20 (orijinal pakete göre) |
| Önerilen hashtag | 2-5 |
| En çok pin başlığı karakteri | 100 (orijinal pakete göre) |
| En çok açıklama karakteri | 500 (orijinal pakete göre) |
| "Devamı"ndan önce görünen | Masaüstünde ~50 karakter (orijinal pakete göre) |

> Orijinal pakete göre Pinterest hashtag'lerin önemini azalttı; açıklamada doğal cümle içinde anahtar kelime kullan.

---

## Threads (Meta)

| Öğe | Sınır |
|---|---|
| Konu etiketi | Gönderi başına 1; 1-50 karakter, nokta ve "&" yok ([Threads API: gönderiler](https://developers.facebook.com/docs/threads/posts/), İngilizce) |
| En çok gönderi karakteri | 500 (aynı sayfa) |
| Metin eki ile | 500 + 10.000 genişletilebilir metin (orijinal pakete göre) |
| Bağlantı | Gönderi başına en çok 5 (aynı sayfa, API ile paylaşım) |
| Carousel | En az 2, en çok 20 görsel veya video (aynı sayfa) |
| Video | API ile en çok 5 dakika (aynı sayfa) |
| Genişletmeden görünen | İlk 1-2 satır (orijinal pakete göre) |

> Threads hashtag'le değil, takip edilen hesapların içeriği ve öneriler karışımıyla çalışır (orijinal pakete göre).

---

## WhatsApp

| Öğe | Sınır |
|---|---|
| Durum | 24 saat sonra kaybolur; video durumu en çok 90 saniye ([WhatsApp Durum hakkında](https://faq.whatsapp.com/454876960047011)) |
| Kanal güncellemesi düzenleme ve silme | Gönderildikten sonra 30 güne kadar ([kanal yönetici kontrolleri](https://faq.whatsapp.com/360977646301595)) |

---

## Kullanım ipuçları

- **Hashtag'ler** her platformda karakter sınırına dâhildir.
- **Mesajı başa koy:** "Devamı" kesme noktasından önce asıl iddia görünsün.
- Instagram ve TikTok'ta az ve isabetli hashtag, hashtag yığmaktan iyidir.
- LinkedIn'de hashtag'ler gönderinin sonunda, metin içindekinden daha iyi çalışır (orijinal pakete göre).
- Facebook'ta hashtag'in erişime etkisi azdır; az kullan.
- Türkçe örnek metinleri yayına koymadan önce say: X için emoji ve ₺'yi 2, bağlantıyı 23 karakter hesapla.
