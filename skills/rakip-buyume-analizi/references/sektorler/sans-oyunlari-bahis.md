# Şans Oyunları ve Bahis: Çözümleme Rehberi

Bu rehberi spor bahisleri, çevrim içi casino, sosyal casino ve çekiliş casinoları, günlük fantezi sporları, poker ve piyango işletmeleri için yükle. Burada büyümeyi yasa belirler: bir şirket yalnız izinli olduğu veya modelinin yasal olduğu yerde büyüyebilir; bu yüzden zaman çizelgesindeki en büyük hamleler ülke veya eyalet açılışlarıdır ve her pazarlama taktiği sık değişen reklam ve sorumlu oyun kurallarının altında durur.

★ işaretli sinyaller bu sektörde en çok bilgi veren kanıtlardır (orijinal paketin işaretlemesi).

> **Türkiye'de düzenlenmiş alan: önce bunu oku.** Türkiye'de bahis ve şans oyunları ciddi biçimde düzenlenmiştir. 7258 sayılı Futbol ve Diğer Spor Müsabakalarında Bahis ve Şans Oyunları Düzenlenmesi Hakkında Kanun; kanunun verdiği yetkiye dayanmadan spor müsabakalarına dayalı bahis veya şans oyunu oynatmayı, yurt dışında oynatılan bu oyunların Türkiye'den oynanmasına imkân sağlamayı, bunlarla bağlantılı para nakline aracılık etmeyi ve kişileri reklamla veya başka yollarla bu oyunları oynamaya teşvik etmeyi suç olarak düzenler; bu oyunları oynayanlara da idari yaptırım öngörür. Kanun metninde yetkili kurum olarak Spor Toto Teşkilat Başkanlığı anılır ([Kanun metni, mevzuat.gov.tr](https://www.mevzuat.gov.tr/MevzuatMetin/1.3.7258.pdf)). Diğer şans oyunları (ör. piyango) ayrı düzenlemelere tabidir. Açık sorular: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Düzenlenmiş sektörlerde reklam".
>
> **Bu rehberin kapsamı:** Yalnız Türkiye'de yetkili, lisanslı operatörlerin veya bahsin yasal olduğu yabancı pazarlarda o pazarın izinli operatörlerinin rakip analizi içindir. Türkiye'de yetkisi olmayan bir bahis veya casino sitesinin pazarlamasını model alma, ona trafik, ortaklık bağlantısı, içerik veya reklam üretme; bu skill bunlara yardım etmez. Yetkili bir operatörün reklamı da ayrıca kısıtlıdır. Her adımda yasal durumu resmî kaynaktan ve bir hukukçudan teyit et; `pazarlama:pazarlama-mevzuati` skill'i bu konuyu ayrıca işlemiyor. Kesin hüküm verilmez; hukuki tavsiye değildir.

Yasal durum ülkeye, eyalete ve ürüne göre değişir ve sık değişir. Bu rehberdeki her şeyi bir başlangıç noktası say; güncel durumu düzenleyiciden doğrula ve hiçbir taktiği hukukçuya sormadan kopyalama.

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

- Ana çağrı olarak oranlar, "bahis yap", "çevirme hakkı", "promosyon kodu" veya "kayıt bonusu"; çoğu zaman bir eyalet (ABD) seçici veya konum kontrolüyle.
- Sorumlu oyun alt bilgileri: yaş sınırı, yardım hattı, lisans numaraları ve düzenleyici adları.
- Sayfada veya uygulama akışında konum ve yaş doğrulama araçları; eyalete (ABD) veya ülkeye özel alt alan adları veya yollar.
- Çekiliş ve sosyal casinolarda "satın alma gerekmez" dili ve iki ayrı sanal para birimi (biri oyun için, biri ödüle çevrilebilir).
- `teardown.mjs detect <alan-adı>` bahis ve oran dilini, yatırım eşleme tekliflerini, sorunlu oyun yardım hatlarını ve çekiliş şartlarını işaretler. Sektörü kullanıcıyla doğrula ve hedefin hangi pazarda hangi izinle çalıştığını en başta belirle.

## Burada büyümeyi ne sürükler

- **Büyüme, açılışlardır.** Her yeni eyalet (ABD), il veya ülke izni bir pazarı bir anda açar; genellikle açılış günü bir bonus savaşıyla. Eğriyi önce açılış tarihleriyle hizala.
- **Edinme bonusla yürür ve pahalıdır.** Yeni müşteri teklifleri, oran artırımları ve yatırım eşlemeleri kaydı sürükler; bu yüzden müşteri edinme maliyeti ve bonus istismarı ekonomiyi belirler. Pazar olgunlaştıkça tekliflerin nasıl küçüldüğüne bak.
- **Ortaklık siteleri ana kanaldır.** İnceleme, oran karşılaştırma ve tahmin siteleri yatıran oyuncu başına veya gelir payıyla komisyon alır. Bu sitelerdeki yer çoğu zaman satın alınır; ortakların kendi izni veya kaydı gerekebilir.
- **Elde tutma ürün ve promosyondur.** Aynı maçta kombine bahis, canlı bahis, sadakat kademeleri ve kişiselleştirilmiş promosyonlar oyuncuyu tutar. Casinonun yasal olduğu yerde bahisten casinoya çapraz satış büyük bir kaldıraçtır.
- **Çekiliş ve tahmin piyasası modelleri**, lisanslı ürünlerin yasal olmadığı yerlerde büyüdü ve ikisi de hızla değişen hukuki itirazlarla karşı karşıya (orijinal pakete göre birkaç ABD eyaleti 2025'te çekiliş casinolarını yasakladı).

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Pazara göre izin ve açılış tarihleri | Düzenleyicilerin izin listeleri ve basın bültenleri, hedefin "nerede faaliyet gösteriyoruz" sayfası ve onun üzerinde `teardown.mjs history <url>` | Gerçek büyüme zaman çizelgesi; her açılış `hamleler.csv`'de bir hamle olur. İzin kaydını bulamıyorsan analizi durdur ve kullanıcıya söyle |
| ★ Düzenleyici gelir ve hacim raporları | Orijinal pakete göre birçok ABD eyalet düzenleyicisinin operatöre göre yayımladığı aylık raporlar (yalnız o pazarlar) | Tahmin değil, tarihli gelir, bahis hacmi ve pazar payı |
| Karşılama teklifi geçmişi | Promosyon sayfalarında `teardown.mjs history <url>` ve `teardown.mjs hero <url>`; yasal pazarlardaki ortaklık sitelerinin arşivlenmiş teklif listeleri | Aya ve pazara göre teklif büyüklüğü ve yapısı; değişiklikler hamle olur |
| ★ Ortaklık ayak izi | Oran karşılaştırma ve inceleme siteleri, ortaklık programı sayfası ve izleme parametreli ortaklık bağlantıları | Edinmenin ne kadarının ortaklar üzerinden yürüdüğü ve hangi sitelerin onları ilk sıraya koyduğu |
| Promosyon kodu kampanyaları | Reklamlarındaki, sponsorluklarındaki ve içerik üreticisi içeriklerindeki kodlar | Hangi ortakların izlenebilir kod aldığı; ölçtükleri kanalları gösterir |
| Sponsorluklar ve iş ortaklıkları | Takım, lig, medya ve mekân ortaklığı duyuruları | Pazara göre marka harcaması; çoğu zaman açılışlara denk gelir |
| Ücretli reklamlar | `teardown.mjs sc-ads <ad> --domain <alan-adı>` ve reklam kütüphaneleri | Kreatif, teklifler ve hedefledikleri pazarlar; orijinal pakete göre reklam platformları şans oyunu reklamına yalnız sertifikalı reklam verenlere izin verir |
| Uygulama mağazası varlığı | Ülkeye göre mağaza sayfaları ve eyalet (ABD) uygunluk notları | Gerçek paralı uygulamanın nerede yayında olduğu ve puan eğilimi |
| Ürün lansmanları | Değişiklik günlükleri, uygulama sürüm notları, basın | Kombine bahis, canlı bahis, casino eklentileri ve yeni sporlar; tarihli hamleler |
| Sorumlu oyun özellikleri | Yatırım limitleri, mola ve kendini dışlama sayfaları | Düzenleyicilerin ve ortakların denetlediği uyum duruşu |
| Halka açık şirket bildirimleri | ABD'de listelenmiş operatörler için `teardown.mjs filings <şirket>` (yalnız ABD şirketleri); başka borsalarda o ülkenin bildirim sistemi | Müşteri sayıları, promosyon harcaması ve pazar pazar sonuçlar |

## İçeriden bakmak

- Yalnız kullanıcının onayıyla, gerçek kimliğiyle ve yalnız kullanıcı yasal yaştaysa ve ürünün yasal olduğu yerdeyse. Konum kontrolleri bir nedenle vardır; asla VPN veya sahte konumla aşma.
- **Türkiye'de yetkisi olmayan bir siteye asla kaydolma, para yatırma veya bahis oynama**, araştırma amacıyla bile: bu oyunları oynamak da yaptırıma tabidir (bkz. yukarıdaki uyarı). Böyle bir siteyi yalnız herkese açık sayfalardan, oynamadan incele ve kullanıcıya hedefin yasal durumunun belirsiz olduğunu söyle.
- Yasal ve izinli bir operatörde: kaydı kimlik doğrulama adımına kadar yürü ve kullanıcı daha ileri gitmeyi onaylamadıkça dur. Teklif şartlarının, çevrim şartlarının ve gösterilen sorumlu oyun uyarılarının ekran görüntüsünü al.
- Açık onay ve belirli bir tutar olmadan para yatırma veya bahis yapma. Bonusları asla birden fazla hesapla alma; bu bonus istismarıdır ve şartları çiğner.
- Kullanıcı izin verirse tanıtım e-postalarını, SMS'leri ve bildirimleri 30 gün kaydet; kayıttan sonra ne kadar hızlı geldiklerini not et. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **İzin:** Paralı ürünler ve pazarlamaları yalnız operatörün izinli olduğu yerde yasaldır. Yasal olmadığı bir pazara pazarlama yapmak o ülkenin yasasını çiğneyebilir; Türkiye için yukarıdaki uyarıya bak. Hukukçuya danış.
- **Reklam kuralları:** Orijinal paket ABD'de eyalet düzenleyicilerinin reklam kurallarını (yaş sınırları, "risksiz" iddiaları, üniversite hedefleme) ve sektörün sorumlu pazarlama kodunu, İngiltere'de Kumar Komisyonu ile reklam kodlarını ve bonus çevrim şartlarına getirilen üst sınırı sayar. Türkiye'de yetkili operatörlerin reklam ve tanıtım kurallarını hukukçudan teyit et.
- **Reşit olmayanları ve kırılgan kişileri asla hedefleme.** Yasal yaşın altındakilere, öğrenci kampüslerine veya kendini dışlamış oyunculara pazarlama yok. Sorunlu oyun alışkanlığı olan kişileri hedeflemeye dayanan hiçbir taktiği kopyalama.
- **Reklam platformları:** Orijinal pakete göre Google şans oyunu reklam verenlerinin sertifikalı olmasını, Meta önceden yazılı izin ister ve ikisi de hedeflemeyi ülkeye ve eyalete göre sınırlar; güncel resmî politika sayfasını kontrol et.
- **Ortaklar ve teklif şartları:** Birçok düzenleyici operatörü ortaklarının iddialarından sorumlu tutar, bazıları ortakların kaydolmasını ister. Teklif şartları açık ve yanıltıcı olmamalıdır.
- **Çekiliş ve sosyal casinolar:** Yasal durum ülkeye ve eyalete göre farklıdır ve hızla değişir; güncel hukuki görüş almadan modeli kopyalama. Türkiye'de kurayla ödül dağıtan kampanyaların genel kuralları için `pazarlama:pazarlama-mevzuati` → `references/cekilis-ve-kampanya.md`; bu, bahis veya şans oyunu ürünleri için bir izin değildir.
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

Yalnız yetkili bir operatör için, ürünün yasal olduğu pazarda ve her biri mevzuat ve hukukçu kontrolünden sonra (bkz. [../taktik-yonlendirme.md](../taktik-yonlendirme.md)):

| Taktik | Hangi skill'le |
|---|---|
| Yeni her pazar için tarihli teklif ve iş ortağı planıyla açılış el kitabı | `pazarlama:lansman` (henüz yayımlanmadıysa orijinal paketteki `launch`), `pazarlama:teklif-tasarimi` |
| Şartları açık ve uyumlu bir ortaklık programı | `pazarlama:tavsiye-programi` |
| Yerel takımlar ve etkinliklerle pazara özel açılış sayfaları | `pazarlama:programatik-seo`, `pazarlama:site-mimarisi` |
| İzlenebilir kodlarla iş ortaklığı ve sponsorluk etkinleştirmeleri | `pazarlama:ortak-pazarlama` (henüz yayımlanmadıysa orijinal paketteki `co-marketing`), `pazarlama:atif-modeli` |
| Spor takvimine bağlı yaşam döngüsü promosyonları (onaylı alıcılara) | `pazarlama:eposta-akislari`, `pazarlama:sms-ve-whatsapp` |
| Karşılaştırma ve inceleme sitelerinde varlık | `pazarlama:karsilastirma-sayfalari`, `pazarlama:baglanti-kazanma` |

## Sorulacak ölçütler

- **İlk kez yatıranlar:** pazara ve kanala göre para yatıran yeni oyuncular.
- **Müşteri edinme maliyeti:** yalnız medya değil, bonus maliyeti dâhil.
- **Bahis hacmi ve operatör payı:** yatırılan toplam tutar ve operatörün tuttuğu pay.
- **Net oyun geliri:** promosyon kredilerinden sonraki gelir.
- **Promosyon yoğunluğu:** promosyon harcamasının brüt gelire oranı.
- **Elde tutma ve çapraz satış:** 30 ve 90 gün sonra aktif oyuncular ve birden fazla ürün kullananların payı.
- **Edinmede ortaklık payı.**

## Türkiye notu

- **Önce yasal durum:** Hedef Türkiye'de faaliyet gösteriyorsa, yetkili kurumun yetkilendirdiği bir kanal olup olmadığını resmî kaynaklardan (yetkili kurumun sitesi, Resmî Gazete, mevzuat.gov.tr) ve bir hukukçudan teyit et. Teyit edilemiyorsa analizi durdur; kullanıcıya bunun neden yapılamayacağını açıkla.
- **Erişim engeli:** Kanun, bu suçlarla ilgili olarak internet yayınlarına erişimin engellenmesi hükümlerinin uygulanacağını söyler (aynı kaynak). Sık değişen alan adları ve "güncel giriş" sayfaları yetkisiz faaliyetin işaretidir; bunları model alınacak bir büyüme taktiği olarak okuma.
- **Tipik kanallar (yalnız yetkili operatörler için gözlem):** Spor sponsorlukları, uygulama mağazası, spor içerikleri. Telegram kanalları, içerik üreticisi kodları ve "bonus veren site" listeleri gibi kanallar Türkiye'de ciddi hukuki risk taşır; bu kanallarda reklam veya tanıtım planlanmaz.
- **Yurt dışı pazarlar:** Bahsin yasal olduğu bir pazarda izinli bir operatörü inceliyorsan o pazarın düzenleyicisini ve oradaki bir hukukçuyu esas al; ABD ve İngiltere kuralları için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/gambling-betting.md) (İngilizce).
