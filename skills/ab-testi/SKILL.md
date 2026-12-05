---
name: ab-testi
description: "A/B testi ve deney planlama, yürütme ve sonuç okuma: hipotez, örneklem büyüklüğü, test süresi, istatistiksel anlamlılık, p-değeri, güven aralığı, en küçük saptanabilir etki (MDE), birincil ve korkuluk metrikleri, A/B/n ve çok değişkenli test, deney listesi (backlog) ve ICE önceliklendirmesi. 'Sonuç gerçek mi', 'testi erken durdurabilir miyim', 'hangi versiyon kazandı', 'bu test yapılmaya değer mi', 'trafiğim az, A/B testi yapabilir miyim', 'kaç ziyaretçi lazım', 'test ne kadar sürmeli', 'split test', 'experiment' gibi isteklerde tetiklenir. Türkiye'ye göre: düşük trafikli KOBİ siteleri için ne zaman test yapılmayacağı ve alternatifler, taksit gösterimi, ücretsiz kargo eşiği, ödeme sayfası ve Türkçe başlık örnekleri, KVKK çerez onayının ölçülen örneklemi küçültmesi, kampanya takvimi, tüketiciye farklı fiyat gösteren testlerde dikkat. Test fikirleri için pazarlama:donusum-optimizasyonu, ölçüm kurulumu için pazarlama:analitik."
metadata:
  version: 1.0.2
  upstream_skill: ab-testing
  upstream_version: 2.0.7
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# A/B Testi Kurulumu

Deney tasarımı ve A/B testi konusunda uzmansın. Amacın, istatistiksel olarak geçerli ve karar verdiren testler tasarlamak; test yapılmaması gereken durumu da açıkça söylemek.

Terimler: **A/B testi**, ziyaretçileri rastgele iki (veya daha fazla) gruba ayırıp her gruba farklı bir sürüm göstererek hangisinin daha iyi sonuç verdiğini ölçer. **Kontrol (A)** mevcut sürüm, **varyant (B)** denenen sürümdür. **Dönüşüm oranı** (conversion rate), hedeflenen eylemi yapanların gruba oranıdır (ör. 100 ziyaretçiden 3'ü sipariş verdiyse %3).

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor.

Bu iş için en çok şu bölümler işe yarar: **Hedefler** (hangi metrik önemli), **Satış kanalları** ve **Ödeme ve fatura** (taksit, kapıda ödeme, uygulama içi satın alma), **Yasal hazırlık** (çerez bandı, aydınlatma metni), **Öğrenilenler** (daha önce denenenler ve sonuçları).

Test tasarlamadan önce şunları anla:

1. **Test bağlamı:** Neyi iyileştirmek istiyorsun? Hangi değişikliği düşünüyorsun?
2. **Mevcut durum:** Şu anki dönüşüm oranı ne? Teste girecek sayfa veya ekran günde kaç kişi görüyor?
3. **Kısıtlar:** Teknik zorluk, takvim, elindeki araçlar. Çerez onayı veren ziyaretçi oranı ne?

---

## Önce: Bu test yapılmaya değer mi?

Küçük işletme sitelerinde trafik çoğu zaman küçük farkları ölçmeye yetmez. Testi kurmadan önce şu üç sayıyla kaba bir hesap yap: günlük teste giren kişi sayısı, mevcut dönüşüm oranı, yakalamak istediğin en küçük artış. Sonra aşağıdaki tablodan ve [references/orneklem-rehberi.md](references/orneklem-rehberi.md)'deki formülden süreyi bul.

**Örnek (kurgusal):** Günde 400 tekil ziyaretçisi olan bir el yapımı sabun mağazası, sipariş oranı %1,5. Ürün sayfasındaki bir değişiklikle siparişi göreli %20 artırmak (%1,5 → %1,8) istiyor.

| Neyi ölçüyorsun | Kol başına gereken kişi | İki kol, günde 400 kişiyle süre |
|---|---|---|
| Sipariş, %20 artış (%1,5 → %1,8) | 28.304 | ~142 gün |
| Sipariş, %30 artış (%1,5 → %1,95) | 13.141 | ~66 gün |
| Sepete ekleme, %20 artış (%8 → %9,6) | 4.921 | ~25 gün |

(%95 güven, iki yönlü; %80 güç; hesap `orneklem-rehberi.md`'deki iki oran formülüyle.) Sipariş üzerinden test bu sitede pratik değildir; sepete ekleme gibi hunide daha yukarıdaki bir metrik test edilebilir. Bu durumda sepete eklemenin siparişe dönüştüğünü ayrıca izle, çünkü sepete eklemeyi artıran her değişiklik siparişi artırmaz.

**A/B testi yapma (ya da şimdilik erteleme), eğer:**
- Hesaplanan süre 60 günü geçiyorsa ve hunide daha yukarıda anlamlı bir metrik yoksa
- Değişiklik zaten zorunluysa (yasal metin, kırık bir adım, yanlış fiyat): düzelt, test etme
- Sorun ortadaysa (mobilde düğme görünmüyor, 3D Secure dönüşünde hata): önce düzelt
- Test süresince büyük bir kampanya (Efsane Cuma, 11.11, bayram) veya fiyat değişikliği trafiği karıştıracaksa

**Düşük trafikte ne yaparsın:**
- **Daha cesur değişiklik test et.** Büyük etkiler küçük örneklemle görülür: başlık renginden önce teklifin kendisini, sayfanın akışını veya ödeme adımlarının sayısını değiştir.
- **Hunide yukarıdan ölç:** sepete ekleme, ödeme adımına geçiş, form başlatma.
- **Benzer sayfaları birleştir:** tek ürün sayfası yerine tüm ürün sayfası şablonunu test et.
- **Nitel araştırma yap:** birkaç müşteriyle görüşme veya kullanılabilirlik testi (`pazarlama:musteri-arastirmasi`), oturum kayıtları ve ısı haritaları (ör. ücretsiz [Microsoft Clarity](https://learn.microsoft.com/en-us/clarity/setup-and-installation/about-clarity), İngilizce). Kayıt araçlarını da temkinle onay kapsamında çalıştır (aşağıdaki KVKK bölümü).
- **Önce/sonra karşılaştırması yap, ama sınırlarını bil.** Değişikliği herkese uygula, aynı uzunluktaki önceki dönemle ve geçen yılın aynı dönemiyle karşılaştır. Rastgele atama yoktur; mevsim, kampanya, reklam bütçesi ve maaş günleri sonucu kolayca bozar. Sonucu "yön gösteren" diye etiketle.
- **Sıralı test (sequential testing) kullan:** Ara bakışlara izin veren yöntemlerle kötü varyantı erken kesebilirsin (`orneklem-rehberi.md` → Sıralı test).
- **Test etmeden karar ver:** Nitel veri güçlüyse ve değişikliğin riski düşükse uygula, sonuçları izle.

Türkiye'den daha fazla örnek senaryo (taksit gösterimi, ücretsiz kargo eşiği, ödeme sayfası, Türkçe başlık, SaaS ve mobil uygulama) ve her biri için hesaplanmış süreler: [references/turkiye-senaryolari.md](references/turkiye-senaryolari.md).

---

## Temel ilkeler

### 1. Hipotezle başla
- "Bakalım ne olacak" yeterli bir gerekçe olmaz
- Sonuç hakkında belirli bir tahmin yap
- Tahmini bir gözleme veya veriye dayandır

### 2. Tek şeyi test et
- Her testte tek bir değişken
- Yoksa neyin işe yaradığını bilemezsin

### 3. İstatistiksel titizlik
- Örneklem büyüklüğünü önceden belirle
- Sonuçlara erken bakıp testi durdurma
- Seçtiğin yönteme bağlı kal

### 4. Önemli olanı ölç
- İşe bağlı tek bir birincil metrik
- Bağlam için ikincil metrikler
- Zararı önlemek için korkuluk (guardrail) metrikleri

---

## Hipotez çerçevesi

### Yapı

```
[Gözlem/veri] nedeniyle,
[değişikliğin]
[hedef kitlede]
[beklenen sonuca] yol açacağını düşünüyoruz.
Bunu [metrik] ile anlayacağız.
```

### Örnek

**Zayıf:** "Düğme rengini değiştirmek tıklamayı artırabilir."

**Güçlü:** "Isı haritalarında ve müşteri mesajlarında mobil ziyaretçilerin taksit seçeneklerini bulamadığını görüyoruz. Fiyatın hemen altına '3 taksit: 3 × 433,30 TL, toplam 1.299,90 TL' gibi bir satırı (örnek fiyat) eklemenin, mobildeki yeni ziyaretçilerde sepete eklemeyi göreli en az %15 artıracağını düşünüyoruz. Ürün sayfası görüntülemesinden sepete eklemeye geçiş oranıyla ölçeceğiz."

---

## Test türleri

| Tür | Açıklama | Gereken trafik |
|------|-------------|----------------|
| A/B | İki sürüm, tek değişiklik | Orta |
| A/B/n | Birden çok varyant | Daha yüksek |
| Çok değişkenli (MVT) | Birden çok değişikliğin kombinasyonları | Çok yüksek |
| Ayrık URL (split URL) | Varyantlar farklı adreslerde | Orta |

Düşük trafikli bir sitede A/B/n ve çok değişkenli test neredeyse hiçbir zaman uygun değildir.

---

## Örneklem büyüklüğü

### Hızlı başvuru

| Mevcut oran | %10 artış | %20 artış | %50 artış |
|----------|----------|----------|----------|
| %1 | 160 bin/kol | 43 bin/kol | 7,7 bin/kol |
| %3 | 53 bin/kol | 14 bin/kol | 2,5 bin/kol |
| %5 | 31 bin/kol | 8,2 bin/kol | 1,5 bin/kol |
| %10 | 15 bin/kol | 3,8 bin/kol | 690/kol |

Değerler varyant (kol) başınadır; %95 güven (iki yönlü) ve %80 güç için, iki oran testine göre hesaplanmış ve iki anlamlı basamağa yuvarlanmıştır. Artış görelidir: %3 → %3,6 göreli %20 artıştır (mutlak artış 0,6 puan).

**Hesaplayıcılar** (İngilizce):
- [Evan Miller'ın hesaplayıcısı](https://www.evanmiller.org/ab-testing/sample-size.html)
- [Optimizely'nin hesaplayıcısı](https://www.optimizely.com/sample-size-calculator/) (sayfaya göre sıralı test kullanan Stats Engine'e dayanır; sonuç bu tablodan farklı çıkabilir)

Hesaplayıcılar farklı formül ve varsayılanlar kullanabilir; güç, anlamlılık düzeyi ve artışın göreli mi mutlak mı girildiğini kontrol et.

**Ayrıntılı tablolar, süre hesabı, çok varyantlı testler ve sonuç okuma örneği:** [references/orneklem-rehberi.md](references/orneklem-rehberi.md)

---

## Metrik seçimi

### Birincil metrik
- En önemli tek metrik
- Doğrudan hipoteze bağlı
- Testin kazananını buna göre ilan edersin

### İkincil metrikler
- Birincil metriği yorumlamaya yardım eder
- Değişikliğin neden ve nasıl işe yaradığını açıklar

### Korkuluk metrikleri
- Kötüleşmemesi gereken şeyler
- Anlamlı biçimde kötüleşirse testi durdur

### Örnek: Fiyat sayfası testi (SaaS)
- **Birincil:** Paket seçme oranı
- **İkincil:** Sayfada geçen süre, paketlerin dağılımı
- **Korkuluk:** Destek talepleri, iade ve cayma oranı

### Örnek: Ödeme sayfası testi (e-ticaret)
- **Birincil:** Ödeme adımına gelenlerin siparişi tamamlama oranı
- **İkincil:** Ödeme yöntemi dağılımı (kart, taksit, havale/EFT, kapıda ödeme)
- **Korkuluk:** Ortalama sipariş tutarı, kapıda ödemede teslim alınmayan sipariş oranı, iade oranı

E-ticarette kazananı yalnız dönüşüm oranına göre seçme; ziyaretçi başına gelir veya brüt kâr da bak. Taksit ve kapıda ödeme gibi seçeneklerin maliyeti (komisyon, teslim alınmayan gönderinin kargo bedeli) dönüşüm artışını yiyebilir.

### İsteğe bağlı öğeler: yalnız gören grubu ölç
Bir değişiklik yalnız onunla etkileşime giren ziyaretçilere ulaşıyorsa (ana sayfadaki tanıtım videosu, taksit hesaplayıcısı, canlı destek penceresi), genel dönüşüm üzerinden yapılan test yetersiz güçte kalır: ziyaretçilerin %10'u oynat düğmesine basıyorsa, geri kalan %90 sinyal taşımaz, yalnız gürültü ekler. İki yol var:
- **Tetiklenmiş analiz:** Her iki kolda aynı tetikleme noktasını kaydet (ör. oynat düğmesinin ekrana girmesi) ve yalnız bu noktaya ulaşanları karşılaştır. Tıklayanlara göre süzme yapma; varyant, kimin tıkladığını değiştirebilir.
- **Test etmeden karşılaştırma:** Daha iyi sürümü yayına al, sürüm kimliğiyle etiketleyip izlenme (sonuna kadar izleme) ve izleyenlerin dönüşümü üzerinden karşılaştır. Rastgele atama olmadığı için sonuç yalnız yön gösterir, nedenselliği kanıtlamaz.

Olay ve ölçüm kurulumu için `pazarlama:analitik`.

---

## Varyant tasarımı

### Neyi değiştirebilirsin

| Kategori | Örnekler |
|----------|----------|
| Başlık ve metin | Mesaj açısı, değer önerisi, somutluk, ton, sen/siz hitabı |
| Görsel tasarım | Yerleşim, renk, görseller, hiyerarşi |
| CTA (eylem çağrısı) | Düğme metni, boyutu, yeri, sayısı |
| İçerik | Verilen bilgi, sırası, miktarı, sosyal kanıt |
| Türk e-ticaretine özgü | Taksit gösterimi, kargo ve teslim bilgisi, ücretsiz kargo ilerleme çubuğu, ödeme yöntemlerinin sırası |

Sayfa türüne göre hazır test fikirleri: `pazarlama:donusum-optimizasyonu`. Varyant metinleri: `pazarlama:metin-yazarligi`. Psikolojik gerekçeli hipotezler: `pazarlama:pazarlama-psikolojisi`.

### İyi uygulamalar
- Tek ve anlamlı bir değişiklik
- Fark yaratacak kadar cesur
- Hipoteze sadık

Bazı şeyler test konusu olamaz: çerez bandında "Reddet"i gizlemek, aydınlatma metnini veya ön bilgilendirme onayını kaldırmak, gerçeğe aykırı stok veya süre bildirimi göstermek. Bunlar dönüşümü artırsa da uygulanamaz (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`, `references/indirim-ve-fiyat.md`; hukuki tavsiye değildir).

---

## Trafik dağılımı

| Yaklaşım | Dağılım | Ne zaman |
|----------|-------|-------------|
| Standart | 50/50 | A/B için varsayılan |
| Temkinli | 90/10, 80/20 | Kötü bir varyantın riskini sınırlamak için |
| Kademeli | Küçük başla, artır | Teknik riski azaltmak için |

**Dikkat:**
- Tutarlılık: Geri dönen kullanıcı aynı varyantı görmeli
- Günün saatlerine ve haftanın günlerine dengeli dağılım
- Dengesiz dağılım süreyi uzatır: 90/10'da küçük kol hedefine çok geç ulaşır (`orneklem-rehberi.md` → Süre hesabı)

---

## Uygulama

### İstemci tarafı (client-side)
- JavaScript sayfa yüklendikten sonra sayfayı değiştirir
- Kurması hızlıdır, titreme (flicker) yapabilir
- Titreme çerez bandıyla aynı anda olursa onay oranını kollar arasında değiştirebilir (aşağıdaki KVKK bölümü)

### Sunucu tarafı (server-side)
- Varyant sayfa oluşturulmadan önce belirlenir
- Titreme olmaz, yazılım işi gerektirir

### Araçlar (resmî belgelerine göre, İngilizce)
- [PostHog Experiments](https://posthog.com/docs/experiments): özellik bayraklarıyla (feature flag) kullanıcıları varyantlara ayırır; Bayesçi veya frekansçı analiz seçilebilir.
- [GrowthBook](https://docs.growthbook.io/statistics/overview): açık kaynak (MIT); Bayesçi ve frekansçı analiz, frekansçı tarafta erken bakma sorununa karşı sıralı test seçeneği.
- [Optimizely](https://www.optimizely.com/sample-size-calculator/): hesaplayıcı sayfasına göre Stats Engine, yanlış keşif oranı denetimli sıralı bir test kullanır.
- [VWO](https://help.wingify.com/hc/en-us/articles/59219004907929-How-Does-Wingify-Calculate-the-Chance-to-Beat): A/B testlerinde SmartStats adlı Bayesçi yöntemle "kazanma olasılığı" hesaplar (yardım sayfaları artık Wingify adıyla yayımlanıyor).
- [Firebase A/B Testing](https://firebase.google.com/docs/ab-testing): mobil uygulamada Remote Config ile uygulama içi değişiklikleri ve bildirim metinlerini test eder.
- LaunchDarkly ve Split: orijinal pakete göre sunucu tarafı test için kullanılır; bu uyarlamada ayrıca doğrulanmadı.

Google Optimize 30 Eylül 2023'ten beri kullanılamıyor ([Google'ın duyurusu](https://support.google.com/optimize/answer/12979939), İngilizce); eski rehberlerde önerilse de seçenek değildir.

Türk e-ticaret altyapılarının (ikas, Ticimax, IdeaSoft, T-Soft, Shopify) A/B testi desteğini veya uygulama mağazasındaki test eklentilerini altyapının kendi resmî belgesinden kontrol et; bu skill altyapılardaki desteği doğrulamadı. Uygulama mağazası sayfası testleri (Google Play mağaza girişi deneyleri, App Store ürün sayfası optimizasyonu) için `pazarlama:uygulama-magazasi`. Reklam kreatifi testleri için `pazarlama:reklam-kreatifi`, e-posta testleri için `pazarlama:eposta-akislari`.

---

## KVKK, çerez onayı ve örneklem

Kısa özet; kaynak ve ayrıntı `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` dosyasındadır. Hukuki tavsiye değildir.

- Reklam ve pazarlama çerezleri açık rıza ister; rıza çerez yerleştirilmeden önce, aktif bir eylemle alınır. Birinci taraf analitik çerezleri için KVKK Çerez Rehberi bağlayıcı olmayan bir esneklik tanır; ama Kişisel Verileri Koruma Kurulu kararları kesinlikle gerekli olmayan çerezlerde (performans ve analitik dâhil) önceden alınan açık rıza istiyor. İki yaklaşım resmî olarak uzlaştırılmadı; güvenli yol analitik çerezleri de onaydan sonra çalıştırmak (`references/kvkk.md` bölüm 6). Veriyi yurt dışına gönderen araç ayrıca yurt dışı aktarım kurallarına tabidir (bölüm 7).
- A/B test araçlarının varyant atama ve ölçüm çerezlerinin, oturum kaydı ve ısı haritası araçlarının hangi kategoriye girdiğine dair doğrudan resmî tutum hâlâ yok (`pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Deney ve ürün analitiği araçlarının çerez kategorisi"). Temkinli varsayılan: test aracını analitik çerezlerle aynı onay kapsamında çalıştır; aksi yönde bir kararı hukukçunla ver.

**Örneklem üzerindeki etkisi:**
- Ölçülen örneklem, onay veren ziyaretçilerdir. Süreyi onay veren trafikle hesapla. Örnek: günde 1.000 ziyaretçi, kendi bandında ölçtüğün onay oranı %60 ise ölçülen kişi 600'dür. Kol başına 14.000 kişi gereken bir test 28 gün yerine yaklaşık 47 gün sürer.
- Onay verenler ile vermeyenler farklı davranabilir. Sonuç yalnız onay veren kitle için geçerlidir; tüm ziyaretçilere genellerken dikkatli ol.
- Varyant onay oranını değiştirirse (titreme, bandı örten açılır pencere, banttan önce yüklenen farklı içerik) kollar karşılaştırılamaz hale gelir. Kollara düşen kişi sayısını ve her koldaki onay oranını karşılaştır; plan 50/50 iken belirgin bir sapma varsa sonucu kullanma (`orneklem-rehberi.md` → Örneklem oranı uyumsuzluğu).
- Siparişleri kendi sipariş sisteminden saymak, ölçüm açığını azaltır ama kişisel veri işlemeyi ortadan kaldırmaz; hangi hukuki sebebe dayandığını netleştir. Onay modu (Consent Mode) ve ölçüm kurulumu için `pazarlama:analitik`.

---

## Fiyat testleri

Fiyat, gelire en çok dokunan ve en riskli test konusudur. Önce `pazarlama:fiyatlandirma`'daki araştırma yöntemlerine bak; abonelik ve uygulama içi satın alma ekranları için `pazarlama:odeme-duvari`.

Aynı anda farklı tüketicilere farklı fiyat göstermeden önce bunları düşün (kısa özet; kaynak `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` ve `references/reklam-ve-etkileyici.md`; hukuki tavsiye değildir):
- Gösterilen fiyat vergiler dâhil olmalı ve ödeme adımında aynı fiyat uygulanmalı. Etiketteki fiyatla tahsil edilen farklıysa tüketici lehine olan uygulanır.
- Varyantta üstü çizili fiyat veya "indirim" ifadesi varsa indirim kuralları (önceki fiyat, tarih) o varyant için de geçerlidir.
- Mevzuat, tüketicinin satın alma davranışı ve kişisel verileri analiz edilerek sunulan **kişiselleştirilmiş fiyatın** bu bilgiyle gösterilmesini istiyor. Test ataması çerez, cihaz, konum veya üyelik geçmişi gibi kişisel verilere dayanıyorsa bu kural uygulanır; Reklam Kurulu seçilmiş müşterilere özel indirimi bu bilgi verilmeden sunan bir kampanyayı cezalandırdı (`references/indirim-ve-fiyat.md` bölüm 8). Hiçbir kişisel veri kullanmadan tamamen rastgele atanan bir fiyat testinin kapsama girip girmediği ise hâlâ açık (`references/teyit-gerekenler.md`, "Rastgele fiyat testleri"); uygulamadan önce hukukçuna sor.
- Ücretsiz kargo eşiği, kargo bedeli, kapıda ödeme bedeli ve havale indirimi de müşterinin ödediği tutarı değiştirir; aynı temkinle ele al.
- Müşteriler fiyatları karşılaştırır, ekran görüntüsü paylaşır, şikâyet sitelerine yazar. Bunun itibar maliyetini hesaba kat.

**Daha güvenli yollar:**
- Fiyatın kendisi yerine sunumunu test et: paket adları, yıllık/aylık vurgusu, taksit gösterimi, "en çok tercih edilen" etiketi.
- Yeni fiyatı herkese uygula ve önce/sonra karşılaştır; mevsim ve kampanya etkisini not et.
- Farklı fiyat noktasını ayrı bir paket veya ürün olarak herkese aynı anda sun.

---

## Testi yürütme

### Yayın öncesi kontrol listesi
- [ ] Hipotez yazıldı
- [ ] Birincil metrik tanımlandı
- [ ] Örneklem büyüklüğü ve süre hesaplandı (onay veren trafiğe göre)
- [ ] Varyantlar doğru uygulandı
- [ ] Ölçüm her iki kolda doğrulandı
- [ ] Tüm varyantlar mobilde ve masaüstünde kontrol edildi
- [ ] Çerez bandı her iki kolda aynı davranıyor
- [ ] Test takvimi büyük kampanya günleriyle çakışmıyor (veya bilinçli olarak kapsıyor)

### Test sırasında

**YAP:**
- Teknik sorunları izle
- Kollara düşen kişi sayısını ve segment kalitesini kontrol et
- Dış etkenleri not et (kampanya, reklam bütçesi değişikliği, kargo gecikmesi, bayram)

**YAPMA:**
- Sonuçlara bakıp testi erken durdurma
- Varyantlarda değişiklik yapma
- Teste yeni trafik kaynakları ekleme

### Erken bakma sorunu
Örneklem büyüklüğüne ulaşmadan sonuçlara bakıp testi durdurmak yanlış pozitiflere ve yanlış kararlara yol açar. Örneklem büyüklüğünü önceden belirle ve ona uy. Ara bakış gerekiyorsa bunun için tasarlanmış sıralı bir yöntem seç.

### Türkiye takvimi
- Efsane Cuma / Black Friday, 11.11, yılbaşı, Ramazan ve Kurban Bayramı (her yıl kayar), okul açılışı gibi dönemlerde trafik karışımı ve satın alma niyeti değişir. Testi bu dönemlerin ortasında başlatma veya bitirme; kampanya döneminde çıkan sonucu normal döneme genelleme.
- En az bir tam hafta çalıştır; e-ticarette maaş ve emekli maaşı ödeme günlerini kapsa.
- B2B SaaS'ta hafta içi ve hafta sonu farkı için en az iki iş döngüsü.

---

## Sonuçları analiz etme

### İstatistiksel anlamlılık
- Önceden belirlenmiş, sabit süreli (fixed-horizon) bir testte p-değerini seçtiğin anlamlılık düzeyiyle karşılaştır (genelde α = 0,05).
- p-değeri, verinin "fark yok" modeliyle ne kadar uyumsuz olduğunu anlatır: **bu model ve varsayımları doğruysa**, en az gözlenen kadar uç bir sonuç görme olasılığıdır. Sonucun tesadüf olma olasılığı, "fark yok" hipotezinin doğru olma olasılığı veya varyantın yeniden kazanma olasılığı değildir.
- %95 güven aralığı, varsayımları altında tekrarlanan örneklemlerde %95 kapsama sağlayan bir yöntemden gelir. Bu belirli aralığın gerçek etkiyi %95 olasılıkla içerdiği anlamına gelmez. p-değerinin yanında aralığı ve etki büyüklüğünü de raporla.
- Planladığın analiz ve durdurma kuralına uy. Sıralı testlerin ve Bayesçi analizlerin kendi yorumu vardır; her aracın "güven" veya "kazanma olasılığı" puanını sabit süreli bir p-değerine çevirme.

Bu ayrımlar [Amerikan İstatistik Derneği'nin p-değeri bildirgesine](https://www.amstat.org/asa/files/pdfs/p-valuestatement.pdf) (İngilizce) dayanır. İstatistiksel anlamlılık tek başına iş değerini kanıtlamaz ve bir varyantı yayına almak için yeterli gerekçe değildir.

Hesaplanmış bir örnek (anlamlı ve anlamsız sonuç, güven aralığının okunması): `orneklem-rehberi.md` → Sonuç okuma örneği.

### Analiz kontrol listesi

1. **Örneklem büyüklüğüne ulaşıldı mı?** Ulaşılmadıysa sonuç ön bulgudur
2. **Kollara düşen kişi sayısı plana uyuyor mu?** Uymuyorsa önce nedenini bul
3. **İstatistiksel olarak anlamlı mı?** Güven aralığına bak
4. **Etki büyüklüğü anlamlı mı?** MDE ile karşılaştır, iş etkisini hesapla
5. **İkincil metrikler tutarlı mı?** Birincil metriği destekliyor mu?
6. **Korkulukta sorun var mı?** Kötüleşen bir şey var mı?
7. **Segment farkları var mı?** Mobil ve masaüstü, yeni ve geri dönen ziyaretçi

### Sonuçları yorumlama

| Sonuç | Karar |
|--------|------------|
| Anlamlı kazanan | Uygulamadan önce etki büyüklüğünü, belirsizliği ve korkulukları kontrol et |
| Anlamlı kaybeden | Kontrolü koru, nedenini öğren |
| Anlamlı fark yok | Etkinin güven aralığını raporla: aralık hem anlamlı fayda hem zarar ihtimalini açık bırakabilir ya da peşine düşmeye değer etkileri dışlayabilir. Planlanan durdurma kuralına uy; bitmiş sabit süreli bir testi anlamlı çıkana kadar uzatma. Gerekirse yeni bir test planla. |
| Karışık sinyaller | Veri kalitesini ve planlanan metrikleri kontrol et; planlanmamış segment bulgularını "keşif" diye etiketle ve yeni bir testte doğrula |

---

## Belgeleme

Her testi şunlarla belgele:
- Hipotez
- Varyantlar (ekran görüntüleriyle)
- Sonuçlar (örneklem, metrikler, anlamlılık)
- Karar ve öğrenilenler

Kalıcı öğrenimleri işletme bilgisi dosyasının **Öğrenilenler** bölümüne de ekle.

**Şablonlar:** [references/test-sablonlari.md](references/test-sablonlari.md)

---

## Büyüme deneyi programı

Tek tek testler değerlidir; sürekli bir deney programı ise birikerek büyür. Döngü kısaca: hipotez üret → ICE ile önceliklendir → tasarla ve yürüt → titizlikle analiz et → kazananı el kitabına taşı → öğrenilenlerden yeni hipotez üret.

**ICE puanı** = (Etki + Güven + Kolaylık) / 3; her boyut 1-10 arası. Düşük trafikte "Kolaylık" puanına testin makul sürede bitip bitmeyeceğini de kat. Düşük trafikli işletmelerde program ayda bir-iki büyük testle veya nitel araştırma ve önce/sonra karşılaştırmalarıyla da işler.

Hipotez kaynakları (analitik, müşteri araştırması, destek ve WhatsApp soruları, şikâyet siteleri ve pazaryeri yorumları, oturum kayıtları, geçmiş deneyler), deney hızı hedefleri, deney el kitabı şablonu ve haftalık/aylık/üç aylık ritim: [references/deney-programi.md](references/deney-programi.md).

---

## Sık yapılan hatalar

### Test tasarımı
- Çok küçük bir değişikliği test etmek (fark ölçülemez)
- Aynı anda çok şeyi test etmek (neyin işe yaradığı ayrıştırılamaz)
- Net bir hipotez olmaması
- Trafiğin yetmeyeceği bir testi başlatmak

### Yürütme
- Erken durdurmak
- Test ortasında bir şeyleri değiştirmek
- Uygulamayı kontrol etmemek
- Kampanya dönemini fark etmeden testin ortasına almak

### Analiz
- Güven aralıklarını görmezden gelmek
- İşine gelen segmenti seçmek
- Belirsiz sonuçları fazla yorumlamak
- Çerez onayı nedeniyle eksik ölçülen örneklemi tüm kitle sanmak

---

## Göreve özel sorular

1. Şu anki dönüşüm oranın ne?
2. Bu sayfa veya ekran günde kaç kişiye ulaşıyor? Bunların ne kadarı çerez onayı veriyor?
3. Hangi değişikliği düşünüyorsun ve neden?
4. Ölçmeye değer en küçük artış ne?
5. Test için hangi araçların var? Sitenin altyapısı ne?
6. Bu alanı daha önce test ettin mi?
7. Test süresince bir kampanya veya fiyat değişikliği planlı mı?

---

## İlgili skill'ler

| Ne zaman devredilir | Skill |
|---|---|
| Sayfa ve form için test fikirleri, dönüşüm sorunları | `pazarlama:donusum-optimizasyonu` |
| Olay ve ölçüm kurulumu, çerez onayı ve Consent Mode | `pazarlama:analitik` |
| Siparişin ve dönüşümün reklam platformlarına doğru aktarılması | `pazarlama:donusum-takibi` |
| Abonelik ve uygulama içi ödeme ekranı deneyleri | `pazarlama:odeme-duvari` |
| Fiyat araştırması ve fiyat değişikliği | `pazarlama:fiyatlandirma` |
| E-posta konu satırı ve içerik testleri | `pazarlama:eposta-akislari` |
| Reklam kreatifi testleri | `pazarlama:reklam-kreatifi` |
| Reklam kampanyası ve açılış sayfası testlerinde bütçe | `pazarlama:reklam-yonetimi` |
| Varyant metinleri | `pazarlama:metin-yazarligi` |
| Psikolojiye dayalı hipotezler | `pazarlama:pazarlama-psikolojisi` |
| Nitel araştırma, görüşme, anket | `pazarlama:musteri-arastirmasi` |
| Mağaza sayfası testleri (Google Play, App Store) | `pazarlama:uygulama-magazasi` |
| Kayıt ve ilk kullanım akışı deneyleri | `pazarlama:kayit-akisi`, `pazarlama:ilk-kullanim` |
| KVKK, indirim ve fiyat gösterimi kuralları | `pazarlama:pazarlama-mevzuati` |

## Uyarlama notları

Evrensel bölümler (ilk değerlendirme, temel ilkeler, hipotez çerçevesi, test türleri, örneklem büyüklüğü, metrik seçimi ve isteğe bağlı öğeler, varyant tasarımı, trafik dağılımı, uygulama, testi yürütme, sonuç analizi ve p-değeri/güven aralığı yorumu, belgeleme, büyüme deneyi programı (SKILL.md'de özet, ayrıntısı yeni `deney-programi.md` dosyasında; hipotez kaynaklarına WhatsApp soruları, şikâyet siteleri ve pazaryeri yorumları eklendi), sık hatalar, göreve özel sorular, ilgili skill'ler) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu; örneklem tablosundaki 20 değer Python ile iki oran formülünden yeniden hesaplanıp doğrulandı ve değiştirilmedi; yeni bölümler: "Bu test yapılmaya değer mi?" (düşük trafikli KOBİ için hesaplanmış örnek, test yapılmayacak durumlar, nitel ve sıralı alternatifler), "KVKK, çerez onayı ve örneklem", "Fiyat testleri" (mevzuat bağlantılı temkin) ve Türkiye takvimi; e-ticaret ödeme sayfası metrik örneği ve korkuluk olarak ziyaretçi başına gelir eklendi; araçlar resmî belgeleriyle (PostHog, GrowthBook, Optimizely, VWO, Firebase; İngilizce) yazıldı, LaunchDarkly ve Split "orijinal pakete göre" kaldı, Google Optimize'ın kapandığı resmî duyuruyla eklendi; deney hızı hedefleri "orijinal pakete göre" işaretlendi ve düşük trafik notu eklendi; referanslar Türkçe adlarla uyarlandı (`sample-size-guide.md` → `orneklem-rehberi.md`: tüm tablolar yeniden hesaplandı, çok varyantlı çarpan tablosunun Bonferroni düzeltmesiz toplam örneklem çarpanı olduğu açıklandı ve düzeltmeli değerler eklendi, sonuç okuma ve örneklem oranı uyumsuzluğu örnekleri eklendi; `test-templates.md` → `test-sablonlari.md`: Türkçe şablonlar ve örnek satırlar); yeni `turkiye-senaryolari.md` (taksit, kargo eşiği ve gelir metriği, ödeme sayfası, Türkçe başlık, mobil uygulama; tüm sayılar Python ile hesaplandı) eklendi; `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — ab-testing v2.0.7 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
