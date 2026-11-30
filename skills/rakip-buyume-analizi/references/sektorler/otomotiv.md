# Otomotiv: Çözümleme Rehberi

Bu rehberi bayiler ve bayi grupları, otomobil üreticileri ve distribütörler, elektrikli araç markaları, servis ve onarım işletmeleri ile yedek parça satıcıları için yükle. Otomotiv pazarlaması ikiye bölünür: talebi marka yaratır, bayi yerelde yakalar. Kanıtın büyük kısmı stok ilanlarında ve üçüncü taraf ilan pazaryerlerinde durur.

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

- Şasi numarası, stok numarası, "sıfır", "ikinci el" ve "garantili ikinci el" filtreli stok sayfaları
- Alt bilgide adı geçen bayi web sitesi altyapıları; `teardown.mjs stack` orijinal paketteki ABD altyapılarından Dealer.com ve Dealer Inspire'ı işaretler, Türkiye'deki altyapılar listede olmayabilir
- Sayfa kaynağında bayilere özgü sohbet ve müşteri adayı araçları ile takas değerleme araçları
- "Servis randevusu", "Aracını değerle", "Kredi ön onayı" ve "Yapılandır ve fiyatla" sayfaları
- Her sayfada, çoğu zaman bölüme göre (satış, servis, yedek parça) ayrı çağrı takibi numaraları; `teardown.mjs phones <url>` ile kontrol et
- `teardown.mjs detect <alan-adı>` bayi altyapılarını ve stok kalıplarını işaretler (İngilizce kalıplar; Türkçe sitede elle doğrula)

## Burada büyümeyi ne sürükler

- **Stok, ürün sayfasıdır.** İlandaki araç sayısı, ne kadar hızlı satıldıkları ve her ilanın ne kadar iyi sıralanıp dağıtıldığı müşteri adayını belirler.
- **Alışverişin büyük kısmını üçüncü taraf ilan pazaryerleri taşır.** Alıcıların çoğu aramaya oralarda başlar; bayiler oradaki öne çıkarma ve rozetler için öder.
- **Ortak reklam bütçesi bayi reklamını şekillendirir.** Üretici veya distribütör, marka kurallarına uyan bayi reklamının bir kısmını karşılayabilir; bu yüzden bayi reklam kalıpları çoğu zaman marka programlarını izler.
- **Servis kâr ve sadakat getirir.** Servis müşteriyi geri getirir; servis pazarlaması (hatırlatmalar, kampanyalar, geri çağırmalar) kendi başına bir büyüme motorudur.
- **Elektrikli araç markaları doğrudan satabilir.** Bayi yoksa ön sipariş, tavsiye programları, test sürüşü etkinlikleri ve sahip toplulukları öne çıkar.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Zaman içinde stok sayısı | Stok sayfalarının Wayback kayıtları; ilan pazaryerlerindeki ilan sayıları | Aylara göre stok büyüklüğü ve dağılımı (sıfır ve ikinci el). Büyük değişimler `hamleler.csv`'de hamle olur |
| ★ Pazaryerinde öne çıkarma ve rozetler | Hedefin ilan pazaryerlerindeki ilanları ve mağaza sayfası | Hangi pazaryerine para ödedikleri, mağaza puanları ve yorum sayıları |
| Fiyat dili | Stok sayfaları ve ilanlar | Pazarlıksız fiyat, piyasa fiyatı veya ek ücretler; dönüşümü şekillendirir |
| Servis kampanyaları | Servis kampanyaları sayfasında `teardown.mjs history <url>` (TL fiyatı okumaz, arşivi elle aç) | Aylara göre servis teklifleri ve ne sıklıkla değiştikleri |
| Bayi yorumları | Google Haritalar yorumları (resmî Places API veya elle okuma), Şikayetvar marka sayfası | Bölüme göre yorum hacmi ve temaları |
| Bölüme göre çağrı takibi | `teardown.mjs phones <url>` | Hangi kanalları ve bölümleri ayrı izledikleri |
| Grup ayak izi | Bayi grubunun lokasyon sayfası zaman içinde | Yeni bayilikler veya devralmalar, tarihli |
| ★ Tavsiye ve ön sipariş programları (elektrikli araç) | Tavsiye sayfaları, sahip forumları, ön sipariş sayfalarının Wayback kayıtları | Doğrudan satışı süren ödüller ve ön sipariş kaporaları |
| Test sürüşü ve etkinlik programları | Etkinlik sayfaları, yerel etkinlik duyuruları | Doğrudan tüketiciye talep yaratma |
| Geri çağırma ve servis kampanyaları | Markanın geri çağırma duyuruları; ABD'de NHTSA geri çağırma veritabanı (yalnız ABD) | Servis fırsatları ve marka riski, tarihli |
| Yerel arama sayfaları | Model, şehir ve servis sayfa aileleri için `teardown.mjs site` | Model ve konum başına programatik sayfalar |
| ★ Araç ilanı reklamları | "[model] satılık [şehir]" aramasındaki Google araç reklamları ve Meta reklam kütüphanesindeki otomotiv stok reklamları (orijinal pakete göre; ülkede bu biçimlerin açık olup olmadığını reklam platformunun güncel belgesinde kontrol et) | Canlı stoklarının ücretli ilanları besleyip beslemediği ve hangi platformlarda |
| Kampanya ve kiralama teklifleri | Kampanyalar sayfasında `teardown.mjs history <url>` (TL için elle); marka kampanya sayfaları | Aylara göre hangi teklifin markadan, hangisinin bayiden geldiği |
| İşe alım | Kariyer sayfaları ve iş ilanı siteleri | Çağrı ve müşteri adayı ekibi, dijital roller, yeni bayiler |

## İçeriden bakmak

- **Sahte müşteri adayı yok.** Bayiler müşteri adayı için para öder ve satış ekibi hızlı döner. Formu yalnız kullanıcı gerçekten araç arıyorsa gönder.
- Kullanıcı gerçekten araç arıyorsa yanıt süresini, kullanılan kanalları (arama, SMS, WhatsApp, e-posta) ve takip sıklığını kaydet.
- Takas, kredi ön onayı ve çevrim içi satın alma akışlarının ekran görüntüsünü al. Kredi başvurusu kullanıcının kredi kaydını etkileyebilir; açık onay al, sonuçlarını açıkla ve mümkünse yalnız ön değerlendirme adımında dur.
- Servis için gerçek randevuyu yalnız kullanıcının gerçekten ihtiyacı varsa al. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Fiyat ve kampanya reklamı:** Reklamda gösterilen fiyat, indirim ve "kampanya" dili Türkiye'deki fiyat gösterimi ve indirim kurallarına tabidir: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`, `references/reklam-ve-etkileyici.md`.
- **Taşıt kredisi ve taksit reklamı:** Faiz oranı, taksit tutarı veya "sıfır faiz" içeren reklamlar finansal ürün reklamıdır; Türkiye'de ayrı ve sıkı kurallara tabidir: kredi ve bağlı kredi reklamlarındaki zorunlu bilgiler için `pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 3; kopyalamadan önce bir hukukçuya danış. Finans tarafı için [finans.md](finans.md). Açık sorular: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Düzenlenmiş sektörlerde reklam".
- **Marka ve ortak reklam kuralları:** Üretici veya distribütörün bayi reklamı için koyduğu kurallar, bayinin ne söyleyip gösterebileceğini sınırlar.
- **İkinci el araç ticareti:** Türkiye'de ikinci el araç ticareti ayrı kurallara (yetki belgesi gibi) tabi olabilir; güncel durumu Ticaret Bakanlığı'ndan ve bir hukukçudan teyit et. Açık sorular: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Diğer sektör soruları (düşük öncelik)".
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

| Taktik | Hangi skill'le |
|---|---|
| Yerel alışveriş aramalarında sıralanan model, donanım ve şehir sayfa aileleri | `pazarlama:programatik-seo` |
| Arama, SMS, WhatsApp ve e-postada hızlı müşteri adayı yanıt süreci | `pazarlama:gelir-operasyonlari` (henüz yayımlanmadıysa orijinal paketteki `revops`), `pazarlama:sms-ve-whatsapp` |
| Sahipleri geri getiren servis hatırlatmaları ve kampanyaları | `pazarlama:eposta-akislari`, `pazarlama:sms-ve-whatsapp` |
| Satış ve servis sonrası yorum isteği | `pazarlama:tavsiye-programi` |
| Araç sahibi tavsiye programı | `pazarlama:tavsiye-programi` |
| Test sürüşü ve sahip etkinlikleri | `pazarlama:etkinlikler` (henüz yayımlanmadıysa orijinal paketteki `events`) |
| Canlı stoğa bağlı stok ve servis reklamları | `pazarlama:reklam-yonetimi` |

## Sorulacak ölçütler

- **Stoktaki araç başına müşteri adayı** ve adaydan satışa oran
- **Yanıt hızı:** ilk yanıta kadar geçen dakika
- **Stokta kalma süresi:** aracın satılana kadar beklediği gün
- **Kaynağa göre satış başına maliyet** (ilan pazaryerleri, ücretli arama, sosyal medya)
- **Servise dönüş:** servise geri gelen alıcıların payı
- **Müşteri ödemeli servis işleri:** aylık servis geliri

## Türkiye notu

- **İlan pazaryerleri:** Türkiye'de araç alışverişi büyük ölçüde ilan sitelerinde başlar (ör. sahibinden.com, arabam.com). Hedef bayinin bu sitelerdeki mağaza sayfası, ilan sayısı ve mağaza yaşı Wayback'te izlenebilir; ilan sitelerinin kullanım koşulları otomatik veri toplamayı yasaklıyorsa elle oku.
- **Pazar verisi:** Otomotiv Distribütörleri ve Mobilite Derneği (ODMD) aylık basın bültenlerinde otomobil ve hafif ticari araç pazarını marka bazında yayımlıyor ([ODMD](https://www.odmd.org.tr)). Bir markanın Türkiye satış eğrisini trafik eğrisinden ayrı bir karşılaştırma eğrisi olarak kullan; bayi düzeyinde veri vermez.
- **Karıştırıcı etkenler:** Vergi ve kredi düzenlemeleri, kur hareketleri ve yıl sonu kampanyaları bütün pazarı birlikte oynatır. Bir sıçramayı hedefin hamlesine bağlamadan önce aynı aydaki pazar verisiyle karşılaştır (bkz. [../zaman-cizelgesi-analizi.md](../zaman-cizelgesi-analizi.md)).
- **Tipik kanallar:** İlan siteleri, Google araması ve Haritalar, Instagram ve YouTube'daki araç inceleme içerikleri, WhatsApp üzerinden teklif.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD kuralları (otomotiv reklamı, kredi ve kiralama reklamı açıklamaları, eyalet bayi kuralları) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/automotive.md) (İngilizce) ve o ülkedeki bir hukukçu.
