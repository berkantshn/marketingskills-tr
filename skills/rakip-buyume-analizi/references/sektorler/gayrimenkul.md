# Gayrimenkul: Çözümleme Rehberi

Bu rehberi hedef bir emlak işletmesi veya danışman ekibi, emlak franchise zinciri, emlak teknolojisi (proptech) şirketi, konut geliştiricisi (müteahhit), site ve bina yönetim şirketi ya da ticari gayrimenkul firmasıysa yükle. Burada büyüme ilana ve müşteri adayına bağlıdır. İlan portalları alıcı ile emlakçı arasında durur; bu yüzden birçok şirket adayı portaldan önce kendine çekmeye çalışır ve çoğu zaman asıl büyüme motoru danışman veya ofis sayısıdır.

Hedef bir emlak franchise zinciriyse [franchise.md](franchise.md), konut kredisi ve finansman tarafı ağırlıklıysa [finans.md](finans.md), günlük kiralık konut işletiyorsa [konaklama-seyahat.md](konaklama-seyahat.md) rehberini de yükle.

★ işaretli sinyaller bu sektörde en çok bilgi veren kanıtlardır (orijinal paketin işaretlemesi).

> **Türkiye'de düzenlenmiş alan.** Taşınmaz Ticareti Hakkında Yönetmelik'e göre taşınmaz alım, satım ve kiralamasına aracılık edebilmek için Ticaret Bakanlığı'nın yetki belgesi gerekir; internette ilan veren işletmeler ilanlarında yetki belgesi numarasına, işletme adına ve yönetmelikte sayılan diğer bilgilere yer vermek, yanıltıcı bilgi kullanmamak ve yetkili olmadıkları taşınmaz için ilan vermemekle yükümlüdür; ilan platformları ilan verenin kimliğini ve taşınmazla ilişkisini yayından önce doğrulamakla yükümlüdür ([mevzuat.gov.tr](https://www.mevzuat.gov.tr/anasayfa/MevzuatFihristDetayIframe?MevzuatTur=7&MevzuatNo=24645&MevzuatTertip=5), Taşınmaz Ticareti Hakkında Yönetmelik). Yönetmelik internet ilanlarında genel ekonomik verilerle uyumlu olmayan ve haklı bir sebebe dayanmayan fiyat artışını da yasaklar. Rakibin ilan, aday toplama veya komisyon modelini kopyalamadan önce `pazarlama:pazarlama-mevzuati` skill'ine bak; bu kurallar orada ayrıca işlenmediği için bir hukukçuya danış. Bu rehber kesin hüküm vermez; hukuki tavsiye değildir.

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

- İlan arama sayfaları (`/ilanlar`, `/satilik-daire/<ilce>`, `/ilan/<no>`) ve ilan entegrasyon araçları (orijinal paket ABD'deki MLS ve IDX araçlarını sayar; `teardown.mjs stack <alan-adı>` bu imzaları yakalar, Türkiye'de yaygın araçlar listede olmayabilir).
- Emlak müşteri ilişkileri ve aday araçları, portallarla ilan entegrasyonu.
- "Evim ne eder" değerleme sayfaları, mahalle rehberleri ve danışman listeleri.
- Konut geliştiricileri: proje sayfaları, kat planları, "hemen teslim" stokları, ön talep (bilgi bırakın) listeleri.
- Bina ve site yönetimi: kat maliki ve sakin portalları, aidat ödeme sayfaları. `teardown.mjs detect <alan-adı>` İngilizce kalıplara bakar; Türkçe sitede elle belirle.

## Burada büyümeyi ne sürükler

- **Danışmanlar ve ofisler emlak markalarının büyüme motorudur.** Pek çok emlak markası tüketiciden aday toplayarak değil, danışman ve franchise ofisi kazanarak büyür. Tüketici pazarlamasını değerlendirmeden önce danışman ve ofis sayısına, işe alım sayfalarına bak.
- **Portallar aramanın sahibidir.** İlan aramalarının büyük kısmı büyük ilan portallarında başlar. Bağımsız şirketler yerel içerikle, mahalle sayfalarıyla ve portalların iyi kapsamadığı uzun kuyruk aramalarla kazanır.
- **Faiz ve arz döngüleri belirler.** Aday hacmi konut kredisi faizleri, kur, enflasyon ve ilan arzıyla dalgalanır. Bir hamleye pay vermeden önce makro eğriye bak.
- **Oyunun kuralları değişir.** Orijinal paket ABD'de 2024-2025'teki emlakçı ücreti ve ilan paylaşımı değişikliklerini anlatır. Türkiye'de de ilan doğrulama ve yetki belgesi kuralları son yıllarda değişti; son hamlelerin bir kısmı bu değişikliklere tepkidir. Bir hamleyi pazarlamaya bağlamadan önce düzenleme tarihine bak.
- **Satıcı adayı alıcı adayından değerlidir.** Değerleme araçları ve "evini sat" teklifleri satıcıyı hedefler, çünkü bir portföy birçok alıcı adayı yaratır.
- **Konut geliştiricileri ve yönetim şirketleri ürün şirketi gibi pazarlar:** geliştiriciler projeler için ücretli sosyal medya, ön talep listeleri ve ödeme kolaylıklarıyla; yönetim şirketleri yönetim kurulu ve kat maliki kazanımı ve sakin memnuniyetiyle.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Zaman içinde danışman ve ofis sayısı | Danışman listesinin ve ofis bulucunun Wayback kayıtları; franchise ve işe alım sayfaları; Ticaret Bakanlığı'nın yetki belgeli işletme listesi (yönetmeliğe göre Bakanlığın sitesinde ilan edilir; arama imkânını sitede kontrol et) | Büyümenin işe alım ve ofis açılışından gelip gelmediği; sıçramalar `hamleler.csv`'de hamle olur |
| İşe alım teklifleri | "Bize katılın" ve "franchise" sayfaları, komisyon paylaşımı ve eğitim vaatleri, Wayback kayıtlarında okunur | Danışmana sunulan değer önerisi ve ne zaman değiştiği |
| Mahalle ve ilçe sayfalarının yayılması | `teardown.mjs site` ve `sitemap-growth` | Yerel SEO motorları; her dalga bir hamle |
| İlan sayısı ve tazeliği | Kendi arama sayfaları ve portal mağaza sayfaları, elle | Pazar payı sinyali ve portföyün ne kadar güncel olduğu |
| ★ Değerleme ve satıcı araçları | "Evim ne eder", "hemen nakit teklif", "evini bize sat" sayfaları | Satıcı adayını portaldan önce nasıl yakaladıkları |
| Portal varlığı ve reklam ürünleri | Portallardaki ofis ve danışman mağaza sayfaları, öne çıkan ilan kullanımı | Ücretli portal bağımlılığı |
| Ücretli sosyal medya ve arama | `teardown.mjs ads` ve `sc-ads` | Proje lansmanları, ilan reklamları, danışman alım reklamları |
| Video ve ilan içeriği | YouTube kanalı, ev turları, piyasa değerlendirmeleri, Instagram'da danışman hesapları | Danışman öncülüğündeki içerik motorları |
| Yorumlar | Google yorumları elle; portaldaki danışman değerlendirmeleri; Şikayetvar | Danışmana ve ofise göre itibar |
| Proje lansmanları | Proje sayfaları ve ön talep listeleri, Wayback ve `subdomains` | Lansman zamanlaması; her proje bir hamle |
| ★ Resmî bildirimler | Halka açık geliştiriciler ve gayrimenkul yatırım ortaklıkları için KAP (satış ve ön satış açıklamaları, finansal raporlar); Ticaret Sicili Gazetesi; ABD'de `teardown.mjs filings <şirket>` (yalnız ABD şirketleri) | Satış adetleri, ön satışlar, proje stokları ve pazarlama harcaması |
| Aday yönlendirme araçları | `teardown.mjs stack <alan-adı>` | Adayların danışmanlara nasıl ve ne hızla ulaştığı |
| ★ Özel ve portföye özel ilan programları | "Yakında", "özel portföy" veya portalda olmayan ilan sayfaları, Wayback'te tarihli | Portföy kontrolünü danışman kazanmak ve satıcı çekmek için kullanıp kullanmadıkları; çıkış tarihleri hamledir |

## İçeriden bakmak

- **Almayacağın veya satmayacağın ev için gösterim veya değerleme isteme.** Danışmanlar her talebe gerçek zaman harcar. Yalnız kullanıcının gerçek bir ihtiyacı varsa iletişime geç.
- Onayla ve gerçek bir ihtiyaç varsa: ilan aramasına kaydol, bir arama kaydet ve 30 gün boyunca her e-postayı, SMS'i, WhatsApp mesajını ve aramayı kaydet. İlk temasa kadar geçen süreyi ve adayların danışmanlara nasıl atandığını not et. Yetkilendirme sözleşmesi imzalatılmak istenirse kullanıcı gerçekten hizmet almayacaksa imzalama.
- Gerçek ihtiyaç yoksa: herkese açık arama sayfaları, değerleme aracının ilk ekranları (kullanıcıya ait olmayan gerçek bir adres girmeden dur) ve yayımlanmış işe alım materyalleri.
- Başkasının adresini veya kişisel bilgilerini değerleme aracına asla girme. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Yetki belgesi ve ilan kuralları:** Yukarıdaki uyarıya bak. Yetkisi olmayan bir portföy için ilan vermek, ilanı satış veya kiralamadan sonra yayında tutmak ya da yanıltıcı ilan kullanmak yönetmeliğe aykırıdır; rakibin "her ilanı topla" taktiğini bu yüzden kopyalama.
- **Ayrımcı ilan ve hedefleme:** Kiracı veya alıcı tercihlerini cinsiyet, köken, medeni hal gibi özelliklere göre ifade eden ilan dilini kopyalama. Konut ilanlarında hedefleme sınırlarının Türkiye'deki durumu mevzuat skill'inde işlenmiyor; orijinal pakete göre Meta konut reklamlarını özel bir reklam kategorisinde sınırlar ve Google ABD ve Kanada'da hedeflemeyi kısıtlar. Güncel politikayı ve hukukçuyu kontrol et.
- **İlan verisi:** Başka bir sitenin veya portalın ilan verisini, fotoğraflarını kopyalayamazsın; portal kullanım koşullarına ve telif hakkına bak.
- **Yönlendirme ve ortak pazarlama:** Banka, sigorta, tadilat veya tapu hizmeti verenlerle yönlendirme karşılığı ödeme kurgularının hukuki durumu mevzuat skill'inde işlenmiyor; hukukçu.
- **Fiyat ve getiri iddiaları:** "Kira getirisi", "değer artışı garantisi", "vatandaşlığa uygun" gibi iddialar doğru ve kanıtlanabilir olmalı: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`; taksit veya kredi içeren reklamlarda toplam fiyat bilgisi aynı dosyada. Konut satışında ön ödemeli satış gibi özel tüketici kuralları mevzuat skill'inde işlenmiyor; hukukçu.
- **Arama, SMS ve aday verisi:** Aday takibinde tanıtım amaçlı arama ve SMS önceden onay ve İYS kaydı ister (`references/iys-ticari-ileti.md`); aday verisi kişisel veridir (`references/kvkk.md`).
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

Her taktikten önce düzenleme kontrolü ilk adımdır (bkz. [../taktik-yonlendirme.md](../taktik-yonlendirme.md)).

| Taktik | Hangi skill'le |
|---|---|
| Yerel veriyle mahalle ve ilçe sayfa ailesi | `pazarlama:programatik-seo`, `pazarlama:icerik-stratejisi` |
| Aday mıknatısı olarak satıcı değerleme aracı (hesap doğruluğu ve sorumluluk notuyla) | `pazarlama:ucretsiz-araclar`, `pazarlama:lead-miknatisi` |
| Hızlı aday yönlendirme ve takip dizileri (onaylı kanallarla) | `pazarlama:gelir-operasyonlari` (henüz yayımlanmadıysa orijinal paketteki `revops`), `pazarlama:eposta-akislari`, `pazarlama:sms-ve-whatsapp` |
| Danışman işe alım sayfası ve teklifi | `pazarlama:urun-pazarlama`, `pazarlama:teklif-tasarimi` |
| Piyasa değerlendirmesi video serisi | `pazarlama:video`, `pazarlama:sosyal-medya` |
| Danışman başına yorum programı | `pazarlama:tavsiye-programi` |
| İlan ve ofis sayfalarında yerel yapısal veri | `pazarlama:yapisal-veri` |

## Sorulacak ölçütler

- **Danışman sayısı ve verimliliği:** danışmanlar ve danışman başına işlem veya hacim.
- **Kapanan işlem başına maliyet:** kanala göre harcamanın tamamlanan satış ve kiralamaya oranı.
- **Adaydan randevuya dönüşüm:** bir danışmanla görüşen adayların payı.
- **Geri dönüş hızı:** ilk temasa kadar geçen dakika.
- **Satıcı adayı payı:** portföy adayları ile alıcı adayları.
- **Konut geliştiricileri için:** ön talepten satış randevusuna dönüşüm ve proje başına aylık satış.
- **Yönetim şirketleri için:** yönetilen bağımsız bölüm sayısı, yönetim kurulu kaybı ve sakin memnuniyeti.

## Türkiye notu

- **Nereye bakılır:** İlan portallarındaki ofis ve danışman mağaza sayfaları, ilan sayıları ve tazeliği (ör. sahibinden.com, Hepsiemlak, Emlakjet), franchise zincirlerinin ofis bulucuları, Ticaret Bakanlığı'nın yetki belgeli işletme listesi, KAP (halka açık geliştiriciler ve gayrimenkul yatırım ortaklıkları), Ticaret Sicili Gazetesi, Şikayetvar, Google yorumları (`pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md`). Portal adları yalnız "nereye bakılır" örneğidir.
- **İlan doğrulaması sinyali:** Yetki belgesi numarası ve doğrulanmış ilan bilgisi ilanlarda görünür; bir rakibin ilan sayısındaki ani düşüş veya artış doğrulama kurallarının devreye girmesiyle ilgili olabilir. Sıçramayı bu tarihlerden ayırmadan hamleye bağlama (bkz. [../zaman-cizelgesi-analizi.md](../zaman-cizelgesi-analizi.md)).
- **Makro bağlam:** Konut kredisi faizleri, kur, enflasyon ve yabancıya satış talebi eğriyi güçlü biçimde oynatır.
- **Tipik kanallar:** Portallar ve portal içi öne çıkarma, Instagram ve YouTube'da danışman ve proje içerikleri, WhatsApp üzerinden ilan paylaşımı ve aday takibi, proje lansmanlarında açık hava ve basın, yabancı alıcılara yönelik yabancı dilde siteler ve reklamlar.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD kuralları (adil konut yasası ve reklam hedefleme, MLS ve IDX kuralları, yönlendirme ücreti yasakları, eyalet lisansları, alıcı sözleşmesi ve komisyon değişiklikleri, arama ve SMS onayı) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/real-estate.md) (İngilizce) ve o ülkedeki bir hukukçu.
