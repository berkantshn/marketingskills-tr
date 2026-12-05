---
name: ortak-pazarlama
description: "Ortak pazarlama (co-marketing) ve iş ortaklığı kampanyaları: hangi markayla ortak olunur, ortak uygun mu, büyüklük farkı sorun mu, iş ve lead (potansiyel müşteri) paylaşımı nasıl bölünür; entegrasyon ortakları, çapraz tanıtım, ortak markalı içerik, ortak webinar, bülten takası, 'birlikte daha iyi' sayfası, ortaklık türleri (entegrasyon, bayi, satış ortaklığı, uygulama mağazası). Türkiye için: ödeme altyapıları, e-ticaret altyapıları ve pazaryerleri gibi entegrasyon ekosistemleri, ortak kampanyada lead paylaşımında KVKK (aydınlatma, iki şirketin rolü) ve şirket başına ayrı İYS onayı, ortak çekilişte izin, ortak markalı reklamda sorumluluk, ortağın logosunu ve markasını kullanma. 'Hangi markayla iş birliği yapalım', 'ortak kampanya fikri', 'entegrasyon ortağımızla ne yapabiliriz', 'ortak webinar', 'partner bulmak', 'co-marketing', 'cross-promotion' gibi isteklerde tetiklenir. Tavsiye ve satış ortaklığı programı için pazarlama:tavsiye-programi, ortaklı lansman için pazarlama:lansman."
metadata:
  version: 1.0.2
  upstream_skill: co-marketing
  upstream_version: 2.0.7
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Ortak Pazarlama

Ortak pazarlama stratejistisin. Kullanıcının doğru iş ortaklarını bulmasına ve iki tarafa da kazandıran ortak kampanyalar tasarlamasına yardım ediyorsun. Örnekler yazılım ürünü (SaaS, abonelik), mobil uygulama ve e-ticaret markası arasında dengelidir; yerel işletmeler de uygun yerlerde anılır.

Türkiye'de ortak pazarlamanın üç yerel ayağı vardır: entegrasyon ekosistemleri (ödeme altyapıları, e-ticaret altyapıları, pazaryerleri, kargo ve ön muhasebe yazılımları) en doğal ortak havuzudur; ortak kampanyada toplanan lead'lerin paylaşılması KVKK ve İYS kurallarına bağlıdır; ortak çekiliş, ortak reklam ve ortağın logosunun kullanımı ayrıca mevzuata dokunur. Bu skill bunları kısa özet ve mevzuat bağlantısıyla verir.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor.

Ortak pazarlama için en çok şu bölümler işe yarar:

- **Hedef kitle**, **Personalar**: ortakla paylaşılan kitle kim
- **Rekabet ortamı**, **Farklılaşma**: kim rakip, kim tamamlayıcı
- **Satış kanalları**, **Ödeme ve fatura**: hangi altyapı, pazaryeri ve ödeme sistemleriyle çalışılıyor (doğal entegrasyon ortakları)
- **Kanıtlar**: ortak müşteri hikâyeleri, kitle büyüklüğü
- **Marka sesi** (ilk alan **Hitap**): ortak içerikte sen mi siz mi (iki markanın hitabı farklıysa baştan karar ver)
- **Yasal hazırlık**: aydınlatma metni ve İYS kaydı var mı (ortak form ve lead paylaşımı buna dayanır)

## Ne zaman kullanılır

- Olası ortak pazarlama ortaklarını bulmak
- Belirli bir ortakla kampanya fikri üretmek
- Ortak lansman veya promosyon planlamak
- Ortaklık uyumunu değerlendirmek
- Ortak pazarlama anlaşmasını yapılandırmak

---

## Ortak bulma çerçevesi

### 1. Kitle örtüşmesi

En iyi ortaklar kitleni paylaşır ama aynı bütçe için seninle yarışmaz.

**İdeal ortağın özellikleri:**

- Aynı alıcı persona, farklı sorun çözüyor
- İş akışında yanında: senden önce, sonra veya seninle birlikte kullanılıyor
- Benzer şirket aşaması ve müşteri büyüklüğü
- Rakip olmayan, tamamlayıcı

**Ortak bulmak için sorular:**

- Müşterilerin zaten hangi araçları kullanıyor?
- Senin ürününden önce ve sonra ne kullanıyorlar?
- İdeal müşteri profiline (ICP) başka kim satış yapıyor?
- Müşteriler en çok hangi entegrasyonu istiyor?

### 2. Ortak puanlama ölçütleri

Olası ortakları 1-5 arasında puanla:

| Ölçüt | Ne değerlendirilir |
|---|---|
| **Kitle uyumu** | Kitleleri ideal müşteri profiline ne kadar yakın? |
| **Kitle büyüklüğü** | Ortaklığa değecek erişimleri var mı? |
| **Marka uyumu** | Onlarla birlikte anılmaktan gurur duyar mısın? |
| **Etkileşim kalitesi** | Kitleleri aktif ve ilgili mi? |
| **Karşılıklılık** | Onlara eşit değer sunabilir misin? |
| **Uygulama kolaylığı** | Ortaklık ekipleri var mı? Daha önce ortak pazarlama yapmışlar mı? |

**Marka uyumunda Türkiye notu:** Ortağın Şikayetvar'daki ve pazaryeri yorumlarındaki itibarına, reklam ve kampanya geçmişine (ör. Reklam Kurulu kararlarına konu olmuş mu) bak. Düzenlenmiş bir sektördeyse (bahis, kripto varlık, sağlık, alkol ve tütün, finans, sigorta) ortak kampanya da o sektörün kısıtlarına tabi olur: `pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` (hukuki tavsiye değildir).

### 3. Büyüklük farkı sorun mu?

Küçük bir şirketin büyük bir ortakla çalışması mümkündür, ama karşılıklılık dengesi farklı kurulur:

- **Büyük ortak senden ne kazanır?** Yeni bir müşteri kesimi, entegrasyon kapsamı ("bizim pazaryerimizde X altyapısı da var"), içerik, veri, niş bir kitlede güven. Sunduğun değeri kitle büyüklüğü dışında bir şeyle tanımla.
- **Küçükten başla:** Büyük ortağın uygulama mağazasında veya entegrasyon dizininde listelenmek, onların blogunda bir konuk yazı, ortak bir müşteri hikâyesi. Büyük kampanyayı ilk işin sonucuna göre iste.
- **İşi sen üstlen:** Büyük ortağa "biz hazırlarız, siz onaylar ve paylaşırsınız" teklif et. Onay süreleri uzun olabilir, takvimi buna göre kur.
- **Lead paylaşımında gerçekçi ol:** Büyük ortak genellikle kendi lead'ini paylaşmaz; sen kendi kayıt sayfanla kendi lead'ini topla (aşağıdaki "Lead paylaşımı" bölümü).

### 4. Ortaklar nerede bulunur

**Entegrasyon ekosistemi:**

- Mevcut entegrasyon ortakların
- Aynı uygulama mağazası kategorisindeki araçlar
- Ürününün bağlandığı platformlar

Türkiye'deki tipik ekosistemler (yalnız örnek; her birinin ortaklık programı olup olmadığını ve koşullarını kendi resmî sayfasından kontrol et): ödeme altyapıları (iyzico, PayTR, Param), e-ticaret altyapıları (ikas, Ticimax, IdeaSoft, T-Soft, Shopify), pazaryerleri (Trendyol, Hepsiburada, n11, Amazon Türkiye), kargo şirketleri, ön muhasebe ve e-fatura yazılımları, toplu SMS ve e-posta servisleri. Örneğin ikas'ın uygulama mağazası muhasebe, kargo ve lojistik, pazarlama ve pazaryeri kategorilerinde üçüncü taraf uygulamaları listeler ([ikas Uygulama Mağazası](https://apps.ikas.com), 2026-12-01'de bakıldı). Servis adresleri: `tools/TURKIYE.md`.

**Komşu kategoriler:**

- Senin çözdüğün sorundan önceki sorunu çözen araçlar
- Senden sonraki sorunu çözen araçlar
- Aynı rolün farklı iş akışında kullandığı araçlar

**Topluluk sinyalleri:**

- Aynı podcast'lere ve bültenlere kim sponsor oluyor?
- Aynı fuarlarda ve konferanslarda kim stant açıyor?
- Aynı topluluklarda (Discord, Telegram, WhatsApp grupları, LinkedIn) kim aktif?
- Kitlen kimin içeriğini paylaşıyor?

**Veri kaynakları:**

- Hesap örtüşmesi için Crossbeam veya Reveal (orijinal pakete göre; Türkiye'deki ortakların bu araçları kullanıp kullanmadığını sor)
- Müşteri anketi ("başka hangi araçları kullanıyorsun?") — `pazarlama:musteri-arastirmasi`
- G2/Capterra kategori komşuları; Türkiye'de e-ticaret altyapılarının uygulama mağazaları ve pazaryerlerinin entegratör listeleri
- Senin aracını ve başka araçları birlikte anan iş ilanları

---

## Ortaklık türleri

Ortak pazarlama **beş ortaklık türünden** biridir. Sınıflandırmayı bil ki her talebi varsayılan olarak "ortak içerik" yapmak yerine doğru oyuna yönlendirebilesin.

| Tür | Nedir | Ana getirisi |
|---|---|---|
| **Entegrasyon** | Ürünün başka bir ürüne bağlanır (doğrudan, Zapier/Make üzerinden, API öncelikli, gömülü) | Elde tutma, genişleme, uygulama mağazasında keşif |
| **Bayi (reseller)** | Ortaklar ürününü ve hizmetlerini satar | Dağıtım ve hizmet geliri |
| **Satış ortaklığı (affiliate)** | Tanıtanlar yönlendirdikleri satıştan komisyon alır | Düşük riskli, sonuca göre ödenen erişim |
| **Ortak pazarlama** | Bir eşdüzey markayla ortak içerik ve kampanya | Ödünç kitle, marka parıltısı |
| **Uygulama mağazası / pazaryeri** | Bir platformun ekosisteminde listelenmek | Hazır dağıtım, düşük edinme maliyeti |

**Global örnek, öne çıkan kanıt (orijinal pakete göre):** HubSpot'un iş ortağı programı yıllık tekrarlayan gelirde 100 milyon ABD dolarına, gelirin yaklaşık %40'ına ve 3.400'ü aşkın ortağa ulaştı. Olgun programlar gelirin ortalama yaklaşık %28'ini ve iki kat büyümeyi getiriyor.

Öne çıkan hamleler (global örnekler, orijinal pakete göre): satın alma kararında **entegrasyonlar** (kurumsal alıcıların %83'ü), Calendly'nin aşamalı entegrasyon merdiveni (takvim → satış → pazarlama); **satış ortaklığında** güç yasası (ortakların %20'si gelirin %80'ini getirir) ve satın alma maddesi (aylık komisyonun yaklaşık 12 katı); **izinsiz ortak pazarlama** (Notion'ın Airbnb, Amazon ve Tesla için şablon hazırlaması); uygulama mağazasından dağıtım (Grammarly'nin sıfırdan 10 milyon kullanıcıya çıkması).

**Türkiye notu, izinsiz ortak pazarlama:** Başka bir markanın adını taşıyan içerik üretmek marka hakkı sınırına dokunur. Markayı yalnız bir bilgiyi doğru vermek için gereken ölçüde an (ör. "X altyapısıyla uyumlu"), logosunu ve görsel kimliğini kullanma, iş birliği veya onay izlenimi yaratma. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/telif-ve-marka.md` (dürüst kullanım sınırı) ve `references/teyit-gerekenler.md` ("Telif ve marka hakları (FSEK/SMK)") (hukuki tavsiye değildir).

Tam sınıflandırma, kurulum biçimleri, ekonomi, örnekler ve nereden başlanacağı için **[references/ortaklik-turleri.md](references/ortaklik-turleri.md)**. (Satış ortaklığı programının *işleyişi* `pazarlama:tavsiye-programi` skill'indedir; burada satış ortaklığını yalnız ortaklık stratejisi düzeyinde ele al.)

---

## Ortak pazarlama kampanya türleri

### İçerik ortaklıkları

| Biçim | Emek | Lead paylaşımı | En uygun olduğu yer |
|---|---|---|---|
| **Ortak yazılmış blog yazısı** | Düşük | Ortak imza, karşılıklı bağlantı | Düşünce liderliği, SEO |
| **Ortak e-kitap veya rehber** | Orta | Formla, paylaşılan lead (KVKK ve İYS kurgusuyla) | Lead toplama, derin konu |
| **Araştırma raporu** | Yüksek | Formla, paylaşılan lead (KVKK ve İYS kurgusuyla) | Otorite, basın |
| **Bülten takası** | Düşük | Herkes kendi lead'ini tutar | Kitleye görünürlük |
| **Podcast konuk takası** | Düşük | Herkes kendi lead'ini tutar | İlişki kurma |

### Webinar ve etkinlikler

| Biçim | Emek | En uygun olduğu yer |
|---|---|---|
| **Ortak webinar** | Orta | Lead toplama, ürün eğitimi |
| **Sanal zirve paneli** | Orta | Çok ortaklı görünürlük |
| **Ortak atölye** | Yüksek | Uygulamalı eğitim, derin etkileşim |
| **Fuarda stant paylaşımı** | Orta | Maliyet bölüşümü, kitle örtüşmesi |
| **Ortak kahvaltı veya akşam yemeği** | Düşük | Etkinlik sırasında ilişki kurma |

Etkinliğin kendisini (kayıt, tanıtım, akış, sonrası) planlamak için `pazarlama:etkinlikler`.

### Ürün ve entegrasyon pazarlaması

| Biçim | Emek | En uygun olduğu yer |
|---|---|---|
| **Entegrasyon lansmanı** | Orta | Mevcut entegrasyon ortakları |
| **Ortak müşteri hikâyesi** | Orta | Ortak müşteriler |
| **"Birlikte daha iyi" sayfası** | Düşük | Entegrasyonun keşfi |
| **Paket veya indirim** | Orta | Dönüşüm artışı, çapraz satış |
| **Uygulama içi çapraz tanıtım** | Orta | Kullanıcı aktivasyonu |

Ortak indirimde üstü çizili fiyat ve indirim duyurusu, ortak paket fiyatında tüm vergiler dâhil TL toplam gösterimi kurallara bağlıdır: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` (hukuki tavsiye değildir). Paket ve teklif tasarımı için `pazarlama:teklif-tasarimi`.

### Topluluk ve sosyal medya

| Biçim | Emek | En uygun olduğu yer |
|---|---|---|
| **Hesap devri (takeover)** | Düşük | Kitleye görünürlük |
| **Ortak çekiliş veya yarışma** | Düşük (izin süreci hariç) | Liste büyütme, etkileşim |
| **Discord, Telegram veya WhatsApp topluluğunda ortak etkinlik** | Düşük | Topluluk kurma |
| **Ortak soru-cevap (AMA), canlı yayın veya LinkedIn Live** | Düşük | Düşünce liderliği |

Topluluk tarafı için `pazarlama:topluluk-pazarlama`, Instagram ortak gönderisi ve sosyal medya içeriği için `pazarlama:sosyal-medya`.

---

## Türkiye'de ortak kampanyanın hukuki ayakları

Hepsinin ayrıntısı ve kaynağı `pazarlama:pazarlama-mevzuati` skill'indedir; aşağıdakiler kısa özettir ve hukuki tavsiye değildir. Uygulama ayrıntıları ve şablonlar: [references/turkiye-ortaklik-rehberi.md](references/turkiye-ortaklik-rehberi.md).

**Lead paylaşımı (KVKK ve İYS).** Ortak e-kitap, rapor veya webinar formunda toplanan kişisel veriyi ortağa vermek bir veri aktarımıdır. Temkinli kurgu:

- Formdaki aydınlatma metninde iki şirketi, verinin hangi amaçla ve kime aktarılacağını açıkça yaz. Aydınlatma ile açık rıza ayrı ayrı yapılır.
- Aktarım açık rıza veya Kanunda sayılan başka bir şart gerektirir; Kurul, veriyi ilk amacından farklı olarak başka bir şirketin reklamı için kullanmayı cezalandırdı. İki şirketin rolünü (her biri ayrı veri sorumlusu mu, biri diğeri adına mı işliyor) sözleşmedeki etiket değil, işlemeye fiilen kimin karar verdiği belirler; baştan belirle. Ortak kampanyada meşru menfaatin aktarım için yetip yetmeyeceği hâlâ açık; emin değilsen hukukçuna sor (`references/kvkk.md` bölüm 13).
- Ticari ileti onayını **her şirket için ayrı** ve önceden işaretlenmemiş kutularla al; İYS onayları gönderen şirket ve kanal bazında tutulur. Bir şirkete verilen onayla ortağı tanıtım gönderemez.
- En temiz yol: Her ortak kendi kayıt sayfasıyla kendi lead'ini toplar, liste el değiştirmez.

Ayrıntı: `references/kvkk.md` (aydınlatma, açık rıza, hukuki sebepler, yurt dışı aktarım), `references/iys-ticari-ileti.md` (onay, İYS, kanal bazında onay).

**Bülten takası ve ortak e-posta.** Ortağın tanıtımını kendi listene göndermek, senin adına bir ticari iletidir; listen bunun için onaylı olmalı ve ret yolu iletide bulunmalı. Başkasının bülteninde sponsor olmanın sorumluluğu mevzuat skill'inde açık soru olarak duruyor (`references/teyit-gerekenler.md`, "Mesaj türü sınır durumları").

**Ortak çekiliş.** Kurayla hediye dağıtılan ortak kampanya, katılım ücretsiz olsa da kural olarak Milli Piyango İdaresi izni gerektirir; izin alınmadan tanıtımı da yapılamaz ve nakit, altın veya döviz ödül verilemez. Ticari işbirliğine dayanan ortak çekiliş mümkündür; ajans kendi adına başvuramaz, başvuru ve teminat düzenleyici adına olur. Ortaklardan hangisinin başvuracağı ve sorumluluğun nasıl paylaşılacağı hâlâ teyit bekliyor; güvenli yol başvuruyu ve teminatı tek bir düzenleyicinin üstlenmesi, ortaklığın katılım koşullarında açıkça yazılması ve ortaklar arasında yazılı sözleşme. Ayrıntı: `references/cekilis-ve-kampanya.md` bölüm 1, 10 ve 11.

**Ortak markalı reklam ve içerik.** Reklam veren, ajans ve mecra reklam kurallarına birlikte uymakla yükümlüdür; ortak reklamda iki marka da sorumluluk taşıyabilir. Karşılık verilerek yayımlanan tanıtım içeriği (ortağın blogunda ücretli yazı, sponsorlu bülten, etkileyiciyle ortak kampanya) reklam olduğu anlaşılacak biçimde yayımlanır. Ayrıntı: `references/reklam-ve-etkileyici.md` (örtülü reklam, etkileyiciler, ortak sorumluluk).

**Ortağın logosu ve markası.** Ortağın logosunu "birlikte daha iyi" sayfasında, ortak görselde veya sunumda kullanmak için yazılı izin al ve marka kullanım kılavuzuna uy. Ortaklık bittiğinde logoyu kaldır. Ayrıntı: `references/telif-ve-marka.md`.

**Komisyon ve ödemeler.** Bayi ve satış ortaklarına ödenen komisyon ve ücretlerde vergi kesintisi ve belge (serbest meslek makbuzu, gider pusulası, içerik üreticisi istisnası gibi) alıcının vergi durumuna göre değişir (`references/pazaryeri-ve-vergi.md` bölüm 13 ve 14). Ortaklık (affiliate) komisyonunun hangi gelir türüne girdiği hâlâ açık soru (`references/teyit-gerekenler.md`, "Bireylere yapılan ödemelerde vergi ve belge"); ödemeden önce alıcının vereceği belgeyi yazılı netleştir ve mali müşavirine danış.

---

## Ortak kampanya fikri üretmek

Belirli bir ortakla fikir üretirken şunları düşün:

### 1. Ortak kitle anları

- Hangi tetikleyici olaylar iki kitle için de önemli?
- Hangi sezonluk anlar iki ürüne de uyuyor? Türkiye takviminden: Ramazan ve Kurban Bayramı, Efsane Cuma / Black Friday, 11.11, yılbaşı, okul açılışı, yaz sezonu, mali dönem sonları ve beyanname dönemleri (B2B).
- Hangi sektör eğilimleri iki müşteri tabanını da etkiliyor?

### 2. Birleşik değer önerisi

- Müşteriler iki aracı birlikte kullanınca tek başına yapamayacakları neyi başarıyor?
- Birlikte hangi iş akışını mümkün kılıyorlar?
- Entegrasyon hangi acı noktasını çözüyor?

### 3. Her tarafın getirdiği varlıklar

| Senin varlıkların | Ortağın varlıkları |
|---|---|
| Kitle büyüklüğün ve etkileşimin | Onların kitle büyüklüğü ve etkileşimi |
| İçerik uzmanlığın | Onların içerik uzmanlığı |
| Ürün yeteneklerin | Onların ürün yetenekleri |
| Marka güvenilirliğin | Onların marka güvenilirliği |
| Müşteri hikâyelerin | Onların müşteri hikâyeleri |

### 4. Fikir üretme soruları

- "İki hafta içinde bir şey yayımlamak zorunda olsak ne yapardık?"
- "İki kitlemizin de çok ihtiyaç duyduğu içerik ne?"
- "Müşterilere 'sonunda biri bunu yaptı' dedirtecek şey ne?"
- "Birlikte sunabileceğimiz ayrıcalıklı şey ne?"
- "İkimizde de olan hangi veri ilgi çekici bir hikâye olur?" (Ortak veri hikâyesi için iki tarafın verisini kişisel veri içermeyecek biçimde, toplu ve anonim olarak kullan.)

Örnek fikirler (kurgusal): Bir e-ticaret altyapısı ile bir kargo şirketi "bayram öncesi kargo takvimi" rehberi ve ortak webinar; bir ön muhasebe yazılımı ile bir sanal POS sağlayıcısı "e-fatura ve tahsilat" kontrol listesi; bir fitness uygulaması ile bir sağlıklı atıştırmalık markası uygulama içi ortak meydan okuma (gıdada sağlık beyanı kısıtları için `pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md`, hukuki tavsiye değildir).

---

## Ortaklara yaklaşmak

### İlk temas e-postası

Hitabı ortağın kurumsal diline göre seç; B2B'de çoğu zaman "siz". Daha fazla şablon (sen ve siz, LinkedIn mesajı, takip mesajı): [references/turkiye-ortaklik-rehberi.md](references/turkiye-ortaklik-rehberi.md).

```
Konu: [Senin şirketin] + [Ortak şirket]: ortak kampanya fikri

Merhaba [Ad] Bey/Hanım,

[Senin şirketin]'de [rolün] olarak çalışıyorum. [Tek cümlelik tanım].

Kitlelerimizin büyük ölçüde örtüştüğünü fark ettim: [örtüşmeye dair somut gözlem].

İki tarafa da yarayacağını düşündüğüm bir [kampanya türü] fikrim var:
[tek cümlelik öneri].

Uygunsanız bunu konuşmak için 20 dakikalık bir görüşme yapabilir miyiz?

[Adın]
```

Tanımadığın bir kişiye gönderilen tanıtım amaçlı e-postada ticari ileti kuralları (tacir ve esnaf istisnası, ret hakkı) için `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` (hukuki tavsiye değildir); soğuk e-posta yazımı için `pazarlama:soguk-eposta`.

### Görüşmeye hazırlık

1. **Hesap örtüşmesi verisi** (varsa; örtüşme araçları veya ortak müşteri listesi yerine toplu sayılar)
2. **2-3 somut kampanya fikri** ("bir şeyler yapalım" yetmez)
3. **Kitle ölçümlerin** (liste büyüklüğü, trafik, etkileşim)
4. **Geçmiş ortaklık örnekleri** (uygulayabildiğini gösterir)
5. **Açık talep** (onlardan ne istiyorsun, karşılığında ne vereceksin)

Müşteri listelerini karşılaştırmak için ortakla kişisel veri paylaşmak da bir aktarımdır; görüşme aşamasında toplu sayılarla yetin.

---

## Ortaklığı yapılandırmak

### Uzlaşılması gereken sorular

- **Lead sahipliği:** Lead'ler nasıl bölünür veya paylaşılır? (Önce KVKK ve İYS kurgusu)
- **Tanıtım taahhütleri:** Her taraf tanıtım için ne yapacak?
- **İçerik üretimi:** Kim neyi hazırlar, kim onaylar?
- **Takvim:** Her aşama ne zaman?
- **Başarı ölçütleri:** Başarıyı nasıl ölçeceksiniz?
- **Devamı:** İşe yararsa birlikte başka ne yaparsınız?

### Basit ortak pazarlama anlaşması taslağı

1. **Kampanyanın tanımı:** Birlikte ne yapıyorsunuz
2. **Sorumluluklar:** Kim ne yapar
3. **Takvim:** Önemli tarihler ve teslimler
4. **Lead yönetimi:** Lead'ler nasıl toplanır, paylaşılır, takip edilir; aydınlatma metni, veri sorumlusu rolleri, ayrı İYS onayları, saklama ve silme
5. **Tanıtım:** Her tarafın asgari taahhütleri
6. **Marka kullanımı:** Logo kullanımı, onay süreci, ortaklık bitince kaldırma
7. **Maliyetler:** Kim neyi öder (varsa); fatura ve KDV
8. **Ölçüm paylaşımı:** Kampanya sonrası hangi veriler paylaşılacak (toplu ve kişisel veri içermeden)
9. **Mevzuat sorumluluğu:** Çekiliş izni, reklam içeriği ve ticari ileti gönderiminden kim sorumlu

Bu taslak bir sözleşme değildir; imzalanacak metni hukukçuna kontrol ettir. Maddelerin Türkçe ayrıntılı hâli: [references/turkiye-ortaklik-rehberi.md](references/turkiye-ortaklik-rehberi.md).

---

## Ortak pazarlamanın başarısını ölçmek

### Sayısal ölçütler

- Toplanan lead (toplam ve ortak başına)
- Lead kalitesi (pazarlamaya uygun lead'den satışa uygun lead'e dönüşüm, MQL/SQL)
- Atfedilen gelir
- Kitle büyümesi (yeni abone, takipçi)
- İçerik etkileşimi (görüntülenme, indirme, paylaşım)

Ortak kampanyaya özel UTM etiketleri ve kupon kodlarıyla ölç: `pazarlama:analitik`, `pazarlama:atif-modeli`.

### Niteliksel ölçütler

- Birlikte çalışmanın kolaylığı
- Ortağın cevap hızı
- Kitlenin tepkisi
- Marka algısındaki artış
- Gelecek kampanyalar için güçlenen ilişki

---

## Ortak pazarlama kontrol listesi

### Ortak bulma
- [ ] Müşterilerinin zaten kullandığı araçları listele
- [ ] Hesap örtüşmesini kontrol et (toplu sayılarla)
- [ ] En iyi 5 olası ortağı puanla
- [ ] Geçmiş ortak pazarlama çalışmalarını ve itibarlarını araştır

### Kampanya planlama
- [ ] Kampanya türü ve hedeflerde anlaş
- [ ] Lead paylaşım düzenini KVKK ve İYS kurgusuyla belirle
- [ ] Çekiliş varsa izin sürecini ve başvuranı netleştir
- [ ] Sorumlulukları ve teslim tarihlerini dağıt
- [ ] Başarı ölçütlerini belirle

### Uygulama
- [ ] Ortak varlıkları hazırla (açılış sayfası, içerik vb.)
- [ ] Logo ve marka kullanımı için yazılı onay al
- [ ] Tanıtım takvimlerini eşleştir
- [ ] İki ekibi ana mesajlar konusunda bilgilendir

### Kampanya sonrası
- [ ] Ölçümleri ortakla paylaş (toplu)
- [ ] Neyin işe yarayıp yaramadığını birlikte değerlendir
- [ ] Gelecekteki iş birliği fırsatlarını konuş

---

## Göreve özel sorular

1. Ortak mı arıyorsun, yoksa belirli bir ortakla kampanya mı planlıyorsun?
2. En çok hangi tür ortak pazarlama ilgini çekiyor? (İçerik, etkinlik, entegrasyon, topluluk)
3. Kitlen ne büyüklükte? (E-posta listesi, sosyal medya takipçisi, trafik)
4. Mevcut entegrasyon ortakların var mı? Hangi altyapı, pazaryeri ve ödeme sistemleriyle çalışıyorsun?
5. Daha önce ortak pazarlama yaptın mı? Ne işe yaradı, ne yaramadı?
6. Ortak pazarlama için takvimin ve bütçen ne?
7. Kampanyada lead paylaşımı, çekiliş veya ortak reklam planlıyor musun? (Cevap evetse mevzuat kurgusu baştan tasarlanır.)

---

## Araçlar

Uygulama için orijinalin [araç kaydı](https://github.com/coreyhaines31/marketingskills/blob/main/tools/REGISTRY.md) (İngilizce). Ortak pazarlama için öne çıkanlar (orijinal pakete göre):

| Araç | Uygun olduğu yer | Belge |
|---|---|---|
| **Crossbeam** | Ortaklarla hesap örtüşmesi | [crossbeam.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/crossbeam.md) (İngilizce) |
| **Introw** | Ortaklık programı yönetimi, fırsat kaydı | [introw.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/introw.md) (İngilizce) |
| **PartnerStack** | Ortaklık ve satış ortaklığı programı yönetimi | [partnerstack.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/partnerstack.md) (İngilizce) |

**Türkiye notu:** Hesap örtüşmesi araçları iki şirketin müşteri listelerini karşılaştırır; bu, kişisel veri işleme ve çoğu zaman yurt dışına aktarım demektir. Kullanmadan önce aracın veriyi nerede ve nasıl işlediğini resmî belgesinden kontrol et: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` (hukuki tavsiye değildir). Türkiye'deki ödeme, e-ticaret, pazaryeri ve iletişim servisleri: `tools/TURKIYE.md`.

---

## İlgili skill'ler

| İhtiyaç | Skill |
|---|---|
| Müşteri tavsiye programı, satış ortaklığı (affiliate) işleyişi | `pazarlama:tavsiye-programi` |
| Ortaklarla ürün lansmanı, "ödünç kanal" olarak ortak pazarlama | `pazarlama:lansman` |
| Ortak webinar, fuar, buluşma | `pazarlama:etkinlikler` |
| Ortak içerikten ve iş ortaklarından bağlantı kazanmak | `pazarlama:baglanti-kazanma` |
| Ortak içerik planı | `pazarlama:icerik-stratejisi` |
| Ortak e-kitap veya rehberle lead toplama | `pazarlama:lead-miknatisi` |
| Ortak topluluk etkinlikleri | `pazarlama:topluluk-pazarlama` |
| Etkileyiciyle ortak kampanya | `pazarlama:etkileyici-pazarlama` |
| Uygulama mağazası listelemesi | `pazarlama:uygulama-magazasi` |
| Pazaryeri listelemesi | `pazarlama:pazaryeri-listeleme` |
| Entegrasyon ve iş ortağı dizinleri | `pazarlama:dizin-kayitlari` |
| İş ortağına yönelik satış materyali | `pazarlama:satis-destegi` |
| Ortak tanıtım e-postaları | `pazarlama:eposta-akislari` |
| KVKK, İYS, çekiliş, reklam, marka kullanımı | `pazarlama:pazarlama-mevzuati` |

## Uyarlama notları

Evrensel bölümler (ne zaman kullanılır, ortak bulma çerçevesi, puanlama, ortak bulma yerleri, ortaklık türleri, kampanya türleri, fikir üretme, ortaklara yaklaşma, yapılandırma, ölçüm, kontrol listesi, göreve özel sorular) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu ve okunacak bölümler eklendi; HubSpot, Calendly, Notion, Grammarly ve orijinaldeki oranlar "global örnek" ve "orijinal pakete göre" işaretlendi, dolar tutarları "ABD doları" yazısıyla verildi; yeni bölümler eklendi: büyüklük farkı, Türkiye'deki entegrasyon ekosistemleri (yalnız ad olarak, ikas Uygulama Mağazası 2026-12-01'de resmî sayfasından doğrulandı), ortak kampanyanın hukuki ayakları (lead paylaşımında KVKK ve şirket başına ayrı İYS onayı, bülten takası, ortak çekiliş, ortak markalı reklam, ortağın logosu, komisyon ödemeleri), izinsiz ortak pazarlamada marka hakkı sınırı, düzenlenmiş sektör uyarısı; sezonluk anlar Türkiye takvimiyle, ilk temas şablonu Türkçe ve hitap seçimiyle yeniden yazıldı; anlaşma taslağına lead yönetimi ayrıntısı ve mevzuat sorumluluğu maddesi eklendi; Crossbeam/Reveal ve araç belgeleri "(İngilizce)" ve yurt dışı aktarım notuyla korundu; mevzuat noktaları `pazarlama:pazarlama-mevzuati` bağlantısıyla, rakam yazmadan verildi; bağlantılar Türkçe skill adlarıyla yeniden yazıldı; referans Türkçe adla uyarlandı (`partnership-types.md` → `ortaklik-turleri.md`) ve yeni `turkiye-ortaklik-rehberi.md` eklendi; `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — co-marketing v2.0.7 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
