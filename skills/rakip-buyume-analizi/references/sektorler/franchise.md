# Franchise: Çözümleme Rehberi

Bu rehberi hedef franchise satarak büyüyorsa yükle: franchise şubeleri olan restoran, kafe, spor, ev hizmetleri, bakım, eğitim ve perakende markaları. Franchise markaları aynı anda iki huni çalıştırır: franchise geliştirme bölgeleri yatırımcılara satar, yerel pazarlama her şubeyi müşteriyle doldurur. ABD'de franchise bilgilendirme belgesi (FDD) bu büyümenin büyük kısmını herkese açık hâle getirir; Türkiye'de kanıt daha dağınıktır (bkz. Türkiye notu).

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

- "Franchise ver", "Bayilik başvurusu", "Franchise fırsatları" veya "Yatırımcı ol" bağlantısı; çoğu zaman ayrı bir franchise geliştirme sitesine veya alt alan adına (`franchise.`, `bayilik.`) gider, `teardown.mjs subdomains <alan-adı>` ile bulunur.
- Şube başına sayfası olan bir şube bulucu (`/subeler/<şehir>`); bazen şube başına telefon, çalışma saatleri ve yorumlarla.
- Alt bilgide veya şube sayfalarında "şubelerimiz bağımsız işletmelerdir" gibi satırlar.
- Yatırım aralıkları, "uygun bölgeler" haritaları ve web semineri veya tanışma günü kayıtları olan franchise geliştirme sayfaları.
- Şube sayfalarının arkasında yerel listeleme platformları; `teardown.mjs stack <alan-adı>` ile bulunur. Markanın kendi kategorisinin rehberini de yükle (ör. [spor-saglikli-yasam.md](spor-saglikli-yasam.md), [egitim.md](egitim.md), [bakim-hizmetleri.md](bakim-hizmetleri.md)).

## Burada büyümeyi ne sürükler

- **İki huni, iki alıcı.** Yatırımcılar bölge satın alır; tüketiciler hizmeti. Şube büyümesi geliştirme hunisinden, şube başına gelir yerel pazarlamadan ve işletmeden gelir. İkisini de oku.
- **İmzalanan şube açılmış şube değildir.** Markalar satılan şubeleri duyurur ama geliştirme hattı (imzalanmış ama açılmamış) durabilir veya batabilir. Açılışlar, kapanışlar ve devirler gerçek hikâyeyi anlatır.
- **Aracılar ve portallar geliştirmeyi sürükler.** Franchise danışmanları, franchise portalları ve fuarlar, çoğu zaman satış başına bir ücret karşılığında çok sayıda yatırımcı adayı gönderir.
- **Pazarlamayı marka fonu öder.** Franchise alanlar bir reklam fonuna katkı öder ve çoğu zaman yerelde belirli bir tutar harcamak zorundadır. Bu fon ulusal reklamı belirler; yerel harcama franchise alana göre değişir.
- **Şube ekonomisi franchise satar.** Marka yayımlıyorsa mali performans rakamları ana satış argümanıdır. Bu tür bir iddia nerede geçerse geçsin kanıtlanabilir olmalıdır.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Franchise bilgilendirme belgeleri (yalnız ABD) | ABD eyaletlerinin ücretsiz veritabanları (Wisconsin, California, Minnesota ve çok eyaletli NASAA araması) | Resmî kayıt: ücretler, yatırım, şube sayıları ve mali performans, yıllara göre |
| ★ Şube tabloları (yalnız ABD) | Her yılın FDD'sindeki şube tablosu (Item 20) | Açılışlar, kapanışlar, fesihler, devirler ve üç yıllık açılış öngörüsü: gerçek büyüme eğrisi, her yılı `hamleler.csv`'ye ekle |
| ★ Mali performans beyanı (yalnız ABD) | Marka eklediyse FDD'deki mali performans bölümü (Item 19) | Markanın franchise satarken kullandığı ortalama veya medyan şube geliri; yıllar arasında karşılaştır |
| Ücretler ve pazarlama yükümlülükleri | Türkiye'de markanın franchise sayfası, başvuru dosyası ve fuar broşürleri; ABD'de FDD'nin ilgili bölümleri | Giriş bedeli, ciro payı (royalty), reklam fonu ve yerel reklam şartları, başlangıç yatırımı; değişiklikler hamledir |
| ★ Kredi verisi (yalnız ABD) | ABD küçük işletme kredisi (SBA 7(a) ve 504) verileri, franchise kodlarıyla | Marka ve yıla göre kredi hacmi; kaç şubenin gerçekten finanse edildiğinin sağlaması |
| Zaman içinde şube sayısı | Şube bulucunun Wayback kayıtları; `teardown.mjs sitemap-growth <alan-adı>` | Herkese açık şube büyümesi (Türkiye'de ana kaynak bu) |
| Franchise geliştirme pazarlaması | Geliştirme sitesi, web seminerleri, tanışma günleri, `teardown.mjs sc-ads <ad> --domain <alan-adı>` | Yatırımcıya nasıl sattıkları ve hangi bölgeleri zorladıkları |
| Aracı ve portal varlığı | Franchise portalları, franchise sıralamaları, danışman ağı listeleri, franchise fuarlarının katılımcı listeleri | Hangi geliştirme kanallarına ödedikleri |
| Yerel pazarlama sistemi | Şube sayfaları, şube başına sosyal medya hesapları, reklam kütüphanelerindeki yerel reklamlar | Yerel pazarlamanın ne kadarının merkezde, ne kadarının franchise alana bırakıldığı |
| Franchise alanların yorumları ve havası | Franchise alan forumları, haberler ve mahkeme kayıtları (herkese açık olanlar) | Franchise alanların sağlığı; kapanışların öncü sinyali |
| Şube başına tüketici yorumları | Şubeler genelinde resmî Places API veya elle okuma; Şikayetvar | Şubeler arası tutarlılık ve hangi şubelerin geride kaldığı |
| Sahiplik değişiklikleri | Basın bültenleri; ABD'de halka açık franchise verenler için `teardown.mjs filings <şirket>` (yalnız ABD); Türkiye'de KAP ve Ticaret Sicili Gazetesi | Fon sahipliği ve çok markalı platformlar |

## İçeriden bakmak

- **Franchise bilgisini yalnız kullanıcı gerçekten franchise almayı düşünüyorsa iste.** Geliştirme talebi bir satış ekibine ve çoğu zaman bir danışmana gider. Kullanıcı aday franchise alan değilse herkese açık sayfaları, satış görüşmesi gerektirmeyen web seminerlerini ve fuar broşürlerini kullan.
- Onayla ve gerçek bir ilgiyle: yatırımcı web seminerine veya tanışma gününe kullanıcının gerçek adıyla kaydol; takip dizisini, eleme sorularını ve ne kadar hızlı sözleşme aşamasına geçtiklerini kaydet.
- **Araştırma için franchise alanlarla iletişime geçme.** Aday alıcılar ön inceleme için onları arar; bir rakip analizi bu ilişkiyi ulaşım listesi olarak kullanmamalı.
- Tüketici tarafında, kategori rehberinin birinci elden kontrolleri tek bir şubede uygulanır. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Kazanç ve mali performans iddiaları:** "Yatırımını X ayda geri al", "aylık ciro Y TL" gibi iddialar kanıt ister; rakibin reklamdaki kazanç iddiasını kendi belgen olmadan kopyalama: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`.
- **Franchise sözleşmesi ve bilgilendirme:** Türkiye'de franchise verene sözleşme öncesi bilgilendirme yükümlülüğü getiren özel bir düzenleme bulunamadı; bölge ve fiyat kısıtlarının rekabet hukuku boyutu var ve kazanç vaadi içeren franchise tanıtımı genel reklam kurallarına (iddianın ispatı) tabidir (`pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 17). Bir hukukçuya danış. Açık sorular: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Diğer sektör soruları (düşük öncelik)".
- **Aracılar:** Danışman ve portal kaynaklı satışlara ödeme yapmadan önce sözleşme şartlarını bir hukukçuyla kontrol et.
- **Tüketici tarafı:** Kategorinin kendi kuralları geçerlidir (sağlık, gıda, ev hizmetleri); franchise alanların yerel reklamları da marka ve hukuk standartlarına uyar.
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

| Taktik | Hangi skill'le |
|---|---|
| Şube başına içerik ve yorumlarla şube sayfası sistemi | `pazarlama:programatik-seo`, `pazarlama:yapisal-veri` |
| Yatırımcı web semineri ve tanışma günü programı | `pazarlama:etkinlikler`, `pazarlama:eposta-akislari` |
| Şube ekonomisi etrafında kurulan franchise geliştirme sitesi (kanıtlı iddialarla) | `pazarlama:metin-yazarligi`, `pazarlama:donusum-optimizasyonu` |
| Franchise alanlar için yerel pazarlama el kitabı ve şablonlar | `pazarlama:pazarlama-plani`, `pazarlama:reklam-kreatifi` |
| Satış başına maliyeti izlenen aracı ve portal kanalı | `pazarlama:gelir-operasyonlari`, `pazarlama:atif-modeli` |
| Yeni yatırımcılar için franchise alan tavsiye programı | `pazarlama:tavsiye-programi` |
| Şubeler arası yorum tutarlılığı programı | `pazarlama:tavsiye-programi`, `pazarlama:sosyal-medya` |

## Sorulacak ölçütler

- **Net şube büyümesi:** yılda açılışlar eksi kapanışlar ve fesihler.
- **İmzalanmış ama açılmamış hat:** satılıp açılmamış şubeler ve ne kadar süredir bekledikleri.
- **Ortalama şube cirosu:** şube başına gelir ve şubeler arasındaki dağılımı.
- **Franchise satışı başına maliyet:** imzalanan sözleşme başına geliştirme pazarlaması ve aracı ücretleri.
- **Adaydan imzaya oran:** yatırımcı adaylarında, kaynağa göre.
- **Benzer mağaza satış büyümesi:** mevcut şubelerin gelir büyümesi.
- **Franchise alan devir hızı:** devir ve fesihlerin şube sayısına oranı.

## Türkiye notu

- **Resmî belge:** ABD'deki FDD'ye benzer, herkese açık ve markalar arası karşılaştırılabilir bir franchise bilgilendirme veritabanı Türkiye için bu çalışmada bulunamadı. Bu yüzden Türk markalarında şube eğrisini şube bulucunun Wayback kayıtlarından, markanın franchise sayfasındaki "şube sayısı" beyanlarının arşivinden (beyan etiketiyle) ve Google Haritalar'daki şube kayıtlarından kur.
- **Nereye bakılır:** Franchise fuarlarının katılımcı listeleri (yıllara göre katılım bir geliştirme hamlesidir), franchise portalları, sektör derneklerinin üye listeleri, halka açık franchise verenlerde KAP, şirket değişiklikleri için Ticaret Sicili Gazetesi (okuma kuralları `pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md`). Franchise alan şirketlerin ticaret unvanında marka adı geçiyorsa Ticaret Sicili ilanları yeni şube açılışına ipucu verebilir; bu bir Çıkarımdır.
- **Tipik kanallar:** Franchise fuarları, LinkedIn ve sektör yayınları (yatırımcı tarafı); Google Haritalar, Instagram ve yemek sipariş platformları (tüketici tarafı, kategoriye göre).
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD kuralları (franchise kuralı ve bilgilendirme süresi, eyalet kayıt yükümlülükleri, açıklanmayan ücret yasağı, aracı kaydı) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/franchising.md) (İngilizce) ve o ülkedeki bir hukukçu.
