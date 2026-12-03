# Bütçe Planlama: Pazarlama Bütçesini Belirlemenin Sistemli Yolları

Çoğu pazarlama bütçesinin sorunu, havadan belirlenmesidir: büyümeyi çok kısıtlamayacağı umulan ama müşteri edinme ekonomisine de dayanmayan bir sayı. Sonuçta biri "neden bu sayı?" diye sorduğunda bir cevap olmaz.

İki sistemli yöntem bunu çözer. Her planın 8. bölümünde (Gelir) ve 10. bölümünde (12 aylık görünüm) bunlardan birini (ikisini birden değil) kullan.

Corey Haines'in *Founding Marketing* kitabından alınıp uyarlanmıştır (orijinal pakete göre).

> **Bu dosyadaki TL örnekleri yalnız hesabın nasıl yapıldığını göstermek içindir.** Orijinal paketteki dolar örnekleri aynı oranlarla TL'ye taşındı; gerçek bir işletmenin rakamı değildir. Kendi planında müşterinin verisini kullan, mutlak TL tutarlarına tarih notu ("Aralık 2026 itibarıyla") ve KDV dâhil/hariç bilgisi ekle.

## Türkiye'de önce bilinmesi gerekenler

- **Bütçeyi oranla ifade et.** Enflasyon ortamında "ayda 50.000 TL" birkaç ay içinde anlamını yitirir; "yıllık gelirin %8'i" veya "aylık cironun %6'sı" kendiliğinden güncellenir. Mutlak tutar gerekiyorsa oranın yanında, tarih notuyla ver ve çeyreklik değerlendirmede güncelle.
- **Nominal büyümeyi reel büyümeden ayır.** TL gelir, fiyat artışları yüzünden müşteri sayısı hiç artmadan büyüyebilir. Hedefleri ve sonuçları nominal TL'nin yanında müşteri sayısı, sipariş adedi veya fiyat artışından arındırılmış gelirle de izle. Ayları ve yılları nominal TL ile yan yana karşılaştırıp "büyüdük" deme.
- **CAC da TL'de yükselir.** Reklam açık artırma fiyatları, ajans ve serbest çalışan ücretleri ve araç abonelikleri (çoğu dövizle) zamanla artar. Bütçe hesabında CAC'ı sabit kabul etme; çeyrek başında ölçülen güncel CAC'ı kullan, dövizle ödenen araçları ayrı satırda göster.
- **Vergi ve fatura kalemleri harcamanın parçasıdır.** Reklam faturalarına eklenen vergiler, ödeme kuruluşu ve pazaryeri komisyonları kanal kârlılığını değiştirir. Reklam faturasındaki vergi kalemleri için `pazarlama:reklam-yonetimi` ("Bütçe, para birimi, fatura ve vergi" bölümü); pazaryeri satışında vergi kesintisi için `pazarlama:pazarlama-mevzuati` (bkz. `references/pazaryeri-ve-vergi.md`); KDV oranları, dijital hizmet vergisi, e-Fatura ve e-Arşiv geçişi, yurt dışındaki reklam platformlarından gelen faturaların KDV'si ve reklam giderlerinin gider yazılması için aynı skill'deki `references/pazaryeri-ve-vergi.md` bölüm 8-12; çifte vergilendirme anlaşmalarının etkisi gibi hâlâ doğrulanmamış konular için `references/teyit-gerekenler.md` ("Pazarlama bütçesinde vergi kalemleri"). Gider yazımı ve beyan muhasebecinin işidir. Hukuki ve mali tavsiye değildir.
- **E-ticarette gelir yerine katkı payı.** Pazaryeri ve kendi sitesinde satan bir işletmede bütçeyi ciroya değil, komisyon, kargo, iade payı ve ödeme komisyonu düşüldükten sonraki katkı payına göre de kontrol et. Ciroya göre makul görünen bir bütçe, düşük marjlı kategoride zarar ettirebilir.

## 1. yöntem: Gelire dayalı (yıllık gelirin %5-40'ı)

Bant orijinal pakete göredir; Türkiye için doğrulanmış bir kıyas değildir.

**Yön:** bütçe → gelir hedefi.

Şirketin pazarlamaya rahatça ayırabileceği tutardan başlarsın, sonra bu harcamanın makul olarak ne kadar gelir üretebileceğini tahmin edersin.

### Aralıklar

| Duruş | Yıllık gelire oranı | Ne zaman kullanılır |
|---|---|---|
| **Temkinli (kârı korumak)** | %5 | Kâr dağıtımına odaklanan yerleşik işletme; kendi kaynağıyla büyüyen şirket; kurucunun kendi sattığı müşteri tabanı |
| **Standart büyüme** | %15-25 | Tohum ile A serisi arasındaki sağlıklı SaaS şirketlerinin çoğu |
| **Atak büyüme (toplanan sermayeyi kullanmak)** | %40'a kadar | Yeni kapanmış bir yatırım turu, hızlı harcama görevi, yönetim kurulunun nakit yakmayı kabul etmesi |

Orijinal pakete göre halka açık SaaS şirketleri satış ve pazarlama harcamasını sık sık gelirin %20'si ile %55'i arasında raporlar; pakette global örnek olarak Zoom'un yıllar içinde bu aralıkta harcadığı anılır.

Kendi kaynağıyla büyüyen Türk KOBİ'lerinin ve e-ticaret satıcılarının çoğu bu tablonun alt ucundadır. Oranı seçerken yukarıdaki katkı payı notunu hesaba kat.

### Hesap (temkinli örnek)

Örnek: yıllık tekrarlayan geliri (ARR) 10.000.000 TL olan bir abonelik işletmesi, %5 pay:

- Yıllık pazarlama bütçesi: **500.000 TL**
- Harmanlanmış CAC 1.000 TL → **500 yeni müşteri** edinilebilir
- ARPC aylık 500 TL → ARR'ye **3.000.000 TL** eklenir
- Hem başlangıç tabanı hem yeni edinilenler için %85 gelir elde tutma, genişleme veya yeniden kazanım yok varsayılsın. Bu, ölçülmüş bir tahmin değil, örnek bir varsayımdır.
- Elde tutulan başlangıç ARR'si: %85 × 10.000.000 TL = **8.500.000 TL**
- Elde tutulan yeni müşteri ARR'si: %85 × 3.000.000 TL = **2.550.000 TL**
- Net değişim: 2.550.000 TL − başlangıç tabanından kaybedilen 1.500.000 TL = **+1.050.000 TL ARR**
- Bu varsayımlarla yıl sonu hedefi: **11.050.000 TL ARR**

### Hesap (atak örnek)

Aynı işletme, %40 pay:

- Yıllık pazarlama bütçesi: **4.000.000 TL**
- Harmanlanmış CAC 1.000 TL → **4.000 yeni müşteri**
- ARPC aylık 500 TL → ARR'ye **24.000.000 TL** eklenir
- Aynı %85 gelir elde tutma varsayımıyla: 8.500.000 TL elde tutulan başlangıç ARR'si + 20.400.000 TL elde tutulan yeni müşteri ARR'si = **28.900.000 TL yıl sonu ARR**. 34.000.000 TL'ye ancak iki grupta da hiç gelir kaybı olmazsa ulaşılır.

Bu örneklerde fiyat artışı yoktur. Yıl içinde fiyat artışı planlanıyorsa onu ayrı bir satırda göster; müşteri kazanımından gelen büyümeyle karıştırma.

### Bu yöntemin çalışması için iki şart

1. **Harmanlanmış CAC'ını bil** (aşağıda "CAC hesabı")
2. **Oranı gerçek hedefinle eşleştir.** %5 ayırırken yönetim kuruluna geliri üçe katlamayı beklediğini söyleyen kurucu, birbiriyle bağdaşmayan iki sinyal veriyor demektir.

## 2. yöntem: Hedefe dayalı (gelir hedefinden geriye hesap)

**Yön:** gelir hedefi → bütçe.

Gelir hedefinden başlarsın, birim ekonomisi üzerinden geriye giderek hedefe ulaşmak için gereken bütçeyi bulursun. En uygun olduğu durumlar:

- Yeni kurulan şirketler (geçmiş CAC verisi yok, ilk ilkelerden hesap)
- Dışarıdan yatırım almayı bekleyen şirketler (istenen tutarı savunmak gerekir)
- Gelire dayalı finansman kullanan şirketler (orijinal paket ABD'deki örnek servisleri anar)

### Formül

```
Gereken elde tutulmuş yeni müşteri ARR'si = max(0, Hedef yıl sonu ARR − Elde tutulan başlangıç tabanı ARR'si)
Elde tutulan başlangıç tabanı ARR'si = Başlangıç ARR'si × Mevcut tabanın net gelir elde tutma oranı
Yeni müşteri = yukarı_yuvarla(Gereken elde tutulmuş yeni müşteri ARR'si / (ARPC × 12 × Yeni grubun elde tutma oranı))
Edinme bütçesi = Yeni müşteri × CAC
```

ARR köprüsünü kurarken müşteri sayısıyla değil gelirle elde tutmayı kullan; müşteri değerlerinin eşit olduğu açıkça varsayılmadıkça müşteri (logo) elde tutması kullanılmaz. Mevcut tabanın net gelir elde tutma oranı genişleme ve daralmayı içerebilir; bunları ikinci kez ekleme. Yeni grubun elde tutma oranı, edinmenin zamanlamasını ve yıl sonuna kadar kalan süreyi yansıtmalı; otomatik olarak tam yıllık oran alınmaz. Elde tutulan taban hedefi zaten karşılıyorsa formüle göre ek edinme gerekmez. MRR/ARR hareket tanımları yeni iş, genişleme, daralma ve iptali ayırır ([ChartMogul: MRR hareketleri](https://help.chartmogul.com/article/158-chart-mrr-movements), İngilizce).

### Hesap örneği: 10.000.000 TL ARR → 20.000.000 TL ARR

Örnek varsayımlar: aylık ARPC 500 TL, CAC 1.000 TL, mevcut tabanda %85 gelir elde tutma ve yeni edinmelerde örnek olarak %85 elde tutma. Genişleme veya yeniden kazanım yok, fiyat artışı yok.

1. adım: Başlangıç tabanını elde tut
10.000.000 TL × 0,85 = **8.500.000 TL elde tutulan başlangıç ARR'si**

2. adım: Gereken elde tutulmuş yeni müşteri ARR'si
20.000.000 TL − 8.500.000 TL = **11.500.000 TL**. Edinmeler, 10.000.000 TL'lik net artışı sağlamanın yanında tabandan kaybedilen 1.500.000 TL'yi de yerine koymalı.

3. adım: Edinilen müşteri başına elde tutulan yıl sonu ARR'si
500 TL × 12 × 0,85 = **5.100 TL**

4. adım: Müşteri sayısı ve edinme bütçesi
yukarı_yuvarla(11.500.000 TL / 5.100 TL) = **2.255 yeni müşteri**
2.255 × 1.000 TL = aşağıdaki pay eklenmeden önce **2.255.000 TL edinme bütçesi**.

Sağlama: 8.500.000 TL + 2.255 × 5.100 TL = **20.000.500 TL yıl sonu ARR**. Yalnız 10.000.000 TL'lik net artış için bütçe ayırmak hedefi kaçırır, çünkü mevcut müşterilerden gelen kaybı görmezden gelir.

Biri bütçeye nasıl ulaştığını sorduğunda dört adımı birlikte yürü. Savunulabilir bir hesaptır.

### Neden daha basit bir formül değil

Dört adım hedefi önce ayakta kalan tabanla uzlaştırır, sonra kalan ARR açığını elde tutulan yeni müşterilere ve edinme maliyetine çevirir. Mevcut taban ile yeni grubun elde tutmasını ayrı tut ki yerine konacak gelir ne atlansın ne iki kez sayılsın.

### Zorunlu pay

**Formül çıktısının üstüne her zaman %10-20 "deneme bütçesi" ekle.** Ana bağımlılık CAC'tır; CAC tahminden %50 yüksek gelirse zincirleme etkisi gelir hedefinin kaçmasıdır. CAC'ı yüksek tahmin etmek, düşük tahmin etmekten çok daha ucuzdur. Yukarıdaki örnekte pay eklenince edinme bütçesi yaklaşık 2.480.500 TL (%10) ile 2.706.000 TL (%20) arasına çıkar.

Deneme bütçesi, bugünkü kanal düzleşmeden önce bir sonraki kanalı bulacak denemeleri de finanse eder ([buyume-oruntuleri.md](buyume-oruntuleri.md) → "Kanal S-eğrileri").

## Girişim sermayesi büyüme yolu (3-3-2-2-2 kuralı)

Orijinal pakete göre, yaklaşık 1 milyon dolar ARR'yi geçmiş ve A serisi yatırım almış bir şirketten girişim sermayedarlarının örtük beklentisi şudur (global ölçüt):

| Yıl | ARR çarpanı | Başlangıca göre birikimli ARR |
|---|---|---|
| 0. yıl | — | 1× |
| +1. yıl | 3× | 3× |
| +2. yıl | 3× | 9× |
| +3. yıl | 2× | 18× |
| +4. yıl | 2× | 36× |
| +5. yıl | 2× | 72× |
| +6. yıl | 2× | 144× |
| +7. yıl | 2× | 288× |

3-3-2-2-2 kuralı budur. İşe yaradığı durumlar:

- Planın 12 ve 36 aylık kilometre taşlarını girişim sermayesi beklentilerine eşlemesi gerekiyorsa
- Kurucu yatırım turunun ortasındaysa ve yönetim kurulunun bir sonraki tura giden makul yolu görmesi gerekiyorsa
- 10. bölümün (12 aylık görünüm) yalnız iç hırsa değil, sektör ölçütüne bağlanması gerekiyorsa

Çoğu şirket bunu tutturamaz. Sorun değil. Ölçütü bilmek, ekibe ona uymak ya da bilerek uymamak için savunulabilir bir gerekçe verir. Kendi kaynağıyla büyüyen veya kârlılık odaklı şirketlerde bu kural uygulanmaz. TL gelirle çalışan bir şirkette çarpanlar enflasyondan arındırılmış büyümeye uygulanır; nominal TL büyümesi bu çarpanları kolayca "tutturuyor" gibi gösterebilir.

## CAC hesabı (yalnız reklam değil, harmanlanmış)

Geçmiş CAC yoksa bir başlangıç değeri kullan: **en küçük ücretli paketin bir yıllık geliri.** Bütçeyi harca, gerçek CAC verisini topla ve bir sonraki planlama döneminde başlangıç değerini ölçülen sayıyla değiştir. E-ticarette başlangıç değeri olarak ilk siparişin katkı payı kullanılabilir; ilk siparişte zararına müşteri ediniliyorsa bu, tekrar satın alma oranı bilinene kadar açık karar olarak işaretlenir.

Yerleşik bir CAC hesabında **CAC harmanlanmış olmalıdır.** Dâhil et:

- Pazarlama maaşları (yalnız net ücret değil, işverene toplam maliyet)
- Reklam harcaması (faturaya eklenen vergi kalemleriyle)
- Pazarlama teknolojisi yığınının maliyeti
- İçerik üretim maliyeti (yazar, tasarımcı, video editörü)
- Ajans ve serbest çalışan ücretleri
- Giden erişim yapılıyorsa satış geliştirme (SDR/BDR) maaşları
- Araçlar (CRM, pazarlama otomasyonu, analitik)
- Pazaryeri reklamları ve kampanya katılım giderleri (pazaryerinde satılıyorsa)
- Etkileyici ve içerik üreticisi ödemeleri, ürün gönderimleri

Sonra dönem içinde edinilen yeni müşteri sayısına böl. İki bütçe yönteminde de kullanılacak sayı bu harmanlanmış sayıdır.

Kaçınılacak hata, CAC'ı yalnız reklam harcamasından hesaplamaktır. "Reklam vermeyen" bir şirketin de CAC'ı vardır; yalnız içerik ekibinde, kurucunun zamanında, SEO serbest çalışanında, fuar standında gizlidir.

## Tahminlerde gerçeklik payı

Bu çerçeve bir bütçe ve bir gelir hedefi türetir; kuruşuna kadar doğru, ay ay 12 aylık bir tahmin üretmez.

**Halka açık şirketler dışında bütün tahminler bilgiye dayalı tahminlerdir.** Orijinal pakete göre çok büyük ölçeğe ulaşmamış girişimler tahminleri aylık olarak güvenilir biçimde tutturamaz. Plandaki dürüst çerçeve:

- Yıllık hedef savunulabilir bir gidiş yönüdür
- Bütçe, hedefi makul kılan kaynak taahhüdüdür
- 90 günlük yol haritası (9. bölüm) şimdi uygulanabilecek olandır
- Aydan aya sapma beklenir; plan çeyreklik değerlendirmede ayarlanır

Uygulanabilir olan: bütçenin nasıl harcanacağı, hangi somut hamlelerin uygulanacağı, gerçek veri gelince neyin ayarlanacağı.

Uygulanabilir olmayan: trafiği, satış hattını, elde tutma eğrilerini, dönüşüm oranlarını ve kanal karışımını virgülden sonrasına kadar tahmin etmeye çalışıp bu tahminin tutmasını beklemek. Tahmini aşırı mühendisleştiren kurucular plan dönemini uygulamak yerine sapmaları açıklamakla geçirir. Yüksek enflasyonda bu daha da belirgindir: TL tahminleri birkaç ay içinde anlamını yitirir.

**Plan için kural:** Bütçe sayısı dürüsttür. Yıllık hedef dürüsttür. Ay ay projeksiyon örnek niteliğindedir.

## Plana nasıl akar

| Bölüm | Ne yazılır |
|---|---|
| **3 (Mevcut durum)** | Kalem kalem (reklam, araçlar, içerik, personel, ajans ve danışmanlar) bugünkü aylık pazarlama harcaması. Bugünkü harcamanın yıllık gelire oranını hesapla. |
| **8 (Gelir)** | Hangi bütçe yöntemi kullanılıyorsa onu besleyen birim ekonomisi tablosu (CAC, ARPC, iptal; e-ticarette AOV, sıklık, katkı payı). |
| **10 (12 aylık görünüm)** | 12 aylık bütçeyi ve ondan çıkan gelir hedefini türetmek için 1. veya 2. yöntemi uygula. A serisi ve sonrası, girişim sermayeli şirketlerde 3-3-2-2-2 kuralına göre konumla. Nominal ve reel hedefi ayrı yaz. |
| **11 (Operasyon yığını)** | Bütçenin AARRR aşamalarına dağılımını göster: Edinme'ye, Aktivasyon'a vb. yüzde kaç. Operasyon yığını eşlemesi, bir sonraki finansman kademesi açıldığında hangi kalemlerin büyüyeceğini belirler. |
| **13 (Açık kararlar)** | CAC bilinmiyorsa veya tartışmalıysa en yüksek etkili açık karar olarak işaretle; diğer her sayı ona bağlıdır. |

## Hangi yöntem ne zaman

- **1. yöntem (gelire dayalı):** Şirketin geçmiş CAC verisi, belirgin bir kâr veya nakit yakma duruşu varsa ve soru "bu duruşla makul hedef ne?" ise.
- **2. yöntem (hedefe dayalı):** Şirketin belirli bir hedefi varsa (yönetim kurulu talebi, yatırımcı kilometre taşı, yatırım turu hedefi) ve soru "buna ulaşmak için hangi bütçe gerekiyor?" ise.

Tohum ile A serisi arasındaki planların çoğunda 2. yöntem daha kullanışlıdır; hedefin gerçekten finanse edilip edilmediği konuşmasını zorlar.
