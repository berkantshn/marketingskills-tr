# Yapay Zekânın Kaynak Gösterdiği YouTube Videoları

Orijinal paketin aktardığına göre YouTube, yapay zekâ cevaplarında en çok kaynak gösterilen üçüncü taraf yüzeylerden biri: Google AI Overviews ve Gemini onu yoğun biçimde kaynak gösteriyor, ChatGPT ve Perplexity de nasıl yapılır sorularında ondan alıntı yapıyor. Türkçe sorularda Türkçe videoların ne ölçüde kaynak gösterildiğine dair doğrulanmış veri yok; kendi istem testinle bak (SKILL.md'deki yerel kaynaklar listesinde Türkçe YouTube videoları da var).

Videoyu nasıl üreteceğini değiştiren ana fikir:

**Modeller videonu izlemez, etrafındaki her şeyi okur.** Kaynak gösterilmeyi görüntü değil metin katmanı kazanır: başlık, döküm (transkript), altyazılar, bölümler, açıklama ve yorumlar. Metin katmanı temiz ve düzenli olan sıradan görünümlü bir video, tarayıcı için anlaşılmaz olan güzel bir videoyu geçer.

## Anatomi

Etkisi büyükten küçüğe sırayla ilerle:

### 1. Döküm (asıl içerik)

Modelin gerçekten okuduğu budur. *Konuşulan kelimeleri* iyileştir:

- **Soruları tam ve alıntılanabilir cümlelerle cevapla.** "Trendyol'da mağaza açmanın beş adımı şunlar: ..." temiz alınır; üç ayrı konuya dağılmış dolambaçlı bir cevap alınmaz.
- Kayıttan önce önemli cevapları yaz veya ana hatlarını çıkar; her temel soru tek bir yerde açık ve düzenli bir sözlü cevap alsın.
- Önemli terimleri sesli söyle: ürün adı, kategori, ilişkilendirilmek istediğin varlıklar. Yalnız slaytta yazıyorsa model onu hiç görmeyebilir.
- Türkçe anlatımda terimi bir kez açıkça söyle; yerleşik İngilizce terimleri ("e-ticaret altyapısı", "SEO", "CRM") altyazıda doğru yazılacak biçimde net telaffuz et.

### 2. Doğru altyazılar

YouTube'un [otomatik altyazı yardım sayfasına](https://support.google.com/youtube/answer/6373554) (İngilizce) göre otomatik altyazılar Türkçe dâhil birçok dilde var, ama makine tarafından üretildikleri için kaliteleri değişir; telaffuz, aksan, lehçe veya arka plan gürültüsü yüzünden konuşulanı yanlış aktarabilirler ve YouTube içerik üreticilerine bunları gözden geçirip düzeltmelerini öneriyor. Düzeltmediğin dağınık altyazılar (yanlış duyulmuş ürün adları, noktalama yok, kırık cümleler) modelin okuduğu metin olur. Temizlenmiş altyazı yükle veya en azından otomatik olanları düzelt. Türkçede özellikle marka ve ürün adlarını, Türkçe karakterleri (ı/i, ş/s, ğ/g) ve sayıları kontrol et. Listedeki en ucuz düzeltme budur.

### 3. Soru biçimli başlık

Modeller başlığı kullanıcının istemiyle eşleştirir. "Trendyol'da Mağaza Nasıl Açılır? Adım Adım Başvuru ve İlk Ürün" her seferinde esprili bir başlığı geçer. Soruyu veya görevi başa koy; markayı kanala bırak. Türk kullanıcının gerçekten yazdığı kalıbı kullan ("nasıl yapılır", "mi ... mi", "ne kadar", "güvenilir mi"; bkz. SKILL.md'deki Türkçe soru kalıpları).

### 4. Bölümler ve zaman damgaları

Bölümler modelin (ve izleyicinin) doğrudan cevaba atlamasını sağlar. Yapı = alıntılanabilirlik: her bölüm başlığı videonun neyi kapsadığına dair etiketli, alıntılanabilir bir iddiadır. Bölüm başlıklarını insanların gerçekten sorduğu alt sorulara uydur.

YouTube'un [video bölümleri yardım sayfasına](https://support.google.com/youtube/answer/9884579) (İngilizce) göre bölümleri açıklamadaki zaman damgalarıyla elle eklerken ilk zaman damgası 00:00 ile başlamalı, artan sırada en az üç zaman damgası olmalı ve bir bölüm en az 10 saniye olmalı.

### 5. Anahtar kelime açısından zengin, düzenli bir açıklama

Videonun ana noktalarını açıklamada *metin olarak* yeniden yaz: kısa bir özet, ardından kapsanan konuların madde listesi, ardından kaynak bağlantıları. Bu, konuyu ve varlıkları düz, taranabilir metinle pekiştirir ve modele cevabın ikinci, daha temiz bir kopyasını verir.

### 6. Özeti içeren sabitlenmiş yorum

Alıntılanabilir bir metin bloğu daha: ana cevabı numaralı adımlarla ve önemli bağlantılarla veren bir yorumu sabitle. Orijinal pakete göre bu yorum dizine girer, düzenlidir ve izleyici açıklamayı hiç açmasa da yerinde kalır.

### 7. Küçük resim ve etkileşim

Orijinal pakete göre etkileşimi büyük dil modelleri doğrudan okumaz, ama YouTube sıralamasını yükselten izlenme sinyallerini besler; YouTube sıralaması da yapay zekâ sistemlerinin öne çıkardığı ve kaynak gösterdiği şeyleri etkiler. Küçük resmin işi tıklama, metin katmanının işi kaynak gösterilmedir.

## Yayımlama kontrol listesi

- [ ] Başlık soru veya görev biçiminde ve gerçek bir aramaya uyuyor
- [ ] Önemli cevaplar tam ve düzenli cümlelerle söylendi
- [ ] Altyazılar yüklendi veya düzeltildi (ürün adları ve Türkçe karakterler doğru)
- [ ] Bölümler eklendi (00:00 ile başlıyor, en az üç), başlıkları alt sorulara göre
- [ ] Açıklama ana noktaları madde listesiyle metin olarak yeniden veriyor
- [ ] Sabitlenmiş yorum özeti ve bağlantıları taşıyor
- [ ] Önemli varlıklar (marka, kategori, ürün) hem söylendi *hem* yazıldı
- [ ] Hem Türkçe hem İngilizce kitlen varsa: ayrı videolar veya en azından ayrı dilde düzeltilmiş altyazı ve açıklama

## Saha notları (orijinal pakete göre, Eylül 2026)

- **Kaynak gösterilme çıtası düşük olabilir.** Orijinal paketin aktardığı canlı bir kontrolde, 8 günlük ve 100'den az izlenmeli bir video, Google AI Overview'da "best email marketing software" (en iyi e-posta pazarlama yazılımı) için kaynak gösterilen ilk kaynaktı (İngilizce sorgu, global örnek). Ana terimlerde taze ve iyi etiketlenmiş videolar test etmeye değer.
- **Demolarını kilitleme.** Ürün demolarını form arkasına koymak yerine anahtar kelimeyi başa alan başlıklarla herkese açık yayımla ("[Kategori] programı demo – [Marka]", ör. "Ön muhasebe programı demo – [Marka]").
- **Sponsorlu içerik üreticisi videolarının getirisini ölçmek zordur.** Orijinal paket ABD'de sponsorlu video başına on binlerce dolarlık fiyatlar ve getiriyi kanıtlamanın güvenilir bir yolunun olmadığını aktarıyor. Türkiye'de fiyatlar farklıdır ama ölçüm sorunu aynıdır. Bütçeyi bir atıf planıyla ayır ([kaynak-ve-tavsiye.md](kaynak-ve-tavsiye.md) içindeki beyana dayalı atıf: "Bizi nereden duydunuz?" alanı) ya da hiç ayırma. Sponsorlu videonun reklam olduğunun açıkça belirtilmesi gerekir: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (hukuki tavsiye değildir); iş birliği süreci için `pazarlama:etkileyici-pazarlama` (henüz yayımlanmadıysa orijinal paketteki `influencer-marketing`).

## İlgili

- "Modeller metin katmanını okur" mantığı podcast'ler için de geçerli: bölümler dökümlenir ve bölüm notları yayımlanır; bu yüzden podcast konukluğu yapay zekâ cevaplarında birikerek değer kazanan bir kazanılmış medyadır. Bkz. `pazarlama:halkla-iliskiler` (henüz yayımlanmadıysa orijinal paketteki `public-relations`) içindeki podcast konukluğu hazırlığı.
- Videoların kendisini üretmek için `pazarlama:video` (henüz yayımlanmadıysa orijinal paketteki `video`).

---

*Anatomi kalıbı, orijinal paketin aktardığına göre Ross Simmonds / Foundation Inc.'in "The Anatomy of a YouTube Video AI Cites" (2026) yazısından damıtılıp atıfla genişletilmiştir.*
