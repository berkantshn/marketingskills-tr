# Hesap Bazlı Pazarlama (ABM) Rehberi (Ücretli)

Reklamla hesap bazlı pazarlama (account-based marketing, ABM): LinkedIn ve Meta'da adı belli şirketleri hedeflemek, açık satış hattını hızlandırmak ve kanalları birbirine bağlamak. ABM reklamları lead toplama değil *satış hattını etkileme* işidir; ona göre ölç. Eşikler orijinal pakete göre pratisyen başlangıç noktalarıdır; LinkedIn'in resmî belgesine dayananlar bağlantıyla belirtildi. Orijinaldeki dolar eşikleri Türkiye'ye taşınmadı; yerine kendi birim ekonomini koy ([b2b-ucretli-reklam-rehberi.md](b2b-ucretli-reklam-rehberi.md)).

## İçindekiler

- Ne zaman ABM (yap/yapma)
- LinkedIn'de ABM
- Meta'da ABM
- Hızlandırma kampanyaları (açık satış hattına reklam)
- Kanallar arası düzenleme
- Kanallar arası UTM ile yeniden pazarlama
- Satışla eşgüdüm
- ABM'yi ölçmek

## Ne zaman ABM (yap/yapma)

Ücretli ABM'yi şu durumda çalıştır: hedef hesap listesi ≥ ~1.000 şirket (ya da 1:1/1:az ekonomisini kabul ediyorsun), anlaşma tutarı yüksek (orijinal paket ABD için alt sınırı yıllık birkaç on bin dolar düzeyinde koyuyor; sen kendi başa baş lead maliyetinden türet), satış döngüsü 60+ gün, satış ve pazarlama liste üzerinde gerçekten anlaşmış ve (Meta için) kişi zenginleştirme mümkün.

Şu durumda atla: zenginleştirme olmadan 500'den az hesaplı liste, birinci taraf veri yok, aylık bütçe birkaç kanalı aynı anda besleyemeyecek kadar küçük, ya da kısa ve işlemsel bir satış döngüsü; standart ideal müşteri hedeflemesi daha iyi çalışır. Türkiye'de birçok sektörde hedeflenebilir şirket sayısı 1.000'in altında kalır; o zaman 1:az modeli ve satış ekibinin doğrudan teması daha gerçekçidir.

## LinkedIn'de ABM

Liste büyüklüğüne göre üç model:

- **1:1:** şirketi adıyla ekle; tek bir hesap için tamamen kişiselleştirilmiş kreatif.
- **1:az:** kampanya başına ~10-20 hesap, ortak acı noktası veya sektör açısı.
- **1:çok:** yüklenen liste (veya yerel hedefleme), ölçeklenmiş kreatif.

**Liste mekaniği:**
- LinkedIn'e göre şirket listesi yüklemesi en az 300 satır olmalı, etkin bir reklam setinde kullanılması için en az 300 üye hesabıyla eşleşmeli ve önerilen büyüklük 1.000 veya daha fazla şirkettir ([LinkedIn: şirket listesi hedeflemesi](https://www.linkedin.com/help/lms/answer/a423102), İngilizce). Orijinal pakete göre satırı doldurmak için şirket adlarını tekrarlamak sorun değil (eşleşmede tekilleştirilir). Kişi listeleri ölçekte daha iyi eşleşir (orijinal pakete göre LinkedIn ~10 bin e-posta öneriyor); çoğu ekip için **şirket listeleri kişi listelerinden iyidir**: bulması kolay, eşleşme oranı iyi, bakımı az. Kişi listesi yüklemek kişisel veri aktarımıdır: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` (hukuki tavsiye değildir).
- Türk şirket adlarında eşleşmeyi artırmak için listeye LinkedIn şirket sayfası adresini veya web alan adını da koy; "A.Ş.", "Ltd. Şti.", "San. ve Tic." gibi ekler ve Türkçe karakterli/karaktersiz yazımlar eşleşmeyi bozabilir.
- Soğuk ABM kitleleri güvenilir teslim için ~15 bin üye ister.
- **Karışık listeleri böl.** Tek kitle olarak bırakılırsa LinkedIn listedeki en büyük şirketlere fazla gösterim verir; algoritma birkaç büyük şirkete takıldığı için listenin yalnız %15'ine erişen hesaplar görülmüştür. Benzer bantlara (ör. kurumsal / orta ölçek / KOBİ) ayır, ayrı kampanya ve bütçeyle çalıştır.
- Liste bazlı hedefleme, yerel firmografik hedeflemeye göre erişimi genellikle belirgin biçimde daha ucuza alır ve karar vericilerle etkileşim daha güçlüdür.
- Şirket bazında etkileşim raporunu (Audiences → listeye tıkla) kullanarak yeterince erişilmeyen öncelikli hesapları bul, sonra onları ayrı bir kampanyaya al.

**Hesap sayfaları.** 1:1 ve 1:az için tıklamayı genel ana sayfaya değil o hesap veya segment için kurulmuş bir sayfaya gönder. Kurma yolları:
- **Mevcut sitede kişiselleştirme katmanı** (Mutiny ve benzerleri): ziyaret eden şirkete göre başlık ve kanıtları değiştirir.
- **Listeden beslenen CMS şablonu** (Webflow, WordPress veya Framer CMS; her hesap için bir öğeyi Clay, Whalesync veya CMS API'si doldurur).
- **Elle kodlanmış dinamik sayfa**, CRM'den veya bir tablodan okur.
- **Yapay zekâ site platformu** (orijinal pakete göre Ploy ◆, bir Clay satırının bir webhook'a gönderilip `/for/<sirket>` sayfası yayımladığı bir akış belgeliyor; ◆ işareti orijinal reponun [Doğrulanmış Ortağı](https://github.com/coreyhaines31/marketingskills/blob/main/tools/REGISTRY.md#verified-partners) demektir, tavsiye değil açıklamadır; İngilizce).

Hangisini kullanırsan kullan: hesap sayfalarını `noindex` yap ve site haritasının dışında tut, hesap hakkında yalnız kamuya açık veya birinci taraf olguları kullan ve yayından önce bir insan gözden geçirsin.

**Kişiselleştirilmiş 1:1 kreatif:** orijinal pakete göre hedef hesabın adını veya logosunu kreatife koymak genel reklamlara göre tıklama oranını ~5-10 kat artırabilir. Hukuki dikkat: orijinal paket, adı/logosu kişiselleştirilmiş reklamları Almanya'ya göndermemeyi söylüyor (platform politikası değil, gizlilik hukuku). Türkiye'de başka bir şirketin adını ve logosunu reklamda kullanmak marka hakkı ve reklam kuralları açısından risk taşıyabilir; kullanmadan önce `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` ve gerekirse bir hukukçu. Hukuki tavsiye değildir. Daha güvenli yol: şirket adı yerine sektörü, şehri veya ortak sorunu anmak ("Gebze'deki otomotiv yan sanayi için").

**Sıklık sınırı:** öncelikli hesaplarda kişi başı haftada ~3 gösterimi hedefle. Mekanik: son 7 günde ~500 gösterimi aşan hesaplardan bir şirket etkileşim kitlesi kur ve onu *hariç tutma* olarak ekle; hesaplar soğudukça kendiliğinden dönüşümlü çıkar. Eşiği ayarla (yorgunluk görünürse 300, daha fazla baskı için 750).

## Meta'da ABM

Meta'da yerel şirket hedeflemesi yok; yol **kendi eşleştirdiğin kitleyi getirmek**:

- **Eşleşme oranı sorunu:** orijinal pakete göre CRM'den alınan iş e-postaları Meta'da ~%5'in altında eşleşir. Zenginleştirme sağlayıcıları (iş kimliklerini kişisel profillere bağlayan kimlik grafiği araçları; orijinal paketin andığı Primer, Metadata, ZoomInfo gibi global araçlar) eşleşmeyi ~%40-85'e çıkarır. Akış: firmografik ölçütler → kimlik grafiği eşleşmesi → özel kitle olarak yükleme → doğrudan hedefle veya %1 benzer kitle için kaynak yap. Bu araçların Türkiye'deki şirket ve kişileri ne kadar kapsadığı değişir; satın almadan önce küçük bir deneme listesiyle eşleşme oranını ölç. Türkiye'ye özgü bir alternatifi resmî olarak doğrulayamadık. İş kimliğini kişisel profile bağlamak KVKK açısından ayrıca hassastır (açık rıza, aydınlatma, yurt dışı aktarım): `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`. Hukuki tavsiye değildir.
- **Asgari büyüklükler:** hesap listesi kitleleri ~1.000 şirket (5-10 bin ideal); yeniden hedefleme dilimleri ~100 hesaba kadar çalışır; benzer kitle kaynakları 500+ ister (Meta'nın kendi alt sınırı için [kitle-hedefleme.md](kitle-hedefleme.md)).
- Advantage+ **katı ABM ile çelişir**: listende kilitli kalmaz. ABM kampanyalarını manuel çalıştır (ya da karma: liste için manuel, geniş katman için Advantage+).
- Meta'nın ABM'deki rolü ucuz **hava desteği ve çoklu temas**tır (savunucunun ötesindeki satın alma kuruluna ulaşmak); isabeti LinkedIn sağlar, aşağıdaki dağılıma bak.

## Hızlandırma kampanyaları (açık satış hattına reklam)

Anlaşma kaynağı bulmak için değil, satış hattındaki hesapların anlaşmalarını hızlandırmak için:

- CRM'i aşamaya göre böl (değerlendirme / teklif / pazarlık), harcamaya değer anlaşmalara süz, kitle olarak yükle, her hafta yenile.
- **Dönüşüm değil bilinirlik/erişim amacı kullan:** amaç satın alma kurulunun aklında kalmak; zaten demo almış hesaplara "demo randevusu al" demek değil.
- Kreatif: aşamaya uygun vaka çalışmaları, kanıtlar, itiraz karşılayıcılar. Bütçe anlaşma tutarıyla ölçeklenir: büyük açık anlaşmalar daha yoğun hava desteğini haklı çıkarır, duran anlaşmalara bakım dozu yeter.

## Kanallar arası düzenleme

Orijinal paketin B2B ABM için varsayılan dağılımı: **~%60 LinkedIn / ~%30 Meta / ~%10 diğer.** LinkedIn isabet (doğru kişi, doğru şirket) satın alır, Meta varlık ve satın alma kuruluna erişim; orijinal pakete göre Meta'da bin gösterim maliyeti LinkedIn'in kabaca dörtte biri ile üçte biri arasındadır. Önce LinkedIn'le kitleyi doğrula, sonra Meta'ya genişlet. Çok kanallı ABM etkileşim ve dönüşümde tek kanallıyı tutarlı biçimde geçer; kanallar yarışmaz, birbirini besler. Türkiye'de oran kitlenin LinkedIn kullanımına göre değişir ([linkedin-b2b-rehberi.md](linkedin-b2b-rehberi.md)); LinkedIn kitlen küçükse Meta ve Google'ın payı artar.

## Kanallar arası UTM ile yeniden pazarlama

Kurabileceğin en ucuz yüksek kaliteli kitle: bir platformun doğrulanmış tıklayanlarını başka bir platformda yeniden hedeflemek.

1. Tüm ücretli trafiği tutarlı UTM'lerle etiketle (`utm_source=linkedin`, `utm_source=google&utm_medium=cpc`; Türkçe karakter kullanma, `pazarlama:analitik`).
2. Meta'da **"URL `utm_source=linkedin` içerir"** (veya `utm_source=google`) kuralıyla bir web sitesi özel kitlesi kur.
3. O kitleyi Meta'da yeniden hedefle: LinkedIn kalitesinde kitle, Meta maliyetinde (orijinal pakete göre erişim genellikle %50-70 daha ucuz).

İki yönde de çalışır (arama tıklayanlarını LinkedIn'de yeniden pazarlamak anlamlı arama hacmi ister; orijinal paket bunu yalnız yüksek aylık arama harcamasında öneriyor). Kaynak kanalda asgari kitle büyüklüklerini aşacak kadar trafik gerekir; Türkiye'de küçük B2B hesaplarda kitle dolmayabilir. Atıf geçişte kaybolmasın diye UTM'lerde tutarlı bir hesap/kampanya etiketi kullan. Web sitesi kitleleri pikselin çerez onayıyla çalışmasına bağlıdır (`pazarlama:donusum-takibi`).

## Satışla eşgüdüm

Satış takibi olmayan ABM reklamı, bilboard harcamasıdır:

- Reklam etkileşim sinyallerini CRM'e taşı (LinkedIn şirket etkileşimi dışa aktarımları veya hesap bazında etkileşimi eşitleyen bağlayıcılar) ve etkileşim sıçramasını satış tetikleyicisi say: sıçramadan sonraki **~48 saat içinde temas**. Türkiye'de bu temas çoğu zaman telefon veya WhatsApp'tır; ticari ileti kurallarına uy (`pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md`, hukuki tavsiye değildir).
- Yeni lead'leri ortak bir kanala (Slack veya Teams webhook'u) düşür ve kampanya bazında kalite tepkisi (👍/👎) iste; var olan en ucuz lead kalitesi geri bildirim döngüsü.
- Listenin kendisi üzerine ayda bir satış-pazarlama toplantısı yap: kim etkileşiyor, kim sessiz, kim kapandı; listeyi yeniden kes.
- ABM anlaşma büyüklüklerinde bir satış görüşmesinden önce ~7-10 kanallar arası temas normaldir.

## ABM'yi ölçmek

ABM'yi lead maliyetiyle değil hesap hareketiyle değerlendir (oranlar orijinal pakete göre):

- **Hesap erişimi** (listenin erişilen yüzdesi): ~%40-60 hedefle.
- **Etkileşen hesap başı maliyet** (tıklama başı değil): kendi anlaşma tutarına göre bir tavan koy.
- **Hesaptan fırsata dönüş oranı:** ~%10-20.
- **Etkilenen satış hattı:** harcamanın 3-5 katını hedefle; etkileşen hesaplarda etkileşmeyenlere göre kazanma oranı ve hız iyileşmesi bekle.
- **Ek etki (incrementality):** listenin ~%20'sini reklamlardan uzak tut ve 21+ gün sonra satış hattı oluşumunu karşılaştır; "reklamlar bir işe yaradı mı?" sorusunun tek dürüst cevabı.

---

*Çerçevenin kaynağı: orijinal pakete göre, başta Ivan Falco'nun ads-skills çalışması olmak üzere pratisyen rehberlerinden uyarlanmıştır (yeniden ifade edilmiş ve yeniden yapılandırılmıştır). Eşikler pratisyenlerin bildirdiği başlangıç noktalarıdır; kendi hesaplarına göre yeniden ayarla.*
