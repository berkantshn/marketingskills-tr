# E-ticaret ve Doğrudan Tüketiciye Satış (DTC): Çözümleme Rehberi

Bu rehberi hedef fiziksel ürünleri internetten doğrudan tüketiciye satıyorsa yükle: Shopify ve diğer e-ticaret altyapılarındaki mağazalar, abonelikli markalar ve pazaryerlerinde veya TikTok Shop'ta satan satıcılar. Burada büyüme bir kreatif ve marj oyunudur: ücretli sosyal medyada kreatif hacmi, teklif yapısı, tekrar satın alma ve kataloğun kendisi.

★ işaretli sinyaller bu sektörde en çok bilgi veren kanıtlardır (orijinal paketin işaretlemesi).

## İçindekiler
- Nasıl tanınır
- Burada büyümeyi ne sürükler
- Toplanacak sinyaller
- İçeriden bakmak
- Kopyalamayı sınırlayan kurallar
- Genellikle aktarılabilen taktikler
- Sorulacak ölçütler
- Türkiye notu

---

## Nasıl tanınır

- Site haritasında `/products/`, `/collections/` ve `/cart` yolları; `myshopify.com` CNAME kaydı veya Shopify betikleri (`cdn.shopify.com`). Türkiye'deki altyapılarda yol kalıpları farklıdır (`/urun/`, `/kategori/`, `/sepet` gibi); sayfa kaynağına elle bak.
- `teardown.mjs stack <alan-adı>` çıktısında e-ticaret uygulamaları: Klaviyo, Attentive, Postscript, Yotpo, Okendo, Recharge, Rebuy, Gorgias (orijinal paketin imza listesi; Türkiye'de yaygın araçlar listede olmayabilir).
- Meta ve TikTok pikselleri ve Meta reklam kütüphanesinde yoğun varlık.
- `teardown.mjs detect <alan-adı>` ve `teardown.mjs shopify <alan-adı>` bir Shopify mağazasını doğrular.
- **Alt tür:** "Abone ol, tasarruf et" seçeneği abonelik ekonomisi demektir; pazaryeri mağaza bağlantıları pazaryeri satışının önemli olduğunu, TikTok Shop bağlantıları içerik üreticisi odaklı ticareti gösterir.

## Burada büyümeyi ne sürükler

- **Kreatif hacmi:** Meta ve TikTok'ta büyüyen markalar haftada çok sayıda yeni reklam çıkarır ve işe yarayan birkaçını tutar. Yalnız yayındakileri değil, yeni kreatifleri say.
- **Teklif ve marj:** Paketler, ücretsiz kargo eşikleri, abonelik indirimleri ve alışverişe hediye, sipariş değerini reklam maliyetini karşılayacak kadar yükseltir. Teklif çoğu zaman ürün sayfasından daha önemlidir.
- **Tekrar satın alma:** E-posta ve SMS akışları, abonelikler ve yenileme zamanlaması, ücretli edinmenin kârlı olup olmadığını belirler.
- **Katalog:** Yeni ürün çıkışları, renkler ve sınırlı sayılı seriler geri gelmek için neden ve taze kreatif yaratır. Lansman sıklığı bir büyüme kaldıracıdır.
- **Pazaryerleri ve perakende:** Pazaryerleri, TikTok Shop ve sonra fiziksel mağazalar erişim ekler ama marj hikâyesini değiştirir. Satışın nereye kaydığına bak.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Yayın tarihleriyle tam katalog | `teardown.mjs shopify <alan-adı>` (Shopify mağazalarının çoğunda herkese açık `/products.json`) | Lansman sıklığı, fiyat değişiklikleri, indirim derinliği (karşılaştırma fiyatları) ve katalog büyümesi. Her çıkış bir hamle olur |
| ★ Çok satan sırası | `teardown.mjs shopify <alan-adı>` (tüm ürünler koleksiyonunun çok satana göre sıralaması) | Tahmin olmadan işi hangi ürünlerin taşıdığı |
| Kurulu uygulamalar | `teardown.mjs stack <alan-adı>` ve `shopify` | Elde tutma, yorum, ek satış ve abonelik araçları; ilk kayıt tarihiyle |
| ★ Kampanya takvimi | `teardown.mjs hero <alan-adı>` ve ana sayfanın arşiv kayıtları | Her kampanya, indirim derinliği ve ücretsiz kargo değişikliği, tarihli. Hamle olur |
| Haftalık yeni kreatif | `teardown.mjs sc-ads <marka>` veya Meta Reklam Kütüphanesi, başlangıç tarihine göre | Kreatif hızı ve tuttukları biçimler (kullanıcı içeriği, kurucu, statik görsel, iş birliği reklamları) |
| En uzun süren reklamlar | Başlangıç tarihine göre sıralanmış reklam kütüphaneleri | Para ödemeye devam ettikleri kancalar ve teklifler: performansları bilinmese de denemeye değer |
| İş birliği reklamları | Meta'daki "Ücretli iş birliği" etiketleri ve reklamlardaki içerik üreticisi hesapları | İçerik üreticisi odaklı ücretli sosyal medya ve hangi üreticilere ödedikleri |
| Ürün başına yorum sayısı | Ürün sayfaları ve yorum bileşenleri, zaman içinde | Ürün başına satışın yaklaşık göstergesi; ani artışlar yorum isteği veya numune programına işaret eder |
| E-posta ve SMS toplama teklifi | İlk ziyaretteki açılır pencere | Abone toplamak için kullandıkları indirim veya hediye |
| Pazaryeri varlığı | Markanın pazaryeri mağazası, yorum sayıları ve listelerde görünen sıralar | İşin ne kadarının pazaryerine kaydığı ve yorum hızı |
| TikTok Shop | ScrapeCreators TikTok Shop uç noktaları (orijinal pakete göre), mağaza sayfası; ülkede açık olup olmadığını kontrol et | İçerik üreticisi ortaklık satışları ve TikTok'taki ürün sırası |
| Ortaklık ve içerik üreticisi kodları | "[marka] indirim kodu" aramaları, kupon siteleri, içerik üreticisi bağlantı sayfaları | Satışı hangi üreticilerin ve sitelerin getirdiği ve standart indirim |
| Alışveriş reklamları | Kategori aramalarında Google Alışveriş sonuçları | Google'da yarışıp yarışmadıkları ve hangi ürünlerde |
| ★ Zaman içinde indirim derinliği | `shopify` karşılaştırma fiyatları ve kampanya takvimi | Büyümenin indirimle satın alınıp alınmadığı; artan indirimli satış payı çoğu zaman marj sorununun habercisidir |
| ★ Toptan ve perakendeye kayış | `/toptan` sayfası, bayi veya satış noktası sayfası ve perakendeci duyuruları | Yalnız doğrudan satıştan perakendeye geçiş; büyüme hikâyesini değiştirir ([hizli-tuketim-gida-icecek.md](hizli-tuketim-gida-icecek.md) rehberini, perakende ağırlıklıysa [perakende.md](perakende.md) rehberini de yükle) |

## İçeriden bakmak

Onayla, kullanıcının gerçek kimliğiyle ve kullanıcının belirlediği bir satın alma bütçesiyle:
- **E-posta ve SMS toplama:** Açılır pencereden ayrılmış gelen kutusuyla abone ol. Karşılama dizisini, indirimini ve zamanlamasını kaydet. SMS iznini yalnız kullanıcının kendi numarasıyla ve onayıyla ver.
- **Sepet terki:** Sepete ekle, e-postayla ödemeyi başlat ve bırak. Her hatırlatmayı ve indirimin büyüyüp büyümediğini kaydet.
- **Ödeme adımı:** Sipariş eklentilerinin, kargo eşiklerinin, ödeme seçeneklerinin (taksit, havale/EFT indirimi, kapıda ödeme, cüzdanlar) ve satın alma sonrası ek satış sayfasının ekran görüntüsünü al.
- **Satın alma (huni çözümleme):** Bütçe içinde bir kez satın al; teşekkür sayfası teklifini, satın alma sonrası akışı, paket içi kartları ve yorum isteğinin zamanlamasını gör (bkz. [../huni-cozumlemesi.md](../huni-cozumlemesi.md)).
- **İade:** İade koşullarını oku; ürünü yalnız yayımlanmış koşullara göre ve kullanıcı isterse iade et.
- Stok yoklamak için iptal etmeyi düşündüğün sipariş verme, kupon birleştirme hatalarını istismar etme.

## Kopyalamayı sınırlayan kurallar

- **Etkileyici ve ortaklık içeriği:** Reklam etiketi zorunludur; içerik üreticisi programını etiketiyle kopyala: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`.
- **Sahte yorumlar:** Yorum satın almak, uydurmak veya gizlemek yok; yorum yayın kuralları için aynı dosyadaki yorum ve puan bölümü.
- **SMS ve e-posta:** Tanıtım iletisi önceden onay ve İYS kaydı ister; akışı uyumlu onayla kopyala: `references/iys-ticari-ileti.md`.
- **Abonelikler:** "Abone ol, tasarruf et" kurgusunda açık şartlar, onay ve kolay iptal gerekir: `references/tuketici-ve-abonelik.md`.
- **Fiyat iddiaları:** "Eski fiyat" ve "indirimli fiyat" gösterimi kurallara bağlıdır; rakibin referans fiyat dilini kopyalamadan önce `references/indirim-ve-fiyat.md`.
- **Ürün iddiaları:** Sağlık, takviye ve kozmetik iddiaları ayrıca düzenlenmiştir; kendi kanıtın olmadan rakibin iddiasını kopyalama (`references/reklam-ve-etkileyici.md`; takviye ve sağlık beyanları için hukukçu).
- **Platform politikaları:** Orijinal pakete göre Meta ve TikTok reklam politikaları öncesi-sonrası görsellerini ve bazı ürün kategorilerini kısıtlar; güncel politika sayfasını kontrol et.
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

| Taktik | Hangi skill'le |
|---|---|
| Kanıtlanmış kancalarla yüksek hacimli kreatif testi | `pazarlama:reklam-kreatifi`, `pazarlama:reklam-yonetimi` |
| E-posta toplama açılır penceresi ve karşılama teklifi | `pazarlama:acilir-pencereler`, `pazarlama:eposta-akislari` |
| Sepet terki ve satın alma sonrası akışlar | `pazarlama:eposta-akislari`, `pazarlama:sms-ve-whatsapp` |
| Paketler, eşikler ve abone ol-tasarruf et | `pazarlama:teklif-tasarimi`, `pazarlama:fiyatlandirma` |
| İçerik üreticisi ve ortaklık programı | `pazarlama:etkileyici-pazarlama`, `pazarlama:tavsiye-programi` |
| Ürün çıkışı ve kampanya takvimi | `pazarlama:lansman` (henüz yayımlanmadıysa orijinal paketteki `launch`), `pazarlama:pazarlama-plani` (henüz yayımlanmadıysa orijinal paketteki `marketing-plan`) |
| Arama için koleksiyon ve kategori sayfaları | `pazarlama:programatik-seo`, `pazarlama:seo-denetimi` |
| Ürün sayfası ve ödeme adımı dönüşümü | `pazarlama:donusum-optimizasyonu` |
| Pazaryeri mağazası ve ürün kartı | `pazarlama:pazaryeri-listeleme` |

## Sorulacak ölçütler

- **Karma müşteri edinme maliyeti (CAC) ve MER:** toplam pazarlama harcamasının yeni müşteri sayısına oranı ve gelirin toplam pazarlama harcamasına oranı.
- **Sipariş başına katkı marjı:** gelirden ürün, kargo, ödeme, pazaryeri komisyonu ve reklam maliyetleri düşüldükten sonra kalan.
- **Ortalama sipariş değeri:** sipariş başına gelir ve onu neyin artırdığı.
- **Tekrar satın alma oranı:** belirli bir sürede yeniden alan müşteri payı.
- **Müşteri yaşam boyu değeri:** belirli bir dönemde müşteri başına brüt kâr.
- **Abonelik kaybı (churn):** abonelik ürünlerinde aylık iptal ve atlamalar.
- **Kreatif isabet oranı:** bir harcama veya getiri eşiğine ulaşan yeni reklamların payı.

## Türkiye notu

- **Altyapılar ve pazaryerleri:** Türkiye'de DTC markaları Shopify'ın yanında yerli altyapılarda da (ör. ikas, Ticimax, IdeaSoft, T-Soft) çalışır; `shopify` komutu bunlarda çalışmaz, kataloğu sitenin kendisinden ve Wayback'ten elle oku. Satışın önemli bir kısmı çoğu zaman pazaryerlerindedir (ör. Trendyol, Hepsiburada, Amazon.com.tr, n11, Çiçeksepeti, Pazarama); markanın pazaryeri mağaza sayfası, ürün sayısı ve değerlendirme sayısı zaman içinde izlenir (`pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md`).
- **Ödeme ve teklif:** Taksit seçenekleri, havale/EFT indirimi, kapıda ödeme ve ücretsiz kargo eşiği Türkiye'de teklifin ana parçalarıdır; ödeme adımında bunları kaydet.
- **Kampanya dönemleri:** Efsane Cuma / Black Friday, 11.11, yılbaşı, Anneler ve Babalar Günü, Sevgililer Günü ve bayramlar kampanya takvimini belirler; bir sıçramayı bu dönemlerden ayırmadan hamleye bağlama (bkz. [../zaman-cizelgesi-analizi.md](../zaman-cizelgesi-analizi.md)).
- **Tipik kanallar:** Instagram ve TikTok reklamları, içerik üreticisi iş birlikleri, WhatsApp üzerinden sipariş ve destek, pazaryeri içi reklamlar.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD kuralları (etkileyici yönergeleri, sahte yorum kuralı, SMS onayı, otomatik yenileme ve referans fiyat kuralları) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/ecommerce-dtc.md) (İngilizce) ve o ülkedeki bir hukukçu.
