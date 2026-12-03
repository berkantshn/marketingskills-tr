# Risk ve Politika

Google'ın bağlantı spam'i saydığı şeyler, bir yerleşim için ödeme yapmadan önce sitenin nasıl kontrol edileceği, bir bağlantı satıcısının nasıl değerlendirileceği ve profilde zaten sorun varsa ne yapılacağı. Aşağıdaki Google kuralları 2026-11-30'da resmî belgelerden okundu. Sınırda bir durumda tavsiye vermeden önce belgeleri yeniden kontrol et; Google bu sayfaları güncelleyebilir.

Kaynaklar (İngilizce):
- Spam politikaları: https://developers.google.com/search/docs/essentials/spam-policies (bağlantı spam'i `#link-spam`, site itibarını kötüye kullanma `#site-reputation-abuse`)
- Dış bağlantıları nitelendirme: https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links
- Manuel işlemler raporu: https://support.google.com/webmasters/answer/9044175
- Bağlantıları reddetme (disavow): https://support.google.com/webmasters/answer/2648487

## Google ne diyor

Google bağlantı spam'ini, öncelikli olarak arama sıralamalarını manipüle etmek amacıyla siteye veya siteden bağlantı oluşturmak diye tanımlar. Sayılan örnekler (özetle):

- Sıralama değeri aktaran bağlantıları satın almak veya satmak: para, mal veya hizmet karşılığında bağlantı ya da bağlantılı yazı, bağlantılı yazı karşılığında ücretsiz ürün göndermek
- Aşırı bağlantı takası, yalnız karşılıklı bağlantı için kurulan ortak sayfaları
- Siteye bağlantı üreten otomatik programlar veya hizmetler
- Üçüncü taraf yayıncının bağlantıyı nitelendirmesine izin vermeden kullanım şartlarında veya sözleşmede bağlantı şartı koymak
- Sıralama değerini engellemeyen metin reklamlar veya metin bağlantılar
- Ücret karşılığı yayımlanan, sıralama değeri aktaran bağlantılı ücretli makaleler (advertorial) ve yerel reklamlar (native ads)
- Başka sitelerde dağıtılan makale, konuk yazı veya basın bültenlerinde optimize çapa metinli bağlantılar
- Düşük kaliteli rehber veya yer imi sitelerine bağlantı eklemek
- Birçok sitede dağıtılan eklenti (widget), altbilgi veya şablonlardaki anahtar kelime dolu bağlantılar
- Mesajda veya imzada optimize bağlantılı forum yorumları

Google ayrıca reklam ve sponsorluk amacıyla bağlantı alıp satmanın web ekonomisinin olağan bir parçası olduğunu ve bağlantılar `rel="nofollow"` veya `rel="sponsored"` taşıdığı sürece ihlal olmadığını söyler. Ücretli bağlantıda tercih edilen değer `sponsored`, kabul edilen yedek `nofollow`'dur. Yorum ve forum mesajı gibi kullanıcı içeriğindeki bağlantılar için `rel="ugc"` önerilir. Birden çok değer boşluk veya virgülle yazılabilir (`rel="ugc nofollow"`).

Ayrı olarak **site itibarını kötüye kullanma** politikası, üçüncü taraf içeriğin bir sitede esas olarak o sitenin yerleşik sıralama sinyallerinden yararlanmak için yayımlanmasını kapsar. Büyük bir haber sitesinin "iş ortağı içeriği" bölümüne, bir ticari sayfayı sıralatmak için ücretli yazı koydurmak buraya girebilir. Google, okura doğrudan içerik sunmak amacıyla yayımlanan ücretli makale ve yerel reklam sayfalarının bu politikayla çelişmediğini de belirtir; ayrımı amaç ve sitenin asıl içeriğiyle ilişkisi belirler.

## Ücretli yerleşimler

Görünürlük için ödeme yapmak meşrudur. Kural, sıralama değeri ve açıklama ile ilgilidir.

| Yerleşim | Google'ın politikası içinde mi? | Kullanıcıya ne söylenir |
|---|---|---|
| Bir rehberde veya "en iyi X" listesinde sponsorlu kayıt | Evet | `sponsored` veya `nofollow` bağlantı ve okura görünen reklam açıklaması gerekir |
| Bülten veya podcast sponsorluğu | Evet | Sponsorlu olduğunu açıkla |
| Haber sitesinde etiketli, `sponsored` bağlantılı tanıtım yazısı | Evet | Değeri yönlendirme trafiği ve anılmadır; reklam etiketi için aşağıdaki mevzuat notu |
| Belediye, oda, dernek veya üniversite etkinliğine ücretli sponsorluk | Bağlantı `sponsored` ise evet | Sponsorluğun kendisi meşrudur; karşılığında takipli bağlantı şartı koyma |
| İnceleme için ücretsiz gönderilen ürün | Evet | İnceleyen bağlantıyı nitelendirir ve ilişkiyi açıklar (aşağıdaki mevzuat notu) |
| Takipli bağlantılı ücretli konuk yazı veya etiketsiz tanıtım yazısı | Hayır | Google bunu bağlantı spam'i diye adlandırır. Karar kullanıcının; aşağıdaki site kontrollerini uygula |
| Mevcut bir yazıya ücretli ekleme ("niche edit", metin içi bağlantı) | Hayır | Aynısı. Cümlenin doğal okunduğunu ve sayfanın konuyla ilgili olduğunu da kontrol et |
| Aylık ücretle kiralık bağlantı | Hayır | Aynısı. Ödeme bitince bağlantı kalkar; etkisi geçicidir |
| Site geneli veya altbilgi bağlantı paketi | Hayır | Fark edilmesi en kolay ücretli örüntü. Tekil yerleşimlerden daha riskli |
| Özel blog ağı (PBN) bağlantıları | Hayır | Kullanma |
| Ele geçirilmiş sitelere gizli bağlantı yerleştirmek | Hayır, ayrıca yasa dışı | Yardım etme |

Sponsorlu bir yerleşim, yönlendirme trafiği ve yapay zekâ görünürlüğü için yine de satın almaya değebilir. Yapay zekâ motorları sayfayı, bağlantı sıralama değeri aktarsın aktarmasın okur. Kitlesine ve kaynak gösterilme değerine göre değerlendir; kullanıcıya bundan asla SEO artışı vaat etme.

**Mevzuat notu.** Türkiye'de reklamın reklam olduğu açıkça anlaşılmalı ve editoryal içerikten ayrılmalıdır; reklam olduğu belirtilmeden yazı veya haberde markanın tanıtım amacıyla yer alması örtülü reklamdır. Ücretsiz ürün veya ödeme karşılığı paylaşım yapan sosyal medya etkileyicileri için ayrıca reklam etiketi kuralları vardır. Reklam veren, ajans ve mecra birlikte sorumludur; etiketi yalnız yayıncıya bırakma. Ayrıntı: `pazarlama:pazarlama-mevzuati` (bkz. `references/reklam-ve-etkileyici.md`). Reklam Kurulu, haber görünümlü firma tanıtım yazıları için haber sitesinin mecra kuruluşuna durdurma cezası verdi. Hangi ibarenin ("Reklam", "İlan", "Sponsorlu içerik") ve hangi yerleşimin yeterli sayılacağı ise hâlâ tarif edilmemiş; güvenli yol başlığın üstünde ve yazının başında "Reklam" ibaresi ve ayrı görsel çerçeve (bkz. `references/reklam-ve-etkileyici.md` bölüm 3, `references/teyit-gerekenler.md`, "Reklam açıklama yükümlülüğünün sınırları"). Hukuki tavsiye değildir.

## Kullanıcı takipli bağlantı satın almaya karar verirse

Kuralı ve riski bir kez söyle: Parası ödenmiş takipli bağlantı Google'ın politikasının dışındadır, Google bağlantıyı yok sayabilir ve büyük ya da göze batan bir örüntü manuel işlem getirebilir. Etiketsiz tanıtım yazısında örtülü reklam riski de vardır. Sonra kullanıcının dikkatli satın almasına yardım et. Bir pazar yerinde veya Türk tanıtım yazısı aracısında her yayıncı ayrı bir sitedir; bu kontrolleri pazar yerine değil her siteye ayrı uygula.

1. **Konu uyumu.** Site ve sayfa kullanıcının konusunu işliyor. Konu dışı bağlantı, satın almanın en açık işaretidir. Her konuda yazı yayımlayan genel haber sitelerinde, yazının konuyla ilgili bir kategoride yayımlanıp yayımlanmadığına bak.
2. **Gerçek trafik.** Üçüncü taraf bir tahminde sabit veya artan organik trafik. Her gün çok sayıda yazı yayımlayan bir sitede trafiğin düz veya düşüyor olması, ürünün yazıların kendisi olduğunu düşündürür.
3. **Dış bağlantılar.** Son birkaç yazıyı oku. Yasa dışı bahis, kumar, kredi, takviye ürünü veya "takipçi satın al" gibi ilgisiz bağlantılar sitenin herkese sattığını gösterir.
4. **Sayfanın kendisi.** Ekleme için: sayfa dizinde, ziyaret alıyor ve yeni cümle oradakiyle uyumlu.
5. **Çapa metni.** Marka adı veya sade ifade. Tam eşleşen anahtar kelime çapaları Google'ın adını verdiği örüntüdür.
6. **Hacim ve hız.** Zamana yayılmış az sayıda ilgili yerleşim. Benzer sitelerden bir haftada onlarcası bir örüntü oluşturur.
7. **Kayıt.** Her yerleşim için URL, fiyat, tarih, bağlantı niteliği ve etiket bilgisini kaydet; bağlantılar ileride nitelendirilebilsin veya kaldırılabilsin. Fatura ve sözleşmeyi sakla.

Sonucu satın alınan bağlantı sayısıyla değil, hedef sayfanın sırası ve trafiğiyle ölç.

## Bağlantı satıcısını değerlendirmek

Kullanıcı bir bağlantı ajansının, pazar yerinin veya tanıtım yazısı aracısının güvenli olup olmadığını sorduğunda şunlara bak:

1. **Bağlantı başına veya alan adı puanına göre fiyatla "dofollow" bağlantı satıyorlar mı?** ("DA 50+ dofollow tanıtım yazısı" gibi.) Bu, sıralama değeri satmaktır. Açıkça söyle: bağlantılar Google'ın politikasının dışındadır, bunu kabul edip etmemek kullanıcının kararıdır.
2. **Yerleşimleri gösterebiliyorlar mı?** Gerçek erişim, kendi kitlesi ve adı belli yazarları olan sitelerde sayfalar üretir. Ücret karşılığı her şeyi yayımlayan bir site listesi bir ağdır.
3. **Siteler herkese satıyor mu?** Her konuda "bize yazın" sayfası, ilgisiz bahis, kredi veya takviye ürünü bağlantıları ve düz ya da düşen trafik ara.
4. **Çapa metnini sen mi seçiyorsun?** Konuk yazılarda tam eşleşen çapa seçtiren satıcılar, Google'ın adını verdiği örüntüyü sunuyor.
5. **Etiket ve nitelik konusunda ne diyorlar?** "Reklam etiketi konmaz, bağlantı dofollow olur" diye pazarlanan yerleşim, Google ve reklam mevzuatı açısından en riskli biçimdir.
6. **Ne raporluyorlar?** Yalnız bağlantı sayısı ve alan adı puanı, sıra ve trafik yok: ürün bağlantıların kendisidir.

İşin kendisini satan ajanslar (içerik, dijital PR, senin adına erişim ve garanti edemedikleri yerleşimler) politikanın içinde kalır.

## Profilde zaten sorun varsa

- **Search Console'da manuel işlem:** Bildirimi Manuel işlemler (Manual actions) raporunda oku. Google'a göre sitene gelen doğal olmayan bağlantılarda yapılacak şey: bağlantılarını Search Console'dan dışa aktar, bağlantı spam'i politikasına aykırı olanları belirle, site sahiplerinden kaldırmalarını iste; kaldırılamayanlar için reddetme aracını kullan ama doğal bağlantıları reddetme. Sonra rapordan inceleme iste (Request Review): sorunu, attığın adımları ve sonucunu anlat, kaldırma çabalarını belgele. Kısmi düzeltme görünürlüğü geri getirmez; bekleyen bir talep varken yeniden gönderme. Bağlantıyla ilgili incelemeler daha uzun sürebilir.
- **Sitenden giden doğal olmayan bağlantılar** (sen bağlantı satmışsan): Ücretli veya manipülatif dış bağlantıları kaldır ya da `nofollow`/`sponsored` ile değer aktarmasını durdur, sonra inceleme iste.
- **Manuel işlem yok ama geçmişte bağlantı satın alınmış:** Satın almayı bırak, ulaşabildiğin yerlerden kaldırma veya `sponsored` niteliği iste ve bağlantı kazanmaya odaklan. Google çoğu durumda hangi bağlantılara güveneceğini ek bir yönlendirme olmadan değerlendirebildiğini söyler.
- **Reddetme (disavow):** Google reddetme aracını, siteye işaret eden çok sayıda spam, yapay veya düşük kaliteli bağlantı varsa **ve** bu bağlantılar manuel işleme yol açmışsa ya da büyük olasılıkla açacaksa önerir. Gelişmiş ve dikkatle kullanılacak bir özelliktir; yanlış kullanım sitenin performansına zarar verebilir. Bir araç "zehirli" (toxic) diye puanladı diye bağlantı reddetme. Araç Alan adı (Domain) mülklerini desteklemez; URL önekli bir mülk gerekir. Dosyada her satıra bir URL veya `domain:ornek.com` biçiminde alan adı yazılır, `#` ile başlayan satırlar yok sayılır.
- **Olumsuz SEO kaygısı:** Bir siteye rastgele gelen spam bağlantılar yaygındır ve çoğunlukla yok sayılır. Her birine tepki vermek yerine manuel işlem gelip gelmediğini izle.

## Bu skill'in tavsiyelerinde açıklama

Bir öneri bir siteye, içerik üreticisine, yayıncıya veya satıcıya ödeme yapmayı içeriyorsa bunu açıkça söyle ve gerekeni adlandır (bağlantı niteliği ve okura görünen reklam etiketi). Birden fazla seçenek öner ve bir satıcının, onu önerenle ticari ilişkisi varsa bunu belirt.
