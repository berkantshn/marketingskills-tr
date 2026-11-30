# Büyüme Analizi için Veri Kaynakları

Her aşamanın kanıtı nereden gelir. Arama ve trafik verisinde skill belli bir araca bağlı değildir: kullanıcının elinde ne varsa onu kullan, ama her eğri için tek sağlayıcı tut. Sosyal medya gönderileri ScrapeCreators veya Apify'dan gelir. Önce ücretsiz kaynaklar. Ücretli bir çağrının maliyetini yapmadan önce söyle ve tavana karşı bir ara toplam tut.

**Bir çalıştırma neye mal olur.** Hızlı mod, yalnız betik ve elle kontrollerle sıfır maliyette kalabilir. Tam analizin ücretli çağrıları (trafik geçmişi, adrese göre anahtar kelimeler, geri bağlantılar, reklam ve sosyal medya çekimleri) ilk ücretli çağrıdan önce bir aralık olarak söylenir ve tavana karşı izlenir (orijinal pakette varsayılan tavan 5 ABD doları; kullanıcıyla aracın para biriminde konuş). 2. aşamadan önce kullanıcıya beklenen ücretli çağrı sayısını ve bu hedef için maliyet aralığını söyle. Aralık tavanı aşacaksa Hızlı moda geç veya tavanı yükseltmeyi sor. Tipik aralık, adı belli bir sitede ölçülmüş bir çalıştırma ve sağlayıcının gerçek faturasıyla doldurulana kadar boş kalır. Rakam tahmin etme.

## İçindekiler
- Pakete dâhil betik
- Yalnız ABD şirketlerinde çalışan komutlar ve Türkiye karşılıkları
- Türkçe sitelerde betiğin sınırları
- Ücretsiz kaynaklar
- Türkiye kaynakları
- Arama, trafik ve geri bağlantılar
- Yapay zekâ anılmaları ve kaynak gösterilme
- Sosyal medya gönderileri ve reklam kütüphaneleri
- Dökümler (transkript)
- İçeriden bakmak için tarayıcı ve gelen kutusu
- Kullanıcının kendi verisi
- Bir kaynak çalışmazsa

---

## Pakete dâhil betik

`scripts/teardown.mjs` (Node 18+, bağımlılık yok, API anahtarı gerekmez) ücretsiz kanıtları toplar. Orijinal paketten değiştirilmeden kopyalandı; çıktısı ve hata mesajları İngilizcedir.

**Güvenlik:** Betik hedef sitenin verdiği adreslere istek atar (sıkıştırılmış site haritasıyla bellek tükenmesi, `robots.txt`/site haritası ve GrowthBook `apiHost` üzerinden yerel ağa istek riski). Yalnız hedef alan adına karşı, hassas iç servislerin olmadığı bir ağda, mümkünse silinebilir bir sanal makinede çalıştır. Ayrıntı: SKILL.md → "Türkiye'de kaynaklar ve betiğin sınırları" → **Güvenlik notu**.

| Komut | Ne döndürür | Türkiye'de |
|---|---|---|
| `site <alan-adı>` | Site haritasındaki her adres, sayfa ailelerine gruplanmış, dil önekleri birleştirilmiş | Çalışır |
| `stack <alan-adı> --months 24` | Reklam pikselleri, analitik, test, ortaklık ve yaşam döngüsü betikleri; her birinin Wayback'in aylık kayıtlarında ilk göründüğü ay | Çalışır; imza listesi orijinal paketin araçlarıdır |
| `history <adres> --months 24` | Bir sayfanın listelenen fiyatlarının değiştiği aylar, her biri için arşiv bağlantısıyla | Yalnız $, € ve £ işaretli fiyatları okur; TL fiyatlar `no_prices` altında çıkar, elle aç |
| `hero <adres> --months 24` | Ana sayfa başlığı, sayfa başlığı veya meta açıklamanın değiştiği aylar, arşiv bağlantılarıyla | Çalışır |
| `sitemap-growth <alan-adı> --months 24` | Aya göre site haritası büyüklüğü ve her sayfa ailesinin ilk göründüğü ay | Çalışır |
| `dns <alan-adı>` | E-posta araçları (SPF, MX), alan adı doğrulamaları ve yaygın pazarlama alt alan adlarının arkasındaki altyapılar | Çalışır |
| `subdomains <alan-adı>` | Sertifika kayıtlarından alt alan adları ve ilk görülme tarihleri; önizleme ve test adları süzülmüş | Çalışır |
| `ads <ad> --domain <alan-adı>` | Şirket için Meta, Google, LinkedIn ve TikTok reklam kütüphanesi bağlantıları | Bağlantılar açılır; ülke filtresini Türkiye'ye elle ayarla |
| `sc-ads <ad> --domain <alan-adı>` | ScrapeCreators üzerinden yayındaki Meta, Google ve TikTok reklamları (`SCRAPECREATORS_API_KEY` gerekir; `--dry-run` istekleri gösterir) | `--country TR` ver; kapsam kütüphaneye göre değişir |
| `detect <alan-adı>` | Olası sektör paketleri ve gerekçeleri (betikler, sayfa metni, şema türleri) | Sayfa metni kalıpları İngilizce; Türkçe sitede sektörü elle belirle. Paket adı → Türkçe rehber eşlemesi SKILL.md 1. aşamadaki tabloda, rehberler [sektorler/](sektorler/) klasöründe |
| `shopify <alan-adı>` | Herkese açık Shopify kataloğu: oluşturulma tarihli ürünler, fiyat ve indirim işaretleri, çok satan sırası, kurulu uygulamalar | Yalnız Shopify mağazaları |
| `experiments <alan-adı>` | İstemci tarafı test araçları ve okunabilir Optimizely ile GrowthBook yapılandırma adları | Çalışır |
| `phones <adres>` | Sayfadaki telefon numaraları, çağrı takibi araçları ve tarayıcıda kontrol için UTM'li adresler | Çağrı takibi imzaları orijinal paketin araçlarıdır; WhatsApp bağlantılarına elle bak |
| `filings <şirket>` | ABD SEC başvuruları ve Form D yatırım bildirimleri | **Yalnız ABD şirketleri** |
| `cfpb <şirket>` | ABD CFPB tüketici şikâyetleri aya göre | **Yalnız ABD şirketleri** |
| `fdic <banka>` | ABD FDIC çeyreklik varlık, mevduat ve çalışan sayısı | **Yalnız ABD bankaları** |
| `jobs <alan-adı>` | Herkese açık Greenhouse, Lever veya Ashby panosundaki açık roller: işlevler, eleman aranan pazarlama kanalları, anılan araçlar, diller | Yalnız bu üç pano; Türk şirketlerinde iş ilanı sitelerini elle oku |
| `reviews <uygulama> --domain <alan-adı>` | App Store yorumları: aya göre hacim ve puan, 1-2 yıldıza kayan terimler, son düşük puanlı yorumlar (başka kaynaklar için `--from dosya.csv`) | `--country tr` ver; `complaint_terms` Türkçe metinde güvenilmez |
| `adoption --npm <paket> --pypi <paket> --github <sahip/depo>` | Aylık npm ve PyPI indirmeleri ve GitHub yıldız geçmişi (yıldızlar `GITHUB_TOKEN` ister) | Çalışır |
| `compare <alan-adı> <alan-adı> ... --you <alan-adı>` | Birden çok rakip yan yana: herkesin yaptığı, yalnız birinin yaptığı, kullanıcıda eksik olan (Rekabet haritası modu) | Çalışır; işe alım sütunu yalnız üç panoyu görür |
| `moves` | Hamle kümesi başına ivme farkı ve öncü kanallar (7. aşama) | Çalışır |
| `diff` | Yeni günlükte olup eskisinde olmayan hamleler (İzleme modu) | Çalışır |

Yöntem notlarına yazılacak sınırlar:
- `stack` yalnız sayfa kaynağındaki betikleri görür. Etiket yöneticisiyle veya çerez onayından sonra yüklenen etiketler görünmez; Türkiye'de KVKK çerez bandı yaygın olduğu için bu sık olur. Eksik bir piksel, kanalın kullanılmadığının kanıtı değildir.
- `stack`'in ilk ayı, betiğin göründüğü ilk aylık kayıttır. Dönemin başlangıç ayına eşitse (`present_at_start`) araç zaten oradaydı.
- Bir site betikle erişimi engellediğinde `detect`, `experiments` ve `phones` son Wayback kaydını okur ve bunu `source` alanında söyler. Betik engeli aşmak için kendini gizlemez.
- `history` fiyatları HTML'den okur. Fiyatı JavaScript ile çizilen sayfalar `no_prices` altında çıkar. O kayıtları elle aç.

## Yalnız ABD şirketlerinde çalışan komutlar ve Türkiye karşılıkları

`filings`, `cfpb` ve `fdic` ABD kamu kurumlarının veri kaynaklarını sorgular; Türk şirketi için sonuç döndürmez veya yanlış şirketi eşleştirebilir. Türk şirketinde bunları çalıştırma. Aynı soruların Türkiye'deki karşılığı bir komut değil, bir yöntemdir:

| ABD komutu | Ne soruyor | Türkiye'deki yöntem |
|---|---|---|
| `filings` | Şirketin resmî bildirimleri, yatırım turları | Halka açık şirketlerde **KAP** bildirimleri (finansal raporlar, özel durum açıklamaları); her şirket için **Türkiye Ticaret Sicili Gazetesi** ilanları (kuruluş, ticaret unvanı, adres, sermaye değişiklikleri). Yatırım turları için girişim medyası ve Startups.watch ikincil kaynaktır |
| `cfpb` | Tüketici şikâyetlerinin aylık seyri | **Şikayetvar** marka sayfasında aya ve konuya göre şikâyet sayımı; pazaryeri ve uygulama mağazası yorumlarında 1-2 yıldızlı yorumlar |
| `fdic` | Bankanın çeyreklik büyüklüğü | Halka açık bankalarda KAP'taki çeyreklik finansal raporlar; diğerlerinde bankanın kendi yatırımcı ilişkileri sayfası |

Bu kaynakların nasıl okunacağı, ne söyleyip ne söylemediği ve adil yazım kuralları `pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md` içinde; aynı kuralları kullan. Kısa hatırlatma:

- **KAP** yalnız payları Borsa İstanbul'da işlem gören şirketler içindir; çoğu KOBİ, e-ticaret markası ve girişim orada yoktur. "KAP'ta bildirimi görülmedi" yaz, "halka açık değil" diye kesin hüküm verme. Bildirimden çıkardığın yorum Çıkarımdır; yatırım tavsiyesi niteliğinde yorum yazma.
- **Ticaret Sicili Gazetesi** ilanları hukuki geçmişi tarihler; gelir veya müşteri sayısı göstermez. Bir sermaye artırımını ayrı bir kaynak olmadan "yatırım aldılar" diye yazma; `hamleler.csv`'ye `kind: raise`, kanıt: Çıkarım olarak gir.
- **Şikayetvar** tanımı gereği yalnız şikâyet toplar ve yıldız puanı vermez; `reviews --from` puansız satırları atar. Şikâyetleri aya ve konuya göre tabloya dök, sayımı kodla yap. Müşterisi çok olan markanın şikâyeti de çoktur: aylık şikâyet sayısı aynı zamanda kaba bir büyüme sayacıdır.

## Türkçe sitelerde betiğin sınırları

- **TL fiyatlar:** `history` yalnız $, € ve £ işaretli fiyatları tanır. "₺" veya "TL" ile yazılmış fiyatlar okunmaz; fiyat sayfasının Wayback kayıtlarını elle aç ve her kayıttaki paket fiyatlarını tarihleriyle tabloya yaz. KDV dâhil mi, kampanya fiyatı mı, not et.
- **Sektör tespiti:** `detect` kalıpları İngilizce ifadelerdir ("add to cart", "book a demo"). Türkçe sitede düşük puan veya yanlış sektör çıkabilir; şema türleri ve araç imzaları yine işe yarar. Sektörü kullanıcıyla doğrula.
- **Şikâyet terimleri:** `reviews` kelimeleri yalnız İngilizce harflerle böler ve İngilizce durdurma listesi kullanır; Türkçe metinde "ödeme", "şikâyet" gibi kelimeler parçalanır. Hacim, aylık puan ve dağılım doğru kalır; temaları `recent_low` yorumlarını okuyarak elle çıkar.
- **İş ilanları:** `jobs` Greenhouse, Lever ve Ashby dışındaki panoları görmez. LinkedIn, Kariyer.net gibi iş ilanı sitelerini ve şirketin kariyer sayfasını tarayıcıda oku; eski ilanlar için kariyer sayfasının Wayback kayıtlarına bak. İlanları `ilanlar.csv`'ye (`id,title,function,department,location,posted,url`) elle gir.
- **E-ticaret altyapısı:** `shopify` yalnız Shopify mağazalarında katalog döndürür. Başka bir altyapıdaki siteyi veya yalnız pazaryerinde satan markayı mağaza sayfasından, yeni ürün ve kampanya sayfalarının arşiv kayıtlarından oku.
- **Araç imzaları:** `stack`, `phones` ve `compare` orijinal paketin araç listesini kullanır. Türkiye'de yaygın analitik, pazarlama otomasyonu veya çağrı takibi araçları listede olmayabilir; sayfa kaynağında elle ara ve bulduğunu Gözlem olarak yaz.

## Ücretsiz kaynaklar

| Kaynak | Ne için |
|---|---|
| Hedefin sitesi | Fiyat, kayıt akışı, yardım belgeleri, sürüm notu tarihleri, ortaklık ve iş ortağı sayfaları, rozetler; yasal bilgilerde ticaret unvanı |
| Wayback Machine | Sayfaların ve sayfa ailelerinin ilk ne zaman çıktığı: `web.archive.org/cdx/search/cdx?url=hedef.example/sablonlar/*&output=json&collapse=urlkey` arşivlenmiş adresleri tarihleriyle listeler |
| Reklam kütüphaneleri | Yayındaki reklamlar, yayın tarihleri ve açılış sayfaları (`ads` bağlantıları) |
| Google Trends | Marka arama hacmi yoksa, ülke filtresi Türkiye seçilerek aya göre göreli marka ilgisi |
| Yapay zekâ asistanları | 2. aşamanın yapay zekâ cevap kontrolleri, elle |
| Arama operatörleri | `"X ile yapıldı"`, `"X alternatifi"`, `"X yerine"`, `site:eksisozluk.com "X"`, `site:sikayetvar.com "X"`, `site:hedef.example/karsilastirma`; Türkçe karaktersiz yazımı da ara |
| Kariyer sayfası ve iş ilanı siteleri | İşe alım kontrolü için açık roller |
| App Store, npm, PyPI ve GitHub API'leri | Yorumlar (`reviews`), indirmeler ve yıldızlar (`adoption`) |

## Türkiye kaynakları

Türk hedeflerde yukarıdakilerin yanına şunlar eklenir. Her birinin resmî tanımı ve okuma kuralları `pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md` içinde:

| Kaynak | Büyüme analizinde ne verir |
|---|---|
| KAP (halka açık şirketler) | Çeyreklik gelir ve bölüm bilgisi: trafik eğrisinin yanına konacak gerçek bir ölçek eğrisi; özel durum açıklamalarının tarihleri hamle olur |
| Türkiye Ticaret Sicili Gazetesi | Kuruluş, ticaret unvanı, adres ve sermaye değişikliklerinin tarihleri (Çıkarım düzeyinde hamle) |
| Şikayetvar | Aylık şikâyet sayısı ve konuları; zayıf noktalar ve kaba bir büyüme sayacı |
| Pazaryeri mağaza sayfaları (Trendyol, Hepsiburada, n11, Amazon.com.tr, Çiçeksepeti, Pazarama gibi) | Mağazanın açılışı, değerlendirme ve ürün sayısının seyri (eski hâlleri Wayback'te varsa), kampanya ve kupon katılımı |
| Uygulama mağazası sayfaları (Türkiye vitrini) | Yorum hacmi ve puanı aya göre (`reviews --country tr`), sürüm geçmişi |
| Google Haritalar işletme profili | Şubeli işletmelerde şube başına yorum sayısı ve yeni şube açılışları |
| İş ilanı siteleri ve kariyer sayfası | Hangi kanalın büyütüleceği, ilk görülme tarihleri |
| Girişim medyası ve Startups.watch | Yatırım, satın alma ve lansman haberlerinin tarihleri; ikincil kaynak, adresler `tools/TURKIYE.md` → "Girişim medyası ve dizinleri" |
| Ekşi Sözlük, forumlar, Reddit Türkçe toplulukları | "X'ten Y'ye geçtim", şikâyet ve öneri başlıkları; okuma kuralları `pazarlama:musteri-arastirmasi` → `references/kaynak-rehberleri.md` |

Otomatik veri toplamadan önce her sitenin güncel kullanım koşullarına bak; izin vermiyorsa veya emin değilsen elle oku. Giriş gerektiren alanlara ve kapalı gruplara girme. Bu paket bu sitelerin kullanım koşullarını doğrulamadı.

## Arama, trafik ve geri bağlantılar

Bunlardan kullanıcının elinde olanı kullan. Eğri için birini seç ve bütün dönem boyunca, 8. aşamada kullanıcının alan adı için de onu kullan. Konumu Türkiye, dili Türkçe seç; varsayılan çoğu zaman ABD'dir.

| Kaynak | Aylık geçmiş | Adrese göre anahtar kelimeler | Geri bağlantı ve bağlantı metni | Erişim (orijinal pakete göre) |
|---|---|---|---|---|
| [DataForSEO](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/dataforseo.md) (İngilizce) | Geçmiş sıralama özeti | Sıralanan anahtar kelimeler | Geri bağlantı özeti, bağlantı metinleri | Çağrı başına ödeme; orijinal depoda komut satırı aracı |
| [Semrush](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/semrush.md) (İngilizce) | Organik trafik geçmişi | Organik pozisyonlar | Geri bağlantılar, bağlantı metinleri | Abonelik; MCP |
| [Ahrefs](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/ahrefs.md) (İngilizce) | Organik trafik geçmişi | Organik anahtar kelimeler | Yönlendiren alan adları, bağlantı metinleri | Abonelik; MCP |
| [Similarweb](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/similarweb.md) (İngilizce) | Aya göre ziyaret ve trafik kaynakları | En iyi anahtar kelimeler | - | Abonelik |
| [RankParse](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/rankparse.md) (İngilizce) | - | - | Geri bağlantılar, teknoloji altyapısı | Çağrı başına ödeme |

Sayfa kaynağının ötesindeki teknoloji altyapısı için [TheirStack](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/theirstack.md) (İngilizce) araçları iş ilanlarından çıkarır ve işe alım kontrolünü de karşılar (Türk iş ilanı sitelerini kapsayıp kapsamadığı doğrulanmadı). Haber, yatırım ve anılmalar için [Exa](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/exa.md) (İngilizce) web'de anlama göre arar. Çok sağlayıcılı veri geçitleri (tek anahtar, birçok sağlayıcı, çağrı başına ödeme) orijinal paketin [araç listesinde](https://github.com/coreyhaines31/marketingskills/blob/main/tools/REGISTRY.md) (İngilizce).

Türkçe aramalarda karaktersiz yazımlar ("kosu ayakkabisi") ayrı anahtar kelime görünebilir; birleştirme kuralları `pazarlama:seo-denetimi` → `references/turkce-seo.md`.

## Yapay zekâ anılmaları ve kaynak gösterilme

Kullanıcının bağlı istem izleme aracını kullan. Zaman içinde görünürlük payını ve kaynak gösterilmeyi verir; bunlar trafiğin yanında zaman çizelgesine konabilir. Hedef ve kullanıcı için aynı Türkçe soru setini çalıştır.

| Seçenek | Notlar |
|---|---|
| İstem izleme araçları | Orijinal pakete göre Peec AI, Otterly, ZipTie, LLMrefs, Profound, Omnia, Ahrefs Brand Radar, Semrush. Araçlar ve Türkçe soru seti: `pazarlama:yapay-zeka-seo` → `references/istem-portfoyu.md` |
| [Magister](https://magistermarketing.com?ref=marketingskills) | Orijinal pakete göre bağlı çalışma alanından asistanlar genelinde yapay zekâ görünürlük kontrolleri ve kaynak gösterilme raporları çalıştırır |
| Elle kontrol | Ücretsiz yedek: ChatGPT, Perplexity, Gemini ve Google AI Overviews'ta alıcının soracağı üç-beş Türkçe soruyu sor; markaların anılma sırasını ve kaynak gösterilen sayfaları kaydet |

*Açıklama: Magister'i bu paketin orijinalini yazan ve bakımını yapan Corey Haines geliştiriyor.*

## Sosyal medya gönderileri ve reklam kütüphaneleri

Uç noktalar orijinal pakete göredir; kullanmadan önce sağlayıcının güncel belgesine bak.

| İhtiyaç | [ScrapeCreators](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/scrapecreators.md) (İngilizce) | [Apify](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/apify.md) (İngilizce) |
|---|---|---|
| YouTube videoları ve Shorts | `/v1/youtube/channel-videos`, `/v1/youtube/channel/shorts` | YouTube kazıyıcı aktörleri |
| TikTok videoları | `/v3/tiktok/profile/videos` | TikTok kazıyıcı aktörleri |
| Instagram gönderileri | `/v2/instagram/user/posts` | Instagram kazıyıcı aktörleri |
| X gönderileri | `/v1/twitter/user-tweets` | X kazıyıcı aktörleri |
| Reddit anılmaları | `/v1/reddit/search` | Reddit kazıyıcı aktörleri |
| Meta reklamları | `/v1/facebook/adLibrary/company/ads` | Meta Reklam Kütüphanesi aktörleri |
| Google reklamları | `/v1/google/company/ads` | Google Ads Şeffaflık Merkezi aktörleri |
| TikTok reklamları | `/v1/tiktok/ad-library/search` | TikTok reklam aktörleri |
| LinkedIn gönderileri ve reklamları | Kullanılmaz | Kullanılmaz |

- **ScrapeCreators** platformlar arasında tek anahtar ve tek yanıt biçimi sunar; kanal başına çekimler hızlıdır. Kredi üzerinden faturalanır.
- **Apify** toplu çekimlere, zamanlanmış çalıştırmalara ve ScrapeCreators'ın kapsamadığı platformlara uyar. Her aktörün kendi girdisi ve fiyatı vardır; önce sayfasını oku.
- **LinkedIn:** şirket sayfasını, çalışan gönderilerini ve LinkedIn Reklam Kütüphanesi'ni elle oku. Bu paket LinkedIn'den veri kazımaz.
- **Reklam kütüphanelerinin Türkiye kapsamı:** Her kütüphane farklı ülkelerin reklamlarını farklı ölçüde gösterir. Meta'nın API'sinin Türkiye'de gösterilen sıradan ticari reklamları kapsamadığı ve bunların web arayüzünden görüldüğü `pazarlama:reklam-yonetimi` → `references/kreatif-arastirma-otomasyonu.md` içinde. Diğer kütüphanelerde ülke filtresini Türkiye'ye ayarla; sonuç boşsa "kütüphanede bulunamadı" yaz, "reklam vermiyor" deme.
- Medya adreslerinin süresi dolar. Küçük resimleri ve kapakları çekimle aynı çalıştırmada indir.
- Ücretli kaynak yoksa YouTube Data API (anahtarla ücretsiz) ve Reddit'in herkese açık JSON'u orijinal pakete göre iyi yedeklerdir.

## Dökümler (transkript)

4. aşama (ekip sesleri) ve 5. aşamadaki podcast reklamı araması için:

| Kaynak | Yol |
|---|---|
| YouTube, TikTok, X videoları | ScrapeCreators döküm uç noktaları veya YouTube'un kendi altyazıları (Türkçe otomatik altyazı hatalı olabilir; alıntıyı videodan doğrula) |
| Podcast'ler | Akıştaki `podcast:transcript` etiketi, programın YouTube yüklemesi veya kullanıcının anahtarı varsa bir podcast arama API'si (Listen Notes, Podscan); yoksa sesi indirip yerelde yazıya dök |

## İçeriden bakmak için tarayıcı ve gelen kutusu

3. aşama için, her adımda kullanıcının onayıyla:

| İhtiyaç | Seçenekler |
|---|---|
| Ajanın sürdüğü ve ekran görüntüsü aldığı bir tarayıcı | Claude in Chrome, agent-browser, [Browserbase](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/browserbase.md) (İngilizce) |
| E-posta dizisi için gelen kutusu | Kullanıcının kendi alan adında ayrılmış bir adres veya takma ad |
| SMS ve WhatsApp iletileri için numara | Kullanıcının şirketine ait, yalnız bu analiz için kullanılan bir hat (kişisel numara değil) |

## Kullanıcının kendi verisi

8. aşama için:

| Kaynak | Ne ekler |
|---|---|
| [Google Search Console](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/google-search-console.md) (İngilizce) | Sayfa ailesine göre gösterim ve tıklama; hedefin kazanan ailelerinin kullanıcıda olup olmadığı |
| [GA4](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/ga4.md), [PostHog](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/posthog.md), [Plausible](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/plausible.md) (İngilizce) | Kanal karışımı ve kayıt dönüşümü |
| [Google Ads](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/google-ads.md), [Meta Ads](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/meta-ads.md) (İngilizce) | Kullanıcının hangi ağlarda reklam verdiği ve orada neyin işe yaradığı |
| Pazaryeri satıcı paneli | Kullanıcının pazaryeri satışları, görüntülenme ve dönüşüm rakamları; hedefin mağaza sayfasındaki görünür sayılarla yalnız aynı türden sayıyla kıyasla |
| Kullanıcının sosyal medya hesapları | Yan yana kıyas için 6. aşamadaki içerik çekiminin aynısı |

Kullanıcının gerçek rakamlarını yalnız birbiriyle kıyasla. Hedefe karşı her iki alan adı için de aynı sağlayıcının tahminini kullan. Türkiye'de kullanılan analitik ve reklam servisleri: `tools/TURKIYE.md` → "Analitik ve reklam".

## Bir kaynak çalışmazsa

- **Engellenen sayfa:** bir başka yolu dene (başka bir okuyucu, Wayback kopyası). Hâlâ engelliyse yöntem notlarına yaz ve devam et.
- **Uç nokta hatası:** aynı iş için bir başka kaynağı dene. Hâlâ çalışmıyorsa öğeyi "yok" diye işaretle. Asla tahmin etme.
- **Geçmiş yok:** bir araç yalnız güncel veri veriyorsa eğrinin belli bir tarihten önce olmadığını söyle. Araya başka bir sağlayıcı ekleme.
