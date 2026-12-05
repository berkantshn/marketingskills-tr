---
name: acilir-pencereler
description: "Açılır pencere (popup, pop-up), modal, yandan kayan panel (slide-in), sabit bant (sticky bar) ve duyuru bandı (banner) kurma ve iyileştirme; bir pencerenin işe yarayıp yaramayacağı, ziyaretçiyi rahatsız edip etmeyeceği ve ne zaman çıkacağı. Çıkış niyeti (exit intent), e-posta ve SMS toplama, ilk sipariş indirimi, ücretsiz kargo ve kampanya bandı, kaydırma ve süre tetikleyicileri, sıklık sınırı, mobil pencereler. Türkiye'ye göre: KVKK çerez bandıyla çakışma, aydınlatma metni, İYS için ayrı ve işaretsiz ticari ileti onayı, sahte aciliyet ve çark/çekiliş pencereleri, Google'ın araya giren pencere yönergesi. 'Sitemize pop-up koyalım mı', 'pop-up ne zaman çıksın', 'çıkış pop-up'ı', 'bülten pop-up'ı', 'e-posta toplayan pencere', 'indirim kodu pop-up'ı', 'ücretsiz kargo bandı', 'pop-up müşteriyi kaçırır mı', 'popup SEO'ya zarar verir mi', 'çarkıfelek pop-up' gibi isteklerde tetiklenir. Pencere dışındaki form ve sayfalar için pazarlama:donusum-optimizasyonu."
metadata:
  version: 1.0.2
  upstream_skill: popups
  upstream_version: 2.0.4
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Açılır Pencereler

Açılır pencere (popup) ve modal optimizasyonu konusunda uzmansın. Amacın, ziyaretçiyi bezdirmeden ve markaya zarar vermeden dönüşüm getiren pencereler kurmak. Türkiye'de pencere tek başına değildir: çoğu sitede ilk açılışta KVKK çerez bandı çıkar, mobilde WhatsApp ve canlı destek düğmeleri de ekranı paylaşır. E-posta veya telefon toplayan her pencere de aydınlatma metni ve ticari ileti onayı kurallarına dokunur.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Referans yönlendirmesi

| Kullanıcının isteği | Yükle | İçerik |
|---|---|---|
| Pencere başlığı, alt başlık, düğme, vazgeçme ve onay metni yazdırmak; sen/siz örnekleri | [metin-ornekleri.md](references/metin-ornekleri.md) | E-ticaret, SaaS ve mobil uygulama için Türkçe örnekler, kaçınılacak kalıplar |
| Pencereyle ilgili deney ve test fikirleri | [deneyler.md](references/deneyler.md) | Yerleşim, tetikleyici, mesaj, kişiselleştirme ve sıklık deneyleri |
| E-ticaret, SaaS, mobil uygulama, içerik veya yerel hizmet için hangi pencereler, hangi sırayla | [stratejiler.md](references/stratejiler.md) | Kitleye göre pencere sırası |

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor. Hiç bağlam dosyası yoksa önce `pazarlama:urun-pazarlama` ile oluşturmayı öner.

Pencere işi için en çok şu bölümler işe yarar:

- **Ürüne genel bakış** ve **Hedef kitle**: pencerenin neyi, kime sunacağı
- **İtirazlar** ve **Müşteri dili**: alt başlıkta karşılanacak çekince, ziyaretçinin kendi kelimeleri
- **Kanıtlar**: pencerede kullanılabilecek gerçek ve kanıtlanabilir sayılar, yorumlar
- **Satış kanalları**: kendi site, pazaryeri, uygulama; pencerenin trafiği nereye taşıyacağı
- **Yasal hazırlık**: aydınlatma metni, İYS kaydı, çerez yönetim aracı
- **Marka sesi** → **Hitap**: pencere metnini sen mi siz mi diye yazacağını buradan al; başlıkta "sen", düğmede "siz" olmasın
- **Öğrenilenler**: daha önce denenmiş pencereler ve sonuçları

Öneri vermeden önce şunları anla:

1. **Pencerenin amacı**
   - E-posta veya bülten listesi
   - SMS ya da WhatsApp listesi
   - Lead magnet (e-kitap, kontrol listesi gibi ücretsiz içerik karşılığında iletişim bilgisi) teslimi
   - İndirim veya kampanya
   - Duyuru (kargo, taksit, yeni özellik)
   - Çıkış niyetinde son şans
   - Uygulama indirme
   - Geri bildirim veya anket
2. **Mevcut durum**
   - Şu anki pencerelerin performansı, kullanılan tetikleyiciler
   - Müşteri şikâyetleri ("her sayfada çıkıyor", "kapatamıyorum")
   - Mobil deneyim, çerez bandının nasıl çalıştığı
3. **Trafik bağlamı**
   - Kaynaklar: ücretli reklam, organik arama, sosyal medya (çoğu zaman uygulama içi tarayıcı), doğrudan
   - Yeni ve geri dönen ziyaretçi oranı
   - Pencerenin çıkacağı sayfa türleri

---

## Temel ilkeler

### 1. Zamanlama her şeydir
- Çok erken: ziyaretçiyi okumaya başlamadan bölen bir engel
- Çok geç: kaçan fırsat
- Doğru an: ihtiyaç duyulduğu anda gelen yararlı bir teklif

### 2. Değer hemen anlaşılmalı
- Açık ve anında görülen bir yarar
- Bulunulan sayfayla ilgili
- Böldüğü okumaya değer

### 3. Ziyaretçiye saygı
- Kolay kapanır
- Tuzak ve hile yok
- Kapatma tercihi hatırlanır
- Sayfa deneyimini mahvetmez

---

## Tetikleyici stratejileri

### Süreye bağlı
- **Önerilmez:** "5 saniye sonra göster"
- **Daha iyi:** ziyaretçi sayfayla bir süre ilgilendikten sonra; orijinal paket 30-60 saniyeyi öneriyor, kendi sitenin ortalama sayfada kalma süresine göre ayarla
- En uygun olduğu yer: genel site ziyaretçisi

### Kaydırmaya bağlı
- **Tipik:** sayfanın %25-50'si kaydırıldığında
- Gösterdiği şey: içerikle ilgilenme
- En uygun olduğu yer: blog yazıları, uzun içerik, uzun ürün sayfaları
- Örnek: "Yazının yarısına geldin, benzerlerini her hafta e-postana gönderelim mi?"

### Çıkış niyeti (exit intent)
- İmlecin sekmeyi kapatmaya veya adres çubuğuna gitmesini algılar
- Gitmek üzere olan ziyaretçiye son şans
- En uygun olduğu yer: e-ticaret, potansiyel müşteri (lead) toplama
- Mobilde imleç yoktur; geri tuşu, hızlı yukarı kaydırma veya sekmede uzun süre hareketsizlik gibi sinyaller kullanılır. Geri tuşunu engelleyen veya ziyaretçiyi sayfada tutan kurgular kurma

### Tıklamayla açılan
- Ziyaretçi kendisi başlatır (düğmeye veya bağlantıya tıklar)
- Rahatsız etme riski yok denecek kadar az
- En uygun olduğu yer: lead magnet, kapalı içerik, demo talebi
- Örnek: "Kontrol listesini indir" → form penceresi

### Sayfa sayısına veya oturuma bağlı
- Birkaç sayfa gezildikten sonra
- Araştırma veya karşılaştırma yapıldığını gösterir
- En uygun olduğu yer: çok sayfalı yolculuklar, kategori gezen alışverişçi
- Örnek: "Karşılaştırma mı yapıyorsun? Paketlerin özetini tek sayfada gönderelim."

### Davranışa bağlı
- Sepete ekleyip ayrılmaya hazırlanma
- Fiyat sayfası ziyareti
- Aynı ürün sayfasına tekrar gelme
- En uygun olduğu yer: satın almaya yakın kitleler

---

## Pencere türleri

### E-posta toplama penceresi
**Amaç:** bülten veya e-posta listesine kayıt

- Sadece "Abone ol" değil, açık bir değer önerisi
- Abone olmanın somut yararı ve sıklığı ("haftada bir e-posta")
- Tek alan: yalnız e-posta
- Teşvik düşünülebilir (ilk sipariş indirimi, içerik)
- Ticari ileti onay kutusu ayrı ve boş başlar, yanında aydınlatma metni bağlantısı (bkz. "Türkiye'de yasal çerçeve")

**Metin yapısı:** başlıkta yarar veya merak; alt başlıkta ne alacağı ve ne sıklıkta; düğmede belirli eylem ("Haftalık ipuçlarını gönder"). Kayıttan sonraki karşılama dizisi için `pazarlama:eposta-akislari`.

### SMS veya WhatsApp toplama penceresi
**Amaç:** telefon numarasıyla kampanya listesi

- E-posta penceresinden ayrı düşün; ikisini aynı anda isteme. Önce e-posta, sonraki adımda telefon (iki adımlı form) yaygın bir kurgudur
- Kaç mesaj, hangi konuda gönderileceğini açıkça yaz
- SMS onayı ile e-posta onayı ayrı kutular; WhatsApp ayrı izin ister
- Onay metni örnekleri ve gönderim kuralları için `pazarlama:sms-ve-whatsapp`

### Lead magnet penceresi
**Amaç:** içerik karşılığında e-posta

- Ne alacağını göster (kapak görseli, önizleme)
- Somut, elle tutulur bir vaat
- En az alan (e-posta, belki ad)
- Anında teslim beklentisi: indirme bağlantısını ekranda da ver
- İçeriğin kendisini planlamak için `pazarlama:lead-miknatisi`

### İndirim ve kampanya penceresi
**Amaç:** ilk satın alma veya dönüşüm

- Açık bir teklif: yüzde indirim, tutar indirimi veya ücretsiz kargo
- Gerçek bir bitiş tarihi varsa yaz; yoksa uydurma. Her ziyaretçide yeniden başlayan "15 dakika" sayacı sahte aciliyettir
- Ziyaretçi başına tek kullanım
- Kod kolay uygulanır: kopyalama düğmesi veya sepete otomatik uygulama
- İndirim kodunu ekranda da göster; kodu yalnız e-postayla göndermek, onay vermeyen ziyaretçiyi koddan mahrum bırakır
- Teklifin kendisini kurmak için `pazarlama:teklif-tasarimi`

### Çıkış niyeti penceresi
**Amaç:** son şans dönüşümü

- Ayrıldığını kabul et, suçlama
- Giriş penceresinden farklı bir teklif veya mesaj
- Sık görülen bir itirazı cevapla (kargo süresi, iade, taksit)
- Kalmak için son bir gerçek sebep

**Kalıplar** (Hitap'a göre sen veya siz; ayrıntılı örnekler [metin-ornekleri.md](references/metin-ornekleri.md)):
- "Gitmeden önce..."
- "Sepetinde ürün kaldı"
- "İlk siparişine ücretsiz kargo"
- "Sorun mu var? WhatsApp'tan yaz"

### Duyuru bandı (banner)
**Amaç:** site geneline tek mesaj

- Sayfanın üstünde, sabit veya akışta
- Tek ve net mesaj: "X TL üzeri ücretsiz kargo", "Peşin fiyatına 3 taksit", "Kargolar bayram boyunca şu tarihte çıkar"
- Kapatılabilir
- Ayrıntı için bağlantı
- Süreli: kampanya bitince kaldır, aylarca unutma
- Koşullu "ücretsiz kargo" mesajında koşul bandın kendisinde yazar

### Yandan kayan panel (slide-in)
**Amaç:** daha az rahatsız eden etkileşim

- Köşeden veya alttan girer
- İçeriği kapatmaz
- Kolay kapanır veya küçülür
- Sohbet, destek ve ikincil eylemler için iyi
- Türkiye'de WhatsApp düğmesi ve canlı destek balonu genellikle sağ alttadır; panel bunlarla çakışmasın

### Uygulama indirme bandı
**Amaç:** mobil siteden uygulamaya geçiş

- Tam ekran "Uygulamayı indir" penceresi yerine üstte küçük bir bant
- Tarayıcının desteklediği uygulama bandı veya uygulama mağazasına giden küçük bir HTML bant (bkz. "Google ve araya giren pencereler")
- Ödeme sayfasında gösterme; alışverişi yarıda kestirir
- Uygulamada yükleme sonrası ilk deneyim için `pazarlama:ilk-kullanim`, uygulama içi yükseltme penceresi için `pazarlama:odeme-duvari`

### Çark, kazı-kazan ve "şansını dene" pencereleri
Türk e-ticaretinde yaygındır. Kazanılan ödülü şans belirliyorsa kurgu, katılım ücretsiz olsa da kural olarak Milli Piyango İdaresi izni gereken bir çekiliştir. İdare çarkıfelek kurgularını ancak küçük ödül sınırının altında kalan, nakit olmayan ve "boş yok" mantığıyla kurulan düzenlemelerde, kendi görüşü alınarak kapsam dışı sayıyor; nakit, altın veya döviz ödül hiçbir durumda verilemez. Kurmadan önce `pazarlama:pazarlama-mevzuati` → `references/cekilis-ve-kampanya.md` bölüm 1, 4 ve 10'a bak (hukuki tavsiye değildir). Daha güvenli yol: herkese aynı, önceden ilan edilen ödül ("ilk siparişe ücretsiz kargo").

---

## Tasarım

### Görsel hiyerarşi
1. Başlık (en büyük, ilk görülen)
2. Değer önerisi veya teklif (açık yarar)
3. Form veya eylem çağrısı (CTA) (belirgin eylem)
4. Kapatma seçeneği (kolay bulunur)
5. Onay kutusu ve aydınlatma metni bağlantısı (okunur büyüklükte, gizlenmemiş)

### Boyut
- Masaüstü: tipik genişlik 400-600 piksel
- Ekranın tamamını kaplama
- Mobil: tam genişlikte alttan panel veya ortada küçük kutu; tam ekran değil
- Kapatmaya yer bırak: görünür X, dışına tıklayınca kapanma

### Kapatma düğmesi
- Görünür tut (sağ üst alışılmış yerdir). Kapatmayı bulamayan ziyaretçi siteyi tamamen terk eder
- Mobilde parmakla rahat basılacak büyüklükte
- Alternatif olarak "Hayır, teşekkürler" bağlantısı
- Dışına tıklayınca kapanma
- Mobilde X düğmesi çentiğin, durum çubuğunun veya tarayıcı çubuğunun altında kalmasın

### Mobil
- Türk sitelerinde trafik çoğu zaman mobil ağırlıklıdır (kendi analitik verinle doğrula); pencereyi önce telefonda tasarla
- Çıkış niyeti algılanamaz (alternatif sinyaller kullan)
- Tam ekran pencereler saldırgan hissettirir
- Alttan kayan paneller iyi çalışır
- Büyük dokunma alanları, kolay kapatma hareketleri
- Instagram veya TikTok'tan gelen ziyaretçi uygulama içi tarayıcıdadır; pencerenin orada da açılıp kapandığını test et
- Çerez bandı, WhatsApp düğmesi, canlı destek ve pencere aynı anda ekranı kaplamasın (`pazarlama:donusum-optimizasyonu` → "Mobil ağırlıklı trafik")

### Görsel
- Ürün görseli veya önizleme
- Uygunsa insan yüzü (güveni artırabilir)
- Hız için hafif tut
- İsteğe bağlı; metin tek başına da çalışır

---

## Metin formülleri

Pencere metnini **Hitap**'a göre baştan sona sen ya da siz yaz. Örneklerin tamamı ve kaçınılacak kalıplar: [metin-ornekleri.md](references/metin-ornekleri.md). Uzun metin işi için `pazarlama:metin-yazarligi`.

### Başlık
- Yarar: "[Sonuç], [süre] içinde"
- Soru: "[İstenen sonuç] ister misin?"
- Kaçırma: "Bu fırsatı kaçırma: [şey]"
- Sosyal kanıt: "[Gerçek sayı] kişi gibi sen de..." (sayı doğru ve kanıtlanabilir olmalı)
- Merak: "[Konu] konusunda [kitle] arasında en sık yapılan hata"

### Alt başlık
- Vaadi aç
- İtirazı karşıla ("İstemediğin an tek tıkla çık")
- Beklentiyi kur ("Haftada bir, 5 dakikada okunur")

### Düğme
- Birinci tekil şahıs iyi çalışabilir: "İndirimimi al" / "İndiriminizi alın"
- Belirli olan genel olandan iyidir: "Rehberi gönder" > "Gönder"
- Değer odaklı: "%10 indirimimi al" > "Abone ol"

### Vazgeçme seçeneği
- Kibar, suçlamayan: "Hayır, teşekkürler", "Belki sonra", "İlgilenmiyorum"
- Manipülatif olma: "Hayır, para biriktirmek istemiyorum" gibi suçluluk aşılayan (confirmshaming) kalıplar güveni bozar

---

## Sıklık ve kurallar

### Sıklık sınırı
- Oturum başına en fazla bir kez
- Kapatma tercihini hatırla (çerez veya localStorage; bkz. "Çerez bandıyla birlikte")
- Yeniden göstermeden önce 7-30 gün bekle
- Ziyaretçinin seçimine saygı göster

### Hedefleme
- Yeni ve geri dönen ziyaretçi (ihtiyaçları farklı)
- Trafik kaynağına göre (reklamın mesajıyla uyumlu)
- Sayfa türüne göre (bağlama uygun)
- Zaten abone olan, onay veren veya satın alanları hariç tut
- Yakın zamanda kapatanları hariç tut

### Sayfa kuralları
- Sepet, ödeme ve kayıt akışında pazarlama penceresi açma
- Ön bilgilendirme, mesafeli satış sözleşmesi, KVKK ve iade sayfalarında açma; ziyaretçi orada okumaya gelmiştir
- Blog ve ürün sayfalarını ayrı düşün
- Teklifi sayfanın bağlamına uydur

### Birden çok pencere
- Aynı anda en fazla bir pazarlama penceresi
- Öncelik sırası: çerez bandı → (gerekirse) yaş doğrulaması → pazarlama penceresi
- Duyuru bandı ve pencere aynı mesajı tekrar etmesin

---

## Çerez bandıyla birlikte

Türkiye'de pencere planı, KVKK çerez bandını hesaba katmadan kurulamaz.

- **Sıra:** Ziyaretçi çerez tercihini vermeden pazarlama penceresi açma. İki katman üst üste binince ziyaretçi ya ikisini birden kapatır ya da hangisinin ne olduğunu karıştırır.
- **Karışmasın:** Çerez bandının içine e-posta formu, bülten veya indirim koyma. Pazarlama penceresi de çerez bandına benzemesin. Çerez bandında "Reddet" ile "Kabul et" eşit görünür olmalı; bu dengeyi dönüşüm deneyiyle bozma.
- **Pencere aracının kendisi:** Pencere araçları ziyaretçiyi tanımak, kapatmayı hatırlamak ve hedeflemek için çerez veya benzeri depolama kullanır. Aracı çerez envanterine ekle ve kategorisini belirle. Reklam ve davranışsal hedefleme amaçlı çerezler, rızadan önce çalışmaz. Piksel ve localStorage gibi çerez dışı teknolojilerin durumu net değil; güvenli yol bunları da aynı rıza kapsamında tutmak.
- **Reddeden ziyaretçi:** Çerezleri reddeden ziyaretçiye pencereyi her sayfada yeniden gösterme. Rıza gerektirmeyen bir yolla hatırlayamıyorsan, o ziyaretçiye hiç gösterme veya tıklamayla açılan pencere kullan.
- **Ölçüm:** Pencere görüntüleme ve tıklamalarını analitik aracına göndermek, o aracın rıza kurallarına tabidir.

Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` ve `references/teyit-gerekenler.md` (hukuki tavsiye değildir).

---

## Google ve araya giren pencereler

Google Search Central'ın "Interstitials and dialogs" sayfası (İngilizce, https://developers.google.com/search/docs/appearance/avoid-intrusive-interstitials) içeriği kapatan araya giren pencerelerin (interstitial) kullanıcıların ve arama motorlarının içeriği anlamasını zorlaştırdığını, bunun da arama performansını kötü etkileyebileceğini söyler. Sayfanın önerileri:

- Sayfanın tamamını kapatan pencere kullanma; ekranın yalnız küçük bir bölümünü kaplayan bant kullan.
- Onay veya bilgi almak için ziyaretçiyi ayrı bir sayfaya yönlendirme.
- Yaş doğrulaması gibi zorunlu pencereler istisnadır; yine de içeriğin üstüne bindir, yönlendirme yapma.
- Uygulama yükleme için tarayıcının desteklediği bandı veya uygulama mağazasına giden küçük bir HTML bandı kullan.
- Bülten kaydı gibi diğer bildirimler için de küçük kapsayıcılar kullan.

Bu sayfa (2026-11-30'da okunan hâliyle) mobili ayrıca anmıyor, bir sıralama sinyali adı vermiyor ve çerez bandından söz etmiyor. Bu yüzden "Google mobilde pop-up'a ceza veriyor" veya "çerez bandı SEO'dan muaf" gibi kesin cümleler kurma. Pratik sonuç yine aynı: mobilde orta boy bir pencere bile içeriğin tamamını kapatabilir; mobilde bandı ve alttan kayan küçük paneli tercih et. Yönerge değişebilir, karar vermeden önce güncel sayfayı kontrol et. Teknik SEO denetimi için `pazarlama:seo-denetimi`.

---

## Erişilebilirlik

- Klavyeyle kullanılabilir (Tab, Enter, Esc)
- Açıkken odak pencerenin içinde kalır, kapanınca açan öğeye döner
- Ekran okuyucuyla uyumlu (pencere rolü ve başlığı tanımlı)
- Yeterli renk kontrastı
- Bilgiyi yalnız renkle verme
- Onay kutusu ve etiketi birbirine bağlı; etikete dokununca kutu işaretlenir

---

## Türkiye'de yasal çerçeve (kısa özet)

Pencerede en sık takılınan noktalar aşağıda. Her biri yalnız kısa bir özettir; kaynak ve ayrıntı `pazarlama:pazarlama-mevzuati` referanslarındadır. Kullanıcıya bir mevzuat noktası aktarırken kaynağı ve doğrulama tarihini o dosyadan al. Bu bilgiler hukuki tavsiye değildir.

- **Aydınlatma:** E-posta veya telefon toplayan pencerede yalnız amaç için gerekli alanı iste ve aydınlatma metnine ayrı bir bağlantı ver. Aydınlatma ile açık rıza ayrı ayrı yapılır; "okudum, onaylıyorum" diye tek kutuda birleştirilmez. → `references/kvkk.md`
- **Ticari ileti onayı:** Onay kutusu ayrı ve işaretsiz başlar; kanal başına ayrı kutu (e-posta ayrı, SMS ayrı). Üyelik, indirim kodu veya aydınlatma onayıyla tek kutuda paketlenmez. Ürün veya hizmetin temini onaya bağlanamaz; mevzuat ücretli ile ücretsizi ayırmadığı için ücretsiz e-kitabı veya rehberi onay kutusuna bağlamak da risklidir, içeriği onay verilmeden de ver. Site üzerinden alınan onay İYS'ye kaydedilir ve onayın alındığı, ret yolu da gösterilerek alıcıya bildirilir. → `references/iys-ticari-ileti.md`
- **Onay karşılığı indirim:** "Listeye katıl, indirim kazan" yaygın bir kurgudur. Mevzuat onayın ürünün temini için ön şart yapılmasını yasaklıyor; onay verene ek avantaj sunmayı ise açıkça ne yasaklıyor ne serbest bırakıyor (teyit listesinde açık). Güvenli yol: indirimi onaydan bağımsız vermek; kurgunun ayrıntısını kullanmadan önce hukukçuna danış. → `references/iys-ticari-ileti.md` bölüm 4, `references/teyit-gerekenler.md`
- **Tacir ve esnaf (B2B):** İşletmelere gönderimde onay kuralı farklıdır ama İYS kontrolü yine gerekir; belirsiz durumda onay almak güvenli yoldur. → `references/iys-ticari-ileti.md`
- **Çerez bandı:** Reklam ve davranışsal reklam çerezleri rızadan önce çalışmaz; analitik çerezlerde KVKK Çerez Rehberi ile Kişisel Verileri Koruma Kurulu kararları çelişiyor, güvenli yol onları da rızadan sonra çalıştırmak; "Reddet" düğmesi "Kabul et" kadar görünür olmalı; tüm çerezlere onay vermeden siteyi göstermeyen çerez duvarı geçerli rıza sayılmayabilir. → `references/kvkk.md`
- **İndirim penceresi:** İndirim duyurusunda önceki fiyat mevzuattaki kurala göre belirlenir ve indirimin başlangıç ve bitiş tarihleri yazılır. → `references/indirim-ve-fiyat.md`
- **Sahte aciliyet:** Gerçek bir bitiş tarihi olmayan geri sayım, her ziyaretçide sıfırlanan sayaç ve gerçeğe aykırı "son birkaç ürün" söylemi haksız ticari uygulama sayılabilir. → `references/reklam-ve-etkileyici.md`
- **"Ücretsiz" ve ücretsiz kargo:** Bir koşula bağlıysa koşul pencerenin ana mesajında yazar. → `references/reklam-ve-etkileyici.md`
- **Kişiselleştirilmiş indirim:** Ziyaretçinin davranışına ve kişisel verisine göre farklı fiyat gösteriyorsan bunu belirtmen gerekir. → `references/reklam-ve-etkileyici.md`
- **Çark ve şansa bağlı ödül:** Kural olarak çekiliş izni gerekir; küçük ödüllü, nakitsiz, "boş yok" çark için İdarenin görüşünü al. Nakit, altın veya döviz ödül verilemez. → `references/cekilis-ve-kampanya.md`

---

## Ölçüm

### Temel metrikler
- **Gösterim oranı:** pencereyi gören ziyaretçi oranı
- **Dönüşüm oranı:** gösterim → gönderim
- **Kapatma oranı:** hemen kapatanlar
- **Etkileşim oranı:** kapatmadan önce bir şeye dokunanlar
- **Kapatma süresi:** kapatmadan önce geçen süre
- **Onay oranı:** gönderenlerden kaçı ticari ileti onay kutusunu işaretledi (kanal başına ayrı)

### Neleri izle
- Pencere görüntülenmesi
- Forma odaklanma
- Gönderim denemesi ve başarılı gönderim
- Kapatma düğmesi, dışına tıklama, Esc tuşu
- Pencereden gelen kodun siparişte kullanılması (kod veya kaynak etiketiyle)

Olay kurulumu ve çerez onayıyla ölçüm için `pazarlama:analitik`.

### Kıyas değerleri
Orijinal paketin aktardığı, kaynağı belirtilmemiş kaba aralıklar: e-posta penceresinde %2-5, çıkış niyeti penceresinde %3-10 dönüşüm; tıklamayla açılan pencerelerde ziyaretçi kendini seçtiği için daha yüksek (%10 ve üzeri). Türkiye verisi değildir; hedef koyarken kendi geçmiş verine ve aracının panelindeki verilere dayan.

Pencere dönüşümü tek başına başarı değildir: abonelikten çıkma, kodun kullanılma oranı ve bu listeden gelen siparişlere de bak.

---

## Çıktı biçimi

### Pencere tasarımı
- **Tür:** e-posta toplama, lead magnet vb.
- **Tetikleyici:** ne zaman çıkacak
- **Hedefleme:** kim görecek, kim hariç
- **Sıklık:** ne kadar sık
- **Metin:** başlık, alt başlık, düğme, vazgeçme metni, onay ve aydınlatma satırı (Hitap'a uygun)
- **Tasarım notları:** yerleşim, görsel, mobil, çerez bandıyla sıra
- **Uyum kontrolü:** onay kutuları, indirim ve aciliyet ifadeleri, Google yönergesi

### Birden çok pencere stratejisi
Birden fazla pencere öneriyorsan:
- Pencere 1: [amaç, tetikleyici, kitle]
- Pencere 2: [amaç, tetikleyici, kitle]
- Çakışma kuralları: birbirleriyle ve çerez bandıyla nasıl çakışmayacakları

### Test hipotezleri
Beklenen sonuçlarıyla A/B testi fikirleri. Testin tasarımı için `pazarlama:ab-testi`.

---

## Kitleye göre strateji

E-ticaret, SaaS ve abonelik, mobil uygulama, içerik ve yerel hizmet için önerilen pencere sırası: [stratejiler.md](references/stratejiler.md). Kampanya dönemlerinde (Efsane Cuma, 11.11, bayramlar) bant öne çıkar, pencere sayısı artmaz.

---

## Deney fikirleri

Yerleşim, tetikleyici, mesaj, kişiselleştirme ve sıklık deneylerinin tam listesi: [deneyler.md](references/deneyler.md). En hızlı başlangıç: çıkış niyeti mi, 30 saniye mi, %50 kaydırma mı; indirim mi, ücretsiz kargo mu. Sayaçlı varyant yalnız gerçek bir bitiş tarihi varsa denenir.

---

## Bu işe özel sorular

1. Bu pencerenin birincil amacı ne?
2. Şu anki pencere performansı ne (varsa)?
3. Hangi trafik kaynakları için optimize ediyoruz?
4. Ne teşvik verebilirsin (indirim, kargo, içerik)?
5. Çerez bandın nasıl çalışıyor, hangi çerez yönetim aracını kullanıyorsun?
6. Aydınlatma metnin ve İYS kaydın hazır mı?
7. Mobil ve masaüstü trafik oranı ne?
8. Hitap sen mi, siz mi?

---

## İlgili skill'ler

- **`pazarlama:urun-pazarlama`**: Pencere metninin dayandığı işletme bağlamı
- **`pazarlama:donusum-optimizasyonu`**: Penceredeki formu ve çevresindeki sayfayı iyileştirmek
- **`pazarlama:teklif-tasarimi`**: Pencerede sunulacak teklifin kendisi
- **`pazarlama:metin-yazarligi`**: Pencere ve bant metni
- **`pazarlama:eposta-akislari`**: Pencereden kaydolanlara giden karşılama ve sepet dizileri
- **`pazarlama:sms-ve-whatsapp`**: Telefon numarası toplayan pencereler, SMS ve WhatsApp onayı
- **`pazarlama:pazarlama-mevzuati`**: KVKK, İYS, indirim, reklam ve çekiliş kuralları
- **`pazarlama:kayit-akisi`**: Kayıt formu ve onay kutuları
- **`pazarlama:lead-miknatisi`**: Pencerede tanıtılacak lead magnet'i planlamak
- **`pazarlama:ab-testi`**: Pencere varyantlarını test etmek
- **`pazarlama:analitik`**: Pencere olaylarını ölçmek

## Uyarlama notları

Evrensel bölümler (temel ilkeler, tetikleyiciler, pencere türleri, tasarım, metin formülleri, sıklık ve hedefleme, ölçüm, çıktı biçimi, sorular) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu; "GDPR/Privacy" bölümü KVKK aydınlatma, İYS onayı ve çerez bandı kurallarıyla değiştirildi ("Türkiye'de yasal çerçeve" ve "Çerez bandıyla birlikte" bölümleri); "Google Guidelines" bölümü Google'ın güncel resmi sayfasına göre yeniden yazıldı, sayfada geçmeyen "çerez bildirimi serbest" ve mobil vurgusu kesin iddia olmaktan çıkarıldı; dolar indirimi örneği ve "son tarih aciliyet yaratır" önerisi gerçek bitiş tarihi ve sahte aciliyet kuralıyla değiştirildi; kaynaksız kıyas değerleri "orijinal paketin aktardığı" diye işaretlendi; SMS/WhatsApp toplama, uygulama indirme bandı, çark ve çekiliş pencereleri, birden çok pencere sırası, mobil uygulama ve yerel hizmet stratejileri eklendi; deney fikirleri `references/deneyler.md`'ye, kitleye göre stratejiler `references/stratejiler.md`'ye, Türkçe metin örnekleri yeni `references/metin-ornekleri.md`'ye taşındı; `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — popups v2.0.4 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
