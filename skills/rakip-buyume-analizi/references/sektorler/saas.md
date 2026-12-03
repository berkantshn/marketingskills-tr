# SaaS: Çözümleme Rehberi

Bu rehberi hedef yazılımı abonelikle veya kullanıma göre satıyorsa yükle: ürün odaklı büyüyen (PLG) araçlar, satış odaklı platformlar, geliştirici araçları ve yapay zekâ uygulamaları. Burada büyüme ürünün kendisi üzerinden birikir; bu yüzden ücretsiz plan, entegrasyonlar ve satış süreci pazarlama sitesi kadar önemlidir.

**Kendi ürünün için:** Bu rehber rakibi çözümlemek içindir. Bulduklarını uygularken fiyat ve paketler için `pazarlama:fiyatlandirma`, kayıt için `pazarlama:kayit-akisi`, ilk kullanım ve aktivasyon için `pazarlama:ilk-kullanim`, yükseltme duvarı için `pazarlama:odeme-duvari`, abone kaybı ve iptal akışı için `pazarlama:abone-kaybi`, yaşam döngüsü e-postaları için `pazarlama:eposta-akislari` skill'ine geç.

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

- `teardown.mjs subdomains <alan-adı>` çıktısında `app.`, `panel.`, `dashboard.`, `console.` veya `api.` alt alan adları; site haritasında `/giris` veya `/kayit` (ya da `/login`, `/signup`) yolları.
- Kullanıcı, kullanım veya kredi başına planları ve ücretsiz plan ya da deneme sunan bir `/fiyatlandirma` (`/pricing`) sayfası.
- `/entegrasyonlar`, `/sablonlar`, `/yenilikler`, `/dokumantasyon`, `/vs`, `/alternatifler` gibi sayfa aileleri.
- `teardown.mjs stack <alan-adı>` çıktısında ürün analizi ve yaşam döngüsü betikleri (Segment, PostHog, Amplitude, Intercom, Customer.io).
- `teardown.mjs detect <alan-adı>` bu kalıplardan SaaS ipuçları döndürür (İngilizce metne bakar).
- **Alt tür:** "Ücretsiz başla"dan önce "Demo iste" çağrısı satış odaklı demektir. Dokümantasyon, API başvuru sayfası ve npm veya GitHub bağlantısı geliştirici aracı demektir. Fiyat sayfasında kredi bazlı fiyat ve model adları yapay zekâ uygulaması demektir.

## Burada büyümeyi ne sürükler

- **Ürün odaklı:** Kayıtlar aramadan, şablonlardan ve paylaşımdan gelir; gelir, bir sınıra takılan veya ekibini davet eden ücretsiz kullanıcılardan gelir. Ücretsiz planın sınırlarına ve kullanıcı olmayanların ne gördüğüne yakından bak.
- **Satış odaklı:** Satış fırsatları dışa dönük ulaşmadan, yüksek niyetli terimlerde ücretli aramadan, etkinliklerden, iş ortaklarından ve analist kapsamından gelir. Satış süreci ve kimi hedefledikleri ana sayfadan daha önemlidir.
- **Geliştirici araçları:** Benimseme dokümantasyonda, GitHub'da, paket kayıt depolarında ve artık yapay zekâ kodlama asistanlarında başlar. Dokümantasyon arama trafiği ve paket indirmeleri geliri önceler.
- **Yapay zekâ uygulamaları:** Büyüme çoğu zaman lansmanlardan, kurucu paylaşımlarından ve içerik üreticisi demolarından gelen sıçramalarla olur, sonra elde tutmaya bağlıdır. Her sıçramadan sonra eğrinin tutup tutmadığına bak.
- **Genişleme:** Olgun SaaS'ta büyümenin büyük kısmı yeni müşterilerden değil, mevcut hesaplardan (kullanıcı, kullanım, yükseltme) gelir. Zaman içinde eklenen ekip ve kurumsal planları, kullanım eklentilerini ve "Satışla görüşün" eşiklerini ara.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| Zaman içinde ücretsiz plan sınırları | `teardown.mjs history <alan-adı>/fiyatlandirma` ve arşiv kayıtları (sınırlar için kayıtları aç; komut yalnız fiyat farkına bakar ve TL fiyatları okumaz) | Ücretsiz planı ne zaman gevşettikleri veya sıktıkları; yaygın bir büyüme kaldıracı. Her değişiklik `hamleler.csv`'de bir hamle olur |
| ★ Entegrasyon pazaryeri kayıtları | Zapier, Slack, HubSpot, Salesforce AppExchange, Atlassian Marketplace, Chrome Web Mağazası; Türkiye'de e-ticaret altyapılarının uygulama mağazaları ve muhasebe, e-fatura, pazaryeri entegrasyon listeleri; kayıt tarihleri için Wayback | Başka ürünlerin kullanıcıları üzerinden dağıtım. Her yeni kayıt tarihli bir hamledir |
| Şablon galerisi büyüklüğü | `/sablonlar` ailesini okuyan `teardown.mjs sitemap-growth <alan-adı>` | Bir arama ve aktivasyon motoru; çıkış tarihi ve büyüme hızı |
| Yenilikler (changelog) sıklığı | Yenilikler sayfası ve arşivi | Geliştirme hızı ve hangi çıkışların pazarlama anı olarak duyurulduğu |
| ★ İstemci tarafı deneyler | `teardown.mjs experiments <alan-adı>` | Çalışan A/B testleri, çoğu zaman okunabilir adlarla (fiyat varsayılanları, ilk kullanım adımları): test yol haritaları |
| Karşılaştırma sayfaları | `site` çıktısındaki `/vs`, `/alternatifler`, `/karsilastir` aileleri | Hangi rakipleri hedefledikleri ve ne zaman başladıkları |
| Dokümantasyon arama trafiği | SEO aracından `docs.` veya `/dokumantasyon` için sıralanan anahtar kelimeler | Geliştirici araçlarında huninin ana girişi |
| Paket ve depo benimsemesi | GitHub yıldızları ve katkıcılar, npm, PyPI veya Docker indirme sayıları; `teardown.mjs adoption` | Geliştirici araçlarında geliri önceleyen benimseme |
| ★ Yapay zekâ asistanlarında görünürlük | İstem takipçisi ve kodlama asistanlarına ürünün çözdüğü işi nasıl yapacaklarını sormak (`pazarlama:yapay-zeka-seo` → `references/istem-portfoyu.md`) | Yapay zekâ araçlarının ürünü önerip önermediği veya onun için kod yazıp yazmadığı |
| Yorum sitesi yeri | G2 ve Capterra kategori tabloları ve zaman içinde yorum sayısı | Orta ölçekte güvenilirlik; yorum sıçramaları yorum kampanyalarıyla örtüşür (orijinal pakete göre çoğu zaman G2'nin çeyreklik raporundan önce) ve hamle olur |
| ★ Fiyat birimi değişiklikleri | Fiyat sayfası arşivleri: kullanıcı başından kullanıma, krediye veya sonuca dayalı fiyata geçiş | Bir paketleme kayması; yapay zekâ ve kullanım bazlı araçlarda çoğu zaman en büyük tarihli hamle |
| ★ Halka açık şirket bildirimleri | Halka açık benzerler için KAP (Türkiye) veya `teardown.mjs filings <şirket>` (yalnız ABD şirketleri) | Tahminleri sınamak için gerçek müşteri sayıları, satış ve pazarlama harcaması, elde tutma açıklamaları |
| Satış ekibi işe alımı | Bölgeye göre satış geliştirme, müşteri yöneticisi ve çözüm mühendisi ilanları | Satış odaklıya veya yeni bir pazara geçiş, ilk ilan tarihiyle |
| İş ortaklığı ve ortaklık programı | `/is-ortakligi`, `/affiliate` sayfaları ve `stack` (PartnerStack, Rewardful, Tolt) | Ajans ve ortaklık dağıtımı ve ödülü |

## İçeriden bakmak

Onayla, kullanıcının gerçek kimliğiyle:
- **Ücretsiz plan veya deneme:** ilk sonuca kadar geçen süre, ilk kullanım soruları (segmentlemeyi gösterir) ve ilk yükseltme çağrısı. Ürünün ekip arkadaşı davet etmeni isteyip istemediğini ve ne zaman istediğini not et.
- **Sınırlar:** ücretsiz sınıra ulaş ve yükseltme duvarının ve ittiği planın ekran görüntüsünü al.
- **Kullanıcı ve kullanım çağrıları:** ücretsizse ikinci bir çalışma alanı veya proje ekle ve genişlemenin nasıl tetiklendiğine bak.
- **Satış odaklı:** demoyu yalnız kullanıcının adıyla iste. Yönlendirmeyi (anında takvim mi, "size dönüş yapacağız" mı), yanıt hızını ve takip dizisini kaydet.
- **Yaşam döngüsü e-postaları:** deneme dizisini, özellikle denemenin bitmesinden bir gün önce ve sonrasını kaydet.
- Ücretsiz denemeyi uzatmak için ek hesap açma, API'yi koşulların yasakladığı biçimde kullanma. Kullanım koşulları rakiplerin kaydolmasını veya kıyaslama yapmasını yasaklıyorsa kaydolma (bkz. [../urunun-icinden.md](../urunun-icinden.md)).

## Kopyalamayı sınırlayan kurallar

- **Kullanım koşulları** çoğu zaman rakiplerin kaydolmasını veya kıyaslama yapmasını yasaklar. Önce oku ([../urunun-icinden.md](../urunun-icinden.md)).
- **Yorum platformları:** Orijinal pakete göre G2 ve Capterra'nın teşvikli yorum kuralları vardır. Program yapısını kopyala, politikalarını çiğneyen bir teşviki değil; Türkiye'deki tüketici yorumu kuralları için `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`.
- **Karşılaştırma sayfaları:** Türkiye'deki kitleye yönelik tanıtım sayfasında rakibin adına ve markasına yer verilmez; rakip hakkındaki her iddia doğru ve güncel olmalıdır. Şartlar için aynı dosyanın karşılaştırmalı reklam bölümü ve `pazarlama:karsilastirma-sayfalari`.
- **E-posta ile ulaşma:** Ticari e-posta önceden onay ve İYS kaydı ister; tacir ve esnafa gönderimde ayrı kurallar vardır. Listeyi değil dizi tasarımını kopyala: `references/iys-ticari-ileti.md`. Deneme veya ücretsiz plan kullanıcısına giden, ürünün kurulumu ve kullanımıyla sınırlı karşılama e-postaları onaysız gönderilmeye elverişli; ücretli plana geçişi öne çıkaran içerik ise tanıtımdır (`references/iys-ticari-ileti.md` bölüm 5). Bunu teyit eden bir Bakanlık açıklaması yok (`references/teyit-gerekenler.md`).
- **Markalar:** Orijinal pakete göre Google Ads marka politikası rakip markasını anahtar kelime olarak kullanmaya izin verir, ancak marka sahibi reklam metninde kullanımı kısıtlatabilir. Türkiye'de rakip markasına arama reklamı için `references/pazaryeri-ve-vergi.md` (rakibin markasına arama motoru reklamı) ve hukukçu.
- **Abonelik, deneme ve iptal:** Otomatik yenileme, denemeden ücretliye geçiş ve iptal kolaylığı Türkiye'de tüketici mevzuatına bağlıdır. Kart bilgisi alıp süre sonunda ücretliye geçen kurguya "ücretsiz deneme" demek Reklam Kurulu kararlarında yanıltıcı bulundu; rakibin deneme dilini kopyalama. İşi için abonelik alan şirket veya serbest meslek sahibi kural olarak tüketici sayılmaz; karma kullanım hâlâ açık: `references/tuketici-ve-abonelik.md` bölüm 12 ve 15, `references/teyit-gerekenler.md`.
- **Döviz cinsinden fiyat:** Türkiye'de üretilen yazılım ve SaaS, Türkiye'de yerleşik müşteriye (şirket dâhil) TL bedelle satılır; döviz cinsinden veya dövize endeksli bedel ancak sayılı istisnalarda mümkündür. Yabancı bir rakibin dolar fiyatını model alma: `references/indirim-ve-fiyat.md` bölüm 10; açık kalanlar `references/teyit-gerekenler.md`.
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

| Taktik | Hangi skill'le |
|---|---|
| Şablon veya kullanım senaryosu sayfa ailesi | `pazarlama:programatik-seo` |
| Karşılaştırma ve alternatif sayfaları | `pazarlama:karsilastirma-sayfalari` |
| Ücretsiz plan sınırları ve yükseltme duvarı | `pazarlama:fiyatlandirma`, `pazarlama:odeme-duvari` |
| Daha hızlı ilk sonuç ve davet çağrıları | `pazarlama:ilk-kullanim`, `pazarlama:kayit-akisi` |
| Entegrasyon kayıtları ve ortak pazarlama | `pazarlama:ortak-pazarlama`, `pazarlama:dizin-kayitlari` |
| Deneme ve yaşam döngüsü e-posta dizisi | `pazarlama:eposta-akislari` |
| İptal akışı ve geri kazanım | `pazarlama:abone-kaybi` |
| Yapay zekâ yanıtlarında ve kodlama asistanlarında görünmek | `pazarlama:yapay-zeka-seo` |
| Ortaklık ve ajans iş ortağı programı | `pazarlama:tavsiye-programi` |

## Sorulacak ölçütler

- **Kayıttan aktivasyona dönüşüm:** ilk anlamlı sonuca ulaşan kayıtların payı.
- **Ücretsizden ücretliye dönüşüm:** ödeme yapan ücretsiz veya deneme kullanıcılarının payı ve bunun ne kadar sürdüğü.
- **Net gelir tutma (NRR):** genişleme ve kayıp dâhil, bir kohorttan bir yıl sonraki gelir.
- **Müşteri edinme maliyetinin geri dönüş süresi (CAC payback):** bir müşteriyi edinme maliyetini geri kazanmak için gereken brüt marj ayı.
- **Kaynağa göre satış fırsatları:** satış odaklıda her kanaldan gelen nitelikli fırsat payı.
- **Değere ulaşma süresi:** kayıttan ilk sonuca kadar dakika veya gün.
- **Kullanıcı veya kullanım genişlemesi:** ödeme yapan hesaplarda kullanıcı veya kullanım büyümesi.

## Türkiye notu

- **Nereye bakılır:** Girişim veri kaynakları ve teknoloji medyası (ör. Webrazzi, Startups.watch, Egirisim), Ticaret Sicili Gazetesi (sermaye artırımı, yeni ortaklar; yatırım turlarının izi), LinkedIn'de şirket ve ekip sayfaları, iş ilanı siteleri, Şikayetvar (özellikle iptal ve ücretlendirme), Türkçe yorum ve forum başlıkları (`pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md`). G2 ve Capterra globaldir; Türk SaaS'larında yorum sayısı az olabilir.
- **Türkiye'ye özgü entegrasyonlar:** e-Fatura ve e-Arşiv, ön muhasebe ve muhasebe yazılımları, pazaryerleri, kargo firmaları, sanal POS ve ödeme kuruluşları (ör. iyzico, PayTR), WhatsApp Business. Bir Türk SaaS'ın büyümesi bu entegrasyonların çıkış tarihleriyle örtüşebilir; her entegrasyonu hamle olarak tarihle.
- **Fiyat:** TL ile döviz fiyatı arasındaki tercih, KDV dâhil gösterim, yıllık ödemede indirim ve kur hareketleri fiyat sayfasında sık değişiklik yaratır; arşiv kayıtlarını elle oku (`history` TL'yi okumaz).
- **Tipik kanallar:** LinkedIn ve kurucu paylaşımları, Türkçe içerik ve arama, web seminerleri, KOBİ'lere yönelik bayi ve mali müşavir iş ortaklıkları, e-ticaret altyapısı uygulama mağazaları, YouTube'da eğitim videoları.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD, AB ve Birleşik Krallık kuralları (kullanım koşulları, yorum platformu kuralları, karşılaştırmalı reklam, ticari e-posta yasaları, marka ve anahtar kelime) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/saas.md) (İngilizce) ve o ülkedeki bir hukukçu.
