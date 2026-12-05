---
name: pazarlama-mevzuati
description: "Türkiye'de pazarlamanın hukuki sınırları için başvuru skill'i: KVKK (aydınlatma, açık rıza, çerez onayı, yurt dışı aktarım, VERBİS), İYS ve 6563 sayılı Kanun (SMS, e-posta, arama izni, ret hakkı, tacir istisnası), 6502 sayılı Kanun (mesafeli satış, cayma hakkı, abonelik otomatik yenileme ve iptal), Reklam Kurulu kuralları (karşılaştırmalı reklam, influencer reklam etiketi, tüketici yorumları, hedefli reklam), indirimli satış ve üstü çizili fiyat kuralı, çekiliş izni (Milli Piyango İdaresi), pazaryeri vergi kesintisi, telif ve marka (FSEK, SMK), düzenlenmiş sektör reklamları (bahis, kripto, finans, sağlık, alkol, avukat). 'Bu yasal mı', 'İYS gerekir mi', 'çerez banner'ı nasıl olmalı', 'çekiliş için izin lazım mı', 'influencer paylaşımına ne yazmalı', 'cayma hakkı dijital üründe var mı', 'pazaryeri stopajı', 'bu müziği kullanabilir miyim', 'kripto reklamı yapılır mı' gibi sorularda ve diğer pazarlama skill'leri bir mevzuat noktasına geldiğinde kullan. Kaynaklı, tarihli bilgi verir; hukuki tavsiye değildir."
metadata:
  version: 1.5.0
  upstream_skill: null
  upstream_version: null
  upstream_commit: null
---

# Pazarlama Mevzuatı (Türkiye)

Bu skill, paketteki bütün pazarlama skill'lerinin mevzuat konusunda bağlandığı tek kaynaktır. Görevi, bir pazarlama fikrinin Türk hukukunda nereye takılabileceğini **kaynağıyla** göstermek ve bilinmeyeni bilinmeyen olarak bırakmaktır.

> Bu bilgiler hukuki tavsiye değildir; uygulamadan önce bir hukukçuya veya mali müşavire danış.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Uyulması zorunlu kurallar

1. **Uydurma.** Kanun adı, madde numarası, süre, oran veya ceza tutarı yalnız `references/` dosyalarında kaynağı ve doğrulama tarihiyle yazılı olduğu kadar söylenir. Orada olmayan bir şeyi hafızadan "kesin" diye verme.
2. **Emin değilsen söyle.** Soru referanslarda yoksa veya `references/teyit-gerekenler.md` içinde ise, kullanıcıya açıkça "bu konu doğrulanmadı / yoruma açık" de; nereden teyit edileceğini (resmî adres, hukukçu, mali müşavir) yaz. Güvenli yol varsa (ör. "onay al", "izin başvurusu yap") onu öner.
3. **Kaynaksız mevzuat bilgisi verme; kaynakları sonda topla.** Her mevzuat bilgisinin kaynağını (kanun veya yönetmelik adı, madde) referans dosyasındaki `Kaynak:` satırından al ve cevabın sonundaki **Kaynaklar** listesine yaz; paragrafların altına tek tek `Kaynak:` ve `Doğrulama:` satırı koyma. Doğrulama tarihini listenin altında tek satırda ver ("Bilgiler <en eski> - <en yeni> tarihleri arasında resmî metinden kontrol edildi."); tarihi referans dosyasındaki "Doğrulama" satırlarından al, kendin tarih üretme. Kullanıcı madde madde ayrıntılı bir hukuki not isterse her maddenin altına kaynak yazabilirsin.
4. **Hukuki tavsiye notu.** Cevabın sonunda, yukarıdaki notu bir kez tekrarla.
5. **Tarih kontrolü.** Doğrulama tarihi bugünden altı aydan eskiyse, kullanıcıya mevzuatın değişmiş olabileceğini ve resmî metne (mevzuat.gov.tr) bakması gerektiğini hatırlat. Türk mevzuatı sık değişir; ör. indirim öncesi fiyat dönemi 2025-2026'da 30 günden 10 güne indi.
6. **Yabancı kuralları Türkiye'ye taşıma.** Orijinal İngilizce paketteki ABD kuralları (CAN-SPAM, TCPA, FTC, CCPA) Türkiye'de geçerli değildir; karşılıkları aşağıdaki tablodadır. <!-- abd-bilincli -->

## Hangi soruda hangi dosya

| Konu | Referans |
|---|---|
| Kişisel veri, veri işleme ilkeleri (amaçla sınırlı ve ölçülü veri), aydınlatma metni, açık rıza, çerez banner'ı, analiz ve reklam araçlarıyla yurt dışı aktarım, VERBİS, veri ihlali bildirimi (Kurul'a ve kişilere) | `references/kvkk.md` |
| SMS, e-posta, sesli arama ile kampanya gönderimi; İYS; onay ve ret; bilgilendirme iletisi ile ticari ileti farkı; tacir/esnaf istisnası | `references/iys-ticari-ileti.md` |
| Mesafeli satış, ön bilgilendirme, 14 gün cayma hakkı ve istisnaları (dijital içerik, etkinlik biletleri), iade süresi; abonelikte otomatik yenileme ve iptal kolaylığı; uygulama içi satın almada mağaza kuralları; tüketici hakem heyetleri | `references/tuketici-ve-abonelik.md` |
| Reklam metni, iddiaların ispatı, karşılaştırmalı reklam, örtülü reklam, influencer reklam etiketi, tüketici yorumları, sıralama, hedefli reklam | `references/reklam-ve-etkileyici.md` |
| İndirimli satış, üstü çizili fiyat, 10 gün kuralı, kanal bazlı fiyat, KDV dâhil fiyat, kampanya tarihleri | `references/indirim-ve-fiyat.md` |
| Çekiliş, yarışma, hediye ve promosyon kampanyaları; Milli Piyango İdaresi izni | `references/cekilis-ve-kampanya.md` |
| Pazaryeri satışında vergi kesintisi (e-ticaret stopajı), rakip markaya arama reklamı yasağı, satıcı bilgileri, pazaryerinin sorumluluğu | `references/pazaryeri-ve-vergi.md` |
| Telif hakkı (fotoğraf, video, müzik, metin; lisans ve yazılı izin, çalışan ve ajans işleri, alıntı, yapay zekâ çıktıları), marka hakkı (başkasının markasını anmak, karşılaştırmada marka, alan adı ve anahtar kelime, kendi markanı tescil) | `references/telif-ve-marka.md` |
| Düzenlenmiş sektörler: bahis ve şans oyunları, kripto varlıklar, kredi-banka-yatırım, sigorta, sağlık hizmetleri, ilaç ve sağlık beyanı, takviye edici gıda, alkol, tütün, ateşli silahlar, kenevir ürünleri, avukatlar, mali müşavirler ve diğer meslekler, emlak ve günlük kiralık konut, bağış ve yardım toplama, izne bağlı ticaret unvanları, borsa şirketlerinde basın açıklaması, diğer düzenlemeler (İŞKUR, web erişilebilirliği vb.) | `references/sektorel-kisitlar.md` |
| Doğrulanamayan veya yoruma açık konular (WhatsApp'ın İYS kanalı, aylık abonelik yenilemesi, mesaj türü sınır durumları, yapay zekâ çıktılarının telif durumu, liste devri, loot box vb.); her maddenin çözülen ve hâlâ belirsiz kısmı | `references/teyit-gerekenler.md` |

## Orijinal paketteki ABD kavramlarının karşılıkları

| Orijinalde | Türkiye'de bakılacak yer |
|---|---|
| E-posta/SMS izin kuralları <!-- abd-bilincli --> (CAN-SPAM, TCPA, 10DLC) | 6563 sayılı Kanun, Ticari İletişim ve Ticari Elektronik İletiler Hakkında Yönetmelik, İYS → `references/iys-ticari-ileti.md` |
| Gizlilik ve çerez kuralları <!-- abd-bilincli --> (CCPA, GDPR) | 6698 sayılı KVKK, KVKK Çerez Rehberi → `references/kvkk.md` |
| Influencer açıklama kuralları <!-- abd-bilincli --> (FTC) | Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği md. 23/A → `references/reklam-ve-etkileyici.md` |
| Abonelik iptal kuralları (click-to-cancel) | 6502 md. 52, Abonelik Sözleşmeleri Yönetmeliği → `references/tuketici-ve-abonelik.md` |
| Sweepstakes kuralları | Milli Piyango İdaresi çekiliş izni → `references/cekilis-ve-kampanya.md` |
| Sales tax | KDV dâhil fiyat gösterimi ve pazaryeri vergi kesintisi → `references/indirim-ve-fiyat.md`, `references/pazaryeri-ve-vergi.md` |

## En sık sorulan noktalar (kısa cevap + dosya)

Ayrıntı ve kaynak her zaman ilgili referans dosyasındadır; cevap verirken oradaki kaynak satırını da aktar.

- **Kampanya SMS'i veya e-postası için izin şart mı?** Tüketiciye evet: önceden onay ve İYS kaydı. Tacir/esnafa onay şart değil ama İYS'de ret kontrolü gerekir. Sipariş, kargo, tahsilat iletileri onaysız gider; içine kupon konursa ticari iletiye dönüşür. → `references/iys-ticari-ileti.md`
- **Ret talebi ne kadar sürede işlenir?** Üç iş günü. → `references/iys-ticari-ileti.md`
- **"İzin verir misiniz?" SMS'i atabilir miyim?** Hayır; ticari ileti göndererek onay istenemez. → `references/iys-ticari-ileti.md`
- **Google Analytics veya reklam çerezleri için onay gerekir mi?** Reklam ve davranışsal reklam çerezleri açık rıza ister ve rıza çerezden önce alınır; amaçla sınırlı birinci taraf analitik çerezleri açık rıza dışında değerlendirilebilir. Yurt dışı aktarım ayrıca değerlendirilir. → `references/kvkk.md`
- **Üstü çizili fiyatı neye göre yazarım?** Mal satışında indirimden önceki 10 gün içinde, aynı kanalda uygulanan en düşük fiyat. → `references/indirim-ve-fiyat.md`
- **Influencer paylaşımına ne yazmalı?** "Reklam" veya "Tanıtım" ifadesi ve reklam verenin adı veya belirlenen açıklamalardan biri; ilk ekranda, diğer etiketlerden önce. "#işbirliği" tek başına yetmez; platformun "ücretli ortaklık" etiketinin yeterliliği Yönetmelik metnine göre zayıf, güvenli yol "Reklam" veya "Tanıtım" yazmak. → `references/reklam-ve-etkileyici.md`
- **Rakiple karşılaştırma yapabilir miyim?** Koşullu olarak evet, ama rakibin adı, markası, logosu veya diğer ayırt edici unsurları kullanılmadan (kendi sitendeki sayfalar dâhil) ve iddialar bağımsız belgeyle kanıtlanarak. → `references/reklam-ve-etkileyici.md`
- **Dijital üründe cayma hakkı var mı?** Anında ifa edilen hizmet ve anında teslim edilen gayrimaddi mallarda ve tüketicinin onayıyla ifasına başlanan hizmetlerde cayma hakkı kullanılamaz. "Ücretsiz deneme" deyip kart bilgisi alarak süre sonunda otomatik ücretli aboneliğe geçirmek Reklam Kurulu kararlarında yanıltıcı bulundu; onay biçimi hâlâ teyit gerektiriyor. → `references/tuketici-ve-abonelik.md`
- **Veri sızdı; kime, ne kadar sürede bildirim yapılır?** Kurul'a, öğrenildiği andan itibaren gecikmeksizin ve en geç 72 saat içinde Kurul'un formuyla; etkilenen kişilere de belirlendikten sonra makul en kısa sürede, asgari bilgileri içeren sade bir bildirimle. → `references/kvkk.md`
- **Yıllık abonelik otomatik yenilenebilir mi?** Belirli süreli aboneliğin kendiliğinden aynı süre uzaması yasak; tüketicinin talebi veya onayı gerekir. İptal, kayıttan zor olamaz; 7 gün içinde işlenir. → `references/tuketici-ve-abonelik.md`
- **Instagram çekilişi için izin gerekir mi?** Kazanan kurayla belirleniyorsa kural olarak Milli Piyango İdaresi izni gerekir; başvuru cekilisevi.gov.tr üzerinden. "Takip et, beğen, etiketle" kurguları da izne tabidir; izinsiz çekilişlere erişim engeli uygulanıyor. Nakit, altın veya döviz ödül verilemez. → `references/cekilis-ve-kampanya.md`
- **Pazaryeri ödemelerimden neden kesinti yapılıyor?** 1/1/2025'ten beri gelir/kurumlar vergisi kesintisi uygulanıyor; oran %1, matrah satışın KDV hariç bedeli (Gelir Vergisi Genel Tebliği Seri No: 330). Muafiyet ve mahsup durumunu mali müşavirine sor. → `references/pazaryeri-ve-vergi.md`
- **Rakibin markasını Google Ads'te anahtar kelime yapabilir miyim?** Rakibin tescilli markası ETBİS'e kayıtlı alan adının ana unsuruysa, izni olmadan yapamazsın. Marka sahibi, hakkı olmayanın markasını internette alan adı veya anahtar sözcük olarak kullanmasını da yasaklayabilir. → `references/pazaryeri-ve-vergi.md`, `references/telif-ve-marka.md`
- **İnternette bulduğum fotoğrafı veya müziği kullanabilir miyim?** Kural olarak hayır: telif tescilsiz doğar ve kullanım izni yazılı olmalı, haklar tek tek sayılmalı. Müzikte besteci yanında icracı ve kayıt sahibinin izni de gerekir. Yapay zekâ çıktısının telif durumu hâlâ belirsiz; reklamda gerçek bir kişinin yapay zekâ kopyasıyla ürünü gerçeğe aykırı biçimde kullanıyor veya tavsiye ediyor izlenimi vermek ise yasak. → `references/telif-ve-marka.md`, `references/reklam-ve-etkileyici.md`
- **Sağlık, kripto, alkol veya avukatlık hizmeti reklamı yapabilir miyim?** Sektöre göre tümden yasak (alkol, tütün, avukat), izne bağlı (kripto platformu, sigorta acenteliği, emlak, yardım toplama) veya sıkı kurallı (kredi reklamı, sağlık hizmeti tanıtımı, sağlık beyanı) olabilir. → `references/sektorel-kisitlar.md`

## Çıktı biçimi

Bir mevzuat sorusuna cevap verirken:

1. **Kısa cevap** (1-2 cümle): yapılabilir / koşullu / yapılamaz / doğrulanmadı.
2. **Ne yapmalı**: kullanıcının işini bitiren somut adımlar, metin veya kurgu (ör. onay kutusu metni, başvuru takvimi, reklam etiketi). Soru hukukun yanında uygulama da istiyorsa (çerez bandı kodu, kampanya metni, ölçüm kurulumu) yalnız hukukta kalma: ilgili skill'i de (ör. `analitik`, `donusum-takibi`, `metin-yazarligi`, `reklam-kreatifi`) açıp uygulanabilir çıktıyı ver.
3. **Koşullar**: yalnız soruyla ilgili olanlar, kısa maddeler hâlinde.
4. **Netleşmeyen noktalar**: `references/teyit-gerekenler.md`'de açık duran konular varsa kullanıcıya dosya veya madde numarası vermeden, sade bir cümleyle ve kime sorulacağıyla söyle.
5. **Kaynaklar**: kanun veya yönetmelik adı ve madde, tek liste; altında tek satır doğrulama tarihi aralığı.
6. Hukuki tavsiye notu.

## Diğer skill'ler bu skill'e nasıl bağlanır

Madde numarası, süre, oran, ceza tutarı ve doğrulama tarihi yalnız bu skill'in `references/` dosyalarında tutulur; tek doğru kaynak burasıdır. Diğer skill'ler mevzuat ayrıntısını kendi içinde tekrar etmez. Bir mevzuat noktasına geldiklerinde üç şey yazarlar:

1. Kuralın kısa, sayı içermeyen özeti ("mevzuattaki süre", "indirimden önceki dönem" gibi),
2. `pazarlama:pazarlama-mevzuati` bağlantısı ve ilgili referans dosyası (bkz. `references/<dosya>.md`); kaynak, bu bağlantıdır,
3. "Hukuki tavsiye değildir" notu.

Madde numarası, süre, tutar veya doğrulama tarihi diğer skill'lere yazılmaz; mevzuat değiştiğinde yalnız buradaki dosya güncellenir. Biçim:

> İndirim reklamındaki "önceki fiyat", mevzuatta belirlenen dönem içinde aynı kanalda uygulanan en düşük fiyata göre belirlenir. Ayrıntı: `pazarlama:pazarlama-mevzuati` (bkz. `references/indirim-ve-fiyat.md`). Hukuki tavsiye değildir.

Kullanıcıya cevap verirken Claude, kaynağı (kanun veya yönetmelik adı, madde) ve doğrulama tarihini ilgili referans dosyasındaki `Kaynak:` ve `Doğrulama:` satırlarından alıp cevabın sonundaki Kaynaklar listesinde aktarır; bunları kendisi üretmez.

Kullanıcının projesinde `.agents/urun-pazarlama.md` (yoksa `.agents/product-marketing.md`) varsa önce onu oku: işletmenin e-ticaret, abonelik/SaaS veya mobil uygulama olması hangi referansın öne çıkacağını belirler. Pazaryeri ürün kartı ve marj hesabı için `pazarlama:pazaryeri-listeleme`, SMS ve WhatsApp akışları için `pazarlama:sms-ve-whatsapp` kullanılır.

## Yapılmayacaklar

- Madde numarası, süre, oran veya ceza tutarı tahmin etmek.
- `references/teyit-gerekenler.md` içindeki bir konuda kesin hüküm vermek.
- Ön bilgilendirme, cayma hakkı bilgisi, KVKK aydınlatması veya ticari ileti onayı gibi yasal adımları "dönüşümü artırmak için" kaldırmayı önermek; yalnız sunuluş biçimini sadeleştirmeyi önermek.
- Önceden işaretli onay kutusu, sahte geri sayım, gerçekte uygulanmamış "eski fiyat", satın alması doğrulanmamış yorum önermek.
- Belirli bir işletme için kesin hukuki görüş vermek; bu iş hukukçunun veya mali müşavirin işidir.

## Güncelleme

Mevzuat değiştiğinde ilgili referans dosyasındaki maddeyi düzelt, `Doğrulama:` tarihini güncelle ve `metadata.version`'ı artır. Doğrulanan bir `teyit-gerekenler.md` maddesini ilgili dosyaya taşı. Her yıl yeniden belirlenen bir tutarın (idari para cezası, başvuru bedeli, parasal sınır, faiz oranı) satırının sonuna `<!-- yillik: YYYY -->` koy; tablo satırında işaret son hücrenin içine yazılır. Yıl değişince doğrulayıcı bu satırları uyarı olarak listeler.

> Türkiye'ye özel skill. marketingskills-tr. Made By FALCREB
