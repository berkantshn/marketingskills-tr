# Yerel ve Ev Hizmetleri: Çözümleme Rehberi

Bu rehberi hedef müşterinin adresinde veya yerel bir ofiste verilen bir hizmet satıyorsa yükle: tesisat, kombi ve klima servisi, elektrik, çatı ve yalıtım, temizlik, ilaçlama, bahçe bakımı, nakliye, kapı ve kepenk, çok şubeli franchise zincirleri. Burada büyüme telefonda ve haritada kazanılır. Talebin çoğu acil ve yereldir; bu yüzden telefona hızlı cevap, yorum sayısı ve Google'ın yerel sonuçları markadan daha önemlidir.

Hedef bir franchise zinciriyse [franchise.md](franchise.md), bir hizmet pazaryeriyse [pazaryerleri.md](pazaryerleri.md) rehberini de yükle.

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

- Üst bilgide telefon numarası, çoğu zaman "7/24" veya "aynı gün servis" ifadesiyle; mobilde tıkla-ara düğmeleri ve WhatsApp düğmesi.
- İl, ilçe ve hizmet bölgesi sayfaları (`/bolgeler/<ilce>`, `/hizmet-bolgeleri/`, `/<hizmet>-<ilce>`); genelde `teardown.mjs site <alan-adı>` ile bulunur.
- Saha servis yazılımlarının randevu veya keşif bileşenleri ve yorum bileşenleri: `teardown.mjs stack <alan-adı>` orijinal paketin imza listesindeki (ABD'de yaygın) araçları yakalar; Türkiye'de yaygın araçlar listede olmayabilir.
- Çağrı takibi betikleri: `teardown.mjs phones <url>`.
- Taksit ve finansman rozetleri, "bakım anlaşması" veya "yıllık bakım paketi" sayfaları.
- Franchise sinyalleri: `/franchise` veya "Bayimiz olun" sayfaları, şube bulucu, şube başına alt sayfalar veya alt alan adları. `teardown.mjs detect <alan-adı>` bunların çoğunu İngilizce kalıplarla işaretler; Türkçe sitede sektörü elle belirle.

## Burada büyümeyi ne sürükler

- **Dönüşüm aramadır.** Gelirin çoğu bir telefon veya WhatsApp mesajıyla başlar; bu yüzden bir şirketin kanal karması analiz aracında değil, çağrı takibi kurulumunda görünür.
- **Sayfanın üstü Google'ındır.** Harita sonuçları (yerel paket), İşletme Profili yorumları ve arama reklamları "[hizmet] yakınımda" aramalarında tıklamaların çoğunu alır. Yorum sayısı, tazeliği ve yanıtları bir büyüme kaldıracıdır, gösteriş ölçüsü değil.
- **Ortalama iş tutarı oyun planını belirler.** Düşük tutarlı tekrarlayan işler (temizlik, ilaçlama) bakım anlaşmaları ve güzergâh yoğunluğuyla büyür. Yüksek tutarlı işler (çatı, kombi değişimi, yalıtım) taksit, yerinde keşif ve satış, mevsimsel veya hava olayına bağlı dalgalarla büyür.
- **Satın almalar hikâyeyi değiştirir.** Orijinal pakete göre özel sermaye platformları yerel markaları satın alır, eski adları korur ve pazarlamayı merkezileştirir. Şube sayısındaki ani bir sıçrama veya yeni marka çoğu zaman organik büyüme değil, satın almadır.
- **Hizmet pazaryerleri hem vergi hem sinyaldir.** Hizmet pazaryerlerinde ve ilan sitelerinde yoğun varlık, kendi kanallarının henüz yetmediğini gösterir.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| Arama ve harita reklamları | Her pazarda "[hizmet] [ilçe]" araması, elle veya bir arama sonucu API'siyle | Google'da aday başına mı, tıklama başına mı ödedikleri ve hangi ilçelerde. Orijinal paket ABD'deki Yerel Hizmet Reklamları'nı (Local Services Ads) ve "Google Verified" rozetini anlatır; bu ürünün Türkiye'de sunulup sunulmadığını Google'ın güncel resmî sayfasından kontrol et |
| Lokasyon başına İşletme Profili yorumları | Resmî Places API veya aylık elle okuma | Yorum hızı ve yanıt oranı; bir sıçrama yorum kampanyasıdır, `hamleler.csv`'de bir hamle olur |
| ★ Çağrı takibi numara değişimi | `teardown.mjs phones <url>`, sonra UTM test adreslerini tarayıcıda aç | Hangi kanalları ayrı izledikleri ve kullandıkları araç; `stack`'teki ilk görülme tarihi bir hamle olur |
| Hizmet bölgesi sayfalarının yayılması | `teardown.mjs sitemap-growth <alan-adı>` | İlçe sayfalarının ne zaman çıktığı ve ne hızla ölçeklendiği; her dalga bir hamle |
| İlçe sayfası kalitesi | Üç-beş ilçe sayfasını oku | Gerçek yerel kanıt (ustalar, yapılan işler, fotoğraflar) mı, yalnız ilçe adı değiştirilmiş kopya mı |
| ★ Zaman içinde şube sayısı | Şube bulucunun veya franchise haritasının Wayback kayıtları | Genişleme hızı ve satın alma dalgaları; her sıçramayı tarihli hamle yap |
| Satın almalar ve yeni markalar | Basın duyuruları, "artık … ailesinin parçası" alt bilgileri, Ticaret Sicili Gazetesi ilanları, ana şirketle ortak `teardown.mjs dns` posta ve doğrulama kayıtları | Ana şirket sahipliği ve merkezileşmiş pazarlama |
| Hizmet pazaryeri varlığı | Hizmet pazaryerleri ve ilan sitelerindeki işletme sayfaları | Ücretli aday bağımlılığı ve yorumların platformlara dağılımı |
| Taksit ve bakım anlaşması teklifleri | Fiyat, taksit ve bakım paketi sayfaları; arşiv kayıtları elle (`history` TL fiyatları okumaz) | İş tutarı stratejisi ve tekrarlayan gelir atağı; değişiklikler hamledir |
| ★ Mevsim ve hava olayı dalgaları | Reklam kütüphanesi başlangıç tarihleri, `hero` banner değişiklikleri, olay başına açılış sayfaları (dolu, don, sıcak hava dalgası, sel) | Talep sıçramalarına ne hızla tepki verdikleri |
| Saha servis ve randevu araçları | `teardown.mjs stack <alan-adı>` | Çevrim içi randevu mu, yalnız telefon mu; mesai dışında adayı nasıl yakaladıkları |
| Araç giydirme, tabela, el ilanı | Sosyal medya gönderileri ve iş fotoğrafları | Ölçülemeyen ama görülebilen çevrim dışı kanallar |
| Usta ve pazarlama işe alımı | Kariyer sayfası ve iş ilanı siteleri | Kısıtın kapasite mi, talep mi olduğu |
| ★ Yetki ve belge kayıtları | Markaların yetkili servis listeleri; ABD'de eyalet yüklenici lisans sorgulamaları (yalnız ABD) | Yetkili servis olma tarihleri ve yeni hizmet kolları (ör. kombiye klima, güneş paneli eklemek) |

## İçeriden bakmak

- **Yalnız kullanıcı hizmeti gerçekten satın alacaksa iletişime geç.** Sahte bir keşif veya randevu talebi küçük bir işletmeye gerçek para kaybettirir: ustanın zamanı, araç gidişi, kaybedilen bir randevu. Kullanıcı gerçek bir müşteri değilse herkese açık sinyallerle kal.
- Kullanıcı gerçek bir müşteriyse (ör. kendi adresinde hizmete ihtiyacı varsa), onayla: izlenen numarayı ara; ne kadar hızlı açtıklarını, karşılamayı ve randevu akışını kaydet. Çevrim içi formu veya WhatsApp'ı kullan ve dönüşü arama, SMS ve mesajla zamanla.
- Takibi kaydet: keşif ve teklifin iletilmesi, taksit önerisi, bakım anlaşması önerisi, işten sonra yorum isteği.
- Görüşmeyi karşı tarafın izni olmadan kaydetme; not al. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Google İşletme Profili kuralları:** Orijinal pakete göre Google anahtar kelime doldurulmuş işletme adlarını, sahte adresleri ve hizmet konumu olarak sanal ofisleri yasaklar. Rakibin doldurulmuş adını kopyalamak profilin askıya alınması riskini taşır; güncel resmî yönergeleri kontrol et.
- **Yorumlar:** Sahte yorum, yorum satın alma ve olumsuz yorumu gizleme yok; orijinal pakete göre Google yalnız memnun müşterilerden seçerek yorum istemeyi de yasaklar. Kısayolları değil, yorum isteme sıklığını kopyala: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (tüketici yorumları).
- **İzin, yetki ve belge:** Bazı işler (ör. elektrik, doğalgaz tesisatı, yetkili servis) belge veya yetki ister; "yetkili", "garantili", "belgeli" iddiaları gerçeğe dayanmalıdır. Hangi işin hangi belgeyi gerektirdiği mevzuat skill'inde işlenmiyor; ilgili kurumlardan ve hukukçudan kontrol et.
- **Taksit ve finansman reklamı:** Taksit tutarı verilen reklamda toplam fiyat ve taksit sayısı da gösterilir: `references/reklam-ve-etkileyici.md` (fiyat bilgisi içeren reklamlar). Kredi aracılığı içeren kurgular için [finans.md](finans.md).
- **Arama ve SMS:** Tanıtım amaçlı arama ve SMS önceden onay ve İYS kaydı ister; her tanıtım iletisi için onay almak güvenli yoldur: `references/iys-ticari-ileti.md`.
- **Kapıda ve iş yeri dışında satış:** Ev ziyaretinde imzalanan sözleşmelerde tüketicinin özel hakları vardır. İş yeri dışında kurulan sözleşmeler (stant, kapıdan satış, tanıtım gezisi) mevzuatta tanımlıdır ve bu yolla satış Bakanlık yetkilendirmesine bağlıdır (`pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 17); cayma ve bilgilendirme ayrıntıları hâlâ açık. Kopyalamadan önce hukukçu (`references/tuketici-ve-abonelik.md` genel tüketici kuralları için). Açık sorular: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Diğer sektör soruları (düşük öncelik)".
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

| Taktik | Hangi skill'le |
|---|---|
| Gerçek yerel kanıtla ilçe ve hizmet sayfası ailesi | `pazarlama:programatik-seo`, `pazarlama:site-mimarisi` |
| Her işten sonra yorum isteme akışı ve yanıtlar | `pazarlama:tavsiye-programi`, `pazarlama:sms-ve-whatsapp` |
| Kanal başına çağrı takibi ve çevrim dışı dönüşüm aktarımı | `pazarlama:donusum-takibi`, `pazarlama:atif-modeli` |
| Bakım anlaşması veya yıllık bakım paketi teklifi | `pazarlama:teklif-tasarimi`, `pazarlama:fiyatlandirma` |
| Yüksek tutarlı iş sayfalarında taksit mesajı | `pazarlama:donusum-optimizasyonu`, `pazarlama:metin-yazarligi` |
| Mevsim ve hava olayı açılış sayfaları ve reklamları | `pazarlama:reklam-yonetimi`, `pazarlama:reklam-kreatifi` |
| Her lokasyon sayfasında yerel yapısal veri | `pazarlama:yapisal-veri` |

## Sorulacak ölçütler

- **Randevu başına maliyet:** pazarlama harcamasının aday sayısına değil, gerçekten planlanan işe oranı.
- **Randevuya dönüşme oranı:** planlanmış işe dönüşen arama, mesaj ve formların payı.
- **Geri dönüş hızı:** talepten ilk insan temasına kadar geçen dakika.
- **Ortalama iş tutarı ve kapanış oranı:** hizmet koluna ve kanala göre.
- **Yorum hızı:** lokasyon başına aylık yeni yorum ve yanıt oranı.
- **Bakım anlaşması bağlanma oranı:** tekrarlayan pakette olan müşteri payı.
- **Usta başına gelir:** büyümeyi kapasitenin mi talebin mi sınırladığını gösterir.

## Türkiye notu

- **Nereye bakılır:** Google İşletme Profili ve Haritalar yorumları, hizmet pazaryerleri (ör. Armut) ve ilan sitelerindeki işletme sayfaları, Şikayetvar marka sayfası, markaların yetkili servis listeleri, Instagram ve WhatsApp İşletme profilleri (`pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md`).
- **WhatsApp ağırlığı:** Türkiye'de birçok yerel işletmede talep telefon kadar WhatsApp'tan gelir. Sitedeki WhatsApp düğmesini, otomatik karşılama mesajını ve yanıt hızını kaydet; çağrı takibinde WhatsApp tıklamalarının ayrı ölçülüp ölçülmediğine bak.
- **Mevsimler:** Kombi bakımı ve tesisat sonbahar-kışta, klima ve ilaçlama ilkbahar-yazda yoğunlaşır; bir sıçramayı mevsimden ayırmadan hamleye bağlama (bkz. [../zaman-cizelgesi-analizi.md](../zaman-cizelgesi-analizi.md)).
- **Tipik kanallar:** Arama ve harita, hizmet pazaryerleri, WhatsApp, Instagram'da önce-sonra iş paylaşımları, site ve apartman yönetimleriyle ilişkiler, araç giydirme ve el ilanı.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD kuralları (Yerel Hizmet Reklamları doğrulaması, sahte yorum kuralı, eyalet lisans ve reklam kuralları, finansman reklamı, arama ve SMS onay kuralları) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/local-services.md) (İngilizce) ve o ülkedeki bir hukukçu.
