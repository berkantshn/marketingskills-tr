# Sayfa Bazında Dönüşüm Deneyi Fikirleri

Sayfa türüne göre düzenlenmiş A/B testi ve deney fikirleri. Her fikir bir hipotezdir; test tasarımı, örneklem büyüklüğü ve sonucun okunması için `pazarlama:ab-testi` (henüz yayımlanmadıysa orijinal paketteki `ab-testing`).

Yasal adımlar deney konusu değildir: ön bilgilendirme ve teyit, KVKK aydınlatması, açık rıza ve ticari ileti onay kutuları, çerez bandındaki "Reddet" seçeneği kaldırılmaz, önceden işaretlenmez veya gizlenmez. Bunlarda yalnız sunuluş biçimi (yer, okunurluk, açılma şekli) test edilir. Ayrıntı: `pazarlama:pazarlama-mevzuati`. Hukuki tavsiye değildir.

## Contents
- Ana sayfa deneyleri (üst bölüm, güven ve sosyal kanıt, özellikler ve içerik, menü ve kullanıcı deneyimi)
- Fiyat sayfası deneyleri (fiyat sunumu, fiyat sayfası deneyimi, itirazlar, güven işaretleri)
- Ürün sayfası deneyleri (e-ticaret)
- Sepet ve ödeme deneyleri (e-ticaret)
- Demo talebi sayfası deneyleri (form, sayfa içeriği, CTA ve yönlendirme)
- Kaynak / blog sayfası deneyleri (içerik CTA'ları, kaynak bölümü)
- Açılış sayfası deneyleri (mesaj uyumu, dönüşüm odağı, sayfa uzunluğu)
- Özellik sayfası deneyleri (özellik sunumu, dönüşüm yolu)
- Site geneli deneyler (site geneli testler, menü testleri)

## Ana sayfa deneyleri

### Üst bölüm (hero)

| Test | Hipotez |
|------|---------|
| Başlık varyasyonları | Somut mesaj mı, soyut mesaj mı |
| Alt başlığın açıklığı | Başlığı destekleyen bir alt başlık ekle veya iyileştir |
| İlk ekranda CTA | Belirgin bir CTA olsun mu |
| Üst görselin biçimi | Ekran görüntüsü, GIF, çizim, video veya gerçek ürün fotoğrafı |
| CTA düğme rengi | Kontrast ve görünürlük |
| CTA düğme metni | "Ücretsiz denemeyi başlat", "Hemen başla", "Demoyu izle" |
| Etkileşimli demo | Ziyaretçiyi ürünle hemen buluşturmak |

### Güven ve sosyal kanıt

| Test | Hipotez |
|------|---------|
| Logo yerleşimi | Üst bölümde mi, aşağıda mı |
| Üst bölümde vaka örneği | Sonucu hemen göstermek |
| Güven işaretleri | Güvenli ödeme, ödüller, sektör sertifikaları |
| Başlıkta sosyal kanıt | "10.000'den fazla işletme kullanıyor" (gerçek ve kanıtlanabilir olmalı) |
| Yorum yerleşimi | İlk ekranda mı, ayrı bölümde mi |
| Video yorumlar | Yazılı alıntıdan daha ilgi çekici mi |
| Puan rozeti | Google Yorumları, pazaryeri mağaza puanı veya uygulama mağazası puanı |

Kullanılan yorum ve puanlar satın alması doğrulanmış müşterilerden gelmeli ve kaynak mecradaki genel tabloyu yansıtmalı: `pazarlama:pazarlama-mevzuati` (bkz. `references/reklam-ve-etkileyici.md`).

### Özellikler ve içerik

| Test | Hipotez |
|------|---------|
| Özellik sunumu | Simge + kısa açıklama mı, ayrıntılı bölümler mi |
| Bölüm sırası | Değerli özellikleri yukarı taşı |
| İkincil CTA'lar | Sayfa boyunca ekle veya kaldır |
| Fayda mı özellik mi | Sonuçla açmak |
| Karşılaştırma bölümü | Rakiplere veya mevcut duruma (Excel, defter, el ile takip) karşı |

Rakibi adıyla anan karşılaştırmalar koşullara bağlıdır: `pazarlama:pazarlama-mevzuati` (bkz. `references/reklam-ve-etkileyici.md`). Hukuki tavsiye değildir.

### Menü ve kullanıcı deneyimi

| Test | Hipotez |
|------|---------|
| Yapışkan menü | CTA'lı, hep görünen menü |
| Menü sırası | Öncelikli öğeler kenarlarda |
| Menüde CTA düğmesi | Belirgin bir düğme eklemek |
| Destek aracı | Canlı destek mi, yapay zekâ sohbet robotu mu, WhatsApp düğmesi mi |
| Alt bilgi | İkincil dönüşümleri netleştirmek |
| Çıkış niyeti penceresi | Ayrılmak üzere olan ziyaretçiyi yakalamak (`pazarlama:acilir-pencereler`, henüz yayımlanmadıysa orijinal paketteki `popups`) |

---

## Fiyat sayfası deneyleri

### Fiyat sunumu

| Test | Hipotez |
|------|---------|
| Yıllık mı aylık mı | Tasarrufu vurgulamak mı, sadeleştirmek mi |
| Fiyat sonu | "…,90", "…,99" veya yuvarlak fiyat; Türk alışverişçinin alıştığı biçim |
| "En çok tercih edilen" rozeti | Hedef paketi öne çıkarmak |
| Paket sayısı | 2, 3 veya 4 görünür seçenek |
| Fiyat çapası | Paket sırasıyla beklentiyi çapalamak |
| Kurumsal paket | Fiyatı göstermek mi, "Bize ulaş" mı |
| KDV gösterimi (B2B) | "+KDV" mi, KDV dahil mi; hangisi daha az soru getiriyor |
| Taksit vurgusu | Yıllık planda aylık taksit tutarı mı, toplam tutar mı öne çıksın (toplam ve taksit sayısı her durumda görünür kalır) |

Tüketiciye gösterilen fiyat KDV dahil ve TL'dir; taksit tutarı öne çıkarılıyorsa toplam fiyat ve taksit sayısı da gösterilir: `pazarlama:pazarlama-mevzuati` (bkz. `references/indirim-ve-fiyat.md`, `references/reklam-ve-etkileyici.md`). Hukuki tavsiye değildir.

### Fiyat sayfası deneyimi

| Test | Hipotez |
|------|---------|
| Fiyat hesaplayıcı | Kullanıma dayalı fiyatı netleştirmek |
| Yönlendirmeli fiyat akışı | Çok adımlı sihirbaz mı, karşılaştırma tablosu mu |
| Özellik karşılaştırma biçimi | Tablo mu, açılır bölümler mi |
| Aylık/yıllık geçiş düğmesi | Tasarruf vurgulu |
| Paket önerme testi | Ziyaretçiye birkaç soruyla paket seçtirmek |
| Paket seçiminden sonraki ödeme akışı | Kaç adım gerekiyor |

### İtirazların karşılanması

| Test | Hipotez |
|------|---------|
| SSS bölümü | Fiyat itirazlarını karşılamak |
| Yatırım getirisi hesaplayıcı | Değeri maliyete karşı göstermek |
| Para iadesi garantisi | Belirgin yerleştirme (yasal cayma hakkından ayrı, ek bir taahhüt olarak) |
| Kullanıcı başı döküm | Ekip paketlerinde açıklık |
| Paket içeriğinin açıklığı | Hangi pakette ne var |
| Rakip karşılaştırması | Yan yana değer karşılaştırması |
| Ödeme seçenekleri | Kartla taksit, havale/EFT, kurumsal fatura seçeneğini göstermek |

### Güven işaretleri

| Test | Hipotez |
|------|---------|
| Değer odaklı yorumlar | Özellikle yatırım getirisine dair alıntılar |
| Müşteri logoları | Fiyat bölümünün yakınında |
| Puanlar | B2B yazılımda G2 / Capterra, tüketici ürünlerinde Google Yorumları veya mağaza puanı |
| Vaka özeti | Fiyat ve değerle ilgili somut sonuç |

---

## Ürün sayfası deneyleri (e-ticaret)

| Test | Hipotez |
|------|---------|
| Taksit bilgisinin yeri | Fiyatın hemen altında kısa özet mi, sekmede tablo mu |
| Kargo ve teslim bilgisi | "Yarın kargoda" bilgisini düğmenin yanına taşımak |
| Ücretsiz kargo eşiği | Ürün sayfasında eşiği ve kalan tutarı göstermek |
| Görsel sayısı ve türü | Stüdyo fotoğrafı mı, kullanım fotoğrafı mı, kısa video mu |
| Müşteri fotoğrafları | Yorumlarda gerçek kullanıcı fotoğraflarını öne çıkarmak |
| Beden yardımı | Beden tablosu mu, "Bedenimi bul" sorusu mu |
| Yorum özeti | Puan dağılımı ve en sık söylenenlerin özeti |
| Stok bilgisi | Gerçek stok azsa "Son 2 ürün" bilgisi (yalnız doğruysa) |
| Mobilde sabit "Sepete ekle" | Kaydırırken düğmenin görünür kalması |
| WhatsApp'tan soru sor | Ürün sayfasında soru sorma kanalı eklemek |

Stok ve süre bildirimleri gerçeğe aykırıysa haksız ticari uygulama sayılabilir; üstü çizili fiyat indirimli satış kurallarına uymalıdır: `pazarlama:pazarlama-mevzuati` (bkz. `references/reklam-ve-etkileyici.md`, `references/indirim-ve-fiyat.md`). Hukuki tavsiye değildir.

---

## Sepet ve ödeme deneyleri (e-ticaret)

| Test | Hipotez |
|------|---------|
| Misafir alışveriş | Üyeliği siparişten sonraya almak |
| Tek sayfa mı adım adım mı | Hangisi mobilde daha az terk getiriyor |
| Ücretsiz kargo ilerleme çubuğu | Sepet tutarını eşiğin üstüne taşımak |
| Eşiğe yakın ürün önerisi | Kalan tutara uygun tamamlayıcı ürün |
| Ödeme yöntemi sırası | En çok kullanılan yöntemi en üste ve açık getirmek |
| Taksit tablosunun gösterimi | Kart numarası yazılınca otomatik mi, baştan tablo mu |
| Havale/EFT indirimi | İndirim olsun mu; net gelire etkisiyle birlikte (`pazarlama:fiyatlandirma`) |
| Kapıda ödeme | Sunmak, sınırlamak veya bedeli değiştirmek; teslim alınmama oranıyla birlikte ölç |
| Kupon alanı | Açık kutu mu, "İndirim kodun var mı?" bağlantısı mı |
| Adres formu | İl/ilçe/mahalle listeleri mi, adres arama kutusu mu |
| 3D Secure hata metinleri | Anlaşılır Türkçe hata ve tek tıkla tekrar deneme |
| Güven bloğu | Ödeme düğmesinin yanında iade özeti, iletişim ve güvenli ödeme bilgisi |
| Ön bilgilendirme sunumu | Kaydırılabilir kutu mu, açılır pencere mi (adım kaldırılmaz) |

Ayrıntı: [odeme-sayfasi.md](odeme-sayfasi.md).

---

## Demo talebi sayfası deneyleri

### Form

| Test | Hipotez |
|------|---------|
| Alan sayısı | Daha az alan, daha yüksek tamamlama |
| Çok adım mı tek adım mı | İlerleme çubuğunun cesaretlendirmesi |
| Formun yeri | İlk ekranda mı, içerikten sonra mı |
| Telefon alanı | Olsun mu |
| Alan zenginleştirme | Otomatik doldurulabilecek alanları gizle |
| Form etiketleri | Alanın içinde mi, üstünde mi |

### Sayfa içeriği

| Test | Hipotez |
|------|---------|
| Formun üstünde faydalar | Talepten önce değeri pekiştirmek |
| Demo önizlemesi | Demo deneyimini gösteren video/GIF |
| "Demoda neler göreceksin" | Beklentiyi net koymak |
| Formun yanında yorumlar | Karar anında sürtünmeyi azaltmak |
| Formun altında SSS | Sık itirazları karşılamak |
| Video mu metin mi | Değeri anlatma biçimi |

### CTA ve yönlendirme

| Test | Hipotez |
|------|---------|
| CTA metni | "Demonu planla" mı, "15 dakikalık görüşme ayarla" mı |
| Hazır demo seçeneği | Canlı demonun yanında kayıtlı demo |
| Kişiselleştirilmiş mesaj | Ziyaretçi verisine veya kaynağına göre |
| Menüyü kaldırmak | Dikkat dağıtan öğeleri azaltmak |
| Takvim entegrasyonu | Sayfa içinde randevu mu, dış bağlantı mı |
| Nitelemeye göre yönlendirme | Bazılarını kendi kendine kuruluma, bazılarını satışa |
| WhatsApp seçeneği | Formun yanında "WhatsApp'tan yaz" seçeneği |

---

## Kaynak / blog sayfası deneyleri

### İçerik CTA'ları

| Test | Hipotez |
|------|---------|
| Yüzen CTA | Blog yazısında sabit CTA |
| CTA yeri | Metin içinde mi, yalnız yazının sonunda mı |
| Okuma süresi | Tahmini okuma süresini göstermek |
| İlgili kaynaklar | Yazı sonunda öneriler |
| Formlu mu serbest mi | İçeriğe erişim stratejisi |
| İçerik yükseltmeleri | Yazının konusuna özel ek içerik |

### Kaynak bölümü

| Test | Hipotez |
|------|---------|
| Menü ve filtreleme | İlgili içeriği bulmayı kolaylaştırmak |
| Arama | Belirli kaynağı bulmak (Türkçe karaktersiz aramalar dahil) |
| Öne çıkan kaynaklar | En iyi içeriği vurgulamak |
| Düzen | Izgara mı, liste mi |
| Konu paketleri | Temaya göre gruplanmış kaynaklar |
| İndirme takibi | Bir kısmını form arkasına koy, etkileşimi izle |

---

## Açılış sayfası deneyleri

### Mesaj uyumu

| Test | Hipotez |
|------|---------|
| Başlık uyumu | Reklam metniyle birebir aynı |
| Görsel uyumu | Reklam görseliyle aynı |
| Teklif uyumu | Reklamda söz verilen teklif sayfada da aynı |
| Kitleye özel sayfalar | Her segmente ayrı sayfa |

### Dönüşüm odağı

| Test | Hipotez |
|------|---------|
| Menüyü kaldırmak | Tek odaklı sayfa |
| CTA tekrarı | Sayfa boyunca birden fazla CTA |
| Form mu düğme mi | Doğrudan form mu, tıklayıp ilerleme mi |
| Aciliyet / kıtlık | Yalnız gerçekse mesajı test et |
| Sosyal kanıt yoğunluğu | Miktarı ve yeri |
| Video eklemek | Teklifi videoyla anlatmak |

Aciliyet ve kıtlık mesajları gerçek bir bitiş tarihine veya gerçek stoka dayanmalı; sürekli sıfırlanan sayaç kullanma: `pazarlama:pazarlama-mevzuati` (bkz. `references/indirim-ve-fiyat.md`). Hukuki tavsiye değildir.

### Sayfa uzunluğu

| Test | Hipotez |
|------|---------|
| Kısa mı uzun mu | Hızlı dönüşüm mü, eksiksiz argüman mı |
| Yalnız ilk ekran | En az kaydırma |
| Bölüm sırası | En önemli içerik önce |
| Alt bilgiyi kaldırmak | Menüyü ortadan kaldırmak (yasal sayfa bağlantıları ve iletişim bilgisi kalır) |

---

## Özellik sayfası deneyleri

### Özellik sunumu

| Test | Hipotez |
|------|---------|
| Demo / ekran görüntüsü | Özelliği çalışırken göstermek |
| Kullanım örnekleri | Müşteriler nasıl kullanıyor |
| Öncesi / sonrası | Etkiyi görselleştirmek |
| Video tanıtım | Özellik turu |
| Etkileşimli demo | Kayıt olmadan denemek |

### Dönüşüm yolu

| Test | Hipotez |
|------|---------|
| Deneme CTA'sı | Özelliğe özel deneme teklifi |
| İlgili özellikler | Diğer özelliklere bağlantı |
| Karşılaştırma | Rakiplerin aynı özelliğine karşı |
| Fiyat bağlantısı | İlgili pakete bağlamak |
| Vaka bağlantısı | Özelliğe özel başarı hikâyesi |

---

## Site geneli deneyler

### Site geneli testler

| Test | Hipotez |
|------|---------|
| Canlı destek / WhatsApp düğmesi | Dönüşüme etkisi |
| Çerez bandı deneyimi | Sayfayı daha az kapatan yerleşim ve boyut (eşit görünür "Kabul et" ve "Reddet" korunur: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`) |
| Sayfa hızı | Performans mı, özellik mi |
| Mobil deneyim | Duyarlı tasarımın iyileştirilmesi |
| Erişilebilirlik | Dönüşüme etkisi |
| Kişiselleştirme | Segmente göre dinamik içerik |

### Menü testleri

| Test | Hipotez |
|------|---------|
| Menü yapısı | Bilgi mimarisi |
| Arama kutusunun yeri | Ziyaretçinin içeriği bulması |
| Menüde CTA | Hep görünür dönüşüm yolu |
| İçerik haritası (breadcrumb) | Gezinme açıklığı |

Menü ve kategori yapısının kendisi için `pazarlama:site-mimarisi` (henüz yayımlanmadıysa orijinal paketteki `site-architecture`).
