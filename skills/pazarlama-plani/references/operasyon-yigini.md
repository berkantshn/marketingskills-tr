# Pazarlama Operasyon Yığını: AARRR Aşamalarına Göre Skill'ler ve Araçlar

Bu dosya pazarlama skill'lerini ve ilgili araç bağlantılarını (MCP veya API) öncelikle hizmet ettikleri AARRR aşamalarına eşler. Her planın 11. bölümünün kaynağıdır.

> **Kapsam notu.** Aşağıdaki skill'ler bu pakettedir (`pazarlama:<ad>`) ve `SKILL.md` → "Plan bileşenlerinin skill eşlemesi" tablosuyla tutarlıdır. Araçlar için orijinal paketin araç belgelerine bağlantı verildi (İngilizce); bir aracın MCP sunucusu olup olmadığı o belgelere göredir ve zamanla değişebilir. Türkiye'de yaygın servislerin adresleri: [tools/TURKIYE.md](../../../tools/TURKIYE.md). Orijinal paket bazı isteğe bağlı yardımcı araçları (tarayıcı otomasyonu, web sayfasından temiz metin çıkarma, not ve diyagram araçları) adıyla anar; bunlar bu pakette doğrulanmadığı için yalnız türüyle yazıldı. Plan, müşteride bulunmayan bir skill'e veya araca dayanıyorsa alttaki taktiğe dön ve bunu 13. bölümün açık kararlarında belirt.

## Tez

Orijinal pakete göre küçük bir ekip + dış pazarlama yöneticisi + yapay zekâ destekli araçlar, 15-20 kişilik geleneksel bir pazarlama biriminin çıktısını üretebilir. Skill'ler ve bağlı araçlar, eskiden her kanal için ayrı kadro gerektiren iş akışlarını kodlar.

Planın 11. bölümü bu tezi şöyle açık hâle getirir:
1. Skill'leri aşamalara eşler; kurucu hangi skill'in hangi işi yaptığını görür
2. Araç bağlantılarını (MCP/API) aşamalara eşler; kurucu araç katmanını görür
3. Yığının çalıştığını kanıtlayan somut bir operasyonel örnek verir
4. Finansman aşamasına göre açılan yetenekleri gösterir (kendi kaynağı / pre-seed → tohum → A serisi)

Her araç adının yanında müşteride **bağlı** mı yoksa **ileride** mi olduğu yazılır (`SKILL.md` → "Pazarlama operasyon yığını").

## AARRR'ye eşlenmiş pazarlama skill'leri

### Edinme skill'leri

| Skill | Ne yapar | Edinme'de ana kullanımı |
|---|---|---|
| `pazarlama:seo-denetimi` | Sitenin teknik ve sayfa içi SEO denetimi; Türkçe arama kuralları | Çeyreklik site sağlığı kontrolleri |
| `pazarlama:yapay-zeka-seo` | İçeriği yapay zekâ aramaları ve büyük dil modeli alıntıları için iyileştirir | Geleceğe dayanıklı içerik stratejisi |
| `pazarlama:programatik-seo` | Şablona dayalı SEO sayfalarını ölçekli kurar | İl/ilçe, karşılaştırma, entegrasyon sayfa sistemleri |
| `pazarlama:yapisal-veri` | Yapısal veri işaretlemesi ekler | Zengin sonuçlar, yapay zekâ alıntısına uygunluk |
| `pazarlama:site-mimarisi` | Site yapısı, menü ve iç bağlantı planı | Sütun ve alt içerik yapısı |
| `pazarlama:icerik-stratejisi` | İçerik konuları, sütunlar, ritim; Türkiye içerik takvimi | Yayın takvimini kurmak |
| `pazarlama:karsilastirma-sayfalari` | Alternatif ve karşılaştırma sayfaları | Yüksek niyetli aramaları yakalamak; rakip adı ve markası kullanımında mevzuat sınırıyla |
| `pazarlama:baglanti-kazanma` | Geri bağlantı ve dijital halkla ilişkiler | Sütun içeriklerine otorite kazandırmak |
| `pazarlama:reklam-yonetimi` | Ücretli kampanyaları planlar ve yapılandırır | Google Arama ve Alışveriş, Meta, uygulama mağazası reklamları, LinkedIn, TikTok |
| `pazarlama:reklam-kreatifi` | Reklam varyasyonları ve kreatif üretir | Platformlar arasında kreatif yinelemesi |
| `pazarlama:sosyal-medya` | Sosyal medya içeriğini planlar ve yazar | Instagram, LinkedIn, TikTok, X, YouTube |
| `pazarlama:video` ve `pazarlama:gorsel` | Video ve görsel üretimi | Reels, kısa video, ürün görselleri |
| `pazarlama:etkileyici-pazarlama` | Etkileyici ve içerik üreticisi iş birlikleri | Tüketici ürünlerinde farkındalık; reklam etiketiyle |
| `pazarlama:pazaryeri-listeleme` | Pazaryeri ürün kartı ve mağaza | Trendyol, Hepsiburada, n11, Amazon.com.tr, Çiçeksepeti, Pazarama |
| `pazarlama:uygulama-magazasi` | Uygulama mağazası sayfası iyileştirme (ASO) | App Store ve Google Play'de organik keşif |
| `pazarlama:soguk-eposta` ve `pazarlama:musteri-adayi-bulma` | B2B soğuk erişim ve aday listesi | B2B SaaS ve karma işletmelerde giden erişim; İYS ve KVKK kurallarıyla |
| `pazarlama:analitik` | Takip, GA4, dönüşüm olayları | Huni ölçümü |
| `pazarlama:ucretsiz-araclar` ve `pazarlama:lead-miknatisi` | Pazarlama aracı olarak ücretsiz araçlar ve lead mıknatısları | Bağlantı ve müşteri adayı getiren araçlar |
| `pazarlama:lansman` | Lansmanları planlar ve uygular | Pazara çıkış anları |
| `pazarlama:halkla-iliskiler`, `pazarlama:dizin-kayitlari` | Basın ve dizin kayıtları | Türk medyası, girişim medyası, global dizinler |
| `pazarlama:etkinlikler`, `pazarlama:ortak-pazarlama`, `pazarlama:topluluk-pazarlama` | Etkinlik, ortaklık ve topluluk | Fuar, buluşma, ortak kampanya, WhatsApp/Telegram toplulukları |

Orijinaldeki `marketing-website-design` (sütun ve açılış sayfası tasarımı) bu pakette yok; işlev `pazarlama:donusum-optimizasyonu` ve `pazarlama:site-mimarisi` ile karşılanır. Orijinaldeki `typefully` skill'i (paylaşım zamanlama) de yok; `pazarlama:sosyal-medya` ve bir sosyal medya planlama aracı kullanılır.

### Aktivasyon skill'leri

| Skill | Ne yapar | Aktivasyon'da ana kullanımı |
|---|---|---|
| `pazarlama:ilk-kullanim` | Kullanıcının ilk kullanım akışını iyileştirir | İlk kullanımın yeniden kurulması, aktivasyon oranı testleri |
| `pazarlama:kayit-akisi` | Kayıt akışını iyileştirir | Aktivasyonun başındaki sürtünmeyi azaltmak |
| `pazarlama:donusum-optimizasyonu` | Pazarlama sayfalarını, formları ve ödeme sayfasını iyileştirir | Sayfa, form ve açılış sayfası testleri; e-ticarette ödeme adımı |
| `pazarlama:odeme-duvari` | Ödeme duvarı ve yükseltme ekranları | Denemeden ödemeye geçiş (Gelir'le kesişir) |
| `pazarlama:acilir-pencereler` | Açılır pencereler, kayan paneller | Müşteri adayı toplama ve aktivasyon çağrıları |
| `pazarlama:metin-yazarligi` | Pazarlama metni yazar | İlk kullanım ekranları, ödeme duvarı metni, harekete geçirici çağrılar |
| `pazarlama:metin-duzeltme` | Var olan metni düzeltir ve iyileştirir | Yayından önce ses ve açıklık kontrolü |
| `pazarlama:ab-testi` | A/B testlerini planlar | İlk kullanım varyant testlerinin yapısı |
| `pazarlama:pazarlama-psikolojisi` | Metne ve dönüşüm iyileştirmeye davranış bilimini uygular | Aktivasyon anlarında ikna ilkeleri |
| `pazarlama:sms-ve-whatsapp` | SMS ve WhatsApp akışları | Mesajdan siparişe, randevu ve kurulum hatırlatmaları |

Orijinaldeki `copycraft` ve `website-copy` skill'leri bu pakette yok; işlevleri `pazarlama:metin-yazarligi` ve `pazarlama:metin-duzeltme` ile karşılanır.

### Elde tutma skill'leri

| Skill | Ne yapar | Elde tutma'da ana kullanımı |
|---|---|---|
| `pazarlama:eposta-akislari` | E-posta dizileri tasarlar | Yaşam döngüsü akışlarının kurulması |
| `pazarlama:sms-ve-whatsapp` | SMS ve WhatsApp yaşam döngüsü | Sipariş sonrası, hatırlatma, geri kazanma; İYS onayıyla |
| `pazarlama:abone-kaybi` | İptal akışı, kurtarma teklifleri, geri kazanma | İptali azaltmak, başarısız ödemeleri kurtarmak |
| `pazarlama:metin-yazarligi` / `pazarlama:metin-duzeltme` | E-posta metni üretimi | Yaşam döngüsü içeriği |
| `pazarlama:odeme-duvari` | (kesişir) Elde tutma e-postalarındaki yükseltme çağrıları | Yaşam döngüsü içinde ek satış |
| `pazarlama:ab-testi` | E-posta varyantlarını test eder | Konu satırı, çağrı, zamanlama testleri |
| `pazarlama:topluluk-pazarlama` | Kullanıcı topluluğu | Kullanımı derinleştirme, aidiyet |

### Tavsiye skill'leri

| Skill | Ne yapar | Tavsiye'de ana kullanımı |
|---|---|---|
| `pazarlama:tavsiye-programi` | Tavsiye, satış ortaklığı ve elçi programlarını planlar ve başlatır | 7. bölümün ana skill'i |
| `pazarlama:sosyal-medya` | Elçilerin paylaşabileceği içerik | Konuşma noktaları, paylaşım şablonları |
| `pazarlama:etkileyici-pazarlama` | Elçi ve içerik üreticisi açıklamaları | Reklam etiketi ve sözleşme |
| `pazarlama:metin-yazarligi` | Elçi ve satış ortağı e-posta metni | Davet, ilk kullanım, iletişim |
| `pazarlama:donusum-optimizasyonu` | Elçi başına açılış sayfaları | Atıf yüzeyi |
| `pazarlama:eposta-akislari` | Elçi yaşam döngüsü e-postaları | İlk kullanım, aylık özet, ödeme bildirimleri |

### Gelir skill'leri

| Skill | Ne yapar | Gelir'de ana kullanımı |
|---|---|---|
| `pazarlama:fiyatlandirma` | Fiyatı denetler ve iyileştirir | Paket yapısı, yıllık plan varsayılanı, değer ölçütleri, taksit ve havale/EFT |
| `pazarlama:teklif-tasarimi` | Teklif ve kampanya tasarımı | Paketler, hediye, Kasım indirim dönemi ve bayram teklifleri |
| `pazarlama:odeme-duvari` | Ödeme duvarı iyileştirme | Denemeden ödemeye, ücretsizden ücretliye geçiş |
| `pazarlama:satis-destegi` | Satış sunumları, tek sayfalık özetler, demolar | B2B satış destek materyali |
| `pazarlama:gelir-operasyonlari` | Gelir operasyonları, müşteri adayı yaşam döngüsü | Pazarlamadan satışa devir |
| `pazarlama:ab-testi` | Fiyat deneyleri | Yıllık varsayılan, tanıtım fiyatı, paket birleştirme testleri |

### Kesişen / marka temeli skill'leri

| Skill | Ne yapar | Ana kullanımı |
|---|---|---|
| `pazarlama:urun-pazarlama` | `.agents/urun-pazarlama.md` işletme bilgisi dosyasını kurar (konumlandırma, ICP, marka sesi, yasal hazırlık) | Temel; önce çalıştırılır, planın her bölümü buna dayanır |
| `pazarlama:musteri-arastirmasi` | Müşteri görüşmeleri ve anketler | 2. bölüm ve 3. bölüm (Mevcut durum) |
| `pazarlama:rakip-profili`, `pazarlama:rakip-buyume-analizi` | Rakiplerin profili ve büyüme hamleleri | 2. ve 4. bölüm |
| `pazarlama:pazarlama-psikolojisi` | Davranış bilimi | Metin, dönüşüm iyileştirme ve ödeme duvarlarını keser |
| `pazarlama:pazarlama-fikirleri` | 139 fikirlik kütüphane | Planın 12. bölümü (fikir bankası; eşleme: [fikir-capraz-tablosu.md](fikir-capraz-tablosu.md)) |
| `pazarlama:pazarlama-kurulu` | Zor bir karara birkaç uzman gözüyle bakmak | 13. bölümün açık kararları |
| `pazarlama:pazarlama-donguleri` | Planı haftalık ve aylık tekrarlayan işlere çevirir | 9. bölümden sonra uygulama ritmi |
| `pazarlama:atif-modeli`, `pazarlama:donusum-takibi` | Atıf ve dönüşüm takibi | 13. bölüm ölçümü |
| `pazarlama:pazarlama-mevzuati` | İYS, KVKK, reklam, indirim, çekiliş, abonelik, telif, sektör kısıtları | Yasal hazırlık (3. bölüm) ve her kampanya hamlesi |

## AARRR'ye eşlenmiş araç bağlantıları (MCP ve API)

"Müşteride bağlı mı?" sütunu planda müşteriye göre doldurulur. Bağlantılar orijinal paketin araç belgeleridir (İngilizce).

### Edinme araçları

| Araç | Ne sağlar | Müşteride bağlı mı? (kontrol) |
|---|---|---|
| **Ahrefs** ([belge](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/ahrefs.md)) | SEO verisi: anahtar kelime araştırması, geri bağlantılar, rakip analizi | API anahtarı `.env` içinde; koda yazılmaz |
| **DataForSEO** ([belge](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/dataforseo.md)) | Arama sonucu verisi, anahtar kelime hacmi | API anahtarı |
| **Google Search Console** ([belge](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/google-search-console.md)) | Arama görünürlüğü, sorgular | Mülk doğrulaması |
| **GA4** ([belge](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/ga4.md)) | Kanala göre trafik, dönüşüm olayları, elde tutma eğrileri | Hizmet hesabı ile; çerez onayı kurulmadan veri eksik kalır (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`) |
| **GitHub** ([belge](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/github.md)) | Pazarlama sitesi ve içerik deposu çalışmaları | Standart `gh` CLI yetkisi |
| **Google Ads** ([belge](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/google-ads.md)) | Reklam hesabı yönetimi, kampanya kurulumu, performans verisi | Bütçe açıldıktan sonra bağlanır |
| **Meta reklamları** ([belge](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/meta-ads.md)) | Instagram ve Facebook reklam yönetimi, WhatsApp'a tıklama reklamları | Bütçe açıldıktan sonra bağlanır |
| **Pazaryeri satıcı paneli** (Trendyol, Hepsiburada vb.) | Ürün, sipariş, kampanya ve reklam verisi | Çoğunlukla panel dışa aktarımı; API erişimi pazaryerinin güncel satıcı belgesinden kontrol edilir |
| **Sosyal medya planlama aracı** | Kurucunun ve markanın paylaşım ritmi | Hesap + yetki |
| **Bilgi tabanı (Notion vb.)** | Şirket içi bilgi dizinine erişim | API anahtarı |
| **Ödeme altyapısı** (iyzico, PayTR; yurt dışı satışta Stripe [belge](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/stripe.md)) | LTV hesabı, ücretli CAC mutabakatı (Gelir'le kesişir) | Panel dışa aktarımı veya kısıtlı API anahtarı |

### Aktivasyon araçları

| Araç | Ne sağlar |
|---|---|
| **App Store Connect / Google Play Console** | Sayfa varyantına göre dönüşüm, kurulum hunisi; çoğunlukla elle veya dışa aktarımla |
| **GitHub** | Mobil uygulama deposunda ilk kullanım kodu düzenlemeleri |
| **Tasarım aracı (Figma vb.)** | İlk kullanım ekranı tasarımı ve yinelemesi |
| **E-posta ve otomasyon aracı** (ör. Customer.io: [belge](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/customer-io.md); Türkiye'de Insider One, Related Digital gibi alternatifler `tools/TURKIYE.md`'de) | Uygulama içi mesaj + yaşam döngüsü e-postası koordinasyonu |
| **Ödeme altyapısı / uygulama içi satın alma** | Ödeme duvarı mantığı için abonelik durumu |
| **GA4** | Aktivasyon olaylarının ölçümü |
| **Ürün analitiği** (Mixpanel: [belge](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/mixpanel.md), Amplitude: [belge](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/amplitude.md)) | Dönem grubu (kohort) ve huni analizi; gerekirse 2. kademede |

Customer.io'nun resmî belgesine göre Customer.io MCP, hesabı Model Context Protocol destekleyen yapay zekâ araçlarına bağlar; bu araçlar çalışma alanı verisini okuyabilir, otomasyonlar ve tek seferlik gönderimler kurup yönetebilir, segmentlerle çalışabilir ([Customer.io: MCP](https://docs.customer.io/ai/mcp), İngilizce, 2026-12-01'de açıldı).

### Elde tutma araçları

| Araç | Ne sağlar |
|---|---|
| **E-posta ve otomasyon aracı** | Elde tutma altyapısı: akış kurma, segmentleme, gönderim |
| **SMS sağlayıcısı ve WhatsApp Business** (adresler `tools/TURKIYE.md` → "SMS ve WhatsApp") | Sipariş sonrası, hatırlatma ve izinli kampanya iletileri; İYS onayıyla |
| **İYS** ([iys.org.tr](https://iys.org.tr)) | Ticari ileti onay ve ret kayıtları; gönderimden önce kontrol |
| **E-ticaret altyapısı** (ikas, Ticimax, IdeaSoft, T-Soft, Shopify [belge](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/shopify.md)) | Ürün alıcılarının olayları, yaşam döngüsü tetikleyicisi |
| **Ödeme altyapısı ve uygulama mağazası panelleri** | Abonelik durumu, iptal grupları, plan değişiklikleri |
| **GA4** | Oturum olayları, elde tutma eğrileri |
| **Diğer e-posta araçları** (Klaviyo: [belge](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/klaviyo.md), Mailchimp: [belge](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/mailchimp.md), Resend: [belge](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/resend.md)) | Farklı yığınlar için alternatifler |

### Tavsiye araçları

| Araç | Ne sağlar |
|---|---|
| **Dub.co** ([belge](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/dub-co.md)) | Elçi atfı, kısa bağlantılar, elçi başına takip |
| **Ödeme altyapısı** | Komisyon muhasebesi; bireylere ödemede vergi kesintisi ve belge alıcının vergi durumuna göre değişir (`pazarlama:pazarlama-mevzuati` → `references/pazaryeri-ve-vergi.md` bölüm 13), komisyonun gelir türü teyit listesinde (`references/teyit-gerekenler.md`, "Bireylere yapılan ödemelerde vergi ve belge") |
| **GitHub** | Elçi başına açılış sayfaları |
| **E-posta ve otomasyon aracı** | Elçi yaşam döngüsü (davet → ilk kullanım → aylık özet → ödeme bildirimi) |
| **Satış ortaklığı yönetim araçları** (Rewardful: [belge](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/rewardful.md), Tolt: [belge](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/tolt.md), Mention Me: [belge](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/mention-me.md)) | Dub'a alternatifler; Türk ödeme altyapılarıyla uyumunu araç belgesinden kontrol et |

### Gelir araçları

| Araç | Ne sağlar |
|---|---|
| **Ödeme altyapısı ve uygulama mağazası panelleri** | Fiyat testleri, abonelik analitiği, iptal grubu analizi, harmanlanmış CAC hesabı |
| **E-ticaret altyapısı ve pazaryeri paneli** | Ürün satışları, katkı payı (komisyon, kargo, iade payı düşülmüş) |
| **GA4** | Gelir olayları |
| **E-posta ve otomasyon aracı** | Ödeme duvarı ve fiyatla ilgili yaşam döngüsü |
| **Bilgi tabanı** | Ticari bilgi dizini |
| **Muhasebe ve e-Fatura yazılımı** | Gerçek tahsilat ve iade; pazarlama panelleriyle mutabakat (`pazarlama:gelir-operasyonlari`) |

### Kesişen araçlar

| Araç | Ne sağlar |
|---|---|
| **Bilgi tabanı (Notion vb.)** | Ortak bilgi tabanı |
| **GitHub** | Ortak bağlam deposu (`{musteri-org}/{musteri-baglam}`); gizli depo ve müşteri izniyle (`SKILL.md` → "Üç aşama", 3. aşama) |
| **Web sayfasından metin çıkarma aracı** | Araştırma |
| **Not aracı** | Dış pazarlama yöneticisinin çalışma notları; müşteri verisi içermez |
| **Tasarım aracı** | Tasarım dosyaları |

## Finansman aşamasına göre açılan yetenekler

Planın 11. bölümü bu tabloyu (veya eşdeğerini) müşterinin bugünkü ve öngörülen finansman aşamalarına özgü biçimde içermelidir. Kademelerin bütçe profili: [finansman-asamalari.md](finansman-asamalari.md). Tutar yazılmadı; plan, tutarı bütçe yöntemiyle hesaplar ([butce-planlama.md](butce-planlama.md)) ve tarih notuyla yazar.

| Aşama | Ekip | Araçlar | Yayındaki kanallar |
|---|---|---|---|
| **Kendi kaynağı / pre-seed** | Dış pazarlama yöneticisi + kurucu ekip | Bugünkü bütün araçlar + pazarlama skill kütüphanesi + bağlı araç katmanı | Yalnız organik (SEO, içerik, uygulama mağazası ve pazaryeri organik, kurucunun sosyal medyası, WhatsApp, etkinlikler, ağızdan ağıza, elçiler) |
| **Tohum turu kapanınca** | + ilk pazarlama işe alımı (yaşam döngüsü/içerik sahibi) | + reklam hesapları (Google, Meta, uygulama mağazası reklamları, B2B'de LinkedIn) + `pazarlama:reklam-yonetimi` devreye girer | + ücretli edinme pilotu (2. kademe test bütçesi) |
| **Tohum yatırımının kullanılması** | + tasarımcı (yarı zamanlı olabilir) | + analitik genişlemesi (gerekirse ürün analitiği) | + ücretli kanal ölçekleme + ilk lansmanlar (`pazarlama:lansman`) |
| **A serisi** | + performans pazarlaması lideri + içerik lideri | + ayrı yazılım bütçesi + sponsorlu etkinlik bütçesi | + ücretli kanalın kanıtlanmış bütün kanallarda ölçeklenmesi + yurt dışı açılımı değerlendirmesi + B2B dikey genişleme |
| **B serisi ve sonrası** | Tam kadro pazarlama birimi (10 kişiyi aşan) | + ajans ortaklıkları + halkla ilişkiler ajansı | + marka kampanyaları + satın almalar + kategori düzeyinde sponsorluklar |

Kendi kaynağıyla büyüyen KOBİ ve e-ticaret satıcısında "Aşama" sütununa yatırım turu yerine ciro ve sezon eşiklerini yaz ("aylık ciro X'i geçince", "Kasım indirim dönemi öncesi").

## Somut örnek testi

Planın 11. bölümü yığın tezini kanıtlayan en az bir somut operasyonel örnek içermelidir. Örnek:
- Belirli bir olay olmalı (soyut iddia değil)
- Mümkünse bu müşterinin kendi geçmişinden olmalı (en inandırıcısı)
- Teknik olmayan birinin yığınla işi yaptığını göstermeli (ayrı mühendislik kaynağı olmadan çalıştığını kanıtlar)

Örnek anlatımlar (kurgusal; biçimi göstermek içindir, gerçek bir müşteriye ait değildir):
- *"Açılış toplantısında teknik olmayan kurucu, e-posta aracının MCP bağlantısıyla terk edilmiş sepet akışını canlı olarak taslakladı. Bu, kurucunun yaşam döngüsü işini skill düzeniyle kendi başına çıkarabildiğini doğruladı."*
- *"İki haftada ekip, `pazarlama:programatik-seo` ile SEO aracının API'si ve GitHub bağlantısını kullanarak sıfırdan 14 sıralanan anahtar kelimeye çıktı; ayrı bir SEO işe alımı gerekmedi."*
- *"İlk geri kazanma kampanyası, ödeme verisi ve GA4 ile çıkarılan, LTV'si yüksek ama son dönemde etkin olmayan ve ticari ileti onayı İYS'de kayıtlı kullanıcılara gönderildi; ekip hedef listeyi elle ayıklamadan kurdu."*

Müşterinin geçmişinde henüz böyle bir an yoksa örneği *ilk hamle* olarak çerçevele: "İşte ekibin yığını doğrulamak için ilk hafta yapacağı gösterim:"

## Yığın (henüz) uygulanamıyorsa

Araç bağlantısı kurulmamış müşterilerde 11. bölümü farklı çerçevele:
- Bugünkü araçlarla UYGULANABİLEN skill'leri listele
- Hangi bağlantının planın hangi bölümünü açacağını adlandır
- Bağlantı kurulumunu temel onarımlarla birlikte 1. çeyrek önceliği yap
- Panel dışa aktarımıyla (CSV) çalışmanın da meşru bir başlangıç olduğunu yaz; pazaryeri ve uygulama mağazası verisinin çoğu bu yolla gelir

Yığın bağlı değilse plan yapay zekâ destekli yığın tezini iddia edemez. Durum konusunda dürüst ol.

**Veri ve gizlilik:** Bağlı araçlara müşteri verisi gidiyorsa (e-posta listesi, ödeme verisi, CRM) bunun yurt dışındaki bir servise aktarım olup olmadığını ve müşterinin aydınlatma metninde yer alıp almadığını kontrol et: `pazarlama:pazarlama-mevzuati` (bkz. `references/kvkk.md`). API anahtarları `.env` dosyasında tutulur, plana ve depoya yazılmaz. Hukuki tavsiye değildir.
