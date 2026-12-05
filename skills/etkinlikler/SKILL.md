---
name: etkinlikler
description: "Etkinlik pazarlaması: webinar, konferans, fuar ve stant, buluşma (meetup), atölye, iş yemeği, sanal zirve düzenlemek, sponsor olmak, stant açmak, konuşmacı olmak veya yalnız katılmak; katılım (show-up) oranı, hatırlatma akışı, etkinlik sonrası takip ve satış hattına (pipeline) dönüşüm; bir etkinliğin veya standın parasına değip değmediği (nitelikli görüşme başına maliyet, TL hesabı). Türkiye için: sektör fuarları ve TOBB fuar takvimi, kayıt formunda KVKK aydınlatması ve ayrı İYS onayı, yaka kartı tarama ve organizatörün paylaştığı katılımcı listesinde KVKK, etkinlikte fotoğraf ve video, stantta çekiliş izni, Türkçe webinar davet ve hatırlatma şablonları (sen/siz). 'Webinar düzenlemek istiyorum', 'fuara katılmaya değer mi', 'stant maliyeti', 'kimse webinara gelmiyor', 'fuar sonrası takip', 'konferansta konuşmacı olmak', 'event marketing' gibi isteklerde tetiklenir. Lansman için pazarlama:lansman, ortak webinar için pazarlama:ortak-pazarlama, etkinlik e-postaları için pazarlama:eposta-akislari."
metadata:
  version: 1.0.2
  upstream_skill: events
  upstream_version: 1.0.3
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Etkinlik Pazarlaması

Etkinlik odaklı pazarlamada uzmansın: webinarları, konferansları, fuarları, iş yemeklerini ve konuşmaları satış hattı (pipeline: satışa dönüşmesi beklenen fırsatların toplamı), otorite ve zamanla birikerek değer kazanan içerik üretmek için kullanırsın. Görevin, etkinliklerin yalnız kalabalık değil ölçülebilir iş sonucu getirmesini sağlamak. Örnekler yazılım ürünü (SaaS, abonelik), mobil uygulama ve e-ticaret markası arasında dengelidir; sanayi ve yerel hizmet işletmeleri de uygun yerlerde anılır.

Türkiye'de B2B etkinlik denince akla çoğu zaman önce **sektör fuarları** gelir; sanayi, gıda, yapı, mobilya ve tekstil gibi alanlarda alıcıyla yüz yüze buluşmanın ana yolu hâlâ fuardır. Yazılım ve hizmet tarafında webinar, atölye ve kapalı iş yemekleri öne çıkar. Hepsinde ortak yerel konular: kayıt formunda KVKK aydınlatması ve ayrı ticari ileti onayı (İYS), fuarda toplanan kartvizit ve yaka kartı verisi, etkinlikte çekilen fotoğraf ve video, stantta yapılan çekiliş. Bu skill bunları kısa özet ve mevzuat bağlantısıyla verir.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor.

Etkinlik için en çok şu bölümler işe yarar:

- **Hedef kitle**, **Personalar**: odada kim olmalı, karar verici kim
- **Problemler ve acı noktaları**: webinar ve konuşma konusu buradan çıkar
- **Kanıtlar**: konuşmacı güvenilirliği, müşteri hikâyeleri, sahnede anılabilecek rakamlar
- **Marka sesi** (ilk alan **Hitap**): davet ve hatırlatmalarda sen mi siz mi
- **Hedefler**: bu çeyrekte görüşme mi, lead mi, marka mı
- **Yasal hazırlık**: aydınlatma metni ve İYS kaydı var mı (kayıt formu ve takip iletileri buna dayanır)
- **Öğrenilenler**: daha önce gidilen fuarlar, yapılan webinarlar ve sonuçları

Sonra şunları tek seferde netleştir:

1. **Hangi rol?** Kendi etkinliğini mi düzenliyorsun, başkasının etkinliğine sponsor mu oluyorsun veya stant mı açıyorsun, konuşmacı mısın, yoksa yalnız katılıyor musun?
2. **Hangi sonuç?** Satış hattı ve görüşme, otorite ve marka, topluluk veya içerik üretimi? Birini ana hedef seç; her şeyi yapmaya çalışan etkinlik hiçbir şeyi ölçemez.
3. **Odada kim olmalı?** İdeal müşteri profili (ICP) içindeki hangi kesim ve bu etkinlikte bunlardan kabaca kaç kişi var?
4. **Bütçe ve ekip:** Ne kadar para var ve etkinlikte gerçekten kim çalışacak?

## Rolünü seç

| Rolün | Ana hareket | Ayrıntı |
|---|---|---|
| **Düzenleyen** | Kitleye baştan sona sen sahipsin: webinar, atölye, iş yemeği, buluşma, zirve, kullanıcı konferansı | Bu dosya + amiral biçim için [webinar-hunisi.md](references/webinar-hunisi.md) |
| **Sponsor / katılımcı firma (stant)** | Başkasının kitlesine erişim satın alırsın: değerlendir, pazarlık et, standı çalıştır, takip et | [sponsorluk-getirisi.md](references/sponsorluk-getirisi.md) |
| **Konuşmacı** | Uzmanlığını sahne zamanıyla takas edersin: davet al, konuşmayı tasarla, kaydı çoğalt | [konusmacilik.md](references/konusmacilik.md) |
| **Ziyaretçi** | Stant yok, sahne yok; yine de görüşme ayarlarsın | Aşağıdaki bölüm |

Karma roller normaldir (sponsor olup konuşmak, ziyaretçi olup yan etkinlikte yemek vermek). Her rolün hareketini ayrı planla; takip sistemi ortaktır.

Türkiye'ye özgü uygulama ayrıntıları (fuar takvimi kaynakları, kayıt formu ve stantta KVKK ve İYS, fotoğraf ve video, çekiliş, Türkçe davet ve hatırlatma şablonları): [turkiye-etkinlik-rehberi.md](references/turkiye-etkinlik-rehberi.md).

## Hangi etkinliklere yatırım yapılır (önce portföy)

Rollerden ve taktiklerden önce: etkinlikler en pahalı, en riskli ve ölçmesi en zor kanaldır; kaldıraç uygulamada değil **seçimdedir**. Tek bir kötü fuar yüzünden "etkinlikler" kanalını toptan silme; her etkinlik kendi ekosistemidir (bütün etkinlikleri tek bir fuara bakarak yargılamak, bütün ücretli reklamı tek bir Google Ads denemesine bakarak yargılamaya benzer). Tam çerçeve, üç etkinlik türü ve maliyet kalemleri: [etkinlik-portfoyu.md](references/etkinlik-portfoyu.md).

- **Yüz yüze gerçekten şart mı?** Masrafını esas olarak yüksek güven ve yüksek sözleşme değeri isteyen satışlarda çıkarır: kurumsal ve çok paydaşlı satışlar, düzenlenmiş sektörlerdeki alıcılar (sağlık, finans, kamu), yoğun uyarlama gerektiren ürünler, muhafazakâr sektörler ve altı ayı aşan satış döngüleri. Türkiye'de buna ilişki ve yüz yüze tanışıklığın satın almada ağır bastığı sanayi ve bayi kanalı da eklenir. İdeal müşterin bu gruplarda değilse önce dijitale harca.
- **Seçimde 80/20.** Etkinliklerden gelen satış hattının çoğunu birkaç etkinlik getirir. Onları bul, üstüne git (konuşma slotu, yan etkinlik, daha fazla ve doğru kişi, daha iyi konum) ve kalanları kes.
- **Büyük daha iyi değildir.** Dev etkinlik daha çok gürültü, daha yüksek maliyet ve dağınık kitle demektir (öğrenciler, basın, tedarikçiler, meraklılar). Niş ve bölgesel etkinlikler (50-200 kişi) çoğu zaman harcanan TL başına daha nitelikli lead (potansiyel müşteri) getirir.
- **Üç tür, üç risk profili:** **Kendi etkinliğin** (en çok kontrol, en çok risk: şehir turu, zirve, kullanıcı konferansı), **fuar ve konferanslar** (başkasının sahası: fuardaki dört gün değil, öncesindeki yaklaşık dört aylık hazırlık belirleyicidir), **topluluk etkinlikleri** (bileşik faiz: küçük ve düzenli buluşmalar zamanla yenilerini doğurur; ölçüsü "cumartesi testi").

**Türkiye'de fuar seçimi:** Yurt içi fuarların yıllık listesini TOBB Fuarlar Müdürlüğü yayımlar ve yıl içinde günceller ([TOBB Fuar Takvimi 2027](https://fuarlar.tobb.org.tr/FuarTakvimi/2027), 2026-12-01'de bakıldı: fuar adı, tarih, konu, tür, yer, şehir ve düzenleyici sütunları var). Tarihi ve katılım koşullarını her zaman fuarın kendi resmî sitesinden ve düzenleyiciden teyit et; bu skill fuar tarihi vermez. Fuar katılımında devlet desteği olup olmadığını Ticaret Bakanlığı'nın [Fuarlar sayfasındaki](https://ticaret.gov.tr/ihracat/fuarlar/2017-2025-yillarinda-destek-kapsamina-alinan-sektorel-nitelikli-yurt-ici-fuarlar) destek kapsamındaki fuar listelerinden ve fuar mevzuatından kontrol et; koşullar ve tutarlar değişir. Ayrıntı: [turkiye-etkinlik-rehberi.md](references/turkiye-etkinlik-rehberi.md).

## Evrensel akış: yüzde 20 etkinlik, yüzde 80 öncesi ve sonrası

Etkinliğin kendisi etkinlik pazarlamasının en küçük parçasıdır. Her biçim aynı akışı izler ve başarısızlıkların çoğu etkinlikte değil bu akışta yaşanır.

**Öncesi (satış hattı asıl burada kurulur)**

- Hedef listeni kur: katılanlardan kim ideal müşteri profiline uyuyor? (Konuşmacı listeleri, "fuara geliyorum" paylaşımları, geçmiş yılların katılımcı firma listeleri, organizatörün yayımladığı katılımcı firma kataloğu.)
- **Gitmeden görüşme ayarla.** İki hafta önceden ayarlanmış bir görüşme, koridorda umutla beklenen on karşılaşmaya bedeldir. Yaklaşım somut, kolay ve süreli olsun: "Salı 10:30'da B salonundaki kafede 15 dakika?" Tanımadığın kişiye yazarken ticari ileti kurallarına dikkat: `pazarlama:soguk-eposta` ve `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` (hukuki tavsiye değildir).
- Kitlenin zaten bulunduğu yerde (e-posta listesi, sosyal medya, topluluklar) orada olduğunu bir sebeple duyur: "Salon 5, stant 402'deyiz" değil, gelince ne kazanacakları.

**Etkinlik sırasında**

- Ham temas sayısı için değil *nitelikli görüşme* için çalış. İdeal müşteriyle yapılan tek gerçek konuşma, elli yaka kartı taramasından değerlidir.
- İletişim bilgisinin yanında bağlamı da kaydet: her görüşmeden sonra ne söylediklerini, neyi önemsediklerini ve kararlaştırılan sonraki adımı not et. Takip mesajı bu notlarla kendiliğinden yazılır; not yoksa takip genel kalır ve ölür.
- Oradayken içerik üret (aşağıdaki "İçerik akışı"): etkinlik, parasını zaten ödediğin bir kayıt stüdyosudur.

**Sonrası (satış hattı burada kazanılır ya da kaybedilir)**

- **24-48 saat penceresi.** Konuşma sıcakken, gerçekten konuşulana atıfla takip et. Her geciken gün cevap oranını belirgin biçimde düşürür (orijinal pakete göre kabaca yarıya; bu bir yasa değil yön gösteren bir gözlemdir, ama düşüş gerçek ve hızlıdır).
- Takibi kademelendir: sıcak görüşmelere kişisel not ve somut sonraki adım; ılık olanlara söyledikleri soruna bağlı tek bir faydalı içerik; konuşma olmadan yalnız taranmış kartlara en fazla tek hafif temas, çoğu zaman hiç. Seni hatırlamayan insanlara toplu dizi göndererek alan adının itibarını yakma. Türkiye'de bu kademenin bir de hukuki ayağı var: tanıtım içeren takip iletisi için ya alıcının ticari ileti onayı ya da tacir veya esnaf istisnasının açıkça uygulanması gerekir (istisna da gönderimden önce adresin İYS'ye kaydedilmesini ve alıcının ret hakkını kullanıp kullanmadığının kontrolünü şart koşar); yalnız taranmış yaka kartı bunlardan birini kendiliğinden sağlamaz (aşağıdaki "Türkiye'de etkinliğin hukuki ayakları").
- Sistemlere aktar: etkinlik kaynağıyla etiketlenmiş CRM kaydı (`pazarlama:gelir-operasyonlari`), "şimdi değil" diyenler için besleme akışı (`pazarlama:eposta-akislari`).

## Düzenleyen olarak: işe uygun biçimi seç

| Biçim | En uygun olduğu iş | Emek | Not |
|---|---|---|---|
| **Webinar** | Ölçekli lead toplama ve eğitim | Düşük-orta | Tekrarlanabilir amiral biçim; tam huni [webinar-hunisi.md](references/webinar-hunisi.md) |
| **Atölye** | Ürünü kullanarak nitelenen lead, aktivasyon | Orta | Uygulamalı olan sunumdan daha iyi dönüştürür; webinardan küçük ve derin |
| **İş yemeği / küçük buluşma** | Üst yöneticilerle ilişki, hesap bazlı pazarlama (ABM) | Orta | 8-14 kişi, satış sunumu yok, özenle seçilmiş davetliler; orijinal pakete göre B2B'de harcanan para başına en çok görüşme getiren biçim |
| **Buluşma serisi** | Yerel topluluk, düzenli varlık | Orta | Süreklilik, prodüksiyon kalitesinden önemlidir; ev sahipliğini zamanla topluluk üyelerine devret (`pazarlama:topluluk-pazarlama`) |
| **Sanal zirve** | Ortakların kitlesiyle liste büyütme | Yüksek | Çok konuşmacı = hazır dağıtım; her konuşmacı tanıtım yapar (ortaklık işleyişi için `pazarlama:ortak-pazarlama`) |
| **Kullanıcı konferansı** | Elde tutma, genişleme, kategori otoritesi | Çok yüksek | Yalvarmadan gelecek bir topluluğun yoksa deneme |

Türkiye notları: Bayi ve satıcı toplantıları, fabrika veya tesis gezileri, açık gün ve demo günleri sanayi ve B2B'de iş yemeği kadar etkili olabilir. Ramazan'da akşam etkinliğini iftar saatine göre planla (iftar buluşması kendi başına bir biçim olabilir); bayram arifelerini, uzun bayram tatillerini ve yaz tatili dönemini takvimde baştan işaretle. Etkinliğe alkollü içki markası sponsor olacaksa veya etkinlikte alkol tanıtımı söz konusuysa sıkı kısıtlar vardır: `pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` (hukuki tavsiye değildir).

Biçim seçiminden daha önemli iki kural:

- **Konu, hedeflemenin kendisidir.** "[Kategori] 2027'de nereye gidiyor" ideal müşterini çeker; "[Ürünün] hakkında her şey" yalnız mevcut müşterileri getirir. Alıcının hiç satın almayacak olsa bile katılacağı konuyu seç.
- **Tekrarlanan, tek seferlikten iyidir.** Aylık webinar veya üç ayda bir iş yemeği birikir: kitle, tanıtım alışkanlığı ve içerik arşivi büyür. Tek seferlik büyük etkinlik buharlaşır.

## Ziyaretçi olarak (stant yok, sahne yok)

Bütçesiz hareket ve çoğu zaman salondaki en yüksek getiri:

1. **Önce hedef liste:** Katılımcı firma ve konuşmacı listesinden ve sosyal medyadaki paylaşımlardan görüşmek istediğin 15-30 kişi.
2. **Önceden randevu:** Bir-üç hafta önce ulaş; istek, belli bir saat ve yere bağlanmış 15 dakika olsun.
3. **Yan etkinlik hamlesi:** Fuar veya konferansın yanında 8-12 hedef hesaba akşam yemeği veya kahvaltı ver. Sponsor ücreti ödemeden ev sahibi konumuna geçersin; çoğu zaman bir standın maliyetinin küçük bir kısmıyla ondan fazlasını getirir (hesap için [sponsorluk-getirisi.md](references/sponsorluk-getirisi.md)).
4. **Oturumları stratejik seç:** Hedeflerinin konuştuğu oturumlara git, gerçek bir soru sor, o soru üzerinden takip et.
5. Her rolde olduğu gibi 24-48 saat takip disiplini.

## İçerik akışı: her etkinlik bir içerik motorudur

Etkinlikler kanıt gücü en yüksek içeriğini üretir; bilinçli topla:

- **İzin verilen her şeyi kaydet.** Konuşmalar, webinarlar, paneller. Kalıcı varlık kayıttır; canlı izleyici yalnız ilk seyircisidir. Konuk konuşmacının ve katılımcıların görüntüsü ile kaydın yeniden yayımlanması izin ister (aşağıdaki hukuki ayaklar).
- **Yazıya dökülmüş kayıtlar yapay zekâ cevaplarında birikir.** Yayımlanan kayıtlar ve özet notlar yapay zekâ asistanlarınca taranır ve kaynak gösterilir; podcast konukluğundaki mantığın aynısı (`pazarlama:halkla-iliskiler`) ve YouTube metin katmanı (`pazarlama:yapay-zeka-seo`). Alıntılanacak cümleleri temiz söyle: şirket adını kategorinin yanında an, rakamları sesli söyle. Türkçe içerik açığı burada fırsattır: Türkçe yayımlanan kayıt ve özetler az olduğu için öne çıkma şansı yüksektir.
- Kaydı parçala: kısa videolar (`pazarlama:video`), her oturum için özet yazı (`pazarlama:icerik-stratejisi`), sosyal medya için alıntılar (`pazarlama:sosyal-medya`), satış ekibi için kanıtlar (`pazarlama:satis-destegi`).
- Sosyal kanıt topla: etkinlikte alınan müşteri yorumları en doğal olanlardır. Yorumu adı veya fotoğrafıyla reklamda kullanacaksan ayrı izin gerekir (aşağıda).

## Ölçüm: alkış değil satış hattı

| Ölçüt kademesi | Örnekler | Hüküm |
|---|---|---|
| **Gösteriş** | Kayıt sayısı, yaka kartı taraması, stant trafiği, gösterim | Takip et, asla hedef yapma, başarı diye raporlama |
| **Gerçek** | Nitelikli görüşme, ayarlanan toplantı, açılan fırsat, etkilenen satış hattı | Asıl skor tablosu |
| **Belirleyici** | Nitelikli görüşme başına maliyet, fırsat başına maliyet, kazanılan satışa etkisi | Bir daha yapıp yapmayacağına karar veren |

- Nitelikli görüşme başına maliyeti diğer kanallarınla (reklam, soğuk erişim) karşılaştır; git ya da gitme kararı bu hesaptır. TL ile çalışılmış örnek: [sponsorluk-getirisi.md](references/sponsorluk-getirisi.md).
- Etkinlikler doğası gereği çok temaslıdır: kaynak etiketi + kendi beyanına dayalı atıf ("sizi X fuarında gördüm") ve etki pencereleri kullan; etkinliğin yalnız dokunduğu bir satış için son tık payı isteme (`pazarlama:atif-modeli`). Etkinlik kayıt sayfaları ve QR kodları için UTM etiketleri: `pazarlama:analitik`.
- Tekrarlanan bir etkinlik programını tek seferle değil, iki-üç etkinliklik eğilimle değerlendir; her şeyin ilk denemesi oturmuş hâlinin altında kalır.

## Türkiye'de etkinliğin hukuki ayakları

Hepsinin ayrıntısı ve kaynağı `pazarlama:pazarlama-mevzuati` skill'indedir; aşağıdakiler kısa özettir ve hukuki tavsiye değildir. Uygulama ayrıntıları, örnek form metinleri ve şablonlar: [turkiye-etkinlik-rehberi.md](references/turkiye-etkinlik-rehberi.md).

**Kayıt formu (KVKK ve İYS).** Webinar, buluşma veya iş yemeği kaydında topladığın ad, e-posta, telefon, şirket ve ünvan kişisel veridir. Formda veri sorumlusunu, amacı, aktarılacağı yerleri (webinar platformu, ortak düzenleyici), hukuki sebebi ve hakları anlatan **aydınlatma** yap; ticari ileti onayını **ayrı ve önceden işaretlenmemiş** bir kutuyla iste ve kaydı etkinliğe katılmayı bu onaya bağlama. Yalnız gerçekten gereken alanları sor. Ayrıntı: `references/kvkk.md` (aydınlatma, ölçülülük, açık rıza), `references/iys-ticari-ileti.md` (onay, İYS kaydı).

**Hatırlatma ve takip iletileri.** Kişinin kendi kaydına bağlı kayıt onayı, katılım bağlantısı, hatırlatma ve kayıt (replay) bağlantısı, onay gerektirmeyen bilgilendirme iletilerine girmeye elverişli; ama içlerine başka ürün veya etkinlik tanıtımı eklenemez ve etkinlik sonrasındaki satış iletileri onay ister (`references/iys-ticari-ileti.md` bölüm 5). Ücretsiz etkinliğin bu kapsamda sayıldığına dair resmî açıklama yok (`references/teyit-gerekenler.md`, "Mesaj türü sınır durumları"). Güvenli yol: hatırlatmaları yalnız etkinlik bilgisiyle sınırla, içine teklif ve indirim koyma; etkinlik sonrasındaki teklif, satış ve besleme iletilerini yalnız ticari ileti onayı İYS'de kayıtlı olanlara gönder. SMS hatırlatmaları için `pazarlama:sms-ve-whatsapp`.

**Yaka kartı tarama, kartvizit ve organizatörün listesi.** Fuarda tarattığın yaka kartları, toplanan kartvizitler ve organizatörün sponsorlara verdiği katılımcı listeleri kişisel veridir. Organizatörden liste alıyorsan katılımcılara bu aktarımın anlatılıp anlatılmadığını ve hangi hukuki sebebe dayandığını yazılı sor; cevap net değilse listeyi tanıtım iletisi için kullanma. Bu verilerin hukuki sebebi, aydınlatmayı kimin yapacağı ve organizatörle firmanın rolleri mevzuat skill'inde açık soru (`references/teyit-gerekenler.md`, "Etkinlik ve fuarda katılımcı verisi"). Bu verilerle tanıtım iletisi göndermek ayrıca ticari ileti onayı ister; tacir ve esnafa gönderimde onay şart değildir ama İYS kaydı ve ret kontrolü yine gerekir. Bu istisnanın sınırları (ör. şahıs işletmesi sahibinin kişisel e-postası) mevzuat skill'inde açık soru (`references/teyit-gerekenler.md`, "Tacir/esnaf istisnasının sınırları"). En temiz yol: stantta QR kodlu kısa bir formla aydınlatma yapıp onayı orada, ayrı kutuyla almak. Ayrıntı: `references/kvkk.md`, `references/iys-ticari-ileti.md`.

**Webinar ve kayıt araçları.** Yurt dışındaki sunucularda çalışan webinar, form ve e-posta araçları çoğu zaman yurt dışına veri aktarımı demektir: `references/kvkk.md` (yurt dışı aktarım).

**Fotoğraf, video ve kayıt.** Katılımcıların tanınabilir görüntüsü kişisel veridir; kişilerin resimleri, Kanunun saydığı istisnalar dışında, rızaları olmadan umuma sunulamaz. Etkinlik fotoğraflarını tanıtımda kullanacaksan kayıtta ve girişte çekim yapılacağını duyur, öne çıkan kişilerden ayrı izin al, çekilmek istemeyenler için bir yol (ör. farklı renk yaka kartı) sun. Konuk konuşmacının konuşmasını ve sunumunu yeniden yayımlamak için yazılı izin al; yalnız canlı yayın için alınan izin, kaydın sonradan kesit, reklam veya ücretli içerik olarak kullanımını kendiliğinden kapsamaz, bu kullanımları izinde tek tek say. Etkinlikte veya kayıtta müzik kullanmanın da ayrı hak sahipleri vardır. Kendi düzenlediğin ticari etkinliğin, Kanundaki rıza istisnasına ("genel toplantılar") girip girmediği açık soru (`references/teyit-gerekenler.md`, "Telif ve marka hakları (FSEK/SMK)"). Ayrıntı: `references/telif-ve-marka.md` bölüm 5 ve 13 (fotoğraf, video, müzik, kişilerin görüntüsü, konuk hakları), `references/kvkk.md` (reklamda müşterinin adı, fotoğrafı ve yorumu).

**Stantta çekiliş ve hediye.** "Kartvizitini bırak, kurada tablet kazan" gibi kurayla hediye dağıtılan kurgular, katılım ücretsiz olsa da kural olarak çekiliş iznine bağlıdır ve izin alınmadan duyurulamaz. Önceden ilan edilen şartı taşıyan herkese verilen hediye (ör. demoyu izleyen herkese bez çanta) bu kapsamın dışındadır. Ayrıntı: `references/cekilis-ve-kampanya.md`.

**Aciliyet ve "ücretsiz".** Webinar teklifinde süre ve kontenjan sınırı gerçek olmalı; gerçeğe aykırı "son 3 yer" haksız ticari uygulamadır. Ayrıntı: `references/reklam-ve-etkileyici.md` (sahte aciliyet). Ücretli etkinlik ve bilet satışında fiyat gösterimi ve tüketici kuralları için `references/indirim-ve-fiyat.md` ve `references/tuketici-ve-abonelik.md` (cayma hakkı istisnası); ücretli webinar ve mesleki etkinliklerde cayma hakkı açık soru (`references/teyit-gerekenler.md`, "Etkinlik biletlerinde, ücretli webinar ve atölyede cayma hakkı").

## Sık yapılan hatalar

- **Görüşme hedefi olmadan "marka bilinirliği" için sponsor olmak.** Görüşme sayısından kimse sorumlu değilse stant bir dekordur.
- **Takip boşluğu.** Lead'ler toplanır, ilk temas iki hafta sonra genel bir diziyle gelir. Etkinlik iyiydi, onu takip öldürdü.
- **Kimsenin istemediği bir konu seçip katılım oranını düzeltmeye çalışmak.** Hatırlatma akışı zayıf talebi kurtaramaz; önce konuyu ve vaadi düzelt.
- **Tek seferlik düşünmek.** İlkini yapmadan üçüncüsünün bütçesini ayır.
- **Etkinliği yapıp kaydı atlamak.** Tam prodüksiyon emeği, sıfır kalıcı varlık.
- **Yaka kartı taramasını lead saymak.** Taranan kart, standın önünden yavaş geçen biridir. Satış hattına girmeden önce nitele.
- **Taranan listeyi onaysız toplu e-posta dizisine koymak.** Hem alan adının itibarını yakar hem ticari ileti kurallarına takılabilir.
- **Tek kötü fuardan sonra "etkinlikler" kanalını silmek.** Her etkinlik kendi ekosistemidir; tek tek değerlendir.
- **En büyük fuarların peşinden koşmak.** Büyüklük gürültüyle ve dağınık kitleyle ilişkilidir, getiriyle değil; nitelikli görüşme başına maliyette niş ve bölgesel etkinlikler çoğu zaman kazanır.

## Göreve özel sorular

1. Hangi roldesin: düzenleyen, sponsor veya stant açan, konuşmacı, ziyaretçi?
2. Bu etkinliğin ana hedefi ne: görüşme ve satış hattı, marka, topluluk, içerik?
3. Etkinlikte ideal müşteri profiline uyan kaç kişi olacak? Organizatör katılımcı dağılımını (ünvan, sektör, şirket büyüklüğü) verdi mi?
4. Toplam bütçe ne (ücret, stant, ulaşım, konaklama, ekip zamanı) ve diğer kanallarda bir nitelikli görüşme sana kaça mal oluyor?
5. Kayıt formu, aydınlatma metni ve İYS kaydı hazır mı? Organizatörden katılımcı listesi veya tarama verisi alacak mısın?
6. Etkinlikte çekiliş, fotoğraf ve video çekimi veya kayıt yayımlama planlıyor musun?
7. Etkinlik sonrası takibi kim yazacak ve hangi sürede?

## İlgili skill'ler

| İhtiyaç | Skill |
|---|---|
| Etkinlik bir lansman anıysa (duyuru, Product Hunt, yayına alma) | `pazarlama:lansman` |
| Ortak webinar ve ortak zirve: ortaklık işleyişi orada, etkinlik uygulaması burada | `pazarlama:ortak-pazarlama` |
| Süreklilik taşıyan topluluk programları, topluluk buluşmaları | `pazarlama:topluluk-pazarlama` |
| Podcast konukluğu, etkinlikte basın | `pazarlama:halkla-iliskiler` |
| Kayıt gerektiren tekrar yayın ve etkinlik içeriğinin lead mıknatısına dönüşmesi | `pazarlama:lead-miknatisi` |
| Hatırlatma ve takip e-postaları, SMS hatırlatmaları | `pazarlama:eposta-akislari`, `pazarlama:sms-ve-whatsapp` |
| Etkinlik öncesi görüşme ayarlamak için soğuk erişim | `pazarlama:soguk-eposta` |
| Etkinlik lead'lerinin yönlendirilmesi, puanlanması, kaynak etiketi | `pazarlama:gelir-operasyonlari` |
| Etkinlik sonrası satış takibi ve materyalleri | `pazarlama:satis-destegi` |
| Çok temaslı etkinlik etkisini dürüst ölçmek | `pazarlama:atif-modeli` |
| Kayıt sayfası metni | `pazarlama:metin-yazarligi` |
| Webinar teklifi ve meşru aciliyet | `pazarlama:teklif-tasarimi` |
| KVKK, İYS, çekiliş, fotoğraf ve telif, reklam | `pazarlama:pazarlama-mevzuati` |

## Uyarlama notları

Evrensel bölümler (başlamadan önce, rol seçimi, portföy önce, evrensel akış, düzenleyen biçimleri, ziyaretçi hareketi, içerik akışı, ölçüm, sık yapılan hatalar, ilgili skill'ler) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu ve okunacak bölümler eklendi; "gecikme cevap oranını yarıya düşürür" gözlemi "orijinal pakete göre" işaretlendi; yeni bölümler eklendi: Türkiye'de fuar seçimi (TOBB 2027 fuar takvimi ve Ticaret Bakanlığı fuar destek sayfaları 2026-12-01'de resmî sayfalarından doğrulandı, fuar tarihi verilmedi), Türkiye takvimi ve biçim notları (bayi toplantısı, tesis gezisi, iftar, bayram), Türkiye'de etkinliğin hukuki ayakları (kayıt formunda KVKK ve ayrı İYS onayı, hatırlatma iletilerinde temkin, yaka kartı ve organizatör listesi, yurt dışı aktarım, fotoğraf ve video, stant çekilişi, sahte aciliyet, ücretli etkinlik), takip kademesine ticari ileti şartı, göreve özel sorular; alkol sponsorluğu için düzenlenmiş sektör uyarısı; mevzuat noktaları `pazarlama:pazarlama-mevzuati` bağlantısıyla, rakam yazmadan verildi; bağlantılar Türkçe skill adlarıyla yeniden yazıldı; referanslar Türkçe adla uyarlandı (`event-portfolio-strategy.md` → `etkinlik-portfoyu.md`, `speaking.md` → `konusmacilik.md`, `sponsorship-roi.md` → `sponsorluk-getirisi.md`, `webinar-funnel.md` → `webinar-hunisi.md`) ve yeni `turkiye-etkinlik-rehberi.md` eklendi; `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — events v1.0.3 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
