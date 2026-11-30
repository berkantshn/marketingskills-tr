# Taktik Yönlendirme

Bir analizdeki her taktik, onu yürütecek skill'i ve tekrar eden işlerde onu sürdürecek döngüyü adıyla söyler. Her taktiği bu tabloyla yönlendir. Taktiğin istemini o skill'le başlat ve analizin ayrıntılarını (formül, sayfa ailesi, kanıt bağlantısı) aktar.

**Döngüler hakkında:** Üçüncü sütundaki döngüler `pazarlama:pazarlama-donguleri` (henüz yayımlanmadıysa orijinal paketteki `marketing-loops`) skill'indeki döngülerdir. Türkçe adlar bu uyarlamanın çalışma adlarıdır; parantezdeki İngilizce ad orijinal paketteki karşılığıdır. Türkçe skill yayımlandığında oradaki adı esas al.

**Henüz yayımlanmamış skill'ler:** Tabloda `*` ile işaretli skill'ler henüz yayımlanmadıysa orijinal paketteki karşılıklarını kullan: `pazarlama:lansman` → `launch`, `pazarlama:halkla-iliskiler` → `public-relations`, `pazarlama:topluluk-pazarlama` → `community-marketing`, `pazarlama:dizin-kayitlari` → `directory-submissions`, `pazarlama:ortak-pazarlama` → `co-marketing`, `pazarlama:musteri-adayi-bulma` → `prospecting`, `pazarlama:soguk-eposta` → `cold-email`, `pazarlama:satis-destegi` → `sales-enablement`, `pazarlama:gelir-operasyonlari` → `revops`, `pazarlama:etkinlikler` → `events`.

## İçindekiler
- Yönlendirme tablosu
- İstemi yazmak
- Örnek

---

## Yönlendirme tablosu

| Analizin bulduğu | İşi yürüten skill | Onu sürdüren döngü |
|---|---|---|
| Marka dışı trafik taşıyan bir sayfa ailesi (şablonlar, entegrasyonlar, kullanım alanları, il/ilçe sayfaları) | `pazarlama:programatik-seo` | Programatik SEO kalite döngüsü (programmatic-SEO quality loop) |
| Sıralama alan karşılaştırma veya alternatif sayfaları | `pazarlama:karsilastirma-sayfalari` | Anahtar kelime açığı döngüsü (keyword-gap loop) |
| Trafik getiren sözlük, rehber veya blog | `pazarlama:icerik-stratejisi`, ardından `pazarlama:metin-yazarligi` | İçerik takvimi doldurma döngüsü (content-calendar refill loop) |
| Yapay zekâ cevaplarında ilk anılan ve kaynak gösterilen | `pazarlama:yapay-zeka-seo` | Yapay zekâ cevabı kontrol döngüsü (AI-answer check loop) |
| Çok sayıda alan adından tek bir varlığa bağlantı | `pazarlama:baglanti-kazanma` | Geri bağlantı adayı bulma döngüsü (backlink-prospecting loop) |
| Trafik kazanan ücretsiz bir araç veya hesaplayıcı | `pazarlama:ucretsiz-araclar` | (yok; tek seferlik yapım) |
| Bir ağda uzun süredir yayında olan reklamlar | Yapı için `pazarlama:reklam-yonetimi`, kreatif için `pazarlama:reklam-kreatifi` | Günlük kreatif döngüsü, reklam yorgunluğu döngüsü (daily-creative-drop loop, ad-fatigue loop) |
| Erişim getiren, rakam paylaşan kurucu gönderileri | `pazarlama:sosyal-medya` | İçerik yeniden kullanma döngüsü (content-repurposing loop) |
| Bir kanalda kazanan bir içerik biçimi veya formülü | `pazarlama:sosyal-medya` (kısa video senaryoları ve gönderiler), üretim için `pazarlama:video` | Nişteki aykırı içerik döngüsü (niche-outlier loop) |
| Ürünü anlatan üreticiler | `pazarlama:etkileyici-pazarlama` | Üretici keşif döngüsü (creator-scouting loop) |
| Lansman, lansman haftası veya Product Hunt sıçraması | `pazarlama:lansman`* | Lansman tepki döngüsü (launch-reaction loop) |
| Basın veya podcast turları | `pazarlama:halkla-iliskiler`* | Gündem yakalama döngüsü (newsjacking loop) |
| Kayıt getiren topluluk başlıkları | `pazarlama:topluluk-pazarlama`* | Topluluk etkileşim döngüsü (community-engagement loop) |
| "X ile yapıldı" rozeti veya paylaşılan çıktı döngüsü | `pazarlama:tavsiye-programi` (döngü tasarımı), `pazarlama:kayit-akisi` (açılış adımı) | Tavsiye dürtme döngüsü (referral-nudge loop) |
| Ortaklık veya tavsiye programı | `pazarlama:tavsiye-programi` | Tavsiye dürtme döngüsü (referral-nudge loop) |
| Dizin ve pazaryeri listeleri | `pazarlama:dizin-kayitlari`*; pazaryeri mağazası için `pazarlama:pazaryeri-listeleme` | Dizin kayıt döngüsü (directory-submission loop) |
| Pazaryeri mağazasının hızla büyüyen değerlendirme sayısı veya kampanya katılımı | `pazarlama:pazaryeri-listeleme`, kampanya teklifi için `pazarlama:teklif-tasarimi` | (yok; kampanya dönemine göre) |
| Hızlı ilk sonuç, hafif kayıt | `pazarlama:kayit-akisi`, `pazarlama:ilk-kullanim` | İlk kullanım kayıp döngüsü (onboarding drop-off loop) |
| Büyümeyle örtüşen bir fiyat veya paket değişikliği | `pazarlama:fiyatlandirma` | Fiyat sayfası deney döngüsü (pricing-page-experiment loop) |
| Dönüştüren bir deneme veya kredi modeli | `pazarlama:odeme-duvari` | Deneme dönüşüm döngüsü (trial-conversion loop) |
| İş ortağı veya entegrasyon listeleri | `pazarlama:ortak-pazarlama`* | İş ortağı hattı döngüsü (partner-pipeline loop) |
| Yaşam döngüsü e-postası veya uygulama içi dürtmeler | `pazarlama:eposta-akislari` | Yaşam döngüsü e-postası yenileme döngüsü (lifecycle-email-refresh loop) |
| Lead mıknatısı veya kilitli içerik | `pazarlama:lead-miknatisi` | Lead toplama varlığı döngüsü (lead-capture-asset loop) |
| Tanımlı bir hesap listesine dış satış | `pazarlama:musteri-adayi-bulma`*, `pazarlama:soguk-eposta`* | Sinyal tarama döngüsü (signal-sweep loop) |
| Dönüştüren bir ilk kullanım e-posta dizisi (3. aşama) | `pazarlama:eposta-akislari` | Yaşam döngüsü e-postası yenileme döngüsü (lifecycle-email-refresh loop) |
| WhatsApp veya SMS ile takip ve kampanya iletileri (3. aşama) | `pazarlama:sms-ve-whatsapp` | Yaşam döngüsü e-postası yenileme döngüsü (lifecycle-email-refresh loop) |
| İptal akışındaki elde tutma teklifleri (3. aşama) | `pazarlama:abone-kaybi` | Kayıp sinyali döngüsü (churn-signal loop) |
| Kullanıcının çözdüğü bir yorum şikâyeti teması | `pazarlama:karsilastirma-sayfalari` (alternatif sayfası), `pazarlama:urun-pazarlama` (konumlandırma) | Anahtar kelime açığı döngüsü (keyword-gap loop) |
| Zamlarından sonra fiyat acısı | `pazarlama:teklif-tasarimi` (geçiş teklifi), `pazarlama:fiyatlandirma` | (yok; tek seferlik teklif) |
| Müşterilerinin yorumlarda ve geçiş gönderilerinde dile getirdiği itirazlar | `pazarlama:satis-destegi`* (rakip kartı), `pazarlama:musteri-arastirmasi` | (yok; İzleme moduyla yenile) |
| Hızlı, iyi işleyen bir satış süreci (3. aşama) | `pazarlama:satis-destegi`*, `pazarlama:gelir-operasyonlari`* | (yok; tek seferlik yapım) |
| Büyümeden önce gelen bir konumlandırma kayması (5. aşama) | Konumlandırma için `pazarlama:urun-pazarlama`, ana sayfa için `pazarlama:metin-yazarligi` | İddia kayması döngüsü (claim-drift loop) |
| Bülten, podcast veya YouTube sponsorlukları (5. aşama) | `pazarlama:etkileyici-pazarlama` | Üretici keşif döngüsü (creator-scouting loop) |
| Kupon veya ömür boyu anlaşma dağıtımı (5. aşama) | `pazarlama:teklif-tasarimi` | (yok; tek seferlik test) |
| Etkinlikler, çevrim içi etkinlikler veya konferans sponsorlukları (5. aşama) | `pazarlama:etkinlikler`* | (yok; etkinlik başına) |
| Bir yorum kampanyası (5. aşamadaki yorum sıçraması) | `pazarlama:tavsiye-programi` (yorum programları) | Yorum sitesi yönetimi döngüsü (review-site-management loop) |
| Bir pazaryeri veya entegrasyon listesi (5. aşama) | `pazarlama:ortak-pazarlama`*, `pazarlama:dizin-kayitlari`* | İş ortağı hattı döngüsü (partner-pipeline loop) |
| Sepet ekleme, üst satış veya alt satış dizisi (Huni çözümleme) | `pazarlama:teklif-tasarimi`, `pazarlama:donusum-optimizasyonu` | Fiyat sayfası deney döngüsü (pricing-page-experiment loop) |
| Terk edilen sepet veya terk edilen kayıt akışı (Huni çözümleme) | `pazarlama:eposta-akislari`, `pazarlama:sms-ve-whatsapp` | Yaşam döngüsü e-postası yenileme döngüsü (lifecycle-email-refresh loop) |
| Test (quiz) veya webinar hunisi (Huni çözümleme) | `pazarlama:lead-miknatisi`, `pazarlama:etkinlikler`* | Lead toplama varlığı döngüsü (lead-capture-asset loop) |
| Rakip adlarına verilen reklamlar (Huni çözümleme) | `pazarlama:reklam-yonetimi`, `pazarlama:karsilastirma-sayfalari` | Ücretli arama sorgusu kazıma döngüsü (paid-search query-mining loop) |
| Bir sektör rehberinden ([sektorler/](sektorler/), eşleme tablosu SKILL.md 1. aşamada) gelen sektöre özgü taktik | Rehberin adını verdiği skill; düzenlenmiş sektörlerde önce rehberin başındaki uyarı | Rehberin taktiğinin gerektirdiği döngü, varsa |

Her taktiğin ölçütü de izlenmelidir. Kullanıcı bugün ölçemiyorsa isteme bir `pazarlama:analitik` adımı ekle.

Bazı taktikler aktarılamaz. Hedefin yatırımına, kitlesine veya kurucusunun ününe dayanan bir taktik, nedeniyle birlikte atlanacak taktiklere gider.

Taktik bir kampanya, çekiliş, indirim, karşılaştırmalı iddia veya ticari ileti içeriyorsa istemde `pazarlama:pazarlama-mevzuati` kontrolünü de iste (hukuki tavsiye değildir). Düzenlenmiş sektörlerde (şans oyunları ve bahis, kripto, sağlık, alkol ve tütün gibi düzenlenmiş ürünler, finans, sigorta) bu kontrol taktiğin ilk adımıdır.

## İstemi yazmak

İyi bir istem, skill'e aksi hâlde soracağı her şeyi verir:

1. **Skill:** "`pazarlama:programatik-seo` skill'ini kullan."
2. **Kanıt:** hedefin ne yaptığı ve bağlantısı.
3. **Kullanıcının sürümü:** kullanıcının aşamasına göre ölçeklenmiş belirli varlık.
4. İçerik taktiğiyse 6. aşamadaki **formül veya marka üslubu**.
5. **Ölçüt** ve ne zaman kontrol edileceği.

## Örnek

> `pazarlama:programatik-seo` skill'ini kullan. Acme'nin `/sablonlar/*` ailesi (480 sayfa, site haritasında gözlendi, 2026-10-30) marka dışı arama trafiğinin yaklaşık %41'ini taşıyordu ve büyüme kırılmasından dört ay önce vardı. Bizim 12 şablon sayfamız var. Ön muhasebe ürünümüz için bir şablon sayfası ailesi planla: müşterilerimizin aradığı şablon türleri (fatura, teklif, cari hesap ekstresi gibi), sayfa yapısı, her sayfanın ihtiyaç duyduğu veri ve fiyat ve özellik sayfalarımızdan iç bağlantılar. En çok aranan 20 şablon anahtar kelimesiyle başla; karaktersiz yazımları ayrı kontrol et. Search Console'da `/sablonlar/` gösterimlerini haftalık izle, 60. günde kontrol et.

(Acme, örnekler için kullanılan hayalî bir şirkettir.)
