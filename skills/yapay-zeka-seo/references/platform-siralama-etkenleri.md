# Her Yapay Zekâ Motoru Kaynağını Nasıl Seçiyor

Her yapay zekâ arama motorunun kendi arama dizini, sıralama mantığı ve içerik tercihleri var. Bu dosya her birinde kaynak gösterilmek için neyin önemli olduğunu anlatır.

Orijinal paketin bu dosyada dayandığı kaynaklar: Princeton GEO çalışması (KDD 2024), SE Ranking'in alan adı çalışması (Kasım 2025), Sellm.io'nun sıralama etkeni modeli ve Profound'un kaynak gösterilme verisi (2025). Çoğu, ilişkisel (korelasyonel) yöntemle yapılmış araç satıcısı araştırmasıdır ve İngilizce, ABD ağırlıklı örneklemlere dayanır. Aşağıda "orijinal paketin aktardığına göre" diye işaretlenen her rakam bu türdendir; Türkçe sorgular için doğrulanmış karşılığı yoktur.

**Kanıt sırası.** İddiaları şu sırayla tart: (1) motorun resmî belgesi ve site sahibi rehberi, (2) kontrollü deneyler ve birincil araştırma, (3) büyük gözlem veri setleri, (4) uygulayıcı vaka çalışmaları ve yorumlar. Resmî belge ile gözlem verisi çelişirse uygunluk ve tarayıcı ayarlarında belgeyi izle, gözlemi test et. Aşağıdaki her rakam hareket eden bir sistemin tarihli bir fotoğrafıdır; müşteriye söylemeden önce yeniden kontrol et.

---

## Temeller

Her motorun üç ortak şartı var:

1. **İçeriğin dizinlerinde olmalı.** Her motor farklı bir arama altyapısı kullanır (Google, Bing, Brave veya kendi dizini). Dizinde değilsen kaynak gösterilemezsin.
2. **İçeriğin keşif için taranabilir olmalı.** İlgili arama keşif tarayıcısına robots.txt'de ve WAF'ta (web uygulama güvenlik duvarı) izin ver; model eğitimi ayarları ayrıdır.
3. **İçeriğin alıntılanabilir olmalı.** Yapay zekâ sayfa değil pasaj çeker. Net yapı ve tek başına anlaşılan paragraflar kazanır.

Bunların ötesinde her motor farklı işaretlere ağırlık verir.

---

## Google AI Overviews ve AI Mode

Google'ın kendi dizininden beslenir; Google'a göre ek teknik şart yoktur, sayfanın dizinde ve snippet ile gösterilmeye uygun olması yeterlidir ([AI özellikleri ve siten](https://developers.google.com/search/docs/appearance/ai-features), İngilizce). Gösterilen bilgiyi sınırlamak için `nosnippet`, `data-nosnippet`, `max-snippet` ve `noindex` kullanılır. Türkiye ve Türkçe kullanılabilirliği için SKILL.md'deki "Türkiye'de erişilen yüzeyler" bölümüne bak.

Orijinal paketin aktardığına göre BrightEdge, Şubat 2026'da izlediği sorguların yaklaşık %48'inde AI Overview gördü; oran sektöre göre çok değişiyordu (B2B teknoloji ve sağlık sorgularının çoğunda var, alışveriş sorgularında az).

**Farkı:** Klasik SEO işaretlerin (bağlantılar, sayfa otoritesi, konu ilgisi) zaten Google'da. Orijinal pakete göre yapay zekâ katmanı bunun üstüne kaynak gösteren ve yapılandırılmış içeriği tercih ediyor. GEO çalışmasında (Aggarwal ve ark., 2023) kaynak, alıntı ve istatistik eklemek görünürlüğü çalışmanın kendi ölçütüyle kabaca %30-40 artırdı; makaledeki tek tek örneklerde çok daha büyük sıçramalar var ama bunlar tipik veya toplanabilir değil.

**AI Overviews klasik ilk 10'u olduğu gibi tekrarlamaz.** Bazı çalışmalar AI Overview kaynakları ile organik sonuçların örtüşmesini %15'e kadar düşük buldu; ama oran çalışmaya, tarihe ve sorgu kümesine göre çok değişiyor. İlk sayfaya giremeyen sayfalar net, alıntılanabilir cevaplarla kaynak gösterilebilir. Yine de uygulayıcılar daha iyi organik sıralamanın daha iyi yapay zekâ görünürlüğü getirdiğini tutarlı biçimde görüyor; düşük örtüşme rakamını SEO'yu atlamanın gerekçesi yapma.

**Odaklan:**
- Yapısal veri (Article, Product, Organization) bağlam verir; ama Google yapay zekâ özellikleri için özel işaretleme gerekmediğini söylüyor. Google SSS zengin sonucunu artık göstermiyor (`pazarlama:yapisal-veri`); FAQPage işaretlemesinden yapay zekâ artışı vaat etme
- Güçlü iç bağlantılarla konu kümeleri kur
- İçerikte adı belli, kaynaklı alıntılar kullan (yalnız iddia değil)
- Gerçek uzmanlığı olan yazar biyografileri ekle; E-E-A-T ağırlıklıdır
- Mümkünse Google Bilgi Grafiği'ne gir (doğru bir Vikipedi maddesi yardım eder; kendi markan hakkında kendin düzenleme)
- "Nasıl yapılır" ve "nedir" sorularını hedefle; orijinal pakete göre AI Overview en sık bunlarda çıkıyor
- Türkiye'den kontrol et: sonuçlar konuma ve dile göre değişir; Search Console'da ülke = Türkiye filtresini kullan (`pazarlama:seo-denetimi`)

**OKF'yi izle.** Google Haziran 2026'da [Open Knowledge Format](https://cloud.google.com/blog/products/data-analytics/how-the-open-knowledge-format-can-improve-data-sharing)'ı (İngilizce) tanıttı: ajanların okuyabileceği site paketleri için bir Markdown biçimi. AI Overviews'un bugün bunu hesaba kattığına dair doğrulanmış bir işaret yok. Ne zaman denemeye değer olduğu SKILL.md'deki makinece okunabilir dosyalar bölümünde anılan ilgili referans dosyasında.

---

## ChatGPT

OpenAI'nin belgesine göre ChatGPT'nin arama özelliklerinde siteleri gösteren tarayıcı `OAI-SearchBot`'tur; bu tarayıcıyı engelleyen siteler ChatGPT arama cevaplarında gösterilmez (yalnız gezinme bağlantısı olarak görünebilir) ve robots.txt değişikliklerinin aramaya yansıması yaklaşık 24 saat sürebilir ([OpenAI tarayıcıları](https://developers.openai.com/api/docs/bots), İngilizce). Orijinal pakete göre web araması Bing tabanlı bir dizinden de yararlanıyor; bu yüzden Bing Webmaster Tools'ta dizinde olduğunu kontrol et.

**Farkı:** Orijinal paketin aktardığına göre bağlantı otoritesi kaynak gösterilmeyle güçlü ilişkili. SE Ranking'in 129.000 alan adı çalışmasında (Kasım 2025) en güçlü gösterge yönlendiren alan adı sayısıydı: 2.500'e kadar yönlendiren alan adı olan siteler ortalama 1,6-1,8, 350.000'den fazla olanlar 8,4 kez kaynak gösterildi; yaklaşık 32.000'i geçince kaynak gösterilme neredeyse ikiye katlandı. Bu bir korelasyondur; büyük markaların hem bağlantısı hem diğer her şeyi var.

**Güncellik önemli bir fark yaratıyor.** Orijinal paketin aktardığı birkaç satıcı çalışması, yakın tarihte güncellenmiş sayfaların eskilerden kat kat fazla kaynak gösterildiğini bildiriyor. Çarpanlar çalışmadan çalışmaya değişiyor ve hiçbiri iyi belgelenmemiş; güncelliği güçlü bir eğilim say, tek bir çarpanla tahmin yapma.

**Sayfa düzeyinde en önemlisi içerik-cevap uyumu.** Orijinal paketin aktardığına göre Sellm.io 10.000 sorguda 400.000'den fazla URL ile bir model eğitti (tarihsiz satıcı çalışması): sayfanın özü ve yapısının ChatGPT'nin kendi cevabına ne kadar benzediği, alan adı otoritesinin ve sayfa yapısının çok önünde, en güçlü göstergeydi. Sorunun hak ettiği doğrudan cevabı yaz.

**Sitenin dışında nereye bakıyor:** Orijinal paketin aktardığına göre Profound'un Ağustos 2024-Haziran 2025 verisinde (680 milyon kaynak gösterilme) ChatGPT kaynaklarının %7,8'i Vikipedi, %1,8'i Reddit, %1,1'i Forbes'tu. Bu paylar o zamandan beri değişti: orijinal pakete göre ChatGPT'nin Ağustos 2026 getirme değişiklikleri Reddit'i neredeyse kaynak olmaktan çıkardı (kaynak oynaklığı ilgili referans dosyasında, ajan hazırlığı). Profound'un sonraki veri setinde kaynakların çoğu şirket sitelerine gitti ([kaynak-ve-tavsiye.md](kaynak-ve-tavsiye.md)); üçüncü taraf anılmalar ise tavsiyeleri şekillendirmeye devam ediyor. Türkçe sorularda hangi yerel kaynakların çıktığını kendi testinle bul.

**Odaklan:**
- Kazanılmış bağlantı ve otoriteye yatırım yap (`pazarlama:baglanti-kazanma`, henüz yayımlanmadıysa orijinal paketteki `link-building`)
- Rekabetçi içeriği en az ayda bir güncelle
- İçeriğini ChatGPT'nin cevaplarını kurduğu gibi kur: sohbet diliyle, doğrudan, düzenli
- Kaynağı belli, doğrulanabilir istatistikler ekle
- Açıklayıcı başlıklarla temiz başlık hiyerarşisi (H1 > H2 > H3)

---

## Perplexity

Perplexity her cevapta tıklanabilir kaynak verir; bu yüzden en şeffaf yapay zekâ arama motorudur. Perplexity'nin belgesine göre `PerplexityBot` siteleri Perplexity arama sonuçlarında gösterip bağlantılamak için tarar ve yapay zekâ temel modelleri için içerik toplamaz; arama sonuçlarında çıkmak için robots.txt'de ona izin verilmesini öneriyor ([Perplexity tarayıcıları](https://docs.perplexity.ai/docs/resources/perplexity-crawlers), İngilizce).

Orijinal pakete göre Perplexity kendi dizinini Google sonuçlarıyla birleştiriyor ve sonuçları birkaç yeniden sıralama aşamasından geçiriyor (ilgi, klasik sıralama etkenleri, sonra kalite eşiğini geçmeyen sonuç kümesini atabilen makine öğrenmesi değerlendirmesi). Orijinal paketin aktardığı üçüncü taraf analizler (2025, Perplexity doğrulamadı) bazı otoriteli alan adlarına sıralama desteği verildiğini ve güncel içeriğe şans tanıyan bir zaman etkeni olduğunu bildiriyor.

**İçerik tercihleri (orijinal paketin gözlemleri; resmî belge değil):**
- **FAQPage yapısal verisi (JSON-LD)** olan sayfalar daha sık kaynak gösteriliyor
- **Herkese açık PDF'ler** (teknik rapor, araştırma) öne çıkıyor; otoriteli PDF'in form arkasındaysa herkese açık bir sürümünü düşün
- **Yayın sıklığı** anahtar kelime hedeflemesinden daha önemli
- **Tek başına anlaşılan paragraflar** temiz alıntılanıyor

**Odaklan:**
- robots.txt'de `PerplexityBot`'a izin ver
- Soru-cevap içeren sayfalarda görünür SSS bölümü ve uygun işaretleme kullan
- PDF kaynaklarını (rehber, rapor) herkese açık barındır
- Yayın ve güncelleme tarihli Article işaretlemesi ekle
- Tek başına cevap olabilen net paragraflar yaz
- Kendi nişinde derin konu otoritesi kur

---

## Microsoft Copilot

Copilot Edge, Windows, Microsoft 365 ve Bing aramasına gömülüdür ve Bing dizinine dayanır; Bing içeriğini dizine eklememişse Copilot onu kaynak gösteremez.

**Farkı (orijinal paketin aktardığına göre):** Copilot LinkedIn'i çok kaynak gösteriyor (Ahrefs verisine göre Mayıs-Ekim 2026'da LinkedIn kaynak gösterilmeleri ikiye katlanmış ve Reddit'inkinin yaklaşık 6,5 katı); GitHub içeriği de uygun. Orijinal paket sayfa hızına (2 saniyenin altı) daha çok ağırlık verildiğini söylüyor; bu Microsoft'un resmî belgesine dayanmıyor.

**Odaklan:**
- Siteni Bing Webmaster Tools'a ekle (birçok site yalnız Google Search Console'a eklenmiştir)
- **AI Performance** raporunu oku: Microsoft'un [Şubat 2026 duyurusuna](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview) (İngilizce) göre içeriğinin Copilot'ta, Bing'in yapay zekâ özetlerinde ve bazı ortak entegrasyonlarda nasıl göründüğünü gösteriyor. **Grounding queries** (dayanak sorguları), Bing'in kullanıcının isteğini yorumlayarak yaptığı aramalardır, kullanıcının yazdığı metin değildir; motorun gerçekte ne aradığını gösterir. Orijinal pakete göre tıklama verisi yok; raporun bölümleri sonradan genişledi, güncel hâlini kendin aç
- Yeni ve güncellenen içeriğin hızlı dizine eklenmesi için IndexNow protokolünü kullan ([indexnow.org](https://www.indexnow.org), İngilizce)
- Sayfa hızını iyileştir (Core Web Vitals için `pazarlama:seo-denetimi`)
- Net varlık tanımları yaz: bir terimi tanımlıyorsan tanımı açık ve alıntılanabilir yap
- B2B'deysen LinkedIn'de (makale, gönderi, eksiksiz şirket sayfası; ayrıntı ilgili referans dosyasında, LinkedIn) ve uygunsa GitHub'da var ol
- Bingbot'un tam tarama erişimi olduğundan emin ol

---

## Claude

Anthropic'in belgesine göre üç botu var: `ClaudeBot` model geliştirme için web içeriği toplar (engellemek sitenin gelecekteki içeriğinin eğitim veri setlerinden çıkarılmasını işaret eder), `Claude-User` bir kullanıcı Claude'a soru sorduğunda siteye erişir (engellemek kullanıcıya yönelik aramada görünürlüğü düşürebilir), `Claude-SearchBot` arama sonuçlarının kalitesini artırmak için tarar (engellemek arama sonuçlarındaki görünürlüğü düşürebilir) ([Anthropic tarayıcıları](https://privacy.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler), İngilizce).

Orijinal paketin aktardığına göre Brave Search, Mart 2025'te Anthropic'in web araması alt işleyen listesine eklendi (TechCrunch, Simon Willison) ve bağımsız testler Claude'un kaynaklarını Brave sonuçlarıyla eşleştirdi. Anthropic Brave'i tek kaynak olarak belgelemiyor; Brave'deki görünürlüğü kontrol edilecek güçlü bir işaret say, resmin tamamı değil.

**Farkı (orijinal paketin gözlemi):** Claude kaynak gösterirken çok seçici; belirli sayılar ve net kaynak içeren, veri yoğun içerik genel içerikten çok daha iyi sonuç veriyor.

**Odaklan:**
- İçeriğinin Brave Search'te çıktığını doğrula (search.brave.com'da markanı ve ana terimlerini ara)
- Çıkmıyorsa search.brave.com/submit-url adresinden tarama iste. Orijinal pakete göre bu yalnız Brave'in tarayıcısını uyarıyor; site sahibi paneli veya site haritası gönderimi yok. İşe yarayıp yaramadığını analitikte search.brave.com yönlendirmelerinden izle
- Arama keşfi için `Claude-SearchBot`, kullanıcı getirmesi için `Claude-User`, olası model eğitimi için `ClaudeBot` kararını ayrı ayrı ver
- Bilgi yoğunluğunu artır: belirli sayılar, adı belli kaynaklar, tarihli istatistikler
- Açıklayıcı başlıklarla net, alıntılanabilir yapı kullan
- Konunda en doğru bilgiyi veren kaynak olmayı hedefle
- Kendini birinci sıraya koyan "en iyi X" listelerine güvenme. Orijinal paketin aktardığı canlı bir testte (Eylül 2026) Claude, bir "en iyi [kategori]" sorgusunda sonuçlara kendini birinci koyan satıcıların hâkim olduğunu belirtip jürili ödüllere ve uygulayıcı itibarına dayandı

---

## Meta AI ve Muse

Meta AI; Facebook, Instagram, WhatsApp, Messenger ve Meta gözlüklerinde soru cevaplar. Türkiye'de WhatsApp ve Instagram çok yaygın olduğu için bu yüzeyi izlemeye değer; ama Meta AI'ın Türkiye'de/Türkçe kullanılabilirliği değişebilir, resmî sayfayı kontrol et.

Orijinal paketin TechCrunch'a (Eylül 2026) dayanarak aktardığına göre Meta'nın Muse Spark modeli üzerine kurulu kişisel ajanı Muse, Eylül 2026'da çıktı ve kullanıcı adına uygulamalara bağlanıp ürün önerip satın alabiliyor; Shopify ürün kataloğunun tamamında arama yapabiliyor ve ABD'li perakende bağlayıcılarıyla çalışıyor. İlk uygulamalı testler Muse'u alışveriş işlerinde güvenilmez buldu (orijinal pakete göre Tom's Guide ve CNN, Eylül 2026). Türkiye'de kullanılabilirliği değişebilir; resmî sayfayı kontrol et.

Meta, Meta AI'ın hangi arama dizinini kullandığını veya kaynağı nasıl seçtiğini belgelemedi. "Muse'da sıralama" iddialarını doğrulanmamış say.

**Odaklan:**
- `meta-webindexer`'a izin ver. Meta'nın belgesine göre bu tarayıcı Meta AI arama sonuçlarının kalitesini artırmak için tarar ve izin vermek Meta'nın içeriğini kaynak gösterip bağlantılamasına yardım eder ([Meta tarayıcıları](https://developers.facebook.com/docs/sharing/webmasters/web-crawlers), İngilizce). `meta-externalagent` (temel model eğitimi gibi kullanımlar) kararını ayrı ver
- Fiziksel ürün satıyorsan ürün verinin (başlık, özellikler, varyantlar, fiyat, stok) tüm kanallarda eksiksiz ve güncel olduğundan emin ol ([cok-dilli-ve-alisveris.md](cok-dilli-ve-alisveris.md))
- SKILL.md'deki ajan deneyimleri bölümünün temel okunabilirlik kurallarını uygula
- Meta AI uygulamasında gerçek sorularla test et ve sonuçları tarihleriyle kaydet; Meta'nın kaynak gösterilme raporu yok

---

## robots.txt'de yapay zekâ botları

Tek bir hazır izin listesini kopyalama. Ayarları belgelenmiş amaca göre seç; robots.txt'nin yanında WAF ve CDN kurallarını da kontrol et. Varsayılan olarak ajanlara izin veren joker kural (`User-agent: *`) kullan; adlı grupları yalnız bilinçli istisnalar için ekle. Aşağıdaki örnek, eğitimden çıkmayı seçmiş bir site içindir:

```text
# Varsayılan: tüm ajanlara izin
User-agent: *
Allow: /

# Olası model eğitimi (site sahibinin tercihi: engelle)
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: meta-externalagent
Disallow: /

# Gemini eğitimi ve dayanak kullanımı (site sahibinin tercihi: engelle)
User-agent: Google-Extended
Disallow: /
```

Eğitimi engellemek istemiyorsan yalnız ilk grup yeter. `OAI-SearchBot`, `PerplexityBot`, `Claude-SearchBot`, `meta-webindexer`, `Googlebot` ve `Bingbot` gibi keşif tarayıcılarını adlı bir grupla kısıtlıyorsan bunun arama görünürlüğünü düşüreceğini bil.

Kullanıcının tetiklediği getiriciler (`ChatGPT-User`, `Claude-User`, `Perplexity-User`, `meta-externalfetcher`) otomatik keşiften ayrıdır ve satıcı davranışı farklıdır: OpenAI `ChatGPT-User` için robots.txt kurallarının uygulanmayabileceğini, Perplexity `Perplexity-User`'ın kullanıcı isteğiyle çalıştığı için genellikle robots.txt'yi yok saydığını, Meta `meta-externalfetcher`'ın robots.txt'yi atlayabileceğini söylüyor. Meta ayrıca bağlantı Meta uygulamalarında paylaşıldığında başlık, açıklama ve küçük görseli göstermek için `facebookexternalhit`'i çalıştırır; ona izin ver, yoksa WhatsApp ve Instagram'da paylaşılan bağlantılar başlıksız ve görselsiz görünür. ChatGPT aramasına dâhil olmayı `ChatGPT-User` ile değil `OAI-SearchBot` ile yönet. Google'a göre `Google-Extended` ayrı bir HTTP tarayıcısı değil, yalnız robots.txt'de kullanılan bir işarettir; gelecekteki Gemini modellerinin eğitiminde ve dayanak kullanımında içeriğin kullanılıp kullanılmayacağını denetler, Google Arama'ya dâhil olmayı etkilemez ve sıralama işareti değildir ([Google'ın ortak tarayıcıları](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers), İngilizce). OpenAI ve Meta robots.txt değişikliklerinin yansımasının 24 saate kadar sürebileceğini belirtiyor.

Güncel adları ve sonuçlarını satıcıların belgelerinde doğrula: [OpenAI](https://developers.openai.com/api/docs/bots), [Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers), [Anthropic](https://privacy.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler), [Meta](https://developers.facebook.com/docs/sharing/webmasters/web-crawlers), [Google](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers) (hepsi İngilizce).

Uygularken önce `/robots.txt`'yi elle incele. Hazır e-ticaret altyapılarında (ikas, Ticimax, IdeaSoft, T-Soft, Shopify) robots.txt'nin panelden düzenlenip düzenlenemediğini kontrol et (`pazarlama:seo-denetimi` → `references/turkce-seo.md`). Cloudflare gibi CDN'lerde yapay zekâ botlarını toplu engelleyen ayarlar robots.txt'den bağımsız çalışabilir; ikisini birlikte denetle.

---

## Nereden başlamalı

İlk kez yapay zekâ araması için optimize ediyorsan emeğini kitlenin olduğu yere koy:

**Google AI Overviews ile başla.** Türkiye'de arama trafiğinin büyük kısmı Google'dan gelir, AI Overviews Türkiye'de ve Türkçede kullanılabilir durumda (SKILL.md) ve Google SEO temellerin büyük olasılıkla hazır. E-E-A-T'yi güçlendir, içeriğe kaynak ekle, yapısal veriyi düzgün kur.

**Sonra ChatGPT.** Orijinal pakete göre teknoloji ve iş kitlelerinde en çok kullanılan bağımsız yapay zekâ arama aracı. Güncelliğe (ayda bir güncelleme), alan adı otoritesine ve içeriği ChatGPT'nin cevap biçimine uydurmaya odaklan; Bing Webmaster Tools'ta dizinde olduğunu doğrula.

**Sonra Perplexity.** Kitlende araştırmacılar, erken benimseyenler veya teknoloji profesyonelleri varsa değerli. Görünür SSS, herkese açık PDF kaynaklar ve tek başına anlaşılan paragraflar ekle.

**Copilot, Claude ve Meta AI daha düşük öncelik**; kitlen kurumsal/Microsoft (Copilot), geliştirici/analist (Claude) veya Meta uygulamalarında alışveriş yapan tüketici (Meta AI) ağırlıklıysa öne al. Temeller (yapılandırılmış içerik, kaynaklar, yapısal veri) her motorda yardım eder.

**Her yerde işe yarayanlar:**
1. Amaca göre açık bir robots.txt politikası: keşif tarayıcılarına izin ver, eğitim ve kullanıcı getirmesi kararını ayrı ver
2. Yapısal veri (en az Organization ve Article; ürünlerde Product)
3. İçerikte adı belli kaynaklı istatistikler (Türkiye verisinde TÜİK gibi resmî kaynaklar)
4. Düzenli güncelleme (rekabetçi konularda ayda bir)
5. Net başlık yapısı (H1 > H2 > H3)
6. Hızlı sayfa (Core Web Vitals)
7. Uzmanlığı belli yazar biyografileri
