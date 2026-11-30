# Trendyol

Ana kaynak: Trendyol Satıcı Bilgi Merkezi — https://akademi.trendyol.com/satici-bilgi-merkezi (Kasım 2026'da kontrol edildi). Aşağıdaki her bilgi, yanında adresi verilen resmî sayfadan alınmıştır. Panelin giriş gerektiren ekranları (Ticari Şartlar, Komisyon & Vade Tablosu, güncel kargo fiyatları) okunamadı; bunlar için **satıcı panelinde kontrol et**. Trendyol kurallarını sık günceller; listelemeden önce ilgili sayfayı yeniden aç.

## İçindekiler
- Ürün kartı: zorunlu alanlar
- Başlık ve açıklama
- Barkod ve katalogdan ekleme
- Görseller
- Komisyon, hizmet bedeli ve kargo (yapı)
- Ödeme günleri ve hakediş
- Buybox
- Operasyon performansı ve mağaza kapatma
- İade
- Kampanya ve promosyon
- Ürün güvenliği ve marka
- Panelde kontrol edilecekler

---

## Ürün kartı: zorunlu alanlar

Kaynak: https://akademi.trendyol.com/satici-bilgi-merkezi/detay/urun-yukleme-sirasinda-zorunlu-alanlar (Kasım 2026'da kontrol edildi)

- **Zorunlu:** barkod, model kodu, marka, kategori, başlık, açıklama, görsel, kategoriye göre varyant ve ürün özellikleri, Trendyol satış fiyatı, stok, KDV oranı. Stok kodu isteğe bağlıdır ve yalnız satıcının kendi takibi içindir.
- **Model kodu:** Renk, beden veya ölçü seçenekleri tek ürün sayfasında görünsün diye bütün varyantlara aynı model kodu verilir. Onaydan sonra panelden değiştirilemez; değişiklik için talep açılır.
- **Marka:** Ürün oluşturmadan önce markanın Trendyol'da aktif olması gerekir; değilse marka talebi açılır. Talepte marka adının ürünün, ambalajın veya resmî bir belgenin üzerinde okunduğu bir görsel istenir. Marka onaylanmadan yüklenen ürün reddedilir. Markasız ürün için ayrı bir seçenek vardır.
- **Kategori:** Kategori ağacından en uygun kategori seçilir; onaydan sonra değiştirmek için talep gerekir.
- **Değiştirilemeyenler:** Onaydan sonra barkod, marka, kategori (talep hariç) ve varyant değeri değiştirilemez. Başlık, açıklama, görsel ve özellikler güncellenebilir; ancak ürün Buybox'taysa güncellemeler ürün sahibince kısıtlanmış olabilir.
- **Satış fiyatı:** Trendyol satış fiyatı, girilen piyasa fiyatından yüksek olamaz.
- **Onay süresi:** Ürün oluşturma ve güncelleme taleplerinin değerlendirilmesi 72 saate kadar sürebilir (https://akademi.trendyol.com/satici-bilgi-merkezi/detay/urun-gorseli-secimi-ve-yukleme , Kasım 2026'da kontrol edildi).
- Reddedilen ürünlerde sık nedenler: zorunlu özellik eksik, açıklamada yasaklı kelime, başlık/açıklama/marka/kategori birbiriyle uyumsuz, aynı varyantı ikinci bir barkodla açmak (https://akademi.trendyol.com/satici-bilgi-merkezi/detay/urun-ret-detaylari , Kasım 2026'da kontrol edildi).

## Başlık ve açıklama

Kaynaklar: zorunlu alanlar sayfası (yukarıda) ve https://akademi.trendyol.com/satici-bilgi-merkezi/detay/urun-isim-uzunlugunda-dikkat-edilmesi-gerekenler (Kasım 2026'da kontrol edildi)

**Başlık**

- Bilgi Merkezi'ne göre 3-200 karakter arasında olmalı; önerilen uzunluk 9-13 kelime. Entegrasyon (API) belgesinde ise başlık alanı için 100 karakter üst sınırı yazıyor (https://developers.trendyol.com/docs/ürün-yaratma-v2.md , Kasım 2026'da kontrol edildi). İki kaynak çeliştiği için yükleme yöntemine göre sınırı panelde veya entegratöründe kontrol et; güvenli taraf, başlığı 100 karakterin altında tutmaktır.
- **Satıcı adı, marka bilgisi, barkod ve stok kodu başlığa yazılmaz.** Marka ayrı alanda gösterilir. (Amazon'da tersine, başlık marka adıyla başlar; pazaryerine göre kalıbı değiştir.)
- Yasaklı ifadeler: kargo, iade, kampanya, fiyat, indirim veya hediye bilgisi, küfür/hakaret, platform kurallarını ihlal eden ürün adları. Başlık yalnız kategori adından oluşamaz.
- Öneriler: kelime tekrarından kaçın, her kelimenin baş harfi büyük, müşterinin aradığı kelimeleri ekle; tamamı büyük harf, emoji ve süs karakteri kullanma; model ve özellikleri kısaltma. Barkoda göre değişen özellik (ör. renk, beden) özellik alanında tanımlıysa başlığa yazma.

**Açıklama**

- Düz metin açıklama 4.000, HTML açıklama 30.000 karakteri geçemez; ikisi müşteriye ayrı alanlarda gösterilir ve hangi alan güncellenecekse o biçimde gönderilir.
- Satıcı adı ve stok bilgisi yazılmaz; yasaklı kelime kuralı açıklama için de geçerlidir.
- Öneri: madde işaretleri, doğal geçen anahtar kelimeler, ürünün nerede ve nasıl kullanıldığı; abartılı veya yanlış bilgi yazma (Trendyol bunun iade ve olumsuz yorum getirdiğini açıkça belirtir).

## Barkod ve katalogdan ekleme

Kaynaklar: https://akademi.trendyol.com/satici-bilgi-merkezi/detay/urun-girisinde-barkodla-ilgili-sikca-sorulan-sorular ve zorunlu alanlar sayfası (Kasım 2026'da kontrol edildi)

- Barkod her ürün için zorunludur; barkodsuz ürün oluşturulamaz. Ürünün ISBN, GTIN, UPC veya EAN numarası varsa o girilir; yoksa satıcı barkodu kendisi oluşturur. Barkod 2-40 karakter arasında olur.
- Girilen barkod Trendyol'da zaten listeleniyorsa ürün yeniden oluşturulmaz, **"Trendyol Kataloğundan Ekle"** ile mevcut ürüne satıcı olarak eklenir. Senin açtığın barkodu başka satıcılar da katalogdan ekleyip satabilir; Buybox rekabeti buradan doğar.
- Aynı ürünü gereğinden fazla barkodla açmak "çoklanan ürün" ihlalidir; ürün kapatılır ve satıcıya ihlal puanı verilir.
- Barkod yalnız ürün onaysızken değiştirilebilir; onaylanmış üründe barkodu değiştirmek için doğru barkodla yeni ürün açmak gerekir.

## Görseller

Kaynak: https://akademi.trendyol.com/satici-bilgi-merkezi/detay/urun-gorseli-secimi-ve-yukleme (Kasım 2026'da kontrol edildi)

**Teknik:** JPEG, JPG, PNG veya WEBP; dosya en az 1 KB, en fazla 10 MB; çözünürlük en az 860×574, en fazla 2000×2000 piksel. Görsel bağlantısı `https://` ile başlamalı, doğrudan görsel dosyasına gitmeli; Google Drive, Dropbox gibi paylaşım bağlantıları kabul edilmez; sunucu herkese açık olmalı. Aynı sayfanın hata giderme bölümünde farklı bir en küçük çözünürlük, API belgesinde ise 1200×1800 ve barkod başına en fazla 8 görsel yazıyor (https://developers.trendyol.com/docs/ürün-yaratma-v2.md , Kasım 2026'da kontrol edildi); çelişkiyi panelde kontrol et.

**İçerik:**

- Ürün tamamen ve net görünmeli, görsel alanın büyük kısmını kaplamalı; ana görsel ürünü düz açıdan ve sade gösterir.
- Yalnız satılan varyant gösterilir; başka renk veya modeller ana görselde yer almaz.
- Düz beyaz veya açık renkli arka plan tercih edilir.
- Ek görseller: farklı açılar, ölçü, paket içeriği, kullanım.
- Kabul edilmeyenler: düşük çözünürlüklü, bulanık, karanlık veya kesik görsel; aşırı yazı; üründen bağımsız logo veya filigran; aşırı düzenlenmiş, yapay görünen görsel; görsel üzerinde kargo, iade, kampanya, fiyat, indirim veya hediye bilgisi; markayla çelişen görsel; pakete dâhil olmayan aksesuar (anlaşılırlık için kullanılıyorsa dâhil olmadığı açıkça yazılmalı); başka sitelere bağlantı veya satıcı bilgisi içeren görsel.
- En az 3 görsel önerilir. Görsel yüklemek otomatik yayın demek değildir; kalite kontrolünden geçer.

## Komisyon, hizmet bedeli ve kargo (yapı)

Oranlar ve tutarlar burada yazılmaz; hepsi **satıcı panelinde kontrol et**. Hesap için `references/marj-hesabi.md`.

- **Komisyon:** Kategoriye, markaya ve satıcının ticari seviyesine göre değişen yüzdelik bedeldir; aynı ürünün varyantlarında bile farklılaşabilir. Oranlara KDV dâhildir. Oranlar panelde Ticari Şartlar ekranındaki "Komisyon & Vade Tablosu"nda görülür. Yeni satıcılar ve kadın girişimciler için ayrı komisyon uygulamaları vardır (https://akademi.trendyol.com/satici-bilgi-merkezi/detay/trendyol-komisyonlari , Kasım 2026'da kontrol edildi).
- **Komisyon tabanı:** Ürünün güncel satış tutarı; kampanyada kampanyalı satış fiyatı (https://akademi.trendyol.com/satici-bilgi-merkezi/detay/komisyon-tutari-hesaplama , Kasım 2026'da kontrol edildi).
- **Platform Hizmet Bedeli:** Komisyondan ayrı, gönderi başına sabit bir bedeldir. "Bugün Kargoda" etiketiyle aynı gün kargoya teslim edilen gönderilerde daha düşük tutar uygulanır; iade paketlerinde uygulanmaz; ödeme günlerinde ayrı fatura olarak düzenlenir (https://akademi.trendyol.com/satici-bilgi-merkezi/detay/platform-hizmet-bedeli , Kasım 2026'da kontrol edildi). Güncel tutarı sayfadan veya panelden al.
- **Kargo:** Trendyol anlaşmalı kargo modelinde fiyatlar desi bazlı listeden gelir; düşük tutarlı siparişlerde sipariş tutarı kademelerine göre "Kargo Barem Destek" uygulanır ve hızlı kargolama (1 günlük termin, "Hızlı Teslimat" veya "Bugün Kargoda" etiketi) daha avantajlı kademe sağlar. Belirli bir desinin üstü ve bazı lojistik firmaları baremin dışındadır. Satıcı kendi kargo anlaşmasıyla da çalışabilir; o zaman barem uygulanmaz (https://akademi.trendyol.com/satici-bilgi-merkezi/detay/kargo-baremi-uygulamasi , Kasım 2026'da kontrol edildi). Güncel fiyatlar panelde "Kargo Fiyatları & Desi" sayfasındadır.

## Ödeme günleri ve hakediş

Kaynak: https://akademi.trendyol.com/satici-bilgi-merkezi/detay/trendyoldan-alacaginiz-odemeler-hakedis (Kasım 2026'da kontrol edildi)

- Ödemeler haftada iki gün, pazartesi ve perşembe yapılır. Vade, siparişin teslim tarihine ürünün vade süresi eklenerek belirlenir.
- Hakedişten iade, indirim ve kupon kayıtları ile kargo faturası gibi kesintiler düşülür. Komisyon faturaları ödemelerden bağımsız tahsil edilir. Ödemeden sonra gelen iade, onaydan sonraki ilk ödemeden düşülür.
- Kargo, komisyon ve ceza tutarları sipariş bazında panelin ödeme ekranlarından izlenir.

## Buybox

Kaynaklar: https://akademi.trendyol.com/satici-bilgi-merkezi/detay/buybox-nedir ve https://akademi.trendyol.com/satici-bilgi-merkezi/detay/otomatik-fiyatlandirma-buybox-kurallari (Kasım 2026'da kontrol edildi)

Aynı ürünü birden çok satıcı sattığında Buybox'ı kazanan satıcının teklifi ürün sayfasında ilk açılır; diğerleri "Ürünün Diğer Satıcıları" bölümünde Buybox puanına göre sıralanır. Trendyol'un açıkladığı metrikler:

1. Ürünün fiyatı (en önemli etken, ama tek başına yetmez)
2. Satıcı puanı
3. Hızlı teslimat seçeneği
4. Kargo bedava seçeneği
5. Üründeki diğer kampanyalar (ör. sepette tutar indirimi); indirimin derinliği önemlidir
6. Operasyon statüsü: turuncu statüde satıcı sıralamada alta düşer, kırmızı statüde sıralamaya hiç girmez

Ağırlıklar açıklanmaz. Yeni ve puanı oluşmamış satıcılar da Buybox kazanabilir. Buybox'a girebilmek için ürünün Türk Patent ve Marka Kurumu nezdindeki marka sahibinden veya yetkili satıcıdan tedarik edilmesi ve doğru markayla girilmesi gerekir; marka sahibi, yetkisiz satıcılar için panelden ihlal bildirimi yapabilir. Panelde "Otomatik Fiyatlandırma → Buybox Kuralları" ile sınırlarını senin belirlediğin otomatik fiyat kuralları tanımlanabilir; bu kurallara mutlaka taban fiyat koy (`references/marj-hesabi.md`).

## Operasyon performansı ve mağaza kapatma

Kaynak: https://akademi.trendyol.com/satici-bilgi-merkezi/detay/satici-magazasi-operasyonel-performans-degerlendirmeleri (Kasım 2026'da kontrol edildi)

Aylık izlenen üç temel kriter:

- **Tedarik edememe oranı:** Tedarik edilemediği için iptal edilen ürünlerin satılan ürün adedine oranı (müşteri ve dolandırıcılık kaynaklı iptaller hariç).
- **Kusurlu, yanlış ve eksik ürün iade oranı.**
- **Kargoya zamanında teslim oranı:** Termin süresi içinde kargoya verilen siparişlerin oranı.

Bu metrikler Trendyol'un belirlediği sınırların altında kalmaya devam ederse mağaza kademeli olarak geçici süreyle satışa kapatılabilir; kapanışta stok ve fiyatlar sıfırlanır. Trendyol'un önerileri: güvenli stok eşiği, entegrasyonla stok doğruluğu, paketlemeden önce kalite kontrol, kırılacak ürüne koruyucu ambalaj, ürünün görsel ve açıklamayla birebir uyumu, tekrarlayan iade nedenlerinin kök neden analizi, ilk gelen siparişi ilk kargolama.

Müşteri sorularına hızlı (Trendyol'un ifadesiyle 30 dakika içinde) cevap vermek, paketleme ve teslimat süresi müşteri memnuniyetini ve satıcı puanını etkiler (https://akademi.trendyol.com/satici-bilgi-merkezi/detay/musteri-memnuniyeti , Kasım 2026'da kontrol edildi). Satıcı puanının formülü herkese açık sayfada yok; **satıcı panelinde kontrol et**.

## İade

- Trendyol, mevzuata göre cayma hakkı kapsamı dışında kalabilecek ürün türlerinden (kişiye özel ürün, hijyen ürünleri, ambalajı açılmış bazı ürünler vb.) iade gelirse panelden ret talebiyle itiraz edilebileceğini belirtir (https://akademi.trendyol.com/satici-bilgi-merkezi/detay/iade-surecleri , Kasım 2026'da kontrol edildi). Hangi ürünün kapsam dışında olduğu hukuki bir sorudur: `pazarlama:pazarlama-mevzuati` (bkz. `references/tuketici-ve-abonelik.md`). Hukuki tavsiye değildir.
- İade onayından sonra komisyon, ilk komisyon faturasından mahsup edilir (https://akademi.trendyol.com/satici-bilgi-merkezi/detay/iadelerde-komisyon , Kasım 2026'da kontrol edildi).
- Panelde iade sebepleri, hatalı iade ve tazmin süreçleri için ayrı yardım sayfaları vardır (Bilgi Merkezi → Sipariş ve Kargo).

## Kampanya ve promosyon

- Promosyon araçları panelde "Promosyon & Fiyat" altında: indirimler, kuponlar, kampanyalar, flaş ürünler, avantajlı ürün etiketleri, Trendyol Plus kampanyaları ve "Plus Komisyon Tarifeleri" (https://akademi.trendyol.com/satici-bilgi-merkezi/promosyon-ve-fiyat , Kasım 2026'da kontrol edildi). Katılım koşullarını ve komisyon etkisini her kampanyada panelden oku.
- Kampanyada komisyon kampanyalı fiyat üzerinden hesaplanır; kampanyanın indirim derinliği Buybox sıralamasını etkiler. Kampanyaya girmeden önce marjı kampanyalı fiyatla yeniden hesapla (`references/marj-hesabi.md`).
- İndirim gösteriminde "önceki fiyat" kuralı ve kanal ayrımı: `pazarlama:pazarlama-mevzuati` (bkz. `references/indirim-ve-fiyat.md`). Hukuki tavsiye değildir.
- Trendyol içi ürün reklamı, mağaza reklamı ve komisyonlu influencer reklamı panelin Reklam bölümündedir; reklam stratejisi için `pazarlama:reklam-yonetimi`.

## Ürün güvenliği ve marka

Bilgi Merkezi'nde "Güvensiz Ürünlere Dair Yeni Kurallar ve Yaptırımlar", "Piyasa Gözetimi ve Ürün Denetimi", "Marka Tescil İşlemi", "Orijinallik Kontrolü" ve "Yetkili Satıcı Süreci" sayfaları vardır (https://akademi.trendyol.com/satici-bilgi-merkezi/urun-islemleri , Kasım 2026'da kontrol edildi). Ürün güvenliği mevzuatı bu paketin mevzuat skill'inde yer almıyor; ürün grubuna göre zorunlu bilgileri bir hukukçuyla veya ürün güvenliği danışmanıyla teyit et.

## Panelde kontrol edilecekler

- Kategorinin güncel komisyon oranı, vade süresi ve seviyene göre farkı (Ticari Şartlar → Komisyon & Vade Tablosu)
- Platform Hizmet Bedeli'nin güncel tutarı
- Güncel anlaşmalı kargo fiyatları, desi kademeleri ve barem tablosu
- Kategorinin zorunlu özellikleri ve varyant alanları (kategori ağacı / şablon)
- Kampanya katılım koşulları ve kampanyaya özel komisyon
- Satıcı puanının nasıl hesaplandığı ve operasyon statün
