# Tüketici Donanımı: Çözümleme Rehberi

Bu rehberi hedef tüketiciye fiziksel cihaz satıyorsa yükle: elektronik, akıllı ev ürünleri, giyilebilir cihazlar, ses ürünleri, mutfak aletleri ve benzeri mühendislik ürünleri. Burada büyüme lansmanlarla gelir: bir kitle fonlaması veya ön sipariş sıçraması, lansmanı belirleyen inceleme yazıları ve videoları, ardından perakende ve pazaryeri dağıtımı; hepsi üretim ve stokla sınırlıdır.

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

- Teknik özellikler, "kutu içeriği", uyumluluk listeleri ve "ön sipariş" veya "[ay] ayında kargoda" etiketi olan ürün sayfaları.
- Geçmişteki bir Kickstarter veya Indiegogo kampanyasına ya da BackerKit destekçi yönetimi sayfasına bağlantılar.
- "Satış noktaları" bölümünde perakendeci ve pazaryeri logoları, garanti kaydı ve destek sayfaları.
- Bağlantılı cihazlarda uygulama veya yazılım güncellemesi indirme sayfası ve `app.` ya da `account.` alt alan adı.
- `teardown.mjs detect <alan-adı>` kitle fonlaması bağlantılarını (Kickstarter, Indiegogo, BackerKit), teknik özellik ve kutu içeriği sayfalarını ve ön sipariş metnini işaretler (kalıplar İngilizce; Türkçe sitede elle doğrula). Site Shopify'daysa `teardown.mjs shopify <alan-adı>` çalıştır.

## Burada büyümeyi ne sürükler

- **Eğri lansmanlardan oluşur.** Gelirin çoğu sıçramalarla gelir: kitle fonlaması kampanyası, ön sipariş penceresi, lansman incelemeleri, yıl sonu alışveriş dönemi ve her yeni model. Eğriyi lansman lansman oku.
- **İncelemeler lansmanı yapar ya da bozar.** Teknoloji yazarları, YouTube içerik üreticileri ve hediye rehberleri ilk haftaların anlatısını belirler. İnceleme cihazları ve yayın ambargosu tarihleri aylar önceden planlanır.
- **Stok büyümeyi sınırlar.** Stok tükenmesi, kargo gecikmeleri ve ön sipariş birikimi talebi gizleyebilir. Düz bir eğri "istenmiyor" değil, "tükendi" demek olabilir.
- **Dağıtım kanalı marjı değiştirir:** önce doğrudan satış, sonra pazaryerleri, sonra büyük perakende zincirleri; her birinin kendi pazarlaması vardır (perakende medya, mağaza içi teşhir, pazaryeri kampanyaları).
- **Aksesuarlar, abonelikler ve yeni nesiller** ilk satıştan sonra kurulu tabandan gelir getirir.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Kitle fonlaması kampanya geçmişi | Kickstarter veya Indiegogo sayfası (destekçi sayısı, toplanan tutar, güncellemeler, yorumlar) ve varsa günlük destek takip siteleri | Lansman büyüklüğü, ilk günü sağlayan ön lansman listesi, satan ödül kademeleri ve güncellemelerle yorumlardaki kargo gecikmeleri |
| ★ Ön lansman listesi | "Haber ver" veya ön kayıt sayfalarının arşivleri; erken erişim için tavsiye sayfaları | İlk gün kitlesini nasıl kurdukları; lansman tarihleri hamle olur |
| Ön sipariş ve kargo tarihleri | Ürün sayfalarının arşiv kayıtları, "kargoda" metni için elle okunur (`teardown.mjs history <url>` yalnız fiyat izler ve TL okumaz) | Birikimler ve üretim artışı; her kargo tarihi değişikliği bir hamledir |
| ★ Stok tükenmeleri | Arşiv kayıtlarından ürün sayfası stok durumu ve `shopify` varyant verisi | Talebin arzı geçtiği ve eğrideki büyümeyi gizlediği dönemler |
| Lansman inceleme kapsamı | YouTube'da ve teknoloji sitelerinde "[ürün] inceleme" aramaları, tarihli | Ambargo tarihleri ve hangi incelemecilere cihaz gönderdikleri; inceleme tarihleri hamle olur |
| İçerik üreticisine ürün gönderimi | Hediye veya iş birliği etiketli videolar ve ortaklık bağlantıları | Lansmanın arkasındaki içerik üreticisi programı |
| Hediye rehberlerinde yer alma | Büyük yayınların yıl sonu ve özel gün hediye rehberleri, arşivli | Dönemsel talep sürücüleri |
| Pazaryeri varlığı | Pazaryerindeki ürün sayfası, zaman içinde yorum sayısı ve puanlar | Satışlarda pazaryeri payı ve yorum hızı |
| Perakende dağıtımı | "Satış noktaları" logoları, perakendeci ürün sayfaları ve basın bültenleri | Tarihli perakende genişlemesi |
| Model nesilleri | Her yeni sürümün ürün sayfaları ve basın haberleri | Lansman sıklığı ve kurulu tabanın yenileme döngüsü |
| Aksesuar ve abonelikler | Aksesuar kataloğu ve abonelik sayfaları | Satış sonrası gelir akışları |
| Düzenleyici kayıtlar | ABD'de telsizli cihazlar için FCC ekipman yetkilendirme veritabanı (yalnız ABD pazarı) | Duyurudan önce, bazen aylar önce başvurusu yapılmış cihazlar |
| Destek ve topluluk | Forumlar, Reddit toplulukları, Ekşi Sözlük başlıkları, destek sayfası hacmi | Kalite sorunları, iade baskısı ve sadık kullanıcı toplulukları |

## İçeriden bakmak

Onayla, kullanıcının gerçek kimliğiyle ve kullanıcının bütçesi içinde:
- **Ön lansman listesine veya ön kayda katıl** (ayrılmış gelen kutusuyla); lansman dizisini ve erken alıcı tekliflerini kaydet.
- **Ürünü elde tutmak üzere satın al** (bkz. [../huni-cozumlemesi.md](../huni-cozumlemesi.md)). Ödeme adımındaki ek satışları (koruma paketleri, aksesuarlar), kargo iletişimini, kutudan çıkan ek kartları, kurulum akışını ve uygulamayı, hesap oluşturmayı ve yorum isteğinin zamanlamasını kaydet.
- **Bir kampanyayı destekle** yalnız onaylı bütçe içinde ve kullanıcı teslim riskini kabul ediyorsa.
- **İade ve garanti:** Koşulları oku. İadeyi yalnız yayımlanmış koşullara göre ve gerçek bir nedenle yap.
- Donanım tasarımını kopyalamak için cihazı açma, yazılım koşullarını çiğneme ve rakip ürününe yorum yazma.

## Kopyalamayı sınırlayan kurallar

- **Ürün uygunluğu ve piyasaya arz:** Türkiye'de elektronik ve telsizli cihazların satışa sunulması uygunluk işaretleme ve ilgili kurumların kurallarına tabi olabilir. Ön siparişe başlamadan önce ürünün piyasaya arz şartlarını bir uzmandan veya ilgili kurumdan teyit et; mevzuat skill'i bu konuyu ayrıca işlemiyor. Açık sorular: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Diğer sektör soruları (düşük öncelik)".
- **Teslim süresi ve ön sipariş:** Mesafeli satışta teslim süresi ve cayma hakkı kuralları ön sipariş tarihlerinin gerçek olmasını gerektirir: `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`.
- **Kitle fonlaması platform kuralları:** Platformların donanım projelerinde çalışan prototip ve görsel kuralları vardır (orijinal pakete göre Kickstarter, donanımda çalışan prototip ister ve bitmiş ürünle karıştırılabilecek gerçekçi görselleri yasaklar). Kampanya yapısını o kurallar içinde kopyala; platformun hangi ülkelerden proje kabul ettiğini güncel sayfasından kontrol et.
- **Garanti:** Garanti belgesi ve satış sonrası hizmet kuralları için bir hukukçudan veya mali müşavirden teyit al; rakibin garanti dilini kopyalama.
- **İddialar ve etkileyici iş birlikleri:** "En hızlı", "en uzun pil ömrü" gibi iddialar kanıt ister; içerik üreticisi gönderileri reklam etiketi taşır: `references/reklam-ve-etkileyici.md`.
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

| Taktik | Hangi skill'le |
|---|---|
| Erken erişim için tavsiyeli ön lansman listesi | `pazarlama:lansman` (henüz yayımlanmadıysa orijinal paketteki `launch`), `pazarlama:tavsiye-programi` |
| Kitle fonlaması kampanya sayfası ve ödül kademeleri | `pazarlama:lansman` (henüz yayımlanmadıysa orijinal paketteki `launch`), `pazarlama:teklif-tasarimi` |
| İçerik üreticisine ürün gönderimi ve ambargolu inceleme programı | `pazarlama:etkileyici-pazarlama`, `pazarlama:halkla-iliskiler` (henüz yayımlanmadıysa orijinal paketteki `public-relations`) |
| Hediye rehberleri ve yıl sonu atağı | `pazarlama:halkla-iliskiler` (henüz yayımlanmadıysa orijinal paketteki `public-relations`), `pazarlama:pazarlama-plani` (henüz yayımlanmadıysa orijinal paketteki `marketing-plan`) |
| Önceki modele ve rakiplere karşı karşılaştırma sayfaları | `pazarlama:karsilastirma-sayfalari` |
| Satın alma sonrası kurulum, aksesuar ve yorum isteği akışı | `pazarlama:eposta-akislari`, `pazarlama:ilk-kullanim` |
| Ürün tanıtım videoları | `pazarlama:video` |

## Sorulacak ölçütler

- **Ön lansman listesi büyüklüğü ve listeden siparişe dönüşüm.**
- **Lansman haftası satışı ve inceleme sayısı.**
- **Satış hızı (sell-through):** bir dönemde perakende stoğunun tüketiciye satılan payı.
- **İade oranı ve nedenleri:** kanala göre.
- **Ek ürün oranı:** cihaz başına aksesuar ve koruma paketi.
- **Kanala göre katkı marjı:** doğrudan satış, pazaryeri ve perakende.
- **Tekrar veya yenileme oranı:** sonraki modeli veya aksesuarları alan sahipler.

## Türkiye notu

- **Nereye bakılır:** Türkiye'de tüketici elektroniğinde pazaryerleri (ör. Trendyol, Hepsiburada, Amazon.com.tr, n11) ve elektronik perakende zincirlerinin ürün sayfaları ana dağıtım sinyalidir; ürün kartı, satıcı sayısı ve yorum sayısı zaman içinde izlenir. Pazaryeri mağaza sayfalarının okunması: `pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md`; ürün kartı dersleri: `pazarlama:pazaryeri-listeleme`.
- **İnceleme ekosistemi:** Türkçe teknoloji YouTube kanalları, teknoloji haber siteleri ve forumlar lansmanın ilk haftasını belirler. İnceleme tarihlerini hamle olarak kaydet; ücretli veya hediyeli içeriklerde reklam etiketine bak.
- **Karıştırıcı etkenler:** Kur hareketleri, ithalat maliyetleri ve büyük indirim dönemleri (Efsane Cuma / Black Friday, 11.11, yılbaşı) talebi birlikte oynatır; bkz. [../zaman-cizelgesi-analizi.md](../zaman-cizelgesi-analizi.md).
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD ve AB kuralları (telsizli cihaz yetkilendirmesi, kargo süresi kuralı, garanti yasası, etiket ve menşe iddiaları) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/consumer-hardware.md) (İngilizce) ve o ülkedeki bir hukukçu.
