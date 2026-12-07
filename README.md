# marketingskills-tr

![marketingskills-tr: Claude Code için Türkiye'ye uyarlanmış 55 pazarlama becerisi](docs/gorseller/sosyal-onizleme.png)

*English: Turkish localization of coreyhaines31/marketingskills. See the [English summary](#english-summary).*

Claude Code için Türkiye'ye uyarlanmış 55 pazarlama becerisi (skill): e-ticaret, SEO, reklam, abonelik, mobil uygulama ve Türk mevzuatı (KVKK, İYS, Tüketici Kanunu, Reklam Kurulu).

Skill, Claude'a belli bir işi nasıl yapacağını anlatan hazır bir yönerge dosyasıdır. Siz "fiyatlarımı gözden geçir" dersiniz; Claude ilgili skill'i açar ve o yönergeye göre çalışır.

Bu repo, Corey Haines'in [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) paketinin (MIT) Türkiye uyarlamasıdır. Skill'ler yalnızca çevrilmez; ABD'ye özgü yasa, ödeme altyapısı, platform ve örnekler Türkiye karşılıklarıyla değiştirilir: KVKK ve İYS, Tüketici Kanunu, iyzico/PayTR, Trendyol ve Hepsiburada, TL, KDV ve taksit.

## Kimler için

- Küçük işletme sahipleri ve e-ticaret satıcıları (kendi site, Trendyol, Hepsiburada vb.)
- SaaS ve abonelik ürünü yapanlar
- Mobil uygulama geliştiricileri
- Yazılımcı olmayanlar dahil: komut satırı bilmeniz gerekmez, kurulumu da Claude'a yaptırabilirsiniz.

## Ne kadar işe yarıyor?

Aynı 25 gerçekçi soruyu (çekiliş izni, üstü çizili fiyat, influencer etiketi, Trendyol ürün sayfası, abonelik ekranı, reklam bütçesi, KVKK çerez bandı vb.) Claude'a bir kez bu paketle, bir kez paketsiz sorduk. Cevapları, hangisinin hangisi olduğunu bilmeyen değerlendiricilere puanlattık (2026-12-04).

| | Paketle | Paketsiz |
|---|---|---|
| Kazandığı soru | **21** | 4 |
| Türkiye'ye uygunluk (5 üzerinden) | **4,96** | 3,76 |
| Doğruluk | **4,08** | 3,04 |
| Uygulanabilirlik | **4,40** | 4,16 |

Paketsiz Claude'un yaptığı hatalardan bazıları gerçek bir işletmeye ceza ödetebilecek türdendi: indirim öncesi fiyatta artık geçerli olmayan 30 gün kuralı, influencer paylaşımında "#işbirliği" etiketinin yeterli sayılması (doğrusu "Reklam" veya "Tanıtım"), kripto platformuna yasak olan davet programı önerilmesi. İki cevabın çeliştiği en önemli 10 hukuki konu resmî kaynaklardan ayrıca kontrol edildi; 8'inde paketli cevap doğru çıktı, paketsiz cevabın doğru çıktığı konu olmadı.

Paketin kaybettiği 4 soru (çerez bandı kodu, mağaza sayfası metni, küçük işletme planı, reklamda müzik) cevap biçimi düzeltildikten sonra yeniden ölçüldü ve dördü de kazanıldı. Claude'un doğru skill'i açıp açmadığını ölçen 80 cümlelik testte sonuç 80'de 79-80.

Dürüst not: her soru bir kez çalıştırıldı ve yapay zekâ değerlendiricilerle puanlandı; sonuçlar kesin değil, güçlü bir eğilimdir. Paket hukuki tavsiye vermez (bkz. Mevzuat uyarısı).

## Kurulum

Önce [Claude Code](https://code.claude.com/docs/en/quickstart) ve [Python](https://www.python.org/downloads/) 3.9 veya üstü kurulu olmalı.

### Yöntem 1: Kendiniz kurun

1. Bu repoyu zip olarak indirip açın (yeşil **Code** düğmesi → **Download ZIP**) ya da klonlayın.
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

Kurulumdan sonra bunları deneyebilirsiniz; parantezde açılması beklenen skill yazılıdır:

- "İşletme bilgilerimi hazırla" (`urun-pazarlama`)
- "Instagram çekilişi yapmak istiyorum, nelere dikkat etmeliyim?" (`pazarlama-mevzuati`)
- "Fiyatlarımı gözden geçir: aylık 99 TL, yıllık 799 TL planım var, nasıl yapılandırmalıyım?" (`fiyatlandirma`)
- "Uygulamam için aylık/yıllık abonelik paywall ekranı tasarla" (`odeme-duvari`)
- "App Store ve Google Play sayfamı arama sonuçlarında daha görünür yapmak istiyorum" (`uygulama-magazasi`)
- "Uygulamama yeni giren kullanıcıların ilk deneyimini nasıl iyileştirebilirim?" (`ilk-kullanim`)

<details>
<summary>55 skill'in hepsi için deneme cümleleri</summary>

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

</details>

## Skill listesi

55 skill, işe göre gruplanmıştır. "Orijinal", [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) paketindeki karşılığıdır; "Türkiye'ye özel" olanların orijinalde karşılığı yoktur. Eşleme `esleme.json` dosyasındadır.

### Başlangıç ve mevzuat

| Skill | Ne işe yarar | Orijinal |
|---|---|---|
| `urun-pazarlama` | İşletme bilgi dosyasını hazırlar: ürün, hedef müşteri, rakipler, marka sesi | `product-marketing` |
| `pazarlama-mevzuati` | KVKK, İYS, Tüketici Kanunu, reklam, çekiliş, telif ve marka (FSEK/SMK) ile sektörel kısıtlara kaynaklı başvuru | Türkiye'ye özel |

### Abonelik ve mobil uygulama

| Skill | Ne işe yarar | Orijinal |
|---|---|---|
| `fiyatlandirma` | Fiyat, paket ve plan yapısı kararları | `pricing` |
| `odeme-duvari` | Uygulamada ücretsiz kullanımdan aboneliğe geçiş ekranları | `paywalls` |
| `uygulama-magazasi` | App Store ve Google Play sayfası optimizasyonu (ASO) | `aso` |
| `ilk-kullanim` | Yeni kullanıcının ilk deneyimi ve alışma süreci | `onboarding` |
| `kayit-akisi` | Kayıt ve üyelik formlarını sadeleştirme | `signup` |
| `abone-kaybi` | Abonelik iptallerini azaltma, vazgeçirme akışları | `churn-prevention` |

### E-posta, SMS ve WhatsApp

| Skill | Ne işe yarar | Orijinal |
|---|---|---|
| `eposta-akislari` | Otomatik e-posta serileri ve bültenler | `emails` |
| `sms-ve-whatsapp` | SMS ve WhatsApp ile müşteri iletişimi | `sms` |

### Dönüşüm, metin ve teklif

| Skill | Ne işe yarar | Orijinal |
|---|---|---|
| `donusum-optimizasyonu` | Sayfa, form ve ekranlardan daha fazla satış/kayıt alma | `cro` |
| `metin-yazarligi` | Satış ve sayfa metni yazımı | `copywriting` |
| `metin-duzeltme` | Mevcut metinleri sadeleştirme ve düzeltme | `copy-editing` |
| `teklif-tasarimi` | Kampanya ve teklif kurgusu | `offers` |
| `acilir-pencereler` | Açılır pencere ve banner tasarımı | `popups` |
| `pazarlama-psikolojisi` | Satın alma davranışını etkileyen ilkeler | `marketing-psychology` |

### SEO, içerik ve site

| Skill | Ne işe yarar | Orijinal |
|---|---|---|
| `seo-denetimi` | Sitenin arama motoru sorunlarını bulma | `seo-audit` |
| `yapisal-veri` | Arama sonuçlarında zengin görünüm için yapısal veri | `schema` |
| `site-mimarisi` | Sayfa yapısı, menü ve iç bağlantı planı | `site-architecture` |
| `yapay-zeka-seo` | Yapay zeka arama araçlarında görünür olma | `ai-seo` |
| `programatik-seo` | Çok sayıda sayfayı şablonla üretip aramada yer alma | `programmatic-seo` |
| `baglanti-kazanma` | Başka sitelerden bağlantı alma | `link-building` |
| `icerik-stratejisi` | Blog ve içerik planı | `content-strategy` |

### Ölçüm ve test

| Skill | Ne işe yarar | Orijinal |
|---|---|---|
| `analitik` | Ölçüm kurulumu ve rapor okuma | `analytics` |
| `donusum-takibi` | Satış ve kayıtları reklam/analitik araçlarında izleme | `conversion-tracking` |
| `atif-modeli` | Satışın hangi kanaldan geldiğini belirleme | `attribution` |
| `ab-testi` | A/B testi tasarlama ve sonuç okuma | `ab-testing` |

### Reklam ve pazaryeri

| Skill | Ne işe yarar | Orijinal |
|---|---|---|
| `reklam-yonetimi` | Ücretli reklam kampanyası kurma ve yönetme | `ads` |
| `reklam-kreatifi` | Reklam görseli ve metni üretme, deneme | `ad-creative` |
| `pazaryeri-listeleme` | Trendyol, Hepsiburada gibi pazaryerlerinde ürün sayfası | Türkiye'ye özel |

### Sosyal medya, görsel ve müşteri çekme

| Skill | Ne işe yarar | Orijinal |
|---|---|---|
| `sosyal-medya` | Sosyal medya içerik ve paylaşım planı | `social` |
| `video` | Pazarlama videosu fikri ve senaryosu | `video` |
| `gorsel` | Pazarlama görselleri üretimi | `image` |
| `etkileyici-pazarlama` | Influencer işbirlikleri | `influencer-marketing` |
| `lead-miknatisi` | E-posta karşılığı ücretsiz içerik hazırlama | `lead-magnets` |
| `ucretsiz-araclar` | Müşteri çeken ücretsiz hesaplayıcı ve araçlar | `free-tools` |

### Müşteri ve rakip araştırması

| Skill | Ne işe yarar | Orijinal |
|---|---|---|
| `musteri-arastirmasi` | Müşteriyi dinleme ve araştırma | `customer-research` |
| `rakip-profili` | Rakip profili çıkarma | `competitor-profiling` |
| `karsilastirma-sayfalari` | Rakiple karşılaştırma ve alternatif sayfaları | `competitors` |
| `rakip-buyume-analizi` | Rakibin büyüme yöntemlerini çözümleme | `reverse-engineer-marketing` |

### Plan ve büyüme

| Skill | Ne işe yarar | Orijinal |
|---|---|---|
| `pazarlama-plani` | Dönemlik pazarlama planı | `marketing-plan` |
| `pazarlama-fikirleri` | Pazarlama fikri üretme | `marketing-ideas` |
| `pazarlama-donguleri` | Her hafta veya her gün kendiliğinden çalışan yapay zekâ kontrolleri (rakip fiyatı, reklam, SEO izleme) | `marketing-loops` |
| `pazarlama-kurulu` | Bir karar için çok açıdan değerlendirme | `marketing-council` |
| `tavsiye-programi` | Müşteri tavsiye ve ortaklık programları | `referrals` |
| `lansman` | Ürün ve özellik lansmanı | `launch` |
| `dizin-kayitlari` | Ürün dizinlerine ve listelere kayıt | `directory-submissions` |

### Halkla ilişkiler, etkinlik ve topluluk

| Skill | Ne işe yarar | Orijinal |
|---|---|---|
| `halkla-iliskiler` | Basın ve medya ilişkileri | `public-relations` |
| `etkinlikler` | Etkinlik ve fuar pazarlaması | `events` |
| `topluluk-pazarlama` | Topluluk kurma ve yönetme | `community-marketing` |
| `ortak-pazarlama` | Başka markalarla ortak kampanya | `co-marketing` |

### Satış

| Skill | Ne işe yarar | Orijinal |
|---|---|---|
| `soguk-eposta` | Tanışmadığın kişilere satış e-postası | `cold-email` |
| `musteri-adayi-bulma` | Potansiyel müşteri bulma | `prospecting` |
| `satis-destegi` | Satış ekibi için sunum ve materyal | `sales-enablement` |
| `gelir-operasyonlari` | Satış ve pazarlama süreçlerinin düzeni | `revops` |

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

## Bakım ve katkı

Paket, orijinal paketteki değişiklikleri ve yıllık değişen tutarları (ceza tutarları, çekiliş bedeli vb.) her ay GitHub Actions ile kendiliğinden kontrol eder. Bakım adımları, doğrulayıcı, testler ve otomatik güncellemenin kurulumu [docs/BAKIM.md](docs/BAKIM.md) dosyasındadır.

Hatalı veya eskimiş bir bilgi görürseniz (özellikle mevzuat) lütfen bir [issue](https://github.com/berkantshn/marketingskills-tr/issues) açın; mümkünse resmî kaynağın bağlantısını ekleyin.

## Lisans ve teşekkür

[MIT](LICENSE). Orijinal paket: Copyright (c) 2025 Corey Haines. Türkiye uyarlaması: Copyright (c) 2026 FALCREB.

Bu çalışma, Corey Haines'in açık kaynak paylaştığı emeğe dayanıyor; kendisine teşekkürler.

**Made By FALCREB**

## English summary

Turkish localization of [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) (MIT): 55 marketing skills for Claude Code. It is not a plain translation: US-specific law, payment providers, platforms and examples are replaced with Turkish equivalents (KVKK, İYS, Consumer Law No. 6502, Advertising Board rules, iyzico/PayTR, Trendyol and so on). 53 skills are adapted from upstream and 2 are Turkey-only (`pazarlama-mevzuati`, a sourced and dated reference on Turkish marketing law, and `pazaryeri-listeleme`, for Turkish marketplaces). In a blind comparison on 25 realistic questions, answers with the pack won 21 (Turkey fit 4.96 vs 3.76, accuracy 4.08 vs 3.04 out of 5); the 4 losses were fixed and re-measured as wins.

Install per project: `python install.py` (requires Claude Code and Python 3.9+), plugin id `pazarlama@marketingskills-tr`. To update, re-run `python install.py --proje <path>` or check `/plugin` > Marketplaces. The legal skill is informational and is not legal advice.
