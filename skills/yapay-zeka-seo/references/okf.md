# Open Knowledge Format (OKF)

Bilgiyi ajanların okuyabileceği, birbirine bağlı Markdown dosyalarından oluşan bir paket olarak sunmak için Google'ın v0.1 sürümlü açık belirtimi. 12 Haziran 2026'da [Google Cloud blogunda](https://cloud.google.com/blog/products/data-analytics/how-the-open-knowledge-format-can-improve-data-sharing) (İngilizce) tanıtıldı; Google aynı yazıda Knowledge Catalog'u OKF paketlerini alıp ajanlara sunacak biçimde güncellediğini söylüyor.

## Nedir

OKF, birbirine bağlantı veren Markdown dosyalarından oluşan bir klasördür. Google'ın tanıtım yazısına göre her dosyada:

- YAML ön bilgi (frontmatter) bloğu: tek zorunlu alan `type`; yaygın diğer alanlar `title`, `description`, `resource`, `tags`, `timestamp`
- Standart bir Markdown gövdesi
- Paketteki diğer dosyalara standart Markdown bağlantıları (orijinal pakete göre belirtim bunları kavramlar arası ilişki sayar)

Orijinal pakete göre isteğe bağlı bir `index.md`, ajanın önce genel yapıyı görüp sonra dosyaları açabilmesi için dosyaları listeler; paket bir git deposu (önerilen), sıkıştırılmış arşiv veya daha büyük bir deponun alt klasörü olarak dağıtılabilir.

[Belirtimin tamamı](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/HEAD/okf/SPEC.md) (İngilizce) kısa bir belgedir. Depo `GoogleCloudPlatform` altında duruyor. Orijinal pakete göre depodaki "resmî bir Google ürünü değildir" notu, Google'ın açık kaynak depolarının çoğunda bulunan standart bir açıklamadır, belirtimi reddetmek anlamına gelmez.

### En küçük kavram dosyası

```markdown
---
type: Article
title: Trendyol Mağazası İçin Ürün Kartı Nasıl Hazırlanır?
description: Kategori özellikleri, barkod ve görsel kuralları için adım adım kontrol listesi.
resource: https://www.example.com/blog/trendyol-urun-karti/
tags: [pazaryeri, urun-karti]
---

# Trendyol Mağazası İçin Ürün Kartı Nasıl Hazırlanır?

Yazının gövdesi, temiz Markdown olarak.
```

Tüm dosyaları listeleyen bir `index.md` ekle; ajan her dosyayı açmadan önce paketin şeklini görsün. Biçimin tamamı bu kadar.

## Dürüst çerçeve

**Google OKF'yi veri ekiplerinin katalog ve bilgi paylaşımı için kurdu.** Tanıtım yazısı tablo şemalarını, metrik tanımlarını ve iş akışı belgelerini (runbook) örnek veriyor; hedef kitlesi yapay zekâ ajanı geliştiren geliştiriciler ve veri ekipleri. Yazı yapay zekâ aramasından veya AI Overviews'tan söz etmiyor.

OKF'yi bir pazarlama sitesine uygulamak, orijinal pakete göre [Suganthan Mohanadasan](https://suganthan.com/blog/open-knowledge-format/) (İngilizce) tarafından yaygınlaştırılmış **akıllıca bir yeniden kullanım**. Biçim için meşru bir kullanım ama Google'ın birincil amacı değil. Bunu kurucuya veya pazarlama ekibine anlatırken doğru çerçevele.

## Bugün yapay zekâ aramasına katkısı

Hemen bir katkısı yok. Orijinal paket yazıldığında web'de OKF paketi tarayan bir sistem yoktu, hiçbir yapay zekâ motoru entegrasyon duyurmamıştı ve Knowledge Catalog paketleri yalnız kurumsal müşterilerin veri ekipleri için alıyordu. Bunun değişip değişmediğini kendin kontrol et; değişmediyse müşteriye sıralama etkisi vaat etme.

OKF'yi **protokol katmanında erken yer almak** olarak düşün: on yıl önce `schema.org`'u erken benimsemekle aynı türden bir bahis. Orijinal pakete göre schema'nın karşılığını vermesi on yıla yakın sürdü; erken uygulayanlar hâlâ memnun.

Bugün her durumda karşılığını veren ikincil bir fayda: **paketi üretmek aynı zamanda bir iç bağlantı denetimidir.** Suganthan'ın aracı her sayfayı bir düğüm, her iç bağlantıyı bir kenar olarak çiziyor; kopuk sayfa adacıkları ve hiçbir yerden bağlantı almayan (yetim) sayfalar bir bakışta görünüyor.

## Ajan okunabilirliği katmanlarında OKF'nin yeri

| Katman | Amacı |
|---|---|
| `sitemap.xml` | Tarayıcıya hangi adreslerin olduğunu söyler |
| `robots.txt` (yapay zekâ bot kurallarıyla) | Yapay zekâ tarayıcılarına izin verir veya onları engeller |
| `llms.txt` | Ajanı en çok okunmasını istediğin birkaç sayfaya yönlendirir |
| `/pricing.md` | Alıcı adına karşılaştırma yapan ajan için yapılandırılmış fiyat (TL, KDV dâhil mi) |
| **`/okf/` paketi** | İçeriğin kendisini birbirine bağlı kavramlar olarak verir |
| Yapısal veri | Sayfa başına yapılandırılmış veri (Article, Product, Organization vb.; bkz. `pazarlama:yapisal-veri`) |

Bunlar birbiriyle yarışmaz, üst üste biner. `llms.txt` bir yol tabelasıdır, OKF kütüphanedir.

## Nasıl yayımlanır

Harcanan emeğe göre sıralı üç yol:

### 1. Suganthan'ın ücretsiz web aracı (çoğu site için önerilen)

[suganthan.com/okf-generator](https://suganthan.com/okf-generator/) (İngilizce): Bir adres veya site haritası yapıştırırsın; orijinal pakete göre 100 sayfaya kadar tarar ve indirilebilir bir paket verir. Ortaya çıkan sayfa grafiğini de çizer; yayımlamadan önce kopuk sayfaları görürsün. Türkçe sayfalarda dosya adlarının ve başlıklardaki Türkçe karakterlerin doğru çıktığını kontrol et.

### 2. WordPress eklentisi

Orijinal pakete göre Suganthan'ın ücretsiz, GPL lisanslı eklentisi (yazıldığı sırada wordpress.org onayı bekliyordu) bir dakikada kurulur, paketi `/okf/` adresinde sunar ve her yayımlama veya düzenlemede yeniden üreterek güncel tutar. İndirme bağlantısı [onun blog yazısında](https://suganthan.com/blog/open-knowledge-format/) (İngilizce). WordPress 6.0+ ve PHP 7.4+ gerektiriyor; yalnız okur, yazılara veya ayarlara dokunmaz. Kurmadan önce eklentinin güncel durumunu ve sürümünü kontrol et.

### 3. Elle

Yalnız birkaç sayfa için pratiktir. Her yazı, ön bilgisi olan bir Markdown dosyasına dönüşür ve bağlantıları elle kurarsın. Bütün bir site için çok yorucudur.

## Barındırma ve keşif

Paketi `alanadin.com/okf/` adresinde, `alanadin.com/okf/index.md` ile başlayarak sun:

- **Statik barındırma / Cloudflare:** Klasörü sürükleyip bırak
- **WordPress:** Suganthan'ın eklentisi sunmayı üstlenir
- **Özel yol tanımlanabilen statik siteler:** Klasörü `/okf/` altına yükle
- **Kapalı altyapılar (çoğu site kurucu ve hazır e-ticaret altyapısı):** Genellikle özel bir yolda dosya sunamazsın. ikas, Ticimax, IdeaSoft, T-Soft veya Shopify kullanıyorsan altyapının güncel belgesine veya destek ekibine sor; mümkün değilse OKF'yi tamamen atla

Sunmaya başladıktan sonra `llms.txt` dosyana pakete giden bir satır ekle; `llms.txt` okuyan ajanlar (bugün) paketi (ileride) bulabilsin.

## Ne zaman atlanır

- Site 10 sayfadan küçükse; emek getiriyi aşar
- Site özel yollara izin vermeyen kapalı bir altyapıdaysa
- `llms.txt`, yapısal veri veya diğer makinece okunabilir dosyaları güncel tutmuyorsan (OKF onlarla birlikte değer kazanır; tek başına hiçbir şey yapmaz)
- İçerik değiştikçe paketi yenilemeye üç ayda bir yarım saat ayıramıyorsan

## Neyi izlemeli

OKF v0.1, çok yeni. İzlemeye değer, takıntı yapmaya değmez:

- Google'ın AI Overviews veya Knowledge Graph için OKF desteği duyurup duyurmadığı (orijinal paket yazıldığında hiçbir işaret yoktu)
- Google dışındaki motorların (ChatGPT, Perplexity, Claude) OKF okuduğunu duyurup duyurmadığı
- Belirtimin v1.0'a geçip geçmediği (1.0 öncesinde geriye uyumsuz değişiklikler olabilir)
- Knowledge Catalog'un herkese açık paket alma noktaları ekleyip eklemediği
- Benimsenme işaretleri: kimlerin paket yayımladığını görmek için GitHub'da `okf/index.md` ara
