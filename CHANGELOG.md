# Changelog

Bu proje [Keep a Changelog](https://keepachangelog.com/tr/1.1.0/) formatını takip eder.

## [Unreleased]

### Eklenenler
- README'nin başına tanıtım görseli (`docs/gorseller/sosyal-onizleme.png`, GitHub sosyal önizlemesi olarak da kullanılır) ve İngilizce özete giden bağlantı eklendi.

## [1.1.0] - 2026-12-05

### Eklenenler
- Kurulum, hedef projeye `skillListingBudgetFraction: 0.03` yazar; 55 skill'in açıklamaları Claude'a görünür kalır.
- `pazarlama-mevzuati`: reklam videosunda müzik için doğrulanmış yasal yollar (meslek birlikleri, TikTok ve Meta ticari müzik kütüphaneleri, abonelik lisansları).
- Bütün skill'lere ortak "Cevap biçimi" kuralı: önce istenen çıktı (metin, kod, plan), uzunluk işe göre, mevzuat notu kısa ve kaynaklar sonda, iç dosya ve skill adları kullanıcıya gösterilmez; doğrulayıcı denetler.
- Mali müşavire götürülecek 8 soruluk liste (`docs/mali-musavir-sorulari.md`): pazaryeri kesintisi, e-Fatura eşikleri, yurt dışı reklam faturaları, influencer ve tavsiye ödülü ödemeleri, çekiliş ikramiyesi, reklam giderleri.
- Tetiklenme testi: 80 cümlede Claude'un doğru skill'i açıp açmadığını ölçen betik ve cümle listesi; ilk sonuç 80'de 75.
- Yıllık tutarların otomatik güncellenmesi: her ayın 1'inde eskiyen tutar varsa GitHub Actions'ta Claude resmî kaynaklardan yeni tutarları araştırır, ikinci bir Claude çağrısı doğrular ve onayınız için bir PR açılır (kendiliğinden merge edilmez).
- Yıllık tutar işareti: her yıl yeniden belirlenen 31 tutar satırı `<!-- yillik: 2026 -->` ile işaretlendi; yıl değişince doğrulayıcı bunları ve bir yıldan eski doğrulama tarihlerini uyarı olarak listeler.
- Aylık güncellik kontrolü: her ayın 1'inde GitHub Actions orijinal paketi kontrol eder, değişen skill varsa issue açar.
- `rakip-buyume-analizi`'ndeki `teardown.mjs` güvenlik riskleri orijinal pakete bildirildi.
- `soguk-eposta`'ya bilgi notu: orijinal pakette önerilen ama bu uyarlamada önerilmeyen üç taktiğin ne olduğu ve Türkiye'de neden riskli olduğu.
- `pazarlama-mevzuati`: teyit listesindeki 80 madde resmî kaynaklardan araştırıldı; 17'si çözüldü, 55'i kısmen çözüldü, 8'i açık kaldı. Bulgular (2026 ceza tutarları, Kurul ve Reklam Kurulu kararları, çekiliş bedelleri, e-Fatura eşikleri, kenevir ve elektronik sigara kuralları vb.) referans dosyalarına kaynak ve tarihiyle eklendi.

### Değiştirilenler
- README herkese açık yayına hazırlandı: skill'li/skill'siz karşılaştırma sonuçları üstte, skill listesi 12 kategoride, deneme cümleleri açılır bölümde; bakım ayrıntıları `docs/BAKIM.md`'ye taşındı; `pazarlama-donguleri` açıklaması düzeltildi.
- `pazarlama-mevzuati` kaynakları cevabın sonunda tek listede verir; uygulama da isteyen sorularda ilgili skill'i açar; "kullanabilir miyim" sorularında somut yasal alternatifler sunar. `uygulama-magazasi` alan doldurma isteğinde tam, yapıştırılabilir metin verir.
- `pazarlama-plani`: küçük işletmede varsayılan, kısa uygulama planı (bütçe tablosu, haftalık işler); kapsamlı plan istenirse veya yatırım almış şirket için.
- 55 skill açıklaması en çok 250 karaktere indirildi: uzun açıklamalar Claude Code'un skill listesi bütçesini aştığı için 33 skill açıklamasız görünüyordu. Tetiklenme testi 75/80'den 79-80/80'e çıktı.
- Diğer 54 skill'deki mevzuat notları araştırmayla eşitlendi: artık çözülmüş konulardaki "doğrulanmadı" cümleleri kısa özet ve referans bölümüne yönlendirmeyle değiştirildi; yeni bulgularla çelişen öneriler (önceden seçili plan, kartlı denemeye "ücretsiz deneme" demek, "en çok davet eden kazanır" yarışması, sağlık hizmeti reklam metni vb.) düzeltildi.
- `yapay-zeka-seo` (1.1.0): karşılaştırma ve liste stratejisi Türkiye'ye göre yeniden yazıldı; rakip adı ve logosu geçmeyen anonim karşılaştırma, kategori seçim rehberleri ve bağımsız kaynaklarda kazanılmış yer esas alındı (yeni `references/turkiye-karsilastirma-stratejisi.md`).

### Düzeltilenler
- `pazarlama-mevzuati`: 6502 md. 48/5'in iptal edildiği bilgisi yanlıştı (iptal edilen md. 47/A ve 48/6-d); mali müşavirlerde reklam yasağı kalkmamış, md. 45'e taşınmış; İYS onay kuralındaki "satın alma" ifadeleri yönetmelikteki "temin" ifadesine göre düzeltildi; ticari ileti kayıtlarının saklama süresindeki 3 yıl / 10 yıl farkı yazıldı.

## [1.0.0] - 2026-12-01

### Eklenenler
- Faz 4: satış, planlama ve topluluk için 14 skill: `pazarlama-plani`, `pazarlama-fikirleri`, `pazarlama-donguleri`, `pazarlama-kurulu`, `lansman`, `dizin-kayitlari`, `halkla-iliskiler`, `etkinlikler`, `topluluk-pazarlama`, `ortak-pazarlama`, `soguk-eposta`, `musteri-adayi-bulma`, `satis-destegi`, `gelir-operasyonlari`.
- `pazarlama-mevzuati` skill'ine iki yeni başvuru dosyası: `telif-ve-marka.md` (FSEK ve SMK) ve `sektorel-kisitlar.md` (düzenlenmiş sektörlerin reklam kısıtları).
- Orijinal paketin 53 skill'inin tamamı ile 2 Türkiye'ye özel skill hazır: toplam 55 skill.
- `pazarlama-mevzuati` (1.3.0): resmî kaynaklı veri ihlali bildirimi, tüketici hakem heyetleri ve etkinlik biletlerinde cayma istisnası bölümleri; teyit listesine Faz 4 skill'lerinden gelen 18 yeni madde ve 14 genişletme.

### Düzeltmeler
- `halkla-iliskiler` veri ihlali bildirimini kesin yükümlülük olarak anlatıyor; `donusum-optimizasyonu` ve `kayit-akisi` İngilizce rehber yerine Türkçe gelen lead yönlendirme dosyasına bağlanıyor; `musteri-adayi-bulma` araç tablosu kendi uyum dosyasıyla tutarlı hâle getirildi.

## [0.3.0] - 2026-12-01

### Eklenenler
- Faz 3: büyüme, içerik ve araştırma için 17 skill: `musteri-arastirmasi`, `rakip-profili`, `karsilastirma-sayfalari`, `pazarlama-psikolojisi`, `icerik-stratejisi`, `programatik-seo`, `baglanti-kazanma`, `lead-miknatisi`, `ucretsiz-araclar`, `tavsiye-programi`, `ab-testi`, `atif-modeli`, `sosyal-medya`, `video`, `gorsel`, `etkileyici-pazarlama`, `rakip-buyume-analizi`.
- `rakip-buyume-analizi` ve diğer skill'ler Türkiye'ye uyarlandı; 31 sektör rehberi Türkiye pazarına göre yazıldı.
- Düzenlenmiş sektörlerde reklam ve içerik önerileri temkinli tutuldu; ilgili mevzuat için `pazarlama-mevzuati` skill'ine yönlendirilir.

### Düzeltilenler
- Türkiye'deki kitle için rakip adı geçen karşılaştırma sayfaları artık önerilmiyor: kendi sitendeki tanıtım sayfası da ticari reklam sayılıyor ve karşılaştırmalı reklamda rakibin adına, markasına, logosuna, ticaret unvanına ve işletme adına yer verilmiyor (resmî yönetmelik metninden doğrulandı).
- `rakip-buyume-analizi` içindeki betiğin güvenlik riskleri ve güvenli kullanım yolu yazıldı; `pazarlama-mevzuati` teyit listesine 22 yeni açık soru eklendi ve skill'ler bu sorulara bağlandı.
- Doğrulayıcı, birden çok skill'in paylaştığı "henüz yayımlanmadıysa" notunu da yakalıyor; "ünvan" yazımı ve küçük düzeltmeler yapıldı.

## [0.2.0] - 2026-11-30

### Eklenenler
- Faz 2: e-ticaret ve site için 14 skill: `donusum-optimizasyonu`, `metin-yazarligi`, `metin-duzeltme`, `teklif-tasarimi`, `acilir-pencereler`, `yapisal-veri`, `seo-denetimi`, `site-mimarisi`, `analitik`, `donusum-takibi`, `yapay-zeka-seo`, `reklam-yonetimi`, `reklam-kreatifi`, `pazaryeri-listeleme`.
- Türkiye'ye özel `pazaryeri-listeleme`: Trendyol ve Hepsiburada gibi pazaryerlerinde ürün sayfası hazırlama.
- SEO, ölçüm ve reklam skill'leri Türkiye'ye uyarlandı: yerel arama ve ödeme alışkanlıkları, KVKK ve İYS atıfları.
- Doğrulayıcı artık kırık yerel bağlantıları ve yayımlanmış skill'ler için kalmış "henüz yayımlanmadı" notlarını yakalıyor; bağlantı denetimi ağ yollarına (UNC) ve repo dışına erişmiyor.

### Düzeltilenler
- TDK yazımı tüm skill'lerde birleştirildi ("dâhil", "ünvan", "Kaydol"); JSON-LD için `<` kaçış önerisi düzeltildi; pazaryeri stopajı resmî kaynakla doğrulandı.

## [0.1.0] - 2026-11-30

### Eklenenler
- Repo iskeleti: tasarım belgesi, Faz 0-1 uygulama planı, plugin dosyaları ve orijinal paketle 55 kayıtlık eşleme (`esleme.json`).
- Altyapı: depo doğrulayıcısı (`scripts/dogrula.py`), orijinale göre güncellik kontrolü (`scripts/guncellik_kontrol.py`) ve proje bazında kurulum betiği (`install.py`).
- İlk iki skill: `urun-pazarlama` (işletme bilgi dosyası) ve Türkiye'ye özel `pazarlama-mevzuati` (KVKK, İYS, Tüketici Kanunu başvuru skill'i).

- Faz 1: abonelik ve mobil uygulama için 8 skill: `fiyatlandirma`, `odeme-duvari`, `uygulama-magazasi`, `ilk-kullanim`, `kayit-akisi`, `abone-kaybi`, `eposta-akislari`, `sms-ve-whatsapp`.
- Bu skill'ler Türkiye'ye uyarlandı: TL fiyatlandırma, App Store/Google Play, iyzico/PayTR gibi yerel ödeme yolları, İYS ve KVKK atıfları.

### Düzeltmeler
- Kurulum betiği artık boş cevapla şu anki klasöre kurmaz; proje yolu yazılmalı ve indirilen paketin kendi klasörü reddedilir.
- Betiği tekrar çalıştırmak plugin kuruluysa kataloğu yeniler ve plugin'i günceller (önceden hiçbir şey yapmıyordu).
- Plugin sürümü artık commit numarasından türetilir (`plugin.json` içindeki sabit `version` kaldırıldı); böylece içerik düzeltmeleri kullanıcılara ulaşır.
- Faz 1 incelemesi sonrası: Apple'ın otomatik yenilenen abonelik fiyatlarını kur/vergi değişiminde kendiliğinden değiştirmediği düzeltildi; mevzuat atıf kuralı tüm skill'lerde birleştirildi, KVKK'ya ölçülülük ilkesi eklendi, belirsiz mesaj türleri "teyit gerekenler" listesinde toplandı.
