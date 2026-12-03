# Türkiye'ye Özgü Araç Fikirleri

Türkiye'de çok aranan, işletmelerin pazarlama aracı olarak kurabileceği hesaplayıcı ve kontrol araçları. Her fikir için: kime yarar, ürüne nasıl bağlanır, hangi girdileri ister, hangi resmî parametrelere dayanır, nerede hata yapılır.

**Bu dosyada hiçbir oran, tutar, sınır veya eşik yoktur.** KDV oranı, asgari ücret, prim oranları, vergi dilimleri, kira artış sınırı, kur, endeks ve e-fatura eşikleri değişir; her biri SKILL.md'deki **Resmî rakama dayanan araçlar: doğruluk ve sorumluluk** kurallarıyla, kaynaklı ve tarihli bir parametre dosyasından okunur. Sayfada "Son güncelleme" tarihi ve "Bu araç bilgilendirme amaçlıdır; hukuki, mali veya vergi tavsiyesi değildir" notu bulunur. Hukuki ve vergisel konuların özeti için `pazarlama:pazarlama-mevzuati`; hukuki tavsiye değildir.

Resmî kaynakların adresleri 2026-11-30'da açılıp kontrol edildi. Değerleri her güncellemede bu kaynaklardan yeniden oku; aracı kuran ekip veya mali müşavir doğrular.

| Kaynak | Ne için | Adres |
|--------|---------|-------|
| Gelir İdaresi Başkanlığı | KDV, gelir vergisi, damga vergisi, e-belge (e-Fatura, e-Arşiv) düzenlemeleri | https://www.gib.gov.tr |
| Çalışma ve Sosyal Güvenlik Bakanlığı | Asgari ücret ve yürürlük dönemleri | https://www.csgb.gov.tr/poco-pages/asgari-ucret/ |
| Sosyal Güvenlik Kurumu | Prim oranları, prime esas kazanç alt ve üst sınırı | https://www.sgk.gov.tr |
| Türkiye İstatistik Kurumu (TÜİK) | Tüketici fiyat endeksi (TÜFE) ve değişim oranları | https://www.tuik.gov.tr |
| Türkiye Cumhuriyet Merkez Bankası | Gösterge niteliğindeki döviz kurları (günlük XML) | https://www.tcmb.gov.tr/kurlar/today.xml |
| Mevzuat Bilgi Sistemi | Kanun ve yönetmeliklerin güncel metni (ör. Türk Borçlar Kanunu) | https://www.mevzuat.gov.tr |

## İçindekiler
- Ortak kurgu: parametre dosyası ve sayfa
- KDV hesaplayıcı
- Taksit ve vade farkı hesaplayıcı
- Kargo desi hesaplayıcı
- Brüt-net maaş hesaplayıcı
- Kira artışı hesaplayıcı
- Döviz ve enflasyon etkisi hesaplayıcı
- Pazaryeri marj hesaplayıcı
- E-fatura kontrol listesi ve karar ağacı
- Diğer fikirler

---

## Ortak kurgu: parametre dosyası ve sayfa

Bütün araçlar aynı iskeleti paylaşır:

1. **Parametre dosyası:** `kaynak`, `kaynak_url`, `son_kontrol`, `kontrol_eden` (rol), dönemler (`yururluk_baslangic`, `yururluk_bitis`) ve değerler. Değerler boş başlar; resmî kaynaktan doldurulur. Örnek yapı SKILL.md'de.
2. **Hesap kodu:** Yalnız parametre dosyasını okur. İçinde tek bir oran veya tutar yazılı değildir.
3. **Güvenli durma:** Değer boşsa veya son kontrol belirlenen süreden eskiyse sonuç yerine "Değerler güncelleniyor" mesajı.
4. **Sayfa:** Sonuç, sade dille formül, kaynak bağlantısı, son güncelleme tarihi, kapsam dışı durumlar, "bilgilendirme amaçlıdır" notu, ürüne geçiş.
5. **Test örnekleri:** Girdisi ve beklenen sonucu yazılı örnekler; her parametre güncellemesinden sonra yeniden çalıştırılır.
6. **Sayı biçimi:** 1.234,56 TL; girdide virgül ve nokta doğru anlaşılır; sonuç kuruşa sonda yuvarlanır.

---

## KDV hesaplayıcı

**Kime yarar:** E-ticaret satıcısı, serbest çalışan, küçük işletme, fatura kesen herkes. Muhasebe yazılımı, e-fatura entegratörü, e-ticaret altyapısı ve ön muhasebe uygulamaları için ürüne komşudur.

**Ürüne yol:** "Bu hesabı faturada otomatik yap", "Ürün fiyatlarını KDV dâhil toplu güncelle".

**Girdiler:** Tutar, tutarın KDV dâhil mi hariç mi olduğu, KDV oranı (parametre dosyasındaki oranlardan seçilir, kullanıcı elle yazmaz veya yazarsa uyarı alır).

**Formül:**
- KDV hariçten dâhile: KDV dâhil = KDV hariç × (1 + oran); KDV tutarı = KDV hariç × oran
- KDV dâhilden hariçe: KDV hariç = KDV dâhil / (1 + oran); KDV tutarı = KDV dâhil − KDV hariç

**Parametreler:** Yürürlükteki KDV oranları ve hangi oranın hangi mal veya hizmet grubuna uygulandığını anlatan kısa açıklama; kaynak Gelir İdaresi Başkanlığı ve ilgili resmî düzenleme.

**Doğruluk tuzakları:**
- Dâhilden hariçe hesapta tutardan oran yüzdesini düşmek (KDV dâhil × (1 − oran)) yanlıştır; doğru yol bölmedir.
- Çok satırlı faturada satır bazında ve toplamda yuvarlama farklı sonuç verebilir; hangisini uyguladığını yaz.
- Hangi ürünün hangi orana tabi olduğu yorum gerektirebilir. Araç oranı seçtirir, ürünün oranına karar vermez; "Emin değilsen mali müşavirine sor" notu ekle.
- Tevkifatlı faturalar gibi özel durumlar ilk sürümde kapsam dışı bırakılabilir; sayfada kapsam dışı diye yaz.

**Mevzuat notu:** Tüketiciye gösterilen fiyatlar vergiler dâhil olmalıdır; araç bu kuralı hatırlatabilir. → `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`, `references/pazaryeri-ve-vergi.md`

---

## Taksit ve vade farkı hesaplayıcı

İki farklı araç olabilir; hangisini yaptığını baştan seç.

**A. Satıcı için "vade farkını yansıtırsam fiyat ne olur":**
- **Kime yarar:** Kendi sitesinden satan e-ticaret işletmesi, kurs ve hizmet satanlar. Ödeme altyapısı, e-ticaret altyapısı ve muhasebe ürünleri için komşu.
- **Girdiler:** Peşin (hedef net) fiyat, taksit sayısı, o taksit sayısı için ödeme kuruluşunun kestiği komisyon oranı.
- **Formül:** Komisyonu müşteriye yansıtmak ve elde aynı net tutarı tutmak için: Taksitli fiyat = Net hedef / (1 − komisyon oranı). Yansıtılmazsa elde kalan = Fiyat × (1 − komisyon oranı). Basitçe "fiyat × (1 + oran)" yapmak net tutarı tam karşılamaz.
- **Parametreler:** Komisyon oranları kamuya açık sabit rakamlar değildir; işletmenin iyzico, PayTR veya bankasıyla yaptığı sözleşmeye ve paneline göre değişir. Araçta kullanıcı kendi oranını girer; genel bir varsayılan gösteriliyorsa kaynağı ve tarihi yazılır.

**B. Tüketici için "peşin mi taksitli mi":**
- **Kime yarar:** Tüketiciye satan e-ticaret, karşılaştırma ve kişisel finans içerikleri.
- **Girdiler:** Peşin fiyat, taksitli toplam fiyat, taksit sayısı; isteğe bağlı olarak kullanıcının beklediği aylık enflasyon (kullanıcının kendi varsayımı, araç tahmin vermez).
- **Uyarı:** Bu bir finans hesabıdır; sonucu "şunu yap" tavsiyesi olarak değil, "girdiğin varsayımlara göre" diye sun. Finans düzenlenmiş bir alandır; ayrıntı için `pazarlama:pazarlama-mevzuati`.

**Doğruluk tuzakları:**
- Bazı ürün gruplarında kartlı satışlarda taksit sayısına düzenlemeyle sınır getirilebilir. Araçta taksit seçeneklerini de parametre yap, güncel düzenlemeyi ödeme kuruluşundan veya resmî kaynaktan kontrol et; kesin bilgi yoksa sınırı araçta varsayma.
- Komisyon oranı KDV veya başka kesintiler içeriyorsa (sözleşmeye bağlı) bunu ayrıca hesaba kat.

**Mevzuat notu:** Taksit tutarı gösteren tanıtımda toplam fiyat ve taksit sayısı da okunur biçimde görünmeli, fiyat vergiler dâhil ve TL olmalı. → `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`, `references/indirim-ve-fiyat.md`

---

## Kargo desi hesaplayıcı

**Kime yarar:** E-ticaret ve pazaryeri satıcıları. Kargo entegratörü, e-ticaret altyapısı, ambalaj tedarikçisi, depo ve fulfilment hizmetleri için komşu.

**Ürüne yol:** "Bu hesabı her sipariş için otomatik yap", "En uygun kutuyu öner", "Kargo firmalarını karşılaştır".

**Girdiler:** Paketin eni, boyu, yüksekliği (cm), gerçek ağırlığı (kg), kargo firması veya tarife.

**Formül (genel kalıp):** Desi = (en × boy × yükseklik) / bölen. Birçok tarifede desi ile gerçek ağırlık karşılaştırılıp büyük olan esas alınır; kullandığın firmanın kuralını kendi tarifesinden kontrol et.

**Parametreler:** Bölen, yuvarlama kuralı (ör. yukarı yuvarlama), desi ile kilonun nasıl karşılaştırıldığı ve desi kademelerine göre ücret tablosu **kargo firmasına ve sözleşmeye göre değişir**. Her firma için ayrı parametre seti tut: Yurtiçi, Aras, MNG, Sürat, Trendyol Express, HepsiJet gibi. Kaynak: firmanın güncel resmî tarifesi veya satıcının sözleşmesi; pazaryeri anlaşmalı tarifeleri satıcı panelinde yayımlanır.

**Doğruluk tuzakları:**
- Tek bir bölenle bütün firmaları hesaplamak.
- Ücret tablosunu araca bir kez yazıp güncellememek; tarifeler sık değişir.
- Ücretleri KDV dâhil mi hariç mi gösterdiğini belirtmemek.

---

## Brüt-net maaş hesaplayıcı

**Kime yarar:** Çalışanlar ve işverenler; asıl alıcı genelde işveren, İK ve muhasebe ekibidir. Bordro yazılımı, İK yazılımı, muhasebe bürosu ve işe alım platformları için komşu.

**Ürüne yol:** "Bütün çalışanların bordrosunu otomatik hesapla", "İşveren maliyetini gör", "İlanında net maaş aralığını doğru yaz".

**Girdiler:** Brüt veya net tutar, hesaplanacak ay (yıl içindeki sıra önemlidir), isteğe bağlı olarak önceki ayların kümülatif vergi matrahı.

**Parametreler:** SGK işçi prim oranı ve işsizlik sigortası işçi payı, prime esas kazanç alt ve üst sınırı, gelir vergisi tarifesi (dilimler ve oranlar), damga vergisi oranı, asgari ücret ve asgari ücrete ilişkin vergi istisnaları; işveren maliyeti de gösterilecekse işveren payları. Kaynaklar: Çalışma ve Sosyal Güvenlik Bakanlığı (asgari ücret), Sosyal Güvenlik Kurumu (prim oranları ve sınırlar), Gelir İdaresi Başkanlığı (gelir ve damga vergisi). Dönemler yıl içinde değişebilir; her değeri yürürlük tarihiyle tut.

**Doğruluk tuzakları:**
- **Kümülatif matrah:** Gelir vergisi yıl içinde biriken matraha göre hesaplandığından aynı brüt maaş farklı aylarda farklı net verebilir. Tek bir "aylık net" gösteriyorsan hangi ay için olduğunu yaz veya 12 ayı tablo olarak göster.
- **Netten brüte:** Doğrudan ters formül yoktur; adım adım yaklaşma (iterasyon) gerekir. Sonucu tekrar brütten nete çevirip kontrol et.
- **Kapsam dışı durumlar:** Engellilik indirimi, emekli çalışan, teşvikler, yabancı çalışan, kısmi çalışma gibi durumlar ilk sürümde kapsam dışıysa sayfada açıkça yaz.
- Yıl başında ve yıl ortasında değişen değerler için güncelleme hatırlatıcısı kur; eski dönem hesabı isteyen kullanıcıya o dönemin değerini uygula.

**Kişisel veri:** Maaş tutarını sunucuya göndermeden tarayıcıda hesapla; analiz olaylarına tutar koyma. → SKILL.md, **Araç ve kişisel veri**

---

## Kira artışı hesaplayıcı

**Kime yarar:** Kiracı ve ev sahipleri; emlak ofisleri, emlak ilan platformları, mülk yönetim yazılımları, sigorta ve hukuk büroları için komşu.

**Ürüne yol:** "İlanını ver", "Sözleşme yenileme hatırlatıcısı kur", "Portföyündeki bütün kiraları takip et".

**Girdiler:** Mevcut kira bedeli, sözleşme yenileme tarihi, kiralananın türü (konut veya işyeri; kurallar farklı olabilir).

**Parametreler:**
- Yasal artış sınırının kuralı: dayanağı, hangi endeks değerinin esas alındığı, konut ve işyeri için fark, dönem dönem getirilen geçici düzenlemeler. Kural metni Türk Borçlar Kanunu ve ilgili düzenlemelerden okunur (Mevzuat Bilgi Sistemi); her kural dönemiyle (`yururluk_baslangic`, `yururluk_bitis`) tutulur.
- Endeks değerleri: TÜİK'in açıkladığı TÜFE değişim oranları, açıklandıkları ay ile birlikte.

**Doğruluk tuzakları:**
- Yenileme tarihine göre **hangi ayın** endeks değerinin kullanılacağını yanlış seçmek en sık hatadır; formülü ve seçilen ayı sonuçta göster.
- Geçici bir sınırlama bittikten veya yeni biri geldikten sonra kuralı güncellememek.
- Sözleşmedeki farklı hükümler, uzun süreli kiralar ve mahkemece kira tespiti gibi durumlar aracın kapsamı dışındadır; bunu sayfada yaz ve "kendi durumun için bir hukukçuya danış" de.

**Mevzuat notu:** Konut kira artışının güncel kuralının kısa özeti ve kaynağı `pazarlama:pazarlama-mevzuati` → `references/pazaryeri-ve-vergi.md` bölüm 15'te; hesapta hangi ayın endeks değerinin kullanılacağı ise Kanunda yazmıyor ve teyit listesinde ("Hesaplayıcıların dayandığı kurallar ve sorumluluk"). Kullandığın ayı sonuçta göster; kural metnini bir hukukçu kontrol etmelidir. Hukuki tavsiye değildir.

---

## Döviz ve enflasyon etkisi hesaplayıcı

**Kime yarar:** İthalat yapan e-ticaret satıcıları, dövizle maliyeti olan SaaS şirketleri, kişisel finans ve bütçe uygulamaları, fiyat güncelleme kararı veren işletmeler.

**Ürüne yol:** "Fiyatlarını maliyet değişimine göre güncelle", "Yerine koyma maliyetini takip et", "Bütçeni enflasyona göre planla".

**Araç örnekleri:**
- **Döviz çevirici / ithal maliyet hesaplayıcı:** Tutar, para birimi, tarih → TL karşılığı.
- **Enflasyon karşısında paranın değeri:** "Geçmiş bir tarihteki X TL bugün kaç TL eder?"
- **Fiyat güncelleme hesaplayıcı:** Maliyetteki kur veya enflasyon değişimine göre hedef marjı koruyan yeni fiyat.

**Formül:**
- Enflasyon etkisi: Bugünkü karşılık = Geçmiş tutar × (Bugünkü endeks / Geçmiş tarihteki endeks). Oranları art arda toplamak yerine endeks değerleriyle hesap yapmak bileşik etkiyi doğru verir.

**Parametreler:**
- Kur: TCMB'nin günlük gösterge kurları (XML). Hangi kur türünü (döviz alış, döviz satış, efektif) kullandığını ve kurun tarihini sonuçta göster. Hafta sonu ve tatil günlerinde hangi tarihin kurunu kullandığını sonuçta yaz.
- Endeks: TÜİK'in TÜFE endeks değerleri, ay bazında.

**Doğruluk tuzakları:**
- Kur verisini önbellekten (cache) eski bir tarihle göstermek; sonucun yanında kurun tarihi her zaman görünmeli.
- Piyasa kuru ile TCMB gösterge kurunu karıştırmak; banka veya ödeme kuruluşunun uyguladığı kur farklı olabilir.
- Enflasyon beklentisi gibi tahminleri resmî veri gibi sunmak; tahmin, kullanıcının girdiği varsayım olarak işaretlenmeli.

**Mevzuat notu:** Tüketiciye gösterilen fiyat TL olmalıdır. Döviz cinsinden veya dövize endeksli sözleşme ayrı bir konudur: Türkiye'de yerleşik kişiler arasında kural olarak yapılamaz, yurt dışında üretilen yazılım gibi sayılı istisnalar vardır; sınır durumlar teyit listesinde. → `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` bölüm 10, `references/teyit-gerekenler.md`

---

## Pazaryeri marj hesaplayıcı

**Kime yarar:** Trendyol, Hepsiburada, n11, Amazon.com.tr, Çiçeksepeti, Pazarama satıcıları. Pazaryeri entegratörleri, muhasebe yazılımları, kargo ve ambalaj tedarikçileri, e-ticaret danışmanları için komşu.

**Formül ve kalemler:** Bu skill formülü yeniden yazmaz; tek doğru kaynak `pazarlama:pazaryeri-listeleme` → `references/marj-hesabi.md` (KDV hariç net satış, komisyon tabanı, kargo, hizmet bedelleri, reklam payı, iade payı, ürün maliyeti, ambalaj, taban fiyat ve kampanyalı fiyatla yeniden hesap). Araç bu formülün etkileşimli hâlidir.

**Parametreler:** Komisyon oranları, hizmet bedelleri ve anlaşmalı kargo tarifeleri kategoriye, satıcıya, kampanyaya ve tarihe göre değişir; araçta kullanıcı kendi satıcı panelindeki değeri girer. Pazaryeri bazında örnek değerler gösterilecekse her biri kaynak ve tarihle parametre dosyasında tutulur. E-ticaret vergi kesintisi (stopaj) kâr hesabına değil nakit akışına girer; oranı ve matrahı için `pazarlama:pazarlama-mevzuati` → `references/pazaryeri-ve-vergi.md`.

**Doğruluk tuzakları:**
- Komisyonu KDV dâhil fiyat üzerinden hesaplamak (pazaryerine göre taban farklıdır; `marj-hesabi.md`'deki tabloya bak).
- İade payını ve reklam harcamasını unutmak.
- Kampanyalı fiyatta marjı yeniden hesaplamamak.

---

## E-fatura kontrol listesi ve karar ağacı

**Kime yarar:** Yeni şirket kuranlar, büyüyen e-ticaret satıcıları, serbest çalışanlar. E-fatura entegratörleri, muhasebe yazılımları ve mali müşavirlik büroları için komşu.

**Araç örnekleri:**
- **"E-Fatura'ya geçmem gerekiyor mu?" karar ağacı:** Ciro, sektör, satış kanalı gibi sorularla kullanıcının hangi e-belge düzenlemesine girebileceğini **gösteren** bir yönlendirme.
- **Geçiş kontrol listesi:** Entegratör veya GİB portalı seçimi, kimlik doğrulama aracı (mali mühür veya e-imza gibi), fatura şablonu, arşivleme, muhasebe yazılımıyla bağlantı; maddeler GİB'in güncel duyuru ve kılavuzlarına göre hazırlanır.

**Parametreler:** Geçiş zorunluluğu eşikleri, kapsam, başlangıç tarihleri ve sektöre özel kurallar Gelir İdaresi Başkanlığı düzenlemeleriyle belirlenir ve değişir. Karar ağacındaki her eşik parametre dosyasında kaynak ve tarihle durur; ağacın kendisinde rakam yazılmaz.

**Doğruluk tuzakları:**
- Sonucu kesin hüküm gibi vermek. Doğru dil: "Verdiğin bilgilere göre şu düzenleme kapsamına girebilirsin; kesin durum için mali müşavirine danış."
- Eşik değiştiğinde ağacı güncellememek.
- Ciro gibi bilgileri kişisel veriyle birlikte saklamak; gerekmiyorsa saklama.

**Mevzuat notu:** Vergi ve e-belge içeriği bir mali müşavir tarafından kontrol edilmeli, tarih ve "bilgilendirme amaçlıdır; hukuki, mali veya vergi tavsiyesi değildir" notu taşımalıdır. Bu skill e-belge kuralı yazmaz, yalnız aracın yapısını planlar; güncel eşiklerin ve geçiş tarihlerinin kaynaklı özeti `pazarlama:pazarlama-mevzuati` → `references/pazaryeri-ve-vergi.md` bölüm 8'dedir, parametre dosyasına oradaki resmî kaynaktan al. Lead magnet olarak PDF kontrol listesi istenirse `pazarlama:lead-miknatisi`.

---

## Diğer fikirler

Aynı kurallarla (parametre dosyası, kaynak, son güncelleme, "bilgilendirme amaçlıdır" notu):

- **Kıdem ve ihbar tazminatı tahmini:** Tavan ve süreler resmî kaynaktan; iş hukuku yorumu gerektirir, hukukçu kontrolü şart. Bordro ve İK yazılımları için komşu.
- **Resmî tatil ve köprü günleri planlayıcı:** Bayram tarihleri her yıl kayar; tatil listesi resmî kaynaktan her yıl güncellenir. Seyahat, kargo (teslim tahmini) ve İK ürünleri için komşu.
- **Fiyat ve kâr hesaplayıcı (kendi sitesi için):** Maliyet, hedef marj, KDV ve ödeme komisyonuyla satış fiyatı; `pazarlama:fiyatlandirma` ile birlikte.
- **Abonelik maliyeti karşılaştırıcı (SaaS):** Aylık ve yıllık planı, kullanıcı sayısına göre karşılaştırma; fiyatlar KDV dâhil mi hariç mi açıkça yazılır.
- **Uygulama içi fiyat kademesi kontrolü (mobil):** Mağaza fiyat kademeleri platforma ve ülkeye göre değişir; değerler mağaza konsolundan alınır. Bkz. `pazarlama:uygulama-magazasi`, `pazarlama:odeme-duvari`.
- **Pazaryeri ürün kartı denetleyici:** Başlık, özellik alanları ve görsel kuralları pazaryerine göre değişir; kurallar için `pazarlama:pazaryeri-listeleme`.
