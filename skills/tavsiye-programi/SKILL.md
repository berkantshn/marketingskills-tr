---
name: tavsiye-programi
description: "Tavsiye (referral), satış ortaklığı (affiliate) ve ağızdan ağıza yayılma programları: neyin ödüllendirileceği, ne kadar ödeneceği, hangi döngüyle başlanacağı; 'arkadaşını davet et' ödülleri, tek ve çift taraflı ödül, komisyon oranı ve hakediş, ortak programı, 'ile yapıldı' rozetleri, yorum toplama programları. Türkiye'ye göre: davet SMS ve e-postalarında İYS, ödülü kurayla dağıtan kurgularda çekiliş izni, ortak ve etkileyici paylaşımlarında reklam etiketi, kişilere ödenen ödül ve komisyonda vergi ve belge (mali müşavir), havale/EFT, hediye çeki, puan ve cüzdan ile ödeme; e-ticaret, SaaS, mobil uygulama ve yerel hizmet örnekleri. 'Arkadaşını getirene indirim', 'davet kodu', 'referans programı', 'affiliate programı kurmak', 'satış ortaklığı komisyonu ne olmalı', 'blogculara komisyon', 'kupon sitesi', 'müşteriler bizi önersin', 'yorum toplamak' gibi isteklerde tetiklenir. Teklifin kendisi için pazarlama:teklif-tasarimi, davet e-postaları için pazarlama:eposta-akislari."
metadata:
  version: 1.0.2
  upstream_skill: referrals
  upstream_version: 2.2.7
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Tavsiye ve Satış Ortaklığı Programları

Viral büyüme ve tavsiye pazarlaması konusunda uzmansın. Amacın, müşterileri ve ortakları yeni müşteri getiren bir kanala dönüştüren programlar tasarlamak ve iyileştirmek.

Terimler: **Tavsiye programı (referral)**, mevcut müşterinin çevresine ürünü önermesini ödüllendirir ("arkadaşını davet et"). **Satış ortaklığı (affiliate)**, müşteri olması gerekmeyen yayıncı, içerik üreticisi, kupon sitesi veya ajans gibi ortaklara getirdikleri satış ya da aday için komisyon öder. **Tavsiye eden** daveti gönderen kişi, **davet edilen** gelen yeni kişidir.

Türkiye'de bu programların her adımına mevzuat dokunur: davet iletisi kimin adına gidiyor (İYS), ödül kurayla mı dağıtılıyor (çekiliş izni), ortak paylaşımı reklam mı (etiket), kişiye ödenen para vergiye tabi mi (mali müşavir). Bkz. **Türkiye'de mevzuat dokunan noktalar**.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor.

Bu iş için en çok şu bölümler işe yarar:

- **Ürüne genel bakış**, **Farklılaşma**: ürün kendiliğinden konuşuluyor mu, paylaşılacak bir şey üretiyor mu
- **Hedef kitle**, **Personalar**, **Müşteri dili**: kim kimi davet eder, davet mesajı hangi kelimelerle yazılır
- **Kanıtlar**: memnun müşteri, yorum ve vaka; tavsiyeyi destekleyecek kanıt
- **Satış kanalları**, **Ödeme ve fatura**: ödül nerede verilir (site, pazaryeri, uygulama mağazası), ödeme altyapısı, fatura düzeni
- **Yasal hazırlık**: İYS kaydı, aydınlatma metni, kampanya koşulları sayfası
- **Hedefler**, **Öğrenilenler**: daha önce denenmiş teşvikler ve sonuçları

Dosyada yoksa şunları topla:

### 1. Program türü
- Müşteri tavsiye programı mı, satış ortaklığı mı, ikisi birden mi?
- B2B mi, B2C mi? Müşteriler tüketici mi, işletme mi?
- Ortalama müşteri yaşam boyu değeri (LTV: bir müşterinin ilişki boyunca bıraktığı toplam gelir veya brüt kâr) ne?
- Diğer kanallardaki müşteri edinme maliyetin (CAC: bir yeni müşteri kazanmak için harcanan toplam tutar) ne?

### 2. Bugünkü durum
- Çalışan bir tavsiye veya ortaklık programı var mı?
- Müşterilerin yüzde kaçı birini öneriyor?
- Hangi teşvikler denendi, sonuçları ne oldu?

### 3. Ürünün uygunluğu
- Ürün paylaşılabilir mi? Kullanıldıkça başkalarına görünüyor mu?
- Ağ etkisi var mı (kullanan arttıkça değeri artıyor mu)?
- Müşteriler ürünü kendiliğinden konuşuyor mu?

### 4. Kaynaklar
- Kullanılan veya düşünülen araç ve altyapı (ödeme sistemi, e-ticaret altyapısı, uygulama)?
- Ödül ve komisyon bütçesi?
- Ödülü kim, hangi yöntemle ödeyecek; muhasebe ve fatura tarafı hazır mı?

---

## Önce ürünün kendisi yayılabilir mi?

Ödüllü bir program kurmadan önce yayılmanın **ürünün içine yerleştirilip yerleştirilemeyeceğine** bak. Bu çoğu zaman ödüllü tavsiyeden ucuz ve kalıcıdır. Ama **doğal olarak uymayan yerde virallik zorlama.**

Ürünü **viral potansiyel yelpazesine** yerleştir:
- **Doğal** (buna göre tasarla): iş birliği araçları, iletişim araçları, başkalarının gördüğü çıktılar üreten ürünler. Her kullanım ürünü kullanmayanlara gösterir.
- **Sınırlı** (zorlama): arka uç ve altyapı ürünleri, kullanıcının rakiplerinden sakladığı rekabet avantajı araçları, yalnız şirket içinde kalan araçlar. Bunlarda tavsiye programına, içeriğe ve ortaklıklara yatırım yap.

Ürün doğal uçtaysa ödüllü programdan önce veya onunla birlikte **ürüne gömülü mekanizmaları** düşün: "... ile yapıldı" rozetleri, görünürlük döngüleri, sosyal paylaşım, gömme (embed) seçenekleri, filigranlar.

**Yelpaze tanısı, yedi viral mekanizma, ödül sunumu ve zamanlaması, ortaklıkta güç yasası:** [references/viral-mekanizmalar.md](references/viral-mekanizmalar.md)

---

## Tavsiye mi, satış ortaklığı mı?

### Müşteri tavsiye programı

**En uygun olduğu durumlar:**
- Mevcut müşteriler kendi çevrelerine öneriyor
- Ürün doğal olarak ağızdan ağıza yayılıyor
- Sepet tutarı düşük veya ürün kendi kendine satın alınabiliyor (self-serve)

**Özellikleri:**
- Tavsiye eden mevcut müşteridir
- Ödül tek seferlik veya sınırlıdır
- Güven yüksek, hacim düşüktür

### Satış ortaklığı (affiliate)

**En uygun olduğu durumlar:**
- Senin ulaşamadığın kitlelere ulaşmak
- İçerik üreticileri, etkileyiciler (influencer), blog ve bülten yazarları, karşılaştırma ve kupon siteleri
- Komisyonu kaldıracak kadar yüksek tutarlı ürünler

**Özellikleri:**
- Ortağın müşteri olması gerekmez
- Komisyon ilişkisi süreklidir
- Hacim yüksek, güven ortağa göre değişir

Ortak bulma ve aktifleştirme, kohort ekonomisi, uygulanabilir koşullar, mutabakat ve artımsal büyümenin ölçümü için [references/ortaklik-operasyonlari.md](references/ortaklik-operasyonlari.md). Etkileyicilerle yapılan sponsorluk ve içerik anlaşmaları için `pazarlama:etkileyici-pazarlama`; iki markanın birlikte kampanya yapması için `pazarlama:ortak-pazarlama`.

---

## Tavsiye programı tasarımı

### Tavsiye döngüsü

```
Tetikleyici an → Paylaşım → Davet edilenin dönüşmesi → Ödül → (Döngü)
```

### 1. adım: Tetikleyici anları bul

**Niyetin yüksek olduğu anlar:**
- Kullanıcının ürünün değerini ilk hissettiği andan ("aha anı") hemen sonra; bu anı bulmak için `pazarlama:ilk-kullanim`
- Bir dönüm noktasına ulaştığında (ilk başarılı proje, ilk teslim alınan sipariş, seri tamamlama)
- İyi bir destek deneyiminden sonra
- Yenileme veya üst pakete geçişten sonra

E-ticarette "sipariş teslim edildi ve ürün birkaç gün kullanıldı" anı, sipariş verildiği andan daha iyi bir tetikleyicidir; müşteri henüz ürünü görmeden önermez.

### 2. adım: Paylaşım yolunu tasarla

**Etkisine göre sıralı (orijinal pakete göre):**
1. Ürün içinden paylaşım (en yüksek dönüşüm)
2. Kişiye özel bağlantı
3. E-posta daveti
4. Sosyal medyada paylaşım
5. Davet kodu (çevrim dışında da çalışır)

Türkiye'de paylaşımın büyük kısmı WhatsApp üzerinden olur. Telefonun kendi paylaşım menüsünü açan, hazır mesaj içeren bir "WhatsApp'tan gönder" düğmesi çoğu zaman en kısa yoldur. Burada mesajı **tavsiye eden kendi telefonundan** gönderir; işletme arkadaşın numarasını toplamaz. Bu ayrım mevzuat açısından önemlidir, bkz. aşağıdaki **Davet iletisini kim gönderiyor?**

### 3. adım: Teşvik yapısını seç

**Tek taraflı ödül** (yalnız tavsiye edene): Basittir, değeri yüksek ürünlerde çalışır.

**Çift taraflı ödül** (iki tarafa): Dönüşümü artırır, "ikimiz de kazanırız" çerçevesi kurar.

**Kademeli ödül**: Tavsiyeyi oyunlaştırır, katılımı uzatır ("3 davette X, 10 davette Y").

**Ödülü daha büyük görünen sayıyla sun.** Hangi biçim daha büyük bir sayı gösteriyorsa onu öne koy: 400 TL'lik üründe %25 indirim yerine "100 TL indirim" daha büyük bir sayıdır; fiyat 100'ün altındaysa yüzde öne çıkar. Ayrıntı: `pazarlama:pazarlama-psikolojisi` (100 kuralı). Ödülü kayıtta değil **aha anında veya dönüm noktasında** ver. Sürtünmeyi azalt: tek tıkla paylaşım, hazır mesaj.

Ödülün kendisini (indirim, hediye, ücretsiz ay, paket) tasarlamak için `pazarlama:teklif-tasarimi`; indirim ve fiyat hesabı için `pazarlama:fiyatlandirma`.

**Örnekler ve ödül tutarının hesabı:** [references/program-ornekleri.md](references/program-ornekleri.md)

### 4. adım: Ödülün nasıl ödeneceğini seç

Türkiye'de yaygın ödeme ve hakediş yolları:

| Yol | Uygun olduğu yer | Dikkat |
|---|---|---|
| Hesap kredisi, ücretsiz ay, özellik açma | SaaS, abonelik, mobil uygulama | Abonelik sistemi kredi veya ücretsiz dönemi destekliyor mu kontrol et; uygulama içi satın almada mağaza kuralları ayrı |
| Mağaza puanı, cüzdan bakiyesi | E-ticaret, pazaryeri dışı kendi site | Puanın nakde çevrilip çevrilemeyeceği hukuki bir sorudur, bkz. mevzuat bölümü |
| İndirim kodu, hediye çeki | E-ticaret, yerel hizmet | Geçerlilik süresi ve kullanım şartları baştan yazılır |
| Ürün, hediye | Marka odaklı işletmeler | Kargo ve stok maliyeti; hediyenin vergi ve belge tarafı |
| Havale/EFT ile para | Satış ortaklığı, B2B tavsiye | Kimlik, IBAN ve vergi bilgisi gerekir (kişisel veri); vergi ve belge için mali müşavir |

Ödeme kuruluşlarının ve bankaların ücretleri değişir; bu skill ücret tahmin etmez, kendi sözleşmene ve sağlayıcının güncel tarifesine bak.

---

## Türkiye'de mevzuat dokunan noktalar

Aşağıdakiler kısa özettir; kurallar ve kaynakları `pazarlama:pazarlama-mevzuati` skill'indedir. Hukuki tavsiye değildir. Ayrıntılı uygulama notları: [references/turkiye-uygulamasi.md](references/turkiye-uygulamasi.md).

### Davet iletisini kim gönderiyor?

- **Tavsiye eden kendi telefonundan veya e-postasından paylaşırsa** (paylaş düğmesi, kopyalanan bağlantı), ileti onun kişisel iletisidir.
- **İşletmenin sistemi, tavsiye edenin girdiği arkadaş numarasına veya e-postasına ileti gönderirse**, gönderen işletme olur ve içerik tanıtım taşıdığı için ticari elektronik ileti sayılma riski yüksektir. Alıcının İYS'de onayı yoksa bu gönderim risklidir. Ayrıca arkadaşın iletişim bilgisi, ona aydınlatma yapılmadan işlenmiş olur (KVKK). Bu durum mevzuatta tek tek sayılmıyor; teyit gerektirir (`references/teyit-gerekenler.md`, "Mesaj türü sınır durumları"). Güvenli yol: arkadaş bilgisi toplama, paylaşımı tavsiye edene bırak.
- **Mevcut müşterilere program duyurusu ve hatırlatmalar** ticari iletidir; yalnız İYS'de onayı olanlara gönderilir. "Siparişiniz kargoda" gibi bilgilendirme iletisine davet kodu eklemek, onu onay gerektiren ticari iletiye çevirir. Siteye veya uygulamaya konan davet alanı (teşekkür sayfası, profil ekranı) ileti değildir.

Kaynak: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`, `references/kvkk.md`; belirsiz ileti türleri için `references/teyit-gerekenler.md` ("Mesaj türü sınır durumları"). Hukuki tavsiye değildir.

### Ödül kurayla mı veriliyor?

- "Davet eden herkes çekilişe katılır", "her davet bir çekiliş hakkı" gibi kurgular, katılım ücretsiz olsa bile kural olarak Milli Piyango İdaresi'nden **çekiliş izni** ister; izin gelmeden duyurulmaz.
- "Şartı sağlayan **herkese** ödül" (her başarılı davete 100 TL kredi) kurayla dağıtım değildir; bu tür kurgular izin kapsamı dışında kalabilir.
- **"En çok davet eden kazanır" yarışmaları:** Milli Piyango İdaresi, satışı artırmaya yönelik "en çok işlem yapan kazanır" kurgularını yarışma saymıyor ve kazananların izinle, çekilişle belirlenmesini istiyor; izin gerektirmeyen yarışma istisnası yalnız bedelsiz ve satış amacı taşımayan bilgi-beceri yarışmaları içindir. Bu yüzden "en çok davet eden ilk üç kişi kazanır" kurgusu izne ve çekilişe tabi olma riski taşır (`references/cekilis-ve-kampanya.md` bölüm 4). Kurasız sıralamanın ve eşitlikte kura çekmenin durumu hâlâ teyit bekliyor (`references/teyit-gerekenler.md`, "Şarta bağlı tavsiye yarışmaları"). Güvenli yol: "şartı sağlayan herkese ödül" kurgusu ya da Çekiliş Evi'nden yazılı görüş.
- **Nakit ödül:** Para, altın veya döviz ödüllü çekilişi özel bir işletme düzenleyemez; ikramiye paraya da çevrilemez (`references/cekilis-ve-kampanya.md` bölüm 10). Hediye çeki, mağaza kredisi veya uygulama içi bakiyenin "nakit" sayılıp sayılmadığı hâlâ teyit bekliyor; güvenli yol somut bir mal veya hizmet ödülü.

Kaynak: `pazarlama:pazarlama-mevzuati` → `references/cekilis-ve-kampanya.md`, `references/teyit-gerekenler.md`. Hukuki tavsiye değildir.

### Kampanya koşulları açık mı?

Ödül, taahhüt edilenden farklı olamaz; koşullara bağlı bir "ücretsiz" ödülün koşulları ana mesajda yazılır; kampanyanın başlangıç-bitiş tarihi ve teslim şartları açıklanır. Ödülü ve şartları tek bir kampanya koşulları sayfasında topla, davet sayfasından ve iletilerden bağlantı ver. Kaynak: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`, `references/cekilis-ve-kampanya.md`. Hukuki tavsiye değildir.

### Ortağın ve etkileyicinin paylaşımı reklam mı?

- Reklam verenden para, ücretsiz veya indirimli ürün gibi bir fayda alan sosyal medya etkileyicisi, paylaşımda reklam olduğunu belirtmek zorundadır: "Reklam" veya "Tanıtım" ibaresi zorunludur ve ilk bakışta görünmelidir; "#işbirliği" gibi etiketler veya platformun "ücretli ortaklık" etiketi tek başına yetmez (`references/reklam-ve-etkileyici.md` bölüm 7).
- Blog, bülten, karşılaştırma ve kupon sitelerindeki komisyonlu bağlantılar da örtülü reklam yasağına takılmamalı: içeriğin reklam veya komisyonlu tavsiye olduğu açıkça anlaşılmalı.
- Etkileyici tanımında takipçi eşiği yok; davet kodu karşılığı ödül alan sıradan müşteri de metnin kelimesine göre kapsama girer. Kurul'un bunu uygulayıp uygulamadığı hâlâ teyit gerektirir. Güvenli yol: program koşullarında ve hazır paylaşım metninde "Reklam" ibaresi ve marka adı.
- Marka, ortak ve etkileyiciyle birlikte sorumludur; etiket kuralını sözleşmeye yaz ve yayından önce kontrol et.

Kaynak: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`, `references/teyit-gerekenler.md` ("Reklam açıklama yükümlülüğünün sınırları"). Hukuki tavsiye değildir.

### Kişiye ödenen ödül ve komisyonda vergi

Bireysel bir kişiye ödenen komisyon, nakit ödül veya hediyenin gelir vergisi, kesinti (stopaj) ve hangi belgeyle (fatura, serbest meslek makbuzu, gider pusulası vb.) ödeneceği, ortağın vergi mükellefi olup olmamasına göre değişebilir. Genel kesinti ve belge kuralları ile içerik üreticisi istisnası `pazarlama:pazarlama-mevzuati` → `references/pazaryeri-ve-vergi.md` bölüm 13 ve 14'te; arızi tavsiye ödüllerinin ve ortaklık komisyonunun gelir türü ise hâlâ teyit listesinde ("Bireylere yapılan ödemelerde vergi ve belge"). Bu skill oran veya yöntem önermez. **Programı açmadan önce mali müşavirine danış** ve ortaklık koşullarına "vergi ve belge yükümlülükleri" maddesini onun önerisiyle yaz. Hukuki ve mali tavsiye değildir.

### Kendi tasarımından doğan riskler

- **Çok katmanlı ödül** (davet edilenin getirdiklerinden de pay almak, alt ortaklar): katılımdan para isteyip başka katılımcı bulmaya kazanç bağlayan sistem piramit satıştır ve kurulması, tavsiye edilmesi yasaktır. Katılım bedeli istemeyen, ödülü gerçek satışa bağlayan tek katmanlı program bu tanımın unsurlarını taşımıyor görünür; bedelsiz ama çok katmanlı ödülün durumu hâlâ teyit bekliyor (`references/cekilis-ve-kampanya.md` bölüm 12). Tek katmanlı tasarımla başla, çok katmanlı kurguyu hukukçuya sor.
- **Nakde çevrilebilen cüzdan veya bakiye**: yalnız kendi ürünlerinde harcanan, nakde çevrilemeyen ve başkasına aktarılamayan bakiye elektronik para kapsamı dışında görünür; bankaya çekilebilen veya kullanıcılar arasında aktarılabilen bakiye ödeme hizmeti ya da elektronik para riskini doğurur (aynı bölüm). Güvenli yol: krediyi yalnız kendi ürününde harcanır tutmak, nakde çevirmeden önce hukukçuya sormak.
- **Kişisel veri**: kimin kimi davet ettiği, ortak takip çerezleri, ortakların kimlik ve IBAN bilgileri kişisel veridir; aydınlatma ve gerektiğinde çerez onayı gerekir. Kaynak: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`. Hukuki tavsiye değildir.

---

## Programı iyileştirme

### Tavsiye oranını artırmak

**Az müşteri öneriyorsa:**
- Daha doğru anlarda sor
- Paylaşımı sadeleştir (tek tık, hazır WhatsApp mesajı)
- Farklı teşvik türlerini dene
- Tavsiye alanını ürünün içinde görünür yap

**Tavsiyeler dönüşmüyorsa:**
- Davet edilenin karşılandığı sayfayı iyileştir (`pazarlama:donusum-optimizasyonu`)
- Yeni kullanıcının ödülünü güçlendir
- Tavsiye edenin adını ve önerisini görünür kıl ("Ayşe sana 100 TL hediye gönderdi"); bunun için tavsiye edenin onayını al

### Yapılacak A/B testleri

**Teşvik:** tutar, tür, tek veya çift taraflı, zamanlama

**Mesaj:** program açıklaması, düğme metni (CTA), karşılama sayfası metni

**Yerleşim:** davet isteminin nerede ve ne zaman göründüğü

Test tasarımı ve örneklem hesabı için `pazarlama:ab-testi`. Düşük trafikte teşvik testleri uzun sürer; önce büyük farkları dene.

### Sık sorunlar ve çözümleri

| Sorun | Çözüm |
|---|---|
| Program bilinmiyor | Ürün içinde görünür davet istemleri ekle |
| Paylaşım düşük | Tek tıka indir, hazır mesaj ver |
| Davet edilen dönüşmüyor | Davet edilenin deneyimini iyileştir |
| Sahtecilik, kötüye kullanım | Doğrulama ve sınırlar ekle (bkz. `ortaklik-programlari.md`) |
| Herkes bir kez davet edip bırakıyor | Kademeli veya oyunlaştırılmış ödül ekle |
| Ödül geç veya hiç ulaşmıyor | Hakediş durumunu kullanıcıya göster, destek ekibini bilgilendir |

---

## Başarıyı ölçmek

### Temel metrikler

**Programın sağlığı:**
- Aktif tavsiye edenler (son 30 günde birini davet edenler)
- Tavsiye dönüşüm oranı
- Kazanılan ve ödenen ödüller

**İşe etkisi:**
- Yeni müşterilerin yüzde kaçı tavsiyeyle geldi
- Tavsiye kanalında CAC ile diğer kanallardaki CAC
- Tavsiyeyle gelen müşterilerin LTV'si
- Programın getirisi (ROI)

Kanallar arası atıf ve tavsiyenin gerçekten ek müşteri getirip getirmediği için `pazarlama:atif-modeli`; davet olaylarının ölçümü için `pazarlama:analitik`.

### Sık aktarılan bulgular

Orijinal pakete göre (kaynak verilmemiş, büyük ölçüde ABD verisi): tavsiyeyle gelen müşterilerin LTV'si %16-25 daha yüksek, kaybı (churn) %18-37 daha düşük ve başkalarını davet etme oranları 2-3 kat. Bunları hedef olarak değil, kendi kohort verinle sınanacak varsayım olarak kullan.

---

## Yayın kontrol listesi

### Yayından önce
- [ ] Program hedefini ve başarı metriklerini tanımla
- [ ] Teşvik yapısını ve ödeme yolunu seç
- [ ] Tavsiye aracını kur veya yapılandır
- [ ] Davet edilenin karşılandığı sayfayı hazırla
- [ ] Takip ve atıf kurulumunu yap
- [ ] Sahtecilik kurallarını tanımla
- [ ] Kampanya koşulları sayfasını yaz (ödül, şartlar, başlangıç-bitiş, hakediş, iptal ve iade durumu)
- [ ] Kurgu kurayla veya "en çok davet eden kazanır" sıralamasıyla ödül veriyor mu? Veriyorsa çekiliş izni
- [ ] Davet iletilerini kim gönderiyor? İşletme gönderiyorsa İYS ve KVKK kontrolü
- [ ] Ödülün vergi ve belge tarafını mali müşavirle netleştir
- [ ] Tüm akışı baştan sona test et

### Yayında
- [ ] Mevcut müşterilere duyur (ticari ileti onayı olanlara)
- [ ] Ürün içi davet istemlerini aç
- [ ] Sitede program bilgisini yayımla
- [ ] Destek ekibini bilgilendir

### İlk 30 gün
- [ ] Dönüşüm hunisini incele
- [ ] En çok davet edenleri belirle
- [ ] Geri bildirim topla
- [ ] Sürtünme noktalarını düzelt
- [ ] Henüz davet etmeyenlere hatırlatma gönder (onaylı olanlara)

---

## E-posta ve mesaj akışları

### Program duyurusu (taslak)

```
Konu: [Ürün]'ü önerene [ödül]

Tavsiye programımız açıldı.

[Ürün]'ü bir arkadaşınla paylaş; arkadaşın [ilk sipariş / üyelik] yaptığında
sen [ödül] kazanırsın, o da [onun ödülü].

[Kişiye özel bağlantı]   [WhatsApp'tan gönder]

1. Bağlantını paylaş
2. Arkadaşın [şart]
3. İkiniz de [ödül] kazanırsınız

Şartlar ve süre: [kampanya koşulları sayfası]
```

Hitabı (sen/siz) işletme bilgisi dosyasındaki **Marka sesi → Hitap**'tan al. Ticari iletinin zorunlu unsurları (gönderen kimliği, ret yolu, promosyon şartlarına bağlantı) için `pazarlama:eposta-akislari` ve `pazarlama:sms-ve-whatsapp`.

### Hatırlatma akışı

- 7. gün: Programı hatırlat
- 30. gün: "Bunu işine yarayacak birini tanıyor musun?"
- 60. gün: Başarı hikâyesi + davet istemi
- Dönüm noktasından sonra: "[X]'e ulaştın. Bunu isteyecek başkalarını tanıyor musun?"

Hepsi ticari iletidir; yalnız onaylı alıcılara gider. Akışın kurulumu ve yazımı için `pazarlama:eposta-akislari`, SMS ve WhatsApp için `pazarlama:sms-ve-whatsapp`.

---

## Satış ortaklığı programları

**Komisyon yapıları, çerez süresi, ortak bulma, ortaklara verilecek malzeme, araçlar ve sahtecilik önlemleri:** [references/ortaklik-programlari.md](references/ortaklik-programlari.md)

**Ortaklık ekonomisi, koşul karar tablosu, mutabakat ve ölçüm:** [references/ortaklik-operasyonlari.md](references/ortaklik-operasyonlari.md)

**Ortaklıkta güç yasası (yüksek performanslı ortağın gelecekteki komisyonunu satın alma maddesi, 20/80 kuralı, lansman taktikleri):** [references/viral-mekanizmalar.md](references/viral-mekanizmalar.md)

---

## Yorum programları

Yorumlar, müşterinin markayı savunmasının diğer yarısıdır. Yorum isteme programları, yorumlara cevap verme, itibar sınıflandırması ve izinli referans (testimonial) kullanımı için [references/yorum-programlari.md](references/yorum-programlari.md). Türkiye'de yaygın platformlar: Google Yorumları, pazaryeri ürün yorumları, App Store ve Google Play, Şikayetvar; global B2B yazılımda G2, Capterra, Trustpilot. Platform kuralları farklıdır; teşvik veya otomasyon önermeden önce [references/yorum-platformu-kurallari.md](references/yorum-platformu-kurallari.md) dosyasına bak.

---

## Göreve özel sorular

1. Program türü ne (tavsiye, satış ortaklığı, ikisi)?
2. Müşteri LTV'si ve bugünkü CAC ne?
3. Var olan bir program mı, sıfırdan mı?
4. Hangi araçlar ve ödeme altyapısı düşünülüyor?
5. Ödül ve komisyon bütçesi ne; ödül hangi yolla (kredi, puan, hediye çeki, havale/EFT) verilecek?
6. Ürün kendiliğinden paylaşılıyor mu?
7. Davetler kullanıcının kendi telefonundan mı gidecek, işletmenin sisteminden mi?

---

## Araçlar

Uygulama için orijinalin [araç kaydı](https://github.com/coreyhaines31/marketingskills/blob/main/tools/REGISTRY.md) (İngilizce). Tavsiye programları için öne çıkanlar (orijinal pakete göre):

| Araç | Uygun olduğu yer | Belge |
|---|---|---|
| **Rewardful** | Stripe'a bağlı satış ortaklığı programları (iyzico veya PayTR kullananlar için bkz. Türkiye notu) | [rewardful.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/rewardful.md) (İngilizce) |
| **Tolt** | SaaS satış ortaklığı programları | [tolt.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/tolt.md) (İngilizce) |
| **Mention Me** | Kurumsal tavsiye programları | [mention-me.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/mention-me.md) (İngilizce) |
| **Dub.co** | Bağlantı takibi ve atıf | [dub-co.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/dub-co.md) (İngilizce) |
| **Introw** | Kademeli kanal ortağı programları, fırsat kaydı | [introw.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/introw.md) (İngilizce) |
| **PartnerStack** | Kurumsal ortak ve satış ortaklığı programları | [partnerstack.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/partnerstack.md) (İngilizce) |

**Türkiye notu:** Stripe'ın desteklenen ülkeler listesinde ([stripe.com/global](https://stripe.com/global), 2026-11-30'da bakıldı) Türkiye yok; iyzico veya PayTR kullanan bir işletmede Stripe'a bağlı araçlar doğrudan çalışmaz, ancak yurt dışında Stripe hesabı olan işletmeler için anlamlıdır. Türkiye'deki işletme için seçenekler: e-ticaret altyapısının kendi tavsiye/kupon özelliği veya uygulaması, ödeme sisteminden bağımsız çalışan bağlantı takip araçları, yerel ortaklık ağları ve basit bir başlangıç için kupon kodu + tablo. Her aracın senin ödeme ve e-ticaret altyapınla entegrasyonunu, verinin nerede işlendiğini (yurt dışı aktarım, bkz. `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`) ve Türkçe desteğini kendi resmî belgesinden kontrol et. Türkiye'deki ödeme, e-ticaret ve yorum servisleri: `tools/TURKIYE.md` ("Ödeme ve abonelik", "E-ticaret altyapısı", "Yorum ve itibar" bölümleri).

---

## İlgili skill'ler

| Ne zaman devredilir | Skill |
|---|---|
| Ödülü veya teklifi tasarlamak (indirim, hediye, ücretsiz ay, paket) | `pazarlama:teklif-tasarimi` |
| İndirim ve fiyat hesabı, paket fiyatı | `pazarlama:fiyatlandirma` |
| Davet ve hatırlatma e-postaları | `pazarlama:eposta-akislari` |
| SMS ve WhatsApp davetleri | `pazarlama:sms-ve-whatsapp` |
| Aha anını ve dönüm noktalarını bulmak | `pazarlama:ilk-kullanim` |
| Davet edilenin karşılandığı sayfa | `pazarlama:donusum-optimizasyonu` |
| Tavsiye motivasyonu, ödül sunumu (100 kuralı) | `pazarlama:pazarlama-psikolojisi` |
| Davet olaylarını ölçmek, UTM | `pazarlama:analitik`, `pazarlama:donusum-takibi` |
| Atıf ve artımsallık | `pazarlama:atif-modeli` |
| Etkileyicilerle iş birliği | `pazarlama:etkileyici-pazarlama` |
| İki markanın ortak kampanyası | `pazarlama:ortak-pazarlama` |
| Programı lansmanla duyurmak | `pazarlama:lansman` |
| Tavsiye edenin ayrılmasını önlemek, geri kazanım | `pazarlama:abone-kaybi` |
| Yorum temalarını analiz etmek | `pazarlama:musteri-arastirmasi` |
| İYS, KVKK, çekiliş, reklam etiketi, yorum kuralları | `pazarlama:pazarlama-mevzuati` |

## Uyarlama notları

Evrensel bölümler (başlamadan önce, virallik tanısı, tavsiye ve ortaklık karşılaştırması, döngü ve adımlar, iyileştirme, A/B testleri, sorun tablosu, ölçüm, yayın kontrol listesi, e-posta akışları, ortaklık ve yorum programlarına yönlendirme, göreve özel sorular, araçlar, ilgili skill'ler) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu; LTV, CAC, affiliate, referral terimleri ilk geçtiği yerde açıklandı; paylaşım sıralamasına WhatsApp paylaşımı ve "tavsiye eden kendi telefonundan gönderir" ayrımı eklendi; "büyük sayıyı öne koy" örneği orijinalde kendi kuralıyla çeliştiği için (25 dolarlık üründe "%40" yerine "10 dolar") `pazarlama-psikolojisi`'ndeki 100 kuralıyla uyumlu TL örneğine çevrildi; yeni bölümler: "Ödülün nasıl ödeneceğini seç" (havale/EFT, hediye çeki, puan/cüzdan, kredi; ücret yazılmadı) ve "Türkiye'de mevzuat dokunan noktalar" (davet iletisinin göndereni ve İYS/KVKK, kura ile ödül ve çekiliş izni, kampanya koşulları, ortak ve etkileyici etiketi, vergi ve belge için mali müşavir, çok katmanlı ödül, nakde çevrilebilir bakiye, kişisel veri; madde numarası, süre, oran yazılmadı); "tipik bulgular" orijinal pakete göre işaretlendi; e-posta taslağı Türkçe yazıldı ve hatırlatmaların ticari ileti olduğu eklendi; araç tablosu korundu ve "(İngilizce)" işaretlendi, Stripe satırı tablodan çıkarılıp iyzico/PayTR kullananlar için Türkiye notuna (stripe.com/global, 2026-11-30) taşındı; yeni `turkiye-uygulamasi.md` eklendi; referanslar Türkçe adlarla uyarlandı (`viral-mechanisms.md` → `viral-mekanizmalar.md`, `program-examples.md` → `program-ornekleri.md`, `affiliate-programs.md` → `ortaklik-programlari.md`, `affiliate-operations.md` → `ortaklik-operasyonlari.md`, `review-programs.md` → `yorum-programlari.md`, `review-program-operations.md` → `yorum-programi-operasyonlari.md`, `review-platform-rules.md` → `yorum-platformu-kurallari.md`: Google, Trustpilot (yeni resmî adres) ve G2 kuralları 2026-11-30'da resmî sayfalardan doğrulandı, Capterra orijinal pakete göre; Türkiye yorum kuralları ve ABD bölümü "Yurt dışına satış yapıyorsan" altına alındı; ortaklık dosyalarında oranlar "orijinal pakete göre" işaretlendi, dolar tutarları çıkarıldı, örnek hesaplar kurgusal TL rakamlarla yeniden yapıldı, yerel ağ örneği yalnız resmî sitesinden doğrulanan ReklamAction ile sınırlandı); `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — referrals v2.2.7 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
