# Rekabet Haritası Modu

Herhangi birini derinlemesine incelemeden önce üç-beş rakibi yan yana karşılaştır. Tek bir analiz bir şirketin ne yaptığını gösterir. Rekabet haritası bütün kategorinin ne yaptığını gösterir: hangi taktikler masaya oturmanın bedeli (herkesin yaptığı asgari), hangisi tek bir şirketin bahsi ve kimsenin oynamadığı alan nerede.

## İçindekiler
- Ne zaman çalıştırılır
- Karşılaştırmayı çalıştır
- Matrisi oku
- Ücretli ve elle okunan sütunları ekle
- Kimin inceleneceğini seç
- Rekabet haritası teslimatı

---

## Ne zaman çalıştırılır

- Kullanıcı birden çok rakip adı veriyor veya "kategorimde herkes ne yapıyor?" diye soruyor.
- Tam bir analizden önce, incelemeye en çok değen şirketi seçmek için.
- Kullanıcının belirgin bir ana rakibi yoksa ve önce sahayı görmesi gerekiyorsa.

Üç-beş rakip kullan. Üçten az kalıp vermez; altıdan fazlası gürültüye döner.

Rakiplerin bir kısmı yalnız pazaryerinde satıyorsa (kendi alan adı yoksa) `compare` onlar için çalışmaz; o rakipleri mağaza sayfalarından elle okunan sütunlarla ekle.

## Karşılaştırmayı çalıştır

```bash
node <skill-klasoru>/scripts/teardown.mjs compare a.example b.example c.example --you sizin.example --out buyume-analizleri/rekabet-haritasi/matris.csv
```

`compare` her rakibin `robots.txt` ve site haritasındaki adresleri açar; SKILL.md'deki **Güvenlik notu**'na uyarak çalıştır.

`compare` her alan adı için ücretsiz olarak şunları okur:

- **Ana sayfa betikleri:** reklam pikselleri, analitik, test, ortaklık ve yaşam döngüsü araçları (`stack`'in imzalarıyla, yalnız güncel ana sayfa)
- **DNS:** pazarlama e-postası altyapıları, reklam ve sosyal medya hesabı doğrulamaları ve pazarlama alt alan adlarının arkasındaki altyapılar
- **Site haritası:** 10 veya daha fazla sayfası olan sayfa aileleri (şablonlar, entegrasyonlar, karşılaştırma, müşteriler, yerelleştirilmiş site)
- **İşe alım:** herkese açık Greenhouse, Lever veya Ashby panosundaki pazarlama kanalları (`jobs`'tan). Türk şirketlerinin çoğunda bu sütun boş kalır; iş ilanı sitelerinden elle doldur ve kaynağını yaz.

Şunları döndürür:

| Alan | Anlamı |
|---|---|
| `everyone` | Her rakipte görülen sinyaller. Bu kategoride masaya oturmanın bedeli |
| `most` | En az yarısında görülen sinyaller |
| `only_one` | Bir şirkette görülüp diğerlerinde görülmeyen sinyaller. Her biri bir bahistir, tam analizde kontrol etmeye değer |
| `you_missing` | En az yarısında görülüp kullanıcıda görülmeyen sinyaller (`--you` ister) |
| `you_unchecked` | Kullanıcının sitesinde okunamayan bir kaynaktaki (ana sayfa, site haritası veya iş ilanı panosu) boşluklar. Eksik değil, bilinmiyor: elle kontrol et |
| `you_only` | Kullanıcıda görülüp hiçbir rakipte görülmeyen sinyaller |
| `profiles` | Şirket başına: başlık, olası sektör, site haritası büyüklüğü, en büyük sayfa aileleri, işleve göre açık roller |

CSV tam matristir: sinyal başına bir satır, alan adı başına bir sütun. `profiles` içindeki sektör tahmini İngilizce sayfa metnine dayanır; Türkçe sitelerde boş veya yanlış olabilir.

## Matrisi oku

- **Kullanıcıda eksik olan asgariler** kapatılacak ilk açıklardır, ama yalnız kullanıcının aşamasına uyuyorsa. Her rakibin Meta pikseli olması bu kanalın burada olağan olduğunu söyler, kullanıcının yarın başlaması gerektiğini değil.
- **Tek bir şirketin bahsi** en ilginç satırdır. O şirketin diğerlerinden hızlı büyüyüp büyümediğine bak (aynı sağlayıcının trafik tahminleri; geliştirici araçlarında `adoption`; pazaryerinde değerlendirme sayısının seyri). Bahis artı daha hızlı büyüme, ilk çalıştırılacak analizdir.
- **Kimsenin yapmadığı** ya açık bir yoldur ya çıkmaz sokak. Eksik bir sayfa ailesi karşılanmamış arama talebi olabilir, denenip bırakılmış da olabilir. Fırsat demeden önce `sitemap-growth` veya Wayback ile bir zamanlar var olup kaldırılmış bir aile olup olmadığına, arama hacmine de bak.
- **İşe alım satırları diğerlerinin önünden gider.** Bugün SEO veya iş ortaklığı için eleman arayan bir rakip, üç-altı ay içinde o sayfa ailelerini veya programları gösterecektir.
- **Sinyaller Gözlemdir; strateji Çıkarımdır.** "Meta pikseli var" Gözlemdir. "Meta reklamı veriyor" reklam kütüphanesini ister. "Meta reklamları büyümelerini sürüklüyor" tam bir analiz ister.

## Ücretli ve elle okunan sütunları ekle

`compare` ücretsiz ve hızlı olanı kapsar. Şu sütunları elle veya kullanıcının araçlarıyla, kaynak ve tarih etiketiyle ekle:

| Sütun | Kaynak |
|---|---|
| Trafik tahmini ve 12 aylık eğilim | Her şirket için tek sağlayıcı (DataForSEO, Semrush, Ahrefs veya Similarweb), konum Türkiye |
| Marka dışı pay ve trafiğe göre en büyük sayfa ailesi | Aynı SEO aracı |
| Ağ başına yayındaki reklamlar | `sc-ads --country TR` veya `ads`'in verdiği reklam kütüphanesi bağlantıları |
| Yapay zekâ cevaplarında görünürlük payı | 2. aşamadaki istem izleme aracı, herkes için aynı Türkçe soru seti |
| Fiyat: giriş fiyatı, ücretsiz plan, deneme, taksit | Her fiyat sayfası, aynı gün (TL, KDV dâhil mi) |
| Yorum sayısı ve puanı | Uygulama mağazaları için `reviews --country tr`; pazaryeri, Google Haritalar, global B2B'de G2 veya Capterra elle |
| Şikâyet hacmi | Şikayetvar'da aynı tarih aralığında şikâyet sayısı ve en sık konu |
| Pazaryeri varlığı | Hangi pazaryerlerinde mağazası var, mağaza puanı ve değerlendirme sayısı |
| Konumlandırma | Her profilden `headline`, yan yana |

## Kimin inceleneceğini seç

Rakipleri şunlara göre sırala: büyüme hızı (aynı sağlayıcı), sahip oldukları `only_one` bahislerinin sayısı ve kullanıcının alıcısına yakınlık. Tam analiz için bir şirket öner ve nedenini bir satırda söyle.

## Rekabet haritası teslimatı

`buyume-analizleri/rekabet-haritasi/rekabet-haritasi.md`:

1. **Saha:** şirket başına başlık, trafik eğilimi ve açık rollerle bir satır
2. **Asgariler:** herkesin yaptığı ve bunlardan hangilerinin kullanıcıda eksik olduğu
3. **Bahisler:** her şirketin kendine özgü sinyalleri ve o şirketin daha hızlı büyüyüp büyümediği
4. **Açık yollar:** kimsenin yapmadığı, her biri arama talebi ve Wayback ile kontrol edilmiş
5. **Her birinin zayıf olduğu yer:** şirket başına en önemli şikâyet veya açık (bkz. [zayif-noktalar.md](zayif-noktalar.md))
6. **Öneri:** ilk incelenecek şirket ve bu ay kapatılacak tek açık, onu yürütecek skill'le

Rakiplerin anlık profilleri gerekiyorsa (konumlandırma, fiyat, özellikler) `pazarlama:rakip-profili` ile `rakip-profilleri/` altında çıkar; bu matris onların yerine geçmez.
