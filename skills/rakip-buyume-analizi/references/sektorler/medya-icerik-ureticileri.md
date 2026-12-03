# Medya ve İçerik Üreticileri: Çözümleme Rehberi

Bu rehberi yayıncılar, e-bültenler, podcast'ler, YouTube kanalları ve içerik üreticisi işletmeleri için yükle. Ürün dikkattir; bu yüzden büyüme, kitle büyümesi artı o kitlenin nasıl paraya dönüştürüldüğü demektir ve bunun büyük kısmı başka üreticilerden gelir: çapraz tanıtım, öneriler ve konuk olma.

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

- Ana çağrı olarak bir abonelik formu ve geçmiş sayıların veya bölümlerin arşivi.
- `teardown.mjs dns <alan-adı>` çıktısında CNAME veya barındırıcı olarak bülten platformları (beehiiv, Substack, Ghost, Kit ve diğerleri) ve yayın akışı adreslerinde podcast barındırıcıları.
- Çoğu zaman bir medya kitiyle birlikte "Sponsor ol" veya "Reklam ver" sayfası.
- Aynı kitleye bağlı üyelik, ücretli abonelik, kurs veya ürün sayfaları.
- `teardown.mjs detect <alan-adı>` bunları birlikte medya veya içerik üreticisi olarak İngilizce kalıplarla işaretler; Türkçe sitede elle belirle.

## Burada büyümeyi ne sürükler

- **Diğer üreticiler ana kanaldır.** Çapraz tanıtımlar, bülten platformları içindeki öneriler, konukluklar ve ortak işler pek çok üreticinin kitle büyümesinin çoğunu getirir.
- **Ücretli abone edinimi.** Orijinal pakete göre pek çok bülten aboneyi reklamla, ücretli öneri ağlarıyla ve tavsiye programlarıyla satın alır, sonra sponsorluklarla geri kazanır.
- **Biçim ve sıklık.** Tutarlı bir biçim, başlık kalıbı ve yayın takvimi birikir; sıklıktaki değişiklikler çoğu zaman büyümeyle örtüşür.
- **Gelir karması.** Sponsorluk, ücretli abonelik, ürün ve ortaklık (affiliate) gelirinin her biri üreticiyi farklı büyüme taktiklerine iter.
- **Platform algoritmaları.** YouTube'da, TikTok'ta ve podcast'lerde tek bir patlayan içerik bütün eğriyi bir basamak yukarı taşıyabilir.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Zaman içinde abone veya kitle iddiaları | Ana sayfada, sponsor sayfasında ve medya kitinde `teardown.mjs hero <url>` ve arşiv kayıtları | Tarihli, kendi beyan ettikleri kitle büyüklüğü; "beyan" diye etiketle, her sıçrama `hamleler.csv`'de bir hamle olur |
| ★ Sponsorluk fiyat listesi | "Reklam ver" sayfası ve medya kiti, arşiv sürümleriyle (`history` TL'yi okumaz; fiyatı elle oku) | Fiyatlar, iddia ettikleri açılma oranları ve fiyatın kitleyle nasıl yükseldiği |
| Zaman içinde sponsorlar | Sayı arşivleri ve bölüm notları; her sponsoru ve tarihi listele | Onlara kimin ödediği ve reklam envanterinin ne kadar dolu olduğu |
| ★ Çapraz tanıtımlar ve öneriler | Kayıt sayfalarındaki ve profillerindeki öneri listeleri (orijinal pakete göre Substack ve beehiiv önerileri), "bunları da okuyorum" bölümleri, başka bültenlerdeki anılmalar | Hangi üreticilerle kitle değiştikleri; tarihli değişimler hamle olur |
| ★ Ücretli öneri ağları | Formdaki ve başkalarının formlarındaki kayıt sonrası "bunu da sevebilirsin" ekranı (orijinal paket beehiiv Boosts, SparkLoop ve Kit'in Creator Network'ünü sayar) | Öneriler üzerinden kişi başı abone satın alıp almadıkları veya başkalarına öneri satıp satmadıkları |
| Sponsorluk pazaryerleri | İçerik üreticisi sponsorluk pazaryerlerindeki ve bülten reklam ağlarındaki kayıtları | Herkese açık fiyatlar ve kitle iddiaları; çoğu zaman medya kitinden ayrıntılı |
| Tavsiye programı | Ödül kademeli tavsiye sayfaları ve arşivleri | Büyümenin ne kadarının okurların okur getirmesinden geldiği |
| Ücretli büyüme | `teardown.mjs sc-ads` ve abonelik odaklı reklamlar için reklam kütüphaneleri | Abone satın alıp almadıkları ve kullandıkları ücretsiz içerik (lead magnet) |
| İçerik sıklığı ve biçimi | Tarihli sayı veya bölüm arşivleri | Yayın ritmi ve biçim değişiklikleri |
| Patlayan içerik | YouTube, TikTok, X ve Instagram'dan çekimler (ScrapeCreators, orijinal pakete göre), her kanal kendi içinde sıralanır | Eğriyi bir basamak yukarı taşıyan içerikler |
| Konukluklar | Dökümlerden ve bölüm notlarından podcast konuk listeleri ve YouTube ortak işleri | Ödünç alınan kitleler ve ne zaman başladıkları |
| Ürün ve üyelik çıkışları | `teardown.mjs sitemap-growth <alan-adı>` ve fiyat sayfalarının arşiv kayıtları | Ücretli kademe, kurs veya topluluk ekledikleri tarih |
| Sosyal medya takipçi geçmişi | Profil sayfalarının arşiv kayıtları ve YouTube için Social Blade gibi herkese açık izleyiciler | Her platformda tarihli kitle büyümesi |
| ★ Podcast sıralamaları ve yorumları | Zaman içinde podcast liste sıraları ve yorum sayıları (Türkiye listeleri için ülke seçimine dikkat et) | Sıra hareketleri ve dinleyici büyümesinin göstergeleri |

## İçeriden bakmak

- **Abone ol:** onayla, kullanıcının gerçek kimliğiyle; 30 gün boyunca karşılama dizisini, her sayıyı, her sponsoru ve her ek satışı kaydet.
- **Ücretli kademe kaydını** son adıma kadar yürü ve dur; fiyatı, deneme süresini ve ödeme duvarının arkasında ne olduğunu not et.
- **Medya kitini** yalnız kullanıcı gerçekten sponsor olmaya açıksa iste; değilse herkese açık sponsor sayfasını kullan.
- **Sınırlar:** Tavsiye ödüllerini denemek için çok sayıda sahte adresle kaydolma; bu onların sayılarını şişirir ve çoğu tavsiye programının koşullarını çiğner. Yapmayı düşünmediğin bir çapraz tanıtımı teklif etme. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Sponsorluk açıklaması:** Ücretli iş birlikleri, sponsorlu içerik ve ortaklık bağlantıları açıkça reklam olarak belirtilmelidir; örtülü reklam yasaktır. Türkiye'de sosyal medya etkileyicileri için Reklam Kurulu'nun kuralları uygulanır: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`. İçerikte "Reklam" veya "Tanıtım" ibaresi gerekir; platformların kendi ücretli tanıtım etiketlerini (orijinal pakete göre YouTube'un ücretli tanıtım ve Instagram'ın ücretli iş birliği etiketi; güncel politikayı kontrol et) de kullan, ama bu etiket ve "#işbirliği" tek başına yetmez.
- **E-posta ve onay:** Bülten içinde sponsor reklamı veya tanıtım varsa ileti ticari ileti sayılabilir; ortak kayıt (co-registration) ve ücretli abone ediniminde onayın kime ve neye verildiği belirsizleşir. Sınır durumlarda onaylı ve İYS'ye kayıtlı listeye gönder: `references/iys-ticari-ileti.md`; abone verisi için `references/kvkk.md`.
- **Çekiliş ve hediye:** Kazananı kurayla belirlenen "abone ol, kazan" veya "takip et, beğen, etiketle" kurguları Milli Piyango İdaresi iznine tabidir; izinsiz sosyal medya çekilişlerine erişim engeli uygulanıyor ve nakit, altın veya döviz ödül verilemez: `references/cekilis-ve-kampanya.md` bölüm 5 ve 10.
- **Platform kuralları:** Podcast platformu politikaları ve bülten platformlarının satın alınmış veya kiralanmış listeleri ve izinsiz içe aktarılan kişileri yasaklayan kuralları.
- **Telif hakkı:** Klip, müzik veya başka bir üreticinin biçimini kelimesi kelimesine yeniden kullanmak telif ihlali olabilir; biçimden öğrenmek serbesttir, içerikten değil. Ayrıntı için hukukçu.
- **Yayın düzenlemesi:** Radyo, televizyon ve isteğe bağlı yayın hizmetlerini yalnız internetten sunan medya hizmet sağlayıcılar RTÜK'ten lisans almak zorundadır (`pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 17); bir markanın veya içerik üreticisinin kendi videolarının "yayın hizmeti" sayılıp sayılmadığı hâlâ açık. Ölçeklenen bir yayın modelini kopyalamadan önce hukukçuya danış. Açık sorular: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Diğer sektör soruları (düşük öncelik)".
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

| Taktik | Hangi skill'le |
|---|---|
| Kademe ödüllü okur tavsiye programı | `pazarlama:tavsiye-programi` |
| Benzer büyüklükteki üreticilerle çapraz tanıtım değişimi | `pazarlama:ortak-pazarlama` |
| Listeyi büyüten ücretsiz içerik (lead magnet) | `pazarlama:lead-miknatisi` |
| Kanal başına tutarlı başlık ve küçük resim formülü | `pazarlama:sosyal-medya`, `pazarlama:video` |
| Açık fiyat listesi ve kitle profili olan sponsor sayfası | `pazarlama:satis-destegi`, `pazarlama:metin-yazarligi` |
| Hedef kitlenin dinlediği programlara konuk olmak | `pazarlama:halkla-iliskiler` |
| Beklenti kuran ve yanıt alan karşılama dizisi | `pazarlama:eposta-akislari` |

## Sorulacak ölçütler

- **Abone büyüme hızı:** abonelikten çıkanlar düşüldükten sonra dönem başına net yeni abone.
- **Açılma ve tıklama oranları:** bültenlerde zaman içinde aynı yöntemle ölçülmüş. Orijinal pakete göre Apple Mail Gizlilik Koruması açılmaları şişirir; tıklama ve yanıtları da sor, medya kitlerindeki açılma oranlarını "beyan" say.
- **Abone edinme maliyeti:** ücretli büyümede yeni abone başına maliyet.
- **Abone başına gelir:** sponsorluk, ücretli abonelik ve ürün gelirinin kitleye oranı.
- **Sponsor doluluk oranı:** satılan reklam yeri payı.
- **Ücretliye geçiş oranı:** yükselten ücretsiz abone payı.
- **Bölüm veya sayı başına indirme ya da izlenme:** podcast ve videoda.

## Türkiye notu

- **Platform ağırlığı:** Türkiye'de içerik üreticileri için YouTube, Instagram ve TikTok ağırlıklı kanallardır; bülten ve podcast hedefin işinde ana kanal da olabilir, ikinci kanal veya derinleştirme aracı da. Hangisi olduğunu verilerle belirle. Hedefin kitlesini her platformda ayrı ayrı tarihle; bir platformdaki sıçramayı ötekine bağlamadan önce çapraz tanıtım izine bak.
- **Gelir modelleri:** Marka iş birlikleri (reklam etiketiyle), YouTube ve platform gelir paylaşımı, kanal üyelikleri, ücretli topluluklar, kurs ve eğitim satışı, ortaklık bağlantıları ve indirim kodları. Ücretli abonelik ve kurs satışında tüketici kuralları için `references/tuketici-ve-abonelik.md`; ödeme altyapısı için ör. iyzico, PayTR veya uygulama içi satın alma.
- **Nereye bakılır:** Kanal ve profil sayfalarının arşiv kayıtları, ajans ve iş birliği duyuruları, marka iş birliği gönderileri (reklam etiketiyle veya etiketsiz; etiketsizse risk notu yaz), Ekşi Sözlük başlıkları, podcast platformlarının Türkiye listeleri, kurs pazaryerlerindeki eğitmen sayfaları.
- **Tipik kanallar:** Kısa video, canlı yayın, diğer üreticilerle ortak içerik, podcast konukluğu, Telegram ve WhatsApp kanalları, bülten.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD, Birleşik Krallık, AB ve Kanada kuralları (onay ve tanıtım yönergeleri, ticari e-posta yasaları, platform kuralları, telif) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/media-creators.md) (İngilizce) ve o ülkedeki bir hukukçu.
