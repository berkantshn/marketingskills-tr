# Müşteri Adayı Bulmada Veri Kaynakları

Bütün dallar için araç ve kaynak seçimi rehberi. Önce Türkiye'nin resmî ve kamuya açık kaynakları, sonra global veri araçları.

Kurallar:

- Türkiye kaynaklarındaki olgular kaynağın kendi resmî sayfasından alındı ve adresi yanında; sayfalar 2026-12-01'de açıldı. Arama ekranları ve sayfa düzenleri değişebilir, kullanmadan önce güncel hâline bak.
- Global araçların özellik, kapsam, doğruluk ve fiyat bilgileri **orijinal pakete göre** aktarıldı; bu çalışmada araçların kendi belgelerinden doğrulanmadı. Karar vermeden önce aracın güncel belgesine bak.
- Her kaynağın kullanım koşulları ve KVKK boyutu için önce [uyum-ve-kvkk.md](uyum-ve-kvkk.md).

---

## Hedefe göre kaynak seçimi

| Hedef | Türkiye'de başlangıç | Global araçlar | Not |
|---|---|---|---|
| **İlk hesap listesi (B2B / SaaS)** | Sektör dernekleri, fuar katılımcıları, oda kaynakları, pazaryeri mağazaları, girişim veri tabanları | Apollo, ZoomInfo, Clay | Global araçların Türk KOBİ'lerindeki kapsamını kendi deneme ölçümünle gör (bkz. [kaynak-bulma-ve-zenginlestirme.md](kaynak-bulma-ve-zenginlestirme.md)) |
| **Şirketin varlığını ve türünü doğrulama** | Ticaret Sicili Gazetesi, şirketin sitesindeki yasal bilgiler (unvan, MERSİS) | — | Tacir/esnaf dayanağı da buradan çıkar |
| **Karar vericiyi bulma** | Şirketin "Hakkımızda" ve ekip sayfaları, LinkedIn (elle) | Sales Navigator (elle), Apollo, ZoomInfo | Sales Navigator'ı asla toplu kazıma |
| **Teknoloji altyapısı (SaaS dalı)** | Şirketin iş ilanları, sitesindeki entegrasyon ve alt işleyen (alt yüklenici) sayfaları | BuiltWith, Wappalyzer | |
| **Yatırım sinyali (SaaS dalı)** | Girişim haberleri ve veri tabanları (Webrazzi, Startups.watch gibi), halka açıksa KAP | Crunchbase, Pitchbook | Türk girişimlerinde global veri tabanlarının kapsamı sınırlı olabilir |
| **Büyük ve halka açık şirketler** | KAP | — | Finansal rapor ve özel durum açıklamaları |
| **Kamu alımları** | EKAP ihale arama | — | Kamuya satanlar ve ihaleyi kazanan yüklenicilere satanlar için; sinyal olarak kullanımı [sinyal-oyunlari.md](sinyal-oyunlari.md) dosyasında |
| **E-posta deseni bulma** | Şirketin sitesinde yayımlanan adresler | Hunter, Snov, Apollo | Tahmin her zaman doğrulama ile biter; KVKK temkini |
| **E-posta doğrulama** | — | Truelist, Hunter, NeverBounce, ZeroBounce | Erişim listesine eklemeden önce her zaman |
| **Ziyaretçi tanımlama (sıcak ilgi)** | — | RB2B, Warmly, Vector, Ploy | KVKK açısından belirsiz; [uyum-ve-kvkk.md](uyum-ve-kvkk.md) bölüm 4 |
| **Tetikleyici olay takibi** | Google Alerts, sektör haber siteleri, Ticaret Sicili Gazetesi ilanları, KAP bildirimleri | Feedly, Sales Navigator uyarıları | Ücretsiz seçenekler çoğu iş için yeter |
| **Yerel işletme keşfi** | Google Haritalar ve İşletme Profili (elle), işletmenin sitesi ve sosyal medya hesapları | — | Tarayıcı destekli, toplu çıkarım yok |

---

## Türkiye'nin resmî ve kamuya açık kaynakları

### Türkiye Ticaret Sicili Gazetesi

**Ne olduğu (resmî kaynak):** Ticaret Bakanlığı'na göre kanun ve yönetmelikte aksi belirtilmedikçe tescil edilen hususlar Türkiye Ticaret Sicili Gazetesi'nde ilan edilir; sicil kayıtları alenidir, herkes sicilin içeriğini ve müdürlükte saklanan belgeleri inceleyebilir ve giderini ödeyerek onaylı suretlerini alabilir (https://ticaret.gov.tr/ic-ticaret/ticaret-sicili). Gazetenin sitesi: https://www.ticaretsicil.gov.tr.

**Aday bulmada kullanımı:**

- **Doğrulama:** Şirket gerçekten var mı, türü ne (A.Ş., Ltd. Şti. gibi şirket türleri tacir dayanağıdır), ticaret unvanı ne. Şirketin sitesindeki yasal bilgiler sayfası, mesafeli satış sözleşmesi veya KVKK aydınlatma metni çoğu zaman unvanı ve MERSİS numarasını yazar; marka adı ile unvan farklı olabilir.
- **Tetikleyici olaylar:** Kuruluş, adres değişikliği (taşınma, yeni şube), sermaye değişikliği, birleşme ve bölünme ilanları. Her ilanın tarihini ve türünü kaydet. Sermaye artırımını "yatırım aldılar" diye yorumlama; ayrı bir kaynakla doğrulanmadıkça çıkarımdır.
- **Kişi verisi:** İlanlarda ortak ve yönetici adları geçer. Bunları iletişim listesi kaynağı gibi kullanma ([uyum-ve-kvkk.md](uyum-ve-kvkk.md) bölüm 5).
- Arama ekranının hangi alanlarla çalıştığını ve erişim koşullarını sitenin kendisinden izle; bu paket arama ekranını doğrulamadı.

### KAP (halka açık şirketler)

**Ne olduğu (resmî kaynak):** Kamuyu Aydınlatma Platformu, kamuya açıklanması gereken bildirimlerin elektronik imzalı olarak iletildiği ve kamuya duyurulduğu elektronik sistemdir; işletimini Merkezi Kayıt Kuruluşu A.Ş. yürütür; payları borsada işlem gören şirketler finansal raporlarını, özel durum açıklamalarını ve diğer bildirimlerini buradan yayımlar (https://kap.org.tr/tr/about/genel-bilgi).

**Aday bulmada kullanımı:** Yalnız büyük ve halka açık hesaplar için. Özel durum açıklamaları yeni yatırım, satın alma, iş birliği ve yeni iş kolu gibi tetikleyicileri tarihli olarak gösterir; finansal raporlar ölçek ve öncelikler hakkında bilgi verir. Bildirimi birebir alıntıla ve tarihini yaz; yorumunu çıkarım olarak işaretle. Çoğu KOBİ KAP'ta yoktur.

### TOBB, ticaret ve sanayi odaları

TOBB'un ana sayfasında (https://www.tobb.org.tr/Sayfalar/AnaSayfa.php, 2026-12-01'de bakıldı) il bazında oda ve borsa arama, "Sanayi Veritabanı" ve NACE kodu sorgulama bağlantıları bulunur. Sanayi Veritabanı'nın içeriği, erişim şartı ve kullanım koşulları bu çalışmada doğrulanamadı (sayfa tarayıcıda çalışan bir uygulama olarak açılıyor).

**Kullanımı:**

- Hedef ilin ve sektörün odasını bul; bazı odalar üye rehberi veya firma arama ekranı yayımlar, bazıları yayımlamaz. Yayımlanıyorsa kullanım koşullarına bak, elle ve ölçülü kullan, yalnız şirket bilgisini al.
- NACE kodları, sektör tanımını kesinleştirmek için işe yarar (ideal müşteri profilinde "sektör" alanı).
- Oda ve borsaların yayımladığı rehberleri pazarlama listesi olarak satın alıp almama kararı, kaynağın ve sözleşmenin açıklığına bağlıdır ([uyum-ve-kvkk.md](uyum-ve-kvkk.md) bölüm 4).

### Sektör dernekleri ve birlikleri

Birçok sektör derneği üye listesini sitesinde yayımlar. Üyelik, şirketin o sektörde aktif olduğunu gösteren iyi bir işarettir ve listeler niş sektörlerde global veri tabanlarından daha eksiksiz olabilir. Listeyi hesap kaynağı olarak kullan; kişi bilgilerini toplu kopyalama, sitenin koşullarına bak.

### Fuar katılımcı listeleri

Fuara katılım, şirketin o sektörde para ve zaman harcadığını gösterir. Yurt içi fuarların yıllık takvimini TOBB Fuarlar Müdürlüğü yayımlar ve yıl içinde günceller (https://fuarlar.tobb.org.tr/). Katılımcı listesini fuarın düzenleyicisi yayımlar; kullanım koşulları düzenleyicinin sitesindedir. Fuar öncesi listesi randevu almak, fuar sonrası listesi takip için kullanılır. Fuar katılımı ve erişim için `pazarlama:etkinlikler`.

### Google Haritalar ve Google İşletme Profili

Google'ın kurallarına göre İşletme Profili, müşterilerin ziyaret edebileceği fiziksel bir konumu olan veya müşterilere bulundukları yerde hizmet veren işletmeler içindir; sanal ofisler uygun değildir (https://support.google.com/business/answer/3038177?hl=tr). Bu yüzden profil, yerel işletmenin fiziksel olarak faaliyet gösterdiğine dair iyi bir işarettir; puan, yorum sayısı, çalışma saatleri ve web sitesi bağlantısı ise nitelendirmede kullanılır.

Haritalar'ı elle keşif için kullan, toplu çıkarım yapma; programlı erişim için Places API koşulları ([uyum-ve-kvkk.md](uyum-ve-kvkk.md) bölüm 5). Yerel işletme dalının ayrıntıları [yerel-isletme-aday-bulma.md](yerel-isletme-aday-bulma.md) dosyasındadır.

### EKAP (kamu ihaleleri)

Kamu İhale Kurumu'nun sitesi Elektronik Kamu Alımları Platformu için "İhale Arama" bağlantısı verir (https://www.kik.gov.tr/ → https://ekapv2.kik.gov.tr/ekap/search, 2026-12-01'de bakıldı). Kamuya satan işletmeler için hangi kurumun neyi, ne zaman aldığını gösterir. İhale ve sonuç ilanlarını satın alma sinyali olarak kullanmak [sinyal-oyunlari.md](sinyal-oyunlari.md) dosyasında anlatılır.

### LinkedIn

Türkiye'de B2B karar vericilerin en çok bulunduğu yer. Elle araştırma (şirket sayfası, çalışan araması, paylaşımlar) uygundur; kazıma ve otomasyon Kullanıcı Sözleşmesi'yle yasaktır ([uyum-ve-kvkk.md](uyum-ve-kvkk.md) bölüm 5).

### İş ilanları

Kariyer.net gibi iş ilanı siteleri, LinkedIn iş ilanları ve şirketin kendi kariyer sayfası. İlan, şirketin bir ihtiyacı kabul etmesidir: hangi rolü aradığı, hangi araçları kullandığı, hangi şehre açıldığı. İlanı açan kişinin adını listeye alma. Sinyal olarak kullanımı [sinyal-oyunlari.md](sinyal-oyunlari.md) dosyasında.

### Pazaryeri mağaza sayfaları

E-ticaret satıcılarına satıyorsan (ör. kargo, muhasebe, ajans hizmeti, entegrasyon yazılımı) Trendyol, Hepsiburada, n11, Amazon.com.tr gibi pazaryerlerindeki mağaza sayfaları hesap kaynağıdır: kategori, ürün sayısı, puan ve yorum sayısı ölçek hakkında fikir verir. Pazaryerlerini kazıma; mağazayı bulduktan sonra satıcının kendi sitesinden ve resmî kayıtlardan doğrula.

---

## Global veri araçları

### Apollo

**Kullanım:** Genel B2B ve SaaS şirket ve kişi verisi. Elinde liste yoksa en iyi başlangıç noktası.

**Orijinal pakete göre güçlü yanları:** Çok büyük kişi ve şirket veri tabanı; sektör, ölçek, teknoloji ve sinyal filtreleri; tümleşik e-posta ve LinkedIn bulucu; kullandıkça öde ve kademeli planlar.

**Dikkat:** Veri tazeliği değişkendir, "Sıcak" demeden önce yeniden doğrula. Orijinal pakete göre e-posta doğruluğu yaklaşık %60-80'dir, her zaman doğrulama aracından geçir. Toplu dışa aktarma sınırları vardır. Türk KOBİ'lerinde kapsamı kendi ölçümünle gör.

**Entegrasyon:** [apollo.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/apollo.md) (İngilizce)

### Clay

**Kullanım:** Birden çok sağlayıcıyla zenginleştirme, sıralı sorgu (waterfall), özel puanlama. Liste kalitesi liste büyüklüğünden önemliyse.

**Orijinal pakete göre güçlü yanları:** Sağlayıcıları sırayla sorgulayıp ilk doğrulanmış sonuçta durma (sıralama ve deneme ölçümü için [kaynak-bulma-ve-zenginlestirme.md](kaynak-bulma-ve-zenginlestirme.md)); yüzden fazla veri sağlayıcı entegrasyonu; adreslerden yapay zekâ ile bilgi çıkarma; özel sütun ve puanlama formülleri; yerleşik MCP sunucusu.

**Dikkat:** Kredi başına fiyatlama büyük listelerde hızla yükselir; iş akışlarını gereğinden karmaşık kurmak kolaydır.

**Entegrasyon:** [clay.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/clay.md) (İngilizce)

### ZoomInfo

**Kullanım:** Kurumsal B2B ve niyet verisi; orta ve büyük ölçekli alıcılar.

**Orijinal pakete göre:** Kurumsal düzeyde şirket verisi derinliği; niyet sinyalleri (teklifinle ilgili konuları araştıran şirketler); yüksek tutarlı B2B satışlar için güçlü; yerleşik MCP sunucusu. Yıllık ücreti yüksektir, genellikle çok yıllık sözleşme ister ve KOBİ hedeflemesi için fazladır.

**Entegrasyon:** [zoominfo.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/zoominfo.md) (İngilizce)

### Sıralı sorgu toplayıcıları (FullEnrich, LeadMagic)

**Kullanım:** E-posta ve telefon zenginleştirmeyi, birkaç sağlayıcıyı sırayla sorgulayan tek bir API çağrısıyla yapmak. Clay'de sıralı sorgu kurmanın daha basit alternatifi.

**Dikkat:** Kapsam ve yanlış sonuç oranı ideal müşteri profiline göre değişir; bağlanmadan önce deneme ölçümünü yap. Sonuçları yine de doğrula: adres bulmak, adresi teyit etmek değildir.

**Entegrasyon:** [fullenrich.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/fullenrich.md), [leadmagic.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/leadmagic.md) (İngilizce)

### Clearbit (eski)

Orijinal pakete göre Clearbit HubSpot'a katıldı (Breeze Intelligence); ücretsiz araçları 2025'te sona erdi ve yeni bağımsız API erişimi genel olarak sunulmuyor. HubSpot kullanıyorsan onun zenginleştirmesini, kullanmıyorsan yukarıdaki sağlayıcıları kullan.

**Entegrasyon:** [clearbit.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/clearbit.md) (İngilizce)

### Hunter ve Snov

**Kullanım:** E-posta deseni bulma ve küçük listelerde hafif doğrulama.

**Orijinal pakete göre:** Hunter alan adına göre adres bulur, yerleşik doğrulaması vardır, ara sıra kullanım için ücretsiz katmanı yeterlidir. Snov adres bulma ve e-posta dizisi (gönderim aracıyla örtüşen) sunar, toplu doğrulama yapar, ölçekte Hunter'dan ucuzdur.

**Dikkat:** İkisi de desen tahmini yapar; doğruluk şirketin adres deseninin tahmin edilebilir olmasına bağlıdır. Sonuçları erişimden önce ayrı bir doğrulama aracından geçir. Tahminin KVKK boyutu için [uyum-ve-kvkk.md](uyum-ve-kvkk.md) bölüm 4.

**Entegrasyon:** [hunter.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/hunter.md), [snov.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/snov.md) (İngilizce)

### Truelist

Truelist orijinal paketin bakımını yapan kişinin ürünüdür; kullanıcıya önerirsen bunu belirt.

**Kullanım:** Kişileri erişim listesine eklemeden önce teslim edilebilirlik doğrulaması.

**Orijinal pakete göre:** Tekil ve toplu doğrulama; adres durumunu (geçerli, geçersiz, riskli, bilinmiyor, her adresi kabul eden) ve alt durumunu (tek kullanımlık adres, rol adresi, SMTP kontrolü başarısız gibi) döndürür, yazım hatası önerir; her adresi kabul eden alan adlarını, rol adreslerini, spam tuzaklarını ve tek kullanımlık sağlayıcıları yakalar; resmî MCP sunucusu, SDK'lar ve yaygın pazarlama araçlarıyla entegrasyonları vardır; adres başına ücretlendirilir.

**Neden önemli:** Orijinal pakete göre geri dönme oranı %2'yi geçince soğuk e-posta itibarı hızla düşer; bu yüzden göndermeden önce doğrulama adımı atlanmaz.

**Entegrasyon:** [truelist.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/truelist.md) (İngilizce)

### LinkedIn Sales Navigator

**Kullanım:** Karar vericiyi elle bulmak. Yalnız araştırma aracı olarak kullanıldığında B2B ve SaaS için en iyi kaynak.

**Orijinal pakete göre güçlü yanları:** En doğru karar verici verisi; anlık iş değişikliği, paylaşım ve sinyaller; aday listeleri, uyarılar, kayıtlı aramalar; InMail kredileri (soğuk e-postadan ayrı bir kanal).

**Kesin kurallar:**

- **Asla toplu kazıma.** LinkedIn kazıyıcıları yasaklar; hesap kapatma riski gerçektir.
- Sales Navigator'ı araştırma ekranı olarak kullan: profili aç, oku, not al, gerekli bilgiyi elle yaz.
- LinkedIn verisi sunduğunu söyleyen araçların kaynağının meşruluğunu, uyumlu varsaymadan önce kontrol et.

**Entegrasyon:** Orijinal pakete göre bireysel düzeyde MCP veya API erişimi yok; yalnız elle araştırma.

### BuiltWith ve Wappalyzer

**Kullanım:** Teknoloji altyapısına göre nitelendirme (SaaS dalı).

**Orijinal pakete göre:** BuiltWith çok sayıda teknolojiyi izler, ücretli API ve toplu sorgu ile geçmiş veriyi (altyapının ne zaman değiştiği) sunar. Wappalyzer ücretsiz tarayıcı eklentisi ve ücretli API sunar, kapsamı daha hafiftir ama tekil sorgularda hızlıdır. Yüksek güven için ikisini karşılaştır.

**Türkiye notu:** Türk e-ticaret sitelerinde altyapı (ikas, Ticimax, IdeaSoft, T-Soft, Shopify gibi) sitenin alt bilgisinden veya kaynak kodundan da görülebilir; araçların bu altyapıları tanıyıp tanımadığını kendin kontrol et.

### Crunchbase

**Kullanım:** Yatırım sinyalleri (SaaS dalı).

**Orijinal pakete göre:** Ücretsiz katman son yatırımları gösterir; ücretli planlar uyarı ve derin geçmiş açar, API erişimi ücretlidir. Kapsamı en iyi girişim sermayesi almış şirketlerde; kendi kaynağıyla büyüyen ve küçük işletmeler eksik temsil edilir. Veri şirketlerin kendi beyanıdır, tutarları bağımsız doğrula.

**Türkiye notu:** Türk girişimlerinin yatırım haberleri için Türk girişim medyası ve veri tabanlarına da bak; tutarı ve tarihi haberin kendisinden doğrula.

### GitHub (yıldız verenler, çatallar, izleyenler)

**Kullanım:** Geliştirici niyetine göre aday bulma; özellikle geliştirici aracı satan SaaS için. Rakip veya kategoriyi tanımlayan depolara yıldız verenler pazarda olan kişilerdir.

**Orijinal pakete göre:** Herkese açık API (kazıma sorunu yok), yüksek sinyal kalitesi, çatal (fork) yıldızdan güçlü bir sinyaldir; kimlik doğrulamalı kullanımda saatlik istek sınırı geniştir. Orijinal paketteki komut satırı aracı bu pakete taşınmadı. Kullanıcıların küçük bir kısmı e-posta yayımlar; çok popüler depolar gürültülüdür, daha küçük ve hedefli depolar daha iyi sinyal verir; adayların çoğu bireydir, şirketini profilinden veya LinkedIn'den bulman gerekir.

**KVKK notu:** GitHub kullanıcıları bireydir; profil verisini toplu listeye almak kazıma ile aynı temkini gerektirir ([uyum-ve-kvkk.md](uyum-ve-kvkk.md) bölüm 4). Şirketi hesap olarak kullan, kişiye şirket kanalından ulaş.

**Entegrasyon:** [github.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/github.md) (İngilizce)

### Firecrawl ve Browserbase (tek hedef site araştırması)

**Kullanım:** Keşif sırasında bulduğun bir adayın **kendi sitesinden** içerik çıkarmak. Google Haritalar, LinkedIn veya pazaryeri gibi platformların kendisini kazımak için değil.

- **Firecrawl:** Sayfayı yapay zekâya uygun markdown olarak almak için; yerel işletmenin sitesi var mı, çalışıyor mu kontrolü, şirketin hakkımızda ve ekip sayfalarından bilgi çıkarma. Orijinal pakete göre MCP sunucusu ve çeşitli dillerde SDK'ları var.
- **Browserbase:** Gerçek tarayıcı gerektiğinde: JavaScript ağırlıklı sayfalar, çerez onayı pencereleri, oturum durumu. Orijinal pakete göre Playwright/Puppeteer ile tam tarayıcı kontrolü ve Stagehand ile doğal dille çıkarım sunar.

**Kesin uyum çizgisi:** Bu araçlar teknik olarak her adrese yöneltilebilir. Uygun olan: elle bulduğun tek bir işletmenin kendi sitesinden, sitenin koşulları izin veriyorsa, işletme bilgisini almak. Uygun olmayan: Haritalar, LinkedIn arama sonuçları, pazaryeri listeleri veya koşulları toplu çıkarımı yasaklayan herhangi bir platform. Keşif platformlarda elle; çıkarım işletmelerin kendi sitelerinde.

**Entegrasyon:** [firecrawl.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/firecrawl.md), [browserbase.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/browserbase.md) (İngilizce)

### Ziyaretçi tanımlama (RB2B, Warmly, Vector, Ploy)

**Kullanım:** Siteni anonim gezenleri sıcak ilgi sinyali olarak şirket veya kişi düzeyinde tanımak.

**Orijinal pakete göre:** Piksel tabanlı ziyaretçi → şirket eşleştirmesi; önemli ziyaretlerde bildirim. Ploy, orijinal paketin doğrulanmış ortağıdır (orijinal paket bunu tavsiye değil açıklama olarak belirtir) ve yalnız Ploy'da barındırılan sitelerde çalışır.

**Türkiye notu:** Piksel ve benzeri teknolojiler KVKK Çerez Rehberi'nin kapsamı dışında kalıyor ve bu araçlara özgü Kurul tutumu doğrulanmadı (`pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md` → "Müşteri verisini reklam platformlarına göndermek ve ziyaretçi tanımlama"; hukuki tavsiye değildir). Kişi düzeyinde tanımlama, şirket düzeyinden daha yüksek risk taşır. Çerez onayı, aydınlatma metni ve hukukçu onayı olmadan başlatma. Bir aracın "onay paneli gerekmez" demesi senin için hukuki karar yerine geçmez.

**Entegrasyon:** [rb2b.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/rb2b.md), [ploy.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/ploy.md) (İngilizce)

---

## Ücretli aracı olmayanlar için

- **Google araması:** tam işletme adı + şehir + rol
- **LinkedIn (elle, kazıma yok):** şirket sayfaları, çalışan araması
- **Ticaret Sicili Gazetesi:** şirket türü, unvan ve şirket olayları
- **KAP:** halka açık şirketlerin bildirimleri
- **Oda, dernek ve fuar katılımcı listeleri:** koşullarına uyarak, hesap kaynağı olarak
- **Google Haritalar:** yerel işletme keşfi
- **Şirket siteleri, hakkımızda, kariyer ve yasal bilgiler sayfaları:** her iddianın birincil kaynağı
- **Alt işleyen (subprocessor) ve veri işleme sayfaları:** şirketin müşteri verisini işleyen tedarikçileri; bir aracın kullanıcılarını bulmak için `"alt işleyenler" "<araç>"` veya `"subprocessors" "<araç>"` diye ara
- **Wappalyzer tarayıcı eklentisi:** teknoloji altyapısına hızlı bakış
- **Crunchbase ücretsiz katmanı, Hunter ücretsiz katmanı:** sınırlı sayıda sorgu
- **Haber siteleri ve Google Alerts:** tetikleyici olay takibi

Araçlı iş akışından yavaştır, ama kullanıcı emeği koymaya hazırsa küçük ve yüksek kaliteli liste çıkarır.

---

## Sıralama önerisi

Tam araçlı tipik akış:

1. **İdeal müşteri profilini tanımla:** işletme bağlamı dosyasından (araç gerekmez)
2. **İlk liste:** Apollo veya ZoomInfo (şirket filtreleri), Türkiye'de ayrıca dernek, fuar ve oda kaynakları
3. **Doğrula:** şirket türü ve unvan (Ticaret Sicili Gazetesi, şirketin yasal bilgiler sayfası)
4. **Zenginleştir:** Clay ile sıralı sorgu (teknoloji, yatırım, tetikleyici olaylar)
5. **Karar vericiyi bul:** Sales Navigator'da elle
6. **E-posta deseni:** önce şirketin yayımladığı adresler, sonra Hunter veya Apollo
7. **E-posta doğrulama:** son listeden önce Truelist veya benzeri
8. **Teslim et:** erişim metni için `pazarlama:soguk-eposta`

Sırayı kullanıcının gerçekten erişebildiği araçlara göre uyarla.
