# SaaS ve Uygulama Teklifleri: İndirim Tuzağı ve Örnekler

Teklif kitaplığının geri kalanı hizmet, kurs ve koçluğa yaslanır. Bu dosya SaaS ve mobil uygulama durumunu ele alır: müşteri kazanmak için indirim neden yanlış kaldıraçtır ve bir yazılım işinde riski tersine çeviren, bonus yığan ve dürüst kıtlık kuran dört örnek teklif.

[teklif-bicimleri.md](teklif-bicimleri.md) içindeki "Self-servis SaaS" ve "Mobil uygulama" bölümleriyle birlikte oku. Fiyat düzeyi ve paket yapısında asıl işi `pazarlama:fiyatlandirma` görür; bu dosya fiyatın *etrafına* kurulan teklifi anlatır.

---

## İndirim tuzağı

Bir SaaS veya uygulama dönüştürmediğinde ilk refleks fiyatı kırmaktır: lansman kuponu, "ilk 3 ay %50 indirim", kalıcı olarak daha ucuz bir kademe. En sık başvurulan kaldıraçtır ve en kötülerinden biridir.

**Teklif indirimi yener.** İndirim fiyatı düşürür. Teklif değeri yükseltir: garanti, senin yerine yapılan veri taşıma, geçiş maliyetini ortadan kaldıran bir bonus. Müşteri için net fiyat aynı olabilir; ama biri müşteriyi ucuz beklemeye, diğeri değerli beklemeye alıştırır.

### Veri

Orijinal paket, **indirim isteyerek gelen müşterinin tam fiyattan gelen müşteriye göre kabaca iki kat daha sık ayrıldığını** aktarır. Bu oranı kendi verinle kontrol et; yön ise sezgiseldir: pazarlıkla gelen müşteri bir şey söylüyor, onu satın almaya iten değer değil fiyattı. Daha ucuz bir seçenek çıktığında ya da yenileme tam fiyata geldiğinde ayrılır. Hiç senin olmamış bir müşteriyi satın almışsındır.

Bu etki birikir. Müşteri kazanmak için indirim ayrıca:

- **Ürünü ucuz diye konumlar**: sonradan fiyatı yükseltmek abone kaybı sıçraması olmadan zorlaşır. Türkiye'de enflasyon nedeniyle fiyatı düzenli güncellemen gerektiği için bu bedel daha ağırdır.
- **Yanlış ideal müşteri profilini (ICP) çeker**: değer arayanları değil, fiyat avcılarını
- **Pazarı beklemeye alıştırır**: müşteri her zaman bir kampanya geleceğini öğrenir, tam fiyat hiç ödemez
- **Kampanya yorgunluğunun yanına düşer**: yüzlerce "%50 indirim" bandı görmüş müşteri seninkinde aciliyet hissetmez

### Kural

**Müşteri kazanmak için asla indirim yapma.** İndirimi yalnız mekaniğin gerçekten senin lehine çalıştığı iki anda yap:

| Ne zaman | Neden işe yarar |
|---|---|
| **Üst pakete geçiş / çapraz satış** | Müşteri ürüne zaten değer veriyor. Üst kademeye geçmek veya ek ürün almak için indirim bir yabancıyı satın almak yerine bağlılığı ödüllendirir. |
| **Sezon anları** | Efsane Cuma / Black Friday, 11.11, yılbaşı, yıllık plan kampanyası: gerçek, tarihli, herkese açık bir pencere. Kılık değiştirmiş kalıcı bir fiyat indirimi değil. |

Sezon indiriminde de üstü çizili önceki fiyat, kampanya tarihleri ve "…'e varan" ifadeleri mevzuata tabidir (`pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`; hukuki tavsiye değildir).

Geri kalan her şey indirim değil **teklif**tir. Dönüşüm huninin tepesinde takılıyorsa riski tersine çevir ve değeri yığ; fiyatı kırma. Aşağıdaki dört örneğe bak.

### Enflasyonda indirim yerine fiyat kilidi

Türkiye'de indirimin dürüst ve güçlü bir alternatifi vardır: **fiyat kilidi.** "Bugün yıllık plana geçen, yıl boyunca bu fiyatı öder" veya "mevcut aboneler bir sonraki fiyat güncellemesinden [süre] boyunca etkilenmez". Bu bir indirim değildir; müşteriye enflasyona karşı öngörülebilirlik satar. Yalnız fiyat güncellemesi gerçekten planlıysa kullan. Yenileme ve fiyat değişikliğinin bildirimi için `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` (hukuki tavsiye değildir); güncellemenin kendisi için `pazarlama:fiyatlandirma`.

---

## Dört örnek SaaS ve uygulama teklifi

Her biri, bir yazılım fiyatını kupon yerine gerçek bir teklifle nasıl saracağını gösterir: risk tersine çevirme, geçiş maliyetini öldüren bir bonus ve dürüst kıtlık. Örnekler adsız senaryolardır; fiyatlar ürünün kendi aylık veya yıllık fiyatına göre oranlanmıştır.

### 1. B2B analitik SaaS: sabit ücretli pilot

**İş:** KOBİ ve orta ölçekli e-ticaret şirketlerine satılan müşteri analitiği aracı. Self-servis, ama alıcılar kendi verilerinde değer görmeden yıllık sözleşme imzalamakta tereddüt ediyor.

**İndirim yerine teklif:**

| Parça | Ne |
|---|---|
| **Ana teslimat** | **Sabit ücretli 30 günlük pilot** (yıllık planın küçük bir kesri): demo verisiyle değil, müşterinin gerçek verisiyle çalışan tam ürün |
| **Risk tersine çevirme** | "Pilot, ekibinin harekete geçtiği tek bir içgörü bile çıkarmazsa pilot ücreti iade edilir; yıllık plana geçersen pilot ücreti yıllık bedelden düşülür." |
| **Bonus** | Senin yerine yapılan kurulum görüşmesi (kaynakları bağlama, ilk rapor): değer görme süresi haftalar değil günler |
| **Kıtlık** | Gerçek kapasite: "Her pilota kurulum görüşmesi yapabilmek için ayda 6 pilot alıyoruz." Sahte bir sayaç değil. |

**Neden indirimi yener:** Pilot, değer arayanları süzen, ücretli ve düşük riskli bir *evet*tir. Pilot ücreti bir fiyat indirimi değil, yıllık plana mahsup edilen bir bedeldir; böylece bir sonraki adım pazarlık değil, tam fiyatlı yıllık plandır.

### 2. E-ticaret satıcısı araç seti: sezon başı paketi

**İş:** Stok, kargo entegrasyonu ve ön muhasebe modüllerinden oluşan, e-ticaret satıcılarına yönelik bir SaaS. Tek tek modüller tek başına fena dönüştürmüyor ama müşteriyi elde tutan şey modüllerin birlikte kullanımı.

**İndirim yerine teklif:**

| Parça | Ne |
|---|---|
| **Ana teslimat** | Yalnız birlikte işe yarayan üç modülün **paketi**: stok + kargo entegrasyonu + ön muhasebe |
| **Risk tersine çevirme** | "Kampanya döneminde gerçek siparişlerinle kullan; mevcut iş akışından daha az zaman almıyorsa ilk ay ücretini iade ediyoruz." |
| **Bonus** | Kasım kampanya dönemi için hazırlık görüşmesi ve hazır kampanya ayar şablonları, böylece paket ilk günden sonuç üretir |
| **Kıtlık** | Sezonluk: paket fiyatı **kampanya sezonu öncesine** göre kurulmuş; sezon başladıktan sonra modüller tek tek fiyatlarına döner (tarihler duyuruda açıkça yazılır) |

**Neden indirimi yener:** Paket tek bir modülün fiyatını düşürmek yerine algılanan değeri artırır (üç araç, tek karar). Kampanya sezonu öncesi *gerçek* bir sezon kıtlığıdır; izin verilen bir indirim anıdır, kalıcı bir fiyat kırma değil.

### 3. Online kurs platformu: lansman hızlandırıcı

**İş:** Eğitmenlerin kendi kurslarını sattığı bir kurs platformu (SaaS). Abonelik ucuz; değer (ve geçiş maliyeti) bir kursun gerçekten yayına çıkmasında.

**İndirim yerine teklif:**

| Parça | Ne |
|---|---|
| **Ana teslimat** | **"Lansman Hızlandırıcı"**: platform aboneliği **artı** müşterinin ilk kursunu yayına çıkarmak için 6 haftalık yapılandırılmış program; fiyatı aboneliğin çok üstünde |
| **Risk tersine çevirme** | Sonuç garantisi: "Kursunu 6 haftada yayına çıkar ya da çıkana kadar seninle ücretsiz çalışmaya devam edelim." Haftalık görevleri tamamlama koşuluna bağlı. |
| **Bonus** | Lansman e-postası şablonları, fiyat sayfası incelemesi ve dönem topluluğu: eğitmenlerin takıldığı parçalar |
| **Kıtlık** | Dönem bazlı: hızlandırıcı belli bir tarihte başlar, kontenjan sınırlı, sonraki dönem daha sonra |

**Neden indirimi yener:** Hızlandırıcı *sonucu* (yayında bir kurs) ham aboneliğin çok üstünde bir fiyata satar: indirimin tam tersi. Garanti gerçek korkuyu ("ödeyeceğim ve hiç yayına çıkamayacağım") ortadan kaldırır, dönem kontenjanı dürüst kıtlıktır.

### 4. E-posta ve SMS pazarlama aracı: "Zahmetsiz Geçiş"

**İş:** E-posta ve SMS pazarlama platformu (SaaS). Engel fiyat değil; listeyi, akışları ve otomasyonları mevcut araçtan taşıma korkusu.

**İndirim yerine teklif:**

| Parça | Ne |
|---|---|
| **Ana teslimat** | Ücretli bir **"Zahmetsiz Geçiş"** hizmeti: liste, formlar, akışlar ve otomasyonların senin yerine taşınması |
| **Risk tersine çevirme** | "Geçişin 10 iş günü içinde canlıya alınıp doğrulanmazsa geçiş hizmeti ücretsiz." Garanti asıl itiraza, *geçiş maliyetine* dayanıyor. |
| **Bonus** | Teslim edilebilirlik denetimi ve yeniden ısınma planı, böylece geçiş açılma oranlarını çökertmez; ayrıca ileti onay kayıtlarının (İYS) eksiksiz taşındığının kontrolü |
| **Kıtlık** | Gerçek kapasite: geçiş ekibi ayda belli sayıda işi kaldırabiliyor; kuyruk dolunca teklif kapanıyor |

**Neden indirimi yener:** SaaS değişimindeki asıl engel fiyat değil, çaba ve risktir. İndirim taşıma korkusuna hiçbir şey yapmaz; geçiş maliyetini garanti eden, senin yerine yapılan bir teklif onu ortadan kaldırır. Müşteri başta *daha fazla* öder ve *daha az* ayrılır, çünkü bağlanmış, değer arayan bir müşteridir. Türkiye'de taşınan listenin ticari ileti onayları da teklifin parçasıdır: onay kaydı olmayan alıcıya kampanya iletisi gönderilemez (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`; hukuki tavsiye değildir).

---

## Dört örnekteki ortak desen

| Teklif | Fiyat | Risk tersine çevirme neye dayanıyor | Kıtlık türü |
|---|---|---|---|
| Analitik pilotu | Yıllık planın küçük bir kesri, mahsup edilir | Harekete geçirilebilir bir içgörü çıkıp çıkmadığına | Kapasite (kurulum görüşmeleri) |
| Satıcı araç seti paketi | Modüllerin toplamından düşük, sezon öncesine özel | Mevcut iş akışından hızlı olup olmadığına | Sezon (kampanya dönemi öncesi) |
| Kurs platformu hızlandırıcısı | Aboneliğin çok üstünde | Kursun gerçekten yayına çıkıp çıkmadığına | Dönem (başlangıç tarihi + kontenjan) |
| Zahmetsiz Geçiş | Ayrı ücretli hizmet | Geçişin söz verilen sürede canlıya alınıp alınmadığına | Kapasite (geçiş ekibi kuyruğu) |

Burada *olmayana* dikkat et: kupon yok, "%X indirim" yok, üstü çizili fiyat yok. Her biri değeri yükseltiyor ve gerçek riski tersine çeviriyor; kıtlık ya kapasite, ya dönem, ya da gerçek bir sezon penceresi. Asla sahte bir sayaç değil.

---

## Mobil uygulamada aynı mantık

Uygulama içi satın almada teklifin çerçevesini mağaza belirler (deneme, tanıtım fiyatı, promosyon kodu, iade akışı); mağazanın sunmadığı bir ödeme veya iade sözünü verme. Bu sınır içinde de indirim yerine teklif kurulabilir:

- **Sonuç etrafında yıllık plan**: "Yıllık plan + kişisel 12 haftalık program" (fitness, dil, meditasyon uygulamaları). Yıllık planın değeri indirimle değil, programla anlatılır.
- **Sezon anı**: yılbaşı hedefleri, yaz öncesi, okul açılışı gibi gerçek dönemlerde tarihli bir tanıtım fiyatı. Kalıcı "ilk ay bedava" bandı değil.
- **Ayrılan kullanıcıya geri kazanma**: iptal anında veya sonrasında tek seferlik, mevcut kullanıcıyı ödüllendiren bir teklif. Bu "mevcut müşteriye indirim" kuralına uyar. Ayrıntı için `pazarlama:abone-kaybi`.
- **Ödeme duvarında**: teklifin ekranda nasıl sunulacağı, deneme hatırlatması ve kademe karşılaştırması için `pazarlama:odeme-duvari`.

---

**SaaS ve uygulama için ana çıkarım:** Dönüşüm takıldığında refleksin indirim olacak. Bunun yerine teklifi kur. İndirimi yalnız mevcut müşteriyi ödüllendirmek (üst pakete geçiş, çapraz satış) ya da gerçek bir sezon penceresi için yap; birazdan çok daha sık ayrıldığını izleyeceğin bir yabancıyı kazanmak için asla.
