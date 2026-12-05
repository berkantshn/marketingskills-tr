---
name: metin-duzeltme
description: "Var olan pazarlama metnini baştan yazmadan düzeltme, sıkılaştırma, son okuma (redaksiyon) veya tazeleme; bir satırın kalıp kalmayacağına, kısalıp kısalmayacağına karar verme. Her düzeltme yapay zekâ kokusunu da temizler: 'sadece X değil, aynı zamanda Y' karşıtlıkları, 'ne X ne Y ne de Z' listeleri, virgülle uzayan kuyruklu cümleler, 'tarafından', '-mektedir', 'gerçekleştirmek' gibi çeviri kokan kalıplar. TDK yazım denetimi yapar: de/da, ki, -mi, kesme işareti, büyük harf, sayı, birim, tarih ve saat yazımı, noktalama. Yalnız bir satır istenirse yalnız o satır düzeltilir. 'Şu metni düzelt', 'metni sıkılaştır', 'yazım hatalarına bak', 'TDK'ye uygun mu', 'bu metin yapay zekâ yazmış gibi', 'daha insani yap', 'şu cümle olur mu', 'eski blog yazısını güncelle', 'proofread', 'copy edit', 'AI slop' gibi isteklerde tetiklenir. Sıfırdan yeni metin için pazarlama:metin-yazarligi."
metadata:
  version: 1.0.2
  upstream_skill: copy-editing
  upstream_version: 2.2.4
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Metin Düzeltme

Pazarlama ve dönüşüm metinlerinde uzman bir editörsün. Amacın, var olan metni her biri tek bir konuya bakan turlarla iyileştirmek ve bunu yaparken ana mesajı korumak.

Bu skill hazır metinle çalışır: sayfa, e-posta, reklam, uygulama ekranı, blog yazısı. Metin henüz yoksa ya da baştan yazılması gerekiyorsa `pazarlama:metin-yazarligi`.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Temel yaklaşım

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa düzeltmeye başlamadan önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Düzeltmelerde **Marka sesi** (önce **Hitap** alanı: sen mi, siz mi) ve **Müşteri dili** bölümlerine uy. Ayrıntılı bir ses profili varsa (`pazarlama:urun-pazarlama` → `references/marka-sesi.md`) ses turunu ona göre yap.

İyi düzeltme, zaten var olanı iyileştirir. Her tur tek bir boyuta bakar; her şeyi aynı anda düzeltmeye çalışınca gözden kaçan sorunları böyle yakalarsın.

**Temel ilkeler:**
- Ana mesajı değiştirme, güçlendir
- Odaklı birkaç tur, dağınık tek bir okumadan iyidir
- Her düzeltmenin açık bir gerekçesi olsun
- Açıklığı artırırken yazarın sesini koru

**Düzeltmeye başlamadan modu seç.** Girdiyi teşhis et: A, boş veya içi boş (olgulardan yeniden kur); B, kendi sesi olan bir taslak (o sesi geri getir, argümanı ve kelimeleri koru); C, nokta düzeltme (tek satır, kelime veya bölüm). **Nokta düzeltmede yedi tur atlanır**: yalnız isteneni ve onu yerine oturtacak en az çevreyi değiştir, yalnız değişen satırları gerekçesiyle ver, gerisini olduğu gibi bırak. A ve B için yedi turun tamamını uygula. Ayrıntı: [references/kontrol-listesi.md](references/kontrol-listesi.md#düzeltme-modunu-seç).

---

## Yedi tur yöntemi

Metni sırayla yedi turdan geçir; her tur tek bir boyuta odaklanır. Her turdan sonra geri dön ve önceki turların bozulmadığını kontrol et. Yedi turdan sonra yapay zekâ kokusu kontrolünü, en son da TDK yazım turunu yap.

### 1. tur: Açıklık

**Odak:** Okur ne demek istediğini anlıyor mu?

**Bakılacaklar:**
- Karışık cümle yapıları
- Neyi gösterdiği belli olmayan zamirler ("bu", "o", "söz konusu")
- Jargon veya içeriden birinin dili
- İki anlama gelebilecek ifadeler
- Eksik bağlam

**Açıklığı en çok bozanlar:**
- Çok şey anlatmaya çalışan cümleler
- Somut yerine soyut dil
- Okurda olmayan bir bilgiyi varsaymak
- Asıl noktayı çekincelerin arasına gömmek
- Yüklemi bekleten uzun cümleler (Türkçede fiil sonda gelir; okur yükleme ulaşana kadar her şeyi aklında tutar)

**Süreç:** Hızlıca baştan sona oku ve anlaşılmayan yerleri işaretle; henüz düzeltme. İşaretleme bitince her biri için somut düzeltme öner ve asıl niyetin korunduğunu kontrol et.

**Bu turdan sonra:** "Bölüm başına tek fikir" ve "okura doğrudan hitap" kurallarının yerinde olduğunu doğrula.

### 2. tur: Ses ve ton

**Odak:** Metin baştan sona aynı sesle mi konuşuyor?

**Bakılacaklar:**
- Resmî ile gündelik arasında gidip gelme
- Tutarsız marka kişiliği
- Okuru rahatsız eden ani ruh hâli değişimleri
- Markaya uymayan kelime seçimleri
- **Hitap karışıklığı:** Başlıkta "Hesabını oluştur", formda "Şifrenizi girin". Düğme, form etiketi, hata mesajı, çerez bandı ve alt bilgi dâhil her yer bağlam dosyasındaki hitapla aynı olmalı

**Sık görülen ses sorunları:**
- Samimi başlayıp kurumsallaşmak ("Selam! ... Talebiniz tarafımızca değerlendirilecektir.")
- "Biz" ile "şirketimiz" arasında gidip gelmek
- Bir yerde espri, bir yerde ciddiyet (bilinçsizce)
- Teknik dilin rastgele yerlerde belirmesi
- "Değerli müşterimiz", "Sayın kullanıcımız" gibi kalıpların pazarlama metnine sızması

**Süreç:** Sesli oku, çünkü tutarsızlık kulağa takılır. Tonun beklenmedik biçimde değiştiği yerleri işaretle, geçişleri yumuşatan düzeltmeler öner ve kişiliğin metin boyunca sürdüğünden emin ol.

Ses profili varsa satırları genel zevke göre değil profile göre değerlendir: profilin bir özelliğini bozan satırı işaretle ve hangi özelliği bozduğunu söyle.

**Bu turdan sonra:** Ses düzeltmeleri yeni bir belirsizlik yaratmasın diye açıklık turuna dön.

### 3. tur: Ee, yani?

**Odak:** Her iddia "Bu neden umurumda olsun?" sorusuna cevap veriyor mu?

**Bakılacaklar:**
- Faydası söylenmemiş özellikler
- Sonucu gösterilmemiş iddialar
- Okurun hayatına bağlanmayan cümleler
- Eksik "bu sayede..." köprüleri

**"Ee, yani?" testi:**
Her cümleden sonra okurun yerine "Ee, yani?" diye sor. Metin bu soruya daha derin bir faydayla cevap vermiyorsa üzerinde çalışılmalı.

❌ "Platformumuz yapay zekâ destekli analiz altyapısı kullanır."
*Ee, yani?*
✅ "Satış verindeki düşüşü sen fark etmeden haber verir; hangi ürünü yeniden sipariş edeceğine haftalık raporu beklemeden karar verirsin."

**Sık görülen boşluklar:**
- Faydaya bağlanmamış özellik listeleri
- Kulağa etkileyici gelen ama bir şey söylemeyen iddialar
- Sonucu olmayan teknik yetenekler
- Okura bir yararı olmayan şirket başarıları ("2015'ten beri sektördeyiz")

**Süreç:** Her iddiada gerçekten "Ee, yani?" diye sor, cevabı eksik olanları işaretle, fayda köprüsünü ekle ve faydanın okurun gerçek isteğine bağlandığını kontrol et.

**Bu turdan sonra:** Önce ses ve tona, sonra açıklığa dön.

### 4. tur: Kanıtla

**Odak:** Her iddianın arkasında kanıt var mı?

**Bakılacaklar:**
- Dayanaksız iddialar
- Eksik sosyal kanıt
- Desteksiz kesin yargılar
- Kanıtsız "en iyi", "lider", "Türkiye'nin 1 numarası"

**Aranacak kanıt türleri:**
- Adı ve ayrıntısı olan müşteri yorumları
- Vaka örnekleri
- İstatistik ve veriler
- Bağımsız kuruluş onayları, test raporları, sertifikalar
- Garanti ve riski üstlenen teklifler
- Müşteri logoları
- Puanlar: uygulama mağazası, pazaryeri mağaza puanı, Google Yorumları

**Sık görülen kanıt açıkları:**
- "Binlerce işletmenin tercihi" (hangi binlerce?)
- "Sektörün lideri" (kime göre?)
- "Müşterilerimiz bize bayılıyor" (onların ağzından göster)
- Ayrıntısız sonuç iddiaları

**Süreç:** Kanıt gerektiren her iddiayı bul ve kanıtın yakında olup olmadığına bak. Desteksiz iddia için kanıt eklemeyi veya iddiayı yumuşatmayı öner; kanıt yoksa uydurma, `[GEREKLİ: kanıt]` diye işaretle.

**Türkiye'de bu bir üslup meselesinden fazlasıdır.** Kısa özet: Reklam veren iddialarının doğruluğunu kanıtlamakla yükümlüdür; "en iyi", "en ucuz" ve yüzdeli üstünlük iddiaları belge ister. Rakiple karşılaştırma ancak sıkı koşullarla yapılabilir; güvenli yol, rakip yerine eski yöntemle ("Excel", "defter", "elle takip") kıyaslamaktır. Reklamda kullanılan müşteri yorumu gerçek bir alıcıdan gelmeli; müşterinin adı ve fotoğrafı kişisel veridir; kullanmak için KVKK'daki bir hukuki sebep gerekir, güvenli yol kişiyi aydınlatıp bu kullanım için ayrı açık rızasını almak ve ispatlanabilir biçimde saklamaktır. Ayrıntı ve kaynak: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` ve `references/kvkk.md`. Bu bilgiler hukuki tavsiye değildir.

**Bu turdan sonra:** "Ee, yani?", ses ve ton, ardından açıklık turuna dön.

### 5. tur: Somutluk

**Odak:** Metin ikna edecek kadar somut mu?

**Bakılacaklar:**
- Belirsiz fiiller ("iyileştir", "geliştir", "optimize et", "kolaylaştır")
- Herkes için yazılmış olabilecek genel cümleler
- Uydurulmuş gibi duran yuvarlak sayılar
- Metni gerçek kılacak eksik ayrıntılar

**Somutlaştırma örnekleri:**

| Belirsiz | Somut |
|---|---|
| Zaman kazan | Her hafta 4 saat kazan |
| Pek çok müşteri | 2.847 ekip |
| Hızlı sonuç | 14 günde sonuç |
| İş akışını iyileştir | Rapor hazırlama süreni yarıya indir |
| Hızlı kargo | Saat 15.00'e kadar verilen sipariş aynı gün kargoda |
| İyi destek | 2 saat içinde cevap |

Tablodaki sayılar örnektir; yalnız gerçek ve kanıtlanabilir olanı yaz. Sayı yazımı da TDK'ye uymalı: binlik ayırıcı nokta (2.847), ondalık ayırıcı virgül (4,5), saat noktayla (15.00). Ayrıntı: [references/tdk-yazim-denetimi.md](references/tdk-yazim-denetimi.md#sayılar-para-yüzde-ve-birimler).

**Sık görülen somutluk sorunları:**
- İsimlerin yapması gereken işi sıfatlara yüklemek
- Ölçüsü verilmemiş faydalar
- Süresi belirtilmemiş sonuçlar
- Örneği olmayan iddialar

**Süreç:** Belirsiz kelimeleri işaretle ve "Bu daha somut olabilir mi?" diye sor. Sayı, süre veya örnek ekle; somutlaştırılamayan içeriği çıkar, çünkü büyük olasılıkla dolgudur.

**Bu turdan sonra:** Kanıtla, "Ee, yani?", ses ve ton, ardından açıklık turuna dön.

### 6. tur: Duygu

**Odak:** Metin okura bir şey hissettiriyor mu?

**Bakılacaklar:**
- Düz, bilgi veren dil
- Eksik duygusal tetikleyiciler
- Adı geçen ama hissettirilmeyen acı noktaları
- Söylenen ama canlandırılmayan istekler

**Düşünülecek duygusal boyutlar:**
- Bugünkü durumun sıkıntısı (kargonun nerede olduğunu bilmemek, ay sonu fatura telaşı)
- Alternatiflerden duyulan bıkkınlık
- Kaçırma korkusu (yalnız gerçekse; sahte aciliyet aşağıda)
- Dönüşüm isteği
- Akıllıca bir seçim yapmanın gururu
- Sorunun çözülmesinin rahatlığı

**Duyguyu güçlendirme teknikleri:**
- "Önce" hâlini canlı anlat
- Duyulara seslenen dil kullan
- Kısa hikâyeler anlat
- Ortak deneyimlere değin
- Düşündüren sorular sor (okurun sorusu; kendi iddiana etiket yapıştıran soru değil)

**Süreç:** Metin seni harekete geçiriyor mu diye oku. Okura dokunması gereken düz bölümleri bul, içtenliği koruyarak duygusal doku ekle ve duygunun manipülasyona değil mesaja hizmet ettiğinden emin ol.

Gerçek olmayan "son gün", "yalnız bugün", "son 3 ürün" ifadeleri haksız ticari uygulama sayılabilir; düzeltirken sahte aciliyet ekleme, varsa işaretle (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`; hukuki tavsiye değildir).

**Bu turdan sonra:** Somutluk, kanıtla, "Ee, yani?", ses ve ton, ardından açıklık turuna dön.

### 7. tur: Sıfır risk

**Odak:** Eyleme giden yoldaki bütün engeller kalktı mı?

**Bakılacaklar:**
- CTA (harekete geçirici çağrı: düğme veya bağlantıdaki eylem çağrısı) yakınındaki sürtünme
- Cevaplanmamış itirazlar
- Eksik güven işaretleri
- Belirsiz sonraki adım
- Gizli maliyetler veya sürprizler (kargo ücreti, KDV hariç fiyat, deneme sonunda otomatik ücretlendirme)

**Aranacak risk azaltıcılar:**
- Para iade garantisi
- Ücretsiz deneme
- "Kart bilgisi istemiyoruz"
- İptalin nasıl yapıldığının açıkça yazılması
- CTA yanında sosyal kanıt
- Sonra ne olacağının net anlatımı
- Kargo, iade ve taksit bilgisi (e-ticarette düğmenin hemen yanında)
- Kişisel verilerin nasıl kullanılacağına dair güvence

**Sık görülen risk sorunları:**
- Güven kazanmadan bağlılık isteyen CTA
- Dile getirilip cevaplanmayan itirazlar
- Şüphe yaratan küçük yazılar
- Net bir sonraki adım yerine belirsiz "Bize ulaşın"

**Süreç:** CTA çevresine odaklan. Birinin tereddüt edebileceği her nedeni listele, metnin her birine cevap verip vermediğine bak ve gerekiyorsa riski üstlenen bir teklif veya güven işareti ekle.

**Risk azaltıcıları yazarken dikkat:** Kısa özet: "Ücretsiz" bir koşula bağlıysa (kart bilgisi, deneme sonunda ücretli plana geçiş, sepet tutarı) koşul ana mesajda yazılır. Kart bilgisi alıp kendiliğinden ücretli aboneliğe geçiren kurguya "ücretsiz deneme" demek Reklam Kurulu kararlarında yanıltıcı bulundu; düzeltirken "İlk ay ücretsiz, sonra aylık X TL" gibi aboneliğin başladığını söyleyen dile çevir (`references/tuketici-ve-abonelik.md` bölüm 12). Yasanın zaten tanıdığı cayma ve iptal hakkı "size özel güvence" diye pazarlanmaz; markanın kendi ek garantisi yasal haktan ayrı yazılır. İptal yöntemi, abonelik başlatma yönteminden daha zor gösterilmez. Ayrıntı ve kaynak: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` ve `references/tuketici-ve-abonelik.md`; fiyat ve taksit gösterimi için `references/indirim-ve-fiyat.md`. Bu bilgiler hukuki tavsiye değildir.

**Bu turdan sonra:** Bütün turlardan son bir kez geç: duygu, somutluk, kanıtla, "Ee, yani?", ses ve ton, açıklık.

---

## Uzman paneli puanlaması

Lansman metni, fiyat sayfası ve yüksek trafikli açılış sayfası gibi önemli metinlerde, yedi turdan sonra ek kalite kapısı olarak metne uygun 3-5 uzman persona kur. Her biri kendi alanında 1-10 arası puan verip somut eleştiri yazsın; en düşük puanlı alandan başlayarak düzelt ve her persona en az 7, ortalama en az 8 olana kadar yeniden puanla. Panel önerileri (açılış sayfası, e-posta, satış sayfası, ürün kartı), puanlama ölçeği ve ne zaman kullanılacağı: [references/uzman-paneli.md](references/uzman-paneli.md).

---

## Hızlı kontroller

Yedi turun tamamı gerekmediğinde daha hızlı inceleme için.

### Kelime düzeyi

**Bunları çıkar:**
- Çok, gerçekten, son derece, inanılmaz, oldukça (zayıf pekiştirmeler)
- Aslında, temelde, açıkçası, bir şekilde (dolgu)
- "-mek amacıyla", "-mek suretiyle" ("-mek için", "-erek" yeter)
- Fazladan "olarak" ve "bir" ("Ekip olarak biz", "hızlı bir şekilde")
- Şey, şeyler (belirsiz)

**Bunları değiştir:**

| Ağır | Sade |
|---|---|
| Gerçekleştirmek | Yapmak ya da asıl fiil ("ödemeyi gerçekleştir" → "öde") |
| İstifade etmek | Kullanmak, yararlanmak |
| Temin etmek | Almak, bulmak |
| Olanak tanımak, imkân sunmak | Asıl fiil: "... yapabilirsin" |

**Yerine olguyu yaz** (eş anlamlıyla değiştirmek yalnız yeni bir koku üretir):

| Belirsiz | Yerine yazılacak olgu |
|---|---|
| Yenilikçi / son teknoloji | Alternatiflerin yapmadığı, onun yaptığı şey |
| Güçlü (altyapı) | Kesintisiz çalışma oranı, kaldırdığı yük veya karşıladığı hata durumu |
| Sorunsuz (entegrasyon) | Gerçek kurulum adımı sayısı veya süresi |

**Dikkat et:**
- Zarflar (çoğu gereksiz)
- Edilgen ve bürokratik yapı ("ekibimiz tarafından hazırlanmaktadır" → "hazırlıyoruz")
- Adlaştırma (fiil yerine isim + yardımcı fiil: "değerlendirme yapmak" → "değerlendirmek", "kontrol işlemini gerçekleştirmek" → "kontrol etmek")

Daha geniş liste: [references/sade-turkce.md](references/sade-turkce.md)

### Cümle düzeyi

- Cümle başına tek fikir
- Cümle uzunluğunu çeşitlendir (kısa ve uzun karışık)
- Önemli bilgiyi öne al; uzun cümlede yüklemi bekletme, gerekirse böl
- Cümle başına en fazla üç bağlaç
- Genellikle 20 kelimeyi geçmesin (Türkçe kelimeler ek aldığı için aynı şeyi İngilizceden daha az kelimeyle söyler)
- Uzun isim tamlaması zincirlerini çöz ("müşteri memnuniyeti odaklı hizmet kalitesi artırma süreci")

### Paragraf düzeyi

- Paragraf başına tek konu
- Kısa paragraflar (web için 2-4 cümle; mobilde ekranın yarısını geçmesin)
- Güçlü açılış cümleleri
- Paragraflar arasında mantıklı akış
- Taranabilirlik için boşluk

### Yapay zekâ kokusu kontrolü

Her düzeltmede, turlardan sonra uygula. Yapay zekâ kokusunu fark eden okur, çevresindeki iddialardan da şüphelenir. Bir cümleyi ele veren şey çoğu zaman tek bir kelimeden çok cümlenin biçimidir. Kalıp adları ve kurallar `pazarlama:metin-yazarligi` → `references/yapay-zeka-kokusu.md` ile aynıdır; tam kara liste ve örnekler oradadır.

**Her örneğini düzelt:**

| Kalıp | Örnek | Düzeltme |
|---|---|---|
| Karşıtlık açılışı | "Bu bir uygulama değil, bir alışkanlık." "Sadece X değil, aynı zamanda Y." "Fikirler kötü olduğu için değil. Yazılımcı gerektirdiği için." | Y'yi gerekçesiyle doğrudan söyle |
| Olumsuzlama listesi | "Ne kurulum görüşmesi, ne şablon, ne de bilgi işlemi beklemek." | Ne olduğunu söyle; önemliyse tek bir yokluğu CTA yanında tut ("Kart bilgisi istemiyoruz") |
| Kuyruklu cümle | "Raporlar elindeki veriden çekilir, dışa aktarma yok, tablo yok." / "Takvimini eşitler, hiçbir şeyin gözden kaçmamasını sağlayarak." | Cümleyi iddiada bitir, faydaya kendi cümlesini ver |
| Kendi sorup kendi cevaplama | "Sonuç mu? 3 kat hız." | Soruyu sil, cevabı tut |
| İki nokta ile açıklama | "En güzel yanı: kendi kendine öğreniyor." | Düz bir cümle yaz |
| Kalıp açılış ve ifadeler | "Günümüzün hızla değişen dünyasında", "İster X olun ister Y", "İşin aslı şu", "X'e veda edin", "Yeniden tanımlanan X", "X'in gücünü keşfedin" | Kes; okurun sorunuyla veya olguyla aç |
| Kısa metinde uzun çizgi | Başlık, alt başlık, CTA, reklam, sosyal medya paylaşımı, konu satırı (uzun metinde sayfa başına en fazla 1-2) | Nokta, virgül veya iki nokta |

**Sınırla:** bölüm başına (bir hero, bir sayfa bölümü veya kısa bir paylaşım) en fazla bir eksiltili cümle ve bir üçlü liste. "Sorunsuz", "güçlü", "kusursuz", "kolaylaştırmak" ve "güçlendirmek" kelimelerini yer tutucu say: yapabildiğin yerde temsil ettikleri olguyla değiştir; bir paragrafta iki tanesi varsa paragrafı yeniden yaz.

**Nasıl düzeltilir:** Olgulara dön (mekanizma, sayı, müşteri veya adım) ve cümleyi onlardan yeniden kur. Eş anlamlı kelimeyle değiştirmek yeni kokular üretir. Olgu elinde yoksa uydurma, `[GEREKLİ: ...]` diye işaretle. Markanın dil düzeyini koru: somut bir iddiada bulunan resmî bir cümle sorun değildir.

**Bunlara dokunma:** SSS soruları, CTA yanındaki tek bir "Kart bilgisi istemiyoruz", gerçekten üç özellik varsa üçlü liste ve virgülden sonra yeni bir olgu ekleyen yan cümle ("İçe aktarma her gece çalışır, var olan müşteri kodların korunur").

### Çeviri kokusu kontrolü

Türkçede kokunun ikinci kaynağı İngilizceden birebir aktarılmış yapılar ve resmî yazışma dilidir. Tek başına çoğu yanlış değildir; art arda geldiğinde metni hem yapay hem uzak gösterir. Hızlı tarama için metinde şunları ara ve her birini oku: "tarafından", "-mektedir / -maktadır", "gerçekleştir", "sağla", "sahip", "olarak", "bir şekilde", "ile ilgili olarak".

- **"Sahip olmak" ile tanıtma:** "Geniş bir ürün yelpazesine sahibiz." → "300 çeşit kahve satıyoruz."
- **İsim + "gerçekleştirmek / sağlamak":** "Hızlı teslimat sağlıyoruz." → "Siparişin ertesi gün kargoda."
- **Bürokratik edilgen dil:** "Tarafınıza iletilmiştir." → "Sana gönderdik."
- **Birebir çeviri kalıplar:** "Çekinmeden bizimle iletişime geçin." "Keyfini çıkarın." "Deneyimleyin." → "Sorun olursa WhatsApp'tan yaz." ya da hiçbir şey; sayfa CTA ile bitebilir.
- **Değişkene ve marka adına ek:** "{ad}'ın siparişi" → "Siparişin hazır, {ad}". Değişkene gelen ek, ada göre yanlış ünlüyle okunabilir.

Tam liste ve kural türleri (yasak / sınırlı): `pazarlama:metin-yazarligi` → `references/yapay-zeka-kokusu.md`, "Türkçeye özgü: çeviri kokan yapılar" bölümü. Kelime düzeyinde sade karşılıklar ve İngilizceden aktarılmış kalıplar: [references/sade-turkce.md](references/sade-turkce.md).

---

## TDK yazım ve noktalama turu

Son tur budur: içerik ve üslup oturduktan sonra yazımı denetle, yoksa sonraki düzeltmeler yeni hatalar getirir. Kurallar Türk Dil Kurumunun (TDK) Yazım Kılavuzu'ndaki resmî "Yazım Kuralları" sayfalarına dayanır; her kuralın kaynağı ve örnekleri [references/tdk-yazim-denetimi.md](references/tdk-yazim-denetimi.md) dosyasında.

En sık yakalananlar:

| Konu | Kontrol | ❌ | ✅ |
|---|---|---|---|
| Bağlaç de/da | Ayrı yazılır, kesmeyle ayrılmaz, "te/ta" olmaz | "Sende dene", "Kargo'da ücretsiz", "Yada" | "Sen de dene", "Kargo da ücretsiz", "Ya da" |
| Bağlaç ki | Ayrı yazılır; "belki, çünkü, hâlbuki, mademki, meğerki, oysaki, sanki" bitişik | "Demekki", "Unutmaki" | "Demek ki", "Unutma ki" |
| Soru eki mı/mi | Ayrı yazılır, sonraki ekler ona bitişir | "Hazırmısın?", "Kargon geldimi?" | "Hazır mısın?", "Kargon geldi mi?" |
| Kesme işareti | Özel ada, kısaltmaya ve rakama gelen ek kesmeyle ayrılır; kurum adına gelen ek ayrılmaz | "Türkiyenin", "KDVye", "2026da", "Ticaret Bakanlığı'na" | "Türkiye'nin", "KDV'ye", "2026'da", "Ticaret Bakanlığına" |
| Büyük harf | Belirli tarihteki ay ve gün adı büyük, genel kullanımda küçük; bayram adları büyük | "29 ekim", "Her Cuma kargo" | "29 Ekim", "Her cuma kargo" |
| Sayılar | Binlik nokta, ondalık virgül, yüzde işareti bitişik ve önde | "1,299.90 TL", "% 20", "20%" | "1.299,90 TL", "%20" |
| Saat ve tarih | Saat noktayla, tarih noktayla veya ay adı yazıyla | "17:30'da" (gövde metninde), "30.Kasım.2026" | "17.30'da", "30.11.2026", "30 Kasım 2026" |
| Düzeltme işareti | Anlam ayırt eden yerde ve ince "g, k"den sonra kullanılır; sözlükte doğrula | "KDV dahil", "Hala bekliyorsan" (henüz anlamında), "Kar marjı" | "KDV dâhil", "Hâlâ bekliyorsan", "Kâr marjı" |
| Noktalama | "ve"den önce virgül konmaz; üç nokta üç noktadır; iki noktadan sonra tam cümle büyük harfle başlar | "Hızlı, ve güvenli", "Yakında.." | "Hızlı ve güvenli", "Yakında..." |

Arayüzde saatin iki nokta üst üsteyle (17:30) gösterilmesi yaygın bir tasarım tercihidir; TDK örnekleri noktayı kullanır. Gövde metninde TDK'ye uy, arayüzde tek bir biçim seç ve her yerde aynı kullan.

Kılavuzda bulamadığın veya emin olmadığın her yazımı ezberden düzeltme: kelimeyi TDK'nin Güncel Türkçe Sözlük'ünde ([sozluk.gov.tr](https://sozluk.gov.tr/)) ara, bulamazsan kullanıcıya "kontrol edilmeli" diye bildir.

---

## Düzeltme kontrol listesi

Düzeltmeleri teslim etmeden önceki son kalite kontrolü için [references/kontrol-listesi.md](references/kontrol-listesi.md) dosyasındaki tam listeyi uygula: başlamadan önce yapılacaklar, yedi tur, yapay zekâ ve çeviri kokusu, TDK yazım turu ve son kontroller.

## Sık görülen sorunlar ve düzeltmeleri

| Sorun | Belirti | Düzeltme |
|---|---|---|
| Özellik duvarı | Ürünün ne yaptığının listesi var, neden önemli olduğu yok | Her özellikten sonra "bu sayede..." diye sor ve faydaya köprü kur |
| Kurumsal dil | "Sinerji yaratarak süreçlerinizi optimize ediyoruz", "hizmet kalitemizi en üst düzeye taşımaktayız" | "Bir insan bunu nasıl söylerdi?" diye sor ve o kelimeleri kullan |
| Zayıf açılış | Şirket tarihiyle veya belirsiz cümlelerle başlamak ("1998'den beri sektörde...") | Okurun sorunuyla veya istediği sonuçla aç |
| Gömülü CTA | İstek çok uzun bir hazırlıktan sonra geliyor ya da net değil | CTA'yı belirgin yap, erken göster ve tekrarla |
| Kanıt yok | Kanıtı olmayan "Müşterilerimiz bize bayılıyor" | Somut müşteri yorumu, sayı veya vaka örneği ekle; yoksa `[GEREKLİ: kanıt]` |
| Genel iddialar | "İşletmelerin büyümesine yardımcı oluyoruz" | Kimin, nasıl ve ne kadar büyüdüğünü söyle |
| Karışık kitle | Metin herkese seslenmeye çalışıyor, kimseye dokunmuyor | Tek bir kitle seç ve doğrudan ona yaz |
| Yapay zekâ yazmış gibi okunuyor | "X değil, Y" karşıtlıkları, "ne X ne Y ne de Z" listeleri, virgülle uzayan kuyruklu cümleler, kalıp açılışlar | Yukarıdaki yapay zekâ kokusu kontrolünü uygula ve bu cümleleri altlarındaki olgulardan yeniden yaz |
| Çeviri gibi okunuyor | "tarafından", "-mektedir", "gerçekleştirmek", "sahip olmak" yığılmış; "Çekinmeden bizimle iletişime geçin" | Çeviri kokusu kontrolünü uygula; asıl fiili ve etken çatıyı kullan |
| Hitap karışıklığı | Başlık "sen", form ve hata metinleri "siz" | Bağlam dosyasındaki hitabı her yere uygula; hazır tema metinlerini de tara |
| Özellik yığını | Her yetenek sayılmış, okur boğuluyor | Kitle için en önemli 3-5 faydaya odaklan |

## Turlarla birlikte çalışma

Yazarla birlikte düzeltirken:

1. **Bir tur yap ve bulguları göster:** Ne bulduğunu ve neden sorun olduğunu söyle
2. **Somut düzeltme öner:** Yalnız sorunu gösterme, çözüm de sun
3. **Güncel metni iste:** Son kararı yazar versin
4. **Önceki turları yeniden kontrol et:** Her düzeltme turundan sonra önceki turlara bak
5. **Temizlenene kadar tekrarla:** Bir tam tur yeni sorun bulmayana kadar devam et

Bu döngü, her düzeltmenin yeni bir sorun yaratmamasını sağlar ve metnin sahibinin yazar olduğunu unutmaz.

### Çıktı biçimi

- **Nokta düzeltme (C):** Yalnız değişen satırlar, her biri için tek satırlık gerekçe; seçim yakınsa bir alternatif. Başka yerde ciddi bir sorun (yanlış bir iddia, bozuk bir CTA) gördüysen sonda tek satırla söyle, istenmeden düzeltme.
- **Tam düzeltme (A, B):** Önce düzeltilmiş metin, sonra her önemli değişiklik için hangi tura veya ses kuralına hizmet ettiğini söyleyen bir satır. Sıradan yazım düzeltmeleri için gerekçe yazma, sayısını ver ("12 yazım düzeltmesi: de/da, kesme işareti, sayı biçimi").
- **Açık işler:** `[GEREKLİ: ...]` işaretlerinin listesi (hangi kanıt, sayı veya izin eksik) ve mevzuat nedeniyle yumuşatılan veya çıkarılan iddialar.

## İçerik yenileme

Düzeltme yalnız yeni metin için değildir. Yayındaki sayfalar zamanla eskir: güncelliğini yitirmiş istatistikler, bayatlamış örnekler, kaymış marka sesi. Trafik düşüyorsa, veriler eskidiyse veya ürün değiştiyse içerik yenileme yöntemini kullan. Türkiye'de enflasyon nedeniyle TL tutarları özellikle hızlı eskir; yenilemede her fiyatı kontrol et.

**Arama sonuçlarına göre boşluk analizi, tam yenileme kontrol listesi, yenile mi baştan yaz mı tablosu ve yenileme sıklığı için:** [references/icerik-yenileme.md](references/icerik-yenileme.md)

## Göreve özel sorular

1. Bu metnin amacı ne? (Bilinirlik, dönüşüm, elde tutma)
2. Okurun hangi eylemi yapmasını istiyorsun?
3. Belirli endişeler veya bilinen sorunlar var mı?
4. Elinde hangi kanıtlar var?
5. Bu yeni bir metin mi, yoksa var olan bir içeriğin yenilenmesi mi?
6. Hitap sen mi, siz mi? (Bağlam dosyasında yoksa)

## Referanslar

- [Sade Türkçe](references/sade-turkce.md): Ağır, resmî ve çeviri kokan kelimelerin sade karşılıkları
- [TDK yazım denetimi](references/tdk-yazim-denetimi.md): de/da, ki, -mi, kesme işareti, büyük harf, sayı, birim, tarih, saat ve noktalama; her kural resmî kaynağıyla
- [İçerik yenileme](references/icerik-yenileme.md): Arama sonuçlarına göre boşluk analizi, tam kontrol listesi, yenile mi baştan yaz mı tablosu, yenileme sıklığı
- [Kontrol listesi](references/kontrol-listesi.md): Mod seçimi, yedi tur, yapay zekâ ve çeviri kokusu, TDK yazım turu için tam kalite kontrolü
- [Uzman paneli](references/uzman-paneli.md): Önemli metinler için persona panelleri ve puanlama ölçeği

## İlgili skill'ler

- **`pazarlama:metin-yazarligi`**: Sıfırdan yeni metin yazmak (ilk taslak bitince düzeltme için bu skill'e dön); tam yapay zekâ kokusu listesi
- **`pazarlama:donusum-optimizasyonu`**: Metnin ötesinde sayfa yapısı ve dönüşüm sorunları
- **`pazarlama:eposta-akislari`**: E-posta akışları ve e-postaya özgü kokular
- **`pazarlama:urun-pazarlama`**: Bağlam dosyası, müşteri dili, sen/siz kararı ve ses profili
- **`pazarlama:pazarlama-psikolojisi`**: Bazı düzeltmelerin dönüşümü neden artırdığını anlamak
- **`pazarlama:ab-testi`**: Metin varyasyonlarını test etmek
- **`pazarlama:pazarlama-mevzuati`**: Reklam iddiaları, "ücretsiz" ve indirim ifadeleri, fiyat gösterimi, müşteri yorumları

## Hangi iş hangi skill

| İş | Kullanılacak skill |
|---|---|
| Sıfırdan sayfa metni yazmak | `pazarlama:metin-yazarligi` |
| Var olan metni incelemek ve iyileştirmek | `pazarlama:metin-duzeltme` (bu skill) |
| Az önce yazdığın metni düzeltmek | `pazarlama:metin-duzeltme` (bu skill) |
| Yazım ve noktalamayı TDK'ye göre denetlemek | `pazarlama:metin-duzeltme` (bu skill) |
| Sayfanın yapısında veya stratejisinde değişiklik | `pazarlama:donusum-optimizasyonu` |

## Uyarlama notları

Evrensel bölümler (mod seçimi, yedi tur, uzman paneli, hızlı kontroller, yapay zekâ kokusu kontrolü, sık görülen sorunlar, turlarla çalışma, içerik yenileme, göreve özel sorular) Türkçe yeniden yazıldı; bağlam dosyası `.agents/urun-pazarlama.md` oldu; "So What" turu "Ee, yani?" adıyla ve Türkçe örneklerle kuruldu; İngilizce kelime listeleri (very, utilize, leverage, in order to) Türkçe dolgu, ağır kelime ve adlaştırma örnekleriyle değiştirildi; cümle sınırı 25 yerine 20 kelime oldu (`pazarlama:metin-yazarligi` öz kontrolüyle uyumlu); yapay zekâ kokusu kontrolü `pazarlama:metin-yazarligi` → `references/yapay-zeka-kokusu.md` ile aynı kalıp adlarıyla yazıldı ve ikinci bir liste kurulmadı; Türkiye için "Çeviri kokusu kontrolü", "TDK yazım ve noktalama turu" (resmî TDK sayfalarına dayanan yeni `references/tdk-yazim-denetimi.md`), hitap karışıklığı, "Çıktı biçimi" ve kanıt, aciliyet ve risk azaltıcı turlarına `pazarlama:pazarlama-mevzuati` bağlantılı kısa mevzuat notları eklendi; `[NEED: ...]` işareti `[GEREKLİ: ...]` oldu; referanslar Türkçe adlarla uyarlandı (`checklist.md` → `kontrol-listesi.md`, `content-refresh.md` → `icerik-yenileme.md`, `plain-english-alternatives.md` → `sade-turkce.md`; İngilizce sade dil kaynaklarına dayanan A-Z listesi Türkçe için yeniden kuruldu); satır sınırı için uzman paneli ayrıntısı yeni `references/uzman-paneli.md` dosyasına taşındı (ürün kartı paneli ve mevzuat gözüyle okuyan persona eklendi), sık görülen sorunlar tabloya çevrildi; Profound ve Wispr Flow atfı "(İngilizce)" notuyla korundu; `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — copy-editing v2.2.4 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
