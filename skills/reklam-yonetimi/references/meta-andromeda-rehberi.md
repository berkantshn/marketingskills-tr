# Andromeda Dönemi Meta Rehberi

Meta, Aralık 2024'te **Andromeda**'yı reklam getirme (retrieval) sistemi olarak tanıttı: on milyonlarca aday reklamdan, sıralamaya girecek birkaç bin ilgili reklamı seçen ilk aşama. Meta'ya göre sistem, uygun reklam sayısındaki üstel artıştan yararlanacak biçimde tasarlandı ve Instagram ile Facebook'ta kullanılıyor ([Meta Engineering: Andromeda](https://engineering.fb.com/2024/12/02/production-engineering/meta-andromeda-advantage-automation-next-gen-personalized-ads-retrieval-engine/), İngilizce). Aşağıdaki oyun kitabı orijinal paketin ve aktardığı pratisyenlerin bu değişikliğe verdiği cevaptır; Meta'nın belgelediği kurallar değil, test edilecek çalışma ilkeleri. Orijinal pakete göre eski oyun kitabı (ilgi alanı yığmak, cilalı video kreatifi, tek kazananı ölçeklemek) artık geride kalıyor. Yenisi:

## Kısıt kreatif hacmidir (cilalı video yerine statik)

- Orijinal paket Andromeda'yı "aç bir panda"ya benzetiyor: sürekli taze kreatif ister, yoksa yorulur.
- **Orijinal pakete göre 2026'da statikler çoğu zaman videoyu yeniyor**, çünkü:
  - Meta bir oturumda kullanıcıya daha fazla statik gösterebilir, bu da teslimi ucuzlatır (pratisyen gözlemi).
  - Statik kreatif videodan çok daha ucuz ve hızlı üretilir; Andromeda'nın istediği hacmi mümkün kılar.
  - Onlarca uzun satış videosu (VSL) çalıştıran üst düzey reklamverenler bile, aylarca süren prodüksiyonları hızlı ve doğal görünen statiklerin geçtiğini bildiriyor.
- **Kazanan teklifin için her hafta 1 saati taze kreatif üretmeye ayır.** Hacim > cila.

## Hedefleme kreatifin kendisidir (geniş kitle + özgül kreatif)

- Eski yol: ilgi alanlarını yığ, kitleyi daralt, doğru alıcıyı bulmayı um.
- Yeni yol: geniş hedefle (yalnız ülke; yerel işletmede hizmet verdiğin bölge) ve hedeflemeyi kreatife bırak.
- **Orijinal pakete göre 2026'da uzun reklam metni kısadan iyi çalışıyor;** Meta'ya reklamı kime göstereceğini anlaması için daha geniş bir bağlam veriyor. Türkçede uzun metin yazarken ilk iki satırın tek başına anlam taşımasına dikkat et; akışta gerisi "devamını gör"ün arkasında kalır.
- Test et: ilgi alanı yığılmış hedeflemeli en iyi reklamını çoğalt, kopyadan bütün hedeflemeyi kaldır (yalnız ülkeyi seç), 7 gün yan yana çalıştır, EBM'lere bak. Orijinal pakete göre genellikle geniş kazanır. Not: Meta'ya göre hedeflemedeki her değişiklik önemli bir düzenlemedir ve öğrenmeyi yeniden başlatır ([Meta: önemli düzenlemeler](https://www.facebook.com/business/help/316478108955072), İngilizce); bu yüzden mevcut seti değiştirme, kopya üzerinde test et.

## Tek kelime hilesi (kimlik tetikleyici kelimeler)

- Kazanan reklamını al.
- Başlığa veya metne bir niş ya da kimlik kelimesi ekleyerek çoğalt:
  - *"Haftada 40 yeni müşteri adayını otomatik topla"* → *"Haftada 40 yeni **diş kliniği** hastasını…"* / *"…**avukatlık bürosu** müvekkilini…"* / *"…**emlak ofisi** alıcısını…"*
  - *"Kargo takibini tek ekrandan yönet"* → *"**Trendyol satıcıları** için kargo takibi tek ekranda"*
  - *"Bebeğin için organik pamuk tulum"* → *"**İlk kez anne olanlar** için organik pamuk tulum"*
- Kelime izleyici için bir **kimlik tetikleyicisi**, Andromeda için de bir hedefleme sinyalidir.
- Orijinal pakete göre lead başı maliyeti belirgin biçimde düşürür ve genel bir reklamla ulaşamadığın kitle ceplerini açar.
- Türkçede kimlik kelimesinin hal ekini doğru kur ("diş hekimleri için", "diş hekimlerine özel"); çeviri kokan bir yapı, tetikleyicinin etkisini öldürür. Kimliği ima ederken kişisel özellik varsayan ifadelerden (sağlık durumu, din, cinsel yönelim) kaçın; bunlar Meta reklam politikalarına takılabilir, güncel politikayı kontrol et.

## Yapay zekâyla varyant üretmek (100 kişi testi)

- Kazanan reklamını al.
- Claude'a veya başka bir dil modeline şu isteği ver:
  > *"Bu reklamı oku ve yazarı ol. Sonraki reklamı 100 kişiye göstersem, 100 kişiden biri bile onun başka biri tarafından yazıldığını anlayamamalı. Şimdi bunu [demografi/niş] için yeniden yaz."*
- Çıktı, hedef kitleye göre küçük alaka kaymalarıyla neredeyse aynı okunmalı.
- Sırayla uygula: metin → başlıklar → kreatif.
- Bütün varyantları tek bir kampanya bütçeli kampanyaya koy, harcamayı Meta'nın yapay zekâsı dağıtsın.
- **Sınır:** bu kadar yakın varyantlar Andromeda için tek bir konsept sayılır (aşağıdaki "Üretici reklamlarında hacim"e bak). Onları kanıtlanmış bir kazananı yerelleştirmek için kullan. Test hacmi, yeni insanlara ulaşan yeni konseptlerden gelmeli.
- Türkçe çıktıyı yayımlamadan önce `pazarlama:metin-duzeltme` ile yapay zekâ kokusundan arındır ("sadece X değil, aynı zamanda Y", "X'in gücünü keşfedin" gibi kalıplar).

## Zombi kampanyalar

- Orijinal pakete göre bir kampanya bütçeli kampanyada Meta varyantların ~%80'ine hiç harcama vermez.
- **Yüksek inancın olduğu** ölü varyantları al.
- Ayrı bir reklam setinde aç ("zombi kampanya").
- Orijinal pakete göre bunların ~%20'si, Meta'nın ilk dağıtımda atladığı kazananlar olarak geri döner.

## Reklamlar reklam gibi görünmesin

- Cilalı reklam estetiği performansı öldürür (pratisyen gözlemi).
- Nişinde TikTok, Instagram ve YouTube'da **doğal olarak** neyin iyi performans gösterdiğini incele → o estetiğe uyan reklamlar üret.
- **Temiz hesap tekniği:** temiz bir Instagram/TikTok hesabı aç, nişindeki bütün içerik üreticilerini ve sayfaları takip et, içeriklerini beğen. Akışın, nişinde doğal olarak neyin kazandığını gösteren derlenmiş bir görünüme dönüşür. Ona uyan reklamlar üret.
- Milyonlarca izlenen organik bir videon varsa **tam o videoyu ücretli reklam olarak çalıştır**: kanıtlanmış içerik + ücretli dağıtım. Videoda başkasına ait müzik veya görüntü varsa reklamda kullanma hakkını kontrol et.

## Üretici reklamlarında hacim

Orijinal paketin aktardığına göre Wispr Flow, Meta hesabındaki reklam sayısını dokuz ayda yaklaşık 100'den 3.500'ün üstüne çıkardı (Ekim 2026, şirketin performans pazarlaması yöneticisinin anlatımı). Her üretici odaklı programa taşınan dersler:

- **Meta çok benzer bulduğu reklamları gruplar** (pratisyenler sınırı ~%60 benzerlik civarına koyuyor) ve teslimlerini sınırlar. Aynı konuşan kafa videosunu çeken yüz üretici tek bir konsepttir; bir kazananın kopyaları kazanandan da erişim çalar.
- **Üç eksende planla.** Her reklam tek bir **konsepti** (tek bir ürün gerçeği; reklamların %90'ı), tek bir **açıyla** (işte zaman kazandırır, zaten kullandığım araçlarla çalışır), tek bir **farkındalık düzeyine** (kategoriye yeni, ya da daha iyisini arayan ileri kullanıcı) anlatır. Matris, hangi özelliğin, hangi biçimde, hangi kitleye kazandığını gösterir. O olmadan Meta'ya ve üreticilerine, geri okuyamayacağın dersler için ödeme yaparsın.
- **Bir kalite olayına göre optimize et.** Ürün odaklı büyüyen (PLG) ürünlerde, elde tutulan kullanıcıyı öngören eylemi bul (Wispr Flow bir alışkanlık eşiğinin üstünde dikte edilen kelimeyi kullanıyor), Meta'ya gönder ve reklamları ona göre yargıla. Mobil uygulamada bu, ilk haftada belirli bir işlemi tamamlamak; e-ticarette ikinci sipariş olabilir. Yalnız indirme ve kayıt, bir daha dönmeyen insanları getiren reklamları ödüllendirir. O olay optimize edilemeyecek kadar seyrekse huninin yukarısına göre optimize et ama yine de ona göre yargıla (haftada ~50 sonuç eşiği için [meta-karar-sistemi.md](meta-karar-sistemi.md)).
- **Tek kuruş harcamadan önce huniyi Instagram'ın uygulama içi tarayıcısında test et.** Telefonda gerçek bir reklam önizlemesinden yukarı kaydır: sayfa yükleniyor mu, vaat üreticinin söylediğiyle uyuşuyor mu, her olay ve parametre analitiğe düşüyor mu. Masaüstü tarayıcı sayılmaz. Türkiye'de ödeme adımını da dene: 3D Secure doğrulaması ve banka sayfasından dönüş, uygulama içi tarayıcıda en sık kırılan yerlerdir (`pazarlama:donusum-takibi`). WhatsApp'a yönlendiriyorsan sohbetin hazır mesajla açıldığını kontrol et.
- **Huniyi aşama aşama oku.** Güçlü kanca ve izlenme oranı ama tıklama yok: reklam dikkati kazandı, kaydırmayı değil. Tıklama var dönüşüm yok: açılış sayfası üreticinin vaadini bozuyor. Düşük kaliteli müşterilerden dönüşüm: hedeflemeye ve kampanya yapısına bak, maliyet sınırı dene.
- **Yargılamadan önce her reklama yaklaşık beş gün ver.** Cuma açılan bir reklam pazartesi açılandan farklı bir kitleyle karşılaşır. Testte kazanan bir reklam, büyüklük olarak çok daha büyük bir ölçekleme bütçesine geçince de ölebilir; karşılayabileceğin adımlarla mezun et ve her adımı izle.
- **Brifleri besleyen bir dersler dosyası tut.** Wispr Flow, her testin (reklam, açılış sayfası, bülten ve üretici iş birliği) öğrettiğini toplayan bir pazarlama deposu tutuyor ve sonraki üretici briflerini oradan taslaklıyor. Aylık kreatif değerlendirme döngüsü: `pazarlama:pazarlama-donguleri` (henüz yayımlanmadıysa orijinal paketteki `marketing-loops`). Kalıcı öğrenimler `.agents/urun-pazarlama.md` dosyasının "Öğrenilenler" bölümüne yazılır.

Üreticileri bulmak, ödemek ve brif vermek için performansa dayalı üretici programı: `pazarlama:etkileyici-pazarlama` (henüz yayımlanmadıysa orijinal paketteki `influencer-marketing`). Türkiye'de üretici içerikli her reklamda reklam olduğu açıkça belli olmalı: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (hukuki tavsiye değildir).

## Reklam dizileme (tek kazanan değil, yol kur)

Orijinal pakete göre Meta'nın sıralama modeli, bir kişinin etkinliğini (reklam tıklamaları, dönüşümler, organik etkileşim) sıralı bir zaman çizelgesi olarak okuyor (Meta Engineering'in GEM reklam modeli üzerine yazıları, Kasım 2025 ve Ekim 2026). Pratik okuma: birinin gördüğü ikinci reklam, birincisine göre değerlendirilir. Her reklamı boşlukta test etmeyi bırak ve 1. reklamı görmüş birine 2. reklamın ne söylediğini sor.

**Açık artırma kampanyalarında açık dizileme**, orijinal pakete göre 2026 başında hesap hesap kullanıma açıldı. Kurulum dar; plan yapmadan önce Meta'nın güncel yardım belgelerini kontrol et. Orijinal paketin aktardığı şartlar:

- Amaç: Bilinirlik (Erişimi Artır) veya Etkileşim (ThruPlay). Satış veya Lead amacında yok.
- Sıklık kontrolü varsayılan sınır değil **Hedef sıklık** olarak ayarlı.
- Reklam seti düzeyinde **ömür boyu bütçe**, en az 7 gün, Advantage kampanya bütçesi kapalı.
- Reklam setinde en az iki yayımlanmış reklam.

**Diziyi yayın süresine göre boyutlandır.** Kampanya uzunluğu ve sıklık penceresi kaç reklamın sığacağını sınırlar: her 7 günde bir reklam gösteren 3 haftalık bir yayın üç reklam alır. İki-üç reklam olağan aralıktır; uzun yollar insanları yolda kaybeder.

**Tipik bir yol:** kanca → problem → kanıt (müşteri yorumu veya vaka) → teklif. Her reklam bir öncekinin görüldüğünü varsayar; 3. reklam ürünü yeniden anlatmaz.

**Bedeli:** hedef sıklık genellikle standart teslimden daha pahalı gösterim demektir; bir diziyi BGBM'ye göre değil, sonraki dönüşümlere göre (ideal olarak bir kontrol grubuna karşı) yargıla. Dizilemenin olmadığı dönüşüm amaçlarında yolu etkileşimle yeniden hedefleyerek taklit et: kanca reklamını izleyenler veya etkileşenler kanıt reklamını, sonra teklifi görür.

---

*Dizileme çerçevesi orijinal pakete göre Cody Schneider'dan (Ekim 2026); kurulum şartları Jon Loomer'ın testlerinden ve Meta'nın 2026 başı itibarıyla belgelerinden.*
