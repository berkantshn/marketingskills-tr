# Pazaryeri Marj Hesabı

Pazaryerinde görünen fiyat ile satıcının cebinde kalan tutar arasında KDV, komisyon, kargo, hizmet bedelleri, iade kaybı, kampanya indirimi ve reklam durur. Bu dosya hesabın formülünü, her pazaryerinde komisyonun hangi tutar üzerinden hesaplandığını ve uydurma oranlarla çözülmüş bir örneği verir.

**Kural:** Bu dosyada hiçbir gerçek komisyon oranı, hizmet bedeli veya kargo tutarı yoktur. Oranlar kategoriye, satıcının seviyesine, kampanyaya ve tarihe göre değişir. Her oranı kullanıcıdan veya pazaryerinin satıcı panelinden al; bilinmeyen kalemi `?` ile işaretle ve sonucu "eksik veriyle hesaplandı" diye etiketle.

## İçindekiler
- Hesaba girecek kalemler
- Komisyon hangi tutar üzerinden hesaplanıyor?
- Formül
- Çözülmüş örnek (uydurma oranlarla)
- Kampanyalı fiyatla yeniden hesap
- Taban fiyat (asgari fiyat) hesabı
- Nakit akışı: stopaj, vade ve KDV
- Sık yapılan hatalar

---

## Hesaba girecek kalemler

Hepsini **ürün başına** ve mümkünse **KDV hariç** tut. KDV hariç çalışmak, satış KDV'sinin ve gider faturalarındaki KDV'nin karışmasını önler.

| Kalem | Sembol | Nereden alınır |
|---|---|---|
| Satış fiyatı (KDV dâhil, müşterinin ödediği) | S | Pazaryerinde görünen fiyat; kampanya varsa kampanyalı fiyat |
| Ürünün KDV oranı | k | Ürünün tabi olduğu KDV oranı; emin değilsen mali müşavire sor |
| Net satış (KDV hariç) | N | N = S / (1 + k) |
| Komisyon (KDV hariç) | C | Satıcı panelindeki kategori komisyon tablosu; hesaplama tabanı aşağıdaki tabloda |
| Kargo (KDV hariç) | K | Pazaryerinin anlaşmalı kargo tarifesi (desi veya sipariş tutarı kademesine göre) ya da kendi kargo anlaşman. Ücretsiz kargo veriyorsan tamamı sende |
| Hizmet / işlem bedelleri (KDV hariç) | H | Gönderi başına sabit bedeller, yüzdelik hizmet bedelleri, ödeme altyapısı bedeli, aylık üyelik ücretinin ürün başına payı |
| Reklam (sponsorlu ürün) payı | R | Dönemdeki pazaryeri reklam harcaması / dönemde satılan adet (veya ciro içindeki reklam payı × N) |
| İade ve hasar payı | I | Beklenen iade oranı × iade başına kayıp (dönüş kargosu, boşa giden gidiş kargosu, ambalaj, satılamaz hâle gelen ürün payı) |
| Ürün maliyeti (KDV hariç) | M | Güncel alış veya üretim maliyeti; enflasyonda "son alış" değil "yerine koyma" maliyetini kullan |
| Ambalaj | P | Kutu, dolgu, etiket, bant |
| Stopaj (e-ticaret vergi kesintisi) | — | Kâr hesabına değil, nakit akışına girer; aşağıdaki "Nakit akışı" bölümüne bak |

Kampanya indirimi ayrı bir satır değildir: kampanyalı fiyatı S yerine koyup bütün hesabı yeniden yaparsın (bkz. "Kampanyalı fiyatla yeniden hesap"). Satıcının üstlendiği kupon, komisyon tabanını düşürmüyorsa ayrıca gider olarak düşülür; bunu panelden kontrol et.

## Komisyon hangi tutar üzerinden hesaplanıyor?

Aynı yüzde, tabanı farklıysa farklı maliyet çıkarır. Panelden oranı alırken şu iki soruyu da cevapla: **Oran KDV dâhil mi, üstüne KDV mi ekleniyor?** ve **Oran hangi tutara uygulanıyor?**

| Pazaryeri | Resmî sayfada yazan | Kaynak |
|---|---|---|
| Trendyol | "Komisyon oranlarına KDV dahildir." Komisyon, ürünün güncel satış tutarı üzerinden hesaplanır; kampanyada kampanyalı satış fiyatı esas alınır. Ayrıca gönderi başına sabit bir "Platform Hizmet Bedeli" vardır. | https://akademi.trendyol.com/satici-bilgi-merkezi/detay/trendyol-komisyonlari , https://akademi.trendyol.com/satici-bilgi-merkezi/detay/komisyon-tutari-hesaplama , https://akademi.trendyol.com/satici-bilgi-merkezi/detay/platform-hizmet-bedeli (Kasım 2026'da kontrol edildi) |
| Hepsiburada | "Tüm komisyonlar listeleme fiyatı üzerinden +KDV olarak hesaplanacaktır." | https://images.hepsiburada.net/cst/assets/solutioncenterui/downloads/komisyon-oranlari.pdf (Kasım 2026'da kontrol edildi) |
| n11 | Komisyon sütunu "KDV Dahildir" diye işaretli; ayrıca "Pazarlama Hizmet Bedeli" ve "Pazaryeri Hizmet Bedeli" yüzdelik olarak ve "+ KDV" ile ayrı sütunlarda. | https://magazadestek.n11.com/s/komisyon-oranlari (Kasım 2026'da kontrol edildi) |
| Amazon.com.tr | Satış komisyonu kategoriye göre değişir ve KDV'ye tabidir; "toplam satış fiyatı" üzerinden hesaplanır, yani alıcının ödediği ürün fiyatı ve kargo ücreti toplamı. Ayrıca aylık üyelik bedeli ve kullanılan lojistik hizmetlerinin ücretleri vardır. | https://satis.amazon.com.tr/ucretlendirme (Kasım 2026'da kontrol edildi) |
| Çiçeksepeti | Kesintiler arasında komisyon bedeli, ödeme altyapı kullanım bedeli, listeleme bedeli ve cezai bedeller sayılır; kategori bazlı oranlar başvuru sırasındaki bayi bilgi formunda verilir. Komisyonun KDV durumu ve tabanı herkese açık sayfada yok. | https://akademi.ciceksepeti.com/sikca-sorulan-sorular/ (Kasım 2026'da kontrol edildi); taban için satıcı panelinde kontrol et |
| Pazarama | Komisyon listesi "KOMİSYON ORANI (KDV HARİÇ)" başlığıyla yayımlanıyor; oranın hangi tutara uygulandığı aynı sayfada yazmıyor. | https://isortagim.pazarama.com/static-pages/pazarama-comission-rate-list (Kasım 2026'da kontrol edildi); taban için satıcı panelinde kontrol et |

Bu tablodaki ifadeler sözleşmeyle veya duyuruyla değişebilir. Kullanıcının kendi komisyon faturasından bir siparişi geriye doğru hesaplayıp formülün tuttuğunu doğrulamak en güvenli yoldur.

## Formül

**1. Net satış**

```
N = S / (1 + k)
```

**2. Komisyon (KDV hariç)** — oranı r, komisyon faturasındaki KDV oranını kh ile göster:

```
Oran "KDV dâhil" ise ve S'ye uygulanıyorsa:     C = S × r / (1 + kh)
Oran "+KDV" ise ve S'ye uygulanıyorsa:           C = S × r
Oran "+KDV" ise ve KDV hariç tutara uygulanıyorsa: C = N × r
Taban ürün + kargo toplamıysa (ör. alıcı kargo ödüyorsa): S yerine (S + alıcının ödediği kargo) kullan
```

**3. Net katkı ve marj**

```
Net katkı = N − C − K − H − R − I − M − P
Net marj  = Net katkı / N
```

"Net katkı", genel giderler (kira, personel, muhasebe) düşülmeden önce bu ürünün işletmeye bıraktığı tutardır. Kullanıcıyla bir **asgari net marj** eşiği belirle; eşiğin altında kalan ürün ya listelenmez ya da fiyatı yükseltilir.

**KDV mükellefi değilsen:** Komisyon, kargo ve hizmet faturalarındaki KDV'yi indiremiyorsan, bu KDV de maliyettir; yukarıdaki kalemleri KDV dâhil tutarlarıyla yaz. Hangi durumda olduğunu mali müşavirine sor.

## Çözülmüş örnek (uydurma oranlarla)

Aşağıdaki bütün oran ve tutarlar **örnek oran, kendi panelindeki oranı kullan.** Hiçbiri bir pazaryerinin gerçek oranı değildir; yalnız hesabın nasıl kurulduğunu göstermek için yuvarlak seçildi.

| Kalem | Örnek değer | Hesap | Tutar (TL) |
|---|---|---|---|
| Satış fiyatı S (KDV dâhil) | 1.200 TL | — | 1.200 |
| Ürünün KDV oranı k | %20 (örnek oran, kendi ürününün oranını kullan) | — | — |
| Net satış N | — | 1.200 / 1,20 | 1.000 |
| Komisyon oranı r ("KDV dâhil" tipte) | %10 (örnek oran, kendi panelindeki oranı kullan) | 1.200 × 0,10 = 120 KDV dâhil | — |
| Komisyon faturasının KDV'si kh | %20 (örnek oran) | 120 / 1,20 | C = 100 |
| Kargo K (KDV hariç) | 60 TL (örnek tutar, anlaşmalı tarifeden al) | — | 60 |
| Hizmet bedeli H (KDV hariç) | 10 TL (örnek tutar, panelden al) | — | 10 |
| Reklam payı R | Cironun %5'i (örnek oran) | 1.000 × 0,05 | 50 |
| İade ve hasar payı I | İade oranı %5, iade başına kayıp 160 TL (örnek) | 0,05 × 160 | 8 |
| Ürün maliyeti M (KDV hariç) | — | — | 400 |
| Ambalaj P | — | — | 12 |
| **Net katkı** | | 1.000 − 100 − 60 − 10 − 50 − 8 − 400 − 12 | **360** |
| **Net marj** | | 360 / 1.000 | **%36** |

Aynı örnekte komisyon "+KDV" tipte olsaydı (oran KDV dâhil satış fiyatına uygulanıp üstüne KDV eklenseydi) KDV hariç komisyon 1.200 × 0,10 = 120 TL olurdu; net katkı 340 TL'ye, marj %34'e düşerdi. Aynı yüzdenin iki farklı maliyet çıkarması, tabanı panelden okumanın neden şart olduğunu gösterir.

## Kampanyalı fiyatla yeniden hesap

Kampanyaya katılmadan önce hesabı kampanyalı fiyatla bir kez daha yap. Trendyol, komisyonu kampanya süresince satış yaptığın tutar üzerinden hesapladığını açıkça yazar (https://akademi.trendyol.com/satici-bilgi-merkezi/detay/komisyon-tutari-hesaplama , Kasım 2026'da kontrol edildi); diğer pazaryerlerinde bunu panelden doğrula.

Yukarıdaki örnekte satıcının üstlendiği %20 indirim (örnek oran):

| Kalem | Normal | Kampanyalı |
|---|---|---|
| S (KDV dâhil) | 1.200 | 960 |
| N | 1.000 | 800 |
| C (KDV hariç) | 100 | 80 |
| K + H | 70 | 70 |
| R (cironun %5'i) | 50 | 40 |
| I | 8 | 8 |
| M + P | 412 | 412 |
| **Net katkı** | **360** | **190** |
| **Net marj** | **%36** | **≈ %23,8** |

%20 indirim, net katkıyı yarıya yakın düşürdü. Kampanya kararını "kaç adet ek satış bu kaybı kapatır" sorusuyla ver: kampanyada kâr = 190 × kampanya adedi, kampanyasız kâr = 360 × normal adet. Pazaryeri kampanyaya komisyon desteği veya ek görünürlük veriyorsa bunu da hesaba kat. Kargo tarifesi sipariş tutarına göre kademeliyse (ör. Trendyol'un barem uygulaması: https://akademi.trendyol.com/satici-bilgi-merkezi/detay/kargo-baremi-uygulamasi , Kasım 2026'da kontrol edildi) indirimli fiyat başka bir kargo kademesine düşebilir; K'yi de yeniden kontrol et.

İndirimli fiyatın yanında gösterilen "önceki fiyat", mevzuatta belirlenen dönem içinde **o pazaryerinde** uygulanan en düşük fiyata göre belirlenir; başka kanalın fiyatı referans olamaz. Ayrıntı: `pazarlama:pazarlama-mevzuati` (bkz. `references/indirim-ve-fiyat.md`). Hukuki tavsiye değildir.

## Taban fiyat (asgari fiyat) hesabı

Otomatik fiyatlandırma veya Buybox kuralı tanımlamadan önce taban fiyatı hesapla; araç fiyatı bunun altına indirmemeli.

Önce yüzdelik kalemleri N'nin payı olarak yaz:

```
c = komisyonun N içindeki payı
    "KDV dâhil" oranlı tipte:  c = r × (1 + k) / (1 + kh)
    "+KDV", S'ye uygulanan:     c = r × (1 + k)
h% = yüzdelik hizmet bedellerinin N içindeki payı
ρ  = reklam payı (N'nin yüzdesi)
m  = hedef net marj

F = K + (sabit hizmet bedeli) + I + M + P      (ürün başına sabit kalemler)

N_taban = F / (1 − c − h% − ρ − m)
S_taban = N_taban × (1 + k)
```

Örnekle (uydurma oranlar): c = 0,10 × 1,20 / 1,20 = 0,10; h% = 0; ρ = 0,05; F = 60 + 10 + 8 + 400 + 12 = 490.

- Hedef marj %15 için: N = 490 / 0,70 = 700 → S ≈ 840 TL.
- Zarar etmeme noktası (m = 0): N = 490 / 0,85 ≈ 576,5 → S ≈ 692 TL.

Payda sıfıra yaklaşıyor veya negatife dönüyorsa, yüzdelik kesintiler ve hedef marj birlikte %100'ü aşıyor demektir: o ürün o pazaryerinde bu maliyetle kârlı satılamaz.

## Nakit akışı: stopaj, vade ve KDV

Kâr ile nakit aynı şey değildir. Ayrı bir nakit tablosu tut:

- **Stopaj (e-ticaret vergi kesintisi):** Pazaryerleri satıcıya yaptıkları ödemelerden gelir veya kurumlar vergisine mahsuben kesinti yapar. Bu kesinti çoğu satıcı için ek bir gider değil, sonradan beyannamede mahsup edilen bir ön ödemedir; bu yüzden net katkıya değil nakit tablosuna yazılır. Matrah ve oran mevzuatta belirlenir; hesapta oranı `s` diye bırak ve değerini `pazarlama:pazarlama-mevzuati` → `references/pazaryeri-ve-vergi.md` dosyasından al, muafiyet ve mahsup durumunu mali müşavirinle teyit et. Hukuki ve mali tavsiye değildir. Kesilen tutarları satıcı panelinin ödeme ekranlarından izleyebilirsin; örneğin Trendyol bunu ödemeler ve cari hesap ekstresi ekranlarında gösterir (https://akademi.trendyol.com/satici-bilgi-merkezi/detay/e-ticaret-stopaji , Kasım 2026'da kontrol edildi).
- **Vade (hakediş süresi):** Satışın parası teslimden sonra kategoriye göre değişen bir süre sonra gelir. Vade, Trendyol'da panelin Ticari Şartlar ekranındaki "Komisyon & Vade" tablosunda, n11'de komisyon tablosundaki "Hakediş Hesaplama Süresi" sütununda, Hepsiburada'da komisyon dosyasındaki vade sütununda yer alır. Uzun vade, enflasyonda paranın değer kaybı demektir; yüksek cirolu ürünlerde bunu fiyatına yansıt.
- **İadeler:** İade onaylandığında tutar sonraki hakedişten düşülür. Trendyol iade onayından sonra daha önce faturaladığı komisyonu ilk komisyon faturasından mahsup ettiğini yazar (https://akademi.trendyol.com/satici-bilgi-merkezi/detay/iadelerde-komisyon , Kasım 2026'da kontrol edildi). Diğer pazaryerlerinde iadede komisyonun ve hizmet bedellerinin geri gelip gelmediğini panelden kontrol et; gelmiyorsa iade payına (I) ekle.
- **KDV:** Tahsil ettiğin satış KDV'si senin paran değildir; gider faturalarındaki KDV'yi indirebiliyorsan aradaki fark beyanname döneminde ödenir. Bunu nakit planına mali müşavirinle birlikte koy.

## Sık yapılan hatalar

- Komisyonu KDV dâhil fiyat üzerinden hesaplayıp KDV hariç net satıştan düşmek (veya tersi): tabanı panelden doğrulamadan formül kurma.
- Kargoyu "müşteri ödüyor" sanmak: ücretsiz kargo veya kargo bedava etiketi varsa kargo satıcıdadır; iade kargosu da çoğu zaman satıcıdadır (Çiçeksepeti bunu açıkça yazar: https://akademi.ciceksepeti.com/sikca-sorulan-sorular/ , Kasım 2026'da kontrol edildi).
- Reklamı yalnız reklamdan gelen siparişlere bölmek: sponsorlu ürün harcaması organik satışı da etkiler; dönem toplam harcamasını dönem toplam adedine bölmek daha temkinli bir paydır.
- İade payını unutmak: iade oranı yüksek kategorilerde (giyim, ayakkabı) en büyük gizli maliyet budur.
- Kampanyaya "ciro artar" diye girip marjı yeniden hesaplamamak.
- Fiyatı bir kez hesaplayıp bırakmak: maliyet, kargo tarifesi ve komisyon değiştiğinde (pazaryerleri bunları dönemsel olarak günceller) hesabı yenile. Aylık bir kontrol rutini öner.
- Stopajı gider gibi kârdan düşmek ve "zarar ediyoruz" sonucuna varmak; ya da tam tersi, nakit planında hiç hesaba katmamak.
