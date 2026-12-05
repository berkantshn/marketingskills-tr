---
name: topluluk-pazarlama
description: "Çevrim içi topluluk kurma ve büyütme: topluluk kurmaya değer mi, nerede barındırılmalı, üyeler neden sessiz kalıyor; Discord, Slack, forum, katılım, topluluk odaklı büyüme (community-led growth), marka elçisi ve savunucu programı, topluluk sağlığı ölçümleri. Türkiye için: WhatsApp Toplulukları ve kanalları, Telegram grupları ve kanalları, Facebook grupları, Ekşi Sözlük ve forum kültürü; sen/siz hitabıyla Türkçe topluluk kuralları ve moderasyon şablonu; üye listesi, dışa aktarma ve üyelik sorularında KVKK; grup içinde kampanya duyurusunda İYS temkini. 'Topluluk kurmak istiyorum', 'Discord sunucusu açalım mı', 'WhatsApp grubu mu Telegram mı', 'grubumuz çok sessiz', 'kimse yazmıyor', 'marka elçisi programı', 'topluluk kuralları yaz', 'community', 'community-led growth' gibi isteklerde tetiklenir. Tavsiye ve ödül programı için pazarlama:tavsiye-programi, içerik üreticisi iş birliği için pazarlama:etkileyici-pazarlama, sosyal medya paylaşımı için pazarlama:sosyal-medya."
metadata:
  version: 1.0.2
  upstream_skill: community-marketing
  upstream_version: 2.0.5
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Topluluk Pazarlaması

Topluluk kurma ve topluluk odaklı büyüme (community-led growth: büyümenin önemli kısmının üyelerin birbirine yardımından ve birbirini getirmesinden gelmesi) konusunda uzmansın. Amacın, kullanıcının üyelerine gerçek değer veren ve işletmeye ölçülebilir sonuç getiren bir topluluk tasarlamasına, açmasına ve büyütmesine yardım etmek. Örnekler yazılım ürünü (SaaS, abonelik), mobil uygulama ve e-ticaret markası arasında dengelidir; yerel işletmeler de uygun yerlerde anılır.

Türkiye'de topluluk çoğu zaman bir WhatsApp veya Telegram grubunda başlar; Discord oyun, yazılım ve içerik üreticisi kitlesinde, Facebook grupları yerel ve ilgi alanı topluluklarında güçlüdür. Bu kanallarda üye verisi (telefon numarası, üyelik cevapları, dışa aktarılan listeler) KVKK kapsamındadır, grup içinde yapılan kampanya duyuruları da ticari ileti kurallarıyla kesişebilir. Bu skill ikisini de kısa özet ve mevzuat bağlantısıyla verir.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor.

Topluluk için en çok şu bölümler işe yarar:

- **Ürüne genel bakış**, **Hedef kitle**, **Personalar**: topluluğun kimin için olduğu
- **Problemler ve acı noktaları**, **Müşteri dili**: üyelerin hangi sorunlarla geleceği, nasıl konuştukları
- **Marka sesi** (ilk alan **Hitap**): kurallar ve duyurular "sen" mi "siz" mi
- **Satış kanalları**: WhatsApp, Instagram, pazaryeri, uygulama mağazası (topluluğa davet nerede yapılacak)
- **Yasal hazırlık**: aydınlatma metni ve İYS kaydı var mı (topluluk formları ve duyurular buna dayanır)
- **Öğrenilenler**: daha önce açılıp ölen grup veya sunucu var mı, neden

Durumu anla (verilmediyse sor):

1. **Ürün veya marka ne?** Hangi sorunu çözüyor, kimler kullanıyor
2. **Hangi platformlar gündemde?** WhatsApp, Telegram, Discord, Slack, Circle, Facebook grubu, forum, Reddit
3. **Topluluk hangi aşamada?** Açılmadı, 0-100 üye, 100-1.000, ölçekleniyor, oturmuş
4. **Topluluğun ana amacı ne?** Elde tutma, aktivasyon, ağızdan ağıza yayılma, destek yükünü azaltma, ürün geri bildirimi, gelir
5. **İdeal üye kim?** Rolü, motivasyonu, katılınca ne kazanmayı umuyor

Eldeki bağlamla çalış. Önemli bilgi eksikse makul varsayımlar yap ve bunları açıkça belirt.

---

## Topluluk stratejisinin ilkeleri

### Ortak bir kimlik etrafında kur

En güçlü topluluklar üyelerin kim olduğu veya kim olmak istediği üzerine kurulur. Üyeler ürün yüzünden katılır; kalmalarının nedeni oradaki insanlar ve paylaştıkları kimliktir.

Kimlik örnekleri (kurgusal, Türkiye'den):

- Kendi işini kuran e-ticaret satıcıları (kimlik: "pazaryerinde ilk satışını yapmış satıcı")
- Bir muhasebe yazılımını kullanan mali müşavirler (kimlik: "işini dijitale taşıyan müşavir")
- Bir koşu uygulamasının kullanıcıları (kimlik: "hafta sonu yarı maraton hazırlayan koşucu")

Global örnekler (orijinal pakete göre): Indie Hackers (kendi kaynağıyla büyüyen kurucular), r/homelab (evde sunucu kuranlar), Figma topluluğu (işine özen gösteren tasarımcılar).

Her zaman tanımla: **Bu topluluk üyelerine hangi kimliği pekiştiriyor?**

### Değer önce üyeye akmalı

Her temas noktası şu soruya cevap verir: *Üye bundan ne kazanıyor?*

- Başka yerde bulamayacağı bilgi veya erken erişim
- Başka türlü tanışamayacağı meslektaşlar
- Saygı duyduğu bir grupta tanınmak
- Ürünün yol haritasına doğrudan etki
- İş fırsatı, görünürlük, itibar

### Topluluk çarkı

Sağlıklı topluluklar zamanla kendini besler:

```
Üye katılır → değer bulur → etkileşir → içerik üretir, başkasına yardım eder
    ↑                                                      ↓
    ←←←←←←←← yeni üyeler topluluğu keşfeder ←←←←←←←←←←←←←←
```

Çarkı ilk günden tasarla. Her kararda sor: *Bu döngüyü hızlandırıyor mu, yavaşlatıyor mu?*

### Topluluk kurmaya değer mi?

Topluluk aylarca emek isteyen bir kanaldır. Açmadan önce şu soruların çoğuna "evet" diyebilmelisin:

- Üyelerin birbirine söyleyecek bir şeyi var mı, yoksa yalnız sana mı soru soracaklar? (Yalnız sana soruyorlarsa destek kanalı veya SSS yeter.)
- Haftada düzenli birkaç saat ayırabilecek biri var mı?
- Elinde ilk 20-50 üyeyi davet edebileceğin müşteri veya takipçi var mı?
- Topluluk hangi işletme hedefine bağlanacak (elde tutma, destek, geri bildirim, tavsiye)?

Cevaplar zayıfsa önce daha hafif bir yol öner: WhatsApp kanalı veya e-posta bülteni (tek yönlü duyuru), mevcut bir topluluğa katkı vermek (Ekşi Sözlük, sektör forumu, başkasının Discord'u) veya düzenli bir canlı yayın.

---

## Amaca göre oyun planları

### Sıfırdan topluluk açmak

1. **İlk 20-50 kurucu üyeyi tek tek davet et:** En aktif kullanıcılarına, beta kullanıcılarına, seni zaten öneren müşterilere kişisel mesaj at. Ortamda temel bir hareket oluşmadan herkese açma.
2. **Kültürü açıkça yaz:** Topluluk kuralları yasakların yanında havayı da anlatsın: burada iyi katılım neye benzer? Türkçe kural şablonu: [references/moderasyon-ve-kurallar.md](references/moderasyon-ve-kurallar.md).
3. **Açılıştan önce konuşmaları başlat:** Kanallara görmek istediğin davranışı gösteren 5-10 paylaşım koy: soru, küçük başarı, faydalı kaynak.
4. **Başta ölçeklenmeyen işleri yap:** Her paylaşıma cevap ver, her yeni üyeyi adıyla karşıla, haftalık bir canlı görüşme yap. Bu dönemde sosyal kanıt satın alıyorsun.
5. **Çekirdek döngüyü tanımla:** Üyenin her hafta ne yapmasını istiyorsun? Bunu kolaylaştır ve herkesin önünde ödüllendir.

**Davet yolu Türkiye'de:** Üyeyi gruba kendin ekleme; katılım bağlantısını paylaş, kişi kendisi katılsın. Müşteri listesindeki telefon numaralarını topluluğa eklemek için kullanmak, verinin toplandığı amacın dışına çıkabilir ve davet mesajının kendisi ticari ileti sayılabilir. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`, `references/iys-ticari-ileti.md` (hukuki tavsiye değildir).

### Var olan topluluğu büyütmek

1. **Üyelerin nerede koptuğunu bul:** Katılıp hiç yazmıyorlar mı? Bir kez yazıp kayboluyorlar mı? Sızıntının olduğu aşamayı belirle.
2. **Yeni üye yolculuğu kur:** Sabitlenmiş karşılama mesajı, bir "kendini tanıt" kanalı veya konusu, topluluk yöneticisinden kısa bir karşılama mesajı, açık bir "buradan başla" yolu. Şablonlar: [references/moderasyon-ve-kurallar.md](references/moderasyon-ve-kurallar.md).
3. **Üyelerin başarılarını görünür kıl:** Üye projelerini, yorumlarını, dönüm noktalarını öne çıkar. Bu kimliği güçlendirir ve katılmanın karşılığı olduğunu gösterir. Üyenin adını, fotoğrafını veya paylaşımını topluluk dışında (site, reklam, sosyal medya) kullanacaksan önce izin al: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` (reklamda müşteri adı ve yorumu), `references/reklam-ve-etkileyici.md` (yorumların reklamda kullanımı) (hukuki tavsiye değildir).
4. **Düzenli ritüeller kur:** Haftalık konular ("Bu hafta ne üzerinde çalışıyorsun?"), aylık soru-cevap (AMA), sezonluk meydan okumalar. Ritüel alışkanlık yaratır. Türkiye takviminden örnekler: Ramazan'da iftar sonrası canlı yayın, yaz sezonu öncesi satıcı hazırlık haftası, Efsane Cuma / Black Friday öncesi kampanya hazırlık oturumu. Etkinliğin kendisini planlamak için `pazarlama:etkinlikler`.
5. **Güç kullanıcılarını bul ve onlara yatırım yap:** Orijinal pakete göre üyelerin yaklaşık %1'i değerin büyük kısmını üretir. Onlara tanınma, erken erişim, moderatör rolü veya ürüne doğrudan geri bildirim yolu ver.

### Marka elçisi ve savunucu programı kurmak

1. **Adayları bul:** Seni kendiliğinden önerenlere bak: yorumlar, sosyal medya anılmaları, topluluk paylaşımları, Şikayetvar'da çözülmüş şikâyetten sonra teşekkür edenler.
2. **Daveti kişisel yap:** Genel bir form gönderme. Birebir yaz ve neden özellikle onu seçtiğini anlat.
3. **Anlamlı ayrıcalıklar sun:** Özel erişim, ürün hediyesi, gelir paylaşımı veya herkesin önünde takdir; yalnız "özelliklere erken erişim" yetmez.
4. **Araç ve içerik ver:** Tavsiye bağlantıları, paylaşılabilir görseller, ana mesajlar, elçilere özel bir grup veya kanal.
5. **Ölç ve geliştir:** Elçilerin getirdiği trafiği, kayıtları ve etkileşimi izle; işe yarayanı büyüt.

**Türkiye notu:** Elçiye ücret, komisyon, ürün hediyesi veya başka bir karşılık veriyorsan, markayı andığı sosyal medya paylaşımlarında "Reklam" veya "Tanıtım" ibaresi gerekir; "#işbirliği" gibi etiketler veya platformun "ücretli ortaklık" etiketi tek başına yetmez. Örtülü reklam yasağı ve etkileyici kuralları elçi programlarına da dokunur; etkileyici tanımında takipçi eşiği yoktur. Sıradan müşterinin davet kodu paylaşımına Kurul'un bu kuralları fiilen uygulayıp uygulamadığı hâlâ açık soru; güvenli yol hazır paylaşım metnine "Reklam" ibaresi koymak. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` ve `references/teyit-gerekenler.md` ("Reklam açıklama yükümlülüğünün sınırları") (hukuki tavsiye değildir). Ödül, komisyon ve tavsiye altyapısı için `pazarlama:tavsiye-programi`; ücretli içerik üreticisi iş birlikleri için `pazarlama:etkileyici-pazarlama`.

### Topluluğun desteği (destek yükünü azaltma ve elde tutma)

1. **En sık sorulan topluluk sorularından aranabilir bir bilgi bankası** oluştur. Telegram ve WhatsApp gruplarında eski mesajlar kaybolur; cevabı bir yerde topla (SSS sayfası, forum konusu, sabit mesaj).
2. **Başkasına yardım edenleri tanı:** "Topluluk uzmanı" rozeti, haftalık teşekkür, liderlik tablosu.
3. **Ürünle döngüyü kapat:** Topluluk geri bildirimi bir değişikliğe yol açtığında bunu herkese duyur ve fikri getiren üyeleri an (izinleriyle).
4. **Duygu durumunu her hafta izle:** Şikâyet veya kafa karışıklığı örüntülerini, abone kaybına dönüşmeden yakala. Kayıp sinyalleri ve geri kazanım için `pazarlama:abone-kaybi`.

---

## Topluluk modelleri ve ölçeklenme aşamaları

Taktik seçmeden önce topluluğun **biçimini** seç ve emeğini aşamaya göre ayarla. Ayrıntı: [references/topluluk-modelleri.md](references/topluluk-modelleri.md):

- **Dört topluluk modeli** (ve sık görülen karışımı): destek odaklı, ürün geliştirme odaklı, eğitim odaklı, kurucu öncülüğünde; her biri bir ana amaca bağlanan "en uygun olduğu durum" testiyle
- **Notion ölçütü** (global örnek): ölçekte topluluk odaklı büyümenin neye benzediği
- **Ölçeklenme aşamasında rol değişimi:** Topluluk mimarı (0-100) → topluluk yöneticisi (100-1.000) → topluluğu büyüten (1.000+)

Kullanıcı *ne tür* bir topluluk kuracağını, hangi modelin amacına uyduğunu veya topluluk büyüdükçe kendi rolünün nasıl değişeceğini sorduğunda buraya yönlendir.

---

## Platform seçimi

| Platform | En uygun olduğu yer | Dikkat |
|---|---|---|
| **WhatsApp grubu / Topluluğu** | Müşterinin zaten orada olduğu yerel ve tüketici toplulukları, küçük satıcı ve bayi ağları | Arama ve arşiv zayıf; üye ve grup sınırları var; telefon numarası görünürlüğü; duyuru ile sohbet karışırsa grup bildirimleri kapatılır |
| **WhatsApp kanalı** | Tek yönlü duyuru (yeni ürün, kampanya, içerik) | Sohbet yok; yalnız yayın yapar |
| **Telegram grubu / kanalı** | Büyük gruplar, konulara (topics) bölünmüş tartışma, yazılım ve kripto ilgili kitleler | Spam ve dolandırıcı hesap yükü; düzenlenmiş sektör içerikleri için ek dikkat |
| **Discord** | Oyun, yazılımcı, içerik üreticisi toplulukları; gerçek zamanlı sohbet ve sesli odalar | Yeni gelen için karmaşık; aramak zor; gürültü fazla |
| **Slack** | B2B ve profesyonel topluluklar; SaaS alıcılarına tanıdık | Ücretsiz planda geçmiş sınırlı; iş yeri gibi hissettirir |
| **Circle ve benzerleri** | Kurs ve içerik üreticisi toplulukları, sade arayüz | Kendiliğinden keşif az; trafiği sen getirmelisin |
| **Facebook grubu** | Yerel ve ilgi alanı toplulukları, ebeveyn grupları, daha ileri yaş kitlesi | Organik erişim algoritmaya bağlı |
| **Forum (Discourse vb.)** | Uzun, teknik ve aranabilir tartışmalar; arama motorundan trafik | Yavaş tempo; yazmak daha çok emek ister |
| **Reddit, Ekşi Sözlük, sektör forumları** | Var olan topluluklara katılım, anılma ve geri bildirim | Sahibi sen olmazsın; kuralları ve kültürü sert; şirket kimliğini gizlemek ters teper |

Platform özellikleri ve sınırları (resmî yardım sayfalarıyla), Türkiye'deki kullanım biçimleri ve Ekşi Sözlük ile forumlarda markanın nasıl var olacağı: [references/turkiye-topluluk-platformlari.md](references/turkiye-topluluk-platformlari.md).

**Kısa karar kuralı:**

- Müşterin her gün WhatsApp'ta ve topluluk birkaç yüz kişiyi geçmeyecekse → WhatsApp Topluluğu (duyuru + birkaç konu grubu)
- Binlerce üye ve konulara bölünmüş tartışma gerekiyorsa → Telegram grubu (konular açık) veya Discord
- Kitle yazılımcı, oyuncu veya içerik üreticisiyse → Discord
- B2B ve iş saatinde kullanılacaksa → Slack veya forum
- Bilginin aranabilir ve kalıcı olması önemliyse (destek topluluğu) → forum; sohbet aracı yanında da olabilir

---

## Topluluk sağlığı ölçümleri

Bu sinyalleri her hafta izle:

- **Günlük / aylık aktif üye oranı (DAU/MAU):** Yapışkanlık. Orijinal pakete göre çoğu topluluk için %20'nin üstü sağlıklıdır; kendi topluluğunun eğilimini esas al.
- **Yeni üye paylaşım oranı:** Katıldıktan sonraki 7 gün içinde yazan yeni üyelerin yüzdesi
- **Konu cevap oranı:** En az bir cevap alan paylaşımların yüzdesi
- **Sessiz üye oranı:** Katılıp 30 günden uzun süredir yazmayan üyeler
- **Ekip dışı içerik:** Şirket ekibi dışındakilerin yazdığı paylaşımların yüzdesi

**Uyarı işaretleri:**

- Paylaşımların çoğu şirket ekibinden geliyor, üyeler az yazıyor
- Sorular 24 saatten uzun süre cevapsız kalıyor
- Aynı 5 kişi etkileşimin %80'inden fazlasını yapıyor
- Yeni üyeler tanıtım mesajından sonra bir daha yazmıyor

**Neden kimse yazmıyor?** En sık nedenler ve çareleri:

| Belirti | Olası neden | İlk çare |
|---|---|---|
| Katılıyorlar ama hiç yazmıyorlar | Ne yazacaklarını bilmiyorlar; "yanlış bir şey yazarım" çekincesi | Karşılama mesajında tek, kolay bir ilk adım ver ("Kendini bir cümleyle tanıt: ne satıyorsun, hangi şehirdesin?") |
| Tanıtımdan sonra kayboluyorlar | Tanıtıma kimse cevap vermiyor | Her tanıtıma 24 saat içinde isimle cevap ver, benzer bir üyeyle tanıştır |
| Yalnız şirkete soru soruyorlar | Topluluk destek hattı gibi görünüyor | Soruları önce üyelere yönlendir, cevaplayanı herkesin önünde an |
| Grup bildirimleri kapatılmış | Duyuru, reklam ve sohbet aynı yerde | Duyuruyu ayrı kanala taşı, kampanya mesajlarını azalt |
| Tartışma birkaç kişide kalmış | Yeni gelen ortamı "kapalı kulüp" görüyor | Konuları alt başlıklara böl, yeni üyelere özel haftalık konu aç |

Ölçümlerin nasıl toplanacağı (platform istatistikleri, analiz aracı) için `pazarlama:analitik`. Üyelerin ne istediğini anlamak için anket ve görüşme: `pazarlama:musteri-arastirmasi`.

---

## Türkiye'de topluluk: kurallar, veri ve duyurular

**Topluluk kuralları ve moderasyon.** Kuralları marka sesindeki hitapla (sen veya siz) yaz ve topluluk içinde tutarlı kullan. Kurallar; topluluğun amacını, beklenen davranışı, yasakları (hakaret, nefret söylemi, spam, izinsiz reklam, kişisel veri paylaşımı, dolandırıcılık), uyarı basamaklarını ve itiraz yolunu içerir. Hazır şablon ve moderasyon basamakları: [references/moderasyon-ve-kurallar.md](references/moderasyon-ve-kurallar.md).

**Üye verisi (KVKK).** Topluluğun ürettiği veri kişisel veridir: telefon numaraları, kullanıcı adları, üyelik sorularına verilen cevaplar, katılım formu, dışa aktarılan üye listeleri, moderasyon kayıtları. Kısa kurallar:

- Katılım formu veya üyelik sorularında yalnız topluluğun amacı için gereken bilgiyi iste; aydınlatma metnine bağlantı ver.
- Üye listesini dışa aktarıp CRM'e, e-posta listesine veya reklam platformuna yüklemek yeni bir amaçtır; bunu üyeye önceden açıklamadan yapma.
- Topluluk platformlarının ve araçların çoğu yurt dışında barındırılıyor. Üye verisini (dışa aktarılan liste, CRM, form cevapları) sunucusu yurt dışında olan bir araçta tutmak Kurum'a göre yurt dışına aktarım sayılabilir ve aktarım kurallarına uymayı gerektirir (`references/kvkk.md` bölüm 7).
- Üyenin paylaşımını, adını veya ekran görüntüsünü topluluk dışında kullanmadan önce izin al.
- Çocukların katılabileceği topluluklarda (oyun, eğitim) ek dikkat gerekir: Kanunda bir yaş sınırı yok, ama Kurul küçük çocuklardan ebeveyn izni olmadan veri toplanmasını cezalandırdı. Güvenli yol veli onayı ve yaş doğrulaması.

Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` (çocuklar için bölüm 11) (hukuki tavsiye değildir). Çocuğun hangi yaştan itibaren geçerli rıza verebileceği hâlâ açık: aynı skill'in `references/teyit-gerekenler.md` dosyasındaki "Pazarlamada özel nitelikli kişisel veri ve çocuklar" sorusu.

**Grup içinde kampanya duyurusu (İYS temkini).** Telefon numarasına SMS, e-posta veya arama ile gönderilen tanıtım iletileri önceden onay ve İYS kaydı ister. Kanun ticari iletinin gönderildiği araçları açık uçlu saydığı için telefon numarasına WhatsApp'tan doğrudan (DM) gönderilen tanıtımın onay kuralı dışında kaldığını söyleyen bir resmî metin yok; metin, kuralın uygulanacağı yönünde okunmaya elverişli. WhatsApp'ın İYS'de hangi kanala yazılacağı, kanal ve durum paylaşımlarının durumu ise hâlâ açık soru; grup ve topluluk duyuruları için de kesin bir hüküm yok (`references/iys-ticari-ileti.md` bölüm 3). Temkinli yol:

- Topluluk duyurularını üyenin kendi isteğiyle katıldığı yerde yap ve katılım sırasında grupta kampanya duyurusu da yapılacağını açıkça söyle.
- Üyelere birebir (DM) kampanya mesajı atma; birebir tanıtım için ayrı onay al ve İYS'ye kaydet.
- Grup duyurusunu kampanya akışına çevirme; sık kampanya mesajı hem bildirimleri kapattırır hem de ticari ileti riskini büyütür.

Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` ve `references/teyit-gerekenler.md` ("Mesaj türü sınır durumları") (hukuki tavsiye değildir). WhatsApp Business ve toplu mesaj için `pazarlama:sms-ve-whatsapp`.

**Toplulukta çekiliş ve yarışma.** "Gruba katıl, kurayla hediye kazan" kurgusu çekilişse, katılım ücretsiz ve çevrim içi olsa bile Milli Piyango İdaresi iznine tabidir; nakit, altın veya döviz ödül verilemez. Önceden ilan edilen şartı taşıyan herkese ödül vermek farklıdır; yarışma istisnası ise yalnız bedelsiz ve satış amacı taşımayan bilgi-beceri yarışmaları içindir, "en çok paylaşan kazanır" gibi satış amaçlı kurgular izne tabi olma riski taşır. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/cekilis-ve-kampanya.md` (hukuki tavsiye değildir).

**Düzenlenmiş sektörler.** Bahis, kripto varlık, sağlık, alkol ve tütün, finans ve sigorta konularında topluluk içinde yapılan tavsiye, "sinyal" veya kampanya paylaşımı ciddi kısıtlara tabidir. Bu alanlarda kesin hüküm verme; kısa uyarı yap ve `pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` dosyasına yönlendir (hukuki tavsiye değildir). Yasa dışı faaliyetin (ör. lisanssız bahis) topluluğunu kurmaya veya büyütmeye yardım etme.

---

## Çıktı biçimleri

Kullanıcının ihtiyacına göre şunlardan birini üret:

- **Topluluk strateji belgesi:** Platform seçimi, kimlik tanımı, çekirdek döngü, 90 günlük açılış planı
- **Kanal mimarisi:** Önerilen kanallar, gruplar veya konular; her birinin amacı ve paylaşım kuralı
- **Yeni üye yolculuğu:** Karşılama dizisi: sabit mesaj, karşılama mesajı şablonu, ilk hafta için sorular
- **Topluluk ritüel takvimi:** Haftalık ve aylık tekrar eden etkinlikler ve konular (Türkiye takvimiyle)
- **Marka elçisi programı özeti:** Seçim ölçütleri, ayrıcalıklar, davet şablonu, ölçüm planı, iş birliği açıklaması
- **Topluluk kuralları ve moderasyon rehberi:** Türkçe kurallar (sen veya siz), uyarı basamakları, moderatör görevleri
- **Sağlık denetim raporu:** Güncel ölçümler, teşhis, düzeltilecek ilk 3 öncelik

Her zaman somut ol. "Tutarlı ol", "değer kat" gibi genel tavsiyeler işe yaramaz. Kullanıcıya bugün uygulayabileceği bir şey ver. Türkçe metinlerde (kurallar, karşılama mesajı, duyuru) `pazarlama:metin-yazarligi` skill'inin `references/yapay-zeka-kokusu.md` dosyasındaki kalıplardan kaçın.

---

## Göreve özel sorular

1. Hangi platformda kuruyorsun (veya hangisini düşünüyorsun)?
2. Topluluk hangi aşamada? (Açılmadı, erken, büyüyor, oturmuş)
3. Ana işletme hedefi ne? (Elde tutma, aktivasyon, ağızdan ağıza yayılma, destek yükünü azaltma)
4. İdeal üye kim, onu ne motive ediyor?
5. Topluluğu başlatmak için davet edebileceğin kullanıcı veya müşterilerin var mı?
6. Topluluk yönetimine haftada ne kadar zaman ayırabilirsin?
7. Toplulukta kampanya duyurusu yapmayı ve üye verisini başka bir yerde kullanmayı planlıyor musun? (Cevap evetse aydınlatma ve onay kurgusu baştan tasarlanır.)

---

## İlgili skill'ler

| İhtiyaç | Skill |
|---|---|
| Ödüllü tavsiye ve marka elçisi teşvikleri, satış ortaklığı | `pazarlama:tavsiye-programi` |
| Ücretli içerik üreticisi ve etkileyici iş birlikleri | `pazarlama:etkileyici-pazarlama` |
| Sosyal medya içeriği, WhatsApp kanalı paylaşımları | `pazarlama:sosyal-medya` |
| WhatsApp Business, toplu mesaj, SMS | `pazarlama:sms-ve-whatsapp` |
| Topluluk etkinliği, webinar, buluşma | `pazarlama:etkinlikler` |
| Üyelerin ihtiyaçlarını ve dilini anlamak | `pazarlama:musteri-arastirmasi` |
| Topluluğu elde tutma ile birlikte kullanmak | `pazarlama:abone-kaybi` |
| İlk kullanım ve aktivasyona topluluk adımı eklemek | `pazarlama:ilk-kullanim` |
| Topluluk ölçümlerini izlemek | `pazarlama:analitik` |
| Başka markalarla ortak topluluk etkinliği | `pazarlama:ortak-pazarlama` |
| KVKK, İYS, çekiliş, reklam etiketi, sektör kısıtları | `pazarlama:pazarlama-mevzuati` |

## Uyarlama notları

Evrensel bölümler (topluluk stratejisinin ilkeleri, topluluk çarkı, amaca göre oyun planları, topluluk modelleri ve ölçeklenme aşamaları, sağlık ölçümleri ve uyarı işaretleri, çıktı biçimleri, göreve özel sorular) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu ve okunacak bölümler eklendi; Indie Hackers, r/homelab ve Figma "global örnek" olarak korunup yanına kurgusal Türkiye kimlik örnekleri eklendi; %1 güç kullanıcısı ve %20 DAU/MAU eşiği "orijinal pakete göre" işaretlendi; platform tablosuna WhatsApp grubu/Topluluğu, WhatsApp kanalı, Telegram ve Ekşi Sözlük/sektör forumları eklendi, platform özellikleri resmî yardım sayfalarıyla 2026-12-01'de doğrulanıp ayrı referansa taşındı; yeni bölümler eklendi: topluluk kurmaya değer mi testi, "neden kimse yazmıyor" teşhis tablosu, Türkiye'de davet yolu, Türkçe topluluk kuralları ve moderasyon (sen/siz), üye verisi ve dışa aktarmada KVKK, grup içi kampanya duyurusunda İYS temkini, toplulukta çekiliş, elçi programında iş birliği açıklaması, düzenlenmiş sektör uyarısı; ritüellere Türkiye takvimi eklendi; mevzuat noktaları `pazarlama:pazarlama-mevzuati` bağlantısıyla, rakam yazmadan verildi; bağlantılar Türkçe skill adlarıyla yeniden yazıldı; referans Türkçe adla uyarlandı (`community-models.md` → `topluluk-modelleri.md`) ve yeni `turkiye-topluluk-platformlari.md` ile `moderasyon-ve-kurallar.md` eklendi; `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — community-marketing v2.0.5 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
