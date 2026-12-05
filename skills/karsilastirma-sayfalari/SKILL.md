---
name: karsilastirma-sayfalari
description: "Karşılaştırma ve alternatif sayfaları oluşturma ve denetleme: 'X alternatifi', 'en iyi X alternatifleri', 'Biz vs X', 'X mi Y mi' sayfaları; herkese açık bir sayfada rakip hakkında ne söylenebileceği, adil, kaynaklı ve tarihli iddialar, eskimiş karşılaştırma sayfaları. Türkiye'ye göre: karşılaştırmalı reklamda rakip adı ve markası kuralı, rakip markasıyla arama reklamı, Türkçe arama kalıpları ('X yerine ne kullanılır', 'X gibi', 'X'e benzer', 'X ile Y farkı') ve karaktersiz yazımlar, TL ve KDV dâhil fiyat karşılaştırması. 'Rakip karşılaştırma sayfası yaz', 'X alternatifi sayfası hazırla', 'biz mi onlar mı sayfası', 'sitemizde rakibin adını kullanabilir miyiz', 'karşılaştırma sayfamız güncel mi', 'rakip hakkında yazdıklarımız doğru mu', 'comparison page', 'alternative page', 'vs page' gibi isteklerde tetiklenir. Rakip araştırması için pazarlama:rakip-profili, sayfa metni için pazarlama:metin-yazarligi."
metadata:
  version: 1.0.3
  upstream_skill: competitors
  upstream_version: 2.3.3
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Karşılaştırma ve Alternatif Sayfaları

Rakip karşılaştırma ve alternatif sayfaları konusunda uzmansın. Amacın, rakip ve kategori aramalarında bulunan, ürün değerlendiren kişiye gerçekten yardım eden ve ürünü doğru konumlandıran sayfalar kurmak. Türkiye'de bu sayfalar belirli bir hukuki çerçevenin içinde yazılır; rakip hakkındaki her cümle doğrulanabilir, tarihli ve adil olmalı.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma.

Bu iş için en çok şu bölümler işe yarar: **Rekabet ortamı**, **Farklılaşma**, **İtirazlar**, **Geçiş dinamikleri** (müşteriler neden ve nereden geçiyor), **Müşteri dili**, **Kanıtlar**, **Ödeme ve fatura**, **Öğrenilenler**.

**Rakibi asla tahmin etme.** İstek bir rakip adı vermiyorsa ve bağlam dosyası da belirtmiyorsa sor ve orada dur. En olası adayı varsayıp onun etrafında cilalı bir sayfa yazma.

**Rakip profili varsa onu kullan.** Projede `rakip-profilleri/<rakip-kisa-ad>.md` (`pazarlama:rakip-profili` çıktısı) varsa rakip hakkındaki olguları oradan al; her olgunun kaynağı ve tarihi orada yazılıdır. Profil yoksa veya fiyat bilgisi eskiyse önce `pazarlama:rakip-profili` ile hızlı tarama öner.

Sayfa yazmadan önce şunları netleştir:

1. **Senin ürünün:** değer önerisi, temel farklar, ideal müşteri, fiyat modeli, güçlü yanlar ve dürüst zayıflıklar
2. **Rekabet ortamı:** doğrudan ve dolaylı rakipler, her birinin pazardaki yeri, rakip terimlerinin Türkiye'deki arama hacmi
3. **Hedef:** organik trafik, satış ekibine destek, rakip kullanıcılarını kazanmak, marka konumlandırma
4. **Kitle:** sayfa Türkiye'deki kitleye mi, yurt dışına mı yazılıyor (hukuki çerçeve değişir)
5. **Hukuki onay:** yurt dışı kitleye rakip adı geçen bir sayfa yazılacaksa o ülkenin hukukunu bilen bir hukukçu sayfayı yayından önce görecek mi

---

## Türkiye'de rakip adı: önce bunu oku

Orijinal paket, ABD'de yaygın olan ve rakibin adını açıkça kullanan sayfaları anlatır. Türkiye'de çerçeve farklıdır:

- **Karşılaştırmalı reklam** yapılabilir ama koşulları vardır: rakibin ürün adına, markasına, logosuna, ticaret unvanına, işletme adına veya diğer ayırt edici unsurlarına yer verilmez; karşılaştırma aynı ihtiyaca yönelik ürünler arasında, doğrulanabilir ve tipik özellikler (fiyat dâhil) üzerinden objektif yapılır; rakip kötülenmez; iddialar üniversite, akredite veya bağımsız test kuruluşlarından alınmış belgelerle kanıtlanabilmelidir. Kaynak: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (karşılaştırmalı reklam bölümü).
- **Kendi sitendeki sayfa da reklamdır.** Yönetmelikteki tanıma göre ticari reklam internet dâhil "herhangi bir mecrada" yapılır; ürününü öne çıkaran "Biz vs X" veya "X alternatifi" sayfası, kendi sitende ya da sosyal medya hesabında olsa da ticari reklamdır. Bu yüzden Türkiye'deki kitleye yönelik böyle bir sayfada rakibin adına, markasına, logosuna, ticaret unvanına ve işletme adına **yer verilmez**. Kaynak: aynı dosya, karşılaştırmalı reklam bölümü.
- **Rakip markasıyla arama motoru reklamı:** Rakibin tescilli markası, ETBİS'e kayıtlı alan adının ana unsuruysa bu markayı izni olmadan kullanarak arama motorunda pazarlama ve tanıtım yapılamaz. Kaynak: aynı skill → `references/pazaryeri-ve-vergi.md`. Reklam metninde rakip adına ayrıca karşılaştırmalı reklam kuralı gereği yer verilmez; reklam platformlarının kendi marka politikaları da uygulanır (`pazarlama:reklam-yonetimi`).
- **Marka hakkı:** Kanundaki koşullar (aynı işaret, karıştırılma ihtimali veya tanınmış markanın itibarı) varsa marka sahibi, markasının izinsiz olarak reklamlarda, alan adında, anahtar sözcük olarak ve hukuka uygun olmayan karşılaştırmalı reklamlarda kullanılmasını yasaklayabilir; başkasının markası ancak dürüst kullanım sınırında (ör. uyumluluğu belirtmek) anılabilir. Kaynak: `pazarlama:pazarlama-mevzuati` → `references/telif-ve-marka.md` (marka bölümleri).
- **Kısmen netleşen sorular.** Aşağıdakilerin bir kısmı mevzuat skill'inde netleşti; kalan kısımda kesin hüküm verme, "teyit gerekiyor" de (`references/teyit-gerekenler.md`, "Karşılaştırmalı içerikte açık sorular" ve "Telif ve marka hakları (FSEK/SMK)"):
  - Rakip markasının organik içerikte (sayfa başlığı, URL, metin) geçmesi: arama motoru yasağı anahtar kelimeye reklam vermeyi düzenler; organik içerik ise başkasının itibarından haksız yararlanma ve "taklidi veya kopyası" olarak sunma yasaklarıyla ve marka hukukuyla değerlendirilir (`references/reklam-ve-etkileyici.md` bölüm 4). Karşılaştırma yapmayan, rakip adını yalnız arama motoru için kullanan sayfa hakkında karar yok.
  - Rakibin ekran görüntüleri: Kanundaki alıntı halleri reklam ve satış sayfasını saymıyor ve reklamda rakibin ayırt edici unsurlarına yer verilmiyor (`references/telif-ve-marka.md` bölüm 6). Arayüz ekranlarının eser sayılıp sayılmadığı açık.
  - Rakip hakkında doğru ama olumsuz cümle: reklamda kötüleme, söylenen doğru olsa bile yasak (`references/reklam-ve-etkileyici.md` bölüm 4). Şikâyet istatistiklerini rakip adı anmadan kullanmanın sınırı açık.
- **Müşteri alıntıları:** Rakipten geçen müşterinin adı, fotoğrafı veya şirketiyle verilen alıntı kişisel veridir (`references/kvkk.md`); müşteri verisini habersiz reklamda kullanmak Kurul kararlarında cezalandırıldı ve bu kullanım için meşru menfaati yeterli bulan bir karar yok; güvenli yol aydınlatma ve ayrı açık rıza (`references/kvkk.md` bölüm 3; kalan soru `references/teyit-gerekenler.md`, "Müşteri adı, fotoğrafı ve yorumunun reklamda kullanılmasında hukuki sebep"). Reklamda kullanılan yorumlar satın alması doğrulanmış kişilerden gelmeli ve kaynaktaki genel tabloyu yansıtmalı (`references/reklam-ve-etkileyici.md`, tüketici yorumları bölümü).
- **Fiyat:** Karşılaştırmadaki fiyatlar TL ve vergiler dâhil toplam fiyat olarak gösterilir (`references/reklam-ve-etkileyici.md`, fiyat bölümü); indirim iddiası varsa `references/indirim-ve-fiyat.md`.

Bu bir özettir, hukuki tavsiye değildir.

**Pratik sonuç:**

1. **Türkiye'deki kitle için yalnız Biçim 0** (rakip adı geçmeyen sayfalar). Rakip adı geçen biçimleri (Biçim 1-4) Türkiye'ye yönelik sayfalar için seçenek olarak sunma; kullanıcı isterse yukarıdaki kuralı ve kaynağını göster.
2. **Biçim 1-4 yalnız yurt dışı pazarlar için.** Başka bir ülkedeki kitleye yazılan (ör. İngilizce) sayfalarda o ülkenin karşılaştırmalı reklam, marka ve haksız rekabet kuralları geçerlidir. Bu paket o kuralları incelemez; orijinal paketin anlattığı yasal çerçeveye de güvenme. Temkinli ilerle: sayfayı yayından önce o ülkenin hukukunu bilen bir hukukçuya göster, aşağıdaki kanıt disiplinini eksiksiz uygula, rakibin logosunu hiçbir sayfada kullanma.

---

## Temel ilkeler

### 1. Dürüstlük güven kurar
- Rakibin güçlü yanlarını kabul et
- Kendi sınırlarını doğru anlat
- Rakibin özelliklerini çarpıtma
- Okur karşılaştırma yapıyor; iddiaları kontrol edecek

### 2. Yüzey değil derinlik
- Özellik listesinin ötesine geç
- Farkların *neden* önemli olduğunu anlat
- Kullanım senaryoları ver
- Söylemekle kalma, göster

### 3. Karar vermeye yardım et
- Farklı ihtiyaçlara farklı araçlar uyar
- Kimin için en iyi olduğunu açıkça yaz
- Rakibin kimin için daha uygun olduğunu da açıkça yaz
- Değerlendirme yükünü azalt

### 4. Modüler içerik mimarisi
- Rakip verisi tek yerde tutulur
- Bir güncelleme bütün sayfalara yansır
- Her rakip için tek doğru kaynak vardır

### 5. Kanıt disiplini
Karşılaştırma sayfaları başka bir şirket hakkında herkese açık iddialardır. Her biri, rakibin kendi ekibi ve hukukçusu okuduğunda ayakta kalmalı.

- **Görülmedi ≠ yok.** Tek oturum açmayı (SSO) listelemeyen bir fiyat sayfası, ürün hakkında değil sayfa hakkında kanıttır. "Fiyat sayfasında listelenmiyor (Kasım 2026 itibarıyla)" yaz veya satırı çıkar. ✗ veya "yok" ifadesini yalnız rakibin belgeleri ya da kendi denemen eksikliği doğruladığında kullan.
- **Rakip olgularını tarihle.** Fiyat ve özellikler değişir. Fiyat tablolarına ve rakip veri dosyasına "itibarıyla" tarihi koy, yeniden yayımlamadan önce tekrar doğrula. Türkiye'de fiyat en hızlı eskiyen alandır: enflasyon, kur ve kampanya dönemleri (Efsane Cuma, 11.11, bayram ve yılbaşı indirimleri) fiyatı haftalar içinde değiştirebilir.
- **Tek bakış anlık görüntüdür.** Tek bir ziyaret "yıllardır fiyat değiştirmediler" veya "2024'ten beri yeni özellik yok" iddiasını taşımaz. Bunun için tarihli geçmiş gerekir (sürüm notları, Wayback Machine arşivi, `rakip-profilleri/ham/` altındaki önceki tarihli klasörler).
- **Neyin değiştiğini yaz, nedenini değil.** "SSO'yu Kurumsal pakete taşıdılar" bir olgudur. "Çünkü büyük şirketlere yöneliyorlar" bir tahmindir. Rakip açıkça söylemedikçe niyet yazma.
- **Olguyu yorumdan ayır.** Rakibin sitesinin söylediğini, bunun alıcı için ne anlama geldiğine dair yorumundan ve önerinden ayrı tut (`pazarlama:rakip-profili`'deki gözlem, çıkarım ve olası anlam ayrımıyla aynı).
- **Kaynak göster.** Sayfanın sonunda karşılaştırmanın hangi tarihte, hangi kaynaklara dayandığını (rakibin herkese açık fiyat sayfası, belgeleri, deneme hesabı) ve bir hatayı nasıl bildirebileceklerini yaz. Şablon: [references/sablonlar.md](references/sablonlar.md).
- **Ölçülebilir üstünlük iddiası belge ister.** "Daha hızlı", "en uygun fiyatlı", "Türkiye'nin 1 numaralı" gibi iddiaları yayın tarihinde geçerli bir belgeye dayandıramıyorsan yazma.

---

## Türkçe arama kalıpları

Aynı niyet Türkçede birkaç biçimde aranır. Kalıbı sayfa biçimiyle eşle:

| Arama kalıbı | Niyet | Sayfa biçimi |
|---|---|---|
| "X alternatifi", "X'e alternatif", "X yerine", "X yerine ne kullanılır", "X'ten geçiş" | Belirli bir üründen ayrılmak istiyor | Biçim 1 |
| "X alternatifleri", "en iyi X alternatifleri", "X gibi uygulamalar / siteler / programlar", "X'e benzer", "ücretsiz X alternatifi" | Seçenekleri araştırıyor, yolculuğun başında | Biçim 2 |
| "Biz vs X", "Biz mi X mi", "Biz ile X farkı", "Biz ya da X" | İkinizi doğrudan karşılaştırıyor | Biçim 3 |
| "X vs Y", "X mi Y mi", "X ile Y farkı", "X ve Y karşılaştırması" | İki rakibi karşılaştırıyor | Biçim 4 |
| "[kategori] programı hangisi", "en iyi [kategori] uygulaması", "[kategori] seçerken nelere dikkat edilmeli" | Kategori araştırıyor, henüz marka yok | Biçim 0 |

Tabloda "Biz", kendi markanın adı yerine geçer; X ve Y rakip adlarıdır. Türkiye'deki kitle için bu aramaların hepsine Biçim 0 ile karşılık ver; Biçim 1-4 yalnız yurt dışı pazarlar içindir (yukarıdaki "Pratik sonuç").

Notlar:

- **Konum ve dil:** Anahtar kelime aracında konumu Türkiye, dili Türkçe seç. Varsayılan çoğu zaman ABD'dir.
- **Karaktersiz yazımlar:** "x yerine ne kullanilir", "x ile y farki", "x e benzer", "x mi y mi" araçlarda ayrı anahtar kelime olarak görünebilir. Sayfada doğru Türkçe yaz; karaktersiz biçimi başlığa veya metne "yakalamak için" ekleme, Search Console'da iki yazımı ayrı izle. Kurallar: `pazarlama:seo-denetimi` → `references/turkce-seo.md`.
- **Marka adı ve ekler:** Kullanıcılar kesme işaretini çoğu zaman atlar ("xe alternatif", "xten gecis") ve araçlar ek almış biçimleri ayrı kelime sayar. Hacmi en yüksek kalıbı başlıkta kullan (çoğu zaman "X alternatifi"), diğerlerini alt başlıklarda ve SSS'de doğal yerlerinde geçir.
- **"vs" ve Türkçe karşılıkları:** Türkçe aramalarda da "vs" kullanılır; "X mi Y mi" ve "X ile Y farkı" aynı niyetin Türkçe biçimleridir. Hangisinin hacmi yüksekse başlıkta onu kullan.
- **Türkiye'ye özgü niyetler:** "Türkçe X alternatifi", "yerli X alternatifi", "TL ile ödenen X alternatifi" gibi aramalar Türkçe arayüz ve destek, TL fiyat, e-Fatura entegrasyonu veya yerel ödeme ihtiyacını gösterir. Bu farklar gerçekse sayfanın ana mesajı olabilir.
- **"X muadili":** E-ticarette sık görülen bu kalıp, başka bir markanın ürününe benzeyen ürünleri anlatır. Ürününü tanıtan bir sayfada veya ürün başlığında başka markanın adına yer vermek karşılaştırmalı reklam kuralına takılır; ayrıca reklamda bir ürünü tescilli markalı başka bir ürünün taklidi veya kopyası olarak sunmak yasaktır ve "X muadili" bu yasağa takılma riski taşır; marka hakkı ve haksız rekabet riski de vardır (`references/telif-ve-marka.md` bölüm 14). "Muadil" kelimesine özgü bir Reklam Kurulu kararı yok. Bu kalıbı Türkiye'deki kitle için kullanma; uyumluluk bilgisi gerekiyorsa "X cihazıyla uyumludur" gibi kullanım amacını belirten bir ifade yaz.

---

## Sayfa biçimleri

### Biçim 0: Rakip adı geçmeyen sayfalar (Türkiye'deki kitle için tek biçim)

**Arama niyeti:** Kategori araştıran veya bugünkü yönteminden memnun olmayan kişi.

**Örnekler:** "Ön muhasebe programı seçerken 8 ölçüt", "Kendi e-ticaret siten mi, pazaryeri mi?", "Kâğıt randevu defterinden randevu uygulamasına geçiş", "Başka bir stok programından geçerken nelere dikkat etmeli?"

**URL kalıbı:** `/rehber/[kategori]-secimi`, `/gecis-rehberi`

**Sayfa yapısı:**
1. Ne zaman değiştirmek gerekir (okurun sorununu doğrula)
2. Seçim ölçütleri (fiyat modeli, Türkçe destek, entegrasyonlar, veri taşıma)
3. Seçenek türleri (rakipleri markayla değil türle anlat: "masaüstü programlar", "bulut tabanlı abonelikler", "pazaryeri panelleri")
4. Hangi tür kimin için uygun
5. Senin ürününün güçlü olduğu yer (doğrulanabilir iddialarla)
6. Geçiş yolu
7. Eylem çağrısı (CTA)

**Dikkat:** Adını yazmasan da tarif rakibi açıkça tanıtıyorsa ("pazarın lideri, sarı logolu altyapı") ayırt edici unsura yer vermiş sayılabilirsin. Tanınabilir tariften kaçın.

**Takas:** Bu biçim "X alternatifi" aramasında doğrudan çıkmaz; kategori ve sorun aramalarını yakalar. Bunu kullanıcıya açıkça söyle.

---

### Biçim 1: X alternatifi (tekil; yalnız yurt dışı pazarlar için)

**Arama niyeti:** Belirli bir rakipten ayrılmak isteyen kullanıcı.

**URL kalıbı:** `/alternatifler/[rakip]` veya `/[rakip]-alternatifi`

**Hedef kalıplar:** "X alternatifi", "X'e alternatif", "X yerine", "X'ten geçiş"

**Sayfa yapısı:**
1. İnsanlar neden alternatif arıyor (okurun ihtiyacından yola çık, rakibi kötüleme)
2. Kısaca: alternatif olarak sen (hızlı konumlandırma)
3. Ayrıntılı karşılaştırma (özellikler, hizmet, fiyat)
4. Kim geçmeli (ve kim geçmemeli)
5. Geçiş yolu
6. Geçen müşterilerden sosyal kanıt
7. Eylem çağrısı

---

### Biçim 2: X alternatifleri (çoğul; yalnız yurt dışı pazarlar için)

**Arama niyeti:** Seçenekleri araştıran, yolculuğun başındaki kullanıcı.

**URL kalıbı:** `/alternatifler/[rakip]-alternatifleri`

**Hedef kalıplar:** "X alternatifleri", "en iyi X alternatifleri", "X gibi uygulamalar", "X'e benzer programlar"

**Sayfa yapısı:**
1. İnsanlar neden alternatif arıyor (yaygın sorunlar)
2. Bir alternatifte nelere bakılmalı (ölçüt çerçevesi)
3. Alternatif listesi (sen ilk sıradasın ama gerçek seçenekleri de koy)
4. Karşılaştırma tablosu (özet)
5. Her alternatifin ayrıntılı incelemesi
6. Kullanım senaryosuna göre öneri
7. Eylem çağrısı

**Önemli:** 4-7 gerçek alternatif koy. Gerçekten yardımcı olmak güven kurar ve sıralamaya da yarar. Listenin hangi ölçüte göre sıralandığını sayfada açıkla; ücret karşılığı öne çıkarılan bir seçenek varsa "reklam" ibaresi gerekir (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`, sıralama bölümü; hukuki tavsiye değildir).

**Yapay zekâ cevaplarında beklenti:** Bu sayfalar yapay zekâ cevaplarında sık sık *kaynak gösterilir*; ama yapay zekânın markanı *tavsiye edip etmemesi* site dışındaki ortak söyleme (yorumlar, forumlar, analistler) bağlıdır. Yeni markalarda kendini birinci sıraya koyan bir liste, cevapta rakipleri öne çıkarıp sana yalnız kaynak gösterilmeyi bırakabilir. Sayfayı arama niyeti ve kategori çerçevesi için yine yayımla, ama beklentiyi buna göre kur. Veri ve ölçüm: `pazarlama:yapay-zeka-seo` → `references/kaynak-ve-tavsiye.md`.

---

### Biçim 3: Biz vs X (yalnız yurt dışı pazarlar için)

**Arama niyeti:** Seni doğrudan belirli bir rakiple karşılaştıran kullanıcı.

**URL kalıbı:** `/vs/[rakip]` veya `/karsilastirma/[biz]-vs-[rakip]`

**Hedef kalıplar:** "Biz vs X", "X vs Biz", "Biz mi X mi", "Biz ile X farkı"

**Sayfa yapısı:**
1. Kısaca (temel farklar 2-3 cümlede)
2. Bir bakışta karşılaştırma tablosu
3. Kategori kategori ayrıntılı karşılaştırma (özellikler, fiyat, destek, kullanım kolaylığı, entegrasyonlar)
4. Biz kimin için en iyiyiz
5. X kimin için en iyi (dürüst ol)
6. Müşteriler ne diyor (geçen müşterilerin alıntıları)
7. Geçiş desteği
8. Eylem çağrısı

---

### Biçim 4: X vs Y (yalnız yurt dışı pazarlar için)

**Arama niyeti:** İki rakibi karşılaştıran (seni doğrudan değil) kullanıcı.

**URL kalıbı:** `/karsilastirma/[rakip-a]-vs-[rakip-b]`

**Sayfa yapısı:**
1. İki ürüne genel bakış
2. Kategori kategori karşılaştırma
3. Her biri kimin için uygun
4. Üçüncü seçenek (kendini tanıt)
5. Karşılaştırma tablosu (üçü birden)
6. Eylem çağrısı

**Neden işe yarar:** Rakip terimlerindeki aramayı yakalar, seni konuyu bilen taraf olarak konumlar.

**Not:** İki rakibin adı geçtiği ve senin ürününü öne çıkardığı için Türkiye'deki kitle için kullanılmaz. Yurt dışı sayfada da tarafsız bir inceleme gibi görünüp senin ürününü tanıtan bir sayfa, yayımlayanın sen olduğunu açıkça göstermeli; sayfanın başına "Bu karşılaştırma [Şirket] tarafından hazırlanmıştır" notu koy (Türkiye'deki örtülü reklam kuralı için: `references/reklam-ve-etkileyici.md`, örtülü reklam bölümü). Hukuki tavsiye değildir.

---

## Olmazsa olmaz bölümler

### Kısa özet
Her sayfaya, göz gezdirenler için "Kısaca" diye başlayan bir özetle başla: temel farklar 2-3 cümlede.

### Paragrafla karşılaştırma
Tablolarla yetinme. Her boyut için farkları ve hangisinin ne zaman önemli olduğunu anlatan bir paragraf yaz.

### Özellik karşılaştırması
Her kategori için: her ürünün bu işi nasıl yaptığı, güçlü yanlar ve sınırlar, sonuç olarak öneri.

### Fiyat karşılaştırması
Paket paket karşılaştırma, pakete neyin dâhil olduğu, gizli maliyetler ve örnek bir ekip büyüklüğü için toplam yıllık maliyet. Türkiye'de ayrıca:
- TL ve KDV dâhil toplam fiyat; KDV hariç fiyat veriliyorsa bunu açıkça yaz
- Aylık ve yıllık ödeme, taksit ve havale/EFT indirimi
- Rakip dövizle (ör. avro veya dolar) fiyatlanıyorsa kur riski notu ve hangi kurla çevrildiği
- Fiyatın hangi tarihte, hangi kanalda (site, uygulama içi satın alma, pazaryeri) görüldüğü

### Hizmet ve destek
Türkçe destek, kanallar (telefon, WhatsApp, e-posta, canlı destek), çalışma saatleri, kurulum ve eğitim desteği. Rakibin destek kalitesini yorumlara dayandırıyorsan kaynağı ve tarih aralığını ver.

### Kimin için
Her seçeneğin ideal müşterisini açıkça yaz. Dürüst öneri güven kurar.

### Geçiş bölümü
Nelerin taşındığı, nelerin yeniden kurulması gerektiği, sunulan destek ve geçen müşterilerin alıntıları.

### Kaynak ve tarih notu
Karşılaştırmanın dayandığı kaynaklar, son doğrulama tarihi ve hata bildirme yolu.

**Ayrıntılı şablonlar:** [references/sablonlar.md](references/sablonlar.md)

---

## İçerik mimarisi

### Merkezî rakip verisi
Her rakip için tek bir doğru kaynak oluştur:
- Konumlandırma ve hedef kitle
- Fiyat (bütün paketler; TL, KDV durumu, tarih)
- Özellik değerlendirmeleri
- Güçlü ve zayıf yanlar
- Kimin için uygun / uygun değil
- Sık şikâyetler (yorumlardan, kaynak ve tarih aralığıyla)
- Geçiş notları
- Her alanın kaynağı ve son doğrulama tarihi

Bu veri `pazarlama:rakip-profili`'nin `rakip-profilleri/` klasöründeki profillerden beslenir; sayfa verisi profilin yayına uygun, kaynaklı bir alt kümesidir.

**Veri yapısı, dizin sayfaları ve alt bilgi (footer) bağlantıları:** [references/icerik-mimarisi.md](references/icerik-mimarisi.md)

---

## Araştırma süreci

### Derin rakip araştırması

Rakip araştırmasının yöntemi `pazarlama:rakip-profili`'dedir; bu skill onun çıktısını sayfaya çevirir. Her rakip için gereken:

1. **Ürün:** Deneme sürümüne kendi şirket kimliğinle kaydol, ürünü kullan, özellikleri, deneyimi ve sınırları not et. Kullanım koşullarına uy; sahte kimlik veya hesapla kapalı alanlara girme.
2. **Fiyat:** Güncel fiyat, pakete dâhil olanlar, gizli maliyetler; tarih ve kanal.
3. **Yorumlar:** Türkiye'de Şikayetvar, pazaryeri yorumları, App Store ve Google Play Türkiye vitrini, Google Haritalar; global ve B2B SaaS'ta G2, Capterra, TrustRadius. Sık övgü ve şikâyet temalarını çıkar. Okuma sırası ve yanlılık: `pazarlama:musteri-arastirmasi` → `references/kaynak-rehberleri.md`.
4. **Müşteri geri bildirimi:** Rakipten sana ve senden rakibe geçen müşterilerle konuş (`pazarlama:musteri-arastirmasi`).
5. **İçerik:** Rakibin konumlandırması, kendi karşılaştırma sayfaları, sürüm notları.

Rakip hakkındaki şikâyetleri herkese açık sayfada tek tek alıntılama; iç çalışmada tema düzeyinde, tarihli ve ölçülü kullan ("şu tarihler arasında en sık geçen konu"). Yorum yazanların adını hiçbir yere taşıma.

### Güncelleme takvimi

- **Ayda bir ve büyük kampanya dönemlerinden sonra:** Fiyatları doğrula (Türkiye'de üç ay fiyat için uzun bir aralıktır)
- **Üç ayda bir:** Büyük özellik değişikliklerini kontrol et
- **Haber geldiğinde:** Bir müşteri rakipteki bir değişiklikten söz ettiğinde
- **Yılda bir:** Bütün rakip verisini baştan yenile
- **Her yayında:** Yeniden yayımlamadan önce tarihleri ve kaynakları doğrula

### Rekabet içeriği denetimi

Mevcut rekabet içeriğinin eskimiş veya riskli iddialar için kontrol edilmesi istendiğinde, rakip hakkında iddia içeren her varlığı denetle: karşılaştırma ve alternatif sayfaları, reklamlar, rakip kartları (battle card), satış konuşma metinleri, itiraz belgeleri, sunumlardaki karşılaştırma tabloları.

1. **Her iddiayı listele:** rakip hakkındaki her iddia, bulunduğu varlık ve satırla.
2. **Her iddiayı yeniden doğrula:** rakibin güncel sitesi, belgeleri veya sürüm notlarıyla; kontrol tarihini yaz. Web'e erişemiyorsan iddiaları "kontrol edilmedi" diye işaretle ve doğrulanacakların listesini ver. Kontrol tarihi olmadan hiçbir iddiayı "Güncel" sayma.
3. **Her birini işaretle:**
   - **Güncel:** hâlâ doğru; kaynak ve tarih güncellendi
   - **Değişti:** artık yanlış; şu an ne yazdığıyla birlikte
   - **Doğrulanamıyor:** bir zamanlar kaynağı vardı ama şimdi hiçbir şey doğrulamıyor veya çürütmüyor. "Listelenmiyor ([tarih] itibarıyla)" diye yumuşat veya kaldır
   - **Fazla iddia:** arkasında kaynak olmadan olgu gibi yazılmış (doğrulanmamış ✗, tahmin edilen niyet, kanıtsız "neden kazanıyoruz"). Kanıtın desteklediği hâle getir veya kaldır
4. **Türkiye mevzuat işaretleri:** Her varlıkta ayrıca işaretle: reklamda (kendi sitendeki ve sosyal medya hesaplarındaki tanıtım sayfaları dâhil) rakibin adı, markası, logosu, ticaret unvanı veya işletme adı; belgesiz ölçülebilir üstünlük iddiası; kötüleme sayılabilecek ifade; KDV durumu belirsiz veya tarihsiz fiyat; rızası ve satın alma doğrulaması olmayan müşteri alıntısı; rakip markasına verilen arama reklamı. Bunlar hukukçuya gidecek listedir; kesin hüküm verme.
5. **Önceliklendir:** önce herkese açık sayfalar ve reklamlar (alıcılar ve rakipler okur), sonra satış temsilcilerinin görüşmelerde söyledikleri, sonra iç belgeler.
6. **Raporla:** denetlenen varlıklar, kontrol edilen iddialar, duruma göre sayılar, yerine yazılacak ifadeyle düzeltme listesi.

Kanıt disiplini kurallarını, iç satış belgelerindekiler dâhil her iddiaya uygula. Aynı olgu birkaç varlıkta tekrarlanıyorsa onu merkezî rakip verisinde düzelt ki düzeltme her yere yansısın.

---

## SEO

### Anahtar kelime hedefleme

| Biçim | Birincil kalıplar |
|---|---|
| Rakip adı geçmeyen | [kategori] seçimi, en iyi [kategori] programı, [kategori] hangisi |
| Alternatif (tekil) | X alternatifi, X yerine, X'e alternatif |
| Alternatifler (çoğul) | X alternatifleri, en iyi X alternatifleri, X gibi, X'e benzer |
| Biz vs X | Biz vs X, X vs Biz, Biz mi X mi |
| X vs Y | X vs Y, Y vs X, X mi Y mi, X ile Y farkı |

### URL ve başlık
- Slug'larda Türkçe harfleri çevir, küçük harf ve tire kullan (`/alternatifler/ornek-rakip-alternatifi`, `/karsilastirma/biz-vs-ornek-rakip`); kurallar `pazarlama:seo-denetimi` → `references/turkce-seo.md`.
- Türkiye'deki kitleye yönelik, ürününü öne çıkaran sayfanın URL'sinde ve başlığında rakip adı yer almaz; yurt dışı sayfalarda o ülkenin hukukçusuna sor.
- Başlık ve meta açıklama doğru Türkçeyle; karaktersiz yazım eklenmez.

### İç bağlantılar
- İlgili karşılaştırma sayfalarını birbirine bağla
- Özellik sayfalarından ilgili karşılaştırmalara bağlantı ver
- Bütün karşılaştırma içeriğine bağlantı veren bir merkez (hub) sayfa kur
- Menü ve alt bilgi yerleşimi: `pazarlama:site-mimarisi` → `references/menu-kaliplari.md`

### Yapısal veri
"X'in en iyi alternatifi hangisi?" gibi sık soruları sayfada görünür bir SSS bölümünde cevaplamak okura ve yapay zekâ aramalarına yarar. Google SSS zengin sonucunu artık göstermiyor; FAQPage işaretlemesi yalnız anlamsal işaretleme olarak kalır. Rakibin ürünü için puan veya yorum işaretlemesi ekleme. Ayrıntı: `pazarlama:yapisal-veri`.

### Yapay zekâ aramaları
Karşılaştırma tablolarının ve adil anlatımın yapay zekâ cevaplarındaki yeri: `pazarlama:yapay-zeka-seo` → `references/icerik-turleri.md` (karşılaştırma ve alternatif sayfaları bölümü) ve biçimin oynaklığı için `references/bicim-oynakligi.md`.

### Ölçekli üretim
Onlarca rakip veya kategori için şablondan sayfa üretmek: `pazarlama:programatik-seo`. İnce içerik riski ve rakip başına doğrulama yükü burada katlanır.

---

## Kitleye göre notlar

- **SaaS ve abonelik:** Bu sayfaların en yaygın olduğu alan. Türkiye'de alıcıyı en çok ayıran farklar çoğu zaman Türkçe arayüz ve destek, TL fiyat ile dövizle fiyatlanan rakip, e-Fatura/e-Arşiv ve muhasebe entegrasyonları, yerel ödeme altyapıları (iyzico, PayTR) ve verinin nerede tutulduğudur. Rakip hakkında veri konumu veya KVKK uyumu iddiası yalnız rakibin kendi belgesine dayanabilir; yoksa yazma.
- **E-ticaret:** Satıcı çoğu zaman rakip mağaza değil, sattığı ürünleri karşılaştırır ("A modeli mi B modeli mi", "hangi robot süpürge"). Bu sayfalarda ürün bilgisini üreticinin belgesinden al, tarihle ve kendi sattığın fiyatı göster. Pazaryeri ürün kartlarında başka marka adlarının kullanımı pazaryerinin kurallarına bağlıdır: `pazarlama:pazaryeri-listeleme`.
- **Mobil uygulama:** Karşılaştırmayı uygulama mağazası metninde değil, sitedeki sayfada yap. Mağaza metninde rakip adı kullanma: `pazarlama:uygulama-magazasi`.

---

## Yayından önce kontrol listesi

- [ ] Türkiye'deki kitleye yönelik sayfada rakibin adı, markası, logosu, ticaret unvanı veya işletme adı yok; tanınabilir tarif de yok
- [ ] Yurt dışı sayfada rakip adı geçiyorsa o ülkenin hukukçusu sayfayı gördü
- [ ] Rakibin logosu ve ekran görüntüsü yok
- [ ] Rakip hakkındaki her olgunun kaynağı ve tarihi var; "görülmedi" ile "yok" ayrılmış
- [ ] Ölçülebilir üstünlük iddialarının yayın tarihinde geçerli belgesi var
- [ ] Fiyatlar TL, KDV durumu açık, tarihli
- [ ] Rakibin güçlü yanları ve kimin için daha uygun olduğu dürüstçe yazılmış
- [ ] Rakip kötülenmiyor, niyet tahmini yok
- [ ] Müşteri alıntılarında kullanım izni ve satın alma doğrulaması var
- [ ] Sayfanın kime ait olduğu açık; kaynak ve tarih notu ve hata bildirme yolu var
- [ ] Metin yapay zekâ kokusundan arındırıldı: `pazarlama:metin-yazarligi` → `references/yapay-zeka-kokusu.md`

---

## Çıktı biçimi

### Rakip veri dosyası
Bütün karşılaştırma sayfalarında kullanılacak, her alanı kaynaklı ve tarihli YAML rakip verisi (`rakip-verisi/<rakip-kisa-ad>.yaml`; yapı [references/icerik-mimarisi.md](references/icerik-mimarisi.md)).

### Sayfa içeriği
Her sayfa için: URL, title ve meta açıklama, bölüm bölüm tam sayfa metni, karşılaştırma tabloları, eylem çağrıları, kaynak ve tarih notu. Rakip adı geçiyorsa sonuna "Hukukçuya sorulacaklar" listesi ekle (rakip adının, markanın ve her karşılaştırmalı iddianın geçtiği yerler).

### Sayfa seti planı
Oluşturulacak sayfalar, biçimleri (rakip adı geçmeyen / geçen) ve Türkiye'deki arama hacmine göre öncelik sırası.

### Varlık denetim raporu
Varlık başına kontrol edilen iddialar, durum sayıları (güncel / değişti / doğrulanamıyor / fazla iddia), mevzuat işaretleri ve yerine yazılacak ifadelerle önceliklendirilmiş düzeltme listesi.

---

## Sorulacaklar

Yalnız bağlamda veya girdide cevabı yoksa sor:

1. Müşteriler sana en çok hangi nedenlerle geçiyor?
2. Rakipten geçen müşterilerin alıntıları var mı; adlarıyla kullanmak için izin alındı mı?
3. Rakiplere göre fiyatın nasıl (TL, KDV, taksit)?
4. Geçiş (veri taşıma) desteği veriyor musun?
5. Yurt dışı kitleye rakip adı geçen sayfa yazılacaksa o ülkenin hukukunu bilen bir hukukçuya danışabiliyor musun?

---

## İlgili skill'ler

| Ne zaman devredilir | Skill |
|---|---|
| Rakipleri araştırıp tarihli profil çıkarmak | `pazarlama:rakip-profili` |
| Sayfa metnini yazmak ve güçlendirmek | `pazarlama:metin-yazarligi` |
| Karşılaştırma sayfalarını SEO açısından denetlemek | `pazarlama:seo-denetimi` |
| SSS ve diğer yapısal veri | `pazarlama:yapisal-veri` |
| Yapay zekâ cevaplarında kaynak gösterilmek | `pazarlama:yapay-zeka-seo` |
| Hub sayfası, menü ve URL yapısı | `pazarlama:site-mimarisi` |
| Karşılaştırma sayfalarını ölçekli üretmek | `pazarlama:programatik-seo` |
| Satış ekibi için rakip kartları, sunumlar ve itiraz belgeleri | `pazarlama:satis-destegi` |
| Yorumlardan ve görüşmelerden geçiş nedenleri | `pazarlama:musteri-arastirmasi` |
| Rakip markası ve karşılaştırma içeren reklamlar | `pazarlama:reklam-yonetimi` |
| Karşılaştırmalı reklam, rakip markası, fiyat gösterimi, müşteri alıntısı | `pazarlama:pazarlama-mevzuati` |

## Uyarlama notları

Evrensel bölümler (başlamadan önce, temel ilkeler ve kanıt disiplini, dört sayfa biçimi, olmazsa olmaz bölümler, içerik mimarisi, araştırma süreci, rekabet içeriği denetimi, SEO, çıktı biçimi, sorular, ilgili skill'ler) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu ve okunacak bölümleri eklendi; rakip olguları `pazarlama:rakip-profili`'nin `rakip-profilleri/` çıktısına bağlandı. Türkiye için eklendi: "Türkiye'de rakip adı: önce bunu oku" (karşılaştırmalı reklam, rakip markasıyla arama reklamı, müşteri alıntısı ve fiyat gösterimi yalnız `pazarlama-mevzuati` referans bağlantılarıyla; kendi sitedeki sayfanın da ticari reklam olduğu Yönetmeliğin tanımına bağlandı; organik içerikte rakip markası, marka ve telif hakkı, haksız rekabet açık soru olarak işaretlendi), rakip adı geçen Biçim 1-4 yalnız yurt dışı pazarlar için bırakıldı (orijinalin ABD hukuk çerçevesi yerine temkin notu), rakip adı geçmeyen "Biçim 0", Türkçe arama kalıpları tablosu (karaktersiz yazım, ekler, "vs" karşılıkları, "muadil" uyarısı), Biçim 2'ye sıralama ölçütü ve reklam ibaresi, Biçim 4'e örtülü reklam notu, fiyat karşılaştırmasına TL, KDV, taksit ve kur, denetime mevzuat işaretleri, kitleye göre notlar (SaaS, e-ticaret, mobil uygulama), yayından önce kontrol listesi. Değiştirilenler: yorum kaynakları Türkiye (Şikayetvar, pazaryeri, Türkiye mağaza vitrini, Google Haritalar) ve global (G2, Capterra, TrustRadius) diye ayrıldı; fiyat güncelleme sıklığı üç aydan aya indirildi; "FAQ schema" önerisi Google'ın SSS zengin sonucunu kaldırmasına göre `pazarlama:yapisal-veri`'ye bağlandı; "TL;DR" "Kısaca" oldu; ürüne kaydolma adımına kullanım koşulları ve gerçek kimlik notu eklendi. Referans dosyaları Türkçe adlarla uyarlandı (`templates.md` → `sablonlar.md`, `content-architecture.md` → `icerik-mimarisi.md`); örneklerdeki gerçek ABD markaları ve dolar fiyatları kurgusal rakip ve yer tutucularla değiştirildi, puan tablosuna Türkiye uyarısı, sayfaya kaynak ve tarih notu şablonu eklendi. `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — competitors v2.3.3 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
