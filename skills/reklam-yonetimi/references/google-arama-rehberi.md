# Google Arama Rehberi

Google Ads arama kampanyaları için niyet öncelikli çalışma kuralları: ilk paranın nereye gideceği, hesabın nasıl kurulacağı, eşleme türlerinin ne zaman gevşetileceği ve akıllı teklifin (Smart Bidding) değersiz form doldurmalara değil gelire nasıl yöneltileceği. Orijinal B2B hesapları için yazılmıştır; e-ticaret ve yerel hizmet için farklılaşan yerler ayrıca not edildi. RSA (duyarlı arama reklamı) üretimi için [rsa-cikti-kurallari.md](rsa-cikti-kurallari.md).

## İçindekiler

- Niyet merdiveni
- Marka teklifi ve durdurma testi
- Önce yakala, sonra yarat
- Hesap yapısı
- Anahtar kelimeler ve eşleme türleri
- Negatif anahtar kelimeler (Türkçe ekler ve karaktersiz yazım dâhil)
- Haftalık arama terimleri rutini
- Dönüşüm hacmine göre teklif
- Çevrimdışı dönüşümler
- Kalite Puanı ve açılış sayfaları
- Performance Max
- Türkiye notları
- Ölçütler ve haftalık karne

## Niyet merdiveni

Harcama basamak basamak açılır; bir basamak ancak alttaki gerçek satışa veya nitelikli müşteri adayına (lead) dönüştüğünü kanıtlayınca açılır:

1. **Marka:** "seni istiyorlar" (marka adı, marka + fiyat, marka + giriş). En ucuz tıklama, en yüksek dönüşüm. Hep açık.
2. **Yüksek niyetli, marka dışı:** satın almaya hazır ("ön muhasebe programı", "en iyi kargo entegrasyonu", "erkek deri bot"). Kârın geldiği yer; bütçenin çoğu burada durur.
3. **Rakip:** alternatif değerlendiren ("[rakip] alternatifi"). Tıklama pahalı, dönüşüm düşük; seçici çalıştır. Türkiye'de rakip markasıyla reklam vermenin ciddi bir sınırı var, aşağıdaki "Türkiye notları"na bak.
4. **Problemin farkında:** problemi var, alışverişte değil ("e-ticarette iade nasıl azaltılır"). Geri ödeme süresi uzun; yalnız 1. ve 2. basamak çalıştıktan sonra.
5. **Talep yaratma / bilinirlik:** geniş eşleme, görüntülü reklam, YouTube. En son, artan bütçeyle.

**Basamak atlama.** Yüksek niyet kanıtlanmadan geniş harcamaya geçmek, CRM'de (müşteri ilişkileri yönetimi sistemi) hiçbir şey birikmeden bütçe yakmanın en kısa yoludur.

## Marka teklifi ve durdurma testi

Varsayılan olarak markana teklif ver; vermezsen rakipler verebilir ve bedelini tıklamayla değil kaybedilen satışla ödersin. İstisna: tek teklif veren sensen ve organik sonuçlar sayfanın tamamını kaplıyorsa markayı durdurmayı test et ve yalnız ücretli dönüşümleri değil, **toplam marka dönüşümlerini (ücretli + organik)** izle. Toplam yerinde duruyorsa kendi organik trafiğini yiyordun; düşüyorsa geri aç. Marka bütçesine tavan koy; çoğu zaman az bütçe ister ve ortak bütçede her şeyi yer (aşağıda).

## Önce yakala, sonra yarat

Arama, **var olan talebi toplar**; talep yaratamaz. Kategorinde arama hacmi neredeyse sıfırsa bunu açıkça söyle ve bütçeyi kimsenin yazmadığı kelimelere zorlamak yerine yukarı akışa (Meta, YouTube, TikTok; B2B'de LinkedIn) kaydır. Talep sosyal mecralarda doğar; arama, o talebin indiği yerdir.

## Hesap yapısı

En küçük işe yarar ayrım; her biri **kendi bütçesiyle**:

- **Marka** (kendi bütçesi; asla ortak değil)
- **Marka dışı yüksek niyet** (tek kampanya, çözüme göre temalı reklam grupları)
- **Rakip** (kendi bütçesi ve mesajı; tıklama ve dönüşüm ekonomisi farklı; yalnız hukuken uygunsa, aşağıya bak)
- **Yeniden pazarlama** (aramadan ayrı)

Neden ayrı bütçe: ortak bütçede en ucuz ve en çok dönüşen kampanya (hep marka) veri toplaman gereken kampanyaları aç bırakır. Hesap kâğıt üzerinde kârlı görünür, önemli olan her yerde kördür.

- **Temalı reklam grupları, tek kelimelik gruplar değil:** aynı niyeti paylaşan ve tek bir vaatle cevaplanabilen 5-15 yakın kelime. İki kelime farklı açılış sayfası veya değer önerisi istiyorsa grubu böl. Reklam grubu başına 2-3 RSA.
- **Birleştirme kuralı (pratisyen eşiği):** ayda ~15-30 dönüşüme ulaşamayan bir kampanya akıllı teklifi besleyemez; birleştir. Düşük hacimli hesaplarda az ama iyi beslenen kampanyalar, ayrıntılı yapılardan iyidir.
- **Her yeni arama kampanyasında kontrol edilecek ayarlar:** Arama Ağı iş ortaklarını ve Görüntülü Reklam Ağı'nı kanıtlanana kadar kapat. Konum seçeneğinde varsayılan "Varlık veya ilgi"dir; yalnız hedef bölgede bulunan veya düzenli olarak bulunan kişilere göstermek için "Varlık"ı seç ([Google Ads: konum seçenekleri](https://support.google.com/google-ads/answer/1722038), İngilizce). Yerel hizmette (tek il veya ilçe) bu ayar israfın büyük kısmını keser.
- **Dil hedeflemesi değişiyor:** Google'a göre arama ağında kullanıcının dilini arama teriminin dili, dil ayarları ve tercihlerinden çıkarıyor; Eylül 2026'dan itibaren arama kampanyalarında kampanya düzeyindeki dil ayarı kaldırılıyor ve reklamlar kendi dillerine göre eşleşiyor ([Google Ads: dil hedeflemesi](https://support.google.com/google-ads/answer/1722078), İngilizce). Sonuç: Türkçe aramalara Türkçe reklam metni yaz; Türkiye'deki İngilizce aramalar (örneğin yazılım kategorilerinde) için ayrı İngilizce reklam gerekir.
- **Kendinle yarışma:** aynı kelimenin aynı eşleme türüyle birden fazla reklam grubunda olması verini böler ve hesabının içinde kendine karşı teklif verdirir. Her sorguyu tek bir eve yönlendirmek için negatifleri kullan.

## Anahtar kelimeler ve eşleme türleri

Kelimeleri **alıcının problemi nasıl anlattığından** topla (satış görüşmelerindeki dil, kendi arama terimleri raporun, rakip reklam metinleri, pazaryeri arama çubuğu önerileri), ürünü senin nasıl anlattığından değil. Ayda 50 aranan ve niyeti net bir kelime, 5.000 aranan karışık niyetli bir kelimeyi yener. Her kelimeyi niyet basamağıyla etiketle.

**Eşleme türü sırası:**

1. Yüksek niyetli terimlere **Sıralı + Tam eşleme** ile başla (tam eşleme de yakın varyasyonları kapsar; sıralı eşleme düşük hacimde ana araçtır), hacim düşükken manuel TBM (tıklama başı maliyet) veya Dönüşümleri Artır.
2. Arama terimleri raporunu her hafta incele (aşağıdaki rutin).
3. **Geniş eşlemeye ancak** şu üçü birlikte varsa geç: kampanyada ayda 30+ dönüşüm, akıllı teklif açık ve sıkı bir negatif listesi. Üçü olmadan geniş eşleme, Google'a bağıştır (pratisyen kuralı).

**Arama için AI Max** aynı kapıdan geçer. Google'a göre AI Max arama terimi eşlemesini genişletir, başlık ve açıklamaları aramaya göre özelleştirir ve kullanıcıyı niyetine daha uygun bir açılış sayfasına gönderebilir (nihai URL genişletmesi) ([Google Ads: AI Max](https://support.google.com/google-ads/answer/15910366), İngilizce). Bu, alıcının kariyer sayfasına veya bir blog yazısına inmesine de yol açabilir. Denersen: reklam trafiği almaması gereken URL'leri hariç tut, seçtiği arama terimlerini ve açılış sayfalarını haftalık rutinde incele ve AI Max'siz bir kampanyayla karşılaştır.

## Negatif anahtar kelimeler

Kurulumda uygulanacak başlangıç listeleri (her biri hem Türkçe karakterli hem karaktersiz yazımıyla):

- **Genel çöp:** bedava, ücretsiz / ucretsiz, ucuz, iş ilanı / is ilani, maaş / maas, kariyer, staj, eleman, öğrenci / ogrenci, kurs, ders, eğitim / egitim, sertifika, pdf, şablon / sablon, ekşi / eksi, vikipedi, giriş / giris (marka kampanyası hariç), ikinci el (yeni ürün satıyorsan). E-ticarette "ücretsiz kargo" gibi değerli aramaları kesmemek için "ücretsiz"i geniş negatif yerine dikkatle ekle.
- **Araştırma niyeti:** nedir, nasıl yapılır / nasil yapilir, örnek / ornek, anlamı / anlami, tanımı / tanimi.
- **Kategori çakışmaları:** kategorinin alakasız bir kategoriyle paylaştığı terimler ("satış ekibi yazılımı" satıyorsan "çalışan bağlılığı").
- **Marka dışı kampanyalarda kendi markan negatif olarak:** marka trafiğini ait olduğu marka kampanyasına yönlendirir.

**Eşleme mekaniği tuzağı:** Google'a göre negatif geniş eşleme, negatifin bütün kelimeleri aramada (herhangi bir sırayla) varsa engeller; negatif sıralı eşleme kelimeler aynı sırada birlikteyse, negatif tam eşleme yalnız aramanın kendisi tam olarak bu ise engeller. Yani negatif geniş "ücretsiz deneme" tek başına "ücretsiz"i **engellemez**. Daha önemlisi: **negatif anahtar kelimeler yakın varyasyonlarla eşleşmez** ([Google Ads: negatif anahtar kelimeler](https://support.google.com/google-ads/answer/2453972), İngilizce). Türkçede bunun bedeli büyüktür: "ücretsiz" negatifi "ucretsiz" yazımını, "kurs" negatifi "kursu", "kursları" gibi ekli halleri kendiliğinden kapsamaz. Engellemek istediğin her kelimenin karaktersiz yazımını (ı→i, ş→s, ğ→g, ü→u, ö→o, ç→c) ve sık ekli hallerini ayrıca ekle; tekil/çoğul ve eş anlamlılar da öyle.

**Fazla negatifleme:** her negatif erişimi daraltır ve düşük hacimde hızla birikir. Açıkça yanlış olanı negatifle, yalnızca belirsiz olanı değil; belirsiz bir terim kesilmeden önce daha fazla veriyi hak eder.

## Haftalık arama terimleri rutini

Haftada bir, her kampanya için üç tur:

1. **İsraf:** harcaması olan (3+ tıklama) ve dönüşümü sıfır olan terimler → alakasız olanları negatifle (önce [google-ads-verisini-okumak.md](google-ads-verisini-okumak.md)'deki başa baş dönüşüm oranı hesabını yap).
2. **Kazananlar:** dönüşen ama henüz anahtar kelime olmayan arama terimleri → doğru reklam grubuna tam veya sıralı eşlemeyle ekle.
3. **Kayma:** yanlış ama komşu anlamları çeken geniş veya sıralı eşlemeler → eşleme türünü daralt veya kaymayı negatifle.

## Dönüşüm hacmine göre teklif

| Kampanyada aylık dönüşüm | Strateji (pratisyen eşikleri) |
|---|---|
| 0-15 | Manuel TBM veya Dönüşümleri Artır (hedefsiz) |
| 15-30 | Dönüşümleri Artır |
| 30+ ve istikrarlı | Hedef EBM (edinme başına maliyet); son 30 günün gerçekleşen değerine eşit veya biraz üstünde |
| Gerçek gelir değerleri geri akıyor | Hedef ROAS (reklam harcamasının getirisi) |

Pratik kurallar: hedef EBM'yi gerçekleşene yakın koy; aşırı düşük bir hedef teslimi boğar. Hedefleri küçük adımlarla (orijinal pakete göre ±%10-15) değiştir ve sonucu sabırla oku. Google'a göre "Öğreniyor" durumu yalnız büyük yapısal değişikliklerde görünür (yeni veya yeniden etkinleştirilmiş teklif stratejisi; stratejiye kampanya, reklam grubu veya kelime eklenip çıkarılması; optimize edilen dönüşüm hedeflerinde önemli değişiklik) ve en fazla 7 gün sürer; bütçe, hedef ve kreatif değişiklikleri bu durumu tetiklemez ama performansın yeni hedefe oturması 1-2 dönüşüm döngüsü alır. Google, performansı 2 dönüşüm döngüsü veya 2 hafta (hangisi uzunsa) üzerinden, dönüşüm gecikmesini hesaba katarak değerlendirmeyi öneriyor ([Google Ads: Smart Bidding öğrenmesi](https://support.google.com/google-ads/answer/13020501), İngilizce). Yani öğrenme penceresinde panikle düzenleme yapma.

Bütçe mekaniği: Google'a göre bir kampanya trafik dalgalanmalarından yararlanmak için bir günde ortalama günlük bütçesinin iki katına kadar harcayabilir; ay sonunda ise ortalama günlük bütçenin 30,4 katından fazla harcamaz ([Google Ads: günlük maliyetin bütçeyi aşması](https://support.google.com/google-ads/answer/1704443), İngilizce). Tek gündeki aşım normaldir. Bütçeyle sınırlanan ve dönüşen bir kampanyada bütçeyi artırmak çoğu zaman EBM'yi *düşürür*, çünkü sınırlanmış akıllı teklif kötü çalışır (pratisyen gözlemi).

## Çevrimdışı dönüşümler

B2B ve yüksek tutarlı hizmetlerde (kurulum, eğitim, emlak, otomotiv) tek en etkili hamle: **CRM sonuçlarını** (nitelikli lead, teklif, kazanılan satış) gerçek değerleriyle Google'a geri göndermek; GCLID ile çevrimdışı dönüşüm içe aktarımı veya yerel bir CRM entegrasyonuyla. O zamana kadar akıllı teklif form doldurmalara göre optimize eder ve sana çöp lead alır (lead kalitesi tuzağı için [b2b-ucretli-reklam-rehberi.md](b2b-ucretli-reklam-rehberi.md)). B2B tıklamaları aylar içinde satışa döner; platformdaki dönüşüm sayıları tek başına gerçeği söylemez. Her ay CRM ile uzlaştır; CRM kazanır. Kurulum mekaniği: `pazarlama:donusum-takibi` → `references/google-ads.md`.

Türkiye'de pek çok satış WhatsApp veya telefonla kapanır; o kanaldan gelen satışları da (sipariş numarası ve GCLID eşleştirilerek) aynı yoldan geri gönder, yoksa Google en iyi kampanyanı göremez.

## Kalite Puanı ve açılış sayfaları

Google'a göre Kalite Puanı anahtar kelime düzeyinde 1-10 arası bir **teşhis aracıdır**; beklenen tıklama oranı, reklam alaka düzeyi ve açılış sayfası deneyiminden oluşur ve açık artırmada doğrudan girdi olarak kullanılmaz ([Google Ads: Kalite Puanı](https://support.google.com/google-ads/answer/6167118), İngilizce). Düşük puan, aynı konum için daha fazla ödediğinin işaretidir; **teklifi artırmadan önce zayıf bileşeni düzelt.** Etkili açılış sayfası kuralları: mesaj uyumu (sayfa başlığı reklamın vaadini ve sorguyu yansıtır, genel bir ana sayfa değil); sayfa başına tek iş ve tek çağrı; hız; ekranın üst kısmında kanıt. **Form uzunluğu bir niyet kapısıdır:** kısa form düşük kalitede hacim, uzun ve nitelendirici form daha az ama daha iyi lead getirir; dönüşüm olarak neyi geri gönderdiğine göre seç. Ayrıntı: `pazarlama:donusum-optimizasyonu`.

## Performance Max

Değer sıralaması: **marka araması > marka dışı yüksek niyetli arama > yeniden pazarlama > Performance Max (PMax) > geniş talep yaratma** (B2B için; e-ticarette PMax çoğu zaman ürün feed'iyle en önemli kampanyalardan biridir, aşağıya bak). PMax bütçeyi ancak daha ucuz ve net kazançlar tükendikten sonra hak eder. B2B'de onu asla ilk kampanya olarak, zayıf takiple veya çok küçük bütçeyle açma.

Açtığında korkuluklar:

- **Marka hariç tutmaları:** Google'a göre PMax'te marka hariç tutmaları yalnız Arama, Alışveriş ve YouTube arama envanterine uygulanır; istersen Alışveriş reklamlarının hariç tutulan markaların aramalarında görünmeye devam etmesine izin verebilirsin ([Google Ads: marka hariç tutmaları](https://support.google.com/google-ads/answer/14505308), İngilizce). Bunu yapmazsan PMax marka aramasını yiyip krediyi üstlenebilir.
- Birinci taraf verilerinden kitle sinyalleri; ilk günden negatif anahtar kelimeler (hesap düzeyinde); ölçeklemeden *önce* içe aktarılmış çevrimdışı dönüşümler.
- PMax lead'lerinin CRM kalitesini kampanya bazında kontrol et: arama lead'lerinin yarısı oranında satışa dönüyorsa PMax ucuz görünür ama pahalıdır.
- Kendi videonu ver; vermezsen Google varlıklarından otomatik video üretebilir (orijinal pakete göre; güncel davranışı Google'ın PMax belgesinden kontrol et).

Arama ile çakışmayı rutin olarak kontrol et. Orijinal paketin aktardığına göre, bir PPC aracı satıcısı olan Optmyzr'ın Şubat 2025'te yönettiği 503 hesapta yaptığı çalışmada hesapların %91'inde arama ile PMax arasında birebir anahtar kelime çakışması bulunmuş. Bu çakışmanın ne kadar yaygın olduğunu ölçer, maliyetini değil. Kendi hesabında boyutunu ölçmek için PMax arama terimi içgörülerini arama kelimelerinle karşılaştır ve aramanın daha ucuza kazanacağı marka ve yüksek niyet terimlerine bak.

## Türkiye notları

- **Rakip markasıyla arama reklamı:** Türkiye'de, rakibin elektronik ticaret bilgi sistemine (ETBİS) kayıtlı alan adının ana unsurunu oluşturan tescilli markasını onun izni olmadan anahtar kelime olarak kullanıp arama motorunda reklam vermek yasaklanmıştır. Rakip basamağını açmadan önce `pazarlama:pazarlama-mevzuati` → `references/pazaryeri-ve-vergi.md` dosyasını oku. Reklam metninde rakibin adını kullanmak da karşılaştırmalı reklam kurallarına takılır (`references/reklam-ve-etkileyici.md`). Bu bir özettir, hukuki tavsiye değildir. Google'ın kendi marka politikası ayrıca uygulanır.
- **Alışveriş reklamları:** Google, Rekabet Kurulu kararının ardından 10 Ağustos 2020'den itibaren Alışveriş reklamlarını Türkiye'deki Google Arama sayfalarından kaldırdığını duyurdu ([Google Türkiye blogu](https://blog.google/intl/tr-tr/sirket-haberleri/googledan-haberler/2020_07_google-alisveris-reklamlari-ile-ilgili29)). Merchant Center ise Türkiye'yi Türk lirasıyla desteklenen ülkeler arasında ve Alışveriş sekmesi kullanılabilir olarak listeliyor ([Merchant Center: desteklenen ülkeler](https://support.google.com/merchants/answer/160637), İngilizce). Ürün reklamlarının bugün Türkiye'de hangi yüzeylerde göründüğünü varsayma; hesabındaki yerleşim raporlarından ve Google'ın güncel resmî sayfalarından kontrol et. Ayrıntı: [google-ads-denetim-listesi.md](google-ads-denetim-listesi.md).
- **Para birimi kalıcıdır:** Google'a göre hesap para birimi hesap kurulurken kalıcı olarak belirlenir ve sonradan değiştirilemez; farklı para birimi için yeni hesap gerekir ([Google Ads: para birimi ayarları](https://support.google.com/google-ads/answer/9842104), İngilizce). Türkiye'de faturalanacaksan hesabı TRY ile aç.
- **Enflasyon ve TL:** TBM ve EBM'yi TL olarak yıldan yıla karşılaştırma; dönüşüm oranı, ROAS ve marja göre EBM tavanı gibi oranlara bak, hedefleri aylık gözden geçir.

## Ölçütler ve haftalık karne

Orijinal pakette ABD B2B SaaS arama hesapları için pratisyen aralıkları var (marka TO %8-20, dönüşüm oranı %15-40; marka dışı yüksek niyet TO %2-6, dönüşüm oranı %3-10). Türkiye için doğrulanmış bir karşılaştırma verisi yok; dolar bazlı maliyet aralıkları da Türkiye'ye taşınmaz. Kendi ilk 30 gününü çıpa olarak kullan.

Haftalık karne, tam olarak sekiz sayı: harcama · lead veya sipariş · lead/sipariş başı maliyet · lead'den nitelikli lead'e oran (CRM'den; e-ticarette iade düşülmüş sipariş oranı) · nitelikli lead · nitelikli lead başı maliyet · arama gösterim payı · en çok israf eden arama terimleri. Teşhis: **Kaybedilen gösterim payı (bütçe)** ile **(sıralama)** farkı, sınırın para mı yoksa Reklam Sıralaması mı olduğunu söyler; farklı problemler, farklı çözümler. Sekiz sayı sağlıklı ve doğru yönde ilerliyorsa hesap sağlıklıdır.

---

*Çerçevenin kaynağı: orijinal pakete göre, başta Ivan Falco'nun ads-skills çalışması olmak üzere pratisyen rehberlerinden uyarlanmıştır. Eşikler ve ölçütler pratisyenlerin bildirdiği başlangıç noktalarıdır; kendi hesabına göre yeniden ayarla.*
