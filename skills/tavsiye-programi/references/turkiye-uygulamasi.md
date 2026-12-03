# Türkiye'de Tavsiye ve Satış Ortaklığı Uygulaması

Türkiye'de bir tavsiye veya ortaklık programını kurarken pratikte karşılaşılan konular: davet iletileri, çekiliş benzeri kurgular, ödül ve komisyonun ödenmesi, vergi ve belge, reklam etiketi, kişisel veri ve kampanya koşulları. Mevzuat bilgisi kısa özettir; kurallar, kaynaklar ve tarihler `pazarlama:pazarlama-mevzuati` skill'indedir. Hukuki ve mali tavsiye değildir.

## İçindekiler
- Davet iletileri: kim gönderiyor?
- Kura, yarışma, herkese ödül: karar tablosu
- Ödül ve komisyonun ödenmesi
- Vergi ve belge: mali müşavire sorulacaklar
- Reklam etiketi: ortak, etkileyici, müşteri
- Kişisel veri
- Kampanya koşulları sayfasında olması gerekenler
- Mobil uygulamalar
- Teyit gerektiren konular

---

## Davet iletileri: kim gönderiyor?

| Kurgu | Göndereni | Risk | Öneri |
|---|---|---|---|
| Kullanıcı "WhatsApp'tan gönder" düğmesine basar, kendi telefonundan gönderir | Kullanıcı | Düşük; kişisel ileti | Varsayılan yol. Hazır mesajı kısa ve samimi yaz |
| Kullanıcı bağlantıyı kopyalar, istediği yerde paylaşır | Kullanıcı | Düşük | Kopyala düğmesi + kısa açıklama |
| Kullanıcı arkadaşının numarasını/e-postasını girer, sistem ileti gönderir | İşletme | Yüksek: onaysız ticari ileti olabilir; arkadaşın verisi aydınlatmasız işlenir | Kullanma. Kaçınılmazsa önce hukukçuya sor |
| Kullanıcı rehberini yükler, sistem kişileri davet eder | İşletme | Çok yüksek: toplu onaysız ileti, rehber verisinin işlenmesi | Kullanma |
| Mevcut müşteriye program duyurusu ve hatırlatma | İşletme | Ticari ileti | Yalnız İYS'de onayı olan alıcıya; ret yolu ve gönderen kimliği iletide |
| Sipariş, kargo, fatura bildirimine davet kodu eklemek | İşletme | Bilgilendirme iletisi ticari iletiye döner | Davet alanını iletiye koyma, sitenin/uygulamanın içine koy |
| Teşekkür sayfası, profil ekranı, uygulama içi istem | — | İleti değil | En güvenli yerleşim |
| Uygulama bildirimi (push) ile davet hatırlatması | İşletme | İYS'ye göre yalnız push alan alıcıların İYS'ye bildirilmesi bugünkü uygulamada gerekmiyor; push tanıtımının önceden onay gerektirip gerektirmediği hâlâ belirsiz. KVKK tarafında işlevsel ve kampanya bildirimi için ayrı seçim (parçalı rıza) gerekir | Uygulamada tanıtım bildirimleri için ayrı, işaretsiz bir tercih; sipariş bildirimini kampanya onayına bağlama |

Kaynak: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` (onay, bilgilendirme iletisi, zorunlu bilgiler), `references/kvkk.md` bölüm 3 (parçalı rıza), `references/teyit-gerekenler.md` (belirsiz ileti türleri, WhatsApp kanalı). Hukuki tavsiye değildir. Mesaj yazımı ve gönderim kurulumu için `pazarlama:eposta-akislari` ve `pazarlama:sms-ve-whatsapp`.

---

## Kura, yarışma, herkese ödül: karar tablosu

| Kurgu | Kazanan nasıl belirleniyor | Çekiliş izni | Not |
|---|---|---|---|
| Her başarılı davete kredi, puan, indirim | Şartı sağlayan herkes kazanır | Kural olarak kapsam dışında kalabilir | En sade ve en güvenli yapı |
| Kademeli ödül (3 davette X, 10 davette Y) | Şartı sağlayan herkes kazanır | Kapsam dışında kalabilir | Stok ve teslim koşullarını yaz |
| Her davet bir çekiliş hakkı; ay sonunda kura | Kura | Gerekir (izin gelmeden duyurulmaz) | Duyuruda zorunlu ibareler; katılımcı bilgileri ve KVKK |
| "Davet eden herkes büyük ödül çekilişine katılır" | Kura | Gerekir | Katılım ücretsiz olsa da |
| "En çok davet eden ilk üç kişi" liderlik tablosu | Sıralama (satış amaçlı) | İzne ve çekilişe tabi olma riski taşır: Milli Piyango İdaresi satışı artıran "en çok işlem yapan kazanır" kurgularını yarışma saymıyor | Kurasız sıralamanın ve eşitlikte kuranın durumu hâlâ teyit bekliyor; güvenli yol "şartı sağlayan herkese ödül" ya da Çekiliş Evi'nden yazılı görüş |
| Nakit ödüllü kura | Kura | Özel işletme para, altın veya döviz ödüllü çekiliş düzenleyemez | Somut mal veya hizmet ödülü; hediye çeki ve bakiyenin durumu teyit bekliyor |
| Etkileyicinin duyurduğu davet yarışması | Kurgu neyse o | Kurguya göre | Paylaşımda reklam etiketi ayrıca gerekir |

Kaynak: `pazarlama:pazarlama-mevzuati` → `references/cekilis-ve-kampanya.md` (izin, bölüm 4'te kapsam dışı durumlar ve "en çok alan kazanır" kurguları, sosyal medya ve sanal ortam şartları bölüm 5, zorunlu ibareler bölüm 6, nakit ödül yasağı bölüm 10), `references/teyit-gerekenler.md` (şarta bağlı tavsiye yarışmaları, hediye çeki ve bakiye ödülleri). Belirsiz durumda başvuru yapmak güvenli yoldur. Hukuki tavsiye değildir.

---

## Ödül ve komisyonun ödenmesi

### Yöntemler

| Yöntem | Ne zaman | Kurulumda dikkat |
|---|---|---|
| Hesap kredisi / ücretsiz ay | SaaS, abonelik | Abonelik altyapısının kredi, kupon veya ücretsiz dönem desteğini kendi belgesinden kontrol et; faturada nasıl görüneceğini mali müşavire sor |
| Premium süre, özellik açma | Mobil uygulama | Mağaza üzerinden satılan aboneliklerde ödülün nasıl verileceği mağaza kurallarına bağlı |
| Mağaza puanı / cüzdan | E-ticaret | Yalnız kendi mağazanda harcanabilir tut; son kullanma, iade halinde geri alma ve nakde çevrilemezlik koşullarda yazsın |
| İndirim kodu | E-ticaret, yerel hizmet | Kişiye özel ve tek kullanımlık kod sahteciliği azaltır; asgari sepet şartı varsa açıkça yaz |
| Hediye çeki (kendi veya anlaşmalı marka) | Her kitle | Geçerlilik süresi, kullanım yeri; üçüncü taraf hediye çekinde tedarikçi şartları |
| Ürün, promosyon hediye | Marka odaklı | Kargo, stok; hediyenin vergi ve belge tarafı |
| Havale/EFT | Satış ortaklığı, B2B tavsiye | Ad-soyad veya ticaret unvanı, IBAN, vergi bilgisi; hangi belgeyle ödeneceği mali müşavirle |

Banka, ödeme kuruluşu ve hediye çeki sağlayıcılarının ücretleri değişir ve sözleşmeye bağlıdır; burada tutar veya oran verilmez. Kendi sözleşmene bak.

### Hakediş akışı

1. **Beklemede:** Davet edilen şartı sağladı (ilk sipariş, ilk ödeme) ama iade, cayma veya iptal süresi dolmadı.
2. **Onaylandı:** Süre doldu, sahtecilik kontrolü geçti.
3. **Ödenecek:** Asgari ödeme eşiğine ulaşıldı, ödeme takviminde.
4. **Ödendi:** Kredi tanımlandı veya para gönderildi; kayıt ve belge tamam.
5. **Geri alındı / düzeltildi:** İade veya ters ibraz oldu; koşullardaki kurala göre.

Bekleme süresini kendi iade ve cayma süreçlerine göre belirle; mesafeli satışta tüketicinin cayma hakkı vardır (`pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`, hukuki tavsiye değildir). Kullanıcıya ödülünün hangi aşamada olduğunu göster; "ödülüm nerede" destek taleplerinin çoğu bundan doğar.

### Nakde çevrilebilen bakiye

Yalnız kendi ürünlerinde harcanan, nakde çevrilemeyen ve başkasına aktarılamayan bakiye elektronik para kapsamı dışında görünür; başka yerlerde harcanabilen, başkasına aktarılabilen veya bankaya çekilebilen bakiye ödeme hizmeti ya da elektronik para riskini doğurur (`pazarlama:pazarlama-mevzuati` → `references/cekilis-ve-kampanya.md` bölüm 12). Ödül olarak verilip sonradan nakde çevrilebilen bakiyenin durumu hâlâ teyit listesinde (`references/teyit-gerekenler.md`, "Çok seviyeli tavsiye ve nakde çevrilebilir bakiye"). Güvenli yol: ödülü yalnız kendi ürününde harcanan kredi veya puan olarak vermek; nakde çevrilebilir cüzdan tasarlamadan önce hukukçuya sormak.

---

## Vergi ve belge: mali müşavire sorulacaklar

Kişilere ödenen tavsiye ödülü ve ortaklık komisyonunun vergi ve belge tarafı, ortağın durumuna (şirket, şahıs işletmesi, serbest meslek, mükellefiyeti olmayan birey, içerik üreticisi) ve ödülün türüne (para, kredi, ürün, hediye çeki) göre değişebilir. Genel kesinti ve belge kuralları ile içerik üreticisi istisnası `pazarlama:pazarlama-mevzuati` → `references/pazaryeri-ve-vergi.md` bölüm 13 ve 14'te; arızi tavsiye ödüllerinin ve ortaklık komisyonunun gelir türü hâlâ teyit listesinde. Bu skill oran, eşik veya yöntem vermez. Programı açmadan önce mali müşavirine şunları sor:

- Ortağa yapılacak ödeme hangi belgeyle yapılacak (fatura, serbest meslek makbuzu, gider pusulası veya başka)?
- Ödemeden vergi kesintisi (stopaj) yapmamız gerekiyor mu; gerekiyorsa beyan ve ödeme bizim sorumluluğumuzda mı?
- Ortak vergi mükellefi değilse ne olur? Belirli bir tutarı veya sıklığı aşınca durumu değişir mi?
- Sosyal medya içerik üreticileri için öngörülen özel vergi düzenlemesi ortaklık komisyonlarına da uygulanır mı?
- Müşteriye verilen kredi, puan, ücretsiz ay ve hediye çeki muhasebede ve KDV'de nasıl ele alınır?
- Nakit tavsiye ödülü ile ürün veya hediye çeki ödülü arasında vergi açısından fark var mı?
- Yurt dışındaki bir ortağa ödeme yaparsak ne değişir?

Cevapları ortaklık koşullarındaki "vergi ve belge" maddesine işle ve ortaklara ödeme öncesinde hangi bilgileri (vergi numarası, IBAN, belge) istediğini açıkça yaz. Pazaryeri satışlarındaki vergi kesintisi ayrı bir konudur: `pazarlama:pazarlama-mevzuati` → `references/pazaryeri-ve-vergi.md`.

---

## Reklam etiketi: ortak, etkileyici, müşteri

| Paylaşan | Durum | Öneri |
|---|---|---|
| Para veya ürün karşılığı paylaşan sosyal medya etkileyicisi | Reklam etiketi zorunlu | "Reklam" veya "Tanıtım" ibaresi, ilk ekranda, diğer etiketlerden önce; her paylaşımda tekrar. "#işbirliği" veya platformun "ücretli ortaklık" etiketi tek başına yetmez |
| Komisyonlu bağlantı kullanan blog, bülten, karşılaştırma, kupon sitesi | Örtülü reklam yasağı | Reklam veya komisyonlu tavsiye olduğu açıkça anlaşılmalı; bağlantının yakınında açıklama |
| Davet koduyla ödül kazanan sıradan müşteri, kodunu herkese açık paylaşıyor | Tanımda takipçi eşiği olmadığı için metnin kelimesine göre kapsama girer; Kurul'un uygulaması teyit gerektirir | Hazır paylaşım metnine "Reklam" ibaresi ve marka adını koy; kampanya koşullarına yaz |
| Müşteri kodunu yalnız arkadaşına özelden gönderiyor | Kişisel ileti | Ek bir şey gerekmez |

Kaynak: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (etkileyici kuralları, örtülü reklam, ortak sorumluluk), `references/teyit-gerekenler.md` ("Etkileyici kılavuzunun güncel hâli", "Reklam açıklama yükümlülüğünün sınırları"). Hukuki tavsiye değildir. Etkileyici sözleşmeleri ve denetimi için `pazarlama:etkileyici-pazarlama`.

Ortaklara verilecek malzemedeki iddialar da reklamdır: doğrulanabilir iddiaların kanıtı reklam verende olmalı, rakip adı ve logosu karşılaştırmada kullanılmamalı, "son gün" gibi aciliyet ifadeleri gerçek olmalı.

---

## Kişisel veri

- **Tavsiye kaydı:** Kimin kimi davet ettiği, davet kodu, dönüşüm bilgisi kişisel veridir; aydınlatma metninde amacı yazılmalı.
- **Davet edilenin karşılama sayfası:** Tavsiye edenin adını göstermek istiyorsan ("Ayşe seni davet etti") tavsiye edenin bunu bildiğinden ve kabul ettiğinden emin ol.
- **Ortak takip çerezleri ve pikseller:** Reklam ve pazarlama çerezleri açık rıza ister ve rıza çerez yerleştirilmeden önce alınır; ortaklık ağlarının etiketleri de bu kapsamda değerlendirilir (`references/kvkk.md` bölüm 6). Piksellere özgü Kurul tutumu yok; güvenli yol pikselleri reklam çerezleriyle aynı rıza kapsamında tutup kullanıcı kabul etmeden çalıştırmamak (bölüm 14 ve `references/teyit-gerekenler.md`).
- **Ortakların bilgileri:** Kimlik, IBAN, vergi bilgisi; yalnız ödeme ve yasal yükümlülük için gereken kadarı, güvenli saklama.
- **Sahtecilik kontrolleri:** IP, cihaz tanıma; ölçülü ve aydınlatmada belirtilmiş.
- **Yurt dışındaki araçlar:** Tavsiye veya ortaklık aracı verileri yurt dışındaki sunucularda tutuyorsa bu yurt dışına aktarım sayılır ve aktarım kuralları uygulanır (`references/kvkk.md` bölüm 7).

Kaynak: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`. Hukuki tavsiye değildir.

---

## Kampanya koşulları sayfasında olması gerekenler

Bu liste hukuki metin yerine geçmez; hukukçunun gözden geçireceği içerik başlıklarıdır:

- Programı düzenleyen işletmenin kimliği ve iletişim bilgisi
- Kim katılabilir (yaş, mevcut müşteri, çalışanlar, ortaklar)
- Ödülün tam tanımı: tür, miktar, kime, ne zaman
- Ödülün şartı: davet edilen ne yapmalı (ilk sipariş, ödeme, belirli süre kullanım)
- Başlangıç ve bitiş tarihi; program değişirse ne olacağı
- Hakediş, bekleme süresi, son kullanma tarihi
- İade, cayma, iptal ve ters ibraz halinde ödülün durumu
- Kendini tavsiye, sahte hesap ve kötüye kullanımın sonuçları
- Sınırlar (kişi başı, dönem başı, ömür boyu)
- Kişisel veri: aydınlatma metnine bağlantı
- Ödülün nakde çevrilip çevrilemeyeceği
- Vergi ve belge (mali müşavirin önerisiyle)
- Kura içeriyorsa: çekiliş izni bilgisi ve zorunlu ibareler

Ödülün kendisi ve teklif yapısı için `pazarlama:teklif-tasarimi`; sayfanın metni için `pazarlama:metin-yazarligi`.

---

## Mobil uygulamalar

Uygulama içi kredi, premium süre veya özellik açma gibi ödüller ve uygulama içi davet istemleri App Store ve Google Play kurallarına tabidir. Özellikle mağaza üzerinden satılan aboneliklerde ödülün nasıl verileceği ve kullanıcıyı belirli bir işlem karşılığında ödüllendirmenin sınırları için mağazaların güncel resmî geliştirici kurallarına bak. Bu skill mağaza kurallarını özetlemez; `pazarlama:uygulama-magazasi` ve `pazarlama:odeme-duvari`.

---

## Teyit gerektiren konular

Aşağıdakiler `pazarlama-mevzuati` skill'inin `references/teyit-gerekenler.md` dosyasında açık veya kısmen çözülmüş soru olarak duruyor (parantezde madde başlığı). Çözülen kısımlar yukarıdaki bölümlere işlendi; kalan kısımlarda skill kesin hüküm vermez; kullanıcıya "teyit gerektiriyor" der ve hukukçuya veya mali müşavire yönlendirir:

- İşletmenin sisteminden, tavsiye edenin verdiği arkadaş iletişim bilgisine giden davet iletisinin İYS ve KVKK açısından durumu ("Mesaj türü sınır durumları")
- Davet koduyla ödül kazanan sıradan müşterinin paylaşımına Reklam Kurulu'nun etkileyici kurallarını fiilen uygulayıp uygulamadığı ("Reklam açıklama yükümlülüğünün sınırları")
- Satış amaçlı ama kurasız "en çok davet eden" yarışmasının ve eşitlikte kura çekmenin durumu ("Şarta bağlı tavsiye yarışmaları")
- Arızi tavsiye ödüllerinin ve ortaklık komisyonunun gelir türü, kesinti ve belge düzeni ("Bireylere yapılan ödemelerde vergi ve belge")
- Katılım bedeli istemeyen ama birden çok katmanda ödül veren yapıların piramit satış ve doğrudan satış kurallarıyla ilişkisi ("Çok seviyeli tavsiye ve nakde çevrilebilir bakiye")
- Ödül olarak verilip sonradan nakde çevrilebilen veya devredilebilen bakiyenin elektronik para veya ödeme hizmeti sayılıp sayılmadığı ("Çok seviyeli tavsiye ve nakde çevrilebilir bakiye")
- Hediye çeki, mağaza kredisi veya uygulama içi bakiye ödülünün çekilişte "nakit" sayılıp sayılmadığı ("Nakit ödüllü çekilişler")
- Gerçek bir alıcının yorumu karşılığında teşvik vermenin tüketici ve reklam mevzuatındaki durumu ("Gerçek yorumlar için teşvik")
