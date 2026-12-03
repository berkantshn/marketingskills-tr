# Türkiye: Etiketlerin Görmediği Satışları Atfetmek

Türkiye'de satışın önemli bir kısmı sitedeki etiketlerin hiç görmediği yerlerde olur: WhatsApp konuşması, telefon, fiziksel mağaza ve pazaryerleri (Trendyol, Hepsiburada, n11, Amazon.com.tr, Çiçeksepeti, Pazarama). İçerik de çoğu zaman WhatsApp gruplarında ve DM'de dolaşır. Bu dosya bu satışlara kredi vermenin pratik yollarını ve küçük bütçeyle test yapmanın sınırlarını anlatır. Oran veya pazar payı uydurmaz: kanal paylarını **kendi verinden** çıkar.

Ortak ilke: **izleme yoksa kanıt topla.** Üç tür kanıt vardır ve her kaydın yanına hangisi olduğunu yaz (SKILL.md "CRM'e son adım"daki `kaynak_dayanagi` alanı):

| Kanıt türü | Örnek | Güven |
|---|---|---|
| **Yolculuk bağlantılı** | Siparişte GCLID, UTM veya anonim kimlik var | Yüksek (temiz UTM ile) |
| **Kod veya numara bağlantılı** | Kanala özel kupon, WhatsApp hazır mesajındaki kaynak kodu, kanala özel telefon numarası | Orta-yüksek; kodun sızıp sızmadığına bağlı |
| **Beyana dayalı** | "Bizi nereden duydunuz?" cevabı, satış görüşmesi notu | Cevabın ne kadar belirgin olduğuna bağlı |

## WhatsApp'tan gelen satışlar

WhatsApp'ta başlayan bir satış analitikte en fazla "WhatsApp düğmesine tıklandı" olayı olarak görünür; siparişin kendisi konuşmada olur.

- **Hazır mesajla kaynak kodu:** WhatsApp'ın tıkla-sohbet et bağlantısı `https://wa.me/<numara>?text=<URL kodlu metin>` biçimindedir; hazır metin sohbetin yazı alanında kendiliğinden görünür, numara uluslararası biçimde, başında sıfır, parantez veya tire olmadan yazılır ([WhatsApp tıkla-sohbet et](https://faq.whatsapp.com/5913398998672934)). Her kanal için ayrı bir hazır mesaj kullan: Instagram profilindeki bağlantı "Merhaba, (IG) ürün hakkında bilgi almak istiyorum", Google reklamının açılış sayfası "(GA)" gibi. Müşteri metni silebilir; bu yüzden kod bir alt sınır verir, tam sayım vermez.
- **Konuşmayı satış kaydına bağla:** Sipariş WhatsApp'ta kapanınca kaynağı (kod, müşterinin söylediği veya "bilinmiyor") ve dayanağını satış tablosuna veya CRM'e yaz. Bilinmeyeni tahminle doldurma.
- **Tıklama olayını ölç, numarayı gönderme:** Sitedeki WhatsApp düğmesi tıklamasını olay olarak kaydet; bağlantı adresinde telefon numarası olduğu için adresi olduğu gibi analitiğe gönderme (kurulum: `pazarlama:analitik` → `references/gtm-kurulumu.md`, reklam dönüşümü olarak: `pazarlama:donusum-takibi`).
- **Tıkla-WhatsApp reklamları:** Reklam platformunun saydığı "konuşma başlatıldı" bir satış değildir. Kaç konuşmanın siparişe döndüğünü kendi kaydından say; reklam kararları için `pazarlama:reklam-yonetimi`.
- **KVKK ve İYS:** WhatsApp konuşmaları kişisel veridir; kaydın amacını aydınlatma metninde belirt. WhatsApp'tan tanıtım mesajı göndermek ayrı bir konudur (onay ve kanal: `pazarlama:sms-ve-whatsapp`). Kısa özet ve kaynaklar: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`, `references/iys-ticari-ileti.md` (hukuki tavsiye değildir).

## Telefonla gelen satışlar

- **Kanala özel numara:** Basılı ilan, açık hava, radyo ve web sitesi için ayrı numaralar (sanal santral sağlayıcıları ek numara verebilir; özellik ve maliyeti sağlayıcının belgesinden kontrol et). Numara başına gelen arama ve satış = kanal başına kanıt.
- **Arama metnine tek soru:** "Bizi nereden duydunuz?" sorusunu görüşmenin sonuna ekle ve cevabı listeden + serbest metinle kaydet.
- **Reklamdan gelen aramalar:** Google Ads'in arama dönüşümleri ve çevrimdışı aktarım yolları için `pazarlama:donusum-takibi`. Bir özelliğin Türkiye'de kullanılabilirliğini platformun güncel belgesinden kontrol et.
- **Görüşme kaydı:** Aramaları kaydediyorsan bunu karşı tarafa baştan söyle; aleni olmayan bir konuşmayı karşı tarafın rızası olmadan kaydetmek suçtur. "Görüşmeleriniz kayıt altına alınmaktadır" anonsu tek başına aydınlatma sayılmadı; anons ya aydınlatmanın asgari unsurlarını içermeli ya da tam aydınlatma metnine yönlendirmeli. Kaydı ve yazıya döken aracı yurt dışındaysa yurt dışı aktarım kuralları da uygulanır: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` bölüm 15 (hukuki tavsiye değildir).

## Fiziksel mağaza

- **Kasada tek soru:** "İlk kez mi geliyorsunuz, bizi nereden duydunuz?" Cevabı POS'ta veya basit bir tabloda işaretle. Bir haftalık kayıt bile çoğu zaman analitikten daha çok şey söyler.
- **Kanala özel kupon:** Instagram'a bir kod, el ilanına başka bir kod. Kasada kullanılan kod, o kanaldan gelen müşterinin kanıtıdır. İndirim kuralları (indirim öncesi fiyat dâhil): `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` (hukuki tavsiye değildir).
- **Basılı malzemede QR kod:** QR kodun hedef adresine UTM ekle (UTM kuralları ve Türkçe karakter: `pazarlama:analitik`). Bu yalnız siteye geleni gösterir, mağazaya geleni değil.
- **Mağaza satışını reklama bağlamak:** Reklam platformlarına mağaza satışı veya müşteri verisiyle çevrimdışı dönüşüm göndermek mümkün olabilir; uygunluk şartları platforma göre değişir. Google Ads'te tıklama kimliğiyle (GCLID) çevrimdışı dönüşüm aktarımı ([Google Ads belgesi](https://support.google.com/google-ads/answer/7012522), İngilizce) ve Meta'da çevrimdışı olayların Conversions API üzerinden gönderimi (orijinal pakete göre; `pazarlama:donusum-takibi` → `references/meta.md`): kurulum `pazarlama:donusum-takibi`. Müşteri e-postası veya telefonunun karmasını (hash) almak veriyi anonim yapmaz; platformdaki hesaplarla eşleştirilmek için yüklendiğinden kişisel veri olarak kalır ve platform yurt dışındaysa yükleme yurt dışına aktarımdır. Bu yüklemenin hangi hukuki sebebe dayanacağı hâlâ açık; güvenli yol bu amaç için aydınlatma yapıp ayrı açık rıza almak ve rıza vermeyenleri listeden çıkarmak: `references/kvkk.md` bölüm 14 ve `references/teyit-gerekenler.md` ("Müşteri verisini reklam platformlarına göndermek ve ziyaretçi tanımlama"; hukuki tavsiye değildir).
- **Bölge testi:** Mağazası birden çok ilde olan işletme için en temiz yol, reklamı bazı illerde açıp benzer illerde kapatmaktır (bkz. [olcum-yaklasimlari.md](olcum-yaklasimlari.md) "Türkiye'de bölge testi").

## Pazaryeri satışları (Trendyol, Hepsiburada ve diğerleri)

Pazaryerindeki satış senin etiketinin dışında olur: Meta pikseli de GA4 de onu görmez. Dış reklam (Instagram, Google, etkileyici) pazaryerindeki satışları da artırabilir; bu etki hiçbir platform raporunda görünmez.

- **Toplam satış görünümü:** Kendi siten + her pazaryeri + mağaza + WhatsApp/telefon siparişlerini **haftalık tek tabloda** topla. Dış reklamı artırdığın haftalarda yalnız sitende değil, toplamda ne olduğuna bak. Bu, küçük işletme için MMM'nin en basit hâlidir.
- **Pazaryeri içi reklamları ayrı tut:** Pazaryerinin kendi reklam raporu satışları kendi kuralı ve penceresiyle sayar; Meta veya Google rakamlarıyla toplama. Raporun nasıl saydığını satıcı panelindeki açıklamadan kontrol et.
- **Kupon ve bağlantılar:** Satıcı panelin mağaza veya ürün kuponu sunuyorsa kanala özel kupon kullan. Pazaryeri ürün sayfasına verdiğin bağlantıya UTM eklemek, pazaryeri bu bilgiyi sana raporlamıyorsa veri döndürmez; panelinde dış trafik raporu olup olmadığını kontrol et.
- **Ürün düzeyinde karşılaştırma:** Dış reklamda yalnız bazı ürünleri öne çıkar, benzer başka ürünleri çıkarma; reklam döneminde pazaryeri satış farkına bak. Kesin değildir (ürünler birbirinin satışını çalabilir, pazaryeri kampanyaları karışır) ama hiç bakmamaktan iyidir.
- Pazaryeri listeleme, reklam ve kampanya kuralları için `pazarlama:pazaryeri-listeleme`; komisyon ve kampanya şartları satıcı panelinden alınır, burada tahmin edilmez.

## Karanlık sosyal (WhatsApp grupları, DM, ekran görüntüsü)

Bir bağlantı WhatsApp grubunda veya DM'de paylaşıldığında yönlendiren bilgisi (referrer) çoğu zaman gelmez ve ziyaret analitikte "doğrudan" görünür. Ürün ekran görüntüsüyle paylaşılmışsa ortada bağlantı bile yoktur. Bunun payını tahmin etme; şu yollarla görünür kıl:

- **Kendi paylaşım düğmelerin:** Sitendeki "WhatsApp'ta paylaş" düğmesinin oluşturduğu bağlantıya kaynağı belirten UTM ekle (ör. `utm_source=whatsapp`, `utm_medium=paylasim`; adlandırma kuralı `pazarlama:analitik`'te). İnsanların adres çubuğundan kopyaladığı bağlantıları bu kapsamaz.
- **"Bizi nereden duydunuz?" seçenekleri:** "Bir arkadaşım / WhatsApp'ta biri paylaştı" ve "Instagram'da biri paylaştı" gibi seçenekleri ayrı tut. Anket tasarımı: `pazarlama:musteri-arastirmasi`.
- **Doğrudan trafiğin yapısına bak:** Ana sayfa yerine derin ürün sayfalarına gelen ve mobilden gelen doğrudan ziyaretlerin artması çoğu zaman paylaşılan bağlantıya işaret eder (kesin kanıt değildir; yer imi ve yazarak gelen ziyaretleri ayıramaz).
- **Tavsiye kodları:** Müşterinin arkadaşına verdiği kişisel kod karanlık sosyali kayda geçirir (program tasarımı: `pazarlama:tavsiye-programi`).

## Benzersiz kodlar: işe yarar ama artımsallığı kanıtlamaz

Kanala veya etkileyiciye özel kupon kodu kanıt üretir, ama:

- **Kodlar sızar:** Kupon siteleri, WhatsApp indirim grupları ve tarayıcı eklentileri kodu yayar. Siteye zaten gelmiş ve ödeme adımında kod arayan müşteri krediyi o koda (ve etkileyiciye) verir. Kodun kullanıldığı siparişlerin ne kadarının o kanal olmadan da gelecekleri bilinmez.
- **Kod kredi verir, neden göstermez:** Kod sayısı "atfedilmiş satış"tır; artımsal satışı görmek için kontrol gruplu test gerekir (bkz. [olcum-yaklasimlari.md](olcum-yaklasimlari.md)).
- **Etkileyici kodları:** Etkileyici iş birliğinin reklam olduğu açıkça belirtilmelidir: paylaşımın başında, diğer etiketlerden önce "Reklam" veya "Tanıtım" ibaresi ve reklam verenin adı; "#işbirliği" veya platformun "ücretli ortaklık" etiketi tek başına yetmez: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` bölüm 7 (hukuki tavsiye değildir).

## KOBİ bütçesiyle test: ne yakalanabilir, ne yakalanamaz

Bölge veya aç-kapa testinde sorulacak ilk soru: **beklediğim etkiyi bu hacimle görebilir miyim?** Kaba bir alt sınır için siparişlerin yalnız rastlantısal (Poisson) gürültüsünü hesaba katan şu yaklaşımı kullan: test ve kontrol gruplarının her birinde test süresince beklenen sipariş sayısı μ ise, iki grubun oranının logaritmasının standart sapması yaklaşık √(2/μ)'dür. %95 güven ve %80 güçle göreli bir artışı yakalamak için gereken en az sipariş (grup başına):

| Yakalanacak artış | Grup başına en az sipariş (yaklaşık) |
|---|---|
| %10 | 1.729 |
| %20 | 473 |
| %30 | 229 |

*(Hesap: μ ≥ 2 × ((1,96 + 0,8416) / ln(1 + artış))²; 0,8416 = %80 güce karşılık gelen z değeri. Gerçek hayatta haftalık dalgalanma, kampanyalar ve bayramlar gürültüyü artırır; bu tablo bir alt sınırdır, gerçek ihtiyaç daha yüksektir.)*

**Kurgusal örnek:** Günde toplam 20 sipariş alan bir e-ticaret sitesi, illeri satışça eşit iki gruba bölüyor: grup başına günde ~10 sipariş. %20'lik bir artışı yakalamak için en az ~48 gün (473 ÷ 10), %10 için en az ~173 gün gerekir. Bu süre bayramları, kampanya günlerini ve fiyat değişikliklerini kaçınılmaz olarak içine alır. Sonuç: bu ölçekte yalnız **büyük etkiler** test edilebilir; küçük etkiler için test yerine beyana dayalı atıf, benzersiz kodlar ve toplam satış görünümüyle karar ver.

**Ön dönemle gürültüyü ölç:** Testten önce en az birkaç haftalık "test grubu ÷ kontrol grubu" haftalık sipariş oranını hesapla. Bu oranın dalgalanması gerçek gürültüdür.

**Kurgusal örnek, sonuç okuma:** Ön dönemde test ve kontrol illerinin haftalık sipariş oranı ortalama 1,00, haftadan haftaya standart sapması 0,06. Dört haftalık testte kontrol illeri 1.000, test illeri 1.150 sipariş verdi; test illerine 90.000 TL reklam harcandı (Kasım 2026 itibarıyla örnek tutar).

- Oran 1,15; dört haftalık ortalamanın standart sapması yaklaşık 0,06 ÷ √4 = 0,03 (haftaların bağımsız olduğu varsayımıyla), %95 aralık yaklaşık 1,09 ile 1,21. Aralık 1,00'ı içermiyor: etki gerçek görünüyor.
- Artımsal sipariş ≈ 150 (1.150 − 1.000 × 1,00); aralık yaklaşık 91 ile 209.
- Artımsal EBM ≈ 600 TL (90.000 ÷ 150); aralık yaklaşık 431 ile 987 TL.
- Platform aynı dönemde 300 dönüşüm bildirdiyse platformun EBM'si 300 TL görünür: platform artımsal maliyetin yaklaşık yarısını gösteriyor. Bütçe kararını 600 TL'lik (ve aralığının üst ucu düşünülerek) artımsal maliyetle ver.
- Aynı gürültüyle gerçek etki %5 olsaydı (oran 1,05), aralık yaklaşık 0,99 ile 1,11 olurdu ve sıfır etkiyi dışlayamazdın. Bu, "etki yok" değil "bu test bu kadar küçük etkiyi göremez" demektir.

Testin planlanması, örneklem ve anlamlılık hesabının ayrıntısı için `pazarlama:ab-testi`.
