# Satış Ortaklığı Programını İşletmek

Bu dosyayı, müşterinin "arkadaşını davet et" döngüsü yerine komisyonla çalışan ortakları bulmak ve yönetmek için yükle. Takip ve araç seçimi `ortaklik-programlari.md` dosyasında kalır; içerik üreticisi sponsorluğu ve kitle/içerik denetimi `pazarlama:etkileyici-pazarlama` skill'ine aittir. Uygun ortakları aday araştırmasıyla bul (`pazarlama:musteri-adayi-bulma`), sonra ekonomi, aktifleştirme, koşullar ve mutabakat için bu rehberi kullan.

## 1. Oran teklif etmeden önce ekonomiyi kontrol et

Tahsil edilmiş uygun geliri ve işletmenin gerçek değişken maliyetlerini, iade ve abonelik kaybı geçmişini, ortak desteğini, araç ve ortak bulma maliyetini, ödeme masraflarını kullan. KDV'nin, indirimlerin, iadelerin, yenilemelerin, üst pakete geçişlerin ve mevcut müşterilerin komisyon tabanına girip girmediğini tanımla. Tabanı ve süresi olmayan bir yüzde, program teklifi değildir.

```text
kohort katkısı = iadelerden sonra tahsil edilen uygun gelir
               - ürün/hizmet değişken maliyetleri
               - ortaklık komisyonları
               - ortak desteği ve program operasyonu
               - ödeme masrafları
```

Kurgusal kohort, sektör kıyası değildir: 120.000 TL tahsilattan 20.000 TL iade düşülünce 100.000 TL uygun gelir kalır (KDV hariç). %20 komisyonla komisyon 20.000 TL'dir. 30.000 TL değişken maliyet, 8.000 TL ortak desteği, 12.000 TL program operasyonu ve 1.000 TL ödeme masrafıyla katkı 29.000 TL olur. Dönemi yaz ve desteği hem değişken maliyette hem operasyonda iki kez sayma. Ertelenen veya geri alınan komisyonların kendi kayıt satırları olmalı; aynı iadeyi ikinci kez düşme.

Kişilere yapılan komisyon ödemelerinde vergi kesintisi veya belge maliyeti doğabilir; bunun tutarını ve kimin üstleneceğini mali müşavirle netleştirip hesaba ekle. Bu skill oran veya yöntem önermez; bkz. [turkiye-uygulamasi.md](turkiye-uygulamasi.md).

Tekrarlayan programlarda gerçek tutundurmayı ve komisyon süresini kohort bazında modelle. Aday veya demo başına ödemelerde, oran söylemeden önce kabul edilen işlemi, tekrarları, iptalleri ve nitelik ölçütlerini tanımla. Diğer kanallarla aynı edinme ve geri dönüş dönemini kullanarak karşılaştır; atfedilmiş gelir tek başına artımsal geliri kanıtlamaz.

## 2. Kitlesi ve aktifleştirme planı olan ortakları bul

Kitle/ideal müşteri kanıtı, ilgili içerik, edinme kanalı ve gerçekçi bir ilk yerleşimle küçük bir aday ortak listesi çıkar. Editoryal yayıncıları, danışman ve ajansları, tamamlayıcı ürünleri, içerik üreticilerini ve kupon ortaklarını ayır: bazıları yeni talep yaratır, bazıları zaten olacak bir satışı araya girerek yakalar.

Paydalı bir huni kullan: nitelikli aday → iletişime geçilen → kabul eden → aktifleşen → ilk kabul edilen dönüşüm → kalıcı verimli ortak. Farklı ortakları say: birden çok yerleşim tek bir ortağa ait olabilir. Kabul edilmiş başvuru veya üretilmiş bağlantı, aktif ortak demek değildir. Aktifleşmeyi gerçek, onaylı bir yerleşim veya kampanya olarak tanımla; daha çok genel davet mesajı yerine işe yarar donatımla takip et.

Teklifi şunlarla hazırla: kitle uyumu, komisyon tabanı/oranı/süresi, uygunluk şartları, izin verilen kanallar, ödeme zamanı, destek iletişimi ve önerilen ilk etkinlik. İncelemediğin işlere aşinaymış gibi yazma. Göndermeden önce kullanıcının mevcut yetkisini uygula; toplu gönderim yapacaksan İYS kuralları için `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` (hukuki tavsiye değildir).

## 3. Kuralları uygulanabilir yaz

İncelenmek üzere bir koşul karar tablosu çıkar; hukuki metin uydurma:

| Karar | Belirt |
|---|---|
| Atıf | Bağlantı ve kod önceliği, pencere, tekrar alımlar, cihazlar arası boşluklar, çakışan ortaklar |
| Uygun dönüşüm | Yeni ve mevcut müşteri ayrımı, kabul edilen aday veya sipariş, iade, cayma ve iptal |
| Kanal politikası | Marka adına arama reklamı, kupon yayımlama, e-posta ve SMS gönderimi (İYS), ücretli reklam, kendini tavsiye, alt ortaklar |
| Komisyon | Taban (KDV hariç mi), oran, süre, kademe geçişleri, para birimi (TL) ve yuvarlama |
| Ödeme | Bekleme süresi, asgari ödeme eşiği, takvim, kimlik ve vergi bilgisi doğrulaması, itiraz ve ters ibraz |
| Reklam etiketi | Ortağın paylaşımlarında reklam olduğunu nasıl belirteceği, yayından önce kontrol |
| Vergi ve belge | Ortağın vergi durumu, hangi belgeyle ödeneceği, kesintiyi kimin yapacağı (mali müşavirin önerisiyle) |
| Değişiklik ve çıkış | Yürürlük tarihi, birikmiş komisyonların durumu, bildirim ve itiraz iletişimi |

Kullanıcının kabul ettiği politikayı ve platformun yeteneklerini kullan; aracın uygulayamayacağı bir takip kuralı vaat etme. Gerçek kupon ortakları kendiliğinden sahtekâr değildir. Ortak IP veya cihaz inceleme sinyalidir, kötüye kullanım kanıtı değildir. Kuralları tutarlı uygula ve kararların kanıtını sakla.

**Alt ortaklar:** Ortağın getirdiği başka ortakların satışlarından da pay alması (çok katmanlı yapı), kazancın yeni katılımcı getirmeye dayandığı bir sisteme dönüşebilir. Türkiye'de katılımdan para isteyip kazancı başka katılımcı bulmaya bağlayan sistem piramit satıştır ve yasaktır; katılım bedeli istemeyen ama birden çok katmanda ödül veren yapının durumu ise hâlâ teyit listesinde (`pazarlama:pazarlama-mevzuati` → `references/cekilis-ve-kampanya.md` bölüm 12, `references/teyit-gerekenler.md`, "Çok seviyeli tavsiye ve nakde çevrilebilir bakiye"). Tek katmanla başla, çok katmanlı kurguyu hukukçuya sor.

**Marka adına arama reklamı:** Ortağın senin markanla arama reklamı vermesine izin verip vermeyeceğini yaz. Rakip markasına reklam ise ayrı bir konudur: `pazarlama:pazarlama-mevzuati` → `references/pazaryeri-ve-vergi.md` (hukuki tavsiye değildir).

### Reklam olduğunu belirtme

Türkiye'de reklam verenden para, ücretsiz veya indirimli ürün gibi bir fayda alan sosyal medya etkileyicisi, paylaşımda reklam olduğunu belirtmek zorundadır. Mevzuat belirli ibareleri sayar ("Reklam" veya "Tanıtım" ve reklam verenle ilişkiyi gösteren bir açıklama), etiketin ilk ekranda, kaydırmadan görünmesini ve diğer etiketlerden önce gelmesini ister. Blog, bülten ve kupon sitelerinde de örtülü reklam yasağı geçerlidir: okur, komisyonlu bir tavsiye okuduğunu anlamalıdır. "#işbirliği", "#sponsor" gibi etiketler ve platformun "ücretli ortaklık" etiketi tek başına yetmez, yalnız ek olarak kullanılabilir. Kaynak ve güncel ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` bölüm 7. Hukuki tavsiye değildir.

Taslak (blog veya bülten için): "Reklam: Bu yazıdaki bağlantılardan alışveriş yaparsan [marka] bana komisyon öder." İfadeyi gerçek ilişkiye ve dile göre uyarla; kişisel kullanım uydurma, desteklenmeyen ürün iddialarına izin verme. Marka da paylaşımdan sorumludur; kuralı sözleşmeye yaz ve yayından önce kontrol et.

Yurt dışındaki kitleye yayın yapan ortaklar için o ülkenin kuralları ayrıca geçerlidir; ABD'ye yönelik paylaşımlarda orijinal paket, ABD ticaret düzenleyicisinin güncel ortaklık açıklama rehberini gösterir ([rehber](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking), İngilizce). <!-- abd-bilincli -->

## 4. Aktifleştir, mutabakat yap, destek ver

Ortağa test edilmiş bir bağlantı veya kod, doğru konumlandırma, onaylı malzeme, reklam etiketi rehberi, ilk yerleşim planı ve bir destek iletişimi ver. Geniş bir gruba açmadan önce müşteri yolculuğunu ve atfı yetkili test verisiyle dene.

Temel uygun dönüşümü, platformun gerçek durumlarını kullanarak beklemede, onaylı/ödenecek, ödendi, iade edildi/düzeltildi veya itirazlı komisyonla eşleştir. Sipariş, müşteri ve ortak kimliklerini ve geçerli politika sürümünü değişmeden sakla. Yeniden oynatılan webhook'lar ve dışa aktarımlar bir dönüşümü veya ödemeyi iki kez saymamalı.

Bekleme süresini gerçek iade, cayma ve iptal riskine ve kabul edilen koşullara göre seç. Türkiye'de mesafeli satışta tüketicinin cayma hakkı vardır; komisyonu bu süre geçmeden kesinleştirme. Kaynak: `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` (hukuki tavsiye değildir). Aracın yalnız komisyonu mu hesapladığını, parayı da mı gönderdiğini doğrula; bir komisyonu "ödendi" diye işaretlemek para transferi anlamına gelmeyebilir. Örneğin Rewardful [komisyon ödeme akışını](https://help.rewardful.com/en/articles/2773351-how-do-i-pay-commissions) ve [iade işleyişini](https://www.rewardful.com/automated-refund-handling) belgeler (İngilizce, orijinal pakete göre); bu, diğer platformların davranışını göstermez.

Türkiye'de ortak ödemeleri çoğu zaman havale/EFT ile yapılır; ödeme için ortağın ad-soyadı veya ticaret unvanı, IBAN'ı ve vergi bilgisi gerekir. Bu bilgiler kişisel veridir; ortaklara aydınlatma yap ve yalnız gereken kadarını topla (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`, hukuki tavsiye değildir). Banka ve ödeme kuruluşu masraflarını kendi sözleşmenden al, tahmin etme.

Ortak kohortunu düzenli incele: etkin olmayan ortakların malzemeye veya daha net kitle uyumuna ihtiyacı olabilir; verimli olanların daha iyi açılış sayfasına veya desteğe. İtirazlı bir satışı gerçek atıf kaydı, politika ve iade durumuyla çöz. Raporu iyi göstermek için kazanılmış komisyonları sessizce geriye dönük değiştirme.

## 5. Büyümeyi atıftan ayrı ölç

Aktif yerleşimleri, kabul edilen dönüşümleri, tahsil edilen uygun geliri, kohort bazında iade ve kaybı, beklemede/ödenecek/ödenmiş komisyonları, toplam program maliyetini ve katkıyı raporla. Yeni müşterileri, mevcut müşterinin üst pakete geçişinden ve son anda kupon dokunuşlarından ayrı tut. Ham ortak tıklamalarını optimize etmek yerine edinme kalitesini tutundurmaya kadar izle.

Mümkünse sınırlı bir ortak açılışını veya kontrol grubunu eşdeğer, uygulanmamış bir kohortla karşılaştır. Gözleme dayalı karşılaştırmaları ve atıf sınırlarını dürüstçe etiketle. Çerez veya kod atfı pay verir; ortak olmasa ne olacağını kanıtlayamaz. Ayrıntı: `pazarlama:atif-modeli`.

### Çıktı

Açık varsayımlarla bir kohort ekonomisi tablosu, ortak aday listesi ve aktifleştirme hunisi, incelenmiş koşul kararları, donatım kontrol listesi, örnek bir mutabakat ve küçük bir açılış planı ver. Başarı ve durma ölçütlerini işletmenin ölçülmüş marjlarından ve kapsamından türet. Ortak bulmayı, politika değişikliklerini ve ödemeleri kullanıcının yetki verdiği kapsamda tut. Vergi ve belge satırını mali müşavirin onayına, reklam etiketi ve çok katmanlı yapı sorularını hukukçuya bırak.
