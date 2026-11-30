# Etkinlik ve Eğlence: Çözümleme Rehberi

Bu rehberi biletli etkinlikler, mekânlar, festivaller, iş olarak yürütülen konferanslar, spor kulüpleri, canlı eğlence ve eğlence merkezleri için yükle. Her etkinlik kesin bir son tarihi olan bir lansmandır: talep bir dizi duyuru ve satış aşamasıyla birikir, stok etkinlik günü sona erer. Büyüme hikâyesi, duyuruları ve fiyat aşamalarını nasıl sıraladıkları ve son koltukları nasıl doldurduklarıdır.

Web seminerlerini veya etkinlikleri bir pazarlama kanalı olarak kullanan bir şirket için bunun yerine `pazarlama:etkinlikler` (henüz yayımlanmadıysa orijinal paketteki `events`) skill'ini kullan.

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

- Bir bilet platformuna bağlanan "Bilet al", "Kombine al" veya "Kaydol" ana çağrısı (orijinal paket Ticketmaster, AXS, Eventbrite, Dice, See Tickets, Tixr ve konferans platformlarını sayar; Türkiye'de yerel bilet platformları).
- `tickets.`, `bilet.` veya `register.` alt alan adında biletleme; `teardown.mjs dns <alan-adı>` ve `teardown.mjs subdomains <alan-adı>` bunları gösterir.
- Sanatçı, konuşmacı veya program sayfaları; ana sayfada tarih ve mekân; sponsor logoları ve "Sponsor ol" veya "İş ortağımız ol" sayfası.
- Etkinlik sayfalarında `Event`, `MusicEvent`, `SportsEvent` veya `Festival` şeması.
- `teardown.mjs detect <alan-adı>` bilet platformlarını (Ticketmaster, Eventbrite, AXS, DICE, Tixr), bilet ve kadro çağrılarını ve etkinlik şeması türlerini işaretler. Türkiye'deki platformlar listede olmayabilir; sektörü kullanıcıyla doğrula.

## Burada büyümeyi ne sürükler

- **Duyuru sıralaması.** Tarihin açıklanması, ilk sanatçılar veya konuşmacılar, ana sanatçı, program ve son eklemeler ayrı ayrı talep sıçramalarıdır. Sıra ve aralıklar bilinçlidir.
- **Fiyat aşamaları aciliyet yaratır.** Erken bilet, kademeli genel giriş, grup ve VIP paketleri ve geç fiyat artışları alıcıyı öne çeker. Büyük platformlardaki dinamik fiyatlama fiyatı talebe göre değiştirir.
- **Ön satışlar listeyi kurar.** Hayran kulübü, kredi kartı, sponsor ve e-posta ön satışları genel satıştan önce kaydı ödüllendirir; yıllar boyunca asıl varlık listedir.
- **Tekrar katılım ve topluluk.** Düzenli festival ve konferanslarda eski katılımcılar, geri dönen alıcıya teklifler ve yıl boyu içerik, her yeni baskının satış maliyetini belirler.
- **Sponsorluk biletten önemli olabilir.** Konferansların ve birçok festivalin parasını sponsor geliri karşılar; sponsor dosyası ve sponsor listesi işin nasıl yürüdüğünü anlatır.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Duyuru zaman çizelgesi | Ana sayfa ve kadro veya konuşmacı sayfasında `teardown.mjs hero <url>` ve `teardown.mjs history <url>`; tarihe göre sosyal medya paylaşımları | Her açıklama tarihli; her duyuru `hamleler.csv`'de bir hamle olur |
| ★ Fiyat aşaması geçmişi | Bilet sayfasında `teardown.mjs history <url>` (TL fiyatı okumaz, arşivi elle aç) ve bilet platformu sayfalarının arşivleri | Her fiyat kademesinin ne zaman açılıp tükendiği ve fiyatların ne kadar arttığı |
| Ön satış yapısı | Ön satış kayıt sayfaları, sponsor ve kart ön satışları, e-posta duyuruları | Hangi ortakların erken erişim aldığı ve listeyi nasıl büyüttükleri |
| Tükendi ve az kaldı mesajları | Arşivlenmiş bilet sayfaları ve sosyal medya paylaşımları ("2. kademe tükendi") | Aşamaya göre satış hızı; tükendi iddialarını "beyan" diye etiketle |
| ★ İkinci el piyasa fiyatları | İkinci el bilet pazaryerlerindeki satış ilanları, zaman içinde (ülkede yasal ve erişilebilir olanlar) | Gerçek talep: yüz değerinin üstündeki ikinci el fiyat ya düşük fiyatlamayı ya güçlü talebi gösterir |
| Zaman içinde sponsor listesi | Baskılara göre arşivlenmiş sponsor sayfaları ve logolar | Sponsor büyümesi, kaybı ve hangi kategorilerin ödediği |
| Sponsorluk dosyası | Herkese açık "Sponsor ol" sayfası ve varsa herkese açık sponsor dosyası | Paketler, fiyatlar ve sponsorlara satılan kitle iddiaları |
| Sanatçı veya konuşmacı tanıtımı | Sanatçıların ve konuşmacıların kendi kanallarında etkinlik hakkındaki paylaşımlar (ScrapeCreators çekimleri) | Erişimin ne kadarının kadronun kendi tanıtımından geldiği |
| Ücretli reklamlar | `teardown.mjs sc-ads <ad> --domain <alan-adı>` ve reklam kütüphaneleri, tarihe göre | Satış açılış tarihleri ve son haftalar etrafında harcama zamanlaması |
| E-posta ve SMS toplama | Kayıt formları, bekleme listeleri ve "haber ver" sayfaları | Biletler satışa çıkmadan önce talebi nasıl topladıkları |
| Grup ve ortaklık programları | Grup indirimi sayfaları, elçi veya tanıtıcı kodları, ortaklık bağlantıları | Kişiden kişiye ve tanıtıcı kaynaklı satışlar |
| Baskılar arası içerik | Kayıtlar, özetler, podcast'ler ve yıl boyu bültenler | Kitleyi bir sonraki baskıya kadar nasıl sıcak tuttukları |
| Halka açık şirket bildirimleri | ABD'de listelenmiş şirketler için `teardown.mjs filings <şirket>` (yalnız ABD şirketleri); Türkiye'de halka açık şirketler ve spor kulüpleri için KAP | Ölçekte katılım, bilet ücreti ve sponsorluk geliri |

## İçeriden bakmak

- Onayla ve kullanıcının gerçek kimliğiyle e-posta listesine, ön satış kaydına ve bekleme listesine katıl; satış açılışına kadar her iletiyi tarih ve teklifiyle kaydet.
- Bilet ödeme adımını son ödeme ekranına kadar yürü ve dur. İlk ekrandaki ve ödeme adımındaki fiyatın, her hizmet bedelinin ve ek satışların (otopark, VIP, ürün, bilet sigortası) ekran görüntüsünü al.
- Yalnız kullanıcının kullanacağı biletleri, açık onay ve belirli bir tutarla al. Bot, birden fazla hesap veya satın alma sınırlarını aşan araç asla kullanma; platform koşullarını çiğner ve birçok ülkede yasaktır.
- Konferanslarda sponsor dosyasını yalnız kullanıcı gerçekten sponsor olmayı düşünüyorsa iste. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Toplam fiyat gösterimi:** Bilet fiyatını zorunlu bedellerle birlikte ve baştan göster; fiyat gösterimi ve indirim kuralları için `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`.
- **Bot ve ikinci el satış:** Satın alma sınırlarını aşmak ve biletin yüz değerinin üstünde yeniden satışı Türkiye'de kısıtlanmış olabilir; ikinci el satış modelini kopyalamadan önce bir hukukçudan teyit et (mevzuat skill'i bu konuyu ayrıca işlemiyor). Açık sorular: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Diğer sektör soruları (düşük öncelik)".
- **Kıtlık iddiaları:** "Son birkaç bilet" ve "tükendi" iddiaları doğru olmalı; sahte aciliyet kuralları: `references/reklam-ve-etkileyici.md`, `references/indirim-ve-fiyat.md`.
- **Çekiliş ve hediye bilet:** Kurayla kazananın belirlendiği bilet çekilişleri izin gerektirebilir: `references/cekilis-ve-kampanya.md`.
- **Sanatçı ve mekân sözleşmeleri:** Sanatçı, konuşmacı ve mekân sözleşmeleri çoğu zaman isim, logo ve kayıtların pazarlamada kullanımını sınırlar.
- **Sponsorluk açıklaması:** Ücretli konuşmacı yerleri ve sponsorlu içerik açıkça belirtilmeli: `references/reklam-ve-etkileyici.md`.
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

| Taktik | Hangi skill'le |
|---|---|
| Her açıklamada talep sıçraması yaratan tarihli duyuru takvimi | `pazarlama:lansman` (henüz yayımlanmadıysa orijinal paketteki `launch`), `pazarlama:sosyal-medya` |
| Son tarihleri açık fiyat aşamaları | `pazarlama:fiyatlandirma`, `pazarlama:teklif-tasarimi` |
| Satış açılışından aylar önce kurulan ön satış listesi | `pazarlama:lead-miknatisi`, `pazarlama:eposta-akislari`, `pazarlama:sms-ve-whatsapp` |
| Kadro veya konuşmacılar için ortak tanıtım kitleri | `pazarlama:ortak-pazarlama` (henüz yayımlanmadıysa orijinal paketteki `co-marketing`), `pazarlama:etkileyici-pazarlama` |
| Grup ve elçi bilet kodları | `pazarlama:tavsiye-programi` |
| Paketleri ve kitle kanıtıyla sponsor sayfası | `pazarlama:satis-destegi` (henüz yayımlanmadıysa orijinal paketteki `sales-enablement`) |
| Eski katılımcıları ilgili tutan yıl boyu içerik | `pazarlama:icerik-stratejisi`, `pazarlama:etkinlikler` (henüz yayımlanmadıysa orijinal paketteki `events`) |

## Sorulacak ölçütler

- **Aşamaya göre satış:** fiyat kademesi başına satılan bilet ve her kademenin tükendiği tarih.
- **Ortalama bilet fiyatı ve hizmet bedeli geliri:** indirimler ve davetiyeler düşüldükten sonra.
- **Tekrar katılım oranı:** sonraki baskıya dönen alıcılar.
- **Liste büyüklüğü ve ön satış dönüşümü:** kayıtlar ve satın alanların payı.
- **Sponsorluk geliri ve yenileme oranı.**
- **Satılan bilet başına maliyet:** kanala göre pazarlama harcamasının ücretli bilete oranı.
- **Gelme oranı:** okutulan biletlerin satılan biletlere oranı.

## Türkiye notu

- **Bilet platformları:** Türkiye'de konser, tiyatro, festival ve spor biletleri çoğunlukla yerel bilet platformlarında (ör. Biletix, Passo) satılır. Hedefin etkinlik sayfalarını, kategori sıralamasını ve "tükendi" durumlarını bu platformlarda tarihli kaydet; platformun kullanım koşulları otomatik veri toplamayı yasaklıyorsa elle oku.
- **Kulüpler ve halka açık şirketler:** Borsada işlem gören spor kulüpleri ve etkinlik şirketlerinde KAP finansal raporları ve özel durum açıklamaları (sponsorluk anlaşmaları, kombine satış duyuruları) tarihli hamle kaynağıdır (okuma kuralları `pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md`).
- **Tipik kanallar:** Instagram ve TikTok duyuruları, sanatçıların kendi hesapları, kredi kartı ve banka ön satış iş birlikleri, WhatsApp ve SMS ile bilet hatırlatmaları (İYS onayıyla).
- **Takvim:** Yaz festival sezonu, bayram tatilleri ve yılbaşı talebi oynatır; spor tarafında sezon ve fikstür.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD kuralları (toplam fiyat kuralı, bilet botu yasağı, çekiliş ve sponsorluk açıklaması) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/events-entertainment.md) (İngilizce) ve o ülkedeki bir hukukçu.
