# Carousel Çerçeveleri

Carousel (Instagram carousel ve LinkedIn belge gönderisi) için beş kare kare anlatı yapısı. Her çerçeve kaydırmaya devam etmek için farklı bir *neden* verir; içeriğe doğru çerçeveyi seçmek, tek tek kareleri cilalamaktan önemlidir.

Carousel, kareler hâlinde doğranmış bir blog yazısı değildir. Her karenin iki işi vardır: tek bir fikri vermek ve bir sonraki kaydırmayı karşı konulmaz kılmak. Bu çerçeveler, iyi giden carousel'lerde tekrar tekrar görülen yapıları özetler (orijinal pakete göre). Katı formül değil, uyarlanacak başlangıç yapılarıdır; kendi analiz verinle doğrula.

Örnekler hayalî işletmelerle yazıldı; sayılar örnektir. Yayında yalnız kullanıcının gerçek ve kanıtlanabilir sayıları kullanılır.

## Çerçeve seçimi

| İçeriğin... | Kullan | Neden |
|---|---|---|
| Kaynak, araç veya ipucu listesi | **A: Değer Yığını** | Vaat eksiksizliktir; sayı kancadır |
| Arkasında bir sistem olan kişisel sonuç | **B: Problem-Kanıt** | Kanıt döngüyü açar ve kapatır; sistem asıl içeriktir |
| Tek tema üzerine adı konmuş birkaç teknik | **C: Taktik Listesi** | Her taktik kaydırmayı tek başına yeniden kazanır |
| Yaygın bir uygulama hakkında güçlü görüş | **D: İsyan Çıkışı** | İçerik kararlılıktır; yapı onu adil tutar |
| Gösterebileceğin bir ürün veya iş akışı | **E: Demo Turu** | Adımları görmek, anlatmaktan ikna edicidir |

Bütün çerçevelerde geçerli iki kural:

- **1. kare küçük resimdir.** Akışta, arkasında carousel olduğunu kimse bilmeden tek başına yarışır. Tek başına akışı durduracak biçimde tasarla ve yaz.
- **Carousel başına tek görsel şablon.** Bütün iç karelerde aynı yerleşim, yazı boyutu ve palet. Kareler arası çeşitlilik dağınık okunur; çerçeve sabit kalınca içerik değişir. Renkleri ve yazı tiplerini `.agents/marka.md` veya `.agents/tasarim.md` varsa oradan al; tasarım işi `pazarlama:gorsel` (henüz yayımlanmadıysa orijinal paketteki `image`).

---

## Çerçeve A: Değer Yığını (4-14 kare)

"İhtiyacın olan her şey" carousel'i. Kapak bir eksiksizlik iddiası kurar (tam bir sayı ve tam bir teslimat) ve her kaydırma bu borcu öder.

| Kare | İş | Kalıp |
|---|---|---|
| 1, Kapak | Tam sayıyı ve tam teslimatı söyle. Belirlilik ölçeği baştan kanıtlar. | "[Kitle/sonuç] için [N] [kaynak türü]" |
| 2'den N−1'e, Değer | Karede tek öğe veya kategori, her birinde 3-6 somut alt öğe. Aynı görsel şablon, dolgu kare yok. | "[Kategori/öğe]: [alt öğeler]" |
| N, Kapanış | Kaydırmayı eyleme çevir. | "[Kazanç] için [eylem]": anahtar kelimeyle yorum, takip, profildeki bağlantı |

**Tam sayı neden önemli:** "27 ücretsiz araç", "en iyi ücretsiz araçlar"dan iyi çalışır (orijinal pakete göre), çünkü sayı denetlenebilir bir sözdür: okur teslim edip etmediğini kontrol edebilir. Dolguyla yukarı yuvarlamak, sayının kurduğu güveni bozar.

*SaaS örneği:* "Kayıt sonrası e-postaları için 12 ChatGPT komutu" → her karede bir komut ve kullanım yeri → "Tam listeyi göndermem için yoruma KOMUT yaz."

*E-ticaret örneği:* "Kuru cilt için 9 adımlık kış bakım listesi" → her karede bir adım ve hangi ürün türüyle yapıldığı → "Kaydet, alışverişte açarsın."

**Hata:** Daha büyük bir sayıya ulaşmak için dolgu kare. Gerçek sayıya in; derli toplu bir 8, dolgulu bir 14'ü geçer.

**Not:** "Yoruma X yaz, DM'den göndereyim" akışında gönderdiğin mesaj ve topladığın iletişim bilgisi için `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` ve `references/kvkk.md` (hukuki tavsiye değildir). Bu akışla e-posta toplamak `pazarlama:lead-miknatisi` konusudur.

---

## Çerçeve B: Problem-Kanıt (6-10 kare)

"X'i yaptım, sistem bu" carousel'i. Kanca tavsiye değil, olgu olarak söylenmiş bir *sonuçtur*; son kare makbuzu gösterir ve 1. karenin açtığı döngüyü kapatır.

| Kare | İş | Kalıp |
|---|---|---|
| 1, Kanca | Sayılı, belirli, kişisel bir iddia. İpucu değil, sonuç. | "[Biz X yaptık]. [Sayılı belirli sonuç]." |
| 2, Problemi yeniden çerçevele | *Gerçekte* neyin yanlış gittiğini adlandır ki okur kendini tanısın. | "Asıl sorun: [adı konmuş sorun]" |
| 3-4, Mekanizma | Gerçek sistemi göster: adı konmuş araçlar, adı konmuş adımlar. | "Sistem: [araçlar/adımlar]" |
| 5'ten N−1'e, Ayrıntı | Komutun kendisi, şablon veya adım adım süreç. Kaydedilmeye değer kısım budur. | "[Komut veya süreç ayrıntısı]" |
| N, Kanıt | Gerçek çıktı. Açıklama değil, ekran görüntüsü. | "[Çıktının ekran görüntüsü]: makbuz" |

**Motor açık döngüdür:** 1. kare iddia eder, son kare kanıtlar, aradaki her şey nasıl olduğunu anlatır. Okur makbuzun gerçek olup olmadığını görmek için kaydırır.

*SaaS örneği:* "Tek bir kayıt sonrası e-postasıyla abone kaybını %22 azalttık." → asıl sorun (fiyat değil, ilk kullanım) → dizinin yapısı → e-postanın kendisi → elde tutma grafiği.

*Mobil uygulama örneği:* "Uygulama mağazası yorum puanımızı 3,9'dan 4,6'ya çıkardık." → asıl sorun (memnun kullanıcıya hiç sorulmuyordu) → yorum isteğinin zamanı → uygulama içi metin → mağaza ekranı. Yorum isteme kuralları için `pazarlama:uygulama-magazasi`.

**Hata:** Belirsiz mekanizma kareleri ("iş akışını optimize et"). Ortadaki kareler araç ve adım adı vermezse kanıt karesi sistem gibi değil, şans gibi okunur. Ekran görüntüsünde müşteri adı, telefon veya e-posta görünüyorsa kapat.

---

## Çerçeve C: Taktik Listesi (6-10 kare)

"Numaralı teknikler" carousel'i. Aykırı bir kapak, çoğu kişinin bunu yanlış yaptığını hissettirir; her numaralı taktik kaydırmayı tek başına yeniden kazanır.

| Kare | İş | Kalıp |
|---|---|---|
| 1, Aykırı kanca | Çoğu kişinin başaramadığını ima eden bir veri veya iddia. | "[Çoğu kişinin X'te başarısız olduğunu ima eden veri]" |
| 2, Problem | Yaygın yaklaşımın neden işe yaramadığı, mümkünse bir benzetmeyle. | "Sorun: [neden işe yaramıyor]" |
| 3'ten N−1'e, Numaralı taktikler | Karede tek adı konmuş teknik. Kötü-iyi karşılaştırması her taktiği anında anlatır. | "Taktik #[n]: [adı konmuş teknik]" |
| N, Sentez + kapanış | Taktikleri bağlayan tek satırlık tez, sonra kaydet/paylaş/takip çağrısı. | "[Taktikleri bağlayan tez]" + [CTA] |

**Her tekniğe ad ver.** "3 saniye kuralı" paylaşılır ve akılda kalır; "kısa tut" ikisini de yapmaz. Adı olan teknikler dolaşır; insanlar tekrar eder ve kaynağı anar.

*SaaS örneği:* "Deneme e-postalarının çoğu hiç açılmıyor." → neden (makbuz gibi okunuyorlar) → Taktik #1: Kurucudan gelen gönderen adı, Taktik #2: Tek soruluk konu satırı ... → "Deneme e-postasını bir konuşmanın ilk mesajı gibi yaz. Bir sonraki dizin için kaydet."

Kapaktaki veri gerçek ve kaynaklı olmalı; kendi verin yoksa iddiayı daralt ("Bizim deneme e-postalarımızın yarısı açılmıyordu").

**Hata:** Birbirini tekrar eden taktikler. Her kare tek başına ayakta durmalı; iki taktik tek fikre iniyorsa birleştir ve kısalt.

---

## Çerçeve D: İsyan Çıkışı (4-8 kare)

"Birinin söylemesi gerekiyordu" carousel'i. Kişilik öndedir ve bilerek kutuplaştırır; yapı, öfkeyi *adil* tutmak için vardır ki kırgınlık gibi değil kararlılık gibi okunsun.

| Kare | İş | Kalıp |
|---|---|---|
| 1, Kışkırtıcı iddia | Yaygın bir uygulama hakkında sevilmeyecek görüş. | "Pek sevilmeyecek görüş: [yaygın uygulama]" |
| 2'den N−2'ye, Argümanı büyüt | Duyulara hitap eden, belirli ayrıntı. Kusuru göster, soyut işaret etme. Her kare çıtayı yükseltir. | "[Giderek artan, belirli şikâyet]" |
| N−1, Adalet dönüşü | "Yanlış anlaşılmasın...": neyi hedef *almadığını* netleştir. Araca değil tembelliğe, kişiye değil uygulamaya. | "[X]'i her gün kullanıyorum. Benim derdim [Y]." |
| N, Kapanış | Kararlı, kişilik taşıyan bir veda. İmzalı isyan sahiplenilmiş görüş gibi okunur. | "[Kararlı kapanış]: [ad/persona]" |

**İşi yapan adalet dönüşüdür.** Onsuz bağırıyorsundur; onunla net bir çizgi çekersin ve net çizgiler alıntılanır. En düşmanca yorumu da önceden karşılar.

*Örnek:* "Yapay zekâya yazdırılan LinkedIn gönderileri size müşteri kaybettiriyor." → ayrıntılar (aynı "sadece X değil, aynı zamanda Y" kalıbı, aynı "oyunun kurallarını değiştiren" kelimeleri, yaşanmış tek bir ayrıntı yok) → "Yanlış anlaşılmasın, yapay zekâyı her gün kullanıyorum. Benim derdim ilk taslağı yayımlamak." → "Konuştuğun gibi yaz. [Ad]"

**Hatalar:** Adalet dönüşünü atlamak (öfkeli okunur, linç davet eder), kendi ürününün veya içeriğinin açıkça yaptığı bir şeye isyan etmek (yorumlar bulur). Rakibi adıyla, logosuyla veya ima edilecek biçimde hedef alma; karşılaştırma ve kötüleme kuralları için `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (hukuki tavsiye değildir).

---

## Çerçeve E: Demo Turu (5-11 kare)

Ürün veya iş akışı içeriği için "çalışırken izle" carousel'i. Önce bitmiş sonucu, sonra adımları göster; sonuç süreç için dikkat kazanır.

| Kare | İş | Kalıp |
|---|---|---|
| 1, Ürün + sonuç | Marka/ürün ve bitmiş sonuç. Ne elde edileceğiyle başla. | "[Ürün] + [sonuç], bitmiş hâli" |
| 2, Çözdüğü problem | Bunun yerini aldığı belirli sıkıntı. | "[Yerini aldığı belirli sıkıntı]" |
| 3, Sürece genel bakış | Ayrıntıdan *önce* numaralı adım listesi. Bütün yolu görmek kaydırma ortasında bırakmayı azaltır; okur yolun ne kadar olduğunu bilince devam eder. | "[Süre] içinde [sonuç] için [N] adım" |
| 4'ten N−1'e, Adım adım | Her adım için gerçek bir ekran görüntüsü ve kısa açıklama. Gerçek ekranlar; maket görüntü buharlaşan vaat gibi okunur. | "[n]. adım: [ekran görüntüsü] + [açıklama]" |
| N, Sonuç + konum | Tam boy çıktı ve tek satırlık marka bakışı. | "[Son çıktı] + [konumlandırma satırı]" |

**Ana hamle önce genel bakış, sonra ayrıntıdır** (yemek tariflerinin malzemeyi tariften önce vermesi gibi): 3. karede "4 adım, 10 dakika" görmüş okur bitirir; haritası olmadan 1. adıma bırakılan okur 2. adımda çıkar.

*SaaS örneği:* "Pazaryeri siparişlerinden haftalık rapora 4 adımda" → sıkıntı (her pazartesi elle tablo) → 4 adımlık genel bakış → her adım için bir ekran → bitmiş rapor + "Analist tutmadan haftalık rapor isteyen pazarlamacılar için."

**Hata:** Fazla arayüz içeren ekran görüntüleri. Eyleme kırp, ilgili düğmeyi yakınlaştır, tek bir okla işaretle; her ekran görüntüsü küçük resim boyutunda anlaşılmalı.

---

## Platform notları

- **Instagram:** Kareler 1080×1350 (4:5) (orijinal pakete göre). Bir carousel en çok 20 görsel veya video içerir ([Instagram Graph API: medya](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media), İngilizce); yukarıdaki kare aralıkları tamamlanma oranının korunduğu aralıklardır (orijinal pakete göre). Aranabilir metni açıklama taşır: kancayı yeniden söyle ve bağlam ekle, 1. kareyi aynen tekrarlama. 1. kare profil ızgarasında küçük resim olarak da görünür.
- **LinkedIn (belge gönderisi):** PDF olarak yükle (en çok 100 MB ve 300 sayfa; [LinkedIn: belge yükleme](https://www.linkedin.com/help/linkedin/answer/a518909), İngilizce). Kare veya 4:5. LinkedIn sayfa sayısını gösterir; Değer Yığını'nın tam sayılı kapağı burada iyi çalışır. B2B kitle karede daha yoğun metni kaldırır, ama karede tek fikir kuralı geçerli. Belgenin üstündeki gönderi metni ikinci bir kancadır; "ekte" diye geçiştirme, ayrı bir gönderi gibi yaz.
- **TikTok fotoğraf modu:** Aynı çerçeveler çalışır; tempo daha hızlıdır, her çerçeveyi en düşük kare sayısına doğru kısalt.
- **Türkçe metin:** Türkçe kelimeler İngilizceden uzun olabilir; karedeki yazıyı Türkçe metinle sınayıp yazı boyutunu ona göre seç. Büyük harfle yazıyorsan "i" → "İ" dönüşümünü kontrol et (`pazarlama:reklam-kreatifi` → `references/dikey-video-ozellikleri.md`).

## Üretim kontrol listesi

- [ ] 1. kare tek başına akış gönderisi olarak çalışıyor (test: arkasında carousel olmasa akışı durdurur muydu?)
- [ ] Karede tek fikir; bir kare iki cümlelik hazırlık istiyorsa böl
- [ ] Bütün iç karelerde aynı görsel şablon
- [ ] Kapakta verilen sayı tam olarak teslim ediliyor (dolgu yok, yuvarlama yok)
- [ ] İddialar ve sayılar gerçek ve senin; uydurma istatistik veya başkasının ekran görüntüsü yok
- [ ] Ekran görüntülerinde kişisel veri (ad, telefon, e-posta, sipariş numarası) kapatıldı
- [ ] Metin küçük resim boyutunda okunuyor (1080 piksel genişlikte en az ~28 punto; orijinal pakete göre)
- [ ] Son karede üç değil, tek CTA
- [ ] Hitap bütün karelerde ve açıklamada aynı (sen/siz)
- [ ] Açıklama veya gönderi metni kendi kancasıyla yazıldı, 1. karenin tekrarı değil
- [ ] İş birliği varsa "Reklam" veya "Tanıtım" etiketi açıklamanın başında ve görselde (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`)

## Neyin işe yaradığını ölçmek

Carousel'i beğeniyle değil, **kaydetme ve tamamlanma** ile değerlendir: kaydetme başvuru değerini gösterir (carousel'in algoritmadaki kazancı; orijinal pakete göre). Kare bazında analiz olan yerlerde (Instagram profesyonel hesap istatistikleri, LinkedIn belge analizi veya üçüncü taraf araçlar) okurun bıraktığı kare, kaydırma zincirini hangi karenin kırdığını gösterir. Carousel kötü giderse çözüm çoğu zaman 1. karedir (akışı durdurmadı) veya çerçeve seçimidir (liste içeriği isyan yapısına zorlanmış), ortadaki kareler değil. Çerçeve bazında performansı izle ve kitlene uyan ikisine yüklen. Analiz akışı için viral içeriği tersine çözme rehberi: [tersine-cozme.md](tersine-cozme.md).
