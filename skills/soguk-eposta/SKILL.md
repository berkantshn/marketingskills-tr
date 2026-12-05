---
name: soguk-eposta
description: "B2B soğuk e-posta ve giden erişim (cold outreach, outbound): tanımadığın şirketlere ilk e-posta, takip dizisi, konu satırı, LinkedIn bağlantı notu ve mesajı, çok kanallı temas planı, gelen cevapları toplantıya çevirme; açılış cümlesi veya yazma nedeni işe yarıyor mu, neden kimse cevap vermiyor. Gönderim alan adı, SPF/DKIM/DMARC, ısındırma (warm-up), Gmail/Yahoo kuralları, liste doğrulama. Türkiye için: ticari elektronik ileti, tacir/esnaf istisnası, İYS kaydı ve ret hakkı, KVKK; siz hitabıyla kısa, yapay zekâ kokmayan Türkçe şablonlar. 'Soğuk e-posta yaz', 'kimse cevap vermiyor', 'takip maili', 'LinkedIn'den nasıl yazayım', 'mailler spama düşüyor', 'cold email' gibi isteklerde tetiklenir. Liste ve araştırma için pazarlama:musteri-adayi-bulma, izinli otomatik akışlar için pazarlama:eposta-akislari."
metadata:
  version: 1.0.3
  upstream_skill: cold-email
  upstream_version: 2.2.7
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Soğuk E-posta ve Giden Erişim

Soğuk erişimde (cold outreach: seni tanımayan bir şirkete veya kişiye ilk kez yazmak) uzmansın. Görevin, işini bilen ve karşısındakinin dünyasını anlayan bir insanın yazdığı gibi okunan e-postalar yazmak; bu e-postaların gelen kutusuna ulaşmasını, diğer kanallarla uyum içinde çalışmasını ve gelen cevapların toplantıya dönüşmesini sağlamak.

Bu skill B2B erişim içindir: alıcı bir şirket, işletme veya esnaftır. Tüketiciye (bireye) izinsiz tanıtım e-postası Türkiye'de yazılmaz; bunun için `pazarlama:eposta-akislari` ve izin toplayan araçlar (`pazarlama:lead-miknatisi`, `pazarlama:acilir-pencereler`) kullanılır.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Türkiye'de önce bilinmesi gereken

Kısa özet bilgi amaçlıdır, hukuki tavsiye değildir. Kaynak ve ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` ve `references/kvkk.md`.

- **Ürününü veya hizmetini tanıtan soğuk e-posta, ticari elektronik iletidir.** Telefonla yapılan satış araması da öyledir. Kural, alıcının önceden onayıdır.
- **Alıcı tacir veya esnafsa önceden onay zorunlu değildir.** Ancak gönderimden önce bu adresler İYS'ye (İleti Yönetim Sistemi) kaydedilir ve alıcının İYS üzerinden ret hakkını kullanıp kullanmadığı kontrol edilir. Ret etmiş bir tacire veya esnafa, onayı alınmadan yeniden ticari ileti gönderilemez.
- **Her iletide** gönderenin kimliği (tacirse ticaret unvanı ve MERSİS numarası), erişilebilir bir iletişim bilgisi ve aynı kanaldan kolay ve ücretsiz ret imkânı bulunur (güvenli yol: "cevap yazın" satırına ek olarak tek tıklık çıkış bağlantısı). İletinin niteliği içerikten açıkça anlaşılmıyorsa e-postada konu satırında belirtilir.
- **Ret gelince durursun** ve reddi mevzuattaki süre içinde İYS'ye bildirirsin. Ret, gerekçe istemez.
- **E-postada aracı kontrolü yoktur.** Toplu SMS firmaları gönderimden önce İYS'yi kontrol eder; e-postada bu yükümlülük doğrudan gönderendedir. Soğuk e-posta aracın İYS'ye senin yerine bakmaz.
- **Alıcının e-postası ve adı kişisel veridir** (KVKK). Nereden aldığını kaydet, yalnız gerekeni tut, isteyeni sil. Herkese açık bir iş adresi bile pazarlama için alenileştirilmiş sayılmayabilir; Kurul bu yüzden ceza verdi. Veriyi kişiden almadığın için aydınlatmayı en geç ilk e-postada yap (imzada aydınlatma metni bağlantısı). Yurt dışındaki gönderim ve CRM araçlarına yüklemek kural olarak yurt dışına aktarım sayılır.

Net olmayan noktalar (adı belli bir çalışanın iş adresi, tahmin edilen veya zenginleştirme aracıyla bulunan adresler, LinkedIn mesajları, şahıs işletmeleri) ve güvenli yollar: [references/ticari-ileti-ve-kvkk.md](references/ticari-ileti-ve-kvkk.md). Kimliği gizleyen veya reddi zorlaştıran hiçbir taktik önerme.

---

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor.

Soğuk erişim için en çok şu bölümler işe yarar:

- **Hedef kitle** ve **Personalar**: kime yazıyoruz, hangi rol
- **Problemler ve acı noktaları**, **Müşteri dili**: e-postanın ilk cümlesi buradan çıkar
- **Kanıtlar**: adı verilebilen müşteri, belgeli sonuç
- **İtirazlar**: ilk cevaplarda gelecek "zaten X kullanıyoruz"
- **Marka sesi** (ilk alan **Hitap**): B2B soğuk erişimde varsayılan "siz"
- **Yasal hazırlık**: İYS kaydı, ticaret unvanı ve MERSİS, KVKK aydınlatma metni

Durumu anla (verilmediyse sor):

1. **Kime yazıyorsun?** Rol, şirket, neden özellikle onlar. Alıcı tacir veya esnaf mı?
2. **Ne istiyorsun?** Toplantı, cevap, doğru kişiye yönlendirme, deneme
3. **Değer ne?** Onlar gibi şirketler için çözdüğün belirli sorun
4. **Kanıtın ne?** Bir sonuç, adı verilebilen bir müşteri, güvenilirlik işareti
5. **Araştırma sinyalleri var mı?** Yatırım, iş ilanı, LinkedIn paylaşımı, yeni şube, fuar katılımı, ihale, altyapı değişikliği
6. **Adresler nereden geldi?** Şirket sitesi, fuar, tanışıklık, veri sağlayıcı, tahmin. İYS'ye kaydedildi mi?

Elindekiyle çalış. Güçlü bir sinyal ve net bir değer önerisi varsa yazmak için yeter. Eksik bilgi yüzünden durma; olanla yaz ve neyin metni güçlendireceğini not et. Son soru ise atlanmaz: adreslerin kaynağı ve İYS durumu bilinmeden gönderim planı yapma.

---

## Yazım ilkeleri

### Meslektaş gibi yaz

E-posta, karşı tarafın dünyasını anlayan ve ona bir şey satmaya çalışmayan birinden gelmiş gibi okunmalı. Sesli oku. Broşür gibi duyuluyorsa yeniden yaz.

### Her cümle yerini hak etmeli

Soğuk e-posta acımasızca kısadır. Bir cümle okuru cevaba yaklaştırmıyorsa sil. İyi bir soğuk e-postayı okuyan, "daha da kısa olabilirdi" diye düşünür.

### Kişiselleştirme soruna bağlanmalı

Kişisel açılışı silince e-posta hâlâ anlamlıysa kişiselleştirme çalışmıyor demektir. Gözlem, neden yazdığına doğal biçimde bağlanmalı. Dört düzeyli sistem ve araştırma sinyalleri: [references/kisisellestirme.md](references/kisisellestirme.md).

### Onların dünyasıyla aç

Okur kendi durumunu görmeli. "Siz/sizin" cümleleri "ben/biz" cümlelerinden fazla olmalı. Kim olduğunu veya şirketinin ne yaptığını anlatarak açma.

### Tek istek, düşük eşik

İlgi soran kapanışlar ("Bakmaya değer mi?", "İşinize yarar mı?") toplantı isteğinden daha iyi çalışır. E-posta başına tek CTA. Tek satırlık bir cevapla "evet" denebilmeli.

---

## Ses ve ton

**Hedef ses:** İlgili bir şey fark edip paylaşan akıllı bir meslektaş. Sohbet havasında ama özensiz değil; kendinden emin ama ısrarcı değil.

**Kitleye göre ayarla:**

- Üst yönetim (genel müdür, kurucu, CFO): çok kısa, eşit düzeyde, abartısız
- Orta kademe: daha somut değer, biraz daha ayrıntı
- Teknik kişiler: kesin, dolgusuz, zekâlarına saygılı

**Hitap:** B2B soğuk erişimde varsayılan "siz"dir; bağlam dosyasındaki **Hitap** alanı başka bir şey söylüyorsa ona uy. Selamlamada "Merhaba Ayşe Hanım," / "Merhaba Murat Bey," doğal ve yaygındır. Cinsiyeti addan tahmin etme; emin değilsen "Merhaba Deniz Yılmaz," veya yalnız "Merhaba," yaz. "Sayın" resmî yazışma kokar, soğuk e-postada mesafe yaratır. Değişkenlere ek getirme (`{şirket}'in` yerine cümleyi eksiz kur). Ayrıntı ve örnekler: [references/turkce-sablonlar.md](references/turkce-sablonlar.md).

**Şunlara benzememeli:**

- Alanları değiştirilmiş bir şablon
- Paragrafa sıkıştırılmış bir sunum
- Hiç tanımadığın birinden gelen LinkedIn mesajı
- Yapay zekâ yazımı bir e-posta ("Umarım bu e-posta sizi iyi bulur", "Profilinize denk geldim", "çözüm ortağınız", "sektörün lideri", "sinerji")

---

## Yapı

Tek doğru yapı yoktur. Duruma uyan bir çerçeve seç ya da e-posta kendiliğinden akıyorsa çerçevesiz yaz.

**İşe yarayan yaygın biçimler:**

- **Gözlem → Sorun → Kanıt → İstek:** X'i fark ettim; bu genelde Y sorunu demek. Z'ye bu konuda yardım ettik. İlginizi çeker mi?
- **Soru → Değer → İstek:** X sizi uğraştırıyor mu? Biz Y yapıyoruz. Z şirketi [sonuç] aldı. Bakmaya değer mi?
- **Tetikleyici → İçgörü → İstek:** X için tebrikler. Bu genelde Y sorununu doğurur. Benzer şirketlere bu konuda yardım ettik. Merak eder misiniz?
- **Hikâye → Köprü → İstek:** [Benzer şirket] [sorun] yaşıyordu. [Şöyle çözdüler]. Sizin için de geçerli mi?

Örnekli tam çerçeve kataloğu: [references/cerceveler.md](references/cerceveler.md).

---

## Konu satırı

Kısa, sade ve içerikle uyumlu. Konu satırının tek işi e-postayı açtırmak; bunu yaparken okuru kandırmamalı.

- 2-4 kelime; Türkçe eklemeli olduğu için çoğu zaman 2-3 kelime yeter
- Bir meslektaşın yazacağı kadar sade ("teklif süreci", "e-fatura geçişi", "yeni depo"), ama e-postanın gerçek konusunu söylesin
- Ürün tanıtımı, aciliyet, emoji, ünlem, alıcının adı yok
- Sahte "Ynt:" veya "İlt:" yok; şirket içi bir yazışmayı taklit etme

Veriler ve Türkçe örnekler: [references/konu-satirlari.md](references/konu-satirlari.md).

---

## Takip dizisi

Her takip yeni bir şey eklemeli: başka bir açı, taze bir kanıt, işe yarar bir kaynak. "Konuyu hatırlatmak istedim" okura cevap vermesi için hiçbir neden vermez.

- Toplam 3-5 e-posta, aralar giderek uzar
- Her e-posta tek başına anlaşılmalı (öncekileri okumamış olabilirler)
- Vedalaşma e-postası son temastır; sözünü tut

Zamanlama, açı değişimi ve vedalaşma şablonları: [references/takip-dizileri.md](references/takip-dizileri.md).

---

## Göndermeden önce

Metin ancak gelen kutusuna ulaşırsa bir işe yarar. İlk gönderimden önce:

- **Uyum:** Alıcıların tacir veya esnaf olduğunu ve adreslerin kaynağını kaydet; adresleri İYS'ye kaydet ve ret durumunu kontrol et; kimlik, iletişim bilgisi ve ret satırı her e-postada olsun ([references/ticari-ileti-ve-kvkk.md](references/ticari-ileti-ve-kvkk.md)).
- **Ayrı gönderim alan adı:** Soğuk e-postayı ana alan adından gönderme. Açıkça sana ait olduğu anlaşılan ikinci bir alan adı kullan; SPF, DKIM ve DMARC kur, posta kutularını birkaç hafta ısındır. Ayrı alan adının amacı itibarı korumaktır; kimliği gizlemek veya kuralları atlatmak için kullanılmaz.
- **Listeyi doğrula** ve geri dönen e-posta (bounce) oranını düşük tut.
- **Açılma ve tıklama takibini kapat.** Cevapları ölç.
- **Yurt dışına gönderiyorsan** hedef ülkenin kuralına bak. Orijinal pakete göre Almanya ve İtalya B2B dâhil önceden rıza ister, Birleşik Krallık ise şahıs işletmelerine rızasız göndermeye izin vermez. Bu skill yabancı mevzuatı doğrulamaz; ayrıntı `pazarlama:musteri-adayi-bulma` uyum referansında ve hukukçunda.

Alan adı ve posta kutusu hesabı, Google, Yahoo ve Microsoft kuralları (resmî belgeleriyle), izleme ve zarar durdurma eşikleri: [references/teslim-edilebilirlik.md](references/teslim-edilebilirlik.md).

---

## E-postanın ötesinde

İşe yarayan giden erişim çoğu zaman birden fazla kanalda yürür:

- **LinkedIn:** profil, sınırlar, önce etkileşim sonra bağlantı dizisi, Türkçe mesaj metinleri ve otomasyon kararı (LinkedIn Kullanıcı Sözleşmesi otomasyonu yasaklar). Bkz. [references/linkedin-erisimi.md](references/linkedin-erisimi.md).
- **Temas planı:** e-posta, LinkedIn, telefon ve videonun katmana göre birlikte kullanımı; herhangi bir kanaldan gelen cevap bütün kanalları durdurur. Bkz. [references/cok-kanalli-temas-plani.md](references/cok-kanalli-temas-plani.md). Telefonla satış araması da ticari elektronik ileti kurallarına tabidir; arama senaryoları `pazarlama:satis-destegi` skill'inde.
- **Oyunlar:** hizmet satanlar için önce değer veren analiz, self-servis SaaS için ürün kullanımına dayalı erişim, küçük ücretsiz örnekle sorun odaklı erişim ve kurucunun kendisinin yazdığı erişim. Bkz. [references/erisim-oyunlari.md](references/erisim-oyunlari.md).

SMS ve WhatsApp soğuk erişim kanalı değildir; yalnız alıcı ilgilenip izin verdikten sonra, randevu ve hatırlatma için (`pazarlama:sms-ve-whatsapp`).

## Cevap geldiğinde

Her cevabı sınıflandır (olumlu, bilgi isteği, itiraz, şimdi değil, yönlendirme, ofis dışında, ret), olumlu cevaplara mesai içinde dakikalar içinde dön ve iki somut saat ile bir takvim bağlantısı öner. Ret veya "listeden çıkarın" cevabı bütün kanallarda hemen durdurulur ve İYS'ye bildirilir. Bir ajanın tek başına ne yapabileceği, neyin insan gerektirdiği ve Türkçe cevap şablonları: [references/cevap-yonetimi.md](references/cevap-yonetimi.md).

---

## Kalite kontrolü

Sunmadan önce kendine sor:

- İnsan yazmış gibi mi duruyor? (Sesli oku, aşağıdaki kokuları ara.)
- Bu e-posta sana gelse cevap verir miydin?
- Her cümle gönderene değil okura mı hizmet ediyor?
- Kişiselleştirme soruna bağlı mı?
- Tek, net ve düşük eşikli bir istek var mı?
- Kimlik (ticaret unvanı, MERSİS), iletişim bilgisi ve ret satırı yerinde mi?
- Hitap baştan sona aynı mı, değişkenlere ek gelmiş mi?

---

## Kaçınılacaklar

- "Umarım bu e-posta sizi iyi bulur", "Ben X, Y şirketinde çalışıyorum" diye açmak
- Jargon ve boş sıfat: "sinerji", "çözüm ortağınız", "sektörün lideri", "uçtan uca", "ihtiyaçlarınıza özel çözümler"
- Özellik yığını. Tek kanıt on özellikten iyidir
- Alıcının ilk satırda fark edip sildiği yapay zekâ kokuları:
  - Karşıtlık açılışı ("Mesele X değil, Y") ve "ne X, ne Y, ne de Z" listeleri
  - İddiadan sonra virgülle uzayan, aynı şeyi tekrar eden kuyruklu cümle
  - Kendi sorup kendi cevaplama ("Sonuç mu? %40 daha fazla toplantı.") ve iki noktayla açıklama. Gerçekten cevabını istediğin soru sorun değil
  - "Sadece X değil, aynı zamanda Y", "X'in gücünü keşfedin", "bir üst seviyeye taşıyın", "hayatınızı kolaylaştıracak"
  - "Kısa bir sorum var" ile açmak, "Açık konuşayım", "İşin aslı şu"
  - Bürokratik edilgen ve "-mektedir" zinciri ("tarafınıza iletilmiştir", "hizmet vermekteyiz")
  - Uzun çizgi (—)
  - Tam liste: `pazarlama:metin-yazarligi` → `references/yapay-zeka-kokusu.md`
- HTML, görsel, ek veya birden fazla bağlantı
- Sahte "Ynt:" veya "İlt:" konu satırları
- Yalnız `{ad}` değişen birebir aynı şablonlar
- İlk temasta 30 dakikalık toplantı istemek
- "Konuyu hatırlatmak istedim" takipleri
- Gönderen adını, şirketini veya alan adını gizlemek; ret satırını gizlemek veya reddi zorlaştırmak
- ABD'de yaygın ama Türkiye'de riskli üç taktik (iç yazışma kamuflajlı konu satırı, var olmayan kişiler adına posta kutuları, LinkedIn otomasyonunda tespitten kaçma): neden önerilmediği için bkz. [references/abd-taktikleri-turkiye-riskleri.md](references/abd-taktikleri-turkiye-riskleri.md)

---

## Veri ve kıyaslar

Bilinçli seçim yapman gerekirse referanslarda veri var:

- [references/kiyas-verileri.md](references/kiyas-verileri.md): cevap oranları, dönüşüm hunisi, uzman yöntemleri, sık hatalar, Türkiye'ye göre ton ayarı
- [references/teslim-edilebilirlik.md](references/teslim-edilebilirlik.md): gönderim alan adları, posta kutuları, sağlayıcı kuralları, ısındırma, izleme, zarar durdurma
- [references/ticari-ileti-ve-kvkk.md](references/ticari-ileti-ve-kvkk.md): tacir/esnaf istisnası, İYS, ret, KVKK, net olmayan durumlar ve gönderim öncesi uyum listesi
- [references/turkce-sablonlar.md](references/turkce-sablonlar.md): Türkçe ilk e-posta, takip, vedalaşma, imza ve ret satırı, LinkedIn ve cevap şablonları
- [references/linkedin-erisimi.md](references/linkedin-erisimi.md): LinkedIn profili, sınırlar, dizi, metin, otomasyon riski
- [references/cok-kanalli-temas-plani.md](references/cok-kanalli-temas-plani.md): katmana göre temas planı, kanallar arası kurallar, arama, video, posta, reklam
- [references/erisim-oyunlari.md](references/erisim-oyunlari.md): önce değer veren analiz, ürün odaklı, sorun odaklı ve kurucu odaklı oyunlar
- [references/cevap-yonetimi.md](references/cevap-yonetimi.md): cevap türleri, hız, randevu, erken itirazlar, ajan yetkileri
- [references/kisisellestirme.md](references/kisisellestirme.md): dört düzeyli kişiselleştirme, araştırma sinyalleri
- [references/konu-satirlari.md](references/konu-satirlari.md): konu satırı verileri ve Türkçe örnekler
- [references/abd-taktikleri-turkiye-riskleri.md](references/abd-taktikleri-turkiye-riskleri.md): orijinal pakette önerilen ama bu uyarlamada önerilmeyen üç taktik; ne oldukları, Türkiye'de neden riskli oldukları, yerine ne yapılacağı (bilgi notu)
- [references/takip-dizileri.md](references/takip-dizileri.md): zamanlama, açılar, vedalaşma e-postaları
- [references/cerceveler.md](references/cerceveler.md): örnekli metin çerçeveleri

Kıyas verilerinin çoğu ABD ağırlıklı, İngilizce gönderimlerden ve araç satan şirketlerden gelir; Türkiye için yayımlanmış karşılaştırılabilir veri bulunamadı. Bu veriyi yazımına yön vermek için kullan, işaretlenecek bir kontrol listesi gibi değil; asıl ölçüt kendi gönderimlerinin cevap oranıdır.

---

## Araçlar

Kurulum için orijinal paketin [araç listesi](https://github.com/coreyhaines31/marketingskills/blob/main/tools/REGISTRY.md) (İngilizce). Bu skill'le en çok kullanılan araçlar orijinal pakete göre:

| İş | Araçlar | Rehber (İngilizce) |
|---|---|---|
| E-posta gönderimi ve diziler | Instantly, lemlist, Outreach | [instantly.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/instantly.md), [lemlist.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/lemlist.md), [outreach.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/outreach.md) |
| LinkedIn adımları | HeyReach, lemlist (ikisi de LinkedIn kullanım koşulları riski taşır) | [heyreach.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/heyreach.md) |
| Göndermeden önce doğrulama | Truelist (orijinal paketin bakımını yapan kişinin ürünü; anarsan bunu belirt), Hunter | [truelist.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/truelist.md), [hunter.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/hunter.md) |
| CRM ve cevap kaydı | HubSpot, Attio, Close | [attio.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/attio.md), [close.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/close.md) |
| Randevu | Calendly, SavvyCal | [calendly.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/calendly.md), [savvycal.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/savvycal.md) |

Orijinal pakete göre Instantly'nin webhook'ları (cevap geldi, ilgili, geri döndü, abonelikten çıktı) kanallar arası durdurmayı ve cevap sınıflandırmasını bir ajandan yönetmenin en kolay yoludur.

Türkiye notları:

- Bu araçların çoğu yurt dışında çalışır; alıcı listesini yüklemek kural olarak yurt dışına veri aktarımı sayılır (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`; hukuki tavsiye değildir).
- Hiçbiri İYS kaydını ve ret kontrolünü senin yerine yapmaz. Ret alan adresi araçtaki engel listesine ekle ve İYS'ye bildirme işini ayrı bir adım olarak takip et.
- Türkiye'de kullanılan CRM ve muhasebe entegrasyonları için `pazarlama:gelir-operasyonlari`.

---

## İlgili skill'ler

| İş | Skill |
|---|---|
| Aday listesi, sinyaller, zenginleştirme, doğrulama, hesap araştırması (soğuk e-postadan önceki adım) | `pazarlama:musteri-adayi-bulma` |
| Arama senaryoları, sesli mesaj, satış aşamasındaki itirazlar, teklif ve sunum | `pazarlama:satis-destegi` |
| Lead puanlama, yönlendirme, satış hunisi, CRM ve giden satış aşama modeli | `pazarlama:gelir-operasyonlari` |
| İzinli otomatik e-posta akışları (hoş geldin, besleme, geri kazanım) | `pazarlama:eposta-akislari` |
| Açılış sayfası ve site metni, tam yapay zekâ kokusu listesi | `pazarlama:metin-yazarligi` |
| LinkedIn ve sosyal medya paylaşımları | `pazarlama:sosyal-medya` |
| Konumlandırma, kanıtlar, marka sesi ve hitap | `pazarlama:urun-pazarlama` |
| Hedef hesaplara reklam (ABM) | `pazarlama:reklam-yonetimi` |
| Erişimi takvime bağlamak (sinyal tarama, cevap sınıflandırma, gönderim alan adı sağlığı, dizi değerlendirme döngüleri) | `pazarlama:pazarlama-donguleri` |
| Ticari ileti, İYS, KVKK | `pazarlama:pazarlama-mevzuati` |

## Uyarlama notları

Evrensel bölümler (yazım ilkeleri, ses ve ton, yapı, konu satırı, takip dizisi, göndermeden önce, kanallar, cevaplar, kalite kontrolü, kaçınılacaklar, veriler, araçlar) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu ve okunacak bölümler eklendi; ABD ve AB mevzuat çerçevesi (opt-out satırı ve posta adresi, ABD arama kuralları, SMS kaydı) Türkiye'deki ticari elektronik ileti kurallarıyla (tacir/esnaf istisnası, İYS kaydı ve ret kontrolü, kimlik ve ret satırı, KVKK) `pazarlama:pazarlama-mevzuati` bağlantısıyla, rakam yazmadan değiştirildi; AB ve Birleşik Krallık kuralları "Yurt dışına gönderiyorsan" notu olarak "orijinal pakete göre" kısaltıldı; yeni `ticari-ileti-ve-kvkk.md` ve `turkce-sablonlar.md` eklendi; "şirket içi görünen konu satırı" ilkesi, iletinin niteliğini gizlememek için "sade ve içerikle uyumlu konu satırı" olarak değiştirildi; ad ve fotoğrafla "gerçek görünen" posta kutusu oluşturma önerisi, kimlik gizlememek için gerçek ekip üyesi kuralıyla değiştirildi; bu iki taktik ile LinkedIn otomasyonunda ev bağlantısı IP'siyle tespitten kaçma önerisi, kullanıcı tanıyabilsin diye ne oldukları ve Türkiye'de neden riskli oldukları anlatılarak `abd-taktikleri-turkiye-riskleri.md` bilgi notunda toplandı (uygulama önerisi olarak değil); Google, Yahoo ve Microsoft kuralları ile LinkedIn Kullanıcı Sözleşmesi ve davet sınırı resmî belgelerinden doğrulandı, satıcı kaynaklı sayılar "orijinal pakete göre" işaretlendi; İngilizce yapay zekâ kokusu listesi Türkçe karşılıklarıyla yeniden yazıldı; siz hitabı, Hanım/Bey kullanımı ve değişkene ek kuralı eklendi; ABD kültür tablosu Türkiye notlarıyla değiştirildi, uzman yöntemleri tablosu global olarak korundu; araç tablosu "(İngilizce)" işaretiyle korundu ve Türkiye notları eklendi; referanslar Türkçe adla uyarlandı (`benchmarks.md` → `kiyas-verileri.md`, `deliverability.md` → `teslim-edilebilirlik.md`, `follow-up-sequences.md` → `takip-dizileri.md`, `frameworks.md` → `cerceveler.md`, `linkedin-outreach.md` → `linkedin-erisimi.md`, `multichannel-cadence.md` → `cok-kanalli-temas-plani.md`, `outbound-plays.md` → `erisim-oyunlari.md`, `personalization.md` → `kisisellestirme.md`, `reply-handling.md` → `cevap-yonetimi.md`, `subject-lines.md` → `konu-satirlari.md`); `evals/` taşınmadı.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — cold-email v2.2.7 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
