# PC ve Konsol Oyunları: Çözümleme Rehberi

Bu rehberi PC ve konsol oyunları ile arkalarındaki stüdyolar ve yayıncılar için yükle. Büyüme birkaç tarihli anın etrafında yoğunlaşır (mağaza sayfasının yayına girmesi, festivaller, demo, çıkış, güncellemeler, indirimler) ve mağazanın kendi algoritması, oyunun o anlara taşıdığı ivmeyi büyütür. Mobil oyunlar için bunun yerine [mobil-uygulama-oyun.md](mobil-uygulama-oyun.md) rehberini yükle.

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

- Ana çağrı olarak "Steam'de istek listene ekle"; Steam, PlayStation, Xbox, Nintendo eShop veya Epic Games Store rozetleriyle.
- Bir basın kiti sayfası, ikinci çağrı olarak bir Discord daveti ve ekranın üst kısmına gömülü bir fragman.
- `store.steampowered.com/app/<id>` bağlantıları; sonraki her sorgu için gereken Steam uygulama numarasını verir.
- Her biri kendi mağaza bağlantılarıyla birkaç oyunu listeleyen bir yayıncı veya stüdyo sitesi.
- `teardown.mjs detect <alan-adı>` Steam mağaza bağlantılarını, istek listesi çağrılarını ve `VideoGame` şemasını işaretler. Haber veya fragman ağırlıklı siteler medya olarak da puan alabilir; sektörü kullanıcıyla doğrula.

## Burada büyümeyi ne sürükler

- **Çıkıştan önceki istek listeleri çıkış haftasını belirler.** Steam, istek listesine ekleyenlere çıkışta ve indirimlerde bildirim gönderir ve güçlü erken satışlar Steam'in kendi görünürlük özelliklerini besler (orijinal pakete göre). Pazarlamanın çoğu çıkıştan önce olur.
- **Festivaller ve etkinlikler takvimli hamlelerdir.** Orijinal pakete göre Steam Next Fest yılda üç kez yapılır; temalı Steam festivalleri ve mevsimsel indirimler oyunlara tarihli görünürlük pencereleri verir. Oyunun hangi etkinliklere katıldığı ve her biri için ne çıkardığı, istek listesi basamaklarını açıklar.
- **Demolar ve oyun testleri edinme kanalıdır.** Next Fest'teki bir demo, herkese açık bir oyun testi veya erken erişim çıkışı, ilgiyi istek listesine ve yorumlara çevirir.
- **İçerik üreticileri eğriyi oynatır.** Yayıncı ve YouTuber ilgisi çoğu zaman en büyük sıçramaların önünde gelir; stüdyonun içerik üreticilerine anahtar dağıtması bilinçli bir kampanyadır.
- **Güncellemeler oyunu yeniden çıkarır.** Büyük güncellemeler, ek içerikler (DLC) ve konsol uyarlamaları oyuncuları geri getirir ve yeni görünürlük kazandırır; yaşayan bir oyunun tek değil, birkaç eğrisi vardır.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Takipçi ve oyuncu geçmişi | Uygulama numarasıyla takipçi sayısı, eş zamanlı oyuncu ve fiyat geçmişi veren herkese açık Steam veri siteleri (ör. SteamDB) | Çıkıştan önce ve sonra gerçek talep eğrisi; takipçi sayısı istek listesi için yaygın bir herkese açık göstergedir, bu yüzden Çıkarım diye etiketle |
| ★ Mağaza sayfası geçmişi | Steam mağaza sayfasında `teardown.mjs hero <url>` (başlık ve kısa açıklama) ve `history <url>` (fiyat; TL'yi okumaz), artı kapak görseli, etiketler ve fragmanlar için elle okunan arşiv kayıtları | Kapak görselinin, kısa açıklamanın, etiketlerin, fragmanın ve fiyatın ne zaman değiştiği; her değişiklik `hamleler.csv`'de bir hamle olur |
| Mağaza sayfasının "yakında" tarihi | Steam sayfasının Wayback kayıtları, SteamDB'deki uygulama geçmişi | Sayfanın çıkıştan önce ne kadar süre istek listesi topladığı |
| ★ Festival ve etkinlik katılımı | Steam etkinlik sayfaları, oyunun Steam'deki kendi duyuru gönderileri, Next Fest demo listeleri | Hangi etkinliklere katıldıkları ve her biri için ne çıkardıkları (demo, fragman, indirim); tarihli hamleler |
| Demo ve oyun testi | Steam sayfasındaki demo listesi, oyun testi kayıtları ve tarihleri | Oyunu oyunculara ne zaman açtıkları ve demonun kendi takipçi ve yorum sayıları |
| Zaman içinde yorum sayısı ve puanı | Mağaza sayfasındaki Steam yorum histogramı | Çıkış ivmesi, güncellemelerden sonraki yorum sıçramaları ve toplu olumsuz yorum saldırıları |
| ★ İçerik üreticisi ilgisi | Oyun adıyla ScrapeCreators YouTube ve TikTok çekimleri, herkese açık Twitch izlenme takip siteleri | Hangi üreticilerin ne zaman ele aldığı ve hangi videonun bir takipçi sıçramasıyla örtüştüğü |
| İçerik üreticisi anahtar programları | Basın kiti, "içerik üreticileri için" sayfası ve anahtar dağıtım platformu listeleri | Düzenli bir anahtar kampanyası yürütüp yürütmedikleri ve hangi üretici kademesine |
| Discord topluluğu | Herkese açık davet sayfasındaki üye sayısı, zaman içinde örneklenmiş | Topluluk büyümesi ve oyun testçilerini nasıl topladıkları |
| Sosyal medya ve fragman performansı | Kanallarında ScrapeCreators çekimleri; YouTube'da ve oyun medyası kanallarında fragman izlenmeleri | Hangi fragmanın veya klibin patladığı |
| Konsol ve platform çıkışları | PlayStation, Xbox, Nintendo ve Epic mağaza sayfaları ve duyuru tarihleri | Uyarlamalar ve süreli özel çıkışlar ayrı büyüme hamleleri olarak |
| Yayıncı ve fonlama | Basın bültenleri, yayıncı siteleri; halka açık yayıncılar için ABD'de `teardown.mjs filings <şirket>` (yalnız ABD şirketleri), Türkiye'de KAP | Pazarlamayı kimin finanse ettiği ve bir yayıncının ne zaman devraldığı |
| İndirim geçmişi | Herkese açık Steam veri sitelerindeki fiyat geçmişi | İndirim derinliği ve sıklığı ve her indirimin oyuncu sayısını ne kadar oynattığı |

## İçeriden bakmak

- Onayla, oyunu kullanıcının gerçek Steam hesabıyla takip et ve istek listesine ekle, Discord'a katıl ve bültene abone ol. 30 gün boyunca her Steam bildirimini, Discord duyurusunu ve e-postayı kaydet.
- Demoyu veya oyun testini oyna ve ilk 15 dakikayı kaydet: kanca, eğitim bölümü, demonun nerede bittiği ve sonundaki istek listesi çağrısı.
- Onaysız tam oyunu satın alma. Kullanıcı gerçek bir içerik üreticisi veya basın kuruluşu değilse içerik üreticisi veya basın anahtarı isteme.
- Oyun testlerine veya betalara asla ek hesaplarla katılma; oynayarak hak etmediğin yorumu asla yazma. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Steamworks kuralları:** Valve'ın belgeleri mağaza sayfası görsellerini, yorum politikalarını, anahtar dağıtımını ve etkinlik katılımını düzenler. Orijinal pakete göre Steam yorum karşılığında teşvik sunmayı yasaklar ve Steam dışında satılan anahtarların kendi kuralları vardır. Bir anahtar veya yorum taktiğini kopyalamadan önce güncel Steamworks belgelerini oku.
- **Konsol onay süreci:** PlayStation, Xbox ve Nintendo'nun her birinin gönderim, yaş derecelendirmesi ve pazarlama görseli kuralları vardır; mağaza özellikleri (ön sipariş yerleşimi gibi) platform anlaşmalarına bağlıdır.
- **Yaş derecelendirmeleri:** Derecelendirme kuruluşları bir oyunun nasıl ve kime reklam edilebileceğini sınırlar. Türkiye'de hangi derecelendirme sisteminin esas alındığını platformun güncel belgesinden kontrol et. Çocuklara yönelik profillemeye dayalı hedefli reklam kısıtlıdır: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`.
- **İçerik üreticisi açıklaması:** Sponsorlu yayınlar ve videolar reklam etiketi taşır; reklam verenden ücretsiz anahtar almak, paylaşım şartı konmasa bile açıklama yükümlülüğü doğurur: `references/reklam-ve-etkileyici.md`.
- **Ganimet kutuları ve oyun içi satın almalar:** Birçok ülke ücretli rastgele ödülleri düzenler ve platformlar olasılıkların açıklanmasını ister. Türkiye'de ganimet kutusunu adıyla düzenleyen bir kural bulunamadı; paraya çevrilebilen ödüllerin kumar tanımıyla ilişkisi yorum sorusu, oyun platformlarının yaş derecelendirmesi ve ebeveyn kontrolü yükümlülükleri ise var (`pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 1). Bir hukukçuya danış (bkz. [sans-oyunlari-bahis.md](sans-oyunlari-bahis.md)); oyun içi satın almalarda cayma ve iade için `references/tuketici-ve-abonelik.md`.
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

| Taktik | Hangi skill'le |
|---|---|
| Çıkıştan aylar önce yayında, kapak görseli test edilmiş "yakında" mağaza sayfası | `pazarlama:uygulama-magazasi`, `pazarlama:reklam-kreatifi` |
| İstek listesi çağrısıyla biten bir Next Fest demosu | `pazarlama:lansman`, `pazarlama:donusum-optimizasyonu` |
| Kademeye ve zamanlamaya göre içerik üreticisi anahtar kampanyası | `pazarlama:etkileyici-pazarlama` |
| Çıkışta yorumları besleyen, Discord merkezli oyun testi | `pazarlama:topluluk-pazarlama` |
| Kanal başına fragman ve kısa klip formülü | `pazarlama:video`, `pazarlama:sosyal-medya` |
| Güncellemeyi veya ek içeriği yeniden çıkış gibi ele almak | `pazarlama:lansman`, `pazarlama:eposta-akislari` |

## Sorulacak ölçütler

- **İstek listeleri ve istek listesi dönüşümü:** çıkıştan önceki istek listeleri ve ilk haftalarda satın alanların payı.
- **Takipçiden istek listesine oran:** kendi oyunlarında herkese açık sayının gizli sayıyla ilişkisi.
- **Eş zamanlı oyuncu:** çıkıştan ve her güncellemeden sonraki haftalara göre en yüksek ve ortalama.
- **Yorum sayısı ve olumlu payı:** görünürlük için ilk haftanın sayısı önemlidir.
- **Demo oyuncuları ve demodan istek listesine oran.**
- **Platforma göre gelir:** Steam, konsollar ve diğer mağazalar.
- **İndirim etkisi:** indirim süresince satılan adet ile önceki haftalar.

## Türkiye notu

- **Nereye bakılır:** Steam veri siteleri ve mağaza sayfaları globaldir; Türk stüdyoların oyunlarında Türkçe yorumların payı ve temaları Steam yorum filtresiyle (dile göre) elle okunabilir. Türkçe oyun haber siteleri, Ekşi Sözlük başlıkları ve Türk oyuncu Discord sunucuları (yalnız herkese açık olanlar) ilk tepkiyi gösterir.
- **İçerik üreticileri:** Türkçe yayın yapan Twitch, Kick ve YouTube yayıncıları ile oyun inceleme kanalları; ücretli veya anahtarla yapılan içeriklerde reklam etiketine bak.
- **Fiyat:** Mağazaların Türkiye için uyguladığı fiyat para birimi ve bölgesel fiyat politikası zaman içinde değişebilir; fiyat hamlelerini kaydederken mağazanın o tarihteki Türkiye fiyatını arşivden elle oku, güncel politikayı mağazanın resmî belgesinden kontrol et.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD ve diğer ülke kuralları (etkileyici yönergeleri, yaş derecelendirme kuruluşları, ganimet kutusu düzenlemeleri) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/games-pc-console.md) (İngilizce) ve o ülkedeki bir hukukçu.
