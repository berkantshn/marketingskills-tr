# Rakip Profili için MCP Araç Rehberi

Rakip profillemede kullanılan Firecrawl ve DataForSEO MCP araçları için kısa başvuru. Araç adları ve alan adları araçların kendi adlarıdır, değiştirilmeden yazıldı; araçların belgeleri ve arayüzleri İngilizcedir.

## İçindekiler
- Firecrawl araçları (sayfa okuma)
- DataForSEO araçları (SEO ve pazar verisi)
- Önerilen çalıştırma sırası
- Hata durumları
- Alternatif set: başka bir SEO kaynağı + WebFetch

**Türkiye ayarı:** SEO araçlarında konumu Türkiye, dili Türkçe seç; aracın konum ve dil parametrelerinin biçimi için kendi belgesine bak. Varsayılan konum çoğu zaman ABD'dir. Bütün rakipler için aynı ayarı kullan, yoksa sayılar karşılaştırılamaz.

---

## Firecrawl araçları

### firecrawl_map
**Amaç**: Rakibin sitesindeki adresleri bulup ana sayfaları belirlemek.
**Ne zaman**: Her rakipte ilk adım; tek tek sayfaları okumadan önce.
**Ana çıktı**: Sayfa türleri ve yollarıyla adres listesi.
**İpucu**: `/pricing`, `/fiyatlar`, `/paketler`, `/features`, `/ozellikler`, `/about`, `/hakkimizda`, `/customers`, `/referanslar`, `/integrations`, `/entegrasyonlar`, `/blog`, `/changelog`, `/yenilikler` içeren yollara bak. Türk sitelerinde aynı sayfanın hem Türkçe hem İngilizce yolu olabilir; Türkiye'ye gösterilen sürümü oku.

### firecrawl_scrape
**Amaç**: Tek bir sayfanın içeriğini temiz markdown olarak çekmek.
**Ne zaman**: Haritalamadan sonra, her ana sayfa için ayrı ayrı.
**Ana çıktı**: Markdown biçiminde sayfa içeriği: başlıklar, gövde metni, yapılandırılmış veri.
**İpucu**: Önce ana sayfayı oku; konumlandırmayı, hedef kitleyi ve sosyal kanıtı tek seferde gösterir.

**Yapılandırılmış veri (JSON modu)**
**Amaç**: Bir şemaya göre sayfadan yapılandırılmış veri çekmek; okuma çağrısında `json` biçimini iste.
**Ne zaman**: Belirli veri noktalarını tutarlı bir biçimde istediğinde (paket ayrıntıları, özellik listeleri, pazaryeri ürün kartındaki fiyat ve kampanya alanları).
**İpucu**: Ne çekmek istediğini net bir şemayla tanımla; ham markdown'ı ayrıştırmaktan daha güvenilirdir. Fiyat şemasına `kdv_dahil_mi`, `taksit`, `kampanya_fiyati_mi` gibi alanlar ekle.

### firecrawl_search
**Amaç**: Bir rakip hakkındaki içeriği web'de aramak.
**Ne zaman**: Rakibin kendi sitesinde olmayan yorum sayfalarını, basın haberlerini veya rakipten söz edilen yerleri bulmak için.
**Örnek sorgular**:
- `"[Rakip adı]" site:sikayetvar.com`
- `"[Rakip adı]" yorum` veya `"[Rakip adı]" kullanan var mı`
- `"[Rakip adı]" yatırım aldı`
- `"[Rakip adı]" site:g2.com` (global B2B SaaS rakipleri için)

Arama sonuçlarındaki haberleri ikincil kaynak say; tarihini ve yayın adını yaz.

### firecrawl_crawl
**Amaç**: Bir sitenin birden çok sayfasını tek işlemde taramak.
**Ne zaman**: Çok sayıda sayfayı incelemek istediğin derin profillerde (bütün özellik sayfaları, bütün blog yazıları). Daha pahalıdır, seçerek kullan.
**İpucu**: Bütün siteyi taramamak için sayfa sınırı koy; belirli adres kalıplarını hedefle.

---

## DataForSEO MCP araçları

### Alan adı düzeyinde bilgi

#### backlinks_summary
**Amaç**: Alan adı otoritesi, toplam geri bağlantı, yönlendiren alan adı, spam puanı.
**Girdi**: Hedef alan adı (ör. `rakip.com.tr`)
**Ana metrikler**: `domain_rank`, `total_backlinks`, `referring_domains`, `backlinks_spam_score`

#### backlinks_referring_domains
**Amaç**: En önemli yönlendiren alan adlarını listelemek; bağlantı gücünün nereden geldiğini gösterir.
**Girdi**: Hedef alan adı + sınır
**Ana metrikler**: Alan adı başına `rank`, `backlinks`, `domain` adı

#### dataforseo_labs_google_domain_rank_overview
**Amaç**: Organik arama genel görünümü: trafik, anahtar kelime, trafik değeri.
**Girdi**: Hedef alan adı
**Ana metrikler**: `organic_count` (anahtar kelime), `organic_traffic` (tahminî aylık), `organic_cost` (trafik değeri; aracın para biriminde, birimiyle birlikte yaz)

#### dataforseo_labs_google_ranked_keywords
**Amaç**: Bir alan adının hangi anahtar kelimelerde, hangi sırada çıktığı.
**Girdi**: Hedef alan adı
**Ana metrikler**: Anahtar kelime başına `keyword`, `position`, `search_volume`, `url` (sıralanan sayfa)
**İpucu**: En değerli anahtar kelimeleri bulmak için trafiğe göre sırala. Karaktersiz ve karakterli yazımları ("kosu ayakkabisi" / "koşu ayakkabısı") birlikte değerlendir.

#### dataforseo_labs_google_keywords_for_site
**Amaç**: Bir alan adıyla ilgili anahtar kelimeler; sıralananlardan daha geniş, fırsatları da içerir.
**Girdi**: Hedef alan adı
**Ana metrikler**: `keyword`, `search_volume`, `competition`, `cpc`

### Rekabet analizi

#### dataforseo_labs_google_competitors_domain
**Amaç**: Anahtar kelime örtüşmesine göre bir alan adının en yakın organik rakiplerini bulmak.
**Girdi**: Hedef alan adı
**Ana metrikler**: `domain`, `avg_position`, `intersections` (ortak anahtar kelime), `full_domain_rank`
**İpucu**: Kullanıcının aklına gelmeyen rakipleri gösterebilir. Türkiye'de listede pazaryerleri ve büyük içerik siteleri çıkar; bunları doğrudan rakip saymadan önce ayıkla.

#### dataforseo_labs_google_domain_intersection
**Amaç**: İki alan adının birlikte sıralandığı anahtar kelimeleri bulmak; doğrudan rekabeti gösterir.
**Girdi**: İki hedef alan adı
**Ana metrikler**: `keyword`, her alan adının sırası, `search_volume`
**İpucu**: Kullanıcının alan adını her rakiple karşılaştırmak için kullan.

#### dataforseo_labs_google_relevant_pages
**Amaç**: Organik trafiğe göre bir alan adının en önemli sayfalarını bulmak.
**Girdi**: Hedef alan adı
**Ana metrikler**: `page`, `metrics` (sayfa başına trafik, anahtar kelime)
**İpucu**: İçerik stratejisini gösterir: hangi sayfalar en çok değer getiriyor.

### Teknoloji tespiti

#### domain_analytics_technologies_domain_technologies
**Amaç**: Bir alan adının kullandığı teknoloji altyapısını tespit etmek.
**Girdi**: Hedef alan adı
**Ana metrikler**: Kategoriye göre teknolojiler (içerik yönetimi, analitik, pazarlama, ödeme vb.). Türk e-ticaret sitelerinde altyapının (ikas, Ticimax, IdeaSoft, T-Soft, Shopify) ve ödeme altyapısının (iyzico, PayTR vb.) görünüp görünmediğine bak; tespit edilemeyeni "tespit edilmedi" diye yaz.

### Geri bağlantı ayrıntısı

#### backlinks_backlinks
**Amaç**: Bir alan adına gelen geri bağlantıları tek tek listelemek.
**Girdi**: Hedef alan adı + sınır
**Ana metrikler**: `url_from`, `url_to`, `anchor`, `domain_from_rank`, `is_new`

#### backlinks_bulk_ranks
**Amaç**: Birden çok alan adının puanını tek seferde karşılaştırmak.
**Girdi**: Hedef alan adları dizisi
**Ana metrikler**: Alan adı başına `domain_rank`
**İpucu**: Özet karşılaştırma tablosu için kullan.

---

## Önerilen çalıştırma sırası

### Hızlı tarama (rakip başına)

```
1. firecrawl_map → site adresleri
2. Paralel:
   a. firecrawl_scrape → ana sayfa
   b. firecrawl_scrape → fiyat sayfası (e-ticarette: mağaza sayfası + en çok satan ürün kartı)
   c. dataforseo_labs_google_domain_rank_overview → organik metrikler
   d. backlinks_summary → alan adı otoritesi
3. Kısa profile dönüştür
```

### Derin profil (rakip başına)

```
1. firecrawl_map → site adresleri
2. Paralel (1. grup — sayfa okuma):
   a. firecrawl_scrape → ana sayfa
   b. firecrawl_scrape → fiyat sayfası
   c. firecrawl_scrape → özellik sayfaları
   d. firecrawl_scrape → hakkımızda sayfası
   e. firecrawl_scrape → müşteriler / referanslar sayfası
   f. firecrawl_scrape → entegrasyonlar sayfası
   g. firecrawl_scrape → kargo, iade, SSS (e-ticarette)
3. Paralel (2. grup — SEO verisi):
   a. dataforseo_labs_google_domain_rank_overview
   b. dataforseo_labs_google_ranked_keywords
   c. backlinks_summary
   d. backlinks_referring_domains
   e. dataforseo_labs_google_relevant_pages
   f. dataforseo_labs_google_competitors_domain
4. Paralel (3. grup — isteğe bağlı ekler):
   a. domain_analytics_technologies_domain_technologies
   b. firecrawl_search → Şikayetvar, pazaryeri, uygulama mağazası yorumları; global rakipte G2/Capterra
   c. dataforseo_labs_google_domain_intersection (kullanıcının alan adına karşı)
   d. Resmî kayıtlar ve dış sinyaller (bkz. turkiye-kaynaklari.md)
5. Tam profile dönüştür
```

### Birden çok rakip (3 ve üstü)

```
1. Bütün rakip sitelerini paralel haritala
2. Bütün ana sayfaları paralel oku, sonra fiyat sayfalarını paralel oku
3. Hepsi için domain_rank_overview'u paralel çek
4. Hepsi için backlinks_bulk_ranks'i tek seferde çek
5. Profilleri sırayla yaz (sentez dikkat ister)
6. Özet karşılaştırmayı en son yaz
```

---

## Hata durumları

| Sorun | Ne yapılır |
|---|---|
| Firecrawl boş veya engellenmiş sonuç döndürüyor | JavaScript ağırlıklı sitelerde `firecrawl_browser_create` dene |
| Haritada fiyat sayfası yok | `/pricing`, `/plans`, `/packages`, `/fiyatlar`, `/fiyatlandirma`, `/paketler` dene; bazı Türk SaaS sitelerinde fiyat yalnız "teklif al" formunun arkasındadır, bunu gözlem olarak yaz |
| DataForSEO alan adı için veri döndürmüyor | Alan adı çok yeni veya çok küçük olabilir; profilde "yetersiz veri" yaz. Konum/dil ayarının Türkiye olduğunu kontrol et |
| İstek sınırına takıldın | İstekleri aralıklı gönder; önce en değerli veriyi çek |
| Yorum sayfası okuması engellendi | Sitenin kullanım koşullarına bak; engellemeyi aşmaya çalışma. `firecrawl_search` ile başka bir kaynak bul ya da sayfayı elle oku |

---

## Alternatif set: başka bir SEO kaynağı + WebFetch

Firecrawl veya DataForSEO yoksa SEO ve pazar verisi için bağlı olan SEO kaynağını (Ahrefs veya Semrush MCP, Ubersuggest MCP ya da benzeri), sayfa okuma için **WebFetch**'i kullan. Aşağıdaki eşleme Ubersuggest MCP'yi örnek alır; aynı alanlar diğerlerine de karşılık gelir. Kapsam biraz daha dardır (site haritası, yapılandırılmış veri çekme ve teknoloji tespiti yok) ama hızlı taramalar ve çoğu rakip profili için yeterlidir.

### Hangi set ne zaman

| Yetenek | Birincil (tercih edilen) | Alternatif |
|---|---|---|
| Sayfa okuma | Firecrawl MCP | WebFetch (Claude Code'da yerleşik) |
| Site adreslerini bulma | `firecrawl_map` | Sık kullanılan yolları elle dene |
| SEO metrikleri | DataForSEO MCP | Ubersuggest MCP |
| Geri bağlantı verisi | DataForSEO geri bağlantı araçları | Ubersuggest `backlinks_overview` + `linking_domains` |
| Teknoloji tespiti | `domain_analytics_technologies_domain_technologies` | Alternatif sette yok |
| Yorum madenciliği | `firecrawl_search` → Şikayetvar, pazaryeri, G2/Capterra | Bu sayfaları WebFetch ile doğrudan oku |

Her oturumun başında hangi MCP'lerin bağlı olduğuna bak ve seti ona göre seç. İkisi de varsa birincil seti tercih et.

---

### WebFetch (Firecrawl yerine)

**Amaç**: Herkese açık bir web sayfasını metin olarak getirip okumak.
**Nerede**: Claude Code'a yerleşik; MCP gerekmez.
**Firecrawl'a göre sınırı**: Site haritası (adres bulma) yok; yapılandırılmış veri çekme yok; JavaScript ağırlıklı sayfaları iyi gösteremeyebilir (pazaryeri ve uygulama mağazası sayfalarında sık görülür).

WebFetch siteyi haritalamadığı için her rakipte sık kullanılan yolları elle dene:

| Sayfa türü | Denenecek yollar |
|---|---|
| Ana sayfa | `https://[alan-adi]/` |
| Fiyat | `/pricing`, `/plans`, `/packages`, `/fiyatlar`, `/fiyatlandirma`, `/paketler` |
| Hakkımızda | `/about`, `/about-us`, `/company`, `/hakkimizda`, `/kurumsal` |
| Özellikler / ürün | `/features`, `/product`, `/platform`, `/solutions`, `/ozellikler`, `/cozumler` |
| Müşteriler | `/customers`, `/case-studies`, `/referanslar`, `/musterilerimiz`, `/basari-hikayeleri` |
| Entegrasyonlar | `/integrations`, `/apps`, `/entegrasyonlar` |
| Blog | `/blog`, `/resources`, `/kaynaklar` |
| Kargo, iade, SSS | `/kargo`, `/iade`, `/sss`, `/sikca-sorulan-sorular`, `/yardim` |

Önce ana sayfayı oku. Menü bağlantıları çoğu zaman fiyat, özellik ve hakkımızda sayfalarının gerçek yollarını gösterir; tahmin etmek yerine onları kullan.

---

### Ubersuggest MCP araçları (DataForSEO yerine)

DataForSEO karşılıklarıyla eşleme:

#### domain_overview
**DataForSEO karşılığı**: `dataforseo_labs_google_domain_rank_overview`
**Amaç**: Tek çağrıda alan adı düzeyinde organik trafik tahmini, anahtar kelime sayısı, alan adı puanı ve geri bağlantı özeti.
**Girdi**: `root_domain` (ör. `rakip.com.tr`), `country` (varsayılanı ABD; Türkiye'ye ayarla, kod biçimi için aracın belgesine bak)
**Ana metrikler**: `domain_score`, `organic_monthly_traffic`, `organic_keywords`, `paid_keywords`

#### backlinks_overview
**DataForSEO karşılığı**: `backlinks_summary`
**Amaç**: Alan adı otoritesi, toplam geri bağlantı, yönlendiren alan adı sayısı.
**Girdi**: `root_domain`
**Ana metrikler**: `domain_authority`, `total_backlinks`, `referring_domains`

#### linking_domains
**DataForSEO karşılığı**: `backlinks_referring_domains`
**Amaç**: Hedefe bağlantı veren en önemli alan adlarının listesi; bağlantı gücünün nereden geldiğini gösterir.
**Girdi**: `root_domain`

#### domain_keywords
**DataForSEO karşılığı**: `dataforseo_labs_google_ranked_keywords`
**Amaç**: Alan adının sıralandığı anahtar kelimeler; sıra ve tahminî arama hacmiyle.
**Girdi**: `root_domain`, `country`
**İpucu**: En değerli anahtar kelimeleri bulmak için trafiğe göre sırala.

#### domain_top_pages
**DataForSEO karşılığı**: `dataforseo_labs_google_relevant_pages`
**Amaç**: En çok organik trafik getiren sayfalar; içerik stratejisini gösterir.
**Girdi**: `root_domain`, `country`

#### competitors (Ubersuggest)
**DataForSEO karşılığı**: `dataforseo_labs_google_competitors_domain`
**Amaç**: Anahtar kelime örtüşmesine göre organik rakipleri bulmak; kullanıcının aklına gelmeyen rakipleri gösterebilir.
**Girdi**: `root_domain`, `country`

---

### Önerilen çalıştırma sırası (Ubersuggest + WebFetch)

#### Hızlı tarama (rakip başına)

```
1. WebFetch rakibin ana sayfası → gerçek sayfa yollarını bulmak için menü bağlantılarını çıkar
2. Paralel:
   a. WebFetch fiyat sayfası (menüden veya /pricing, /fiyatlar dene)
   b. domain_overview → trafik + anahtar kelime sayısı + alan adı puanı
   c. backlinks_overview → alan adı otoritesi
3. Kısa profile dönüştür
```

#### Derin profil (rakip başına)

```
1. WebFetch ana sayfa → menü bağlantılarını çıkar
2. Paralel (sayfa okuma):
   a. WebFetch fiyat sayfası
   b. WebFetch özellik / ürün sayfası
   c. WebFetch hakkımızda sayfası
   d. WebFetch müşteriler / referanslar sayfası
   e. WebFetch blog ana sayfası (içerik stratejisi işaretleri)
3. Paralel (SEO verisi):
   a. domain_overview
   b. backlinks_overview
   c. domain_keywords
   d. domain_top_pages
   e. linking_domains
   f. competitors
4. Tam profile dönüştür
```

#### Birden çok rakip (3 ve üstü, alternatif set)

```
1. Bütün ana sayfaları WebFetch ile paralel oku
2. Fiyat sayfalarını paralel oku (ana sayfa menülerindeki yolları kullan)
3. Hepsi için domain_overview'u paralel çek
4. Hepsi için backlinks_overview'u paralel çek
5. Profilleri sırayla yaz; özeti en son yaz
```

### Hata durumları (alternatif set)

| Sorun | Ne yapılır |
|---|---|
| WebFetch boş sonuç veya hata sayfası döndürüyor | `https://www.[alan-adi]/` biçimini dene; site JavaScript ile oluşturuluyorsa profilde işaretle |
| Sık kullanılan yollarda fiyat sayfası yok | Vazgeçmeden önce ana sayfa menüsünde fiyat bağlantısına bak |
| Dinamik içerik "0" veya boş görünüyor | JavaScript ile oluşturulan sayaçlar (çalışan sayısı, müşteri sayısı, canlı istatistikler, pazaryeri puanları) WebFetch'te yer tutucu değer döndürür; boşluğu not et ve profilde "JavaScript ile oluşturuluyor, değer doğrulanmadı" diye işaretle. Değer kritikse Firecrawl tarayıcı modunu kullan |
| Ubersuggest alan adı için veri döndürmüyor | Alan adı çok yeni veya çok küçük olabilir; profilde "yetersiz veri" yaz |
| Ubersuggest aracı yok | MCP bağlantısını kontrol et; yalnız nitel işaretler için rakibin basın ve SEO sayfalarını WebFetch ile oku |
