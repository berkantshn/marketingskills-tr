# Kaynak Bulma, Zenginleştirme ve Doğrulama

Kişilere meşru yoldan ulaşmak, eksik veriyi iki kez ödemeden ve kötü veriye güvenmeden doldurmak ve her adresi bir diziye girmeden önce doğrulamak.

Her adımın KVKK ve platform koşulları boyutu: [uyum-ve-kvkk.md](uyum-ve-kvkk.md).

## LinkedIn'i kazımadan kaynak bulmak

İnsanlar LinkedIn'de; kazıma ise Kullanıcı Sözleşmesi'yle yasak ([uyum-ve-kvkk.md](uyum-ve-kvkk.md) bölüm 5). İşleyen düzen:

1. **Kitleyi Sales Navigator'da (veya LinkedIn aramasında) tanımla:** ünvanlar, kıdem, şirket ölçeği, sektör, coğrafya, son iş değişiklikleri, büyüme. Bu araştırmadır ve uygundur.
2. **Kişileri aynı filtrelerle lisanslı bir veri tabanından al:** Apollo, ZoomInfo, Clay'in sağlayıcıları, Prospeo ve benzerleri. Orijinal pakete göre bu sağlayıcılar veriyi sunmak için lisanslıdır ve kaynağını taşır; Türkiye'deki kişiler için verinin kaynağını ve dayanağını yine de sor.
3. **Katman 1 hesaplarda LinkedIn'i elle kullan:** kişinin hâlâ o rolde olduğunu doğrula, son paylaşımlarını oku, bağlantı isteği gönderip göndermeyeceğine karar ver.

LinkedIn dışındaki kaynaklar:

| Kaynak | Ne için iyi | Not |
|---|---|---|
| Türkiye'nin resmî ve kamuya açık kaynakları (Ticaret Sicili Gazetesi, KAP, oda ve dernek listeleri, fuar katılımcıları, EKAP) | Şirketi doğrulamak, sektörde aktif hesapları bulmak, tetikleyici olaylar | Ayrıntı ve koşullar [veri-kaynaklari.md](veri-kaynaklari.md). Hesap kaynağı olarak kullan, kişi bilgisini toplu kopyalama |
| İş ilanı siteleri (Kariyer.net, LinkedIn iş ilanları; global araçlar TheirStack, PredictLeads) | Senin alanında eleman arayan şirketler | Kullandıkları araçları da gösterir |
| Rehberler ve pazaryerleri | Niş listeler: uygulama geliştiriciler, ajans rehberleri, iş ortağı listeleri, yazılım inceleme kategorileri, pazaryeri satıcıları | Her sitenin koşullarına bak; resmî API veya dışa aktarmayı tercih et |
| Rakiplerin müşteri sayfaları | Logolar ve müşteri hikâyeleri | Herkese açık, ama hesap olarak kullan, konuşma açılışı olarak değil ("X kullandığınızı gördüm" deme) |
| Google Places API | Yerel işletme ve KOBİ listeleri | Programlı erişimin koşullara uygun yolu; bkz. [uyum-ve-kvkk.md](uyum-ve-kvkk.md) |
| GitHub | Geliştirici araçları | SaaS dalının ayrıntıları [saas-aday-bulma.md](saas-aday-bulma.md) dosyasında |
| Podcast konukları, konferans ve fuar konuşmacıları | Herkese açık konuşan yöneticiler | Hazır araştırma malzemesi de sağlar |
| Yapay zekâ liste oluşturucular (Exa Websets, Parallel FindAll) | Düz bir tariften niş liste ("bu yıl fiyat sayfası ekleyen, yatırım almış fintek şirketleri") | Orijinal pakete göre isabetli ama eksik: 2026'daki bir değerlendirmede en iyi araç olası eşleşmelerin yaklaşık beşte birini yüksek isabetle buldu. Kapsam için değil derinlik için kullan; Türkçe kaynaklardaki başarısını kendin dene |
| Apify aktörleri | API'si olmayan sitelerden yapılandırılmış veri | Yalnız koşulları izin veren ve kişi verisi toplamayan herkese açık siteler için seç; LinkedIn, platformlar ve rehber siteleri için asla ([uyum-ve-kvkk.md](uyum-ve-kvkk.md) bölüm 7) |
| Benzer şirketler (lookalike) | "En iyi müşterilerimize benzeyen şirketler" | Exa `find-similar`, Ocean.io veya veri tabanında örnek şirketle arama |

## Zenginleştirme: sağlayıcıları sırayla çalıştır

Hiçbir sağlayıcı herkesi bulamaz; en çok bulanlar daha çok yanlış veri de döndürür. Standart yaklaşım **sıralı sorgudur (waterfall):** sağlayıcıları teker teker sorgula ve ilk güvenilir sonuçta dur.

1. **Sağlayıcıları önce senin ideal müşteri profilindeki doğruluğa, sonra kapsama göre sırala.** Orijinal pakete göre bağımsız karşılaştırmalar birbirini hiç tutmaz: farklı 2025-26 kıyaslamaları aynı araçlara %25 ile %87 arasında bulma oranı verdi ve en çok bulanlar bazen dört kat yanlış sonuç oranına sahipti. Kendi deneme ölçümünü yap (aşağıda).
2. **Doğrulamadan geçen ilk sonuçta dur.** Aynı kişi için üç sağlayıcıya ödemek en yaygın israftır.
3. **Kişi başına maliyet sınırı koy** ve her alanı hangi sağlayıcının doldurduğunu kaydet.
4. **Cep numaraları yalnız Katman 1 için.** En pahalı alandır ve çoğu kişisel telefondur; satış araması da ticari elektronik ileti olduğundan aynı kurallar geçerlidir ([uyum-ve-kvkk.md](uyum-ve-kvkk.md) bölüm 3).
5. **Zenginleştirme sonucunu yalnız gönderim aracında değil kendi verinde tut;** böylece sonra yeniden doğrulayabilir, bilgi ve silme taleplerine cevap verebilirsin.

Alan başına kabul kuralları, önbellek anahtarları ve hatalarla gerçek eşleşme yoklarının ayrımı için [zenginlestirme-rehberi.md](zenginlestirme-rehberi.md). Sıralı sorguyu birçok sağlayıcı arasında yönetmenin yaygın yolu Clay'dir; FullEnrich ve benzeri toplayıcılar bunu tek bir API çağrısıyla yapar; kendin kuruyorsan her sağlayıcının API'sini sırayla çağırırsın.

### Sağlayıcı deneme ölçümü (bake-off)

Bir sağlayıcıya veya sıraya bağlanmadan önce kendi ideal müşteri profilinde dene:

1. Doğru olduğunu bildiğin 200 kişi al (müşteriler, yakın zamanda görüştüklerin).
2. E-posta ve telefonları çıkar, sonra her aday sağlayıcıyı çalıştır.
3. Her birini puanla: **bulundu**, **doğru**, **yanlış** (kendinden emin ama hatalı cevap), **doğru kişi başına maliyet**.
4. Sıralamayı önce en az yanlış cevaba, sonra doğru kişi başına maliyete göre kur.

Her çeyrek tekrarla; sağlayıcıların veri kalitesi değişir. Türk şirketlerine satıyorsan deneme kümesini Türk müşterilerden kur: global sağlayıcıların Türkiye kapsamı, kendi ülkelerindekinden farklı olabilir.

**KVKK notu:** Deneme için kendi müşteri verini yurt dışındaki sağlayıcılara göndermek de bir aktarımdır ve müşteriye bildirdiğin amaçlarla uyumlu olmalıdır. Emin değilsen deneme kümesini yalnız şirket düzeyindeki alanlarla (alan adı, unvan) kur veya hukukçuna sor.

## Doğrulama

Her adresi bir diziye girmeden önce doğrula. Gönderici itibarı için en ucuz korumadır; KVKK'nın "doğru ve güncel" ilkesine de hizmet eder.

**Ne zaman doğrulanır**

- Kişiyi zenginleştirdiğinde.
- Önceden kurulmuş bir liste için gönderimden en geç 7 gün önce yeniden. Orijinal pakete göre B2B verisi sürekli eskir (satıcı tahminleri ayda yaklaşık %2, yılda %20-30).
- CRM'deki kişileri her çeyrek ve 30-60 günden eski olanları kullanmadan önce yeniden doğrula.

**Her sonuçta ne yapılır**

| Sonuç | Eylem |
|---|---|
| Geçerli | Gönder |
| Geçersiz, tek kullanımlık veya spam tuzağı | Kalıcı olarak engelle |
| Rol adresi (info@, satis@) | Kişiye özel dizilerden çıkar. Yalnız bunu ana iletişim adresi olarak yayımlayan yerel işletmelerde uygundur |
| **Her adresi kabul eden (catch-all)** | Aşağıya bak |
| Bilinmiyor | Bir kez sonra yeniden dene; hâlâ bilinmiyorsa gönderme |

**Her adresi kabul eden alan adları** her adrese gelen postayı kabul eder; temel doğrulama kişinin var olup olmadığını söyleyemez. Orijinal pakete göre B2B alan adlarının büyük bir kısmı böyledir (satıcı tahminleri %15-28). Bunları tahminle değil kuralla yönet:

1. **Çöz:** SMTP kontrolünün ötesine geçen bir doğrulayıcıyla (BounceBan, Scrubby, Truelist ve diğerleri ek sinyalleri birleştirir). Bazı doğrulayıcılar bunları yalnız "riskli" diye işaretler.
2. **Geçerli diye çözülenleri ayrı ve düşük hacimli posta kutularından gönder;** kötü bir parti ana gönderimine zarar vermesin.
3. **Çözülemeyenleri yalnız Katman 1 hesaplara gönder;** hesabın değeri riske değer ve o posta kutusunun geri dönmelerini yakından izle.

**Kesin sınırlar:** Kampanya başına geri dönmeyi %2'nin altında tut (%1'in altı en iyisi) ve bunun üstünde otomatik durdur. Bkz. `pazarlama:soguk-eposta` → `references/teslim-edilebilirlik.md`.

## Engel listesi (suppression list)

Tek bir engel listesi tut, gönderim yapan her araçla (e-posta aracı, LinkedIn aracı, arama sistemi, CRM) eşle ve her gönderimden önce kontrol et:

- Her kanaldan gelen ret ve abonelikten çıkmalar (ticari ileti reddi İYS'ye de bildirilir; bkz. `pazarlama:soguk-eposta`)
- Kalıcı geri dönmeler ve geçersiz adresler
- Mevcut müşteriler ve açık fırsatlar (onlara dış satış, satış ekibinin işidir)
- Rakipler ve iş ortakları
- "İlgilenmiyorum" diyenler, seçtiğin bekleme süresi boyunca
- İletişim istemeyenler ve veri silme talebinde bulunanlar

Listeyi e-posta, LinkedIn adresi ve telefon numarası anahtarlarıyla tut; bir kanalda çıkarılan kişi hepsinden çıkarılsın. Silme talebinde bulunanın verisini engel listesinde yalnız tekrar yazmamak için gereken kadar tut.

## Kaynak kaydı (provenance)

Her kişi şunları taşır: kaynak (sağlayıcı adı veya adres), toplama tarihi, tacir/esnaf dayanağı ve kaynağı, son doğrulama tarihi ve sonucu. Bu kayıt "Adresimi nereden buldunuz?" sorusunu cevaplar ve silme taleplerini mümkün kılar.
