# Basın Bülteni

Basın bülteni nasıl yazılır ve nereye gönderilir. Bülten, bir şeyin olduğunu gösteren tarihli ve herkese açık bir kayıttır; bir muhabirin paragraflarını alıp kullanabileceği biçimde yazılır. Tek başına nadiren haber getirir. Hikâyeyi gazetecilere ayrıca öner ([gazeteciye-ulasma.md](gazeteciye-ulasma.md)) ve bülteni onların olguları kontrol edebileceği başvuru metni olarak kullan.

## İçindekiler
- Bülten ne zaman değer
- Yapı (Türkçe bülten biçimi)
- Yazım kuralları
- Dağıtım seçenekleri
- Seçenek seçmek
- Ücretli dağıtımın gerçekte getirdiği
- Zamanlama
- Kontrol listesi

---

## Bülten ne zaman değer

Şu durumlarda yaz:
- Somut bir şey oldu: lansman, büyük sürüm, yatırım turu, satın alma, adı verilebilen bir şirketle iş birliği, üst düzey atama, özgün veri
- Ortakların, yatırımcıların ve yapay zekâ asistanlarının başvurabileceği tarihli bir kayıt istiyorsun ("X ne zaman çıktı?", "turu kim yönetti?")
- Bir gazeteci istedi veya ambargo yürütüyorsun ve resmî metne ihtiyacın var

Şu durumlarda atla:
- Haber küçük bir özellik veya blog yazısı büyüklüğünde bir güncellemeyse. Sürüm notlarına (changelog) yaz.
- Plan "bülteni dağıtıma verip büyük bir yayının aramasını beklemek" ise. Ücretli dağıtım çoğunlukla haber sitelerinde bültenin aynen yayımlanmış kopyalarını üretir; büyük yayınların muhabirleri girişim haberlerini nadiren dağıtım servislerinden alır.
- Halka açık bir şirketin yatırımcıyı etkileyebilecek bir gelişmesiyse. Borsa İstanbul'da işlem gören şirketlerde bu tür gelişmelerin kamuya açıklanması Kamuyu Aydınlatma Platformu (KAP) ve sermaye piyasası kurallarına tabidir; bülten yatırımcı ilişkileri ve hukuk ekibiyle hazırlanır. Özel durum basına duyurulacaksa KAP açıklaması bundan önce veya en geç aynı anda yapılır ve özel durum açıklaması pazarlama amacıyla kullanılamaz; içsel bilgiyi gazeteciye önceden verme. Bu rehber bunun ayrıntısını kapsamaz (`pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 16; ambargo notunun yeterliliği gibi açık noktalar `references/teyit-gerekenler.md` → "Halka açık şirketlerde basın açıklaması ve özel durum açıklaması").

---

## Yapı (Türkçe bülten biçimi)

```
BASIN BÜLTENİ
[Hemen yayımlanabilir]  veya  [Ambargolu: 12 Mart 2027 Salı, 10.00 TSİ'den önce yayımlanmaz]

[Başlık: şirket + ne oldu, 15 kelimenin altında]
[İsteğe bağlı spot: haberi önemli kılan tek olgu]

İSTANBUL, [gün ay yıl] – [Giriş: kim, ne yaptı, ne zaman ve neden önemli;
bir veya iki cümle.]

[2. paragraf: ayrıntı. Ne yapıyor, kimin için, somut rakamlar.]

[3. paragraf: kanıt. Bir müşteri sonucu, veri veya çözdüğü sorun.]

[Şirket]'in kurucusu [Ad Soyad], "[duygu değil, görüş veya gerekçe veren
alıntı]" dedi.

[4. paragraf: erişim. Fiyat (vergiler dâhil, TL), tarih, nereden
alınır, bağlantı.]

[Şirket] hakkında
[İki üç cümle. Her seferinde aynı metin.]

Basın iletişimi
[Ad Soyad]
[E-posta]
[Telefon]
```

Olağan uzunluk 400-600 kelimedir. Ücretli dağıtım servislerinin bir kısmı uzunluğa göre fiyatlar; uzun bülten daha pahalıya gelebilir.

**Türkçe biçim notları:**
- Yer ve tarih satırında il adı büyük harfle yazılır ("İSTANBUL", "İZMİR"); şirket başka bir ildeyse kendi ilini yaz.
- Tarih "12 Mart 2027" biçiminde; saat "10.00" ve "TSİ" (Türkiye saati).
- Alıntı Türkçe haber diliyle: `[Ad Soyad], "..." dedi.` veya `"...," diyen [Ad Soyad] ...`. Alıntıyı gerçekten o kişiye onaylat.
- Fiyat yazıyorsan Türk lirası ve vergiler dâhil toplam fiyatı yaz (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`; hukuki tavsiye değildir).
- Bülteni Türkçe yaz; yurt dışı yayınlara gidecekse ayrı bir İngilizce sürüm hazırla, otomatik çeviriyi kontrol etmeden gönderme.

---

## Yazım kuralları

- **Başlık şirketi ve olayı adlandırır.** "Acme saha servisi uygulamasına çevrim dışı mod ekledi" başlığı "Acme saha servisini yeniden tanımlıyor" başlığından iyidir.
- **Giriş tek başına ayakta durur.** Editör ilk paragraftan sonrasını keserse haber yine orada olmalı.
- **Kaynağıyla birlikte somut rakam.** "Kurulum süresini 40 müşteride 9 günden 2 güne indirdi"; "çok daha hızlı" değil. Bülten kendi sitende tanıtım amaçlı yayımlandığında iddialar reklam kurallarına da girebilir; her rakamın belgesini sakla (`references/reklam-ve-etkileyici.md`).
- **Bir şey söyleyen bir veya iki alıntı.** Bir gerekçe, bir görüş veya bir öngörü. "Duyurmaktan büyük mutluluk duyuyoruz" muhabirin atlayacağı dolgudur.
- **Üçüncü tekil şahıs.** Alıntılar dışında "biz" yok.
- **Önerilerdeki yasaklı sözler burada da yasak:** "devrim niteliğinde", "çığır açan", "oyunun kurallarını değiştiren", "sinerji", "sınıfının en iyisi"; belgen yoksa "ilk", "en büyük", "lider" ([gazeteciye-ulasma.md](gazeteciye-ulasma.md) → yasaklı sözler).
- **Gerçek bir basın iletişim kişisi.** Adı olan ve e-postasına aynı gün dönülen biri.
- **Az bağlantı, sade çapa metni.** Kendi sitene bir ila üç bağlantı; çapa metni marka adı veya adres. Google'ın spam politikaları başka sitelerde dağıtılan makale, konuk yazı veya basın bültenlerindeki optimize çapa metinli bağlantıları bağlantı spam'i olarak sayar (https://developers.google.com/search/docs/essentials/spam-policies). Dağıtım bağlantılarının sıralama değeri aktarmadığını varsay; kurallar `pazarlama:baglanti-kazanma` → `references/risk-ve-politika.md`.
- **Kişisel veri:** Bültende çalışan veya müşteri adı, fotoğrafı ve sözü yalnız izinle (`references/kvkk.md`).

---

## Dağıtım seçenekleri

Her bülteni önce kendi basın odanda yayımla. Sonra amaca göre dağıtım ekle. Aşağıdaki servisler örnektir, öneri değildir; fiyat ve kapsamı her birinin güncel sayfasından kontrol et.

### Kendi kanalların

| Seçenek | Ücret | Ne getirir | Sınır |
|---|---|---|---|
| **Kendi basın odan** (`/basin` veya `/basin-odasi`) | Ücretsiz | Kendi alan adında, sitenle birlikte dizine giren resmî kopya | Yalnız seni zaten arayan bulur |
| **Gazetecilere tek tek e-posta** | Zaman | Haber getirebilecek tek yol | Emek ister; KVKK notları [gazeteciye-ulasma.md](gazeteciye-ulasma.md) |
| **Kendi bültenin, blogun ve sosyal hesapların** | Ücretsiz | Müşteri ve takipçilerine doğrudan ulaşır | Tanıtım içeren e-posta yalnız onaylı alıcılara (`references/iys-ticari-ileti.md`) |

### Türkiye'de bülten dağıtım servisleri

Resmî sayfasında hizmeti doğrulanan (2026-12-01):

- **B2Press** ([b2press.com](https://www.b2press.com)): Sitesinde kendini şirketler ve PR ajansları için basın bültenlerini oluşturma, yerelleştirme, dağıtma ve izleme yazılımı olarak tanıtıyor; bülteni yükleyebilir veya editör ekibine özet verebilirsin. [Türkiye paketi sayfasına](https://b2press.com/country-pr-packages/turkiye) göre Türkçe yazım ve editoryal destek, ANKA üzerinden basına dağıtım, ek ücretle Anadolu Ajansı üzerinden dağıtım, paket kademesine göre "garantili" yayın sayısı ve yayın raporu sunuluyor. Aynı sayfa, Türkiye'de bültenlere bağlantı konamadığını ve gönderideki bağlantıların yayında kaldırıldığını söylüyor. Paketteki "garantili" yayınlar ücretli içeriktir: reklam olduğu açıkça anlaşılmalı ve raporda kazanılmış haberden ayrı tutulur (bkz. SKILL.md → Türkiye'de basın çalışmasının hukuki ayakları). Fiyatlar paket bazında sayfada yayımlanıyor.

Başka bir servis değerlendiriyorsan aynı soruları sor: hangi sitelerde, hangi bölümde ve hangi ibareyle yayımlanacak, yayın garantili mi, bağlantılar nasıl verilecek, rapor neyi gösteriyor, bültendeki kişisel veriler nasıl işleniyor.

### Haber ajansları

Türkiye'de haber ajansları ürettikleri haberi abone yayın kuruluşlarına dağıtır; ajansın geçtiği bir haber birçok sitede aynı anda görünebilir. Resmî sayfalarında görülenler (2026-12-01):

- **Anadolu Ajansı (AA)** ([aa.com.tr](https://www.aa.com.tr)): [Tarihçe sayfasına](https://www.aa.com.tr/tr/p/tarihce) göre 6 Nisan 1920'de kuruldu. Sitesi Türkçe ve İngilizce başta olmak üzere birçok dilde yayın yapıyor. [Abonelik talepleri sayfası](https://www.aa.com.tr/tr/p/abonelik-talepleri) kurumlara ajansın haber ağına ve içerik servislerine erişim için başvuru yolunu anlatıyor. Sayfalarında şirketlere yönelik bir bülten dağıtım hizmeti görülmedi; B2Press'in Türkiye sayfası AA üzerinden dağıtımı ek ücretli bir seçenek olarak sunuyor.
- **Demirören Haber Ajansı (DHA)** ([dha.com.tr](https://www.dha.com.tr)): Sitesinde "Kurumsal Haberler" bölümü var; 2026-12-01'de bu bölümde şirketlerin mağaza açılışı, ödül, atama ve yeni ürün duyuruları yer alıyordu. Bu haberlerin hangi koşulla (editoryal veya ücretli) yayımlandığı sayfada yazmıyor; ajansa sor. Ayrıca "Abonelik / Kurumsal Satış" sayfası ve "Bülten, Canlı Yayın ve Prodüksiyon Hizmetleri" sayfası var; ikincisi kurumların organizasyonlarının uydu ve internet üzerinden haber abonelerine ulaştırılmasını, muhabir ve kameramanla etkinlik takibini anlatıyor.
- **İhlas Haber Ajansı (İHA)** ([iha.com.tr](https://www.iha.com.tr)): Ulusal ajanslardan biri; resmî sayfası bu çalışmada açılamadığı için hizmetleri hakkında bilgi verilmedi, kendi sayfasından kontrol et.

Ajans muhabirleri de gazetecidir: yerel bir haber (fabrika açılışı, yerel istihdam, ödül) ajansın o ildeki muhabirine önerilebilir. Aynı öneri kuralları geçerli.

### Global dağıtım servisleri (yurt dışı için)

Orijinal pakete göre (fiyatlar 2026-10-20'de kontrol edilmiş, ABD doları; PR Newswire ve Business Wire fiyat listesi yayımlamıyor). Yurt dışına satış yapıyorsan veya İngilizce kayıt istiyorsan:

| Seçenek | Ne getirir | Sınır |
|---|---|---|
| **[PRLog](https://www.prlog.org)** | Ücretsiz, arama motorlarında dizine giren bir bülten sayfası; reklamsız sürüm ücretli | Düşük editoryal çıta, az gazeteci okur |
| **[EIN Presswire](https://www.einpresswire.com/pricing)** | Haber sitelerine ve Google News'e kopya dağıtımı; fiyatlar sayfasında | Tekli bültende kelime sınırı; yayınlar kopyadır, haber değil |
| **[PR Newswire](https://www.prnewswire.com)** | En büyük haber odası ve gazeteci erişimi; halka açık şirket açıklamalarında kullanılır | Fiyat satış görüşmesiyle; uzunluk, görsel ve eklerle hızla artar |
| **[Business Wire](https://www.businesswire.com)** | PR Newswire'a benzer erişim | Aynı |

PRWeb, GlobeNewswire ve Accesswire gibi orta fiyatlı servisler de benzer çalışır; güncel fiyat sayfalarından karşılaştır.

---

## Seçenek seçmek

| Amaç | Uygun olan |
|---|---|
| Yalnız tarihli bir kayıt | Kendi basın odan |
| Haber gerçekten yazan muhabirler | Yalnız dağıtım yetmez; öneri gönder ([gazeteciye-ulasma.md](gazeteciye-ulasma.md)) |
| Lansmanda marka aramalarında görünmek ve sitelerde kopyalar, küçük bütçe | Kendi basın odan + bir Türkiye dağıtım servisi; ücretli yayınların okura nasıl gösterileceğini sor |
| Yerel haber (açılış, istihdam, ödül) | İlindeki yerel gazeteler ve haber sitelerinin muhabirleri, ajansların yerel muhabirleri |
| Yurt dışı kayıt | PRLog veya düşük maliyetli bir global servis |
| Halka açık şirkette önemli gelişme | KAP ve sermaye piyasası kuralları, yatırımcı ilişkileri ve hukuk ekibiyle |
| Lansmanı uçtan uca bir ajanın yürütmesi | Orijinal pakete göre çağrı başına ücretli bir dağıtım API'si; ya da bir insan dağıtım paketini satın alır, ajan metni yazar |

---

## Ücretli dağıtımın gerçekte getirdiği

Kimse ödeme yapmadan önce beklentiyi ayarla:

- **Haber değil kopya.** Yerleşimlerin çoğu metninin değiştirilmeden bir haber sitesinin bülten veya iş ortağı bölümünde yayımlanmasıdır. Bazıları ücretli içerik diye etiketlenir.
- **Az doğrudan trafik.** Haber sitelerinin bülten bölümlerini okuyan azdır. Dağıtım raporundaki "potansiyel kitle" sitelerin toplam okurudur, bülteninin okuru değil.
- **Bağlantılardan sıralama değeri yok.** Yerleşimler çoğu zaman `nofollow`'dur veya bağlantı hiç içermez; Google anahtar kelimeli dağıtım bağlantılarını zaten spam sayar.
- **Gerçek ama sınırlı değer.** Marka aramalarında sonuçlar, yapay zekâ asistanları için alıntılanabilir bir kaynak, ortaklara gönderebileceğin bir bağlantı.
- **Okura reklam olduğunu göster.** Yayın için ücret ödendiyse içerik reklamdır; haber görünümlü etiketsiz tanıtım örtülü reklamdır (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` bölüm 3). Hangi ibarenin yeterli olduğu ve reklam verene ayrıca yaptırım uygulanıp uygulanmadığı net değildir (`references/teyit-gerekenler.md` → "Reklam açıklama yükümlülüğünün sınırları"); güvenli yol başlığın üstünde ve yazının başında "Reklam" ibaresi. Dağıtım servisine ve yayına sor; hukuki tavsiye değildir.
- **"... yayınında yer aldık" deme.** Bir sitedeki dağıtım kopyası o yayının haberi değildir. Logosunu haber yapılmış gibi kullanmak okuru yanıltır, yayını rahatsız eder; marka kullanımı için `references/telif-ve-marka.md`.

---

## Zamanlama

- Türkiye'de hafta içi sabah saatleri haber masaları için genel olarak uygundur; cuma öğleden sonrası, bayram arifesi, resmî tatiller ve köprü günleri bülteni gömer. Seçim, büyük afet veya büyük bir gündem günüyle çakışırsa ertele. Yurt dışına gidiyorsa hedef ülkenin saatine göre ayrıca planla (orijinal paket ABD için salı-perşembe, ABD doğu saatiyle sabahı önerir).
- Tam saatin dışında zamanla (10.00 değil 10.07). Pek çok bülten tam saatte çıkar.
- Bir gazeteciye ilk yayın hakkı veya ambargo verdiysen bülten, onun haberi yayımlandığında veya ambargo kalktığında çıkar, önce değil.
- Bülten yayına girdiği dakika basın odasını güncelle; arayan herkes resmî kopyayı bulsun.

---

## Kontrol listesi

- [ ] Tarihli, somut bir olay var mı?
- [ ] Başlık şirketi ve olayı adlandırıyor mu?
- [ ] Giriş paragrafı tek başına ayakta duruyor mu?
- [ ] Her rakam somut, kaynaklı ve belgeli mi?
- [ ] Alıntı bir gerekçe veya görüş veriyor mu, alıntı sahibi onayladı mı?
- [ ] 600 kelimenin altında mı?
- [ ] Bağlantılar az, kendi sitene ve sade çapa metniyle mi?
- [ ] Müşteri veya çalışan adı, fotoğrafı varsa izni alındı mı?
- [ ] Bugün cevap verecek, adı olan bir basın iletişim kişisi var mı?
- [ ] Kendi basın odanda yayımlandı mı?
- [ ] Ücretli dağıtım varsa yayınların okura nasıl gösterileceği soruldu mu?
- [ ] Gazeteciler yalnız bülten değil, öneri de alıyor mu?
