# Çok Kanallı Temas Planı

Çoğu alıcının cevap vermeden önce bir adı birkaç kez ve birden fazla yerde görmesi gerekir. Temas planı (cadence) e-postayı, LinkedIn'i, telefonu ve ara sıra videoyu veya gönderilen bir paketi düzenler; her temas bir öncekinin üzerine kurulur ve kimse bir öğleden sonra dört kanaldan birden rahatsız edilmez.

Telefon ve SMS de ticari elektronik ileti kanallarıdır; tacir/esnaf istisnası, İYS kaydı ve ret kuralları her kanal için geçerlidir ([ticari-ileti-ve-kvkk.md](ticari-ileti-ve-kvkk.md); hukuki tavsiye değildir).

## Hangi katmana hangi kanallar

| Katman | Kanallar |
|---|---|
| 1. katman (bire bir) | E-posta, LinkedIn, telefon, kişiye özel video; etkileşimden sonra posta ile gönderi |
| 2. katman (bire az) | E-posta ve LinkedIn; en uygun hesaplarda telefon |
| 3. katman (bire çok) | E-posta; LinkedIn yalnız otomasyon riski olmadan yapılabiliyorsa |

Katmanlar `pazarlama:musteri-adayi-bulma` skill'inin sinyal oyunları referansında tanımlanır.

## 21 günlük 1. katman planı

| Gün | Temas |
|---|---|
| 1 | LinkedIn profiline bak, yakın tarihli bir paylaşımına katıl. 1. e-postayı gönder (kısa, bağlantısız) |
| 3 | LinkedIn bağlantı isteği |
| 4 | 2. e-posta, aynı zincirde cevap olarak |
| 6 | 1. arama. Açılmazsa kısa bir sesli mesaj bırak ve onu özetleyen bir e-posta gönder |
| 8 | Bağlandıysanız LinkedIn mesajı; bağlanmadıysanız e-postayla kısa, kişiye özel bir video |
| 11 | 3. e-posta: yeni açı veya vaka |
| 13 | 2. arama |
| 15 | LinkedIn sesli notu veya yeni bir paylaşımına yorum |
| 18 | 4. e-posta: vedalaşma veya doğru kişiye yönlendirme isteği |
| 21 | 3. arama. Sonra kişiyi beslemeye ve reklam yeniden hedeflemesine al (aşağıdaki koşullarla) |

2. katman için kısalt (yaklaşık 14 günde e-posta ve LinkedIn). 3. katman yalnız e-posta dizisidir; bkz. [takip-dizileri.md](takip-dizileri.md).

"Beslemeye almak", kişiyi izinli bülten listesine kendiliğinden eklemek demek değildir; besleme e-postaları da ticari iletidir. Kişi ilgilenip izin verdiyse `pazarlama:eposta-akislari`; vermediyse yalnız bir sonraki gerçek tetikleyicide yeni bir bire bir temas.

## Her planı ayakta tutan kurallar

1. **Herhangi bir kanaldan gelen cevap bütün kanalları durdurur.** LinkedIn'den cevap veren kişiye ertesi sabah 3. e-posta gitmemeli. Bunun için her temastan önce kontrol edilen, kimin cevap verdiğini gösteren tek bir ortak kayıt gerekir.
2. **Bir kanaldaki ret bütün kanallarda rettir.** Engel listesini e-posta, LinkedIn adresi ve telefon birlikte anahtar olacak biçimde tut; reddi İYS'ye bildir. Ayrıntı `pazarlama:musteri-adayi-bulma` skill'inin kaynak bulma ve zenginleştirme referansında.
3. **Bir hesapta aynı anda tek gönderen.** Aynı şirkete iki temsilcinin veya bir temsilciyle bir ajanın dizi göndermesi dağınık görünür ve rahatsızlığı ikiye katlar.
4. **Her temas bir öncekine değinir** ("Salı günü bıraktığım sesli mesajın devamı olarak"), ama tek başına da anlaşılır.
5. **En fazla 4-7 e-posta ve 3 LinkedIn mesajı.** Daha fazla temas yanlış teklifi kurtarmaz.
6. **Temasları günlere yay.** Sesli mesaj ve onu özetleyen e-posta dışında aynı gün iki kanal kullanma.

Çoğu dizi aracı yalnız kendi kanallarını düzenler. E-posta, LinkedIn ve aramalar farklı araçlarda yürüyorsa onları ortak bir durum kaydıyla (CRM veya kişiye göre anahtarlanmış basit bir tablo) ve herhangi bir cevap geldiğinde bütün dizileri durduran webhook'larla bağla. CRM kurulumu: `pazarlama:gelir-operasyonlari`.

## Aramalar

Arama en yavaş kanaldır ama konuşmaya en hızlı ulaşan da odur. Orijinal pakete göre 2025 araç ve ajans veri kümeleri aramadan konuşmaya oranını %10 civarında, birkaç yüz aramada kabaca bir toplantı olarak veriyor. Cep telefonları sabit hatlardan çok daha iyi bağlanıyor; ama bir kişinin cep numarası, şirket numarasından farklı olarak, çoğu zaman tacir istisnasının sınırında kalan bir durumdur ([ticari-ileti-ve-kvkk.md](ticari-ileti-ve-kvkk.md) → "Net olmayan durumlar").

- **Mevzuat:** Telefonla satış araması ticari elektronik iletidir. Aranan numara İYS'de sesli arama kanalında ret içeriyorsa arama yapılmaz; tacir arayan, görüşmenin başında ticaret unvanını söyler (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`). Görüşmeyi kaydetmek ayrı bir KVKK konusudur: kaydı görüşmenin başında söyle ve tam aydınlatma metnine yönlendir ("kayıt altına alınmaktadır" anonsu tek başına aydınlatma sayılmadı); karşı tarafa söylemeden kaydetmek suç oluşturabilir. Kaydı yazıya döken yapay zekâ aracı yurt dışındaysa yurt dışına aktarım kuralları da uygulanır (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md` bölüm 15). Satış koçluğu gibi ispat amacı taşımayan kayıtların hukuki sebebi hâlâ açık (`references/teyit-gerekenler.md` → "Görüşme ve çağrı kayıtları").
- **En iyi zaman:** Orijinal pakete göre hafta ortası, öğleden sonranın ortası ve sonu. Kendininkini test et.
- **Deneme sayısı:** Plan boyunca kişi başına 3 arama, farklı gün ve saatlerde.
- **Açılış:** Kim olduğunu ve neden aradığını söyle, sonra devam etmek için izin iste. Orijinal pakete göre arama analizleri "Kötü bir zamanda mı aradım?" sorusunu en kötü açılışlar arasında gösteriyor.
- **Sesli mesaj:** 20-30 saniye, adın, tek bir somut neden ve "Size kısa bir not da gönderiyorum." Sonra gönder.
- **Yapay zekâ sesi:** Gerçek kişi gibi konuşan yapay zekâ sesiyle arama yapma; aranan kişi kiminle konuştuğunu bilmeli.

Açılış, sesli mesaj ve sık itirazlar için senaryolar `pazarlama:satis-destegi` skill'inde.

## Video

Tek bir kişi için kaydedilmiş kısa bir video metin dolu gelen kutusunda öne çıkar ve önce değer veren oyunların doğal biçimidir (bkz. [erisim-oyunlari.md](erisim-oyunlari.md)).

- Saf erişim videosu için **60-120 saniye**; analiz veya denetim için **2-4 dakika**.
- İlk saniyelerde ekranda onların şeyi olsun (siteleri, ürünleri, panelleri).
- Onların sayfasını gösteren bir küçük resim veya GIF gönder, videoya bağla. Dosyayı ekleme.
- Yalnız 1. katmanda veya bir cevaptan sonra. Video metin gibi ölçeklenmez; amaç da bu.

Araçlar (orijinal pakete göre): Loom, Tella, Sendspark, Vidyard.

## Posta ile gönderi ve hediye

Etkileşim kurmuş ama ilerlemeyen 1. katman hesaplarda işe yarar. Konuşmayla ilgili bir şey (sözünü ettiğin bir kitap, basılı bir analiz) sıradan bir hediyeden iyidir. Şirketlerin hediye politikalarını kontrol et; düzenlenmiş sektörlerde ve kamuda hediye çoğu zaman sınırlı veya yasaktır. Kamu görevlilerine hediye verilmemesi temel ilkedir; kitap, dergi, takvim ve herkese dağıtılan sembolik tanıtım eşyası gibi sayılı istisnalar var. İhale sürecinde rekabeti veya kararı etkileyebilecek davranış da yasak; kamuda istisnanın dışına çıkan hediye gönderme (`pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 17). Gönderim adresi de kişisel veridir; adresi kişiye sorarak al (kamuya açık iş adresine fiziksel gönderi: `references/teyit-gerekenler.md` → "İş iletişim verisini derlemenin hukuki sebebi ve aydınlatma zamanı").

## Hedef hesaplara reklam

Orijinal paket, hedef hesap ve kişi listelerini LinkedIn Matched Audiences gibi reklam platformlarına yükleyip temas planı boyunca hafif bilinirlik reklamları göstermeyi önerir; e-posta geldiğinde ad tanıdık gelir. Türkiye'de kişi listesini (e-posta, telefon) reklam platformuna yüklemek kişisel veri işlemektir: karma (hash) alınmış liste de kişisel veri sayılır ve platform yurt dışındaysa yükleme yurt dışına aktarımdır (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md` bölüm 14). Yüklemenin hangi hukuki sebebe dayanacağı hâlâ açık (`references/teyit-gerekenler.md` → "Müşteri verisini reklam platformlarına göndermek ve ziyaretçi tanımlama"); güvenli yol bu amaç için ayrı açık rızadır, soğuk listede ise bu yoktur. Şirket düzeyinde hedefleme (şirket adı, sektör, unvan) daha az tartışmalıdır. Ayrıntı: `pazarlama:reklam-yonetimi`.

## SMS ve WhatsApp

Soğuk erişim için değil. SMS ticari elektronik ileti kanalıdır ve aracı firmalar gönderimden önce İYS onayını kontrol eder; WhatsApp tanıtımının da önceden onay gerektirdiği varsayılmalı (İYS'deki karşılığı netleşmedi) ve Meta'nın kendi izin kuralları ayrıca uygulanır. Bunları yalnız aday ilgilenip kabul ettikten sonra, randevu ve hatırlatma için kullan (`pazarlama:sms-ve-whatsapp`).

## Kanal bazında ölç

Kanal ve adım bazında takip et: gönderilen temas, cevap, olumlu cevap, toplantı. Toplantıyı cevabı getiren temasa yaz, ama bütün diziyi kayıtta tut ki hangi birleşimlerin çalıştığını görebilesin. Birkaç yüz temastan sonra hiç olumlu cevap getirmeyen bir kanal getirdiğinden fazlasına mal oluyordur.
