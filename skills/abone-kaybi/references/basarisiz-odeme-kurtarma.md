# Başarısız Ödeme Kurtarma (Dunning)

Alınamayan abonelik ödemelerini kurtarmak ve istemsiz churn'ü (müşteri gitmek istemediği hâlde ödemenin geçmemesiyle oluşan kayıp) azaltmak için kapsamlı rehber.

Şablonlar "sen" hitabıyla yazıldı. Marka "siz" diyorsa bütün diziyi siz'e çevir.

---

## Neden önemli

- Ödeme alınamaması, abonelik kaybının kayda değer bir kısmını oluşturur; orijinal pakete göre toplam churn'ün üçte biri ile yarısı arasında.
- Başarısız ödemelerin çoğu doğru stratejiyle kurtarılabilir: müşteri gitmeye karar vermemiştir.
- Orijinal pakete göre iyi kurulmuş bir kurtarma süreci başarısız ödemelerin yarısından fazlasını geri getirir.

---

## Zaman çizelgesi

```
-30 ile -7. gün: Önleme (kart son kullanma uyarıları)
0. gün:          Ödeme alınamadı → 1. yeniden deneme + 1. ileti
1-3. gün:        2. yeniden deneme + 2. ileti
3-5. gün:        3. yeniden deneme
5-7. gün:        4. yeniden deneme + 3. ileti
7-10. gün:       Son deneme + 4. ileti (son uyarı)
10-14. gün:      Ek süre biter → hesap askıya alınır
14. gün sonrası: Geri kazanım (yalnız İYS onayı olanlara)
```

Uygulama içi abonelikte (App Store, Google Play) yeniden denemeyi mağaza yapar; bu çizelge web'den (iyzico, PayTR, Param) kendi tahsil ettiğin abonelikler içindir. Mağaza tarafı için aşağıdaki "Altyapıya göre kurulum" bölümüne bak.

---

## Önleme: Ödeme düşmeden önce

### Kart son kullanma tarihi

| Zaman | Eylem |
|--------|--------|
| Bitime 30 gün kala | İleti: "Sonu 4242 ile biten kartının süresi gelecek ay doluyor" |
| Bitime 15 gün kala | İleti: "Aboneliğin kesilmesin diye ödeme yöntemini güncelle" |
| Bitime 7 gün kala | İleti: "Kartının süresi 7 gün sonra doluyor, şimdi güncelle" |
| Bitime 3 gün kala | Uygulama içi uyarı: "Ödeme yönteminin süresi dolmak üzere" |

Kartın son kullanma tarihini, kart saklama hizmetinin sana döndürdüğü bilgilerden alabiliyorsan kullan; alamıyorsan bu adımı ilk başarısız ödemeye bırakmak zorunda kalırsın. Altyapının hangi kart bilgilerini döndürdüğünü belgesinden kontrol et.

**E-posta şablonu: kartın süresi doluyor**
```
Konu: Sonu 4242 ile biten kartının süresi doluyor

Merhaba [Ad],

[Ürün] aboneliğinde kayıtlı kartının süresi [tarih] tarihinde doluyor.

Aboneliğin kesintisiz devam etsin diye ödeme yöntemini şimdi güncelle:

[Ödeme yöntemini güncelle →]

30 saniyeden kısa sürer.

[Ürün] Ekibi
```

Bu ileti aboneliğin devamıyla ilgili bir bilgilendirme iletisidir; içine kampanya, indirim kodu veya başka ürün tanıtımı koyma, koyarsan ticari iletiye dönüşür ve önceden onay ister (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`; hukuki tavsiye değildir).

### Kart güncelleme hizmetleri

Visa ve Mastercard gibi kart kuruluşlarının, saklı kartın numarası veya son kullanma tarihi değiştiğinde kaydı otomatik güncelleyen programları var ve uluslararası faturalama altyapılarında yaygın olarak kullanılıyor. Türkiye'deki sanal POS'unda veya ödeme kuruluşunda bu hizmetin sunulup sunulmadığını ve hangi kart ağlarını kapsadığını altyapına sor; varsayma. Yoksa yukarıdaki son kullanma uyarıları tek savunma hattın olur.

### Yedek ödeme yöntemi

İkinci bir kart iste:
- Kayıtta: "Yedek ödeme yöntemi ekle" (düşük dönüşüm)
- İlk başarılı ödemeden sonra: "Hesabını korumak için yedek kart ekle" (daha iyi zamanlama)
- Başarısız bir ödeme kurtarıldıktan sonra: "Bir daha kesinti yaşamamak için yedek ekle" (en iyi zamanlama; sorunu yeni yaşadı)

Kurumsal müşteride kartın yanında havale/EFT ile ödeme seçeneği de kesintileri azaltır; faturanın vadesi ve hatırlatması için aynı dizi uygulanabilir.

### Tahsilat öncesi bildirim

Yıllık planlarda ve yüksek tutarlı aboneliklerde:
- Yenilemeden birkaç gün önce tutarı ve tarihi bildir
- Ödeme yöntemini güncelleme bağlantısı ekle
- Yenilemenin neleri kapsadığını göster

Türkiye'de belirli süreli bir aboneliğin tüketicinin onayı olmadan kendiliğinden uzaması mevzuatta sınırlanmıştır; yıllık planı yenilemeden önce açık onay almak güvenli yoldur. Dijital aboneliklerde yenilemeden önce ayrıca bildirim gönderme yükümlülüğü yok; belirli süreli planda yükümlülük süre bitmeden tüketicinin onayını almaktır, bu yüzden yukarıdaki bildirim aynı zamanda onayı almanın yoludur. Aylık otomatik yenilenen planın hangi gruba girdiği ise hâlâ açık (`pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` bölüm 7, `references/teyit-gerekenler.md`; hukuki tavsiye değildir).

---

## Akıllı yeniden deneme

### Ret türlerinin sınıflandırılması

Ret kodları ve adları banka, sanal POS ve ödeme kuruluşuna göre değişir. Bu yüzden burada kod numarası verilmez. Altyapının belgesindeki ret kodu listesini aşağıdaki gruplara eşle ve yeniden deneme kararını gruba göre ver.

| Grup | Türkiye'de sık görülen nedenler | Yeniden dene? |
|------|------|--------|
| Geçici (yumuşak ret) | Kredi kartı limiti yetersiz, banka kartında bakiye yok | Evet; ekstre ve maaş dönemlerinden sonra |
| Geçici (teknik) | Banka veya ağ zaman aşımı, sistem hatası | Evet; 24 saat içinde |
| Belirsiz | Gerekçesiz "işlem onaylanmadı" | Bir kez daha dene, olmazsa yeni kart iste |
| Kalıcı (sert ret) | Kartın süresi dolmuş, kart kapatılmış, kayıp veya çalıntı bildirilmiş | Hayır; yeni kart iste |
| Kullanıcı aksiyonu gerekli | Kart internet alışverişine kapalı, 3D Secure doğrulaması isteniyor veya başarısız | Hayır; müşteriyi güncelleme veya doğrulama sayfasına gönder |

Altyapın bir yanıtın yeniden denenip denenemeyeceğini ayrıca söylüyorsa (PayTR'deki `try_again` gibi) kendi sınıflandırmanın önüne onu koy.

**Türkiye'ye özgü notlar:**
- **Limit yetersizliği** kredi kartında çoğu zaman ekstre ödendikten sonra düzelir. Yeniden denemeyi ay başı ve ay ortası gibi yaygın maaş dönemlerinden sonraya kaydır; asıl rehber kendi başarılı tahsilat verin olsun.
- **İnternet alışverişine kapalı kart:** Birçok banka, kartın internet ve yurt dışı kullanımını mobil uygulamadan açıp kapatmaya izin verir. Yeniden denemek bunu çözmez; hatırlatma metnine "Kartının internet alışverişine açık olduğunu bankacılık uygulamandan kontrol et" cümlesini ekle.
- **3D Secure:** İlk ödeme genellikle bankanın SMS şifresiyle alınır; sonraki tekrarlayan tahsilatlar kart saklama ürünüyle çoğunlukla 3D doğrulaması olmadan yapılır (PayTR'nin tekrarlayan ödeme servisi böyle çalışır). Banka yeniden doğrulama isterse müşteriyi 3D Secure'lu bir kart güncelleme veya ödeme sayfasına yönlendir.
- **Sanal kart:** Bazı kullanıcılar internet alışverişi için kısa süreli veya düşük limitli sanal kart kullanır. Bu kartlarda ret sık olur; ilk ödemede kalıcı bir kart önermek sonraki kesintileri azaltır.

### Kendi kurduğun yeniden deneme takvimi

| Deneme | Zaman | En iyi gün/saat |
|-------|--------|--------------|
| 1 | 1. gün (retten 24 saat sonra) | Sabah, ilk ödemenin yapıldığı gün ve saate yakın |
| 2 | 3. gün | Günün farklı bir saati |
| 3 | 5. gün | Yaygın maaş ve ekstre dönemlerinden sonra |
| 4 | 7. gün | Bir sonraki iş gününün sabahı |
| 5 (son) | 10. gün | Ek süre bitmeden son deneme |

**Zamanlama ipuçları (orijinal paketten; kendi verinle doğrula):**
- İlk ödemenin başarılı olduğu ayın gününde yeniden dene
- Hafta sonu yeniden denemekten kaçın (onay oranı daha düşük)
- Sabah saatleri biraz daha iyi sonuç verir
- Sert retlerde aynı kartı tekrar tekrar deneme; kart kuruluşlarının yeniden deneme sınırlarına takılabilirsin, sınırları altyapına sor

---

## Hatırlatma dizisi

Ödeme hatırlatmaları tahsilat ve devam eden abonelikle ilgili bilgilendirme iletileridir; önceden onay gerektirmez, ama içine tanıtım konamaz (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`; hukuki tavsiye değildir). Hatırlatmaya "kartını güncelle, %20 indirim kazan" eklemek iletiyi onay gerektiren ticari iletiye çevirir.

### 1. ileti: Ödeme alınamadı (0. gün)

**Ton:** Dostça, sakin. Alarm yok.

```
Konu: Ödemen alınamadı, kısa bir güncelleme gerekiyor

Merhaba [Ad],

[Ürün] aboneliğin için sonu [son 4 hane] ile biten kartından
[tutar] TL tahsil etmeye çalıştık ama işlem gerçekleşmedi.

Bu ara sıra olur; genellikle kartı güncellemek yeter. Kartının
limitini ve internet alışverişine açık olduğunu da kontrol edebilirsin.

[Ödeme yöntemini güncelle →]

Erişimin şu an etkilenmedi. Otomatik olarak yeniden deneyeceğiz
ama kartını güncellemek en hızlı çözüm.

Yardım lazımsa bu e-postayı yanıtlaman yeterli.

[Ürün] Ekibi
```

### 2. ileti: Hatırlatma (3. gün)

**Ton:** Yardımcı, biraz daha acil.

```
Konu: Kısa hatırlatma: [Ürün] ödemeni güncelle

Merhaba [Ad],

[Ürün] için [tutar] TL tutarındaki ödemeni hâlâ alamadık.

[Ödeme yöntemini güncelle →]

30 saniyeden kısa sürer. [Verilerin/projelerin/ekibinin erişimi]
güvende, ama hesabının aktif kalması için geçerli bir ödeme
yöntemi gerekiyor.

Sorun mu var? Bu e-postayı yanıtla, yardımcı olalım.

[Ürün] Ekibi
```

### 3. ileti: Aciliyet (7. gün)

**Ton:** Doğrudan, sonuçları açık.

```
Konu: [Ürün] hesabın 3 gün sonra askıya alınacak

Merhaba [Ad],

Ödemeni birkaç kez almayı denedik ama sonu [son 4 hane] ile
biten kartın reddedilmeye devam ediyor.

[Tarih] tarihine kadar ödeme alınamazsa hesabın askıya alınacak
ve şunlara erişemeyeceksin:

• [Kullandığı ana özellik/veri]
• [Projeleri/çalışma alanı]
• [X ekip arkadaşının erişimi]

[Ödeme yöntemini şimdi güncelle →]

Verilerin silinmeyecek; ödeme yöntemini güncelleyerek istediğin
zaman hesabını yeniden açabilirsin.

[Ürün] Ekibi
```

### 4. ileti: Son uyarı (10. gün)

**Ton:** Son, net, suçlamasız.

```
Konu: [Ürün] hesabını aktif tutmak için son hatırlatma

Merhaba [Ad],

Bu son hatırlatmamız. [Tutar] TL tutarındaki ödemen gecikti ve
hesabın yarın ([tarih]) askıya alınacak.

[Ödeme yöntemini güncelle →]

Askıya alındıktan sonra:
• Verilerin [süre] boyunca saklanır
• İstediğin zaman yeniden başlatabilirsin
• Erişimi açmak için kartını güncellemen yeter

Aboneliğini sonlandırmak istiyorsan bir şey yapmana gerek yok;
hesabın otomatik olarak askıya alınacak.

[Ürün] Ekibi
```

### SMS hatırlatması

Türkiye'de ödeme hatırlatmasında SMS yaygındır. Kısa, bağlantılı ve gönderenin kim olduğu açık olsun:

```
[Ürün]: [Tutar] TL abonelik ödemen alınamadı. Erişimin kesilmesin diye kartını güncelle: [kısa bağlantı]
```

SMS başlığı (gönderici adı) onayı ve sağlayıcı seçimi için `pazarlama:sms-ve-whatsapp`; e-posta dizisinin kurulumu için `pazarlama:eposta-akislari`.

**Ödeme güncelleme bağlantısı:** Mümkünse giriş gerektirmeyen, süreli ve tek kişiye özel bir bağlantı kullan. Bağlantı açıldığında kart bilgileri altyapının güvenli ödeme formunda (iyzico Checkout Form, PayTR ödeme sayfası gibi) alınsın; kart bilgisini kendi sunucunda toplama.

---

## Ek süre yönetimi

### Ek süre boyunca

| Ayar | Öneri |
|---------|---------------|
| Süre | Son denemeden sonra 7-14 gün |
| Erişim | Kısıtlı (salt okunur) veya tam erişim |
| Görünürlük | Uygulama içi uyarı: "Ödemen gecikti, devam etmek için güncelle" |
| Yeniden deneme | Arka planda sürer |
| İletişim | Hatırlatma dizisi sürer |

### Erişim seçenekleri

**A seçeneği: Ek süre boyunca tam erişim (B2B için önerilir)**
- Daha az sürtünme, müşteri saygı gördüğünü hisseder
- Daha yüksek kurtarma (değeri görmeye devam eder)
- Risk: Bazı müşteriler ek süreyi istismar eder

**B seçeneği: Salt okunur erişim (B2C için önerilir)**
- Görebilir ama oluşturamaz veya düzenleyemez
- Veri kaybı korkusu yaratmadan aciliyet yaratır
- Açık mesaj: "Tam erişim için ödemeni güncelle"

**C seçeneği: Hemen kilitleme (önerilmez)**
- Sert, ilişkiye zarar verir
- Kurtarma oranı daha düşük
- Yalnız çok düşük fiyatlı planlarda uygun

### Ek süre sonrası

| Zaman | Eylem |
|--------|--------|
| Ek süre biter | Hesabı askıya al (silme) |
| Askıdan sonra 1. gün | "Hesabın askıya alındı" iletisi |
| Askıdan sonra 7. gün | "Verilerin hâlâ burada" hatırlatması |
| Askıdan sonra 30. gün | Yeni teklifle geri kazanım (ticari ileti; yalnız İYS onayı olanlara) |
| Askıdan sonra 60. gün | Son geri kazanım (ticari ileti; yalnız İYS onayı olanlara) |
| Askıdan sonra 90. gün | Veri silme uyarısı (uygulanıyorsa) |

Askıya alınan hesabın verisini ne kadar saklayacağını aydınlatma metninde ve iletilerde açıkça yaz; kişinin silme talebine cevap verecek bir süreç kur (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`; hukuki tavsiye değildir).

---

## Altyapıya göre kurulum

Aşağıdaki bilgiler her altyapının resmî belgesinden alındı; ekran ve servis adları değişebilir, kurmadan önce güncel belgeyi aç.

### iyzico Abonelik

Kaynak: https://docs.iyzico.com/en/products/subscription/subscription-implementation/subscription-transactions (İngilizce)

- Abonelik durumları arasında aktif (`ACTIVE`), durdurulmuş (`PENDING`), ödemesi alınamamış (`UNPAID`), iptal edilmiş (`CANCELED`) ve süresi bitmiş (`EXPIRED`) var. `UNPAID` durumunu hatırlatma dizisinin tetikleyicisi yap.
- Başarısız ödemeyi yeniden deneme işlemi tanımlı; başarısız ödemenin bildiriminden (webhook) gelen sipariş referansıyla çağrılır.
- Kayıtlı kartın güncellenmesi iyzico'nun ödeme formu (Checkout Form) üzerinden yapılır. Hatırlatma iletisindeki "Ödeme yöntemini güncelle" bağlantısını bu forma bağla.
- Plan değiştirme (yükseltme) işlemi var; aynı ürün ve aynı fatura dönemi içinde çalışır. Paket düşürmeyi nasıl yapacağını belgeden ve iyzico desteğinden teyit et.
- iyzico'nun kendi tarafında otomatik bir yeniden deneme takvimi işletip işletmediğini hesap ayarlarından ve destekten teyit et; işletmiyorsa takvimi yeniden deneme işlemiyle sen kurarsın.

### PayTR Kart Saklama API

Kaynak: https://dev.paytr.com/en/direkt-api/kart-saklama-api/kayitli-kart-tekrarlayan-odeme (İngilizce)

- Kayıtlı karttan tekrarlayan ödemeyi senin sunucun, ödeme formu göstermeden tetikler. Belgede PayTR tarafında otomatik bir zamanlama veya yeniden deneme anlatılmıyor; takvimi sen kurarsın.
- Bu tahsilatlar 3D Secure'suz (Non-3D) yapılır. Mağazanda Non-3D yetkisinin açık olması ve PayTR'ye başvurarak tekrarlayan ödeme yetkisi tanımlatman gerekir.
- Başarısız cevaptaki `try_again` alanı yeniden denenip denenemeyeceğini gösterir: yeniden denenemez diyorsa aynı kartı deneme, yeni kart iste.
- Sonuç senkron cevapla ve bildirim adresine (notification URL) gelir; hatırlatma dizisini bildirim adresinden gelen sonuca bağla.
- Yeni kartı, müşteri yeni kartla ödeme yaparken kaydetmek mümkün (Kart Saklama API'deki yeni kart ekleme servisi). Gecikmiş tutarı yeni kartla, 3D Secure'lu ödeme sayfasında almak hem ödemeyi kurtarır hem kartı günceller.

### Param ve diğer sanal POS'lar

Kart saklama ve tekrarlayan tahsilat ürününün belgesinde şunları ara: ret yanıtında yeniden denenebilirlik bilgisi var mı, kart güncelleme için ödeme formu var mı, sonuç bildirim (webhook) ile geliyor mu. Yoksa yeniden deneme takvimini ve ret sınıflandırmasını yukarıdaki tablolarla kendin kur. Türkiye'deki ödeme altyapılarının listesi: `tools/TURKIYE.md`, "Ödeme ve abonelik" bölümü.

### App Store (uygulama içi abonelik)

Kaynaklar: https://developer.apple.com/app-store/subscriptions/ ve https://developer.apple.com/help/app-store-connect/manage-subscriptions/enable-billing-grace-period-for-auto-renewable-subscriptions (İngilizce)

- Yenileme başarısız olduğunda Apple aboneliği 60 gün boyunca kurtarmaya çalışır. Bu sürede erişimi durdurduysan, sorun çözülünce erişimi geri açman gerekir.
- **Ek süre (Billing Grace Period):** App Store Connect'te uygulamanın Abonelikler bölümünden açılır; 3, 16 veya 28 gün seçilir. Bu sürede abone erişimini korur; abonelik ek süre içinde kurtarılırsa ücretli hizmet günlerinde ve gelirinde kesinti olmaz. Haftalık aboneliklerde ek süre en fazla 6 gün olur. Tüm yenilemelere mi (ücretsiz tekliften ücretliye geçişler dâhil), yalnız ücretliden ücretliye yenilemelere mi uygulanacağını seçebilirsin. Önce test ortamında (sandbox) aç ve dene.
- iOS 16.4 ve iPadOS 16.4'ten itibaren yenileme başarısız olduğunda uygulama açılışında kullanıcının ödeme yöntemini güncelleyebileceği bir sistem ekranı çıkar; istersen StoreKit ile geciktirebilir veya bastırabilirsin.
- Yenilemenin başarısız olduğunu App Store sunucu bildirimlerindeki `DID_FAIL_TO_RENEW` türüyle, StoreKit yenileme durumuyla veya App Store Server API ile öğrenirsin.

### Google Play (uygulama içi abonelik)

Kaynak: https://developer.android.com/google/play/billing/lifecycle/subscriptions (İngilizce)

- Ödeme sorununda Google kullanıcıyı bilgilendirir ve bir süre yenilemeyi dener. Bu kurtarma dönemi önce ek süreden (grace period), sonra hesap bekletmeden (account hold) oluşur.
- **Ek süre:** Tüm otomatik yenilenen planlarda varsayılan olarak açık; süresi Play Console'dan değiştirilebilir veya kapatılabilir. Google, varsayılandan kısa süre seçmenin kurtarılan abonelik sayısını azaltabileceğini belirtiyor. Ek süre boyunca kullanıcı erişimini korur; abonelik bu sürede kurtarılırsa yenileme tarihi değişmez.
- **Hesap bekletme:** Varsayılan olarak açık; süresi otomatik hesaplanır (60 gün eksi ek süre) ve Play Console'dan ayarlanabilir. Bu sürede erişimi kapatman gerekir. Hesap bekletmeden kurtarılan aboneliğin fatura tarihi kurtarma tarihine kayar.
- Kullanıcı ek süreye veya hesap bekletmeye girdiğinde, uygulama açılışında In-App Messaging API ile ödemesinin reddedildiğini söyleyen ve Google Play'de ödeme yöntemini düzeltme bağlantısı içeren bir mesaj gösterebilirsin.
- Durum değişikliklerini gerçek zamanlı geliştirici bildirimleriyle (RTDN) izle; örneğin hesap bekletmeye girişte `SUBSCRIPTION_ON_HOLD`, kurtarmada `SUBSCRIPTION_RECOVERED` gelir.

### Yurt dışına satış yapıyorsan

Yurt dışındaki müşterilere Stripe veya Paddle ile satış yapıyorsan (Türkiye'deki satışlarda iyzico, PayTR veya Param ile karşılaştır):

- **Stripe:** Yerleşik akıllı yeniden deneme (Smart Retries), ödeme hatırlatma e-postaları ve otomatik kart güncelleme sunar. Panelde faturalama ayarlarından açılır; `invoice.payment_failed` olayını hatırlatma dizisinin, `invoice.paid` olayını erişimi geri açmanın tetikleyicisi yap. <!-- abd-bilincli -->
- **Paddle Billing:** Yeniden denemeyi ve hatırlatmaları Paddle yönetir, özelleştirme sınırlıdır. Olay adları noktalıdır: `transaction.payment_failed` başarısız ödeme denemesini (abonelik yenilemesini `subscription_id` ile ilişkilendir), `subscription.past_due` aboneliğin gecikmeye düştüğünü, `subscription.canceled` iptalin yürürlüğe girdiğini bildirir. Dönem sonuna planlanan iptal önce `subscription.updated` gönderir. `subscription.payment_failed` ve `subscription.cancelled` Paddle Billing olay adı değildir; Paddle Classic uyarılarıyla karıştırma. Bağlamadan önce [ödeme hatası](https://developer.paddle.com/webhooks/transactions/transaction-payment-failed/) ve [iptal](https://developer.paddle.com/webhooks/subscriptions/subscription-canceled/) olaylarının sözleşmesini kontrol et (İngilizce).
- Chargebee ve Recurly gibi faturalama altyapıları da yerleşik yeniden deneme, hatırlatma e-postası ve ek süre ayarları sunar; kurulum için kendi belgelerine bak.

---

## Uygulama içi uyarılar

Yalnız e-postaya güvenme. Ödeme sorununu uygulamanın içinde de göster.

### Şerit (banner)
```
┌──────────────────────────────────────────────────────┐
│ ⚠ [Tutar] TL tutarındaki ödemen alınamadı. Erişimin  │
│ kesilmesin diye kartını güncelle.                    │
│ [Ödemeyi güncelle →]  [Kapat]                        │
└──────────────────────────────────────────────────────┘
```

**Kurallar:**
- Ödeme sorunu sürdükçe her sayfa açılışında göster
- Kapatılabilsin (ama bir sonraki oturumda yeniden görünsün)
- Doğrudan ödeme güncelleme sayfasına götürsün (en az tıklama)
- Ürünü engellemesin; kullanmaya devam edebilsin

### Açılır pencere (son uyarı için)
```
┌─────────────────────────────────────┐
│                                     │
│  Hesabın [tarih] tarihinde          │
│  askıya alınacak                    │
│                                     │
│  [X] projene ve [Y] ekip            │
│  arkadaşına erişimin sürsün diye    │
│  ödeme yöntemini güncelle.          │
│                                     │
│  [Ödeme yöntemini güncelle]         │
│  [Sonra hatırlat]                   │
│                                     │
└─────────────────────────────────────┘
```

Uygulama içi abonelikte bu uyarılar yerine veya bunlara ek olarak mağazanın kendi ekranlarını (Apple'ın sistem ekranı, Google Play In-App Messaging) kullan; kullanıcıyı uygulamanın içinde kart bilgisi girmeye yönlendirme, düzeltme mağazada yapılır.

---

## Performansı ölçmek

### Temel ölçütler

| Ölçüt | Hesaplama | Hedef |
|--------|-----------------|--------|
| Kurtarma oranı | Kurtarılan ödeme / toplam başarısız ödeme | %50-60 |
| Ret türüne göre kurtarma | Tür başına kurtarılan / başarısız | Yumuşak: %70+, sert: %40+ |
| Kurtarma süresi | Retten başarılı ödemeye geçen gün | 5 günün altı |
| Önlemeyle engellenen | Engellenen ret / beklenen ret | %20-30 |
| Hatırlatma e-postası açılma oranı | Açılan / gönderilen (e-posta başına) | %60+ |
| Hatırlatma e-postası tıklama oranı | Tıklanan / açılan (e-posta başına) | %30+ |
| Aylık kurtarılan gelir | Kurtarılan ödemelerin toplamı | Eğilimi izle |
| İstemsiz churn'le kaybedilen gelir | Başarısız ve kurtarılamayan tutarların toplamı | Eğilimi izle |
| Ödeme kanalına göre kurtarma | Web ve mağaza aboneleri ayrı | Eğilimi izle |

### Kurtarma kıyasları

| Ölçüt | Zayıf | Ortalama | İyi |
|--------|------|---------|------|
| Yumuşak ret kurtarma | %40'ın altı | %50-60 | %70+ |
| Sert ret kurtarma | %10'un altı | %20-30 | %40+ |
| Toplam ödeme kurtarma | %30'un altı | %40-50 | %60+ |
| Önlemeyle engellenen | Yok | %10-15 | %20-30 |

**Şirket aşamasına göre istemsiz churn (aylık MRR'nin yüzdesi olarak):**

| Aşama | Tipik | İyileştirme sonrası hedef |
|-------|--------------------------|--------------------------|
| Erken aşama | %3-5 | %1-2 |
| Büyüme | %2-4 | %0,5-1,5 |
| Ölçek | %1-3 | %0,3-0,8 |

Bu kıyaslar orijinal paketten gelir ve ağırlıkla ABD SaaS verisine dayanır. Türkiye'de kart limiti ve internete kapalı kart gibi nedenlerle ret dağılımı farklı olabilir. Türkiye için yayımlanmış güvenilir bir kıyas bilmiyorsak kendi ilk üç ayının verisiyle başlangıç çizgisi kur ve onunla karşılaştır.

### Getiri hesabı

Mutlak tutar yerine oranlarla hesapla (aylık başarısız tahsilat tutarı = 100 birim):

```
Varsayılan aylık başarısız tahsilat:     100 birim
Bugünkü kurtarma:                        %30 (30 birim)
Hedef senaryo:                           %60 (60 birim)
Ek kurtarılan nakit:                     30 birim/ay
12 ay sürerse:                           360 birim/yıl
Varsayılan ek araç maliyeti:             2-5 birim/ay
Kurtarılan gelir / araç maliyeti:        6-15 kat
Araç maliyeti düşüldükten sonra:         5-14 kat
```

6-15 kat, kurtarılan nakdin araç maliyetine bölümüdür. Araç maliyeti düşüldüğünde 5-14 kat olur (`(30 - 5) / 5 = 5`; `(30 - 2) / 2 = 14`); işçilik ve ödeme komisyonları buna dâhil değil. %60 hedefini kendi başlangıç çizginle doğrula. Türkiye'de sanal POS komisyonu ve tahsilat başına ücretler altyapıya göre değişir; net hesabı kendi sözleşmenle yap.
