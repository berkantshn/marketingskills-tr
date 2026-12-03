# Kaynak Gösterilmek ve Tavsiye Edilmek: Yapay Zekâ Görünürlük Merdiveni

Bir yapay zekâ motorunun seni kaynak göstermesi ile seni tavsiye etmesi **iki ayrı sistemin belirlediği iki ayrı sonuçtur**. Kaynak gösterilmek, sayfanın bilgi çekmeye değer bulunduğu anlamına gelir. Tavsiye edilmek, modelin markanı alıcının kısa listesine koyduğu anlamına gelir. Birincisi için optimize etmek ikincisini kendiliğinden getirmez; küçük markalarda ikisini karıştırmak rakibe yarayan içerik stratejilerine yol açabilir.

Kaynak notu (orijinal paketin aktardığına göre): Bu dosyadaki analiz ve veriler Lily Ray'in (Amsive) B2B "en iyi [kategori] yazılımı" sorguları üzerine 2026 çalışmasına, Scrunch ve SimilarWeb'in davranış çalışmalarına ve John-Henry Scherck'in (Growth Plays) yorumlarına dayanır. Kaynak karışımı sınıflandırması ve karar kuralları, Profound'un MIT lisanslı ai-citation-mix-strategist skill'inden uyarlanmıştır (yeniden ifade edilip düzenlenerek, atıfla). Çalışmalar İngilizce, çoğunlukla ABD B2B örneklemlerine dayanır; Türkçe sorgularda aynı oranlar doğrulanmadı.

---

## Görünürlük merdiveni

Yapay zekâ görünürlüğü var/yok değil, bir merdivendir. Her basamağın seçim ölçütü ve ölçümü farklıdır:

| Basamak | Anlamı | Neye bağlı | Nasıl görülür |
|---|---|---|---|
| **1. Okunmak** | Model cevabı kurarken içeriğini okudu ama kaynak göstermedi | Taranabilirlik, ayrıştırılabilir yapı, soruyla ilgi | Çoğunlukla görünmez; bot kayıtları ipucu verir |
| **2. Kaynak gösterilmek** | Sayfan cevapta kaynak olarak listelendi | İçeriğin işe yararlığı: yapı, istatistik, netlik, güncellik | İstem takip araçları, AI Overview kaynak listeleri |
| **3. Anılmak** | Markan cevap metninde adıyla geçti | Varlık tanınması ve web'in senden nasıl söz ettiği | İstem takip araçları |
| **4. Tavsiye edilmek** | Ürünün alıcının gerçekten düşündüğü kısa listede | **Web genelindeki ortak söylem**: yorumlar, forumlar, analistler, basın, video; büyük ölçüde kendi içeriğinden bağımsız | İstem takibi ve anılmanın çevresindeki çerçeve |

1-3. basamaklar içeriğinin işe yaradığının meşru işaretleridir ve çoğu istem takip aracı bunları raporlar. Ama satın alma davranışı 4. basamakta değişir ve o farklı kazanılır: **kaynak gösterilmek içeriğinin danışmaya değer olup olmadığıyla ilgilidir; tavsiye ise büyük ölçüde web'in senin hakkında ne dediğinin yansımasıdır**, o konuda rehber yayımlamış olsan da olmasan da.

Bir de gölge basamak var: **aleyhte tavsiye.** Ayrıntılı, çok şartlı sorularda modeller alıcının kendi kullanımı için *kaçınması gereken* ürünleri de kaynaklarıyla birlikte giderek daha sık sayıyor. Zayıf üçüncü taraf ortak söyleminin bedeli artık yalnız kısa listede olmamak değil, açıkça elenmek de olabilir. Bu yüzden anılmaları saymanın yanında çevrelerindeki **çerçeveyi** (olumlu, nötr, çekinceli, olumsuz) izlemek de işin parçasıdır.

**Modellerin tekrarladığı bir zayıflığı onarmak.** Zayıflığı herkesin önünde, ayrıntıyla ve gerçek bir kişinin ağzından ele al. Orijinal paketin aktardığı bir uygulayıcı anekdotunda (Eylül 2026), kurulum süresi yüzünden modellerin sürekli eleştirdiği bir müşteri için 1,5-2 yıl boyunca kurucunun süreç üzerine gönderileri, gerçek süreleri anlatan rehberler ve kurulum sayfasına yazılan somut "4-8 hafta" bilgisi, modellerin markayı anlatışını değiştirdi. Türkiye'de bu zayıflık çoğu zaman Şikayetvar başlıklarında veya Ekşi Sözlük'te yaşar: şikâyetleri silmeye değil, çözüp herkese açık cevaplamaya odaklan. Konumlandırma tarafı [konumlandirma-ve-ortak-soylem.md](konumlandirma-ve-ortak-soylem.md) dosyasında.

---

## Kendini öven liste riski

Yaygın taktik şu: "en iyi [kategori] yazılımı" rehberi yayımla, kendini birinci sıraya koy, hem organik aramayı hem yapay zekâ cevaplarını etkile. Bu taktiğin getirisi artık markanın aşamasına bağlı.

**Veri (orijinal paketin aktardığına göre):** Lily Ray (Amsive) 2026 baharında üç tarihte 100 B2B "en iyi [kategori] yazılımı" sorgusunu inceledi. Kendini öven listeler AI Overviews'ta 323 kez kaynak gösterildi; bunların 224'ünde (**%69**) cevap yayımlayan markayı tavsiyelerin dışında bırakıp alıcıyı rakiplere yönlendirdi.

**Mekanizma:** Model rehberini *kategori* hakkında bir kaynak olarak okur. Derlediğin rakip adlarını, karşılaştırmaları ve değerlendirme ölçütlerini memnuniyetle çeker, sonra tavsiyesini köklü oyuncuların hâkim olduğu web geneli ortak söylemden yapar. Yeni bir marka için kendini öven bir alıcı rehberi **rakiplerine verilmiş bir oy** gibi işleyebilir: modelin onları anlatmasına yarayan araştırmayı sen yapmış olursun.

**Aşamaya göre ayrım:**

- **Köklü kategori liderleri** iki sonucu da alır. Rehberleri kaynak gösterilir *ve* markaları tavsiye edilir, çünkü analistler, yorum siteleri ve forum tartışmaları onları zaten doğrular. Lider için kapsamlı bir alıcı rehberi çok değerlidir: tüm kategorinin (rakipler dâhil) nasıl anlatıldığını şekillendirir.
- **Yeni markalar** kaynak gösterilmeyi kazanıp kategorinin çerçevesini bile etkileyebilir ama tavsiyeyi kaçırabilir. Bu boşa giden bir sonuç değildir (bir modelin kategoriyi ve ölçütlerini nasıl tanımladığını etkilemek gerçek bir konumlandırma işidir), ama taktiğin vaat ettiği kısa liste yeri de değildir.

**Ne değişir, ne değişmez:** Gerçekten yararlı alıcı rehberleri her aşamada içerik stratejisinde yer alır. Değişen, beklenti ve yatırım dağılımıdır. Henüz ortak söylemin seçimi değilsen emeği, kendini sıraya koyan listeler üretmek yerine tavsiyeyi asıl belirleyen site dışı işaretlere (aşağıda) kaydır.

**Kendini birinci yazmak ile rehberi hiç yazmamak arasında üçüncü yol:** Kategori liderini önce an, iyi yaptığı şeyi dürüstçe söyle, sonra ürününün daha ileri gittiği belirli durumları göster (orijinal pakete göre uygulayıcı kalıbı, Eylül 2026). Adil bir kaynak gibi okunur; modeller de giderek buna göre süzüyor.

**Türkiye'de bu tartışmanın biçimi değişir.** Türkiye'deki kitleye yönelik kendi sitende kendi ürününü içeren "en iyi [kategori]" listesi, "Biz vs X" veya "X alternatifi" sayfası ticari reklamdır ve karşılaştırmalı reklamda rakibin adı, markası, logosu ve diğer ayırt edici unsurları yer almaz; lideri adıyla anan "üçüncü yol" da kendi sitende aynı nedenle kurulamaz. Karşılığı, rakip adı geçmeyen bir **kategori seçim rehberi**dir: seçenek türlerinin (ör. "masaüstü programlar", "bulut tabanlı abonelikler") her birinin iyi yaptığını dürüstçe söyle, sonra ürününün hangi durumda öne çıktığını ve kimin için uygun olmadığını göster; rakibi veya türleri kötüleme. Böyle bir rehber modele derlenmiş rakip adları vermez, kategori çerçevesini ve ölçütleri verir; bu, yeni markalardaki "rakibe oy" etkisini azaltabilir ama kısa liste yerini getirmez, tavsiye yine site dışı ortak söyleme bağlı kalır (çıkarım; Türkçe sorgularda ölçülmedi). Lideri adıyla anan dengeli değerlendirme ancak bağımsız bir yayıncının kendi editoryal içeriğinde olur; bunu ücret veya gizli anlaşmayla düzenleyip ticari bağı gizlemek örtülü reklamdır. Strateji ve örnekler: [turkiye-karsilastirma-stratejisi.md](turkiye-karsilastirma-stratejisi.md); hukuki ayrıntı `pazarlama:pazarlama-mevzuati` (bkz. `references/reklam-ve-etkileyici.md` bölüm 3, 4 ve 10). Hukuki tavsiye değildir.

---

## Tavsiyeyi ne kazandırır

Tavsiye bir ortak söylem işaretidir. Modellerin tarttığı girdiler çoğunlukla sitenin dışındadır:

| Kanal | Neden tavsiyeyi etkiler | İlgili skill |
|---|---|---|
| **Yorum platformları** (Google Yorumları, Şikayetvar, pazaryeri ve uygulama mağazası yorumları; B2B SaaS'ta G2, Capterra, TrustRadius) | Modellerin meşruiyet kanıtı saydığı üçüncü taraf doğrulaması | `pazarlama:musteri-arastirmasi` |
| **Analist ve sektör raporları** (Gartner, Forrester; Türkiye'de sektör dernekleri ve araştırma şirketleri) | Yüksek otoriteli kategori çerçevesi; modeller analist kısa listelerini yansıtır | `pazarlama:halkla-iliskiler` |
| **Topluluklar ve forumlar** (Ekşi Sözlük, konu forumları, Reddit, Discord/Slack, Telegram grupları) | Kendiliğinden oluşan uygulayıcı tartışması çok okunur ve taklidi zordur | `pazarlama:topluluk-pazarlama` |
| **Kazanılmış medya ve halkla ilişkiler** (haber siteleri, Webrazzi, Egirisim, sektör yayınları) | Konumlandırmanı kendi sitenin ötesinde tekrarlayan bağımsız kaynaklar | `pazarlama:halkla-iliskiler` |
| **Video ve podcast** | Giderek daha çok okunuyor; dökümler marka ve kategori ilişkisini taşır | `pazarlama:video`, `pazarlama:sosyal-medya` |

Bir kendini öven rehbere daha yatırım yapmadan önce şu testi uygula: *Model alan adımızdaki her şeyi yok sayarsa, web'in geri kalanı bizi yine kısa listeye koyar mı?* Koymuyorsa öncelik o açıktır. AEO tartışması çoğu zaman "cevapta var mıyız?" sorusunda durur; daha iyi soru "tavsiye edilecek kadar güvenilir miyiz?"dir.

İşin iyi tarafı: yapay zekâ tavsiyesi kazanmak, arama sıralamasında birinci olmaktan daha zor kandırılır. Kalıcı strateji her aşamada aynıdır: net bir alıcı grubu için en uygun seçenek ol ve o alıcılara senden herkesin önünde, modellerin okuyabileceği yerlerde söz etmeleri için neden ver. Sahte yorum, bedeli gizlenmiş tanıtım veya forumlara toplu yazı bu kuralın dışındadır (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`, hukuki tavsiye değildir).

---

## Kanal seçmeden önce kaynak karışımını oku

"Daha çok halkla ilişkiler yapalım" veya "Ekşi'de görünelim", motorların senin sorularında gerçekte hangi kaynakları gösterdiğini bilene kadar tahmindir. Karışım motora ve sektöre göre çok değişir. Orijinal paketin aktardığına göre Profound'un sekiz model ve 29 sektörde 11,84 milyar kaynak gösterilme analizinde kaynakların yaklaşık %57'si şirketlerin kendi sitelerine gitti (ChatGPT'de %47, Gemini'de %69); 29 sektörün 24'ünde ortanca Profound müşterisi markanın sitesinden, kazanılmış veya sosyal kaynaklardan daha çok kaynak gösterilme aldı (Profound, Temmuz 2026). Profound yapay zekâ görünürlük takibi satıyor; bunu satıcı araştırması say. Ahrefs Brand Radar, Semrush, Peec AI ve Otterly de kaynak gösterilen alan adlarını raporluyor; aynı şekilde sınıflandırabilirsin.

**Kaynak gösterilen her kaynağı sınıflandır**; sabit bir istem örnekleminde, motora ve istem kümesine göre ayrı ayrı:

| Sınıf | Örnekler | Üst grup |
|---|---|---|
| Kendi siten | Ürün, dokümantasyon, fiyat, blog | Sahip olunan |
| Rakip veya komşu şirket sitesi | Rakibin karşılaştırma sayfası, iş ortağının dokümantasyonu | Sahip olunan (başkasının) |
| Kazanılmış editoryal | Sektör basını, bağımsız incelemeler, bültenler, haber siteleri | Kazanılmış |
| Kurumsal veya birincil otorite | Standart kuruluşları, kamu kurumları (TÜİK, bakanlıklar), üniversiteler, analist firmaları | Kazanılmış |
| Basın bülteni dağıtımı | Bülten servisleri, haber ajansı dağıtımları | Kazanılmış |
| Sosyal ve kullanıcı içeriği | Ekşi Sözlük, forumlar, Reddit, YouTube, LinkedIn, Instagram | Topluluk |
| Pazaryeri, dizin veya yorum platformu | Trendyol, Hepsiburada, Şikayetvar, Google Yorumları, uygulama mağazaları, G2, Capterra | Topluluk |
| Diğer veya bilinmeyen | Henüz sınıflandıramadığın her şey | Sınıflandırılmamış |

Teşhisi ayrıntılı sınıflarla yap; yöneticilere üç üst grupla raporla. Seni kaynak gösteren kaynakları, yalnız çevredeki cevabı şekillendiren kaynaklardan ayır.

**Sonra karışımı izle:**

- **Motorlar şirket sitelerini zaten gösteriyor ama seninkinde bilgi eksik:** Önce sahip olunan içeriği güçlendir. Belirli, güncel bilgiyi o bilginin sahibi olması gereken sayfada yaz.
- **Editoryal veya kurumsal kaynaklar baskın:** Kazanılmış haber ve analist raporlarına girmeyi hedefle. `pazarlama:baglanti-kazanma` kaynak gösterilen sayfaları bir hedef listesine çevirir.
- **Topluluklar belirgin katkı veriyor:** Dürüstçe ve kendi adınla katılabileceğin yerlerde katıl. Motorların göstermediği toplulukları atla.
- **Rakip sayfaları kaynak gösteriliyor:** Eksik olan bilgi ve çerçeve için oku; kopyalama. Rakibin sayfası seni adınla anıyorsa aynı biçimle cevap verme; yanlış bilgi varsa düzeltme iste ([cevap-dogrulugu.md](cevap-dogrulugu.md)) ve hukuki yollar için `pazarlama:pazarlama-mevzuati` (bkz. `references/reklam-ve-etkileyici.md` bölüm 4; hukuki tavsiye değildir).
- **Motorlar ayrışıyor:** Motor başına plan yap. Karışık bir ortalama zıt davranışları gizleyebilir.
- **Pazaryerleri baskın (e-ticaret):** Pazaryeri ürün kartlarının ve mağaza sayfalarının doğru, eksiksiz ve kendi sitenle tutarlı olmasını sağla; `pazarlama:pazaryeri-listeleme`.

Aynı istem grubunda zaman içinde yeniden ölç; karışımlar getirme güncellemeleriyle kayar (kaynak oynaklığı [ajan-hazirligi.md](ajan-hazirligi.md) dosyasında; biçim oynaklığı [bicim-oynakligi.md](bicim-oynakligi.md)).

---

## Bir tavsiyenin değeri

Orijinal paketin aktardığı iki davranış çalışması basamaklar arasındaki farkı ölçtü (ikisi de ABD ağırlıklı; Türkiye için doğrulanmış oran yok):

- **Scrunch** (yapay zekâ sohbetlerini sonraki web davranışına bağlayan, katılımcıların kendi önceki davranışıyla karşılaştırılan gönüllü panel; gözlemsel, kontrollü deney değil): gerçek bir tavsiye ("iyi bir seçenek X'tir"), geçerken anılmaya göre insanların markayı arama, ziyaret etme ve değerlendirme sıklığında **yaklaşık iki kat** artışla ilişkiliydi. Yakın zamanda markayla etkileşimi görülmemiş kullanıcılarda tavsiyeden sonraki bir hafta içinde **marka aramaları %182, site ziyaretleri %117, ürün görüntülemeleri %185** arttı.
- **SimilarWeb** (binlerce gerçek kullanıcı yolculuğu, cevaptan sonraki yedi gün): ChatGPT bir markayı tavsiye ettiğinde marka, listeye girmeyen rakiplere göre sonraki hafta **yaklaşık 2,5 kat daha fazla yeni ziyaretçi** aldı.

**Atıf kör noktası:** SimilarWeb verisinde tavsiye sonrası ziyaretlerin yalnız yaklaşık **%9'u** görünür yapay zekâ yönlendirme trafiği olarak geldi; en büyük pay marka aramasıyla, geri kalanı doğrudan ve diğer kanallarla geldi ve sıradan organik ziyaretçilerden ayırt edilemedi. Yapay zekâ tavsiyeleri gerçek ve ilgili alıcı gönderiyor, ama standart atıf yapay zekânın payını eksik gösteriyor. Ölçüm kurulumu: [yapay-zeka-atif.md](yapay-zeka-atif.md).

**Ölçüm üçlüsü** (hiçbir işaret tek başına yetmez; birlikte güvenilir bir okuma verir):

1. **Yapay zekâ istem takibi:** Hiç tıklama olmasa bile LLM cevaplarında anılıp anılmadığın ve tavsiye edilip edilmediğin (araçlar SKILL.md'deki izleme bölümünde). Yalnız sayıyı değil, anılmanın çerçevesini de izle: tavsiye, nötr, çekinceli, aleyhte.
2. **Beyana dayalı atıf:** "Bizi nereden duydunuz?" alanı, yolculuğu yapay zekâ sohbetinde başlayıp marka aramasıyla veya doğrudan gelen alıcıları yakalar. "ChatGPT / yapay zekâ asistanı" seçeneği ve "Ne yazmıştınız?" ek sorusu ekle; alıcılar sana izleyeceğin gerçek istemleri verir. ChatGPT yönlendirme UTM'leri eksik sayar ve AI Overview gelirini analitikte organikten ayıramazsın; bu alan çoğu zaman elindeki en net işarettir. Formda topladığın bu bilgi için KVKK aydınlatma kuralları geçerlidir (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`, hukuki tavsiye değildir).
3. **Satış görüşmesi kayıtları ve WhatsApp yazışmaları:** Alıcının kendi dili, kısa listeyi bir yapay zekâ sohbetinin şekillendirdiğini çoğu zaman form doldurulmadan çok önce ele verir.

**Marka arama hacmini** de vekil gösterge olarak izle: eşleşen bir kampanya olmadan süren artışlar giderek daha sık başka bir adla görünen yapay zekâ etkisidir.

---

## Uygulama

- **Köklü bir markayı denetlerken:** Alıcı rehberleri ve karşılaştırma içeriği yüksek kaldıraçlıdır; kapsamlı sürümü yayımla ve kategorinin değerlendirme ölçütlerini şekillendir. Türkiye'deki kitle için bu, rakip adı geçmeyen kategori seçim rehberi ve seçenek türleriyle kurulan anonim karşılaştırmadır.
- **Yeni bir markayı denetlerken:** Hedef müşteri profilinin (ICP) ihtiyaç duyduğu gerçekten yararlı rehberleri yayımla, ama beklentiyi doğru kur (kısa vadede tavsiye değil, kaynak gösterilme ve çerçeve) ve yatırımı yorumlara, topluluklara, analistlere ve kazanılmış medyaya kaydır. Türkiye'de "X alternatifi" sorularında rakiplerle birlikte anılmanın meşru yolu da budur: kazanılmış üçüncü taraf varlığı; ücretli yerleşimde "Reklam" ibaresi.
- **Raporlama:** Tek bir "yapay zekâ görünürlüğü" sayısı değil, merdiveni raporla: okunmak, kaynak gösterilmek, anılmak, tavsiye edilmek ve anılmanın çerçevesi. Artan kaynak gösterilme sayısı ile yerinde sayan tavsiye oranı, teşhis edilebilir belirli bir açıktır: web henüz içeriğini doğrulamıyor.
- **Risk kontrolü:** Kategorindeki çok şartlı sorularda modellerin senin aleyhine tavsiye verip vermediğine bak; veriyorsa gösterdikleri kaynakların izini sür.
