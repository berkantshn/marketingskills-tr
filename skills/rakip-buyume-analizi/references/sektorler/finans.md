# Finans: Çözümleme Rehberi

Bu rehberi finansal teknoloji uygulamaları, bankalar ve katılım bankaları, kredi verenler, kart çıkaranlar, ödeme ve elektronik para kuruluşları, sigorta şirketleri ile varlık yönetimi ve aracı kurumlar için yükle. Finansta büyüme güvene, düzenlenmiş tekliflere ve karşılaştırma siteleri üzerinden ücretli dağıtıma dayanır; düzenleyiciler bu şirketler hakkında neredeyse her sektörden daha çok sağlam veri yayımlar.

Sigorta şirketleri ve acenteleri [sigorta.md](sigorta.md) rehberini de yüklemeli.

★ işaretli sinyaller bu sektörde en çok bilgi veren kanıtlardır (orijinal paketin işaretlemesi).

> **Türkiye'de düzenlenmiş alan.** Bankacılık, kredi, kart, ödeme hizmetleri, yatırım ve sigorta ürünlerinin sunulması ve reklamı Türkiye'de izin ve ayrı mevzuatla düzenlenmiştir; yetkili kurumlar ürüne göre değişir (ör. BDDK, SPK, TCMB). Bir faiz oranını, "ilk yıl ücretsiz" iddiasını, karşılama bonusunu veya kredi reklamı yapısını kopyalamadan önce `pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 3'e (kredi ve faiz reklamındaki zorunlu bilgiler, izinsiz banka ve yatırım izlenimi) ve sigortada bölüm 4'e bak; kart ve ödeme kuruluşu kuralları da (izinsiz kart çıkarma izlenimi, kartla ödemeye ek ücret yasağı, taksit sınırları, ödeme kuruluşunun kredi izlenimi veren reklam yasağı) bölüm 3'te. Bonus, puan ve "harcamana iade" kampanyalarına özgü kural bulunamadı; bunlar için bir hukukçuya danış. Bu rehber kesin hüküm vermez; hukuki tavsiye değildir. Açık sorular: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Düzenlenmiş sektörlerde reklam".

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

- Alt bilgide yasal açıklamalar: hangi kurumdan izinli olduğu, mevduat güvencesi ifadesi, "hizmetler [iş ortağı banka] tarafından sunulmaktadır" gibi satırlar (orijinal paket ABD'deki "Member FDIC", "NMLS ID", "Member SIPC" ifadelerini sayar)
- Alt bilgide adı geçen bir iş ortağı banka veya kuruluş, finansal teknolojinin başka bir kurumun izni üzerinde çalıştığını gösterir. O durumda büyüme, iş ortağının izin verdiklerine bağlıdır
- Faiz, getiri, yıllık maliyet oranı, "faizini öğren", "teklif al" sayfaları ve hesaplayıcılar
- Kayıt akışında kimlik doğrulama ve hesap bağlama araçları. Bunlar genelde ana sayfada değil kayıt sayfasında yüklenir; o sayfanın kaynağına bak; `teardown.mjs stack` bunları izlemez
- Uygulama mağazalarında Finans kategorisinde listeler; çoğu zaman yalnız kaydı yapan bir web uygulamasıyla
- `teardown.mjs detect <alan-adı>` İngilizce açıklama dilini (Member FDIC, NMLS, APY, SIPC) işaretler; Türkçe sitede sektörü elle belirle

## Burada büyümeyi ne sürükler

- **Teklifler eğriyi oynatır.** Daha yüksek bir mevduat faizi, bir kayıt bonusu, ilk dönem faizsiz taksit veya bir nakit iade oranı, bir büyüme sıçramasını çoğu zaman içerik veya reklam değişikliğinden daha iyi açıklar. Her teklif değişikliğini tarihle.
- **Ana ücretli kanal karşılaştırma ve ortaklık siteleridir.** Bu siteler yüksek niyetli aramalarda sıralanır ve onaylanan hesap başına ücret alır. Oradaki yer satın alınır, pazarlıkla belirlenir ve döner.
- **Arama YMYL'dir ("paran ya da hayatın").** Google finans içeriğine daha yüksek bir çıta uygular; bu yüzden yetkin yazarlar, gözden geçirenler ve yayın ilkeleri hacimden daha önemlidir.
- **Tavsiye programları nakit öder.** "Arkadaşını getir, ikiniz de X TL kazanın" programları yaygındır ve tüketiciye yönelik finansal teknolojilerde yeni hesapların büyük bir kısmını getirebilir.
- **Onay oranları huniyi kapılar.** Kredi ve kartlarda pazarlama ancak kredi değerlendirmesi yeterli başvuruyu onaylarsa işe yarar; ön değerlendirme adımı büyüme motorunun parçasıdır.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Aylık şikâyet hacmi | ABD'de `teardown.mjs cfpb <şirket>` (yalnız ABD şirketleri); Türkiye'de Şikayetvar marka sayfası, aylık sayım elle | Büyümenin yaklaşık göstergesi (şikâyet müşteriyle artar) ve ürüne ve konuya göre zayıflık haritası. Sıçramalar `hamleler.csv`'de hamle olur |
| ★ Çeyreklik mevduat ve aktif büyüklüğü | ABD'de `teardown.mjs fdic <banka>` (yalnız ABD bankaları); Türkiye'de bankanın yayımladığı finansal tablolar ve bağımsız denetim raporları, halka açıksa KAP | Bankalar için tahmin değil gerçek büyüme rakamları. Finansal teknolojide iş ortağı bankaya bak |
| ★ Resmî şirket bildirimleri | ABD'de `teardown.mjs filings <şirket>` (yalnız ABD şirketleri); Türkiye'de KAP finansal raporları ve özel durum açıklamaları | Halka açık şirketlerde müşteri veya hesap sayıları, pazarlama harcaması, yeni iş kolları; ilk halka arz belgeleri büyüme yolunu çoğu zaman açıkça anlatır |
| ★ İş ortağı banka veya kuruluş açıklamaları | Finansal teknolojinin alt bilgisi, koşulları ve sözleşmeleri | Parayı hangi kurumun tuttuğu, ne zaman iş ortağı ekledikleri veya değiştirdikleri |
| Yatırım kuruluşu kayıtları | SPK'nın sitesindeki kurum listeleri; ABD'de SEC ve FINRA kayıtları (yalnız ABD) | İzin türleri ve tarihleri |
| ★ Kayıt ve tavsiye bonusu geçmişi | Kampanya sayfasının Wayback kayıtları, kampanya takip eden forumlar ve siteler | Her bonusun başlangıcı, artışı ve bitişi, tarihli. Her değişiklik bir hamledir |
| Faiz ve getiri geçmişi | Faiz sayfasının arşiv kayıtları, elle okunur (`teardown.mjs history <url>` yüzdeleri ve TL'yi okumaz) | Rakiplere göre faizi ne zaman yükselttikleri veya düşürdükleri |
| Karşılaştırma sitesinde yer | Türkiye'deki kredi, mevduat ve kart karşılaştırma sitelerinde "en iyi [ürün]" aramaları; bu liste sayfalarının Wayback kayıtları | Hangi listelerde oldukları, zaman içindeki sıraları, ne zaman girip çıktıkları |
| Ortaklık programı şartları | İş ortağı sayfaları ve ortaklık ağı listeleri | Ödeme modeli ve hangi ortakları aradıkları |
| Yetkin içerik | Yazar ve gözden geçiren künyeleri, yayın ilkesi sayfaları | YMYL güven sinyallerine yatırım yapıp yapmadıkları |
| Hesaplayıcılar ve araçlar | `/hesaplama` veya `/araclar` sayfa aileleri için `teardown.mjs site` | Faiz ve taksit aramalarını yakalayan ücretsiz araçlar |
| Uygulama mağazası sırası ve yorumları | App Store (`--country tr`) ve Google Play geçmişi | Tüketici benimsemesi ve yorum temaları |
| Düzenleyici işlemler | Düzenleyici kurumların kamuya açıkladığı kararlar ve duyurular (kaynağı resmî ise ve tarihiyle) | Büyümeyi durduran olaylar veya bırakmak zorunda kaldıkları uygulamalar |
| İzin kapsamı | İlgili düzenleyici kurumun izinli kuruluş listeleri | Hangi ürünleri sunabildikleri ve iznin ne zaman alındığı |

## İçeriden bakmak

- **Her başvurudan önce kullanıcının açık onayını al.** Mevduat hesabı açmak genelde kredi kaydını etkilemez; ama kredi kartı, kredi veya limit başvurusu kullanıcının kredi kaydına işlenebilir. Sonuçlarını açıkla ve mümkünse yalnız ön değerlendirme adımında dur.
- Asla başka biri adına kredi, sigorta veya hesap başvurusu yapma. Asla yanlış gelir, iş veya kimlik bilgisi girme. Bu araştırma değil, dolandırıcılıktır.
- Ön değerlendirme akışının, her adımda gösterilen açıklamaların ve teklifin nasıl sunulduğunun (faiz aralıkları, "yüzde X'ten başlayan" dili, şartlar) ekran görüntüsünü al.
- İlk kullanım e-postalarını ve tavsiye programı çağrısını kaydet: tavsiye etmeni ne zaman istedikleri ve ödül.
- Sigortada teklifi kullanıcının gerçek bilgileriyle yalnız kullanıcı bunları paylaşmayı onaylarsa iste. Karşılaştırma ve müşteri adayı sitelerindeki teklif formları bilgileri çoğu zaman birden çok şirkete ve acenteye iletir; önce onay metnini oku. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Finansal ürün reklamı:** Faiz oranı, taksit tutarı veya maliyet içeren reklamlarda zorunlu bilgiler ve açıklamalar olabilir; "yüzde X'ten başlayan" dilini kopyalamak, onunla gelen açıklama yükümlülüğünü de kopyalamak demektir. Kaynaklı ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 3.
- **Bonus ve "ücretsiz" iddiaları:** Bonus şartları ve "ücretsiz" iddiaları yanıltıcı olmamalı: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`, `references/indirim-ve-fiyat.md`.
- **Yatırım tanıtımı:** Yatırım hizmetleri, getiri iddiaları ve müşteri yorumlarıyla tanıtım ayrıca düzenlenmiştir (izin şartı: `references/sektorel-kisitlar.md` bölüm 3); SPK düzenlemelerini bir hukukçuyla kontrol et.
- **Ticari ileti ve kişisel veri:** Tanıtım SMS ve e-postaları İYS onayı ister (`references/iys-ticari-ileti.md`); finansal veri ve kredi bilgisi hassas kişisel veridir (`references/kvkk.md`).
- **Platform politikaları:** Orijinal pakete göre Google Ads birçok ülkede finansal hizmet doğrulaması ister ve bazı ürünleri (ör. kısa vadeli krediler) kısıtlar; Meta kredi, sigorta, bankacılık, yatırım ve ödeme reklamlarını hedeflemeyi sınırlayan özel bir reklam kategorisinde tutar. Ülkeye göre değişir; güncel resmî politika sayfasını kontrol et.
- Düzenlenmiş bir üründe bir teklifi, iddiayı veya reklam yapısını kopyalamadan önce bir hukukçuya danış. Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

Her taktikten önce düzenleme kontrolü ilk adımdır (bkz. [../taktik-yonlendirme.md](../taktik-yonlendirme.md)).

| Taktik | Hangi skill'le |
|---|---|
| Şartları açık, iki taraflı nakit tavsiye programı | `pazarlama:tavsiye-programi` |
| Niyetli aramalarda sıralanan faiz, taksit ve birikim hesaplayıcıları | `pazarlama:ucretsiz-araclar`, `pazarlama:programatik-seo` |
| Tam başvurudan önce teklif gösteren ön değerlendirme adımı | `pazarlama:kayit-akisi`, `pazarlama:donusum-optimizasyonu` |
| Karşılaştırma ve "en iyi X" listelerine girmek | `pazarlama:baglanti-kazanma`, `pazarlama:halkla-iliskiler` |
| YMYL aramaları için yetkin ve gözden geçirilmiş içerik | `pazarlama:icerik-stratejisi`, `pazarlama:seo-denetimi` |
| Bitiş tarihi açık, süreli bonus veya faiz kampanyası | `pazarlama:teklif-tasarimi`, `pazarlama:lansman` |
| Yeni hesabı ilk para yatırmaya veya ilk kullanıma taşıyan yaşam döngüsü e-postaları | `pazarlama:eposta-akislari`, `pazarlama:ilk-kullanim` |

## Sorulacak ölçütler

- **Bakiyeli hesaplar:** kayıt değil, içinde para olan hesaplar
- **Onay oranı:** onaylanan başvuruların payı
- **Bakiyeli hesap başına maliyet** ve onaylanan başvuru başına maliyet
- **Hesap başına mevduat** veya müşteri başına bakiye
- **Aktivasyon:** ilk para yatırma, ilk işlem veya maaş yatırma talimatı
- **Tavsiye payı:** yeni hesapların tavsiye programından gelen payı
- **Şikâyet oranı:** zaman içinde bin müşteri başına şikâyet

## Türkiye notu

- **Resmî veri:** BDDK'nın aylık bankacılık sektörü verileri sektör toplamı ve banka grupları düzeyinde yayımlanır, tek tek bankaları göstermez ([BDDK aylık bülten metaverisi](https://www.bddk.org.tr/BultenDosyalari/Home/Index/Aylik-MetaVeri)). Hedefin kendi büyüklüğü için yayımladığı finansal tablolara ve bağımsız denetim raporlarına, halka açıksa KAP'a bak; sektör verisini karşılaştırma eğrisi olarak kullan.
- **Kampanya kaynakları:** Bankaların ve kart programlarının kampanya sayfaları sık değişir; Wayback kayıtlarıyla tarihle. Kampanya takip eden forum ve siteler "beyan" niteliğindedir; resmî sayfayla doğrula.
- **Tipik kanallar:** Uygulama mağazası sırası, karşılaştırma siteleri, YouTube ve Instagram'daki kişisel finans içerikleri (ücretli tanıtımı ayır), tavsiye kodları, SMS ve uygulama bildirimi kampanyaları.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD kuralları (kredi ve mevduat reklamı açıklamaları, haksız uygulama denetimi, yatırım iletişimi kuralları, adil kredi hedefleme kuralları) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/finance.md) (İngilizce) ve o ülkedeki bir hukukçu.
