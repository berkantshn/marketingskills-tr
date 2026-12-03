# Konut Güneş Enerjisi ve Ev Enerjisi: Çözümleme Rehberi

Bu rehberi hedef konutlara güneş paneli (çatı GES), batarya ve depolama, ısı pompası veya diğer ev enerjisi iyileştirmelerini satıyorsa yükle: kurulum firması, satış şirketi, bayi ağı veya finansman platformu olarak. Burada büyümeyi düzenleme, finansman ve satış ekipleri sürükler. Teşvik ve mevzuat değişiklikleri talebi bir gecede oynatır, birçok şirket sahada satış ekipleriyle veya satın alınmış adaylarla satar, kurulumu yapan ile satışı yapan çoğu zaman farklı şirketlerdir.

Hedef kredi veya taksit finansmanıyla satıyorsa [finans.md](finans.md), yerel kurulum ve servis işi ağırlıklıysa [yerel-hizmetler.md](yerel-hizmetler.md) rehberini de yükle.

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

- "Ücretsiz keşif", "ne kadar tasarruf edeceğini gör" ve adres ile elektrik faturası isteyen tasarruf hesaplayıcıları.
- Finansman dili: "peşinatsız", "taksitle", "faturan kadar öde", "kendini X yılda amorti eder" ve alt bilgide adı geçen kredi veren iş ortakları.
- Marka marka panel, batarya ve inverter sayfaları ve üreticilerin kurulum programlarının sertifika rozetleri.
- Satış şirketleri için bayi veya "iş ortağımız olun" sayfaları ve saha satış danışmanı alım sayfaları.
- İle veya elektrik dağıtım bölgesine göre hizmet bölgesi sayfaları. `teardown.mjs detect <alan-adı>` ve `teardown.mjs site <alan-adı>` bunların çoğunu gösterir (`detect` İngilizce metne bakar).

## Burada büyümeyi ne sürükler

- **Düzenleme pazarı belirler.** Orijinal pakete göre ABD'de net ölçüm kuralları, eyalet teşvikleri ve federal vergi kredileri geri dönüş süresini bir gecede değiştirir. Türkiye'de de çatı GES'in ekonomisini lisanssız üretim ve mahsuplaşma kuralları, elektrik tarifeleri, kur ve kredi koşulları belirler. Bir büyüme eğrisi önce bu tarihlere göre okunmalıdır.
- **Finansman üründür.** Birçok ev sahibi bir aylık ödeme satın alır. Krediyi veya taksiti kimin, hangi koşullarla sağladığı kimin satabileceğine karar verir.
- **Satış modelleri farklıdır.** Sahada kapı kapı satış ekipleri, aday toplayıcılardan satın alınmış adaylar, AVM ve mağaza standları, müteahhit ve site yönetimi iş birlikleri ve çevrim içi teklifler her biri farklı bir eğri ve satış başı maliyet üretir.
- **Satıcı ve kurulumcu.** Birçok marka satar ve kurulumu dışarıya verir ya da bir bayi ağı için kurulum yapar. Hedefin bu ayrımın hangi tarafında olduğunu bul.
- **Batarya ve elektrifikasyon ikinci perdedir.** Teşvikler değiştikçe şirketler mevcut müşterilere batarya, kesinti yedeği, ısı pompası ve elektrikli araç şarj cihazı satar.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Düzenleme zaman çizelgesi | Hedefin pazarlarında mahsuplaşma ve lisanssız üretim kurallarındaki, tarifelerdeki ve destek programlarındaki değişikliklerin tarihleri (Türkiye'de EPDK ve Enerji ve Tabii Kaynaklar Bakanlığı duyuruları; ABD'de net ölçüm ve vergi kredisi değişiklikleri) | Bir hamleye pay vermeden önce sıraya konacak talep şokları; her birini bağlam olarak `hamleler.csv`'ye ekle |
| ★ Bağlantı ve program verileri | Türkiye'de EPDK'nın ve elektrik dağıtım şirketlerinin lisanssız üretim ve bağlantı verileri (yayımlanıyorsa; hangi kırılımda yayımlandığı bu çalışmada doğrulanmadı); ABD'de eyalet veri setleri (yalnız ABD) | Aya ve bölgeye göre kurulumlar, bazen kurulumcuya göre: tahmin değil gerçek hacim |
| Hizmet bölgesi genişlemesi | `teardown.mjs sitemap-growth <alan-adı>` ve "hizmet verdiğimiz iller" sayfasının Wayback kayıtları | Yeni iller ve dağıtım bölgeleri, hamle olarak tarihli |
| Finansman ortakları | Alt bilgi ve SSS açıklamaları, finansman sayfalarının arşiv kayıtları (elle; `history` TL ve yüzde okumaz) | Onları kimin finanse ettiği ve koşulların ne zaman değiştiği |
| Saha satışı ve satış danışmanı alımı | Kariyer sayfaları, iş ilanı siteleri ve saha satış ekiplerine yönelik alım videoları | Büyümenin saha satışına dayanıp dayanmadığı ve mevsimsel işe alım dalgaları |
| Bayi ve iş ortağı programları | "Bayi ol" sayfaları, alt alan adlarındaki iş ortağı portalları (`teardown.mjs subdomains <alan-adı>`) | Bir satış şirketleri ağıyla büyüyüp büyümedikleri |
| Aday toplayıcı varlığı | Kategorideki teklif pazaryerleri ve karşılaştırma siteleri | Satın alınmış aday bağımlılığı |
| Ücretli sosyal medya ve arama | `teardown.mjs sc-ads <ad> --domain <alan-adı>` ve reklam kütüphaneleri | Teklifler ("peşinatsız", "faturanı sıfırla", kesinti yedeği) ve hangi illeri hedefledikleri |
| ★ Şikâyetler ve yaptırımlar | Şikayetvar marka sayfası, Reklam Kurulu'nun ve tüketici hakem heyetlerinin kamuya açık kararları (bulunabildiği ölçüde); ABD'de eyalet başsavcılığı işlemleri ve `teardown.mjs cfpb <şirket>` (yalnız ABD) | Büyümeyi durdurabilecek satış uygulaması sorunları |
| Yetki ve belgeler | Elektrik işleri için gerekli belge ve yetkiler, üretici yetkili kurulumcu listeleri; ABD'de eyalet yüklenici lisansları (yalnız ABD) | Hangi bölgelerde ve ne zamandan beri yetkili oldukları; yeni yetkiler hamledir |
| Halka açık şirket verileri | Halka açık kurulumcu ve tedarikçiler için KAP; ABD'de `teardown.mjs filings <şirket>` (yalnız ABD şirketleri) | Müşteri sayıları, abone büyümesi, edinme maliyeti ve finansman maliyetleri |
| Ürün karması | Ürün sayfalarının Wayback kayıtları ve `hero` başlık geçmişi (`teardown.mjs hero <url>`) | Batarya, ısı pompası veya şarj cihazının ne zaman ana teklif olduğu |

## İçeriden bakmak

- **Teklifi yalnız kullanıcının sahibi olduğu ve gerçekten düşündüğü bir ev için iste.** Bir teklif keşif ziyaretini, bir tasarımı ve bir satış aramasını tetikleyebilir; birçok teklif formu bilgilerini birden çok kurulumcuya iletir. Kullanıcı gerçek bir aday değilse herkese açık hesaplayıcıları adres isteyen adıma kadar kullan.
- Onayla ve gerçek bir ihtiyaç varsa: teklifi kullanıcının gerçek adıyla iste, sonra her aramayı, SMS'i ve e-postayı, ilk temasa kadar geçen süreyi, teklif biçimini, gösterilen finansman seçeneklerini ve ilk görüşmede imza için ne kadar baskı yaptıklarını kaydet.
- Araştırma sırasında kimsenin kredi sorgusu yapmasına veya bir şey imzalatmasına asla izin verme. Herhangi bir kredi başvurusundan önce dur.
- Saha satış temsilcilerinin söylediklerini yalnız herkese açık kaynaklardan (alım videoları, yayımladıkları eğitim içerikleri) kaydet. Araştırma için bir satış temsilcisini eve davet etme. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Kapı kapı ve iş yeri dışında satış:** Ev ziyaretinde kurulan sözleşmelerde tüketicinin özel hakları ve satıcının bilgilendirme yükümlülükleri vardır. İş yeri dışında kurulan sözleşmeler (stant, kapıdan satış, tanıtım gezisi) mevzuatta tanımlıdır ve bu yolla satış Bakanlık yetkilendirmesine bağlıdır (`pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 17); cayma ve bilgilendirme ayrıntıları hâlâ açık. Bir saha satış modelini kopyalamadan önce hukukçuya danış (genel tüketici kuralları için `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`). Açık sorular: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Diğer sektör soruları (düşük öncelik)".
- **Tasarruf iddiaları:** "Faturanı sıfırla", "bedava elektrik", "X yılda amorti" gibi iddiaların gerçek bir dayanağı olmalı ve güncel mevzuatla uyumlu olmalıdır; orijinal pakete göre ABD'de yanıltıcı güneş enerjisi tasarruf iddialarına karşı işlem yapılmıştır. `references/reklam-ve-etkileyici.md` (doğru, dürüst, kanıtlanabilir; "bedava" yanılgısı).
- **Finansman reklamı:** Taksit veya kredi içeren reklamlarda toplam fiyat ve taksit bilgisi gösterilir (`references/reklam-ve-etkileyici.md`, fiyat bilgisi içeren reklamlar); kredi ürününün kendisi için [finans.md](finans.md).
- **Arama ve SMS:** Tanıtım amaçlı arama ve SMS önceden onay ve İYS kaydı ister; satın alınmış adaylar onay sorunlarının sık kaynağıdır: `references/iys-ticari-ileti.md`. Teklif formundaki adres ve fatura bilgisi kişisel veridir (`references/kvkk.md`).
- **Teknik yetki:** Elektrik tesisatı ve şebeke bağlantısı işleri belge ve yetki ister; yetkisiz kurulum yapan bir rakibin hızını model alma. Ayrıntı için ilgili kurumlar ve hukukçu.
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

| Taktik | Hangi skill'le |
|---|---|
| Adres ve fatura bilgisini toplayan tasarruf hesaplayıcısı (hesap doğruluğu ve sorumluluk notuyla) | `pazarlama:ucretsiz-araclar`, `pazarlama:lead-miknatisi` |
| Gerçek teşvik ve mevzuat ayrıntısıyla il ve dağıtım bölgesi sayfaları | `pazarlama:programatik-seo`, `pazarlama:icerik-stratejisi` |
| Kesintilerden sonra mevcut müşterilere batarya ve yedek güç teklifi | `pazarlama:eposta-akislari`, `pazarlama:teklif-tasarimi` |
| Kurulumu yapılmış müşteriler için tavsiye programı | `pazarlama:tavsiye-programi` |
| Açık finansman karşılaştırmalarıyla hızlı teklif takibi | `pazarlama:gelir-operasyonlari`, `pazarlama:satis-destegi` |
| Satış şirketleri için bayi veya iş ortağı programı | `pazarlama:ortak-pazarlama` |
| Mevzuat değişikliği açılış sayfaları ve kampanyaları | `pazarlama:lansman`, `pazarlama:reklam-yonetimi` |

## Sorulacak ölçütler

- **Kurulum başına maliyet:** aday başına değil, tamamlanan kurulum başına pazarlama ve satış maliyeti.
- **Adaydan imzalı sözleşmeye dönüşüm:** kanala göre (saha satışı, satın alınmış aday, çevrim içi, tavsiye).
- **İptal oranı:** kurulumdan önce iptal edilen imzalı sözleşmeler.
- **Kuruluma ve devreye almaya kadar geçen süre:** imzadan çalışan sisteme kadar gün; şebeke bağlantısı ve izin süreçleri dâhil.
- **Ek satış oranı:** güneş müşterisi başına batarya ve diğer iyileştirmeler.
- **Finansman karması:** peşin, kredi, taksit ve kiralama payları.
- **Tavsiye payı:** müşteri tavsiyesinden gelen kurulumlar.

## Türkiye notu

- **Resmî kaynaklar:** Lisanssız elektrik üretimi, mahsuplaşma ve bağlantı kuralları için Enerji Piyasası Düzenleme Kurumu (EPDK) ve Enerji ve Tabii Kaynaklar Bakanlığı'nın sitelerine, bağlantı başvuru süreçleri için ilgili elektrik dağıtım şirketine bak. Kurallar değişebilir; hangi tarihte neyin değiştiğini resmî duyurulardan doğrula ve bir talep sıçramasını bu tarihlerden ayırmadan hamleye bağlama (bkz. [../zaman-cizelgesi-analizi.md](../zaman-cizelgesi-analizi.md)). Mevzuat ayrıntısı bu rehberin kapsamı dışındadır.
- **Nereye bakılır:** Ticaret Sicili Gazetesi, halka açıksa KAP, üretici markaların yetkili kurulumcu listeleri, sektör fuarlarının katılımcı listeleri, Şikayetvar, Google yorumları, Instagram ve YouTube'da kurulum videoları (`pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md`).
- **Segmentler:** Müstakil konut, site ve apartman çatıları, tarımsal sulama, KOBİ ve fabrika çatıları farklı satış modelleri ve finansman yapıları ister; hedefin hangi segmentte büyüdüğünü ayır. İşletmelere yönelik satışlarda [uretim-sanayi.md](uretim-sanayi.md) rehberine de bak.
- **Tipik kanallar:** Arama ve harita, Instagram ve YouTube, bayi ve kurulumcu ağı, banka ve tüketici finansmanı iş birlikleri, fuarlar, saha satışı, WhatsApp üzerinden keşif ve teklif.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD kuralları (kapı kapı satışta cayma kuralı ve izinler, eyalet güneş enerjisi açıklama belgeleri, tasarruf iddialarına karşı işlemler, kredi reklamı ve PACE finansmanı, arama ve SMS onayı) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/solar-home-energy.md) (İngilizce) ve o ülkedeki bir hukukçu.
