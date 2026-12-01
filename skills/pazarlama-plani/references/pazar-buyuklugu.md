# Pazar Büyüklüğü: TAM, SAM, SOM ve Dört Üçgenleme Yöntemi

Orijinal pakette @imMamdouhaboammar'ın katkısından (PR #418) uyarlanmıştır.

Bu dosyayı, pazar kalitesi kapısı "bu pazar, etrafında plan kurmaya yetecek kadar büyük mü?" sorusunu doğurduğunda veya kullanıcı bir pazarın büyüklüğünü doğrudan sorduğunda kullan. Amaç, bir karara (gir, daralt, doğrula veya uzak dur) dayanak olacak savunulabilir bir **aralıktır**. Hesabı görünmeyen, kesin görünümlü tek bir sayı, dürüst bir aralıktan çok daha fazla zarar verir.

**Önce yöntem, sonra veri.** Bu dosya Türkiye için hazır pazar büyüklüğü rakamı vermez ve vermemelidir: rakamlar müşteriye, tanıma ve tarihe göre değişir. Aşağıdaki kaynaklardan sayı alırken her sayının kaynağını, dönemini ve tanımını yanına yaz; kaynağı olmayan bir sayıyı plana koyma.

## Önce pazarı tanımla

Belirsiz bir kategoriyi ("sağlık", "SaaS", "e-ticaret") ölçmek anlamsız bir sayı üretir. Herhangi bir tahminden önce coğrafyayı, alıcıyı, kullanım durumunu ve fiyat modelini kapsayan tek cümlelik bir pazar tanımı yaz.

> Türkiye'de ayda 50-500 sipariş alan, kendi sitesinden ve pazaryerlerinden satan e-ticaret işletmelerine mağaza başına aylık abonelikle satılan kargo ve iade yönetimi yazılımı.

Kapsam dışında kalanları da yaz (komşu bölümler, diğer coğrafyalar, kurumsal perakendeciler, yalnız tek pazaryerinde satanlar gibi).

## Sade anlamıyla TAM, SAM, SOM

| Katman | Sade anlamı | Neyle daraltılır |
|---|---|---|
| **TAM** (toplam ulaşılabilir pazar) | Bu kategorinin olası bütün alıcıları satın alsaydı yıllık harcama | Yalnız kategori tanımı |
| **SAM** (hizmet verilebilir pazar) | Ürünün bugünkü hâliyle gerçekten hizmet verebileceğin dilim | Coğrafya, bölüm, kullanım durumu, dil, fiyat bandı, entegrasyonlar (ör. hangi pazaryeri ve kargo firmalarıyla entegre olduğun) |
| **SOM** (elde edilebilir pazar) | Önümüzdeki 1-3 yılda gerçekçi olarak kazanabileceğin | Kanallar, bütçe, satış kapasitesi, dönüşüm oranları, rekabet |

Pazarlama planı için önemli olan sayı SOM'dur. TAM çoğunlukla yatırım anlatısında işe yarar ve büyük bir TAM talep olduğunu kanıtlamaz. TAM'ı yalnız biri ihtiyaç duyduğunda hesapla.

**TL ile çalışırken:** Pazar büyüklüğünü TL ile verdiğinde tarih notunu ("Aralık 2026 itibarıyla") ve KDV dâhil/hariç bilgisini yaz. Enflasyon TL tutarı her yıl büyütür; yıllar arası karşılaştırmada alıcı sayısını ve fiyattan arındırılmış harcamayı ayrıca göster (bkz. [butce-planlama.md](butce-planlama.md) → "Türkiye'de önce bilinmesi gerekenler").

## Dört ölçme yöntemi

Aşağıdaki mini örnekler, hesabı göstermek için yukarıdaki tanımdaki kurgusal tek bir ürünü (e-ticaret işletmelerine kargo ve iade yönetimi yazılımı) ve uydurma, "örnek" rakamları kullanır. Gerçek pazar verisi değildir. TL tutarları KDV hariçtir ve yalnız hesap örneğidir.

Hiçbir yöntem tek başına güvenilir değildir. En az ikisini çalıştır, sonra karşılaştır.

### 1. Aşağıdan yukarı

`ulaşılabilir alıcı sayısı × beklenen yıllık harcama × gerçekçi yakalama oranı`

Yerel hizmetler, B2B nişleri, ajanslar ve alıcıların sayılabildiği pazaryerleri için en iyisi.

**Mini örnek** (kargo ve iade yazılımı, SAM):
- Tanıma uyan yaklaşık 20.000 e-ticaret işletmesi (örnek sayı; gerçek sayıyı aşağıdaki resmî kaynaklardan ve kendi listelerinden çıkar)
- İşletme başına aylık 1.500 TL abonelik = işletme başına yıllık 18.000 TL
- SAM ≈ 20.000 × 18.000 TL = **yıllık yaklaşık 360.000.000 TL**
- 1. yıl sonunda %1-2 yakalama oranıyla SOM = 200-400 müşteri = **3.600.000-7.200.000 TL ARR**

Zayıf noktalar: işletme sayısı tanıma uyanların hepsi değildir ve yakalama oranı bir varsayımdır. İkisini de öyle etiketle.

### 2. Aramaya dayalı

Talebi yüksek niyetli anahtar kelime kümelerinden tahmin et, sonra tıklama ve dönüşüm varsayımlarını uygula.

**Mini örnek:**
- Yüksek niyetli küme ("kargo entegrasyonu", "iade yönetimi programı", "pazaryeri kargo takibi" ve benzerleri): 40 terimde ayda yaklaşık 6.000 arama. Türkçe ekli ve Türkçe karakter kullanılmadan yazılan biçimleri de say (`pazarlama:seo-denetimi` → `references/turkce-seo.md`).
- İlk sayfada sıralanınca elde edilebilir tıklama payı %10-20 → ayda 600-1.200 ziyaret
- Ziyaretten denemeye %4, denemeden ödemeye %20 → ayda yaklaşık 5-10 yeni hesap (4,8-9,6)
- Hesap başına yıllık 18.000 TL ile: yalnız aramadan **yılda yaklaşık 1.000.000-2.100.000 TL yeni ARR**

Arama hacmi bir niyet göstergesidir. Aktif olarak arayanları ölçer; gizli talebi ve alıcıların adıyla aramadığı kategorileri eksik sayar. Tıklama başı maliyet düzeyi ve rakip reklam yoğunluğu, başkalarının bu niyet için ne kadar ödemeye hazır olduğunu gösterir.

Aylık arama sayısı için Google Ads'in Anahtar Kelime Planlayıcısı aylık arama sayılarını ve tahminleri gösterir; Google'a göre temel özellikleri kullanmak için Google Ads hesabı ve fatura bilgileriyle tamamlanmış hesap kurulumu gerekir ([Google Ads Yardım: Anahtar Kelime Planlayıcı'yı kullanma](https://support.google.com/google-ads/answer/7337243?hl=tr)). Üçüncü taraf SEO araçlarının hacim tahminleri birbirinden farklıdır; hangi aracı kullandığını yaz.

### 3. Rakibe dayalı

Pazarın büyüklüğünü ve olgunluğunu rakiplerin görünür kazancından çıkar.

**Mini örnek:**
- 6 doğrudan rakip; 2'sinin geliri kamuya açık bir kaynakta görünüyor (ör. biri halka açık şirketin bağlı ortaklığı olarak finansal raporda, öteki bir yatırım duyurusunda): yaklaşık 120.000.000 TL ve 60.000.000 TL. Diğer 4'ü çalışan sayısından tahmin: her biri 30-60 kişi × çalışan başına yaklaşık 2.000.000 TL gelir varsayımı → her biri 60.000.000-120.000.000 TL
- Görünür toplam gelir: **180.000.000 TL + 4 × (60.000.000-120.000.000 TL) = 420.000.000-660.000.000 TL**
- Çapraz kontrol: Şikayetvar'daki ve uygulama/eklenti mağazalarındaki yorum sayıları, fiyat sayfaları, iş ilanı temposu, reklam etkinliği (Meta Reklam Kütüphanesi, Google Reklam Şeffaflık Merkezi)

Rakiplerin toplam geliri SAM tahmininden büyükse SAM muhtemelen fazla dar tanımlanmıştır (veya rakipler senin dışarıda bıraktığın bölümlere de satıyordur). Bu örnekte 420-660 milyon TL, aşağıdan yukarı yöntemdeki 360 milyon TL'lik SAM'i aşıyor; bu, rakiplerin kurumsal perakendecilere veya kargo dışı hizmetlere de sattığını düşündürür. Toplam gelir çok küçükse kategori erken olabilir ya da talep göründüğünden zayıftır.

Türkiye'de rakip geliri için kaynaklar: payları borsada işlem gören şirketlerin finansal raporları Kamuyu Aydınlatma Platformu'nda (KAP), sermaye değişiklikleri Ticaret Sicili Gazetesi'nde; okuma kuralları `pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md`. Yatırım haberindeki tutarları duyurunun kendisinden doğrula. Çalışan başına gelir varsayımını mutlaka "varsayım" diye etiketle.

### 4. Kanala dayalı

Bugünkü bütçeyle belirli kanallardan ulaşabileceğin pazarı ölç. Erken aşamadaki bir plan için çoğu zaman en işe yarayan sayı budur; çünkü uygulama sınırlarını hesaba katar.

**Mini örnek** (tohum aşaması, aylık 300.000 TL ücretli bütçe, örnek):
- Google ve Meta reklamları: aylık 300.000 TL, müşteri adayı başına yaklaşık 3.000 TL → ayda yaklaşık 100 aday → %10'u ödemeye → ayda yaklaşık 10 hesap
- Giden erişim: 1 satış geliştirme temsilcisi, ayda 1.000 işletme, %1,5 toplantı oranı, %25 kapanış → ayda yaklaşık 4 hesap (3,75). Tacir ve esnafa soğuk erişimde ticari ileti ve İYS kuralları: `pazarlama:pazarlama-mevzuati` (bkz. `references/iys-ticari-ileti.md`); hukuki tavsiye değildir.
- Toplam: ayda yaklaşık 14 hesap ≈ **yılda yaklaşık 3.000.000 TL yeni ARR**; bütçe ve kadroyla sınırlı

### Üçgenle ve çapraz kontrol et

Her yöntemin sonucunu aynı katman için (genellikle SOM veya SAM) yan yana koy:

| Yöntem | SOM tahmini (1. yıl) | Ana varsayım | Güven |
|---|---|---|---|
| Aşağıdan yukarı | 3.600.000-7.200.000 TL | %1-2 yakalama | Orta |
| Aramaya dayalı | 1.000.000-2.100.000 TL (yalnız arama kanalı) | %10-20 tıklama payı | Orta |
| Kanala dayalı | ~3.000.000 TL | Müşteri adayı başına 3.000 TL ölçekte de tutar | Düşük |

Karşılaştırma nasıl okunur:
- **Aynı şeyi aynı şeyle karşılaştır.** Aramaya dayalı sonuç tek bir kanalı kapsar; rakip bir tahmin değil, SOM için bir tabandır. Burada aşağıdan yukarı yöntemin alt ucu ile kanala dayalı yöntem 3.000.000-3.600.000 TL civarında buluşuyor; arama tek başına bunun yaklaşık üçte biri ile üçte ikisi kadarını getiriyor. Tutarlı.
- **Tahminler örtüşüyorsa** → örtüşme senin çalışma aralığındır.
- **Tahminler yaklaşık 3 kattan fazla ayrışıyorsa** → bir varsayım bozuktur. Herhangi bir sayıyı sunmadan önce onu bul.
- **Aşağıdan yukarı, kanala dayalıdan çok büyükse** → talep var ama plan henüz ona ulaşamıyor. Bu bir bütçe veya kanal kısıtıdır ve 10. bölüme (finansman aşaması kilitleri: [finansman-asamalari.md](finansman-asamalari.md)) aittir.
- **Kanala dayalı, aşağıdan yukarıdan çok büyükse** → ulaşılabilir alıcı sayısı muhtemelen düşük tahmin edilmiştir veya kanal varsayımları iyimserdir.

Yukarıdan aşağı analist raporları TAM için bir sağduyu kontrolü olabilir. Yerel veya niş bir pazarda bunları ana yöntem olarak kullanma; global kategori rakamları Türkiye'ye nadiren aktarılır.

## Türkiye'de resmî veri kaynakları

Aşağıdakiler resmî kurumların kendi sayfalarında doğrulandı (2026-12-01). Hangi tabloyu kullanacağını sen seçersin; sayı alırken dönemini, tanımını ve tablonun adını yaz. Bu liste rakam vermez.

| Kaynak | Ne işe yarar | Nerede |
|---|---|---|
| **TÜİK: Veri Portalı, Nüfus İstatistikleri Portalı, İl Göstergeleri, Bölgesel İstatistikler, haber bültenleri** | Aşağıdan yukarı hesapta nüfus, il ve bölge kırılımları; dönemsel ekonomik göstergeler (güven endeksleri, perakende ve hizmet göstergeleri gibi) | [tuik.gov.tr](https://www.tuik.gov.tr) |
| **TÜİK hanehalkı araştırmaları:** Hanehalkı Bilişim Teknolojileri Kullanım Araştırması, Hanehalkı Bütçe Araştırması, Gelir ve Yaşam Koşulları Araştırması | Tüketiciye satan ürünlerde internet ve çevrim içi alışveriş kullanımı, harcama yapısı, gelir grupları | [Hanehalkı / fert ile yapılan araştırma listesi](https://www.tuik.gov.tr/Kurumsal/Cbm_Arastirmalar_Hane) |
| **TÜİK işyeri araştırmaları:** Girişimlerde Bilişim Teknolojileri Kullanım Araştırması, Yıllık Sanayi ve Hizmet İstatistikleri | B2B'de işletmelerin teknoloji kullanımı ve sektör yapısı | [İşyeri / tüzel kişilik ile yapılan araştırma listesi](https://www.tuik.gov.tr/Kurumsal/Cbm_Arastirmalar_Isyeri) |
| **Ticaret Bakanlığı: "Türkiye'de E-Ticaretin Görünümü Raporu"** | Yıllık e-ticaret görünümü: sektörlere göre işletme sayısı ve hacim payları, işletme türü, ödeme yöntemleri, kampanya dönemleri (2025 raporunun duyurusuna göre) | [Ticaret Bakanlığı duyurusu (12.05.2026)](https://ticaret.gov.tr/duyurular/turkiyede-e-ticaretin-gorunumu-raporu-yayinlandi-12-05-2026) |
| **TOBB: kurulan ve kapanan şirket istatistikleri** | Aylık bülten; şirket ve gerçek kişi ticari işletme kuruluşları ve kapanışları, illere ve faaliyetlere göre kırılımlar ve indirilebilir tablolar | [TOBB bülten örneği (Temmuz 2026)](https://www.tobb.org.tr/Sayfalar/Detay.php?rid=15786&lst=Haberler) |
| **Kamuyu Aydınlatma Platformu (KAP)** | Rakibe dayalı yöntemde halka açık şirketlerin finansal raporları | `pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md` |
| **Google Ads Anahtar Kelime Planlayıcı** | Aramaya dayalı yöntemde aylık arama sayıları ve tahminler | [Google Ads Yardım](https://support.google.com/google-ads/answer/7337243?hl=tr) |

**Sektör dernekleri, odalar ve borsalar:** Birçoğu sektör raporu veya üye rehberi yayımlar. Yalnız derneğin kendi resmî sayfasında yayımladığı, yöntemini ve dönemini açıklayan rapordan sayı al. Basında aktarılan "pazar X milyar TL" cümlesini kaynağına inip doğrulamadan kullanma.

**Kullanım koşulları ve kişisel veri:** Resmî istatistikler toplu veridir. Oda ve dernek üye rehberleri veya fuar katılımcı listeleri gibi kişi ve işletme listelerini pazar ölçmek için saymak başka, onları iletişim listesine çevirmek başkadır; ikincisi KVKK ve ticari ileti kurallarına girer: `pazarlama:pazarlama-mevzuati` (bkz. `references/kvkk.md`, `references/iys-ticari-ileti.md`). Hukuki tavsiye değildir.

## Kanıt ve güven

Her tahmini ve her önemli girdiyi etiketle.

| Etiket | Ne zaman kullanılır |
|---|---|
| **Yüksek** | İki veya daha fazla bağımsız kanıt türü uyuşuyor ya da birinci taraf verisi (CRM, dönüşüm verisi, ücretli arama terimleri) destekliyor |
| **Orta** | İnandırıcı ama eksik kanıt; ör. rakipler etkin ama gelirleri tahmin |
| **Düşük** | Zayıf destekli makul çıkarım; ör. yerel benimsenmesi bilinmeyen global bir eğilim |
| **Bilinmiyor** | Eksik veya çelişkili veri. Bunu bir doğrulama işine çevir |

Kanıtı gerçek alıcı davranışına ne kadar yakın olduğuna göre sırala:
1. Birinci taraf ticari veri (satış notları, CRM, dönüşüm oranları, iptal nedenleri)
2. Gözlenen pazar davranışı (rakip reklamları, fiyat sayfaları, yorum hacmi, iş ilanları, pazaryeri mağaza değerlendirmeleri)
3. Arama ve talep göstergeleri (anahtar kelime hacmi, tıklama başı maliyet, otomatik tamamlama)
4. Üçüncü taraf raporları (resmî istatistik, analist, platform verisi)
5. Uzman görüşü (kurucu görüşmeleri, uygulayıcı paylaşımları)
6. Zayıf göstergeler (kaynaksız pazar büyüklüğü iddiaları, eğilim yazıları, yapay zekâ özetleri)

Resmî istatistik bu sıralamada dördüncü sıradadır; çünkü tanımı senin pazar tanımınla nadiren birebir örtüşür. Ama kaynağı belli olduğu için zayıf göstergelerden her zaman üstündür.

### Sunum kuralı

Kaynaksız, kesin tek bir pazar sayısını asla sunma. Her zaman göster:
- Tek nokta yerine bir **aralık**
- Arkasındaki **varsayımlar**, gözlenen olgulardan ayrı listelenmiş
- Kullanılan **yöntem(ler)** ve uyuşup uyuşmadıkları
- Bir **güven etiketi**
- Cevabı en çok değiştirecek **tek varsayım** ve nasıl test edileceği

Kötü: "Pazar 4,27 milyar TL."
İyi: "SAM yıllık yaklaşık 300-420 milyon TL (Aralık 2026 itibarıyla, KDV hariç; orta güven); aşağıdan yukarı abonelik hesabına ve rakip gelirine dayanıyor. En büyük belirsizlik, tanıma uyan işletme sayısı; resmî e-ticaret raporundaki sektör kırılımı ve 10 müşteri görüşmesi bunu daraltır."

## Pazar çekiciliği puan kartı

Büyüklük tek başına bir pazarı girmeye değer yapmaz. Her etkeni 1-5 puanla, 50 üzerinden topla.

| Etken | 1 | 3 | 5 |
|---|---|---|---|
| Talep netliği | Acı belirsiz | Acı var, niyet karışık | Net, tekrarlayan satın alma veya arama davranışı |
| Bütçenin varlığı | Belli bir ödeyen yok | Ödeyen var, değer belirsiz | Net bütçe sahibi ve harcama öncülü |
| Rakip zayıflığı | Her yerde güçlü yerleşik oyuncular | Bazı boşluklar | Alıcının önemsediği belirgin boşluklar |
| Ulaşılabilirlik | Hedeflemesi zor | Emekle ulaşılabilir | Bilinen kanallarla kolay ulaşılır |
| Kanal uygulanabilirliği | Kanallar pahalı veya belirsiz | Test edilebilir bazı kanallar | Net, düşük riskli doğrulama yolu |
| Aciliyet | Olsa iyi olur | Dönemsel ihtiyaç | Tetiklenen, acı veren, zamana duyarlı |
| Kanıt üretilebilirliği | Sonucu kanıtlamak zor | Bir miktar kanıt üretilebilir | Güçlü kanıt göstermek kolay |
| Uygulama riski | Ağır düzenleyici veya operasyonel risk | Yönetilebilir kısıtlar | Düşük risk |
| Sinyal hızı | Öğrenmek aylar sürer | 2-6 hafta | 7-14 gün |
| Stratejik uyum | Ekip ve varlıklarla zayıf uyum | Kısmi uyum | Güçlü uyum |

**Uygulama riski** satırında Türkiye'de düzenlenmiş sektörleri (bahis ve şans oyunları, kripto varlık, sağlık, ilaç ve takviye gıda, alkol, tütün, finans, sigorta, avukatlık, emlak) ayrıca düşün: reklam ve kanal kısıtları ulaşılabilirliği de düşürür. Kesin hüküm verme: `pazarlama:pazarlama-mevzuati` (bkz. `references/sektorel-kisitlar.md`). Hukuki tavsiye değildir.

| Toplam | Okuma | Plana etkisi |
|---|---|---|
| 40-50 | Şimdi gir | Planı bütün SOM aralığı etrafında kur |
| 30-39 | Dar gir | Tek bir bölüm veya giriş noktası seç; SOM'u yalnız onun için ölç |
| 20-29 | Önce doğrula | İlk 90 günü kapatma ölçütleri olan bir doğrulama koşusu yap |
| 20'nin altı | Şimdilik uzak dur | Ekibin benzersiz bir avantajı yoksa 13. bölümün açık kararlarında işaretle |

Puan kartını sorunun büyüklüğü × sıklığı kapısıyla birlikte kullan (`SKILL.md` → "Pazar kalitesi kapısı"). Zayıf çeyrekteki (küçük, seyrek sorun) büyük bir SOM bile CAC'ı ve kanal karışımını kısıtlar.

## Plana nereden akar

- **2. bölüm (Stratejik çerçeve):** pazar tanımı, çeyrek, çekicilik puanı
- **8. bölüm (Gelir)** ve **10. bölüm (12 aylık görünüm):** gelir hedeflerinin tavanı olarak SOM aralığı
- **13. bölüm (Açık kararlar):** düşük güvenli veya bilinmeyen girdiler, her biri bir doğrulama işiyle

## Sık yapılan hatalar

- TAM'ı talebin kanıtı saymak
- Yerel pazar kararı için global bir rapor kullanmak
- Arama hacmini pazar büyüklüğü diye okumak
- Bir yöntemin çıktısını çapraz kontrol olmadan sunmak
- İkameleri ve mevcut durumu (Excel tabloları, ajanslar, hiçbir şey yapmamak) yok saymak; aynı bütçe için onlar da yarışır
- Nominal TL büyümesini pazarın büyümesi sanmak
- Kaynağı belirsiz bir "Türkiye pazarı X milyar TL" cümlesini resmî veri gibi kullanmak
