# marketingskills-tr

Claude Code için Türkiye'ye uyarlanmış pazarlama becerileri (skill): e-ticaret, SEO, reklam, abonelik, mobil uygulama ve Türk mevzuatı (KVKK, İYS, Tüketici Kanunu).

Skill, Claude'a belli bir işi nasıl yapacağını anlatan hazır bir yönerge dosyasıdır. Siz "fiyatlarımı gözden geçir" dersiniz; Claude ilgili skill'i açar ve o yönergeye göre çalışır.

Bu repo, Corey Haines'in [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) paketinin (MIT) Türkiye uyarlamasıdır. Skill'ler yalnızca çevrilmez; ABD'ye özgü yasa, ödeme altyapısı, platform ve örnekler Türkiye karşılıklarıyla değiştirilir.

> **Yapım aşamasında.** Şu an Faz 0-3 hazır: 41 skill ve kurulum altyapısı var (abonelik, mobil uygulama, e-ticaret, site, SEO, reklam, içerik, büyüme ve araştırma skill'leri dâhil). Diğer skill'ler fazlar hâlinde eklenecek (tabloda "⏳" ile işaretli). Repo şu an özel (private); herkese açılma tarihi henüz kesinleşmedi.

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

## Skill listesi

Sıra fazlara göredir. "Orijinal", [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) paketindeki karşılık adıdır. Tabloyu `esleme.json` dosyası belirler.

- ✅ Hazır: yüklenir ve çalışır.
- ⏳ Faz N: planlandı, henüz yayımlanmadı. Plugin'de bulunmaz.

| Skill | Ne işe yarar | Orijinal | Durum |
|---|---|---|---|
| `urun-pazarlama` | İşletme bilgi dosyasını hazırlar: ürün, hedef müşteri, rakipler, marka sesi | `product-marketing` | ✅ Hazır |
| `pazarlama-mevzuati` | KVKK, İYS, Tüketici Kanunu, reklam ve çekiliş kurallarına kaynaklı başvuru | yok (Türkiye'ye özel) | ✅ Hazır (Türkiye'ye özel) |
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
| `pazarlama-plani` | Dönemlik pazarlama planı | `marketing-plan` | ⏳ Faz 4 |
| `pazarlama-fikirleri` | Pazarlama fikri üretme | `marketing-ideas` | ⏳ Faz 4 |
| `pazarlama-donguleri` | Kendini besleyen büyüme döngüleri | `marketing-loops` | ⏳ Faz 4 |
| `pazarlama-kurulu` | Bir karar için çok açıdan değerlendirme | `marketing-council` | ⏳ Faz 4 |
| `lansman` | Ürün ve özellik lansmanı | `launch` | ⏳ Faz 4 |
| `dizin-kayitlari` | Ürün dizinlerine ve listelere kayıt | `directory-submissions` | ⏳ Faz 4 |
| `halkla-iliskiler` | Basın ve medya ilişkileri | `public-relations` | ⏳ Faz 4 |
| `etkinlikler` | Etkinlik ve fuar pazarlaması | `events` | ⏳ Faz 4 |
| `topluluk-pazarlama` | Topluluk kurma ve yönetme | `community-marketing` | ⏳ Faz 4 |
| `ortak-pazarlama` | Başka markalarla ortak kampanya | `co-marketing` | ⏳ Faz 4 |
| `soguk-eposta` | Tanışmadığın kişilere satış e-postası | `cold-email` | ⏳ Faz 4 |
| `musteri-adayi-bulma` | Potansiyel müşteri bulma | `prospecting` | ⏳ Faz 4 |
| `satis-destegi` | Satış ekibi için sunum ve materyal | `sales-enablement` | ⏳ Faz 4 |
| `gelir-operasyonlari` | Satış ve pazarlama süreçlerinin düzeni | `revops` | ⏳ Faz 4 |

## Mevzuat uyarısı

`pazarlama-mevzuati` skill'i bilgilendirme amaçlıdır; **hukuki tavsiye değildir.** Mevzuat sık değişir. Skill'in içindeki her bilgi bir doğrulama tarihiyle verilir; karar vermeden önce resmî metinleri (Resmî Gazete, ilgili kurumun sitesi) kontrol edin. Riskli ya da büyük kararlarda bir avukata danışın.

## Bakım

Orijinal paket sık güncelleniyor. Takip için:

1. **Güncellik kontrolü:** `python scripts/guncellik_kontrol.py` orijinalin güncel sürüm listesini GitHub'dan okur ve bizimkiyle karşılaştırır. Orijinalde sürümü yükselen, yeni eklenen veya silinen skill'leri listeler. Hiçbir şeyi değiştirmez; geride kalan varsa çıkış kodu 1 olur.
2. **Yeniden uyarlama:** Bir skill geride kaldıysa:
   - Orijinali geçici bir klasöre klonlayın: `git clone https://github.com/coreyhaines31/marketingskills.git`
   - İki commit arasındaki farkı görün: `git diff <eski-commit>..<yeni-commit> -- skills/<orijinal-ad>` (eski commit `esleme.json` içinde yazılıdır)
   - Değişiklikleri Türkçe skill'e Türkiye'ye uyarlayarak işleyin, skill'in `version` değerini artırın, `metadata.upstream_*` alanlarını ve `esleme.json` kaydını güncelleyin.
3. **Yayın:** Plugin'in `plugin.json` dosyasında bilerek `version` alanı yoktur; böylece sürüm commit numarasından türetilir ve her değişiklik kullanıcılara güncelleme olarak ulaşır (sabit bir `version` yazılırsa kullanıcılar o sürümde kalır ve içerik düzeltmeleri onlara gitmez). `version` alanını eklemeyin. Anlamlı sürüm numarası yalnızca git etiketinde (`v0.1.0` gibi), `CHANGELOG.md` içinde ve `marketplace.json` içindeki `metadata.version` alanında tutulur; yayında bunları birlikte güncelleyin ve `claude plugin validate .` çalıştırın (sürüm alanı yok uyarısı beklenen bir uyarıdır).
4. **Doğrulama:** `python scripts/dogrula.py` skill biçimini, yönlendirmeleri, `esleme.json` tutarlılığını, ABD kalıntılarını ve kişisel bilgi sızıntısını denetler. Testler için: `python -m unittest discover -s tests`.

## Lisans ve teşekkür

[MIT](LICENSE). Orijinal paket: Copyright (c) 2025 Corey Haines. Türkiye uyarlaması: Copyright (c) 2026 FALCREB.

Bu çalışma, Corey Haines'in açık kaynak paylaştığı emeğe dayanıyor; kendisine teşekkürler.

**Made By FALCREB**

## English summary

Turkish localization of [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) (MIT), a pack of marketing skills for Claude Code. It is not a plain translation: US-specific law, payment providers, platforms and examples are replaced with Turkish equivalents (KVKK, İYS, Consumer Law No. 6502, iyzico/PayTR, Trendyol and so on). Work in progress: Phases 0-3 are ready (41 skills: `urun-pazarlama`, `pazarlama-mevzuati`, the subscription/mobile-app skills, the e-commerce, site, SEO and ads skills including the Turkey-only `pazaryeri-listeleme`, and the growth, content and research skills); the remaining skills follow in phases. The repo is private for now; the date it goes public is not set yet.

Install per project: `python install.py` (requires Claude Code and Python 3.9+), plugin id `pazarlama@marketingskills-tr`. Auto-update is off by default for third-party catalogs and the project/user switches are unverified; to update, re-run `python install.py --proje <path>` (it refreshes the catalog and runs `claude plugin update`) or check `/plugin` > Marketplaces. The legal skill is informational and is not legal advice.
