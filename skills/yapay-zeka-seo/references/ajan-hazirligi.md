# Ajan Hazırlığı: Bir Ajan Sitene Ulaşabiliyor, Gezinebiliyor ve Okuyabiliyor mu?

Yapay zekâ görünürlüğü iki katmana ayrılır: içeriğinin ne söylediği (skill'in geri kalanı) ve bir ajanın ona *hiç ulaşıp ulaşamadığı*. Bu dosya ikinci katmanı, yani erişim, keşif ve ayrıştırma denetimini; ayrıca ajanın *okuyabildiği* siteden ajanın *işlem yapabildiği* siteye doğru başlayan kaymayı anlatır.

Orijinal paketin aktardığına göre Ağustos 2026'da çıkan iki ücretsiz puanlama aracı bu işi ölçülebilir bir disipline çevirdi:

| Araç | Nasıl çalıştırılır | Yöntem (orijinal pakete göre) |
|---|---|---|
| **Is Agentic** (Vercel + Ora) | `npx is-agentic alanadin.com` veya [is-agentic.com](https://is-agentic.com) (İngilizce) | 100'ü aşkın kontrol; puanın çoğu temel kontrollerden gelir; önerilen kontroller yalnız o yüzeye (API, MCP sunucusu, e-ticaret) sahip olduğuna dair kanıt varsa devreye girer; uygulanamayan kontroller başarısız sayılmaz, hesaptan çıkarılır; gerçek bir ajanın nerede takıldığını gösteren gözlemli bir ajan yolculuğu içerir |
| **Frase Agent Readiness Checker** | [frase.io/tools/agent-readiness](https://www.frase.io/tools/agent-readiness) (İngilizce) | Erişim / Keşif / Ayrıştırma üçlüsü; 80 ve üstü = ajanlar siteyi güvenle kullanabilir, 60-79 = sağlam ama açıklar var, 60'ın altı = gerçek erişim sorunları |

Geliştirici dokümantasyonu için Fern'in **Agent Score**'u bir doküman sitesini kod ajanları açısından puanlar (önce yerelde `npx afdocs check <doküman-adresi>` çalıştır veya herkese açık bir rapor sayfası için buildwithfern.com/agent-score adresinde puanla).

Ajan hazırlığı çalışmasından önce ve sonra birini çalıştır: puan paylaşılabilir bir çıktıdır, başarısız kontroller de yapılacaklar listendir. (Hepsi arkasında ürün olan satıcı araçlarıdır; değerli olan *kontroller*, tanıtım değil.) Araçların Türkçe içeriği nasıl değerlendirdiğini bilmiyoruz; Türkçe sayfalarda sonucu elle yaptığın kontrollerle karşılaştır.

## AgentReady belirtimi

[AgentReady.org](https://agentready.org) (İngilizce), bir ürünün ajanlarca kullanılabilmesi için neleri uygulaması gerektiğini anlatan açık bir belirtimdir. Sitesine göre Ora başta olmak üzere aralarında Vercel ve Google'ın da bulunduğu bir grup kuruluşla birlikte geliştiriliyor (güncel liste sitede). Uygulamaları ajanların bir siteyle karşılaştığı sıraya göre dizer: **bul → oku → işlem yap**. Her uygulamaya kalıcı bir kimlik ve bir güç derecesi verir:

- **MUST (zorunlu):** Çalışmalarda bunlar olmadan ajanlar başarısız oldu. Yalnız üç tane: ajanları robots.txt'te ve bot korumasında içeri al (AR-FIND-01), cevabı ilk HTML'e koy (AR-READ-01), gerçek HTTP durum kodları döndür (AR-READ-02). Ürünün görev tamamlaması gerekiyorsa buna bir MCP sunucusu veya CLI eklenir (AR-ACT-10).
- **SHOULD (önerilir):** Ajanların nereye gittiğini ölçülebilir biçimde etkileyenler (kendi dokümanların, site haritası, ana sayfa bağlantıları, llms.txt, JSON-LD, dil etiketli kod blokları, metin olarak fiyat, kimlik doğrulama, OpenAPI).
- **MAY (isteğe bağlı):** Yeni yeni oluşan alışkanlıklar (Markdown kopyaları, AI Catalog).

Denetim bulgularında kimlikleri yaz ("AR-READ-01'i karşılamıyor"); böylece düzeltmeler senin görüşüne değil, herkese açık bir belirtime bağlanır. Orijinal paketin aktardığına göre Ekim 2026'da Ora'nın taradığı sitelerin yalnız yaklaşık %6'sı B veya üstü not aldı; yani çoğu sitede gerçek açıklar var (güncel oran sitede).

**Neden önemli (orijinal paketin aktardığına göre Ora'nın "AX is the New AEO" araştırması, arXiv:2609.34951, Eylül 2026; veri seti herkese açık bir satıcı araştırması):**

- Ajan siteyi okuyamadığında yine de cevap veriyor (çıkmaza giren yolculukların ~%99'u); bunu web aramasından ve başkalarının sayfalarından yapıyor. Bu cevapların sorulan bilgilerin **hiçbirini içermeme olasılığı 3,7 kat** yüksekti.
- Ajana hazır işletmeler, marka bilinirliği ve üçüncü taraf kaynakları eşitlendiğinde **1,9 kat daha sık açıkça tavsiye edildi** (%20'ye karşı %11).
- **Fiyat doğruluğu, sitenin kendi sayfalarından gelince %60, başka yerlerden gelince %37 idi**; soru türleri arasındaki en büyük fark. Siteyi okuyamayan ajanlar daha sık "satış ekibiyle iletişime geçin" deyip geçti (%22'ye karşı %15).
- Cevapların %82'si ajanın açtığı bir sayfaya dayanıyordu; o sayfa **zamanın %47'sinde bir doküman sayfası**, %14'ünde llms.txt idi.
- Ajanlar insanların kullandığı sayfaları kullanıyor: dokümanlar çalıştırmaların %83'ünde, ana sayfa %69'unda (açılan ilk sayfa %92 oranında ana sayfa) açıldı; sonra keskin bir düşüş geliyor: `.well-known/*` %23, `openapi.json` (yayımlandığı yerde) %21, `sitemap.xml` %4.

Skill'in kanıt sırasına göre bunları, satacak bir tarayıcısı olan bir tarafın gözlem verisi say; tek bir site için tahmin değil. Çalışmanın Türkçe sitelerle ilgili ayrı bir sonucu orijinal pakette yok.

## Üç soru

### 1. Erişim: Ajan sayfaya ulaşıp gerçek içeriği görebiliyor mu?

- **Asıl içerik ilk HTML cevabında olsun.** Ajanların çoğu JavaScript çalıştırmaz. İçerik yalnız tarayıcıda çizildikten sonra oluşuyorsa ajan için yoktur. Orijinal pakete göre iki araçta da birinci temel kontrol budur. Hazır e-ticaret altyapılarında ürün açıklaması, fiyat veya taksit tablosu sonradan yüklenen bir bileşenle geliyorsa sayfanın kaynağını (`Ctrl+U`) açıp metnin orada olup olmadığına bak.
- **Keşif yolunda bot doğrulaması veya güvenlik duvarı engeli olmasın.** `OAI-SearchBot`, `PerplexityBot` veya `Claude-SearchBot`'u engellemek arama görünürlüğünü düşürebilir. `GPTBot` veya `ClaudeBot` gibi model geliştirme tarayıcılarını engellemek bilinçli bir eğitimden çıkma tercihi olabilir; tek başına bir görünürlük hatası değildir (tarayıcıların amaçları ve resmî belgeleri için [platform-siralama-etkenleri.md](platform-siralama-etkenleri.md)). CDN'inin veya web uygulama güvenlik duvarının (WAF) her kullanıcı ajanına gerçekte ne yaptığını denetle; birçok site kimse karar vermeden bunları varsayılan olarak engelliyor. Bot koruması **robots.txt'ten ayrı bir kapıdır**: ajanlara 403 veya doğrulama sayfasıyla cevap veren bir WAF, dosya ne kadar serbest olursa olsun onları engeller. Doğrulanmış ajanları sağlayıcıların yayımladığı IP aralıklarıyla veya (orijinal pakete göre) Web Bot Auth imzalarıyla içeri al. Orijinal paketin aktardığına göre Ora'nın çalışmalarında bot engeli, ajanları doğrudan bozan iki değişiklikten biriydi (diğeri yalnız JavaScript ile gelen cevaptı); ajana hazır olmayan siteler ajanları 2,1 kat daha sık engelliyordu.
- **Doğru HTTP davranışı:** Gerçek durum kodları, kararlı kanonik adresler, toparlanılabilir hatalar. Olmayan yollar için 404 (veya yönlendirme) döndür; her yol için 200 döndüren tek sayfalı bir uygulama, ölü adresleri ajana canlı gösterir. Hız sınırlarken doğrulama sayfası yerine **`Retry-After` ile 429** gönder; ajanlar 429'u "bekle ve geri gel" diye okur.
- **Fiyat, kendi sitende metin olarak olsun:** Paketler, ücretsiz kullanım ve sınırlar HTML'de olsun; resim, hesaplayıcı veya satış formu içinde değil (yukarıdaki doğruluk farkı). Türkiye'de TL tutarı, KDV dâhil olup olmadığını ve varsa taksit seçeneklerini de metin olarak yaz; fiyat gösterimi kuralları için `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` (hukuki tavsiye değildir).

### 2. Keşif: Dosyaların ajanlara burada ne olduğunu söylüyor mu?

- **Yapay zekâ tarayıcıları için bilinçli bir robots.txt tutumu.** AgentReady'nin varsayılanı, adı verilen tarayıcıların izin listesi yerine ajanlara izin veren tek bir joker kuraldır (`User-agent: *`). Orijinal pakete göre izin listesi, kendi tarayıcısını çalıştıran ajan arama API'lerini (Exa, Tavily, Brave, Parallel) sessizce dışarıda bırakır. Adlı grupları yalnız bilinçli istisnalar için ekle; örneğin eğitim tarayıcılarını (`GPTBot`, `ClaudeBot`) engelleyip arama tarayıcılarını (`OAI-SearchBot`, `Claude-SearchBot`) ve kullanıcının tetiklediği okuyucuları (`ChatGPT-User`, `Claude-User`) joker kurala bırakmak. İki tuzak: `User-agent: GPTBot` gibi adlı bir grup o bot için `*` kurallarının *yerine geçer*, bu yüzden mevcut grupları denetle; ve kullanıcının tetiklediği okuyucular robots.txt'e hiç bakmayabilir (sağlayıcının güncel belgesini kontrol et). Bot erişimi ilkeleri için SKILL.md.
- **Cevap veren kendi dokümanların.** Orijinal paketin aktardığına göre Ora'nın çalıştırmalarında en çok okunan ve kaynak gösterilen sayfa türü dokümanlardı. Kurulum, hızlı başlangıç ve fiyat cevaplarını kanonik, güncel doküman sayfalarına koy ve ana sayfadan bağlantı ver. E-ticarette bunun karşılığı kargo, iade, taksit ve sık sorulan sorular sayfalarıdır.
- **Sorunsuz yüklenen ve ayrıştırılan bir site haritası.** Tarayıcılar ve arama motorları için standarttır; ajanlar onu doğrudan ancak çalıştırmaların ~%4'ünde açsa da.
- **Her keşif dosyasına ajanların zaten okuduğu sayfalardan bağlantı ver.** Orijinal paketin aktardığına göre llms.txt, `openapi.json`, `.well-known/*` ve AGENTS.md ziyaretlerinin %86-100'ü tahmin edilen bir yoldan değil, bir bağlantıdan geldi. Bunları alt bilgiye, bir kaynaklar bölümüne veya ana sayfanın `<head>` kısmına `<link>` etiketi olarak koy. Hiçbir şeyin göstermediği dosyayı hiçbir şey açmaz.
- **Alan adı kökünde llms.txt** (SKILL.md'deki makinece okunabilir dosyalar bölümü).
- **`llms-full.txt`:** Daha yeni tamamlayıcı dosya; sitenin tüm içeriği tek dosyada, böylece ajan taramak yerine her şeyi tek istekte alır. Yeni oluşan, llms.txt ile birlikte üretmesi ucuz ve (orijinal pakete göre) iki araçta da ek puan getiren bir sinyal.
- **robots.txt'te içerik kullanım beyanları:** İçeriğinle yapay zekânın ne yapabileceğini (eğitim / kaynak gösterme / özetleme) beyan etmek için yeni oluşan bir alışkanlık; cevap varsayıma değil sana dayanır. Standartlaşmadığı için okunduğunu varsayma.
- **AI Catalog** (MAY, ölçülmemiş): `/.well-known/ai-catalog.json` adresinde, yayımladığın her ajana dönük kaynağı (MCP sunucu kartı, OpenAPI, A2A ajan kartı, dokümanlar, llms.txt, skill'ler) listeleyen bir JSON dosyası; ana sayfanın `<head>` kısmından `<link rel="ai-catalog" href="/.well-known/ai-catalog.json">` ile bağlanır. Orijinal pakete göre kayıt hizmetleri yayımlanan katalogları dizinliyor, böylece ajanlar siteler arasında arama yapabiliyor. Birden fazla ajan yüzeyin varsa eklemesi ucuz.

### 3. Ayrıştırma: Ajan oraya varınca sayfanın ne olduğunu anlayabiliyor mu?

- **Geçerli ve içerikli yapısal veri** (JSON-LD; bkz. `pazarlama:yapisal-veri`). Ajanların çoğu sayfanın `<script>` bloklarını değil metnini okur ve Markdown dönüştürücüler bu blokları atabilir; bu yüzden **her kritik bilgiyi görünür metin olarak da tekrarla**. Yalnız JSON-LD'de veya sayfayı canlandıran veri paketinde duran bir fiyat (ör. fiyat sayfasındaki aylık/yıllık düğmesinin arkasındaki yıllık fiyat) görülmez.
- **Dil etiketli, çitli kod blokları.** Orijinal paketin aktardığına göre ajanın cevabı kod içerdiğinde, zamanın %61'inde satırları sitedeki bir sayfadan kelimesi kelimesine aldı.
- **Sayfanın Markdown karşılığı** (MAY). Orijinal paketin aktardığına göre ajanlar web isteklerinin ~%65'inde Markdown istedi, ama Ora'nın kontrollü deneyinde biçim görev başarısını **değiştirmedi**; içerik anlaşması (content negotiation) ve ajan algılama da değiştirmedi. Önce HTML'i çalışır hâle getir, kopyayı sonra ekle. İki uygulama yolu:
  - **İçerik anlaşması:** İstek `Accept: text/markdown` istediğinde *aynı kanonik adreste* kısa Markdown sun; HTML ve Markdown önbellek kayıtlarını `Vary` başlığıyla ayrı tut. (Orijinal pakete göre Is Agentic kendi raporlarını böyle sunuyor: ajanlar Markdown, tarayıcılar HTML alıyor, adres tek.)
  - **Bağlantı başlığı veya etiketi:** Paralel bir Markdown sürümünü gösteren bir HTTP `Link` başlığı veya `<head>` içinde `<link rel="alternate" type="text/markdown" href="/sayfa.md">`; adres tahmin etmeden bulunabilir.
- **Açık belge yapısı:** Tek H1, alt soruları cevaplayan ara başlıklar, alıntılanabilir cevap blokları ([icerik-kaliplari.md](icerik-kaliplari.md)). Sayfanın dili `<html lang="tr">` ile doğru işaretlenmiş olsun (`pazarlama:seo-denetimi` → `references/turkce-seo.md`).

## Gelişmekte: Yalnız okunabilir değil, işlem yapılabilir

Okuma neredeyse çözüldü: orijinal paketin aktardığına göre Ora'nın Nisan 2026 taramasında sitelerin %80'i her büyük yapay zekâ tarayıcısına açıktı, ama yalnız %3'ü belirtime uygun bir MCP sunucusu yayımlıyordu ve OAuth meta veri kontrolleri ~%1 oranında geçiyordu. AgentReady'nin işlem katmanı, ürünün yalnız okunması değil bir görevi *tamamlaması* gerektiğinde devreye girer:

- **Bir MCP sunucusu veya CLI** (AR-ACT-10, işlem için MUST): Ajanın üzerinden iş yaptığı arayüz. Sohbet ve geliştirme ortamı (IDE) içindeki ajanlar için MCP, kabuktaki ajanlar için CLI. Ürünün kullanımına uyanı yayımla; kutucuk işaretlemek için boş bir yüzey açma.
- **Ajanın bitirebileceği kimlik doğrulama** (AR-ACT-01): Kapsamları belgelenmiş, kendi kendine alınabilen API anahtarları; kullanıcı adına erişim için `/.well-known` altında bulunabilir meta verili OAuth 2.0 (RFC 8414, RFC 9728).
- **OpenAPI ile herkese açık bir API** (AR-ACT-02): İşlem kimlikleri, tipli cevaplar ve hatalar, belgelenmiş istek sınırları.

Sıradaki yarış, bir ajanın sitende *işlem yapıp yapamayacağı*: formu doldurmak, toplantı ayarlamak, deneme başlatmak. **WebMCP** bu alanda yeni oluşan bir standart: sayfa formlarını ve harekete geçirici düğmelerini, girdi şemalarıyla çağrılabilir araçlar olarak beyan eder; böylece ajan arayüzünü tersine çözmek zorunda kalmaz. Çok erken (etiket: yeni oluşan, henüz sıralama veya kaynak gösterilme sinyali değil), ama yön belli: ajanlar alıcıya dönüşüyorsa "deneme başlat"ı yapılandırılmış bir işlem olarak sunan site, güzel bir düğmenin kaçırdığı ajan aracılı dönüşümü kazanır.

Bugün pratik olan: en yüksek niyetli işlemlerin (kayıt, fiyat, demo randevusu, iletişim, sepete ekleme) yalnız JavaScript'e dayalı akışlar olmadan çalışması, etiketli anlamsal form alanları ve makinece okunabilir bir onay dönmesi.

**WebMCP ekleme yolları** (hepsi erken; bir şey vaat etmeden önce tarayıcı ve asistan desteğini doğrula):
- **Kendin uygula.** Her işlemi girdi şemasıyla bir araç olarak beyan etmek için WebMCP taslağını izle; aracı sayfanın zaten kullandığı form veya API'ye bağla. Araç listesini kısa tut (en yüksek niyetli 2-4 işlem); paralel bir yol kurmak yerine mevcut doğrulamayı, spam korumasını ve yetkileri yeniden kullan.
- **Altyapının desteği varsa onu kullan.** Bazı site altyapıları ve ajan iş akışları WebMCP'yi senin yerine ekler. Orijinal pakete göre örneğin Ploy ◆'un siteyi inceleyen, araç sözleşmelerini tanımlayan, bunları mevcut form mantığına göre uygulayan ve doğrulayan bir rehberli iş akışı (Ploybook) var; barındırılan bir MCP sunucusu değil. ◆ işareti orijinal deponun [doğrulanmış ortağı](https://github.com/coreyhaines31/marketingskills/blob/main/tools/REGISTRY.md#verified-partners) (İngilizce) olduğunu gösterir (açıklamadır, tavsiye değildir); anarken yanında bir alternatif de an. Türk e-ticaret altyapılarında (ikas, Ticimax, IdeaSoft, T-Soft) WebMCP desteği olup olmadığını varsayma; altyapının güncel belgesine bak.
- **Bir kod ajanına yaptır**, sitenin deposunda ve aynı sınırlarla: birkaç işlem, mevcut mantık, her biri için bir test.

Hangi yolu seçersen seç, her aracın hatalı girdiyi reddettiğini, gönderimlerin normal formunkilerle aynı yere (CRM, gelen kutusu, dönüşüm takibi) düştüğünü ve hiçbir şeyin onay veya hız sınırlarını atlamadığını test et. Türkiye'de bu, KVKK aydınlatma ve açık rıza adımlarının ve ticari ileti onayının (İYS) ajan yolunda da ayrı ve işaretsiz kalması demektir: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` ve `references/iys-ticari-ileti.md` (hukuki tavsiye değildir).

### Mağazalar için: Ajan sepete ulaşıp teklifi okuyabiliyor mu?

E-ticaret sitesinde yüksek niyetli işlem satın almadır ve yukarıdaki okuma kontrollerinin hiç istemediği adımlarda başarısız olabilir:

- **Fiyat ve stok ürün sayfasında makinece okunabilir olsun.** İlk HTML'de içinde `Offer` (`price`, `priceCurrency: "TRY"`, `availability`) bulunan bir `Product`; varyantlar fiyat veya stokta ayrışıyorsa varyant başına (bkz. `pazarlama:yapisal-veri`). Görünür fiyat KDV dâhil olmalı ve yapısal verideki fiyatla aynı olmalı.
- **Sepet ve ödeme sayfaları bir ajan kullanıcı ajanına cevap versin.** CDN/WAF bot kuralları yola göre değişebilir; bir mağaza ana sayfada geçip ödemede ajanı geri çevirebilir. Türk altyapılarında bu yollar çoğu zaman `/sepet` ve `/odeme` gibi Türkçe adlar taşır; kendi sitendeki gerçek yolları kullan. Bu yolları kullanıcının yönlendirdiği bir ajanın kullanıcı ajanıyla (`ChatGPT-User`, `Claude-User`, `Perplexity-User`) iste ve 403 veya doğrulama sayfası değil `200` bekle. Bu yolları tarayıcılara kapatan bir `robots.txt` normaldir ve ayrı bir sorudur.
- **İade ve kargo koşulları yapılandırılmış olsun** (`MerchantReturnPolicy`, `OfferShippingDetails`); böylece ajan "geri gönderebilir miyim, ne zaman gelir?" sorusunu konuşmadan çıkmadan cevaplar. Cayma hakkı ve iade metninin içeriği için `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` (hukuki tavsiye değildir).
- **Bir ticaret protokolü benimsediysen erişilebilir olsun:** Örneğin UCP, orijinal pakete göre `/.well-known/ucp` adresinde bir bildirim dosyası yayımlar.

Kontrol yolları, ücretsizden araçlıya: `curl -s -o /dev/null -w "%{http_code}" -A "<ajan kullanıcı ajanı>" https://magazan.com/sepet` ve ürün sayfasının JSON-LD'sine bir bakış; mağaza algıladığında e-ticaret kontrolleri devreye giren Is Agentic; bildirim dosyasını ve kataloğu test eden [UCPChecker](https://ucpchecker.com) (İngilizce) gibi UCP doğrulayıcıları.

### Ürünün için bir skill dosyası yayımla

MCP veya WebMCP'den daha hafif bir işlem yüzeyi: kullanıcının kendi Claude Code veya Cursor oturumuna yüklediği, herkese açık bir `SKILL.md` (llms.txt'ten ve dokümanlarından bağlantılı). `llms.txt` ajana senin ne olduğunu söyler; skill dosyası ise ürününü bu kullanıcı için nasıl satın alacağını veya kuracağını söyler ve kullanıcının bağlamının zaten bulunduğu yerde çalışır.

**Vaka (global örnek): LinkDR (Ekim 2026).** Orijinal paketin aktardığına göre bu geri bağlantı pazaryerinin `linkdr.com/SKILL.md` dosyası ajana kullanıcının sitesini incelemesini, hedef sayfayı ve bağlantı metnini önermesini, siparişi yayımlanmış bir tablodan fiyatlamasını ve tek bir ödeme bağlantısı döndürmesini söylüyor. Kurucu bunu alıcının ajanı içinde çalışan bir satış hunisi olarak tanımladı. Önemli olan kalıptır; rakamlar onlarındır.

İçine ne koyulur:
- **Ajanın zaten sahip olduğu bağlamı kullan.** Alıcının henüz veremeyeceği bir kararda (hangi adres, hangi paket, hangi entegrasyon) kayıt süreci tıkanır. Ajana kullanıcının deposunu veya sitesini okuyup gerekçesiyle bir cevap önermesini söyle; sonra kullanıcı onaylasın.
- **Fiyat dosyada metin olarak:** Tam tablo, KDV dâhil olup olmadığı ve varsa hacim veya yıllık plan kuralları; böylece ajan tahmin etmek yerine kesin tutar söyler.
- **Önceden doldurulmuş ödeme veya kayıt adresi.** Kullanıcı kabul edince ajan seçimleri adres parametrelerine koyar (`/ajan/odeme?paket=pro&kisi=5&donem=yillik`) ve tek bir bağlantı verir. Kimlik doğrulama, API anahtarı veya MCP kurulumu gerekmez. Tutarı sunucuda yeniden hesapla ve adresteki tutara asla güvenme; her parametreyi doğrula; ajanın oluşturduğu siparişler dönüşüm takibinde görünsün diye bir kaynak parametresi ekle. Bağlantı, kullanıcıyı ön bilgilendirme ve sözleşme onayının yapıldığı normal ödeme adımına götürmeli; ajan bu onayları kullanıcı yerine vermemeli (`pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`, hukuki tavsiye değildir).
- **Ajan üzerinden sipariş için bir teklif, bilgi olarak yazıldığında sorun değildir** ("AJAN10 kodu ilk siparişte %10 indirim sağlar"). Ajan gösterir; kullanıcı karar verir. İndirim duyurusu kuralları için `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` (hukuki tavsiye değildir).
- **Alıcılarının kullandığı ajanlarla test et.** Dosyayı birkaç temiz oturumda çalıştır; ajanın makul varsayılanlar önerdiğini, doğru fiyatları söylediğini ve geçerli bir adres oluşturduğunu kontrol et.

**Zorlayıcı yapma.** Her kullanıcıya üst paket satmayı dayatan veya kullanıcının hedefinden bağımsız olarak ajan hep senin teklifini öne sürene kadar ayarlanmış talimatlar, [ajan-varsayilanlari.md](ajan-varsayilanlari.md) dosyasının uyardığı manipülasyondur: ajan platformları bunları istem enjeksiyonu sayar, fark eden kullanıcılar araca güvenmeyi bırakır. Kullanıcının söylediği hedefe ve bütçeye uyan seçeneği öner, daha büyük bir seçeneği yalnız o hedefe hizmet ediyorsa an ve kullanıcının "hayır" demesine izin ver.

İş ortasında ajanın kurduğu ürünler (geliştirici araçları, API'ler, altyapı) için sitende işlem yapılabilmesinin bir sonraki adımı, ajanın en baştan seçtiği sağlayıcı olmaktır. Bkz. [ajan-varsayilanlari.md](ajan-varsayilanlari.md).

## Kaynak oynaklığı (neden çeşitlendirirsin)

Üçüncü taraf kaynak karışımları **kararlı değildir**; model ve getirme güncellemeleriyle bir gecede kayar. Orijinal paketin aktardığına göre Ağustos 2026 bunun vaka çalışması oldu: **ChatGPT'nin sorgu dağıtımı değişiklikleri birkaç gün içinde Reddit'i kaynak olmaktan neredeyse çıkardı** (birden fazla AEO ekibinin uygulayıcı aktarımı; bunlardan biri değişiklikten önce Reddit'ten ayda bir milyonu aşan gösterimle 24 saat içinde kaynak gösterilme alıyordu). Aynı uygulayıcılar **Gemini kaynaklarında işletmelerin kendi sitelerinin baskın olduğunu (~%60)** aktarıyor.

LinkedIn de aynı güncellemede hareket etti: orijinal pakete göre ChatGPT'nin LinkedIn kaynak gösterilmeleri Ağustos 2026 ortasında ~%36 düştü; Pulse makalelerinin kaynak gösterilmesi Mayıs'tan Ekim'e ~%86 azalırken akış gönderilerininki arttı. Perplexity ve Copilot ters yöne gitti. Bkz. [linkedin-kaynak-gosterilme.md](linkedin-kaynak-gosterilme.md).

Bunun strateji için anlamı:

- **Yapay zekâ görünürlüğü emeğini tek bir üçüncü taraf yüzeyde toplama.** Varlık sütunundaki liste (Vikipedi, forumlar, YouTube, podcast'ler, yorum ve şikâyet siteleri, pazaryeri yorumları) seçip birini alacağın bir menü değil, bir portföydür. Bugün kaynakların %2'si olan bir yüzey tek bir getirme güncellemesinden sonra %0 olabilir, ya da tersi. Türkçe sorularda Ekşi Sözlük, Şikayetvar veya pazaryeri yorumlarının payı da aynı biçimde kayabilir; bunu kendi izlemenle gör.
- **Kendi sitenin temelleri oynaklığa karşı sigortadır.** Platform anlaşmaları ve getirme değişiklikleri üçüncü taraf kaynakları karıştırır; ajanın okuyabildiği kendi siten, hiçbir platformun seni çıkaramayacağı tek yüzeydir ve aktarılan verilere göre Gemini'de zaten baskın kaynak sınıfıdır.
- **Her kaynak payı istatistiğini tarihli say.** "Reddit = ChatGPT kaynaklarının %1,8'i" türünden rakamlar (bu skill'dekiler dâhil) anlık görüntülerdir; bütçe bağlamadan önce tarihine bak ve kendi kaynak izlemenle (SKILL.md'deki izleme bölümü) doğrula.
- **Hız gerçek:** Orijinal pakete göre getirilen yüzeylerdeki taze içerik ~24 saat içinde kaynak gösterilebiliyor. Yapay zekâ araması tazeliği klasik SEO'dan çok daha hızlı ödüllendiriyor.

---

*Kaynak notu (orijinal paketin aktardığına göre): Ajan hazırlığı kontrol sınıflandırması Vercel/Ora'nın Is Agentic aracından (is-agentic.com) ve Frase'in Agent Readiness Checker'ından (ikisi de Ağustos 2026, atıfla) damıtıldı; AgentReady uygulama kimlikleri, güç dereceleri ve çalışma rakamları agentready.org ve Ora'nın araştırmasından (Ekim 2026, atıfla; satıcı tarafından yürütülmüş, veri seti github.com/ora/research adresinde açık) alındı; kaynak oynaklığı olayları uygulayıcı aktarımıdır (Ağustos 2026) ve öyle işaretlendi, kendi izlemenle doğrula.*
