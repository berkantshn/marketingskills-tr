# PROGRESS

### [2026-12-05 - DESKTOP-RONHK6V]
- **Yapılanlar & Kararlar:**
  - Repo kullanıcı talimatıyla **public** açıldı (public öncesi denetim: git geçmişi secret taraması temiz; ana dal koruması ve Dependabot uyarıları etkin; paket girişsiz erişilebilir).
  - `v1.1.0` sürümü: CHANGELOG [Unreleased] → [1.1.0] - 2026-12-05, `marketplace.json` metadata.version 1.1.0 (PR #21); etiket ve GitHub Release yayımlandı.
  - Orijinal repoya, kullanıcı onayıyla, "Show and tell" paylaşımı yapıldı (coreyhaines31/marketingskills Discussion #1115): Türkçe uyarlama ve skill listesi bütçesi bulgusu. Orijinal README'ye link PR'ı önerilmedi (uyarlama listesi bölümü yok).
- **Son Commit:** 413c210 Merge pull request #21 from berkantshn/chore/release-v1.1.0
- **Aktif Branch:** main
- **Sıradaki İlk İş (Next Action):** `CLAUDE_CODE_OAUTH_TOKEN` secret'ını kurmak (`claude setup-token` + `gh secret set`; üyelik limitlerinden düşer, ek ücret yok) ve yıllık tutar iş akışını `deneme=true, bugun=2027-01-15` ile denemek — Ocak 2027'den önce.
- **Bilinen Sorunlar / Dikkat Edilmesi Gerekenler:**
  - Orijinal repodaki Discussion #1115 ve güvenlik bildirimi issue #1094'e gelen cevapları takip et.
  - GitHub secret scanning (public repoda ücretsiz) kapalı; açılması önerildi, karar kullanıcıda.
  - Global Python'daki PyYAML'ın kaldırılması kullanıcı kararında.
  - Önceki bölümdeki bilinen sorunlar geçerli (ertelenen küçük bulgular, 8 açık teyit maddesi, 2026 yıllık tutarları).

### [2026-12-05 - DESKTOP-RONHK6V]
- **Yapılanlar & Kararlar:**
  - Skill'li/skill'siz kör karşılaştırma (25 soru): skill'li 21 kazandı; kaybedilen 4 (çerez bandı, ASO, küçük işletme planı, reklamda müzik) düzeltildi ve yeniden ölçülüp kazanıldı. 10 çelişkili hukuki iddia resmî kaynakla doğrulandı (rakip adı kuralı için 28.12.2018 değişikliği esas).
  - PR #14-#17: yıllık tutar işareti ve doğrulayıcı uyarıları; aylık otomatik yıllık tutar güncellemesi (GitHub Actions + Claude, iki ayrı job, PR otomatik merge edilmez); tetiklenme testi; mali müşavir soruları.
  - PR #18: ortak "Cevap biçimi" bloğu (55 skill); kök neden bulundu: Claude Code skill listesi bütçesi yüzünden 33/55 açıklama görünmüyordu → açıklamalar ≤250 karakter, install.py `skillListingBudgetFraction: 0.03`; tetiklenme 75/80 → 79-80/80.
  - PR #19: README public'e hazırlandı (karşılaştırma üstte, 12 kategori, bakım `docs/BAKIM.md`). Public öncesi denetim: git geçmişi secret taraması temiz; yalnız eski bir PROGRESS notunda kullanıcının adını içeren yerel klasör yolu var, kabul edildi.
  - Kullanıcı kararları: hukukçu/mali müşavir incelemesi yok; repo public açılacak.
- **Son Commit:** 5846bc8 Merge pull request #19 from berkantshn/docs/public-hazirlik
- **Aktif Branch:** main
- **Sıradaki İlk İş (Next Action):** `CLAUDE_CODE_OAUTH_TOKEN` secret'ını kurmak (`claude setup-token` + `gh secret set`), ardından yıllık tutar iş akışını `deneme=true, bugun=2027-01-15` ile Claude'lu denemek. Ocak 2027'den önce yapılmalı.
- **Bilinen Sorunlar / Dikkat Edilmesi Gerekenler:**
  - Global Python'a onaysız kurulan PyYAML'ın kaldırılıp kaldırılmayacağı kullanıcıda.
  - Ertelenen küçük bulgular: ekleme betiğinde kod bloğu ve boş dosya kenar durumları, doğrulayıcının bloğun tekliğini denetlememesi, install.py'de bool bütçe değeri, `--kaldir`'ın bütçe ayarını bırakması, abone-kaybi (497) ve eposta-akislari (496) satır sınırına yakın.
  - Karşılaştırma sonuçları her soru tek çalıştırma ve yapay zekâ değerlendiriciyle; eğilim, kesin sonuç değil.
  - Tetiklenmede tek kaçak: Claude `pazarlama-donguleri` adını yanlış yazabiliyor.
  - Yargıtay içtihadı taranmadı; 8 teyit maddesi açık; yıllık tutarlar 2026 için.

### [2026-12-04 - DESKTOP-RONHK6V]
- **Yapılanlar & Kararlar:**
  - PR #9 (80 maddelik mevzuat araştırması) kullanıcı onayıyla merge edildi. Kullanıcı kararı: repo **private** kalır; ad ve bilgisayar adının görünmesi sorun değil.
  - PR #10: README "Mevzuat uyarısı"na açık kalan hukuki sorular eklendi; PROGRESS.md'deki yerel klasör yolu (dogrula.py kişisel desen uyarısı) kaldırıldı.
  - PR #11: diğer 54 skill'deki mevzuat notları araştırmayla eşitlendi (203 dosya); çözülen konulardaki "doğrulanmadı" cümleleri sayısız özet + referans bölümüne yönlendirmeyle değişti, çelişen öneriler düzeltildi (önceden seçili plan, kartlı denemeye "ücretsiz deneme", "en çok davet eden kazanır", sağlık hizmeti reklam metni, ödeme sayfasında kanal başına onay kutusu).
  - PR #12: `yapay-zeka-seo` 1.1.0 — kullanıcı kararıyla karşılaştırma stratejisi Türkiye'ye göre yeniden yazıldı (rakip adı/logosu olmadan anonim karşılaştırma, kategori rehberleri, kazanılmış üçüncü taraf varlığı; iç izlemede rakip adı serbest); yeni `references/turkiye-karsilastirma-stratejisi.md`.
- **Son Commit:** 7334bcc Merge pull request #12 from berkantshn/docs/yapay-zeka-seo-turkey-strategy
- **Aktif Branch:** main
- **Sıradaki İlk İş (Next Action):** Yılbaşında 2027 tutarlarını güncelle (KVKK, Reklam Kurulu ve 6563 cezaları, çekiliş başvuru bedeli, küçük ödül sınırı, TCMB temerrüt faizi; yeniden değerleme oranı %27,83). Aylık güncellik kontrolünün 1 Ocak issue'sunu takip et.
- **Bilinen Sorunlar / Dikkat Edilmesi Gerekenler:**
  - `yapay-zeka-seo`'da hukukçuya bırakılan iki nokta: geçiş rehberinde rakip ürünün adını anmak (dürüst kullanım mı, karşılaştırma mı) ve az oyunculu pazarda fiyatın rakibi tanıtması.
  - Yargıtay içtihadı hâlâ taranmadı; 8 teyit maddesi açık (10, 13, 27, 39, 55, 68, 71, 75).
  - Repo public yapılmadan önce hukukçu ve mali müşavir incelemesi önerisi geçerli.

### [2026-12-03 - DESKTOP-RONHK6V]
- **Yapılanlar & Kararlar:**
  - Kullanıcı isteğiyle `pazarlama-mevzuati/references/teyit-gerekenler.md`'deki 80 maddenin tamamı resmî kaynaklardan araştırıldı (8 araştırma grubu, her referans dosyası tek sahipli işlendi). Sonuç: 17 çözüldü, 55 kısmen çözüldü, 8 açık (10, 13, 27, 39, 55, 68, 71, 75).
  - Üç bağımsız doğrulama: 142 iddiadan 125 doğru, 16 kısmen, 1 yanlış; düzeltilmesi gerekenlerin hepsi düzeltildi.
  - Bulunan eski hatalar düzeltildi: 6502 md. 48/5 iptal edilmedi (AYM K.2026/35 md. 47/A, K.2026/42 md. 48/6-d ve 6563 md. 9/1); 3568 md. 45'te mali müşavir reklam yasağı sürüyor; İYS onay kuralı "temin" ifadesiyle; ticari ileti kaydı saklama süresi (Yönetmelik 3 yıl / Kanun 10 yıl); alkol-tütün reklam gideri %50 kısıtı 1991'den beri sıfır.
  - `pazarlama-mevzuati` sürümü 1.4.0. `.playwright-mcp/` .gitignore'a eklendi.
  - Araştırma ham bulguları ve doğrulama raporları repo dışında, proje klasörünün yanındaki `_arastirma-yedek/marketingskills-tr-2026-12-03/` klasöründe.
- **Son Commit:** 1114f47 Merge pull request #8 from berkantshn/docs/cold-email-risky-tactics-note
- **Aktif Branch:** docs/mevzuat-teyit-arastirmasi
- **Sıradaki İlk İş (Next Action):** PR'ı kullanıcıya göster, onayıyla merge et. Ardından diğer skill'lerde artık çözülmüş konular için "doğrulanmadı" diyen cümleleri tarama (ör. ücretsiz deneme, sosyal medya çekilişi, influencer etiketi) — ayrı bir iş.
- **Bilinen Sorunlar / Dikkat Edilmesi Gerekenler:**
  - Yargıtay içtihadı taranamadı (karar arama sistemine otomatik sorgu izinle engellendi); telif ve haksız rekabet sorularının bir kısmı bu yüzden açık.
  - Yıllık tutarlar (KVKK, Reklam Kurulu, 6563 cezaları, çekiliş başvuru bedeli, küçük ödül sınırı, e-Fatura eşiği) 2026 içindir; 2027 tebliğleri yılbaşında kontrol edilmeli (yeniden değerleme oranı %27,83).
  - ETBİS cezasında Bakanlık SSS ile Kanun tablosu çelişiyor; dosyada çelişki olarak yazılı.
  - Public öncesi hukukçu ve mali müşavir incelemesi önerisi geçerliliğini koruyor.

### [2026-12-01 - DESKTOP-RONHK6V]
- **Yapılanlar & Kararlar:**
  - `v1.0.0` private olarak yayınlandı: 55 skill'in tamamı hazır (53 orijinal + 2 Türkiye'ye özel).
  - Orijinal pakete `teardown.mjs` güvenlik bildirimi açıldı: [coreyhaines31/marketingskills#1094](https://github.com/coreyhaines31/marketingskills/issues/1094) (kullanıcı onayıyla).
  - Aylık güncellik kontrolü GitHub Actions'a bağlandı (PR #6): her ayın 1'i 09:00 TR; orijinalde değişiklik varsa issue açar. Elle bir kez çalıştırıldı, başarılı.
  - Repoya konu etiketleri (topics) eklendi.
  - Kullanıcı kararı: repo şimdilik **private** kalır.
- **Son Commit:** 1f0ba35 Merge pull request #6 from berkantshn/chore/monthly-freshness-check
- **Aktif Branch:** main
- **Sıradaki İlk İş (Next Action):** Bekleyen üç karar uygulandı (2026-12-01): (1) genel ayardaki `additionalDirectories` site projesi satırı kaldırıldı; (2) `.superpowers/` klasörü silindi; (3) `soguk-eposta`'ya "ABD'de yaygın, Türkiye'de riskli taktikler" bilgi notu eklendi (`references/abd-taktikleri-turkiye-riskleri.md`). Sıradaki iş: aylık güncellik issue'larını takip etmek; public kararı kullanıcıda.
- **Bilinen Sorunlar / Dikkat Edilmesi Gerekenler:**
  - Public yapmadan önce `skills/pazarlama-mevzuati` (özellikle 80 maddelik `teyit-gerekenler.md`, stopaj, ticari ileti istisnaları, sektörel kısıtlar) bir hukukçu ve mali müşavire okutulmalı.
  - Aylık kontrol issue açarsa: README "Bakım" bölümündeki yeniden uyarlama adımları uygulanır.
  - `teardown.mjs` orijinal düzeltilene kadar birebir kopya kalır; orijinal düzeltirse aylık kontrol yakalar, script güncellenir.

### [2026-12-01 - DESKTOP-RONHK6V]
- **Yapılanlar & Kararlar:** Faz 4 (14 skill: pazarlama-plani, pazarlama-fikirleri, pazarlama-donguleri, pazarlama-kurulu, lansman, dizin-kayitlari, halkla-iliskiler, etkinlikler, topluluk-pazarlama, ortak-pazarlama, soguk-eposta, musteri-adayi-bulma, satis-destegi, gelir-operasyonlari) ile `pazarlama-mevzuati` için telif-ve-marka ve sektorel-kisitlar dosyaları tamamlandı; 55 skill'in tamamı hazır. README durum tablosu (55 hazır), Deneme cümleleri ve CHANGELOG `[1.0.0] - 2026-12-01` hazırlandı; `plugin.json`'a sürüm eklenmedi, `marketplace.json` `metadata.version` 1.0.0. Gerçek oturum denemesi sonuçları `.superpowers/sdd/2026-12-01-marketingskills-tr-faz4/task-20-report.md` içinde.
- **Son Commit:** e4f4e7e chore: address minor phase 4 review findings
- **Aktif Branch:** feature/faz-4
- **Sıradaki İlk İş (Next Action):** `v1.0.0` (private) yayınlandıktan sonra kullanıcı kararları: repoyu public yapma, orijinal pakete `teardown.mjs` güvenlik bildirimi, düzenli (ör. aylık) `scripts/guncellik_kontrol.py` çalıştırma.
- **Bilinen Sorunlar / Dikkat Edilmesi Gerekenler:** Faz 4 incelemesi: 40 bilgiden 38 doğru, 1 yanlış (KVKK veri ihlali bildirimi kesin zorunluluk; düzeltildi, kvkk.md §10), 1 kısmen doğrulanamadı; bulgular düzeltildi ve yeniden incelendi (temiz). Teyit listesi 80 madde (açık maddeler hukukçu/mali müşavir teyidi bekliyor). Tüketici hakem heyeti sınırı yıllık değişir (2026: 186.000 TL, resmî sayfadan doğrulandı). `kayit-akisi/SKILL.md` 473 satır (500 sınırının altında, 450 hedefinin üstünde). Deneme oturumları kullanıcının genel ayarlarındaki ek çalışma klasörü yüzünden başka bir projeyi okuyabiliyor.

### [2026-12-01 - DESKTOP-RONHK6V]
- **Yapılanlar & Kararlar:** Faz 3 (17 skill: musteri-arastirmasi, rakip-profili, karsilastirma-sayfalari, pazarlama-psikolojisi, icerik-stratejisi, programatik-seo, baglanti-kazanma, lead-miknatisi, ucretsiz-araclar, tavsiye-programi, ab-testi, atif-modeli, sosyal-medya, video, gorsel, etkileyici-pazarlama, rakip-buyume-analizi) içerik olarak tamamlandı. README durum tablosu (41 skill hazır) ve Deneme cümleleri, CHANGELOG `[0.3.0] - 2026-12-01` hazırlandı; `plugin.json`'a sürüm eklenmedi, `marketplace.json` `metadata.version` 0.3.0. Gerçek oturum denemesi sonuçları `.superpowers/sdd/2026-11-30-marketingskills-tr-faz3/task-22-report.md` içinde.
- **Son Commit:** 1f156f8 fix: address phase 3 review findings
- **Aktif Branch:** feature/faz-3
- **Sıradaki İlk İş (Next Action):** `v0.3.0` (private; kullanıcı fazlar arasında onay beklenmemesini istedi) ve Faz 4 — ilk iş mevzuat skill'ine `telif-ve-marka.md` (FSEK/SMK) ve `sektorel-kisitlar.md`.
- **Bilinen Sorunlar / Dikkat Edilmesi Gerekenler:** Faz 3 incelemesi: 23 bilgiden 22 doğru, 1 yanlış (kendi sitedeki karşılaştırma sayfası da reklam sayılır; düzeltildi); TDK madde başı "ünvan" (kanun terimi "ticaret unvanı" kalır). Karşılaştırmalı içerikte Türkiye için rakip adı/markası/logosu kullanılmaz. `rakip-buyume-analizi/scripts/teardown.mjs` orijinalden birebir kopya ve üç güvenlik riski taşıyor (SKILL.md'de Güvenlik notu var); orijinal pakete bildirim kullanıcı onayı bekliyor. Teyit listesi 54 maddeye çıktı. Deneme oturumları kullanıcının genel ayarlarındaki ek çalışma klasörü yüzünden başka bir projeyi okuyabiliyor.

### [2026-11-30 - DESKTOP-RONHK6V]
- **Yapılanlar & Kararlar:** Faz 2 (14 skill: donusum-optimizasyonu, metin-yazarligi, metin-duzeltme, teklif-tasarimi, acilir-pencereler, yapisal-veri, seo-denetimi, site-mimarisi, analitik, donusum-takibi, yapay-zeka-seo, reklam-yonetimi, reklam-kreatifi, pazaryeri-listeleme) tamamlandı. README durum tablosu (24 skill hazır) ve Deneme cümleleri, CHANGELOG `[0.2.0] - 2026-11-30` hazırlandı; `plugin.json`'a sürüm eklenmedi, `marketplace.json` `metadata.version` 0.2.0. Gerçek oturum denemesi (4 cümle: dönüşüm, yapısal veri, reklam, pazaryeri): dördünde de doğru `pazarlama:` skill'i tetiklendi, yanıtlar Türkçe ve Türkiye'ye uygun (Trendyol, TL, taksit, KVKK/çerez onayı).
- **Son Commit:** 709aff0 chore: address minor phase 2 review findings
- **Aktif Branch:** feature/faz-2
- **Sıradaki İlk İş (Next Action):** Kullanıcı onayıyla `v0.2.0` sürümü (repo private kalır); ardından Faz 3 planı.
- **Bilinen Sorunlar / Dikkat Edilmesi Gerekenler:** Faz 2 bağımsız incelemesi: 29 bilgiden 24 doğru, 1 yanlış (unvan→ünvan, düzeltildi), 4 doğrulanamadı; önemli bulgular düzeltildi ve yeniden incelendi (temiz). Doğrulayıcıya iki kural eklendi (kırık yerel bağlantı, eskimiş "henüz yayımlanmadı" notu) ve güvenlik eklentisinin bulduğu ağ yolu (UNC) açığı kapatıldı. E-ticaret stopajı %1 ve KDV hariç tutar üzerinden (Resmî Gazete'deki tebliğle doğrulandı); yayından önce bir mali müşavirce okunması iyi olur. Google Alışveriş reklamları 10.08.2020'den beri Türkiye'de Google Arama'da gösterilmiyor. Bekleyen mevzuat teyitleri: ETBİS karekod, taksit sınırları, havale indirimi, sağlık reklamları, müşteri yorumu/fotoğrafında hukuki dayanak (#32).

### [2026-11-30 - DESKTOP-RONHK6V]
- **Yapılanlar & Kararlar:** Faz 1 (8 skill: fiyatlandirma, odeme-duvari, uygulama-magazasi, ilk-kullanim, kayit-akisi, abone-kaybi, eposta-akislari, sms-ve-whatsapp) tamamlandı. README durum tablosu (10 skill hazır), Deneme cümleleri ve CHANGELOG `[0.1.0] - 2026-11-30` hazırlandı; `plugin.json`'a bilerek sürüm eklenmedi, `marketplace.json` `metadata.version` 0.1.0. Gerçek oturum denemesi (3 cümle: abonelik paywall, SMS/WhatsApp, ASO): üçünde de doğru `pazarlama:` skill'i tetiklendi, yanıtlar Türkçe ve Türkiye'ye uygun (önce bağlam soruları soruyor).
- **Son Commit:** fe49979 docs: record phase 1 review fixes and progress
- **Aktif Branch:** feature/faz-1
- **Sıradaki İlk İş (Next Action):** Kullanıcı onayıyla repoyu public yapmak ve `v0.1.0` tag'ini atmak; ardından Faz 2 planı.
- **Bilinen Sorunlar / Dikkat Edilmesi Gerekenler:** Faz 1 bağımsız incelemesi: 20 bilgiden 18 doğru, 1 yanlış (düzeltildi), 1 doğrulanamadı; önemli bulgular düzeltildi ve yeniden incelendi (temiz). Güncellik kontrolü: uyarlanan skill'lerin hepsi orijinalle güncel. `eposta-akislari`, `abone-kaybi`, `kayit-akisi` 500 satır sınırına yakın; sonraki düzenlemede bir bölümü `references/`'a taşı. Public öncesi karar: bilgisayar adı ve commit yazarı adı.

### [2026-11-30 - DESKTOP-RONHK6V]
- **Yapılanlar & Kararlar:** Faz 0 tamamlandı: doğrulama (`scripts/dogrula.py`), güncellik kontrolü (`scripts/guncellik_kontrol.py`), proje bazında yükleyici (`install.py`; yol zorunlu, tekrar çalıştırınca günceller), `pazarlama-mevzuati` (resmi kaynaklarla doğrulanmış; doğrulanamayanlar `teyit-gerekenler.md`'de) ve `urun-pazarlama` skill'leri, README. Bağımsız inceleme: mevzuat örneklemi 14 doğru / 0 yanlış; önemli bulgular düzeltildi. Plugin sürümü sabitlenmedi (kurulumlar commit'i izler). İndirimde referans fiyat süresi mallar için 10 gün (eski 30 gün bilgisi düzeltildi).
- **Son Commit:** 5785439 chore: address minor review findings
- **Aktif Branch:** feature/faz-0
- **Sıradaki İlk İş (Next Action):** Kullanıcı Faz 0'ın süre/kullanım ölçümüne bakıp Faz 1'e (abonelik ve mobil, 8 skill) karar verecek.
- **Bilinen Sorunlar / Dikkat Edilmesi Gerekenler:** Proje ve kullanıcı düzeyindeki otomatik güncelleme anahtarlarının işe yaradığı doğrulanamadı (README dürüstçe söylüyor; elle güncelleme yolu çalışıyor). Faz 1 adayları: install.py'de `cwd=proje` sağlamlaştırması, `--kaldir` sonrası katalog kaydı, `install.main` için doğrudan test. Public öncesi karar: PROGRESS.md'deki bilgisayar adı ve commit yazarı adı.

### [2026-11-30 - DESKTOP-RONHK6V]
- **Yapılanlar & Kararlar:** Tasarım belgesi (takipli bire bir uyarlama + proje bazında plugin) ve Faz 0-1 uygulama planı onaylandı. Repo iskeleti oluşturuldu. Kullanıcı kararı: önce Faz 0 yapılıp süre/kota ölçülecek, Faz 1'e sonra karar verilecek.
- **Son Commit:** ilk yükleme, commit yok
- **Aktif Branch:** main
- **Sıradaki İlk İş (Next Action):** Faz 0 (planın Görev 2-7'si): doğrulama ve güncellik script'leri, yükleyici, mevzuat skill'i, urun-pazarlama skill'i, Faz 0 PR'ı.
- **Bilinen Sorunlar / Dikkat Edilmesi Gerekenler:** Repo private; public yapmak ve v0.1.0 tag'i kullanıcı onayı ister. Orijinal paket hızlı değişiyor: her faz başında `scripts/guncellik_kontrol.py` çalıştırılmalı.
