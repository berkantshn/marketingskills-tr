# Döngü Kataloğu: Müşteri ve İşletim Döngüleri

Döngü kataloğunun ikinci dosyası: aktivasyon, elde tutma, gelir, tavsiye ve savunuculuk, süregelen işler. Okuma kuralları, onay sınıfları (Rapor, Yayın onayı, Harcama onayı, Yasal onay), döngü dizini, her döngüde geçerli Türkiye kontrolleri ve Türkiye'de kısıtlı kısımlar ilk dosyadadır: [dongu-katalogu.md](dongu-katalogu.md).

> Mevzuat notları kısa özettir, hukuki tavsiye değildir. "Mevzuat kontrolü" satırlarındaki `references/...` dosyaları, aksi yazmadıkça `pazarlama:pazarlama-mevzuati` skill'inindir; tırnak içindeki adlar o skill'in `references/teyit-gerekenler.md` dosyasındaki madde başlıklarıdır.

## Gönderen döngülerde ortak kontrol

Bu dosyadaki birçok döngü müşteriye veya kullanıcıya ileti gönderir. Her gönderimden önce, döngü ne olursa olsun:

1. **İletinin türünü belirle.** Tanıtım, teklif, indirim veya ürün önerisi içeren e-posta, SMS ve sesli arama ticari elektronik iletidir ve alıcının önceden onayını ister; onay İYS'de, kanal bazında görünmelidir. Devam eden abonelik, tahsilat, sipariş ve teslimat bildirimleri gibi bilgilendirme iletileri onay istemez, ama içlerinde ürün veya hizmet tanıtılamaz (`references/iys-ticari-ileti.md`).
2. **Sınır durumda kesin hükümle davranma.** Netleşenler: "geri dön, indirim" türü iptal sonrası geri kazanım iletisi tanıtımdır ve onay ister; başarısız ödeme hatırlatmasında başka paket önermek de onay ister; satın alma sonrası tek seferlik ve tanıtımsız memnuniyet anketi onaysız gönderilebilir; doğrulama kodu (OTP) bilgilendirmedir, içine tanıtım konamaz (`references/iys-ticari-ileti.md` bölüm 5). Hâlâ teyit listesinde olanlar: ücretsiz plan veya deneme kullanıcısına giden kurulum ve ipucu iletileri, tekrarlayan NPS ve yorum istekleri, ekip arkadaşı daveti, terk edilen sepet hatırlatması ve uygulama bildirimiyle (push) tanıtım ("Mesaj türü sınır durumları (bilgilendirme mi, ticari ileti mi)"). Güvenli yol onaylı alıcılara göndermek veya uygulama içi mesaj kullanmaktır. WhatsApp ile tanıtım da teyit listesindedir ("WhatsApp ve benzeri mesajlaşma uygulamaları").
3. **Engel listesine, ret kayıtlarına ve İYS durumuna bak**; alıcı başına bekleme süresine uy. Her ticari iletide gönderenin kimliği, erişilebilir bir iletişim bilgisi ve aynı kanaldan ücretsiz ret yolu bulunur.
4. **Yeni şablonu ve yeni segmenti insan onaylar** (onay sınıfı "Yasal onay"). Onaylanmış şablonla ve kontrolden geçen alıcılarla döngü tavanlar içinde çalışabilir.

SMS ve WhatsApp ayrıntısı: `pazarlama:sms-ve-whatsapp` → `references/onay-ve-ret.md`. E-posta akışları: `pazarlama:eposta-akislari`.

---

## Aktivasyon

### İlk kullanım kayıp döngüsü
*Orijinal: onboarding drop-off · Onay: Rapor*
- **Kontrol sıklığı**: Haftalık
- **Harekete geçme koşulu**: Bir ilk kullanım adımındaki kayıp kıyas değerini aşıyor veya geçen döneme göre geriliyor.
- **Amaç**: Kayıt ile ilk değer arasındaki en büyük sızıntıyı bulup düzeltmek.
- **Kullanılan skill'ler**: `pazarlama:ilk-kullanim`, `pazarlama:analitik`, `pazarlama:donusum-optimizasyonu`
- **Döngü gövdesi**:
  1. Aktivasyon hunisini adım adım çek (kayıt → ana eylem → "aha" anı).
  2. Kıyas değerine ve geçen döneme göre en çok kaybettiren adımı bul.
  3. Olası nedeni teşhis et; tek bir odaklı düzeltme ve nasıl ölçüleceğini öner.
- **Öz kontrol**: Adım oranlarının anlamlı olması için huniden yeterli yeni kullanıcı geçti mi?
- **Durum ve tekrar güvenliği**: Önerilen ve yayına alınan düzeltmeleri tut; aynı adıma yeniden dokunmadan önce etkisini ölç.
- **Durma ve çıkış**: Örneklem çok küçükse pencereyi genişlet veya atla.
- **Mevzuat kontrolü**: Yok (düzeltme önerir). Önerilen düzeltme bir hatırlatma iletisiyse gönderen döngülerdeki ortak kontrol uygulanır.
- **Türkiye notu**: Takılma noktalarını incelerken SMS doğrulama kodunun gecikmesini, fatura bilgisi (vergi numarası, TC kimlik numarası) isteyen adımları ve aydınlatma metni ile onay kutularının düzenini de kontrol et. Mobil uygulamalarda bildirim izni ve ilk açılış akışı için `pazarlama:ilk-kullanim`.
- **Çıktı**: Ölçüm planıyla tek bir öncelikli aktivasyon düzeltmesi.

### Kayıt hunisi sızıntısı döngüsü
*Orijinal: signup-funnel-leak · Onay: Rapor*
- **Kontrol sıklığı**: Haftalık
- **Harekete geçme koşulu**: Bir kayıt veya ödeme adımı temel çizgiye göre geriliyor.
- **Amaç**: Site değiştikçe kayıt ve ödeme yolunun dönüştürmeye devam etmesini sağlamak.
- **Kullanılan skill'ler**: `pazarlama:kayit-akisi`, `pazarlama:donusum-optimizasyonu`, `pazarlama:analitik`, `pazarlama:ab-testi`
- **Döngü gövdesi**:
  1. Kayıt ve ödeme akışında adım başına dönüşümü çek.
  2. Temel çizgiyle karşılaştır; gerilemeleri işaretle (bir yayına alma veya metin değişikliği zarar vermiş olabilir).
  3. En kötü adım için bir hipotez ve test taslakla; testin yürütülmesini `pazarlama:ab-testi`'ne devret.
- **Öz kontrol**: Gerçek bir düşüş demeden önce takip kırılmasını ele.
- **Durum ve tekrar güvenliği**: Açık gerilemeleri ve süren testleri tut; çakışan bir test başlatma.
- **Durma ve çıkış**: Gerileme ve teste değer bir fikir yoksa atla.
- **Mevzuat kontrolü**: Önerilen değişiklik ticari ileti onay kutusunu önceden işaretleyemez (`references/iys-ticari-ileti.md`); kaydı ileti onayına bağlamak sınır durumdur ("Mesaj türü sınır durumları (bilgilendirme mi, ticari ileti mi)"). Ödeme adımında ücretli ek, üyelik veya plan önceden seçili gelemez: ek bedel için tüketicinin açık onayı ayrıca alınır ve Reklam Kurulu önceden seçili seçenekleri yönlendirici arayüz saydı (`references/tuketici-ve-abonelik.md` bölüm 13); açık rıza kutuları da boş başlar (`references/kvkk.md` bölüm 3).
- **Türkiye notu**: Ödeme adımında 3D Secure, taksit, kapıda ödeme ve havale/EFT seçeneklerini ve misafir alışverişi ayrı adımlar olarak izle; bir ödeme sağlayıcısı değişikliği tek başına bir gerileme açıklayabilir.
- **Çıktı**: `pazarlama:ab-testi` için öncelikli bir deney brifi.

### Lead toplama varlığı döngüsü
*Orijinal: lead-capture-asset · Onay: Rapor*
- **Kontrol sıklığı**: Aylık
- **Harekete geçme koşulu**: Bir lead mıknatısı, ücretsiz araç veya kayıt formu toplama oranında düşük performans gösteriyor.
- **Amaç**: Huni üstündeki toplama varlıklarının (lead mıknatısları ve ücretsiz araçlar) ziyaretçileri lead'e çevirmeye devam etmesi.
- **Kullanılan skill'ler**: `pazarlama:lead-miknatisi`, `pazarlama:ucretsiz-araclar`, `pazarlama:donusum-optimizasyonu`, `pazarlama:acilir-pencereler`
- **Döngü gövdesi**:
  1. Her lead mıknatısı, ücretsiz araç ve kayıt formu için görüntüleme → toplama dönüşümünü çek.
  2. Kıyas değerine göre düşük performanslıları işaretle; teşhis et (teklif, yerleşim, form sürtünmesi, hedefleme).
  3. Bir düzeltme veya tazeleme öner (yeni açı, daha iyi yerleşim, daha az sürtünme).
- **Öz kontrol**: Varlık başına toplama oranının anlamlı olması için yeterli trafik var mı?
- **Durum ve tekrar güvenliği**: Varlık başına son iyileştirme tarihini tut; yeniden dokunmadan önce bekleme süresi.
- **Durma ve çıkış**: Bütün varlıklar sağlıklıysa atla.
- **Mevzuat kontrolü**: "Daha az sürtünme" için ticari ileti onay kutusunu kaldırıp yine de bülten göndermek önerilmez; ücretsiz içeriği indirmeyi ileti onayına bağlamak, onayın mal veya hizmet teminine ön şart yapılması yasağına aykırı düşme riski taşır; içeriği onaysız da ver, onay kutusunu isteğe bağlı ve işaretsiz bırak (`references/iys-ticari-ileti.md` bölüm 4; açık kalan kısım: "Mesaj türü sınır durumları (bilgilendirme mi, ticari ileti mi)"). Formda aydınlatma metni kalır (`references/iys-ticari-ileti.md`, `references/kvkk.md`).
- **Türkiye notu**: Hesaplayıcıların ve ücretsiz araçların dayandığı oranlar ve kurallar (KDV, kira artışı, asgari ücret gibi) Türkiye'de sık değişir; bu döngüde aracın sonuçlarını güncellik açısından da kontrol et (teyit: "Hesaplayıcıların dayandığı kurallar ve sorumluluk").
- **Çıktı**: Düşük performanslı her varlık için öncelikli bir düzeltme.

### Özellik benimseme döngüsü
*Orijinal: feature-adoption · Onay: Yasal onay (e-posta veya SMS ile dürtmede)*
- **Kontrol sıklığı**: Haftalık
- **Harekete geçme koşulu**: Elde tutmayla ilişkili değerli bir özelliği, ondan yararlanacak bir kesim az kullanıyor.
- **Amaç**: Elde tutmayla ilişkili özelliklerin benimsenmesini artırmak.
- **Kullanılan skill'ler**: `pazarlama:ilk-kullanim`, `pazarlama:eposta-akislari`, `pazarlama:analitik`
- **Döngü gövdesi**:
  1. Elde tutmayla güçlü ilişkili özellikleri ve onları kullanmayan kesimleri bul.
  2. En yüksek kaldıraçlı özellik × kesim eşleşmesini seç.
  3. Benimsemeyi artıracak bir uygulama içi dürtme veya e-posta taslakla.
- **Öz kontrol**: Özellik o kesim için gerçekten değerli mi, yoksa dürtme gürültü mü olur? İnsanların mantıklı bir nedenle atladığı özellikleri itme.
- **Durum ve tekrar güvenliği**: Kimin hangi özellik için dürtüldüğünü tut; bekleme süresine uy; benimseyenleri çıkar.
- **Durma ve çıkış**: Net bir özellik × kesim açığı yoksa atla.
- **Mevzuat kontrolü**: Önce uygulama içi mesajı tercih et. Ücretli pakete geçiş veya ek ürün öneren e-posta ya da SMS ticari iletidir (ortak kontrol). Abonenin planında zaten bulunan bir özelliğin nasıl kullanılacağını anlatan ileti "temin edilen hizmetin kullanımı"na ilişkindir ve onaysız gönderilebilir; planında olmayan ücretli özelliği veya üst paketi öne çıkarırsa tanıtımdır (`references/iys-ticari-ileti.md` bölüm 5). Plana dahil yeni bir özelliğin duyurusu gibi sınır durumlarda onaylı alıcılara gönder.
- **Türkiye notu**: Mobil uygulamalarda uygulama içi mesaj ve bildirim kullan; bildirimle tanıtımın durumu ortak kontroldeki sınır durumlardandır.
- **Çıktı**: Onaya sunulmuş bir benimseme dürtmesi.

---

## Elde tutma

### Kayıp sinyali döngüsü
*Orijinal: churn-signal · Onay: Yasal onay*
- **Kontrol sıklığı**: Günlük (veya tetikleyiciyle)
- **Harekete geçme koşulu**: Bir hesap yeni olarak kayıp riski eşiğini geçiyor ve henüz bir müdahalede değil.
- **Amaç**: Risk altındaki bir hesap ayrılmadan önceki kısa pencerede müdahale etmek.
- **Kullanılan skill'ler**: `pazarlama:abone-kaybi` (→ `references/saglik-puani.md`), `pazarlama:analitik`, `pazarlama:eposta-akislari`
- **Döngü gövdesi**:
  1. Hesapları kayıp riski sinyallerine göre puanla (kullanım düşüşü, kullanıcı sayısında azalma, başarısız ödeme, destek şikâyetleri).
  2. Yeni risk altına giren hesapları ayır.
  3. Her birini doğru müdahaleyle eşle (yeniden etkileşim e-postası, müşteri başarı ekibinin teması, teklif) ve onaya sun.
- **Öz kontrol**: "Düşüş" gerçek bir eğilim mi, yoksa hafta sonu veya tatil çukuru mu? Hesabın kendi temel çizgisiyle karşılaştır.
- **Durum ve tekrar güvenliği**: Etkin bir müdahaledeki hesabı asla yeniden tetikleme; denemeler arasında bekleme süresi.
- **Durma ve çıkış**: Yeni risk altına giren yoksa atla. Yüksek değerli hesaplarda kendiliğinden e-posta göndermek yerine insana ilet.
- **Mevzuat kontrolü**: Kalma teklifi veya indirim içeren ileti ticari iletidir (ortak kontrol). Puanlama ürün kullanımı ve ödeme verisiyle yapılır; destek kaydındaki kişisel içerik başka amaca taşınmaz (`references/kvkk.md`). Kalma teklifi iptali zorlaştıramaz (`references/tuketici-ve-abonelik.md`).
- **Türkiye notu**: Bayram tatilleri, yaz dönemi ve okul tatilleri birçok üründe kullanımı geçici düşürür; eşiği bu dönemlerde hesabın geçen yılki aynı dönemine göre oku. Ödeme kaynaklı riskler için başarısız ödeme kurtarma döngüsü.
- **Çıktı**: Onaya sunulmuş müdahalelerle öncelikli bir risk listesi.

### Yaşam döngüsü e-postası yenileme döngüsü
*Orijinal: lifecycle-email-refresh · Onay: Yasal onay*
- **Kontrol sıklığı**: Aylık
- **Harekete geçme koşulu**: Bir dizideki e-posta gerçek etkileşimde düşük performans gösteriyor veya eskimiş içerik taşıyor.
- **Amaç**: Otomatik dizileri ürün ve kitle değiştikçe çalışır tutmak.
- **Kullanılan skill'ler**: `pazarlama:eposta-akislari`, `pazarlama:analitik`, `pazarlama:metin-duzeltme`
- **Döngü gövdesi**:
  1. E-posta başına performansı çek: tıklama, dönüşüm, cevap, abonelikten çıkma, spam şikâyeti, geri dönen (**açılma değil**: gizlilik değişikliklerinden sonra açılma takibi güvenilmez).
  2. Zayıf performanslıları ve eskimiş referansları (eski özellikler, tarihler, fiyatlar) işaretle.
  3. En zayıflar için yeniden yazım veya konu satırı testi taslakla.
- **Öz kontrol**: Oranların anlamlı olması için e-posta başına yeterli gönderim var mı?
- **Durum ve tekrar güvenliği**: E-posta başına son düzenleme tarihini tut; yeniden test etmeden önce bekleme süresi.
- **Durma ve çıkış**: Bütün diziler sağlıklıysa atla. **Şikâyet veya geri dönüş oranı yükselen her diziyi durdur ve insana ilet: bu bir metin rötuşu değil, teslim edilebilirlik acil durumudur.**
- **Mevzuat kontrolü**: Yeniden yazım bir bilgilendirme iletisine (sipariş, kargo, fatura) indirim veya ürün önerisi eklemez; eklerse ileti ticari iletiye döner ve yalnız onaylı alıcılara gider (ortak kontrol). Eskimiş fiyat ve indirim ifadeleri `references/indirim-ve-fiyat.md`'ye göre düzeltilir.
- **Türkiye notu**: E-ticarette terk edilen sepet ve tekrar satın alma akışları en çok yenilenecek dizilerdir; terk edilen sepet hatırlatması sınır durumdur, güvenli yol onaylı alıcılardır (`pazarlama:eposta-akislari` → `references/turkce-eposta-ornekleri.md`). Efsane Cuma ve 11.11 gibi dönemlerin kampanya e-postalarını dizi performansına katma.
- **Çıktı**: Onaya sunulmuş yeniden yazımlar ve konu satırı testleri.

### Yeniden etkileşim döngüsü
*Orijinal: re-engagement · Onay: Yasal onay*
- **Kontrol sıklığı**: Haftalık
- **Harekete geçme koşulu**: Bir kullanıcı yeni olarak hareketsizlik eşiğini geçiyor.
- **Amaç**: Hareketsiz kullanıcıları tamamen kaybetmeden geri kazanmak.
- **Kullanılan skill'ler**: `pazarlama:eposta-akislari`, `pazarlama:sms-ve-whatsapp`, `pazarlama:teklif-tasarimi`
- **Döngü gövdesi**:
  1. Hareketsizlik eşiğini yeni geçen kullanıcıları bul.
  2. Geri kazanım açısını seç (yeni özellik, teklif, "seni özledik", kapanış uyarısı).
  3. İletiyi taslakla; gelecek hafta yeniden hedeflenmesinler diye bastırmayı ayarla.
- **Öz kontrol**: Gerçekten hareketsiz mi, yoksa ürünü doğası gereği seyrek kullanan biri mi? Sağlıklı hesapları rahatsız etme.
- **Durum ve tekrar güvenliği**: Kullanıcı başına geri kazanım denemelerini `sayaclar` içinde tut; her gönderimden sonra bekleme süresi boyunca bastır.
- **Durma ve çıkış**: N başarısız denemeden sonra başka bir e-posta değil, kapanışa (sunset) geç.
- **Mevzuat kontrolü**: Teklif veya tanıtım içeren geri kazanım iletisi ticari iletidir; e-posta ve SMS için ayrı İYS onayı gerekir. Hesabını kapatmış veya aboneliğini iptal etmiş kişiye giden geri kazanım iletisi sınır durumdur (ortak kontrol). İndirim içeren teklif `references/indirim-ve-fiyat.md`'ye uyar.
- **Türkiye notu**: Kapanışta uzun süre etkileşmeyen alıcıyı gönderim listesinden çıkarmak teslim edilebilirliği korur; ret ve onay kayıtları silinmez ([dongu-durumu.md](dongu-durumu.md)).
- **Çıktı**: Onaya sunulmuş bir geri kazanım iletisi ve güncellenmiş bastırma listesi.

### E-posta teslim edilebilirliği döngüsü
*Orijinal: email-deliverability · Onay: Rapor (bastırma kendiliğinden)*
- **Kontrol sıklığı**: Haftalık
- **Harekete geçme koşulu**: Geri dönüş, şikâyet veya abonelikten çıkma oranları yükseliyor ya da liste temizliği bozuluyor.
- **Amaç**: Gönderen itibarını ve gelen kutusuna düşmeyi korumak.
- **Kullanılan skill'ler**: `pazarlama:eposta-akislari`, `pazarlama:analitik`
- **Döngü gövdesi**:
  1. Geri dönenleri, spam şikâyetlerini, abonelikten çıkmaları, alan adı sağlığını (SPF, DKIM, DMARC) ve gelen kutusu sinyallerini izle.
  2. Yükselen sorun oranlarını veya kimlik doğrulama sorunlarını işaretle.
  3. Eylem öner: kalıcı geri dönenleri bastır, uzun süredir etkileşmeyenleri kapanışa al, kimlik doğrulamayı düzelt, gönderim hızını düşür.
- **Öz kontrol**: Sıçrama tek bir gönderimden mi, bir eğilimden mi? Son kampanyalarla ilişkilendir.
- **Durum ve tekrar güvenliği**: Bastırılmış adresleri ve son temizlik tarihini tut.
- **Durma ve çıkış**: Bütün ölçütler sağlıklıysa kaydet ve atla. **Şikâyet oranındaki sıçramayı hemen insana ilet**: itibar zararı hızla birikir.
- **Mevzuat kontrolü**: Abonelikten çıkma bir rettir: gönderim mevzuattaki süre içinde durur ve ret İYS'ye bildirilir. Ret sayısındaki ani artış, ret yolunun çalışıp çalışmadığını kontrol etmek için de bir nedendir (`references/iys-ticari-ileti.md`).
- **Türkiye notu**: Gmail ve Microsoft'un toplu gönderici kuralları Türk alıcılara gönderimde de geçerlidir (`pazarlama:soguk-eposta` → `references/teslim-edilebilirlik.md`). İYS'de ret durumundaki adreslerin gönderim aracının bastırma listesine düştüğünü de kontrol et.
- **Çıktı**: Bir teslim edilebilirlik raporu ve bastırma/temizlik eylem listesi.

### Müşterinin sesi döngüsü
*Orijinal: voice-of-customer · Onay: Rapor · KVKK sınırı*
- **Kontrol sıklığı**: Haftalık
- **Harekete geçme koşulu**: Yeni geri bildirim (NPS, anket, destek kaydı, yorum, görüşme) geldi.
- **Amaç**: Geri bildirimi doğru eyleme yönlendirmek **ve** pazarlama girdisi olarak işlemek.
- **Kullanılan skill'ler**: `pazarlama:musteri-arastirmasi`, `pazarlama:abone-kaybi`, `pazarlama:tavsiye-programi`, `pazarlama:metin-yazarligi`
- **Döngü gövdesi**:
  1. Kaynaklardan yeni geri bildirimi topla.
  2. Yönlendir: kötüleyenler ve risk altındakiler → kurtarma (`pazarlama:abone-kaybi`); destekleyenler → tavsiye veya yorum isteği (`pazarlama:tavsiye-programi`); tekrar eden acı veya istek → deney ve metin girdisi.
  3. Metin, SSS ve itiraz karşılama için müşterinin birebir dilini çıkar.
- **Öz kontrol**: Bir tema gerçek bir kalıp mı, yoksa tek bir yüksek ses mi? Harekete geçmeden önce asgari bir sayı iste.
- **Durum ve tekrar güvenliği**: İşlenen geri bildirim kimliklerini tut; aynı kaydı asla iki kez yönlendirme.
- **Durma ve çıkış**: Yeni geri bildirim yoksa atla. Hassas veya hukuki şikâyetleri ve KVKK başvurusu niteliğindeki talepleri insana ilet.
- **Mevzuat kontrolü**: Birebir alıntılar iç kullanım içindir; müşterinin adıyla veya tanınabilir biçimde reklamda ya da sitede kullanmak izin ister (`references/kvkk.md`; teyit: "Müşteri adı, fotoğrafı ve yorumunun reklamda kullanılmasında hukuki sebep"). Görüşme ve çağrı kaydında kısa bir "kayıt alınmaktadır" anonsu tek başına aydınlatma sayılmaz ve rızasız kayıt ceza hukukunda da suçtur (`references/kvkk.md` bölüm 15); araştırma kayıtlarının hukuki sebebi ve saklama süresi teyit listesinde ("Görüşme ve çağrı kayıtları"). Sağlık gibi özel nitelikli veri içeren geri bildirimi pazarlama girdisine aktarma.
- **Türkiye notu**: Kaynaklar: Şikayetvar, pazaryeri yorumları ve soru-cevapları, Google Yorumları, App Store / Google Play, Ekşi Sözlük, WhatsApp destek konuşmaları (`pazarlama:musteri-arastirmasi` → `references/kaynak-rehberleri.md`). Şikâyet platformları şikâyeti yayımlamadan önce işletmeye cevap süresi tanır; bu döngüden çıkan şikâyetleri bekletme (`references/reklam-ve-etkileyici.md`).
- **Çıktı**: Yönlendirilmiş eylemler ve pazarlama için bir dil ve içgörü özeti.

---

## Gelir

### Deneme dönüşüm döngüsü
*Orijinal: trial-conversion · Onay: Yasal onay*
- **Kontrol sıklığı**: Günlük
- **Harekete geçme koşulu**: Bir deneme kullanıcısı dönüşüm açısından önemli bir ana geliyor (denemenin ortası, bitişe yakın, aktive olmuş ama ödememiş).
- **Amaç**: Zamanı iyi seçilmiş dürtmelerle daha çok denemeyi ücretliye çevirmek.
- **Kullanılan skill'ler**: `pazarlama:eposta-akislari`, `pazarlama:odeme-duvari`, `pazarlama:analitik`, `pazarlama:teklif-tasarimi`
- **Döngü gövdesi**:
  1. Etkin denemeleri aşamaya ve aktivasyon düzeyine göre ayır.
  2. Her birini doğru dürtmeyle eşle (değer özeti, kullanım ipucu, bitişe yakın hatırlatma, teklif).
  3. Dürtmeyi onaya sun.
- **Öz kontrol**: Kullanıcı ücretli teklifin karşılık bulacağı kadar aktive mi, yoksa önce daha fazla değer görmesi mi gerekiyor?
- **Durum ve tekrar güvenliği**: Deneme başına gönderilen dürtmeleri tut; sıklığa uy; dönüşenleri çıkar.
- **Durma ve çıkış**: Harekete geçilecek aşamada deneme yoksa atla. Tek bir deneme kullanıcısına aşırı ileti gönderme.
- **Mevzuat kontrolü**: Henüz satın alma yapmamış deneme kullanıcısına giden kullanım ipucu sınır durumdur (ortak kontrol); ücretli pakete geçiş çağrısı, indirim veya teklif içeren ileti ticari iletidir. Onayı olmayana uygulama içi mesaj göster. Kart bilgisi alıp otomatik ücretli aboneliğe geçiren kurguya "ücretsiz deneme" demek Reklam Kurulu kararlarında yanıltıcı bulundu; dönüşüm iletilerinde de aboneliğin başladığını açıkça söyleyen dil kullan (`references/tuketici-ve-abonelik.md` bölüm 12). Cayma istisnasında onayın biçimi teyit listesinde ("Deneme süreleri ve cayma istisnası").
- **Türkiye notu**: Bitişe yakın hatırlatmada KDV dâhil TL tutarı ve otomatik yenileme bilgisini açık yaz. Mobil uygulamada deneme ve abonelik App Store / Google Play üzerinden yönetilir (`pazarlama:odeme-duvari`).
- **Çıktı**: Onaya sunulmuş, aşamaya uygun deneme dürtmeleri.

### PQL ve yükseltme niyeti döngüsü
*Orijinal: PQL / upgrade-intent · Onay: Yasal onay*
- **Kontrol sıklığı**: Günlük
- **Harekete geçme koşulu**: Ücretsiz veya deneme kullanıcısı ürün içinde satın alma niyeti gösteriyor (kullanım sınırları, ana özellik kullanımı, ekip davetleri).
- **Amaç**: Yüksek niyetli kullanıcıları yakalamak ve yükseltme temasını doğru anda hazırlamak.
- **Kullanılan skill'ler**: `pazarlama:analitik`, `pazarlama:satis-destegi`, `pazarlama:gelir-operasyonlari`
- **Döngü gövdesi**:
  1. Ücretsiz ve deneme kullanıcılarını PQL (ürünle nitelikli lead) sinyallerine göre puanla.
  2. Yeni nitelikli olanları öne çıkar.
  3. Doğru hareketi hazırla (uygulama içi yükseltme istemi, yüksek değerlilere satış desteği, hedefli e-posta).
- **Öz kontrol**: Sinyal gerçek bir satın alma niyeti mi, rastlantısal kullanım mı? Yanlış pozitifleri önlemek için eşiği ayarla.
- **Durum ve tekrar güvenliği**: İşlem yapılmış PQL'leri tut; bekleme süresi içinde yeniden yönlendirme.
- **Durma ve çıkış**: Yeni nitelikli kullanıcı yoksa atla. Yüksek değerli hesapları insana yönlendir; satışı kendiliğinden kapatma.
- **Mevzuat kontrolü**: Hedefli e-posta, SMS ve satış ekibinin telefonla teması ticari ileti kurallarına tabidir: bireysel kullanıcıda İYS onayı; kurumsal hesapta tacir/esnaf dayanağı ve İYS kaydı (`references/iys-ticari-ileti.md`). Ürün kullanım verisini satış amacıyla puanlamak aydınlatma metninde yer almalı (`references/kvkk.md`). Ekip daveti alan kişi henüz müşteri değildir; davet iletisi sınır durumdur.
- **Türkiye notu**: Satış teması telefonla veya WhatsApp'la yapılacaksa sesli arama ve mesaj kanallarının onayı ayrı tutulur; satış ekibine giden listede her kişinin onay durumu görünsün (`pazarlama:gelir-operasyonlari` → `references/turkiye-crm-ve-uyum.md`).
- **Çıktı**: Hazırlanmış hareketleriyle öncelikli bir PQL listesi.

### Fiyat sayfası deney döngüsü
*Orijinal: pricing-page-experiment · Onay: Yayın onayı · Türkiye'de kısmen kısıtlı*
- **Kontrol sıklığı**: Aylık (testler daha uzun sürer)
- **Harekete geçme koşulu**: Sayfada süren bir test yok ve değerli bir hipotez var; ya da süren bir test sonuçlandı.
- **Amaç**: Fiyat sayfası dönüşümünü **ve gelirin kalitesini** sürekli iyileştirmek.
- **Kullanılan skill'ler**: `pazarlama:fiyatlandirma`, `pazarlama:ab-testi`, `pazarlama:donusum-optimizasyonu`
- **Döngü gövdesi**:
  1. Fiyat sayfası dönüşümünü, paket dağılımını ve ziyaretçi başına geliri gözden geçir.
  2. Tek bir fiyatlama, paketleme veya metin hipotezi üret ya da sonuçlanan testi oku.
  3. Tasarımı ve analizi `pazarlama:ab-testi`'ne devret; temiz bir kazananı yayına almayı öner.
- **Öz kontrol**: Kazananları **yalnız dönüşüm oranına göre değil; ziyaretçi başına gelir, paket dağılımı, iadeler, paket düşürmeler, kayıp ve destek yüküne göre değerlendir.** Süren test, sonuç ilan edilmeden önce istatistiksel olarak tamamlandı mı?
- **Durum ve tekrar güvenliği**: Süren testi ve sonuçlanan testlerin günlüğünü `acik_isler` içinde tut; aynı sayfada çakışan bir test başlatma.
- **Durma ve çıkış**: Test sürüyorsa bekle. **Dönüşümü artırıp ziyaretçi başına geliri düşüren veya iadeleri ya da kaybı artıran bir varyantı yayına alma.**
- **Mevzuat kontrolü**: Fiyatlar tüm vergiler dâhil TL gösterilir; üstü çizili fiyat ve indirim gösterimi önceki fiyat kuralına uyar (`references/indirim-ve-fiyat.md`).
- **Türkiye notu**: Test grubuna atama çerez, cihaz, konum veya üyelik geçmişi gibi kişisel verilere dayanıyorsa kişiselleştirilmiş fiyat kuralı uygulanır ve bu bilgi güncel fiyatla aynı alanda gösterilir (`references/indirim-ve-fiyat.md` bölüm 8); hiç kişisel veri kullanmayan tamamen rastgele atamanın durumu teyit listesindedir ("Rastgele fiyat testleri"). Hukukçu teyidine kadar bu döngü paket yapısını, metni, düzeni, yıllık/aylık sunumu ve taksit gösterimini test eder; aynı paket için farklı kişilere farklı fiyat göstermez. Enflasyon döneminde bir zammın ardından gelen dönüşüm düşüşünü test sonucu sanma.
- **Çıktı**: Bir test sonucu ve sonraki hipotez.

### Ödeme duvarı iyileştirme döngüsü
*Orijinal: paywall-optimization · Onay: Yayın onayı · Türkiye'de kısmen kısıtlı*
- **Kontrol sıklığı**: Aylık
- **Harekete geçme koşulu**: Süren bir ödeme duvarı testi yok ve bir hipotez var; ya da biri sonuçlandı.
- **Amaç**: Gelirin kalitesini bozmadan uygulama içi yükseltme dönüşümünü iyileştirmek.
- **Kullanılan skill'ler**: `pazarlama:odeme-duvari`, `pazarlama:ab-testi`, `pazarlama:analitik`
- **Döngü gövdesi**:
  1. Ödeme duvarı görüntüleme → yükseltme dönüşümünü ve terk noktalarını çek.
  2. Tek bir hipotez kur (tetikleyici zamanlaması, çerçeve, paket çapası) ya da sonuçlanan testi oku.
  3. Yürütmeyi `pazarlama:ab-testi`'ne devret.
- **Öz kontrol**: Pakete ve kohorta göre ayır: toplam sayı çöken bir kesimi gizleyebilir. Dönüşümle birlikte iadeleri ve paket düşürmeleri izle.
- **Durum ve tekrar güvenliği**: Süren ve sonuçlanan testleri tut; çakışan test yok.
- **Durma ve çıkış**: Test sürüyorsa bekle. İadeleri veya kaybı artıran bir dönüşüm kazancını yayına alma.
- **Mevzuat kontrolü**: Ödeme duvarında fiyat, yenileme dönemi ve iptal yolu açık; sahte aciliyet yok (`references/reklam-ve-etkileyici.md`, `references/tuketici-ve-abonelik.md`).
- **Türkiye notu**: Rastgele fiyat testi kısıtı burada da geçerlidir (fiyat sayfası deney döngüsü). App Store ve Google Play'de fiyatlar Türkiye için ayrı belirlenir; mağazaların kendi deney araçlarıyla fiyat denerken de aynı teyit sorusu geçerlidir (`pazarlama:odeme-duvari`, `pazarlama:uygulama-magazasi`).
- **Çıktı**: Bir test sonucu ve sonraki hipotez.

### Genişleme ve üst satış döngüsü
*Orijinal: expansion / upsell · Onay: Yasal onay*
- **Kontrol sıklığı**: Haftalık
- **Harekete geçme koşulu**: Mevcut ücretli bir hesap genişleme sinyaline ulaşıyor (sınırlara yakın kullanım, eklenen kullanıcılar, yeni kullanım alanı).
- **Amaç**: Mevcut müşterilerden, zamanı iyi seçilmiş üst ve çapraz satışla geliri büyütmek.
- **Kullanılan skill'ler**: `pazarlama:gelir-operasyonlari`, `pazarlama:satis-destegi`, `pazarlama:eposta-akislari`
- **Döngü gövdesi**:
  1. Ücretli hesapları genişleme sinyallerine göre puanla.
  2. Yeni genişlemeye hazır hesapları öne çıkar.
  3. Doğru hareketi hazırla (kullanıma dayalı yükseltme istemi, müşteri başarı yöneticisinin teması, çapraz satış teklifi).
- **Öz kontrol**: Hesap, üst satışın ilişkiyi bozmayacağı kadar sağlıklı mı? Risk altındaki hesaba üst satış yapma; o kayıp sinyali döngüsünün işidir.
- **Durum ve tekrar güvenliği**: Hesap başına üst satış temaslarını tut; sıklığa uy.
- **Durma ve çıkış**: Genişlemeye hazır hesap yoksa atla. Stratejik hesapları insana yönlendir.
- **Mevzuat kontrolü**: Çapraz satış teklifi ve yükseltme e-postası ticari iletidir: bireysel müşteride İYS onayı, kurumsal müşteride tacir/esnaf dayanağı ve İYS kaydı. Kullanım sınırı bildirimi gibi bir bilgilendirme iletisine teklif ekleme. Yükseltme ve yenileme koşulları `references/tuketici-ve-abonelik.md`; işi için abonelik alan şirket, şahıs işletmesi veya serbest meslek sahibi kural olarak tüketici sayılmaz (`references/tuketici-ve-abonelik.md` bölüm 15); hem iş hem kişisel kullanım gibi karma durumlar teyit listesinde ("Tüketici mevzuatının kurumsal (B2B) aboneliklere uygulanması").
- **Türkiye notu**: Kur ve enflasyon nedeniyle yenilemede fiyat artışı varsa onu üst satışla aynı iletide birleştirme; önce fiyat değişikliğini açıkça bildir (`pazarlama:fiyatlandirma`).
- **Çıktı**: Hazırlanmış hareketleriyle öncelikli bir genişleme listesi.

### Başarısız ödeme kurtarma döngüsü
*Orijinal: failed-payment / dunning · Onay: Yasal onay (şablonlar)*
- **Kontrol sıklığı**: Günlük
- **Harekete geçme koşulu**: Bir ödeme başarısız oluyor veya bir kartın süresi dolmak üzere.
- **Amaç**: İstemsiz kaybı kurtarmak; orijinal pakete göre çoğu zaman en yüksek getirili elde tutma işidir.
- **Kullanılan skill'ler**: `pazarlama:gelir-operasyonlari`, `pazarlama:eposta-akislari`, `pazarlama:abone-kaybi` (→ `references/basarisiz-odeme-kurtarma.md`)
- **Döngü gövdesi**:
  1. Başarısız ödemeleri ve yaklaşan kart son kullanma tarihlerini tespit et.
  2. Kurtarma dizisini tetikle (ret türüne göre yeniden deneme takvimi ve giderek netleşen kart güncelleme iletileri).
  3. Süren başarısızlıkları bir insana veya müşteri başarı ekibine yönlendir.
- **Öz kontrol**: Başarısızlık istemsiz mi (kart sorunu), yoksa bilinçli bir iptal mi? Ayrılmayı seçen birine hatırlatma gönderme.
- **Durum ve tekrar güvenliği**: Hesap başına kurtarma aşamasını `sayaclar` içinde tut; yeniden deneme takvimine uy; ödeme alınınca dur.
- **Durma ve çıkış**: Son denemeden sonra politikaya göre insana ilet veya hesabı devre dışı bırak; sonsuza kadar dönme.
- **Mevzuat kontrolü**: Ödeme hatırlatması bilgilendirme iletisidir; içine indirim kodu, ürün önerisi veya tanıtım eklenirse ticari iletiye dönebilir (`references/iys-ticari-ileti.md`). Tahsilat ve borç hatırlatmasında hiçbir mal veya hizmet özendirilemez; "Planını düşür" gibi başka paket önermek özendirmedir ve onay gerektirir (`references/iys-ticari-ileti.md` bölüm 5). Bu yüzden hatırlatma yalnız borç, tutar ve kart güncellemeye odaklanır. Erişimi kesme, ek süre ve iptal koşulları `references/tuketici-ve-abonelik.md`'ye uyar. Şablonları bir kez insan onaylar; döngü onaylı şablonlarla kendi başına çalışır.
- **Türkiye notu**: Ret nedenlerini Türkiye'ye göre sınıfla (limit yetersiz, internet alışverişine kapalı kart, 3D Secure, sanal kart); limit yetersizliğinde yeniden denemeyi ekstre ve maaş dönemlerinden sonraya kaydır (`pazarlama:abone-kaybi` → `references/basarisiz-odeme-kurtarma.md`). iyzico, PayTR ve uygulama mağazası aboneliklerinde yeniden deneme altyapının kendi kurallarına bağlıdır.
- **Çıktı**: Etkin bir kurtarma kuyruğu ve kurtarma durumu.

---

## Tavsiye ve savunuculuk

### Tavsiye dürtme döngüsü
*Orijinal: referral-nudge · Onay: Yasal onay*
- **Kontrol sıklığı**: Haftalık
- **Harekete geçme koşulu**: Bir kullanıcı "mutlu an"a (kilometre taşı, olumlu NPS) ulaşıyor ve yakın zamanda kendisinden istenmemiş.
- **Amaç**: Tavsiyeyi kullanıcılar en memnunken istemek.
- **Kullanılan skill'ler**: `pazarlama:tavsiye-programi`, `pazarlama:eposta-akislari`
- **Döngü gövdesi**:
  1. Mutlu bir ana yeni ulaşan ve istek bekleme süresinde olmayan kullanıcıları bul.
  2. Doğru istekle eşle (paylaşım bağlantısı, teşvik, yorum isteği).
  3. İsteği onaya sun.
- **Öz kontrol**: Gerçekten mutlu bir an mı, yoksa herhangi bir olay mı? Kötü zamanlanmış istek iyi niyeti aşındırır.
- **Durum ve tekrar güvenliği**: Bekleme süresine uy: aynı kullanıcıdan pencere içinde asla iki kez isteme.
- **Durma ve çıkış**: Mutlu anda kimse yoksa atla.
- **Mevzuat kontrolü**: Tavsiye ve yorum isteği iletisi ile tavsiye edenin verdiği arkadaşa sistemin gönderdiği davet sınır durumlardır (ortak kontrol); güvenli yol uygulama içi istek veya onaylı alıcılar. Ödüllü tavsiyede paylaşımın ödüllü olduğu belirtilir. Teşviki olumlu yoruma veya yüksek puana bağlamak kurallara aykırılık riski taşır, yorumu yalnız satın alanlar yapabilir (`references/reklam-ve-etkileyici.md` bölüm 11). Katılım için ödeme isteyen ve alt seviyelerden pay dağıtan kurgular piramit satış riskidir (`references/cekilis-ve-kampanya.md` bölüm 12). Koşulsuz yorum teşviki ("Gerçek yorumlar için teşvik") ve bedelsiz çok seviyeli ödül ile nakde çevrilebilir bakiye ("Çok seviyeli tavsiye ve nakde çevrilebilir bakiye") teyit listesinde. Kura veya yarışma kurgusu `references/cekilis-ve-kampanya.md`'ye bakar.
- **Türkiye notu**: Mutlu an örnekleri: e-ticarette teslimattan sonra olumlu değerlendirme, SaaS'ta ilk ayın kilometre taşı, mobil uygulamada bir seri. Paylaşım bağlantısının WhatsApp'ta düzgün önizleme verdiğini kontrol et. Uygulama ayrıntısı: `pazarlama:tavsiye-programi` → `references/turkiye-uygulamasi.md`.
- **Çıktı**: Onaya sunulmuş, zamanı iyi seçilmiş bir tavsiye isteği.

### Yorum ve kullanıcı içeriği toplama döngüsü
*Orijinal: review-and-UGC-harvest · Onay: Yasal onay · Türkiye'de kısmen kısıtlı*
- **Kontrol sıklığı**: Haftalık
- **Harekete geçme koşulu**: Yeni yorumlar, referanslar veya kullanıcı içeriği çıktı.
- **Amaç**: Düzenli bir sosyal kanıt akışı sağlamak ve onu pazarlamaya yönlendirmek.
- **Kullanılan skill'ler**: `pazarlama:sosyal-medya`, `pazarlama:tavsiye-programi`, `pazarlama:satis-destegi`, `pazarlama:donusum-optimizasyonu`
- **Döngü gövdesi**:
  1. Son çalışmadan beri yeni yorumları, referansları, kullanıcı içeriğini ve anılmaları topla.
  2. Güç ve ilgiye göre sırala.
  3. Her birinin nereye gideceğini taslakla (sitedeki kanıt bölümü, reklam, sosyal gönderi, satış sunumu).
  4. Olumsuz her şeyi insan cevabı için işaretle.
- **Öz kontrol**: Gerçekten güçlü ve mesaja uygun mu? Zayıf kanıtı en iyi yere zorlama.
- **Durum ve tekrar güvenliği**: Toplanan kayıtları tut; aynısını asla iki kez kullanma.
- **Durma ve çıkış**: **Herkese açık yeniden kullanımdan önce izni ve platform koşullarını doğrula.** Doğrulanabilir izin yoksa veya platform yeniden kullanımı yasaklıyorsa kullanma. Olumsuz veya hassas içerik → insana ilet, kendiliğinden yayımlama.
- **Mevzuat kontrolü**: Reklamda yalnız satın alması doğrulanmış kişilerin yorumları ve kaynak mecradaki genel tabloyu yansıtacak biçimde kullanılır; yalnız olumluları seçerek yanıltıcı tablo çizme. Müşterinin adı, fotoğrafı ve içeriği kişisel veridir, izinle kullanılır; kullanıcının fotoğrafı veya videosu eser de olabilir, reklamda kullanım izni yazılı alınır. Teşvikle elde edilen içerikte bu ilişki açıkça belirtilir (`references/reklam-ve-etkileyici.md`, `references/kvkk.md`, `references/telif-ve-marka.md`; teyit: "Gerçek yorumlar için teşvik", "Müşteri adı, fotoğrafı ve yorumunun reklamda kullanılmasında hukuki sebep").
- **Türkiye notu**: Satın alma doğrulaması olmayan mecralardan gelen yorumları reklamda kullanma. Pazaryeri yorumlarını sitede veya reklamda kullanmadan önce pazaryerinin koşullarına bak; izin vermiyorsa kullanma. Teşvik ve yorum programı kuralları: `pazarlama:tavsiye-programi` → `references/yorum-platformu-kurallari.md`.
- **Çıktı**: Gideceği yere yönlendirilmiş yeni kanıt varlıkları.

### Yorum sitesi yönetimi döngüsü
*Orijinal: review-site-management · Onay: Yayın onayı*
- **Kontrol sıklığı**: Haftalık
- **Harekete geçme koşulu**: Yorum platformlarına, pazaryerlerine veya uygulama mağazalarına yeni yorumlar geliyor ya da listeler güncelliğini yitiriyor.
- **Amaç**: Üçüncü taraf yorum platformlarında itibarı ve dönüşümü korumak.
- **Kullanılan skill'ler**: `pazarlama:satis-destegi`, `pazarlama:sosyal-medya`, `pazarlama:donusum-optimizasyonu`, `pazarlama:uygulama-magazasi`, `pazarlama:pazaryeri-listeleme`
- **Döngü gövdesi**:
  1. Yorum siteleri, pazaryerleri ve uygulama mağazalarındaki yeni yorumları izle.
  2. Cevap taslakla (destekleyenlere teşekkür, kötüleyenlere yapıcı cevap).
  3. Gereken liste güncellemelerini işaretle (ekran görüntüleri, özellikler, fiyat).
- **Öz kontrol**: Cevap somut ve savunmaya geçmeyen bir dille mi yazılmış? Bir yorumcuyla asla herkesin önünde tartışma.
- **Durum ve tekrar güvenliği**: Cevaplanan yorumları tut; asla iki kez cevaplama.
- **Durma ve çıkış**: Yeni yorum veya güncelleme yoksa atla. Olumsuz veya hukuki hassasiyetteki yorumlara verilecek cevapları insan onaylar.
- **Mevzuat kontrolü**: Herkese açık cevaba sipariş numarası, telefon veya adres yazma; görüşmeyi özel kanala taşı (`references/kvkk.md`). Olumsuz yorumu kaldırtmak için yorumcuya teşvik veya baskı yok; yorum yayın kuralları `references/reklam-ve-etkileyici.md`.
- **Türkiye notu**: G2 ve Capterra yalnız global B2B yazılımlarda önemlidir; Türkiye'de öncelik Google Yorumları, Şikayetvar, pazaryeri yorumları ve soru-cevapları, App Store ve Google Play'dir. Şikâyet platformları şikâyeti yayımlamadan önce işletmeye cevap süresi tanır; döngü bu şikâyetleri öne alır. Pazaryeri cevaplarını satıcı paneli kurallarına göre bir insan gönderir (`pazarlama:pazaryeri-listeleme`); uygulama mağazası cevap kalıpları `pazarlama:uygulama-magazasi` → `references/yorum-yonetimi.md`.
- **Çıktı**: Taslak cevaplar ve bir liste güncelleme kontrol listesi.

### Başarı hikâyesi bulma döngüsü
*Orijinal: case-study-sourcing · Onay: Yasal onay*
- **Kontrol sıklığı**: Aylık
- **Harekete geçme koşulu**: Bir müşteri başarı hikâyesine değer bir sonuca ulaşıyor (güçlü sonuçlar, kilometre taşı, coşkulu geri bildirim).
- **Amaç**: Başarı hikâyeleri ve müşteri anlatıları için bir hat tutmak.
- **Kullanılan skill'ler**: `pazarlama:satis-destegi`, `pazarlama:musteri-arastirmasi`, `pazarlama:tavsiye-programi`
- **Döngü gövdesi**:
  1. Öne çıkan sonuçları veya etkileşimi olan müşterileri bul.
  2. Başarı hikâyesi için ele (sonuçlar, istekli olma, logonun değeri).
  3. Erişimi ve görüşme sorularını taslakla.
- **Öz kontrol**: Sonuçlar gerçek ve ürüne atfedilebilir mi, yoksa rastlantı mı? Bir hikâye önermeden önce doğrula.
- **Durum ve tekrar güvenliği**: Yaklaşılan müşterileri ve durumlarını tut; tekrar sormama bekleme süresine uy.
- **Durma ve çıkış**: Nitelikli aday yoksa atla. Müşteri erişimini insan onaylar.
- **Mevzuat kontrolü**: Müşterinin adını, logosunu, sonuçlarını ve alıntısını yayımlamak için yazılı izin al; logo hem eser hem marka olarak korunabilir (`references/telif-ve-marka.md`; teyit: "Telif ve marka hakları (FSEK/SMK)"), kişinin adı ve fotoğrafı kişisel veridir (`references/kvkk.md`). Rakamlı sonuç iddiaları kanıtlanabilir olmalı (`references/reklam-ve-etkileyici.md`).
- **Türkiye notu**: Bankalar, kamu kurumları ve halka açık şirketler gibi kurumsal müşterilerde logo ve sonuç paylaşımı iç onay süreci gerektirebilir; takvimi buna göre kur.
- **Çıktı**: Taslak erişimleriyle bir aday listesi.

---

## Süregelen işler

### Haftalık pazarlama gözden geçirme döngüsü
*Orijinal: weekly-marketing-review · Onay: Rapor*
- **Kontrol sıklığı**: Haftalık (pazartesi 09.00, Türkiye saati)
- **Harekete geçme koşulu**: Her zaman çalışır; bu nabızdır. Haftanın dikkat çeken hareketlerini işaretleyerek "harekete geçer".
- **Amaç**: Hiçbir şey fark edilmeden kaymasın diye sürekli, bütün huniyi kapsayan bir nabız.
- **Kullanılan skill'ler**: `pazarlama:analitik`, `pazarlama:pazarlama-plani`, `pazarlama:pazarlama-fikirleri`
- **Döngü gövdesi**:
  1. Ana AARRR ölçütlerini (edinme, aktivasyon, elde tutma, gelir, tavsiye) geçen haftaya ve plana göre çek.
  2. Aşama başına en büyük hareketi (iyi ve kötü) işaretle.
  3. Her işareti harekete geçmesi gereken döngüye veya skill'e bağla; 1-2 deney fikri öner.
- **Öz kontrol**: Alarm vermeden önce eğilimi gürültüden ayır.
- **Durum ve tekrar güvenliği**: Doğru haftalık farklar için her haftanın anlık görüntüsünü sakla.
- **Durma ve çıkış**: Elle kapatma ve hatada durma. Veri kaynağı kesilirse "veri bayat" diye raporla, asla hareket uydurma. ("Yok" değil: nabız döngüsünün bile bir kapatma anahtarı ve hata yolu vardır.)
- **Mevzuat kontrolü**: Yok.
- **Türkiye notu**: Bayram, Efsane Cuma ve okul açılışı haftalarında haftalık farkı geçen yılın aynı haftasıyla birlikte ver. E-ticarette pazaryeri satışlarını site satışlarından ayrı göster. TL tutarların yanında oranları (ROAS, dönüşüm oranı, sepet ortalamasının değişimi) raporla.
- **Çıktı**: Sorumlular ve sonraki eylemlerle tek sayfalık bir haftalık özet.

### Deney kuyruğu döngüsü
*Orijinal: experiment-backlog · Onay: Rapor*
- **Kontrol sıklığı**: Haftalık
- **Harekete geçme koşulu**: Kaydedilecek yeni hipotezler var, kuyruğun yeniden sıralanması gerekiyor veya bir test yuvası boş.
- **Amaç**: Deney hattını dolu ve öncelikli tutmak. **İnce bir sarmalayıcıdır: test tasarımını, istatistiksel analizi ve deney hızının yönetimini tamamen `pazarlama:ab-testi`'ne bırakır.**
- **Kullanılan skill'ler**: `pazarlama:ab-testi` (sahibi), `pazarlama:donusum-optimizasyonu`, `pazarlama:analitik`
- **Döngü gövdesi**:
  1. Haftanın yeni hipotezlerini topla (veri, araştırma, rakipler, destek, diğer döngüler).
  2. Kuyruğu ICE puanıyla yeniden sırala.
  3. Bir yuva boşsa en iyi fikri `pazarlama:ab-testi`'ne ver; orada bir test sonuçlandıysa öğreneni kaydet.
- **Öz kontrol**: En üstteki fikir mevcut trafikle gerçekten test edilebilir mi, yoksa ICE puanı şişirilmiş mi?
- **Durum ve tekrar güvenliği**: Gelen hipotezleri kuyrukla karşılaştırıp tekrarları ayıkla; canlı testleri `acik_isler` içinde tut.
- **Durma ve çıkış**: Kuyruk dolu ve bir test sürüyorsa yalnız yeni fikirleri kaydet. `pazarlama:ab-testi`'nin işini tekrarlama.
- **Mevzuat kontrolü**: Fiyat ve indirim içeren hipotezler fiyat sayfası deney döngüsündeki kısıta tabidir; Kurul kararları kesinlikle gerekli olmayan analitik çerezler için de açık rıza istediğinden deney ve analitik araçlarını kullanıcı "Kabul et" demeden çalıştırma (`references/kvkk.md` bölüm 6); araç türlerine özgü kategori teyit listesinde ("Deney ve ürün analitiği araçlarının çerez kategorisi").
- **Türkiye notu**: Trafiği düşük sitelerde testlerin çoğu anlamlılığa haftalarca ulaşmaz; sıralamada test edilebilirliğe ağırlık ver (`pazarlama:ab-testi` → `references/orneklem-rehberi.md`, `references/turkiye-senaryolari.md`). Testi bayram veya Efsane Cuma haftasında başlatma ya da bitirme.
- **Çıktı**: Güncellenmiş, sıralı bir kuyruk (asıl kayıt `pazarlama:ab-testi`'dedir).

### Analitik anormallik döngüsü
*Orijinal: analytics-anomaly · Onay: Rapor*
- **Kontrol sıklığı**: Günlük
- **Harekete geçme koşulu**: İzlenen bir ölçüt beklenen bandının dışına çıkıyor (normal dalgalanmanın ötesinde sıçrama veya düşüş).
- **Amaç**: İyi veya kötü, bozulan her şeyi günlerce fark edilmeden sürmeden yakalamak.
- **Kullanılan skill'ler**: `pazarlama:analitik`
- **Döngü gövdesi**:
  1. Ana ölçütleri (trafik, kayıt, dönüşüm, gelir, harcama) normal aralıklarıyla karşılaştır.
  2. Anormallikleri işaretle; gerçek bir olayı takipten kaynaklanan bir hatadan ayır.
  3. Her birini teşhis için sorumlu döngüye veya kişiye yönlendir.
- **Öz kontrol**: Anormallik gerçek mi, yoksa takipten veya mevsimden mi kaynaklanıyor? Alarm vermeden önce bilinen nedenleri (tatil, lansman, yayına alma) kontrol et.
- **Durum ve tekrar güvenliği**: Uyarılan anormallikleri tut; süren aynı anormalliği her gün yeniden uyarma.
- **Durma ve çıkış**: Bütün ölçütler bant içindeyse sessiz kal (uyarı yoksa iyi demektir). Gelir veya harcama anormalliğini hemen insana ilet.
- **Mevzuat kontrolü**: Yok.
- **Türkiye notu**: Bilinen nedenler listesine Türkiye takvimini ekle: kayan bayramlar ve arife günleri, Efsane Cuma, 11.11, yılbaşı, maaş günleri, büyük maçlar ve seçim günleri; ayrıca deprem gibi olağanüstü olaylar ve büyük ödeme veya kargo kesintileri. Kur sıçramalarında TL gelir ve harcama ölçütleri anormal görünebilir; oranlara da bak.
- **Çıktı**: Bir sorumluya yönlendirilmiş anormallik uyarısı, ya da hiçbir şey.

### Marka anılma ve itibar döngüsü
*Orijinal: brand-mention / reputation · Onay: Yayın onayı · KVKK sınırı*
- **Kontrol sıklığı**: Günlük
- **Harekete geçme koşulu**: Herhangi bir yerde anlamlı bir marka anılması çıkıyor (yalnız etkileşim için dinlediğin yerlerde değil).
- **Amaç**: İtibarı izlemek ve korumak; önemli olduğu yerde cevap vermek.
- **Kullanılan skill'ler**: `pazarlama:sosyal-medya`, `pazarlama:halkla-iliskiler`
- **Döngü gövdesi**:
  1. Açık web, sosyal medya ve forumları marka anılmaları için tara.
  2. Duygu, erişim ve riske göre sınıfla.
  3. Yönlendir: olumlu → paylaş veya teşekkür et; olumsuz veya riskli → insan incelemesi için taslak cevap; bağlantısız anılma → geri bağlantı adayı bulma döngüsü.
- **Öz kontrol**: Olumsuz bir anılma cevap gerektiriyor mu, yoksa cevap vermek onu büyütür mü? Erişimi ve meşruiyeti tart.
- **Durum ve tekrar güvenliği**: Anılma kimliğine göre tekrarları ayıkla; ele alınan anılmaları tut.
- **Durma ve çıkış**: Anlamlı anılma yoksa atla. **Olumsuz veya kriz niteliğindeki anılmalara cevapları her zaman insan onaylar**; bir şikâyete asla kendiliğinden cevap verme.
- **Mevzuat kontrolü**: Konuyu ve markayı izle, kişi profili biriktirme (teyit: "Herkese açık paylaşım, yorum ve şikâyetleri toplamak"); herkese açık cevaba kişisel veri yazma (`references/kvkk.md`). Olumlu bir anılmayı reklamda kullanmak, yorum ve kullanıcı içeriği toplama döngüsündeki izin kurallarına tabidir.
- **Türkiye notu**: Türk kaynakları: Ekşi Sözlük, Şikayetvar, X, Instagram yorumları, forumlar, pazaryeri soru-cevapları, Google Yorumları (`pazarlama:sosyal-medya` → `references/dinleme.md`). Kriz iletişimi: `pazarlama:halkla-iliskiler` → `references/kriz-iletisimi.md`. Marka adına sahte hesapla veya "kendiliğinden" görünen yorumla cevap verme.
- **Çıktı**: Yönlendirilmiş eylemlerle bir anılma özeti.

### Takip doğrulama döngüsü
*Orijinal: tracking-QA · Onay: Rapor*
- **Kontrol sıklığı**: Haftalık (ve her yayına almada veya kampanya başlangıcında)
- **Harekete geçme koşulu**: Analitik, pikseller, UTM'ler veya dönüşüm olayları eksik, yanlış tetikleniyor ya da yanlış yapılandırılmış.
- **Amaç**: Ölçüm katmanını güvenilir tutmak; diğer bütün döngüler ona bağlıdır.
- **Kullanılan skill'ler**: `pazarlama:analitik`, `pazarlama:donusum-takibi`
- **Döngü gövdesi**:
  1. Ana olayların doğru tetiklendiğini, piksellerin yerinde olduğunu, UTM'lerin tutarlı olduğunu ve dönüşümlerin atfedildiğini doğrula.
  2. Özellikle yayına almalardan veya yeni kampanyalardan sonra bozuk, eksik veya çift sayılan takibi işaretle.
  3. Düzeltme öner.
- **Öz kontrol**: Gerçekten bozuk mu, yoksa beklenen bir değişiklik mi? Bilinen sağlam bir temel çizgiyle karşılaştır.
- **Durum ve tekrar güvenliği**: Açık takip sorunlarını tut; yeniden açmak yerine güncelle.
- **Durma ve çıkış**: Bütün takip sağlıklıysa "temiz" diye kaydet. **Bozuk bir gelir veya dönüşüm olayını hemen insana ilet**: düzeltilene kadar ona bağlı bütün döngüler kördür.
- **Mevzuat kontrolü**: Takip etiketlerinin çerez tercihine uyduğunu da kontrol et: onay gerektiren çerezler onay verilmeden çalışmamalı (`references/kvkk.md`); reklam pikselleri reklam çerezleriyle aynı rıza kapsamında tutulur ve kullanıcı kabul etmeden çalışmaz (`references/kvkk.md` bölüm 14); sunucu tarafı dönüşüm araçlarına özgü Kurul tutumu teyit listesinde ("Reklam pikselleri ve benzeri teknolojiler").
- **Türkiye notu**: Türk e-ticaret altyapılarının hazır entegrasyonları ile elle eklenen etiketler aynı olayı iki kez sayabilir; altyapıya özgü kontroller `pazarlama:donusum-takibi` → `references/e-ticaret-altyapilari.md`. Pazaryeri satışları site analitiğinde görünmez; ayrı bir kaynak olarak raporla. GA4 ile CRM veya altyapı paneli arasındaki farklar için `pazarlama:donusum-takibi` → `references/rakam-farklari.md`.
- **Çıktı**: Öncelikli düzeltmeleriyle bir takip doğrulama raporu.

### İddia kayması döngüsü
*Orijinal: claim-drift · Onay: Yayın onayı*
- **Kontrol sıklığı**: Ürüne her yayına almada veya değişiklik birleştirmede, ya da günlük
- **Harekete geçme koşulu**: Bir ürün değişikliği (fiyat, paket sınırı, özellik, entegrasyon, desteklenen platform) bir pazarlama yüzeyindeki bir ifadeyi yanlış hâle getiriyor.
- **Amaç**: Sitenin, dokümanların, karşılaştırma sayfalarının ve reklamların artık var olmayan bir ürünü anlatmasını durdurmak.
- **Kullanılan skill'ler**: `pazarlama:urun-pazarlama`, `pazarlama:metin-duzeltme`, `pazarlama:karsilastirma-sayfalari`, `pazarlama:fiyatlandirma`
- **Döngü gövdesi**:
  1. Son çalışmadan beri ürün değişikliklerini oku: birleştirilen PR'lar, commit'ler, sürüm notları, fiyat yapılandırması.
  2. Müşteriye dönük bir olguyu değiştirenleri seç.
  3. Her pazarlama yüzeyinde eski olguyu ara (sayfalar, dokümanlar, karşılaştırma tabloları, SSS, yapısal veri, reklam metni, e-posta şablonları) ve düzeltmeleri onaya sun.
  4. Yeni yetenekler için bir kuyruk kaydı ekle: ürün artık hangi sorguları veya karşılaştırmaları kazanabilir?
- **Öz kontrol**: Değişiklik müşterilere ulaştı mı, yoksa bir özellik bayrağının arkasında veya hâlâ betada mı? Yalnız canlı olguları düzelt.
- **Durum ve tekrar güvenliği**: Bir iddia defteri (her iddia, doğruluğunun kaynağı ve onu söyleyen sayfalar) ve son işlenen commit veya sürüm (`imlec`).
- **Durma ve çıkış**: Müşteriye dönük değişiklik yoksa "işlem yok". Fiyat ve hukuki iddialar yayımlanmadan önce her zaman insana gider.
- **Mevzuat kontrolü**: Fiyat değişikliği bütün yüzeylerde tüm vergiler dâhil TL olarak güncellenir; eski fiyatı üstü çizili göstermek indirim kuralına tabidir (`references/indirim-ve-fiyat.md`). Abonelik fiyatı veya kapsamı değişiyorsa mevcut abonelere bildirim ayrı bir konudur (`references/tuketici-ve-abonelik.md`). Karşılaştırma tablosundaki rakip bilgisi de güncel ve kanıtlanabilir olmalı (`references/reklam-ve-etkileyici.md`).
- **Türkiye notu**: Pazaryeri ürün sayfaları, uygulama mağazası açıklamaları, Google İşletme Profili ve bayi veya çözüm ortağı sayfaları da pazarlama yüzeyidir; arama listesine ekle. Enflasyon döneminde sık fiyat güncellemesi bu döngünün olağan tetikleyicisi olur.
- **Çıktı**: Sayfaya göre listelenmiş, onaya sunulmuş düzeltmeler ve yeni kazanılabilir sorgular için kuyruk kayıtları.

### Kampanya sonrası değerlendirme döngüsü
*Orijinal: campaign-postmortem · Onay: Rapor*
- **Kontrol sıklığı**: Kampanya bitince (olaya bağlı)
- **Harekete geçme koşulu**: Bir kampanya (lansman, promosyon, mevsimsel atak) sona eriyor.
- **Amaç**: Sonuçları, dersleri ve yeniden kullanılabilir varlıkları kaydetmek; her kampanya bir sonrakine birikim bıraksın.
- **Kullanılan skill'ler**: `pazarlama:analitik`, `pazarlama:pazarlama-plani`, `pazarlama:urun-pazarlama`
- **Döngü gövdesi**:
  1. Kampanyanın nihai sonuçlarını hedeflerle karşılaştır.
  2. Neyin işe yaradığını, neyin yaramadığını ve nedenini kaydet; yeniden kullanılabilir varlıkları (metin, kreatif, iş akışı) sakla.
  3. Öğrenilenleri deney kuyruğuna ve bir sonraki plana aktar; takip işlerini kaydet.
  4. Gelecekteki işi değiştirmesi gereken dersleri `.agents/urun-pazarlama.md`'deki **Öğrenilenler** tablosuna satır olarak öner ([dongu-durumu.md](dongu-durumu.md)).
- **Öz kontrol**: Sonuçlar veriyle mi destekleniyor, yoksa sonradan kurulmuş bir hikâye mi? Birlikte görülmeyi nedenden ayır.
- **Durum ve tekrar güvenliği**: Kampanya başına bir değerlendirme; zaten belgelenmiş bir kampanyada yeniden çalıştırma.
- **Durma ve çıkış**: Sonuçlanmış kampanya yoksa atla.
- **Mevzuat kontrolü**: Yok (rapor). Kampanyada çekiliş varsa sonuç ve ödül yükümlülükleri ayrıca izlenir (`references/cekilis-ve-kampanya.md`).
- **Türkiye notu**: Mevsimsel kampanyayı (Efsane Cuma, 11.11, bayram, Anneler Günü) geçen yılın aynı kampanyasıyla karşılaştır. Pazaryeri kampanyalarına katılımda komisyonu ve indirim payını kâr hesabına kat (`pazarlama:pazaryeri-listeleme` → `references/marj-hesabi.md`).
- **Çıktı**: Bir değerlendirme belgesi ve kuyruk ile plan girdileri.

### Lansman tepki döngüsü
*Orijinal: launch-reaction · Onay: Yayın onayı*
- **Kontrol sıklığı**: Lansmandan sonraki ilk 24 saatte saatlik ila birkaç saatte bir (olaya bağlı)
- **Harekete geçme koşulu**: Bir lansman, fiyat değişikliği veya büyük bir duyuru yayına giriyor.
- **Amaç**: Mesajı ayarlamak, soruları cevaplamak ve karışıklığı gidermek için hâlâ zaman varken insanların gerçekte nasıl tepki verdiğini duymak.
- **Kullanılan skill'ler**: `pazarlama:sosyal-medya` (→ `references/dinleme.md`), `pazarlama:lansman`, `pazarlama:metin-yazarligi`
- **Döngü gövdesi**:
  1. Lansmanla ilgili gönderileri, cevapları ve konuşmaları X'te (orijinal pakete göre Grok X'i doğrudan arayabilir), LinkedIn'de, Reddit'te, Hacker News'te ve Product Hunt'ta çek.
  2. Tepkileri grupla: övgü, karışıklık, itirazlar, hatalar, fiyata karşı tepki.
  3. Öne çıkan temalar için cevaplar ve mesaj düzeltmeleri (daha açık bir başlık, bir SSS kaydı) taslakla; hataları ürün ekibine yönlendir.
- **Öz kontrol**: Bir tema bir kalıp mı, yoksa tek bir gürültülü konuşma mı? Sayıya ve kimin söylediğine göre ağırlıklandır.
- **Durum ve tekrar güvenliği**: Lansman başına bir çalışma günlüğü; cevaplanan konuşmaları tut.
- **Durma ve çıkış**: 24 saat sonra durur ve kampanya sonrası değerlendirme döngüsüne devreder. Bir krizi veya güvenlik bildirimini hemen insana ilet.
- **Mevzuat kontrolü**: Lansmanda indirim, erken erişim fiyatı veya çekiliş varsa ilgili dosyaya bak (`references/indirim-ve-fiyat.md`, `references/cekilis-ve-kampanya.md`). Cevaplarda kişisel veri isteme; gerekiyorsa özel kanala taşı (`references/kvkk.md`).
- **Türkiye notu**: Türk lansmanlarında tepkiler Ekşi Sözlük'te, Webrazzi ve Egirisim gibi girişim medyasında, Şikayetvar'da, uygulama mağazası yorumlarında ve Instagram yorumlarında da görülür (`pazarlama:lansman` → `references/turkiye-lansman-rehberi.md`). Fiyat değişikliği duyurusunda zam tepkisini ayrı bir tema olarak izle.
- **Çıktı**: Temalar, taslak cevaplar ve mesaj düzeltmeleriyle bir tepki özeti.

---

## Döngüleri uyarlamak ve yeni döngü yazmak

Bir döngüyü uyarlamak için dokuz parçanın hepsini koru, skill'leri ve eşikleri kullanıcının araçlarına göre değiştir, sıklığı sinyalin hızına göre yeniden ayarla. Mevzuat kontrolü ve Türkiye notu satırlarını da yeni duruma göre güncelle; onay sınıfını gevşetme. Yepyeni bir döngü yazmak için [dongu-sablonu.md](dongu-sablonu.md) (kopyalanabilir şablon, doldurma soruları, çalışılmış örnek, yayına alma listesi). Her iki durumda da her parça dolmadan bir döngüyü yayına alma; özellikle **durum ve tekrar güvenliği**, **öz kontrol** ve **durma ve çıkış**. Bunlar olmayan bir döngü sistem değildir; yanlış işi takvimle, tekrar tekrar, aynı insanlara yapmanın bir yoludur.
