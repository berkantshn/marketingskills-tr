# Tavsiye Programı Örnekleri

Başarılı tavsiye programlarından örnekler, teşvik türleri, ödül tutarının hesabı ve metrikler.

## İçindekiler
- Global örnekler (Dropbox, Uber/Lyft, Morning Brew, Notion)
- Türkiye için örnek kurgular
- Teşvik türleri karşılaştırması
- Ödül tutarı hesabı
- Viral katsayı ve metrikler (temel metrikler, program getirisinin hesabı)

## Global örnekler

Aşağıdakiler orijinal paketteki ABD örnekleridir (**global örnek**). Aynı dersi veren, resmî kaynakla belgelenmiş bir Türkiye örneği bulunamadı; Türk şirketleri hakkında doğrulanmamış hikâye yazma.

### Dropbox (klasik)

**Program:** 500 MB depolama ver, 500 MB depolama al

**Neden işe yaradı:**
- Ödül doğrudan ürünün değerine bağlıydı
- Sürtünme azdı (yalnız bir e-posta)
- İki taraf eşit kazanıyordu
- İlerleme göstergesiyle oyunlaştırılmıştı

### Uber/Lyft

**Program:** Arkadaşına yolculuk kredisi ver, o yolculuk yapınca sen de kredi kazan (orijinalde 10'ar dolar)

**Neden işe yaradı:**
- Değer hemen ve açıkça görülüyordu
- Çift taraflı teşvik
- Kod veya bağlantıyla kolay paylaşım
- Doğal anlarda tetikleniyordu

### Morning Brew

**Program:** Bülten abonesi getirene kademeli ödüller
- 3 tavsiye: Bülten çıkartmaları
- 5 tavsiye: Tişört
- 10 tavsiye: Kupa
- 25 tavsiye: Kapüşonlu sweatshirt

**Neden işe yaradı:**
- Oyunlaştırma katılımı sürdürdü
- Fiziksel ödüller görünür olduğu için yeni tavsiye getirdi
- Abone değerine göre maliyeti düşüktü
- Statü ve aidiyet duygusu kurdu

Türkiye notu: Kademeli ödüller herkese, önceden ilan edilen şarta göre verildiği için kura içermez. Aynı kurguya "her ay en çok getirenlerden biri kurayla X kazanır" eklenirse çekiliş izni gündeme gelir: `pazarlama:pazarlama-mevzuati` → `references/cekilis-ve-kampanya.md` (hukuki tavsiye değildir).

### Notion

**Program:** Eğitim kitlesinde tavsiye başına hesap kredisi (orijinalde 10 dolar)

**Neden işe yaradı:**
- Paylaşmaya yatkın bir kitleyi (öğrenciler) hedefledi
- Ürün ekipler içinde kendiliğinden yayılıyor
- Kredi, kullanıcıyı üründe tutuyor

## Türkiye için örnek kurgular

Bunlar **kurgusal senaryolardır**, gerçek şirket vakası olarak sunma; ilk tasarım için başlangıç noktası olarak kullan. Tutarlar örnek amaçlıdır (Kasım 2026); kendi marjından hesapla.

| Kitle | Kurgu | Tetikleyici an | Ödeme yolu | Dikkat |
|---|---|---|---|---|
| E-ticaret (kozmetik) | Arkadaşına ilk siparişte geçerli indirim kodu gönder; arkadaş siparişini teslim alıp iade süresi geçince sana mağaza puanı | Teslimattan birkaç gün sonra, ürün kullanıldıktan sonra | Mağaza puanı | Puanın son kullanma tarihi ve iade halinde geri alınacağı koşullarda yazılı olsun |
| SaaS (ön muhasebe) | Tavsiye ettiğin işletme ücretli pakete geçince ikinize de bir ay ücretsiz | İlk faturayı kestikten sonra | Hesap kredisi | Muhasebeci ve mali müşavirler için ayrı bir satış ortaklığı kademesi düşünülebilir |
| Mobil uygulama (dil öğrenme) | Davet ettiğin kişi 7 gün üst üste ders yaparsa ikinize de premium gün | Seri tamamlanınca | Premium süre | Uygulama içi satın alma ve mağaza kuralları için `pazarlama:odeme-duvari`, `pazarlama:uygulama-magazasi` |
| Yerel hizmet (kuaför, klinik dışı) | Getirdiğin yeni müşteri ilk hizmetini alınca sana bir sonraki hizmette indirim | Hizmet sonrası teşekkür mesajında | İndirim, hediye çeki | Davet kartı veya WhatsApp mesajı; işletme arkadaşın numarasını istemez |
| B2B hizmet | Bizi öneren iş ortağına, imzalanan ilk sözleşme üzerinden tavsiye bedeli | Proje teslimi ve memnuniyet görüşmesinden sonra | Havale/EFT | Faturalı veya belgeli ödeme; mali müşavirle netleştir |

Sağlık, finans, alkol, kumar ve bahis gibi düzenlenmiş alanlarda tavsiye ödülleri ve reklam ciddi biçimde kısıtlı olabilir; kesin hüküm verme, `pazarlama:pazarlama-mevzuati`'ye ve hukukçuya yönlendir. Hukuki tavsiye değildir.

---

## Teşvik türleri karşılaştırması

| Tür | Artısı | Eksisi | En uygun |
|---|---|---|---|
| Para / kredi | Herkes için değerli | Alışveriş gibi hissettirir; kişiye ödenen parada vergi ve belge sorusu doğar | Pazaryerleri, fintek (düzenlenmiş alan, temkin) |
| Ürün kredisi | Kullanımı artırır | Yalnız kullanacaksa değerlidir | SaaS, abonelik |
| Ücretsiz ay | Değeri açık | Bedava arayanları çekebilir | Abonelik ürünleri |
| Özellik açma | Sana maliyeti düşük | Yalnız kilitli özellik varsa çalışır | Ücretsiz paketi olan ürünler (freemium) |
| Mağaza puanı, hediye çeki | Tekrar alışverişi getirir | Son kullanma ve iade kuralları gerekir | E-ticaret, yerel hizmet |
| Promosyon ürün, hediye | Akılda kalır, paylaşılır | Kargo ve stok yükü | Marka odaklı şirketler |
| Bağış | İyi hissettirir | Kişisel motivasyon düşük | Misyon odaklı markalar |

Bağış kurgusunda bağışın hangi kuruma, ne zaman ve nasıl yapıldığını kanıtlayabilmelisin; reklamdaki iddiaların ispat yükü reklam verendedir (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`, hukuki tavsiye değildir).

---

## Ödül tutarı hesabı

**Teşviki toplam edinme bütçesinin içinde tut:**
```
Toplam tavsiye CAC'si = Toplam ödül maliyeti + Diğer edinme maliyeti
Azami toplam ödül maliyeti = max(0, Hedef CAC - Diğer edinme maliyeti)
```

Maliyetleri aynı kohort ve dönemde, yeni kazanılan ödeme yapan müşteri başına hesapla. Toplam ödül maliyeti çift taraflı ödülün iki tarafını da içerir; diğer edinme maliyeti araç, kampanya ve yönetim payını içerir. Kredi ve ücretsiz ayların gerçek maliyetini veya vazgeçilen katkısını tutarlı biçimde tahmin et; yüz değerini nakit maliyet sayma, yok da sayma.

**Örnek (kurgusal rakamlar, Kasım 2026):**
- Yaşam boyu gelir: 12.000 TL; brüt marj: %70 → yaşam boyu brüt kâr: 8.400 TL
- Hedef toplam tavsiye CAC'si: 2.000 TL
- Kazanılan müşteri başına diğer edinme maliyeti: 400 TL
- Azami toplam ödül maliyeti: 2.000 - 400 = 1.600 TL (örneğin her iki tarafa 800 TL)
- Toplam tavsiye CAC'si: 1.600 + 400 = 2.000 TL

Eski 6.400 TL'lik ödül bu diğer maliyetlerle 6.800 TL CAC üretirdi ve 2.000 TL hedefini aşardı. Yaşam boyu brüt kâr, seçilen edinme bütçesinin yaşayabilir olup olmadığını değerlendirmeye yarar; "ödül bütçesi = brüt kâr - hedef CAC" demek değildir. Bütçeye bağlanmadan önce tutundurma, iade ve nakit geri dönüş süresini kontrol et. Diğer maliyetler hedef CAC'ye zaten ulaşıyor veya aşıyorsa programı durdur ya da yeniden tasarla; kalan ödül bütçesinin sıfır olması, bütçeyi zaten aşmış bir edinmeyi kabul edilebilir yapmaz.

KDV dâhil tahsilat ile KDV hariç gelir karışmasın: marj ve LTV hesabını KDV hariç tutarlarla yap. Ödülün vergi ve belge maliyeti varsa (ör. kişiye nakit ödeme) bunu da ödül maliyetine ekle; tutarı mali müşavirine sor.

CAC maliyeti ve kohort tanımı için [Stripe'ın CAC hesaplama rehberi](https://stripe.com/resources/more/cac-in-saas) (İngilizce; ödeme altyapısından bağımsız, yöntem olarak geçerli; Türkiye'de iyzico, PayTR gibi altyapı kullanıyor olsan da aynı hesap yapılır).

**Orijinal pakete göre tipik tavsiye ödülleri (ABD pazarı):**
- B2C: ilk alışverişin %10-25'i veya sabit bir tutar
- B2B SaaS: 1-3 ay ücretsiz veya sabit bir tutar
- Kurumsal: daha yüksek, çoğu zaman kişiye özel

Orijinaldeki dolar tutarları Türkiye'ye taşınmadı; alım gücü ve sepet ortalaması farklı. Türkiye için doğrulanmış bir kıyas yok; tutarı yukarıdaki hesapla kendi marjından çıkar.

---

## Viral katsayı ve metrikler

### Temel metrikler

**Viral katsayı (K faktörü):**
```
K = Kişi başı davet sayısı × Davetin dönüşüm oranı

K > 1 = Viral büyüme (her kullanıcı 1'den fazla yeni kullanıcı getirir)
K < 1 = Güçlendirilmiş büyüme (tavsiyeler diğer edinme kanallarını destekler)
```

**Örnek:**
- Ortalama müşteri 3 davet gönderiyor
- Davetlerin %15'i dönüşüyor
- K = 3 × 0,15 = 0,45

**Tavsiye oranı:**
```
Tavsiye oranı = (Tavsiye eden müşteriler) / (Toplam müşteri)
```

Kıyaslar (orijinal pakete göre, kaynak verilmemiş):
- İyi: müşterilerin %10-25'i tavsiye ediyor
- Çok iyi: %25-50
- Olağanüstü: %50+

**Tavsiye eden başına tavsiye:**

Kıyaslar (orijinal pakete göre, kaynak verilmemiş):
- Ortalama: tavsiye eden başına 1-2 tavsiye
- İyi: 2-5
- Olağanüstü: 5+

Türkiye için doğrulanmış kıyas yok; kendi başlangıç değerini ölç ve ona göre hedef koy.

### Program getirisinin hesabı

```
Tavsiye programı getirisi = (Program maliyetleri öncesi artımsal katkı - Program maliyetleri) / Program maliyetleri

Program maliyetleri öncesi katkı = Tavsiyeyle gelen net gelir - Hizmet / ürün maliyetleri
Program maliyetleri = Ödülün ekonomik maliyeti + Araç / kampanya payı + Yönetim saati × Yüklü saat maliyeti
```

Gelir ve maliyet için aynı kohortu ve gözlem penceresini kullan. Net gelir iade ve indirimleri hesaba katar; hizmet ve ürün maliyetleri, tavsiyeyle gelen müşterinin alımını teslim etmek için gereken maliyetleri içerir. Kredileri tutarlı değerle ve bir indirimi hem net gelirden hem ödül maliyetinden iki kez düşmeden hesapla. Oranı yüzde olarak vereceksen 100 ile çarp. Program maliyeti sıfırsa oran tanımsızdır; katkıyı ve maliyetleri ayrı ayrı raporla.

**Örnek marj kontrolü (kurgusal rakamlar):** Tavsiyeyle gelen 100.000 TL net gelir, %20 katkı marjıyla program maliyeti öncesi 20.000 TL katkı verir. Program maliyeti 30.000 TL ise getiri (20.000 - 30.000) / 30.000 = **−%33,3** olur; oysa "gelir eksi program maliyeti" oranı +%233,3 görünür. Gelir kâr değildir; bkz. [Google'ın yatırım getirisi açıklaması](https://support.google.com/google-ads/answer/1722066?hl=tr) (Türkçe; getiriyi net kârın maliyete oranı olarak tanımlar).

Tavsiye atfı, tavsiyeyle gelen satışların hepsinin artımsal (program olmasa gelmeyecek) olduğunu kanıtlamaz. Karşı olguyu uygun bir kontrol grubu (holdout) veya savunulabilir başka bir tasarımla tahmin et. Elinde yalnız atfedilmiş satışlar varsa sonucu **atfedilmiş katkı getirisi** diye adlandır, artımsallık varsayımını yaz ve nedensel program getirisi iddia etme. Gözlenen nakit geri dönüşü, öngörülen yaşam boyu katkıdan ayır. Ayrıntı: `pazarlama:atif-modeli` (henüz yayımlanmadıysa orijinal paketteki `attribution`).

**Ayrı izle:**
- Tavsiyeyle gelen müşteri başına maliyet (tavsiye CAC'si)
- Tavsiyeyle gelen müşterilerin LTV'si (çoğu zaman ortalamadan yüksek)
- Tavsiye ödüllerinin geri dönüş süresi
