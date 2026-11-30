# Örneklem Büyüklüğü Rehberi

Örneklem büyüklüğü ve test süresi hesabı, sonuçların okunması için başvuru.

## İçindekiler
- Örneklem büyüklüğünün temelleri (gerekli girdiler, anlamları, formül)
- Hızlı başvuru tabloları
- Süre hesabı (formül, örnekler, en kısa ve en uzun süre kuralları)
- Çevrim içi hesaplayıcılar
- Çok varyantlı testler için düzeltme
- Gelir gibi ortalama metrikler
- Sık yapılan örneklem hataları
- Gereken örneklem çok yüksekse
- Sıralı test
- Sonuç okuma örneği
- Örneklem oranı uyumsuzluğu
- Hızlı karar çerçevesi

## Örneklem büyüklüğünün temelleri

### Gerekli girdiler

1. **Mevcut dönüşüm oranı (baseline):** Şu anki oranın
2. **En küçük saptanabilir etki (MDE, minimum detectable effect):** Yakalamaya değer en küçük değişiklik
3. **İstatistiksel anlamlılık düzeyi:** Genelde α = 0,05 (%5)
4. **İstatistiksel güç:** Genelde %80 (β = 0,20)

### Ne anlama geliyorlar

**Mevcut dönüşüm oranı:** Sayfan %5 dönüştürüyorsa mevcut oranın budur.

**MDE:** Yakalamayı önemsediğin en küçük artış. Şunlara göre belirle:
- İş etkisi (%5'lik bir artış anlamlı mı?)
- Uygulama maliyeti (emeğe değer mi?)
- Gerçekçi beklenti (geçmiş testler ne gösterdi?)

**Anlamlılık düzeyi (α = 0,05):** Planlanan test ve varsayımları için, gerçekte doğru olan "fark yok" hipotezini reddetme olasılığını uzun vadede %5 ile sınırlar. Gözlenen bir farkın "tesadüften kaynaklanma" olasılığı değildir. Düzeltilmeden yapılan tekrarlı bakışlar veya çoklu karşılaştırmalar bu hata oranını korumaz. Bkz. [Amerikan İstatistik Derneği'nin yorum rehberi](https://www.amstat.org/asa/files/pdfs/p-valuestatement.pdf) (İngilizce).

**İstatistiksel güç (%80):** MDE büyüklüğünde gerçek bir etki varsa, onu yakalama olasılığın %80'dir.

### Formül (iki oran testi)

Aşağıdaki tablolar bu formülle hesaplandı. Kol başına gereken kişi sayısı:

```
n = [ z(1−α/2) × √(2 × p̄ × (1 − p̄)) + z(1−β) × √(p1 × (1 − p1) + p2 × (1 − p2)) ]² / (p2 − p1)²

p1 = mevcut oran, p2 = hedef oran = p1 × (1 + göreli artış), p̄ = (p1 + p2) / 2
α = 0,05 iki yönlü → z = 1,96;  güç %80 → z = 0,8416
```

Örnek: %3 → %3,6 (göreli %20). p̄ = 0,033. Formül kol başına 13.914 kişi verir; tabloda iki anlamlı basamakla 14.000 olarak geçer.

---

## Hızlı başvuru tabloları

Tüm tablolar α = 0,05 (iki yönlü), %80 güç ve iki oran testi varsayar; kol başına değerler iki anlamlı basamağa yuvarlanmıştır, toplam = kol başına × 2. Kendi rakamların için hesaplayıcı kullan.

### Dönüşüm oranı: %1

| Yakalanacak artış | Kol başına | Toplam |
|----------------|-------------------|--------------|
| %5 (%1 → %1,05) | 640.000 | 1.280.000 |
| %10 (%1 → %1,1) | 160.000 | 320.000 |
| %20 (%1 → %1,2) | 43.000 | 86.000 |
| %50 (%1 → %1,5) | 7.700 | 15.400 |
| %100 (%1 → %2) | 2.300 | 4.600 |

### Dönüşüm oranı: %3

| Yakalanacak artış | Kol başına | Toplam |
|----------------|-------------------|--------------|
| %5 (%3 → %3,15) | 210.000 | 420.000 |
| %10 (%3 → %3,3) | 53.000 | 106.000 |
| %20 (%3 → %3,6) | 14.000 | 28.000 |
| %50 (%3 → %4,5) | 2.500 | 5.000 |
| %100 (%3 → %6) | 750 | 1.500 |

### Dönüşüm oranı: %5

| Yakalanacak artış | Kol başına | Toplam |
|----------------|-------------------|--------------|
| %5 (%5 → %5,25) | 120.000 | 240.000 |
| %10 (%5 → %5,5) | 31.000 | 62.000 |
| %20 (%5 → %6) | 8.200 | 16.400 |
| %50 (%5 → %7,5) | 1.500 | 3.000 |
| %100 (%5 → %10) | 430 | 860 |

### Dönüşüm oranı: %10

| Yakalanacak artış | Kol başına | Toplam |
|----------------|-------------------|--------------|
| %5 (%10 → %10,5) | 58.000 | 116.000 |
| %10 (%10 → %11) | 15.000 | 30.000 |
| %20 (%10 → %12) | 3.800 | 7.600 |
| %50 (%10 → %15) | 690 | 1.380 |
| %100 (%10 → %20) | 200 | 400 |

### Dönüşüm oranı: %20

| Yakalanacak artış | Kol başına | Toplam |
|----------------|-------------------|--------------|
| %5 (%20 → %21) | 26.000 | 52.000 |
| %10 (%20 → %22) | 6.500 | 13.000 |
| %20 (%20 → %24) | 1.700 | 3.400 |
| %50 (%20 → %30) | 290 | 580 |
| %100 (%20 → %40) | 81 | 162 |

Türk e-ticaret sitelerinde sık görülen ara değerler (aynı varsayımlar, yukarı yuvarlanmış tam değer):

| Mevcut oran ve artış | Kol başına |
|---|---|
| %1,5 → %1,8 (göreli %20) | 28.304 |
| %1,5 → %1,95 (göreli %30) | 13.141 |
| %2 → %2,2 (göreli %10) | 80.682 |
| %2 → %2,4 (göreli %20) | 21.109 |
| %8 → %9,6 (göreli %20) | 4.921 |
| %45 → %49,5 (göreli %10) | 1.931 |

---

## Süre hesabı

### Formül

```
Süre (gün) = (Kol başına örneklem × Kol sayısı) / (Günlük trafik × Teste giren oran)

Dengesiz dağılımda her kolu ayrı hesapla:
Kol için gün = O kolun gereken örneklemi / (Günlük uygun trafik × Teste giren oran × Kolun dağılım payı)
Toplam toplama süresi = en uzun kolun süresi
```

Teste giren oranı ve dağılım payını kesirle yaz (%50 = 0,5). Rastgele atanan birimleri örneklem hesabıyla tutarlı say; aynı kişinin tekrar sayfa görüntülemesi yeni katılımcı değildir. Dengeli formül, kolların eşit örneklem gerektirdiğini ve eşit dağıtıldığını varsayar.

**Türkiye notu:** Ölçüm çerez onayına bağlıysa "günlük trafik" yerine onay veren günlük trafiği kullan (ana `SKILL.md` → KVKK, çerez onayı ve örneklem).

### Örnekler

**Senaryo 1: Yüksek trafikli sayfa**
- Gereken: kol başına 10.000 (2 kol = toplam 20.000)
- Günlük trafik: 5.000 ziyaretçi
- %100'ü teste giriyor
- Süre: 20.000 / 5.000 = **4 gün** (yine de en az bir tam hafta çalıştır, aşağıya bak)

**Senaryo 2: Orta trafikli sayfa**
- Gereken: kol başına 30.000 (toplam 60.000)
- Günlük trafik: 2.000 ziyaretçi
- %100'ü teste giriyor
- Süre: 60.000 / 2.000 = **30 gün**

**Senaryo 3: Düşük trafik, kısmi katılım**
- Gereken: kol başına 15.000 (toplam 30.000)
- Günlük trafik: 500 ziyaretçi
- %50'si teste giriyor
- Etkin günlük: 250
- Süre: 30.000 / 250 = **120 gün** (çok uzun!)

### En kısa süre kuralları

Örneklem yeterli olsa bile testi en az şu kadar çalıştır:
- **1 tam hafta:** Haftanın günlerine göre değişimi yakalamak için
- **2 iş döngüsü:** B2B'de (hafta içi ve hafta sonu farkı)
- **Maaş günlerini kapsayacak kadar:** E-ticarette (ay başı ve ay sonu; emekli maaşı ödeme günleri de alışverişi etkileyebilir)

### En uzun süre önerileri

Testleri 4-8 haftadan uzun çalıştırmaktan kaçın:
- Yenilik etkisi geçer
- Dış etkenler araya girer (Türkiye'de kampanya dönemleri, bayramlar, fiyat güncellemeleri)
- Başka testlerin fırsat maliyeti büyür

---

## Çevrim içi hesaplayıcılar

Hepsi İngilizcedir. Hesaplayıcılar farklı formül ve varsayılanlar kullanabilir; güç, anlamlılık düzeyi ve artışın göreli mi mutlak mı girildiğini kontrol et.

**Evan Miller'ın hesaplayıcısı**
https://www.evanmiller.org/ab-testing/sample-size.html
- Mevcut oran, mutlak veya göreli MDE, güç ve anlamlılık düzeyi girilir
- Kol başına örneklem verir

**Optimizely'nin hesaplayıcısı**
https://www.optimizely.com/sample-size-calculator/
- Mevcut oran, göreli MDE ve anlamlılık düzeyi girilir
- Sayfaya göre Optimizely'nin sıralı test kullanan Stats Engine'ine dayanır ve asıl olarak testin ne kadar süreceğini planlamak içindir; sonuçlar bu rehberdeki tablolardan farklı çıkabilir

**AB Test Guide hesaplayıcısı**
https://abtestguide.com/calc/
- Frekansçı; test öncesi planlama ve test sonucu değerlendirme
- Bayesçi hesaplayıcı aynı sitede ayrı bir araç olarak sunuluyor

**VWO (Wingify) süre hesaplayıcısı**
https://wingify.com/tools/ab-test-duration-calculator/
- Aylık ziyaretçi, mevcut değer ve beklenen artıştan örneklem ve süre tahmini
- Gelir metriği seçeneğinde birim alanlarını kontrol et (dolar varsayılanı TL için uygun değildir)

---

## Çok varyantlı testler için düzeltme

İkiden fazla varyantta (A/B/n testleri) daha fazla örneklem gerekir:

| Kol sayısı | Toplam örneklem çarpanı (düzeltmesiz) | Bonferroni düzeltmesiyle yaklaşık |
|----------|------------|------------|
| 2 (A/B) | 1x | 1x |
| 3 (A/B/C) | ~1,5x | ~1,8x |
| 4 (A/B/C/D) | ~2x | ~2,7x |
| 5+ | Varyant sayısını azaltmayı düşün | |

İlk sütun, kol başına örneklem aynı kalırken artan kol sayısının toplamı ne kadar büyüttüğünü gösterir (3 kol: 3/2 = 1,5x). Bu kadarı yanlış pozitif riskini kontrol etmez.

**Neden düzeltme gerekir?** Karşılaştırma sayısı arttıkça yanlış pozitif ihtimali artar. Karşılaştırdıkların:
- A ve B
- A ve C
- B ve C (bazen)

Bonferroni düzeltmesinde α, kontrol ile yapılan karşılaştırma sayısına bölünür (3 kolda 2 karşılaştırma: 0,05 / 2 = 0,025). Bu, kol başına örneklemi büyütür: 3 kolda yaklaşık 1,21 katı, 4 kolda (α = 0,05 / 3) yaklaşık 1,33 katı. Toplam çarpan buna göre 3 × 1,21 / 2 ≈ 1,8 ve 4 × 1,33 / 2 ≈ 2,7 olur (%80 güç; kol başına çarpan ≈ ((z(1−α'/2) + 0,8416) / (1,96 + 0,8416))², 3 kolda z(1−0,025/2) ≈ 2,24 → ≈ 1,21). Bonferroni düzeltmesi uygula veya bunu kendiliğinden yapan bir araç kullan.

---

## Gelir gibi ortalama metrikler

Ziyaretçi başına gelir veya brüt kâr gibi ortalamaları karşılaştırırken oran formülü işlemez. Kol başına yaklaşık örneklem:

```
n = 2 × (z(1−α/2) + z(1−β))² × σ² / δ²

σ = metriğin ziyaretçi başına standart sapması (geçmiş veriden), δ = yakalanacak mutlak fark
α = 0,05 iki yönlü, güç %80 → (1,96 + 0,8416)² ≈ 7,85
```

Ziyaretçi başına gelir çoğu ziyaretçide sıfırdır ve birkaç büyük sipariş varyansı büyütür. Bu yüzden aynı göreli artış için dönüşüm oranından çok daha fazla örneklem ister. Hesaplanmış örnek: [turkiye-senaryolari.md](turkiye-senaryolari.md) → Ücretsiz kargo eşiği.

---

## Sık yapılan örneklem hataları

### 1. Yetersiz güçlü testler
**Sorun:** Gerçekçi etkileri yakalayacak kadar örneklem yok
**Çözüm:** MDE konusunda gerçekçi ol, trafiği artır veya test etme

### 2. Gereğinden güçlü testler
**Sorun:** Anlamlılık zaten görünürken örneklemin dolmasını beklemek
**Çözüm:** Bu aslında doğrudur; örneklem büyüklüğüne söz verdin, ona uy

### 3. Yanlış mevcut oran
**Sorun:** Hesapta yanlış dönüşüm oranını kullanmak
**Çözüm:** Site geneli ortalamayı değil, o sayfanın o metriğini kullan

### 4. Segmentleri hesaba katmamak
**Sorun:** Örneklemi tüm trafik için hesaplayıp segmentleri ayrı analiz etmek
**Çözüm:** Segment analizi planlıyorsan örneklemi en küçük segment için hesapla

### 5. Çok şeyi test etmek
**Sorun:** Trafiği çok fazla parçaya bölmek
**Çözüm:** Acımasızca önceliklendir, aynı anda daha az test yürüt

### 6. Toplam trafikle hesaplamak
**Sorun:** Ölçüm çerez onayına bağlıyken süreyi tüm ziyaretçilerle hesaplamak
**Çözüm:** Onay veren trafiği kullan; onay oranını kendi bandından ölç

---

## Gereken örneklem çok yüksekse

Yeterli trafiği bulamadığında seçenekler:

1. **MDE'yi büyüt:** Yalnız büyük etkileri yakalamayı kabul et (%20 ve üzeri artış)
2. **Güven düzeyini düşür:** %95 yerine %90 kullan (risklidir, belgele)
3. **Varyantları azalt:** Yalnız en umut verici varyantı test et
4. **Trafiği birleştir:** Birden çok benzer sayfada (ör. tüm ürün sayfası şablonunda) test et
5. **Hunide yukarıda test et:** Trafiğin daha yüksek olduğu erken bir adımda
6. **Test etme:** Kararı nitel veriye dayanarak ver
7. **Daha uzun test:** Haftalar veya aylar süren bir süreyi kabul et (kampanya dönemlerine dikkat)

---

## Sıralı test

Örneklem dolmadan sonuçlara bakman gerekiyorsa:

### Nedir?
Veriye birden çok kez bakılmasını hesaba katan istatistiksel yöntem.

### Ne zaman kullanılır
- Yüksek riskli değişikliklerde
- Kötü varyantları erken durdurmak gerektiğinde
- Zamana duyarlı kararlarda

### Destekleyen araçlar (resmî belgelerine göre, İngilizce)
- Optimizely: [hesaplayıcı sayfasına göre](https://www.optimizely.com/sample-size-calculator/) Stats Engine, yanlış keşif oranı denetimli iki yönlü bir sıralı olabilirlik oranı testi kullanır.
- GrowthBook: [istatistik belgesine göre](https://docs.growthbook.io/statistics/overview) frekansçı analizde erken bakma sorununa karşı sıralı test açılabilir.
- PostHog: [istatistik belgesi](https://posthog.com/docs/experiments/statistics) Bayesçi "kazanma olasılığı" ve %95 güvenilir aralık raporlar; sayfa sıralı test veya erken durdurma kuralından söz etmiyor.
- VWO: [yardım sayfasına göre](https://help.wingify.com/hc/en-us/articles/59219004907929-How-Does-Wingify-Calculate-the-Chance-to-Beat) A/B testlerinde Bayesçi SmartStats yöntemini kullanır; orijinal paket bunu sıralı bakışa uygun sayar, bu uyarlamada doğrulanmadı.

Bayesçi bir raporun ara bakışlara nasıl dayandığını aracın kendi belgesinden kontrol et; "kazanma olasılığı" eşiğini geçince durdurmak, kendiliğinden sıralı test yapmak anlamına gelmez.

### Ödünleşim
- Erken durdurmada daha fazla esneklik
- Biraz daha büyük örneklem ihtiyacı
- Daha karmaşık analiz

---

## Sonuç okuma örneği

Kurgusal bir ürün sayfası testi: mevcut sipariş oranı %3, hedef göreli %20 artış (%3 → %3,6), kol başına 14.000 ziyaretçi planlandı ve toplandı. Sabit süreli test, iki oran z testi, α = 0,05.

**Durum 1: Anlamlı fark**

| Kol | Ziyaretçi | Sipariş | Oran |
|---|---|---|---|
| Kontrol | 14.000 | 420 | %3,00 |
| Varyant | 14.000 | 504 | %3,60 |

- Fark: +0,60 puan (göreli +%20)
- z ≈ 2,81, p ≈ 0,005 (iki yönlü)
- Farkın %95 güven aralığı: +0,18 ile +1,02 puan (kontrol oranına bölünce kabaca göreli +%6 ile +%34)
- Okuma: Aralık sıfırı içermiyor. Etki büyük ihtimalle olumlu, ama büyüklüğü belirsiz: alt uç (+%6) iş açısından yeterli mi, korkuluklar ne diyor, kontrol et.

**Durum 2: Anlamlı fark yok**

| Kol | Ziyaretçi | Sipariş | Oran |
|---|---|---|---|
| Kontrol | 14.000 | 420 | %3,00 |
| Varyant | 14.000 | 460 | %3,29 |

- Fark: +0,29 puan (göreli yaklaşık +%9,5)
- z ≈ 1,37, p ≈ 0,17
- Farkın %95 güven aralığı: −0,12 ile +0,69 puan (kabaca göreli −%4 ile +%23)
- Okuma: Veri, küçük bir zarardan oldukça büyük bir faydaya kadar geniş bir aralıkla uyumlu. "Varyant işe yaramıyor" diye okuma; "bu testle ayırt edilemedi" diye oku. Testi anlamlı çıkana kadar uzatma; değişiklik önemliyse daha cesur bir varyantla veya daha uygun bir metrikle yeni bir test planla.

Hesap: z = (p2 − p1) / √(p̄ × (1 − p̄) × (1/n1 + 1/n2)), birleşik oran p̄ ile; güven aralığı = (p2 − p1) ± 1,96 × √(p1(1 − p1)/n1 + p2(1 − p2)/n2).

---

## Örneklem oranı uyumsuzluğu

Plan 50/50 iken kollara düşen kişi sayısı belirgin biçimde farklıysa (SRM, sample ratio mismatch) atama veya ölçümde bir sorun vardır: varyant yüklenirken hata, botlar, yönlendirme kaybı veya kollar arasında farklı çerez onayı oranı. Bu durumda sonucu kullanma, önce nedenini bul.

**Kontrol (ki-kare testi):** χ² = Σ (gözlenen − beklenen)² / beklenen

Örnek: Kontrol 10.000, varyant 9.600 kişi. Beklenen her kol için 9.800.
χ² = (200² / 9.800) + (200² / 9.800) ≈ 8,16 → p ≈ 0,004 (1 serbestlik derecesi).
Bu sapma, planlanan 50/50 dağılımla uyumsuz; test sonucunu yorumlamadan önce nedenini araştır.

Türkiye notu: Varyant çerez bandının görünümünü veya onay oranını değiştiriyorsa (titreme, bandı örten açılır pencere), ölçülen kişi sayıları kollar arasında ayrışır. Her kolda onay oranını ayrıca karşılaştır.

---

## Hızlı karar çerçevesi

### Bu testi yapabilir miyim?

```
Günlük uygun trafik (rastgele atanan birim, onay veren): _____
Teste giren oran: _____
Kol sayısı (kontrol dâhil): _____
Her kolun dağılım payı: _____
Mevcut dönüşüm oranı: _____
Önemsediğim MDE: _____

Kol başına gereken örneklem: _____ (yukarıdaki tablolardan)
Dengeli dağılım: Gün = Kol başına örneklem × Kol sayısı / (Günlük uygun trafik × Teste giren oran)
Dengesiz dağılım: Gün = kollar içinde en büyüğü [Kolun gereken örneklemi / (Günlük uygun trafik × Teste giren oran × Kolun dağılım payı)]
Toplama süresini yukarı yuvarla, sonra en kısa süre kurallarını uygula.

Gün > 60: Alternatifleri düşün
Gün > 30: Yüksek etkili testler için kabul edilebilir
Gün < 14: Muhtemelen yapılabilir
Gün < 7: Kolay; yine de daha uzun çalıştırmayı düşün
```

**Süre kontrolü (örnek):** Kol başına 2.000 katılımcı gerekiyor ve günde 1.000 uygun katılımcı var. %100 katılımla 50/50 iki kol için dört gün gerekir, iki gün değil. Katılım %50 olursa sekiz gün gerekir. %100 katılım ve 90/10 dağılımda küçük kol 2.000'e 20 günde ulaşır. Bunlar toplama tahminleridir; planlanan iş döngülerine ve analizin durdurma kuralına uy.
