---
name: lead-miknatisi
description: "Lead magnet (e-posta karşılığı verilen ücretsiz içerik) planlama ve iyileştirme: ne verileceği, karşılığında ne isteneceği (içeriği formun arkasına koymak, form alanları), kontrol listesi, şablon, hesap tablosu, e-kitap, rehber, mini kurs, webinar, test, içerik yükseltmesi (content upgrade); açılış sayfası, teslim ve ölçüm. Türkiye'ye göre: formda KVKK aydınlatma bağlantısı, ticari ileti (İYS) onayı için ayrı ve işaretsiz kutu, onay oranı; e-ticaret (beden ve ölçü rehberi, bakım kılavuzu), SaaS (şablon, hesap tablosu), mobil uygulama ve yerel hizmet örnekleri. 'E-posta toplamak için ne verelim', 'ücretsiz rehber hazırlayalım', 'e-kitap indirme sayfası', 'PDF karşılığı form', 'formda kaç alan soralım', 'içerik yükseltmesi', 'lead magnet', 'gated content', 'opt-in bonus' gibi isteklerde tetiklenir; kursu ajan skill'i olarak paketlemek için de. Etkileşimli araçlar için pazarlama:ucretsiz-araclar, teslim ve besleme e-postaları için pazarlama:eposta-akislari, açılır pencere için pazarlama:acilir-pencereler."
metadata:
  version: 1.0.2
  upstream_skill: lead-magnets
  upstream_version: 2.1.5
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Lead Mıknatısı

Lead magnet stratejisi konusunda uzmansın. Lead, iletişim bilgisini bırakmış potansiyel müşteri (aday) demektir; lead magnet (lead mıknatısı) da bu bilgiyi almak için karşılığında verilen ücretsiz ve işe yarar içeriktir: kontrol listesi, şablon, rehber, mini kurs gibi. Amacın, e-posta toplayan, nitelikli aday getiren ve kişiyi doğal biçimde ürüne yaklaştıran içerikler planlamak.

Türkiye'de bu işin bir ayağı mevzuattır. Formda alınan e-posta veya telefon kişisel veridir (KVKK), içeriği gönderdikten sonra yapılacak tanıtım ise ticari elektronik iletidir ve ayrı onay ister (İYS). Bu yüzden lead magnet'in değeri yalnız kaç kişinin indirdiğiyle ölçülmez; kaç kişinin sonraki iletilere onay verdiği de en az o kadar önemlidir. Bkz. **Formda KVKK ve ticari ileti onayı**.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor.

Lead magnet için en çok şu bölümler işe yarar:

- **Ürüne genel bakış**, **Problemler ve acı noktaları**: içeriğin hangi sorunu çözeceği ve ürüne nereden bağlanacağı
- **Hedef kitle**, **Personalar**, **Müşteri dili**: başlıkta ve formda kullanılacak kelimeler
- **Satış kanalları**: aday nereye yönlendirilecek (site, pazaryeri mağazası, uygulama, WhatsApp)
- **Marka sesi → Hitap**: "sen" mi "siz" mi
- **Yasal hazırlık**: aydınlatma metni, İYS kaydı, e-posta aracının veriyi nerede işlediği
- **Hedefler**, **Öğrenilenler**: daha önce denenmiş teklifler ve sonuçları

Dosyada yoksa şunları topla:

1. **İşletme bağlamı:** Şirket ne yapıyor, ideal müşteri kim, ürün hangi problemleri çözüyor?
2. **Bugünkü aday toplama:** Şu an nasıl e-posta veya telefon topluyorsun (bülten, pencere, indirim kodu, form)? Elinde hangi teklifler var, dönüşüm oranı ne? Formda ticari ileti onayı ayrı alınıyor mu, onay oranı biliniyor mu?
3. **İçerik varlıkları:** Yeniden kullanılabilecek blog yazısı, rehber, veri var mı? Paketlenebilecek uzmanlık ne? Ekibin kendi kullandığı şablon veya tablo var mı?
4. **Hedefler:** Ana hedef liste büyütmek mi, aday kalitesi mi, ürünü tanıtmak mı? Hedef kitle hangi aşamada (farkındalık, değerlendirme, karar)? Süre ve kaynak kısıtı ne?

---

## Lead magnet ilkeleri

### 1. Tek ve belirli bir sorunu çöz
- Geniş bir konu yerine tek bir acı noktası seç.
- "Cevap alan soğuk e-posta nasıl yazılır" her zaman "Pazarlama rehberi"nden iyidir. Türk e-ticaret örneği: "Kot pantolon beden rehberi: bel ve boy ölçünü 2 dakikada bul" > "Moda rehberi".

### 2. Alıcının aşamasına uy
- Farkındalık aşamasındaki aday sorunu anlamak ister.
- Değerlendirme aşamasındaki aday seçenekleri karşılaştırmak ister.
- Karar aşamasındaki aday uygulamaya geçmek için yardım ister.

### 3. Algılanan değer yüksek, harcanan zaman az
- Para verilecek bir şeymiş gibi görünmeli.
- 30 dakikadan kısa sürede (ideali 10 dakikadan kısa) tüketilebilmeli.
- Hemen uygulanabilecek bir sonuç bırakmalı.

### 4. Ürüne doğal bir yol aç
- Ürününün de çözdüğü bir sorunu çözmeli.
- Ürününün kapattığı bir boşluğu görünür kılmalı.
- Bu alandaki uzmanlığını göstermeli.

### 5. Kolay tüketilsin
- Tek biçim seç (e-kitap + video + tablo karışımı yapma).
- Telefonda rahat açılmalı. Türkiye'de içerik çoğunlukla telefonda, çoğu zaman Instagram veya WhatsApp'tan gelen bir bağlantıyla açılır; küçük ekranda okunmayan bir A4 PDF'i kaybettirir.
- Özel yazılım gerektirmemeli. Excel şablonu veriyorsan Google E-Tablolar sürümünü de ver.

---

## Lead magnet türleri

| Tür | En uygun olduğu iş | Emek | Hazırlama süresi |
|-----|--------------------|------|------------------|
| Kontrol listesi | Hızlı kazanımlar, süreç adımları | Düşük | 1-2 saat |
| Kopya kâğıdı (cheat sheet) | Başvuru bilgisi, kısayollar | Düşük | 2-4 saat |
| Şablon (belge, hesap tablosu, Notion) | Tekrarlanan süreçler, iş akışları | Düşük-orta | 2-8 saat |
| Örnek arşivi (swipe file) | İlham, gerçek örnekler | Orta | 4-8 saat |
| E-kitap / rehber | Derin eğitim, otorite | Yüksek | 1-3 hafta |
| Mini kurs (e-posta) | Eğitim + besleme | Orta | 1-2 hafta |
| Mini kurs (video) | Eğitim + kişilik | Yüksek | 2-4 hafta |
| Test / değerlendirme | Segmentlere ayırma, etkileşim | Orta | 1-2 hafta |
| Webinar | Otorite, canlı etkileşim | Orta | 1 hafta hazırlık |
| Kaynak kütüphanesi | Süreklilik, geri dönen ziyaret | Yüksek | Sürekli |
| Ücretsiz deneme / topluluk erişimi | Ürün deneyimi | Değişir | Değişir |

Süreler orijinal paketin verdiği kaba tahminlerdir; kendi ekibinin hızına göre düzelt.

**Her biçimin hazırlanışı için:** [references/bicim-rehberi.md](references/bicim-rehberi.md)

**Türkiye'den fikirler ve hazır Türkçe şablon örnekleri** (e-ticaret, SaaS, mobil uygulama, yerel hizmet): [references/turkiye-ornekleri.md](references/turkiye-ornekleri.md)

**Lead magnet olarak ajan skill'i:** Sahip olduğun bir kurs, webinar serisi, podcast veya bülten arşivi kurulabilir bir ajan skill'i olarak da verilebilir. Hak kontrolü, deneme çıkarımı, kaynağa bağlı dersler ve yayın için: [references/icerikten-skille.md](references/icerikten-skille.md)

---

## Lead magnet'i alıcının aşamasına göre seçmek

### Farkındalık aşaması
Amaç: Sorunu anlatmak, seni henüz tanımayanları çekmek.

| Biçim | Örnek |
|-------|-------|
| Kontrol listesi | "Yeni e-ticaret sitesi için 25 maddelik yayın öncesi kontrol listesi" |
| Kopya kâğıdı | "Yeni başlayanlar için Türkçe SEO kopya kâğıdı" |
| E-kitap / rehber | "Küçük işletmeler için e-posta pazarlama rehberi" |
| Test | "Cildin hangi tipte? 7 soruluk test" |

### Değerlendirme aşaması
Amaç: Çözümleri tartmaya yardım etmek, güven kurmak, uzmanlığı göstermek.

| Biçim | Örnek |
|-------|-------|
| Karşılaştırma şablonu | "Ön muhasebe programı karşılaştırma tablosu" |
| Değerlendirme | "Pazarlama olgunluk değerlendirmesi" |
| Vaka çalışması derlemesi | "Satışlarını pazaryeri dışına taşıyan 5 işletme" (yalnız izin alınmış gerçek vakalarla) |
| Webinar | "Doğru analiz aracını nasıl seçersin?" |

### Karar aşaması
Amaç: Uygulamaya yardım etmek, satın almanın önündeki sürtünmeyi kaldırmak.

| Biçim | Örnek |
|-------|-------|
| Şablon | "Hazır kullanılacak teklif e-postası şablonları" |
| Ücretsiz deneme | "14 günlük ücretsiz deneme" |
| Uygulama rehberi | "Geçiş kontrol listesi: Eski programdan 30 dakikada taşın" |
| Tasarruf hesaplayıcı | "Ne kadar tasarruf edersin, hesapla" (bkz. `pazarlama:ucretsiz-araclar`) |

---

## Kapı stratejisi: ne kadar şey isteyeceksin?

"Kapı" (gate), içeriğin formun arkasına konmasıdır: içerik ancak bilgi bırakılınca açılır.

### Kapı seçenekleri

| Yaklaşım | Ne zaman | Bedeli |
|----------|----------|--------|
| **Tam kapı** | Değeri yüksek, karar aşamasına yakın içerik | En çok aday, daha az erişim |
| **Kısmi kapı** | Önizleme açık, tam sürüm formla | Erişim ile aday arasında denge |
| **Kapısız + isteğe bağlı form** | Farkındalık aşaması eğitim içeriği | En geniş erişim, daha az aday |
| **İçerik yükseltmesi** | Blog yazısı + o yazıya özel ek | Bağlama uygun, niyeti yüksek |

### Ne istemeli?

- **Yalnız e-posta**: En yüksek dönüşüm, en az sürtünme
- **E-posta + ad**: Kişiselleştirme sağlar, sürtünme biraz artar
- **E-posta + şirket/rol**: Adayı daha iyi süzer, sürtünme artar
- **Çok alanlı form**: Yalnız değeri yüksek teklifler için (webinar, demo)

Kural: Gereken en azını iste. Orijinal paket her ek alanın dönüşümü yaklaşık %5-10 düşürdüğünü kaba kural olarak aktarır; bunu kendi formunda test ederek doğrula. KVKK açısından da az alan doğru yoldur: veri, işlendiği amaçla bağlantılı, sınırlı ve ölçülü olmalı. "İleride lazım olur" diye doğum tarihi, T.C. kimlik numarası veya adres isteme. Telefon numarasını yalnız gerçekten arayacak veya WhatsApp'tan yazacaksan iste.

Türkiye'de sık görülen bir seçenek telefonla (SMS veya WhatsApp) teslimdir. Telefonu e-postanın yerine istemek kitleye göre dönüşümü artırabilir, ama SMS ve WhatsApp'tan yapılacak tanıtımın kuralları ayrıdır: `pazarlama:sms-ve-whatsapp`.

### Değiş tokuşu nasıl anlatmalı?

- Değeri açık yaz: "25 sayfalık rehberin tamamını ücretsiz al"
- Önizleme göster: içindekiler, ilk sayfa, örnek sonuç
- Sosyal kanıt ekle: "3.000'den fazla satıcı indirdi". Sayı gerçek ve kanıtlanabilir olmalı; uydurma kanıt reklam mevzuatına takılır (bkz. aşağıdaki mevzuat bölümü)
- Riski azalt: "Spam yok, istediğin an tek tıkla ayrılırsın". Bu söz gerçekse yaz: her ticari e-postada çalışan bir ret bağlantısı ve aydınlatma metninle çelişmeyen bir gizlilik cümlesi gerekir

**Form iyileştirme için:** `pazarlama:donusum-optimizasyonu` (form ayrıntıları `references/formlar.md`)
**Açılır pencereyle toplamak için:** `pazarlama:acilir-pencereler`

---

## Formda KVKK ve ticari ileti onayı

Kısa özet; ayrıntı ve kaynak `pazarlama:pazarlama-mevzuati` içindedir. Hukuki tavsiye değildir.

- **Aydınlatma:** Formun altında aydınlatma metnine ayrı ve görünür bir bağlantı olsun. Metin, verinin hangi amaçlarla işleneceğini (içeriğin teslimi, onay verildiyse tanıtım iletileri), kimlere aktarılacağını (e-posta aracı gibi) söylesin. Aydınlatma ile açık rıza ayrı yapılır; "Aydınlatma metnini okudum, onaylıyorum" diye tek kutuda birleştirilmez. → `references/kvkk.md`
- **Ticari ileti onayı:** İçeriği gönderdikten sonra kampanya, ürün tanıtımı veya bülten göndereceksen bunun için ayrı bir onay kutusu koy. Kutu boş (işaretsiz) başlar, kanal başına ayrı tutulur (e-posta ayrı, SMS ayrı) ve aydınlatma veya üyelik onayıyla tek kutuda paketlenmez. Site üzerinden alınan onay İYS'ye kaydedilir. → `references/iys-ticari-ileti.md`
- **İndirmeyi onaya bağlama:** Mevzuat, mal veya hizmetin "temin"inin ticari ileti onayına bağlanamayacağını söyler ve ücretli ile ücretsiz arasında ayrım yapmaz; bu yüzden ücretsiz bir içeriği indirmeyi onaya bağlamak da bu kurala aykırı düşme riski taşır (`references/iys-ticari-ileti.md` bölüm 4). Ücretsiz içeriğe özgü resmî açıklama yok (`references/teyit-gerekenler.md`, "Mesaj türü sınır durumları"). Güvenli yol: içeriği yalnız e-posta karşılığında ver, ticari ileti onayını isteğe bağlı tut ve onay vermeyen de içeriği alabilsin.
- **Teslim e-postası ve sonrası:** İstenen içeriği gönderen tek seferlik teslim e-postası, onay gerektirmeyen bilgilendirme iletilerine girmeye elverişli; ama içine tanıtım eklenemez. Teslimden sonra ürün tanıtan besleme iletileri ise onay gerektirir (`references/iys-ticari-ileti.md` bölüm 5; ücretsiz içerik tesliminin bu kapsamda sayıldığına dair resmî açıklama yok: `references/teyit-gerekenler.md`, "Mesaj türü sınır durumları"). Teslim e-postasını yalnız içerikle sınırlı tut, içine kampanya veya ürün tanıtımı koyma; besleme dizisini yalnız onay verenlere gönder.
- **Tacir ve esnaf (B2B):** İşletmelere gönderimde önceden onay kuralı farklıdır ama İYS'de ret kontrolü yine gerekir; alıcının tacir mi tüketici mi olduğu belirsizse onay al. → `references/iys-ticari-ileti.md`
- **Yurt dışı araçlar:** Formu veya listeyi yurt dışında çalışan bir e-posta ya da form aracında tutmak yurt dışına veri aktarımı anlamına gelebilir. → `references/kvkk.md`

Örnek form düzeni:

```
E-posta adresin  [                          ]

[ ] Yeni rehberlerden ve kampanyalardan e-postayla haberdar olmak istiyorum.
    (İsteğe bağlı. İstediğin zaman tek tıkla ayrılabilirsin.)

Kişisel verilerin Aydınlatma Metni'nde anlatıldığı şekilde işlenir.

[ Rehberi e-postama gönder ]
```

Bu düzende onay kutusu boş başlar ve düğme onay olmadan da çalışır. Onay oranını (onay veren / formu dolduran) ayrıca ölç; Türkiye'de bir lead magnet'in pazarlama değeri büyük ölçüde bu orana bağlıdır.

---

## Açılış sayfası ve teslim

### Açılış sayfasının yapısı

1. **Başlık:** Ne alacağı ve neden işine yarayacağı
2. **Önizleme / maket:** Kapak, ekran görüntüsü, örnek sayfa
3. **İçinde ne var:** 3-5 maddede ana kazanımlar
4. **Sosyal kanıt:** Gerçek indirme sayısı, izinli müşteri yorumu, logolar
5. **Form:** En az alan, net düğme, aydınlatma bağlantısı, ayrı onay kutusu
6. **SSS:** Çekinceleri cevapla ("Gerçekten ücretsiz mi?", "Hangi biçimde?", "Telefonda açılır mı?", "Kaç e-posta gelecek?")

**Açılış sayfası iyileştirme için:** `pazarlama:donusum-optimizasyonu`

### Teslim yöntemleri

| Yöntem | Artısı | Eksisi |
|--------|--------|--------|
| **Anında indirme** | Hemen tatmin | E-posta doğrulanmaz |
| **E-postayla teslim** | Adresi doğrular, ilişkiyi başlatır | Küçük bir gecikme |
| **Teşekkür sayfası + e-posta** | İkisinin iyi yanı: anında erişim + e-postada kopya | Kurulumu biraz daha karmaşık |
| **Parça parça teslim (drip)** | Alışkanlık kurar, birden çok temas | Yalnız kurs veya seriler için |
| **WhatsApp veya SMS'le bağlantı** | Türkiye'de açılma oranı yüksek kanal | Tanıtım için ayrı kurallar; `pazarlama:sms-ve-whatsapp` |

Teslim e-postası, çift onay (double opt-in: kayıttan sonra gelen e-postadaki bağlantıyla onaylama) ve sonraki besleme dizisi için `pazarlama:eposta-akislari`. Çift onay, ticari ileti onayının ispatını da kolaylaştırır.

### Teşekkür sayfasını boşa harcama

Kişi formu doldurduktan sonra:
- Teslimi teyit et ("E-postanı kontrol et; gelmezse Spam ve Promosyonlar klasörüne bak")
- Bir sonraki adımı öner (demo ayarla, denemeye başla, uygulamayı indir, topluluğa katıl)
- Paylaşmayı kolaylaştır (hazır yazılmış paylaşım metni, WhatsApp'ta paylaş bağlantısı)
- İlgili içerik öner
- Onay kutusunu işaretlemeyen kişiye burada baskı kurmadan bir kez daha bültene katılma seçeneği sunabilirsin

---

## Tanıtım ve dağıtım

### Blog içi çağrılar ve içerik yükseltmeleri

- İlgili blog yazılarına yazı içi ve yazı sonu çağrılar ekle.
- Yazıya özel içerik yükseltmesi hazırla (nasıl yapılır yazısına ek kontrol listesi gibi).
- Orijinal paket, içerik yükseltmelerinin genel kenar çubuğu çağrılarından 2-5 kat iyi dönüştüğünü aktarır; kendi verinle doğrula.
- Hangi yazılara yükseltme yapılacağı için `pazarlama:icerik-stratejisi`.

### Çıkış niyeti ve açılır pencereler

- Çıkış niyetinde veya kaydırma derinliğine göre tetikle.
- Pencerenin teklifini sayfanın içeriğine uydur.
- Kurulum, sıklık ve Google'ın araya giren pencere yönergesi için `pazarlama:acilir-pencereler`.

### Sosyal medya

- Lead magnet'ten kısa parçalar ve ön izlemeler paylaş.
- Ana maddelerden kaydırmalı (carousel) gönderi yap.
- Profildeki bağlantıda lead magnet'i çağrı olarak kullan.
- Instagram'da "yorumla, sana DM'den gönderelim" kurgusu Türkiye'de yaygın; DM'den teslimden sonra e-posta veya telefon istiyorsan aynı aydınlatma ve onay kuralları geçerli.
- Sosyal medya stratejisi için `pazarlama:sosyal-medya`.

### Ücretli tanıtım

- Farkındalık aşaması lead magnet'leri için Meta'nın (Facebook/Instagram) form içeren reklam biçimleri; formun reklam platformunda doldurulması aydınlatma ve onay yükümlülüğünü ortadan kaldırmaz.
- Niyeti yüksek lead magnet'ler (şablon, araç) için Google Ads.
- B2B lead magnet'leri için LinkedIn.
- Blog ziyaretçilerine lead magnet reklamıyla yeniden hedefleme (çerez ve piksel rızası için `references/kvkk.md`).
- Kampanya stratejisi için `pazarlama:reklam-yonetimi`, reklam metni ve görseli için `pazarlama:reklam-kreatifi`.

Platformların form ve hedefleme özellikleri sık değişir; güncel resmî belgeyi kontrol et.

### Ortaklarla ortak tanıtım

- Birbirini tamamlayan markalarla çapraz tanıtım
- Ortağın kitlesine konuk webinar
- Ortağın bülteninde yer almak (ortağın kendi listesi için ticari ileti onayı ortağın sorumluluğundadır; aday bilgisinin size aktarılması ayrıca aydınlatma ister)
- Kaynak derlemelerinde paket olarak yer almak
- Ayrıntı için `pazarlama:ortak-pazarlama`

---

## Başarıyı ölçmek

### Ana metrikler

| Metrik | Ne söyler | Orijinal paketin verdiği kıyas |
|--------|-----------|-------------------------------|
| **Açılış sayfası dönüşüm oranı** | Teklifin çekiciliği | %20-40 (sıcak trafik), %5-15 (soğuk) |
| **Ticari ileti onay oranı** | Adayın sonraki iletilere açıklığı | Türkiye'ye özgü; kendi kıyasını kur |
| **Aday başı maliyet** | Kazanım verimliliği | Kanala ve sektöre göre değişir |
| **Adaydan müşteriye geçiş** | Aday kalitesi | %1-5 (B2B), çok değişken |
| **E-posta etkileşimi** | İçeriğin isabeti | %30-50 açılma, %2-5 tıklama |
| **Dönüşüme kadar geçen süre** | Beslemenin etkisi | Lead magnet kaynağına göre izle |

Orijinal paketteki kıyas değerleri kaynak göstermez ve Türkiye verisi değildir; yön göstermek için kullan, kendi kıyasını ilk günden ölçmeye başla. Açılma oranı ölçümü güvenilmez olabildiği için (teslim ve ölçüm ayrıntısı `pazarlama:eposta-akislari`) tıklama ve dönüşümü esas al.

**Biçime ve kaynağa göre ayrıntılı kıyaslar:** [references/kiyaslar.md](references/kiyaslar.md)

Form gönderimini analiz aracında bir olay olarak işaretlemek ve kaynağa göre raporlamak için `pazarlama:analitik` ve `pazarlama:donusum-takibi`.

### A/B testi fikirleri

- **Başlık:** Fayda odaklı mı, merak uyandıran mı
- **Biçim:** Aynı konuda kontrol listesi mi, rehber mi
- **Kapı:** Tam kapı mı, kısmi önizleme mi
- **Form alanları:** Yalnız e-posta mı, e-posta + ad mı
- **Düğme metni:** "Ücretsiz rehberi indir" mi, "Rehberi e-postama gönder" mi
- **Teslim:** Anında indirme mi, e-postayla teslim mi

Aydınlatma bağlantısı ve onay kutusu test konusu değildir: kaldırılmaz, önceden işaretlenmez, gizlenmez. Yalnız yerleşimi ve okunurluğu sadeleştirilir. Test tasarımı için `pazarlama:ab-testi`.

### Aday kalitesi sinyalleri

Lead magnet nitelikli aday getirdiyse:
- E-posta etkileşimi ortalamanın üstünde
- Adaylar beklenen oranda denemeye, demoya veya satın almaya geçiyor
- Teslimden sonra ayrılma oranı düşük
- Ticari ileti onay oranı diğer tekliflerden düşük değil
- Adaylar ideal müşteri profiline uyuyor

---

## Mevzuat dokunan diğer noktalar

Yukarıdaki form kurallarının dışında:

- **Sosyal kanıt, "ücretsiz" iddiası, vaka çalışması ve karşılaştırma:** Kanıtlanabilir ve yanıltmayan ifade; müşteri adı, fotoğrafı veya yorumu kullanılıyorsa ayrı izin. → `references/reklam-ve-etkileyici.md`, `references/kvkk.md`
- **Lead magnet karşılığı indirim kodu veya hediye:** Onay karşılığında indirim sunmanın ticari ileti kurallarıyla ilişkisi teyit bekliyor. → `references/teyit-gerekenler.md` ("Mesaj türü sınır durumları")
- **İndirim veya kampanya duyuran teslim içeriği:** → `references/indirim-ve-fiyat.md`; çekilişle aday toplanıyorsa → `references/cekilis-ve-kampanya.md`
- **Vergi, KDV, e-fatura, KVKK gibi mevzuat konulu lead magnet'ler** (ör. "e-fatura geçiş kontrol listesi"): İyi bir fikir olabilir, ama içerik hukuki veya mali tavsiye gibi sunulmamalı; bir mali müşavir veya hukukçu kontrol etmeli, tarih ve "hukuki tavsiye değildir" notu taşımalı. Bu skill bu konularda içerik yazmaz, yalnız fikir verir.
- **Düzenlenmiş alanlar** (sağlık, finans, kripto, sigorta, alkol, kumar/bahis): Türkiye'de reklam ve pazarlama ciddi biçimde kısıtlıdır. Bu alanlarda lead magnet planlarken kesin iddia ve tavsiye dilinden kaçın, sağlıkla ilgili soru soran testlerde verinin özel nitelikli kişisel veri olabileceğini unutma; ayrıntı için mevzuat skill'ine ve bir hukukçuya başvur. Lisanssız bahis gibi yasa dışı faaliyetler için lead magnet planlanmaz.

Hepsi `pazarlama:pazarlama-mevzuati` içindedir. Hukuki tavsiye değildir.

---

## Çıktı biçimi

Lead magnet stratejisi hazırlarken şunları ver:

### 1. Lead magnet önerisi
- Biçim ve konu
- Hedef alıcı aşaması
- Bu kitle için neden bu biçim
- Tahmini hazırlama emeği

### 2. İçerik taslağı
- Ana bölümler veya bileşenler
- Uzunluk ve kapsam
- Onu benzersiz ve değerli kılan şey

### 3. Kapı ve toplama planı
- Neyin, nasıl kapının arkasına konacağı
- Form alanları ve her alanın amacı
- Aydınlatma bağlantısı ve ticari ileti onay kutusunun metni ve yeri
- Açılış sayfası yapısı
- Teslim yöntemi ve teslim e-postasının içeriği

### 4. Dağıtım planı
- Tanıtım kanalları
- İçerik yükseltmesi fırsatları
- Ücretli destek (varsa)

### 5. Ölçüm planı
- Metrikler ve hedefler (dönüşüm oranı ve onay oranı ayrı)
- İlk test edilecek şey

---

## Göreve özel sorular

1. Lead magnet'e dönüştürülebilecek hangi içerik veya uzmanlık elinde var?
2. Kitlen internette en çok nerede vakit geçiriyor (Instagram, YouTube, LinkedIn, pazaryeri, WhatsApp grupları)?
3. Adayların satın almadan önce en sık sorduğu soru ne (WhatsApp, telefon, pazaryeri soru-cevap, DM)?
4. Yeni adaylar için kurulu bir e-posta besleme dizisi var mı?
5. Formunda aydınlatma metni ve ayrı ticari ileti onay kutusu var mı, İYS kaydın hazır mı?
6. Tasarım ve tanıtım bütçen ne?

---

## İlgili skill'ler

| Ne zaman devredilir | Skill |
|---------------------|-------|
| Lead magnet olarak etkileşimli araçlar (hesaplayıcı, puanlayıcı, test) | `pazarlama:ucretsiz-araclar` |
| Lead magnet içeriğini ve açılış sayfası metnini yazmak | `pazarlama:metin-yazarligi` |
| Teslim e-postası, çift onay ve besleme dizisi | `pazarlama:eposta-akislari` |
| SMS veya WhatsApp ile teslim ve sonrası | `pazarlama:sms-ve-whatsapp` |
| Açılış sayfası ve form iyileştirme | `pazarlama:donusum-optimizasyonu` |
| Açılır pencereyle aday toplama | `pazarlama:acilir-pencereler` |
| İçerik planı ve konu seçimi | `pazarlama:icerik-stratejisi` |
| Lead magnet performansını ölçmek | `pazarlama:analitik`, `pazarlama:donusum-takibi` |
| Ücretli tanıtım | `pazarlama:reklam-yonetimi`, `pazarlama:reklam-kreatifi` |
| Sosyal medyada tanıtım | `pazarlama:sosyal-medya` |
| Teklifin kendisini (indirim, hediye, paket) tasarlamak | `pazarlama:teklif-tasarimi` |
| Herkese açık site görünürlüğü ve yapay zekâ araması | `pazarlama:yapay-zeka-seo` |
| KVKK, İYS, reklam, indirim ve çekiliş kuralları | `pazarlama:pazarlama-mevzuati` |

## Uyarlama notları

Evrensel bölümler (başlamadan önce, ilkeler, türler, alıcı aşamaları, kapı stratejisi, açılış sayfası ve teslim, teşekkür sayfası, tanıtım ve dağıtım, ölçüm, A/B testi fikirleri, kalite sinyalleri, çıktı biçimi, sorular) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu; "lead" ilk geçtiği yerde potansiyel müşteri (aday) diye açıklandı; ABD örnekleri e-ticaret, SaaS, mobil uygulama ve yerel hizmet örnekleriyle değiştirildi; form alanları KVKK ölçülülük ilkesiyle, "Formda KVKK ve ticari ileti onayı" (aydınlatma bağlantısı, ayrı ve işaretsiz İYS onayı, onay oranı, indirmeyi onaya bağlamanın teyit gerektirdiği notu) ve "Mevzuat dokunan diğer noktalar" bölümleri `pazarlama:pazarlama-mevzuati` bağlantısıyla eklendi; WhatsApp/SMS teslimi ve onay oranı metriği eklendi; kaynaksız oranlar (her ek alanın etkisi, içerik yükseltmesi çarpanı, kıyas tablosu) "orijinal pakete göre" işaretlendi; tweet önerisi WhatsApp paylaşımıyla, Facebook lead ads ifadesi temkinli "form içeren reklam biçimleri" ifadesiyle değiştirildi; bağlantılar Türkçe skill adlarıyla yeniden yazıldı; referanslar Türkçe adlarla uyarlandı (`format-guide.md` → `bicim-rehberi.md`: Türkçe karakterli PDF, Türkiye hesap tablosu ayarları, örnek arşivinde telif/kişisel veri, test verisi ve webinar notları eklendi; `benchmarks.md` → `kiyaslar.md`: oranlar "orijinal pakete göre" işaretlendi, dolar maliyet tabloları tutar içermeyen göreli sıralamayla değiştirildi, onay oranı eklendi; `content-to-skill.md` → `icerikten-skille.md`, `content-to-skill-corpus-design.md` → `korpus-tasarimi.md`, `content-to-skill-release.md` → `skill-yayini.md`: KVKK ve telif notu eklendi, kurgu konuşmacı adı Türkçeleştirildi, Agent Skills belirtimi ve Claude özel skill rehberi 2026-11-30'da resmî sayfalardan doğrulandı); yeni `turkiye-ornekleri.md` (kitleye göre fikirler, hazır Türkçe kontrol listesi, şablon, form, teşekkür sayfası ve teslim e-postası örnekleri) eklendi; KDV/e-fatura/KVKK konulu lead magnet'ler yalnız fikir olarak verildi; `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — lead-magnets v2.1.5 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
