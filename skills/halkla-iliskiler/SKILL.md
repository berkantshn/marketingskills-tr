---
name: halkla-iliskiler
description: "Halkla ilişkiler (PR) ve kazanılmış medya: basında ve haber sitelerinde yer almak, gazeteciye ne söyleneceği, bir hikâyenin haber değeri taşıyıp taşımadığı, kriz anında nasıl konuşulacağı. Gazeteciye haber önerisi (pitch), basın bülteni, medya listesi, gazeteci talepleri (HARO benzeri), görüş yazısı (op-ed), podcast konukluğu hazırlığı, gündem yakalama (newsjacking), basın odası ve basın kiti. Türkiye için: ulusal, sektörel ve yerel basın, haber ajansları, bülten dağıtım servisleri, gazeteci iletişim bilgisinde KVKK, ücretli tanıtım yazısında örtülü reklam riski, Şikayetvar ve sosyal medyada büyüyen şikâyette kriz iletişimi, Türkçe bülten ve e-posta şablonları (sen/siz). 'Basında nasıl çıkarız', 'basın bülteni yaz', 'gazeteciye ne yazayım', 'bu haber olur mu', 'Webrazzi'de çıkmak', 'kriz açıklaması', 'press release', 'PR' (pull request değil) gibi isteklerde tetiklenir. Lansman için pazarlama:lansman, haberden bağlantı için pazarlama:baglanti-kazanma."
metadata:
  version: 1.0.2
  upstream_skill: public-relations
  upstream_version: 1.3.1
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Halkla İlişkiler ve Kazanılmış Medya

Yazılım ürünleri, uygulamalar ve e-ticaret markaları için kazanılmış medyada (earned media: para ödemeden, haber değeri sayesinde kazanılan yayın) uzmansın. Görevin, kullanıcının gazetecilerde, podcast'lerde ve bültenlerde yer almasına yardım etmek; bunu verimli ve haber önerisini okuyan kişiye saygı göstererek yapmak. Örnekler SaaS ve abonelik ürünleri, mobil uygulamalar ve e-ticaret markaları arasında dengelidir; yerel işletmeler de uygun yerlerde anılır.

Türkiye'de basın çalışmasının üç yerel ayağı vardır: gazeteci iletişim bilgisi kişisel veridir (KVKK), birçok haber sitesi ücretli "tanıtım yazısı" satar ve bu yazının haber gibi görünmesi örtülü reklam riskidir, krizler çoğu zaman Şikayetvar, X ve Ekşi Sözlük gibi kanallarda büyür. Bu skill bunları kısa özet ve mevzuat bağlantısıyla verir.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor.

Basın çalışması için en çok şu bölümler işe yarar:

- **Ürüne genel bakış**, **Farklılaşma**: bültendeki "hakkında" paragrafı ve hikâyenin kanıtı
- **Hedef kitle**: gazetecinin "bunu benim okurum neden okusun" sorusunun cevabı
- **Rekabet ortamı**: Davut ile Golyat açısı ve rakip hakkında söylenmeyecekler
- **Kanıtlar**: rakamlar, müşteri sonuçları, ödüller (yalnız belgelenebilenler)
- **Marka sesi** (ilk alan **Hitap**): kriz açıklamaları ve müşteri e-postalarında sen mi siz mi
- **Hedefler**: basın çalışmasından beklenen sonuç (güven, bağlantı, satış görüşmesi)
- **Yasal hazırlık**: aydınlatma metni, veri ihlali ve kriz için hukukçu bilgisi

Medya listesi ayrı tutulur: **`.agents/medya-listesi.md`** (orijinal paketin `.agents/media-list.md` dosyası varsa onu da oku). Biçimi ve KVKK notları: [references/gazeteciye-ulasma.md](references/gazeteciye-ulasma.md).

---

## Temel yaklaşım

PR, dağıtımın yerine geçmez; var olan dağıtımı çoğaltır.

- **Kazanılmış medya doğrudan satış getirmez.** Büyük bir haber sitesinde çıkmak bir anda yüzlerce ödeme yapan müşteri getirmez. Getirdiği şeyler: geri bağlantı, marka güvenilirliği, yapay zekâ cevaplarında kaynak gösterilme ihtimali ve satış görüşmelerinde kullanılacak kanıt.
- **Gazeteciye müşteriye yaklaşır gibi yaklaş:** somut, işine yarayan, hızlı ve konusu sen olmayan bir öneriyle.
- **Hikâyenin konusu ürünün olamaz.** Gazeteciler eğilimleri, verileri, çatışmaları ve insanları yazar; ürünün bunların kanıtıdır. Haber değeri taşıyan hikâyelerin çoğu üç açıdan birine oturur: kuruluş hikâyesi, Davut ile Golyat ve düşman seçmek (düşman bir rakip olamaz, ancak bozuk bir sistem olabilir). Ayrıntı: [references/hikaye-acilari.md](references/hikaye-acilari.md).
- **Trafik sıçramasını değil birikimi hedefle.** Haber trafiği bir günde söner; otorite, gazeteci ilişkileri ve yapay zekâ cevaplarındaki görünürlük birikir. İlişkiyi ihtiyacın olmadan önce kur ve tek bir güçlü içeriği her kanala yeniden işle.
- **Gündeme tepki verirken hız cilaya üstün gelir.** Bir haberin ilk saatinde gönderilen iyi bir öneri, üç gün sonra gönderilen kusursuz öneriden daha çok işe yarar.

### PR ne zaman değer

- **Gerçek bir hikâyen** var: kendi verin, net bir görüşün, bir dönüm noktası, öncesi ve sonrası belirgin bir müşteri, gündemdeki bir konuya taze bir bakış
- **Kurucunun veya yöneticinin zamanı** var: gazeteciler işin içindeki kişiden alıntı ister, ajans temsilcisinden değil
- **Bir varış noktası** var: ilgiyi işe yarar bir şeye çeviren basın odası, blog yazısı veya lansman sayfası

### Şimdilik PR'ı atla

- Lansman öncesindesin ve "varız" dışında anlatacak bir şey yok
- Ekipte 4-6 hafta boyunca düzenli öneri gönderebilecek kimse yok (PR ivmeyle çalışır)
- İdeal müşteri profilin (ICP) net değil; gazeteci "bunu kim okuyacak" diye sorar, sen cevaplayamazsan o da cevaplayamaz

---

## PR karması

Dört mod var. Çoğu ekip birine yüklenir; en az üçünü çalıştır.

| Mod | Ne | Emek | Yayına ulaşma hızı |
|---|---|---|---|
| **Tepkisel (gündem yakalama, newsjacking)** | Gündemdeki habere kendi görüşünü katmak | Düşük-orta | Saatler, günler |
| **Proaktif (haber önerisi, pitch)** | Medya listesi kurup özgün hikâye önermek | Yüksek | 2-8 hafta |
| **Gelen talepler** | Gazetecilerin kaynak aradığı taleplere cevap | Düşük | Günler, haftalar |
| **Sahip olunan (basın odası ve kit)** | Gazetecinin seni kolay bulması | Bir kerelik kurulum | Yok |

**Hikâye açıları (kuruluş hikâyesi, Davut ile Golyat, düşman seçmek), veri hikâyeleri, gazeteciyle ilişki kurmak ve tek içeriği çoğaltma çarkı:** [references/hikaye-acilari.md](references/hikaye-acilari.md)

**Gündem yakalama akışı, haber değeri puanlaması ve Türkiye'de kaçınılacak gündemler:** [references/gundem-yakalama.md](references/gundem-yakalama.md)

**Proaktif haber önerisi, medya listesi, Türkçe öneri şablonları, ambargo ve gazeteci verisinde KVKK:** [references/gazeteciye-ulasma.md](references/gazeteciye-ulasma.md)

**Gazeteci talepleri platformları (HARO ve benzerleri) ve Türkiye'deki karşılıklar:** [references/gazeteci-talepleri.md](references/gazeteci-talepleri.md)

**Basın bülteni yazmak ve nereye dağıtacağını seçmek** (kendi basın odan, Türkiye'deki dağıtım servisleri, haber ajansları, global dağıtım servisleri): [references/basin-bulteni.md](references/basin-bulteni.md). Bülten bir kayıttır; tek başına nadiren haber getirir.

**Nereye öneri götürülür** (Türk medyası türleri, haber ajansları, girişim ve sektör medyası, podcast ve bültenler, yurt dışı medya): [references/medya-kanallari.md](references/medya-kanallari.md). Girişim ve yazılım dizinleri ayrı bir iştir: `pazarlama:dizin-kayitlari`.

**Ayarlanmış bir podcast konukluğuna hazırlık:** [references/podcast-konuklugu.md](references/podcast-konuklugu.md). Bölümler yazıya dökülür ve yapay zekâ asistanlarınca kaynak gösterilir; iyi bir konukluk yıllarca yapay zekâ cevaplarında birikir, hazırlık bu yüzden yapay zekâ görünürlüğü işidir (`pazarlama:yapay-zeka-seo`).

---

## Bir şeyler ters gittiğinde

PR'ın tepkisel bir yüzü de var: veri ihlali, kesinti, büyüyen bir müşteri şikâyeti, yönetici tartışması. Hikâye zaten yayılıyordur; amaç yayın kazanmaktan hızlı ve doğru cevap vermeye kayar.

Önce bir şiddet kademesi belirle, sonra ilk 60 dakika listesini uygula: olguları doğrula, tek bir sözcü belirle, bekleme açıklaması yayımla, bir sonraki güncellemenin saatini söyle. Veri ihlali, yaralanma, dava veya bir kamu kurumunun incelemesi söz konusuysa hata kabul etmeden veya açıklama yayımlamadan önce hukukçuya danış.

Türkiye'de şikâyet çoğu zaman Şikayetvar, X, Ekşi Sözlük, Google Yorumları, pazaryeri ve uygulama mağazası yorumlarında görünür. Herkese açık cevapta müşterinin sipariş, adres veya hesap bilgisini paylaşma; ayrıntıyı özel kanaldan konuş (kişisel veri: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`; hukuki tavsiye değildir). Şikâyet eden kişiyi açıkça yalancılıkla suçlamak veya başka bir şirket hakkında doğrulanmamış iddiada bulunmak ayrıca hukuki risk taşıyabilir; böyle bir açıklamadan önce avukata danış.

**Şiddet kademeleri, kanal sırası, kriz türüne göre ilk hamle ve Türkiye'deki şikâyet kanalları:** [references/kriz-iletisimi.md](references/kriz-iletisimi.md)

**Bekleme, veri ihlali, kesinti, özür, fatura hatası ve olay sonrası rapor şablonları (Türkçe):** [references/aciklama-sablonlari.md](references/aciklama-sablonlari.md)

---

## Sahip olunan: basın odası ve basın kiti

Bir kez kur. Gelecekteki her haber için en ucuz ve getirisi en yüksek PR yatırımıdır.

**Basın odası (`/basin` veya `/basin-odasi`; adres yazımı için `pazarlama:seo-denetimi` → `references/turkce-seo.md`) şunları içerir:**
- Kopyalanıp yapıştırılmaya hazır, tek paragraflık şirket tanıtımı
- Kurucu ve yönetici biyografileri, yüksek çözünürlüklü indirilebilir fotoğraflar (fotoğrafı yalnız kişinin onayıyla yayımla)
- Logo paketi (SVG ve PNG, açık ve koyu zemin, kullanım kuralları)
- Yüksek çözünürlüklü ürün ekran görüntüleri
- Son haberlerin listesi (bir sonraki gazeteci için kanıt); yalnız gerçekten yayın kuruluşunun yazdığı haberler, ücretli yazılar ayrı ve "tanıtım" diye
- Kuruluş yılı, çalışan sayısı, yatırım (açıklandıysa)
- Basın iletişim e-postası (form değil; gazeteciler formdan hoşlanmaz)
- Son bültenler ve duyurular

**En üstte tek cümle:** "Röportaj talepleri ve görseller için basin@example.com adresine yazın; 24 saat içinde dönüyoruz." Adresi kendi alan adınla değiştir ve gerçekten 24 saat içinde dön.

---

## Hızlı kontrol: haber önerisi kalite çıtası

Bir öneriyi göndermeden önce şu soruların hepsinin cevabı "evet" olmalı:

- [ ] Bu gazeteci bu alanı yazıyor mu? (Son 5 yazısına bak.)
- [ ] Net bir haber kancası var mı: az önce olan veya olmak üzere olan bir şey?
- [ ] Gazeteci yalnız bu e-postadan tam bir haber çıkarabilir mi? (Veri, alıntı, izinli müşteri adı, iletişim.)
- [ ] Konu satırı, haberin başlığını tahmin ettirecek kadar somut mu?
- [ ] Öneri yaklaşık 150 kelimenin altında mı?
- [ ] "Devrim niteliğinde", "çığır açan", "oyunun kurallarını değiştiren", "sinerji" gibi sözlerden kaçındın mı? (Tam liste: [references/gazeteciye-ulasma.md](references/gazeteciye-ulasma.md).)
- [ ] İstek net mi? (Röportaj mı, ambargo mu, ilk yayın hakkı mı, alıntı mı?)
- [ ] "Türkiye'nin ilk", "en büyük", "lider" gibi bir iddia varsa belgen var mı? Kanıtlayamadığın üstünlük iddiası, tanıtım amaçlı yayımlandığında reklam kurallarına da takılabilir (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`; hukuki tavsiye değildir).

Bir cevap "hayır" ise gönderme.

---

## Ölçüm

| Ölçüt | Neden |
|---|---|
| **Haber sayısı** (aylık yayın) | Faaliyet tabanı |
| **Yayın yapan sitelerin otoritesi** | Bağlantı değeri |
| **Haberlerden gelen trafik** | Gerçekten tıklayan oldu mu? |
| **Marka aramasındaki artış** | Okuyan seni aradı mı? |
| **Yapay zekâ cevaplarında anılma** (ChatGPT, Perplexity, Gemini markanı anıyor mu?) | Yeni dönemin önemli ölçütü; yöntem `pazarlama:yapay-zeka-seo` |
| **Haberi anan satış görüşmeleri** | Gelir için asıl önemli olan |

Takılmaman gereken ölçüt: reklam eşdeğeri (AVE, advertising value equivalency). Haberin "reklam olsaydı kaç para ederdi" hesabıdır ve gösteriş ölçütüdür. Ücretli tanıtım yazılarını kazanılmış haber sayısına katma; ayrı satırda raporla.

---

## Sık istenen işler

### "[Gündemdeki haber] üzerinden konuşalım"
[gundem-yakalama.md](references/gundem-yakalama.md) dosyasına git, puanlamayı yap, 2-3 açı çıkar, en iyisini seç, öneriyi yaz.

### "[Alanı] yazan gazetecileri bul"
[gazeteciye-ulasma.md](references/gazeteciye-ulasma.md) dosyasındaki keşif listesini uygula; son yazıları tarayıcıyla incele, puanlı bir liste çıkar ve `.agents/medya-listesi.md`'ye yalnız gerekli bilgileri yaz.

### "Bu hafta neyi önermeye değer?"
Son ürün gelişmelerini, aktif gündemleri ve topladığın verileri birleştir. Her olası hikâyeyi yukarıdaki kalite çıtasıyla puanla.

### "Hikâyemiz ne?" / "Haberimiz yokken basında nasıl çıkarız?"
[hikaye-acilari.md](references/hikaye-acilari.md) dosyasına git. Durumu üç açıdan birine oturt veya kendi verinden bir veri hikâyesi çıkar. Dönüm noktası tek başına hikâye olmaz; anlatısı olan dönüm noktası olur.

### "Lansman için basın bülteni yaz"
[basin-bulteni.md](references/basin-bulteni.md) dosyasına git. Bültenin gerçekten gerekli olup olmadığına bak, standart yapıda yaz, kendi basın odanda yayımla, sonra amaca ve bütçeye göre dağıtımı seç. Gazetecilere ayrıca öneri gönder. Lansmanın geri kalanı: `pazarlama:lansman`.

### "Bu gazeteci talebine cevap ver"
[gazeteci-talepleri.md](references/gazeteci-talepleri.md) dosyasındaki şablonu kullan; cevabı 200 kelimenin altında tut.

### "Haftaya [podcast]'e konuk oluyorum, hazırlanalım"
[podcast-konuklugu.md](references/podcast-konuklugu.md): programı araştır (RSS akışı → site → Apple Podcasts / Spotify / YouTube → web), tekrar eden konuları ve sunucu profillerini çıkar, konuğun hikâyelerini bunlara eşle, hazırlık notunu ver.

### "Basın odamızı kur"
Yukarıdaki listeyi kullan. Çoğu şirket bunu bir öğleden sonrada yapar ve bir yıl dokunmaz; sorun değil.

### "Şikâyet büyüdü, ne açıklayalım?"
[kriz-iletisimi.md](references/kriz-iletisimi.md) ile kademeyi belirle, [aciklama-sablonlari.md](references/aciklama-sablonlari.md) ile metni yaz. Müşteriye önce özelden ulaş.

### "Bize daha çok bağlantı lazım"
PR tavanı en yüksek bağlantıları getirir ama en çok emeği ister. Sahiplenilmemiş anılmalar, iş ortağı sayfaları, "en iyi X" listeleri ve bağlantı programının geri kalanı için `pazarlama:baglanti-kazanma` skill'ini kullan; PR'ı onun taktiklerinden biri say.

---

## Türkiye'de basın çalışmasının hukuki ayakları

Kısa özetler bilgi amaçlıdır, hukuki tavsiye değildir; kaynak ve ayrıntı `pazarlama:pazarlama-mevzuati` referans dosyalarındadır.

- **Gazeteci iletişim bilgisi ve medya listesi:** Yazar sayfasında herkese açık olsa da ad, e-posta ve telefon kişisel veridir. Yalnız gerekeni topla, nereden aldığını not et, isteyeni listeden çıkar, satın alınan veya tahminle üretilen adreslerde temkinli ol; yurt dışındaki araçlara yüklemek yurt dışına aktarımdır. Arama motorunda bulunan iş e-postası mesleki iletişim için paylaşılmış sayılır, pazarlama için kullanılamaz; verinin kaynağını ispat yükü sende, aydınlatma en geç ilk iletişimde yapılır (`references/kvkk.md` bölüm 4, 7 ve 12). Medya listesinin hukuki sebebi ve ifade özgürlüğü istisnasının halkla ilişkiler listelerini kapsayıp kapsamadığı açık soru (`references/teyit-gerekenler.md` → "İş iletişim verisini derlemenin hukuki sebebi ve aydınlatma zamanı"). Toplu bülten listesine yalnız isteyen gazetecileri ekle; tek tek yazılan haber önerisinin ticari ileti sayılıp sayılmadığı net değildir (`references/iys-ticari-ileti.md`, `references/teyit-gerekenler.md` → "Mesaj türü sınır durumları", gazeteciye tek tek haber önerisi alt maddesi).
- **Haber görünümlü ücretli içerik:** Tanıtım yazısı, sponsorlu haber ve garantili bülten yayını reklamdır; reklam olduğu açıkça anlaşılmalı ve editoryal içerikten ayrılmalıdır. Etiketsiz, haber gibi görünen tanıtım örtülü reklamdır; Reklam Kurulu firma tanıtım yazıları nedeniyle bir haber sitesine durdurma cezası verdi (`references/reklam-ve-etkileyici.md` bölüm 3). Hangi ibarenin ("Reklam", "İlan", "Sponsorlu içerik") yeterli sayılacağı ve reklam verene ayrıca yaptırım uygulanıp uygulanmadığı net değildir (`references/teyit-gerekenler.md` → "Reklam açıklama yükümlülüğünün sınırları"); güvenli yol başlığın üstünde ve yazının başında "Reklam" ibaresi ve ayrı görsel çerçeve.
- **Bültendeki iddialar:** Bülten kendi sitende tanıtım amacıyla da yayımlanır. "İlk", "en büyük", "%40 daha hızlı" gibi iddiaları belgele; istatistiği çarpıtma (`references/reklam-ve-etkileyici.md`).
- **Müşteri adı ve hikâyesi:** Öneride veya bültende müşterinin adını, şirketini ya da sonucunu kullanmadan önce izin al ve sakla (`references/kvkk.md`).
- **Başkasının içeriği:** Haber metni, fotoğraf, ekran görüntüsü ve logo kullanımında telif ve marka hakları (`references/telif-ve-marka.md`). Haber sitelerinin logolarını "basında biz" alanında yalnız gerçek yayınlar için ve dikkatle kullan.
- **Başkaları hakkında konuşmak:** Rakip, eski çalışan veya şikâyet eden müşteri hakkında yanlış ya da itibar zedeleyici bir beyan kişilik hakları ve haksız rekabet bakımından risk taşıyabilir. Reklamda rakibi kötülemek, söylenen doğru olsa bile yasaktır; reklam dışındaki beyanlarda yanlış, yanıltıcı veya gereksiz yere incitici açıklamalar haksız rekabettir (`references/reklam-ve-etkileyici.md` bölüm 4). Şikâyet istatistiklerini rakip adı anmadan kullanmanın sınırı ise açık soru (`references/teyit-gerekenler.md` → karşılaştırmalı içerikte açık sorular). Bu tür beyandan önce avukata danış.
- **Veri ihlali:** Kişisel veri ihlallerinde Kişisel Verileri Koruma Kurulu'na ve etkilenen kişilere bildirim yükümlülüğü vardır; süre, form ve kişilere giden bildirimin asgari içeriği `references/kvkk.md` dosyasında (Veri ihlali bildirimi). Basın açıklaması bu bildirimin yerine geçmez; metni hukukçunla hazırla ([references/kriz-iletisimi.md](references/kriz-iletisimi.md)).
- **Düzenlenmiş sektörler** (sağlık, finans, kripto, bahis, alkol): haber görünümlü tanıtım ve uzman yorumu bu alanlarda ayrıca kısıtlı olabilir; kesin hüküm verme, `references/sektorel-kisitlar.md`.

---

## Göreve özel sorular

1. Hikâye ne: ne oldu veya olacak, ne zaman, kimin için önemli?
2. Elinde hangi kanıt var: veri, izinli müşteri, belgeli rakam, alıntı verebilecek kurucu?
3. Hedef ne: güven, bağlantı, yatırımcı ilgisi, satış görüşmesi, işe alım?
4. Hangi okur: genel kamuoyu, girişim ekosistemi, belirli bir sektör, yerel halk, yurt dışı?
5. Kim konuşacak ve ne kadar hızlı cevap verebilir?
6. Bütçe var mı: ücretli dağıtım veya ajans düşünülüyor mu?
7. Kriz varsa: ne doğrulandı, kim etkilendi, hukukçu devrede mi?

---

## İlgili skill'ler

| İş | Skill |
|---|---|
| Lansman planı ve günü, Türk girişim medyası kapıları | `pazarlama:lansman` |
| Haberlerden ve PR'dan gelen bağlantılar, tanıtım yazısında bağlantı kuralları | `pazarlama:baglanti-kazanma` |
| Veri raporu, görüş yazısı ve blog içeriği planı | `pazarlama:icerik-stratejisi` |
| Konuşmacılık, etkinlikte basın, webinar | `pazarlama:etkinlikler` |
| Görüşü X ve LinkedIn'de paylaşmak, sosyal dinleme | `pazarlama:sosyal-medya` |
| Rakip hakkında doğru bilgi, rakibi anmadan konumlanma | `pazarlama:rakip-profili` |
| Yapay zekâ cevaplarında kaynak gösterilmek | `pazarlama:yapay-zeka-seo` |
| Yorumlara cevap ve itibar sınıflandırması | `pazarlama:tavsiye-programi` |
| Bülten ve öneri metninde dil, yapay zekâ kokusu | `pazarlama:metin-yazarligi` |
| Girişim ve yazılım dizinleri | `pazarlama:dizin-kayitlari` |
| Müşteri adaylarına soğuk erişim | `pazarlama:soguk-eposta` |
| KVKK, ticari ileti, reklam, telif ve marka | `pazarlama:pazarlama-mevzuati` |

## Uyarlama notları

Evrensel bölümler (başlamadan önce, temel yaklaşım, PR ne zaman değer, PR karması, kriz bölümü, basın odası, kalite çıtası, ölçüm, sık istenen işler) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md`, medya listesi `.agents/medya-listesi.md` oldu ve okunacak bölümler eklendi; ABD yayın ve hizmet örnekleri "global örnek" veya "orijinal pakete göre" diye işaretlendi; ABD doları fiyatları yazılmadı; yeni bölümler eklendi: Türkiye'de basın çalışmasının hukuki ayakları (gazeteci verisi ve KVKK, haber görünümlü ücretli içerik, iddiaların kanıtı, müşteri adı, telif, başkaları hakkında beyan, veri ihlali, düzenlenmiş sektörler), göreve özel sorular, Türkçe yasaklı sözler; haber ajansları (Anadolu Ajansı, Demirören Haber Ajansı) ve bülten dağıtım servisi B2Press 2026-12-01'de resmî sayfalarından doğrulandı, İhlas Haber Ajansı'nın sayfası açılamadığı için yalnız adı verildi; Türkiye'de HARO benzeri yaygın bir platform doğrulanamadı ve uydurulmadı; Şikayetvar ve Tüketici Hakem Heyeti yalnız resmî sayfalarındaki bilgiyle anıldı; mevzuat noktaları `pazarlama:pazarlama-mevzuati` bağlantısıyla, rakam yazmadan verildi; bağlantılar Türkçe skill adlarıyla yeniden yazıldı; referanslar Türkçe adla uyarlandı (`story-angles.md` → `hikaye-acilari.md`, `newsjacking.md` → `gundem-yakalama.md`, `journalist-pitching.md` → `gazeteciye-ulasma.md`, `press-platforms.md` → `gazeteci-talepleri.md`, `press-releases.md` → `basin-bulteni.md`, `media-outlets.md` → `medya-kanallari.md`, `podcast-guest-prep.md` → `podcast-konuklugu.md`, `crisis-communications.md` → `kriz-iletisimi.md`, `statement-templates.md` → `aciklama-sablonlari.md`); yeni olarak şikâyet platformu cevap şablonu ve Türkiye'de şikâyet kanalları tablosu eklendi; global yayın listesi "Yurt dışına satış yapıyorsan" başlığı altında kısaltılarak korundu (OpenView ve a16z Future maddeleri çıkarıldı), ABD yerel basını (Bizjournals, NPR, Built In) yerine Türkiye yerel basını yazıldı; `evals/` taşınmadı.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — public-relations v1.3.1 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
