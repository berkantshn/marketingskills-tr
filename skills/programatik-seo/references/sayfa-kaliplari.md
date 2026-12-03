# Programatik SEO'nun 12 Sayfa Kalıbı

Veri noktalarını karıştırıp eşleştirmenin ötesinde, programatik SEO'da işe yaradığı görülmüş kalıplar bunlardır (orijinal paketteki "playbook"lar). Her kalıpta Türkçe arama kalıbı, değer şartları, URL yapısı ve Türkiye notları var. Slug'lardaki harf çevirisi `pazarlama:seo-denetimi` → `references/turkce-seo.md` kuralına göredir.

## İçindekiler
- 1. Şablonlar
- 2. Derlemeler
- 3. Dönüştürmeler
- 4. Karşılaştırmalar
- 5. Örnekler
- 6. Konumlar
- 7. Kitleler ("X için Y")
- 8. Entegrasyonlar
- 9. Sözlük
- 10. Çeviriler
- 11. Dizin
- 12. Profiller
- Kalıp seçimi (varlıklarına göre, kalıpları birleştirme)

## 1. Şablonlar

**Kalıp:** "[tür] şablonu", "ücretsiz [tür] şablonu", "[tür] örneği indir"
**Örnek aramalar:** "fatura şablonu", "özgeçmiş şablonu", "sunum şablonu", "teklif formu şablonu"

**Nedir:** Kullanıcının doğrudan kullanabileceği, indirilebilir veya etkileşimli şablonlar.

**Neden işe yarar:**
- Niyet yüksek, ihtiyaç hemen
- Paylaşılır ve bağlantı alır
- Ürün odaklı (product-led) şirketlere doğal uyar

**Değer şartları:**
- Gerçekten kullanılabilir şablon (yalnız önizleme değil)
- Her tür için birden çok varyasyon
- Ücretli seçeneklerle yarışacak kalite
- Kolay indirme ve kullanma akışı

**Türkiye notu:** Fatura, sözleşme, aydınlatma metni gibi resmî veya hukuki belge şablonlarında güncel olmayan ya da yanlış içerik kullanıcıya zarar verir. Belgenin bir uzman tarafından gözden geçirildiğini ve son kontrol tarihini sayfada belirt; hukuki şablonların hukuki tavsiye olmadığını yaz. e-Fatura/e-Arşiv gibi resmî biçimler entegratör yazılımında oluşur; "şablon" diye sunarken bu farkı açıkla.

**URL yapısı:** `/sablonlar/[tur]/` veya `/sablonlar/[kategori]/[tur]/`

---

## 2. Derlemeler

**Kalıp:** "en iyi [kategori]", "[sayı] [şey] önerisi"
**Örnek aramalar:** "en iyi ön muhasebe programları", "en iyi ücretsiz tasarım araçları", "en iyi e-ticaret altyapıları"

**Nedir:** Bir kategorideki seçenekleri sıralayan veya öneren derleme listeleri.

**Neden işe yarar:**
- Karşılaştırma yapan, yol gösterilmesini isteyen kişiler
- Ticari niyet yüksek
- Güncellendikçe uzun ömürlü

**Değer şartları:**
- Gerçek değerlendirme ölçütleri
- Gerçek deneme veya uzmanlık
- Düzenli güncelleme (tarih görünür)
- Ortaklık (affiliate) komisyonuna göre kurulmamış sıralama

**Türkiye notu:** Listede kendi ürünün varsa veya listelenen ürünlerden komisyon ya da ücret alıyorsan bunu açıkça belirt; reklam olduğu anlaşılmayan tanıtım örtülü reklamdır; ücretli, komisyonlu veya sponsorlu listelerde ve komisyonlu bağlantılarda örtülü reklam yasağı her durumda uygulanır. Ürünleri sıralıyorsan sıralama ölçütlerini göster, ücret karşılığı öne çıkarılan sonucu "reklam" diye işaretle. Kurallar: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (örtülü reklam ve sıralama bölümleri). Hukuki tavsiye değildir. Fiyatları TL ve vergiler dâhil, tarihle yaz.

**URL yapısı:** `/en-iyi/[kategori]/` veya `/[kategori]/en-iyileri/`

---

## 3. Dönüştürmeler

**Kalıp:** "[miktar] [birim] kaç [birim]", "[X] [Y] çevirme", "[şey] hesaplama"
**Örnek aramalar:** "100 dolar kaç TL", "inç cm çevirme", "pdf word çevirme", "brütten nete maaş hesaplama", "KDV hesaplama"

**Nedir:** Biçim, birim veya para birimi arasında dönüştürme yapan ya da bir hesap yürüten araçlar ve sayfalar.

**Neden işe yarar:**
- Anında fayda
- Arama hacmi çok yüksek
- Tekrar kullanım

**Değer şartları:**
- Doğru, güncel veri (kur verisinde kaynak ve güncelleme zamanı görünür)
- Hızlı, çalışan araç
- İlgili dönüştürmelere bağlantı
- Mobilde rahat kullanım

**Türkiye notu:** Vergi, maaş, kıdem tazminatı, taksit gibi hesaplarda oranlar ve parametreler sık değişir. Hesabın hangi tarihteki parametrelere göre yapıldığını yaz, sonucun bilgi amaçlı olduğunu belirt, parametreleri tek bir veri kaynağında tut ki her sayfa aynı anda güncellensin. Aracın kendisini kurmak için `pazarlama:ucretsiz-araclar`.

**URL yapısı:** `/cevir/[kaynak]-[hedef]/` veya `/[kaynak]-[hedef]-cevirici/`, hesaplayıcıda `/hesaplama/[konu]/`

---

## 4. Karşılaştırmalar

**Kalıp:** "[X] mi [Y] mi", "[X] vs [Y]", "[X] alternatifi", "[X] yerine"
**Örnek aramalar:** "WordPress mi Webflow mu", "notion vs coda", "figma alternatifleri"

**Nedir:** Ürünler, araçlar veya seçenekler arasında karşılıklı karşılaştırmalar.

**Neden işe yarar:**
- Satın alma niyeti yüksek
- Arama kalıbı net
- Rakip sayısıyla ölçeklenir

**Değer şartları:**
- Dürüst, dengeli analiz
- Gerçek özellik karşılaştırma verisi
- Kullanım durumuna göre net öneri
- Ürünler değiştikçe güncelleme

**Türkiye notu:** Türkiye'de karşılaştırmalı reklamda rakibin adına, markasına, logosuna, ticaret unvanına ve işletme adına yer verilmez; kendi sitendeki tanıtım sayfası da ticari reklamdır. Rakip adlı karşılaştırma şablonları yalnız yurt dışı pazarlar içindir ve orada da her rakip için ayrı doğrulama yükü vardır. Çerçeve, Türkçe arama kalıpları, rakip adı geçmeyen "Biçim 0" ve hukuki uyarılar: `pazarlama:karsilastirma-sayfalari`. Hukuki tavsiye değildir.

**URL yapısı:** `/karsilastirma/[x]-vs-[y]/` veya `/[x]-vs-[y]/`

---

## 5. Örnekler

**Kalıp:** "[tür] örnekleri", "[kategori] ilham"
**Örnek aramalar:** "açılış sayfası örnekleri", "e-posta konu satırı örnekleri", "portfolyo sitesi örnekleri"

**Nedir:** İlham için gerçek dünyadan örnek galerileri veya koleksiyonları.

**Neden işe yarar:**
- Araştırma aşamasındaki trafik
- Çok paylaşılır
- Tasarım ve yaratıcı araçlara doğal uyar

**Değer şartları:**
- Gerçek, kaliteli örnekler
- Ekran görüntüleri veya gömülü örnekler
- Kategori ve filtre
- Neden işe yaradıklarının analizi

**Türkiye notu:** Telif ve marka hakkının genel kuralları `pazarlama:pazarlama-mevzuati` → `references/telif-ve-marka.md` dosyasında; Kanundaki alıntı hallerinin hiçbiri reklam, satış sayfası veya tanıtım içeriğini saymaz; eser niteliği taşımayan içeriği teknik yolla çoğaltıp kullanmak da haksız rekabet sayılabilir (`references/telif-ve-marka.md` bölüm 6). Arayüz ekranlarının eser sayılıp sayılmadığı ve kısa, eleştirel kullanımların sınırı hâlâ açık (`references/teyit-gerekenler.md`, "Telif ve marka hakları (FSEK/SMK)"); örneklerin sahiplerini belirt, logoyu öne çıkarma ve sahibi kaldırılmasını isterse kaldır. Emin değilsen bir hukukçuya danış.

**URL yapısı:** `/ornekler/[tur]/` veya `/[tur]-ornekleri/`

---

## 6. Konumlar

**Kalıp:** "[il/ilçe] [hizmet]", "[il]'de [hizmet]", "[ilçe] [işletme türü]"
**Örnek aramalar:** "kadıköy diş kliniği", "ankara nakliyat", "izmir'de ortak çalışma alanı", "bursa en iyi restoranlar"

**Nedir:** Hizmet, işletme veya bilgi için konuma özel sayfalar.

**Neden işe yarar:**
- Yerel niyet çok büyük
- Coğrafyayla ölçeklenir
- Pazaryerleri ve dizinler için doğal

**Değer şartları:**
- Gerçek yerel veri (yalnız il adı değiştirilmiş metin yerine)
- Yerel hizmet verenler veya seçenekler
- Konuma özgü bilgi (fiyat, servis süresi, yerel kurallar)
- Harita faydalı

**Türkiye notu:** Kapı sayfası riski en yüksek kalıp budur. Hangi yerlerin sayfa hak ettiği, veri modeli, aynı adlı ilçeler ve kademeli yayın: [il-ilce-sayfalari.md](il-ilce-sayfalari.md). Şablon başlıklarda ek seçimi: [turkce-sablon-dili.md](turkce-sablon-dili.md).

**URL yapısı:** `/[hizmet]/[il]/` veya `/[hizmet]/[il]/[ilce]/` veya `/hizmet-bolgeleri/[il]/[ilce]/`

---

## 7. Kitleler ("X için Y")

**Kalıp:** "[sektör] için [ürün]", "[sektör] [ürün] programı", "[rol] için [çözüm]"
**Örnek aramalar:** "kuaför randevu programı", "muhasebeciler için CRM", "restoranlar için QR menü", "serbest çalışanlar için proje yönetimi"

**Nedir:** Belirli kitle veya sektörlere hitap eden özel açılış sayfaları.

**Neden işe yarar:**
- Arayanın bağlamıyla doğrudan konuşur
- Genel sayfalardan daha iyi dönüştürür
- Kitle sayısıyla ölçeklenir

**Değer şartları:**
- Kitleye gerçekten özgü içerik
- O kitle için önemli özellikler öne çıkmış
- O kitleden müşteri yorumları ve vakalar
- Kitleye özgü kullanım senaryoları ve sektör terimleri

**Türkiye notu:** Türkçe aramada aynı niyet "için"li ve "için"siz yazılır ("kuaförler için randevu programı" / "kuaför randevu programı"); ikisi tek sayfadır. Sektöre özgü yasal yükümlülükleri (ör. sağlık, finans, eczacılık) sayfada iddia olarak yazmadan önce doğrula; düzenlenmiş sektörlerde pazarlama kısıtlı olabilir (`pazarlama:pazarlama-mevzuati`, hukuki tavsiye değildir). Çoğul ekleri için [turkce-sablon-dili.md](turkce-sablon-dili.md) → "Çoğul ve 'için' yapısı".

**URL yapısı:** `/sektorler/[sektor]/` veya `/cozumler/[sektor]/`

---

## 8. Entegrasyonlar

**Kalıp:** "[ürünün] [diğer ürün] entegrasyonu", "[ürün] + [ürün]", "[ürün] [ürün] bağlama"
**Örnek aramalar:** "trendyol entegrasyonu", "e-fatura entegrasyonu", "iyzico woocommerce", "slack asana entegrasyonu"

**Nedir:** Ürününün diğer araçlarla nasıl çalıştığını anlatan sayfalar.

**Neden işe yarar:**
- Diğer ürünlerin kullanıcılarını yakalar
- Niyet yüksek (çözümü istiyorlar)
- Entegrasyon ekosistemiyle ölçeklenir

**Değer şartları:**
- Gerçek entegrasyon ayrıntıları (hangi veri, hangi yönde, ne sıklıkla)
- Kurulum adımları
- Bu ikilinin kullanım senaryoları
- Çalışan bir entegrasyon (yalnız duyurulmuş, var olmayan değil)

**Türkiye notu:** Türk SaaS ve e-ticaret yazılımlarında sık aranan entegrasyon grupları: pazaryerleri (Trendyol, Hepsiburada, n11, Amazon.com.tr), kargo firmaları, ödeme kuruluşları (iyzico, PayTR, Param), e-Fatura/e-Arşiv entegratörleri, muhasebe yazılımları, SMS ve İYS. Liste için `tools/TURKIYE.md`. Ortağın adını ve logosunu kullanma koşullarını ortağın marka veya iş ortaklığı kurallarından kontrol et.

**URL yapısı:** `/entegrasyonlar/[urun]/` veya `/baglantilar/[urun]/`

---

## 9. Sözlük

**Kalıp:** "[terim] nedir", "[terim] ne demek", "[kısaltma] açılımı"
**Örnek aramalar:** "e-Arşiv fatura nedir", "CRO nedir", "API ne demek", "CRM açılımı"

**Nedir:** Sektör terimleri ve kavramlarının öğretici tanımları.

**Neden işe yarar:**
- Huninin üstünde farkındalık
- Uzmanlık gösterir
- Doğal iç bağlantı fırsatları

**Değer şartları:**
- Açık, doğru tanımlar
- Örnek ve bağlam
- İlgili terimlere bağlantı
- Sözlükten daha derin

**Türkiye notu:** Türkçede birçok terim İngilizce, Türkçe ve kısaltma olarak üç biçimde aranır ("churn", "müşteri kaybı", "churn rate nedir"); hepsini tek sayfada ele al, her biçim için ayrı sayfa açma. Yasal terimlerde (KVKK, İYS, e-Fatura) tanımı resmî kaynakla tutarlı yaz.

**URL yapısı:** `/sozluk/[terim]/` veya `/ogren/[terim]/`

---

## 10. Çeviriler

**Kalıp:** Aynı içerik birden çok dilde
**Örnek aramalar:** "was ist SEO", "qué es pSEO", "what is e-invoice turkey"

**Nedir:** İçeriğinin başka dil pazarları için çevrilmiş ve yerelleştirilmiş hâli.

**Neden işe yarar:**
- Yepyeni pazarlar açar
- Birçok dilde rekabet daha düşük
- İçeriğin erişimini çoğaltır

**Değer şartları:**
- Kaliteli çeviri (gözden geçirilmemiş makine çevirisi yerine)
- Kültürel yerelleştirme
- hreflang etiketleri doğru uygulanmış
- Ana dili o dil olan birinin incelemesi

**Türkiye notu:** Türk şirketleri için tipik senaryolar yurt dışına satış (İngilizce, Almanca, Arapça) ve yurt dışındaki Türkçe konuşan kitlelerdir. Google'ın [spam politikaları](https://developers.google.com/search/docs/essentials/spam-policies#scaled-content) (İngilizce) değer katmadan otomatik çeviriyle çok sayfa üretmeyi ölçekli içerik kötüye kullanımı örnekleri arasında sayar. hreflang ve dil sürümleri: `pazarlama:seo-denetimi` → `references/uluslararasi-seo.md`.

**URL yapısı:** `/[dil]/[sayfa]/` veya `siteadi.com/en/`, `/de/` vb.

---

## 11. Dizin

**Kalıp:** "[kategori] araçları", "[tür] programları", "[kategori] firmaları"
**Örnek aramalar:** "yapay zekâ metin araçları", "e-posta pazarlama programları", "e-ticaret ajansları"

**Nedir:** Bir kategorideki seçenekleri listeleyen kapsamlı dizinler.

**Neden işe yarar:**
- Araştırma aşamasını yakalar
- Bağlantı mıknatısı
- Toplayıcılar ve değerlendiriciler için doğal

**Değer şartları:**
- Kapsamlı liste
- Yararlı filtreleme ve sıralama
- Kayıt başına ayrıntı (yalnız ad listesi değil)
- Düzenli güncelleme

**Türkiye notu:** Firma bilgilerini (adres, telefon, hizmetler) doğrulanmış ve tarihli tut; kapanmış firmaları kaldır. Ücretli öne çıkarma satıyorsan o kayıtları "reklam" diye işaretle ve sıralama ölçütünü göster (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`). Şirket unvanı, adresi ve vergi numarası gibi tüzel kişi bilgisi kişisel veri sayılmaz; şahıs firmalarında ise sahibinin adı ve iletişim bilgisini kişisel veri say. Resmî bir listedeki bilgiyi aynı amaçla, değiştirmeden ve düzeltme-kaldırma imkânı tanıyarak yeniden yayımlayan bir sitede Kurul ihlal bulmadı; ticari dizinler ve zenginleştirilmiş profiller hâlâ açık (`references/kvkk.md` bölüm 12). Hukuki tavsiye değildir.

**URL yapısı:** `/dizin/[kategori]/` veya `/[kategori]-dizini/`

---

## 12. Profiller

**Kalıp:** "[kurum veya kişi adı]", "[varlık] + [özellik]"
**Örnek aramalar:** "[şirket] kurucusu", "[şirket] genel merkezi nerede", "[şirket] kuruluş hikâyesi"

**Nedir:** Bilinen şirketler, kurumlar veya kişiler hakkında profil sayfaları.

**Neden işe yarar:**
- Bilgi niyetli trafik
- Konu otoritesi kurar
- B2B, haber ve araştırma siteleri için doğal

**Değer şartları:**
- Doğru, kaynaklı bilgi
- Düzenli güncelleme
- Özgün yorum veya derleme
- Vikipedi'nin tekrarı olmaması

**Türkiye notu:** Gerçek kişiler hakkındaki profiller kişisel veri işler. Bir bilginin herkese açık olması (ticaret sicili dâhil) onu KVKK'dan muaf kılmaz; veri yalnız kişinin onu açtığı amaçla bağlantılı ve sınırlı kullanılabilir (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md` bölüm 12). Ticari amaçlı dizinlerin ve kaynakta olmayan bilgiyle zenginleştirilmiş profillerin dayanağı hâlâ açık (`references/teyit-gerekenler.md`, "Gerçek kişiler hakkında veri yayımlamak"); güvenli yol: yalnız kişinin kendi yayımladığı bilgiyi aynı amaçla kullanmak, kaynağı göstermek, kolay düzeltme ve kaldırma yolu sunmak. Kurum profillerini tercih et, kişiler hakkında doğrulanmamış bilgi yazma. Hukuki tavsiye değildir.

**URL yapısı:** `/kisiler/[ad]/` veya `/sirketler/[ad]/`

---

## Kalıp seçimi

### Varlıklarına göre

| Elinde bu varsa | Şunu düşün |
|---|---|
| Kendi verin | Dizin, Profiller, Derlemeler |
| Entegrasyonları olan bir ürün | Entegrasyonlar |
| Tasarım veya yaratıcı ürün | Şablonlar, Örnekler |
| Birden çok kitle veya sektör | Kitleler |
| Gerçek yerel varlık | Konumlar |
| Araç veya hesaplayıcı | Dönüştürmeler |
| İçerik ve uzmanlık | Sözlük, Derlemeler |
| Uluslararası potansiyel | Çeviriler |
| Belirgin bir rakip ortamı | Karşılaştırmalar |

### Kalıpları birleştirme

- **Konumlar + Kitleler:** "İstanbul'da girişimler için pazarlama ajansları"
- **Derlemeler + Konumlar:** "İzmir'in en iyi ortak çalışma alanları"
- **Entegrasyonlar + Kitleler:** "Satış ekipleri için Slack"
- **Sözlük + Çeviriler:** Çok dilli öğretici içerik

Birleşim sayfa sayısını çarpar. Her bileşimin gerçek arama talebi ve kendine özgü verisi olmalı; yoksa birleşim kapı sayfası ve ölçekli içerik riskini de çarpar.
