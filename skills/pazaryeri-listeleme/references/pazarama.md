# Pazarama

Resmî kaynaklar (Kasım 2026'da kontrol edildi):

- Pazarama İş Ortağım, sıkça sorulan sorular: https://isortagim.pazarama.com/auth/faq
- Komisyon oranları listesi: https://isortagim.pazarama.com/static-pages/pazarama-comission-rate-list
- Entegrasyon dokümantasyonu: https://isortagim.pazarama.com/auth/integration
- Satıcı paneli (giriş gerektirir): https://isortagim.pazarama.com/

SSS sayfası satıcı paneline girmeden okunabiliyor; ayrıntılı yardım dokümanları ve görsel kuralları panelin içinde. Bunlar için **satıcı panelinde kontrol et**.

## İçindekiler
- Ürün yükleme ve onay
- Komisyon ve kargo (yapı)
- Mağaza puanı ve rozetler
- İade
- Kampanya
- Panelde kontrol edilecekler

---

## Ürün yükleme ve onay

Kaynak: SSS

- Ürünler satıcı panelinden, anlaşmalı entegrasyon firmalarıyla veya API ile yüklenir. Panelde üç yol vardır: tek ürün yükleme, kategoriye uygun şablonla toplu yükleme ve **"Katalogdan Hızlı Ürün Ekle"** (ürün barkodu veya adıyla katalogda arayıp yalnız fiyat ve stok girerek).
- Ürün listesinde bir sepette alınabilecek azami adet belirlenebilir.
- Yüklenen ürünler geliş sırasına göre onay ekibince kontrol edilip onaylanır. İlk onaydan sonra stok güncellemeleri anında yansır; fiyat değişiklikleri ise değişimin büyüklüğüne göre ya anında yansır ya da ürün satıştan kaldırılıp onaya düşer (SSS'de bu eşik yüzde olarak yazılı). Büyük fiyat güncellemelerini kampanya gününe bırakma.
- Başlık uzunluğu, görsel ölçüsü ve barkod zorunluluğu kuralları SSS'de yok; **satıcı panelinde ve entegrasyon dokümantasyonunda kontrol et**. Genel ilkeler `SKILL.md`'de.

## Komisyon ve kargo (yapı)

Oranlar burada yazılmaz; hesap için `references/marj-hesabi.md`.

- **Komisyon:** Kategori bazlı liste "KOMİSYON ORANI (KDV HARİÇ)" başlığıyla yayımlanır; yani oranın üstüne KDV eklenir. Oranın hangi tutara (KDV dâhil satış fiyatına mı, KDV hariç tutara mı) uygulandığı listede yazmıyor; **satıcı panelinde veya komisyon faturanda kontrol et**. Listede bazı sosyal girişim kategorileri (kadın girişimci el emeği ürünleri, kadın kooperatifi ürünleri vb.) ayrı satırlarda yer alır.
- **Kargo:** Pazarama anlaşmalı kargo firmalarıyla gönderim yapılabilir. Kargo ücretleri, kargo firmasının Pazarama'ya yansıttığı tutarla birebir satıcıya faturalanır; hakedişten kesilir ve ay sonunda komisyon kesinti faturasıyla faturalandırılır. Anlaşmalı fiyatlar panelde "Hesabım → Teslimat Tercihleri" altında ve SSS sayfasındaki "Anlaşmalı Kargo Fiyatları" bağlantısında yer alır.
- Stopaj SSS'de ayrıca anlatılır; oranı ve matrahı bu paketin mevzuat skill'inden al: `pazarlama:pazarlama-mevzuati` (bkz. `references/pazaryeri-ve-vergi.md`). Hukuki ve mali tavsiye değildir.

## Mağaza puanı ve rozetler

Kaynak: SSS

Mağaza puanını olumsuz etkileyen durumlar:

- Siparişi "tedarik edilemedi" durumuna çekmek
- Siparişlerde olumsuz yorum almak
- Geciken kargolamaya düşen siparişler
- Bozuk/hasarlı ürün, yanlış ürün, eksik parça, **ürünün görselle uyuşmaması** gibi satıcı kaynaklı nedenlerle iade
- Müşteri sorularına bir iş gününden geç cevap vermek

Rozetler:

- **Başarılı Satıcı:** son dönemdeki teslim edilmiş sipariş sayısı ve satıcı puanı ortalamasının belirli eşikleri geçmesi
- **Hızlı Satıcı:** son üç ayda siparişlerin büyük çoğunluğunun 24 saat içinde kargoya verilmesi ve belirli bir teslim edilmiş sipariş sayısı
- **Yetkili Satıcı:** kategori veya marka bazında özel tanımlamayla verilir

Eşiklerin güncel değerlerini SSS'den veya panelden al. Aynı üründe birden çok satıcı arasında öne çıkan teklifin nasıl seçildiği herkese açık sayfalarda yazmıyor; **satıcı panelinde kontrol et**.

## İade

Kaynak: SSS

- İade talepleri panelde "Başlatılan İade Talepleri" sekmesinde görünür. İade kargosu sana ulaştığında, SSS'de belirtilen iş günü süresi içinde onaylaman veya reddetmen gerekir.
- Üretim kaynaklı inceleme gereken ürünlerde, açıklama ve görselle "İade İnceleme Süreci" başlatılabilir; Pazarama Operasyonları onaylarsa daha uzun bir inceleme süresi başlar.
- İadeyi reddetmek için açıklama ve görselle talep açılır; Pazarama Operasyonları uygun bulmazsa iade onaylanır. Ret uygun bulunursa ürünü verilen kargo koduyla belirtilen süre içinde müşteriye geri göndermen gerekir; göndermezsen iade otomatik onaylanır.
- Onaylanan iadenin tutarı bir sonraki hakedişten düşülür.
- Hangi ürünlerde cayma hakkının kullanılamayacağı hukuki bir sorudur: `pazarlama:pazarlama-mevzuati` (bkz. `references/tuketici-ve-abonelik.md`). Hukuki tavsiye değildir.

## Kampanya

Kaynak: SSS

- Kategorine özel açılan kampanyalar panelde "Kampanya Yönetimi → Katılabileceğim Kampanyalar" altında listelenir.
- Günlük, haftalık veya aylık kampanya talebi ve panelden kendi kampanyanı oluşturma talebi için SSS'de verilen destek kanallarına başvurulur.
- Kampanyaya girmeden önce marjı kampanyalı fiyatla yeniden hesapla (`references/marj-hesabi.md`); indirim gösteriminde "önceki fiyat" kuralı için `pazarlama:pazarlama-mevzuati` (bkz. `references/indirim-ve-fiyat.md`). Hukuki tavsiye değildir.

## Panelde kontrol edilecekler

- Kategorinin komisyon oranı ve uygulandığı taban; hakediş süresi
- Anlaşmalı kargo fiyatları ve teslimat tercihlerin
- Başlık, görsel ve barkod kuralları; kategorinin zorunlu özellikleri
- Rozet eşiklerinin güncel değerleri ve mağaza puanın
- Açık kampanyalar ve katılım koşulları
