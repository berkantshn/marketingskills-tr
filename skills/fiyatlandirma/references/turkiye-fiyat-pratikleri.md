# Türkiye'de Fiyatın Pratiği

Orijinal pakette karşılığı olmayan, Türkiye'de fiyat kararını doğrudan etkileyen konular: enflasyonda fiyat güncellemesi ve duyurusu, net gelir hesabı, taksit ve havale indirimi, yıllık plan, kanal bazında fiyat, yurt dışı için bölgesel fiyat.

Bu dosyada mevzuat ayrıntısı yoktur. Hukuki noktalarda `pazarlama:pazarlama-mevzuati` skill'inin referanslarına bağlantı verilir; süre, oran ve madde numarası orada, kaynağı ve doğrulama tarihiyle tutulur. Komisyon, KDV ve faiz oranlarını hafızadan yazma; kullanıcıdan, satıcı/geliştirici panelinden veya mali müşavirden al. Bu dosyadaki mevzuat notları hukuki tavsiye değildir.

## İçindekiler
- Enflasyonda fiyat güncellemesi
- Fiyat güncellemesini duyurmak
- Net gelir şablonu
- Taksit ve havale/EFT indirimi
- Yıllık plan indirimini hesaplamak
- E-ticarette kanal bazında fiyat ve ücretsiz kargo eşiği
- Yurt dışı için bölgesel fiyat

---

## Enflasyonda fiyat güncellemesi

### Gerçek fiyat erimesini ölç

Fiyatın son güncellemeden bu yana ne kadar eridiğini şu formülle hesapla:

```
Gerçek fiyat değişimi = (1 + fiyat artışı) / (1 + dönemdeki enflasyon) − 1
```

Varsayımsal örnek: Dönemde enflasyon %30, sen fiyatı %10 artırdıysan gerçek fiyatın 1,10 / 1,30 − 1 ≈ %15 düşmüştür. Enflasyon verisi için TÜİK'in açıkladığı TÜFE'yi veya maliyetlerin büyük kısmı dövizle ise kur değişimini kullan; hangisini kullandığını kullanıcıyla netleştir.

### Güncelleme takvimi

- **Takvimli güncelleme**: Yılda bir veya iki kez, hep aynı ayda. Müşteri ne zaman güncelleme geleceğini bilir, ekibin de duyuru hazırlığı rutine döner. Türkiye'de abonelik ve yazılım işletmelerinin çoğu bunu tercih eder.
- **Eşik bazlı güncelleme**: Gerçek fiyat erimesi belirli bir yüzdeyi geçince. Daha az güncelleme yaparsın ama zamanı öngörülemez, müşteri hazırlıksız yakalanır.
- **Sürekli küçük güncelleme**: E-ticarette ürün fiyatları için yaygındır; abonelikte her ay zam duyurusu müşteriyi yorar, önerilmez.

Seçimi şu sorularla yap: Maliyetlerin TL mi döviz mi? Rakipler ne sıklıkla güncelliyor? Müşterin yıllık bütçe mi yapıyor (kurumsal), yoksa her ay kartından çekilen tutara mı bakıyor (bireysel)?

### Güncellemede paket oranlarını koru

Paketleri giriş fiyatının katı olarak tasarladıysan (bkz. `paket-yapisi.md`), güncellemede tabanı değiştirip oranları koru. Yeni fiyatları yuvarlarken basamak eşiklerine dikkat et: 999'dan 1.000'in üstüne geçen bir güncelleme, yüzde olarak küçük olsa bile algıda büyük bir sıçrama gibi durur. Eşiği aşacaksan bunu, değer eklediğin bir güncellemeye denk getirmeyi düşün.

### Mevcut aboneler

- Eski fiyatı kalıcı olarak koruma; enflasyonda bu her ay büyüyen bir sübvansiyondur. Bir geçiş süresi tanı.
- Fiyatı değişen abonenin mevcut dönemi, bildirimin biçimi ve zamanı ile yıllık planın yenilenmesinde onay gereksinimi için `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` bölüm 7 ve 14. Fiyat değişikliğinde mevzuat asgari bir bildirim süresi koymuyor; güvenli yol makul süre önce e-postayla bildirmek ve kabul etmeyene cezasız, kolay iptal sunmak. Aylık yenilenen planın "belirli süreli" mi "belirsiz süreli" mi sayılacağı hâlâ teyit bekliyor (`references/teyit-gerekenler.md`, "Aylık otomatik yenilenen abonelikler").
- **Uygulama mağazası abonelikleri**: App Store ve Google Play'in abonelik fiyat artışları için kendi bildirim ve onay akışları vardır; bazı artışlarda abonenin artışı onaylaması gerekir, onaylamayanın aboneliği yenilenmez. Kuralları mağazanın güncel geliştirici belgesinden kontrol et ve churn tahminine onaylamayacak aboneleri de kat.

---

## Fiyat güncellemesini duyurmak

İyi bir duyuru beş şeyi söyler: **ne değişiyor, ne zaman, neden, sana etkisi ne, seçeneklerin ne.** Kısa tut, özür dileyen ya da süslü bir dil kullanma, yeni fiyatı KDV dâhil mi hariç mi olduğuyla birlikte yaz.

Enflasyon güncellemesi ile değer zammını ayır. Enflasyon güncellemesinde gerekçe kısa ve dürüsttür ("maliyetlerimiz arttı"); değer zammında son dönemde eklenenleri somut olarak say.

### Örnek: abonelik (SaaS), "sen" hitabıyla

```
Konu: [Ay] ayından itibaren [Paket] fiyatı değişiyor

Merhaba [Ad],

[Tarih] tarihinden itibaren [Paket] paketinin aylık fiyatı [eski fiyat] TL'den
[yeni fiyat] TL'ye çıkıyor (KDV dâhil).

Neden: Sunucu ve yazılım maliyetlerimiz son bir yılda belirgin biçimde arttı.
Fiyatı en son [ay yıl] tarihinde güncellemiştik; fiyatları yılda bir kez,
her yıl [ay] ayında gözden geçiriyoruz.

Senin için ne değişiyor: [Mevcut dönemin nasıl etkilendiği; ör. yeni fiyat
bir sonraki yenilemende geçerli olacak.]

Seçeneklerin:
- Hiçbir şey yapmana gerek yok, aboneliğin yeni fiyatla devam eder.
- [Varsa geçiş teklifi]
- Aboneliğini istediğin zaman [Ayarlar > Abonelik] bölümünden iptal edebilirsin.

Sorun olursa bu e-postaya cevap vermen yeterli.
```

Notlar:
- "Seçeneklerin" bölümüne bir satın alma teklifi (ör. "şimdi yıllığa geç, eski fiyattan") eklersen ileti bilgilendirme olmaktan çıkıp ticari iletiye dönüşebilir; İYS onayı gerekip gerekmediği için `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`. Teklifi gerekirse ayrı ve onaylı bir iletiyle gönder.
- Hitabı bağlam dosyasındaki **Marka sesi** → **Hitap** kararına göre yaz; kurumsal müşteriye genellikle "siz".
- Abone çoksa duyuruyu kademeli gönder ve ilk dalgadan sonra destek taleplerini oku; sık sorulan soruyu ikinci dalganın metnine ekle.
- Duyurunun e-posta akışı olarak kurgulanması için `pazarlama:eposta-akislari`, iptal isteyen aboneyle konuşmak için `pazarlama:abone-kaybi`.

### E-ticarette

Ürün fiyatı güncellemesi müşteriye tek tek duyurulmaz, ama sepette bekleyen veya favoriye alınmış üründe fiyat artışı şikâyet doğurur. Güncellemeyi kampanya dönemlerinden önce yapma: İndirimden önceki fiyat kuralları yüzünden, kampanyadan hemen önce yapılan artış "indirim"i göstermeni zorlaştırır. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`.

---

## Net gelir şablonu

Fiyat kararını müşterinin ödediği tutara göre değil, sana kalan tutara göre ver. Aşağıdaki tabloyu kullanıcının kendi oranlarıyla doldur; boş bıraktığı satırı tahminle doldurma, "teyit edilecek" diye işaretle.

| Kalem | Kendi site / abonelik | Pazaryeri | App Store / Google Play |
|---|---|---|---|
| Müşterinin ödediği (KDV dâhil) | | | |
| − KDV | | | (mağaza düşer) |
| − Ödeme altyapısı komisyonu | iyzico, PayTR, Param veya sanal POS | (pazaryeri tahsil eder) | (mağaza tahsil eder) |
| − Taksit vade farkı (sen üstlendiysen) | | (pazaryeri kampanyasına bağlı) | — |
| − Pazaryeri / mağaza komisyonu | — | kategoriye göre | programa ve abonelik süresine göre |
| − Pazaryeri hizmet bedelleri | — | | — |
| − Kargo | ücretsiz kargo veriyorsan | anlaşmaya göre | — |
| − İade ve ters ibraz (chargeback) payı | | | (mağaza iadeleri) |
| **= Net gelir** | | | |
| Net / liste fiyatı oranı | | | |

Notlar:
- Komisyonun KDV dâhil tutar üzerinden mi hesaplandığı, komisyon faturasındaki KDV'nin nasıl indirileceği gibi muhasebe ayrıntılarını mali müşavirle netleştir.
- Pazaryeri ödemelerinden yapılan vergi kesintisini komisyon gibi bir gider satırına yazma; vergi tarafında nasıl değerlendirileceğini mali müşavirine sor. Yine de nakit akışını etkiler: `pazarlama:pazarlama-mevzuati` → `references/pazaryeri-ve-vergi.md`.
- Komisyon ve hizmet bedeli oranları sık değişir; her pazaryerinin satıcı panelinden ve mağazaların geliştirici sayfalarından güncel oranı al. Bu skill oran tahmin etmez.
- Son satırdaki oran kanallar arasında fiyat farkı koyup koymayacağına karar vermeni sağlar.

---

## Taksit ve havale/EFT indirimi

**Taksit:**
- Hangi ürünlerde ve kaç taksite kadar taksit sunabildiğin ürün grubuna ve ödeme altyapına göre değişir; ödeme altyapından teyit et.
- "Peşin fiyatına taksit" sunuyorsan vade farkını sen ödersin. Bu farkı ya fiyata yedir ya da yalnız belirli taksit sayısına kadar üstlen.
- Taksitli tahsilatta paranın hesabına ne zaman geçtiği (valör, blokaj süresi) altyapıya ve anlaşmana göre değişir; nakit akışı planında hesaba kat.
- Fiyatı taksit tutarıyla öne çıkarıyorsan toplam fiyat ve taksit sayısı da görünmeli: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`.
- Yıllık abonelikte taksit, yıllık planın en büyük engelini (tek seferde büyük tutar) kaldırır.

**Havale/EFT indirimi:**
- Kart komisyonundan kurtulduğun tutarın bir kısmını müşteriyle paylaşmaktır; oranı o komisyonu geçmemeli.
- Havale siparişlerinde ödeme teyidi elle yapılıyorsa operasyon maliyetini de hesaba kat.
- Havale indirimini sayfada "indirim" diye sunuyorsan bunun kalıcı bir ödeme yöntemi farkı olduğunu, süreli bir kampanya olmadığını açıkça belirt; süreli kampanya kuralları için `references/indirim-ve-fiyat.md`.

---

## Yıllık plan indirimini hesaplamak

Yıllık plan müşterinin fiyatını bir yıl sabitler. Aylık müşteriye dönem içinde fiyat güncellemesi yansıtırsın, yıllık müşteriye yansıtamazsın. Buna karşılık parayı peşin alırsın ve yıllık müşteriler genellikle daha az ayrılır.

Kaba karşılaştırma:

```
Aylık müşterinin yıl boyunca ödediği ≈ 12 × aylık fiyat × (1 + yıl içi güncellemelerin ortalama etkisi)
Yıllık müşterinin ödediği            = 12 × aylık fiyat × (1 − yıllık indirim)
Peşin tahsilatın ek getirisi        ≈ yıllık tutarın yaklaşık yarım yıllık faiz getirisi
```

Varsayımsal örnek: Yılın ortasında %20 güncelleme yapacaksan aylık müşteri yaklaşık 12 × 1,10 aylık fiyat öder. %17 yıllık indirimle yıllık müşteri 12 × 0,83 öder; aradaki fark, peşin paranın getirisi ve yıllık müşterinin daha düşük churn'ü ile karşılanıyor mu, bunu kullanıcının kendi oranlarıyla hesapla. Karşılanmıyorsa ya indirimi küçült ya da yıllık fiyatı ayrı belirle.

Diğer seçenekler:
- **Yıllık plan + taksit**: Müşteri yıllık fiyatı taksitle öder, sen tutarı (altyapına göre) peşin veya parça parça alırsın.
- **Yalnız aylık plan**: Enflasyon yüksekken bazı işletmeler yıllık planı kaldırır; bu durumda churn'ü azaltan başka araçlar gerekir.
- **Yıllık planın yenilenmesi**: Belirli süreli aboneliğin kendiliğinden aynı süre uzaması yasaktır; süre bitmeden tüketicinin talebi veya onayı gerekir, onaysız sunulan hizmet için bedel istenemez. Yenilemeden önce açık onay al: `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` bölüm 7.

---

## E-ticarette kanal bazında fiyat ve ücretsiz kargo eşiği

- **Kanal bazında fiyat**: Komisyon farkını yansıtmak için kendi sitede ve pazaryerinde farklı fiyat kullanmak yaygındır. Pazaryerinin satıcı sözleşmesinde fiyatla ilgili kurallar olup olmadığını kontrol et. İndirim gösterirken her kanal yalnız kendi fiyat geçmişine bakar; bir kanaldaki fiyat başka kanaldaki indirim için referans olamaz: `references/indirim-ve-fiyat.md`.
- **Ücretsiz kargo eşiği**: Ortalama sepet tutarının biraz üstüne koyulduğunda sepeti büyütür. Enflasyonla ortalama sepet de büyür; eşiği fiyat güncellemeleriyle birlikte gözden geçir, yoksa eşik zamanla herkesin geçtiği bir sınıra dönüşür ve kargo maliyetini sen üstlenirsin.
- **Kargo dâhil fiyat**: Ürün fiyatına kargo gömmek ile kargoyu ayrı göstermek arasında seçim yaparken net gelir şablonundaki kargo satırına bak. Teslim giderlerinin reklamda nasıl gösterileceği için `references/reklam-ve-etkileyici.md`.
- Pazaryeri ürün kartı ve marj hesabının tamamı için `pazarlama:pazaryeri-listeleme` (Türkiye'ye özel).

---

## Yurt dışı için bölgesel fiyat

Yurt dışına satış yapıyorsan:

- **Kurla çevirme**: TL fiyatı kurla çevirip yurt dışı müşteriye göstermek, o pazarın alım gücünü yok sayar. Hedef pazar için dolar veya euro cinsinden ayrı fiyat belirle.
- **Alım gücü paritesine göre fiyat**: Aynı ürünü ülkelerin alım gücüne göre farklı fiyatla satmak yaygındır. Ülkeleri birkaç fiyat grubuna ayır; her ülke için ayrı fiyat yönetmek zordur.
- **Uygulama mağazaları**: Mağazalar bir temel ülke fiyatından diğer ülkelerin fiyatlarını kurla türetebilir. Sonrasında ne olacağı ürün türüne ve mağazaya göre değişir:
  - **Apple, uygulama ve tek seferlik uygulama içi satın alma:** Apple, temel ülke dışındaki mağazalarda otomatik türetilmiş fiyatları vergi ve kur değiştikçe dönem dönem günceller ve değişikliği sana önceden bildirir. Temel ülke fiyatına ve elle belirlediğin ülke fiyatlarına dokunmaz; elle yönettiğin ülkelerde vergi ve kur değişikliklerini izlemek sana kalır. Kaynak: https://developer.apple.com/help/app-store-connect/manage-app-pricing/set-a-price ve https://developer.apple.com/help/app-store-connect/manage-in-app-purchases/set-a-price-for-an-in-app-purchase (İngilizce)
  - **Apple, otomatik yenilenen abonelik:** Apple'ın vergi değişikliği veya büyük kur hareketleri nedeniyle başlattığı fiyat değişiklikleri otomatik yenilenen abonelikleri kapsamaz; Apple abonelik fiyatını bu nedenlerle kendiliğinden değiştirmez. KDV oranı değişirse Apple'ın komisyonu ve senin gelirin KDV düşüldükten sonra hesaplandığı için eline geçen tutar değişir; bunu aboneye yansıtmak istersen fiyatı sen değiştirirsin. Kaynak: https://developer.apple.com/help/app-store-connect/manage-subscriptions/manage-pricing-for-auto-renewable-subscriptions (İngilizce)
  - **Google Play:** Play, ülke fiyatlarını girdiğin temel fiyattan, fiyatı kaydettiğin günün kuruyla hesaplar; yerel fiyatları güncel kura getirmek için Play Console'da kuru elle yenilersin. Abonelik fiyatını değiştirdiğinde mevcut aboneler varsayılan olarak eski fiyattan devam eder; onları yeni fiyata taşımak ayrı bir adımdır. Kaynak: https://support.google.com/googleplay/android-developer/answer/6334373 ve https://developer.android.com/google/play/billing/price-changes (İngilizce)
  - Türkiye için ayrı fiyat belirleyip belirlemediğini iki mağazada da kontrol et. Alım gücü farkı nedeniyle bazı uygulamalar Türkiye fiyatını kurla çevrilmiş tutarın altında tutar; bunu rakiplerin mağaza sayfalarına bakarak kendin kontrol et. Mevcut abonelerde fiyat artışının mağaza kuralları için `pazarlama:odeme-duvari`.
- **Tahsilat**: Yurt dışı tahsilatta Stripe, Paddle gibi servisler kullanılır; Türkiye'deki satışlar için iyzico, PayTR gibi yerel altyapılarla karşılaştır. Yurt dışından gelen ödemelerin vergi ve döviz tarafını mali müşavirle netleştir.
- **Fiyat arbitrajı**: Türkiye fiyatı çok düşükse yurt dışındaki kullanıcıların Türkiye fiyatından almaya çalışması (ör. mağaza ülkesini değiştirerek) bir risk olarak hesaba katılır.

Türkiye'de geliştirilen yazılım veya SaaS, Türkiye'de yerleşik müşteriye (tüketici veya şirket) döviz cinsinden veya dövize endeksli bedelle satılamaz; bedel TL olur. Döviz cinsinden sözleşme yurt dışında yerleşik müşteriyle ve yurt dışında üretilen yazılım gibi dar istisnalarda mümkündür. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` bölüm 10; kısmen yurt dışında geliştirilen yazılım ve mağaza satışları hâlâ teyit bekliyor (`references/teyit-gerekenler.md`, "Döviz cinsinden veya dövize endeksli fiyat ve sözleşme"). Mali müşavire danış; hukuki tavsiye değildir. Tüketiciye gösterilen fiyatın TL olması için bkz. `references/reklam-ve-etkileyici.md`.
