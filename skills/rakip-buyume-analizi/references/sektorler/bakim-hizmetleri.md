# Bakım Hizmetleri: Çözümleme Rehberi

Bu rehberi hedef insanlara bakım hizmeti veriyorsa yükle: yaşlı bakım ve huzurevleri, evde bakım, evde sağlık hizmeti, palyatif bakım, kreş ve gündüz bakımevleri ya da yerel hizmet olarak işletilen evde ders ve etüt merkezleri. Burada büyüme aileler ve yönlendiren kişiler üzerinden gelir. Alıcı çoğu zaman yetişkin bir evlat veya bir ebeveyndir; karar duygusal ve acildir; yönlendirme aracıları, hastaneler ve izin kayıtları kimin seçileceğini şekillendirir.

★ işaretli sinyaller bu sektörde en çok bilgi veren kanıtlardır (orijinal paketin işaretlemesi).

> **Türkiye'de düzenlenmiş alan.** Bakım hizmetleri, özellikle sağlıkla ve çocuklarla ilgili olanlar, izin, denetim ve tanıtım kuralları bakımından düzenlenmiş olabilir. Sağlık hizmeti boyutu olan işletmelerde [saglik.md](saglik.md) rehberindeki uyarılar da geçerlidir. Bir taktiği kopyalamadan önce `pazarlama:pazarlama-mevzuati` skill'ine bak (sağlık hizmetlerinin tanıtım kuralları: `references/sektorel-kisitlar.md` bölüm 5); konu orada yoksa bir hukukçuya danış. Bu rehber kesin hüküm vermez; hukuki tavsiye değildir.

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

- Ana çağrı olarak "Ziyaret planla", "Ücretsiz evde değerlendirme", "Uygunluğu sor" veya "Bekleme listesine katıl".
- Bakım düzeylerini (bağımsız yaşam, destekli yaşam, bellek bakımı), hizmet listelerini (refakat, kişisel bakım, hemşirelik) veya kreşlerde yaş gruplarını ve sınıfları gösteren lokasyon sayfaları.
- "Başlangıç fiyatı" veya "bizi arayın" diyen fiyat sayfaları ve ödeme seçeneklerini (özel sigorta, kurumsal anlaşmalar, kamu destekleri) anlatan sayfalar.
- Alt bilgide izin veya ruhsat beyanları.
- Çok sayıda yerel bölgesi olan franchise markalar (`/lokasyonlar/<şehir>`). `teardown.mjs detect <alan-adı>` ve `teardown.mjs site <alan-adı>` bunların çoğunu işaretler (`detect` kalıpları İngilizce; Türkçe sitede elle doğrula).

## Burada büyümeyi ne sürükler

- **Ödeyen taraf modeli böler.** Kamu veya sigorta tarafından karşılanan bakım hekim ve hastane yönlendirmesiyle büyür; cepten ödenen bakım (çoğu evde bakım ve özel huzurevi, kreşler) aileler, arama ve aracı platformlar üzerinden büyür. Hedefin hangi tarafta olduğunu önce belirle.
- **Yönlendirme aracıları ortada durur.** Bakım ve bakıcı bulma platformları ailelerin taleplerini toplayıp hizmet verenlere iletir, çoğu zaman bir ücret karşılığında. Hizmet verenin bunlara bağımlılığı hem bir maliyet hem bir risktir.
- **Asıl sınır doluluk ve kapasitedir.** Huzurevi yatak doldurarak, evde bakım bakıcı işe alarak, kreş izinli kontenjan ve personel oranıyla büyür. İşe alım ve kapasite sinyalleri eğriyi çoğu zaman pazarlamadan daha iyi açıklar.
- **Kararı yorumlar ve denetimler taşır.** Aileler aramadan önce yorumları ve varsa resmî denetim bilgisini okur.
- **Yerel yoğunluk önemlidir.** Franchise ve zincirler bölge bölge büyür; yerel hastane, hekim ve okullarla kurulan yönlendirme ilişkileri zamanla birikir.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Resmî izin ve denetim bilgisi | İlgili kamu kurumunun herkese açık sorgu sayfası varsa oradan; ABD'de CMS Care Compare ve eyalet izin sorguları (yalnız ABD) | Ailelerin ilk gördüğü resmî bilgiler: izin durumu, kapasite, denetim sonuçları |
| ★ İzin kayıtları | Kurumun izin listesi veya ilanları; Ticaret Sicili Gazetesi'nde yeni şube ve şirket ilanları | Yeni lokasyonlar ve kapasite, `hamleler.csv`'de tarihli hamle olarak |
| Lokasyon ve bölge sayısı | Lokasyonlar sayfasının Wayback kayıtları; `teardown.mjs sitemap-growth <alan-adı>` | Genişleme hızı ve devralmalar |
| Aracı platform varlığı | Bakım ve bakıcı bulma platformlarındaki profiller, kreş arama siteleri | Aracılara bağımlılık ve ailelerin onları nerede bulduğu |
| Bakıma özgü yorumlar | Google Haritalar (resmî Places API veya elle okuma), Şikayetvar, aracı platform yorumları | Lokasyon başına yorum hızı; ani artışlar kampanyadır |
| ★ Bakıcı ve personel alımı | Kariyer sayfası ve iş ilanı siteleri, lokasyona göre | Kapasite büyümesi ve darboğazın işe alım olup olmadığı |
| Fiyat ve ödeme sayfaları | Fiyat sayfalarında `teardown.mjs history <url>` (TL fiyatı okumaz, arşivi elle aç); ödeme seçeneği sayfalarının Wayback kayıtları | Fiyat değişiklikleri ve yeni ödeme seçeneklerinin ne zaman eklendiği |
| Yönlendirme ortağı programları | Hastaneler, hekimler, taburcu planlamacıları veya okullar için hazırlanmış sayfalar | Profesyonel yönlendirme motorları |
| Karar veren aileye yönelik içerik | Bakımın nasıl ödeneceği, kreş seçimi, uyarı işaretleri rehberleri; `teardown.mjs sitemap-growth <alan-adı>` | Arama motorları ve ne zaman başladığı |
| Ücretli arama ve sosyal medya | `teardown.mjs sc-ads <ad> --domain <alan-adı>` ve reklam kütüphaneleri | Hangi bakım düzeyleri ve lokasyonları doldurmak için para ödedikleri |
| Ziyaret ve açık gün etkinlikleri | Etkinlik sayfaları ve sosyal medya paylaşımları | Ana dönüşüm anları ve sıklığı |
| Çağrı takibi | `teardown.mjs phones <url>` | Hangi kanalları ayrı izledikleri |

## İçeriden bakmak

- **İhtiyacın olmayan ziyaret veya değerlendirme randevusu alma.** Bir huzurevi ziyareti veya evde değerlendirme bir yöneticinin ya da hemşirenin zamanını alır. Yalnız kullanıcı kendi ailesi için bakıma gerçekten ihtiyaç duyuyorsa randevu al.
- **Araştırma için aracı platformlara talep gönderme.** Tek bir talep birçok hizmet verene iletilir ve kullanıcıya çok sayıda arama gelir.
- Onayla ve gerçek bir ihtiyaç varsa: kullanıcının gerçek adıyla ziyaret ayarla veya bilgi iste; yanıt süresini, takip sıklığını, sorulan soruları, fiyat şeffaflığını ve kapora veya giriş tekliflerini kaydet.
- Başka birinin sağlık, yaş veya aile bilgisini asla paylaşma. Sakinlerin veya çocukların fotoğrafını asla çekme. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Yönlendirme karşılığı ödeme:** Hasta veya bakım alanı yönlendirmesi karşılığında ödeme yapmak, sağlık hizmetlerinde ciddi hukuki risk taşıyabilir. Sağlık turizmi aracıları da sağlık tanıtım kurallarına (hastayı belirli bir hekime veya kuruluşa yönlendirme yasağı) tabidir; eczanelerde reçete yönlendirmesi için iş birliği yasaktır (`pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 5 ve 12). Hasta başına komisyonun ve yaşlı ve evde bakımda yönlendirme ödemesinin durumu hâlâ açık; bu modeli kurmadan veya kopyalamadan önce bir hukukçuya danış. Açık sorular: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Düzenlenmiş sektörlerde reklam".
- **İzin ve ünvan:** İzin almamış bir işletmenin kendini izin gerektiren bir ünvanla ("huzurevi", "kreş", "evde sağlık hizmeti" gibi) tanıtması sorun yaratabilir. Açılış izni olmadan hizmete başlayan sosyal hizmet kuruluşu (huzurevi, kreş gibi) kapatılır (`pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 15). Hedefin kullandığı ünvanı kendin kullanmadan önce gerekli izni teyit et. Açık sorular: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Düzenlenmiş sektörlerde reklam".
- **Sağlık verisi ve gizlilik:** Sağlık bilgisi KVKK'da özel nitelikli kişisel veri sayılabilir; reklam piksellerine bu tür veri gitmemeli. Çocukların fotoğrafları ve hikâyeleri ebeveyn izni ister. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`.
- **Yorumlar:** Aileler çoğu zaman bakım alan kişi adına yorum yazar. İndirim karşılığında yorum isteme ve satın alma doğrulaması olmayan yorumları reklamda kullanma: `references/reklam-ve-etkileyici.md` (yorum ve puan kuralları).
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

| Taktik | Hangi skill'le |
|---|---|
| Karar veren aileler için rehberler (bakımın nasıl ödeneceği, bakım seçimi) | `pazarlama:icerik-stratejisi`, `pazarlama:lead-miknatisi` |
| İzin bilgisi ve gerçek personelle lokasyon sayfaları | `pazarlama:programatik-seo`, `pazarlama:yapisal-veri` |
| Takipli ziyaret ve açık gün programı | `pazarlama:etkinlikler`, `pazarlama:eposta-akislari` |
| Profesyonel yönlendirme ortağı programı (ödemesiz; hukukçu onayıyla) | `pazarlama:ortak-pazarlama`, `pazarlama:satis-destegi` |
| Taşınma veya kayıttan sonra ailelere yorum programı | `pazarlama:tavsiye-programi` |
| Dolu lokasyonlar için bekleme listesi ve kapasite mesajı | `pazarlama:donusum-optimizasyonu`, `pazarlama:metin-yazarligi` |
| Bakıcı alımını bir pazarlama kanalı olarak yürütmek | `pazarlama:reklam-yonetimi`, `pazarlama:sosyal-medya` |

## Sorulacak ölçütler

- **Doluluk veya kayıt oranı:** dolu oda, hizmet verilen müşteri veya dolu kontenjan, lokasyona göre.
- **Talepten ziyarete veya değerlendirmeye oran** ve **ziyaretten taşınmaya veya kayda oran.**
- **Yeni sakin veya müşteri başına maliyet:** kanala göre, aracı ücretleri dâhil.
- **Yönlendirme kaynağı dağılımı:** aileler, aracı platformlar, hastaneler ve hekimler, arama.
- **Kalış veya hizmet süresi:** sakin, müşteri veya çocuk başına ay.
- **Bakıcı alımı ve devir hızı:** evde bakımda kapasiteyi belirleyen sınır.

## Türkiye notu

- **Resmî kaynaklar:** Türkiye'de huzurevleri, bakım merkezleri, evde sağlık hizmetleri ve kreşler gibi hizmetler farklı kamu kurumlarının izin ve denetimine tabi olabilir. Hedefin hangi kurumdan izinli olduğunu ve o kurumun herkese açık bir liste yayımlayıp yayımlamadığını resmî sitesinden kontrol et; bu çalışmada tek tek doğrulanmadı.
- **Nereye bakılır:** Google Haritalar yorumları, Şikayetvar marka sayfası, bakıcı ve hizmet bulma platformlarındaki profiller, iş ilanı sitelerindeki bakıcı ve hemşire ilanları (kapasite sinyali), mahalle ve veli grupları (yalnız herkese açık olanlar; kişileri kaydetme).
- **Tipik kanallar:** Google araması ve Haritalar, tavsiye ve ağızdan ağıza, Instagram, WhatsApp ile gelen talepler; kreşlerde okul açılışı ve kayıt dönemleri belirgin bir mevsimsellik yaratır.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD kuralları (kamu sağlık programlarında yönlendirme yasağı, eyalet aracı kuralları, sağlık gizliliği) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/care-services.md) (İngilizce) ve o ülkedeki bir hukukçu.
