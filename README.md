# marketingskills-tr

Claude Code için Türkiye'ye uyarlanmış pazarlama becerileri (skill): e-ticaret, SEO, reklam, abonelik, mobil uygulama ve Türk mevzuatı (KVKK, İYS, Tüketici Kanunu).

Skill, Claude'a belli bir işi nasıl yapacağını anlatan hazır bir yönerge dosyasıdır. Siz "fiyatlarımı gözden geçir" dersiniz; Claude ilgili skill'i açar ve o yönergeye göre çalışır.

Bu repo, Corey Haines'in [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) paketinin (MIT) Türkiye uyarlamasıdır. Skill'ler yalnızca çevrilmez; ABD'ye özgü yasa, ödeme altyapısı, platform ve örnekler Türkiye karşılıklarıyla değiştirilir.

> **Durum:** 55 skill'in tamamı hazır (53'ü orijinalden uyarlandı, 2'si Türkiye'ye özel). Repo şu an özel (private); herkese açılma tarihi henüz kesinleşmedi.

## Kimler için

- Küçük işletme sahipleri ve e-ticaret satıcıları (kendi site, Trendyol, Hepsiburada vb.)
- SaaS ve abonelik ürünü yapanlar
- Mobil uygulama geliştiricileri
- Yazılımcı olmayanlar dahil: komut satırı bilmeniz gerekmez, Claude'a yaptırabilirsiniz.

## Kurulum

Önce [Claude Code](https://code.claude.com/docs/en/quickstart) ve [Python](https://www.python.org/downloads/) 3.9 veya üstü kurulu olmalı.

### Yöntem 1: Kendiniz kurun

1. Bu repoyu zip olarak indirip açın ya da klonlayın.
2. Klasörde şunu çalıştırın:
   ```
   python install.py
   ```
3. Hangi projeye kurulacağını sorar; kurmak istediğiniz projenin klasör yolunu yazın. Boş bırakamazsınız; indirdiğiniz paketin kendi klasörü de kabul edilmez (beceriler paketin içine değil, sizin projenize kurulur).
4. Sonunda Claude Code'u yeniden başlatın (ya da `/reload-plugins` yazın).

Windows'ta `python` komutu çalışmazsa `py install.py` deneyin. Betiğe çift tıklayarak çalıştırmayın; pencere sonucu okuyamadan kapanır, komutu bir terminalde çalıştırın.

Kurulum, skill'leri yalnızca seçtiğiniz projeye ekler. Başka projelerde plugin "kapalı" görünür ve çalışmaz.

Kurulum ayrıca projenin `.claude/settings.json` dosyasına `skillListingBudgetFraction: 0.03` yazar. Claude Code skill listesini sınırlı bir bütçeyle gösterir; bu pakette 55 skill olduğundan, bütçe yetmezse bazı skill'lerin açıklaması gizlenir ve Claude o skill'leri açmaz. Ayar yalnız kurulan projeyi etkiler; daha yüksek bir değeriniz varsa değiştirilmez.

Kullanabileceğiniz seçenekler:

| Seçenek | Ne yapar |
|---|---|
| `--proje "<yol>"` | Kurulacak proje klasörünü sormadan verir |
| `--kontrol` | Yalnız durumu gösterir, hiçbir şey yazmaz |
| `--kaldir` | Plugin'i projeden kaldırır |
| `--evet` | Onay sormaz |
| `--guncelleme evet` / `hayir` | Otomatik güncelleme sorusunu sormadan cevaplar |

### Yöntem 2: Claude'a yaptırın

Bu repoyu indirin, Claude Code'u repo klasöründe açın ve şunu yazın:

> Bu repoyu README'sine göre projeme kurmak istiyorum.

#### Claude için adımlar

Bu bölüm Claude içindir. Kullanıcı kurulumu istediğinde şunları sırayla yap:

1. Kullanıcıya hangi projeye kurulacağını sor ve projenin klasör yolunu al. Tahmin etme.
2. Repo klasöründe `python install.py --proje "<yol>"` komutunu çalıştır.
3. Komutun çıktısındaki "MADE BY FALCREB" yazısını kullanıcıya bir kod bloğu içinde göster (komut çıktısı kullanıcıya görünmeyebilir):

```
███╗   ███╗ █████╗ ██████╗ ███████╗    ██████╗ ██╗   ██╗
████╗ ████║██╔══██╗██╔══██╗██╔════╝    ██╔══██╗╚██╗ ██╔╝
██╔████╔██║███████║██║  ██║█████╗      ██████╔╝ ╚████╔╝
██║╚██╔╝██║██╔══██║██║  ██║██╔══╝      ██╔══██╗  ╚██╔╝
██║ ╚═╝ ██║██║  ██║██████╔╝███████╗    ██████╔╝   ██║
╚═╝     ╚═╝╚═╝  ╚═╝╚═════╝ ╚══════╝    ╚═════╝    ╚═╝

███████╗ █████╗ ██╗      ██████╗██████╗ ███████╗██████╗
██╔════╝██╔══██╗██║     ██╔════╝██╔══██╗██╔════╝██╔══██╗
█████╗  ███████║██║     ██║     ██████╔╝█████╗  ██████╔╝
██╔══╝  ██╔══██║██║     ██║     ██╔══██╗██╔══╝  ██╔══██╗
██║     ██║  ██║███████╗╚██████╗██║  ██║███████╗██████╔╝
╚═╝     ╚═╝  ╚═╝╚══════╝ ╚═════╝╚═╝  ╚═╝╚══════╝╚═════╝
```

4. Kurulumdan önce kullanıcıya, bu katalog için otomatik güncellemeyi kendi Claude Code ayarlarında açmak isteyip istemediğini sor (komut etkileşimsiz çalıştığı için betik kendisi soramaz); cevaba göre komuta `--guncelleme evet` veya `--guncelleme hayir` ekle.
5. Hata çıkarsa hatayı sade Türkçeyle anlat; sessizce geçme.
6. Bitince kullanıcıdan Claude Code'u yeniden başlatmasını (ya da `/reload-plugins` yazmasını) iste ve bir sonraki bölümdeki ilk işi öner.

### Güncelleme ve otomatik güncelleme hakkında dürüst not

Claude Code, üçüncü taraf kataloglarda otomatik güncellemeyi varsayılan olarak kapalı tutar. Kurulum betiği projenin `.claude/settings.json` dosyasına `autoUpdate: true` yazar ve isterseniz aynısını kendi kullanıcı ayarınıza da ekler; ancak bu iki ayarın gerçekten işlediğini doğrulayamadık. Bu yüzden güvenilir yol elle güncellemedir:

- `python install.py --proje "<yol>"` komutunu aynı proje yoluyla tekrar çalıştırın. Plugin zaten kuruluysa betik kataloğu yeniler ve plugin'i günceller (`claude plugin marketplace update` ve `claude plugin update` komutlarını sizin yerinize çalıştırır); sonunda "güncellendi" ya da "zaten güncel" yazar. Ardından Claude Code'u yeniden başlatın.
- Ya da Claude Code'da `/plugin` yazın, **Marketplaces** bölümüne bakın ve oradaki otomatik güncelleme anahtarının durumunu kontrol edip gerekirse açın.

Plugin'in sürümü commit numarasından (SHA) türetilir; yani ana dalda yapılan her yayın, güncelleme komutuyla size ulaşır.

## İlk iş: işletme bilgisi

Kurulumdan sonra Claude'a şunu söyleyin:

> İşletme bilgilerimi hazırla

`urun-pazarlama` skill'i size ürününüzü, müşterinizi, rakiplerinizi ve satış kanallarınızı sorar; cevapları projenizde `.agents/urun-pazarlama.md` dosyasına yazar. Diğer skill'ler çalışmaya başlarken bu dosyayı okur; böylece her seferinde işletmenizi baştan anlatmanız gerekmez.

## Deneme cümleleri

Kurulumdan sonra bunları deneyebilirsiniz:

- "İşletme bilgilerimi hazırla" (`urun-pazarlama`)
- "Instagram çekilişi yapmak istiyorum, nelere dikkat etmeliyim?" (`pazarlama-mevzuati`)
- "Fiyatlarımı gözden geçir: aylık 99 TL, yıllık 799 TL planım var, nasıl yapılandırmalıyım?" (`fiyatlandirma`)
- "Uygulamam için aylık/yıllık abonelik paywall ekranı tasarla" (`odeme-duvari`)
- "App Store ve Google Play sayfamı arama sonuçlarında daha görünür yapmak istiyorum" (`uygulama-magazasi`)
- "Uygulamama yeni giren kullanıcıların ilk deneyimini nasıl iyileştirebilirim?" (`ilk-kullanim`)
- "Üyelik formum çok uzun, kayıt oranını artırmak için sadeleştirmek istiyorum" (`kayit-akisi`)
- "Abonelerim çok iptal ediyor, vazgeçirme akışı kurmak istiyorum" (`abone-kaybi`)
- "Yeni üyeler için 5 e-postalık bir karşılama serisi yaz" (`eposta-akislari`)
- "Müşterilerime WhatsApp ve SMS ile kampanya duyurusu göndermek istiyorum" (`sms-ve-whatsapp`)
- "Ürün sayfamda ziyaretçi çok ama sepete ekleyen az, dönüşümü nasıl artırırım?" (`donusum-optimizasyonu`)
- "Ana sayfam için satış odaklı bir başlık ve açıklama metni yaz" (`metin-yazarligi`)
- "Bu ürün açıklamasını sadeleştir ve düzelt: ..." (`metin-duzeltme`)
- "Bayram öncesi kampanya için nasıl bir teklif kurgulamalıyım?" (`teklif-tasarimi`)
- "Sitemde ilk girişte çıkan açılır pencereyi nasıl tasarlamalıyım?" (`acilir-pencereler`)
- "Ürün sayfalarımda arama sonucunda yıldız ve fiyat görünsün, yapısal veri nasıl eklenir?" (`yapisal-veri`)
- "Sitemin SEO denetimini yap, nerede sorun var?" (`seo-denetimi`)
- "Online mağazamın kategori ve menü yapısını nasıl kurmalıyım?" (`site-mimarisi`)
- "Sitemde ölçüm kurulumunu yapmak ve GA4 raporlarını okumak istiyorum" (`analitik`)
- "Satışlarımı Google ve Meta reklamlarında izlemek için dönüşüm takibi kurmak istiyorum" (`donusum-takibi`)
- "Sitemin ChatGPT ve Google yapay zeka özetlerinde görünmesini istiyorum" (`yapay-zeka-seo`)
- "Aylık 20.000 TL bütçeyle Google ve Meta reklamı nasıl yönetmeliyim?" (`reklam-yonetimi`)
- "Meta reklamı için 5 farklı görsel ve metin varyasyonu hazırla" (`reklam-kreatifi`)
- "Trendyol'daki ürün sayfamı başlık, görsel ve açıklama açısından iyileştir" (`pazaryeri-listeleme`)
- "Mevcut müşterilerime ne sormalıyım, ürünümü neden aldıklarını nasıl öğrenirim?" (`musteri-arastirmasi`)
- "Ana rakibimin güçlü ve zayıf yanlarını çıkarmak istiyorum" (`rakip-profili`)
- "Rakibime alternatif arayanlar için bir karşılaştırma sayfası hazırla" (`karsilastirma-sayfalari`)
- "Müşterilerin satın alma kararını etkileyen psikolojik ilkeler neler, mağazamda nasıl kullanırım?" (`pazarlama-psikolojisi`)
- "Butik otelim için üç aylık bir blog içerik planı çıkar" (`icerik-stratejisi`)
- "Her şehir için ayrı sayfa üreterek aramada yer almak istiyorum" (`programatik-seo`)
- "Sitem için başka sitelerden nasıl bağlantı alabilirim?" (`baglanti-kazanma`)
- "E-posta listem için indirilebilir bir rehber hazırlamak istiyorum" (`lead-miknatisi`)
- "Sitemde ziyaretçi çekecek ücretsiz bir hesaplama aracı yapmak istiyorum" (`ucretsiz-araclar`)
- "Müşterilerim arkadaşlarını getirsin, tavsiye programı nasıl kurarım?" (`tavsiye-programi`)
- "Ana sayfadaki düğme renginin satışa etkisini A/B testiyle ölçmek istiyorum" (`ab-testi`)
- "Satışlarım hangi reklamdan ya da kanaldan geliyor, nasıl anlarım?" (`atif-modeli`)
- "Instagram ve TikTok için haftalık içerik takvimi hazırla" (`sosyal-medya`)
- "Ürün tanıtımı için 30 saniyelik kısa bir video senaryosu yaz" (`video`)
- "Ürünlerim için pazarlama görseli hazırlatmak istiyorum, nasıl tarif ederim?" (`gorsel`)
- "Mikro influencer'larla işbirliği yapmak istiyorum, nasıl ilerlemeliyim?" (`etkileyici-pazarlama`)
- "Rakibimin neden hızlı büyüdüğünü çözümlemek istiyorum" (`rakip-buyume-analizi`)
- "Önümüzdeki çeyrek için küçük bir ekiple pazarlama planı hazırla" (`pazarlama-plani`)
- "Elimde az zaman ve bütçe var, pazarlamada sırada ne denesem?" (`pazarlama-fikirleri`)
- "Her hafta rakip fiyatlarını ve reklam sonuçlarını kendiliğinden kontrol eden bir yapay zekâ döngüsü kurmak istiyorum" (`pazarlama-donguleri`)
- "Fiyatı artırma kararıma farklı uzman gözüyle bakar mısın, pazarlama kurulu topla" (`pazarlama-kurulu`)
- "Mobil uygulamamı lansmana hazırlıyorum, bekleme listesinden lansman gününe nasıl ilerlemeliyim?" (`lansman`)
- "Yazılım ürünümü hangi girişim dizinlerine ve listelere kaydetmeliyim?" (`dizin-kayitlari`)
- "Yeni ürünüm için bir basın bülteni yazmak ve gazetecilere ulaşmak istiyorum" (`halkla-iliskiler`)
- "Sektör fuarında stant açacağız, öncesinde ve sonrasında neler yapmalıyız?" (`etkinlikler`)
- "Kullanıcılarım için bir Discord topluluğu kurmak istiyorum, nasıl başlarım?" (`topluluk-pazarlama`)
- "Tamamlayıcı bir markayla ortak kampanya yapmak istiyorum, nasıl yaklaşmalıyım?" (`ortak-pazarlama`)
- "Tanımadığım şirketlere satış e-postası yazmak istiyorum, nasıl bir yapı kurmalıyım?" (`soguk-eposta`)
- "Ürünüme uygun potansiyel müşterileri nerede ve nasıl bulurum?" (`musteri-adayi-bulma`)
- "Satış ekibim için ürün sunumu ve rakip karşılaştırma kartı hazırla" (`satis-destegi`)
- "Pazarlama ve satış ekiplerinin müşteri adayı devrini nasıl düzenlerim?" (`gelir-operasyonlari`)

## Skill listesi

"Orijinal", [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) paketindeki karşılık adıdır. Tabloyu `esleme.json` dosyası belirler.

- ✅ Hazır: yüklenir ve çalışır. Orijinalde karşılığı olmayan iki skill "Türkiye'ye özel" olarak işaretlidir.

| Skill | Ne işe yarar | Orijinal | Durum |
|---|---|---|---|
| `urun-pazarlama` | İşletme bilgi dosyasını hazırlar: ürün, hedef müşteri, rakipler, marka sesi | `product-marketing` | ✅ Hazır |
| `pazarlama-mevzuati` | KVKK, İYS, Tüketici Kanunu, reklam, çekiliş, telif ve marka (FSEK/SMK) ile sektörel kısıtlara kaynaklı başvuru | yok (Türkiye'ye özel) | ✅ Hazır (Türkiye'ye özel) |
| `fiyatlandirma` | Fiyat, paket ve plan yapısı kararları | `pricing` | ✅ Hazır |
| `odeme-duvari` | Uygulamada ücretsiz kullanımdan aboneliğe geçiş ekranları | `paywalls` | ✅ Hazır |
| `uygulama-magazasi` | App Store ve Google Play sayfası optimizasyonu (ASO) | `aso` | ✅ Hazır |
| `ilk-kullanim` | Yeni kullanıcının ilk deneyimi ve alışma süreci | `onboarding` | ✅ Hazır |
| `kayit-akisi` | Kayıt ve üyelik formlarını sadeleştirme | `signup` | ✅ Hazır |
| `abone-kaybi` | Abonelik iptallerini azaltma, vazgeçirme akışları | `churn-prevention` | ✅ Hazır |
| `eposta-akislari` | Otomatik e-posta serileri ve bültenler | `emails` | ✅ Hazır |
| `sms-ve-whatsapp` | SMS ve WhatsApp ile müşteri iletişimi | `sms` | ✅ Hazır |
| `donusum-optimizasyonu` | Sayfa, form ve ekranlardan daha fazla satış/kayıt alma | `cro` | ✅ Hazır |
| `metin-yazarligi` | Satış ve sayfa metni yazımı | `copywriting` | ✅ Hazır |
| `metin-duzeltme` | Mevcut metinleri sadeleştirme ve düzeltme | `copy-editing` | ✅ Hazır |
| `seo-denetimi` | Sitenin arama motoru sorunlarını bulma | `seo-audit` | ✅ Hazır |
| `yapisal-veri` | Arama sonuçlarında zengin görünüm için yapısal veri | `schema` | ✅ Hazır |
| `yapay-zeka-seo` | Yapay zeka arama araçlarında görünür olma | `ai-seo` | ✅ Hazır |
| `site-mimarisi` | Sayfa yapısı, menü ve iç bağlantı planı | `site-architecture` | ✅ Hazır |
| `analitik` | Ölçüm kurulumu ve rapor okuma | `analytics` | ✅ Hazır |
| `donusum-takibi` | Satış ve kayıtları reklam/analitik araçlarında izleme | `conversion-tracking` | ✅ Hazır |
| `reklam-yonetimi` | Ücretli reklam kampanyası kurma ve yönetme | `ads` | ✅ Hazır |
| `reklam-kreatifi` | Reklam görseli ve metni üretme, deneme | `ad-creative` | ✅ Hazır |
| `acilir-pencereler` | Açılır pencere ve banner tasarımı | `popups` | ✅ Hazır |
| `teklif-tasarimi` | Kampanya ve teklif kurgusu | `offers` | ✅ Hazır |
| `pazaryeri-listeleme` | Trendyol, Hepsiburada gibi pazaryerlerinde ürün sayfası | yok (Türkiye'ye özel) | ✅ Hazır (Türkiye'ye özel) |
| `icerik-stratejisi` | Blog ve içerik planı | `content-strategy` | ✅ Hazır |
| `programatik-seo` | Çok sayıda sayfayı şablonla üretip aramada yer alma | `programmatic-seo` | ✅ Hazır |
| `baglanti-kazanma` | Başka sitelerden bağlantı alma | `link-building` | ✅ Hazır |
| `sosyal-medya` | Sosyal medya içerik ve paylaşım planı | `social` | ✅ Hazır |
| `video` | Pazarlama videosu fikri ve senaryosu | `video` | ✅ Hazır |
| `gorsel` | Pazarlama görselleri üretimi | `image` | ✅ Hazır |
| `etkileyici-pazarlama` | Influencer işbirlikleri | `influencer-marketing` | ✅ Hazır |
| `musteri-arastirmasi` | Müşteriyi dinleme ve araştırma | `customer-research` | ✅ Hazır |
| `rakip-profili` | Rakip profili çıkarma | `competitor-profiling` | ✅ Hazır |
| `karsilastirma-sayfalari` | Rakiple karşılaştırma ve alternatif sayfaları | `competitors` | ✅ Hazır |
| `rakip-buyume-analizi` | Rakibin büyüme yöntemlerini çözümleme | `reverse-engineer-marketing` | ✅ Hazır |
| `pazarlama-psikolojisi` | Satın alma davranışını etkileyen ilkeler | `marketing-psychology` | ✅ Hazır |
| `ab-testi` | A/B testi tasarlama ve sonuç okuma | `ab-testing` | ✅ Hazır |
| `atif-modeli` | Satışın hangi kanaldan geldiğini belirleme | `attribution` | ✅ Hazır |
| `tavsiye-programi` | Müşteri tavsiye ve ortaklık programları | `referrals` | ✅ Hazır |
| `lead-miknatisi` | E-posta karşılığı ücretsiz içerik hazırlama | `lead-magnets` | ✅ Hazır |
| `ucretsiz-araclar` | Müşteri çeken ücretsiz hesaplayıcı ve araçlar | `free-tools` | ✅ Hazır |
| `pazarlama-plani` | Dönemlik pazarlama planı | `marketing-plan` | ✅ Hazır |
| `pazarlama-fikirleri` | Pazarlama fikri üretme | `marketing-ideas` | ✅ Hazır |
| `pazarlama-donguleri` | Kendini besleyen büyüme döngüleri | `marketing-loops` | ✅ Hazır |
| `pazarlama-kurulu` | Bir karar için çok açıdan değerlendirme | `marketing-council` | ✅ Hazır |
| `lansman` | Ürün ve özellik lansmanı | `launch` | ✅ Hazır |
| `dizin-kayitlari` | Ürün dizinlerine ve listelere kayıt | `directory-submissions` | ✅ Hazır |
| `halkla-iliskiler` | Basın ve medya ilişkileri | `public-relations` | ✅ Hazır |
| `etkinlikler` | Etkinlik ve fuar pazarlaması | `events` | ✅ Hazır |
| `topluluk-pazarlama` | Topluluk kurma ve yönetme | `community-marketing` | ✅ Hazır |
| `ortak-pazarlama` | Başka markalarla ortak kampanya | `co-marketing` | ✅ Hazır |
| `soguk-eposta` | Tanışmadığın kişilere satış e-postası | `cold-email` | ✅ Hazır |
| `musteri-adayi-bulma` | Potansiyel müşteri bulma | `prospecting` | ✅ Hazır |
| `satis-destegi` | Satış ekibi için sunum ve materyal | `sales-enablement` | ✅ Hazır |
| `gelir-operasyonlari` | Satış ve pazarlama süreçlerinin düzeni | `revops` | ✅ Hazır |

## Mevzuat uyarısı

`pazarlama-mevzuati` skill'i bilgilendirme amaçlıdır; **hukuki tavsiye değildir.** Mevzuat sık değişir. Skill; telif ve marka (FSEK/SMK) ile düzenlenmiş sektörlerin (sağlık, finans, alkol vb.) kısıtlarını da kapsar. İçindeki her bilgi bir doğrulama tarihiyle verilir; karar vermeden önce resmî metinleri (Resmî Gazete, ilgili kurumun sitesi) kontrol edin. Riskli ya da büyük kararlarda bir avukata danışın.

**Doğrulanmamış ve yoruma açık konular.** Skill'in henüz kesin cevap vermediği konular [`teyit-gerekenler.md`](skills/pazarlama-mevzuati/references/teyit-gerekenler.md) dosyasında madde madde tutulur. 2026-12-03 tarihli araştırmada bu listedeki 80 maddenin 17'si resmî kaynaklarla çözüldü, 55'i kısmen çözüldü, 8'i açık kaldı. Skill bu konularda kesin hüküm vermez; "doğrulanmadı" der, varsa güvenli yolu önerir ve kime danışılacağını söyler. Açık kalanlar:

- WhatsApp ile gönderilen tanıtım mesajlarının İYS'de hangi kanal onayıyla değerlendirileceği ve çeşitli mesaj türlerinin (ekip daveti, terk edilen sepet, bekleme listesi vb.) ticari ileti sayılıp sayılmadığı
- Aylık otomatik yenilenen dijital aboneliğin "belirli" mi "belirsiz" süreli mi sayılacağı
- Uygulama mağazası satışlarında cayma ve iade sorumluluğunun geliştirici ile mağaza arasında paylaşımı
- Karşılaştırmalı içerikteki bazı sınır durumlar (ör. rakipten gelen müşterinin çıkış bedelini üstlenmek)
- Yapay zekâ çıktılarının telif durumu (TBMM'de bekleyen bir kanun teklifi var, henüz yürürlükte değil)
- Etkinlik ve fuarda toplanan katılımcı verisi, abone listelerinin devri ve otomatik lead puanlaması

Ayrıca: Yargıtay içtihadı bu araştırmada taranmadı; ceza tutarları, çekiliş bedelleri ve vergi eşikleri gibi rakamlar 2026 için geçerlidir ve her yılbaşında güncellenir.

## Bakım

Orijinal paket sık güncelleniyor. Takip için:

1. **Güncellik kontrolü:** `python scripts/guncellik_kontrol.py` orijinalin güncel sürüm listesini GitHub'dan okur ve bizimkiyle karşılaştırır. Orijinalde sürümü yükselen, yeni eklenen veya silinen skill'leri listeler. Hiçbir şeyi değiştirmez; geride kalan varsa çıkış kodu 1 olur. Bu kontrol her ayın 1'inde GitHub Actions ile kendiliğinden çalışır (`.github/workflows/guncellik-kontrolu.yml`); değişiklik bulursa repoda "Orijinal pakette değişen skill'ler (YYYY-AA)" başlıklı bir issue açar. Actions sekmesinden elle de çalıştırılabilir.
2. **Yeniden uyarlama:** Bir skill geride kaldıysa:
   - Orijinali geçici bir klasöre klonlayın: `git clone https://github.com/coreyhaines31/marketingskills.git`
   - İki commit arasındaki farkı görün: `git diff <eski-commit>..<yeni-commit> -- skills/<orijinal-ad>` (eski commit `esleme.json` içinde yazılıdır)
   - Değişiklikleri Türkçe skill'e Türkiye'ye uyarlayarak işleyin, skill'in `version` değerini artırın, `metadata.upstream_*` alanlarını ve `esleme.json` kaydını güncelleyin.
3. **Yayın:** Plugin'in `plugin.json` dosyasında bilerek `version` alanı yoktur; böylece sürüm commit numarasından türetilir ve her değişiklik kullanıcılara güncelleme olarak ulaşır (sabit bir `version` yazılırsa kullanıcılar o sürümde kalır ve içerik düzeltmeleri onlara gitmez). `version` alanını eklemeyin. Anlamlı sürüm numarası yalnızca git etiketinde (`v0.1.0` gibi), `CHANGELOG.md` içinde ve `marketplace.json` içindeki `metadata.version` alanında tutulur; yayında bunları birlikte güncelleyin ve `claude plugin validate .` çalıştırın (sürüm alanı yok uyarısı beklenen bir uyarıdır).
4. **Doğrulama:** `python scripts/dogrula.py` skill biçimini, yönlendirmeleri, `esleme.json` tutarlılığını, ABD kalıntılarını ve kişisel bilgi sızıntısını denetler. Testler için: `python -m unittest discover -s tests`.
5. **Yıllık tutarlar:** Her yıl yeniden belirlenen tutarlar (KVKK ve Reklam Kurulu cezaları, İYS cezaları, çekiliş başvuru bedeli gibi) satır sonundaki görünmez `<!-- yillik: YYYY -->` işaretiyle hangi yıl için geçerli olduklarını gösterir. Yıl değişince `dogrula.py` bu satırları ve bir yıldan eski `Doğrulama:` tarihlerini **uyarı** olarak listeler (hata sayılmaz). Belirli bir güne göre denemek için: `python scripts/dogrula.py --bugun 2027-01-15`; yalnız eskiyen tutarların listesi için `--eskiyenler-json` ekleyin.
6. **Yıllık tutarların otomatik güncellenmesi:** `.github/workflows/yillik-tutarlar.yml` her ayın 1'inde yılı geçmiş işaret var mı bakar. Varsa GitHub sunucusunda Claude Code'u çalıştırır: Claude yeni tutarları yalnız resmî kaynaklardan (Resmî Gazete, ilgili kurumun sitesi) araştırır, ikinci bir Claude çağrısı her yeni tutarı kaynağında bağımsız olarak kontrol eder; doğrulayıcı, testler ve secret taraması (gitleaks) geçerse `chore/yillik-tutarlar-YYYY-AA` dalından bir PR açılır. **PR kendiliğinden merge edilmez**; kaynaklara bakıp siz merge edersiniz. Bulunamayan tutarlar değişmez ve sonraki ay yeniden denenir; açık bir güncelleme PR'ı varken yeni araştırma yapılmaz. Bir sorun olursa (token yok, araştırma çalışmadı, testler kırıldı) PR yerine issue açılır. Güvenlik için Claude, yazma yetkisi olmayan ayrı bir işte (job) çalışır: yalnız `skills/pazarlama-mevzuati/` altını düzenleyebilir, `.git` ve sistem dosyalarını okuyamaz, yalnız `.gov.tr` sitelerini açabilir. PR'ı açan ikinci iş Claude çalıştırmaz ve yalnız bu klasördeki, repoda zaten var olan `.md` dosyalarını alır.

   Bir kerelik kurulum:
   1. Terminalde `claude setup-token` çalıştırın ve çıkan token'ı kopyalayın (Claude Pro/Max aboneliği gerekir).
   2. `gh secret set CLAUDE_CODE_OAUTH_TOKEN --repo berkantshn/marketingskills-tr` çalıştırıp token'ı yapıştırın. Token'ı hiçbir dosyaya veya sohbete yazmayın.
   3. GitHub'da Settings → Actions → General → "Allow GitHub Actions to create and approve pull requests" kutusunu açın.

   Deneme: Actions sekmesinde "Yıllık tutar güncellemesi" → "Run workflow", `deneme` işaretli ve `bugun` örneğin `2027-01-15`. Deneme modu PR veya issue açmaz; rapor ve değişiklik farkı çalıştırmanın indirilebilir çıktısında (artifact) kalır.
7. **Tetiklenme testi:** `python scripts/tetiklenme_testi.py`, `evals/tetiklenme.json`'daki 80 cümlenin (her skill için en az bir) her birinde Claude'un hangi `pazarlama:` skill'ini açtığını ölçer. Yalnız bu plugin yüklüyken ve kullanıcının diğer ayarları kapalıyken çalışır; ilk skill çağrısında durduğu için ucuzdur ama her cümle bir Claude çağrısıdır, bu yüzden elle çalıştırılır. Ne zaman: bir skill'in `description` alanı değiştiğinde ve orijinal paketten güncelleme alındığında. Seçenekler: `--sadece <skill>`, `--model <ad>`, `--paralel N`, `--json <dosya>`. Son sonuç (2026-12-05): varsayılan modelde 80 cümlede 79, Sonnet'te 80'de 80 doğru (önceki 75/80; tek kaçak, Claude'un doğru skill'in adını yanlış yazması). Tetiklenmenin asıl nedeni açıklama uzunluğuydu: Claude Code skill listesini sınırlı bir bütçeyle gösterir ve uzun açıklamalar yüzünden 55 skill'in 33'ü açıklamasız görünüyordu; açıklamalar en çok 250 karakter tutulur (doğrulayıcı denetler).
8. **Ortak cevap biçimi:** Her `SKILL.md`'de birebir aynı "Cevap biçimi" bloğu bulunur (önce istenen çıktı, uzunluk işe göre, mevzuat notu kısa ve sonda, iç dosya ve skill adları kullanıcıya gösterilmez). Metin `scripts/dogrula.py` içindeki `CEVAP_BICIMI_BLOGU` sabitindedir; değiştirdikten sonra `python scripts/cevap_bicimi_ekle.py` çalıştırın. Doğrulayıcı eksik veya farklı bloğu hata sayar.
9. **Skill'li ve skill'siz karşılaştırma (2026-12-04/05):** 25 gerçekçi soruda kör değerlendirmede skill'li cevaplar 21 soruda kazandı; kaybedilen 4 soru (çerez bandı, mağaza sayfası, kısa pazarlama planı, reklamda müzik) cevap biçimi düzeltmeleriyle yeniden ölçüldü ve dördü de kazanıldı, kazanılan hukuk ağırlıklı 4 soru korundu. Yeni cevaplarda iç dosya adı sızıntısı yok.

## Lisans ve teşekkür

[MIT](LICENSE). Orijinal paket: Copyright (c) 2025 Corey Haines. Türkiye uyarlaması: Copyright (c) 2026 FALCREB.

Bu çalışma, Corey Haines'in açık kaynak paylaştığı emeğe dayanıyor; kendisine teşekkürler.

**Made By FALCREB**

## English summary

Turkish localization of [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) (MIT), a pack of marketing skills for Claude Code. It is not a plain translation: US-specific law, payment providers, platforms and examples are replaced with Turkish equivalents (KVKK, İYS, Consumer Law No. 6502, iyzico/PayTR, Trendyol and so on). All 55 skills are ready (53 adapted from upstream plus 2 Turkey-only: `pazarlama-mevzuati` and `pazaryeri-listeleme`), covering product marketing, subscription and mobile apps, e-commerce, SEO, ads, content, growth, research, and the sales, planning, PR and community skills added in Phase 4. The legal skill now also covers copyright and trademark (FSEK/SMK) and sector-specific restrictions. The repo is private for now; the date it goes public is not set yet.

Install per project: `python install.py` (requires Claude Code and Python 3.9+), plugin id `pazarlama@marketingskills-tr`. Auto-update is off by default for third-party catalogs and the project/user switches are unverified; to update, re-run `python install.py --proje <path>` (it refreshes the catalog and runs `claude plugin update`) or check `/plugin` > Marketplaces. The legal skill is informational and is not legal advice.
