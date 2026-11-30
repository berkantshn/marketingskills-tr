# Platform Kurulum Listeleri

Başlıca reklam platformları için kurulum kontrol listeleri. Etiket, piksel, Conversions API ve Gelişmiş Dönüşümlerin teknik kurulumu `pazarlama:donusum-takibi`'nde; ölçüm planı, GA4 ve UTM kuralları `pazarlama:analitik`'te. Platform arayüzleri ve sınırlar sık değişir; bir maddenin karşılığını bulamazsan platformun güncel yardım sayfasına bak. Görsel ve video ölçüleri için ayrıntılı tablo: `pazarlama:reklam-kreatifi` (henüz yayımlanmadıysa orijinal paketteki `ad-creative`).

## İçindekiler
- Türkiye'de her platformda ortak hazırlık
- Google Ads kurulumu (hesap temeli, dönüşüm takibi, analitik bağlantısı, kitleler, kampanya hazırlığı, öğeler, marka koruması)
- Meta reklam kurulumu (işletme portföyü, piksel ve takip, alan adı, kitleler, katalog, kreatif, uyum)
- LinkedIn reklam kurulumu (Kampanya Yöneticisi, Insight Tag, kitleler, lead formları, doküman reklamları, kreatif, bütçe)
- X reklam kurulumu
- TikTok reklam kurulumu
- Evrensel yayın öncesi kontrol listesi

## Türkiye'de her platformda ortak hazırlık

- [ ] Fatura bilgileri işletmenin resmî unvanı ve vergi numarasıyla girildi; reklam faturasına eklenen KDV ve ülke ek ücretleri bütçe planında (SKILL.md, "Bütçe, para birimi, fatura ve vergi"; ayrıntı için muhasebeci)
- [ ] Hesap para birimi TRY ve saat dilimi Türkiye (İstanbul) seçildi
- [ ] Çerez bandı ve onay yönetimi kurulu; reklam etiketleri onaydan önce çalışmıyor (`pazarlama:donusum-takibi`; hukuki çerçeve `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`, hukuki tavsiye değildir)
- [ ] Müşteri listesi yüklenecekse aydınlatma metni ve gerekiyorsa açık rıza hazır (aynı referans)
- [ ] Ödeme onayından sonra satın alma sayılıyor; kapıda ödeme, havale/EFT ve WhatsApp siparişlerinin nasıl sayılacağı kararlaştırıldı
- [ ] Kampanya, hesap ve UTM adlarında Türkçe karakter yok

## Google Ads kurulumu

### Hesap temeli

- [ ] Google Ads hesabı oluşturuldu ve doğrulandı (reklamveren doğrulaması istenirse tamamlandı)
- [ ] Fatura bilgileri ve ödeme yöntemi eklendi
- [ ] Saat dilimi ve para birimi doğru ayarlandı; Google'a göre para birimi sonradan değiştirilemez ([Google Ads: para birimi ayarları](https://support.google.com/google-ads/answer/9842104), İngilizce)
- [ ] Ekip üyelerine uygun erişim düzeyiyle hesap erişimi verildi

### Dönüşüm takibi

- [ ] Google etiketi tüm sayfalarda kurulu
- [ ] Dönüşüm işlemleri oluşturuldu (satın alma, lead, kayıt, telefon araması, WhatsApp tıklaması)
- [ ] Dönüşüm değerleri atandı (uygunsa; TRY, iade ve iptal düzeltmesi düşünüldü)
- [ ] Gelişmiş Dönüşümler etkin
- [ ] Test dönüşümleri doğru tetikleniyor
- [ ] GA4'ten dönüşüm içe aktarma (isteğe bağlı; aynı dönüşümü iki kez saymamaya dikkat)

### Analitik bağlantısı

- [ ] Google Analytics 4 bağlı
- [ ] Otomatik etiketleme açık
- [ ] GA4 kitleleri Google Ads'de kullanılabilir
- [ ] Alanlar arası takip kurulu (birden fazla alan adı veya harici ödeme sayfası varsa)

### Kitle kurulumu

- [ ] Yeniden pazarlama etiketi doğrulandı
- [ ] Web sitesi ziyaretçi kitleleri oluşturuldu:
  - Tüm ziyaretçiler (180 gün)
  - Önemli sayfa ziyaretçileri (fiyat, demo, ürün, sepet)
  - Dönüşenler (hariç tutma için)
- [ ] Customer Match listeleri yüklendi (KVKK şartlarıyla; [kitle-hedefleme.md](kitle-hedefleme.md))
- [ ] Benzer kitleler yerine optimize edilmiş hedefleme ve Demand Gen'deki benzer segmentler değerlendirildi (Google'da benzer kitleler 2023'te kalktı; [kitle-hedefleme.md](kitle-hedefleme.md))

### Kampanya hazırlığı

- [ ] Negatif anahtar kelime listeleri oluşturuldu (yayın öncesi başlangıç listesi; sonra arama terimleri raporuna göre, [denetim-korkuluklari.md](denetim-korkuluklari.md)):
  - Genel negatifler (ücretsiz, bedava, iş ilanı, kariyer, staj, şikayet, nasıl yapılır; ekli ve karaktersiz yazımlarıyla: "is ilani", "sikayet")
  - Rakip negatifleri (gerekirse)
  - Alakasız sektör terimleri
- [ ] Konum hedeflemesi ayarlandı (dâhil/hariç; "Varlık" seçeneği, [google-arama-rehberi.md](google-arama-rehberi.md))
- [ ] Dil hedeflemesi ayarlandı
- [ ] Reklam zaman planı ayarlandı (B2B'de mesai saatleri; WhatsApp veya telefona yönlendiriyorsan ekibin cevap verebildiği saatler)
- [ ] Cihaz teklif ayarları değerlendirildi

### Öğeler (eski adıyla uzantılar)

- [ ] Site bağlantıları (4-6 ilgili sayfa; sınırlar [rsa-cikti-kurallari.md](rsa-cikti-kurallari.md))
- [ ] Açıklama metinleri (ana faydalar, teklifler: taksit, ücretsiz kargo eşiği, iade süresi)
- [ ] Ek açıklamalı snippet'ler (türler, markalar, hizmet kataloğu)
- [ ] Arama öğesi (telefon lead'leri değerliyse)
- [ ] Potansiyel müşteri formu öğesi (kullanılıyorsa)
- [ ] Fiyat öğeleri (uygunsa; fiyat KDV dâhil ve sayfayla aynı)
- [ ] Görsel öğeleri (kullanılabildiği yerde)

### Marka koruması

- [ ] Marka kampanyası çalışıyor (marka terimlerini koru)
- [ ] Rakip kampanyaları değerlendirildi (rakip markasını anahtar kelime yapmanın sınırları: `pazarlama:pazarlama-mevzuati` → `references/pazaryeri-ve-vergi.md`; hukuki tavsiye değildir)
- [ ] Marka terimleri marka dışı kampanyaların negatif listelerinde; PMax'te marka hariç tutmaları ([google-arama-rehberi.md](google-arama-rehberi.md))

---

## Meta reklam kurulumu

### İşletme portföyü temeli

- [ ] İşletme portföyü (Business Manager) oluşturuldu
- [ ] İşletme doğrulandı (bazı reklam türleri veya WhatsApp Business API için gerekiyorsa)
- [ ] Reklam hesabı işletme portföyü içinde açıldı, para birimi TRY
- [ ] Ödeme yöntemi eklendi; fatura adresi ve vergi numarası girildi (Meta'nın Türkiye KDV uygulaması için SKILL.md)
- [ ] Ekip erişimi uygun rollerle ayarlandı
- [ ] WhatsApp'a tıklatan reklam kullanılacaksa WhatsApp numarası Sayfa'ya veya işletme portföyüne bağlı ([meta-karar-sistemi.md](meta-karar-sistemi.md))

### Piksel ve takip

- [ ] Meta Pikseli tüm sayfalarda kurulu (çerez onayına bağlı)
- [ ] Standart olaylar yapılandırıldı:
  - PageView (otomatik)
  - ViewContent (ürün/özellik sayfaları)
  - Lead (form gönderimleri)
  - Purchase (ödeme onayından sonra)
  - AddToCart (e-ticaretse)
  - InitiateCheckout (e-ticaretse)
- [ ] Sunucu tarafı takip için Conversions API (CAPI) kurulu; tarayıcı ve sunucu olayları tekilleştiriliyor
- [ ] Olay eşleşme kalitesi yeterli (orijinal paket 10 üzerinden 6'nın üstünü öneriyor)
- [ ] Olaylar Olay Yöneticisi'nde test edildi

### Alan adı

- [ ] Alan adı işletme portföyünde doğrulandı (bağlantı önizlemelerini kimin düzenleyebileceğini belirler; orijinal pakete göre Meta 2023'te olay yapılandırması için artık zorunlu olmayacağını söyledi, yine de öneriyor)
- [ ] Olay önceliklendirmesi kurmak gerekmiyor: orijinal pakete göre Meta 2023'te 8 olay sınırının ve önceliklendirmenin artık gerekmeyeceğini duyurdu. O zamandan beri değişen Olay Yöneticisi'nde doğrula (`pazarlama:donusum-takibi`)

### Kitle kurulumu

- [ ] Özel kitleler oluşturuldu:
  - Web sitesi ziyaretçileri (tümü, 30/60/90/180 gün)
  - Önemli sayfa ziyaretçileri
  - Video izleyenler (%25, %50, %75, %95)
  - Sayfa/Instagram etkileşenleri
  - WhatsApp'tan yazanlar (kullanılabiliyorsa)
  - Müşteri listesi yüklendi (KVKK şartlarıyla)
- [ ] Benzer kitleler oluşturuldu (%1, %1-3; kaynak büyüklüğü için [kitle-hedefleme.md](kitle-hedefleme.md))
- [ ] Sık kullanılan hedeflemeler için kayıtlı kitleler

### Katalog (e-ticaret)

- [ ] Ürün kataloğu bağlı
- [ ] Ürün feed'i doğru güncelleniyor (fiyat TRY, KDV dâhil ve sayfayla aynı; stok güncel)
- [ ] Katalog satış kampanyaları etkin
- [ ] Dinamik ürün reklamları yapılandırıldı

### Kreatif varlıklar

- [ ] Görseller doğru ölçülerde: Meta'nın Facebook akışı görsel rehberi 4:5 oranını (1440 × 1800 piksel) öneriyor ([Meta reklam rehberi](https://www.facebook.com/business/ads-guide/update/image/facebook-feed)); Hikâyeler/Reels için 9:16 dikey. Diğer yerleşimler için Meta reklam rehberindeki ilgili sayfaya bak
- [ ] Videolar doğru biçimlerde, altyazılı
- [ ] Reklam metni varyasyonları hazır ([reklam-metni-sablonlari.md](reklam-metni-sablonlari.md))
- [ ] Tüm hedef adreslerde UTM parametreleri

### Uyum

- [ ] Özel reklam kategorisi beyan edildi (kredi/finansal ürün, istihdam, konut veya sosyal konular/seçim/siyaset reklamıysa; hangi ülkelerde zorunlu olduğu değişebiliyor, [Meta: özel reklam kategorisi seçimi](https://www.facebook.com/business/help/298000447747885))
- [ ] Açılış sayfası Meta politikalarına uygun
- [ ] Reklamlarda yasaklı içerik yok; iddialar, indirim gösterimi ve ortaklık reklamı açıklaması mevzuata uygun (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`, hukuki tavsiye değildir)

---

## LinkedIn reklam kurulumu

### Kampanya Yöneticisi temeli

- [ ] Campaign Manager (Kampanya Yöneticisi) hesabı oluşturuldu
- [ ] Şirket sayfası bağlandı
- [ ] Fatura bilgileri eklendi
- [ ] Ekip erişimi ayarlandı

### Insight Tag ve takip

- [ ] LinkedIn Insight Tag tüm sayfalarda kurulu (çerez onayına bağlı)
- [ ] Etiket doğrulandı ve tetikleniyor
- [ ] Dönüşüm takibi yapılandırıldı:
  - Adres tabanlı dönüşümler
  - Olaya özgü dönüşümler
  - Mümkünse dönüşüm API'siyle CRM aşamaları ([b2b-ucretli-reklam-rehberi.md](b2b-ucretli-reklam-rehberi.md))
- [ ] Dönüşüm değerleri ayarlandı (uygunsa)

### Kitle kurulumu

- [ ] Matched Audiences oluşturuldu (yeniden hedefleme kitlelerini yayından önce kur; [linkedin-b2b-rehberi.md](linkedin-b2b-rehberi.md)):
  - Web sitesi yeniden hedefleme kitleleri
  - Şirket listesi yüklendi (hesap bazlı pazarlama için; [hesap-bazli-pazarlama.md](hesap-bazli-pazarlama.md))
  - Kişi listesi yüklendi (KVKK şartlarıyla)
- [ ] Benzer kitleler oluşturuldu (hesapta kullanılabiliyorsa)
- [ ] Sık kullanılan hedeflemeler için kayıtlı kitleler
- [ ] Audience Expansion ve LinkedIn Audience Network kararı verildi (B2B lead toplamada orijinal paket ikisini de kapalı öneriyor)

### Lead formları (kullanılıyorsa)

- [ ] Lead formu şablonları oluşturuldu
- [ ] Form alanları seçildi (dönüşüm için en aza indir)
- [ ] Gizlilik politikası ve aydınlatma metni adresi eklendi
- [ ] Teşekkür mesajı yapılandırıldı
- [ ] CRM entegrasyonu kuruldu (veya CSV dışa aktarma süreci; lead'lere ilk 24 saatte dönülüyor)
- [ ] Lead'e ticari ileti gönderilecekse onay ayrı alınıyor (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`)

### Doküman reklamları (kullanılıyorsa)

- [ ] Belgeler yüklendi (PDF, PowerPoint)
- [ ] Kilit yapılandırıldı (tam kilit veya önizleme)
- [ ] Lead formu bağlandı

### Kreatif varlıklar

- [ ] Tek görselli reklamlar: 1,91:1 (1200 × 628), 1:1 (1200 × 1200) veya önerilen dikey 4:5 ([LinkedIn: tek görselli reklam özellikleri](https://www.linkedin.com/help/lms/answer/a426534), İngilizce)
- [ ] Karusel görselleri hazır
- [ ] Video özellikleri karşılandı (kullanılıyorsa)
- [ ] Reklam metni karakter sınırları içinde (aynı belgeye göre):
  - Giriş metni: 150 önerilen, en fazla 3.000
  - Başlık: 70 önerilen, en fazla 200

### Bütçe değerlendirmesi

- [ ] Bütçe, hesabın gerçek tıklama maliyetine göre gerçekçi (LinkedIn çoğu zaman Meta ve Google'dan pahalıdır; küçük bir testle kendi tıklama maliyetini öğren)
- [ ] Kitle büyüklüğü doğrulandı (resmî alt sınır 300 üye; soğuk kampanyada orijinal paket 50 bin+ öneriyor)
- [ ] Günlük veya toplam bütçe kararı verildi
- [ ] Teklif stratejisi seçildi ([linkedin-b2b-rehberi.md](linkedin-b2b-rehberi.md), teklif ilerlemesi)

---

## X reklam kurulumu

### Hesap temeli

- [ ] Reklam hesabı oluşturuldu
- [ ] Ödeme yöntemi eklendi
- [ ] Hesap doğrulandı (gerekiyorsa)

### Takip

- [ ] X Pikseli kurulu (çerez onayına bağlı)
- [ ] Dönüşüm olayları oluşturuldu
- [ ] Web sitesi etiketi doğrulandı

### Kitle kurulumu

- [ ] Özel kitleler oluşturuldu:
  - Web sitesi ziyaretçileri
  - Müşteri listeleri (KVKK şartlarıyla)
- [ ] Takipçi benzerleri belirlendi
- [ ] İlgi alanı ve anahtar kelime hedefleri araştırıldı

### Kreatif

- [ ] Gönderi metni karakter sınırı içinde (orijinal pakete göre 280; reklam biçimine göre güncel X belgesine bak)
- [ ] Görseller: orijinal pakete göre 1200 × 675 (1,91:1) veya 1200 × 1200 (1:1)
- [ ] Video özellikleri karşılandı (kullanılıyorsa)
- [ ] Kartlar yapılandırıldı (web sitesi, uygulama vb.)

---

## TikTok reklam kurulumu

### Hesap temeli

- [ ] TikTok Ads Manager hesabı oluşturuldu
- [ ] İşletme doğrulaması tamamlandı
- [ ] Ödeme yöntemi eklendi

### Piksel ve takip

- [ ] TikTok Pikseli kurulu (çerez onayına bağlı)
- [ ] Olaylar yapılandırıldı (ViewContent, Purchase vb.)
- [ ] Events API kurulu (önerilir)

### Kitle kurulumu

- [ ] Özel kitleler oluşturuldu
- [ ] Benzer kitleler oluşturuldu
- [ ] İlgi alanı kategorileri belirlendi

### Kreatif

- [ ] Dikey video (9:16) hazır
- [ ] Doğal görünen içerik (fazla cilalı değil)
- [ ] İlk 3 saniye güçlü kanca
- [ ] Altyazı eklendi (çoğu kişi sessiz izler)
- [ ] Müzik/sesler seçildi (ticari kullanım lisansı olanlar; ticari hesaplarda kullanılabilen müzik kütüphanesi sınırlı olabilir)

---

## Evrensel yayın öncesi kontrol listesi

SKILL.md'deki kısa liste ("Platform kurulumu") her yayında yeterlidir; bu genişletilmiş hâlidir. Herhangi bir kampanyayı açmadan önce:

- [ ] Dönüşüm takibi gerçek bir dönüşümle test edildi (satın alma ödeme onayından sonra sayılıyor, değer TRY)
- [ ] Açılış sayfası hızlı yükleniyor (<3 sn)
- [ ] Açılış sayfası mobil uyumlu; Instagram ve Facebook uygulama içi tarayıcısında ödeme adımı denendi
- [ ] UTM parametreleri çalışıyor
- [ ] Bütçe doğru ayarlandı (günlük/toplam, TRY, KDV ve ek ücretler hesaba katıldı)
- [ ] Başlangıç/bitiş tarihleri doğru (kampanya günleri ve bayram tarihleri kontrol edildi)
- [ ] Hedefleme amaçlanan kitleyle uyuşuyor
- [ ] Reklam kreatifi onaylandı; iddialar ve indirim gösterimi mevzuata uygun
- [ ] WhatsApp veya telefona yönlendiriyorsan cevap verecek biri hazır
- [ ] Ekibe yayın haber verildi
- [ ] Raporlama panosu hazır
