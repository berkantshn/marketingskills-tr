# Geri Ödeme Süresiyle Bütçeleme

Her kanal kararından önceki kapı: **bu kanalı karşılayabilir miyim?** Reklam **belirlenebilir** olmalı: içeri 1 TL girer, adını koyabildiğin bir süre içinde 1 TL'den fazlası çıkar. Geri ödeme süresi (payback period) o süreyi belirlemenin yoludur.

## Önce LTV:CAC'yi bırak

Orijinal paketin tezi: **LTV:CAC (yaşam boyu değer / müşteri edinme maliyeti) işe yaramaz, çoğu zaman zararlı bir metriktir.** Titiz görünür, çoğu zaman yanıltır. Dört kusur:

1. **Bütün müşterilerin ayrılacağını varsayar.** LTV her hesaba er geç bir ölüm yazar. En iyi müşterilerin ayrılmaz, büyür. Herkesin ölüm ilanını önceden yazan bir metrik gerçek tabanını ucuz gösterir.
2. **Ayrılmanın eşit zamanlı olduğunu varsayar.** Değildir. Orijinal paketin aktardığı Baremetrics verisine göre **ayrılmanın en çok ilk 3 ayda** yaşandığı görülüyor; düz değil, başa yığılmış. Karma LTV bu sıçramayı düz bir ortalamaya yayar ve gerçek riski (ve gerçek geri ödeme hesabını) gizler. Türkiye'de kendi kohort verinle kontrol et (`pazarlama:abone-kaybi`).
3. **Paket bazındaki farkı karma ARPU (kullanıcı başı ortalama gelir) altında gizler.** Aylık 90 TL'lik paket ile 9.990 TL'lik paket, ikisini de anlatmayan tek bir sayıda ortalanır. 90 TL'lik alıcıda işe yarayan kanal, kreatif ve geri ödeme 9.990 TL'lik alıcınınkine hiç benzemez, ama karma LTV:CAC "3:1, iyiyiz" der ve yanlış şeyi ölçeklersin.
4. **Gelirdeki gecikmeyi yok sayar.** Ücretsiz denemeler, ücretsiz paketler, uzun satış döngüleri ve havale/vadeli ödeme, paranın CAC harcandıktan haftalar veya aylar sonra gelmesi demektir. LTV:CAC edinmeyi ve geliri eş zamanlı sayar. Değiller. Aradaki boşluk, şirketlerin nakdinin bittiği yerdir.

"Sağlıklı" bir 3:1 LTV:CAC, seni batıracak bir kanalın üstünde durabilir; çünkü oran asla *nakdin ne zaman döndüğünü* sormaz.

## Yerine: geri ödeme süresi

**Yalnız gelire dayalı oran = CAC / aylık ARPU.** Edinme maliyetinin geri kazanılması için **brüt marjlı geri ödeme = CAC / (aylık ARPU × brüt marj)** kullan; brüt marj kesir olarak. Yalnız gelire dayalı oran %100 brüt marj varsayar, hizmet maliyetlerini dışarıda bırakır. Tanım için: [ChartMogul: CAC payback](https://chartmogul.com/saas-metrics/cac-payback/) (İngilizce).

**Türkiye'de ARPU'yu net al:** KDV hariç, ödeme kuruluşu komisyonu (iyzico, PayTR), taksit komisyonu ve uygulama içi satın almada App Store / Google Play payı düşülmüş tutar. Brüt KDV dâhil fiyatla hesaplanan geri ödeme olduğundan kısa görünür. Fiyat ve paket yapısı: `pazarlama:fiyatlandirma`.

Sadeleştirilmiş oran **ay** cinsindendir ve ayrılma veya tahsilat gecikmesi olmadan sabit aylık brüt kâr varsayar. **3-12 aylık hedef bir planlama referansıdır.** Hedefi nakit pistine (runway), marjlara ve kohort geri kazanımına göre seç; tek başına daha kısa veya uzun bir oran harcamayı değiştirmeyi haklı çıkarmaz.

Kohort ve paket bazında (karma değil) olduğu için LTV:CAC'nin gizlediğini tam olarak açığa çıkarır.

### Çalışılmış örnek: aynı CAC, çok farklı geri ödeme

Bir kanalın **müşteri başına 3.000 TL**'ye mal olduğunu varsay (CAC = 3.000 TL; temsilî tutarlar, Kasım 2026 itibarıyla). Aşağıdaki tablo hizmet maliyetleri ve ayrılmadan önce, yalnız gelire dayalıdır; bir karşılaştırmadır, ölçekleme izni değil:

| Paket | Aylık net ARPU | Yalnız gelire dayalı oran = CAC / ARPU | Hüküm |
|------|---------------|----------------------|---------|
| Başlangıç | 90 TL | 3.000 / 90 = **33,3 ay** | Bu paket için ücretli edinmeyi finanse etme. Maliyet ve ayrılmadan önce 33,3 ay; marj eklenince daha uzun. |
| Profesyonel | 990 TL | 3.000 / 990 = **3,0 ay** | Önce marjı kontrol et. %80 brüt marjda 3,8 ay; %20'de 15,2 ay, ki ölçeklemek için fazla yavaş. |
| Kurumsal | 9.990 TL | 3.000 / 9.990 = **0,3 ay** | Nakdin gerçekte ne zaman tahsil edildiğini doğruladıktan sonra ölçekle (yıllık fatura, vadeli ödeme). |

Aynı CAC aynı karşılanabilirlik demek değildir. %20 brüt marjda 990 TL'lik paket, 3,0 aylık yalnız gelire dayalı oranına rağmen ayrılmadan önce bile 3.000 / (990 × 0,20) = **15,2 ay** sürer. Paketleri ayrı karşılaştır ve harcamayı onaylamadan önce hizmet maliyetlerini doğrula.

E-ticaret için aynı mantık: CAC'yi ilk siparişin brüt kârıyla (ürün maliyeti, kargo, komisyon, iade payı düşülmüş) ve tekrar satın alma eğrisiyle karşılaştır. İlk sipariş CAC'yi karşılamıyorsa kanal, ikinci ve üçüncü siparişin ne zaman geldiğine bağlıdır.

Pratik hamle: geri kazanımı ölçülmüş marj, elde tutma ve nakit zamanlamasına göre **paket (veya kohort) bazında** hesapla. 3-12 aylık hedefi evrensel bir onay kuralı olarak değil, pistle karşılaştırılacak bir planlama varsayımı olarak kullan.

## Kohort geri kazanımı: ayrılmanın ne zaman olduğunu hesaba kat

`CAC / (ARPU × yıllık elde tutma)` iskontolu geri ödeme değildir. Tek bir yıl sonu elde tutma yüzdesi aylık geri kazanım yolunu belirleyemez. Paranın zaman değeri için açık bir iskonto oranı gerekir; elde tutma müşterinin hayatta kalmasını anlatır. Türkiye'de yüksek enflasyon döneminde bugünkü 1 TL'nin bir yıl sonraki 1 TL'den değerli olduğunu ayrıca düşün: uzun geri ödeme süreleri, aynı oranda bile daha risklidir.

Bir kohort için, ilk edinilen müşteri başına kümülatif brüt kârın CAC'yi karşıladığı ilk ayı bul:

```
n. aya kadar kümülatif geri kazanım = toplam(ARPU_t × brüt_marj_t × elde_tutulan_oran_t)
```

Varsa ilk edinilen müşteri başına ölçülmüş elde tutulan geliri kullan; elde tutmayla tekrar çarpma. Nakdin geri kazanımını değerlendirirken tahsilat gecikmesini de ekle. Gözlenen kohort CAC'yi geri kazanmadıysa bir geri ödeme tarihi uydurmak yerine bunu raporla.

Örnek: CAC 3.000 TL, ARPU 990 TL ve %80 brüt marj. İki kohortun ikisi de 12. ayda %70 elde tutuyor:
- Erken kayıp: 1-12. aylarda her ay %70 elde tutulmuş → ilk müşteri başına aylık 554,40 TL brüt kâr; geri kazanım 3.000 TL'yi ilk kez **6. ayda** geçiyor.
- Geç kayıp: 1-11. aylarda %100, 12. ayda %70 elde tutulmuş → ilk on bir ay 792 TL; geri kazanım 3.000 TL'yi **4. ayda** geçiyor.

Eski tek elde tutmalı oran ikisine de aynı 4,3 ayı verir ve brüt marjı yok sayar. Yıl sonu elde tutmaları aynı olsa da gerçek geri kazanımları farklıdır.

## Kanal kapısı olarak kullanmak

1. Kanal için CAC'yi hesapla (her şey dâhil: harcama / müşteri; kreatif ve yönetim maliyeti, ajans ücreti ve reklam faturasına eklenen vergi ve ek ücretler dâhil; bunların tutarı için muhasebecine danış).
2. Brüt marjlı geri ödemeyi hesapla ve ölçülmüş kohort geri kazanım yolunu, gelir tahsilat zamanlamasıyla birlikte kontrol et.
3. Geri kazanımı pistle ve seçtiğin hedefle karşılaştır (3-12 aylık bant bir planlama referansıdır). Yalnız gelire dayalı orana veya yıllık elde tutma çarpanına göre ölçekleme.
4. Her ay yeniden çalıştır; ölçekledikçe CAC yukarı kayar, kapı da onunla kayar. Türkiye'de TL fiyat güncellemeleri ARPU'yu, enflasyon da CAC'yi değiştirdiği için aylık tekrar şarttır.

Bu, [b2b-ucretli-reklam-rehberi.md](b2b-ucretli-reklam-rehberi.md) içindeki başa baş lead/tıklama maliyeti hesabıyla birleşir: başa baş sana bir lead için ödeyebileceğin *en fazlayı* söyler; geri ödeme *nakdinin ne kadar süre bağlı kaldığını* söyler. Nakdin bitmeden ölçeklemek için ikisine de ihtiyacın var.

## Komşu iki kural

**Sosyal medyada büyütülmeyen açık hava reklamı paranın israfıdır** (orijinal paketin görüşü). Açık hava (billboard, raket, toplu taşıma, durak giydirme, basılı) kendi başına tıklama, piksel veya belirlenebilir bir döngü içermez. Ancak fotoğraflanmak, paylaşılmak ve sosyal medyada büyütülmek üzere tasarlanırsa geri döner: açık hava anı satın alır, sosyal medya erişimi. Sosyal planı olmadan açık hava, ölçemeyeceğin ve büyütemeyeceğin bir bilinirlik satın almaktır.

**Anlatı ivmesi** (reklam metni): en iyi performans gösteren reklamlar bir satış konuşmasını tekrarlamak yerine bir hikâyeyi ileri taşır; her satır bir sonrakini hak eder, özellikleri başa yığmak yerine çağrıya doğru gerilim kurar. Bunu **her seferinde tek bir değişken test etme** disipliniyle eşleştir (önce metin, sonra kreatif, sonra kitle) ki geri ödemeyi neyin değiştirdiğini bilesin. İkisinin derinliği `pazarlama:reklam-kreatifi` (henüz yayımlanmadıysa orijinal paketteki `ad-creative`) skill'indedir; bu dosya onları yalnız CAC'ni değiştiren kaldıraçlar olarak işaretler.

---

*Kaynak: Corey Haines, *Founding Marketing*, 7. bölüm ("Spend budget where customers spend their time"). Geri ödeme hedefleri ve Baremetrics'in ilk 3 ay ayrılma bulgusu pratisyenlerin bildirdiği değerlerdir; kendi kohort verine göre yeniden ayarla. CAC girdilerinin atfı için `pazarlama:atif-modeli` (henüz yayımlanmadıysa orijinal paketteki `attribution`); ARPU ve paket yapısını belirlemek için `pazarlama:fiyatlandirma`.*
