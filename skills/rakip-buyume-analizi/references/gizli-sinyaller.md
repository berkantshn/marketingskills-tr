# Gizli Sinyaller

5. aşamanın tamamı: analizlerin çoğunun hiç bakmadığı kanıtlar. Altyapı, arşivler ve üçüncü taraf izleri, şirketin hiç duyurmadığı hamleleri çoğu zaman kesin tarihleriyle gösterir. Çoğu ücretsizdir.

## İçindekiler
- Altyapı
- Arşivler
- Resmî kayıtlar (Türkiye)
- Ücretli tanıtım
- Site dışındaki büyüme sayaçları
- Pazarı nasıl gördükleri

---

## Altyapı

| Sinyal | Komut veya kaynak | Ne gösterir |
|---|---|---|
| **DNS kayıtları** | `teardown.mjs dns <alan-adı>` | SPF ve MX'ten e-posta göndericileri, bağlı araçların alan adı doğrulamaları (Meta Business, TikTok, ödeme altyapıları, yapay zekâ sağlayıcıları) ve `go.`, `yardim.`, `docs.`, `topluluk.` gibi pazarlama alt alan adlarının arkasındaki altyapılar |
| **Sertifika kayıtları** | `teardown.mjs subdomains <alan-adı>` | Her alt alan adı ve ilk sertifikasının verildiği tarih; bu tarih genellikle lansmandan birkaç gün öncedir: ücretsiz araçlar, vitrinler, üretici programları, kampanyalar, kurumsal sayfalar, yeni ürünler |
| **Sayfa betikleri** | `teardown.mjs stack <alan-adı>` | Arşivlenmiş ana sayfalardan tarihlenen reklam pikselleri, analitik, A/B testi, ortaklık ve yaşam döngüsü araçları (Türkiye'de yaygın araçlar imza listesinde olmayabilir; sayfa kaynağına elle de bak) |
| **UTM parametreleri** | Gönderilerindeki, reklamlarındaki, e-postalarındaki ve iş ortağı sayfalarındaki bağlantılar | Kampanyaları nasıl adlandırdıkları (`utm_source=bulten_sponsor`, `utm_campaign=q3_uretici`); kanalları nasıl düzenlediklerini ve hangi iş ortaklarını izlediklerini gösterir |
| **robots.txt ve llms.txt** | `hedef.example/robots.txt`, `/llms.txt` | Hangi yapay zekâ tarayıcılarına izin verdikleri ve yapay zekânın okuyacağı bir özet veya ajan dosyaları yayımlayıp yayımlamadıkları (bkz. `pazarlama:yapay-zeka-seo`) |

Her yeni alt alan adı, doğrulama ve e-posta aracı olası bir hamledir. Tarihini yaz, Çıkarım diye etiketle ve mümkünse ikinci bir kaynakla doğrula: yeni bir `ureticiler.` alt alan adı artı bir üretici programı sayfası Gözlemdir.

## Arşivler

| Sinyal | Komut veya kaynak | Ne gösterir |
|---|---|---|
| **Başlık geçmişi** | `teardown.mjs hero <alan-adı> --months 24` | Ana sayfa H1'inin, sayfa başlığının ve meta açıklamanın her değişikliği. Eğriye göre tarihlenmiş konumlandırma kaymaları. Anahtar kelimeye yönelen değişiklikler ("Bir şeyler yap" → "Yapay Zekâ ile Uygulama Yap") aramanın konumlandırmayı yönetmeye başladığını gösterir |
| **Fiyat geçmişi** | `teardown.mjs history <adres>/fiyatlar` | Fiyatların ve paketlerin ne zaman değiştiği (TL fiyatlar betikte okunmaz, arşiv kayıtlarını elle aç) |
| **Site haritası büyümesi** | `teardown.mjs sitemap-growth <alan-adı>` | Aya göre site haritası büyüklüğü ve her sayfa ailesinin ilk göründüğü ay: programatik ve içerik sayfalarının tarihli yayılışı |
| **Müşteri logosu duvarı** | `hero`'nun verdiği arşiv kayıtlarını aç | Kimi ne zaman kazandıkları. Girişim logolarından kurumsal logolara geçiş, üst segmente yönelişi tarihler |
| **Başarı hikâyeleri** | `/musteriler` veya `/referanslar` sayfasının Wayback kayıtları | İdeal müşterinin nasıl değiştiği: sektör, büyüklük, kullanım |
| **Eski açılış sayfaları** | `hedef.example/lp/*`, `/kampanya/*`, `/go/*` için Wayback CDX | Emekliye ayrılmış kampanya sayfaları ve yürüttükleri teklifler |
| **Pazaryeri mağaza sayfaları** | Mağaza sayfasının Wayback kayıtları (varsa) | Değerlendirme sayısı, mağaza puanı ve ürün sayısının eski değerleri; mağazanın büyüme hızı |

## Resmî kayıtlar (Türkiye)

Türk hedeflerde ABD'ye özgü `filings` komutunun yerine geçen tarihli kaynaklar. Okuma kuralları `pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md` içinde.

| Sinyal | Kaynak | Ne gösterir |
|---|---|---|
| **Şirket ilanları** | Türkiye Ticaret Sicili Gazetesi | Kuruluş, ticaret unvanı ve adres değişiklikleri, sermaye değişiklikleri, birleşme ve bölünmeler; her biri tarihli. Sermaye artırımı tek başına yatırım haberi değildir (Çıkarım) |
| **Halka açık şirket bildirimleri** | KAP | Özel durum açıklamaları (yeni iş birlikleri, satın almalar, yeni iş kolları) ve çeyreklik finansal raporlar; ölçek için en güvenilir kaynak |
| **Marka başvuruları** | Türk Patent ve Marka Kurumu'nun marka araştırma sayfası; marka adına, başvuru sahibine, bülten numarasına veya Nice sınıflarına göre arama yapılır (https://www.turkpatent.gov.tr/arastirma-yap) | Yeni ürün veya alt marka adları ve başvuru tarihleri; lansman radarının bir sinyali. Başvuru sahibi gerçek kişiyse adını kaydetme |

## Ücretli tanıtım

Şirketin kendisinden söz etsinler diye kime para ödediği. Bunlar reklam kütüphanesinde hiç görünmeyen tarihli hamlelerdir.

| Sinyal | Nasıl bulunur |
|---|---|
| **Bülten sponsorlukları** | `"[şirket] sponsorluğunda"`, `"[şirket] katkılarıyla"`, `"sponsored by [şirket]"` aramaları; bülten platformlarıyla (`site:substack.com`, `site:beehiiv.com`) ve kategorinin büyük Türkçe bültenlerinin arşivleriyle. Bülten seçimi ve okuma için `pazarlama:etkileyici-pazarlama` → `references/bulten-sponsorlugu.md` |
| **Podcast reklamları** | Dökümlerde ve bölüm notlarında `"[şirket] katkılarıyla"`, `"bu bölümün sponsoru"`, indirim kodları ve `[şirket].com/[program]` gibi özel adresler |
| **YouTube iş birlikleri** | Şirketin bağlantısını ve "reklam", "iş birliği", "sponsorlu" ifadelerini içeren video açıklamaları; ScrapeCreators YouTube araması |
| **Ortaklık (affiliate)** | Şirketin alan adını `?ref=`, `?aff=`, `?via=`, `?utm_source=` veya `/go/` bağlantılarıyla ara; inceleme ve karşılaştırma sitelerindeki ortaklık bağlantıları |
| **Kupon ve fırsat siteleri** | `"[şirket] indirim kodu"`, `"[şirket] kupon"`, `"[şirket] promosyon kodu"` aramaları ve fırsat siteleri; pazaryerlerinde kupon ve kampanya katılımı. Yoğun varlık, indirimle müşteri edinmeyi gösterir |
| **Konferans ve etkinlikler** | Kategorinin başlıca etkinliklerinin sponsor sayfaları; şirketin kendi etkinlik sayfası ve `etkinlik.` alt alan adı |
| **Etkileyici ve üretici programları** | `ureticiler.`, `elciler.` alt alan adları veya `/is-ortaklari` sayfaları ile 2. aşamada bulunan üretici videoları. İş birliği etiketi ve reklam ibaresi kullanılıp kullanılmadığını not et; Türkiye'de içerikte "Reklam" veya "Tanıtım" ibaresi gerekir, "#işbirliği" ve platform etiketi tek başına yetmez (bkz. `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` bölüm 7) |

Her biri için: tarih, yerleşim, teklif veya kod ve açılış sayfası. Özel adresler ve kodlar hangi yerleşimleri satın almaya devam ettiklerini gösterir.

## Site dışındaki büyüme sayaçları

Büyümeyle birlikte hareket eden ve tarihli olan herkese açık sayılar:

| Sayaç | Nerede |
|---|---|
| Yorum sayısı ve hızı | App Store için `teardown.mjs reviews --country tr`; Google Play, pazaryeri yorumları ve Google Haritalar dışa aktarımları için `reviews --from` (kullanım koşullarına uyarak). Ani sıçramalar genellikle bir yorum kampanyası, yani bir hamle demektir |
| Şikayetvar şikâyet sayısı | Marka sayfasında aya göre şikâyet sayısı. Müşteri tabanıyla birlikte büyür; ani artış bir sorunu da büyüme sıçramasını da gösterebilir, ikisini eğriyle birlikte oku |
| Pazaryeri mağaza sayıları | Değerlendirme sayısı, mağaza puanı, ürün sayısı; hangi alanların gösterildiği pazaryerine göre değişir. Ani değerlendirme artışı kampanya katılımıyla örtüşebilir |
| Uygulama mağazası sıralaması ve puanı | App Store ve Google Play Türkiye geçmişi (bkz. `pazarlama:uygulama-magazasi`) |
| Şube sayısı ve şube yorumları | Google Haritalar'da şube başına yorum sayısı; yeni şubelerin ilk yorum tarihleri |
| Geliştirici benimsemesi | `teardown.mjs adoption --npm <paket> --pypi <paket> --github <sahip/depo>`: aylık indirmeler ve yıldız geçmişi (yıldızlar `GITHUB_TOKEN` ister). Docker indirmeleri ve katkıcılar elle |
| Tarayıcı eklentileri | Chrome Web Mağazası kullanıcı sayıları (Wayback eski sayıları tutar) |
| Topluluk büyüklüğü | Davet sayfalarındaki Discord ve Telegram üye sayıları, WhatsApp kanalında gösteriliyorsa takipçi sayısı, alt topluluk aboneleri, forum üye sayıları |
| Pazaryeri ve entegrasyon listeleri | Uygulama mağazaları ve entegrasyon pazaryerleri (Zapier, Slack, HubSpot, Shopify, Chrome; Türkiye'de e-ticaret altyapılarının ve muhasebe yazılımlarının entegrasyon sayfaları): her listenin ne zaman çıktığı, gösteriliyorsa kurulum sayıları |
| Açık ölçütler | Bazı şirketlerin yayımladığı herkese açık gelir veya trafik panoları. Bunlar tahmin değil, Gözlem rakamlarıdır |
| Yapay zekâ yönlendirme trafiği | Similarweb'de chatgpt.com ve perplexity.ai yönlendirmeleri |
| Zaman içinde yapay zekâ görünürlüğü | 2. aşamadaki istem izleme aracından aya göre görünürlük payı |

Tarihi olan sayacı zaman çizelgesine ekle. Bir yorum sıçraması, bir pazaryeri lansmanı veya GitHub yıldızlarında bir sıçrama bir hamledir. Bu yorumlardaki şikâyetler 8. aşamadaki zayıf nokta okumasını besler ([zayif-noktalar.md](zayif-noktalar.md)).

## Pazarı nasıl gördükleri

- **Hangi rakipleri hedefledikleri:** `/karsilastirma`, `/alternatif`, `/vs` sayfalarında ve ücretli arama reklamlarında adı geçen şirketler. Kiminle savaştıklarına inandıkları budur.
- **Hangi segmentlere para ödedikleri:** reklamlarının arkasındaki kitleye veya sektöre göre açılış sayfaları.
- **Sohbet botlarının ve satış ekiplerinin rakipler hakkında söyledikleri** (3. aşamadan).
- **Kimlerle ortak pazarlama yaptıkları:** entegrasyon sayfaları, ortak webinarlar, iş ortağı dizinleri.

Bunu açık aşamasında kullan: kullanıcıyı doğrudan hedefliyorlarsa taktiklere kullanıcının kendi karşılaştırma sayfaları da girer (bkz. `pazarlama:karsilastirma-sayfalari`).
