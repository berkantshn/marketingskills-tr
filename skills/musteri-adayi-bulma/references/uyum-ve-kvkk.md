# Müşteri Adayı Bulmada Uyum: KVKK, Ticari İleti ve Platform Koşulları

> Bu bilgiler hukuki tavsiye değildir; uygulamadan önce bir hukukçuya danış.

Aday listesi kurmanın hukuki ve platform kaynaklı sınırları. Her çalışmada önce bu dosyayı oku.

Kaynak ve güncel ayrıntı (madde numaraları, süreler, ceza tutarları) yalnız `pazarlama:pazarlama-mevzuati` skill'indedir:

- `references/kvkk.md`: kişisel veri, genel ilkeler, hukuki sebepler, aydınlatma, ilgili kişinin hakları, yurt dışına aktarım, VERBİS
- `references/iys-ticari-ileti.md`: ticari elektronik ileti, onay, tacir/esnaf istisnası, İYS, ret
- `references/teyit-gerekenler.md`: resmî kaynakta netleşmemiş konular

Listedeki kişilere yazma aşamasının kuralları (ileti içeriği, ret satırı, İYS kaydı ve ret kontrolü) `pazarlama:soguk-eposta` → `references/ticari-ileti-ve-kvkk.md` dosyasındadır. Bu dosya listenin kendisini anlatır: veriyi nereden aldığın, ne kadarını tuttuğun, nasıl sakladığın. Kullanıcıya cevap verirken kaynak ve tarihi mevzuat dosyalarından aktar; burada yazmayan bir sayıyı veya kuralı tahmin etme.

---

## 1. Aday listesi neden KVKK konusudur

Kişisel veri, kimliği belirli veya belirlenebilir gerçek kişiye ilişkin her bilgidir. Aday listesinde bunların çoğu bulunur:

- Karar vericinin adı, ünvanı, iş e-postası, telefonu, LinkedIn profil adresi
- İçinde kişi adı geçen kurumsal adres (`ayse.yilmaz@example.com`)
- Şahıs işletmesinde işletmenin adı, telefonu ve adresi: çoğu zaman doğrudan sahibine ait olduğundan kişisel veri gibi davran

Şirketin kendisine ait bilgiler (ticaret unvanı, sektör, çalışan sayısı aralığı, şirket adresi, genel santral numarası) gerçek kişiye ilişkin değilse kişisel veri tanımına girmez. Hesap düzeyinde (şirket) liste kurmak, kişi düzeyinde liste kurmaktan daha az risk taşır. Kişiyi yalnız gerçekten yazacağın hesaplar için ekle.

---

## 2. KVKK ilkelerini listeye uygulamak

Kanunun genel ilkeleri (`references/kvkk.md` bölüm 2) aday listesinde şu anlama gelir:

- **Amaçla bağlantılı, sınırlı ve ölçülü.** Yalnız erişim ve nitelendirme için gereken alanları topla: ad, ünvan, iş iletişim bilgisi, şirket, sinyal, kaynak. Doğum tarihi, ev adresi, kişisel sosyal medya hesapları, aile bilgisi, kişisel e-posta "ileride lazım olur" diye toplanmaz.
- **Doğru ve gerektiğinde güncel.** Adres doğrulama ve ünvanın hâlâ geçerli olduğunu kontrol etmek yalnız teslim edilebilirlik için değil, bu ilke için de gereklidir. Eskimiş satırı ya yeniden doğrula ya sil.
- **Gerektiği kadar sakla.** Listeye bir saklama planı yaz: nitelendirilemeyen ("Atla") satırlar ve cevap vermeyen adaylar ne zaman silinecek. Süreyi kendi işine göre belirle ve hukukçuna onaylat; bu dosya süre önermez.
- **Hukuka ve dürüstlük kurallarına uygun.** Veriyi gizli yollarla, sahte hesapla veya platform kurallarını aşarak toplamak bu ilkeyle de çelişir.

**Hukuki sebep.** Kişisel veri kural olarak açık rızayla işlenir; Kanun açık rıza dışında da şartlar sayar (ör. ilgili kişinin temel haklarına zarar vermemek kaydıyla veri sorumlusunun meşru menfaati). Soğuk erişim için aday verisi işlemenin hangi şarta dayanacağı her durumda ayrıca değerlendirilir. Kurum ve Kurul kararlarından netleşenler: verinin üçüncü kişilerden (referans, tavsiye, veri sağlayıcı) elde edilmiş olması onu pazarlamada kullanmak için tek başına dayanak değildir; arama motorunda bulunan iş e-postası mesleki iletişim için alenileştirilmiştir, ona tanıtım e-postası gönderen şirket cezalandırıldı; verinin kaynağını ispat yükü veri sorumlusundadır (`references/kvkk.md` bölüm 12 ve 13). B2B soğuk erişimde meşru menfaatin Kurul'ca kabul edilip edilmeyeceği hâlâ açık (`references/teyit-gerekenler.md` → "İş iletişim verisini derlemenin hukuki sebebi ve aydınlatma zamanı", "Ticari ileti onayı ile KVKK açık rızasının ilişkisi" ve "Herkese açık paylaşım, yorum ve şikâyetleri toplamak"). İyi uygulama: dayandığın şartı ve gerekçesini yazılı not et, programı başlatmadan önce hukukçuna onaylat.

**Aydınlatma.** Veri toplanırken kişiye veri sorumlusunun kimliği, amaç, aktarılabileceği kişiler, toplama yöntemi, hukuki sebep ve hakları bildirilir. Verinin kişiden değil üçüncü bir kaynaktan (şirket sitesi, fuar listesi, veri sağlayıcı) alındığı aday listesinde aydınlatma, veri elde edildikten sonra makul bir süre içinde, veri iletişim için kullanılacaksa en geç ilk iletişim sırasında yapılır; ilk mesaj aydınlatma unsurlarını içermeli ya da onların yazılı olduğu metne yönlendirmelidir. Aydınlatma yapmak, işleme için hukuki sebep bulunduğu anlamına gelmez (`references/kvkk.md` bölüm 4). İyi uygulama: aydınlatma metnin hazır olsun, ilk iletinin imzasında ona bağlantı verilsin ve verinin kaynağı tek cümleyle söylensin (bkz. `pazarlama:soguk-eposta`).

**İlgili kişinin hakları.** Kişi verisinin işlenip işlenmediğini öğrenebilir, bilgi isteyebilir, düzeltme veya silme talep edebilir. Mevzuattaki süre içinde cevap verebilmek için her kişinin verisinin nereden geldiğini ve hangi araçlarda durduğunu bilmen gerekir; kaynak kaydı (bölüm 6) bu yüzden zorunlu bir alışkanlıktır. "Beni silin" diyenin verisini engel listesinde yalnız tekrar yazmamak için gereken kadar tut.

**Yurt dışına aktarım.** Apollo, Clay, ZoomInfo, Hunter, Truelist gibi araçların çoğu yurt dışında çalışır. Türkiye'deki kişilerin verisini bu araçlara yüklemek, orada tutmak veya bu araçlarla zenginleştirmek yurt dışına aktarımdır. Düzenli ve süregelen aktarımda tek seferlik açık rıza gibi arızi hallere dayanılamaz; Kanundaki sıraya göre (yeterlilik kararı, yoksa standart sözleşme gibi bir güvence) dayanağını kur (`references/kvkk.md` bölüm 7). Yeterlilik kararı ve yurt dışındaki büyük sağlayıcılarla standart sözleşmenin fiilen nasıl imzalanacağı teyit listesinde.

**VERBİS.** Veri sorumluları sicile kayıt yükümlülüğü ve istisnaları için `references/kvkk.md` bölüm 8'e bak: bilanço esasına göre defter tutanlarda çalışan sayısı ve bilanço toplamı ölçütleri birlikte aranır, tutmayanlarda yalnız çalışan sayısına bakılır. Aday listesi tutmak kendi başına bir istisna veya yükümlülük doğurmaz, şirketin genel durumuna göre değerlendirilir.

**Özel nitelikli veri ve hassas özellikler.** Sağlık, din, siyasi görüş, cinsel hayat, mali sıkıntı gibi özelliklere göre aday nitelendirme, segmentleme veya kişiselleştirme yapma; açık bir paylaşım bunu gösterse bile. Özel nitelikli veri kural olarak işlenemez ve pazarlamada genellikle yalnız açık rızaya dayanabilir (`references/kvkk.md` bölüm 11); kalan sınırlar teyit listesinde (`references/teyit-gerekenler.md` → "Pazarlamada özel nitelikli kişisel veri ve çocuklar").

---

## 3. Listeden gönderime: ticari ileti kuralları

Listeyi kuran sen olsan da gönderimi yapan sen olacaksın; liste aşamasında şu bilgiyi topla ki gönderim aşaması kurala uyabilsin. Kısa özet, ayrıntı `references/iys-ticari-ileti.md` ve `pazarlama:soguk-eposta`:

- **Soğuk satış e-postası ve satış araması ticari elektronik iletidir.** Kural alıcının önceden onayıdır. Tüketiciye (bireye) onaysız tanıtım iletisi gönderilmez; aday listesi bu yüzden B2B ile sınırlı kalır.
- **Tacir ve esnaf istisnası.** Alıcı tacir veya esnafsa önceden onay zorunlu değildir; ancak gönderimden önce adresler İYS'ye kaydedilir ve alıcının ret hakkını kullanıp kullanmadığı kontrol edilir. Ret etmiş tacire veya esnafa onayı alınmadan yeniden ticari ileti gönderilemez.
- **Listeye eklenecek alan:** Her hesap için alıcının neden tacir veya esnaf sayıldığını gösteren dayanak (şirket türü: A.Ş., Ltd. Şti.; ticaret sicili ilanı; vergi levhası; kurumsal alan adı) ve bu bilginin kaynağı.
- **Net olmayan durumlar** (adı belli bir çalışanın iş adresi, şahıs işletmesi sahibinin kişisel numarası veya adresi, serbest meslek erbabı, Gmail gibi kişisel görünen adresler, tahmin edilen adresler, LinkedIn mesajları): kesin hüküm verme. Güvenli yollar `pazarlama:soguk-eposta` → `references/ticari-ileti-ve-kvkk.md` tablosunda. Listeyi kurarken bu satırları "belirsiz" diye işaretle; tacir olduğu belgelenemeyen kişisel görünen adresleri gönderim listesine alma.
- **Telefon.** Veri sağlayıcılardan gelen cep numaralarının çoğu kişisel telefondur. Satış araması da ticari elektronik ileti olduğundan aynı onay, istisna ve ret kuralları geçerlidir. Şirketin kendi yayımladığı iş hattını tercih et; zenginleştirmeyle bulunan cep numaralarını yalnız en üst katmandaki hesaplarda ve kuralı netleştirdikten sonra kullan.

---

## 4. Kazıma, e-posta tahmini ve zenginleştirme: temkinli yol

Bu üç konu Türkiye'de resmî kaynakta tek tek düzenlenmiş değil. Kesin hüküm verme; kullanıcıya teyit gerektiğini söyle ve aşağıdaki güvenli yolları öner.

| Uygulama | Neden net değil | Güvenli yol |
|---|---|---|
| **Kazıma (scraping):** bir sitedeki veya platformdaki kişi bilgilerini otomatik toplamak | Kurul'a göre herkesin görebileceği yerde olmak yetmez: alenileştirilmiş veri yalnız alenileştirme amacıyla bağlantılı ve sınırlı işlenebilir (`references/kvkk.md` bölüm 12). Kazıma ve dinleme araçlarıyla toplamanın somut sınırı teyit listesinde (`references/teyit-gerekenler.md` → "Herkese açık paylaşım, yorum ve şikâyetleri toplamak"). Ayrıca çoğu platformun kullanım koşulları otomatik toplamayı yasaklar | Platformları (LinkedIn, Google Haritalar, pazaryerleri, rehber siteleri) kazıma. Keşfi elle yap; otomatik çıkarımı yalnız tek bir işletmenin kendi sitesinde, sitenin koşulları izin veriyorsa ve yalnız işletme bilgisi için kullan |
| **E-posta tahmini:** `ad.soyad@` gibi bir desenden adres üretmek | Kişinin yayımlamadığı bir kişisel verinin üretilmesi söz konusu; hangi hukuki sebebe dayanacağı ve kaynak kaydının nasıl tutulacağı doğrulanmadı (`references/teyit-gerekenler.md` → "İş iletişim verisini derlemenin hukuki sebebi ve aydınlatma zamanı") | Önce şirketin kendi yayımladığı adresleri kullan. Tahmini yalnız en üst katmandaki hesaplarda yap, doğrulama aracından geçir, kaynağı dürüstçe kaydet ("desen tahmini + doğrulama, tarih"). Kişi sorarsa adresin nasıl bulunduğunu açıkça söyle |
| **Zenginleştirme (enrichment):** veri sağlayıcılarla eksik e-posta, telefon, ünvan bilgisini doldurmak | Sağlayıcının veriyi nereden ve hangi dayanakla topladığı çoğu zaman belirsiz (`references/teyit-gerekenler.md` → "İş iletişim verisini derlemenin hukuki sebebi ve aydınlatma zamanı"); yurt dışındaki sağlayıcıya veri göndermek yurt dışına aktarımdır (`references/kvkk.md` bölüm 7) | Sağlayıcının veri kaynağını ve sözleşmesini oku; Türkiye'deki kişiler için verinin kaynağını açıklayamayan sağlayıcıyı kullanma. Yalnız gereken alanı iste, sonucu kaynağıyla kaydet |
| **Satın alınmış liste** | Listedeki kişilerin verisinin sana nasıl aktarıldığı ve hangi sebebe dayandığı çoğu zaman belirsiz; Kurum'a göre üçüncü kişilerden elde edilmiş olmak pazarlama için tek başına dayanak değildir (`references/kvkk.md` bölüm 13); ticari ileti onayı da başkası adına toplanamaz | Kaynağı belgelenmemiş listeyi alma. Hukuki riski ve kötü veriyi birlikte devralırsın |
| **Ziyaretçi tanımlama** (siteni gezen şirket veya kişiyi tanıyan araçlar) | Piksel ve benzeri teknolojiler KVKK Çerez Rehberi'nin kapsamı dışında; bu araçlara özgü Kurul tutumu doğrulanmadı (`references/teyit-gerekenler.md` → "Müşteri verisini reklam platformlarına göndermek ve ziyaretçi tanımlama") | Şirket düzeyinde tanımlamayı tercih et; kişi düzeyinde tanımlama kullanacaksan çerez onayı, aydınlatma metni ve hukukçu onayı olmadan başlama |

**Hiçbir koşulda önerilmeyenler:** giriş duvarını, CAPTCHA'yı veya bot korumasını aşmak; sahte veya başkasına ait hesapla veri toplamak; sızdırılmış veya çalınmış veri setleri; kaynağı belli olmayan "iletişim veritabanı" pazarları; kimliği gizleyerek bilgi toplamak (ör. müşteri gibi davranıp çalışan adı almak). Bunlar hem platform koşullarını hem de dürüstlük ilkesini ihlal eder.

---

## 5. Platform ve kaynak koşulları

Hiçbir platformun koşullarını tahmin etme; aşağıda resmî sayfasından okunanlar adresiyle, diğerleri "orijinal pakete göre" işaretlidir. Kullanmadan önce güncel koşullara bak.

### LinkedIn

- LinkedIn Kullanıcı Sözleşmesi bölüm 8.2 (https://www.linkedin.com/legal/user-agreement, 2026-12-01'de okundu) şunları yasaklar: hizmeti veya profilleri kazımak ya da kopyalamak için yazılım, cihaz, betik, robot veya başka yöntemler geliştirmek, desteklemek veya kullanmak (tarayıcı eklentileri dâhil); botlar veya izinsiz otomatik yöntemlerle hizmete erişmek, kişi eklemek, mesaj göndermek; hizmetten elde edilen bilgiyi içerik sahibinin izni olmadan kopyalamak, kullanmak veya dağıtmak; hizmeti veya ilgili veriyi LinkedIn'in izni olmadan satmak veya başka yolla paraya çevirmek.
- **Sales Navigator araştırma aracı olarak uygundur:** hesap ve kişi filtrelerini orada tanımla, kişileri lisanslı bir veri sağlayıcıdan aynı filtrelerle al (bkz. [kaynak-bulma-ve-zenginlestirme.md](kaynak-bulma-ve-zenginlestirme.md)). Orijinal pakete göre Sales Navigator'da yerleşik dışa aktarma yoktur ve aramalar belirli bir sonuç sayısıyla sınırlıdır; güncel sınırı LinkedIn'in kendi belgesinden kontrol et.
- **LinkedIn'e bağımlı araçlar kaybolabilir.** Orijinal pakete göre LinkedIn, sahte hesapla kazıma yapan bazı veri sağlayıcılarına dava açtı ve bazı araçların şirket sayfalarını kaldırdı (bu çalışmada doğrulanmadı). LinkedIn verisine dayanan bir araç kullanıyorsan yedek bir yolun olsun.
- **"Herkese açık" serbest demek değildir.** Profilde görünen bilginin listeye alınmasında hem platform koşulları hem KVKK (bölüm 4) ayrıca değerlendirilir.
- LinkedIn mesajı, InMail ve bağlantı notunun ticari ileti kurallarıyla ilişkisi netleşmedi; güvenli yol `pazarlama:soguk-eposta` → `references/linkedin-erisimi.md` ve `references/ticari-ileti-ve-kvkk.md`.

### Google Haritalar ve Places API

- Google Maps Platform'un Places API politikaları (https://developers.google.com/maps/documentation/places/web-service/policies, 2026-12-01'de okundu): Google Maps içeriği yalnız hizmete özel koşulların açıkça izin verdiği ölçüde önbelleğe alınabilir veya saklanabilir; Google Maps içeriğini hizmetler dışında kullanmak için dışa aktarmak, çıkarmak veya kazımak yasaktır. Yer kimlikleri (place ID) bu kısıtlamadan muaftır ve süresiz saklanabilir; enlem-boylam yalnız sınırlı bir süre önbelleğe alınabilir.
- Pratikte: Haritalar'ı yerel işletmeleri **bulmak** için elle kullan; sakladığın veriyi işletmenin kendi sitesinden doğrula. Programlı erişim gerekiyorsa koşullarıyla birlikte Places API'yi kullan; yorumları, puanları ve fotoğrafları kendi veritabanına kopyalama.

### Ticaret Sicili Gazetesi ve resmî kayıtlar

Ticaret Bakanlığı'na göre sicil kayıtları alenidir ve tescil edilen hususlar Türkiye Ticaret Sicili Gazetesi'nde ilan edilir (https://ticaret.gov.tr/ic-ticaret/ticaret-sicili, 2026-12-01'de okundu). Bu, şirketin varlığını, türünü (tacir dayanağı) ve şirket olaylarını doğrulamak için güçlü bir kaynaktır. İlanlarda geçen ortak, yönetici ve müdür adları ise kişisel veridir: ilanları bir kişi iletişim listesi kaynağı gibi kullanma, kişiyi rolüyle ve şirketin kendi kanallarından bul.

### Oda ve dernek üye rehberleri, fuar katılımcı listeleri

- Bir oda, birlik veya sektör derneğinin üye listesini yayımlaması, listenin toplu kopyalanıp pazarlama listesine dönüştürülebileceği anlamına gelmez. Sitenin kullanım koşullarına ve listenin yayımlanma amacına bak; koşullar sessizse elle ve ölçülü kullan, yalnız şirket bilgisini al.
- Fuar katılımcı listelerinin kullanım koşullarını düzenleyici belirler. Düzenleyicinin sitesindeki koşulları oku; katılımcı firma adını hesap olarak kullanmak ile listedeki kişi bilgilerini toplu kopyalamak aynı şey değildir.

### Lisanslı veri sağlayıcılar (Apollo, ZoomInfo, Clay'in sağlayıcıları ve benzerleri)

- Her birinin kendi sözleşmesi yeniden satışı, başkalarıyla paylaşmayı ve kullanım amaçlarını sınırlar. Orijinal pakete göre genellikle veriyi kendi erişimin için kullanabilir, ürün olarak satamazsın; kendi sözleşmeni oku.
- Çıktıyı herkese açık yerlerde (rapor, sunum, ortak tablo) paylaşma.
- Türkiye'deki kişiler için verinin kaynağını ve dayanağını sağlayıcıya sor; açıklayamıyorsa o alanı kullanma.

---

## 6. Kaynak kaydı (provenance)

Her satır şunları taşır: kaynak (sağlayıcı adı veya adres), toplama tarihi, tacir/esnaf dayanağı ve kaynağı, son doğrulama tarihi ve sonucu, belirsiz durum işareti. Bu kayıt "Adresimi nereden buldunuz?" sorusunu cevaplar, silme ve bilgi taleplerini mümkün kılar ve ticari ileti mevzuatındaki ispat yükünü karşılamaya yardım eder (ispat yükü gönderendedir; kayıt saklama için `references/iys-ticari-ileti.md`).

---

## 7. Yapma listesi

1. **Platformları toplu kazımak** (LinkedIn, Google Haritalar, pazaryerleri, rehber siteleri). Tarayıcı destekli elle araştırma uygundur. Firecrawl ve Browserbase gibi araçlar yalnız elle bulduğun tek bir işletmenin kendi sitesi için kullanılır, adayları barındıran platformlar için değil.
2. **Kaynağı belgelenmemiş liste satın almak.** Onların hukuki riskini devralırsın.
3. **Adres tahmin edip doğrulamadan göndermek.** Geri dönen e-posta gönderici itibarını bozar; ürettiğin bir adresin hukuki dayanağını da savunamazsın.
4. **Kişisel adres toplamak** (Gmail, Hotmail gibi). Tacir olduğu belgelenemeyen kişisel adres gönderim listesine girmez.
5. **Gereksiz veri saklamak.** Saklama planı yaz, süresi dolanı sil.
6. **Kaynak ve dayanak kaydını atlamak.** Sorulduğunda gösterecek bir şeyin olmaz.
7. **Listeyi başkasına satmak veya paylaşmak.** Sağlayıcı sözleşmen buna çoğu zaman izin vermez; kişilerin verisini de yeni bir amaçla aktarmış olursun.
8. **Giriş duvarı veya CAPTCHA aşmak.** Teknik olarak mümkün olsa bile yapma.

---

## 8. Yurt dışına satış yapıyorsan

Aday yurt dışındaysa o ülkenin kuralı da geçerlidir. Orijinal pakete göre: AB'de veri koruma kuralları (GDPR) B2B erişimde çoğunlukla meşru menfaate dayanır ve verinin kaynağını kişiye bildirmeyi ister; Almanya, İtalya ve Avusturya B2B dâhil reklam e-postası için önceden rıza ister; Birleşik Krallık şirketlere rızasız iş e-postasına izin verirken şahıs işletmelerine ve ortaklıklara izin vermez; Kanada ve Avustralya rızaya dayalıdır; ABD'nin ticari e-posta ve telefon kuralları (aranmak istemeyenler listesi, yapay zekâ sesli arama, SMS kaydı) ayrıca uygulanır. Bu bilgiler bu çalışmada resmî kaynaktan doğrulanmadı; hedef ülkenin güncel kuralına ve hukukçuna bak. Türkiye'den yurt dışındaki kişilere ait veri işlerken iki ülkenin kuralı birlikte gündeme gelebilir.

---

## 9. Listeyi teslim etmeden önce kontrol listesi

Listeyi kullanıcıya veya `pazarlama:soguk-eposta` aşamasına vermeden önce:

- [ ] Her kişinin kaynağı ve toplama tarihi kayıtlı mı?
- [ ] Hiçbir kişi kazınmış LinkedIn verisinden veya Haritalar'dan toplu kopyalanmış içerikten gelmiyor mu?
- [ ] Yalnız gereken alanlar mı toplandı (kişisel adres, özel hayat, hassas özellik yok)?
- [ ] Her hesabın tacir/esnaf dayanağı ve kaynağı yazılı mı; belirsiz satırlar işaretli mi?
- [ ] Kişisel görünen adresler ve tacir olduğu belgelenemeyenler gönderim listesinden çıkarıldı mı?
- [ ] Zenginleştirmeyle bulunan cep numaraları ayrı işaretli ve yalnız en üst katmanda mı?
- [ ] E-posta adresleri doğrulandı mı (geçersiz ve riskli olanlar ayrı kovada)?
- [ ] Veri sağlayıcı sözleşmesi bu kullanıma izin veriyor mu?
- [ ] Yurt dışındaki araçlara aktarımın dayanağı ve aydınlatma metni hazır mı?
- [ ] Saklama ve silme planı yazılı mı?
- [ ] Yurt dışındaki adaylar için hedef ülkenin kuralı kontrol edildi mi?
- [ ] Düzenlenmiş bir sektöre (sağlık, finans, sigorta, kripto, bahis, alkol ve tütün) satıyorsan `pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` kontrol edildi mi?
