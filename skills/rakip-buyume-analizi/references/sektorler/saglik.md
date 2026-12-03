# Sağlık: Çözümleme Rehberi

Bu rehberi hedef bir klinik, muayenehane, ağız ve diş sağlığı merkezi, dermatoloji veya estetik merkezi, tele-sağlık ya da dijital sağlık şirketi veya bir tıbbi cihaz ya da ilaç markasıysa yükle. Burada büyüme güvenden, ödeme yapan kurumdan ve düzenlemeden geçer. İzleme kısıtlıdır, reklam iddiaları denetlenir ve hasta yolculuğu çoğu zaman bir yönlendirmeyi, bir ödeyiciyi veya bir reçete yazanı içerir.

★ işaretli sinyaller bu sektörde en çok bilgi veren kanıtlardır (orijinal paketin işaretlemesi).

> **Türkiye'de düzenlenmiş alan.** Türkiye'de sağlık hizmetlerinin, ilaçların, tıbbi cihazların ve sağlık beyanlı ürünlerin tanıtımı ve reklamı ciddi biçimde kısıtlanmıştır; kurallar hizmetin ve ürünün türüne göre değişir ve ilgili kurumlar (ör. Sağlık Bakanlığı, Türkiye İlaç ve Tıbbi Cihaz Kurumu) tarafından belirlenir. Rakibin reklamlarını, öncesi-sonrası paylaşımlarını veya içerik üreticisi iş birliklerini "biz de yapalım" diye okuma: rakip kurallara aykırı davranıyor olabilir. Her taktikten önce `pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` kurallarına bak (sağlık hizmetleri bölüm 5, ilaç ve sağlık beyanı bölüm 6, takviye edici gıda bölüm 7); orada olmayan ürün kuralları (ör. tıbbi cihaz) için bir hukukçuya danış. Bu rehber kesin hüküm vermez; hukuki tavsiye değildir. Açık sorular: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Düzenlenmiş sektörlerde reklam".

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

- Randevu platformlarının bileşenleri ve ana çağrı olarak "randevu al" (orijinal paket ABD'deki Zocdoc, NexHealth, Solutionreach, Jane, Healthie'yi sayar; Türkiye'de doktor ve randevu platformları).
- Anlaşmalı kurum sayfaları ("anlaşmalı olduğumuz sigortalar"), uzmanlık bilgileriyle hekim sayfaları ve klinik başına lokasyon sayfaları.
- Tele-sağlık kalıpları: fiyattan önce bir ön değerlendirme testi, "uzman hekim tarafından değerlendirilir" gibi ifadeler, hizmet verilen bölge listeleri ve abonelik fiyatları.
- İlaç ve tıbbi cihaz kalıpları: "Önemli Güvenlilik Bilgisi" blokları, "Endikasyon" bölümleri, sağlık meslek mensubu ile hasta sitesi ayrımı (`/hcp`, `hcp.` alt alan adları; `teardown.mjs subdomains` ile bulunur).
- Onay odaklı analitik: sunucu tarafı etiketleme, giriş yapılmış veya ön değerlendirme sayfalarında az ya da hiç reklam pikseli. `teardown.mjs detect <alan-adı>` ve `teardown.mjs stack <alan-adı>` bunu gösterir.

## Burada büyümeyi ne sürükler

- **Kimin karar verdiği değişir.** Kliniklerde hasta seçer. İleri uzmanlıklarda yönlendiren hekim seçer. İlaçta reçete yazan ve geri ödeme yapan kurum seçer. Kanallarını yargılamadan önce hedefin kime pazarlama yaptığını bul.
- **Ödeme modeli ve fiyat talebi şekillendirir.** Cepten ödenen hizmetler (estetik, tele-sağlık, estetik diş hekimliği) e-ticaret gibi pazarlama yapar. Anlaşmalı kurumlarla çalışanlar kurum listeleri, yönlendirmeler ve yerel aramayla büyür.
- **Güven sinyalleri dönüştürür.** Hekim uzmanlıkları, yorumlar, izin verildiği yerde öncesi-sonrası galerileri ve hekimlerin yazdığı veya gözden geçirdiği hastalık içerikleri.
- **İzleme kısıtlıdır.** Sağlık verisi hassastır; birçok sağlık kuruluşu reklam piksellerini kaldırır veya sınırlar, reklam platformları da sağlıkla ilgili alt huni dönüşüm olaylarını kısıtlayabilir (orijinal paket ABD'deki düzenleyici yönergeleri ve Meta'nın sağlık reklamverenlerine getirdiği sınırları anlatır). Eksik piksel veya eksik satın alma olayı, ücretli reklam yokluğu değil uyum tercihi olabilir.
- **Tele-sağlık, klinik bir kapısı olan doğrudan satış gibi büyür:** ücretli sosyal medya, içerik üreticileri, testler ve abonelikler; hekim izni ve reçete kurallarıyla sınırlı.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| Zaman içinde lokasyon ve hekim sayısı | Lokasyon ve hekim dizini sayfalarının Wayback kayıtları | Genişleme hızı ve devralmalar; her dalga `hamleler.csv`'de bir hamle olur |
| Hastalık ve tedavi sayfası kütüphanesi | `teardown.mjs site` ve `sitemap-growth` | SEO motorları; her ailenin ne zaman açıldığı |
| ★ Tıbbi gözden geçiren künyeleri | Hastalık sayfalarında "hekim tarafından gözden geçirildi" ifadesi ve yazar uzmanlıkları | Sağlık aramalarında güvenilirliği nasıl kurdukları |
| Lokasyon başına yorumlar | Resmî Places API veya elle okuma; doktor ve randevu platformlarındaki profiller | Yorum hızı; sıçramalar yorum kampanyalarıdır |
| Anlaşmalı kurum ve dizin listeleri | Anlaşmalı kurum sayfaları, doktor platformları ve sigorta şirketlerinin anlaşmalı kurum listeleri | Hangi ağlarda oldukları ve hastaların onları nerede bulduğu |
| ★ Piksel kaldırma veya onay değişiklikleri | Zaman içinde `teardown.mjs stack <alan-adı>` | İzlemeyi ne zaman değiştirdikleri; raporlanan ücretli performanstaki bir düşüşü açıklayabilir |
| Reklam kütüphanesi varlığı ve iddialar | `teardown.mjs ads` ve `sc-ads`; Meta ve Google kütüphaneleri | Hangi tedavilerin reklamını yaptıkları ve iddialarını nasıl ifade ettikleri. Rakibin reklamı kurallara uygun olmayabilir; kopyalanacak model sayma |
| Ön değerlendirme testi akışı | Herkese açık testi sağlık verisi girme noktasına kadar yürü | Segmentasyon, eleme ve fiyatın ne zaman gösterildiği |
| Hizmet bölgesi değişiklikleri | "Hizmet verdiğimiz bölgeler" sayfasının Wayback kayıtları | Genişleme; her yeni bölge bir hamledir |
| Etkileyici ve içerik üreticisi içeriği | Sosyal medyada marka adı ve "reklam", "iş birliği" etiketleri | Tele-sağlık ve estetik içerik üreticisi programları |
| Klinik araştırmalar ve onaylar | ClinicalTrials.gov, ilgili kurumların duyuruları, basın bültenleri | Tıbbi cihaz ve ilaçta ürün hattı ve lansman zamanlaması |
| ★ Hekim kayıtları | ABD'de NPPES NPI kayıt sistemi (yalnız ABD); Türkiye'de kurumun kendi hekim sayfaları ve doktor platformları (resmî bir herkese açık sorgu varsa onu kullan) | Kuruma bağlı hekimler; hekim sayısı iddialarının ve yeni lokasyon alımlarının sağlaması |
| Bölgesel izin | ABD'de eyalet tıp kurulu sorguları (yalnız ABD); Türkiye'de sağlık kuruluşu ruhsat ve izin bilgisi için ilgili kurumun sorgu sayfası (varsa) | Gerçekte hangi bölgelerde hizmet verebildikleri |
| ★ Hekimlere yapılan ödemeler | ABD'de CMS Open Payments (yalnız ABD) | Bir ilaç veya cihaz şirketinin konuşmacılık ve danışmanlık için hangi hekimlere ödediği |

## İçeriden bakmak

- **Gitmeyeceğin randevuyu asla alma.** Gelmeyen hasta bir muayenehanenin gerçek bir yerini harcar ve gerçek bir hastayı engelleyebilir. Yalnız kullanıcı gerçekten hizmet istiyorsa randevu al.
- **Gerçek veya sahte sağlık bilgisi asla girme.** Ön değerlendirme testlerini sağlık sorularından önce durdur veya kişisel sağlık verisi gerektirmeyen soruları kullan. Hasta kaydı oluşturma.
- Onayla şunlar uygundur: herkese açık fiyatları okumak, kullanıcının gerçek adıyla resepsiyonu arayıp fiyat, anlaşmalı kurum ve uygunluk sormak, yanıt hızını ve randevu akışını kaydetmek.
- Tele-sağlıkta huniyi ödeme adımına veya tıbbi ön değerlendirmeye kadar yürü ve dur. Fiyatların, planların ve abonelik şartlarının ekran görüntüsünü al. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Sağlık verisi ve izleme:** Sağlık bilgisi KVKK'da özel nitelikli kişisel veridir; pazarlamada yalnız açık rızayla ve sektör mevzuatı izin veriyorsa işlenir, sektör mevzuatı tanıtımı yasaklıyorsa açık rıza da dayanak olmaz. Hasta bilgisinin reklam piksellerine gitmesi ciddi risk taşır; rakibin izleme kurulumunu kopyalamak ihlal yaratabilir (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md` bölüm 11). Sağlık kategorisine dayalı hedefleme ve pikselden sağlık bilgisi çıkarımı hâlâ açık; hukukçuya danış.
- **Sağlık hizmeti, ilaç ve cihaz reklamı:** Yukarıdaki uyarıya bak. Hangi hizmetin veya ürünün tanıtılabileceği, kime ve hangi dille, ayrı kurallara bağlıdır; reçeteli ilaçların halka tanıtımı ve sağlık beyanları özellikle sınırlıdır.
- **İddiaların kanıtlanması:** Sağlık iddiaları bilimsel kanıt ister; öncesi-sonrası iddiaları tipik sonuç bağlamı ister: `references/reklam-ve-etkileyici.md`.
- **Platform politikaları:** Orijinal pakete göre Google'ın sağlık ve ilaç politikası bazı kategoriler (çevrim içi eczaneler, bağımlılık hizmetleri) için sertifika ister; Meta hedeflemeyi ve kişisel sağlık varsayımı içeren ifadeleri ("... ile mi mücadele ediyorsunuz?") kısıtlar. Güncel resmî politika sayfasını kontrol et.
- **Yorumlar ve hasta hikâyeleri:** Hasta yorumu ve fotoğrafı ayrı izin ister; sağlık hizmetlerinde teşekkür ve memnuniyet paylaşımları ile hasta görselleri ayrıca kısıtlıdır (`references/sektorel-kisitlar.md` bölüm 5); satın alma doğrulaması olmayan yorumlar reklamda kullanılamaz (`references/reklam-ve-etkileyici.md`, yorum ve puan kuralları).
- **Yönlendirme karşılığı ödeme:** Hekim veya kurum yönlendirmesi karşılığında ödeme veya hediye ciddi hukuki risk taşır; hastayı belirli bir hekime veya kuruluşa yönlendiren tanıtım da kısıtlıdır (`references/sektorel-kisitlar.md` bölüm 5). Hukukçu onayı olmadan kurma.
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

Her taktikten önce düzenleme kontrolü ilk adımdır (bkz. [../taktik-yonlendirme.md](../taktik-yonlendirme.md)).

| Taktik | Hangi skill'le |
|---|---|
| Hekimin gözden geçirdiği hastalık ve tedavi sayfası kütüphanesi (bilgilendirici, reklam dili olmadan) | `pazarlama:icerik-stratejisi`, `pazarlama:programatik-seo` |
| Yapısal veriyle hekim ve lokasyon sayfaları | `pazarlama:yapisal-veri`, `pazarlama:site-mimarisi` |
| Platform ve mevzuat kuralları içinde ziyaret sonrası yorum programı | `pazarlama:tavsiye-programi` |
| Segmentleyen ve fiyatı gösteren ön değerlendirme testi (sağlık verisi toplamadan veya hukukçu onayıyla) | `pazarlama:lead-miknatisi`, `pazarlama:donusum-optimizasyonu` |
| İddiaları kanıtlanmış, uyumlu reklam kreatifi | `pazarlama:reklam-kreatifi`, `pazarlama:reklam-yonetimi` |
| Sunucu tarafı, onaya duyarlı dönüşüm takibi | `pazarlama:donusum-takibi`, `pazarlama:analitik` |
| Yönlendiren hekimlerle ilişki (yönlendirmeye bağlı ödeme veya hediye olmadan; hukukçu onayıyla) | `pazarlama:ortak-pazarlama`, `pazarlama:satis-destegi` |

## Sorulacak ölçütler

- **Randevu başına maliyet:** harcamanın form doldurmaya değil, gerçekleşen randevuya oranı.
- **Gelme oranı:** alınan randevuların gerçekleşen payı.
- **Yeni hasta hacmi:** lokasyon başına aylık.
- **Hasta yaşam boyu değeri:** ziyaret veya abonelik ayı çarpı marj.
- **Yönlendirme payı:** yönlendiren hekimden gelen ve kendi başvuran hastalar.
- **Ön değerlendirme tamamlama oranı:** tele-sağlıkta testin başlangıcından ücretli görüşmeye.
- **Elde tutma:** tele-sağlıkta abonelik kaybı, muayenehanelerde kontrol randevusuna dönüş oranı.

## Türkiye notu

- **Nereye bakılır:** Google Haritalar yorumları, doktor ve randevu platformlarındaki profiller ve yorumlar, Şikayetvar marka sayfası, hekimlerin kişisel sosyal medya hesapları (herkese açık içerik; kişileri değil kurumu incele), sağlık turizmine yönelik yabancı dilde sayfalar ve reklamlar (hedef yurt dışından hasta çekiyorsa ayrı bir pazar olarak ele al).
- **Resmî kaynaklar:** Sağlık kuruluşunun ruhsat durumu, ilaç ve tıbbi cihaz kayıtları ve tanıtım kuralları için Sağlık Bakanlığı (https://www.saglik.gov.tr) ve Türkiye İlaç ve Tıbbi Cihaz Kurumu (https://www.titck.gov.tr) sitelerine bak; hangi sorgu sayfalarının herkese açık olduğu bu çalışmada tek tek doğrulanmadı.
- **Tipik kanallar:** Google araması ve Haritalar, Instagram (estetik ve diş), YouTube'da bilgilendirici hekim içerikleri, WhatsApp ile randevu ve fiyat iletişimi. Bu kanallardaki rakip içeriğinin bir kısmı kurallara aykırı olabilir; sinyal olarak kaydet, model olarak kullanma.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD kuralları (hasta verisi gizliliği ve izleme yönergeleri, sağlık uygulaması ihlal bildirimi, ilaç ve cihaz reklamı, kontrollü maddeler ve tele-sağlık, yönlendirme karşılığı ödeme yasakları) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/healthcare.md) (İngilizce) ve o ülkedeki bir hukukçu.
