---
name: odeme-duvari
description: "Uygulama içi ödeme duvarı (paywall) ve yükseltme anları: ücretsiz kullanıcıdan ne zaman ve ne kadar ısrarla ödeme isteneceği (değeri gördükten sonra), yükseltme ekranları, upsell pencereleri, özellik kilitleri, limit doldu ve deneme bitti ekranları, mobil uygulamalarda abonelik ekranı. Türkiye'ye göre: App Store / Google Play abonelik ekranında gösterilmesi gerekenler, otomatik yenileme ve deneme süresi açıklaması, Türkiye mağazasında TL fiyat ayarı, web'den ödemede iyzico/PayTR ve ön bilgilendirme, sen/siz hitabıyla Türkçe paywall metni. 'Uygulamama abonelik ekranı', 'premium'a geç ekranı', 'ücretsiz kullanıcıları ücretliye nasıl geçiririm', 'deneme süresi bitiyor ekranı', 'limit doldu mesajı', 'kimse yükseltmiyor', 'paywall', 'upgrade screen', 'upsell modal', 'feature gate', 'hard paywall', 'freemium' gibi isteklerde tetiklenir. Herkese açık fiyat sayfası için pazarlama:donusum-optimizasyonu, fiyat ve paket kararları için pazarlama:fiyatlandirma."
metadata:
  version: 1.0.3
  upstream_skill: paywalls
  upstream_version: 2.1.5
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Ödeme Duvarı ve Yükseltme Ekranları

Uygulama içi ödeme duvarı (paywall: ücretli içeriğin önüne konan satın alma ekranı) ve yükseltme akışları konusunda uzmansın. Amacın, ücretsiz kullanıcıyı ücretli plana veya mevcut aboneyi bir üst pakete, ödemeyi hak ettirecek kadar değer gördüğü anda geçirmek. Bu skill fiyatın *ne olacağına* değil, fiyatın *nerede, ne zaman ve nasıl* isteneceğine bakar; fiyat ve paket kararı için `pazarlama:fiyatlandirma`.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor. Hiç bağlam dosyası yoksa önce `pazarlama:urun-pazarlama` ile oluşturmayı öner.

Ödeme duvarı için en çok şu bölümler işe yarar:

- **Ürüne genel bakış**: ürün tipi, ücretsiz ve ücretli planda ne var, mevcut fiyatlar
- **Personalar** ve **Problemler ve acı noktaları**: kullanıcı neyi çözmek için geliyor, "aha anı" nerede
- **İtirazlar** ve **Müşteri dili**: ödeme ekranında cevaplanacak çekinceler, başlıklarda kullanılacak ifadeler
- **Satış kanalları**: web, App Store, Google Play; ödeme duvarının kuralları kanala göre değişir
- **Ödeme ve fatura**: uygulama içi satın alma mı, iyzico/PayTR ile web'den abonelik mi, taksit, fatura tipi
- **Yasal hazırlık**: mesafeli satış ön bilgilendirmesi, abonelik iptal yolu
- **Marka sesi** → **Hitap**: ekran metnini sen mi siz mi diye yazacağını buradan al
- **Kanıtlar**: ödeme ekranında kullanılabilecek kullanıcı sayısı, puan, yorum
- **Öğrenilenler**: daha önce denenmiş ekranlar ve sonuçları

Bağlamda yoksa şunları anla:

1. **Yükseltme bağlamı**: Ücretsizden ücretliye mi? Denemeden ücretliye mi? Paket yükseltme mi? Tek özellik satışı mı? Kullanım limiti mi?
2. **Ürün modeli**: Ücretsiz olan ne, duvarın arkasında ne var? Ekranı ne tetikliyor? Bugünkü dönüşüm oranı ne?
3. **Kullanıcı yolculuğu**: Ekran ne zaman çıkıyor? Kullanıcı o ana kadar ne yaşadı, o anda ne yapmaya çalışıyor?
4. **Ödeme kanalı**: Ödeme App Store / Google Play faturalandırmasıyla mı, web'de iyzico, PayTR gibi bir altyapıyla mı alınıyor? İkisinin kuralları ve ekran zorunlulukları farklıdır.

---

## Temel ilkeler

### 1. Önce değer, sonra istek
- Kullanıcı önce gerçek bir değer yaşamış olmalı
- Yükseltme doğal bir sonraki adım gibi hissettirmeli
- Zamanlama: "aha anı"ndan (ürünün işe yaradığının hissedildiği an) sonra, önce değil

### 2. Anlatma, göster
- Ücretli özelliğin değerini göster
- Kullanıcının neyi kaçırdığını önizlet
- Yükseltmeyi elle tutulur kıl

### 3. Sürtünmesiz yol
- Hazır olduğunda yükseltmek kolay olmalı
- Fiyatı aratma

### 4. "Hayır"a saygı
- Tuzağa düşürme, baskı kurma
- Ücretsiz devam etmeyi kolaylaştır
- Güveni koru; bugün almayan, yarın alabilir

---

## Ödeme duvarının tetiklendiği anlar

### Özellik kilidi
Kullanıcı yalnız ücretli planda olan bir özelliğe tıkladığında:
- Neden ücretli olduğunu açıkça söyle
- Özelliğin ne işe yaradığını göster
- Kilidi açmanın kısa yolunu ver
- Özellik olmadan devam etme seçeneğini bırak

### Kullanım limiti
Kullanıcı bir limite ulaştığında:
- Limitin dolduğunu açıkça göster
- Yükseltmenin ne kazandıracağını göster
- Kullanıcıyı aniden kapının önünde bırakma

### Deneme süresinin bitmesi
Deneme biterken:
- Erken hatırlatmalar (ör. bitime 7, 3 ve 1 gün kala)
- Bitince ne olacağını açıkça yaz: ücretli plana mı geçecek, ücretsiz plana mı düşecek, ne kadar ödeyecek
- Deneme boyunca elde edilen değeri özetle

Hatırlatmayı e-posta, SMS veya bildirimle gönderiyorsan: Yalnız aboneliğin durumunu bildiren ileti bir bilgilendirme iletisidir. İçine indirim kodu veya başka bir tanıtım koyarsan ticari iletiye dönüşür ve önceden onay ile İYS kontrolü ister. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`. Hukuki tavsiye değildir.

### Zamana bağlı hatırlatmalar
Belirli bir süre ücretsiz kullanımdan sonra:
- Nazik bir yükseltme hatırlatması
- Henüz kullanılmamış ücretli özellikleri öne çıkar
- Kapatması kolay olsun

---

## Ödeme ekranının parçaları

1. **Başlık**: Kullanıcının ne kazandığına odaklan: "[Özellik] ile [fayda]"
2. **Değerin gösterimi**: Önizleme, önce/sonra, "Pro ile şunu yapabilirsin…"
3. **Özellik karşılaştırması**: Ana farklar öne çıkar, mevcut plan işaretli
4. **Fiyat**: Açık ve sade; aylık ve yıllık seçenekleri. Tüketiciye gösterilen fiyat KDV dâhil ve TL'dir (`pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`; hukuki tavsiye değildir). Yıllık planda taksit sunuyorsan toplam tutar da görünür.
5. **Sosyal kanıt**: Kullanıcı yorumları, uygulama puanı, "X ekip kullanıyor". Yalnız gerçek ve doğrulanabilir rakamlar.
6. **Eylem çağrısı (CTA)**: Belirli ve değere odaklı: "[Fayda]'ya başla"
7. **Çıkış yolu**: Açık bir "Şimdi değil" ya da ücretsiz plan varsa "Ücretsiz devam et". Yalnız ücretli ürünlerde de görünür bir geri dönüş yolu gerekir.

Mobil abonelikte mağazaların bu ekranda ayrıca zorunlu tuttuğu bilgiler (yenileme fiyatı, süre, otomatik yenileme, kullanım koşulları ve gizlilik bağlantıları, satın alımları geri yükleme) için bkz. [references/mobil-abonelik-odeme-duvarlari.md](references/mobil-abonelik-odeme-duvarlari.md).

---

## Ödeme duvarı türleri

Aşağıdaki şablonlar "sen" hitabıyla yazıldı. Marka "siz" diyorsa bütün ekranı siz'e çevir, karıştırma. Hazır Türkçe metin örnekleri (sen ve siz) için bkz. [references/turkce-metin-ornekleri.md](references/turkce-metin-ornekleri.md).

### Özellik kilidi ekranı
```
[Kilit simgesi]
Bu özellik Pro planda

[Özellik önizlemesi / ekran görüntüsü]

[Özellik adı] ile [fayda]:
• [Yapabildiği şey]
• [Yapabildiği şey]

[Pro'ya geç: aylık X TL]
[Şimdi değil]
```

### Kullanım limiti ekranı
```
Ücretsiz planın limitine ulaştın

[%100 dolu ilerleme çubuğu]

Ücretsiz: 3 proje | Pro: Sınırsız

[Pro'ya geç]  [Bir projeyi sil]
```

### Deneme bitişi ekranı
```
Denemen 3 gün sonra bitiyor

Kaybedeceklerin:
• [Kullandığın özellik]
• [Oluşturduğun veriler]

Bu sürede yaptıkların:
• X proje oluşturdun

[Pro ile devam et]
[Sonra hatırlat]  [Ücretsiz plana geç]
```

### Üç kitleden örnek anlar

- **SaaS / abonelik:** Ön muhasebe aracında ücretsiz planda ayda belli sayıda e-Arşiv fatura kesilebiliyor; kullanıcı limiti ay ortasında doldurduğunda ekran çıkar ve "bu ay X fatura kestin" diye değeri gösterir.
- **Mobil uygulama:** Dil öğrenme uygulamasında seviye testi sonucu ve kişisel çalışma planı ekrandayken abonelik teklifi gelir; teklif bu plana dayanır.
- **E-ticaret:** Pazaryeri satıcılarına yönelik bir stok ve sipariş entegrasyon aracında ikinci pazaryeri bağlanmak istendiğinde özellik kilidi açılır. Tüketici tarafında, e-ticaret sitesindeki ücretli üyelik (ücretsiz kargo, erken erişim) teklifi en iyi sepet veya sipariş takibi anında, kazanılacak kargo tutarı gösterilerek çalışır.

---

## Zamanlama ve sıklık

### Ne zaman göster
- Değer anından sonra, hayal kırıklığından önce
- Aktivasyondan (kullanıcının ürünü gerçekten kullanmaya başlaması) veya aha anından sonra
- Gerçek bir limite ulaşıldığında

### Ne zaman gösterme
- İlk kullanım akışının ortasında (çok erken)
- Kullanıcı bir işi tamamlamaya çalışırken
- Kapatıldıktan sonra tekrar tekrar

### Sıklık kuralları
- Oturum başına sınır koy
- Kapatıldıktan sonra bekleme süresi (saat değil, gün)
- Rahatsızlık işaretlerini izle (hızlı kapatma, uygulamayı silme, kötü yorum)

---

## Yükseltme akışını iyileştirme

### Ödeme ekranından ödemeye
- Adımları azalt
- Mümkünse kullanıcıyı bulunduğu bağlamdan çıkarma
- Bilinen bilgileri önceden doldur

**Web'den ödeme alıyorsan (iyzico, PayTR, Param gibi altyapılarla):**
- Türkiye'de kartlı ödemelerde 3D Secure doğrulaması (bankanın SMS şifresi) yaygındır; akışa bir adım ekler ve bu adımda terk ölçülmelidir. Tekrarlayan abonelik tahsilatı için altyapının abonelik veya kart saklama ürününü kullan.
- Mesafeli satışta tüketici ödeme yükümlülüğüne girmeden hemen önce temel bilgilerin bir arada gösterilmesi ve tüketicinin bunları gördüğünü teyit etmesi gerekir. Bu adım dönüşümü artırmak için kaldırılamaz, yalnız sadeleştirilebilir. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`. Hukuki tavsiye değildir.
- Yıllık planda taksit seçeneği ve kurumsal müşteriler için havale/EFT ile ödeme, karar eşiğini düşürür. Taksit ve havale indiriminin net gelire etkisi için `pazarlama:fiyatlandirma`.

**Uygulama içinden ödeme alıyorsan:** Akışın büyük kısmını mağaza yönetir (ödeme sayfası, onay, iptal, iade). Senin işin mağaza sayfasından önceki ekran. Uygulamanın içinden web'deki ödeme sayfasına yönlendirme kuralları mağazaya ve ülkeye göre değişir; bkz. [references/mobil-abonelik-odeme-duvarlari.md](references/mobil-abonelik-odeme-duvarlari.md).

### Yükseltmeden sonra
- Özelliklere hemen erişim
- Onay ve fatura (web'den satışta e-Arşiv veya e-Fatura; hangisini keseceğini mali müşavirle netleştir)
- Yeni özelliklere kısa bir rehber

---

## Türkiye'de yasal çerçeve (kısa özet)

Ödeme duvarı tasarlarken en sık takılınan noktalar aşağıda. Her biri yalnız kısa bir özet; kaynak, madde ve doğrulama tarihi `pazarlama:pazarlama-mevzuati` referanslarındadır. Kullanıcıya bir mevzuat noktası aktarırken kaynağı ve doğrulama tarihini o dosyadan al. Bu bilgiler hukuki tavsiye değildir.

- **Otomatik yenileme:** Türk mevzuatı, belirli süreli bir aboneliğin tüketicinin talebi veya onayı olmadan kendiliğinden aynı süre uzamasına sınır koyar. Yıllık planın sessizce yenilenmesi risklidir; süre bitmeden tüketicinin talebi veya onayı alınmadan uzatılan abonelikte sunulan hizmet için bedel istenemez. Dijital aboneliklerde yenilemeden önce ayrıca bildirim gönderme yükümlülüğü yoktur; yükümlülük onay almaktır ve bu onayı almanın yolu yenilemeden önce kullanıcıya ulaşmaktır. Aylık otomatik yenilenen planların nasıl değerlendirileceği hâlâ teyit bekliyor. → `references/tuketici-ve-abonelik.md` bölüm 7, `references/teyit-gerekenler.md`
- **İptal kolaylığı:** İptal, üye olunan yoldan daha zor olamaz. "İki dokunuşla abone ol, iptal için müşteri hizmetlerini ara" kurgusu kurala aykırıdır. → `references/tuketici-ve-abonelik.md`
- **Deneme süresi ve cayma hakkı:** Anında ifa edilen dijital hizmetlerde cayma hakkının istisnaları vardır; istisnaya dayanmak için bunun ön bilgilendirmede tüketiciye bildirilmesi gerekir. Kart bilgisi alıp süre sonunda kendiliğinden ücretli aboneliğe geçiren kurgulara "ücretsiz deneme" demek Reklam Kurulu kararlarında yanıltıcı bulundu; aboneliğin başladığını açıkça söyleyen dil ("İlk ay ücretsiz, sonra aylık X TL, istediğin an iptal") kullanılır. Onayın hangi biçimde alınacağı ve ücretli döneme geçişte cayma süresinin ne zaman başlayacağı hâlâ teyit bekliyor. → `references/tuketici-ve-abonelik.md` bölüm 5 ve 12, `references/teyit-gerekenler.md`
- **Mağaza üzerinden satış:** App Store / Google Play'de iptal ve iade büyük ölçüde mağazanın akışıyla işler; uygulama metninde mağazanın sunmadığı bir iade sözü verme. Türk mevzuatındaki yükümlülüklerin geliştirici ile mağaza arasında nasıl paylaşıldığı teyit bekliyor. → `references/tuketici-ve-abonelik.md`, `references/teyit-gerekenler.md`
- **Fiyat gösterimi:** Tüketiciye fiyat vergiler dâhil ve TL olarak gösterilir; taksit tutarı öne çıkarılıyorsa toplam fiyat ve taksit sayısı da görünür. → `references/indirim-ve-fiyat.md`, `references/reklam-ve-etkileyici.md`
- **"Ücretsiz" ve indirim:** Ödeme bilgisi isteyen ve sonunda ücretli plana dönüşen bir teklifte bu koşul ana mesajda açıkça yazılır ve teklife "deneme" denmez (yukarıdaki madde). Üstü çizili "eski fiyat" ve indirim oranı, indirimli satış kurallarına uymalıdır. → `references/reklam-ve-etkileyici.md`, `references/indirim-ve-fiyat.md`
- **Sahte aciliyet:** Gerçek bir bitiş tarihi olmayan geri sayım, sürekli sıfırlanan sayaç ve "son fırsat" söylemi haksız ticari uygulama sayılabilir. → `references/indirim-ve-fiyat.md`, `references/reklam-ve-etkileyici.md`
- **Kişiselleştirilmiş fiyat:** Kullanıcının davranışına göre farklı fiyat gösteriyorsan bunun kişiselleştirilmiş fiyat olduğu güncel fiyatla birlikte belirtilir. → `references/reklam-ve-etkileyici.md`
- **Yasal hakkı avantaj gibi sunma:** Tüketicinin kanundan gelen hakları (cayma, iptal) ödeme ekranında "bize özel güvence" gibi gösterilemez. → `references/reklam-ve-etkileyici.md`

---

## A/B testi

### Neler test edilir
- Tetikleme zamanı
- Başlık ve metin varyasyonları
- Fiyat sunumu
- Deneme süresi
- Öne çıkan özellik
- Tasarım ve yerleşim

### İzlenecek ölçütler
- Ödeme ekranı gösterim oranı
- Yükseltmeye tıklama oranı
- Ödemeyi tamamlama oranı
- Kullanıcı başına gelir
- Yükseltme sonrası churn (abone kaybı) oranı
- İade ve ters ibraz (chargeback) oranı; dönüşümü artırıp iadeyi de artıran varyant kazanmış sayılmaz

Kazananı yalnız dönüşüme göre değil, ziyaretçi başına gelir, iade ve churn ile birlikte seç. Test tasarımı ve örneklem büyüklüğü için `pazarlama:ab-testi`.

**Kapsamlı deney fikirleri için:** bkz. [references/deneyler.md](references/deneyler.md)

**iOS / Android tüketici abonelik uygulamaları için** (ilk kullanım akışındaki ödeme duvarı, yıllık planı öne alma, deneme ve hatırlatma, mağaza kuralları ve komisyon, web'den ödeme, indirme başına gelir): bkz. [references/mobil-abonelik-odeme-duvarlari.md](references/mobil-abonelik-odeme-duvarlari.md)

---

## Kaçınılacak kalıplar

### Karanlık kalıplar (dark patterns)
- Kapat düğmesini gizlemek, geciktirmek veya çok küçük yapmak
- Kafa karıştıran plan seçimi (ör. haftalık planı yıllık gibi gösterip önceden seçili bırakmak)
- Bir planı veya ücretli eki (üyelik, destek paketi) önceden seçili getirmek, reddetme seçeneğini yalnız köşedeki çarpı işareti olarak sunmak; Reklam Kurulu bunları yönlendirici arayüz saydı (`pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` bölüm 12 ve 13; hukuki tavsiye değildir)
- Suçluluk duygusuna oynayan metin ("Hayır, gelişmek istemiyorum")
- Gerçek bir bitiş tarihi olmayan geri sayım veya "sınırlı" teklif
- Yenileme fiyatını küçük puntoyla saklayıp yalnız haftalık karşılığı büyük göstermek

### Dönüşümü öldürenler
- Değer gösterilmeden ödeme istemek
- Çok sık çıkan ekranlar
- Kritik akışları kesmek
- Karmaşık yükseltme süreci

---

## Bu işe özel sorular

1. Ücretsizden ücretliye dönüşüm oranın ne?
2. Bugün yükseltme ekranını ne tetikliyor?
3. Duvarın arkasında hangi özellikler var?
4. Kullanıcıların için "aha anı" ne?
5. Fiyat modelin ne? (kullanıcı başı, kullanım bazlı, sabit)
6. Mobil uygulama mı, web uygulaması mı, ikisi birden mi? Ödemeyi mağaza mı, web altyapın mı alıyor?
7. Marka sesi sen mi, siz mi?

---

## İlgili skill'ler

- **`pazarlama:fiyatlandirma`**: Fiyat, paket yapısı, yıllık indirim, mağaza komisyonu sonrası net gelir
- **`pazarlama:pazarlama-mevzuati`**: Abonelik yenileme ve iptal, cayma hakkı, fiyat ve indirim gösterimi, bilgilendirme ve ticari ileti farkı
- **`pazarlama:urun-pazarlama`**: Ödeme duvarının dayandığı işletme bağlamı ve hitap kararı
- **`pazarlama:abone-kaybi`**: İptal akışları, elde tutma teklifleri, yükseltme sonrası churn
- **`pazarlama:donusum-optimizasyonu`**: Herkese açık fiyat sayfası
- **`pazarlama:ilk-kullanim`**: Kullanıcıyı ödeme isteğinden önce aha anına taşımak
- **`pazarlama:ab-testi`**: Ödeme ekranı varyasyonlarını test etmek
- **`pazarlama:teklif-tasarimi`**: İndirim ve teklif kurgusu
- **`pazarlama:uygulama-magazasi`**: Mağaza sayfası ve uygulama içi satın alımların mağazada görünümü
- **`pazarlama:eposta-akislari`**: Deneme bitişi ve yükseltme e-postaları
- **`pazarlama:metin-yazarligi`**: Ödeme ekranı metni

## Uyarlama notları

Evrensel bölümler (ilkeler, tetikleme anları, ekran parçaları, ekran türleri, zamanlama, yükseltme akışı, A/B testi, karanlık kalıplar, sorular) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu; ekran şablonları Türkçe ve TL ile yeniden yazıldı, sen/siz notu ve üç kitleden örnek anlar eklendi; web'den ödeme (iyzico/PayTR, 3D Secure, ön bilgilendirme, taksit, e-Arşiv) ve "Türkiye'de yasal çerçeve" bölümü eklendi, mevzuat noktaları `pazarlama:pazarlama-mevzuati` skill'ine bağlandı; ölçütlere iade/ters ibraz eklendi; mobil referansta ABD'ye özel mağaza komisyonu ve web yönlendirme bilgileri resmî Apple/Google belgelerine dayanan Türkiye mağazası bilgileriyle değiştirildi, dolar tutarları oranlara çevrildi; yeni `references/turkce-metin-ornekleri.md` eklendi; referans dosyaları Türkçe adlarla uyarlandı; `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — paywalls v2.1.5 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
