# Türkiye: CRM'de Onay, Kanal ve Fatura

Türkiye'de gelir operasyonları kurarken CRM'e eklenmesi gereken alanlar, WhatsApp ve telefonla gelen satışların satış hattında izlenmesi, "Kazanıldı" aşamasında muhasebeye devir ve araç seçerken bakılacaklar.

Mevzuat geçen her yerde kısa özet verilir; kaynak ve ayrıntı yalnız `pazarlama:pazarlama-mevzuati` skill'indedir (`references/iys-ticari-ileti.md`, `references/kvkk.md`, `references/teyit-gerekenler.md`). Bu bilgiler hukuki tavsiye değildir; vergi ve fatura konularında mali müşavirine danış.

## İçindekiler
- 1. İYS onay ve ret alanları
- 2. KVKK alanları: kaynak, aydınlatma, saklama
- 3. WhatsApp ve telefon satış hattında
- 4. "Kazanıldı": fatura bilgileri ve muhasebeye devir
- 5. CRM, muhasebe ve ERP seçerken bakılacaklar
- 6. Kontrol listesi

---

## 1. İYS onay ve ret alanları

Ticari elektronik ileti (tanıtım amaçlı e-posta, SMS, satış araması) kural olarak alıcının önceden onayıyla gönderilir; İYS'de onayı bulunmayan alıcıya gönderilemez. İYS onayları kanal bazında tutar: sesli arama, kısa mesaj, e-posta. Alıcı tacir veya esnafsa önceden onay zorunlu değildir; ancak gönderimden önce adresler İYS'ye kaydedilir ve ret kontrolü yapılır. Alıcı istediği zaman ret edebilir; gönderen reddi mevzuattaki süre içinde uygular ve kendisine gelen retleri İYS'ye bildirir. Kaynak: `references/iys-ticari-ileti.md`.

Bu kurallar, onay durumunun CRM'de bir alan olarak tutulmasını gerektirir. Dizi aracı, toplu gönderim ve arama listesi bu alanlara bakmadan çalışmamalı.

### Kişi kaydına eklenecek alanlar

| Alan | Değerler | Not |
|------|----------|-----|
| `iys_eposta` | onay / ret / yok | Kanal başına ayrı alan |
| `iys_sms` | onay / ret / yok | |
| `iys_arama` | onay / ret / yok | Satış araması da ticari elektronik iletidir |
| `onay_tarihi`, `onay_kaynagi` | Tarih; form adı, metin sürümü, kanal | İspat yükü gönderendedir; onayın nasıl alındığı gösterilebilmeli |
| `ret_tarihi`, `ret_kanali` | Tarih; kanal | Ret kaydı onay kaydından sonra da tutulur |
| `iys_bildirim_durumu` | bekliyor / bildirildi | Size doğrudan gelen ret ve İYS dışında alınan onaylar için |
| `tacir_esnaf` | evet / hayır / belirsiz | Onaysız B2B gönderimin dayanağı |
| `tacir_dayanagi` | Şirket türü, ticaret sicili ilanı, vergi levhası, kurumsal alan adı + kaynak | `pazarlama:musteri-adayi-bulma` → `references/uyum-ve-kvkk.md` ile aynı alan |
| `whatsapp_izni` | izin / yok + tarih ve metin | İYS kanallarından ayrı; aşağıya bak |

**Belirsiz durumlar:** Şahıs işletmesi sahibinin kişisel numarası, serbest meslek erbabı, kişisel görünen adresler gibi sınır durumlarda "tacir/esnaf" sayılıp sayılmayacağı netleşmedi (`references/teyit-gerekenler.md` → "Tacir/esnaf istisnasının sınırları"). Kamu kurumları, kamu yararına çalışan dernekler ve benzeri kuruluşlar ticari işletme işletseler bile tacir sayılmadığı için istisnanın dışında görünür (`references/iys-ticari-ileti.md` bölüm 6). Bu kayıtları `belirsiz` işaretle ve güvenli yolu seç: onay al.

**Formlarda:** Her kanal için ayrı, boş başlayan izin kutusu; KVKK aydınlatma metni ayrı bir bağlantı; KVKK açık rızası gerekiyorsa o da ayrı kutu. Ürünü veya hizmeti almak ticari ileti onayı vermeye bağlanamaz. Ayrıntı `references/iys-ticari-ileti.md` ve `references/kvkk.md`.

**Demo veya teklif talebine dönüş:** Onay gerektirmeyen bilgilendirme istisnası yalnız temin edilmiş mal veya hizmetin kullanımına ilişkindir; henüz hiçbir şey satın almamış kişiye yapılan satış araması bu istisnaya girmez. Form onay şartlarını taşıyorsa onay yerine geçebilir, ama "beni arayın" talebinin tek başına onay sayılıp sayılmadığı açık soru (`references/iys-ticari-ileti.md` bölüm 4; `references/teyit-gerekenler.md` → "Mesaj türü sınır durumları"). Güvenli yol: formda "Beni telefonla arayabilirsiniz", "Bana WhatsApp'tan yazabilirsiniz" gibi kanal izinlerini ayrıca almak ve ilk dönüşte talebin konusunda kalmak.

### Otomasyon kuralları

- Diziye kayıt ve toplu gönderim, ilgili kanal alanı `onay` değilse ve kişi tacir/esnaf olarak belgelenmiş değilse başlamaz.
- Tacir/esnaf gönderiminden önce İYS'de ret kontrolü yapılır; kontrol tarihi kayda yazılır.
- Herhangi bir kanaldan gelen ret, o kanaldaki bütün dizileri durdurur; "listeden çıkarın" gibi genel bir ret bütün kanalları durdurur. Tarif: [otomasyon-tarifleri.md](otomasyon-tarifleri.md), tarif 9.
- Bilgilendirme iletileri (sipariş, fatura, teslimat, tahsilat) onay gerektirmez; içine tanıtım eklenirse ticari iletiye dönüşür. Türü belirsiz iletilerde (`references/teyit-gerekenler.md` → "Mesaj türü sınır durumları") ileti ticari sayılır.
- İYS kayıtlarının CRM ile nasıl eşitleneceği (İYS'nin kendi ekranları, aracı hizmet sağlayıcın veya bir entegrasyon) kullandığın araçlara göre değişir; İYS'nin güncel belgelerine bak: https://iys.org.tr. İYS'nin açıklamasına göre izinler web ekranından tek tek, dosyayla toplu veya İYS API ile eklenir; ret değişiklikleri günlük raporla veya API ile alınır (`references/iys-ticari-ileti.md` bölüm 6). Yine de "otomatik eşitleniyor" varsayımıyla süreç kurma, eşitlemenin gerçekten çalıştığını örnek kayıtlarla test et.

Soğuk erişim tarafı (ileti içeriği, ret satırı, tacir istisnasının uygulanması) `pazarlama:soguk-eposta` → `references/ticari-ileti-ve-kvkk.md`'de.

---

## 2. KVKK alanları: kaynak, aydınlatma, saklama

Kısa özet, kaynak `references/kvkk.md` (hukuki tavsiye değildir):

| Alan | Neden |
|------|-------|
| `veri_kaynagi` | Form, içe aktarma, veri sağlayıcı adı, fuar, WhatsApp, telefon. "Adresimi nereden buldunuz?" sorusuna ve bilgi taleplerine cevap verebilmek için |
| `toplama_tarihi` | Saklama süresinin başlangıcı |
| `aydinlatma_surumu` | Kişiye hangi aydınlatma metninin gösterildiği |
| `acik_riza` (gerekiyorsa) | Konusu, tarihi, metin sürümü; ispat yükü veri sorumlusundadır |
| `zenginlestirme_kaynagi`, `zenginlestirme_tarihi` | Hangi alanın hangi sağlayıcıdan geldiği; yurt dışı aktarım değerlendirmesi için |
| `saklama_bitis` veya `silme_inceleme_tarihi` | Saklama planının otomatikleşmesi için |

**En aza indirme:** Puanlama ve yönlendirme için gerekmeyen alanı toplama. T.C. kimlik numarası gibi verileri satış hattının başında isteme; şahıs müşterilerde fatura için gerekiyorsa yalnız "Kazanıldı" aşamasında ve fatura amacıyla al (fatura gibi hukuki yükümlülükler, `references/kvkk.md`'de sayılan hukuki sebeplerdendir).

**Saklama:** Lead, kaybedilen fırsat ve zenginleştirme verisi için bir saklama ve silme planı yaz; aday kayıtları için mevzuatta bir süre yok, süreyi işine göre belirle, süresi dolanı düzenli sil veya anonimleştir ve hukukçuna onaylat (`references/kvkk.md` bölüm 16; açık kalan kısım `references/teyit-gerekenler.md` → "CRM verisinin saklama süresi"). Fatura, muhasebe kayıtları ve ticari işe ilişkin yazışmalar ayrı kanuni sürelere tabidir; CRM'deki hangi yazışmanın bu kapsama girdiğini mali müşavirine sor. Kanuni saklama yalnız o yükümlülük için yürütülür; bu kayıtları pazarlamada kullanmaya devam etme. Satış verisini silerken muhasebede tutulması gereken kayıtlara dokunma.

**Yurt dışı aktarım:** Yurt dışındaki sunucularda çalışan CRM, otomasyon, randevu ve zenginleştirme araçlarında müşteri verisi tutmak, Kurum'un rehberine göre yurt dışına aktarım sayılır; düzenli aktarımda arızi hallere (ör. tek tek açık rıza) dayanılamaz; yeterlilik kararı yoksa standart sözleşme gibi bir güvence (ve sözleşmenin Kurum'a bildirimi) gerekir. Her araç için aktarım dayanağını belirle (`references/kvkk.md` bölüm 7; yeterlilik kararı ve büyük sağlayıcılarla sözleşmenin fiilen nasıl yapılacağı `references/teyit-gerekenler.md` → "Yurt dışı aktarım yönetmeliği ve standart sözleşmeler").

**Otomatik puanlama:** Kişinin, yalnız otomatik sistemlerle yapılan analizin aleyhine sonucuna itiraz hakkı vardır (`references/kvkk.md`, ilgili kişinin hakları; B2B puanlamaya uygulanışı `references/teyit-gerekenler.md` → "Otomatik lead puanlama ve profilleme"). Puan kişiyi kendiliğinden dışlamasın; reddi insan versin, puanın bileşenleri açıklanabilsin.

---

## 3. WhatsApp ve telefon satış hattında

Türkiye'de satışın önemli bir kısmı WhatsApp konuşmasında ve telefonda başlar ve kapanır. Bunlar CRM'e girmezse kaynağa göre kazanma oranı, ilk dönüş süresi ve SLA raporları yanıltır.

### Kayıt alanları

| Alan | Değerler |
|------|----------|
| `ilk_temas_kanali` | form / WhatsApp / telefon / e-posta / mağaza / fuar / bayi / pazaryeri |
| `kaynak` | Kanal ve kampanya (ör. Instagram profili, Google reklamı) |
| `kaynak_dayanagi` | `yolculuk_bagli` / `kod_bagli` / `beyan` / `kampanya_penceresi` / bilinmiyor |
| `kaynak_guveni` | yüksek / orta / düşük |
| `cevap_kanali` | Cevabın geldiği kanal |

Alan adları ve dayanak türleri `pazarlama:atif-modeli` ile aynıdır: `kod_bagli`, kanala özel WhatsApp hazır mesaj kodu veya kanala özel telefon numarasıyla bilinen kaynaktır; `beyan`, müşterinin söylediği ("Instagram'da gördüm") kaynaktır. Bilinmeyeni tahminle doldurma. Hazır mesaj kodlarının kurulumu: `pazarlama:atif-modeli` → `references/turkiye-kanallari.md`.

### Uygulama

- **Tek numara, ortak hesap:** WhatsApp ve telefon taleplerini temsilcilerin kişisel numaraları yerine şirketin hattına ve şirket hesabına al; temsilci ayrılınca müşteri ilişkisi ve kayıt şirkette kalır. Kullandığın WhatsApp Business veya santral aracının CRM entegrasyonu resmî sayfasında yoksa, temsilcinin her yeni talepte elle kayıt açmasını SLA'nın parçası yap.
- **Konuşmanın tamamı değil, özeti:** CRM'e satış için gereken özeti (ihtiyaç, bütçe, sonraki adım) yaz; konuşma dökümünü topluca kopyalama.
- **Görüşme ve çağrı kaydı:** Müşteri görüşmesi kaydı bir Kurul kararında hakkın korunması ve meşru menfaat şartlarına dayalı kabul edildi; ama "kayıt altına alınmaktadır" anonsu tek başına aydınlatma sayılmadı ve rıza olmadan kayıt suç olabilir. Kaydı baştan söyle ve tam aydınlatma metnine yönlendir; yapay zekâ transkript aracı yurt dışındaysa yurt dışı aktarım kuralları uygulanır (`references/kvkk.md` bölüm 15). Satış koçluğu kaydının hukuki sebebi ve ses kaydının saklama süresi hâlâ açık (`references/teyit-gerekenler.md` → "Görüşme ve çağrı kayıtları"); hukukçuna danış.
- **WhatsApp'tan tanıtım:** Bir talebe cevap vermek ile WhatsApp'tan kampanya veya tanıtım mesajı göndermek farklıdır. Önceden onay kuralının WhatsApp'a uygulanmadığını gösteren resmî bir ifade yok; hangi İYS kanal onayıyla değerlendirileceği ise netleşmedi. Güvenli yol ayrıca açık izin almak (`references/teyit-gerekenler.md` → "WhatsApp ve benzeri mesajlaşma uygulamaları"). Kanal kurulumu ve Meta'nın kuralları: `pazarlama:sms-ve-whatsapp`.
- **Ret her kanalda geçerli:** WhatsApp'ta "yazmayın" diyen kişinin tercihi CRM'e işlensin ve diğer kanallardaki dizileri de durdursun.

---

## 4. "Kazanıldı": fatura bilgileri ve muhasebeye devir

Anlaşma kazanıldığında satışın işi faturanın doğru kesilmesi ve tahsilatın izlenmesiyle biter. Bu bölüm uygulama düzeyindedir; vergi kuralı ve oran içermez.

### Zorunlu fatura alanları (örnek)

| Alan | Not |
|------|-----|
| Ticaret unvanı (şirket) veya ad soyad (şahıs) | Sözleşmedeki unvanla aynı olmalı |
| Vergi dairesi ve vergi kimlik numarası | Şahıs müşteride T.C. kimlik numarası gerekebilir; yalnız bu aşamada ve fatura amacıyla iste |
| Fatura adresi | Teslimat adresinden farklı olabilir |
| e-Fatura kayıtlı kullanıcısı mı | Gelir İdaresi Başkanlığı'nın e-belge sitesi e-Fatura kayıtlı kullanıcılar listesine ve e-Arşiv uygulamasına kayıtlı mükellefler listesine bağlantı verir: https://ebelge.gib.gov.tr (2026-12-01'de bakıldı) |
| Fatura e-posta adresi | e-Arşiv faturanın elektronik olarak iletilebileceği adres; muhasebe biriminin adresi olabilir |
| Ödeme şekli ve vade | Havale/EFT, kredi kartı, taksit, çek, senet; vade günü |
| KDV dâhil/hariç tutar, para birimi | Dövizli fiyatlarda kur ve fatura tarihi kuralı muhasebeyle önceden konuşulur |
| Sipariş, sözleşme veya teklif numarası | Muhasebedeki kayıtla eşleşme için |
| Müşterinin satın alma sipariş numarası (varsa) | Kurumsal müşteriler faturada bu numarayı isteyebilir |

**e-Fatura mı, e-Arşiv mi:** Faturanın hangi türde düzenleneceğini iki tarafın e-belge durumu ve mevzuat belirler; bunu muhasebe ve mali müşavir netleştirir. Geçiş eşikleri ve e-Arşiv zorunluluğu `references/pazaryeri-ve-vergi.md` bölüm 8'de; işletmeye özgü geçiş tarihi için mali müşavir. CRM'in işi, muhasebenin karar vermesi için gereken bilgiyi eksiksiz taşımaktır. Teklifteki fatura notu: `pazarlama:satis-destegi` → `references/turkiye-teklif-yapisi.md`.

### Devir akışı

1. Anlaşma "Kazanıldı"ya geçmeden önce fatura alanları zorunlu olsun; eksikse aşama ilerlemesin.
2. Muhasebe veya ERP programında cari hesap kaydı açılsın: resmî bir entegrasyon veya API varsa otomatik, yoksa sabit bir şablonla (e-posta veya görev) elle.
3. Muhasebe faturayı kestiğinde "fatura kesildi" durumu ve fatura numarası CRM'e dönsün.
4. Tahsilat izlensin: "tahsil edildi", "vadesi geçti" durumları müşteri başarısı ve yenileme ekibine görünsün. Vadesi geçmiş alacağı olan müşteriye yeni satış veya yenileme teklifinden önce durumu bilmek gerekir.
5. Abonelik ve yenileme satışlarında her dönem için fatura ve tahsilat durumu ayrı izlensin; yenileme riski ve iptal akışı `pazarlama:abone-kaybi`'nde.

**Gelir ve tahsilat ayrı metriktir:** Vadeli satışta CRM'deki kazanılan anlaşma tutarı ile kasaya giren para farklı zamanlarda oluşur. Yönetim panosunda ikisini ayrı göster.

---

## 5. CRM, muhasebe ve ERP seçerken bakılacaklar

Yalnız resmî sayfasında gördüğün özelliğe ve entegrasyona güven. Aşağıdaki bilgiler 2026-12-01'de ürünlerin kendi sitelerinden okundu; özellikler ve paketler değişir, satın almadan önce yeniden kontrol et.

### Global CRM'ler

| Araç | Resmî sayfada ne diyor | Adres |
|------|------------------------|-------|
| HubSpot | Müşteri bilgisini tek sistemde toplayan CRM; ücretsiz sürümü var | https://www.hubspot.com/products/crm |
| Salesforce | Orijinal pakete göre kurumsal CRM, satış hattı yönetimi, raporlama | https://www.salesforce.com |
| Pipedrive | Türkçe sayfasında "Anlaşma kapatmak için kullanımı kolay ve etkili CRM" diye tanıtılan satış CRM'i | https://www.pipedrive.com/tr |
| Zoho CRM | Kendini büyüme için yapay zekâ destekli CRM olarak tanıtıyor | https://www.zoho.com/crm/ |

Seçerken sor: Ürün arayüzü ve müşteriye giden e-posta şablonları Türkçe kullanılabiliyor mu? TL ile fiyat ve fatura var mı? Veri hangi ülkede tutuluyor ve yurt dışı aktarım için hangi güvenceler sunuluyor? İYS alanları için özel alan ve iş akışı kurulabiliyor mu? Kullandığın muhasebe programıyla entegrasyon, aracın resmî uygulama pazarında veya muhasebe programının entegrasyon sayfasında listeleniyor mu? Bu soruların cevabı bu pakette doğrulanmadı; her araç için kendi belgesinden kontrol et.

### Türkiye'de muhasebe, ERP ve e-belge programları (örnekler)

| Program | Resmî sayfada ne diyor | Adres |
|---------|------------------------|-------|
| Paraşüt | Bulut tabanlı ön muhasebe programı: cari hesap ve teklif yönetimi, stok, e-Fatura ve e-Arşiv dâhil e-belgeler. Entegrasyonlar sayfasında e-ticaret, banka, online tahsilat ve CRM entegrasyonu başlıkları ile bir API belgesi var | https://www.parasut.com, https://www.parasut.com/entegrasyonlar |
| Logo | Ön muhasebe, muhasebe, ERP, CRM, saha satış ve e-dönüşüm (e-Fatura, e-Arşiv, e-İrsaliye, e-Defter) ürün kategorileri | https://www.logo.com.tr |
| Mikro | Ölçeğe göre muhasebe ve ERP ürünleri, e-dönüşüm ürünleri (e-Fatura, e-Defter, e-İrsaliye vb.), e-ticaret ve pazaryerinden satış | https://www.mikro.com.tr |

Liste tavsiye değildir ve eksiksiz değildir. Paraşüt'ün entegrasyonlar sayfasında CRM entegrasyonu başlığı var ama belirli bir CRM adı okunmadı; "X CRM'i ile Y muhasebe programı doğrudan bağlanır" gibi bir cümleyi ancak iki tarafın resmî entegrasyon sayfasında gördüysen yaz. Bağlantı yoksa seçenekler: muhasebe programının API'si, Zapier/Make gibi bir otomasyon aracı (o aracın ilgili uygulamayı listeleyip listelemediğini kontrol et) veya elle devir şablonu.

Türkiye'deki diğer servis kategorileri (SMS, WhatsApp, İYS, pazarlama otomasyonu): depodaki `tools/TURKIYE.md`.

---

## 6. Kontrol listesi

- Kişi kaydında kanal başına İYS onay alanları, ret tarihi ve tacir/esnaf dayanağı var mı?
- Dizi ve toplu gönderim bu alanlara bakmadan başlayamıyor mu?
- Ret bütün dizilere ve reklam kitlesi eşitlemelerine yayılıyor mu; doğrudan gelen retler İYS'ye bildiriliyor mu?
- WhatsApp ve telefon talepleri CRM'e kayıt olarak giriyor mu; ilk temas kanalı ve kaynak dayanağı yazılıyor mu?
- Her kaydın veri kaynağı, toplama tarihi ve saklama planı belli mi?
- Yurt dışındaki araçların listesi ve aktarım dayanağı belli mi?
- "Kazanıldı" aşaması fatura alanları dolmadan ilerleyemiyor mu?
- Fatura ve tahsilat durumu CRM'e geri dönüyor mu?
- Kullanılan her entegrasyon resmî sayfasında doğrulandı ve örnek kayıtlarla test edildi mi?
