# Mobil Uygulamalar ve Mobil Oyunlar: Çözümleme Rehberi

Bu rehberi tüketiciye yönelik mobil uygulamalar ve mobil oyunlar için yükle. Hunin büyük kısmı uygulama mağazalarının ve uygulamanın içinde yaşar; web analizinin göremediği bu bölgede kanıt, zaman içindeki mağaza sayfalarından, reklam kütüphanelerinden ve ilk açılış deneyiminden gelir.

PC ve konsol oyunları için bunun yerine [pc-konsol-oyunlari.md](pc-konsol-oyunlari.md) rehberini yükle. Oyunda gerçek para ile şans unsuru birleşiyorsa önce [sans-oyunlari-bahis.md](sans-oyunlari-bahis.md) rehberindeki uyarıya bak.

**Kendi uygulaman için:** Bu rehber rakibi çözümlemek içindir. Bulduklarını kendi uygulamana uygularken mağaza sayfası için `pazarlama:uygulama-magazasi`, abonelik ekranı ve fiyat kademeleri için `pazarlama:odeme-duvari` ve `pazarlama:fiyatlandirma`, ilk açılış için `pazarlama:ilk-kullanim`, abone kaybı için `pazarlama:abone-kaybi` skill'ine geç.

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

- Ana çağrı olarak App Store ve Google Play rozetleri, masaüstünde çoğu zaman bir karekodla.
- Sayfa kaynağında App Store uygulama kimliğini de veren bir Smart App Banner (`apple-itunes-app` meta etiketi).
- `teardown.mjs dns <alan-adı>` ve `teardown.mjs subdomains <alan-adı>` çıktısında derin bağlantı alt alan adları (`link.`, `go.`, `open.`).
- Düğmelerde ve reklamlarda atıf bağlantısı alan adları: `onelink.me` (AppsFlyer), `adj.st` (Adjust), `app.link` (Branch).
- Alan adında uygulama kimliklerini ve uygulamada açılan yolları listeleyen `/.well-known/apple-app-site-association` ve `/.well-known/assetlinks.json`.
- Basın kiti, destek sayfaları ve koşullardan ibaret, ince bir web sitesi.
- `teardown.mjs detect <alan-adı>` bunları birlikte mobil uygulama olarak işaretler.

## Burada büyümeyi ne sürükler

- **Mağaza sayfası açılış sayfasıdır.** Simge, ekran görüntüleri, ad, alt başlık ve puan her kaynaktan gelen dönüşümü belirler. Mağaza sayfası değişiklikleri çoğu zaman yükleme büyümesiyle yeni kampanyalardan daha çok örtüşür.
- **Ücretli kullanıcı edinimi ve geri dönüşü.** Uygulamalar ve oyunlar, kullanıcı başına gelir yükleme başına maliyeti karşıladığında ücretli yüklemelerle ölçeklenir. Kreatif hacmi ve yenileme hızı kaldıraçtır.
- **Öne çıkarılma ve listeler birikir.** Editoryal bir öne çıkarılma veya liste sırası bir organik yükleme dalgası getirir.
- **Gelir modeli huniyi şekillendirir.** Abonelik uygulamaları ödeme duvarını (paywall) erken koyar; oyunlar daha sonra uygulama içi satın alma ve reklamla gelir elde eder. İlk kullanım hangi modeli çalıştırdıklarını söyler.
- **Oyunlar önce sınırlı çıkış yapar (soft launch).** Pek çok oyun, harcamayı ölçeklemeden önce elde tutmayı ayarlamak için aylarca birkaç ülkede test edilir.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Mağaza sayfası geçmişi | App Store ve Google Play sayfalarının arşiv kopyaları: ad ve açıklama için `teardown.mjs hero <url>`, fiyat için arşiv kaydı elle (`history` TL fiyatları okumaz), ekran görüntüleri elle | Aya göre ad, alt başlık ve ekran görüntüsü değişiklikleri; her değişiklik `hamleler.csv`'de bir hamle olur |
| Ad ve alt başlıkta mağaza anahtar kelimeleri | Güncel mağaza sayfası ile geçmiş sürümlerin karşılaştırması | Mağaza aramasında hangi terimleri hedefledikleri (bkz. `pazarlama:uygulama-magazasi` → `references/turkce-anahtar-kelime.md`) |
| Puan ve yorum sayıları | Zaman içinde mağaza sayfaları | Yorum hızı, yükleme büyümesinin kaba göstergesi ve puan isteğini ne zaman ekledikleri |
| Sürüm geçmişi | Mağaza sayfalarındaki "Yenilikler" notları | Özellik çıkış sıklığı; tarihli sürümler hamle olur |
| ★ Uygulama içi etkinlikler ve tanıtım içerikleri | App Store sayfasındaki uygulama içi etkinlikler ve Google Play'deki tanıtım içerikleri | Mağazada görünen sezonluk ve canlı operasyon hamleleri |
| ★ Sınırlı çıkış ülkeleri | Ülkeye göre mağaza erişilebilirliği, başka bölgelerdeki arşiv sayfaları ve çıkış haberleri | Global çıkıştan önce nerede ve ne zaman test ettikleri |
| Ücretli edinim kreatifleri | `teardown.mjs sc-ads <ad> --domain <alan-adı>` ve Meta, Google ve TikTok reklam kütüphaneleri | Kreatif hacmi, biçimler, oynanabilir veya oyun içi görüntü reklamları ve en uzun süren kancalar |
| Apple Ads varlığı | Bir cihazda App Store'da kategori ve rakip terimlerini ara; Bugün sekmesini ve "Bunları da beğenebilirsiniz" yerleşimlerini kontrol et (orijinal pakete göre Apple Search Ads'in adı Apple Ads oldu ve arama dışında yerleşimler eklendi; ürünün Türkiye'de hangi yerleşimlerle sunulduğunu güncel sayfadan kontrol et) | Kategori veya rakip terimlerine teklif verip vermedikleri |
| ★ Özel ürün sayfaları ve mağaza deneyleri | Reklamlarındaki mağaza bağlantıları (`ppid` parametreli App Store bağlantıları özel ürün sayfası açar); Google Play'de ülkeye göre özel mağaza kayıtları | Hangi kitlelerin kendi ekran görüntüsü ve mesajını aldığı, mağaza sayfasında neyi test ettikleri |
| ★ Derin bağlantı haritası | `/.well-known/apple-app-site-association` ve `/.well-known/assetlinks.json` | Hangi web yollarının uygulamaya devredildiği: önem verdikleri web'den uygulamaya rotalar |
| ★ Reklam geliri ortakları (oyunlar ve ücretsiz uygulamalar) | Geliştirici sitesindeki `/app-ads.txt` | Envanteri hangi reklam ağları üzerinden sattıkları; reklamın ana gelir kalemi olup olmadığı |
| Öne çıkarılma | App Store "Bugün" hikâyeleri, Google Play editoryal listeleri ve öne çıkarılmayla ilgili basın | Öne çıkarılmaya bağlı organik sıçramalar; tarihli öne çıkarılmalar hamle olur |
| Atıf ve derin bağlantılar | Düğme ve reklamlardaki bağlantı alan adları ve bağlantı alt alan adları için `teardown.mjs dns <alan-adı>` | Hangi mobil ölçüm ortağını kullandıkları ve web'den uygulamaya bağlantıları nasıl yönettikleri |
| İçerik üreticisi içerikleri | Uygulama adı için TikTok ve YouTube çekimleri (ScrapeCreators, orijinal pakete göre) | İçerik üreticisi kaynaklı yükleme dalgaları |
| ★ Hesap ağları | TikTok ve Instagram'da uygulamanın adını, profil bağlantısı alan adını ve App Store bağlantısını ara; hangi hesapların aynı profil bağlantısını paylaştığını veya aynı biçimleri yayımladığını kontrol et. Her hesabın gönderileri tarihleriyle çekilir (orijinal paket ScrapeCreators ve Apify'ı anar) | Pek çok uygulama marka adını taşımayan birkaç niş hesapla büyür. Her hesabın ilk gönderi tarihini, günlük gönderi sayısını ve en iyi gönderilerini taşıyan biçimi kaydet. Yeni bir hesap veya sıklıkta sıçrama bir hamledir; hesaplar arasında tekrarlanan biçim genelde kazandıran biçimdir |
| Web'den uygulamaya huniler | Yüklemeden önce test veya web ödemesi içeren açılış sayfaları | Mağaza dışında, web'de abonelik satıp satmadıkları |

## İçeriden bakmak

- **Yükle ve ilk oturumu kaydet:** kullanıcının kontrol ettiği gerçek bir cihazda, onayla. Her ilk kullanım ekranının, izin isteğinin, kişiselleştirme sorusunun ve ödeme duvarının ekran görüntüsünü al.
- **Ödeme duvarı:** deneme süresini, plan sırasını, varsayılan seçimi ve fiyatı not et. Onay olmadan ücretli denemeyi başlatma; onaylanırsa iptal için hatırlatıcı kur.
- **Puan isteği:** uygulamanın ne zaman puan istediğini ve hemen önce ne olduğunu not et (pek çoğu bir başarı anının hemen ardından ister). Orijinal pakete göre iOS'ta sistem isteği yılda en fazla üç kez görünür; zamanlaması bilinçli bir seçimdir.
- **Bildirimler:** onayla bildirimlere izin ver ve iki hafta boyunca her bildirimi gün ve türe göre kaydet; [../urunun-icinden.md](../urunun-icinden.md) e-postaları nasıl kaydediyorsa öyle.
- **Oyunlar:** öğreticiyi ve ilk oturumu oyna; ilk satın alma teklifini ve reklamların ne zaman çıktığını not et.
- **Sınırlar:** Sahte yorum, yorum takası ve puan manipülasyonu yok. Uygulamayı asla tersine derleme ve ağ trafiğini herhangi bir kullanıcının gördüğünün ötesinde inceleme; bu mağaza koşullarını ve çoğu zaman hukuku çiğner.

## Kopyalamayı sınırlayan kurallar

- **App Store ve Google Play politikaları:** Abonelik açıklaması, yanıltıcı ekran görüntüleri ve teşvikli yorumlar hakkında kurallar vardır. Orijinal pakete göre Apple kendi puanlama arayüzünü zorunlu tutar, Google Play kendi kotalarıyla bir uygulama içi yorum arayüzü sunar. Puan veya yorum karşılığı ödül yasağı için resmî kaynaklı özet: `pazarlama:uygulama-magazasi`.
- **Dış ödeme bağlantıları:** Kurallar mağazaya ve bölgeye göre değişir; orijinal paket ABD'deki bir mahkeme kararını ve AB'deki Dijital Piyasalar Yasası'nı anar. Bir web'den uygulamaya akışı kopyalamadan önce Türkiye için güncel mağaza politikasını kontrol et.
- **Gizlilik ve atıf:** Apple'ın Uygulama İzleme Şeffaflığı, uygulamalar arası izlemeden önce onay ister; iOS atfı bu yüzden SKAdNetwork ve AdAttributionKit'e dayanır (orijinal pakete göre). Türkiye'de reklam tanımlayıcıları, konum ve davranış verisi kişisel veridir: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`; hedefli reklam kuralları için `references/reklam-ve-etkileyici.md`.
- **Oyunlar:** Orijinal pakete göre Apple ve Google ganimet kutusu (loot box) içeren uygulamalardan olasılıkları açıklamasını ister; bazı ülkeler ücretli ganimet kutularını kumar sayar. Türkiye'de ganimet kutusunu adıyla düzenleyen bir kural bulunamadı; içeriği paraya çevrilebilen kutunun kumar tanımına yaklaşıp yaklaşmadığı yorum sorusu. Oyun platformları ise usulüne uygun yaş derecelendirmesi olmayan oyunu sunamaz ve ücretli işlemleri ebeveyn iznine bağlayan kontrol araçları sağlamak zorundadır (`pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 1; [sans-oyunlari-bahis.md](sans-oyunlari-bahis.md)). Güvenli yol: olasılıkları açıklamak, reşit olmayanları hedeflememek, ödüllerin paraya çevrilebildiğini öne çıkarmamak; hukukçu. Yaş sınıflandırmaları kimi hedefleyebileceğini sınırlar. Açık sorular: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Düzenlenmiş sektörlerde reklam".
- **Abonelik ve dijital içerik:** Otomatik yenileme, deneme sonrası ücretlendirme, iptal ve dijital içerikte cayma hakkı Türkiye'de tüketici mevzuatına bağlıdır: `references/tuketici-ve-abonelik.md`. Mağaza içi satın almada mağazanın kuralları da geçerlidir (`pazarlama:odeme-duvari` → `references/mobil-abonelik-odeme-duvarlari.md`).
- **Bildirim ve SMS:** Tanıtım amaçlı SMS ve e-posta İYS onayı ister. İYS'ye göre yalnız uygulama bildirimi gönderilen alıcıların bugünkü uygulamada İYS'ye bildirilmesi gerekmiyor; tanıtım bildiriminin önceden onay isteyip istemediği ise hâlâ açık, güvenli yol uygulamada tanıtım bildirimleri için ayrı ve işaretsiz bir tercih: `references/iys-ticari-ileti.md` bölüm 3, `references/teyit-gerekenler.md`.
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

| Taktik | Hangi skill'le |
|---|---|
| Simge, ilk ekran görüntüleri ve alt başlıkta mağaza sayfası testleri | `pazarlama:uygulama-magazasi` |
| İlk kişiselleştirilmiş sonuçtan sonra konan ödeme duvarı | `pazarlama:odeme-duvari` |
| Para istemeden önce kişiselleştiren ilk kullanım | `pazarlama:ilk-kullanim` |
| TikTok ve YouTube'da içerik üreticisi öncülüğünde çıkış (reklam etiketiyle) | `pazarlama:etkileyici-pazarlama`, `pazarlama:sosyal-medya` |
| Kazandıran kısa video biçimini kendi ısıtılmış hesaplarında, aşamalı sıklıkla yeniden üretmek | `pazarlama:sosyal-medya` (`references/kisa-video.md`), `pazarlama:video` |
| Hızlı yenilenen yüksek hacimli ücretli kreatif | `pazarlama:reklam-kreatifi`, `pazarlama:reklam-yonetimi` |
| Web'de testle başlayan web'den uygulamaya huni | `pazarlama:donusum-optimizasyonu`, `pazarlama:odeme-duvari` |
| Her reklam kitlesine eşleşen özel ürün sayfaları | `pazarlama:uygulama-magazasi`, `pazarlama:reklam-kreatifi` |
| Kaybedilen kullanıcılar için geri kazanım bildirimleri ve e-postaları (onaylı) | `pazarlama:eposta-akislari`, `pazarlama:abone-kaybi` |

## Sorulacak ölçütler

- **Mağaza dönüşüm oranı:** sayfa görüntülemeden yüklemeye.
- **1., 7. ve 30. gün elde tutma:** hâlâ aktif olan yükleyen payı.
- **Deneme başlatma ve denemeden ücretliye geçiş oranı:** abonelik uygulamalarında.
- **Kullanıcı başına ortalama gelir (ARPU) veya yaşam boyu değer (LTV):** zaman içinde kullanıcı başına gelir.
- **Yükleme başına maliyet (CPI) ve geri dönüş süresi:** yükleme başına maliyet ve ne kadar sürede geri kazanıldığı.
- **Organik yükleme payı:** ücretli kampanyalara atfedilmeyen yüklemeler.
- **Puan ve yorum hızı:** ortalama puan ve haftalık yeni yorum.

## Türkiye notu

- **Türkiye vitrini:** Rakibin mağaza sayfasını Türkiye vitrininden ve Türkçe çek (App Store için `--country tr`, Google Play için `&hl=tr&gl=TR`); ABD vitrinindeki sayfa başka ad, ekran görüntüsü ve puan gösterebilir (ayrıntı: `pazarlama:uygulama-magazasi`). Huawei AppGallery'de de kaydı olup olmadığına bak.
- **Fiyat:** Türkiye fiyat kademeleri ve bölgesel fiyat, rakibin dünya fiyatından çok farklı olabilir; fiyat değişikliklerini TL olarak ve tarihle kaydet. Kendi fiyatın için `pazarlama:fiyatlandirma`.
- **Nereye bakılır:** Türkiye vitrinindeki kategori listeleri ve sıraları, Türkçe yorumlar, Şikayetvar marka sayfası (özellikle abonelik iptali ve ücretlendirme şikâyetleri), Ekşi Sözlük başlıkları, TikTok ve Instagram'daki Türkçe içerik üreticisi tanıtımları (`pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md`).
- **Tipik kanallar:** Meta ve TikTok uygulama yükleme reklamları, Google uygulama kampanyaları, içerik üreticisi iş birlikleri, niş hesap ağları, WhatsApp üzerinden paylaşım ve tavsiye.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD ve AB kuralları (dış ödeme bağlantıları, gizlilik ve atıf, ganimet kutusu açıklamaları, otomatik yenileme ve iptal yasaları) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/mobile-apps-games.md) (İngilizce) ve o ülkedeki bir hukukçu.
