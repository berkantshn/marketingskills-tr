# Hepsiburada

Resmî kaynaklar (hepsi Kasım 2026'da kontrol edildi):

- Satıcı çözüm merkezi (herkese açık giriş sayfası; komisyon, kargo ve platform kuralları dosyalarına buradan ulaşılır): https://merchant.hepsiburada.com/cozummerkezi/merchant
- Platform Kılavuzu (PDF): https://images.hepsiburada.net/cst/assets/solutioncenterui/downloads/platform-kilavuzu.pdf
- Kategori bazlı komisyon oranları (PDF): https://images.hepsiburada.net/cst/assets/solutioncenterui/downloads/komisyon-oranlari.pdf
- Kargo tutarları (PDF): https://images.hepsiburada.net/cst/assets/solutioncenterui/downloads/cargo.pdf
- Geliştirici portalı, "Katalog Ürün Giriş Önemli Bilgiler": https://developers.hepsiburada.com/tr/companies/hepsiburada
- Hepsi Akademi (eğitim videoları giriş ister): https://akademi.hepsiburada.com/portal

Satıcı panelinin içindeki yardım ekranları ve akademi videoları giriş gerektirdiği için okunamadı; aşağıda "panelde kontrol et" denen her şey için **satıcı panelinde kontrol et**.

## İçindekiler
- Tekil katalog ve ürün girişi
- Barkod, görsel ve varyant
- Ürün bilgisinin doğruluğu ve ürün güvenliği
- Komisyon, vade ve kargo (yapı)
- Buybox (satın alma kutusu) ve satıcı puanı
- Arama sıralaması
- Sipariş, iptal ve ceza tabloları
- Panelde kontrol edilecekler

---

## Tekil katalog ve ürün girişi

- Hepsiburada **tekil katalog** yapısıyla çalışır: bir ürün kataloga daha önce eklenmişse satıcı, satışa açmadan önce ürün bilgilerini kontrol etmeli; hatalı bilgi varsa satışa açmamalı ve ürün güncelleme talebinde bulunmalıdır. Marka, görsel ve açıklama bilgilerinin doğru ve eksiksiz girilmesi satıcının sorumluluğundadır; hatalı veya eksik bilgiden doğan cezalar satıcıya yansıtılır (Platform Kılavuzu, bölüm 1.B).
- Ürün yalnız **uç (leaf), aktif ve kullanılabilir** kategorilere açılabilir; kategori, ürünün hangi özellikleri taşıyacağını belirler. Her kategori özelliği için zorunlu olup olmadığı (`mandatory`), serbest metin mi liste mi olduğu ve birden çok değer alıp almadığı tanımlıdır; liste karşılığı olan özelliklerde Hepsiburada'nın değerlerinin kullanılması önceliklidir (geliştirici portalı).
- Gönderilen ürün şu durumlardan geçer: incelenecek → ürün bilgileri eksik (eksikler bildirilir) → katalog sürecinde → **eşleşen** (ürün katalogda zaten varsa; satıcı eşleştirmeyi gözle kontrol edip onaylar veya reddeder) → satışa hazır (geliştirici portalı).
- Fiyat girişinde, yayındaki fiyatların ortalamasına göre aşırı sapmaları yakalayan bir koruma mekanizması vardır; sınırı aşan ürün sıfır fiyat ve stokla oluşturulur (geliştirici portalı). Yanlış girilen fiyatın satışa çıkmaması için bu iyidir, ama fiyatı bilerek çok farklı girdiysen ürünün satışa açılmadığını kontrol et.

## Barkod, görsel ve varyant

Kaynak: geliştirici portalı (yukarıda)

- Ürün dosyasındaki barkod alanı "EAN13 Ürün barkodu" olarak tanımlanır. Barkodsuz ürünler için bir yol olup olmadığını herkese açık sayfalarda doğrulayamadık; **satıcı panelinde kontrol et**.
- Görseller PNG veya JPG olmalıdır; görsel adresi erişilebilir olmalı, yoksa sistem birkaç kez dener ve ürün yeniden gönderilene kadar görsel yüklenmez. Entegrasyon şablonunda beş görsel alanı ve bir video alanı (yalnız MP4) vardır.
- Varyantlar (renk, beden vb.) aynı `VaryantGroupID` ile gruplanır.
- Görselin en küçük ölçüsü, arka plan kuralı ve başlık uzunluğu herkese açık resmî sayfalarda bulunamadı; **satıcı panelinde ve Hepsi Akademi'nin "Ürün Ekleme" eğitiminde kontrol et**. Genel ilkeler için `SKILL.md`'deki görsel bölümüne bak.

## Ürün bilgisinin doğruluğu ve ürün güvenliği

Platform Kılavuzu (bölüm 1.A), uzaktan satılan ürünler için ürün güvenliği mevzuatı kapsamında ürün gruplarına göre doldurulması gereken güvenlik bilgilerinin eksiksiz ve doğru olmasını ister ve eksik veya hatalı bilginin idari yaptırımlara, satışın durdurulmasına ve ürünün toplatılmasına yol açabileceğini belirtir. Satışa yasak ürünler satıcı sözleşmesinde ayrı bir başlıkta sayılır (bölüm 1.C); sahte, replika veya taklit ürün satışı yasaktır ve şüphe hâlinde alacaklara bloke konabilir (bölüm 3).

Ürün güvenliği mevzuatı bu paketin mevzuat skill'inde yer almıyor; hangi bilgilerin zorunlu olduğunu ürün grubuna göre bir hukukçuyla veya ürün güvenliği danışmanıyla teyit et.

## Komisyon, vade ve kargo (yapı)

Oran ve tutarlar burada yazılmaz; hesap için `references/marj-hesabi.md`.

- **Komisyon:** Kategori ve ürün grubuna göre değişir; komisyon dosyasında "Tüm komisyonlar listeleme fiyatı üzerinden +KDV olarak hesaplanacaktır." yazar. Dosyada bazı kategorilerde marka bazlı komisyon sütunu ve **vade** sütunu (teslimattan sonra kaç iş gününde ödeneceği) da vardır. Dosya dönemsel güncellenir; her hesapta güncel dosyayı veya paneli kullan.
- **Kargo:** Kargo tutarları dosyası, kargo firmalarına göre desi bazlı fiyatları KDV hariç verir ve yürürlük tarihini belirtir. Hangi firmayla, hangi teslimat profiliyle çalıştığını panelde kontrol et.
- Hepsiburada akademisinde ayrıca kargo tutarları, muhasebe kayıtları ve faturalar için eğitimler vardır (giriş gerektirir).

## Buybox (satın alma kutusu) ve satıcı puanı

Kaynak: Platform Kılavuzu, bölüm 4.A

Aynı ürünü satan satıcıların satın alma kutusundaki sırası şu kriterlerin ağırlıklandırılmasıyla belirlenir:

1. Satıcının fiyatı
2. Satıcının fiyatının o ürünün en düşük fiyatına oranı
3. Taahhüt edilen kargoya verme süresi ve bu süreye uyulup uyulmadığı
4. Kargoya verme süresinin diğer satıcılar arasında en kısa olup olmadığı
5. Son bir ayda o üründen yapılan satış adedi
6. Satıcının puanı

**Satıcı puanı** 10 üzerinden hesaplanır, her gün yeniden hesaplanır ve 30-60-90 günlük kırılımlarla ağırlıklandırılır. Girdiler:

- Siparişlere ilişkin müşteri geri bildirimleri: iade, eksik/yanlış ürün, hasarlı ürün, eksik fatura, eksik parça (talepler kategori bazında ağırlıklandırılır)
- Tedarik sürecindeki başarı
- Müşterilerin siparişlere verdiği puanlar
- Müşteri taleplerine dönüş süresi
- Sisteme yüklenen fatura oranı

Akademide "Yeni Satıcı Puanı" ve "Satıcı Puanı Nasıl Hesaplanır?" eğitimleri vardır; kriterlerin yenilendiği belirtiliyor (https://akademi.hepsiburada.com/portal/course/yeni-satici-puani-270193 , Kasım 2026'da kontrol edildi, video giriş ister). Güncel ağırlıkları **satıcı panelindeki satıcı puanı değerlendirme raporundan kontrol et**.

## Arama sıralaması

Kaynak: Platform Kılavuzu, bölüm 4.A

Hepsiburada arama sonuçlarındaki sıralamada şunları esas aldığını yazar: toplam satış adedi ve en çok satan varyantların satışı; dönüşüm oranı (ürün sayfası görüntülendikten sonra satın alma oranı); tıklama oranı; arama kelimesiyle ilgili kategorinin öne çıkarılması; değerlendirme (güven) puanı; öne çıkarılan etiketler (kampanyalı ürün, yeni sezon, yeni marka vb.); arama kelimesiyle ilgili reklamlı ürünlerin belirli bir sıklık ve sırayı geçmeyecek şekilde öne çıkarılması.

Pratik sonucu: başlıkta ve özelliklerde müşterinin aradığı kelimeler (tıklama ve alaka), iyi görseller ve doğru bilgi (dönüşüm), az iade ve iyi yorum (güven puanı) sıralamaya doğrudan girer.

## Sipariş, iptal ve ceza tabloları

Kaynak: Platform Kılavuzu, bölüm 2

- Satıcı, panelde belirlediği **kargoya teslim süresi** içinde ürünü kargoya vermekle yükümlüdür; süreyi gerçekçi ve kısa tut.
- Geç kargolama veya gönderi kodunu panele girmeme; stok yokluğu veya tedarik edememe nedeniyle iptal; alıcıyı platform dışından arama, iade ürününü teslim almama, faturasız gönderim, yanlış/kusurlu/eksik gönderim gibi durumlar için ürün bedeline göre kademelenen ceza tabloları vardır. Tutarlar kılavuzda ve satıcı sözleşmesinde yazar; burada tekrarlanmaz.
- Tedarik edilemeyen üründe satış askıya alınabilir. Satıcı ürünü gönderemezse sipariş, ürünü satan başka bir satıcıdan karşılanabilir ve fiyat farkı satıcıya fatura edilebilir ("sipariş kaydırma").
- Alıcıyla platform dışından iletişime geçmek ceza sebebidir; müşteri verisinin pazarlama için kullanımı ayrıca KVKK ve ticari ileti kurallarına tabidir: `pazarlama:pazarlama-mevzuati` (bkz. `references/kvkk.md` ve `references/iys-ticari-ileti.md`). Hukuki tavsiye değildir.

## Panelde kontrol edilecekler

- Güncel komisyon dosyası: kategorin, varsa marka komisyonu ve vade
- Güncel kargo tutarları ve teslimat profilin
- Kategori özelliklerinden hangilerinin zorunlu olduğu
- Görsel ölçüsü, arka plan ve başlık kuralları
- Kampanyalara katılım koşulları (akademide "Kampanyalar" kategorisi)
- Satıcı puanı değerlendirme raporu ve güncel ağırlıklar
- Ürün güvenliği bilgi alanları (ürün grubuna göre)
