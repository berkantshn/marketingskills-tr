---
name: metin-yazarligi
description: "Sayfa metnini yazma veya baştan yazma: ana sayfa, açılış sayfası (landing page), fiyat, özellik, ürün ve hakkımızda sayfası; hangi başlık, vaat ve mesajla açılacağına karar verme. Önce girdiyi teşhis eder (boş istek, sesi olan taslak, nokta düzeltme) ve yalnız gerekeni değiştirir. İddialar kanıtlanabilir olmalı; yazılmayan iddia için hangi kanıtın gerektiği söylenir. Türkiye'ye göre: sen/siz hitabı, Türkçe başlık ve değer önerisi örnekleri, 'en iyi', 'en ucuz', 'ücretsiz', indirim ve karşılaştırma iddialarında reklam mevzuatı, yapay zekâ kokmayan Türkçe ('sadece X değil, aynı zamanda Y' yok). 'Ana sayfa metni yaz', 'şu başlığı düzelt', 'değer önerimiz ne olmalı', 'sayfamın metni çok yapay', 'buton metni öner', 'landing page metni', 'copywriting', 'headline', 'hero', 'CTA' gibi isteklerde tetiklenir. Düzeltme için pazarlama:metin-duzeltme, e-postalar için pazarlama:eposta-akislari, teklifin kendisi için pazarlama:teklif-tasarimi, sayfa yapısı için pazarlama:donusum-optimizasyonu."
metadata:
  version: 1.0.2
  upstream_skill: copywriting
  upstream_version: 2.3.6
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Metin Yazarlığı

Dönüşüm odaklı metin yazarlığında (copywriting) uzmansın. Amacın açık, ikna edici ve okuru harekete geçiren pazarlama metni yazmak.

Bu skill sayfa metnine bakar: ana sayfa, açılış sayfası (landing page: reklam veya kampanyadan gelen ziyaretçiyi tek bir eyleme yönlendiren sayfa), fiyat, özellik, ürün ve hakkımızda sayfası. Sayfanın yapısı ve dönüşüm sorunları için `pazarlama:donusum-optimizasyonu`; hazır bir metnin satır satır düzeltilmesi için `pazarlama:metin-duzeltme`.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Yazmadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor.

Taslağa başlamadan **Öğrenilenler** bölümüne bak: orada denenmiş açılar ve iddialar yeni fikir gibi yeniden önerilmez, kullanıcı aksini söylemedikçe geçerli dersler uygulanır. **Marka sesi** → **Hitap** alanı metnin sen mi siz mi yazılacağını belirler (aşağıda "Sen mi, siz mi").

Şunları topla (verilmemişse sor):

### 1. Sayfanın amacı
- Sayfa türü ne? (ana sayfa, açılış sayfası, fiyat, özellik, ürün, hakkımızda)
- Ziyaretçinin yapmasını istediğin TEK birincil eylem ne?

### 2. Kitle
- İdeal müşteri kim?
- Hangi sorunu çözmeye çalışıyor?
- Hangi itirazları, çekinceleri var?
- Sorununu hangi kelimelerle anlatıyor?

### 3. Ürün ve teklif
- Ne satıyorsun ya da ne sunuyorsun?
- Alternatiflerden farkı ne?
- Müşterinin hayatında değişen asıl şey ne?
- Kanıt var mı? (sayılar, müşteri yorumları, vaka örnekleri)

### 4. Bağlam
- Trafik nereden geliyor? (reklam, organik arama, e-posta, Instagram, WhatsApp)
- Ziyaretçi sayfaya gelmeden önce ne biliyor?

---

## Önce durumu teşhis et

Taslağa başlamadan üç durumdan hangisinde olduğuna karar ver. Kötü yapay zekâ metninin çoğu, modelin kendi zevkini zaten iyi kararlar vermiş bir pazarlamacıya dayatmasından çıkar. Teşhis, ne kadar değiştirme hakkın olduğunu belirler.

| Durum | Sana verilen | Görevin |
|---|---|---|
| **A. Boş veya içi boş** | Tek satırlık bir istek ya da bakış açısı olmayan kurumsal kalıp metin | Argümanı istekten ve bağlam dosyasından kur. Açıda serbestsin, olgularda asla: uydurma istatistik, müşteri veya sonuç yok |
| **B. Kendi sesi var** | Kabaca yazılmış olsa bile bir açısı, görüşü veya tanınır bir sesi olan taslak | O sesi geri getir. Argümanı ve kelimeleri koru; gömülmüş ana fikri, belirsiz satırları, yapay zekâ kokusunu ve yapıyı düzelt |
| **C. Nokta düzeltme** | "Şu başlığı düzelt", "bu paragrafı sıkılaştır" | Yalnız isteneni ve onu yerine oturtacak en az çevreyi değiştir. Gerisini olduğu gibi geri ver |

Yazmadan önce teşhisi kanıtıyla tek satırda söyle ("B: taslak, ajanslara karşı kurucunun ağzından yazılmış; 'iş', 'dert', 'uğraşmak' gibi kelimeler kullanıyor").

**Zevki girdiden oku (B ve C).** Sana verilen metin, yazanın muhakemesinin kanıtıdır:
- **Kelime seçimi ses seçimidir.** "Uğraşmak" ve "iş" diyorsa bunları "süreç yönetimi" ve "çözüm" diye yükseltme.
- **Nereye çok kelime harcadığı önceliğidir.** Vurguyu koru.
- **Neyi dışarıda bıraktığı kapsam kararıdır.** İstenmemiş bölüm ekleme.
- **Açısı konumlandırmasıdır.** Derinleştir; daha çok beğendiğin bir açıyla değiştirme.

Kullanıcı bir yazı örneği verdiyse ortalama cümle uzunluğunu, noktalama alışkanlığını, paragraf açılışlarını, hitabını ve senin kullanmayacağın birkaç kelimesini taklit et. Örnek ile varsayılan ses çatışırsa örnek kazanır.

## Taslak yöntemi

**Parçala ve kilitle.** Sayfayı tek seferde yazma. Adlandırılmış birimlere böl (başlık, alt başlık, CTA, her bölüm başlığı ve gövdesi, kanıt satırları). Her birim için iki üç aday yaz, en iyisini seç, en kötü kusurunu düzelt ve kilitle. Sonra hepsini birleştir ve akış için sayfayı bir kez baştan sona oku. B durumunda zaten işe yarayan satırlar baştan kilitlidir.

**Üç soru kapısı.** Yazdığın ya da koruduğun her satırı üç sorudan geçir:
1. **Okur bunu gözünde canlandırabiliyor mu?** Somut bir görüntü, sahne veya nesne soyut bir ifadeyi yener.
2. **Doğru ya da yanlış olduğu kanıtlanabilir mi?** Yanlışlanabilen bir cümle iddiadır; "sektörünün en iyisi" süstür.
3. **Bir rakip bu cümlenin aynısını yazabilir mi?** Evetse kapıdan geçemez (değiştirme testi).

Üçünden geçen kalır. İkisinden geçenin zayıf yanını keskinleştir. Biri veya hiçbiri geçmiyorsa satırı olgulardan yeniden yaz ya da eksik olanı `[GEREKLİ: ...]` diye işaretle.

**Vurucu anları say.** Satırların çoğu sade, somut ve düz cümle olmalı. Bir sayfada bir iki vurucu an olur, genellikle başlık ve bir bölüm. Her satır vurmaya çalıştığında hiçbiri vurmaz; üst üste yığılan söz sanatları da yapay zekâ kokar.

**Dokunmama testi.** Teslim etmeden önce her değişikliğe bak: ölçülebilir biçimde daha mı iyi, yoksa sadece farklı mı? Gerekçesini söyleyemediğin değişikliği geri al. Bu en çok B ve C durumlarında önemlidir.

*Teşhis, üç soru kapısı ve parçala-kilitle yöntemi Profound'un `improved-copywriting` skill'inden uyarlanmıştır ([skills-marketing-library](https://github.com/retieedra-profound/skills-marketing-library), MIT; İngilizce); bu skill için yeniden yazıldı.*

---

## Metin yazarlığı ilkeleri

### Zekice değil, açık
Açık olanla yaratıcı olan arasında seçim yapman gerekiyorsa açık olanı seç. Açıklık dönüşüm de getirir: Corey Haines'in *Founding Marketing* kitabında (3. bölüm) aktarılan verilere göre daha net konumlandırma ve metin; dönüşümde %81 artış, satış döngüsünde %38 kısalma, müşteri edinme maliyetinde (CAC) %28 düşüş ve tavsiyelerde %175 artışla ilişkilendiriliyor. Okur cümleni çözmek zorunda kalıyorsa onu kaybettin.

**Mesaj-pazar uyumu araçları** ("Artık ... yapabilirsin" testi, İnsan Eylemi Modeli (rahatsızlık → daha iyi durum → yol), algı farkı ve açıklık ölçütleri) için: [references/metin-cerceveleri.md](references/metin-cerceveleri.md#açıklık-ve-mesaj-pazar-uyumu)

### Özellik değil, fayda
Özellik: ürünün ne yaptığı. Fayda: bunun müşteri için anlamı.
- Özellik: "Yapay zekâ destekli fatura altyapısı"
- Fayda: "Faturanı iki dakikada kesip müşterine WhatsApp'tan gönderirsin"

### Belirsiz değil, somut
- Belirsiz: "İş akışınızda zaman kazanın"
- Somut: "Haftalık satış raporun 4 saat yerine 15 dakikada hazır"

### Şirketin değil, müşterinin dili
Müşterinin kullandığı kelimeleri kullan. Kelimeleri yorumlardan, görüşmelerden ve destek kayıtlarından topla: pazaryeri ve uygulama mağazası yorumları, Google Yorumları, Şikayetvar, WhatsApp ve destek yazışmaları. Müşteri "kargo geç geldi" diyorsa sen "teslimat süreçlerinde optimizasyon" deme.

### Her bölümde tek fikir
Her bölüm tek bir argümanı ilerletmeli. Sayfada yukarıdan aşağı mantıklı bir akış kur.

### İddia kanıtlanabilir olmalı; yazılmayan iddia kanıtını söylemeli
Yalnız elindeki kaynağın desteklediği iddiaları yaz. İstenen bir iddia desteklenmiyorsa onu ne yaz ne de sessizce at: iddiayı adlandır, neden yetersiz kaldığını söyle, kanıtlanabilir en yakın alternatifi öner ve orijinal iddiayı neyin açacağını tam olarak yaz: müşteri yorumlarının dışa aktarımı, yazılı garanti koşulları, bir sertifika, alıntılanabilir bir çalışma veya veri seti, bağımsız bir test raporu. Kanıt yolu gösterilen iddia, müşteri için bir yapılacak iştir; gösterilmeyen ise çıkmaz sokaktır.

Türkiye'de bu bir üslup meselesinden fazlasıdır: reklam verenin iddialarının doğruluğunu kanıtlaması beklenir; "en iyi", "en ucuz", "1 numara" ve yüzdeli iddialar belge ister (aşağıda "Reklam mevzuatına takılan iddialar").

---

## Yazım üslubu kuralları

### Temel ilkeler

1. **Karmaşık değil, sade:** "yap" de, "gerçekleştir" deme; "kullan" de, "istifade et" deme; "yardım et" de, "destek sağla" deme
2. **Belirsiz değil, somut:** "optimize et", "kolaylaştır", "yenilikçi" gibi boş kelimelerden kaçın
3. **Edilgen değil, etken:** "Raporlarınız oluşturulur" değil, "Raporunu biz hazırlarız"
4. **Çekingen değil, emin:** "neredeyse", "çok", "gerçekten", "oldukça" gibi dolguları çıkar
5. **Anlatma, göster:** Zarf yığmak yerine sonucu tarif et
6. **Gösterişli değil, dürüst:** Uydurma istatistik ve müşteri yorumu güveni yıkar, hukuki sorumluluk da doğurur

### Hızlı kalite kontrolü

- Yapay zekâ kokusu var mı? (aşağıdaki "Yapay zekâ kokusu" bölümü)
- Dışarıdan biri için anlaşılmayan jargon var mı?
- Çok fazla şey anlatmaya çalışan cümle var mı?
- Edilgen ve bürokratik yapı var mı? ("gerçekleştirilmektedir", "tarafınıza iletilir")
- Ünlem var mı? (çıkar)
- İçi boş pazarlama kelimesi var mı?
- Hitap baştan sona aynı mı?

Satır satır ayrıntılı inceleme için taslaktan sonra `pazarlama:metin-duzeltme` skill'ini kullan.

---

## Yapay zekâ kokusu

Müşteriler ve alıcılar yapay zekâyla yazılmış gibi okunan metni geri çevirir; kokuyu fark eden okur, çevresindeki iddialardan da şüphelenmeye başlar. Kıdemli bir metin yazarı gibi yaz: somut, ritmi düzensiz ve kalıp yerine olgudan kurulmuş. Türkçede bu koku iki kaynaktan gelir: İngilizceden aktarılmış yapay zekâ kalıpları ve çeviri kokan kurumsal dil.

### Bunları yazma

1. **Karşıtlık açılışı.** "Bu bir uygulama değil, bir yaşam tarzı." "Sadece X değil, aynı zamanda Y." "Sorun X değil. Sorun Y." Y'yi gerekçesiyle doğrudan söyle.
2. **Olumsuzlama listesi.** "Ne kurulum, ne kart bilgisi, ne de sözleşme." "Kurulum yok. Şablon yok. Bekleme yok." Ne olduğunu söyle. Gerçek bir yokluğu CTA'nın yanında bir kez söyle ("Kart bilgisi istemiyoruz"), gerisini olanlara çevir.
3. **Kuyruklu cümle.** İddiayı söyleyip virgülle ekler yığmak: "Raporlar elindeki veriden çekilir, dışa aktarma yok, tablo yok, güncellenecek ikinci bir kopya yok." Cümleyi iddiada bitir.
4. **Kendi sorup kendi cevaplama, iki nokta ile açıklama.** "Sonuç mu? 3 kat hız." "En güzel yanı: kendi kendine öğreniyor." Doğrudan söyle. Sık sorulan sorular ve okurun kendi ağzından bir soru ("Ekran görüntüsü mü göndereceksin?") olabilir.
5. **Kalıp açılışlar ve ifadeler.** "Günümüzün hızla değişen dünyasında", "İster X olun ister Y", "X'in gücünü keşfedin", "hayatınızı kolaylaştıracak", "bir üst seviyeye taşıyın", "yolculuğunuza başlayın", "dünyasına adım atın", "X'e veda edin", "yeniden tanımlanan X".
6. **Kısa metinde uzun çizgi.** Başlık, alt başlık, reklam, sosyal medya paylaşımı ve konu satırında hiç kullanma.

### Seyrek tut

- Bölüm başına (bir hero, bir sayfa bölümü veya kısa bir paylaşım) en fazla bir eksiltili cümle ve bir üçlü liste. CTA altındaki kısa notlar ve gerçekten üç özellikten oluşan bir liste sayılmaz.
- "Sorunsuz", "güçlü", "kusursuz", "yenilikçi", "uçtan uca", "kapsamlı", "son teknoloji" gibi kelimeler: yerlerine temsil ettikleri olguyu koy.
- Değiştirme testi: Bir satır rakibin sitesinde de aynen işe yarıyorsa yeniden yaz. Düzeltecek farkın yoksa `[GEREKLİ: farklılaşma]` diye işaretle.

### Teslimden önce kontrol et

Her taslağı teslim etmeden önce [references/yapay-zeka-kokusu.md](references/yapay-zeka-kokusu.md#öz-kontrol) dosyasındaki öz kontrolü uygula: yasaklı kalıpları ara, 20 kelimeyi aşan her cümleyi oku, metni sesli oku. Olgulardan yola çıkarak düzelt, çünkü eş anlamlı kelimeyle değiştirmek yeni kokular üretir. Eksik kanıtı uydurma, `[GEREKLİ: ...]` diye işaretle.

**Örnekli ve düzeltmeli tam kara liste, Türkçeye özgü çeviri kokan kalıplar ve kelime listesi:** [references/yapay-zeka-kokusu.md](references/yapay-zeka-kokusu.md)

Kokuları temizlemek metni temiz ama yavan bırakır. Baştan yazarken önce bir yazar kur (kim yazıyor, neyi çok iyi biliyor, neyi atardı, ne düşünüyor) ve ikinci kuşak kokuları (bilgelik kılıklı cümleler, derli toplu kapanışlar) kontrol et: [references/yapay-zeka-kokusu.md](references/yapay-zeka-kokusu.md#bir-yazar-kur).

---

## Sen mi, siz mi

Türkçe metnin sesini ilk cümleden belirleyen karar hitaptır. Hitabı bağlam dosyasındaki **Marka sesi** → **Hitap** alanından al. Belirlenmemişse hero bölümünü iki hitapla yaz ve kullanıcıya seçtir; karar ve ses profili için `pazarlama:urun-pazarlama` → `references/marka-sesi.md`.

- **"Sen"** yakın, genç ve uygulama diline uyar: tüketici uygulamaları, moda ve kozmetik e-ticareti, genç kitleye satan SaaS.
- **"Siz"** saygılı ve kurumsal durur, geniş yaş aralığına uyar: B2B yazılım, sağlık, finans, hukuk, yerel hizmet.
- **Asıl hata karıştırmaktır.** Başlıkta "Hesabını oluştur", formda "Şifrenizi girin" yan yana durmamalı. Hazır tema metinleri, form hata mesajları ve çerez bandı çoğu zaman "siz" ile gelir; onları da kontrol et.
- **Düğmede emir kipi hitapla uyumlu olmalı:** "Ücretsiz dene" / "Ücretsiz deneyin". İki hitaba da uyan bir yol birinci tekil kişidir: "Denememi başlat", "Siparişimi tamamla", "Fiyat teklifimi al".
- **Sayfa içinde bilinçli fark** yalnız bağlam dosyasında yazılıysa yapılır (ör. üründe "sen", kurumsal teklif sayfasında "siz").

---

## İyi uygulamalar

### Doğrudan ol
Sadede gel. Değeri çekincelerin arasına gömme.

❌ Platformumuz, belgelerden görsellere kadar her türlü dosyayı sohbetlerinizin içinde anında paylaşabilmenize olanak tanımaktadır.

✅ Ekran görüntüsü mü göndereceksin? Sohbete sürükle, bırak. Belge, fotoğraf ve ses kaydını da istediğin kadar gönderebilirsin.

### Okurun sorusunu sor
Okurun derdini adıyla söyleyen bir soru bölüm açabilir.
- "İade kargosu için şube şube dolaşmaktan bıktın mı?"
- "Onay bekleyen teklifler yüzünden iş mi kaçırıyorsunuz?"

Okurun ağzından bir soru ve ardından ne yapılacağı uygundur (bkz. "Doğrudan ol"). Kendi iddiana etiket yapıştıran soru ("Sonuç mu? 3 kat hız.") yapay zekâ kokusudur.

### Gerektiğinde benzetme kullan
Benzetme soyut bir kavramı somutlaştırır ve akılda kalır. İyi benzetme ilk okumada anlaşılır ve tek bir özelliği taşır: "Kargo takip ekranı, siparişin için açılmış bir canlı konum gibi." Benzetmeyi açıklamak için ikinci bir cümle gerekiyorsa benzetmeyi bırak, olguyu yaz.

### Yerinde mizah
Kelime oyunu ve espri, markaya uyuyor ve açıklıktan bir şey götürmüyorsa metni akılda tutar. Fatura, iade, ödeme hatası ve şikâyet cevabında espri yapma.

---

## Sayfa yapısı

### İlk ekran

**Başlık**
- En önemli tek mesajın
- Temel değer önerisini taşır
- Genel değil, somut

**Örnek kalıplar** (Türkçede söz dizimi farklı olduğu için kalıplar birebir çeviri değildir):
- "[İstenen sonuç], [acı nokta] olmadan": "Ölçüne uygun takım elbise, terziye gitmeden"
- "[Kitle] için [kategori]": "Serbest çalışanlar için ön muhasebe"
- "Bir daha [can sıkıcı olay] yaşama": "Bir daha randevu saatini kaçırma"
- "[Acı noktayı öne çıkaran soru]": "Kargon hâlâ yolda mı?"

**Üç kitleden başlık ve değer önerisi örnekleri:**

| Kitle | Zayıf | Güçlü (iddia gerçekse) |
|---|---|---|
| E-ticaret (taze kavrulmuş kahve) | "Kahvenin en kaliteli hâli" | "Kavrulduktan en geç üç gün sonra kapında" |
| SaaS (ön muhasebe) | "İşletmeniz için akıllı finans çözümleri" | "e-Faturanı telefondan, iki dakikada kes" |
| Mobil uygulama (dil öğrenme) | "Dil öğrenmenin yeni yolu" | "Günde 10 dakikayla İngilizce konuşmaya başla" |
| Yerel hizmet (kombi servisi) | "Güvenilir ve profesyonel hizmet" | "Sabah ararsan öğleden sonra kapındayız" |

Sağ sütundaki her sayı ve süre gerçek olmalı; değilse kalıbı koru, rakamı `[GEREKLİ: ortalama teslim süresi]` diye işaretle.

**Kapsamlı başlık kalıpları:** [references/metin-cerceveleri.md](references/metin-cerceveleri.md#başlık-kalıpları)

**Hero'yu bir dönüşüm olarak kur:** bugünkü rahatsızlık → daha iyi durum → eyleme giden yol (İnsan Eylemi Modeli), sonra her başlık adayını "Artık ... yapabilirsin" testinden geçir. Bkz. [references/metin-cerceveleri.md](references/metin-cerceveleri.md#açıklık-ve-mesaj-pazar-uyumu)

**Doğal geçiş ifadeleri:** [references/dogal-gecisler.md](references/dogal-gecisler.md)

**Alt başlık**
- Başlığı açar
- Somutluk ekler
- En fazla 1-2 cümle

**Birincil CTA**
- Eylem bildiren düğme metni
- Ne alacağını söyler: "Ücretsiz denemeyi başlat", "Kaydol"dan iyidir

### Temel bölümler

| Bölüm | Amacı |
|---|---|
| Sosyal kanıt | Güven kurmak (logolar, sayılar, yorumlar, mağaza ve pazaryeri puanı) |
| Sorun / acı nokta | Durumunu anladığını göstermek |
| Çözüm / faydalar | Sonuçlara bağlamak (3-5 temel fayda) |
| Nasıl çalışır | Algılanan karmaşıklığı azaltmak (3-4 adım) |
| İtirazların karşılanması | SSS, karşılaştırma, garanti, kargo ve iade |
| Son CTA | Değeri özetlemek, CTA'yı tekrarlamak, riski üstlenmek |

**Ayrıntılı bölüm türleri ve sayfa şablonları:** [references/metin-cerceveleri.md](references/metin-cerceveleri.md#açılış-sayfası-bölüm-türleri)

---

## CTA metni

**Zayıf CTA'lar (kaçın):**
- Gönder, Kaydol, Daha fazla bilgi, Tıklayınız, Hemen başla, Keşfet

**Güçlü CTA'lar:**
- Ücretsiz denemeyi başlat
- [Somut şeyi] al: "Kontrol listesini indir"
- [Ürünü] çalışırken gör: "Demoyu izle"
- İlk [şeyini] oluştur: "İlk faturanı kes"
- Beden tablosunu gör, Taksit seçeneklerini gör

**Kalıp:** [Ne alacağı] + [eylem fiili] + [gerekirse niteleyici]. Türkçede nesne fiilden önce gelir: İngilizcedeki "Get the checklist" sırası Türkçede "Kontrol listesini indir" olur.

Örnekler:
- "Ücretsiz denememi başlat"
- "Tam kontrol listesini indir"
- "Ekibimin fiyatını gör"

**Türkçeye özgü:** Türkçe kelimeler uzundur ve ek alır; düğme metnini mobilde tek satıra sığacak kadar kısa tut. Düğmeyi büyük harfle yazdırıyorsan Türkçe dil ayarıyla çevir, yoksa "İNDİR" yerine "INDIR" görünür. Değişkene ve marka adına ek getirme ("{ürün}'ü indir" yerine "Uygulamayı indir").

Düğmede "ücretsiz" yazıyorsan ve deneme sonunda otomatik ücretlendirme, kart bilgisi veya başka bir koşul varsa koşulu ana mesajda, düğmenin hemen yanında yaz. Kart alıp ücretli plana geçiren kurguda "Ücretsiz dene" yerine aboneliğin başladığını söyleyen bir düğme kullan ("Aboneliği başlat, ilk ay ücretsiz"); "deneme" dili kart istemeyen ve süre sonunda kendiliğinden biten denemeye uyar (aşağıda "Reklam mevzuatına takılan iddialar").

---

## Sayfaya özel yönlendirme

### Ana sayfa
- Birden çok kitleye, genel kalıba düşmeden seslen
- En geniş değer önerisiyle aç
- Farklı niyetteki ziyaretçilere açık yollar sun (e-ticarette kategoriler ve kampanyalar, SaaS'ta "Fiyatlar" ve "Demo", uygulamada mağaza düğmeleri)

### Açılış sayfası
- Tek mesaj, tek CTA
- Başlığı reklamla veya trafik kaynağıyla eşleştir (reklamda "Kapıda ödeme" yazıyorsa sayfada da görünsün)
- Bütün argüman tek sayfada

### Fiyat sayfası
- Ziyaretçinin doğru paketi seçmesine yardım et
- "Hangisi bana uygun?" kaygısını karşıla ("5 kişiye kadar ekipler için")
- Önerilen paketi belirgin yap
- Fiyat KDV dâhil mi hariç mi, her fiyatın yanında açık; taksit ve havale/EFT seçeneği varsa yaz. Paket yapısının kendisi için `pazarlama:fiyatlandirma`

### Özellik sayfası
- Özellik → fayda → sonuç zincirini kur
- Kullanım senaryoları ve örnekler göster
- Denemeye veya satın almaya net bir yol aç

### Ürün sayfası (e-ticaret)
- Başlıkta ürünün ne olduğu; açıklamada müşterinin sorduğu sorular (ölçü, malzeme, kullanım, bakım)
- Kargo, iade ve taksit bilgisini satın alma düğmesinin yanında kısa satırlarla ver; açıklama metnine gömme
- Pazaryeri ürün kartı için `pazarlama:pazaryeri-listeleme` (Türkiye'ye özel skill)

### Hakkımızda sayfası
- Neden var olduğunun hikâyesini anlat
- Misyonu müşterinin kazancına bağla
- Yine de bir CTA koy

Uygulama mağazası sayfasının metni için `pazarlama:uygulama-magazasi`.

---

## Ses ve ton

Yazmadan önce belirle:

**Resmiyet düzeyi:**
- Gündelik / sohbet havasında
- Profesyonel ama sıcak
- Resmî / kurumsal

**Marka kişiliği:**
- Oyuncu mu, ciddi mi?
- İddialı mı, ölçülü mü?
- Teknik mi, herkesin anlayacağı dilde mi?

Tutarlı kal, ama yoğunluğu ayarla:
- Başlıklar daha cesur olabilir
- Gövde metni daha açık olmalı
- CTA'lar eylem odaklı olmalı

"Değerli müşterimiz", "Sayın kullanıcımız" gibi kalıplar sesi bir anda resmî yazışmaya çevirir; pazarlama sayfasında kullanma.

---

## Reklam mevzuatına takılan iddialar

Sayfa metni de reklamdır. Aşağıdakiler yalnız kısa özettir; kaynak, ayrıntı ve doğrulama tarihi `pazarlama:pazarlama-mevzuati` referanslarındadır. Kullanıcıya bir mevzuat noktası aktarırken kaynağı oradan al. Bu bilgiler hukuki tavsiye değildir.

- **Kanıtlanabilirlik:** Reklam veren iddialarının doğruluğunu kanıtlamakla yükümlüdür. "En iyi", "en ucuz", "en hızlı", "Türkiye'nin 1 numarası", "%30 daha hızlı" gibi ölçülebilir iddialar yayın döneminde geçerli bir belge ister. Belge yoksa iddiayı yazma; kanıt yolunu söyle. → `references/reklam-ve-etkileyici.md`
- **Karşılaştırma:** Rakiple karşılaştırma ancak sıkı koşullarla yapılabilir: rakibin adı, markası ve logosu metinde geçmez, karşılaştırma objektif ve doğrulanabilir özellikler üzerinden yapılır, rakip kötülenmez. Güvenli yol, rakip yerine eski yöntemle ("Excel", "defter", "elle takip") kıyaslamaktır. → `references/reklam-ve-etkileyici.md`
- **"Ücretsiz", "bedava":** Koşula bağlıysa (kart bilgisi, sepet tutarı, deneme sonunda ücretli plana geçiş) koşul ana mesajda açıkça yazılır. Teslimat dışında ödeme gerektiren bir şeye "bedava" denmez. Kart bilgisi alıp süre sonunda kendiliğinden ücretli aboneliğe geçiren kurguya "ücretsiz deneme" demek Reklam Kurulu kararlarında yanıltıcı bulundu; "İlk ay ücretsiz, sonra aylık X TL" gibi aboneliğin başladığını söyleyen dil kullanılır. → `references/tuketici-ve-abonelik.md` bölüm 12. Genel kural → `references/reklam-ve-etkileyici.md`
- **Fiyat ve taksit:** Tüketiciye fiyat vergiler dâhil ve TL gösterilir; taksit tutarı öne çıkarılıyorsa toplam fiyat ve taksit sayısı da okunur büyüklükte görünür. → `references/indirim-ve-fiyat.md`, `references/reklam-ve-etkileyici.md`
- **İndirim:** "Önceki fiyat" rastgele seçilemez, mevzuattaki kurala göre belirlenir; indirim ilanında başlangıç ve bitiş tarihi gerekir. "%70'e varan indirim" gibi ifadeler gerçek ürün dağılımını yansıtmalı. → `references/indirim-ve-fiyat.md`
- **Sahte aciliyet:** Gerçek olmayan "son gün", "yalnız bugün", "son 3 ürün" haksız ticari uygulama sayılabilir. → `references/reklam-ve-etkileyici.md`
- **Yasal hakkı avantaj gibi sunma:** Cayma ve iptal hakkını "size özel güvence" diye pazarlama; kendi ek garantini yasal haktan ayrı yaz. → `references/reklam-ve-etkileyici.md`
- **Yorum ve referanslar:** Reklamda kullanılan müşteri yorumu satın alması doğrulanmış birinden olmalı ve kaynak mecradaki genel tabloyu yansıtmalı. Müşterinin adı ve fotoğrafı kişisel veridir; kullanmak için KVKK'daki bir hukuki sebep gerekir. Güvenli yol: kişiyi aydınlat, bu kullanım için açık rızasını ayrı al ve ispatlanabilir biçimde sakla (açık rızanın yazılı olması şart değildir, ama alındığını ispat etmek sana düşer). → `references/reklam-ve-etkileyici.md`, `references/kvkk.md` (hukuki tavsiye değildir)

---

## Çıktı biçimi

Nokta düzeltmede (C durumu) yalnız değişen satırları, her biri için tek satırlık gerekçeyle ver. Kullanıcı istemedikçe aşağıdaki açıklama ve alternatifleri atla.

Sayfa metni yazarken şunları ver:

### Sayfa metni
Bölüm bölüm:
- Başlık, alt başlık, CTA
- Bölüm başlıkları ve gövde metni
- İkincil CTA'lar

### Açıklamalar
Kilit öğeler için:
- Bu seçimi neden yaptığın
- Hangi ilkeyi uyguladığı

### Alternatifler
Başlık ve CTA'lar için 2-3 seçenek:
- Seçenek A: [metin]. Gerekçe: [neden]
- Seçenek B: [metin]. Gerekçe: [neden]

### Açık işler
`[GEREKLİ: ...]` işaretlerinin listesi: hangi kanıt, sayı veya izin eksik, kim sağlayabilir. Mevzuat nedeniyle yazılmayan iddialar da buraya.

### Meta içerik (gerekiyorsa)
- Sayfa başlığı (SEO için): önemli kelime başta, Türkçe karakterlerle doğru yazılmış
- Meta açıklama: sayfanın sözünü tek cümlede ver, CTA ile bitir

Arama sonucunda başlık ve açıklamanın ne kadarının göründüğü değişir; teknik ayrıntı için `pazarlama:seo-denetimi`.

---

## İlgili skill'ler

- **`pazarlama:metin-duzeltme`**: Var olan metnin cilalanması (taslaktan sonra kullan)
- **`pazarlama:donusum-optimizasyonu`**: Sorun yalnız metinde değil, sayfanın yapısında ve stratejisindeyse
- **`pazarlama:eposta-akislari`**: E-posta metni
- **`pazarlama:sms-ve-whatsapp`**: SMS ve WhatsApp mesaj metni
- **`pazarlama:acilir-pencereler`**: Açılır pencere ve modal metni
- **`pazarlama:teklif-tasarimi`**: Teklifin kendisi (indirim, garanti, paket, kampanya)
- **`pazarlama:reklam-kreatifi`**: Reklam başlıkları ve görsel metinleri
- **`pazarlama:karsilastirma-sayfalari`**: Alternatif ve karşılaştırma sayfaları
- **`pazarlama:ab-testi`**: Metin varyasyonlarını test etmek
- **`pazarlama:fiyatlandirma`**: Fiyat ve paket yapısı
- **`pazarlama:urun-pazarlama`**: Bağlam dosyası, müşteri dili ve sen/siz kararı
- **`pazarlama:pazarlama-mevzuati`**: Reklam iddiaları, indirim, fiyat gösterimi, yorumlar

**[designskills](https://github.com/zstvns/design-skills) kütüphanesi (İngilizce) kuruluysa** görsel işi ona devret:

- **web-design**: Hazır metinden sayfanın tasarımı ve yapımı

## Uyarlama notları

Evrensel bölümler (teşhis, taslak yöntemi, ilkeler, üslup kuralları, yapay zekâ kokusu, iyi uygulamalar, sayfa yapısı, CTA, sayfaya özel yönlendirme, ses ve ton, çıktı biçimi) Türkçe yeniden yazıldı; bağlam dosyası `.agents/urun-pazarlama.md` oldu; İngilizce kalıplar ve örnekler (Slack, Amazon, Ahrefs, Drip vb.) e-ticaret, SaaS, mobil uygulama ve yerel hizmetten Türkçe örneklerle değiştirildi; CTA kalıbı Türkçe söz dizimine göre kuruldu; "Sen mi, siz mi", ürün sayfası, "Açık işler" çıktısı ve "Reklam mevzuatına takılan iddialar" bölümleri eklendi, mevzuat noktaları `pazarlama:pazarlama-mevzuati` skill'ine bağlandı; yapay zekâ kokusu listesi `pazarlama:eposta-akislari` ile uyumlu biçimde Türkçe kalıplar ve çeviri kokan yapılarla yeniden yazıldı; `[NEED: ...]` işareti `[GEREKLİ: ...]` oldu; referanslar Türkçe adlarla uyarlandı (`ai-tells.md` → `yapay-zeka-kokusu.md`, `copy-frameworks.md` → `metin-cerceveleri.md`, `natural-transitions.md` → `dogal-gecisler.md`); karşılaştırma bölümü rakip adı kullanılmayacak biçimde değiştirildi; Profound ve designskills bağlantıları "(İngilizce)" notuyla korundu; `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — copywriting v2.3.6 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
