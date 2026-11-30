# Ölçüm Yaklaşımları: Çok Temaslı Atıf, MMM ve Artımsallık

Atıf **modelleri** (bkz. [atif-modelleri.md](atif-modelleri.md)) krediyi izlediğin veri **içinde** bölüştürür. Zaten olacak olanı söyleyemezler. Bu üç yaklaşım bunun içindir: nedenselliğe giderek daha çok yaklaşan, giderek daha sıkı ve daha pahalı yollar. Bu dosyayı kullanıcının seçim yapmasına yardım etmek ve bir testin nasıl **okunacağını** anlatmak için kullan (istatistiğin nasıl yapılacağını değil; o iş `pazarlama:ab-testi`'nin).

Terimler: **Artımsallık** (incrementality), bir kanal olmasaydı gelmeyecek olan ek sonuçtur. **Kontrol grubu** (holdout), reklamın bilerek gösterilmediği karşılaştırma grubudur. **MMM** (media/marketing mix modeling, pazarlama karması modellemesi), haftalık toplam satışı kanal harcamalarıyla açıklayan istatistiksel modeldir.

## Üçü yan yana

| | **Çok temaslı atıf (MTA)** | **MMM** | **Artımsallık (deney)** |
|---|---|---|---|
| **Yaklaşım** | Aşağıdan yukarı: kişi bazlı temasları birleştir, model uygula | Yukarıdan aşağı: sonucu zaman içinde harcama ve diğer etkenlerle açıkla | Kontrollü: bir gruptan reklamı esirge, farkı ölç |
| **Cevapladığı soru** | "Dönüşen yolculuklarda hangi temaslar var?" | "Her kanalın toplam katkısı ne?" | "Bu kanal, zaten gelmeyecek bir artışa **neden** oldu mu?" |
| **Ayrıntı düzeyi** | Kişi ve temas bazında | Kanal ve hafta bazında | Test bazında (bir seferde bir kanal veya taktik) |
| **Gereken veri** | Cihazlar arası temiz kişi bazlı izleme | Orijinal pakete göre 2-3 yıllık haftalık veri + harcamada değişkenlik | Esirgeyebilme imkânı + anlamlılık için yeterli hacim |
| **Tepki hızı** | Anlık | Yavaş (haftalar, çeyrekler) | Test döngüsü başına |
| **Çevrimdışı ve marka** | Göremez | Görür | Görür (maruz kalmayı bölebiliyorsan) |
| **Gizlilik değişikliklerine dayanıklılık** | Zayıf (çerez ve kimlik kaybı, çerez onayı reddi) | Güçlü (toplam veri) | Güçlü (toplam veri) |
| **Maliyet ve emek** | Düşük-orta | Yüksek | Orta-yüksek |

## Çok temaslı atıf (MTA)

**Nedir:** Pazarlamacıların çoğunun "atıf" derken kastettiği kişi bazlı yaklaşım: bir kişinin temaslarını birleştir, ilk temas, doğrusal, pozisyona dayalı veya veriye dayalı kredi uygula.

**Nerede iyi:** Günlük, taktik kararlar. "Bu kampanya dönüşen yolculuklarda görünüyor mu?" İzleme zaten kuruluysa hızlı, ayrıntılı ve ucuz.

**Neden yapısal olarak zayıflıyor:** MTA bir kişiyi temaslar ve cihazlar boyunca izlemeye dayanır ve bu veri sürekli aşınır: Safari/Firefox'un çerez sınırları, iOS'ta uygulama izleme izni (ATT), çerez onayı reddi, reklam engelleyiciler ve sıradan cihaz değiştirme ya da uygulama içi tarayıcı davranışı (telefonda araştır, bilgisayardan al; Instagram içinde aç, Chrome'da tamamla). (Chrome'un üçüncü taraf çerezlerini kaldırma planı duyuruldu, sonra geri çekildi; "çerezler yok oluyor" artık temiz bir hikâye değil. Ama listedeki diğer her şey kişi bazlı izlemeyi bugün de sınırlıyor.) Türkiye'de buna KVKK çerez onayı bandını reddeden ziyaretçiler eklenir: onay vermeyenin yolculuğu hiç kaydedilmeyebilir (bkz. SKILL.md "KVKK, çerez onayı ve kaybolan veri").

Tıklamaya dayalı yolculuklar ikinci bir yanlılık ekler: **gösterim kanalları (sosyal, video, görüntülü reklam) çoğu zaman yolculuğa hiç girmez**; tıklanmayan bir görüntüleme birleştirilebilecek bir temas bırakmaz. Bu yüzden MTA **talebi toplayan** kanalları (arama, e-posta, doğrudan) sistematik olarak fazla, **talebi yaratanları** az ağırlıklandırır. MTA bu boşluğu duyurmaz: izleyemediğini sessizce eksik ölçer (doğrudana atar), görebildiğini fazla ölçer. MTA'yı **eksik ve yönlü olarak yanlı** kabul et; temiz bir alt sınır da değildir (yeniden hedefleme ve marka araması rakamları çoğu zaman şişkindir). Büyük bir bütçe kaydırmasının tek dayanağı yapma.

**Şunun için kullan:** Sürekli optimizasyon ve eğilim takibi.

## MMM: pazarlama karması modellemesi

**Nedir:** Bir sonucu (gelir, sipariş, kayıt) kanal başına harcama ve kontrol değişkenleri (mevsimsellik, kampanyalar, fiyat, ekonomik koşullar) ile açıklayan yukarıdan aşağı istatistiksel model. Tarihsel olarak regresyon; bugün açık kaynak seçenekler de var: Meta Marketing Science'ın MIT lisanslı [Robyn](https://facebookexperimental.github.io/Robyn/) paketi ve Google'ın Apache-2.0 lisanslı [Meridian](https://developers.google.com/meridian) çerçevesi (ikisi de İngilizce; Meridian deney sonuçlarını modele ön bilgi olarak almayı destekliyor). Bireylere hiç bakmaz, tamamen toplam zaman serisidir; gizlilik değişikliklerinden bu yüzden etkilenmez. Robyn'in sayfası kişisel veri (PII) veya kişi bazlı kayıt gerektirmediğini söyler; bu, KVKK açısından da işi kolaylaştırır.

**Yalnız onun verdikleri:**
- **Çevrimdışı, marka ve izlenmesi zor kanallar:** TV, radyo, podcast, açık hava, PR, etkileyici iş birlikleri, organik. Tıklamaya değil toplam harcama ve sonuca baktığı için.
- **Azalan getiri ve doygunluk eğrileri:** bir kanalda bir sonraki liranın nerede getirisini kaybettiği.
- **Portföy görünümü:** tek bir yolculuğun kredisi değil, karmanın bütününün sonucu nasıl etkilediği.

**Bedeli ve zayıf yanları:**
- Orijinal pakete göre **2-3 yıllık haftalık veri** ve **harcamada gerçek değişkenlik** ister (Robyn ve Meridian'ın tanıtım sayfaları asgari veri şartı yazmıyor; araç belgesini kontrol et). Meta'ya her hafta aynı tutarı harcıyorsan model Meta'nın etkisini öğrenemez. Bazen modeli beslemek için bütçeleri bilerek oynatman gerekir.
- **Birliktelik ölçer ve yavaştır:** Geçmişte birlikte hareket edeni görür; günlerle değil çeyreklerle tepki verir. Yarınki kampanyayla ne yapacağını söyleyemez.
- **Model kurulumuna duyarlıdır:** Kontroller kötüyse katsayılar da kötüdür. Bir pano düğmesi değil, gerçek bir modelleme işidir.

**Türkiye'de MMM'ye özgü dikkat noktaları:**
- **Enflasyon:** Nominal TL ciro, pazarlama hiçbir şey yapmasa da yükselebilir; model bu yükselişi o dönemde artan harcamaya bağlayabilir. Sonucu **sipariş adedi** veya enflasyondan arındırılmış ciro (TÜİK TÜFE serisiyle) olarak al, harcamaları da aynı şekilde düzelt; fiyat değişikliklerini ayrı kontrol değişkeni yap.
- **Kayan bayramlar ve kampanya günleri:** Ramazan ve Kurban Bayramı her yıl yaklaşık on bir gün öne kayar; Efsane Cuma, 11.11, yılbaşı ve pazaryeri kampanya haftaları ayrı değişkenler olmalı. Bayramların kayması aslında modele yardım eder (mevsim etkisini takvimden ayırmayı kolaylaştırır), yeter ki değişken olarak girilsin.
- **Pazaryeri satışları:** Trendyol, Hepsiburada gibi pazaryerlerinden gelen satışlar dış reklamlardan da etkilenir. Sonucu yalnız kendi siten olarak alırsan reklamın pazaryerine taşan etkisini kaçırırsın; mümkünse **tüm kanalların toplam haftalık satışını** modelle.
- **KOBİ ölçeği:** Harcaması tek bir kanalda yoğunlaşan, haftadan haftaya pek değişmeyen veya iki yıllık düzenli kaydı olmayan işletmede MMM'nin öğreneceği bir şey yoktur. Önce harcama, satış ve kampanya kayıtlarını haftalık ve düzenli tutmaya başla; bu bile sonraki kararlar için değerlidir.

**Şunun için kullan:** Önemli büyüklükte, çok kanallı (özellikle çevrimdışı içeren) harcamada yıllık veya çeyreklik bütçe dağılımı. Katsayılarını artımsallık testleriyle doğrula: MMM "Meta X katkı yaptı" der; kontrol grubu bunun nedensel olup olmadığını kanıtlar.

## Artımsallık: deneyler

**Nedir:** Nedenselliği doğrudan ölçen tek yaklaşım. Kitleyi **maruz kalan** ve **esirgenen (kontrol)** gruplara ayır; sonuç farkı **artımsal etkidir**: kanal yüzünden gelen, zaten gelmeyecek olan dönüşümler.

**Yaygın tasarımlar:**
- **Bölge testi (geo holdout, geo-lift):** Kanalı bazı bölgelerde çalıştır, benzer bölgelerde çalıştırma; sonuçları karşılaştır. Kişi düzeyinde bölünemeyen kanallar için temel araçtır. Google'ın araştırmasında örtüşmeyen bölgeler rastgele kontrol veya test grubuna atanır ve her bölge kendi koşulunu konum hedefli reklamla yaşar ([Measuring Ad Effectiveness Using Geo Experiments](https://research.google/pubs/measuring-ad-effectiveness-using-geo-experiments/), İngilizce). Orijinal paket Meta'nın açık kaynak GeoLift paketini de örnek verir; paketin resmî sayfası ve deposu 2026-11-30'da açılamadı, kullanmadan önce güncel durumunu kontrol et.
- **Kamu spotu (PSA) testleri:** Kontrol grubuna senin reklamın yerine bir kamu spotu gösterilir; iki grup da aynı biçimde hedeflenmiş ve "reklama maruz kalmış" olur, tek fark **senin** reklamını görüp görmedikleridir. Reklam etkisini kitle kalitesi yanlılığından ayırır (maruz kalan grup "algoritmanın dönüşmeye yatkın bulduğu kişiler" olmaktan çıkar).
- **Hayalet reklamlar (ghost ads):** Platform açık artırmayı çalıştırır ama kontrol grubunda **reklamını göstermez** ve gösterilebilecek olan gösterimi kaydeder; kontrol kullanıcısı onun yerine başka bir reklam veya organik içerik görebilir. Maruz kalabilecek olanlarla gerçekten maruz kalanlar karşılaştırılır. PSA'dan temiz ve ucuzdur (kamu spotuna para harcanmaz); platform destekliyorsa günümüzün varsayılanıdır. (Gösterilebilecek fırsatları kaydetmek karşılaştırma grubunu belirlemeye yarar; aşağıdaki atamaya göre analiz ilkesinden ayrı bir konudur.)
- **Atamaya göre analiz (intent-to-treat):** Sonuçları, katılımcıların reklamı görüp görmediğine bakmadan rastgele atandıkları gruplara göre karşılaştır. Atamanın etkisini tahmin eder ve rastgele karşılaştırmayı korur; bir kanalı kapatmanın eş anlamlısı değildir ([Cochrane el kitabı, atamanın etkisi](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-08), İngilizce).
- **Aç-kapa (nabız) testleri:** Bir kanalı belirli bir süre kapat ve toplam sonuçlara bak. Basit bir önce/sonra karşılaştırması mevsim, talep değişimi ve diğer kampanyalarla karışabilir. Türkiye'de buna bayram, maaş ve emekli maaşı günleri, Efsane Cuma ve pazaryeri kampanyaları, fiyat güncellemeleri eklenir. Mümkünse rastgele seçilmiş bölgeler veya zaman blokları ve uygun bir analiz kullan; sonucu nedensel diye yorumlamadan önce taşma (carryover) ve sızma (spillover) etkisini hesaba kat.
- **Kontrol kitleleri:** Yeniden hedefleme veya e-posta programından rastgele bir yüzdeyi çıkar; fark programın gerçek etkisidir.

Reklam platformlarının kendi artış (lift) ölçüm araçları da vardır; uygunluk ve asgari bütçe şartlarını platformun güncel belgesinden kontrol et, kurulum ve kampanya kararları için `pazarlama:reklam-yonetimi`.

### Türkiye'de bölge testi: gerçekçi olmak

- **Az sayıda anlamlı bölge:** Türkiye'de 81 il var ama birçok işletmenin satışı birkaç büyükşehirde yoğunlaşır. Google'ın sonraki araştırması, bölge tabanlı regresyonun az sayıda coğrafi birim olan durumlarda (ör. küçük ülkeler veya büyük ülkelerin alt bölgeleri) zor uygulandığını, bunun için zamana dayalı regresyon yöntemini geliştirdiğini söyler ([Time-Based Regression Framework](https://research.google/pubs/estimating-ad-effectiveness-using-geo-experiments-in-a-time-based-regression-framework/), İngilizce). İstanbul'u test grubuna koymak tek başına sonucu belirler; bölge gruplarını satış büyüklüğüne göre dengele.
- **Sızma:** Komşu iller arasında gidip gelen kitle (İstanbul-Kocaeli, İzmir-Manisa gibi) kontrol bölgesinde de reklamı görebilir. Kontrol bölgelerini test bölgelerinden uzak seç veya bu çiftleri aynı gruba koy.
- **Sonucu nereden ölçeceksin:** E-ticarette siparişin **teslimat ili** iyi bir sonuç ölçüsüdür (çerez onayından etkilenmez). Mağaza ve telefon satışında il bilgisini kasada veya satış kaydında tut. Pazaryeri satışlarının il kırılımını satıcı panelin veriyorsa kullan; vermiyorsa bölge testi pazaryeri etkisini ölçemez.
- **Hacim:** Küçük bir işletmenin bölge testi çoğu zaman küçük etkileri yakalayamaz. Hesap ve örnek için [turkiye-kanallari.md](turkiye-kanallari.md) "KOBİ bütçesiyle test" bölümüne bak.

### Bir test nasıl **okunur** (istatistiği yapmak değil)

Anlamlılığı elle hesaplaman gerekmez, ama sonucu dürüst okumalısın:

1. **Etki = maruz kalan oran − kontrol oranı.** Test bölgeleri %4,2, kontrol bölgeleri %3,6 dönüştüyse artımsal etki ~0,6 puandır (göreli ~%16,7); o %4,2'nin geri kalanı zaten dönüşecekti, yani maruz kalan gruptaki dönüşümlerin yalnız ~%14'ü artımsal. Son tıklama getirisinin (ROAS) neredeyse her zaman **şişkin** olmasının nedeni budur: %4,2'nin tamamını sayar.
2. **Güven aralığına bak.** "%5 etki, aralık −%2 ile +%12" sıfırı ve kaybı içerir: kazandım diyemezsin. Aralığı kararını değiştirecek en küçük etkiyle karşılaştır; aralık o değerin iki yanına taşıyorsa test karar vermek için fazla küçüktü.
3. **Bulaşmaya dikkat et.** Yine de ulaşılan kontrol kullanıcıları (cihazlar arası, bölgeler arası sızma) ölçülen farkı küçültür. "Etki yok" sonucu sızdıran bir testten de çıkabilir; ölü bir kanal anlamına gelmeyebilir.
4. **Karara çevir.** Artımsal edinme maliyeti (EBM) = harcama ÷ **artımsal** dönüşüm (toplam değil). Bütçeyi bu sayı yönetmeli; genellikle platformun bildirdiği EBM'den kötüdür ve mesele de budur.

**Şunun için kullan:** En yüksek riskli sorular ve eşitlik bozucular: "yeniden hedefleme gerçekten bir şey yapıyor mu?", "marka aramasına ödediğimiz para zaten bedava gelecek tıklamaları mı satın alıyor?", "en büyük iki kanalımızdan hangisi büyümeyi gerçekten getiriyor?". Aynı anda yalnız birkaç şey test edebilirsin; testleri en önemli kararlara harca.

## Bir araya koymak (olgun yapı)

Bunlar rakip değil, katmandır:

- **MTA** günlük ve haftalık taktik optimizasyon ve eğilim takibi için: ucuz, ayrıntılı, yön gösterici.
- **MMM** çevrimdışı dâhil tüm karmanın çeyreklik veya yıllık dağılımı için: dayanıklı, bütüncül. Bir sonraki lirayı dağıtırken ortalama platform getirisi yerine **marjinal getiriyi ve doygunluk eğrilerini** tercih et.
- **Artımsallık** **ayar ve eşitlik bozucu** olarak: MTA ile MMM'yi dürüst tutan, en büyük bahislerde çalıştırılan gerçeklik kontrolü.

### Üçgenlenmiş düzeltmeler (MTA'yı "gerçeğe yaklaştırmak")

Artımsallık testi, anketler ve platform farkları aynı kanalın tıklama tabanlı MTA'da az kredi aldığını söylüyorsa, **platform farkından bir çarpan uydurma**. Bir kural yaz:

1. **Kanal düzeyinde düzeltme (raporlama katmanı):** MTA çalıştıktan sonra, kanıtın olduğu dönem için (kontrol grubu tarihleri, kampanya yayın süresi) dönüşümlerin sınırlı bir payını Doğrudan'dan veya marka aramasından az kredi alan kanala kaydır. Ham MTA tablosunu olduğu gibi tut; karar panoları düzeltilmiş tabloyu okusun. Hızlı devreye alınır; yalnız kanal düzeyindedir.
2. **Kullanıcı düzeyinde ekleme (ileri düzey):** MTA çalışmadan önce, anket eşleşmesi, bölge testi üyeliği veya platform maruziyet kayıtlarının haklı çıkardığı bazı Doğrudan yolculuklarına yapay temaslar (ör. "YouTube gösterimi") ekle, sonra yeniden puanla. Mühendislik ister; kreatif ve kitle düzeyinde ayrıntı sağlar.

Bir kanal, bir düzeltme, zaman sınırları ve ölçülen etkinin ihtiyatlı bir payıyla başla (gürültülü bir nokta tahmininin %100'üyle değil). İlk kurala paydaşlar güvendikten sonra genişlet.

**Kullanıcının ölçeğine göre:** Çoğu KOBİ'nin MMM'ye değil; düzgün UTM, son doğrudan olmayan tıklama, beyana dayalı anket, kanal başına benzersiz kodlar ve ara sıra yapılan kontrol gruplu bir aç-kapa testine ihtiyacı vardır. Çevrimdışı ve marka harcaması önemli hâle geldiğinde ve MTA'nın onu göremediği açıkça belli olduğunda MMM'yi getir. Tek bir kanalın bütçesi, onun hakkında yanılmanın pahalıya patlayacağı kadar büyüdüğünde resmî artımsallık testini getir. Titizliği kararın büyüklüğüne göre ayarla.
