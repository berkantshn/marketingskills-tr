# Türkiye'de Teklif Yapısı

Orijinal pakette karşılığı olmayan, Türkiye'de B2B teklifin ticari kısmını oluşturan konular: kalem kalem fiyat tablosu, KDV gösterimi, geçerlilik süresi, ödeme şekli ve vade, taksit, fiyat güncellemesi, fatura bilgileri ve kamuya satış. Buradakiler uygulama pratiğidir; yasal kural uydurulmaz. Mevzuat geçen yerlerde kısa özet verilir, kaynak ve ayrıntı `pazarlama:pazarlama-mevzuati` referanslarındadır. Bu bilgiler hukuki ve mali tavsiye değildir; vergi ve sözleşme şartlarını mali müşavirine ve hukukçuna teyit ettir.

İçindekiler:

- Teklifin bölümleri
- Örnek Türkçe teklif şablonu
- Fiyat tablosu ve KDV
- Geçerlilik süresi
- Ödeme şekli, vade ve taksit
- Fiyat güncellemesi ve kur
- Fatura ve e-Fatura notu
- Onay ve sözleşme
- Kamuya satış
- Göndermeden önce kontrol listesi

---

## Teklifin bölümleri

| Bölüm | İçerik | Kimin için |
|-------|--------|------------|
| Kapak ve künye | Teklif no, tarih, müşterinin ticaret unvanı, ilgili kişi, hazırlayan, geçerlilik tarihi | Satın alma, arşiv |
| Yönetici özeti | Sorun, çözüm, beklenen sonuç (en fazla 1 sayfa) | Patron, üst yönetim |
| Kapsam | Teslim edilecekler, gereksinimlere eşleme, kapsam dışı olanlar | Teknik ekip, kullanıcı |
| Uygulama planı | Takvim, kilometre taşları, iki tarafın sorumlulukları | Proje sahibi |
| Fiyat ve ticari şartlar | Fiyat tablosu, KDV, ödeme, vade, fiyat güncellemesi, fatura | Satın alma, mali işler |
| Referanslar | İzinli başarı hikâyeleri | Herkes |
| Sonraki adımlar | Onay yöntemi, karar takvimi, iletişim | Destekçi |
| Ekler | Teknik belge, güvenlik ve veri yeri belgesi, örnek sözleşme | Bilgi işlem, hukuk |

Satın alma birimi çoğu zaman yalnız fiyat ve ticari şartlar bölümünü okur ve birkaç teklifi yan yana koyar. Bu bölümü kendi başına anlaşılır yaz.

---

## Örnek Türkçe teklif şablonu

Örnek bir B2B SaaS teklifi (kurgusal). Köşeli parantezleri doldur; tutarları ve oranları tahmin etme.

```
[Logo]                                         TEKLİF
                                               Teklif No: 2026-148
                                               Tarih: [GG.AA.YYYY]
                                               Geçerlilik: [GG.AA.YYYY] tarihine kadar

Sayın [Müşterinin ticaret unvanı]
İlgili: [Ad Soyad], [Unvan]

Konu: [Ürün] ön muhasebe ve e-Fatura entegrasyonu teklifi

1. ÖZET
[Görüşmelerimizde ay sonu mutabakatının her ay X iş günü sürdüğünü ve
mali müşavire giden dosyanın geciktiğini belirtmiştiniz. Önerdiğimiz
kurulumla ... ]

2. KAPSAM
• [Modül 1], [N] kullanıcı
• [Mevcut programdan] veri aktarımı
• [N] saat uzaktan eğitim
• Kapsam dışı: [özel yazılım geliştirme, yerinde kurulum]

3. UYGULAMA PLANI
1. hafta: hesap kurulumu ve veri aktarımı
2. hafta: entegrasyonlar ve eğitim
3. hafta: kullanıma geçiş

4. FİYAT
| Kalem                    | Adet | Birim fiyat (TL) | Tutar (TL) |
|--------------------------|------|------------------|------------|
| [Paket] yıllık lisans    | [N]  | [ ]              | [ ]        |
| Veri aktarımı (tek sefer)| 1    | [ ]              | [ ]        |
| Eğitim                   | [N]  | [ ]              | [ ]        |
| Ara toplam               |      |                  | [ ]        |
| KDV (%[oran])            |      |                  | [ ]        |
| GENEL TOPLAM             |      |                  | [ ]        |

Fiyatlarımız Türk lirası cinsindendir. Birim fiyatlara KDV dâhil değildir;
KDV ayrıca gösterilmiştir.

5. TİCARİ ŞARTLAR
• Ödeme: [Yıllık peşin, havale/EFT] veya [kredi kartına N taksit; toplam
  tutar değişmez / şu kadar değişir]
• Vade: [Fatura tarihinden itibaren N gün] (vadeli seçenekte birim fiyat:
  [ ])
• Fiyat sabitliği: Sözleşme süresi boyunca fiyat değişmez. Yenilemede
  güncelleme yapılacaksa [N gün] önceden yazılı bildirilir.
• Fatura: [e-Fatura / e-Arşiv]; fatura bilgileriniz onayla birlikte
  istenecektir.
• Destek: [Kanallar, çalışma saatleri, yanıt süresi]

6. SONRAKİ ADIMLAR
Teklifi onaylamak için [imzalı teklifi / sipariş formunu] [e-posta]
adresine iletmeniz yeterlidir. Onay sonrası kurulum [N] iş günü içinde
başlar.

[Adınız Soyadınız] | [Unvan] | [Telefon] | [ad@sirketiniz.example]
[Şirketinizin ticaret unvanı] | [Ticaret sicili no] | [İşletme merkezi adresi] | [Web sitesi]
```

Mektup dilinde "Sayın" teklif ve resmî yazışmada yerindedir (soğuk e-postada ise mesafe yaratır). Metin boyunca "siz" hitabını koru.

---

## Fiyat tablosu ve KDV

- **Kalem kalem yaz.** Lisans, kurulum, veri aktarımı, eğitim, donanım, kargo ve yıllık bakım ayrı satırlarda. Satın alma tekliflerini kalem bazında karşılaştırır; tek satırlık "toplam" şüphe uyandırır.
- **KDV'yi açık yaz.** Kurumsal tekliflerde birim fiyatlar çoğu zaman KDV hariç verilir. Tablonun altına "Fiyatlarımıza KDV dâhil değildir" veya "KDV dâhildir" ibaresini koy, KDV tutarını ve genel toplamı ayrıca göster. KDV dâhil mi hariç mi belirsiz kalan teklif, karşılaştırmada ya pahalı ya da güvenilmez görünür (`pazarlama:pazarlama-mevzuati` → `references/pazaryeri-ve-vergi.md`, "Fiyatlar KDV dâhil").
- **Alıcı tüketiciyse** (işi için değil kişisel olarak alan birey) fiyat tüm vergiler dâhil TL toplam olarak verilir (`references/indirim-ve-fiyat.md`). Belirleyici olan alımın amacıdır: işi için alan şirket, şahıs işletmesi veya serbest meslek sahibi kural olarak tüketici sayılmaz (`references/tuketici-ve-abonelik.md` bölüm 15). Hem iş hem kişisel kullanım gibi karma durumlar hâlâ açık (`references/teyit-gerekenler.md`, "Tüketici mevzuatının kurumsal (B2B) aboneliklere uygulanması").
- **KDV oranını tahmin etme.** Genel oran ve indirimli oranlar mevzuatta belli, ama ürün ve hizmete göre değişir; ürününün hangi listede olduğunu mali müşavirinden al (`references/pazaryeri-ve-vergi.md` bölüm 9).
- **Para birimi:** Teklifi Türk lirası olarak hazırla. Döviz cinsinden veya dövize endeksli teklif için aşağıdaki "Fiyat güncellemesi ve kur" bölümüne bak.
- **İndirimi görünür yaz.** Liste fiyatı, indirim ve net fiyat ayrı sütunlarda; indirimin koşulu (yıllık peşin, kullanıcı sayısı, karar tarihi) yanında.

---

## Geçerlilik süresi

- Her teklife açık bir geçerlilik tarihi yaz: "Bu teklif [GG.AA.YYYY] tarihine kadar geçerlidir."
- Enflasyon ve kur ortamında süresiz teklif, aylar sonra eski fiyattan gelen onay riskidir. Geçerlilik süresini maliyetlerinin ne sıklıkla değiştiğine göre seç.
- Süre dolunca teklifi yeni tarih ve gerekiyorsa yeni fiyatla yeniden düzenle; eski teklif numarasına atıf yap.
- Geçerlilik süresini sahte aciliyet için kullanma. Gerçeğe aykırı biçimde "yalnız bu hafta" demek tüketiciye yönelik reklamda haksız ticari uygulama sayılabilir (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`, sahte aciliyet bölümü); B2B'de de güveni zedeler. Kıtlık ve aciliyetin dürüst kurgusu için `pazarlama:teklif-tasarimi` → `references/kitlik-ve-aciliyet.md`.

---

## Ödeme şekli, vade ve taksit

**Ödeme şekilleri.** Havale/EFT, kredi kartı (tek çekim veya taksit), abonelikte kartla tekrarlı tahsilat, bazı sektörlerde çek veya senet. Hangilerini kabul ettiğini ve her birinin sana maliyetini (kart komisyonu, vade farkı, tahsilat riski) önceden bil.

**Vade.** Türkiye'de B2B alıcılar, özellikle kurumsal şirketler ve toptan ticarette, vadeli ödeme isteyebilir.
- Vadeyi teklifte açık yaz: "Fatura tarihinden itibaren [N] gün."
- Vadenin sana maliyeti varsa peşin ve vadeli fiyatı ayrı göster; gizli fark koyma.
- Uzun vadeyi yeni ve tanımadığın müşteriye vermeden önce tahsilat riskini değerlendir.
- Ticari işletmeler arasındaki mal ve hizmet tedarikinde sözleşmedeki ödeme süresine Türk Ticaret Kanunu'nda bir üst sınır konmuştur (bazı durumlarda açık anlaşmayla aşılabilir); ödeme gecikirse ihtar gerekmeden temerrüt ve gecikme faizi doğar, faizi tümden kaldıran şartlar geçersizdir. Vadeyi bu kurala göre belirle ve "gecikme faizi işlemez" gibi bir şart koyma. Kısa özet ve açık kalan noktalar: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md` → "B2B teklif ve iş yazışmalarında ticari hukuk". Vade ve gecikme şartlarını yazmadan önce mali müşavirine ve hukukçuna danış.

**Taksit.**
- Kartla kaç taksit sunabileceğini ödeme altyapından (iyzico, PayTR, Param, bankanın sanal POS'u) teyit et; ürün grubuna ve kart türüne göre değişebilir.
- Taksitli seçenekte toplam tutarı ve taksit sayısını birlikte yaz. "Peşin fiyatına taksit"te vade farkını sen üstlenirsin (`pazarlama:fiyatlandirma`).
- Kart taksiti uymuyorsa kendi ödeme planını teklif et (ör. tutarı birkaç eşit ödemeye bölmek); sözleşme ve tahsilat şartları için mali müşavir ve hukukçu.

**Peşin ödeme avantajı.** Yıllık peşin ödemeye fiyat avantajı veya fiyat sabitliği vermek, enflasyonda nakit akışını iyileştirir. Oranı kendi maliyetlerine göre hesapla (`pazarlama:fiyatlandirma` → `references/turkiye-fiyat-pratikleri.md`, yıllık plan indirimi).

**Yetki sınırları.** Temsilcinin hangi ödeme şartına kendi başına "evet" diyebileceğini, neyin yönetici veya mali işler onayı gerektirdiğini oyun kitabına yaz.

---

## Fiyat güncellemesi ve kur

- **Fiyatın ne zaman ve nasıl güncelleneceğini baştan yaz.** Yıllık veya çok yıllı sözleşmede: güncelleme yalnız yenileme döneminde mi, kaç gün önceden ve hangi yolla bildirilecek? Belirsiz bırakılan güncelleme, yenilemede müşteri kaybıdır. Enflasyonda fiyat güncellemesini duyurmak için `pazarlama:fiyatlandirma` → `references/turkiye-fiyat-pratikleri.md`.
- **Kur kaygısına öngörülebilirlikle cevap ver:** belirli bir süre sabit TL fiyat, peşin ödemeyle fiyat kilidi, güncellemenin önceden bildirilmesi (itiraz cevabı: [itiraz-kutuphanesi.md](itiraz-kutuphanesi.md), kur riski).
- **Döviz cinsinden veya dövize endeksli teklif.** Türkiye'de yerleşik kişiler (şirketler dâhil) arasındaki sözleşmelerde bedel, sayılı istisnalar dışında döviz cinsinden veya dövize endeksli kararlaştırılamaz. Türkiye'de üretilen yazılım ve SaaS, Türkiye'deki müşteriye TL bedelle satılır; istisna yurt dışında üretilen yazılım ile yurt dışında üretilen donanım ve yazılımın lisans ve hizmet sözleşmeleri gibi sınırlı durumlar içindir. Aykırılıkta sözleşmenin iki tarafına da idari para cezası uygulanır. Yurt dışında yerleşik müşteriyle döviz cinsinden sözleşme yapılabilir (`pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` bölüm 10). Kısmen yurt dışında geliştirilen yazılım ve uygulama mağazası satışları hâlâ açık (`references/teyit-gerekenler.md`, "Döviz cinsinden veya dövize endeksli fiyat ve sözleşme"). Maliyetin dövize bağlı olsa da teklifi dövizle yazmadan önce mali müşavirine danış.

---

## Fatura ve e-Fatura notu

- **Fatura bilgilerini iste:** müşterinin ticaret unvanı, vergi dairesi, vergi kimlik numarası (şahıs işletmesinde T.C. kimlik numarası), fatura adresi ve faturanın gönderileceği e-posta. Bunları teklifte değil onay aşamasında iste; teklif belgesinde gereksiz kişisel veri dolaşmasın.
- **e-Fatura mı e-Arşiv mi:** Faturanın hangi türde düzenleneceğini iki tarafın e-belge durumu ve mevzuat belirler; bunu muhasebe ve mali müşavir netleştirir. Teklife yalnız "faturanız [e-Fatura / e-Arşiv] olarak düzenlenecektir" notunu yaz. Gelir İdaresi Başkanlığı'nın e-belge sitesi e-Fatura ve e-Arşiv için mevzuat, kılavuz ve kayıtlı kullanıcılar listesine bağlantı verir: https://ebelge.gib.gov.tr (2026-12-01'de bakıldı). e-Fatura eşikleri (e-ticaret yapanlar için daha düşük eşik dâhil) ve eşik altındakilerin e-Arşiv Fatura zorunluluğu mevzuatta belirlenmiştir; işletmene özgü geçiş tarihini mali müşavirinle netleştir (`pazarlama:pazarlama-mevzuati` → `references/pazaryeri-ve-vergi.md` bölüm 8).
- **Fatura ile teklif tutarlı olsun.** Kalem adları, KDV gösterimi ve tutarlar teklifle aynı kalırsa satın alma ve mali işler faturayı hızlı onaylar; uyumsuzluk ödemeyi geciktirir.
- **Muhasebe entegrasyonu** soruluyorsa yalnız gerçekten var olan entegrasyonu yaz. Türkiye'deki CRM ve muhasebe entegrasyonları: `pazarlama:gelir-operasyonlari`.

---

## Onay ve sözleşme

- Teklifin nasıl onaylanacağını yaz: imzalı teklif, sipariş formu, müşterinin satın alma siparişi veya ayrı bir sözleşme. Hangisinin bağlayıcı olacağını ve hangi genel şartların (sözleşme, hizmet seviyesi, gizlilik, veri işleme) uygulanacağını hukukçunla netleştir.
- Teklifi şirketinin ticaret unvanı ve iletişim bilgileriyle ver. Tacirin ticari mektuplarında ve belgelerinde ticaret unvanı, sicil numarası, işletme merkezi ve (yükümlüyse) tescilli internet sitesi adresi gösterilir; TTK ticari mektubu bir ticari işe ilişkin tüm yazışmalar diye tanımladığı için teklif e-postası ve PDF teklif de ticari mektuptur ve mevzuattaki süre boyunca saklanır (`pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md` → "B2B teklif ve iş yazışmalarında ticari hukuk"). Bu bilgileri teklif şablonunun altına koy; şablonunu bir kez hukukçuna veya mali müşavirine kontrol ettir.
- Müşteri kişisel veri işleyeceğin bir hizmet alıyorsa (müşteri listesi, çalışan verisi) veri işleme şartlarını ve yurt dışı aktarım durumunu sözleşme aşamasında konuş (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`).
- Abonelik ürünlerinde iptal, yenileme ve fesih şartlarını açık yaz. Müşteri tüketici sayılıyorsa abonelik kuralları uygulanır (`references/tuketici-ve-abonelik.md`).

---

## Kamuya satış

Kamu kurumları kamu ihale mevzuatına göre satın alır. Teklif biçimi, istenen belgeler, süreler, teminatlar ve süreç boyunca kurumla iletişim kuralları ilgili ihalenin dokümanında ve mevzuatta belirlenir. Bu skill bunları kapsamaz ve tahmin etmez.

- **Resmî bilgi:** Kamu İhale Kurumu (https://www.kik.gov.tr/, 2026-12-01'de bakıldı) sitesi "Kamu İhale Mevzuatı", "Kurul Kararları" ve EKAP için "İhale Arama" ile "Doğrudan Temin Arama" bağlantıları verir. Teklifi ihale dokümanında istenen biçimde ver; bu dosyadaki şablonu ihale teklifi yerine kullanma.
- **Satış materyalinin rolü:** İhaleden önce kurumun ihtiyacını anlamak, ürününü tanıtmak, varsa kamu referanslarını (izinle) göstermek. Teknik şartnameyi tek bir ürüne göre yazdırmaya çalışmak, ihale sürecinde yetkililere hediye veya menfaat sunmak gibi sürecin güvenilirliğini zedeleyecek girişimlerden uzak dur; sınırlar için hukukçuna danış.
- **İhale sinyalleri ve kazanan yükleniciye satmak:** `pazarlama:musteri-adayi-bulma` → `references/sinyal-oyunlari.md` (EKAP bölümü).
- **Kamu referansı:** Bir kamu kurumunu referans olarak anmak için kurumun yazılı iznini al; kurum adı ve logosu için `pazarlama:pazarlama-mevzuati` → `references/telif-ve-marka.md`.

---

## Göndermeden önce kontrol listesi

- [ ] Teklif no, tarih ve **geçerlilik tarihi** yazılı
- [ ] Müşterinin ticaret unvanı doğru yazılmış
- [ ] Yönetici özeti müşterinin kendi sözleriyle uyarlanmış
- [ ] Kapsam ve kapsam dışı açık
- [ ] Fiyat tablosu kalem kalem; ara toplam, KDV ve genel toplam ayrı
- [ ] "KDV dâhil" veya "KDV hariç" ibaresi tablonun altında
- [ ] Ödeme şekli, vade ve taksit seçenekleri toplam tutarlarıyla yazılı
- [ ] Fiyat güncellemesi kuralı yazılı; teklif TL cinsinden (döviz ise istisnaya girdiği mali müşavirle doğrulandı)
- [ ] Fatura türü notu var; fatura bilgileri onay aşamasında istenecek
- [ ] Referanslar ve logolar için izin var
- [ ] Rakip adı, markası veya logosu yok
- [ ] Ölçülebilir iddiaların (süre kazancı, getiri) dayanağı elde
- [ ] Onay yöntemi ve sonraki adım tarihli
- [ ] Teklif 5-7 sayfa; fiyat aratmıyor
