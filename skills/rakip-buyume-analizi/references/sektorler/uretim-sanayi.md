# Üretim ve Sanayi: Çözümleme Rehberi

Bu rehberi üreticiler, sanayiye mal ve hizmet satan B2B tedarikçiler, parça ve bileşen üreticileri ve distribütörler için yükle. Burada büyüme parçayı projeye yazan mühendislerden ve satın almacılardan, distribütör ve bayilerden ve uzun satış döngülerinden geçer; bu yüzden kanıt reklamlardan çok kataloglarda, dış ticaret kayıtlarında ve kanal ortaklarında durur.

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

- Parça numaralı ürün katalogları, teknik föyler, veri sayfaları ve CAD indirmeleri (STEP, DWG)
- "Teklif iste", "Distribütör bul", "Nereden alınır" ve "Bayimiz olun" sayfaları
- Alt bilgide veya hakkımızda sayfasında belgeler: ISO 9001, sektöre özgü kalite belgeleri, CE ve benzeri uygunluk işaretleri, TSE belgeleri
- Sektör sayfaları (savunma, gıda, otomotiv, medikal, enerji) ve uygulama sayfaları
- Siteden bağlantı verilen CAD ve katalog platformları (orijinal paket CADENAS PARTcommunity, TraceParts ve Thomasnet'i sayar)
- `teardown.mjs detect <alan-adı>` katalog, teklif talebi ve distribütör bulucu kalıplarını İngilizce metne göre işaretler; Türkçe sitede sektörü elle belirle

## Burada büyümeyi ne sürükler

- **Projeye yazılmak siparişi kazandırır.** Bir parça numarasını tasarıma yazan mühendis yıllarca sürecek siparişler yaratır. CAD dosyaları, teknik föyler ve yapılandırıcılar o anı kazanmak için vardır.
- **Hacmin büyük kısmını distribütörler ve bayiler taşır.** Bir distribütör, bölge veya bayi programı eklemek büyümeyi çoğu zaman pazarlamadan daha iyi açıklar.
- **Fuarlar hâlâ satış fırsatı getirir.** Stant büyüklüğü, fuar seçimi ve fuara denk getirilen ürün çıkışları tarihli, görünür hamlelerdir.
- **Arama niyeti dar ve tekniktir.** Parça numaraları, malzemeler ve teknik özellikler yüksek niyet taşır. Ürün, malzeme veya uygulama başına sayfa aileleri çoğu zaman organik trafiğin büyük kısmını getirir.
- **Kapasite büyümeyi sınırlar.** Yeni fabrikalar, hatlar ve satın almalar talebin nerede beklendiğini gösterir.
- **İhracat çoğu zaman asıl büyüme hikâyesidir.** Türk üreticilerinde yeni ülke pazarları, yurt dışı distribütörler ve kur hareketleri büyüme eğrisini iç pazardan çok etkileyebilir.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Dış ticaret kayıtları | ABD'ye yapılan deniz yolu gönderileri için konşimento veritabanları (orijinal pakete göre ImportYeti ücretsiz, Panjiva ücretli; yalnız ABD ithalatı). Türkiye'den ihracat için firma bazında herkese açık bir veritabanı bu çalışmada bulunmadı; sektör ve ülke düzeyindeki ihracat rakamları için Türkiye İhracatçılar Meclisi'nin (TİM) sitesine bak, hangi kırılımların yayımlandığını kontrol et | ABD'ye gönderilerin zaman içindeki seyri, yurt dışı tedarikçiler ve bazen alıcılar. Hacim değişiklikleri `hamleler.csv`'de hamle olur |
| ★ Zaman içinde distribütör ve bayi bulucu | Bulucu sayfasının Wayback kayıtları; her kayıtta girişleri say | Kanalın ne zaman ve hangi bölgelerde (yurt içi ve yurt dışı) büyüdüğü |
| ★ CAD ve teknik föy indirmeleri | Ürün sayfaları, CAD platformları, indirmelerin önündeki formlar | Mühendisleri aday olarak yakalayıp yakalamadıkları ve nasıl |
| Katalog ve sayfa aileleri | `teardown.mjs site` ve `teardown.mjs sitemap-growth` | Aya göre ürün, malzeme ve uygulama sayfalarının yayılması |
| Fuar varlığı | Fuar sitelerindeki katılımcı listeleri, şirketin etkinlikler sayfası | Hangi fuarlar, ne sıklıkla ve fuara denk getirilen çıkışlar |
| Sanayi rehberi kayıtları | Sektör rehberleri, dernek ve oda üye rehberleri, B2B platformları | Ücretli yer ve yarıştıkları kategoriler |
| ★ Distribütör katalog varlığı | Kendi kategorilerindeki büyük katalog distribütörlerinde parça numaraları (orijinal paket ABD'den örnekler verir) | Hangi distribütörlerin stokladığı, listelerin ne zaman çıktığı ve her birinin kaç ürün taşıdığı |
| ★ Kamu ihaleleri | EKAP ve Kamu İhale Bülteni sonuç ilanları ([kamu-teknolojisi.md](kamu-teknolojisi.md)); ABD'de USAspending ve SAM.gov (yalnız ABD) | Tarihli kamu sözleşmeleri, tutarları ve alıcı idare |
| ★ Patentler ve tasarımlar | TÜRKPATENT'in patent ve tasarım araştırma sayfaları (https://www.turkpatent.gov.tr/arastirma-yap), Google Patents; ABD'de USPTO | Başvuru tarihiyle ürün yönü |
| Eklenen belgeler | Kalite veya belgeler sayfasının Wayback kayıtları | Açılan yeni pazarlar (savunma, medikal, havacılık, ihracat) |
| Fabrika ve bölge iş ilanları | Kariyer sayfası ve iş ilanı siteleri | Yeni fabrikalar, hatlar, satış bölgeleri ve kanal yöneticileri |
| Sektör yayınlarında görünürlük | Sektör dergileri ve sponsorlu içerikleri | Ücretli içerik programları ve ürün çıkışı halkla ilişkileri |
| Satın almalar ve yeni tesisler | Basın duyuruları, Ticaret Sicili Gazetesi, halka açıksa KAP özel durum açıklamaları, yerel haberler, organize sanayi bölgesi duyuruları | Tarihli kapasite ve pazar genişlemesi |
| Büyüklük sıralamaları | İstanbul Sanayi Odası'nın "Türkiye'nin 500 Büyük Sanayi Kuruluşu" listesi (https://www.iso500.org.tr) ve benzeri listeler, yıllara göre | Büyük üreticilerde sıradaki değişim; hangi verilerin yayımlandığını sitede kontrol et |

## İçeriden bakmak

- **Sahte teklif talebi yok.** Bir teklif talebi bir satış ekibinin gerçek saatlerini alır. Yalnız kullanıcı parçaya gerçekten ihtiyaç duyuyorsa gönder.
- Onayla, kullanıcının gerçek kimliğiyle formun arkasındaki bir CAD dosyasını veya teknik föyü indir, sonra takibi kaydet: kim arıyor, ne kadar hızlı, ne gönderiyorlar.
- Ürün yapılandırıcılarının ve adayı nasıl yakaladıklarının ekran görüntüsünü al.
- Distribütör veya bayi programı sayfalarına yalnız herkese açık koşulları okumak için gir. Sahte bayi olarak başvurma. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **İhracat kontrolleri:** Savunma ve çift kullanımlı ürünlerde teknik verinin yayımlanması veya yurt dışına gönderilmesi ihracat kontrolüne tabi olabilir. Kontrole tabi ürünler için CAD indirme taktiğini kopyalama; ilgili kurumların güncel düzenlemesini ve hukukçuyu kontrol et.
- **Ürün iddiaları:** Güvenlik, performans ve belge iddiaları kanıt ister; CE, TSE ve diğer işaretlerin kullanım kuralları vardır. "Yerli üretim" ve benzeri menşe iddiaları gerçeğe dayanmalıdır: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`. Menşe ve yerli malı belgelerine özgü kurallar mevzuat skill'inde işlenmiyor; hukukçuya danış. Açık sorular: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Diğer sektör soruları (düşük öncelik)".
- **Distribütör sözleşmeleri** doğrudan çevrim içi satışı veya fiyatı kısıtlayabilir; rakibin alıcıya doğrudan satış taktiği kullanıcının kendi kanal sözleşmelerini bozabilir. Bu sözleşmelerdeki kısıtların rekabet hukuku boyutu için hukukçu.
- **Kamu sözleşmeleri:** Kamu idarelerinin adını veya logosunu "referansımız" diye kullanmadan önce sözleşmedeki tanıtım hükümlerini oku; orijinal pakete göre ABD'de birçok sözleşme bunu sınırlar.
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

| Taktik | Hangi skill'le |
|---|---|
| Teknik aramalar için ürün, malzeme ve uygulama sayfa aileleri | `pazarlama:programatik-seo` |
| Hızlı satış takibiyle form arkasındaki CAD ve teknik föy indirmeleri | `pazarlama:lead-miknatisi`, `pazarlama:gelir-operasyonlari` (henüz yayımlanmadıysa orijinal paketteki `revops`) |
| Ortak pazarlama desteğiyle distribütör ve bayi programı | `pazarlama:ortak-pazarlama` (henüz yayımlanmadıysa orijinal paketteki `co-marketing`) |
| Fuar öncesi ulaşma ve fuar sonrası takiple fuar çıkışları | `pazarlama:etkinlikler` (henüz yayımlanmadıysa orijinal paketteki `events`), `pazarlama:soguk-eposta` (henüz yayımlanmadıysa orijinal paketteki `cold-email`) |
| Rehber ve katalog platformu kayıtları | `pazarlama:dizin-kayitlari` (henüz yayımlanmadıysa orijinal paketteki `directory-submissions`) |
| Mühendislik ve satın alma ekiplerine hesap bazlı ulaşma | `pazarlama:musteri-adayi-bulma` (henüz yayımlanmadıysa orijinal paketteki `prospecting`), `pazarlama:reklam-yonetimi` |
| Sektöre göre uygulama vaka çalışmaları | `pazarlama:satis-destegi` (henüz yayımlanmadıysa orijinal paketteki `sales-enablement`), `pazarlama:icerik-stratejisi` |

## Sorulacak ölçütler

- **Teklif talepleri** ve tekliften siparişe dönüşme oranı
- **Projeye yazılma:** parçayı adıyla anan tasarımlar
- **CAD indirmeleri** ve indirmeden fırsata dönüşme oranı
- **Distribütör satışı:** distribütörlerin stokladığı değil, sattığı miktar
- **Satış döngüsü uzunluğu** ve sektöre göre kazanma oranı
- **Distribütör başına gelir** ve aktif distribütör sayısı
- **İhracat payı:** gelirin yurt dışı pazarlardan gelen kısmı, ülkeye göre

## Türkiye notu

- **Nereye bakılır:** Ticaret Sicili Gazetesi (sermaye artırımı, yeni şube, birleşme), halka açıksa KAP, İSO 500 ve benzeri büyüklük listeleri, organize sanayi bölgesi duyuruları, sektör fuarlarının katılımcı listeleri, ihracatçı birliklerinin ve sektör derneklerinin üye rehberleri, LinkedIn'de şirket ve satış ekibi sayfaları (`pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md`).
- **Teşvik ve destekler:** Yatırım teşvik belgeleri, ihracat ve fuar destekleri gibi kamu destekleri bir büyüme hamlesinin arkasında olabilir; bir genişlemeyi yalnız pazarlamaya bağlamadan önce şirketin bu konudaki duyurularına bak. Destek programlarının ayrıntısı bu rehberin kapsamı dışındadır.
- **Kur ve dönemler:** Döviz kuru ihracat fiyatlarını ve iç pazar maliyetlerini oynatır; bir satış sıçramasını kur hareketinden ve dönem etkilerinden ayırmadan hamleye bağlama (bkz. [../zaman-cizelgesi-analizi.md](../zaman-cizelgesi-analizi.md)).
- **Tipik kanallar:** Fuarlar (yurt içi ve yurt dışı), distribütör ve bayi ağı, LinkedIn, sektör dergileri, B2B platformları, teknik aramalar, WhatsApp üzerinden teklif ve sipariş iletişimi.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD kuralları (ihracat kontrolleri, "Made in USA" etiket kuralı, distribütör sözleşmeleri, kamu sözleşmesi tanıtım hükümleri) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/manufacturing-industrial.md) (İngilizce) ve o ülkedeki bir hukukçu.
