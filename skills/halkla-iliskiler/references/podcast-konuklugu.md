# Podcast Konukluğu Hazırlığı

Kullanıcı bir podcast'e (veya YouTube'daki bir video programa) konuk olmadan önce hazırlık notu çıkar. Amaç: programın şu an neyle meşgul olduğunu, nasıl değiştiğini, sunucuların kim olduğunu ve konuğun hangi hikâyelerinin programın *şu anki* ilgisine oturduğunu bilerek kayda girmek.

**Hazırlık neden ciddi emeğe değer:** Podcast konukluğu yalnız kitleye erişim değildir. Bölümler yazıya dökülür, bölüm notları yayımlanır ve ikisi de yapay zekâ asistanlarınca taranıp kaynak gösterilir. Biri ChatGPT'ye kategorini sorduğunda, iki yıl önce bir podcast'te anlattığın hikâyeler cevabın malzemesinin parçasıdır. İyi bir konukluk, yapay zekâ cevaplarında yıllarca birikerek değer kazanan bir kazanılmış medyadır (`pazarlama:yapay-zeka-seo`). Anlattığın hikâyeler ve içindeki somut rakamlar markan hakkındaki alıntılanabilir kayıt olur. Hazırlığı buna göre yap.

## Önce yüklenecek bağlam

Şirket, konumlandırma ve ideal müşteri profili için `.agents/urun-pazarlama.md` dosyasını oku (yoksa `.agents/product-marketing.md` veya `.claude/product-marketing.md`). Bu dosyada genellikle konuğun *hikâye bankası* olmaz; şunları da tek seferde topla, damla damla değil:

1. Bundan önce ne kurdun veya yaptın, sohbette sık geçen ne?
2. İyi anlattığın, gerçek rakamları olan 2-3 hikâye hangisi?
3. Alanındaki çoğu kişinin katılmadığı bir görüşün ne?

Cevapları işletme bilgisi dosyasının **Kanıtlar** ve **Öğrenilenler** bölümlerine kaydetmeyi öner; sonraki çalıştırmalarda bu görüşme atlanır.

Kullanıcının mesajından şunları çıkar (yalnız eksikse ve önemliyse sor): programın adı veya adresi, daha önce konuk olup olmadığı (önceki bölümün bağlantısı; ilerleme analizinin ve geri göndermelerin dayanağıdır) ve kaydın yaklaşık tarihi.

## Araştırma sırası

Kaynaklara bu sırayla bak; her biri bir öncekinin yedeğidir:

1. **Önce RSS akışı.** En zengin kaynak: tam bölüm açıklamaları, bölüm işaretleri, konuk bağlantıları, tarihler. Akış bağlantısını programın sitesinde bul (barındırma servislerinin çoğu verir). Büyük akışlar kesik gelebilir; ihtiyacın olan en eski bölümlerin gerçekten gelip gelmediğini kontrol et.
2. **Programın sitesindeki bölüm listesi**, akışta olmayanlar için. Bu sayfalar eski bölümleri çoğu zaman JavaScript ile sonradan yükler; sayfalama boş dönerse boşluğu not et ve vakit harcamadan devam et.
3. **Apple Podcasts, Spotify ve YouTube sayfaları.** Apple Podcasts program sayfası son bölümleri açıklamalarıyla gösterir; program YouTube'da da yayımlanıyorsa video açıklamaları ve bölüm başlıkları çoğu zaman en ayrıntılı kaynaktır.
4. **Web araması:** dağınık bölümler, sunucular ve programın itibarı.

Her bölüm sayfasını çekme. Açıklamalar ve bölüm listeleri neredeyse her zaman yeter; tam dökümü yalnız belirli bir bölüm merkezdeyse çek (ör. konuğun pozisyon alması gereken bir tartışma). Akışta yayımlanmış döküm bağlantısı var mı bak; YouTube'un otomatik altyazıları Türkçede hatalı olabilir, alıntılamadan önce kontrol et.

## Neler çıkarılır

- **Son bölümlerin ortak konuları** (son ~3 ay veya 6-8 bölüm): bölüm başına konu özeti, sonra *tekrar eden konular*, yani sunucuların dönüp dolaşıp geldiği sorular. Tek tek bölümlerden çok bunlar önemlidir; konuğa sorulacak soruları tahmin ettirir.
- **Programın değişimi** (son konukluktan beri veya ilk kez ise ~12-18 ay): dönemleri ve programın odağının değiştiği kırılma noktasını belirle. Programın konukları yeniden çağırıp çağırmadığını (ikinci konukluğun nasıl oturacağını gösterir) ve sunucuların yan projeler başlatıp başlatmadığını not et.
- **Sunucu profilleri.** Kaynaklar: programın hakkında sayfası, sunucuların kişisel siteleri, LinkedIn ve çoğu zaman en iyisi: sunucuların *başka* programlara konuk olup kendilerini tanıttığı bölümler. Asıl işleri, geçmişleri, şu anda ne kurdukları (tek başına yaptıkları bölümlerin özetlerinden) ve sosyal medya hesapları. Bir sunucunun adı konuğunkiyle aynıysa belirt ve notun tamamında karışmayacak biçimde yaz. Yalnız mesleki ve herkese açık bilgiyi topla; özel hayat ayrıntısı nota girmez.
- **Önceki konukluğun özeti** (dönüyorsa): gerçekte ne konuşuldu, yaklaşık zaman damgalarıyla, konuğun şimdiki şirketine ne kadar süre ayrıldı. "O günden bu yana ne değişti" anlatısını kurar.

## Hazırlık notu

Bir markdown dosyası yaz ve sohbette kısa sürümünü ver. Yapı:

1. **Büyük resim:** programın şu anki niteliği ve konuğun kendini nasıl konumlaması gerektiğine dair tek paragraflık okuma
2. **Programın değişimi:** son konukluktan (veya program başından) bu yana dönemler
3. **Son bölümler ayrıntılı:** bölüm başına notlar, sonra tekrar eden konular
4. **Konuk açıları:** konuğun hikâyelerinin programın tekrar eden konularına açıkça eşlenmesi, varsa önceki konukluğa geri göndermeler ve 2-3 "cepte" hikâye: rakamlarıyla hazır somut hikâyeler
5. **Sunucular:** profiller ve yakınlık kancaları (her sunucunun dünyasının konuğunkiyle kesiştiği yerler)
6. **Boşluklar:** bulunamayanlar ve tamamlamak için öneriler

Sıkı tut: kayıttan önce göz gezdirilecek bir not, rapor değil.

**Açı bulmak:** Hikâye bankasını programın tekrar eden konularına eşle. Aranan şekil: "veri hendekleri" konusu konuğun kendi veri setine canlı bir vaka olarak oturur; "yapay zekâ niş araçların yerini alıyor" tartışması, ürün geçmişindeki bir savunulabilirlik hikâyesine oturur. Bir uzlaşmaya varmış programlarda iyi seçilmiş tek bir karşı görüş en çok öne çıkar.

**Yapay zekâ görünürlüğü açısı:** Döküm kayda geçeceği için konuğu önemli şeyleri alıntılanabilir biçimde söylemeye hazırla: şirket adı kategorinin yanında ("Biz X'iz, Z için Y yapıyoruz"), rakamlar el hareketiyle değil sesli söylenmiş. Aynı mantık `pazarlama:yapay-zeka-seo` → `references/youtube-kaynak-gosterilme.md` dosyasındaki metin katmanında.

**Türkiye notları:**
- Rakam söylerken doğruluğundan emin ol; kayıttaki iddia, bölüm sponsorlu veya tanıtım amaçlıysa reklam kurallarına da girebilir (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`; hukuki tavsiye değildir).
- Konukluk için programa ücret ödeniyorsa veya program bölümü sponsorluk karşılığı yapıyorsa bu reklamdır ve dinleyiciye açıkça söylenir; yalnız sesli yayında açıklama yayının başında ve reklamdan önce yapılır (`references/reklam-ve-etkileyici.md` bölüm 3 ve 7). Hangi podcast sahiplerinin etkileyici biçim kurallarına tabi olduğu gibi kalan noktalar: `references/teyit-gerekenler.md` → "Reklam açıklama yükümlülüğünün sınırları".
- Müşteri, rakip veya eski çalışan hakkında konuşurken ad verme ve doğrulanmamış iddiada bulunma; kayıt kalıcıdır.
- Bölümü kendi kanallarında yeniden yayımlamak (kesitler, videolar) için programın iznini al; yalnız canlı yayın için verilen izin kesit, reklam veya ücretli içerik kullanımını kendiliğinden kapsamaz. Konukların ve programın hakları için `references/telif-ve-marka.md` bölüm 13 ve `references/teyit-gerekenler.md` → telif ve marka hakları.

## Önerilecek takip işleri (kendiliğinden çalıştırma)

Önceki bölümünün kelime düzeyinde incelemesi için dökümünü çıkarmak, yakın zamandaki kritik bir bölümün tam dökümünü çekmek veya olası soru-cevap taslağı hazırlamak.

---

*Knowatoa'nın [ai-visibility-skills](https://github.com/Knowatoa/ai-visibility-skills) çalışmasından (MIT) damıtılıp uyarlanmış, atıfla yeniden kullanılmıştır.*
