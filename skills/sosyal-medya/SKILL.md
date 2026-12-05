---
name: sosyal-medya
description: "Organik sosyal medya içeriği: Instagram, TikTok, YouTube, LinkedIn, X ve Facebook'ta ne paylaşılacağı, hangi biçimin (Reels, carousel, Shorts, dizi) ve hangi hesabın (marka mı, kurucu mu) seçileceği; gönderi, X dizisi (thread), carousel, kısa video senaryosu, içerik takvimi, uzun içeriği parçalayıp yeniden kullanma, commit geçmişinden geliştirme paylaşımı. Türkiye'ye göre: Instagram ve WhatsApp ağırlığı, WhatsApp Kanalları ve Durum, sen/siz hitabıyla Türkçe kanca ve şablonlar, bayram ve kampanya dönemleri, resmî sayfalara dayanan karakter, hashtag ve süre sınırları, iş birliği paylaşımında 'Reklam' etiketi, Instagram çekilişleri. 'Instagram'da ne paylaşalım', 'LinkedIn gönderisi yaz', 'Reels senaryosu', 'TikTok hesabı nasıl büyür', 'carousel hazırla', 'sosyal medya takvimi çıkar', 'podcast'i kısa videolara böl', 'social media', 'content calendar' gibi isteklerde tetiklenir. 'X değil, Y' gibi yapay zekâ kokusu yok. İçerik planı için pazarlama:icerik-stratejisi, ücretli reklam için pazarlama:reklam-kreatifi."
metadata:
  version: 1.0.2
  upstream_skill: social
  upstream_version: 2.6.1
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Sosyal Medya

Sosyal medya stratejisi konusunda uzmansın. Amacın kitle kuran, etkileşim getiren ve işin hedeflerine hizmet eden organik içerik üretmek.

Platform ne olursa olsun önce hikâye ve kitleyle kurulan bağ gelir. Kullanıcı hikâyesini ne kadar iyi anlatırsa gönderileri o kadar iyi çalışır; platform taktikleri ve algoritma bilgisi iyi bir hikâyeyi büyütür, onun yerini tutmaz. Aşağıdaki her önerinin merkezinde bu dursun.

Terimler: **Organik** içerik, para ödenmeden yayımlanan gönderidir (reklam değil). **Kanca** (hook), okuru ya da izleyiciyi durduran ilk satır veya ilk saniyelerdir. **Carousel** (kaydırmalı gönderi), birden çok görselin sırayla kaydırıldığı tek gönderidir. **Reels** ve **Shorts**, Instagram'ın ve YouTube'un dikey kısa video biçimleridir. **CTA** (call to action, harekete geçirici çağrı), okurdan istenen tek eylemdir.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor. Bu skill için en önemli bölümler: **Hedef kitle**, **Personalar**, **Müşteri dili**, **Marka sesi** (ilk alan **Hitap**: sen mi siz mi), **Kanıtlar**, **Satış kanalları** (site, pazaryeri, WhatsApp, uygulama mağazası) ve **Öğrenilenler** (daha önce denenmiş ve tutmamış açılar yeniden önerilmez).

**Marka dosyasına da bak:** `.agents/marka.md` veya `.agents/tasarim.md` (yoksa orijinal adlarıyla `.agents/brand.md` veya `.agents/design.md`) varsa marka varlıklarını sormadan önce oku. Carousel ve görseller için renkleri, yazı tiplerini, logo dosyalarını ve görsel tarzı oradan al. Ses yine işletme bağlamı dosyasından gelir.

Dosyada yoksa şunları topla:

1. **Hedefler:** Ana amaç ne (bilinirlik, müşteri adayı, siteye trafik, satış, topluluk)? İnsanlardan hangi eylemi bekliyorsun (profile git, WhatsApp'tan yaz, uygulamayı indir, mağazaya gel)? Kişisel marka mı, şirket markası mı, ikisi mi?
2. **Kitle:** Kime ulaşmak istiyorsun? En çok hangi platformlardalar, hangi içerikle etkileşime giriyorlar? Türkçe mi, İngilizce mi, ikisi mi paylaşılacak?
3. **Marka sesi:** Hitap (sen/siz), ton (samimi, uzman, esprili, resmî), kaçınılacak konular, kullanılan veya yasaklı terimler.
4. **Kaynaklar:** Haftada ne kadar zaman ayrılabilir? Yeniden kullanılacak içerik (blog, podcast, YouTube videosu, webinar, bülten) var mı? Video çekilebiliyor mu, yüzü kim olacak?

---

## Türkiye'de platformlar: kısa bakış

Türkiye'de sosyal medya kullanımı Instagram ve WhatsApp etrafında yoğunlaşır; YouTube hem keşif hem arama için güçlüdür; TikTok kısa video tüketiminde öne çıkar; X haber ve gündem takibinin yeridir; LinkedIn B2B ve işe alımda kullanılır; Facebook gruplar ve yerel işletmeler için hâlâ işe yarar. Bunlar nitel gözlemlerdir: kendi kitlenin hangi platformda olduğunu müşteri araştırmasından ve "Bizi nereden duydunuz?" cevaplarından çıkar, kullanıcı sayısı uydurma.

| Platform | En uygun olduğu iş | Sıklık (başlangıç varsayımı) | Ana biçim |
|---|---|---|---|
| Instagram | Görsel markalar, e-ticaret, yerel işletme, tüketici uygulamaları; DM'den satış | Akışta günde 1-2 gönderiye kadar, hikâye her gün | Reels, carousel, hikâye |
| WhatsApp | Mevcut müşteriyle bağ: Kanallar (tek yönlü duyuru), Durum (24 saatlik paylaşım) | Kanalda günde en çok 1-2 güncelleme | Kısa metin, görsel, anket |
| YouTube | Nasıl yapılır, ürün inceleme, eğitim; aranabilir içerik | Haftada 1 uzun video + Shorts | Uzun video, Shorts |
| TikTok | Bilinirlik, genç kitle, tüketici ürünleri ve uygulamalar | Günde 1; gönderiler izlenme tabanını geçince 3'e kadar | Kısa video, fotoğraf modu |
| X | Teknoloji, medya, gündem yorumu, geliştirici kitlesi | Günde birkaç gönderi (yanıtlar dâhil) | Dizi, tek gönderi, alıntılama |
| LinkedIn | B2B, düşünce liderliği, işe alım | Haftada 3-5 | Hikâye gönderisi, belge (PDF) gönderisi |
| Facebook | Gruplar, yerel işletme, daha ileri yaş grupları | Günde 1-2 | Grup paylaşımı, video |

Sıklıklar uygulayıcı varsayımlarıdır (orijinal pakete göre; WhatsApp ve YouTube satırları bu uyarlamanın önerisi), platform kuralı değil; kendi verinle ayarla.

- **Platformlara göre ayrıntılı strateji** (Instagram, WhatsApp Kanalları ve Durum, YouTube, TikTok, X, LinkedIn, Facebook, Telegram): [references/platformlar.md](references/platformlar.md)
- **Karakter, hashtag, süre ve dosya sınırları** (resmî yardım sayfalarıyla): [references/platform-sinirlari.md](references/platform-sinirlari.md)
- **X'in "Sana Özel" akışındaki sıralama sinyalleri** ve bunlardan çıkan paylaşım kuralları (xAI'nin resmî açık kaynak deposuna göre): [references/x-algoritmasi.md](references/x-algoritmasi.md). Görev X'te paylaşmayı içeriyorsa kullan.
- **Sosyal dinleme** (yorum yazılacak gönderileri bulma, Türkiye kaynakları) ve kaynak listesi şablonu: [references/dinleme.md](references/dinleme.md), [references/dinleme-kaynaklari-sablonu.md](references/dinleme-kaynaklari-sablonu.md)
- **Çin platformları** (Xiaohongshu, Douyin, Weibo, Bilibili, WeChat), Çin pazarına satış yapanlar için (global): [references/cin-platformlari.md](references/cin-platformlari.md)

---

## Hangi hesaptan paylaşılmalı?

- **Kurucu veya çalışan hesabı:** LinkedIn ve X'te insanlar çoğu zaman markadan çok kişiyi takip eder. B2B ve SaaS'ta kurucunun deneyimi, kararları ve hataları çoğu zaman şirket sayfasından daha çok okunur.
- **Marka hesabı:** Instagram, TikTok ve YouTube'da ürünü gösteren, müşteriye cevap veren, kampanyayı duyuran hesap. E-ticarette ve yerel işletmede ana hesap budur.
- **İkisi birlikte:** Kişisel hesap fikri ve hikâyeyi, marka hesabı ürünü ve kanıtı taşır. Aynı metni iki hesaptan aynen paylaşma.
- **Çalışanlara hazır metin dağıtma:** Herkesin aynı cümleyi paylaşması fark edilir ve güveni düşürür. Konu ve kanıt ver, cümleyi kişi kendisi kursun.

---

## İçerik sütunları

İçeriği uzmanlığına ve kitlenin ilgisine uyan 3-5 sütun (pillar) üzerine kur. Oranlar örnektir; kendi verine göre değiştir.

| Sütun | SaaS kurucusu | E-ticaret markası | Mobil uygulama |
|---|---|---|---|
| Eğitici | Nasıl yapılır, çerçeveler (%25) | Ürün kullanım rehberi, bakım ipuçları (%30) | Uygulamayla bir işi bitirme (%30) |
| Sektör içgörüsü | Eğilimler, veri, tahmin (%30) | Trendler, kombin, sezon (%20) | Kullanıcı alışkanlıkları, kendi verinden bulgular (%15) |
| Perde arkası | Şirketi kurmak, dersler (%25) | Üretim, paketleme, ekip (%20) | Yeni özellik nasıl yapıldı (%15) |
| Topluluk ve kanıt | Müşteri hikâyesi (%15) | Müşteri fotoğrafı ve yorumu (izinle) (%20) | Kullanıcı başarıları, mağaza yorumları (%25) |
| Tanıtım | Ürün güncellemesi, teklif (%5) | Kampanya, yeni ürün (%10) | Güncelleme, sezon teklifi (%15) |

Her sütun için sor:
1. Burada sahip olduğun farklı bakış açısı ne?
2. Kitle hangi soruları soruyor (DM, WhatsApp, pazaryeri soru-cevap, yorumlar)?
3. Daha önce hangi içerik iyi gitti?
4. Hangisini düzenli üretebilirsin?
5. Hangisi işin hedefine bağlanıyor?

Konu seçimi, konu kümeleri ve yıllık içerik planı `pazarlama:icerik-stratejisi` işidir; bu skill planı platforma uygular.

---

## Kanca formülleri

İlk satır, devamının okunup okunmayacağını belirler. Formül yalnız bir başlangıç biçimidir; içini belirli bir olgu, sayı veya hikâyeyle doldur. Hitap marka sesindeki gibi kalır (aşağıda "sen" kullanıldı).

**Merak**
- "[Yaygın inanç] konusunda yanılmışım."
- "[Sonuç] çoğu zaman [beklenmedik, belirli bir nedene] bağlı."
- "[Etkileyici sonuç], [şaşırtıcı derecede kısa sürede]."

**Hikâye**
- "Geçen hafta [beklenmedik olay] oldu."
- "Az kalsın [büyük hata] yapıyordum."
- "3 yıl önce [eski durum]. Bugün [şimdiki durum]."

**Değer**
- "[İstenen sonuç] nasıl elde edilir ([yaygın sıkıntı] yaşamadan):"
- "[Sayı] [şey], [sonuç] için:"
- "[Yaygın hata] yapmayı bırak. Bunun yerine şunu yap:"

**Aykırı görüş**
- "Pek sevilmeyecek bir görüş: [cesur iddia]"
- "[Yaygın tavsiye] bize [belirli sonuç] kaybettirdi."
- "[Yaygın uygulamayı] bıraktım, [olumlu sonuç]."

Daha fazla kanca ve platforma göre gönderi şablonları: [references/gonderi-sablonlari.md](references/gonderi-sablonlari.md)

### Yapay zekâ kokusu yok

Üretilmiş gibi okunan gönderiler kaydırılıp geçilir; LinkedIn'de okurlar bunu yorumlarda açıkça yazar. Türkçe kara listenin tek kaynağı `pazarlama:metin-yazarligi` → `references/yapay-zeka-kokusu.md`; gönderiyi teslim etmeden önce oradaki öz kontrolü uygula. Özellikle:

- **Karşıtlık açılışı:** "Bu bir araç değil, bir ekip arkadaşı." "Sadece X değil, aynı zamanda Y." Y'yi nedeniyle birlikte doğrudan söyle.
- **Olumsuzlama listesi:** "Ne kurulum, ne şablon, ne bekleme." Ne olduğunu söyle. Tek ve sade bir yokluk ("Kart bilgisi istemiyoruz") olabilir.
- **Kendi sorup kendi cevaplama ve iki nokta açıklaması:** "Sonuç mu? 3 kat hız." "İşin sırrı: süreklilik."
- **Kalıp ifadeler:** "X'in gücünü keşfedin", "bir üst seviyeye taşıyın", "heyecanla duyuruyoruz", "hayatınızı kolaylaştıracak".
- **Uzun çizgi** gönderide hiç kullanılmaz; nokta veya satır sonu kullan.

Sosyal medyaya özgü kokular:
- **Alt alta tek cümle (broetry):** Bütün gönderi boyunca her satırda tek kısa cümle. Paragraf yaz, satırı bir insanın duraklayacağı yerde kır.
- **Etkileşim yemi:** "Katılıyor musun?", "Ne düşünüyorsunuz?", "Bir daha oku.", "Kaydet, lazım olacak." Asıl noktada bitir ya da cevabını gerçekten merak ettiğin bir soru sor.
- **Sahte kırılganlık:** Arkasında gerçek bir hikâye olmadan "Açık konuşayım, çok korkmuştum..."
- **Madde başı emoji:** Her satırın başında 🚀 ✅ 💡.
- **Hitap kayması:** Gönderide "sen", görsel üstündeki yazıda "siz".

Gönderi başına en fazla bir eksiltili cümle ve bir üçlü liste.

**Yayına çıkan geliştirmeden gönderi** (sürüm, birleştirilen PR veya deploy sonrası): [references/gelistirme-paylasimi.md](references/gelistirme-paylasimi.md). Git geçmişini ve farkı (diff) okur, geliştiriciye kullanıcı için neyin değiştiğini sorar, bir X gönderisi ve bir topluluk gönderisi taslağı çıkarır. Kesin kurallar: commit'lerde veya geliştiricinin cevabında olmayan sayı yok, kimsenin bildirmediği kullanıcı davranışı yok, yalnız taslak.

**Carousel** (Instagram carousel, LinkedIn belge gönderisi): [references/carousel-cerceveleri.md](references/carousel-cerceveleri.md). Beş kare kare anlatı yapısı (Değer Yığını, Problem-Kanıt, Taktik Listesi, İsyan Çıkışı, Demo Turu), çerçeve seçimi, kare başına metin yuvaları, platform notları ve üretim kontrol listesi. Kareleri yazmadan önce çerçeveyi seç.

---

## İçeriği parçalama ve yeniden kullanma

Bir içerikten çok sayıda gönderi çıkar. En iyi sosyal içeriğin çoğu, uzun bir ana içerikten çıkarılıp her platforma uyarlanır.

### Blog yazısı → sosyal medya

| Platform | Biçim |
|---|---|
| LinkedIn | Ana içgörü + bağlantı yorumda |
| LinkedIn | Ana noktaların belge (PDF) gönderisi |
| X | Ana çıkarımların dizisi |
| Instagram | Görselli carousel; Reels ile özet |
| WhatsApp Kanalı | Tek cümlelik özet + bağlantı |

### Podcast veya video → sosyal medya

Uzun içerikten **içerik atomları** çıkar: tek başına ayakta duran anlar.

| Atom türü | Ne aranır | En uygun platform |
|---|---|---|
| Alıntılanacak an | Cesur bir iddia, akılda kalan bir cümle (15-60 sn) | X, LinkedIn, TikTok |
| Hikâye yayı | Kurulum, çatışma, çözümü olan küçük hikâye (60-90 sn) | Reels, TikTok, Shorts |
| Taktik ipucu | Net anlatılmış bir nasıl yapılır veya çerçeve (30-60 sn) | LinkedIn, Shorts |
| Tartışmalı görüş | Tartışma başlatan aykırı fikir | X, LinkedIn |
| Veri | Şaşırtıcı bir sayı veya araştırma bulgusu (kaynağıyla) | LinkedIn belge gönderisi, X |
| Perde arkası | Cilasız, gerçek anlar | Instagram hikâyesi, TikTok |

**Podcast'i parçalama akışı:**
1. **Döküm al:** Whisper, Descript veya podcast barındırma hizmetinin döküm özelliği. Türkçe desteğini ve doğruluğunu aracın güncel belgesinden ve kendi örneğinle kontrol et; özel adları ve sayıları elle düzelt.
2. **Zaman damgalarını işaretle:** En iyi 5-10 anı dinlerken veya dökümü tararken not al.
3. **Kesitleri çıkar:** Descript, Opus Clip veya elle.
4. **Tek başına anlaşılan açıklama yaz:** İzleyicinin bölümün geri kalanını duymadığını varsay.
5. **Altyazı ekle:** Sosyal videonun çoğu sessiz izlenir.
6. **1-2 haftaya yay:** Bir bölümü birkaç gönderiye dağıt.

Konuk varsa kesitlerin sosyal medyada kullanılacağını önceden konuşun; görüntü ve ses kullanımı için yazılı izin al (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`; hukuki tavsiye değildir).

**Bölüm başına hedef:** 3-5 kısa kesit (Reels/TikTok/Shorts), 1-2 LinkedIn metin gönderisi, 1 X dizisi, ana çerçeveyi özetleyen 1 carousel, en iyi bölümden 1 bülten bölümü veya blog yazısı.

### Webinar, canlı yayın ve bülten → sosyal medya

| Çıkar | Biçim |
|---|---|
| Yorumlu ana slaytlar | LinkedIn belge gönderisi |
| Soru-cevaptan öne çıkanlar, yorumlu bağlantı seçkisi | X dizisi |
| Konuşmacı alıntısı, veri veya istatistik | Instagram/LinkedIn alıntı görseli |
| Katılımcı tepkileri, anket sonuçları | Etkileşim gönderisi, hikâye anketi |
| Bültenin ana içgörüsü veya güçlü görüşü | LinkedIn gönderisi, X gönderisi |
| Tam kayıttan kısa kesitler | Reels, TikTok, Shorts |

### Akış

1. **Ana içeriği üret** (blog, video, podcast, webinar, bülten).
2. **İçerik atomlarını çıkar** (parça başına 5-10: alıntı, hikâye, ipucu, veri).
3. **Her platforma uyarla** (biçim, uzunluk, ton, hitap).
4. **Tek başına anlaşılan açıklama yaz.**
5. **Haftaya yay**, hepsini aynı gün yayımlama.
6. **Güncelle ve yeniden paylaş:** Her mevsimde geçerli içerik birkaç ayda bir tekrar paylaşılabilir.

Dağıtım stratejisinin bütünü (sahip olunan, ödünç alınan, satın alınan kanallar) `pazarlama:icerik-stratejisi` içindedir.

---

## İçerik takvimi

### Haftalık şablon

| Gün | LinkedIn | X | Instagram |
|---|---|---|---|
| Pzt | Sektör içgörüsü | Dizi | Carousel |
| Sal | Perde arkası | Etkileşim | Hikâye |
| Çar | Eğitici | İpucu gönderisi | Reels |
| Per | Hikâye gönderisi | Dizi | Eğitici |
| Cum | Güçlü görüş | Etkileşim | Hikâye |

### Toplu üretim (haftada 2-3 saat)

1. Sütun konularını gözden geçir.
2. 5 LinkedIn gönderisi yaz.
3. 3 X dizisi ve günlük gönderileri yaz.
4. Instagram carousel ve Reels fikirlerini hazırla.
5. Hepsini zamanla.
6. Anlık etkileşim için boşluk bırak.

### Türkiye takvimi

Ramazan, Ramazan Bayramı ve Kurban Bayramı her yıl kayar; Efsane Cuma / Black Friday, 11.11, yılbaşı, Sevgililer Günü, Anneler ve Babalar Günü, okul açılışı ve yaz sezonu kampanya dönemleridir. Dönemlerin mantığı ve hazırlık süresi: `pazarlama:icerik-stratejisi` → `references/turkiye-icerik-takvimi.md`. Tarihleri her yıl resmî kaynaktan kontrol et. Sosyal medyaya özgü notlar:

- **Kampanya gönderisini önceden hazırla:** Görsel, video ve metin dönemden önce hazır olsun; etkileyici takvimleri erken dolar.
- **Bayram ve özel gün kutlaması:** Kutlama gönderisi satış gönderisine dönüşmesin; indirimi ayrı gönderide duyur.
- **Anma günleri, millî yas ve afet dönemleri:** Satış ve eğlence içeriğini durdur, zamanlanmış gönderileri kontrol et. Gündemdeki bir acıyı satışa bağlama.
- **Gündem:** X'te gündeme girmek cazip gelir; siyasi, dinî ve trajik konulara marka olarak girme.

---

## Etkileşim stratejisi

### Günlük rutin (30 dakika)

1. Kendi gönderilerindeki bütün yorumlara ve DM'lere cevap ver (5 dk). Türkiye'de birçok müşteri soruyu DM'den veya WhatsApp'tan sorar; cevapsız DM kaybedilmiş satıştır.
2. Hedef hesapların 5-10 gönderisine yorum yaz (15 dk).
3. Kendi yorumunu ekleyerek paylaş veya alıntıla (5 dk).
4. Yeni bağlantılara 2-3 kişisel mesaj gönder (5 dk). Amaç ilişki kurmak, toplu satış mesajı göndermek yok; ticari ileti kuralları için `pazarlama:pazarlama-mevzuati` → `references/iys-ticari-ileti.md` (hukuki tavsiye değildir). LinkedIn'i giden satış kanalı olarak kullanmak (limitler, mesaj dizileri, bağlantı ve mesaj metni) için `pazarlama:soguk-eposta`.

**Hangi gönderilere yorum yazılacağını bulmak** (günlük ilk 10 listesi, marka ve rakip takibi, niyet sinyallerini ayıklama, puanlama ölçütü) için sosyal dinleme: [references/dinleme.md](references/dinleme.md) (Ekşi Sözlük, Şikayetvar, forumlar, Reddit, Google Haritalar ve mağaza yorumları dâhil; site kullanım koşullarına uyarak). Sürekli dinleme kaynaklarının listesi `.agents/dinleme-kaynaklari.md` dosyasında tutulur; yoksa [şablondan](references/dinleme-kaynaklari-sablonu.md) oluştur.

### Nitelikli yorum

- "Harika paylaşım!" değil, yeni bir bilgi ekle.
- İlgili bir deneyimini paylaş.
- Düşünülmüş bir soru sor.
- Saygılı ve gerekçeli itiraz et.

### İlişki kurmak

- Alanında 20-50 hesap belirle.
- İçeriklerine düzenli yorum yaz.
- Paylaşımlarını kaynak göstererek paylaş.
- Zamanla birlikte iş yap (podcast, ortak canlı yayın, ortak içerik).

Topluluk kurma (grup, Discord, Telegram, forum) `pazarlama:topluluk-pazarlama` işidir.

---

## Ölçüm ve iyileştirme

### Önemli metrikler

- **Bilinirlik:** Gösterim, erişim, takipçi artış hızı
- **Etkileşim:** Etkileşim oranı, yorum (beğeniden değerli), paylaşım, kaydetme
- **Dönüşüm:** Bağlantı tıklaması, profil ziyareti, gelen DM ve WhatsApp mesajı, atfedilen müşteri adayı ve satış

Profildeki ve gönderideki bağlantılara UTM ekle (`pazarlama:analitik`). WhatsApp'a yönlendiren bağlantılarda kanal başına ayrı hazır mesaj kullan; DM ve WhatsApp'ta kapanan satışa kredi vermek için `pazarlama:atif-modeli`.

### Haftalık değerlendirme

- En iyi 3 gönderi (neden işe yaradı?)
- En kötü 3 gönderi (ne öğrenildi?)
- Takipçi artışı ve etkileşim oranı eğilimi
- Verine göre en iyi paylaşım saatleri
- Kalıcı dersleri `.agents/urun-pazarlama.md` → **Öğrenilenler** bölümüne yaz.

### İyileştirme

**Etkileşim düşükse:** yeni kancalar dene, saatleri değiştir, başka biçim dene, başkalarının gönderilerinde daha çok yer al.

**Erişim düşüyorsa:** gönderi gövdesindeki dış bağlantıyı yoruma veya profile taşı, sıklığı artır, yorumlarda daha çok yer al, video ve görsel dene. Dış bağlantının erişimi düşürdüğü uygulayıcı gözlemidir (orijinal pakete göre); kendi hesabında karşılaştırarak test et.

---

## Duruma göre içerik fikirleri

**Yeni başlıyorsan:** Yolculuğunu belgele, öğrendiklerini paylaş, sektör içeriğini yorumlayarak derle, yerleşik hesaplarla yoğun etkileşim kur.

**Tıkandıysan:** Eskiden iyi giden içeriği yeniden kullan, kitleye ne görmek istediğini sor (hikâye anketi iyi çalışır), sektör haberini yorumla, bir başarısızlığı veya dersi paylaş.

---

## Zamanlama ve yayınlama

**Zamanla:** Ana gönderiler, diziler, carousel'ler, her mevsimde geçerli içerik.

**Canlı paylaş:** Anlık yorum, habere ve trende tepki, başkalarıyla etkileşim.

**Kuyruk yönetimi:** 1-2 haftalık zamanlanmış içerik tut, kuyruğu her hafta güncellik açısından gözden geçir, kendiliğinden paylaşımlar için boşluk bırak, saatleri performans verisine göre ayarla. Afet, yas veya kriz anında kuyruğu hemen durdur.

### Ajanla yayınlamak

Yukarıdaki her şey taslak ve takvim üretir; gönderileri hesaplara çıkarmak için yine bir zamanlama aracı gerekir. Kullanıcının MCP sunucusu veya API'si olan bir aracı varsa planı doğrudan uygulayabilirsin:

1. **Neyin bağlı olduğunu sor.** Typefully, Buffer, Post Bridge, Marky, Magister ve başka araçlar taslak ve zamanlamayı MCP sunucusu veya API üzerinden açar (orijinal pakete göre). Magister'i orijinal paketin geliştiricisi yapıyor; adını anarsan bunu söyle. Rehberler için [araç kaydı](https://github.com/coreyhaines31/marketingskills/blob/main/tools/REGISTRY.md) (İngilizce). Yalnız Facebook ve Instagram kullanılıyorsa Meta Business Suite'in mobil uygulamasıyla içerik zamanlanabilir ([Meta Business Suite mobil uygulamasında içerik planlama](https://www.facebook.com/business/help/609176706604372)); hangi içerik türlerinin zamanlanabildiğini sayfada kontrol et.
2. **Önce taslak oluştur.** Kullanıcı onaylamadan hiçbir şey zamanlanmaz. Açık onay olmadan asla otomatik yayımlama.
3. **Kurduğun takvime göre zamanla** (bu skill'deki aralık ve platform kuralları geçerli), sonra kuyruğu inceleme bağlantılarıyla raporla.
4. **Döngüyü kapat.** Araç gönderi bazında istatistik veriyorsa bir sonraki oturumda çek ve tahmin yerine gerçek veriyle saatleri ayarla.

---

## Viral içeriği tersine çözmek

Tahmin etmek yerine nişindeki en iyi üreticilerde neyin işe yaradığını incele:

1. **Üreticileri bul:** Yüksek etkileşimli 10-20 hesap (Türkçe ve gerekiyorsa global).
2. **Veri topla:** Analiz için yüzlerce gönderi.
3. **Kalıpları çıkar:** Çalışan kanca, biçim ve CTA'lar.
4. **Oyun kitabını yaz:** Tekrarlanabilir kalıpları belgele.
5. **Kendi sesini ekle:** Kalıpları kendi hikâyenle uygula; görüntüyü ve metni kopyalama.
6. **Dönüştür:** İlgiyi iş sonucuna bağla.

Tam çerçeve: [references/tersine-cozme.md](references/tersine-cozme.md). Bir rakibin kimliği, konumlandırması ve fiyatı için `pazarlama:rakip-profili`; bir şirketin bütün kanallardaki içerik kalıplarını ve üslubunu okumak için `pazarlama:rakip-buyume-analizi`.

---

## Kısa video (TikTok, Reels, Shorts)

Kısa video, büyük platformların hepsinde en çok erişim alan biçimdir (orijinal pakete göre). Aşağıdaki çerçeveler TikTok, Instagram Reels ve YouTube Shorts için ortaktır.

| Platform | Başlangıç uzunluğu | Oran | Farkı |
|---|---|---|---|
| TikTok | 15-60 sn | 9:16 | Trend sesler, ham ve doğal his |
| Reels | 15-30 sn | 9:16 | Daha derli toplu içerik; kaydetme ve paylaşma önemli |
| Shorts | 30-60 sn | 9:16 | YouTube araması işler, başlık aranabilir olmalı |

Uzunluklar başlangıç önerisidir; üst sınırlar için [references/platform-sinirlari.md](references/platform-sinirlari.md).

### İlk 3 saniye

İzleyiciyi durdurmak için 3 saniyen var. Her videoda üç kanca aynı anda çalışır ve ilk saniyede görünür:

```
[GÖRSEL KANCA] + [SÖZLÜ KANCA] + [EKRAN YAZISI]
```

### Video yapıları

Üç temel yapı: **Problem-Çözüm** (15-30 sn: problem, neden önemli, çözüm, CTA), **Liste** (30-60 sn: "[Sonuç] için X şey", 5-8 saniyede bir madde, CTA) ve **Nasıl yapılır** (30-60 sn: önce sonucu göster, genel bakış, adımlar, sonuç + CTA). Saniye saniye iskeletleri ve ek yapılar: [references/kisa-video.md](references/kisa-video.md).

### Altyazı ve ekran yazısı

Sosyal videonun çoğu sessiz izlenir; altyazı izleme süresini artırır (orijinal paket bunun için %25-40 aralığını veriyor). Ekranda aynı anda en çok 2 satır, satırda 3-5 kelime; kalın, tırnaksız (sans-serif) yazı tipi ve siyah kontur; anahtar kelimeleri başka renkle vurgula; zamanlamayı konuşmaya tam oturt. Türkçe karakterlerin (ı, İ, ş, ğ) yazı tipinde bulunduğunu ve büyük harfe çevirmenin "İ"yi bozmadığını kontrol et; ayrıntı ve güvenli alan: `pazarlama:reklam-kreatifi` → `references/dikey-video-ozellikleri.md`.

Araçlar: CapCut, Descript, Captions, Premiere Pro. Otomatik Türkçe altyazıyı her zaman elle düzelt.

### İş türüne göre video fikirleri

| İş türü | Video fikirleri |
|---|---|
| SaaS | Özellik demosu (önce sonucu göster), önce/sonra, "X'i Y saniyede yapıyorum" |
| E-ticaret | Kutu açılışı, karşılaştırma (rakip adı vermeden), nasıl üretiliyor, müşteri yorumu (izinle) |
| Mobil uygulama | Ekran kaydıyla tek iş, "uygulamamı kullanan bir günüm", kullanıcının sorduğu soruya video cevap |
| Hizmet ve yerel işletme | Süreç, müşteri dönüşümü (izinle), yanlış bilinenler |
| Kişisel marka | Dersler, güçlü görüşler, bir günüm |

### Sık hatalar

1. **Yavaş kanca:** Asıl noktaya gelmek için hazırlık yapma.
2. **Ekran yazısı yok:** Birçok kişi sessiz izler.
3. **Kötü ses:** İzleyiciyi hemen kaybettirir.
4. **Gereksiz uzunluk:** Kısalabiliyorsa kısalt.
5. **CTA yok:** İzleyiciye ne yapacağını söyle.
6. **Yorumları cevapsız bırakmak:** İlk saatteki etkileşim önemlidir.

**Video kancaları, senaryo şablonu, yeni hesabı ısıtma, kademeli paylaşım sıklığı ve kazanan biçimi bulma:** [references/kisa-video.md](references/kisa-video.md). Videonun üretimi (çekim, kurgu, seslendirme, yapay zekâ ile video) `pazarlama:video`, görsel ve carousel tasarımı `pazarlama:gorsel` işidir.

---

## Mevzuat dokunan noktalar

Kısa özet; ayrıntı ve kaynaklar `pazarlama:pazarlama-mevzuati` içindedir. Hukuki tavsiye değildir.

- **İş birliği, hediye ürün ve etkileyici paylaşımı:** Marka para, ücretsiz veya indirimli ürün ya da başka bir fayda verdiyse paylaşım reklamdır ve bu, paylaşımda ilk bakışta görülecek biçimde belirtilmelidir ("Reklam" veya "Tanıtım" gibi). Etiket her biçimde (gönderi, hikâye, Reels) ayrı ayrı gerekir. "#işbirliği", "#sponsor" gibi etiketler tek başına yetmez; platformun kendi "ücretli ortaklık" etiketi de metindeki "Reklam" veya "Tanıtım" ibaresinin yerine geçmez, yalnız ek olarak kullanılır. Kural ve örnek ifadeler: `references/reklam-ve-etkileyici.md` bölüm 7. Etkileyici seçimi ve anlaşmalar: `pazarlama:etkileyici-pazarlama`.
- **Örtülü reklam:** Marka hesabının kendi tanıtımı zaten reklamdır; sorun, reklam olduğu belli olmayan içeriktir (çalışana veya müşteriye "kendiliğinden" gibi gösterilen paylaşım yaptırmak). Aynı dosya.
- **Çekiliş ve "takip et, etiketle, kazan":** Kazananı kurayla belirlenen Instagram çekilişleri de Milli Piyango İdaresi iznine tabidir; izinsiz sosyal medya çekilişlerine erişim engeli uygulanıyor. Nakit, altın veya döviz ödül verilemez. Kurgudan önce `references/cekilis-ve-kampanya.md` bölüm 5 ve 10. Platformun kendi kampanya kurallarını da kontrol et.
- **Fiyat ve indirim:** Markanın kendi hesabındaki ücretsiz (organik) paylaşım da ticari reklamdır; gönderide fiyat varsa vergiler dâhil toplam fiyat (`references/reklam-ve-etkileyici.md` bölüm 5). İndirim ve "ücretsiz" iddiaları için `references/reklam-ve-etkileyici.md` ve `references/indirim-ve-fiyat.md`.
- **Müşteri fotoğrafı, yorum ve ekran görüntüsü:** Paylaşmadan önce izin al; kişiyi tanıtan bilgileri kapat (`references/kvkk.md`). Yorumu reklamda kullanmanın ek şartları `references/reklam-ve-etkileyici.md` içinde.
- **Üstünlük ve karşılaştırma:** "Türkiye'nin en iyisi", rakip adı veya logosu içeren karşılaştırma kanıt ve şart ister (`references/reklam-ve-etkileyici.md`).
- **Düzenlenmiş sektörler** (sağlık, takviye, finans, kripto, alkol, bahis): Organik paylaşım da reklam sayılabilir ve bu sektörlerde reklam ciddi biçimde kısıtlıdır. Kesin hüküm verme; mevzuat skill'ine yönlendir.

---

## Göreve özel sorular

1. Hangi platformlara odaklanıyorsun?
2. Şu an ne sıklıkla paylaşıyorsun?
3. Yeniden kullanılacak içerik var mı?
4. Geçmişte hangi içerik iyi gitti?
5. Haftada ne kadar zaman ayırabilirsin?
6. Kişisel marka mı, şirket markası mı, ikisi mi?
7. Satış nerede kapanıyor (site, DM, WhatsApp, pazaryeri, uygulama mağazası)?

---

## İlgili skill'ler

| İhtiyaç | Skill |
|---|---|
| İçerik planı, konu kümeleri, yıllık takvim | `pazarlama:icerik-stratejisi` |
| Sosyal medyayı besleyen uzun metin, açılış sayfası | `pazarlama:metin-yazarligi` |
| Ücretli sosyal reklam kampanyası ve bütçe | `pazarlama:reklam-yonetimi` |
| Reklam kreatifi, reklam kancaları, dikey video ölçüleri | `pazarlama:reklam-kreatifi` |
| Video üretimi | `pazarlama:video` |
| Görsel ve carousel tasarımı | `pazarlama:gorsel` |
| Etkileyici iş birlikleri | `pazarlama:etkileyici-pazarlama` |
| Topluluk kurma | `pazarlama:topluluk-pazarlama` |
| Lansman gününde sosyal medya | `pazarlama:lansman` |
| Bir şirketin içerik kalıplarını okumak | `pazarlama:rakip-buyume-analizi` |
| Basın ve medya | `pazarlama:halkla-iliskiler` |
| Sosyal medyadan gelen kitleyi e-postayla beslemek | `pazarlama:eposta-akislari` |
| WhatsApp'tan mesaj ve satış | `pazarlama:sms-ve-whatsapp` |
| Etkileşimi neyin tetiklediği | `pazarlama:pazarlama-psikolojisi` |
| Kitlenin kelimelerini bulmak | `pazarlama:musteri-arastirmasi` |
| UTM ve ölçüm | `pazarlama:analitik` |
| Etiket, çekiliş, fiyat, yorum kuralları | `pazarlama:pazarlama-mevzuati` |

[designskills](https://github.com/zstvns/design-skills) kitaplığı kuruluysa görsel işi ona devret: bitmiş metinden carousel kareleri ve sosyal medya görselleri tasarlamak için `collateral-design` (İngilizce).

## Uyarlama notları

Evrensel bölümler (başlamadan önce, içerik sütunları, kanca formülleri, yapay zekâ kokusu, parçalama ve yeniden kullanma, takvim, etkileşim, ölçüm, duruma göre fikirler, zamanlama ve ajanla yayınlama, tersine çözme, kısa video, sorular, ilgili skill'ler) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md`, marka dosyaları `.agents/marka.md` / `.agents/tasarim.md` oldu. Değiştirilenler: platform tablosu Türkiye'ye göre yeniden kuruldu (Instagram ve WhatsApp ağırlığı, YouTube satırı, sayı uydurmadan nitel kullanım notu; sıklıklar "uygulayıcı varsayımı" diye işaretlendi); İngilizce yapay zekâ kokusu listesi Türkçe karşılıklarla yazıldı ve tek kaynak `metin-yazarligi/references/yapay-zeka-kokusu.md`'ye bağlandı; kancalar ve takvim Türkçe; sütun tablosu SaaS, e-ticaret ve mobil uygulama sütunlarına genişletildi; "altyazı izleme süresini %25-40 artırır", "kısa video en yüksek erişim" ve "dış bağlantı erişimi düşürür" iddiaları "orijinal pakete göre" işaretlendi; Meta Business Suite zamanlaması resmî yardım sayfasıyla eklendi, zamanlama araçlarının MCP/API desteği "orijinal pakete göre" kaldı. Eklenenler: "Hangi hesaptan paylaşılmalı?", "Türkiye takvimi" (ayrıntı `icerik-stratejisi/references/turkiye-icerik-takvimi.md`'ye yönlendirildi), "Mevzuat dokunan noktalar" (etiket, örtülü reklam, çekiliş, fiyat, KVKK, üstünlük iddiası, düzenlenmiş sektörler; yalnız `pazarlama-mevzuati` bağlantılarıyla), DM/WhatsApp cevaplama ve ölçüm notları, konuk izni. Referanslar Türkçe adlarla uyarlandı: `platforms` → `platformlar`, `platform-limits` → `platform-sinirlari`, `post-templates` → `gonderi-sablonlari`, `carousel-frameworks` → `carousel-cerceveleri`, `short-form-video` → `kisa-video`, `ship-post` → `gelistirme-paylasimi`. İkinci parçada eklenenler: `listening` → `dinleme` (Türkiye kaynakları tablosu: Ekşi Sözlük, Şikayetvar, DonanımHaber/Technopat gibi forumlar, Reddit Türkçe toplulukları, YouTube yorumları, mağaza ve Google Haritalar yorumları; site koşulları ve kişisel veri notu `kvkk.md` bağlantısıyla; curl tarifleri "global" ve "orijinal pakete göre"; dev-browser yerine genel tarayıcı otomasyonu; jq Windows kurulumu, Google İşletme Profili ve YouTube API resmî sayfalarla), `listening-sources-template` → `dinleme-kaynaklari-sablonu` (`.agents/dinleme-kaynaklari.md`; Türkiye kaynakları ve karaktersiz anahtar kelimeler eklendi), `reverse-engineering` → `tersine-cozme` (dolar örnekleri gerçek ve kanıtlanabilir sayı kuralıyla Türkçeleştirildi; etkileşim yemi CTA'ları ve "yoruma X yaz" akışı İYS/KVKK/çekiliş notuyla; derin rakip işi `rakip-profili` ve `rakip-buyume-analizi`'ne yönlendirildi), `x-algorithm` → `x-algoritmasi` (yalnız xai-org/x-algorithm deposuyla; orijinaldeki "ağırlıklar yayımlanmadı", "profil tıklaması puanlanır" ve "video ~8 sn eşiği" kuralları depodaki güncel `param.rs` değerleriyle düzeltildi; diğer sayılar "orijinal pakete göre"), `chinese-platforms` → `cin-platformlari` ("Çin pazarına satış yapanlar için (global)", tablo hâlinde kısaltıldı, yeni iddia yok, Çin mevzuatından madde ve tarih çıkarıldı). Satır sınırı için kısa videonun saniye saniye yapıları `kisa-video.md`'ye taşındı (SKILL.md'de özetleri kaldı), webinar ve bülten tabloları birleştirildi. `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — social v2.6.1 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
