# Huni Çözümleme (Funnel Hack)

Huni çözümleme modunun tamamı: hedeften bir müşteri gibi satın almak ve ilk reklamdan son takip iletisine kadar her adımı haritalamak. [urunun-icinden.md](urunun-icinden.md) dosyasını genişletir ve oradaki bütün kurallar geçerlidir: her eylemi kullanıcı onaylar, kullanıcının gerçek kimliği kullanılır, gelen kutusu kullanıcının alan adındadır, yanlış beyan yoktur ve kullanım koşulları rakiplerin satın almasını veya rekabet araştırmasını yasaklıyorsa bu mod çalıştırılmaz.

## İçindekiler
- Satın almadan önce
- Para yolunu haritala
- Testlerini bul
- Ücretli aramalarını oku
- Örnek dosyasını kur
- Huni haritası teslimatı

---

## Satın almadan önce

- **İlk satın almadan önce kullanıcıyla bir bütçe belirle:** toplam tutar (TL), ürünler ve üst satış tekliflerinin kabul edilip edilmeyeceği. Her satın alma, tutarıyla birlikte açık bir "evet" ister.
- **Kullanmak için al.** İadeyi yalnız satıcının yayımlanmış politikasına göre ve gerçek bir nedenle iste. Satın almaları iade veya cayma hakkına göre planlama; cayma hakkı tüketiciyi korumak içindir, araştırma bedavaya getirmek için değil (kurallar `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`; hukuki tavsiye değildir).
- **Kullanıcının ödeme yöntemini ve adını kullan.** Uydurma adlara açılmış sanal kartlar yok.
- **Hatalardan yararlanma.** Ödeme sayfası bir şeyi yanlış fiyatlıyorsa veya bir indirim yanlışlıkla üst üste biniyorsa not et, kullanma.
- **Gerçek bir alıcının kullanacağı giriş noktasını seç:** yayındaki bir reklam (`sc-ads` veya reklam kütüphanelerinden), bir lead mıknatısı (ücretsiz içerik karşılığı iletişim bilgisi isteyen teklif), pazaryeri mağazası veya ana sayfa. Hangisini seçtiğini kaydet, çünkü huniler girişe göre değişir.

## Para yolunu haritala

Her adımın ekran görüntüsünü al ve `buyume-analizleri/<rakip-kisa-ad>/huni/adimlar.csv` dosyasına kaydet:

`adim,adres,ekran,teklif,fiyat,capa_fiyat,cta,sayac_veya_kitlik,notlar`

| Adım | Ne kaydedilir |
|---|---|
| **Reklam** | Kanca, teklif ve UTM parametreleriyle birlikte tam açılış sayfası |
| **Açılış sayfası** | Başlık, teklif paketi, kanıt, garanti, eylem çağrısı (CTA), sayfa hızı |
| **Kayıt formu** | Alanlar, lead mıknatısı, KVKK aydınlatması ve onay metinleri, SMS ve e-posta onay kutuları (ayrı mı, önceden işaretli mi) |
| **Teşekkür sayfası** | Hemen ardından gelen teklif; çoğu zaman düşük fiyatlı bir ilk satın alma |
| **Ödeme sayfası** | Sepet ekleme teklifi (order bump: ödemeden hemen önce tek tıkla eklenen küçük ürün), ödeme seçenekleri (taksit tablosu, havale/EFT indirimi, kapıda ödeme, dijital cüzdanlar), ücretsiz kargo eşiği, abone ol-kazan, güven işaretleri, ön bilgilendirme ve mesafeli satış sözleşmesi onayı |
| **Üst ve alt satışlar** | Ödemeden sonraki her tek seferlik teklif (upsell: daha pahalısı veya ek ürün; downsell: reddedince sunulan daha ucuzu): ürün, fiyat ve reddedince ne olduğu |
| **Onay** | Satın alma sonrası teklifler, tavsiye istemi, hesap oluşturma |
| **Takip** | 30 gün boyunca her e-posta, SMS ve WhatsApp iletisi; [urunun-icinden.md](urunun-icinden.md) içindeki gibi kayıtlı |

Sonra yan yolları yürü:

- **Terk edilen sepet:** sepete ekle, e-postayı veya telefonu gir, çık. Gelen e-postaları ve SMS'leri, zamanlamalarını ve indirimin her iletide büyüyüp büyümediğini kaydet. Terk edilen sepet hatırlatması için resmî bir açıklama yok, ama henüz satın alma olmadığı ve amacı satışı tamamlatmak olduğu için tanıtım niteliği ağır basar; güvenli yol onu ticari ileti sayıp yalnız onaylı alıcıya göndermektir; kendi akışını kurmadan önce `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` ve `references/teyit-gerekenler.md` (hukuki tavsiye değildir).
- **Terk edilen kayıt:** akış e-postayı erken topluyorsa testi veya kayıt formunu başlat, yarıda bırak.
- **Açılır pencereler:** her birini neyin tetiklediği (süre, kaydırma, çıkış niyeti), teklif ve ikinci ziyarette değişip değişmediği (`pazarlama:acilir-pencereler`'e devret).
- **Webinar hunileri:** kayıt sayfası, onay, hatırlatma dizisi, tekrar izleme sayfası, satış konuşmasının başladığı dakika, teklif ve son tarih.
- **Test (quiz) hunileri:** her soru, dallar, her sonuç sayfası ve her sonucun aldığı teklif.

### Aciliyeti kontrol et

Her geri sayım sayacını, "son N ürün" ve "kampanya bu gece bitiyor" mesajını birkaç saat arayla iki temiz tarayıcı oturumunda ve belirtilen son tarihten sonra yeniden aç. Gördüğünü Gözlem olarak birebir yaz: "sayaç yeni oturumda yeniden başladı", "sayı üç gün 7'de kaldı". Aciliyetin kurgu olup olmadığı Çıkarımdır: hiç değişmeyen bir sayı satış olmadığını gösterebilir, yeniden başlayan bir sayaç da açıkça belirtilmiş ziyaretçiye özel bir teklif olabilir. Her iki durumda da aciliyeti dönüşümü getiren şeymiş gibi kopyalama. Türkiye'de gerçeğe aykırı aciliyet ve sahte indirim haksız ticari uygulama sayılabilir: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` ve `references/reklam-ve-etkileyici.md` (hukuki tavsiye değildir).

## Testlerini bul

- **`teardown.mjs experiments <alan-adı>`** istemci tarafı test araçlarını ve Optimizely ile GrowthBook için yapılandırmalarındaki okunabilir adları listeler. `fiyat_yillik_varsayilan_v3` veya `odeme_ek_corap` gibi adlar neyi test ettiklerine işaret eder; ama yapılandırmadaki bir ad durdurulmuş veya bitmiş olabilir. GrowthBook adresini (`apiHost`) hedef sayfadan aldığı için SKILL.md'deki **Güvenlik notu**'na uyarak çalıştır.
- **Varyant kontrolü:** açılış sayfasını, fiyat sayfasını ve ödeme sayfasını üç-dört temiz oturumda aç ve karşılaştır. Farklı başlıklar, fiyatlar veya sepet ekleme teklifleri canlı bir test veya kişiselleştirme olabilir; Çıkarım diye etiketle. Her varyantın ekran görüntüsünü al.
- **Dinamik metin:** bir reklam açılış sayfasında `?keyword=`, `?utm_term=` veya `?q=` değerini değiştir ve başlığın buna uyup uymadığına bak.
- **Bölgesel fiyat:** tarayıcı aracı ülke vekil sunucusunu (proxy) destekliyorsa fiyatları ülkeye göre karşılaştır. Kişiselleştirilmiş fiyat görürsen not et; kişisel veriye dayalı kişiselleştirilmiş fiyatta bu bilgi, güncel satış fiyatı ve kişiselleştirilmiş fiyat aynı alanda gösterilmeli; kişisel veri kullanmayan genel dinamik fiyat ise bu kuralın dışında kalır. Kurallar ve rastgele fiyat testlerinin açık kalan durumu: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` bölüm 8.

## Ücretli aramalarını oku

Bir SERP API'sinden (DataForSEO, SerpApi) veya elle, konum Türkiye seçilerek reklamlı arama sonuçları:

| Sorgu | Ne gösterir |
|---|---|
| Kendi marka adları | Markalarını koruyup korumadıkları ve kimin onların adına teklif verdiği |
| Senin marka adın | Senin adına teklif verip vermedikleri ve sana karşı reklam metinleri |
| Diğer rakiplerin adları | Kimi rakip saydıkları |
| Kategori terimleri ("en iyi X", "X programı", "yakınımdaki X", "X fiyatları") | Para ödedikleri reklam metinleri ve açılış sayfaları |
| "[markaları] alternatifi", "[markaları] fiyat" | Kendi hunilerini nasıl savundukları |

Her birinin reklam metnini ve açılış sayfasını tarihiyle kaydet. Rakip markasına reklam bulgularını `pazarlama:reklam-yonetimi` ve `pazarlama:karsilastirma-sayfalari`'na devret. Kendin rakip markasıyla reklam vermeden önce: rakibin tescilli markası e-ticaret alan adının ana unsuruysa bu yasak olabilir, bkz. `pazarlama:pazarlama-mevzuati` → `references/pazaryeri-ve-vergi.md` (hukuki tavsiye değildir).

## Örnek dosyasını kur

Tek dosya, `buyume-analizleri/<rakip-kisa-ad>/huni/ornekler.md`; türe göre gruplanmış, her öğe bağlantılı ve tarihli:

- **Kancalar:** reklamların, e-postaların ve açılış sayfalarının ilk satırları
- **Başlıklar ve alt başlıklar**
- **Teklif paketleri:** hediyeler, garantiler, taksit seçenekleri, fiyat çapaları
- **Kanıt:** müşteri yorumu biçimleri, rakamlar, logolar, yorum bileşenleri
- **Eylem çağrıları ve düğme metinleri**
- **E-posta konu satırları** gönderim günleriyle

Örnek dosyasını `pazarlama:teklif-tasarimi`, `pazarlama:metin-yazarligi` ve `pazarlama:eposta-akislari`'na devret. Yapıyı kopyala, kelimeleri asla: metinleri onların emeğidir ve korunur.

## Huni haritası teslimatı

`buyume-analizleri/<rakip-kisa-ad>/huni/harita.md`:

1. **Şema:** her adım fiyatıyla bir kutu, sırayla; reddetme ve terk etme dallarıyla
2. **Teklif paketi tablosu:** her ürün ve teklif, fiyatı, çapası ve nerede göründüğü
3. **Takip takvimi:** gün gün e-posta, SMS ve WhatsApp, tekliflerle
4. **Görülen testler:** araçlar, yapılandırma adları, varyantlar
5. **Aciliyet kontrolü sonuçları**
6. **Neyin kopyalanacağı, neyin kopyalanmayacağı:** kopyalanan her parçayı yürütecek skill'le (`pazarlama:teklif-tasarimi`, `pazarlama:donusum-optimizasyonu`, `pazarlama:acilir-pencereler`, `pazarlama:eposta-akislari`, `pazarlama:sms-ve-whatsapp`, `pazarlama:fiyatlandirma`, `pazarlama:odeme-duvari`)
7. **Harcama:** ne satın alındı, toplam ve yayımlanmış politikaya göre yapılan iadeler
