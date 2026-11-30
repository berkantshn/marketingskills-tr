# Çiçeksepeti

Resmî kaynaklar (Kasım 2026'da kontrol edildi):

- Çiçeksepeti Akademi, "Henüz Satıcı Değilim" sıkça sorulan sorular: https://akademi.ciceksepeti.com/sikca-sorulan-sorular/
- Satıcı olma sayfası: https://www.ciceksepeti.com/s/ciceksepetinde-satis-yap
- Ürün sıralama kriterleri: https://www.ciceksepeti.com/s/urun-siralama-kriterleri
- Satıcı paneli (giriş gerektirir): https://seller.ciceksepeti.com/

Akademinin satıcılara özel bölümü, eğitim videoları ve "Platform Kuralları" giriş gerektiriyor; görsel ölçüsü, başlık uzunluğu, barkod kuralı ve komisyon tabanı için **satıcı panelinde kontrol et**.

## İçindekiler
- İki satış modeli
- Kimler satabilir
- Kesintiler (yapı)
- Ürün girişi ve görseller
- Kargo ve iade
- Sıralama ve satıcı puanı
- Kampanya ve reklam
- Panelde kontrol edilecekler

---

## İki satış modeli

Kaynak: satıcı olma sayfası

- **Çiçek ve Gurme Lezzetler (Acente Modeli):** Ürünlerin site satış fiyatı, reçetesi ve ortak özellikleri Çiçeksepeti tarafından belirlenir; her ürün bütün bayilerde aynı kalite ve fiyatla sunulur. Bu modelde fiyat ve kart satıcının elinde değildir; marj hesabı maliyet ve operasyon tarafına odaklanır.
- **Hediye & Extra:** Elektronik, ev-yaşam, kozmetik, moda, hobi, takı gibi kategorilerde klasik pazaryeri modeli; ürün kartını ve fiyatı satıcı yönetir. Bu skill'deki ürün kartı ve fiyat adımları bu model için geçerlidir.

## Kimler satabilir

Kaynak: akademi SSS

- Vergi levhası ve fatura kesebilme koşulu aranır; şahıs, limited, anonim şirketler ve adi ortaklıklar başvurabilir. Mağaza açmak ücretsizdir.
- Satıcı ürünlerinin stok ve fiyatlarından sorumludur. Çiçeksepeti fahiş fiyat artışından ve piyasa dengesini bozucu davranışlardan kaçınılmasını, indirimde üstü çizili fiyatın yanıltıcı olmamasını ister. İndirimli fiyat gösteriminin yasal kuralı: `pazarlama:pazarlama-mevzuati` (bkz. `references/indirim-ve-fiyat.md`). Hukuki tavsiye değildir.
- Satışı yasak veya izne tabi ürünler, fikrî mülkiyeti ihlal eden ve sahte ürünler satılamaz.

## Kesintiler (yapı)

Kaynak: akademi SSS

Oranlar burada yazılmaz. Çiçeksepeti, satıcı sözleşmesindeki ("İş Ortaklığı ve İlan Sözleşmesi") finansal şartlara göre şu kesintileri yapar:

- **Komisyon bedeli** — kategoriye göre değişir; kategori bazlı oranlar ve azami vade süreleri başvuru sırasındaki bayi bilgi formunda verilir
- **Ödeme altyapı kullanım bedeli**
- **Listeleme bedeli**
- **Cezai bedeller** — ayrıntısı Platform Kuralları'nda

Bunların her birinin oranını, KDV durumunu ve hangi tutara uygulandığını satıcı panelinden veya sözleşmenden al; hesap için `references/marj-hesabi.md`. Hakediş ödemeleri, sipariş "Teslim Edildi" durumuna geldikten ve kategori bazlı azami ödeme süresi dolduktan sonraki ilk çarşamba yapılır.

## Ürün girişi ve görseller

Kaynak: akademi SSS

- Ürünler satıcı panelinden tek tek, Excel ile toplu veya API ile girilir; onaylanan ürünler otomatik satışa açılır.
- Görseller profesyonel çekilmeli, **satıcı logosu veya satıcı bilgisi içermemelidir**. Çiçeksepeti görsel çekimi için destek vermez; akademide "Ürün görselleri nasıl olmalıdır?" eğitimi vardır (giriş gerekebilir).
- Ölçü, arka plan, görsel sayısı ve başlık kuralları için **satıcı panelinde kontrol et**; genel ilkeler `SKILL.md`'de.

## Kargo ve iade

Kaynak: akademi SSS

- Kargo ücretleri satıcıya aittir. Çiçeksepeti müşteriye ücretsiz kargo sunduğu için **gönderim ve cayma hakkı kapsamındaki iade kargo ücretleri de satıcıya aittir.** Marj hesabında iade payını (I) buna göre büyük tut.
- Çiçeksepeti anlaşmasıyla çalışılan kargo firmaları SSS'de listelenir; anlaşmalı fiyatlar panelden talep edilir. Kendi kargo anlaşmanla göndermek için bir entegrasyon firması üzerinden API ile çıkış yapman gerekir.
- Kargo paketine broşür, katalog vb. konmaz.
- İade süreci panelde izlenir ("İade Süreci Başladı", "İade Kargoda", "İade Tedarikçide"); iade sana ulaştıktan sonra incelenip panelden değerlendirilir.
- Çiçeksepeti, hangi ürünlerde iadenin kabul edilmediğini (çabuk bozulan gıda, hijyen gereği takı ve iç giyim, ambalajı açılmış kozmetik ve elektronik, kişiye özel ürünler vb.) SSS'de sayar. Bunun yasal dayanağı cayma hakkı istisnalarıdır: `pazarlama:pazarlama-mevzuati` (bkz. `references/tuketici-ve-abonelik.md`). Hukuki tavsiye değildir.

## Sıralama ve satıcı puanı

Kaynaklar: ürün sıralama kriterleri sayfası ve akademi SSS

Çiçeksepeti ürünleri şu genel kriterlere göre sıralar:

- Uygun fiyat avantajı
- Sezona ve kampanyaya uygunluk
- Ürünün tüketiciler tarafından tercih edilme sıklığı
- Satıcı memnuniyet oranı (iade oranı, teslimat hızı, stok adedi vb.)
- Kampanya veya özel günler için satışa sunulan ürünler
- Tüketici yorumları, satıcı puanı, favori sayısı

Reklam verilen ürünler "Satıcının Tercihi" ibaresiyle sıralanır. Aynı ürün için birden çok satıcı arasında seçim yapan ayrı bir Buybox mekanizması herkese açık sayfalarda tarif edilmiyor; **satıcı panelinde kontrol et**.

**Satıcı puanı;** alınan sipariş adedine ve bu siparişlerden gelen olumlu/olumsuz yorumlara göre hesaplanır; sipariş tamamlama süresi, olumlu puanlar, müşteriyle iletişim ve ürünü tedarik edebilme gibi metrikler etkiler. Formül ve ağırlıklar panelde.

Çiçeksepeti'nde özel günler (Sevgililer Günü, Anneler Günü, yılbaşı vb.) sıralamada doğrudan kriterdir; stok ve kampanya planını bu takvime göre yap.

## Kampanya ve reklam

Kaynak: akademi SSS

- Kampanya bilgisi ve katılım talepleri satıcı panelinden yapılır; kampanyaya girecek ürünler panelin kampanya yönetimi ekranından eklenir.
- Özel oranlarla hazırlanan kampanyalarda komisyon desteği sağlanabilir; desteğin oranını ve kampanyalı fiyatla marjını hesapla (`references/marj-hesabi.md`).
- Site içi reklam panelde "Reklam Yönetimi → Reklam Kampanyaları" altından verilir; reklam stratejisi için `pazarlama:reklam-yonetimi`.

## Panelde kontrol edilecekler

- Bayi bilgi formundaki kategori komisyonu ve azami vade; ödeme altyapı kullanım bedeli ve listeleme bedelinin oranı ve tabanı
- Platform Kuralları'ndaki ceza durumları
- Anlaşmalı kargo fiyatları
- Görsel, başlık ve barkod kuralları; kategorinin zorunlu özellikleri
- Satıcı puanının güncel hesaplaması
- Açık kampanyalar ve komisyon desteği koşulları
