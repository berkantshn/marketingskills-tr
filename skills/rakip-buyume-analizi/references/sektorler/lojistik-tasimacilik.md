# Lojistik ve Taşımacılık: Çözümleme Rehberi

Bu rehberi yük komisyoncuları ve taşıma organizatörleri, 3PL ve e-ticaret depolama-gönderim (fulfillment) sağlayıcıları, kamyon ve tır filoları, kargo ve son kilometre teslimat şirketleri, uluslararası taşıma (forwarder) şirketleri ve lojistik teknolojisi girişimleri için yükle. Lojistik şirketleri aynı anda iki huni yönetir: kapasite satın alan göndericiler için bir huni ve o kapasiteyi sağlayan taşıyıcılar veya sürücüler için bir huni. Orijinal pakete göre ABD'de federal kayıt verileri büyümenin önemli kısmını herkese açık kılar; Türkiye'de bu verilerin karşılığı daha dağınıktır (Türkiye notuna bak).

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

- "Teklif al", "Gönderi oluştur" ve "Kargo takip" çağrılarının yanında "Taşıyıcı ol", "Bizimle taşı" veya "Sürücü ol" sayfaları.
- Alt bilgide veya taşıyıcı sayfasında yetki belgesi bilgileri (orijinal paket ABD'deki USDOT ve MC numaralarını sayar).
- Maaş, eve dönüş düzeni ve işe başlama primi içeren sürücü alım sayfaları ve "Hemen başvur" formları.
- Taşıyıcı kayıt portalları (kayıt evrakı, sigorta yükleme, erken ödeme koşulları) ve yük borsası bağlantıları.
- Depo lokasyon haritaları, e-ticaret altyapıları ve pazaryerleri için entegrasyon sayfaları, fulfillment için sipariş başı fiyatlama.
- `teardown.mjs detect <alan-adı>` ABD kayıt numaralarını ve İngilizce gönderici, taşıyıcı ve sürücü çağrılarını işaretler; Türkçe sitede sektörü elle belirle.

## Burada büyümeyi ne sürükler

- **Navlun döngüsü herkesi oynatır.** Spot ve sözleşmeli navlun fiyatları ile kapasite çok yıllı döngülerle dalgalanır. Sıkışık bir piyasada hızla büyüyen bir komisyoncu gevşek bir piyasada küçülüyor olabilir. Bir hamleye pay vermeden önce hedefi döngüyle karşılaştır.
- **Kapasite huninin yarısıdır.** Komisyoncular taşıyıcı ilişkileriyle, filolar sürücüyle kazanır. Sürücü alım harcaması ve taşıyıcı kayıt hızı çoğu zaman ne kadar yük alabileceklerini belirler.
- **Gönderici büyümesi ihaleler ve tedarikçi listeleriyle yürür.** Yıllık ihale dönemleri ve bir göndericinin onaylı taşıyıcı listesine girmek, orta ve büyük ölçekli yüklerde gelen adaylardan daha önemlidir.
- **Fulfillment şirketleri e-ticaret altyapıları üzerinden büyür.** Entegrasyonlar, uygulama mağazası listeleri ve ajans iş birlikleri markaları getirir; depo sayısı kaç markaya hizmet verilebileceğini sınırlar.
- **Komisyoncularda motor satış kadrosudur.** Pek çok komisyoncu, gelir paylaşımlı acente programlarıyla, satış temsilcisi işe alıp yetiştirerek büyür.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Yetki belgesi tarihleri | Türkiye'de Ulaştırma ve Altyapı Bakanlığı'nın yetki belgesi düzeni (sorgu imkânını resmî sitede kontrol et); ABD'de FMCSA SAFER ve yetki geçmişi verileri (yalnız ABD) | Yetkinin ne zaman alındığı veya değiştiği; yeni tüzel kişiler için yeni yetkiler genişlemeyi tarihler, her biri `hamleler.csv`'de bir hamle olur |
| ★ Zaman içinde filo büyüklüğü | Şirketin "filomuz" sayfasının Wayback kayıtları, faaliyet raporları, halka açıksa KAP; ABD'de SAFER anlık görüntüleri (yalnız ABD) | Filolarda tahmin değil gerçek büyüme |
| Güvenlik ve kaza kaydı | Basın haberleri, şikâyet platformları; ABD'de FMCSA SMS ve CSA verileri (yalnız ABD) | Büyümenin, göndericilerin çalışmak istemeyeceği güvenlik sorunlarıyla gelip gelmediği |
| ★ Sürücü alım yoğunluğu | Sürücü sayfaları, iş ilanı siteleri ve sürücü ilanı grupları; maaş sayfasının arşiv kayıtları (`history` TL'yi okumaz; elle oku) | İşe başlama primleri, ücret değişiklikleri ve kaç güzergâh için alım yaptıkları. Prim sıçramaları kapasite atağına işaret eder |
| Yük borsası varlığı | Yük borsası uygulamalarındaki ve platformlarındaki herkese açık profil ve puanlar | Taşıyıcıların ödeme hızı ve dürüstlük hakkında ne düşündüğü; bu da kapasiteyi etkiler |
| Taşıyıcı kayıt koşulları | Taşıyıcı sayfası ve kayıt evrakı | Erken ödeme kesintileri, ödeme vadeleri ve taşıyıcılara sunulan araçlar |
| Uluslararası taşıma yetkileri | Deniz ve hava taşımacılığında ilgili kurum ve dernek üyelik listeleri; ABD'de Federal Denizcilik Komisyonu listesi (yalnız ABD) | Forwarder statüsü ve tarihleri |
| Sürdürülebilirlik belgeleri | Şirketin sürdürülebilirlik raporu ve belgeleri; ABD'de EPA SmartWay listesi (yalnız ABD) | Göndericilerin ihalelerde istediği çevre kanıtları |
| Depo ayak izi | Lokasyon sayfasının Wayback kayıtları; yeni tesislerle ilgili yerel haberler | Aya göre eklenen fulfillment kapasitesi |
| E-ticaret entegrasyonları | E-ticaret altyapılarının uygulama mağazaları ve pazaryeri entegratör listeleri | Her entegrasyonun ne zaman çıktığı ve yorumları |
| ★ Gönderici vaka çalışmaları ve logolar | Müşteriler sayfasının Wayback kayıtları | Zaman içinde kazandıkları sektörler ve gönderici büyüklükleri |
| Acente programları | "Acentemiz olun", "bayi ol" sayfaları ve acente ilanları | Satış kapasitesi eklemek için kullanılan gelir paylaşım modelleri |
| Yatırım ve satın almalar | Ticaret Sicili Gazetesi ilanları, KAP, basın; ABD'de `teardown.mjs filings <şirket>` (yalnız ABD şirketleri) | Toplanan sermaye ve satın alınan şirketler, tarihli |

## İçeriden bakmak

- **Sahte yük veya teklif yok.** Bir teklif talebi veya ilan edilen yük, bir komisyoncunun veya taşıyıcının gerçek zamanını alır. Yalnız kullanıcı gerçekten yük gönderiyorsa, onayla teklif iste.
- Kullanıcı gerçek bir göndericiyse teklif hızını, fiyatın nasıl sunulduğunu (her şey dâhil mi, kalem kalem mi), takip güncellemelerini ve satışın takibini kaydet.
- Herkese açık taşıyıcı kayıt sayfasını ve evrakını oku. Sahte bir taşıyıcı olarak kayda başlama, başkasının yetki belgesi veya plaka bilgisini asla girme.
- Fulfillment şirketlerinde herkese açık fiyat hesaplayıcısını ve entegrasyon belgelerini kullan. Satış görüşmesini yalnız kullanıcının gerçek kimliğiyle ayarla. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Yetki belgesi:** Türkiye'de eşya taşımacılığı ve taşıma organizatörlüğü faaliyetleri yetki belgesi düzenine bağlı olabilir; bir komisyoncu veya acente modelini, gerekli belge olmadan kopyalama. Hangi faaliyetin hangi belgeyi gerektirdiği mevzuat skill'inde işlenmiyor; Ulaştırma ve Altyapı Bakanlığı'nın güncel düzenlemesini ve hukukçuyu kontrol et. Açık sorular: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Diğer sektör soruları (düşük öncelik)".
- **Yükü izinsiz devretme ve kimlik kullanımı:** Yükü izinsiz başka taşıyıcıya devretmek ve başka bir şirketin kimliğini kullanmak dolandırıcılık riski taşır; bunlara dayanan bir "kapasite kısayolunu" kopyalama.
- **Sürücü alım ilanları:** Ücret iddiaları doğru olmalıdır; adaylara tanıtım SMS'i göndermek onay ister (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`), aday verileri kişisel veridir (`references/kvkk.md`).
- **Gönderici iddiaları:** İhalelerde ve reklamlarda zamanında teslim ve hasar oranı iddiaları kanıt ister: `references/reklam-ve-etkileyici.md`.
- **Güvenlik:** Pazarlama, sürüş ve dinlenme sürelerini çiğnemeyi gerektiren hizmet düzeyleri vaat edemez.
- **Tüketiciye kargo:** Son kilometre ve kargo şirketlerinde tüketiciye yönelik teslim ve iade vaatleri satıcının yükümlülükleriyle bağlantılıdır: `references/tuketici-ve-abonelik.md`.
- Acente gelir paylaşımı veya komisyoncu modelini kopyalamadan önce bir hukukçuya danış. Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

| Taktik | Hangi skill'le |
|---|---|
| Açık ücret, hızlı başvuru ve SMS/WhatsApp takibiyle sürücü alım hunisi | `pazarlama:kayit-akisi`, `pazarlama:sms-ve-whatsapp` |
| Göndericilerin aramaları için güzergâh ve il sayfaları ("[il] [il] nakliye") | `pazarlama:programatik-seo` |
| Göndericiler için anında teklif araçları | `pazarlama:ucretsiz-araclar`, `pazarlama:donusum-optimizasyonu` |
| Hedef göndericiler için ihale ve tedarikçi listesi takip listeleri | `pazarlama:musteri-adayi-bulma` (henüz yayımlanmadıysa orijinal paketteki `prospecting`), `pazarlama:satis-destegi` (henüz yayımlanmadıysa orijinal paketteki `sales-enablement`) |
| Fulfillment için e-ticaret altyapısı entegrasyonları ve uygulama listeleri | `pazarlama:ortak-pazarlama` (henüz yayımlanmadıysa orijinal paketteki `co-marketing`), `pazarlama:dizin-kayitlari` (henüz yayımlanmadıysa orijinal paketteki `directory-submissions`) |
| Taşıyıcı tavsiye ve sadakat programları | `pazarlama:tavsiye-programi` |
| Sektöre göre gönderici vaka çalışmaları | `pazarlama:satis-destegi` (henüz yayımlanmadıysa orijinal paketteki `sales-enablement`) |

## Sorulacak ölçütler

- **Günlük yük** veya aylık gönderi sayısı ve yük başına gelir
- **Yük başına brüt marj:** komisyoncularda gönderici fiyatı eksi taşıyıcı fiyatı
- **Taşıyıcı tabanı:** aktif taşıyıcılar ve aylık yeni taşıyıcı kaydı
- **Sürücü devir oranı** ve işe alınan sürücü başına maliyet
- **Yük kabul oranı:** kabul edilen sözleşmeli yüklerin payı
- **Zamanında alım ve teslim**
- **Fulfillment:** aylık sipariş, sipariş başı maliyet ve müşteri kaybı

## Türkiye notu

- **Nereye bakılır:** Şirketin faaliyet raporları ve sürdürülebilirlik raporları, halka açıksa KAP, Ticaret Sicili Gazetesi ilanları (sermaye artırımı, birleşme), iş ilanı siteleri ve sürücü ilanları, Şikayetvar marka sayfası (özellikle kargo ve son kilometre için), sektör derneklerinin üye listeleri (`pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md`).
- **Kargo ve pazaryeri bağı:** Kargo ve fulfillment şirketlerinin büyümesi pazaryerleri ve e-ticaret altyapılarıyla kurdukları anlaşmalara bağlı olabilir; bazı pazaryerlerinin kendi teslimat ağları da vardır (ör. Yurtiçi, Aras, MNG, Sürat, Trendyol Express, HepsiJet). Bir kargo veya fulfillment şirketinin büyümesini çözümlerken hangi pazaryerleriyle ve e-ticaret altyapılarıyla entegre olduğuna ve bu entegrasyonların tarihlerine bak.
- **Resmî kaynaklar:** Yetki belgeleri ve taşıma kayıtları için Ulaştırma ve Altyapı Bakanlığı'nın sitesine bak; hangi bilgilerin herkese açık sorgulanabildiği bu çalışmada doğrulanmadı.
- **Dönemler:** Efsane Cuma / Black Friday, 11.11 ve yılbaşı kargo hacmini, ihracat dönemleri ve kur hareketleri uluslararası taşımayı oynatır; bir sıçramayı bu dönemlerden ayırmadan hamleye bağlama (bkz. [../zaman-cizelgesi-analizi.md](../zaman-cizelgesi-analizi.md)).
- **Tipik kanallar:** LinkedIn ve doğrudan satış (kurumsal göndericiler), sektör fuarları, pazaryeri ve altyapı entegrasyon listeleri, arama ("[il] nakliye", "parça eşya taşıma"), sürücü alımında iş ilanı siteleri ve WhatsApp grupları.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD kuralları (komisyoncu yetkisi ve teminatı, yükün izinsiz devri, sürücü alım ilanları ve geçmiş taraması, SMS onayı) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/logistics-transportation.md) (İngilizce) ve o ülkedeki bir hukukçu.
