# Google Ads Verisini Yanlış Sonuca Varmadan Okumak

Bir Google Ads hesabını analiz etmeden, denetlemeden veya raporlamadan önce, ya da içinde bir şeyi durdurma, koruma veya ölçekleme kararından önce bunu yükle. Bulduğunu nasıl *puanlayacağın* [denetim-korkuluklari.md](denetim-korkuluklari.md) dosyasındadır. Bu dosya, oraya varmadan önce verinin seni nasıl *yanılttığını* anlatır.

Google Ads raporları tasarım gereği kısmidir ve tesadüfen inandırıcıdır. Varsayılan görünümler veriyi söylemeden dışarıda bırakır, kaynak adları içinde olmayan şeyleri ima eder ve küçük hesaplar bulguya benzeyen sayılar üretir. Yanlış sonuçların çoğu kötü akıl yürütmeden değil, bunu bilmemekten gelir.

Sorgu kalıpları ve API tuzakları için orijinal paketin araç belgesi: [google-ads.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/google-ads.md) (İngilizce).

## Verinin sakladıkları

### Arama terimleri toplamın kendisi değil, bir örneklemdir

Google'a göre yeterli sorgu etkinliği olmayan bazı arama terimleri, veri gizliliği standartları gereği arama terimleri raporunda gösterilmez ([Google Ads: arama terimleri raporu](https://support.google.com/google-ads/answer/2472708), İngilizce). Orijinal pakete göre düşük hacimli hesaplarda tıklamaların **%50-65'inin açıklanmış bir arama terimi olmaması** olağandır. Görünen terimler, sık aramalara kayan rastgele olmayan bir örneklemdir. Türkçede uzun kuyruklu, ekli ve karaktersiz yazılmış aramalar çok olduğu için gizlenen pay daha da büyük olabilir; kendi hesabında oranı hesapla.

- "Bu kampanya ne satın alıyor" diye kurulan her iddia oranı taşır: *toplam 33 tıklamanın Google'ın açıkladığı 13'ü içinde.*
- Raporu **önce filtresiz** çek. `clicks > 0` filtresi yalnız gösterim alan her terimi de düşürür; düşük bir `LIMIT` ile birleşince resmin çoğunu gizler.
- **Gizlenen sorguları hiçbir şey geri getirmez.** Sorgu siteye aktarılmaz; GA4, PostHog veya CRM her oturumun ne *yaptığını* (gclid ile eşleştirerek) gösterebilir, ne *yazıldığını* asla.

```
açıklanan tıklama = arama terimleri raporundaki tıklamaların TOPLAMI
toplam tıklama    = aynı pencere için kampanya tıklamaları
gizlenen          = toplam - açıklanan
```

### Adlar niyeti anlatır, içeriği değil

"Rakip - Ticari" adlı bir reklam grubu tamamen bilgi amaçlı kelimeler içerebilir. Bir temaya göre adlandırılmış kampanya başka bir şeyi hedefleyebilir. Kelime listesini ve arama terimlerini oku; her adı, birinin bir kez yazdığı bir etiket say.

### "Dönüşümler" tek sütunda birkaç şeydir

`metrics.conversions`, birincil olarak işaretli eylemleri ve bir kampanyanın özel hedefinin dâhil ettiği ikincil eylemleri sayar. `metrics.all_conversions` geri kalanını ekler. Eylem ayarlarıyla birlikte kampanya hedeflerini de kontrol et. Bir kampanyanın dönüşümleri bir sayfa görüntüleme vekilini, bir deneme kaydını, bir WhatsApp tıklamasını ve bir satın almayı karıştırıyor olabilir.

- Bir şeye lead, satış veya demo demeden önce dönüşüm eylemine göre böl.
- Oradayken her eylemin atıf modelini ve tıklama penceresini kontrol et.
- Veriye dayalı atıf düşük hacimde de çalışır, ama az dönüşümle tek tek kredi atamaları yumuşaktır. Bir kampanyanın payına fazla anlam yükleme.

### Bir reklam grubu birkaç sayfaya trafik gönderebilir

Reklamlar kendi nihai URL'lerini taşır ve yeni açılış sayfası yayına girdikten çok sonra eski sayfalar dönüşümde kalabilir. Açılış sayfası performansı hakkında bir sonuca varmadan önce hangi hedeflerin hizmet verdiğini ve trafiğin aralarında nasıl bölündüğünü kontrol et.

### Tarihler tıklama tarihidir

Dönüşümler kaynak tıklamaya geri atfedilir. Bugün kaydedilen bir dönüşüm bir hafta öncesine tarihli görünebilir. Müşteri "bugün bir dönüşüm aldık" der, senin çektiğin veri 11'ini söylerse ikisi de haklıdır. "11'inde tıklandı" de. Havale/EFT veya kapıda ödemede satın almanın sipariş anında mı tahsilatta mı sayıldığı da tarihi kaydırır; bunu `pazarlama:donusum-takibi` ile aynı kararla oku.

### Aynı adlı kampanyalar çoğu zaman deney kollarıdır

Süresi dolmuş deney kolları temel kampanyanın adını devralır ve hiçbir şey göstermezken ETKİN durumda kalabilir. Bir kopya olduğuna inanmadan önce `campaign.experiment_type` ve `campaign.serving_status` alanlarını kontrol et.

### Değişiklik geçmişi kısadır

Google Ads API belgesine göre `change_event` (alan düzeyinde önce ve sonra) yalnız son 30 gün için sorgulanabilir; Google Ads Editor değişiklikleri `change_event` ile alınamaz, bunlar ve ölçüt düzeyindeki değişiklikler için `change_status` kaynağı kullanılır ([Google Ads API: change event](https://developers.google.com/google-ads/api/docs/change-event), İngilizce). Orijinal pakete göre `change_status` 90 gün geriye gider ama yalnız hangi kaynağın değiştiğini söyler, neyin değiştiğini değil. Dört ay önceki bir performans kaymasının kurtarılabilir bir açıklaması olmayabilir; bir açıklama tahmin etmek yerine bunu söyle.

### Hesabı başkaları da değiştiriyor

Müşteri çalışanları, otomatik kurallar, script'ler ve ajanlar değişiklik bırakır. `change_event` içinde `client_type` değişikliği hangi istemcinin yaptığını söyler: `GOOGLE_ADS_WEB_CLIENT` (arayüz), `GOOGLE_ADS_API`, `GOOGLE_ADS_SCRIPTS`, `GOOGLE_ADS_AUTOMATED_RULE`, `GOOGLE_ADS_BULK_UPLOAD`, `GOOGLE_ADS_RECOMMENDATIONS`, `INTERNAL_TOOL` (Google tarafı araçlar) ve listedeki diğerleri. Kimin veya neden yaptığını tahmin etme, istemciyi raporla: bir API değişikliği ajans aracı da olabilir script de. Editor değişiklikleri bu raporda görünmediği için eksik bir düzenleme kimsenin yapmadığı anlamına gelmez. Tek bir kullanıcı altında tekrarlanan bir gün-saat kalıbı bir kişi değil, zamanlanmış bir iştir.

## Pencere resmin tamamı değildir

Bahardan beri çalışan bir kampanyada 30 günlük çekim, daha uzun bir serinin dilimidir. Son EBM ömür boyu EBM'den keskin biçimde ayrılabilir.

- Herhangi bir verimlilik sayısını aktarmadan önce **bir şeyin ne kadar süredir çalıştığını belirle.** Ayrışıyorlarsa hem son dönemi hem ömür boyunu ver.
- **Yapılandırma değişiklikleri arasında birleştirme yapma.** Pencere içinde teklif, kelime, bütçe, reklam veya hedefleme değiştiyse dönem, ortalaması alınmış birkaç deneydir.
- **Yalnız teklif değişiklikleri özel bir durumdur.** Maliyet ve hacim karşılaştırmalarını geçersiz kılar ama niyet ve kitle sorularını okunur bırakır.
- **Öğrenmedeki teklif stratejileri okunamaz.** Öğrenme durumundaki bir stratejide performansı yargılama veya ona göre optimize etme. Doğrulanmış bir arızayı (takip çöktü, yanlış URL) düzeltmek yine de önce gelir.
- **Türkiye'de enflasyon ve kampanya takvimi** pencereyi daha da yanıltır: TL maliyetler aydan aya kendiliğinden artar, Efsane Cuma, 11.11 ve bayram öncesi haftalar talebi ve rekabeti sıçratır. Böyle bir haftayı normal bir haftayla karşılaştırma; geçen yılın aynı dönemine veya oranlara (dönüşüm oranı, ROAS) bak.

## Küçük sayılar

Küçük hesaplardaki yanlış bulguların çoğu, içgörüye benzeyen örneklem büyüklüğü hatalarıdır. Şüphecilik iki yöne de işler: bir tıklamada bir dönüşüm, beş tıklamada sıfır dönüşümün çürüttüğünden fazlasını kanıtlamaz.

N tıklamada sıfır dönüşüm yalnız şu oranlara eşit veya üstündeki dönüşüm oranlarını dışlar (%95 güven):

| Tıklama | Dışlanan dönüşüm oranı ≥ | Ne söyleyebilirsin |
|---|---|---|
| 5 | %45 | Hiçbir şey. Sıfır beklenen sonuçtur |
| 10 | %26 | Hâlâ işe yarar bir şey yok |
| 30 | %10 | Güçlü bir dönüşüm oranından şüphe etmeye başlayabilirsin |
| 50 | %6 | Yüksek niyetli aramada anlamlı |
| 100 | %3 | Başa baş dönüşüm oranı %3'ün üstündeyse düşük performans |

Bir harcamaya israf demeden önce, tutmaya değmesi için hangi oranda dönüşmesi gerektiğini hesapla:

```
başa baş dönüşüm oranı = TBM ÷ hedef EBM
```

Örnek: TBM hedef EBM'nin %4'ü ise başa baş dönüşüm oranı %4'tür; sıfır dönüşümlü bir terime israf diyebilmek için %4 ve üstü dönüşüm oranını dışlayacak kadar tıklama (yaklaşık 75) birikmesi gerekir.

Başa baş dönüşüm oranı o trafik için makul aralığın altındaysa terim başarısız değil, ölçülmemiştir. Sonra mevcut tıklama hacminde okunur bir örneklemin ne kadar süreceğini tahmin et. "Çalışmaya devam etsin" ancak gerçekten bileceğin bir tarihle birlikte dürüst bir cevaptır. Ayda beş tıklamada bazen dürüst cevap, asla bilemeyeceğindir.

## Belgeler bir günü anlatır; hesaplar hareket eder

Denetimler, durum belgeleri ve teklifler yazıldıkları gün doğruydu. İçlerindeki her performans sayısı yeniden çekilene kadar bayattır. En güvenle tekrarlanan iddialar ("sıfır dönüşüm", "boşa harcama", "yanlış niyet") tam da değişenlerdir. İddiayla birlikte tarihi taşı: *2'sindeki denetim itibarıyla.*

## Bulguları ifade etmek

Her iddianın hangisi olduğunu bil:

- **Doğrulanmış:** bu oturumda canlı, filtresiz çekilmiş ve bir toplamla uzlaştırılmış
- **Çıkarım:** doğrulanmış veriden akıl yürütülmüş, yanlış olabilir
- **Bayat:** bir belgeden, önceki bir oturumdan veya müşteriden, tarihi iliştirilmiş

Bayat iddiaları, öyle etiketlenmedikçe müşteriye giden cümlelerin dışında tut.

**Müşteriye bir şey ulaşmadan önceki test: kendi hesap erişimiyle bunu bir dakikada çürütebilir mi?** Aynı raporlara sahipler. Sınırları önce sen söyle (açıklanan tıklama oranı, örneklem büyüklüğü, yapılandırma değişiklikleri). Hiçbir maliyeti yok, zaten bulacaklardı; geri kalanı inandırıcı yapan da budur.

Bir iddia açılış sayfasına dokunuyorsa sayfayı aç. Bir sayfayı URL'sinden, bir durum belgesinden veya müşterinin üzerinde olduğunu söylediğinden nitelendirme. Takvim yerleştirmeleri, WhatsApp ve canlı destek pencereleri JavaScript ile yüklenir ve statik bir çekimde görünmez; orada yokluk kanıt değildir.

Müşteri bir bulguya itiraz ettiğinde ve haklıysa özü açıkça kabul et ve devam et. Üst üste gelen geri çekmeler ilk hatadan daha pahalıya mal olur.

## Doğru gibi görünen sonuçlar

| Kulağa böyle gelir | Genellikle |
|---|---|
| "Bu kampanyanın sıfır dönüşümü var" | Belgenin yazıldığı gün doğruydu |
| "Arama terimleri çöp" | Tıklamaların ancak bir kısmını görüyorsun |
| "O reklam grubu yanlış niyetli" | Adı öyle; kelimeler başka şey söylüyor |
| "Şu terimlere X TL boşa gitti" | Okunur bir örneklem büyüklüğünün altında |
| "Dönüştü, demek terim işe yarıyor" | Bir tıklamada bir dönüşüm gürültüdür |
| "Ağustosta performans düştü" | O ay teklifler üç kez değişti |
| "Trafik yeni sayfaya iniyor" | İki reklam yayında; biri eski sayfayı gösteriyor |
| "Bir demo/satış getirdi" | Bir dönüşüm getirdi; hangi eylem olduğuna bak |
| "Kopya kampanyalar var" | Temel adı taşıyan süresi dolmuş deney kolları |
| "Geçen çeyrek kimse dokunmadı" | Ayrıntılı değişiklik geçmişi yalnız 30 günü kapsıyor |
| "Bu ay EBM yükseldi, kampanya kötüleşti" | TL maliyetler enflasyonla arttı; dönüşüm oranı ve ROAS aynı |
