# Amazon.com.tr

Resmî kaynaklar: Amazon Türkiye satıcı tanıtım sitesi (https://satis.amazon.com.tr/) ve Seller Central Türkiye yardım sayfaları (https://sellercentral.amazon.com.tr/help/hub/reference/external/G2). Yardım sayfalarının çoğu girişsiz okunabiliyor ve her birinin başında "Bu madde, şurada yapılacak satışlar için uygulanır: Türkiye" yazıyor. Aşağıdaki sayfalar Kasım 2026'da kontrol edildi. Hesabına özel ücretler, kategori onayları ve performans ekranları için **Seller Central'da kontrol et**.

Amazon'un kavramları diğer pazaryerlerinden farklıdır: ürün sayfası **ASIN** ile tanımlanır, birden çok satıcı aynı ASIN'e **teklif** ekler, öne çıkan teklif ("Satın Alma Kutusu", eski adıyla Buybox) **Öne Çıkan Teklif** diye geçer.

## İçindekiler
- Ücret yapısı
- Ürün detay sayfası kuralları
- Başlık
- Görseller
- GTIN (barkod) ve muafiyet
- Öne Çıkan Teklif
- Satıcı performansı puanı ve davranış kuralları
- Panelde kontrol edilecekler

---

## Ücret yapısı

Kaynak: https://satis.amazon.com.tr/ucretlendirme (Kasım 2026'da kontrol edildi)

Tutarlar ve oranlar burada yazılmaz; güncel tabloyu sayfadan veya Seller Central'dan al. Yapı:

- **Aylık üyelik bedeli:** Sabit tutarlı bir aylık satıcı hesabı ücreti vardır (yeni satıcılara dönemsel muafiyetler duyuruluyor). Marj hesabında bunu aylık satış adedine bölerek ürün başına hizmet bedeline (H) ekle.
- **Satış komisyonu:** Kategoriye göre değişen yüzde; KDV'ye tabidir. Komisyon **toplam satış fiyatı** üzerinden hesaplanır: alıcının ödediği ürün fiyatı ve kargo ücreti toplamı. Bazı kategorilerde oran, satış fiyatının belirli bir eşiğin altında veya üstünde olmasına göre değişir.
- **Lojistik ücretleri:** Siparişi kendin mi gönderiyorsun (Satıcıdan Gönderim, Amazon Kolay Gönderi) yoksa Amazon Lojistik (FBA) mı kullanıyorsun, ona göre değişir. Amazon Lojistik'te yalnız kullanılan hizmetlerin ücreti ödenir; uzun süreli depolama gibi ek ücretler olabilir.
- **Ödemeler:** Amazon ücretleri satış gelirlerinden düşüp kalanı 14 günlük aralıklarla banka hesabına yatırır.
- **Yeni satıcı teşvikleri:** Amazon Türkiye dönemsel olarak yeni satıcılara komisyon indirimi, reklam kredisi ve lojistik indirimleri duyuruyor (https://satis.amazon.com.tr/ , Kasım 2026'da kontrol edildi). Koşulları (hangi kategoriler hariç, ne kadar süre, hangi ciro sınırına kadar) her seferinde oku; marjı teşvik bittikten sonraki oranla da hesapla.

Hesap için `references/marj-hesabi.md` ("toplam satış fiyatı" tabanını kullan).

## Ürün detay sayfası kuralları

Kaynak: https://sellercentral.amazon.com.tr/help/hub/reference/external/G200390640 (Kasım 2026'da kontrol edildi)

- Her detay sayfası tek, benzersiz bir ürünü anlatır. Detay sayfası zaten olan bir ürün için yenisi açılmaz (mükerrer sayfa yasağı); yeni ürün veya sürüm için yeni sayfa açılır.
- Ürünü mevcut ASIN'deki markadan farklı bir marka altında satıyorsan mevcut ASIN'i değiştirmezsin, **yeni ASIN** açarsın. Mevcut ASIN'in marka bilgisini asla değiştirme.
- Detay sayfası bilgileri mağazanın yerel dilinde, yani Türkçe girilir.
- HTML veya kod kullanılmaz; müstehcen içerik, bağlantı, iletişim bilgisi, yorum talebi ve reklam içeriği eklenmez.
- Ürün doğru kategorize edilir; ürün güvenliği ve uyumluluk politikalarına uyulur (Seller Central'da "Ürün güvenliği ve uyumluluğu" sayfası). Ürün güvenliği mevzuatı bu paketin mevzuat skill'inde yer almıyor; ürün grubuna göre zorunlu bilgileri bir hukukçuyla veya ürün güvenliği danışmanıyla teyit et.

## Başlık

Kaynak: https://sellercentral.amazon.com.tr/help/hub/reference/external/GYTR6SYGFA5E3EQC (Kasım 2026'da kontrol edildi)

- Gereklilik tablosunda başlığın boşluklar dâhil **75 karakteri** geçmemesi isteniyor; aynı sayfanın iyi uygulama bölümünde 200 karakterlik bir üst sınırdan da söz ediliyor. Listelemeden önce sayfanın güncel hâline bak; güvenli taraf 75 karakterdir.
- "Ücretsiz kargo", "%100 kalite garantisi" gibi promosyon ifadeleri yazılmaz.
- Bazı özel karakterler (ör. `!`, `$`, `?`, `_`, `{`, `}`, `^`) kullanılmaz; bazılarına yalnız ürün tanımlayıcı veya ölçü bildirirken izin verilir. Süs amaçlı sembol yasaktır.
- Aynı kelime (marka adı dâhil) ikiden fazla kez geçmez; edat ve bağlaçlar hariç.
- Önerilen sıra: **marka adı**, çeşit veya stil, ürün türü, ana özellik, renk, beden/kapasite veya paket adedi, model numarası. En önemli bilgi başa gelir.
- Kurala uymayan başlık otomatik düzeltilebilir veya aramada gösterilmeyebilir.

Trendyol'un başlığa marka yazılmamasını istemesiyle karşılaştır: aynı ürün için pazaryerine göre ayrı başlık hazırla.

## Görseller

Kaynak: https://sellercentral.amazon.com.tr/help/hub/reference/external/G1881 (Kasım 2026'da kontrol edildi)

**Teknik:** JPEG (önerilir), TIFF, PNG veya animasyonsuz GIF; en uzun kenar en az 500, en fazla 10.000 piksel (1.000 piksel ve üstü yakınlaştırmayı açar ve önerilir); en az 72 dpi; RGB tercih edilir. Küçük görseli yapay olarak büyütme.

**Ana görsel (MAIN):**

- Ürünü gerçek ölçeği, adedi ve rengiyle, profesyonel kalitede gösterir; yer tutucu (placeholder) görsel olmaz.
- Arka plan **saf beyaz** (RGB 255, 255, 255).
- Ürün görselin **%85'ini** doldurur; tamamı çerçevenin içindedir, kesilmez; ürün yalnız bir kez gösterilir.
- Ürünle gelmeyen aksesuar gösterilmez; ambalaj ancak ürünün önemli bir parçasıysa gösterilir. Giyim, ayakkabı ve çoklu paketler için ayrıca kategori kuralları vardır.

**Bütün görseller:** ürünü doğru tanıtır, başlıkla uyumludur, müstehcen değildir.

**Sayı:** Her ürün için en az bir uyumlu ana görsel zorunludur; en az altı ek görsel ve bir video önerilir. Uyumlu ana görsel yoksa ürün aramada gizlenebilir. Amazon, aynı ürüne birden çok satıcının yüklediği görsellerden seçim yapar; yüklemek gösterileceğini garanti etmez.

**Yapay zekâyla üretilmiş insan görseli:** Görselde foto gerçekçi, tamamen yapay zekâyla üretilmiş bir kişi varsa yüklemeden önce görselin meta verisine sayfada tarif edilen etiket eklenir.

## GTIN (barkod) ve muafiyet

Kaynak: https://sellercentral.amazon.com.tr/help/hub/reference/external/G200426310 (Kasım 2026'da kontrol edildi)

- Ürünler GTIN (UPC, EAN, JAN veya ISBN) ile tanımlanır. Amazon, GS1 barkodunun envanter ve fiyat doğruluğu için önemini vurgular.
- Ürünün GTIN'i yoksa **GTIN muafiyeti** başvurusu yapılabilir: özel markalı veya el yapımı ürünler, barkodu olmadan üretilen kendi markan, ürün numarası olmayan parçalar (ör. otomotiv parçaları, telefon aksesuarları), set hâline getirilmiş ürünler, markasız (jenerik) ürünler.
- Ürünün mevcut bir GS1 barkodu veya GTIN'i varsa, ürün zaten katalogdaysa ya da marka UPC zorunluluğu getirmişse muafiyet alınamaz.
- Başvuruda ürünün ve ambalajın her yüzünün gerçek fotoğrafları istenir; marka adı ürün veya ambalaj üzerinde kalıcı olmalı (baskı, kabartma, dikili etiket). Dijital olarak eklenmiş marka veya düşük kaliteli görsel en sık ret nedenidir.

## Öne Çıkan Teklif

Kaynaklar: https://sellercentral.amazon.com.tr/help/hub/reference/external/G201687550 ve https://sellercentral.amazon.com.tr/help/hub/reference/external/G200418100 (Kasım 2026'da kontrol edildi)

Öne Çıkan Teklif, ürün sayfasında "Sepete Ekle" ve "Şimdi Satın Al" düğmeleriyle gösterilen tekliftir. Amazon bütün teklifleri değerlendirip müşteri için en cazip olanı seçer; açık bir üstünlük yoksa en iyi teklifler dönüşümlü öne çıkabilir. Eylül 2026'dan beri ayrı bir uygunluk şartı yok; her satıcının teklifi değerlendirmeye girer. Varyasyonların her biri için ayrı belirlenir ve müşterinin konumuna göre değişebilir.

Amazon'un saydığı etkenler:

1. **Toplam fiyat** (ürün fiyatı ve kargo ücreti); kupon gibi promosyonlar da etkiler
2. **Teslimat taahhüdü:** daha hızlı ve belirli bir tarih veren teklifler (aralık yerine) avantajlıdır; geç teslimatlar performans metriklerini bozar
3. **Ücretsiz kargo**
4. **Stok:** stoğu tükenen teklif öne çıkamaz; teklif müşteriye gönderilebilir olmalıdır

Öne Çıkan Teklif yüzdeni Seller Central'daki İşletme Raporları'ndan izleyebilirsin. Belirlediğin sınırlar içinde fiyatı otomatik ayarlayan "Otomatik Fiyatlandırma" programı vardır; taban fiyatı `references/marj-hesabi.md` ile hesapla.

## Satıcı performansı puanı ve davranış kuralları

Kaynaklar: https://sellercentral.amazon.com.tr/help/hub/reference/external/G200205250 ve https://sellercentral.amazon.com.tr/help/hub/reference/external/G1801 (Kasım 2026'da kontrol edildi)

- **Satıcı performansı puanı** hesabın politika ihlalleri yüzünden devre dışı kalma riskini gösteren, 0-1.000 arası, renk kodlu bir puandır (yeşil "İdeal", sarı "Risk altında", kırmızı "İdeal değil"). Yeni politika ihlalleri puanı düşürür, çözülen ihlaller artırır; ihlaller önem düzeyine göre ağırlıklandırılır ve tekrar eden ihlaller daha hızlı düşürür. Satıcıdan gönderim yapanlar alıcı iletişim oranı, ortalama cevap süresi ve alıcı memnuniyetsizlik oranıyla puan kazanabilir.
- **Davranış kuralları:** Yorum manipülasyonu (sahte, ücretli veya teşvikli yorum), satış sıralamasını veya aramayı manipüle etme, rakibin teklif ve puanlarına zarar verme, yanıltıcı içerik yasaktır; ihlal hesabın askıya alınmasına yol açabilir. Yorum ve teşvik konusundaki Türk mevzuatı ayrıca geçerlidir: `pazarlama:pazarlama-mevzuati` (bkz. `references/reklam-ve-etkileyici.md`). Hukuki tavsiye değildir.

## Panelde kontrol edilecekler

- Kategorinin güncel satış komisyonu, varsa fiyat eşikli oranlar ve aylık üyelik bedeli
- Kullanacağın lojistik modelinin ücretleri (Amazon Lojistik, Kolay Gönderi, kendi gönderimin)
- Kategori onayı gerekip gerekmediği (kısıtlı kategoriler)
- Başlık sınırının güncel hâli ve kategori stil kılavuzu
- Yeni satıcı teşviklerinin koşulları ve bitiş tarihi
- Satıcı performansı puanın ve hesap sağlığı uyarıların
