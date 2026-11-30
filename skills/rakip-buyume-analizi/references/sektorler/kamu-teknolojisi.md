# Kamu Teknolojisi ve Kamu Sektörü: Çözümleme Rehberi

Bu rehberi bakanlıklara, kamu kurumlarına, belediyelere, okullara ve diğer kamu alıcılarına yazılım, hizmet veya ekipman satan şirketler için yükle. Kamu alıcıları neyi, kimden ve kaça aldıklarını yayımlar; bu yüzden bir rakip analizi tahmin yürütmek yerine ihale sonuçlarını izleyebilir. Döngüler uzundur, her adımı satın alma kuralları şekillendirir ve tek bir çerçeve anlaşma veya katalog kaydı binlerce alıcının kapısını açabilir.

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

- Ana menüde "Kamu", "Kamu sektörü", "Belediyeler", "Eğitim kurumları" veya "Yükseköğretim"; çoğu zaman ayrı bir site veya alt alan adıyla
- Satın alma yolu sayfaları: katalog kayıt bilgileri, çerçeve anlaşma adları ve kurumlar için "Nasıl satın alınır" sayfaları
- Uyum rozetleri ve belgeleri: bilgi güvenliği sertifikaları, erişilebilirlik beyanları, veri yerelliği ifadeleri (orijinal paket ABD'deki FedRAMP, GovRAMP, CJIS, SOC 2 ve Section 508 / VPAT sayfalarını sayar)
- İl, ilçe, belediye, kurum veya okul listeleyen müşteri sayfaları
- Kamu sektörü konferansları ve yöneticiler için web seminerleri sayfaları
- `teardown.mjs detect <alan-adı>` kamu sektörü dilini, satın alma yollarını ve uyum rozetlerini işaretler (İngilizce kalıplar; Türkçe sitede elle doğrula)

## Burada büyümeyi ne sürükler

- **Satın alma yolları dağıtım kanalıdır.** Bir katalog kaydı, bir çerçeve anlaşma veya merkezi bir satın alma yolu, alıcıların tam bir ihale sürecine girmeden almasını sağlayabilir. Birini kazanmak bir büyüme sıçramasını çoğu zaman açıklar.
- **Bir kurumda başla, meslektaş referansıyla genişle.** Kamu yöneticileri diğer kamu yöneticilerine güvenir. Başarı hikâyeleri, referanslar ve müşterilerin konferans konuşmaları reklamdan ağır basar.
- **Uyum pazarı kapılar.** Bilgi güvenliği ve veri barındırma şartları, bir bulut ürününü hangi alıcıların değerlendirebileceğini belirler.
- **Bütçe takvimleri zamanlamayı belirler.** Mali yıl, bütçe onayları, hibe ve proje çağrıları ve yıl sonu harcaması anlaşmaların ne zaman kapandığını şekillendirir.
- **Hibeler birçok alımı finanse eder.** Yerel alıcıları finanse eden programlar talep dalgaları yaratır; alıcının hibe almasına yardım eden tedarikçi işi kazanır.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ İhale sonuçları | Türkiye'de Elektronik Kamu Alımları Platformu (EKAP) ve Kamu İhale Bülteni ([EKAP](https://ekap.kik.gov.tr)); ABD'de USAspending.gov (yalnız ABD) | Kuruma, tutara ve tarihe göre ihale kazanımları. Her kazanım `hamleler.csv`'de bir hamledir |
| İhale ilanları ve tedarikçi kaydı | EKAP ihale ilanları; ABD'de SAM.gov (yalnız ABD) | Katılabilecekleri ihaleler ve hangi alanlara yöneldikleri |
| ★ Katalog kaydı | Türkiye'de Devlet Malzeme Ofisi (DMO) kataloğu: kamu idareleri katalog ürünlerini DMO e-satış portalı üzerinden doğrudan sipariş edebilir ([DMO yardım sayfası](https://www.dmo.gov.tr/Yardim/Detay?id=15&s=Katalog+%C3%BCr%C3%BCnleri+i%C3%A7in+malzeme+talebimi+nas%C4%B1l+yapabilirim%3F)); ABD'de GSA çizelgesi (yalnız ABD) | Kataloğa girip girmedikleri, hangi ürünlerle ve ne zamandan beri |
| ★ Çerçeve anlaşmalar ve ortak alımlar | İhale ilanlarındaki çerçeve anlaşma ve ortak alım sonuçları; ABD'de ortak satın alma kuruluşlarının tedarikçi listeleri (yalnız ABD) | Hangi satın alma yollarına sahip oldukları ve ne zaman kazandıkları |
| ★ Meclis ve kurul kararları | Belediye meclisi ve il genel meclisi kararları ile kurumların yayımladığı kurul kararları (yayımlanıyorsa), tedarikçinin adıyla aranarak | Tutar ve tarihleriyle sözleşme onayları ve neden seçildiklerini anlatan raporlar |
| Yerel harcama | Belediyelerin ve kurumların faaliyet raporları ve şeffaflık sayfaları | Merkezi düzeyin altındaki ödemeler ve kazanımlar |
| Uyum ve sertifikalar | Sertifika kuruluşlarının herkese açık listeleri (varsa) ve hedefin kendi belge sayfası | Hangi şartları karşıladıkları ve ne zamandan beri; yeni alıcıları açar |
| Eğitim alıcı verisi | Okul ve üniversitelerin ihale sonuçları (EKAP), proje ortaklık duyuruları | Hangi kurumların onlardan aldığı ve ne zaman |
| Kamu ilişkileri | Hedefin kamu ilişkileri ekibi ve iş ilanları; ABD'de lobi bildirimleri (yalnız ABD) | Kamu ilişkilerine yatırım yapıp yapmadıkları |
| Konferans varlığı | Belediyeler, kamu bilişim ve eğitim teknolojisi etkinliklerinin katılımcı ve konuşmacı listeleri | Hangi alıcı topluluklarına yatırım yaptıkları |
| Hibe ve fon sayfaları | "Fon" veya "hibe" sayfaları | Alıcıların hangi programları kullanmasına yardım ettikleri |
| Zaman içinde müşteri logoları | Müşteriler sayfasının Wayback kayıtları | Yerelden ulusala genişleme, tarihli |

## İçeriden bakmak

- **Asla sahte teklif veya başvuru verme.** İhale teklifleri kayıt altına girer ve değerlendiricilerin zamanını harcar.
- Bilgi edinme başvuruları meşrudur ama kullanıcının gerçek kimliğini kullan, yalnız gerekeni iste ve kurumun zaman alacağını bekle.
- Herkese açık web seminerlerine ve demolara kullanıcının gerçek kimliğiyle katıl.
- **Sessiz dönemlere saygı göster.** Süren bir ihale hakkında tedarikçilerin, belirtilen iletişim kişisi dışında yetkililerle görüşmesi kısıtlı olabilir. Bir rakip hakkında soru sormak için yetkililerle iletişime geçme.
- İhale platformlarına yalnız kullanıcının gerçek şirketi olarak kaydol. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Hediye ve etik kuralları:** Kamu görevlilerine hediye, yemek ve seyahat ikramı etik kurallarıyla sıkı biçimde sınırlanmıştır. Başka sektörlerden gelen etkinlik ve ağırlama taktikleri buraya aktarılmaz; bir hukukçuya danış.
- **İhale dürüstlüğü:** Bir ihale sürerken değerlendiricilerle temas kurmak veya rakibin teklif bilgisini uygunsuz yollarla kullanmak tedarikçiyi ihaleden yasaklatabilir ve suç oluşturabilir.
- **Referans ve logo kullanımı:** Kurumlar genelde tedarikçiyi onaylamaz; birçok sözleşme kurumun adının veya logosunun pazarlamada kullanılmasını sınırlar. Başarı hikâyesi ve logo için yazılı izin al.
- **Erişilebilirlik ve güvenlik şartları:** İhale dokümanında yazan teknik ve güvenlik şartları alıcının neyi kabul edebileceğini belirler; rakibin uyum iddialarını kendi belgen olmadan kopyalama (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`).
- **Kişisel veri:** Kamu kurumları adına veri işleyen ürünlerde KVKK yükümlülükleri sözleşmenin parçasıdır (`references/kvkk.md`).
- Kamu ilişkileri veya etkinlik taktiğini kopyalamadan önce bir hukukçuya danış. Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

| Taktik | Hangi skill'le |
|---|---|
| Bir katalog kaydı veya çerçeve anlaşma kazanmak, sonra o yolu uygun her alıcıya pazarlamak | `pazarlama:satis-destegi` (henüz yayımlanmadıysa orijinal paketteki `sales-enablement`), `pazarlama:musteri-adayi-bulma` (henüz yayımlanmadıysa orijinal paketteki `prospecting`) |
| Yetkililerin anlattığı, izinli başarı hikâyeleri | `pazarlama:satis-destegi` (henüz yayımlanmadıysa orijinal paketteki `sales-enablement`), `pazarlama:halkla-iliskiler` (henüz yayımlanmadıysa orijinal paketteki `public-relations`) |
| Kurum türüne, ile ve kullanım durumuna göre sayfalar | `pazarlama:programatik-seo` |
| Yöneticiler için web seminerleri ve meslektaş panelleri | `pazarlama:etkinlikler` (henüz yayımlanmadıysa orijinal paketteki `events`) |
| Alıcının ödeme yapmasına yardım eden hibe ve fon rehberleri | `pazarlama:lead-miknatisi`, `pazarlama:icerik-stratejisi` |
| İhale sonuçlarından ve sona eren sözleşmelerden kurulan hesap listeleri | `pazarlama:musteri-adayi-bulma` (henüz yayımlanmadıysa orijinal paketteki `prospecting`), `pazarlama:soguk-eposta` (henüz yayımlanmadıysa orijinal paketteki `cold-email`) |
| Satın alma yolu başına "Nasıl satın alınır" sayfası | `pazarlama:donusum-optimizasyonu`, `pazarlama:metin-yazarligi` |

## Sorulacak ölçütler

- **Satın alma yolu kapsamı:** yeni ihale açmadan alabilecek alıcılar
- **Kazanma oranı** resmî ihalelerde ve çeyrek başına verilen teklif sayısı
- **Satış döngüsü süresi:** ilk temastan meclis veya kurul onayına
- **Genişleme:** mevcut kurumlar içinde gelir büyümesi
- **Yenileme oranı:** sözleşme süresi sonunda
- **Fon kaynağına göre satış hattı:** genel bütçe ve hibe veya proje fonları

## Türkiye notu

- **Ana kaynak EKAP:** Kamu ihalelerinin ilanları ve sonuç ilanları EKAP'ta ve Kamu İhale Bülteni'nde yayımlanır; EKAP'ın ilan arama sayfalarında hedefin adıyla ara. Hedefin yıllara göre kazandığı ihaleleri tarih, idare ve tutarla bir tabloya dök; sayımı kodla yap. Her alım türünün EKAP'ta aynı ayrıntıyla görünüp görünmediği bu çalışmada doğrulanmadı; tablo eksik kalabilir, bunu yöntem notuna yaz.
- **DMO kataloğu:** Hedefin DMO kataloğunda olup olmadığı ve hangi ürün gruplarıyla girdiği, kamu tarafında ihalesiz satış kanalını gösterir; DMO'nun katalog ilanlarına ve tedarikçi sayfalarına bak.
- **Belediye kararları:** Birçok belediye meclis kararlarını kendi sitesinde yayımlar; yayımlamıyorsa bilgi edinme başvurusu kullanıcının gerçek kimliğiyle yapılır.
- **Tipik kanallar:** Kamu bilişim etkinlikleri ve fuarları, belediyeler birlikleri etkinlikleri, LinkedIn, referans ziyaretleri; ilan ve reklam ağırlığı düşüktür.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD kaynakları ve kuralları (federal harcama ve ihale veritabanları, ortak satın alma kuruluşları, bulut yetkilendirmeleri, etik, lobi ve erişilebilirlik kuralları) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/govtech-public-sector.md) (İngilizce) ve o ülkedeki bir hukukçu.
