# Ölçüm Çerçevesi: KPI'lar, Kuzey Yıldızları, Değerlendirme Ritmi

Her plan, ekibe planın işe yarayıp yaramadığını nasıl anlayacağını söyleyen bir ölçüm bölümüne ihtiyaç duyar. Bu dosya 13. bölümün ölçüm alt bölümünün kaynağıdır.

**İlgili dosyalar:**
- [buyume-oruntuleri.md](buyume-oruntuleri.md): 3-3-2-2-2 girişim sermayesi büyüme yolu ve şirketin hangi büyüme aşamasında olduğu
- `butce-planlama.md`: CAC hesabı (yalnız reklam değil, harmanlanmış), Türkiye'de nominal ve reel büyüme ayrımı ve tahminlerde gerçeklik payı

## Kuzey yıldızı ilkesi

Kuzey yıldızı, iş modeli tezini en üst düzeyde yakalayan tek bir ölçüttür. Şu özellikleri taşımalı:
- Huniden ve gelir modelinden türetilebilmeli
- Stratejik bir pusula olacak kadar yavaş hareket etmeli (haftalık gürültüyle savrulmamalı)
- Diğer ölçütlerle doğru dengelenmeli; kuzey yıldızını iyileştirmek genellikle işi de iyileştirmeli

Varsayılan olarak yalnız "ARR" veya "MRR" seçme. Bunlar sonuçtur, pusula olmaz. İş modelini yakalayan bir şey seç. TL gelire dayanan bir kuzey yıldızı seçersen enflasyondan arındırılmış halini de izle (bkz. `butce-planlama.md` → "Türkiye'de önce bilinmesi gerekenler").

## İş modeline göre kuzey yıldızı örüntüleri

### B2B SaaS (abonelik)
- **Net gelir elde tutma (NRR):** mevcut müşterileri ve genişlemeyi odakta tutar
- Alternatif: "Müşteri (logo) elde tutma × genişleme ARR'si"
- Neden: ARR tek başına iptali gizler; brüt yeni satış büyümesi ürün uyumu sorunlarını örtebilir

### Tüketiciye abonelikli mobil uygulama
- **Harmanlanmış LTV / harmanlanmış CAC:** ücretli katman büyüdükçe birim ekonomisini dürüst tutar
- Alternatif: "Gruptan 35. günde ödeyen kullanıcı × LTV"
- Neden: aylık abonelik ölçümleri oynaktır; dönem grubu (kohort) × LTV bunu yumuşatır

### Donanım + yazılım karma işletme
- **Donanım ve yazılım genelinde harmanlanmış LTV / harmanlanmış CAC:** "giriş ürünü" tezini yakalar
- Alternatif: "Donanım alıcısından aboneye dönüşüm × harmanlanmış marj"
- Neden: donanım geliri bedava değildir (üretim maliyeti var); donanım edinmeyi finanse ediyorsa abonelik gelirini edinmek pahalı değildir

### Pazaryeri girişimi (iki taraflı)
- **Likidite oranı × komisyon oranı:** iki tarafı ve para kazanmayı birlikte yakalar
- Alternatif: "Aylık işlem yapan kullanıcı × komisyon oranı × tekrar sıklığı"
- Neden: brüt işlem hacmi (GMV) tek başına pazaryerinin alışkanlığa dönüşüp dönüşmediğini göstermez

### Geliştirici aracı / açık kaynak
- **Haftalık aktif geliştirici × ücretliye dönüşüm:** hem benimsemeyi hem para kazanmayı yakalar
- Alternatif: "Haftalık aktif kuruluş × kuruluş başına koltuk × ARPU"

### İçerik / medya işi
- **Günlük aktif okur veya dinleyici × oturum başına reklam geliri:** hem erişimi hem para kazanmayı yakalar
- Alternatif: "Abone sayısı × elde tutma × ARPU"

### E-ticaret satıcısı (aboneliksiz; kendi site ve pazaryeri)
- **Tekrar satın alma oranı × AOV × sıklık:** müşteri kalitesinin üstüne kurulan para kazanmayı yakalar
- Alternatif: "Müşteri LTV / CAC × geri ödeme süresi", LTV'de ciro yerine katkı payı (komisyon, kargo, iade payı ve ödeme komisyonu düşülmüş)
- Neden: pazaryerinde ciro büyürken komisyon ve kampanya katılımı marjı eritebilir

### KOBİ ve yerel hizmet işletmesi
- **Nitelikli talep (arama, WhatsApp mesajı, form, randevu) × kapanış oranı × iş başına katkı payı**
- Alternatif: "Aylık yeni müşteri × tekrar gelme oranı"
- Neden: satış çoğu zaman telefonda, WhatsApp'ta veya yüz yüze kapanır; yalnız site dönüşümü işin gerçeğini göstermez (atıf için `pazarlama:atif-modeli`)

## AARRR aşamasına göre öncü göstergeler

Kuzey yıldızından sonra her planın her AARRR aşaması için öncü göstergelere ihtiyacı var. Bunlar kuzey yıldızından hızlı hareket eder ve incelemeyi tetikler.

### Edinme öncü göstergeleri
- Aylık organik ziyaret, toplam ve sütun başına (SEO sağlığı)
- Uygulama mağazası ziyaretinden yüklemeye oran (ASO sağlığı)
- Pazaryeri ürün kartı görüntülenmesi ve tıklanma (pazaryeri içi arama sağlığı)
- Kurucunun sosyal medya kanalındaki büyümeden e-posta abonesine dönüşüm (LinkedIn, X, Instagram, bülten hunileri)
- Instagram ve reklamlardan gelen WhatsApp konuşması sayısı
- Etkinlikten uygulamaya veya talebe dönüşüm oranı (etkinlik getirisi)
- Elçilere atfedilen ziyaret (tavsiye hunisi)
- Kanala göre ücretli CAC (ücretli kanal çalışıyorsa)

### Aktivasyon öncü göstergeleri
- 1. / 7. / 35. günde ödemeye geçiş oranı
- İlk kullanım oturumunu tamamlama oranı
- İlk temel eylemi tamamlama (kayıt sonrası aktivasyon olayı)
- Uygulama mağazası dönüşüm oranı (yükleme → deneme → ödeme)
- Denemeden ödemeye geçiş oranı
- E-ticarette sepetten siparişe oran ve ödeme adımında kopuş (taksit, kapıda ödeme, kargo ücreti kırılımıyla)

Oran hesaplarken yalnız gözlem penceresi kapanmış dönem gruplarını say: deneme süresi devam eden bir kullanıcı başarısız sayılmaz, beklemede sayılır ve paydaya girmez.

### Elde tutma öncü göstergeleri
- 30. / 60. / 90. gün elde tutma
- Aylık iptal oranı (brüt ve net)
- Yaşam döngüsü akışlarında etkileşim (akış başına açılma, tıklama, abonelikten çıkma; SMS ve WhatsApp'ta ret talepleri)
- Donanımdan uygulamaya aktivasyon oranı (karma işletmelerde)
- Geri kazanma veya yeniden aktivasyon oranı
- İkinci sipariş oranı ve iki sipariş arası süre (e-ticaret)

### Tavsiye öncü göstergeleri
- Elçilere atfedilen yeni abone veya müşteri (tavsiye bağlantısı veya kodu ile)
- Değeri gördükten sonra paylaşma oranı (paylaşan kullanıcıların yüzdesi)
- İki taraflı tavsiyenin tamamlanma oranı
- Rehber veya uygulayıcı programından gelen tavsiyeler (yayındaysa)
- NPS (anket yapılıyorsa)
- Yorum hacmi ve puanı (Google Yorumları, pazaryeri, uygulama mağazası); Şikayetvar'da çözülen şikâyet oranı

### Gelir öncü göstergeleri
- Dönem grubuna göre ARPU
- Yıllık plan benimseme yüzdesi
- Kaynağa göre dönem grubu LTV'si
- Paket dağılımındaki kaymalar
- Donanım ve aksesuar ekleme oranı (karma işletmelerde)
- Genişleme geliri (B2B)
- AOV ve sipariş başına katkı payı (e-ticaret)

## Değerlendirme ritmi

Plan üç ritmi belirtmeli:

### Haftalık (operasyonel görüşme)
- **Kim:** Planı yöneten (dış pazarlama yöneticisi veya pazarlama sorumlusu) ↔ kurucu (çoğu zaman genel müdür)
- **Süre:** 30 dakika
- **Biçim:** AARRR puan tablosu (öncü göstergelerde bu hafta ile geçen hafta) + bu haftanın çıkan işleri + engeller
- **Çıktı:** Yapılacaklar, verilen kararlar

### Aylık (ölçüm değerlendirmesi)
- **Kim:** Planı yöneten + kurucu + geniş ekip (üst düzey yöneticiler, ürün sorumlusu, varsa tasarımcı)
- **Süre:** 60-90 dakika
- **Biçim:** Tam ölçüm değerlendirmesi + çeyreklik KPI hedefleriyle karşılaştırma + nitel öğrenimler + fikir bankasının yeniden önceliklendirilmesi
- **Çıktı:** Olası plan ayarlamaları, işe alım kararları

### Çeyreklik (planı yeniden ayarlama)
- **Kim:** Planı yöneten + kurucular + kilit danışmanlar
- **Süre:** 2-3 saat
- **Biçim:** 90 günlük ve 12 aylık sonuçlara karşı tam plan değerlendirmesi, kanal düzeyinde analiz, finansman aşaması geçiş kontrolü, sonraki 90 günün yeniden ayarlanması; TL tutarların ve CAC'ın güncellenmesi, bir sonraki çeyreğin Türkiye takvimi dönemlerinin gözden geçirilmesi
- **Çıktı:** Güncellenmiş plan (v2 / v3 belge yinelemesi olabilir)

## KPI hedefi belirleme

10. bölümdeki her çeyrek için plan 3-5 somut KPI hedefi içermeli. Bunlar:
- **Belirli:** "elde tutmayı iyileştir" değil, "30. gün elde tutma %22'den %30'a" gibi
- **Ölçülebilir:** bağlı bir veri kaynağından çekilir
- **Zorlayıcı ama makul:** huni durumuna ve geçmiş örüntülere dayanır
- **Karar tetikleyen:** tutmazsa ne anlama geliyor? (stratejiyi ayarla, bir kanalı kapat vb.)

TL cinsinden hedefleri (CAC, AOV, gelir) tarih notuyla yaz ve çeyreklik değerlendirmede enflasyona göre gözden geçir; oran hedefleri (dönüşüm, elde tutma) bu sorundan etkilenmez.

### Çeyreğe göre KPI hedefi örüntüleri

**Ç1 (temel çeyreği):**
- Çoğunlukla *temel onarım* ölçütleri, yani kaçakları kapatmak. "Ödeme adımındaki kopuş geriye dönüyor." "1. günden ödemeye geçiş %25-50 artıyor."
- Biraz da *temel atma* ölçütleri. "4 SEO sütunu kuruldu." "Uygulama mağazası sayfası yeniden yazıldı." "İYS kaydı ve aydınlatma metinleri tamam."
- İddialı büyüme hedeflerinden kaçın; temeller henüz yerinde değil

**Ç2 (doğrulama çeyreği):**
- Çoğunlukla *doğrulama* ölçütleri: kurduğumuz şey çalışıyor mu? "Harmanlanmış ücretli CAC hedef tutarın altında." "Organik trafik ayda 1.500-3.500 ziyaret."
- Biraz da *dönem grubu* ölçütleri: yeni gruplar daha iyi davranıyor mu? "Ç2 grubunun 7. gün elde tutması Ç1'e göre."

**Ç3 (ölçekleme çeyreği):**
- Çoğunlukla *ölçekleme* ölçütleri: ne kadar uzağa gidiyor? "Ücretli bütçe gelirin belirlenen oranına çıkıyor, CAC sabit kalıyor." "İlk B2B başarı hikâyesi yayında."
- Biraz da *yetenek* ölçütleri: hangi yeni şeyler yayında? "İlk rehber programı pilotu başladı."

**Ç4 (katlanma çeyreği):**
- Çoğunlukla *katlanma* ölçütleri: çark dönüyor mu? "Yeni abonelerin %50'den fazlası ücretli olmayan kanallardan." "Yeni abonelerin %15-25'i elçilerden."
- Biraz da *anlatı* ölçütleri: bir sonraki yatırım turunun hikâyesi kendini yazıyor mu? "Harmanlanmış LTV/CAC > 3."

Bu sayılar orijinal paketteki örnek plandan gelir ve Türkiye'ye uyarlanmış kurgusal örnekte ([ornek-plan.md](ornek-plan.md), 10. bölüm) aynı örüntüyle kullanılır; müşterinin kendi verisine göre değiştir.

## Girişim sermayesi büyüme yoluna göre konumlamak

Yaklaşık 1 milyon dolar ARR'yi geçmiş, girişim sermayeli müşterilerde 12 aylık ve çok yıllı hedefleri **3-3-2-2-2 kuralına** göre konumla (1. ve 2. yılda 3 kat, 3. ile 7. yıl arasında 2 kat). Bunu tutturmak nadirdir; çoğu şirket tutturamaz. Kurala göre konumlamak, planı ya ona uymaya ve nasıl uyacağını göstermeye ya da daha yavaş bir yolu açıkça savunmaya zorlar. Tam tablo: `butce-planlama.md`; bağlam: [buyume-oruntuleri.md](buyume-oruntuleri.md).

Girişim sermayesi almamış şirketlerde (kendi kaynağıyla büyüyen, kurucu finansmanlı, kâr odaklı) 3-3-2-2-2 uygulanmaz. Onun yerine doğrusal hedefler ("her ay X TL MRR ekle", tarih notuyla, veya "her ay X yeni müşteri") ya da basamaklı hedefler ("kurumsal paket çıkınca Y gelir sıçraması") kullan.

## Tahminlerde gerçeklik payı

Plan bir bütçe ve bir yıllık hedef türetir. Kuruşuna kadar güvenilir biçimde doğru, ay ay 12 aylık bir tahmin üretmez.

**Halka açık şirketler dışında bütün tahminler bilgiye dayalı tahminlerdir.** Orijinal pakete göre çok büyük ölçeğe ulaşmamış girişimler aylık tahminleri tutarlı biçimde tutturamaz. Plan sapmayı başarısızlık saymaz, çeyreklik değerlendirmede ayarlanır.

Planın dürüstçe taahhüt ettiği:
- Yıllık hedef savunulabilir bir gidiş yönüdür
- Bütçe, hedefi makul kılan kaynak taahhüdüdür
- 90 günlük yol haritası (9. bölüm) şimdi uygulanabilecek olandır
- Aydan aya projeksiyon örnek niteliğindedir, söz verilmez

Tahmini aşırı mühendisleştiren kurucular uygulamak yerine her ay sapma açıklar. Plan buna direnmeli: yıllık hedefi, çeyreklik KPI'ları ve kapatma ölçütlerini adlandır, ay için söz verme.

Tam bağlam: `butce-planlama.md`.

## Kapatma ölçütleri

Plan her kanal veya girişim için ne zaman durulacağını belirtmeli. Planlarda çoğu zaman eksiktir; disiplini zorlar.

Örnekler:
- "Bir ücretli kanalda anlamlı harcamayla 30 gün sonra CAC hedefin 2 katının üstündeyse durdur."
- "İlk kullanım 3. varyantı 4 hafta sonra istatistiksel olarak anlamlı bir artış (veya yönsel artış + onu destekleyen nitel sinyal) göstermezse 1. varyanta geç." (Örneklem ve anlamlılık için `pazarlama:ab-testi`.)
- "4. yaşam döngüsü akışının açılma oranı 6 hafta sonra %12'nin altındaysa konu satırlarını ve kitle bölümlemesini yeniden yap."
- "Bir pazaryerinde kampanya katılımından sonra sipariş başına katkı payı iki kampanya üst üste negatifse o kampanya türüne katılmayı bırak."

## Koruma ölçütleri

Bazı ölçütlere kesin bir alt sınır konur (eşiğin altına inemez). Hızlı büyüme sırasında markayı veya birim ekonomisini korumak için işe yarar.

Örnekler:
- "Marka sesiyle ilgili şikâyetler müşteri geri bildiriminin %1'ini aşarsa içerik gözden geçirmesi başlar."
- "Ücretli CAC iki ay üst üste hedef tutarı aşarsa denetim tamamlanana kadar ücretli ölçekleme durur."
- "Uygulama mağazası puanı 4,5'in altına düşerse ürün değerlendirmesi başlar."
- "Pazaryeri mağaza puanı veya iade oranı satıcı panelindeki uyarı eşiğine yaklaşırsa kampanya hacmi artırılmaz."
- "SMS ve e-posta ret talepleri belirgin biçimde artarsa gönderim sıklığı ve kitle bölümlemesi gözden geçirilir."

## Veri kaynakları eşlemesi

Plan her ölçütün nereden geldiğini adlandırmalı. Bu, planı denetlenebilir yapar.

| Ölçüt | Kaynak |
|---|---|
| Organik trafik, Türkçe sorgular | GA4, Search Console, Ahrefs veya benzeri SEO aracı |
| Uygulama mağazası dönüşümü | App Store Connect, Google Play Console |
| Huni dönüşümü (N. günden ödemeye) | Ürün analitiği (Mixpanel, Amplitude vb.) veya mağaza panelinden dönem grubu dışa aktarımı |
| Elde tutma | E-posta ve otomasyon aracındaki bölümler + ürün analitiği |
| MRR / ARR, paket dağılımı | Ödeme altyapısı (iyzico, PayTR, Param vb.; yurt dışı satışta Stripe veya Paddle) veya abonelik yönetim aracı; uygulama içi satın almada App Store Connect ve Google Play Console |
| Sipariş, AOV, tekrar satın alma | E-ticaret altyapısı paneli (ikas, Ticimax, IdeaSoft, T-Soft, Shopify vb.) ve pazaryeri satıcı paneli |
| Pazaryeri iade oranı, mağaza puanı, kampanya sonuçları | Pazaryeri satıcı paneli |
| Yaşam döngüsü ileti ölçümleri | E-posta ve otomasyon aracı, SMS sağlayıcısı paneli, WhatsApp Business istatistikleri |
| Ticari ileti onayları ve retler | İYS kayıtları ve gönderim aracı |
| Elçi ve tavsiye atfı | Tavsiye veya satış ortaklığı aracı, tavsiye kodları |
| WhatsApp, telefon ve mağaza içi satışın kaynağı | CRM veya basit bir satış kaydı (`pazarlama:atif-modeli`) |
| Donanımdan uygulamaya aktivasyon | E-ticaret altyapısı + mağaza paneli + iç veri birleştirme |
| NPS | Anket aracı (otomasyon aracının anketi, Google Forms, Typeform vb.) |

Çerez onayı vermeyen ziyaretçiler analitikte görünmez; bu, özellikle edinme göstergelerinde veri kaybı demektir. Ölçüm kurulumu için `pazarlama:analitik` ve `pazarlama:donusum-takibi`; çerez onayı kuralı için `pazarlama:pazarlama-mevzuati` (bkz. `references/kvkk.md`). Hukuki tavsiye değildir.

## Veri bağlı değilse

Bir ölçüt şu anda ölçülemiyorsa 13. bölümün açık kararlarında işaretle. Örnek:

> "Donanımdan uygulamaya aktivasyon oranı şu anda mağaza panelinde görünmüyor. E-ticaret altyapısı ile App Store Connect verisinin birleştirilmesi gerekiyor. Ç1 işi."

> "WhatsApp'tan gelen siparişlerin kaynağı kayıt altına alınmıyor. Sipariş kaydına 'nereden duydunuz' alanı eklenmeli. Ç1 işi."

Ölçülemeyen hedefleri olan bir plan doğrulanamaz. Ölçüm altyapısı işini açıkça öne çıkar.

## Raporlama ritmi ve otomasyon

Mümkün olduğunda ölçüm değerlendirmesini her seferinde elle kurmak yerine otomatik üret. Ödeme altyapısı, GA4 ve e-posta aracı bağlıysa (MCP veya API) gerekenlerin çoğu çekilebilir; bağlı değilse panellerin dışa aktarım dosyaları kullanılır.

Küçük bütçeli müşterilerde ekibe giden basit bir haftalık ölçüm e-postası (Markdown tablo, skill'ler ve bağlı araçlarla üretilmiş) neredeyse hiç maliyet getirmez ve disiplin yaratır.

Daha büyük bütçeli müşterilerde gerçek bir gösterge paneli düşün (Looker Studio, Metabase, Hex veya iç araç). Panele kişisel veri çekiliyorsa erişim yetkilerini sınırla.
