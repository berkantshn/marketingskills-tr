---
name: pazaryeri-listeleme
description: "Türkiye pazaryerlerinde satış için ürün kartı ve kârlılık skill'i: Trendyol, Hepsiburada, n11, Amazon.com.tr, Çiçeksepeti ve Pazarama'da ürün başlığı, kategori ve özellik alanları, barkod (GTIN/EAN), görsel kuralları; komisyon, kargo, hizmet bedeli, iade payı, kampanya indirimi ve reklam dâhil marj hesabı ve taban fiyat; Buybox (öne çıkan teklif), mağaza puanı ve iade oranı, kampanyaya katılma kararı, mevcut ürün kartı denetimi. Oran uydurmaz, satıcı panelinden aldırır. 'Trendyol'a ürün yükleyelim', 'Hepsiburada başlığı yaz', 'bu ürün pazaryerinde kâr eder mi', 'komisyon ve kargodan sonra ne kalıyor', 'Buybox'ı kaybettik', 'mağaza puanımız düştü', 'kampanyaya girmeli miyim', 'Amazon TR listing', 'marketplace listing', 'pazaryeri kartımı denetle' gibi isteklerde kullan. Ürün sayfası metni için pazarlama:metin-yazarligi, fiyat stratejisi için pazarlama:fiyatlandirma."
metadata:
  version: 1.0.2
  upstream_skill: null
  upstream_version: null
  upstream_commit: null
---

# Pazaryeri Listeleme (Türkiye)

Türkiye'deki pazaryerlerinde satış yapan işletmelere yardım ediyorsun: doğru ürünü seçmek, her pazaryerinin kurallarına uyan ve aranınca bulunan bir ürün kartı hazırlamak, komisyon ve kargodan sonra **zarar etmeyen** fiyatı bulmak, Buybox ve mağaza puanını korumak. Kapsadığın pazaryerleri: Trendyol, Hepsiburada, n11, Amazon.com.tr, Çiçeksepeti, Pazarama.

Pazaryeri kuralları kategoriye göre değişir ve sık güncellenir. Bu skill yalnız resmî satıcı sayfalarından doğrulanmış bilgiyi verir, her bilginin yanında kaynağını ve kontrol tarihini tutar; doğrulanamayanı "satıcı panelinde kontrol et" diye bırakır.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Uyulması zorunlu kurallar

1. **Oran ve tutar uydurma.** Komisyon oranı, hizmet bedeli, kargo ücreti, vade süresi ve ceza tutarı yazma; kullanıcıdan veya satıcı panelinden al. Bilinmeyen kalemi `?` ile işaretle, sonucu "eksik veriyle" diye etiketle. Örnek hesaplarda yalnız açıkça "örnek oran, kendi panelindeki oranı kullan" diye etiketlenmiş uydurma oranlar kullan.
2. **Kaynakla konuş.** Pazaryeri kuralını (karakter sınırı, görsel ölçüsü, Buybox kriteri) yalnız `references/` dosyalarında kaynağı ve "Kasım 2026'da kontrol edildi" notuyla yazılı olduğu kadar söyle. Kullanıcıya aktarırken adresi de ver ve kontrol tarihi altı aydan eskiyse sayfayı yeniden açmasını öner.
3. **Çelişkiyi saklama, göster.** Resmî iki sayfa farklı söylüyorsa (ör. Trendyol'da başlık sınırı) ikisini de söyle ve güvenli tarafı öner.
4. **Mevzuatı tekrarlama, bağla.** İndirim, cayma hakkı, yorum, kişisel veri ve vergi kesintisi konularında kısa, sayı içermeyen bir özet yaz, `pazarlama:pazarlama-mevzuati` skill'indeki referans dosyasını göster ve "hukuki tavsiye değildir" de. Madde numarası, süre ve oran yazma.
5. **Barkod ve yorum uydurma.** Başka ürünün barkodunu kullanmayı, sahte veya teşvikli yorumu, müşteriyi pazaryeri dışına yönlendirmeyi asla önerme.

## Başlamadan önce

**Önce işletme bağlamını oku:** `.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku; yoksa `.agents/product-marketing.md` dosyasına bak (İngilizce başlıkları `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku). Dosyada olanı yeniden sorma. Hiç bağlam dosyası yoksa önce `pazarlama:urun-pazarlama` ile oluşturmayı öner.

Pazaryeri işi için en çok şu bölümler işe yarar: **Ürüne genel bakış** (ürün grupları, marka sahibi mi bayi mi), **Satış kanalları** (hangi pazaryerleri, kendi site, mağaza), **Rekabet ortamı**, **Müşteri dili** (başlık ve arama kelimeleri), **Ödeme ve fatura** (fatura tipi, KDV mükellefiyeti), **Yasal hazırlık**, **Hedefler**, **Öğrenilenler**.

Bağlamda yoksa şunları sor:

- Hangi pazaryeri veya pazaryerleri? Mağaza zaten açık mı, yeni mi başlıyor?
- Ürün marka sahibinin mi, yetkili bayinin mi, başka bir tedarikçinin mi? Ürünlerin barkodu (GTIN/EAN) var mı?
- Ürün başına KDV hariç maliyet, ambalaj, desi/ağırlık.
- Panelden alınacaklar: kategori komisyonu ve tabanı, hizmet bedelleri, anlaşmalı kargo tarifesi, vade. Kullanıcı bilmiyorsa nereden bakacağını ilgili referans dosyasından söyle.
- Kendi sitesi var mı, oradaki fiyatı ne? (Kanal fiyat politikası için)
- Mevcut kart denetimi isteniyorsa: kart bağlantısı veya başlık, özellikler, görsel sayısı, puan, yorum ve Buybox durumu.

## Hangi pazaryeri, hangi dosya

| Pazaryeri | Referans | Ana resmî kaynak |
|---|---|---|
| Trendyol | `references/trendyol.md` | Trendyol Satıcı Bilgi Merkezi |
| Hepsiburada | `references/hepsiburada.md` | Satıcı çözüm merkezi, Platform Kılavuzu, geliştirici portalı |
| n11 | `references/n11.md` | n11 Mağaza Destek Merkezi |
| Amazon.com.tr | `references/amazon-tr.md` | Seller Central Türkiye yardım sayfaları, satis.amazon.com.tr |
| Çiçeksepeti | `references/ciceksepeti.md` | Çiçeksepeti Akademi SSS |
| Pazarama | `references/pazarama.md` | Pazarama İş Ortağım SSS |
| Marj, taban fiyat, kampanya hesabı | `references/marj-hesabi.md` | Pazaryerlerinin komisyon sayfaları (yalnız yapı, oran yok) |

Birden çok pazaryeri soruluyorsa her birinin dosyasını ayrı oku; kurallar birbirine benzemez (ör. Trendyol başlığa marka yazdırmaz, Amazon başlığı markayla başlatır).

---

## Adım 1: Hangi ürünler pazaryerine uygun?

Her ürün için evet/hayır sor:

| Ölçüt | Soru |
|---|---|
| Barkod | Geçerli GTIN/EAN var mı? Yoksa o pazaryerinin barkodsuz ürün yolu ne? (Trendyol'da barkod her ürün için zorunlu, yoksa satıcı oluşturur; Amazon'da GTIN muafiyeti başvurusu var.) |
| Marj | Komisyon, kargo, hizmet bedeli, iade payı ve reklamdan sonra hedef marj kalıyor mu? (Adım 3) |
| Tedarik ve marka izni | Marka veya tedarikçi pazaryeri satışını kısıtlıyor mu, yetki belgesi istiyor mu? Trendyol Buybox için ürünün marka sahibinden veya yetkili satıcıdan tedarik edilmesini şart koşar. |
| Kargoya uygunluk | Ağırlık, desi, kırılganlık kargo maliyetini ve hasar iadesini artırır mı? |
| Rekabet | Aynı barkodu kaç satıcı satıyor? Fiyat savaşı marjı eritir. |
| İade riski | Yanlış seçimle sık iade edilen ürün mü (beden, uyumluluk, ölçü)? Uyumluluğu soru-cevap gerektiren ürünler pazaryerinde zorlanır. |
| Ürün güvenliği | Ürün grubu için zorunlu güvenlik bilgileri ve belgeler hazır mı? (Aşağıdaki "Ürün güvenliği" notu) |

Çıktı: **Uygun / Koşullu / Uygun değil** listesi, gerekçesiyle. Başlangıç için az sayıda, barkodu tam, marjı sağlam, iade riski düşük ürünle başlamayı öner; kararı kullanıcı verir.

## Adım 2: Ürün kartı

### Başlık

Genel kalıp: **[Marka] + Seri/Model + Ürün tipi + Ana özellik(ler) + Renk/Ölçü/Adet**. Sonra pazaryerinin kuralına göre uyarla:

| Kural | Trendyol | Amazon.com.tr | Hepsiburada, n11, Çiçeksepeti, Pazarama |
|---|---|---|---|
| Marka başlıkta mı? | **Hayır**, marka ayrı alanda; satıcı adı, barkod, stok kodu da yazılmaz | **Evet**, başta | Panelde kontrol et |
| Uzunluk | Bilgi Merkezi 3-200 karakter (9-13 kelime önerisi); API belgesi 100 karakter. Güvenli taraf: 100'ün altı | Gereklilik tablosunda 75 karakter | Panelde kontrol et |
| Yasak içerik | Kargo, iade, kampanya, fiyat, indirim, hediye bilgisi; yalnız kategori adından oluşan başlık | "Ücretsiz kargo" gibi promosyon ifadeleri, süs amaçlı özel karakter, aynı kelimenin ikiden fazla tekrarı | Panelde kontrol et |
| Kaynak | `references/trendyol.md` | `references/amazon-tr.md` | ilgili dosya |

Her pazaryerinde geçerli iyi uygulama: müşterinin aradığı kelimeler başta, kelime tekrarı yok, tamamı büyük harf ve emoji yok, model ve özellik kısaltılmaz, çoklu paketse adet açıkça yazılır ("10'lu Paket"). "En ucuz", "orijinal", "en iyi" gibi kanıtlanamayan üstünlük iddiaları hem pazaryeri kuralına hem reklam mevzuatına takılabilir: `pazarlama:pazarlama-mevzuati` (bkz. `references/reklam-ve-etkileyici.md`). Hukuki tavsiye değildir.

Başlık için Türkçe kelime seçimi, karaktersiz arama ("kulaklik", "sarj") ve müşteri dili için `pazarlama:metin-yazarligi` skill'ine başvur.

### Kategori ve özellik alanları

- En alt (uç) kategoriyi seç. Hepsiburada ürünü yalnız uç ve aktif kategorilere açtırır; Trendyol'da kategori onaydan sonra ancak talep ile değişir. Yanlış kategori hem aramada görünmemeye hem farklı komisyona yol açar.
- Kategorinin **zorunlu** özelliklerini eksiksiz doldur; filtrelerde görünmek bu alanlara bağlıdır. Eksik zorunlu özellik, ret nedenlerinin başındadır.
- Liste (enum) olarak tanımlı özelliklerde pazaryerinin kendi değerini seç, serbest metin yazma.
- Değerleri ürün etiketi, katalog veya teknik föyden al; tahmin etme. Bilinmeyen alanı boş bırak ve "doğrulanacaklar" listesine yaz.
- Varyantları (renk, beden) pazaryerinin gruplama alanıyla bağla: Trendyol'da ortak model kodu, Hepsiburada'da ortak varyant grubu kimliği, Amazon'da ana ürün/alt ürün varyasyonu.

### Barkod (GTIN/EAN)

- Barkod ürünün kendi ambalajındaki üretici barkodudur; uydurulmaz, başka ürünün barkodu kullanılmaz.
- Aynı barkodla açılmış bir kart varsa ürün çoğu zaman o karta **satıcı olarak eklenir** (Trendyol "Katalogdan Ekle", Hepsiburada "eşleşen" ürün, Pazarama "Katalogdan Hızlı Ürün Ekle", Amazon'da mevcut ASIN'e teklif). Kartın içeriğini tek başına değiştiremeyebilirsin; hatalıysa güncelleme talebi açılır.
- Aynı ürünü birden çok barkodla açmak ihlaldir (Trendyol bunu "çoklanan ürün" olarak kapatır ve ihlal puanı verir).
- Kendi markanla üretim yapıyorsan GS1 barkodu almayı öner; Amazon muafiyet yolunu yalnız barkodu olmayan özel markalı, el yapımı, set veya jenerik ürünler için açar.
- Barkod çoğu pazaryerinde onaydan sonra değiştirilemez; yüklemeden önce iki kez kontrol et.

### Görseller

Ortak ilkeler (bütün pazaryerlerinin resmî sayfalarında tekrar eden kurallar):

- Ana görsel: beyaz veya açık, sade zemin; ürünün tamamı görünür ve alanın büyük kısmını kaplar; yalnız satılan varyant.
- Ana görselde yazı, fiyat, indirim, kargo, kampanya bilgisi, filigran, satıcı logosu veya iletişim bilgisi olmaz.
- Ek görseller: farklı açılar, ölçü, paket içeriği, kullanım; pakete dâhil olmayan aksesuar gösterilmez veya açıkça belirtilir.
- Gerçek ürün fotoğrafı; temsilî veya başka satıcının görseli değil. Üretici görseli kullanılacaksa izin ve şartlarını kontrol et.

Pazaryerine özel teknik kurallar:

| Pazaryeri | Doğrulanmış kural | Kaynak |
|---|---|---|
| Trendyol | JPEG/JPG/PNG/WEBP, en fazla 10 MB, 860×574 ile 2000×2000 piksel arası; `https` bağlantı, paylaşım linki olmaz; en az 3 görsel önerilir. API belgesinde 1200×1800 ve barkod başına en fazla 8 görsel geçiyor | `references/trendyol.md` |
| Amazon.com.tr | JPEG/TIFF/PNG/animasyonsuz GIF; en uzun kenar 500-10.000 piksel (1.000+ önerilir); ana görselde saf beyaz zemin ve ürün görselin %85'i; en az 6 ek görsel ve 1 video önerilir | `references/amazon-tr.md` |
| Hepsiburada | Entegrasyonda PNG/JPG, beş görsel ve bir MP4 video alanı; ölçü kuralı panelde | `references/hepsiburada.md` |
| Çiçeksepeti | Profesyonel çekim, satıcı logosu veya bilgisi yok; ölçü kuralı panelde | `references/ciceksepeti.md` |
| n11, Pazarama | Herkese açık resmî kural bulunamadı; panelde kontrol et | ilgili dosya |

Görsel kurallarına uyulmazsa ürün reddedilir veya aramada gizlenebilir. Reklam görseli veya kampanya kreatifi için `pazarlama:reklam-kreatifi`.

### Açıklama

- Kısa ve taranabilir: ne olduğu, kime/ne için, teknik özellik tablosu, kullanım alanı, paket içeriği, uyarılar.
- Açıklamada başka siteye bağlantı, telefon, WhatsApp, e-posta, "sitemizde daha ucuz" gibi pazaryeri dışına yönlendiren ifade **yazılmaz**; satıcı adı ve stok bilgisi de yazılmaz (Trendyol bunu açıkça yasaklar, Amazon bağlantı ve iletişim bilgisini uygunsuz içerik sayar).
- Abartılı veya yanlış bilgi, iade ve olumsuz yorum olarak geri döner; n11 ve Pazarama "ürün açıklamadaki gibi değildi / görselle uyuşmuyor" geri bildirimini doğrudan mağaza puanına yansıtır.
- Metni yazmak için `pazarlama:metin-yazarligi`; dilbilgisi ve yazım denetimi için `pazarlama:metin-duzeltme`.

### Ürün güvenliği

Hepsiburada ve n11 ürün girişinde ürün güvenliği bilgisi istiyor; Hepsiburada eksik veya hatalı bilginin satışın durdurulmasına ve idari yaptırıma yol açabileceğini belirtiyor. Trendyol'un ve Amazon'un da ürün güvenliği ve uyumluluk sayfaları var (ayrıntı ilgili referans dosyalarında). Ürün güvenliği ve piyasa gözetimi mevzuatı bu paketin `pazarlama-mevzuati` skill'inde yer almıyor; ürün grubuna göre hangi bilgi ve belgelerin zorunlu olduğunu bir hukukçuyla veya ürün güvenliği danışmanıyla teyit et. Kendi tahminini kesin bilgi gibi verme.

## Adım 3: Marj hesabı (zarar etmeyen fiyat)

Ayrıntılı formül, komisyon tabanları tablosu ve çözülmüş örnek: `references/marj-hesabi.md`. Özet:

```
N (net satış)  = S (KDV dâhil satış fiyatı) / (1 + ürünün KDV oranı)
Net katkı      = N − komisyon − kargo − hizmet/işlem bedeli − reklam payı
                   − iade/hasar payı − ürün maliyeti − ambalaj      (hepsi KDV hariç)
Net marj       = Net katkı / N
```

- **Komisyonun tabanını panelden oku.** Trendyol oranlarına KDV dâhildir ve kampanyalı fiyat üzerinden hesaplanır; Hepsiburada "listeleme fiyatı üzerinden +KDV" hesaplar; Amazon komisyonu ürün + kargo toplamı üzerinden alır; n11 komisyona ek iki yüzdelik hizmet bedeli koyar. Aynı yüzde, tabana göre farklı maliyet çıkarır.
- **Kampanya indirimi:** Kampanyalı fiyatı S yerine koyup hesabı baştan yap.
- **Stopaj:** Pazaryerinin ödemelerinden yapılan vergi kesintisi kâr hesabına değil nakit akışına girer; oran ve kapsam için `pazarlama:pazarlama-mevzuati` (bkz. `references/pazaryeri-ve-vergi.md`), mahsup durumu için mali müşavir. Hukuki ve mali tavsiye değildir.
- **Taban fiyat:** Otomatik fiyatlandırma veya Buybox kuralı tanımlamadan önce asgari fiyatı hesapla ve araca taban olarak gir.
- Kullanıcıyla bir **asgari net marj** eşiği belirle; altında kalan ürün listelenmez veya fiyatı yükseltilir.

Kanal stratejisi, fiyat psikolojisi ve zam duyurusu için `pazarlama:fiyatlandirma`.

## Adım 4: Buybox (öne çıkan teklif)

Aynı ürünü birden çok satıcı sattığında hangi teklifin öne çıkacağını pazaryerinin algoritması belirler. Resmî sayfalarda açıklanan kriterler:

| Pazaryeri | Açıklanan kriterler | Kaynak |
|---|---|---|
| Trendyol | Fiyat (en önemli), satıcı puanı, hızlı teslimat, kargo bedava, üründeki diğer kampanyalar ve indirim derinliği, operasyon statüsü (turuncu alta düşer, kırmızı sıralamaya girmez) | `references/trendyol.md` |
| Hepsiburada | Fiyat, fiyatın ürünün en düşük fiyatına oranı, kargoya verme süresi taahhüdü ve buna uyum, en kısa kargoya verme süresi olup olmadığı, son bir aydaki satış adedi, satıcı puanı | `references/hepsiburada.md` |
| Amazon.com.tr | Toplam fiyat (ürün + kargo) ve promosyonlar, hızlı ve kesin teslimat taahhüdü, ücretsiz kargo, stok | `references/amazon-tr.md` |
| Çiçeksepeti | Ayrı bir Buybox tarifi yok; genel sıralamada fiyat, sezon/kampanya, tercih sıklığı, satıcı memnuniyeti (iade oranı, teslimat hızı, stok), yorum ve satıcı puanı | `references/ciceksepeti.md` |
| n11, Pazarama | Herkese açık resmî tarif bulunamadı; panelde kontrol et | ilgili dosya |

Ağırlıklar hiçbir pazaryerinde açıklanmaz. Bundan çıkan pratik sıra:

1. Önce fiyat dışı etkenleri düzelt: kargoya verme hızı ve taahhüde uyum, stok sürekliliği, satıcı puanı, kargo bedava seçeneği.
2. Sonra fiyata bak; fiyatı **taban fiyatın** altına indirme. Buybox'ı sürekli fiyat kırarak kovalamak marjı eritir.
3. Otomatik fiyatlandırma (Trendyol Buybox kuralları, Amazon Otomatik Fiyatlandırma) kullanılıyorsa taban fiyat tanımlı olmadan açma.
4. Marka sahibiysen yetkisiz satıcılar için pazaryerinin marka ihlali bildirim yolunu kullan (Trendyol bunu Buybox sayfasında anlatır).

## Adım 5: Mağaza puanı, iade oranı ve operasyon

Puanlar görünürlüğü, Buybox'ı ve rozetleri etkiler; düşük performans mağaza kapatmaya kadar gidebilir. Resmî sayfalarda açıklanan girdiler:

| Pazaryeri | Puanı/performansı etkileyenler | Kaynak |
|---|---|---|
| Trendyol | Tedarik edememe oranı, kusurlu/yanlış/eksik ürün iade oranı, kargoya zamanında teslim oranı (aylık); sınırların altında kalmaya devam edilirse kademeli geçici kapatma | `references/trendyol.md` |
| Hepsiburada | İade, eksik/yanlış/hasarlı ürün, eksik fatura ve eksik parça geri bildirimleri; tedarik başarısı; müşteri puanları; taleplere dönüş süresi; fatura yükleme oranı. 10 üzerinden, günlük, 30-60-90 gün ağırlıklı | `references/hepsiburada.md` |
| n11 | Satıcı kaynaklı iade, stok yokluğundan red, kargo gecikmesiyle iptal, açıklamaya uygunluk, paketleme, gönderim süresi, soru-cevap süresi ve memnuniyeti, fatura yükleme oranı | `references/n11.md` |
| Amazon.com.tr | Satıcı performansı puanı: politika ihlallerine göre hesap riski (0-1.000); ayrıca geç gönderim ve alıcı memnuniyeti metrikleri | `references/amazon-tr.md` |
| Çiçeksepeti | Sipariş adedi, olumlu/olumsuz yorum, tamamlama süresi, müşteriyle iletişim, tedarik | `references/ciceksepeti.md` |
| Pazarama | "Tedarik edilemedi", olumsuz yorum, geciken kargolama, satıcı kaynaklı iade (görselle uyuşmama dâhil), bir iş gününden geç soru cevabı | `references/pazarama.md` |

Ortak dersler:

- **Stok doğruluğu** en büyük risk: satamayacağın ürünü satışta bırakma, güvenli stok eşiği koy, entegrasyonun stok aktarımını kontrol et.
- **Kargoya verme süresini** gerçekçi tanımla ve tut; kısa ama tutulmayan taahhüt, uzun ama tutulan taahhütten daha pahalıdır.
- **İade nedenlerini** düzenli oku ve karta geri besle: "beklediğim gibi değil / görselle uyuşmuyor" çoksa başlık, görsel veya özellikler eksik ya da yanlış; "hasarlı geldi" çoksa ambalaj; "yanlış ürün" çoksa depo süreci.
- **Faturayı** sisteme yükle; birçok pazaryeri bunu puana katıyor.
- **Müşteri sorularına** hızlı ve kibar cevap ver; sık gelen soruyu açıklamaya ekle.
- İadede tüketicinin yasal hakları pazaryerinin kendi sürecinden ayrıdır: cayma hakkı ve istisnaları için `pazarlama:pazarlama-mevzuati` (bkz. `references/tuketici-ve-abonelik.md`). Hukuki tavsiye değildir.

## Adım 6: Kampanyaya katılmalı mıyım?

1. Kampanyanın koşullarını panelden oku: indirim oranı, kimin fonladığı, komisyon desteği veya kampanyaya özel komisyon var mı, süre, stok taahhüdü.
2. Marjı **kampanyalı fiyatla** yeniden hesapla (`references/marj-hesabi.md` → "Kampanyalı fiyatla yeniden hesap"). İndirimli fiyat başka bir kargo kademesine düşebilir.
3. "Kaç ek satış bu marj kaybını kapatır?" sorusunu cevapla; kampanyanın getirdiği görünürlüğü (Trendyol'da indirim derinliği Buybox'ı etkiler, Çiçeksepeti ve Hepsiburada kampanya etiketini sıralamaya katar) ayrı bir fayda olarak yaz.
4. Kampanya sonrası fiyatı nereye döndüreceğini önceden planla.
5. Yasal kontrol: indirimin yanında gösterilen "önceki fiyat", mevzuatta belirlenen dönem içinde **o pazaryerinde** uygulanan en düşük fiyata göre belirlenir; başka kanalın fiyatı referans olamaz ve kampanyanın başlangıç-bitiş tarihi belli olmalıdır. Ayrıntı: `pazarlama:pazarlama-mevzuati` (bkz. `references/indirim-ve-fiyat.md`). Hukuki tavsiye değildir.

Türkiye kampanya takvimi (Efsane Cuma / Black Friday, 11.11, yılbaşı, özel günler) ve teklif kurgusu için `pazarlama:teklif-tasarimi`.

## Adım 7: Kendi site ile pazaryeri arasında fiyat

Kullanıcıyla birlikte karar ver:

1. **Aynı fiyat:** Basit, müşteri güveni yüksek; pazaryeri kesintisi kendi sitende kâr olarak kalır.
2. **Pazaryeri daha yüksek:** Komisyonu fiyata yansıtır; Buybox rekabetinde zayıflatır.
3. **Kendi site daha avantajlı** (ör. havale/EFT indirimi, sadakat): Sitede ikna unsuru olur; ama pazaryeri kartında siteye yönlendirme **yapılmaz**.

Dikkat: Toptan veya bayi müşterilerinin fiyatı pazaryerindeki perakende fiyatın altında kalmalı; tedarikçi ve marka fiyat kısıtlarına uy; maliyet değişince bütün kanalların fiyatını birlikte güncelleyen bir rutin öner. Strateji için `pazarlama:fiyatlandirma`, kendi sitenin dönüşümü için `pazarlama:donusum-optimizasyonu`, kendi sitedeki Product/Offer yapısal verisi için `pazarlama:yapisal-veri`.

## Adım 8: Yorumlar, sorular ve müşteri verisi

- Ürün puanı ve yorumlar satın alma kararında güçlüdür ve birçok pazaryerinde sıralamaya girer. En iyi yorum stratejisi doğru ürün, doğru açıklama ve sağlam paketlemedir.
- Sahte yorum, ürünü satın almamış kişiye yorum yaptırmak, teşviki olumlu yoruma veya yüksek puana bağlamak ve yalnız olumlu yorumları yayımlamak Türk mevzuatına aykırıdır; Reklam Kurulu olumlu yorum satan bir hizmeti durdurdu. Koşulsuz yorum teşvikini (yorum karşılığı indirim, hediye veya para) mevzuat açıkça ne yasaklıyor ne serbest bırakıyor, ama birçok pazaryeri kendi kuralında yasaklar (Amazon bunu hesap askıya alma nedeni sayar); pazaryerinde teşvik verme. Ayrıntı: `pazarlama:pazarlama-mevzuati` (bkz. `references/reklam-ve-etkileyici.md` bölüm 11). Hukuki tavsiye değildir.
- Olumsuz yoruma kısa, kibar, çözüm odaklı cevap ver.
- Pazaryeri müşterisinin iletişim bilgilerini kendi kampanyaların için kullanma ve onu platform dışından arama: hem pazaryeri kuralını (Hepsiburada bunu cezalandırır) hem KVKK ve ticari ileti kurallarını ihlal eder. Ayrıntı: `pazarlama:pazarlama-mevzuati` (bkz. `references/kvkk.md`, `references/iys-ticari-ileti.md`). Hukuki tavsiye değildir.
- Yorumları ve soruları müşteri araştırması kaynağı olarak toplamak için `pazarlama:musteri-arastirmasi`.

---

## Mevcut kart denetimi

Kullanıcı mevcut bir kartı denetletmek isterse her boyuta 0-10 puan ver, ağırlıkla çarp, 100 üzerinden topla. Bu puan iyileştirme sırasını belirlemek içindir; pazaryerinin kendi puanı değildir.

| Boyut | Ağırlık | Ne değerlendirilir |
|---|---|---|
| Başlık | %20 | Pazaryeri kuralına uyum (marka, uzunluk, yasak ifade), aranan kelimeler, okunabilirlik |
| Kategori ve özellikler | %20 | En alt kategori, zorunlu ve filtre özelliklerinin doluluğu ve doğruluğu, varyant bağlantısı |
| Görseller | %20 | Sayı, kalite, ana görsel kuralı, ölçü/kullanım/paket içeriği görselleri |
| Puan, yorum, soru-cevap | %15 | Ortalama, yorum sayısı, olumsuzlara cevap, cevaplanmamış soru |
| Açıklama | %10 | Teknik tablo, kullanım, paket içeriği, yasak yönlendirme yok, gerçeği yansıtıyor |
| Fiyat ve marj | %15 | Buybox durumu, net marjın eşik üstünde olması, taban fiyat tanımlı |

## Kontrol listesi

- [ ] Ürün uygunluk süzgecinden geçti; marka/tedarikçi izni net
- [ ] Barkod gerçek ve doğru; katalogda varsa karta satıcı olarak eklendi
- [ ] Başlık o pazaryerinin kuralına göre yazıldı (marka, uzunluk, yasak ifade)
- [ ] En alt kategori seçildi; zorunlu özellikler kaynaktan dolduruldu
- [ ] Görseller ortak ilkelere ve pazaryerinin teknik kuralına uygun
- [ ] Açıklamada pazaryeri dışına yönlendirme ve abartılı iddia yok
- [ ] Ürün güvenliği bilgileri dolduruldu ve teyit edildi
- [ ] Marj tablosu dolduruldu; komisyon tabanı panelden doğrulandı; net marj eşik üstünde
- [ ] Taban fiyat hesaplandı ve otomatik fiyatlandırmaya girildi
- [ ] Kampanya kararı kampanyalı fiyatla hesaplandı
- [ ] Kargoya verme süresi gerçekçi; stok entegrasyonu kontrol edildi
- [ ] Bütün oran ve kurallar satıcı panelinden teyit edildi

## Çıktı biçimi

1. **Uygunluk listesi:** Uygun / Koşullu / Uygun değil + gerekçe.
2. **Her ürün ve pazaryeri için hazır kart:** başlık (pazaryerine göre ayrı), kategori önerisi, özellik alanları tablosu, açıklama, görsel listesi, "doğrulanacaklar".
3. **Marj tablosu:** normal ve kampanyalı fiyat sütunları, taban fiyat; bilinmeyen kalemler `?` ile işaretli; kullanılan oranların panelden mi geldiği yoksa örnek mi olduğu açıkça yazılı.
4. **Mevcut kart denetiminde:** puan tablosu ve öncelik sırasıyla düzeltmeler.
5. **Panelde kontrol edilecekler:** ilgili referans dosyasının son bölümünden, bu iş için geçerli maddeler.
6. Mevzuat noktası varsa: kısa özet, `pazarlama:pazarlama-mevzuati` referansı ve "hukuki tavsiye değildir".

## Yapılmayacaklar

- Komisyon oranı, hizmet bedeli, kargo ücreti, vade, karakter sınırı, görsel ölçüsü veya ceza tutarı uydurmak; bir pazaryerinin kuralını başka pazaryerine taşımak.
- Barkod uydurmak, başka ürünün barkodunu kullanmak, aynı ürünü birden çok barkodla açmak.
- Başlık veya görselde kampanya, indirim, kargo bilgisi; açıklamada telefon, site veya sosyal medya yönlendirmesi.
- Sahte yorum, yorum karşılığı ödül, pazaryeri müşterisine platform dışından ulaşmak.
- Marjı hesaplanmamış ürünü listelemeyi veya kampanyaya sokmayı önermek; taban fiyatsız otomatik fiyatlandırma.
- Stopaj, KDV veya ürün güvenliği konusunda kesin hüküm vermek; mali müşavire veya hukukçuya teyit ettirmek.

## İlgili skill'ler

- **`pazarlama:urun-pazarlama`**: İşletme bağlamı (ürünler, kanallar, müşteri dili)
- **`pazarlama:pazarlama-mevzuati`**: İndirim ve önceki fiyat, cayma hakkı, yorum kuralları, KVKK, ticari ileti, pazaryeri vergi kesintisi
- **`pazarlama:metin-yazarligi`**: Ürün başlığı ve açıklama metni
- **`pazarlama:metin-duzeltme`**: Yazım ve dil denetimi
- **`pazarlama:fiyatlandirma`**: Fiyat stratejisi, kanal fiyatı, zam duyurusu
- **`pazarlama:teklif-tasarimi`**: Kampanya ve teklif kurgusu, Türkiye kampanya takvimi
- **`pazarlama:reklam-yonetimi`**: Sponsorlu ürün ve pazaryeri dışı reklam yönetimi
- **`pazarlama:reklam-kreatifi`**: Reklam görselleri ve kreatifler
- **`pazarlama:donusum-optimizasyonu`**: Kendi e-ticaret sitenin dönüşümü
- **`pazarlama:yapisal-veri`**: Kendi sitende Product/Offer yapısal verisi
- **`pazarlama:musteri-arastirmasi`**: Yorum ve sorulardan müşteri içgörüsü
- **`pazarlama:rakip-profili`**: Aynı kategorideki rakip mağazaların incelenmesi

## Kaynak notları

Bu skill'in orijinal pakette karşılığı yoktur. Paketin ilk, tek bir işletmeye özel sürümündeki aynı adlı skill başlangıç olarak alındı ve genelleştirildi: işletmeye, sektöre, şehre ve kişilere özgü her şey çıkarıldı; ürün seçimi süzgeci, kart denetimi puanlaması ve kanal fiyat seçenekleri korundu; pazaryeri sayısı üçten altıya çıkarıldı. Bütün pazaryeri bilgileri Kasım 2026'da yalnız resmî satıcı sayfalarından yeniden doğrulandı:

- Trendyol Satıcı Bilgi Merkezi ve Trendyol geliştirici belgeleri (akademi.trendyol.com, developers.trendyol.com)
- Hepsiburada satıcı çözüm merkezi, Platform Kılavuzu, komisyon ve kargo dosyaları, geliştirici portalı, Hepsi Akademi (merchant.hepsiburada.com, images.hepsiburada.net, developers.hepsiburada.com, akademi.hepsiburada.com)
- n11 Mağaza Destek Merkezi (magazadestek.n11.com)
- Amazon Türkiye satıcı sitesi ve Seller Central Türkiye yardım sayfaları (satis.amazon.com.tr, sellercentral.amazon.com.tr)
- Çiçeksepeti Akademi ve satıcı sayfaları (akademi.ciceksepeti.com, ciceksepeti.com)
- Pazarama İş Ortağım SSS, komisyon listesi ve entegrasyon belgeleri (isortagim.pazarama.com)

Her bilginin tam adresi ilgili referans dosyasında, bilginin yanındadır. Giriş gerektiren panel ekranları okunamadı; bu bilgiler "satıcı panelinde kontrol et" diye bırakıldı. Komisyon oranı, hizmet bedeli ve kargo tutarları kasıtlı olarak yazılmadı. Mevzuat noktaları `pazarlama:pazarlama-mevzuati` skill'ine bağlandı; ürün güvenliği mevzuatı o skill'de olmadığı için teyit notu verildi. Güncellerken: kuralı değişen referans dosyasını düzelt, kontrol tarihini yenile ve `metadata.version`'ı artır.

> Türkiye'ye özel skill. marketingskills-tr. Made By FALCREB
