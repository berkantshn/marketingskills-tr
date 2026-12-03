# Ürünün İçinden Bakmak

3. aşamanın tamamı: kaydolmak, e-postaları ve SMS'leri izlemek, yükseltme ve iptal akışlarını denemek, demo istemek ve sohbet botunu sorgulamak. Herkese açık sayfaların hiç göstermediğini gösterir: şirketin müşteriyi gerçekte nasıl aktive ettiğini, dönüştürdüğünü, sattığını ve elde tuttuğunu.

## İçindekiler
- Kurallar
- Kurulum
- Kayıt ve ilk kullanım
- E-posta ve SMS dizisi
- Yükseltme ve ödeme duvarı
- İptal akışı
- Satış süreci
- Sohbet ve destek yoklaması
- Ekran görüntüleri ve kayıt

---

## Kurallar

Bunların her biri dışarıya dönük bir eylemdir. Ajan her kayıttan, demo talebinden, sohbetten ve iptalden önce kullanıcıdan onay alır. Birinin onayı bir sonrakini kapsamaz.

- **Yalnız gerçek kimlik.** Kullanıcının gerçek adı, gerçek şirketi ve kullanıcının alan adındaki gerçek bir adresle kaydol ve randevu al. Uydurma persona, sahte şirket veya ödünç kimlik yok. Rakip kimin kaydolduğunu görebilecek; kullanıcının buna razı olduğundan emin ol.
- **Aldatma yok.** Gerçek bir müşteri adayı gibi kaydolmak, ancak yanlış beyan içermiyorsa kabul edilebilir. Olmayan bir satın alma niyeti, bütçe, ekip büyüklüğü veya ünvan beyan etme. Sorulursa kim olduğunu ve neden baktığını dürüstçe söyle.
- **Önce koşulları oku.** Bazı kullanım koşulları rakiplerin kaydolmasını veya ürünün rekabet araştırması için kullanılmasını yasaklar. Yasaklıyorsa kaydolma, demo isteme, satın alma; kullanıcıya hangi maddenin engel olduğunu göster ve o adımı atla. Koşulları aşmanın yolunu arama (başka bir şirket adı, kişisel e-posta, başka biri adına hesap).
- **Açık onay olmadan ödeme yok.** Ücretsiz planları ve denemeleri kullan. Ücretli bir plan, kullanıcının tutarıyla birlikte "evet" demesini ve iptal hatırlatmasını gerektirir.
- **Satış ekibinin vaktini bir bahaneyle harcama.** Yalnız kullanıcı sorulduğunda kim olduğunu söylemeye hazırsa demo iste. Asla olmayan bir bütçesi olan alıcı gibi davranma.
- **Senin olmayanı çıkarma.** Başka müşterilerin verisini indirmek, güvenlik testi yapmak, uygulamanın içinden veri kazımak, giriş bilgisini paylaşmak yok.
- **İstendiğinde dur.** Şirket durmanı isterse veya hesabı kapatırsa dur.

Kayıtta açıkça bildirilip kabul edilen kullanım koşulları bağlayıcıdır; ihlali sözleşmeye aykırılıktır, başkasının iş ürününü teknik yolla çoğaltıp kullanmak haksız rekabet, bilişim sistemine hukuka aykırı girmek suç olabilir (`pazarlama:pazarlama-mevzuati` → `references/telif-ve-marka.md` bölüm 15). Gerçek kimlikle yalnız herkese açık arayüzü görmek için kaydolmanın sınırı hâlâ açık. Koşullar rakiplerin kaydını yasaklıyorsa kaydolma; şüphede hukukçuya danış; hukuki tavsiye değildir.

## Kurulum

- **Tarayıcı:** ajanın sürebildiği ve ekran görüntüsü alabildiği gerçek bir tarayıcı: Claude in Chrome, agent-browser veya [Browserbase](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/browserbase.md) (İngilizce). Yeniden hedefleme ve kişiselleştirme sıfırdan başlasın diye temiz bir profil kullan.
- **Gelen kutusu:** kullanıcının alan adında yalnız bu analiz için ayrılmış bir adres (ör. `arastirma@example.com` biçiminde, kullanıcının kendi alan adıyla) veya etiketli bir takma ad. Gelen her e-posta kanıttır.
- **Telefon:** SMS ve WhatsApp akışlarını görmek gerekiyorsa kullanıcının şirketine ait ayrı bir hat; kimsenin kişisel numarası değil. Ticari ileti onay kutularını yalnız iletileri gerçekten almak istiyorsan işaretle ve analiz bitince onayı geri çek.
- **Klasör:** `buyume-analizleri/<rakip-kisa-ad>/iceriden/`; içinde `ekranlar/`, `epostalar.csv` ve `notlar.md`.

## Kayıt ve ilk kullanım

Açılış sayfasından ilk sonuca kadar her ekranın görüntüsünü al ve kaydet:

| Ne | Neden önemli |
|---|---|
| Kayıt seçenekleri (Google veya Apple ile giriş, e-posta, sihirli bağlantı, telefon ve SMS kodu) ve sorulan alanlar | Sürtünme ve neyle eleme yaptıkları |
| Kart gerekiyor mu? Deneme süresi ve sınırları | Dönüşüm modeli |
| İlk kullanım soruları ("Rolün ne?", "Ekip büyüklüğü?") | Nasıl segmentledikleri ve muhtemelen her segmentin sonra ne gördüğü |
| Şablon, örnek veri veya boş başlangıç | Seni ilk sonuca nasıl götürdükleri |
| İlk sonuca kadar adım ve dakika | Değere ulaşma süresi, geçilmesi gereken sayı |
| Kontrol listeleri, ipuçları, boş ekranlar, dürtmeler | Aktivasyon oyun planı |
| Davet istemleri | Ekip döngüsünü ne zaman ittikleri |
| İlk oturumdaki yükseltme istemleri | Ne kadar erken para istedikleri |
| KVKK aydınlatma metni, açık rıza ve ticari ileti onay kutuları | Onayları nasıl topladıkları (ayrı mı, önceden işaretli mi); kendi akışını kurarken kopyalanacak model değil, kıyas noktası |

Gördüklerini `pazarlama:ilk-kullanim` ve `pazarlama:kayit-akisi` iyi uygulamalarıyla karşılaştır ve kullanıcının yapmadığı ne yaptıklarını not et.

## E-posta ve SMS dizisi

Kayıttan sonra hesaba dokunma ve 30-60 gün boyunca gelen her iletiyi `epostalar.csv`'ye kaydet. Analizi zamanında teslim et, diziyi "beklemede" diye işaretle ve geri kalanının nasıl toplanacağını kullanıcıyla kararlaştır: bu aşamanın belirli bir tarihte yeniden çalıştırılması (bir hatırlatma veya izleme döngüsü) ya da kullanıcının gelen kutusu dışa aktarımını iletmesi. Sonra oyun planının "Ürünün içinden" bölümünü güncelle.

`alindi,gun,kanal,gonderen,konu,onizleme,tur,cta,teklif,baglanti`

- **Kanal:** e-posta, SMS, WhatsApp, uygulama bildirimi.
- **Türler:** karşılama, ilk kullanım ipucu, özellik, sosyal kanıt, dürtme (pasif kullanıcı), deneme bitiyor, yükseltme teklifi, geri kazanım, bülten, satış teması.
- **Gün**, kayıttan bu yana geçen gündür. Günlerin örüntüsü dizinin tasarımıdır.
- Kullanıcı onaylarsa ikinci bir hesapta bir işi yarıda bırak (kurulumu başlat ama bitirme) ve davranışa göre tetiklenen dalı gör.
- Hangi iletilerin bir kişiden geldiğini ("Merhaba, ben şirketin kurucusu [ad]") ve cevapların bir insana ulaşıp ulaşmadığını not et; kişinin adını kaydetme, rolünü yaz.
- Ticari iletilerde ret yolunun ve gönderen bilgisinin nasıl verildiğini not et; kendi dizini kurarken kurallar `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` (hukuki tavsiye değildir).

Bulguları kullanıcının kendi dizisini tasarlaması için `pazarlama:eposta-akislari`'na, SMS ve WhatsApp için `pazarlama:sms-ve-whatsapp`'a devret.

## Yükseltme ve ödeme duvarı

Ödeme yapmadan ücretsiz sınırları zorla: kullanım tavanına ulaş, ücretli bir özelliği dene, yükseltme ekranını aç. Ekran görüntüsü al:
- Ödeme duvarı metni, ittiği paket ve varsa indirim
- Gösterilen fiyatın fiyat sayfasından farklı olup olmadığı (bir test veya bölgesel fiyatın işareti); KDV dâhil mi, taksit seçeneği var mı
- Yıllık ve aylık sunumu ve varsayılan seçim

Neyle kıyaslanacağı için `pazarlama:odeme-duvari` ve `pazarlama:fiyatlandirma`.

## İptal akışı

Deneme veya ücretsiz planda bir iptal ya da paket düşürme başlat ve her adımın görüntüsünü al: anket, elde tutma teklifleri (indirim, dondurma, paket düşürme) ve onay. Kullanıcı e-postaları izlemeye devam etmek istiyorsa son onaydan önce dur, sonunda iptal et. İptalin ne kadar kolay olduğunu not et; kendi akışını kurarken abonelik iptali kuralları `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`. Kıyas için `pazarlama:abone-kaybi`.

## Satış süreci

Kullanıcı kendi adıyla bir demoyu onaylarsa:

| Kaydet | Örnek |
|---|---|
| Randevu aracı ve form soruları | Takvim aracı, 6 alan, bütçe ve zamanlama soruyor |
| Yönlendirme | Anında takvim mi, "size dönüş yapacağız" mı |
| İlk cevap hızı | 4 dakika, bir satış temsilcisinden; telefonla mı, WhatsApp'tan mı, e-postayla mı |
| Görüşme öncesi e-postalar ve materyaller | Gündem, başarı hikâyesi, kısa bir video |
| Demonun kapsadığı | Özelliklerin sırası, hikâye, gösterilen kanıt |
| Fiyat ve indirim | Gösterilen fiyat, dönem sonu teklifi |
| Takip sıklığı | 1., 3. ve 7. günde e-posta ve bir LinkedIn bağlantı isteği |

Görüşmeyi karşı tarafın açık izni olmadan asla kaydetme; not al. Rıza olmadan aleni olmayan konuşmayı kaydetmek suç oluşturabilir; kayıt yapılacaksa baştan söylenir ve aydınlatma metnine yönlendirilir (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md` bölüm 15; hukuki tavsiye değildir). Bulguları kullanıcının kendi demosuna ve takibine çevirmek için `pazarlama:satis-destegi`.

## Sohbet ve destek yoklaması

Sitenin sohbet botuna veya desteğine, kullanıcının gerçek adıyla, alıcıların sorduğu soruları sor:
- "[Kullanıcının şirketi]'nden farkınız ne?" ve diğer büyük rakipten farkı
- "Neden [kategori alternatifi] yerine sizi seçeyim?"
- "Ücretsiz planda neler var?" ve "İndirim yapıyor musunuz?"

Botlar çoğu zaman konumlandırma metnini ve satış itirazı cevaplarını kelimesi kelimesine tekrarlar. Cevapları ekran görüntüsüyle birebir kaydet ve Gözlem diye işaretle. Bu cevapları herkese açık bir karşılaştırmada kullanmadan önce `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`.

## Ekran görüntüleri ve kayıt

- Ekran görüntülerini `NN-asama-ne.png` diye adlandır (`03-ilk-kullanim-rol-sorusu.png`) ki bir görüntü dizisi olarak sıralansın.
- Oyun planındaki her bulgu kendi ekran görüntüsüne veya e-posta satırına bağlanır.
- Oyun planını paylaşmadan önce kişisel olan her şeyi bulanıklaştır veya kırp: e-postalardaki çalışan adları, paylaşılan şablonlarda görünen başka müşterilerin verisi, telefon numaraları. Kişisel veri için `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`.
