# Kripto ve Web3: Çözümleme Rehberi

Bu rehberi kripto varlık alım satım platformları, cüzdanlar, merkeziyetsiz finans (DeFi) protokolleri, birinci ve ikinci katman ağlar ile NFT veya token projeleri için yükle. Kripto, büyüme kanıtının büyük kısmının tasarım gereği herkese açık olduğu tek sektördür: işlemler zincir üzerinde kayıtlıdır, teşvik programları açıkça duyurulur.

★ işaretli sinyaller bu sektörde en çok bilgi veren kanıtlardır (orijinal paketin işaretlemesi).

> **Türkiye'de düzenlenmiş alan.** Kripto varlık hizmetleri ve bunların reklamı ve tanıtımı Türkiye'de düzenlenmiştir ve kurallar sık değişir: alım satım platformları izne bağlıdır, ticari iletişimleri Sermaye Piyasası Kurulu'nun (SPK) belirlediği esaslara tabidir ve yurt dışındaki bir platformun Türkiye'deki kişilere tanıtılması izinsiz faaliyet sayılabilir. SPK'nın yayımladığı listede yer almak tek başına yetkilendirme anlamına gelmez. Kaynaklı ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 2. Bu rehber yalnız rakip analizi içindir: izni veya yasal dayanağı belirsiz bir platformun pazarlamasını model alma; Türkiye'deki kullanıcılara yönelik bir kripto kampanyası kurmadan önce oraya bak ve bir hukukçuya danış. SPK esaslarına göre reklam ve promosyon objektif olmalı; kazanç garantisi, "risksiz" gibi ifadeler ve müşteri kazandırana veya kazandırılan müşteriye menfaat sağlayan (davet kodu) kampanyalar yasaktır ve kurallar bire bir tanıtımda da geçerlidir (aynı dosya, bölüm 2). Kesin hüküm verilmez; hukuki tavsiye değildir. İçerik üreticisinin kendi adına yaptığı paylaşımlar gibi açık kalan küçük noktalar: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Kripto varlık reklam esasları".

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

- Uygulamanın betiklerinde cüzdan bağlantı kütüphaneleri (WalletConnect, RainbowKit, wagmi, ethers, web3.js). `teardown.mjs stack` WalletConnect'i işaretler; diğerleri için uygulama sayfasının kaynağına bak
- "Cüzdan bağla" butonları, protokol arayüzü için `app.` alt alan adları ve blok gezginlerine bağlantılar
- Token kısaltmaları, kontrat adresleri, denetim raporları, GitBook veya Mintlify'da belgeler ve yönetişim forumları (çoğu zaman `gov.` veya `forum.` altında Discourse)
- E-posta kaydından önce Discord, Telegram ve X topluluk bağlantıları
- `teardown.mjs detect <alan-adı>` WalletConnect'i ve cüzdan ile zincir üstü dili işaretler; `teardown.mjs subdomains <alan-adı>` `app.`, `gov.`, `bridge.`, `stake.` açılışlarını tarihiyle gösterir

## Burada büyümeyi ne sürükler

- **Sıçramaların çoğunu teşvikler yaratır.** Puan programları, airdrop'lar, likidite madenciliği ve ücret iadeleri kullanıcıyı hızlı getirir. Asıl soru, teşvik bittikten sonra kaçının kaldığıdır.
- **Piyasa döngüleri her şeyi oynatır.** Bütün kategorideki hareketlilik fiyatlarla birlikte iner çıkar. Herhangi bir hamleye pay vermeden önce hedefi aynı dönemdeki benzerleriyle karşılaştır.
- **Asıl sahip olunan kanal topluluktur.** Discord, Telegram ve X çoğu zaman e-posta veya aramadan daha önemlidir; kurucuların hesapları orantısız erişim taşır.
- **Entegrasyonlar dağıtım kanalıdır.** Cüzdanlarda, toplayıcılarda ve başka protokollerin arayüzlerinde listelenmek pazarlama harcaması olmadan hacim getirir.
- **Alım satım platformları listeleme ve bölgeyle büyür.** Yeni token listelemeleri, yeni ülke izinleri ve itibari paraya giriş yolları kullanıcının yapabileceklerini değiştirir.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Zaman içinde zincir üstü hareketlilik | Blok gezginleri ve herkese açık analiz panoları (Dune, DefiLlama, Token Terminal) | Günlük aktif adres, işlem, hacim ve ücretler: tahmin değil, gerçek kullanım |
| ★ Günlük kilitli toplam değer (TVL) | DeFi protokolleri için DefiLlama | Zincire göre zaman içindeki mevduat. Sıçramalar teşvik başlangıçlarıyla örtüşür |
| ★ Puan ve airdrop duyuruları | Projenin blogu, belgeleri, X hesabı ve yönetişim forumu | Tarihli teşvik hamleleri. Her başlangıç, sezon ve bitiş `hamleler.csv`'de bir hamle olur |
| ★ Teşvik sonrası elde tutma | Bir puan sezonu veya airdrop bittikten sonraki haftalarda zincir üstü hareketlilik | Teşvikin kalıcı kullanıcı mı, yoksa yalnız ödül avcısı hareketliliği mi satın aldığı |
| Yönetişim önerileri | Yönetişim forumu ve oylama platformu (Snapshot, Tally) | Büyüme, hibe, teşvik ve iş ortaklığı bütçeleri; tutar ve tarihleriyle |
| Ekosistem hibeleri | Vakfın hibe sayfası ve duyuruları | Kullanımı büyütmek için hangi geliştiricileri ve entegrasyonları finanse ettikleri |
| Entegrasyon listelemeleri | Cüzdan uygulama dizinleri, toplayıcılar, iş ortağı sayfaları | Dağıtımı nereden aldıkları ve her listelemenin başlangıcı |
| Alım satım platformu listelemeleri | Platformların duyuru sayfaları | Likiditeyi ve erişimi değiştiren tarihli listelemeler |
| Tavsiye ve ortaklık kodları | Tavsiye sayfası; kodlu içerik üreticisi bağlantıları | Ödül yapısı ve kimin tanıttığı |
| ★ Token kilit açılışları ve hazine hareketleri | Belgelerdeki hak ediş takvimi ve gezginlerdeki hazine adresleri | Tarihli arz açılışları ve hazine harcamaları; büyüme atakları çoğu zaman açılışların etrafında kümelenir |
| Ücretli ilgi programları | İçerik üreticisi veya kanaat önderi (KOL) turları, bahsetmeyi ödüllendiren paylaşım sıralamaları, elçi programları | X'teki erişimin satın alınıp alınmadığı; bu paylaşımları organik değil ücretli diye etiketle |
| Zaman içinde topluluk büyüklüğü | Discord ve Telegram üye sayıları, X takipçileri (eski sayılar için Wayback) | Lansmanlar ve teşvikler etrafında topluluk büyümesi |
| Denetimler ve olaylar | Denetim raporları, olay sonrası incelemeler, olay takip siteleri | Büyümeyi durduran saldırılar ve kesintiler |
| Bölgeye göre izin durumu | Hedefin yasal bilgiler veya bölgeler sayfası; düzenleyici kurumların listeleri (Türkiye için yukarıdaki SPK listeleri) | Eklenen veya çıkılan ülkeler, tarihli |

## İçeriden bakmak

- Araştırma için yalnız kullanıcının kontrol ettiği ve onayladığı bir cüzdan kullan. Kurtarma ifadesi (seed phrase) veya özel anahtar asla isteme; kullanıcının incelemediği hiçbir işlemi imzalama.
- Açık onay olmadan, işlem ücretleri dâhil hiçbir fonu taşıma veya harcama.
- İlk kullanımın ekran görüntüsünü al: cüzdan bağlama, ilk eylem çağrısı, puan panosu ve tavsiye çağrısı.
- Alım satım platformlarında hesap açmak kimlik doğrulaması (KYC) demektir. Bunu yalnız kullanıcının gerçek kimliğiyle ve onayıyla yap; izin durumu belirsiz bir platformda hesap açma.
- Bir airdrop'u veya puan programını asla birden fazla cüzdanla toplama, kendi kendine al-sat (wash trade) yapma, hiçbir teşviki istismar etme. Bu, programın kurallarını ve çoğu zaman yasayı çiğner. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Türkiye'deki izin ve tanıtım kuralları:** Yukarıdaki uyarıya bak. Bir token teşvikini, getiri vaadini veya stake programını kopyalamak sermaye piyasası mevzuatı bakımından risk taşıyabilir; bir hukukçuya danış.
- **Reklam platformu politikaları:** Orijinal pakete göre Google Ads birçok ülkede kripto alım satım platformu ve cüzdan reklamları için sertifika ister ve bazı ürünleri tümden yasaklar; Meta çoğu kripto reklamı için önceden yazılı izin veya geçerli bir lisans ister. İkisi de ülkeye göre değişir; güncel resmî politika sayfasını kontrol et.
- **Diğer bölgeler:** Orijinal paket AB'nin MiCA çerçevesini, İngiltere'nin finansal tanıtım rejimini ve ABD'deki menkul kıymet ve stablecoin kurallarını sayar; o pazarlara satıyorsan oradaki bir hukukçu.
- **Yaptırımlar ve KYC kuralları** alım satım platformlarının nerede çalışabileceğini ve kime hizmet verebileceğini sınırlar.
- **Etkileyici açıklaması:** Ücretli tanıtım reklam etiketi taşır: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`. Kripto tanıtımının kendisi ayrıca kısıtlıdır; platformun içerik üreticisine yaptırdığı paylaşımlarda SPK reklam esaslarını uygulamak güvenli yoldur (`references/sektorel-kisitlar.md` bölüm 2).
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

Her taktikten önce düzenleme kontrolü ilk adımdır (bkz. [../taktik-yonlendirme.md](../taktik-yonlendirme.md)).

| Taktik | Hangi skill'le |
|---|---|
| Zincir üstü veya hesap ödüllü tavsiye programı (izin ve mevzuat kontrolünden sonra) | `pazarlama:tavsiye-programi` |
| Dağıtım getiren entegrasyon ve iş ortağı listelemeleri | `pazarlama:ortak-pazarlama` |
| Kurucunun X'te açık geliştirme (build in public) güncellemeleri | `pazarlama:sosyal-medya` |
| Kategorideki "nasıl yapılır" aramalarında sıralanan belgeler ve rehberler (yatırım tavsiyesi dili olmadan) | `pazarlama:icerik-stratejisi`, `pazarlama:programatik-seo` |
| Rolleri ve takdiri belli bir topluluk programı | `pazarlama:topluluk-pazarlama` |
| Yeni özellik, zincir veya sezon için lansman dizisi | `pazarlama:lansman` |

## Sorulacak ölçütler

- **Günlük ve aylık aktif adres:** kontratlarla etkileşen tekil cüzdanlar
- **TVL:** protokole yatırılan değer
- **Hacim ve ücretler:** alım satım veya işlem hacmi ve kazanılan ücretler
- **Teşvik sonrası elde tutma:** bir program bittikten haftalar sonra hâlâ aktif kullanıcı payı
- **Kalıcı kullanıcı başına maliyet:** teşvik harcamasının sonradan hâlâ aktif olan kullanıcılara oranı
- **Doğrulanmış hesaplar:** alım satım platformlarında KYC'yi tamamlayıp bakiye yükleyen hesaplar

## Türkiye notu

- **Resmî kaynak:** Türkiye'deki bir alım satım platformunu inceliyorsan önce SPK'nın kripto varlık hizmet sağlayıcıları bölümündeki listelerde (faaliyette bulunanlar, tasfiye sürecinde olanlar ve diğerleri) durumunu ve tarihini kaydet. Liste geçicidir ve değişir; her izlemede yeniden kontrol et.
- **Halka açık şirketler:** Kripto iş koluna giren halka açık şirketlerde KAP özel durum açıklamaları tarihli hamle kaynağıdır (okuma kuralları `pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md`).
- **Tipik kanallar:** Telegram ve X toplulukları, YouTube'daki Türkçe kripto içerikleri ve tavsiye kodları. Bu kanallarda ücretli tanıtımı organik içerikten ayır; yatırım tavsiyesi niteliğindeki içerikler ayrıca risklidir.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD ve diğer bölge kuralları için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/crypto-web3.md) (İngilizce) ve o ülkedeki bir hukukçu.
