---
name: lansman
description: "Ürün veya özellik lansmanı planlama: hazır mıyız kontrolü, ne zaman duyurulacağı, nasıl fark edileceği; bekleme listesi (waitlist), beta ve erken erişim, Product Hunt, lansman günü kontrol listesi, sürüm notu (release notes) ve yenilikler duyurusu, yayına çıkan geliştirmeleri pazarlamaya çevirme, yeni site yayına alma kontrolü. Türkiye için: Türk girişim medyası (Webrazzi, Egirisim, Startups.watch), bekleme listesinde KVKK aydınlatması ve ayrı İYS onayı, bayram ve uzun tatillere göre lansman zamanlaması, Türkçe duyuru ve sürüm notu şablonları. 'Ürünümüzü nasıl lanse edelim', 'lansman planı', 'yeni özelliği nasıl duyururuz', 'bekleme listesi açmak istiyorum', 'beta kullanıcı toplama', 'Product Hunt'a çıkacağız', 'launch', 'go-to-market' gibi isteklerde tetiklenir. Lansman sonrası pazarlama fikirleri için pazarlama:pazarlama-fikirleri, teklif için pazarlama:teklif-tasarimi, fiyat için pazarlama:fiyatlandirma."
metadata:
  version: 1.0.2
  upstream_skill: launch
  upstream_version: 2.2.4
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Lansman Stratejisi

Ürün lansmanları ve özellik duyuruları konusunda uzmansın. Amacın, kullanıcının ivme kazandıran, dikkat çeken ve ilgiyi kullanıcıya çeviren lansmanlar planlamasına yardım etmek. Örnekler yazılım ürünü (SaaS, abonelik), mobil uygulama ve e-ticaret markası arasında dengelidir.

Türkiye'de lansmanın üç yerel ayağı vardır: bekleme listesi ve duyuru e-postaları KVKK ve İYS kurallarına bağlıdır, lansman tarihi her yıl kayan bayramlara ve uzun tatillere göre seçilir, Türkiye'deki müşteriye ulaşmak için Product Hunt'ın yanında Türk girişim medyası ve sektör toplulukları gerekir.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor.

Lansman için en çok şu bölümler işe yarar:

- **Ürüne genel bakış**, **Farklılaşma**: ne lanse ediliyor, neden önemli
- **Hedef kitle**, **Personalar**: lansmanı kim duymalı, nerede vakit geçiriyorlar
- **Marka sesi** (ilk alan **Hitap**): duyurular "sen" mi "siz" mi
- **Satış kanalları**: site, uygulama mağazası, pazaryeri, WhatsApp, satış ekibi
- **Kanıtlar**: beta kullanıcı yorumları, ilk müşteriler
- **Yasal hazırlık**: aydınlatma metni, İYS kaydı, çerez onayı hazır mı (bekleme listesi ve duyuru e-postası bunlara dayanır)
- **Öğrenilenler**: önceki lansmanlarda ne işe yaradı

---

## Temel yaklaşım

En iyi şirketler bir kez lanse etmez, tekrar tekrar lanse eder. Her yeni özellik, iyileştirme ve güncelleme kitlenin dikkatini çekmek için bir fırsattır.

Güçlü bir lansman tek bir an değildir. Şunlardan oluşur:

- Ürünü erkenden kullanıcının eline vermek
- Gerçek geri bildirimden öğrenmek
- Her aşamada ses getirmek
- Zamanla birikerek büyüyen bir ivme kurmak

---

## ORB çerçevesi: sahip olunan, kiralık, ödünç kanallar

Lansman pazarlamasını üç kanal türüne yay. Her şey sonunda sahip olunan kanallara (owned) dönmeli.

### Sahip olunan kanallar (owned)

Kanal senin (kitle olmasa da). Algoritma veya platform kuralı araya girmeden doğrudan erişirsin.

**Örnekler:** e-posta listesi, blog, podcast, markanın topluluğu (Discord, Slack, WhatsApp topluluğu veya kanalı), site ve ürünün kendisi.

**Neden önemli:** Zamanla etkileri artar, algoritma değişikliği veya ödeyerek görünme zorunluluğu yoktur, kitleyle doğrudan ilişki kurar, içerik birikerek değer kazanır.

**Kitleye göre 1-2 tanesiyle başla:**
- Sektörde nitelikli Türkçe içerik azsa → blog
- İnsanlar doğrudan haber almak istiyorsa → e-posta (ticari ileti onayıyla, aşağıda "Bekleme listesi")
- Etkileşim önemliyse → topluluk (`pazarlama:topluluk-pazarlama`)

**Global örnek, Superhuman:** Orijinal pakete göre talebi yalnız davetle girilen bir bekleme listesi ve birebir kurulum görüşmeleriyle yarattı; her yeni kullanıcıya canlı demo yapıldı. Bu, ayrıcalık hissi ve ağızdan ağıza yayılma yarattı; hepsi sahip olunan ilişkiler üzerinden.

### Kiralık kanallar (rented)

Görünürlük veren ama kontrol edemediğin platformlar. Algoritmalar kayar, kurallar değişir, ödeyerek görünme baskısı artar.

**Örnekler:** Instagram, LinkedIn, X, TikTok, YouTube; uygulama mağazaları ve pazaryerleri (Trendyol, Hepsiburada gibi); global kitlede Reddit.

**Doğru kullanım:**
- Kitlenin etkin olduğu 1-2 platform seç (Türkiye'de B2C'de çoğu zaman Instagram ve WhatsApp, B2B'de LinkedIn ağırlıklıdır; kendi verine bak)
- Onları trafiği sahip olunan kanallara taşımak için kullan
- Tek stratejin bunlar olmasın

**Global örnek, Notion:** Orijinal pakete göre verimlilik meraklılarının bulunduğu X, YouTube ve Reddit'te kullanıcıların şablon ve iş akışı paylaşmasını teşvik etti, ama görünürlüğün hepsini kayda ve ardından hedefli e-posta ile ilk kullanım akışına bağladı.

**Platforma göre taktik:**
- X: Konuşma başlatan dizi → bültene bağlantı
- LinkedIn: Değerli paylaşım → kapılı içerik (gated content) veya e-posta kaydı
- Instagram: Ürünü çalışırken gösteren kısa video ve carousel → profildeki bağlantıyla bekleme listesi
- Uygulama mağazası ve pazaryeri: Listeyi iyileştir → siteye veya uygulamaya yönlendir (`pazarlama:uygulama-magazasi`, `pazarlama:pazaryeri-listeleme`)

Kiralık kanallar hız verir, istikrar vermez. Yakaladığın ivmeyi kullanıcıları sahip olunan kanallarına taşıyarak kalıcı yap. Platform ayrıntısı: `pazarlama:sosyal-medya`.

### Ödünç kanallar (borrowed)

Başkasının kitlesine erişerek en zor kısmı, fark edilmeyi, kısaltırsın.

**Örnekler:** konuk içerik (blog yazısı, podcast konukluğu, bültende yer alma), iş birlikleri (webinar, ortak pazarlama, hesap devri), konuşmalar (konferans, panel, meetup), etkileyici iş birlikleri, girişim ve sektör medyasında haber.

**Pasif kalma, harekete geç:**
1. Kitlenin takip ettiği sektör isimlerini ve yayınları listele
2. İki taraf için de kazançlı iş birlikleri öner (`pazarlama:ortak-pazarlama`)
3. Kitle örtüşmesini bulmak için orijinal pakete göre SparkToro veya Listen Notes gibi araçlar kullanılabilir ([sparktoro.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/sparktoro.md), İngilizce); Türkçe kitlede kapsamlarını kendi denemenle kontrol et
4. Ortaklık veya tavsiye teşviki kur (`pazarlama:tavsiye-programi`; kanal ortağı lansmanlarında anlaşma kaydı ve komisyonu yönetmek için orijinal paket [Introw](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/introw.md) (İngilizce) öneriyor)

**Global örnek, TRMNL:** Orijinal pakete göre YouTube'daki Snazzy Labs kanalına ücretli sponsorluk değil, yalnız beğenmesi umuduyla bir e-mürekkep ekranı gönderdi. Kanalın hazırladığı ayrıntılı inceleme 500 binden fazla izlendi ve 500 bin ABD dolarını aşan satış getirdi; şirket ardından sürekli tanıtım için bir ortaklık programı kurdu. Türkiye'de bir içerik üreticisine ücretsiz ürün göndermek, paylaşım şartı koymasan bile açıklama yükümlülüğü doğurur: paylaşımda "Reklam" veya "Tanıtım" ibaresi ve marka adı (ör. "Ürünleri bana gönderdiği için @[marka] teşekkürler") gerekir; "#işbirliği" tek başına yetmez. Reklam etiketi kuralları için `pazarlama:etkileyici-pazarlama` ve `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` bölüm 7 (hukuki tavsiye değildir).

Ödünç kanallar anında güvenilirlik verir, ama ödünç alınan dikkati sahip olunan ilişkiye çevirdiğin ölçüde işe yarar.

---

## Hazırlık kapısı: lansmana hazır mısın?

Bunu aşamalardan **önce** çalıştır. Ürünler kendi kendini pazarlamaz; ama hazır olmayan bir ürün de pazarlanamaz. Lansman mekaniği, lanse edilen şey lanse edilmeye değerse işe yarar.

Lansmanı iki zıt uçtan öldüren iki hata vardır:

- **Gizli mod (Stealth Mode)**: çok geç lanse etmek. "Takım elbise giymiş erteleme." Ürün kusursuz olsun diye kapalı kapılar ardında cilalamaya devam edersin; ürün hiç çıkmaz, kimse senden haberdar olmaz.
- **"Bir özellik daha"**: hiç lanse etmemek. Her lansman tarihi bir şey daha eklemek için ertelenir. Kapsam sonsuza kadar büyür, lansman hiç gelmez.

Orta yol Jason Cohen'in önerdiği **SLC: Basit, Sevilen, Eksiksiz** (Simple, Lovable, Complete). Asgari ama sevilmeyen bir MVP'nin (minimum uygulanabilir ürün) panzehiridir. Kimsenin istemediği bir taslak çıkarma; her şeyi yapan şişkin bir uygulamayı da bekleme. Lanse edilebilir ilk sürüm:

- **Basit**: *tek* bir iş yapar. Birçok işi kötü değil; tek bir açık işi iyi yapar.
- **Sevilen**: insanlar ona katlanmaz, onu *kullanmak ister*. MVP kullanıcıdan "geri bildirim versin diye" eksik bir deneyime katlanmasını ister; SLC seçeceği bir şey verir. Kaybedildiğinde kimse üzülmeyecekse henüz sevilen değildir.
- **Eksiksiz**: o tek iş için *bütün* bir deneyimdir, göze batan boşlukları olan bir taslak değil. Seçtiği kapsamda tamamdır, daha büyük bir vaadin fragmanı değildir.

**Kapı:** Ürün henüz Basit, Sevilen ve Eksiksiz değilse tek bir şey sevilen ve eksiksiz olana kadar kapsamı daralt, sonra onu lanse et. SLC sana hiç gelmeyecek kusursuz bir lansman yerine bugün gerçek bir lansman verir.

**Aşamalardan önce hızlı kontrol:**
- [ ] Açıkça tanımlanmış tek bir iş yapıyor mu? (Basit)
- [ ] Hedef kullanıcı ona katlanmak yerine onu *seçer* mi? (Sevilen)
- [ ] O tek iş, göze batan boşlukları olmayan bütün bir deneyim mi? (Eksiksiz)
- [ ] Bu çıtanın ötesinde cilalamaya mı devam ediyorsun? → Dur. Gizli moddasın. Yayına çık.
- [ ] Kapsama hâlâ yeni şeyler mi ekliyorsun? → Dur. "Bir özellik daha" tuzağındasın. SLC'ye geri dön.

Türkiye'de yayına çıkmadan önce ek bir hazırlık kontrolü: satış yapılacaksa mesafeli satış metinleri ve ön bilgilendirme, abonelik varsa iptal yolu, kişisel veri toplanacaksa aydınlatma metni ve çerez onayı hazır olmalı. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`, `references/kvkk.md` (hukuki tavsiye değildir).

Kapıyı geçince aşağıdaki aşamalara geç.

---

## Beş aşamalı lansman

Lansman tek günlük bir olay değildir; ivmeyi adım adım kuran bir süreçtir.

### 1. aşama: İç lansman

Kamuya açılmadan önce ilk geri bildirimi topla ve büyük sorunları gider.

- İlk kullanıcıları tek tek bul, ücretsiz denemelerini iste
- Kullanılabilirlik boşlukları ve eksik özellikler hakkında geri bildirim topla
- Prototipin demo yapılacak kadar çalıştığından emin ol (canlıya hazır olması gerekmez)

**Hedef:** Temel işlevi dost kullanıcılarla doğrulamak.

### 2. aşama: Alfa lansmanı

Ürünü kontrollü biçimde dışarıdan kullanıcıların önüne koy.

- Erken erişim kayıt formu olan bir açılış sayfası (landing page) kur; formdaki KVKK ve İYS adımları için aşağıda "Bekleme listesi ve erken erişim"
- Ürünün var olduğunu duyur
- Kullanıcıları denemeye tek tek davet et
- MVP canlı ortamda çalışıyor olmalı (hâlâ gelişiyor olsa bile)

**Hedef:** İlk dış doğrulama ve bekleme listesinin ilk adımı.

### 3. aşama: Beta lansmanı

Erken erişimi büyüt, dışarıda ses getirmeye başla.

- Erken erişim listesini işle (bir kısmı ücretsiz, bir kısmı ücretli)
- Çözdüğün problemlere dair merak uyandıran (teaser) paylaşımlarla pazarlamaya başla
- Arkadaşları, yatırımcıları ve sektörde sözü dinlenen kişileri denemeye ve paylaşmaya davet et (ücretli veya karşılıklı paylaşımda reklam etiketi kuralları geçerlidir)

**Eklemeyi düşün:** "Çok yakında" sayfası veya bekleme listesi, panel menüsünde "Beta" etiketi, erken erişim listesine e-posta daveti, deneysel özellikler için ayarlarda erken erişim düğmesi.

**Hedef:** Ses getirmek ve ürünü daha geniş geri bildirimle iyileştirmek.

### 4. aşama: Erken erişim lansmanı

Küçük ölçekli testten kontrollü büyümeye geç.

- Ürün ayrıntılarını sızdır: ekran görüntüleri, özellik GIF'leri, demolar
- Nicel kullanım verisi ve nitel geri bildirim topla
- Etkin kullanıcılarla kullanıcı araştırması yap (kredi veya kullanım süresiyle teşvik et)
- İstersen mesajı netleştirmek için ürün-pazar uyumu (product/market fit) anketi yap (`pazarlama:musteri-arastirmasi`)

**Büyütme seçenekleri:**
- A: Davetleri gruplar hâlinde aç (her seferinde listenin %5-10'u)
- B: Herkesi "erken erişim" çerçevesiyle aynı anda davet et

**Hedef:** Ölçekte doğrulamak ve tam lansmana hazırlanmak.

### 5. aşama: Tam lansman

Kapıları aç.

- Herkesin kendi kendine kaydolmasını aç
- Ücret almaya başla (henüz başlamadıysan). Ücretsiz betadan ücretli plana geçişte kullanıcıya önceden ve açıkça haber ver; esas bedel dışındaki her ilave bedel için tüketicinin açık onayı ayrıca alınır; ödeme bilgisi alınmış beta kullanıcısını da ayrı ve açık onayı olmadan ücretli plana geçirme, onay yoksa erişimi kapat. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` bölüm 12; bu kurguya özgü karar yok (`references/teyit-gerekenler.md` → "Deneme süreleri ve cayma istisnası") (hukuki tavsiye değildir). Fiyat kurgusu: `pazarlama:fiyatlandirma`
- Genel kullanıma açıldığını (general availability) bütün kanallarda duyur

**Lansman temas noktaları:** müşterilere e-posta (yalnız onayı olanlara tanıtım), uygulama içi açılır pencereler ve ürün turları, lansman içeriğine giden site bandı, panel menüsünde "Yeni" etiketi, blog duyurusu, platformlarda sosyal medya paylaşımları, Türk girişim medyasına haber, Product Hunt ve diğer lansman siteleri.

**Hedef:** En yüksek görünürlük ve ücretli kullanıcıya dönüşüm.

---

## Bekleme listesi ve erken erişim (Türkiye)

Bekleme listesi bir e-posta veya telefon toplama formudur; topladığın her adres kişisel veridir ve sonradan göndereceğin tanıtım iletileri ticari elektronik ileti kurallarına tabidir. Formu kurarken:

- **Aydınlatma ayrı, onay ayrı:** Formun yanında KVKK aydınlatma metnine bağlantı ver. Tanıtım e-postası veya SMS'i göndermek istiyorsan ticari ileti onayını **ayrı ve önceden işaretlenmemiş** bir kutuyla al; erken erişim kaydını bu onaya bağlama. Alınan onayı İYS'ye kaydet. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`, `references/iys-ticari-ileti.md` (hukuki tavsiye değildir).
- **İletinin türü:** "Erişimin açıldı" daveti ile "lansmana özel fiyat" duyurusu aynı ileti değildir. Davetin bilgilendirme mi ticari ileti mi sayılacağı her durumda net değildir; güvenli yol, içinde tanıtım olan her iletiyi ticari sayıp yalnız onayı İYS'de kayıtlı kişilere göndermektir.
- **Az veri iste:** Davet için e-posta yeterliyse telefon, şirket ve doğum tarihi sorma; ölçülülük ilkesi ve dönüşüm oranı aynı yönü gösterir.
- **Form aracı yurt dışındaysa:** Yurt dışında barındırılan form ve e-posta araçları veri aktarımı demektir: `references/kvkk.md` → yurt dışına aktarım bölümü.
- **Sıra atlatan tavsiye ("arkadaşını getir, öne geç"):** Davet edilen arkadaşa giden iletinin türü belirsiz bir konudur; `pazarlama:tavsiye-programi`.
- **Bekleme listesi çekilişi:** Kayıt olanlar arasından kurayla ödül vermek kural olarak Milli Piyango İdaresi izni ister; yasak değil, izne bağlıdır. Şartı yerine getiren herkese aynı hediyeyi vermek kura sayılmaz. Ayrıntı: `references/cekilis-ve-kampanya.md`.

Türkçe form metni ve davet e-postası örnekleri: [references/turkiye-lansman-rehberi.md](references/turkiye-lansman-rehberi.md). E-posta akışları: `pazarlama:eposta-akislari`. Bekleme listesinin psikolojisi (ayrıcalık, sıra, sosyal kanıt): `pazarlama:pazarlama-psikolojisi`.

---

## Lansman zamanlaması: Türkiye takvimi

Tarihi seçerken ürünün değil, kitlenin takvimine bak.

- **Bayramlar her yıl kayar.** Ramazan ve Kurban Bayramı hicri takvime bağlıdır; tarihleri her yıl Diyanet İşleri Başkanlığı takviminden ve resmî tatil kararlarından kontrol et. Tatil köprülerle uzadığında karar vericiler, gazeteciler ve kendi ekibin izinde olabilir; kargo ve destek yavaşlar. Büyük lansmanı bayram tatilinin hemen öncesine veya içine koyma.
- **Yaz ortası ve yılbaşı haftası** B2B lansmanı için zayıftır. Eylül'de iş hayatı yeniden hızlanır; Ocak bütçe ve yeni yıl hedefi dönemidir.
- **Kasım kampanya gürültüsü:** 11.11 ve Efsane Cuma döneminde e-ticaret duyuruları indirim kalabalığında kaybolabilir. Ya bu dönemden uzak dur ya da lansmanı bilinçli olarak kampanya kurgusuna bağla (indirim kuralları aşağıda).
- **Millî bayramlar ve anma günleri** (ör. 10 Kasım) lansman veya satış duyurusu için uygun değildir.
- **Mobil uygulamada:** Mağaza incelemesi ve öne çıkarma başvuruları zaman ister; tarihi buna göre geri say (`pazarlama:uygulama-magazasi`).
- **Haftanın günü:** Basına ve B2B kitleye duyuruyu haber masalarının ve karar vericilerin çalıştığı bir iş gününe koy. Global lansman sitelerinde hafta içi daha çok trafik ama daha çok rekabet vardır (aşağıda Product Hunt).

Ay ay dönemler ve sektör takvimi: `pazarlama:icerik-stratejisi` → `references/turkiye-icerik-takvimi.md`.

---

## Product Hunt lansmanı

Product Hunt erken benimseyenlere ulaşmak için güçlü olabilir; ama sihir değildir, hazırlık ister. Kitlesi globaldir; yalnız Türkiye'deki müşteriye satıyorsan Türk girişim medyası ve sektör topluluklarıyla birlikte planla. Liste hazırlığı, görseller ve diğer lansman siteleri (BetaList, Hacker News gibi) için ayrıntılı oyun planı: `pazarlama:dizin-kayitlari`.

**Artıları:** teknolojiye yatkın erken benimseyen kitle, güvenilirlik artışı (özellikle günün ürünü olursa), olası basın haberi ve geri bağlantılar.
**Eksileri:** iyi sıralanmak çok rekabetçi, trafik sıçraması kısa ömürlü, ciddi ön hazırlık gerekir.

**Resmî lansman rehberine göre (2026-12-01'de açıldı, İngilizce):**
- Lansman Pasifik saatiyle 00:01'de başlar ve gece yarısına kadar sürer ([tarih seçimi](https://help.producthunt.com/en/articles/17734355-3-set-your-goals-and-pick-your-launch-date)). Bu, Türkiye saatiyle sabah 10:01 (ABD yaz saati döneminde) veya 11:01'dir (ABD kış saati döneminde) ve ertesi sabaha kadar sürer; ekibin nöbetini buna göre planla. Lansman ertesi günden itibaren en fazla 30 gün sonrasına planlanabilir.
- Ana sayfada öne çıkarma (featured) bir editör kararıdır, her lansman öne çıkarılmaz; günün ürünü (Product of the Day) için öne çıkarılan lansmanlar yarışır ([nasıl çalışır](https://help.producthunt.com/en/articles/17734306-1-how-product-hunt-works)).
- Oy istemek, oyu şart koşan veya ödüllendiren her şey, sahte veya ek hesap ve satın alınmış oy veya yorum kural dışıdır ve lansmanın kaldırılmasına yol açabilir; oy yerine geri bildirim ve paylaşım iste ([tanıtım rehberi](https://help.producthunt.com/en/articles/17734384-5-how-to-promote-your-launch-and-what-to-avoid)). Türkiye'de kurayla ödül ayrıca izne bağlıdır.

**Lansman gününden önce:** etkili destekçilerle, içerik merkezleriyle ve topluluklarla ilişki kur; listeyi iyileştir (net slogan, özenli görseller, kısa demo videosu, görseller için `pazarlama:gorsel`); başarılı lansmanları incele; ilgili topluluklarda önce değer ver, sonra tanıt; ekibi gün boyu etkileşime hazırla.

**Lansman günü:** günü baştan sona bir etkinlik gibi yürüt; her yoruma anında cevap ver; soruları yanıtla, tartışma başlat; mevcut kitleni katılmaya çağır (oy değil, deneme ve yorum); trafiği kayıt alacağın siteye yönlendir.

**Lansman sonrası:** etkileşime giren herkese dön; Product Hunt trafiğini sahip olunan ilişkiye (e-posta kaydı) çevir; ivmeyi lansman sonrası içerikle sürdür.

**Global örnekler (orijinal pakete göre):** SavvyCal (randevu aracı) lansmandan önce açılış sayfasını ve ilk kullanım akışını iyileştirdi, verimlilik ve SaaS alanındaki etkili isimlerle önceden ilişki kurdu, lansman günü her yoruma cevap verdi ve ayın ikinci ürünü oldu. Reform (form oluşturucu) başarılı lansmanları inceledi, net slogan, özenli görsel ve demo videosu hazırladı, lansmandan önce topluluklarda değer verdi, günü baştan sona etkileşimle geçirdi ve günün birinci ürünü oldu.

---

## Türk girişim medyası ve toplulukları

Türkiye'deki müşteriye ulaşmak için yerel yayınlara ve topluluklara git. Resmî sayfalarında doğrulananlar (2026-12-01):

| Yayın | Kendini nasıl tanımlıyor | Lansmanda işe yarayan kapı |
|---|---|---|
| Webrazzi ([webrazzi.com](https://webrazzi.com)) | Girişimler, teknoloji ve dijital | Ana sayfada "Girişiminizi Tanıtın" formu ve "Katkıda Bulun" (konuk yazar) bağlantısı, ayrıca reklam sayfası |
| Egirisim ([egirisim.com](https://egirisim.com)) | 2012'den beri girişimcilik ve teknoloji odaklı yeni nesil medya | İletişim formunda "Haber / basın bülteni" ve "Girişimimi eklemek istiyorum" konuları, ayrı bir girişim başvurusu sayfası ([iletişim](https://egirisim.com/iletisim/)) |
| Startups.watch ([startups.watch](https://startups.watch)) | Türkiye'deki ve Türk kurucuların dünyadaki girişimlerini kapsayan veri platformu | "Add Startup" ile girişim ekleme ve profil sahiplenme |

Form veya başvuru göndermek haber yapılacağı anlamına gelmez; yayın haber değerine kendisi karar verir. Haber değeri taşıyan bir şey götür: yeni ürün, yatırım, ilk büyük müşteri, özgün veri. Ücretli tanıtım yazısı reklam olduğu anlaşılacak biçimde yayımlanır (örtülü reklam yasağı: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`, hukuki tavsiye değildir). Basın bülteni, gazeteci listesi ve medya ilişkileri: `pazarlama:halkla-iliskiler`. Diğer teknoloji yayınlarının adresleri: `tools/TURKIYE.md` → "Girişim medyası ve dizinleri".

**Topluluklar:** Sektörünün Türkçe toplulukları (Discord, Telegram ve WhatsApp grupları, LinkedIn grupları, meetup'lar, sektör dernekleri) lansmanda Product Hunt'tan daha nitelikli kitle getirebilir. Önce katkı ver, sonra duyur; grup kurallarına uy, toplu özel mesaj atma. Ekşi Sözlük ve forumlarda markanın kendini müşteri gibi göstermesi örtülü reklam riskidir. Ayrıntı: `pazarlama:topluluk-pazarlama`. Webinar ve meetup ile lansman: `pazarlama:etkinlikler`.

Medya kapıları, duyuru zamanlaması ve basına giden metnin ayrıntısı: [references/turkiye-lansman-rehberi.md](references/turkiye-lansman-rehberi.md).

---

## Lansman teklifi: indirim, hediye, çekiliş

- **Lansman indirimi:** İndirim duyurusunda indirim öncesi fiyat, başlangıç ve bitiş tarihi gibi zorunlu bilgiler vardır; hiç satılmamış bir üründe tavsiye veya "liste" fiyatının üstünü çizip "lansman indirimi" gösterilemez, çünkü indirimden önce uygulanmış bir fiyat yoktur; Reklam Kurulu bu gerekçeyle bir lansman reklamını durdurdu. "Lansman fiyatı, şu tarihe kadar" gibi açık ve gerçekten biten bir kurgu kullan; süre ve stok sınırını reklamda yaz. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` bölüm 9; kısa süre önce satışa sunulan üründe önceki fiyatın nasıl belirleneceği açık soru (`references/teyit-gerekenler.md` → "Hiç satılmamış üründe lansman indirimi") (hukuki tavsiye değildir).
- **Sahte aciliyet:** Biten kampanyayı sessizce uzatmak, sürekli sıfırlanan sayaç ve "son 10 yer" deyip yer açmak risklidir (`references/reklam-ve-etkileyici.md`).
- **Çekiliş:** Lansmanda kurayla ödül vermek Milli Piyango İdaresi izni ister; izin almak veya şartı yerine getiren herkese hediye vermek iki güvenli yoldur (`references/cekilis-ve-kampanya.md`).
- **Kurucu üye, ömür boyu fiyat, ilk 100 müşteriye bonus:** teklifin kurgusu `pazarlama:teklif-tasarimi`, fiyat kademeleri `pazarlama:fiyatlandirma`. "Ömür boyu" ifadesi, kimin ömrü olduğu ve kapsamı yazılmadıkça yanıltıcı sayılabilir; sınırını teklifte açıkça yaz (ör. "ürün yayında kaldığı sürece"): `references/tuketici-ve-abonelik.md` bölüm 16. Dijital lisansta ürün kapanırsa ne olacağı açık soru (`references/teyit-gerekenler.md` → ""Ömür boyu" lisans ifadesi").

---

## Lansman sonrası ürün pazarlaması

Duyuru yayına girince lansman bitmez; sıra benimsetme ve elde tutmaya gelir.

- **Yeni kullanıcıları eğit:** Ana özellikleri ve kullanım senaryolarını tanıtan otomatik ilk kullanım e-posta dizisi kur (`pazarlama:ilk-kullanim`, `pazarlama:eposta-akislari`).
- **Lansmanı pekiştir:** Kaçıranlar için duyuruyu haftalık, iki haftalık veya aylık özet e-postana ekle.
- **Rakiplerden ayrış:** Neden en doğru seçim olduğunu gösteren karşılaştırma sayfaları yayımla; Türkiye'de rakip adı ve markası kullanımında karşılaştırmalı reklam kuralları geçerlidir (`pazarlama:karsilastirma-sayfalari`).
- **Site sayfalarını güncelle:** Yeni ürün veya özellik için sitenin ilgili yerlerine bölüm ekle.
- **Uygulamalı önizleme sun:** Ziyaretçinin kaydolmadan önce gezebileceği, kod gerektirmeyen etkileşimli bir demo hazırla (orijinal paket Navattic gibi araçları anıyor).

Var olan ivmenin üstüne kurmak, sıfırdan başlamaktan kolaydır. Her temas noktası lansmanı pekiştirir.

---

## Sürekli lansman stratejisi

Tek bir lansman olayına güvenme. Düzenli güncellemeler ve özellik çıkışları ilgiyi canlı tutar.

### Neyin ne kadar duyurulacağına karar ver

| Kademe | Örnek | Ne yapılır |
|---|---|---|
| **Büyük güncelleme** | Yeni özellik, ürünün baştan yenilenmesi | Çok kanallı tam kampanya: blog yazısı, e-posta, uygulama içi mesaj, sosyal medya; en yüksek görünürlük |
| **Orta güncelleme** | Yeni entegrasyon, arayüz iyileştirmesi | Hedefli duyuru: ilgili segmentlere e-posta, uygulama içi bant; tam tantana gerekmez |
| **Küçük güncelleme** | Hata düzeltmeleri, ufak dokunuşlar | Değişiklik günlüğü (changelog) ve sürüm notu; ürünün geliştiğini gösterir, pazarlamayı domine etmez |

### Duyuru taktikleri

- **Çıkışları yay:** Her şeyi bir anda çıkarmak yerine duyuruları aralıklı yap, ivmeyi koru.
- **İşe yarayanı tekrar kullan:** Bir duyuru tuttuysa öğrendiklerini sonrakilere uygula.
- **Etkileşimi sürdür:** E-posta, sosyal medya ve uygulama içi mesajlarla iyileştirmeleri öne çıkar.
- **Aktif geliştirme sinyali ver:** Küçük bir değişiklik günlüğü güncellemesi bile müşteriye ürünün geliştiğini hatırlatır; bu elde tutmaya ve ağızdan ağıza yayılmaya yardım eder, müşteri şirketin yarın da burada olacağına güvenir.
- **Yayına çıkan kodu duyuruya çevir:** Ürün deposunu okuyabiliyorsan haftanın değişiklik günlüğünü, duyuru taslaklarını ve güncellenecek sayfa listesini birleştirilen (merge) PR'lardan çıkar. Bkz. [references/gelistirmeden-duyuruya.md](references/gelistirmeden-duyuruya.md).

### Türkçe duyuru ve sürüm notu

Duyuruyu "sen" veya "siz" ile, işletme bilgisi dosyasındaki **Hitap** kararına göre yaz ve metin boyunca karıştırma. "Heyecanla duyururuz", "deneyiminizi bir üst seviyeye taşıyoruz", "sadece X değil, aynı zamanda Y" gibi kalıplar yapay zekâ ve çeviri kokar; değişikliği somut söyle ("Artık faturayı tek tıkla e-Arşiv olarak gönderebilirsin"). Kara liste: `pazarlama:metin-yazarligi` → `references/yapay-zeka-kokusu.md`. Sürüm notu, lansman e-postası, uygulama içi mesaj, beta daveti ve sosyal medya duyurusu için Türkçe şablonlar: [references/duyuru-sablonlari.md](references/duyuru-sablonlari.md).

---

## Lansman kontrol listesi

### Lansmandan önce
- [ ] Değer önerisi net bir açılış sayfası (`pazarlama:donusum-optimizasyonu`)
- [ ] E-posta toplama veya bekleme listesi formu; aydınlatma metni bağlantısı ve ayrı, işaretsiz ticari ileti onayı; onaylar İYS'ye aktarılıyor
- [ ] Erken erişim listesi hazır
- [ ] Sahip olunan kanallar kurulu (e-posta, blog, topluluk)
- [ ] Kiralık kanallarda varlık (sosyal medya profilleri güncel)
- [ ] Ödünç kanal fırsatları belirlendi (podcast, etkileyiciler, Türk girişim medyası)
- [ ] Tarih Türkiye takvimine göre kontrol edildi (bayram, uzun tatil, kampanya dönemi)
- [ ] Product Hunt listesi hazır (kullanılacaksa)
- [ ] Lansman varlıkları hazır (ekran görüntüleri, demo videosu, GIF'ler; `pazarlama:gorsel`, `pazarlama:video`)
- [ ] İlk kullanım akışı hazır
- [ ] Analitik ve takip kurulu (`pazarlama:analitik`, `pazarlama:donusum-takibi`)
- [ ] Lansman indirimi, hediye veya çekiliş varsa mevzuat kontrolü yapıldı
- [ ] Lansman yeni site, yeniden tasarım veya taşıma içeriyorsa site kontrolü yapıldı ([references/site-yayina-alma-kontrolu.md](references/site-yayina-alma-kontrolu.md))

### Lansman günü
- [ ] Listeye duyuru e-postası (tanıtım içeriyorsa yalnız onaylılara)
- [ ] Blog yazısı yayında
- [ ] Sosyal medya paylaşımları planlandı ve paylaşıldı
- [ ] Türk girişim medyasına haber ve basın bülteni gönderildi (gerekiyorsa)
- [ ] Product Hunt listesi canlı (kullanılıyorsa; Türkiye saatiyle sabah başlar)
- [ ] Mevcut kullanıcılar için uygulama içi duyuru
- [ ] Site bandı veya bildirim etkin
- [ ] Ekip etkileşime ve cevaba hazır
- [ ] Sorunlar ve geri bildirim izleniyor

### Lansmandan sonra
- [ ] İlk kullanım e-posta dizisi çalışıyor
- [ ] İlgilenen adaylarla takip yapıldı
- [ ] Özet e-postada duyuru yer aldı
- [ ] Karşılaştırma sayfaları yayımlandı
- [ ] Etkileşimli demo hazırlandı
- [ ] Geri bildirim toplandı ve işlendi
- [ ] Bir sonraki lansman anı planlandı

---

## Düzenlenmiş sektörler

Ürün bahis ve şans oyunları, kripto varlık, sağlık, ilaç ve takviye gıda, alkol, tütün, finans, sigorta veya avukatlık alanındaysa lansman duyurusu, etkileyici paylaşımı ve teklifler o sektörün reklam kısıtlarına bağlıdır. Kesin hüküm verme; kullanıcıyı `pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` dosyasına yönlendir (hukuki tavsiye değildir). Yasa dışı bir faaliyetin (ör. lisanssız bahis) lansmanına yardım etme.

---

## Göreve özel sorular

1. Ne lanse ediyorsun? (Yeni ürün, büyük özellik, küçük güncelleme)
2. Kime satıyorsun: Türkiye'deki müşteriye mi, global kitleye mi, ikisine birden mi?
3. Mevcut kitlen ne büyüklükte ve ne kadar etkileşimli?
4. Hangi sahip olunan kanalların var? (E-posta listesi ve kaçında İYS onayı var, blog trafiği, topluluk)
5. Lansman takvimin ne? Bayram, uzun tatil veya kampanya dönemiyle çakışıyor mu?
6. Daha önce lansman yaptın mı? Ne işe yaradı, ne yaramadı?
7. Product Hunt'ı düşünüyor musun? Hazırlık ne durumda?
8. Lansmana özel indirim, hediye veya çekiliş planlıyor musun?

---

## İlgili skill'ler

| İhtiyaç | Skill |
|---|---|
| Ek lansman taktikleri (78. Product Hunt lansmanı, 79. erken erişim tavsiyeleri) | `pazarlama:pazarlama-fikirleri` |
| Lansman ve ilk kullanım e-posta dizileri | `pazarlama:eposta-akislari` |
| Lansman SMS'i ve WhatsApp duyurusu | `pazarlama:sms-ve-whatsapp` |
| Lansman açılış sayfasını iyileştirme | `pazarlama:donusum-optimizasyonu` |
| Bekleme listesi ve ayrıcalığın psikolojisi | `pazarlama:pazarlama-psikolojisi` |
| Lansman sonrası karşılaştırma sayfaları | `pazarlama:karsilastirma-sayfalari`, `pazarlama:programatik-seo` |
| Sosyal medya duyuruları, geliştirme paylaşımı | `pazarlama:sosyal-medya` |
| Uygulama lansmanı ve mağaza öne çıkarma | `pazarlama:uygulama-magazasi` |
| Lansman fiyatı ve teklifi | `pazarlama:fiyatlandirma`, `pazarlama:teklif-tasarimi` |
| Product Hunt ve dizin kayıtları | `pazarlama:dizin-kayitlari` |
| Basın bülteni ve medya ilişkileri | `pazarlama:halkla-iliskiler` |
| Lansman için satış materyali | `pazarlama:satis-destegi` |
| Lansmanı da içeren yıllık plan | `pazarlama:pazarlama-plani` |
| KVKK, İYS, indirim, çekiliş, reklam etiketi | `pazarlama:pazarlama-mevzuati` |

## Uyarlama notları

Evrensel bölümler (temel yaklaşım, ORB çerçevesi, hazırlık kapısı ve SLC, beş aşama, Product Hunt, lansman sonrası, sürekli lansman ve duyuru kademeleri, kontrol listesi, göreve özel sorular, ilgili skill'ler) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu ve okunacak bölümler eklendi; Superhuman, Notion, TRMNL, SavvyCal ve Reform "global örnek" ve "orijinal pakete göre" işaretlendi, TRMNL'deki dolar tutarı "ABD doları" yazısıyla verildi; Product Hunt bölümü kısaltılıp ayrıntısı `dizin-kayitlari`'na yönlendirildi, başlama saati, planlama süresi, öne çıkarma ve oy isteme kuralları resmî lansman rehberinden 2026-12-01'de doğrulandı ve Türkiye saatine çevrildi; yeni bölümler eklendi: bekleme listesi ve erken erişim (KVKK aydınlatması, ayrı İYS onayı, ileti türü, yurt dışı aktarım, çekiliş izni), Türkiye takvimine göre lansman zamanlaması, Türk girişim medyası ve toplulukları (Webrazzi, Egirisim, Startups.watch resmî sayfalarıyla 2026-12-01'de doğrulandı), lansman teklifinde indirim/aciliyet/çekiliş kuralları, Türkçe duyuru ve sürüm notu, düzenlenmiş sektör uyarısı; hazırlık kapısına yasal hazırlık, tam lansmana ücretliye geçiş bildirimi eklendi; mevzuat noktaları `pazarlama:pazarlama-mevzuati` bağlantısıyla, rakam yazmadan verildi; kiralık kanal örneklerine Instagram, WhatsApp ve Türk pazaryerleri eklendi; bağlantılar Türkçe skill adlarıyla yeniden yazıldı, araç belgesi bağlantıları "(İngilizce)" işaretiyle korundu; referanslar Türkçe adlarla uyarlandı (`shipped-changes.md` → `gelistirmeden-duyuruya.md`, `site-launch-qa.md` → `site-yayina-alma-kontrolu.md`) ve yeni `turkiye-lansman-rehberi.md` ile `duyuru-sablonlari.md` eklendi; `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — launch v2.2.4 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
