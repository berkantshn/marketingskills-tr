# Düzenlenmiş Ürünler: Çözümleme Rehberi

Bu rehberi alkollü içkiler, tütün ve nikotin ürünleri (sigara, nargile, elektronik sigara ve benzerleri), kenevir türevi ürünler, takviye edici gıdalar ve ateşli silahlar, av ve spor ekipmanı için yükle. Bu şirketler diğer markaların dayandığı kanalların çoğunu kullanamaz; çözümlemenin konusu da kısıtların etrafında nasıl büyüdükleridir. Yasal durum ürüne ve ülkeye göre farklıdır ve değişir; her hukuki iddiayı tarihle ve harekete geçmeden önce yeniden kontrol et.

Sağlık beyanı taşıyan ürünler ve takviyeler için [saglik.md](saglik.md), market ve perakende dağıtımı için [hizli-tuketim-gida-icecek.md](hizli-tuketim-gida-icecek.md) rehberine de bak.

★ işaretli sinyaller bu sektörde en çok bilgi veren kanıtlardır (orijinal paketin işaretlemesi).

> **Türkiye'de düzenlenmiş alan. Bu rehber yalnız yasal pazarlarda yasal faaliyetin çözümlenmesi içindir.** Türkiye'de bu ürünlerin çoğunun reklamı ve tanıtımı kanunla yasaklanmış veya sıkı biçimde sınırlanmıştır; orijinal paketin anlattığı ABD taktiklerinin birçoğu Türkiye'de uygulanamaz. Resmî metinlerin söyledikleri ([mevzuat.gov.tr](https://www.mevzuat.gov.tr) üzerindeki güncel metinler):
> - **Alkollü içkiler:** İspirto ve İspirtolu İçkiler İnhisarı Kanunu'na göre alkollü içkilerin her ne surette olursa olsun reklamı ve tüketiciye yönelik tanıtımı yapılamaz; kullanımını ve satışını özendiren kampanya, promosyon ve etkinlik düzenlenemez; üreten, ithal eden ve pazarlayanlar hiçbir etkinliğe veya hiçbir mecradaki yayın ve paylaşıma marka, logo ve ambalaj unsurlarıyla destek olamaz ve bedelsiz ürün dağıtamaz; on sekiz yaşından küçüklere satılamaz; basın ve yayın yoluyla tüketiciye satılamaz ve posta ile satış yöntemiyle gönderilemez.
> - **Tütün ürünleri:** Tütün Ürünlerinin Zararlarının Önlenmesi ve Kontrolü Hakkında Kanun'a göre tütün ürünlerinin ve üretici firmaların isim, marka veya alametleriyle her ne suretle olursa olsun reklamı ve tanıtımı yapılamaz; özendiren kampanya düzenlenemez, etkinliklere destek olunamaz, promosyon ve bedelsiz dağıtım yapılamaz; internet ve sosyal medyada ticari amaçla veya reklam amacıyla tütün ürünü kullanımına ve görüntüsüne yer verilemez; tütün ürünleri internet, telefon ve televizyon gibi elektronik ortamlarla satılamaz ve satış amacıyla kargoyla taşınamaz; on sekiz yaşından küçüklere satılamaz. Kanun, tütün içermeyen ama tütün ürününü taklit eder tarzda kullanılan nargile ve sigaraları da tütün ürünü sayar.
> - **Kenevir türevleri ve uyuşturucu maddeler:** Türk Ceza Kanunu uyuşturucu veya uyarıcı maddelerin ruhsatsız veya ruhsata aykırı imalini, ithalini, satışını ve satışa arzını ağır hapis cezalarıyla suç olarak düzenler. Bu rehber Türkiye'de bu ürünlerin pazarlamasına yardım etmez.
> - **Ateşli silahlar:** Ateşli Silahlar ve Bıçaklar ile Diğer Aletler Hakkında Kanun ateşli silahların ve mermilerin yurda sokulmasını, yapılmasını, satılmasını, satın alınmasını, taşınmasını ve bulundurulmasını kendi hükümlerine bağlar; av ve sporda kullanılan ateşli yivli silahlar ruhsata tabidir.
> - **Takviye edici gıdalar:** Takviye ve sağlık beyanı kuralları ayrı mevzuatla düzenlenir; bu çalışmada resmî metin açılmadı ([saglik.md](saglik.md), [hizli-tuketim-gida-icecek.md](hizli-tuketim-gida-icecek.md)).
>
> Bunlar özettir; kanun numarası, madde, ceza ve tarih ayrıntısı burada yazılmaz. Her adımdan önce `pazarlama:pazarlama-mevzuati` skill'ine bak; bu ürün kuralları orada ayrıca işlenmediği için bir hukukçuya danış. Türkiye'ye yönelik yasa dışı satış veya tanıtım yapan bir rakibi model alma; yasal olmayan bir ürünün Türkiye'de pazarlanması için taktik önerme. Bu rehber kesin hüküm vermez; hukuki tavsiye değildir. Açık sorular: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Düzenlenmiş sektörlerde reklam".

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

- Girişte yaş doğrulama ("18 yaşından büyük müsünüz?") ve ödeme adımında yaş doğrulama araçları
- Alkol: "Nereden alınır" sayfaları, ihracat ve distribütör sayfaları, kurumsal (tüketiciye yönelik olmayan) siteler; ABD'de eyalet gönderim listeleri ve şarap kulübü platformları (yalnız ABD)
- Kenevir: ABD'de dispanser menüleri ve eyalet lisans numaraları (yalnız ABD); Türkiye'ye yönelik satış görürsen yukarıdaki uyarıya bak
- Tütün ve nikotin: ürün sayfalarında zorunlu uyarılar, yalnız yetişkin kaydı, gönderim kısıtları
- Silahlar: yetkili bayi bulucular, ruhsat ve belge şartlarını anlatan sayfalar
- `teardown.mjs detect <alan-adı>` yaş kapılarını, nikotin uyarılarını, dispanser menülerini ve ABD silah bayi dilini İngilizce kalıplarla işaretler

## Burada büyümeyi ne sürükler

Aşağıdaki sürücüler orijinal paketin ABD ve yasal pazarlar için anlattıklarıdır; Türkiye'de reklam ve tanıtım yasakları nedeniyle birçoğu uygulanamaz.

- **Büyük reklam platformları büyük ölçüde kapalıdır.** Orijinal pakete göre Google ve Meta kenevir, tütün, elektronik sigara ve silah reklamlarını yasaklar veya sıkı kısıtlar, alkolü ülkeye ve kitle yaşına göre sınırlar. Büyüme sahip olunan kanallardan, perakende ortaklarından ve topluluktan gelir.
- **Dağıtım hendektir.** Alkol distribütörler ve perakendeciler üzerinden, silahlar bayiler üzerinden akar. Yeni distribütörler, bölgeler ve satış noktaları büyümenin çoğunu açıklar.
- **Perakende ve satış noktası varlığı vitrin görevi görür.** Markanın kendi sitesinden çok satış noktalarında bulunmak önemlidir.
- **E-posta ve SMS sahip olunan kanallardır ama kısıtlıdır.** Operatörler ve mesajlaşma sağlayıcıları bu kategorileri kısıtlı içerik sayar; Türkiye'de tanıtım yasağı olan ürünlerde bu kanallar da tanıtım için kullanılamaz.
- **Her yeni pazar bir lansmandır.** Yeni bir yasal pazar, yeni bir izin veya yeni bir ihracat ülkesi tarihli bir hamledir.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Etiket ve ürün onayları | ABD'de TTB'nin herkese açık etiket onayı kaydı (yalnız ABD); Türkiye'de alkol ve tütün piyasasını düzenleyen kamu biriminin herkese açık duyuruları ve kayıtları (kanun metni Tütün ve Alkol Piyasası Düzenleme Kurumu'nu anıyor; görevin bugün hangi birimde olduğunu resmî kaynaktan kontrol et) | Yeni ürünler, seri uzantıları ve çıkış sıklığı. Her dalga `hamleler.csv`'de bir hamle olur |
| ★ İzin ve satış belgesi ayak izi | ABD'de eyalet lisans sorgulamaları ve silah bayi listeleri (yalnız ABD); Türkiye'de ilgili kurumların herkese açık listeleri (varsa) | İzinli satış noktaları ve zaman içinde eklenen pazarlar |
| Satış verisi | Bazı ABD eyaletlerinin yayımladığı kenevir satış ve vergi verileri (yalnız ABD); Türkiye'de halka açık üreticiler için KAP finansal raporları | Lisanslı veya halka açık şirketler için gerçek gelir eğilimleri |
| ★ Satış noktası varlığı | Perakende zincirlerinin ve hızlı teslimat uygulamalarının ürün sayfaları (Türkiye'de yasal satış kanallarıyla sınırlı) | Ürünü taşıyan noktalar ve yeni noktaların eklendiği yerler |
| Distribütör duyuruları | Basın duyuruları, sektör basını, Ticaret Sicili Gazetesi | Yeni pazarlar ve distribütörler, tarihli |
| Uyarı ve yaptırımlar | ABD'de FDA'nın tütün izinleri ve uyarı mektupları (yalnız ABD); Türkiye'de düzenleyici kurumların ve Reklam Kurulu'nun kamuya açık kararları | Ürünün yasal satılıp satılamadığı ve yaptırım geçmişi |
| Gönderim ve satış kısıtları | Gönderim politikası sayfası ve arşiv kayıtları | Hangi pazarlara ne zaman gönderim açıldığı veya kapandığı |
| Yaş doğrulamalı sahip olunan kanallar | E-posta ve SMS kayıtları, sadakat programları, üyelik kulüpleri (yasal pazarlarda) | Reklamsız erişimi nasıl kurdukları; sundukları teşvikler |
| İçerik ve içerik üreticisi programları | İçerik üreticileri, podcast'ler, YouTube kanalları, elçi programları | Reklamın yasak olduğu yerde kurulan erişim; Türkiye'de alkol ve tütün için bunun da yasaklı olabileceğini unutma, aykırılık sinyali olarak kaydet |
| Etkinlikler ve fuarlar | Sektör fuarları (kanunun izin verdiği uluslararası ihtisas fuarları gibi), tadım ve atış etkinlikleri | Çevrim dışı çıkışlar; Türkiye'de alkol ve tütün etkinlik desteği yasaklarına dikkat |
| Yayında olan reklamlar | `teardown.mjs ads <ad> --domain <alan-adı>` ve `teardown.mjs sc-ads <ad> --domain <alan-adı>` | Platform politikasını neyin geçtiği (marka içeriği, yaşam tarzı, aksesuar) ve nasıl çerçevelendiği; Türkiye'ye yönelikse aykırılık sinyali olabilir |
| Yorumlar ve puanlar | Perakendeci ve platform yorumları | Satış noktası ve pazara göre ürün çekişi |

## İçeriden bakmak

- **Yalnız kullanıcı yasal yaştaysa, ürünün yasal olduğu bir yerdeyse ve satın almayı onaylıyorsa satın al.** Bir kapıyı geçmek için yaşı veya konumu asla yanlış beyan etme.
- Silah, mermi, nikotin, alkol veya kenevir ürününü yalnız çözümleme için satın alma; kullanıcı zaten alacaksa ve yasal olarak alabiliyorsa bile herkese açık sayfalar, menüler ve bulucular genelde yeterlidir.
- Türkiye'de yasa dışı satış yapan bir siteden asla satın alma, kayıt olma veya iletişim kurma.
- Yasal pazarlarda e-posta, SMS ve sadakat programlarına kullanıcının gerçek kimliğiyle kaydolup sıklığı ve teklifleri kaydet.
- Yaş kapısının, doğrulama adımının ve bölgeye göre ödeme kısıtlarının ekran görüntüsünü al. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Türkiye:** Yukarıdaki uyarıya bak. Alkol ve tütünde reklam, tanıtım, promosyon, etkinlik desteği ve uzaktan satış yasaklarını aşmaya yönelik "yaratıcı" yöntemler (örtülü reklam, içerik üreticisi gönderileri, marka çağrıştıran içerik) önerme; örtülü reklam genel olarak da yasaktır (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`).
- **Takviye ve sağlık beyanları:** Kanıtsız sağlık iddiası kopyalama; [saglik.md](saglik.md) ve hukukçu.
- **Platformlar ve SMS:** Orijinal pakete göre Google ve Meta politikaları sık değişir ve ülkeye göre farklıdır; operatörler alkol, silah ve tütün içeriğini kısıtlar, bazı mesajlaşma sağlayıcıları bazı kategorileri yaş kapısından bağımsız olarak yasaklar. Bir SMS veya reklam taktiği önermeden önce sağlayıcının güncel yasaklı içerik politikasını kontrol et; Türkiye'de tanıtımı yasak ürünlerde bu kanallar tanıtım için kullanılamaz (`references/iys-ticari-ileti.md` onay kuralları için).
- **İçerik üreticileri:** Yasal pazarlarda ücretli gönderiler açıklanmalıdır; alkol ve kenevir kodları kitle yaşı kuralları ekler (orijinal pakete göre). Türkiye'de alkol ve tütün için içerik üreticisi tanıtımı yukarıdaki yasaklara takılır.
- Bu alanda hukuk hızlı değişir. Herhangi bir kanalı, iddiayı veya gönderim uygulamasını kopyalamadan önce bir hukukçuya danış. Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

Bu tablo yalnız ürünün ve tanıtımın yasal olduğu pazarlar içindir; Türkiye'de alkol ve tütün için reklam ve tanıtım içeren satırlar uygulanamaz. Her taktikten önce düzenleme kontrolü ilk adımdır (bkz. [../taktik-yonlendirme.md](../taktik-yonlendirme.md)).

| Taktik | Hangi skill'le |
|---|---|
| Katılmak için bir nedeni olan yaş doğrulamalı e-posta programı; SMS yalnız sağlayıcının izin verdiği kategorilerde (yasal pazarlarda) | `pazarlama:eposta-akislari`, `pazarlama:sms-ve-whatsapp` |
| Bulucu ve perakendeci desteğiyle satış noktası varlığı (B2B, tüketiciye tanıtım olmadan) | `pazarlama:ortak-pazarlama` (henüz yayımlanmadıysa orijinal paketteki `co-marketing`), `pazarlama:satis-destegi` (henüz yayımlanmadıysa orijinal paketteki `sales-enablement`) |
| Üyelik kulübü veya sadakat programı (yasal pazarlarda) | `pazarlama:tavsiye-programi`, `pazarlama:teklif-tasarimi` |
| Perakendeci ve basınla yeni pazar lansmanı (yasal pazarlarda) | `pazarlama:lansman` (henüz yayımlanmadıysa orijinal paketteki `launch`), `pazarlama:halkla-iliskiler` (henüz yayımlanmadıysa orijinal paketteki `public-relations`) |
| Sağlık iddiası taşımadan sıralanan eğitici içerik (ürün tanıtımı olmadan) | `pazarlama:icerik-stratejisi`, `pazarlama:seo-denetimi` |
| Sektör fuarları ve B2B etkinlikler | `pazarlama:etkinlikler` (henüz yayımlanmadıysa orijinal paketteki `events`) |
| Uyumlu içerik üreticisi ve elçi programları (yalnız tanıtımın yasal olduğu pazarlarda) | `pazarlama:etkileyici-pazarlama` |

## Sorulacak ölçütler

- **Satış noktaları:** ürünü taşıyan perakende noktaları
- **Distribütör çıkışları:** alkolde distribütörlerin perakendeciye sattığı miktar. Üreticinin distribütöre sevkiyatı ile perakendecinin tüketiciye satışı arasında durur; tüketici talebi değildir
- **Satış hızı:** nokta başına haftalık satılan adet
- **Açık pazarlar:** açık ülke veya bölgeler ve yenisini açmanın süresi
- **Sahip olunan liste büyüklüğü ve büyümesi:** yaşı doğrulanmış e-posta ve SMS aboneleri (yasal pazarlarda)
- **Kulüp veya sadakat elde tutma:** belirli bir süre sonra aktif kalan üyeler
- **Tekrar satın alma oranı**, kanala göre

## Türkiye notu

- **Önce yasal mı diye sor:** Türkiye'de bir rakibin bu ürünlerdeki hamlelerini çözümlerken her gözlemi "yasal kanal mı, aykırılık sinyali mi" diye ayır. Aykırı görünen bir taktiği oyun planına "kopyalanabilir" diye yazma; risk olarak kaydet ve kesin değerlendirmeyi hukukçuya bırak.
- **Nereye bakılır:** Halka açık üreticiler için KAP, Ticaret Sicili Gazetesi, ihracat ve distribütör duyuruları, sektör basını, düzenleyici kurumların ve Reklam Kurulu'nun kamuya açık kararları (`pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md`).
- **Türkiye'de çoğu zaman çözümlenebilir olan:** B2B dağıtım ağı, ihracat pazarları, ambalaj ve ürün geliştirme, kurumsal itibar ve işe alım. Tüketiciye yönelik reklam, promosyon ve içerik üreticisi taktiklerinde önce yukarıdaki uyarıya bak.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD kuralları (alkol etiket ve reklam kuralları ve sektör kodları, kenevir ve kenevir türevlerinin federal ve eyalet durumu, tütün ve elektronik sigara pazarlama izni ve gönderim kuralları, silah satışı, platform ve SMS politikaları) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/regulated-goods.md) (İngilizce) ve o ülkedeki bir hukukçu. Satış yaptığın ülkenin kurallarına ek olarak Türkiye'den yapılan tanıtımın Türk mevzuatıyla ilişkisini de hukukçuya sor.
