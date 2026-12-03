# Konaklama ve Seyahat: Çözümleme Rehberi

Bu rehberi oteller, apart ve günlük kiralık evler, restoranlar ve restoran zincirleri, seyahat markaları ve tur operatörleri için yükle. Burada büyüme aracılarla verilen bir mücadeledir: talebin büyük kısmı çevrim içi seyahat acentelerinin (OTA), fiyat karşılaştırma (metaarama) sitelerinin ve yemek siparişi uygulamalarının elindedir. Asıl soru, markanın bu platformların getirdiği erişimi kaybetmeden doğrudan rezervasyonu ve siparişi nasıl kazandığıdır.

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

- Ana çağrı olarak bir rezervasyon motoru, rezervasyon bileşeni veya "Online sipariş ver" düğmesi.
- Sayfa kaynağında veya `rezervasyon.`, `book.`, `siparis.` gibi alt alan adlarında CNAME olarak rezervasyon araçları; `teardown.mjs stack` ve `teardown.mjs dns` bunları gösterir (otel rezervasyon motorları, restoran rezervasyon ve online sipariş platformları).
- Adresli lokasyon sayfaları, menüler, oda tipleri veya tur tarihleri; otel, restoran ya da etkinlik yapısal verisi.
- Sadakat programı sayfaları ve "doğrudan rezervasyonda en iyi fiyat" mesajı.
- `teardown.mjs detect <alan-adı>` bunları birlikte konaklama veya seyahat olarak işaretler; kalıpları İngilizce metne göre arar, Türkçe sitede sektörü elle belirle.

## Burada büyümeyi ne sürükler

- **Doğrudan ve aracılı satış dengesi.** OTA veya sipariş uygulaması üzerinden gelen her rezervasyon ve sipariş komisyon demektir. Toplam talep yerinde saysa bile doğrudan satışa kayış çoğu zaman asıl büyüme hikâyesidir.
- **Metaarama ve Google önemlidir.** Otel ve seyahat markaları Google Otel aramasında, metaarama sitelerinde ve Google İşletme Profili'nde yarışır. Oradaki sıra, gösterilen fiyat ve yorumlar tıklamayı belirler.
- **Yorumlar ve fotoğraflar dönüştürür.** Seyahat ve yorum platformlarındaki puan, bir ilanın tıklanıp tıklanmayacağına karar verir.
- **Sezon ve etkinlikler.** Talep sezonu, tatilleri ve yerel etkinlikleri izler. Bir ayı geçen yılın aynı ayıyla karşılaştır.
- **Sadakat ve tekrar ziyaret.** Zincirlerde ve restoranlarda sadakat uygulaması ve müşteri ilişkileri sistemi tekrar sıklığını yükseltir; marj oradadır.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Zaman içinde doğrudan rezervasyon teklifleri | Ana sayfa ve rezervasyon sayfasında `teardown.mjs hero <url>` ve arşiv kayıtları: "en iyi fiyat garantisi", üye fiyatı, yalnız doğrudan rezervasyona özel ayrıcalıklar (`history` TL fiyatları okumaz; fiyatı elle oku) | Doğrudan rezervasyonu ne zaman zorlamaya başladıkları; her değişiklik `hamleler.csv`'de bir hamle olur |
| ★ Fiyat eşitliği yoklaması | Aynı oda ve tarih için fiyatı kendi sitelerinde (girişsiz ve üye girişiyle), başlıca OTA'larda ve Google Otel aramasında karşılaştır | Herkese açık fiyatı eşit tutup yalnız üye girişiyle görünen bir fiyatla mı ucuzladıkları; orijinal pakete göre fiyat eşitliği şartlarını aşmanın yaygın yolu budur |
| ★ Google'da ücretsiz rezervasyon bağlantıları ve metaarama | Tesisin Google Otel ve tatil kiralığı sonuçları; restoran kayıtlarında "Google ile rezervasyon" | Kendi rezervasyon motorlarının Google'da OTA'ların yanında görünüp görünmediği |
| ★ Sipariş uygulaması fiyat farkı | Aynı menü ürünlerinin kendi sipariş sitelerindeki ve yemek siparişi uygulamalarındaki fiyatı | Uygulamalarda fiyatı yüksek tutarak kendi kanallarına sipariş çekip çekmedikleri |
| Lokasyon açılış geçmişi | Lokasyon sayfaları için `teardown.mjs sitemap-growth <alan-adı>` ve arşivlenmiş şube listeleri | Tarihli açılış ve kapanışlar; her açılış bir hamle olur |
| OTA ve sipariş uygulaması varlığı | Başlıca OTA'lardaki, metaarama sitelerindeki ve sipariş uygulamalarındaki kayıtları | Hangi aracılara dayandıkları ve hangilerini bıraktıkları |
| Yorum hacmi ve puanlar | Seyahat yorum platformları ve Google puanları; resmî API'lerle veya elle, Haritalar kazıyıcılarıyla değil | Lokasyon başına talep ve misafir memnuniyeti; yorum sıçramaları hamle olur |
| Sadakat programı değişiklikleri | Sadakat sayfasının arşiv kayıtları ve uygulama mağazası sürüm geçmişi | Yeni seviyeler, puan değişiklikleri ve uygulama çıkışları; tarihli değişiklikler hamle olur |
| Menü veya paket fiyatı değişiklikleri | Menü, oda veya tur sayfalarının arşiv kayıtları, elle okunur | Fiyat hamleleri ve süreli teklifler |
| Ücretli reklamlar | `teardown.mjs sc-ads`, reklam kütüphaneleri ve metaaramadaki reklam varlığı | Sezonluk harcama, destinasyon hedefleme ve kampanya teklifleri |
| İçerik üreticisi ve kullanıcı içeriği | Marka ve lokasyonlar için TikTok, Instagram ve YouTube çekimleri (ScrapeCreators, orijinal pakete göre) | İçerik üreticisi kaynaklı talep; restoran ve deneyimlerde çoğu zaman ana kanal |
| E-posta ve SMS toplama | Sitedeki açılır pencereler ve kayıt formları | Doğrudan listeyi büyütmek için kullandıkları teklif |
| ★ Etkinlik ve sezon takvimi | Ana sayfa bannerlarının ve etkinlik sayfalarının arşiv kayıtları | Ölü sezonu ve sakin akşamları nasıl doldurdukları |
| İş birlikleri | Havayolu, kredi kartı ve yerel turizm kuruluşlarıyla iş birlikleri, tarihleriyle | Yolcu getiren ortak pazarlama kanalları |

## İçeriden bakmak

- **Sadakat programına ve e-posta listesine katıl:** onayla, kullanıcının gerçek kimliğiyle; 30-60 gün boyunca her iletiyi gün ve teklifle kaydet.
- **Rezervasyon veya sipariş akışını** son onay adımına kadar yürü ve orada dur. Ücretlerin, ek hizmetlerin, ek satışların (oda yükseltme, ek tur, tatlı) ve iptal koşullarının ekran görüntüsünü al. İlk ekrandaki toplamla ödeme adımındaki toplamı karşılaştır; toplam fiyat gösterimi kurallarının devreye girdiği yer burasıdır.
- **Sadakat veya sipariş uygulamasını kur;** ilk sipariş teklifini ve bildirim sıklığını not et.
- **Sınırlar:** kullanıcının kullanmayacağı bir rezervasyonu, masa ayırtmayı veya siparişi asla tamamlama. Gelmeyen bir misafir küçük bir otele bir odaya, bir restorana bir masaya mal olur. Yalnız kullanıcı gerçekten kalmayı veya yemeyi planlıyorsa rezervasyon yap; plan değişirse ücretsiz iptal süresi içinde iptal et. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Fiyat gösterimi ve ücretler:** Reklamda ve satışta verilen fiyat tüm vergiler dâhil toplam fiyat olmalıdır; zorunlu ek ücretleri sonradan ekleyen bir fiyat yapısını kopyalama: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (fiyat bilgisi içeren reklamlar), `references/indirim-ve-fiyat.md`.
- **Fiyat eşitliği şartları:** OTA sözleşmeleri tesisin doğrudan satış fiyatını sınırlayabilir. Fiyat ve satış şartlarının belirlenmesi Türkiye'de rekabet hukukunda yasak anlaşma örnekleri arasında sayılır (`pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 17), ama OTA fiyat eşitliği şartlarına özgü değerlendirme ve muafiyetler mevzuat skill'inde yok; fiyatlama taktiğini kopyalamadan önce kullanıcının kendi OTA sözleşmelerini oku ve bir hukukçuya danış.
- **Yorumlar:** Sahte yorum, yorum satın alma ve olumsuz yorumu gizleme yok; yorum karşılığı teşvik platform kurallarına da aykırı olabilir (orijinal pakete göre Google ve Tripadvisor yorum için her türlü teşviki yasaklar; güncel politikayı kontrol et). Teşviki değil, yorum isteme zamanlamasını kopyala: `references/reklam-ve-etkileyici.md` (tüketici yorumları).
- **Alkollü içki:** Alkollü içkilerin reklamı ve tüketiciye yönelik tanıtımı Türkiye'de kanunla yasaktır; menü ve kampanya metninde alkollü içki promosyonu kopyalama (`pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 8; rakip analizi için [duzenlenmis-urunler.md](duzenlenmis-urunler.md)).
- **Günlük kiralık konutlar:** Konutların turizm amaçlı kiralanması Türkiye'de izin belgesine bağlıdır; izinsiz konutların kiralanmasına aracılık edenlere ve uyarıya rağmen bu ilanları kaldırmayan platformlara da yaptırım öngörülmüştür (`pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 13). İzinsiz kiralama yapan bir rakibin büyümesini model alma.
- **E-posta ve SMS:** Tanıtım iletileri önceden onay ve İYS kaydı ister: `references/iys-ticari-ileti.md`.
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

| Taktik | Hangi skill'le |
|---|---|
| Rezervasyon sayfasında öne çıkarılan üye fiyatı veya doğrudan rezervasyon ayrıcalığı | `pazarlama:teklif-tasarimi`, `pazarlama:donusum-optimizasyonu` |
| Tekrar ziyaret üzerine kurulu sadakat programı | `pazarlama:tavsiye-programi`, `pazarlama:eposta-akislari` |
| Yerel içerik, menü ve yapısal veri içeren lokasyon sayfaları | `pazarlama:programatik-seo`, `pazarlama:yapisal-veri` |
| Yerel yemek veya seyahat içerik üreticileriyle program | `pazarlama:etkileyici-pazarlama` |
| Ölü dönemleri dolduran sezon ve etkinlik kampanyaları | `pazarlama:etkinlikler`, `pazarlama:eposta-akislari` |
| Sitede e-posta ve SMS toplama teklifi | `pazarlama:acilir-pencereler`, `pazarlama:sms-ve-whatsapp` |
| Her konaklamadan veya yemekten sonra yorum isteme akışı | `pazarlama:tavsiye-programi` |

## Sorulacak ölçütler

- **Doğrudan rezervasyon payı:** kendi kanallarından gelen rezervasyon veya siparişin aracılara oranı.
- **Rezervasyon başına komisyon maliyeti:** OTA'lara ve sipariş uygulamalarına ödenen bedeller.
- **Doluluk ve RevPAR:** otellerde dolu oda oranı ve satılabilir oda başına gelir.
- **Kuver ve ortalama hesap:** restoranlarda ağırlanan misafir sayısı ve misafir başına harcama.
- **Tekrar ziyaret oranı:** belirli bir dönemde geri gelen misafir veya müşteri payı.
- **Lokasyon başına yorum puanı ve hacmi.**
- **Sadakat üyeleri ve aktif oran:** yakın zamanda rezervasyon veya sipariş veren üyeler.

## Türkiye notu

- **Nereye bakılır:** Tesisin yerli ve yabancı OTA'lardaki kayıtları ve puanları (yerli tur ve otel satış siteleri ile uluslararası OTA'lar ayrı ayrı izlenir), yemek siparişi uygulamalarındaki restoran sayfaları (ör. Yemeksepeti, Getir, Trendyol Yemek), Google İşletme Profili yorumları ve Şikayetvar marka sayfası (`pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md`).
- **Resmî kayıtlar:** Turizm işletmesi belgeleri ve turizm amaçlı kiralama izinleri için Kültür ve Turizm Bakanlığı'nın sitesine bak; hangi sorgu sayfalarının herkese açık olduğu bu çalışmada tek tek doğrulanmadı.
- **Sezon ve dönemler:** Yaz sezonu, bayram tatilleri (her yıl kayar), yılbaşı, sömestr ve erken rezervasyon kampanyaları talep eğrisini belirler; bir sıçramayı bu dönemlerden ayırmadan hamleye bağlama (bkz. [../zaman-cizelgesi-analizi.md](../zaman-cizelgesi-analizi.md)). Yabancı turist ağırlıklı tesislerde kaynak pazarlardaki dönemlere ve kur hareketlerine de bak.
- **Ödeme ve teklif:** Erken rezervasyon indirimi, taksit, kapıda veya otelde ödeme ve havale/EFT seçenekleri teklifin parçasıdır; ödeme adımında kaydet.
- **Tipik kanallar:** Instagram ve TikTok'ta tesis ve yemek içerikleri, içerik üreticisi konaklamaları (reklam etiketiyle), WhatsApp üzerinden rezervasyon, sipariş uygulamaları içi reklamlar, metaarama reklamları.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD ve AB kuralları (gizli ücret kuralı ve eyaletlerin toplam fiyat yasaları, AB'de fiyat eşitliği şartı yasağı, sahte yorum kuralı, kısa dönem kiralama kayıtları) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/hospitality-travel.md) (İngilizce) ve o ülkedeki bir hukukçu.
