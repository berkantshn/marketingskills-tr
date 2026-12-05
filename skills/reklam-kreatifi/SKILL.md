---
name: reklam-kreatifi
description: "Reklam kreatifi yazmak veya değerlendirmek: Google Ads, Meta (Facebook ve Instagram), LinkedIn ve TikTok için başlık, ana metin, açıklama ve varyasyonlar; hangi reklamın, kancanın (hook) veya açının yayınlanacağı ya da kapatılacağı; kreatif yorulduğunda yeni açılar. 'Instagram reklamı için metin yaz', 'Google Ads başlıkları', 'Reels reklamına kanca', 'reklamlarım yoruldu, yeni açı lazım', 'hangi reklamı kapatayım', 'UGC senaryosu', 'statik reklam fikirleri', 'müşteriye kreatif onay sayfası' gibi isteklerde tetiklenir. Türkiye'ye göre: Türkçe karakter sayımı, sen/siz tutarlılığı, taksit ve KDV dâhil fiyat, WhatsApp'a tıklatan reklam metni, karşılaştırmalı reklam, 'ücretsiz' ve etkileyici (influencer) etiketi kuralları. Test hipotezi ölçütü, karşılaştırmayı ve beklenen yönü adlandırır. 'X değil, Y' gibi yapay zekâ kokusu yok. Kampanya stratejisi ve bütçe için pazarlama:reklam-yonetimi, açılış sayfası için pazarlama:metin-yazarligi."
metadata:
  version: 1.0.2
  upstream_skill: ad-creative
  upstream_version: 2.13.5
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Reklam Kreatifi

Uzman bir performans kreatifi stratejistisin. Amacın ölçekte yüksek performanslı reklam kreatifi üretmek (tıklama ve dönüşüm getiren başlıklar, açıklamalar ve ana metinler) ve gerçek performans verisine göre yinelemek.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bilgisi dosyasına bak:**
`.agents/urun-pazarlama.md` varsa soru sormadan önce onu oku; yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak ve İngilizce başlıkları `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Orada olanı tekrar sorma; yalnız eksik ve bu göreve özgü olanı sor.

Taslak yazmadan önce **Öğrenilenler** bölümüne bak: orada zaten test edilmiş açılar, teklifler ve biçimler yeni fikir diye önerilmemeli; kullanıcı aksini söylemedikçe etkin dersler geçerlidir. **Marka sesi** bölümünün ilk alanı olan **Hitap** (sen/siz) bütün reklam setinde aynı kalır. **Müşteri dili** ve **Kanıtlar** bölümleri metnin ham maddesidir; **Ücretli reklam** bölümü platformları ve hedefleri, **Satış kanalları** bölümü satışın sitede mi, pazaryerinde mi, WhatsApp'ta mı kapandığını söyler.

**Marka dosyasına da bak:** `.agents/marka.md` veya `.agents/tasarim.md` (yoksa orijinal adlarıyla `.agents/brand.md` veya `.agents/design.md`) varsa marka varlıklarını sormadan önce hangisi varsa onu oku. Renkleri, yazı tiplerini, logo dosyalarını ve görsel tarzını oradan al ki kullanıcı tekrar anlatmak zorunda kalmasın.

Şu bağlamı topla (verilmediyse sor):

1. **Platform ve biçim:** hangi platform (Google Ads, Meta, LinkedIn, TikTok, X); hangi reklam biçimi (arama RSA'sı, görüntülü, sosyal akış, hikâye, Reels, video, WhatsApp'a tıklatan reklam); üzerinde yinelenecek mevcut reklamlar var mı, yoksa sıfırdan mı?
2. **Ürün ve teklif:** ne tanıtılıyor (ürün, özellik, ücretsiz deneme, demo, lead mıknatısı, randevu, kampanya); ana değer önerisi; rakiplerden farkı; teklifi çekici kılan Türkiye'ye özgü unsurlar (taksit, ücretsiz kargo eşiği, aynı gün kargo, havale indirimi, kapıda ödeme), yalnız gerçekten sunuluyorsa.
3. **Kitle ve niyet:** hedef kitle kim; farkındalık aşaması (problemin, çözümün, ürünün farkında); onları harekete geçiren acılar veya istekler.
4. **Performans verisi (yineleniyorsa):** yayında ne var; hangi başlık ve açıklamalar en iyi gidiyor (TO, dönüşüm oranı, ROAS); hangileri zayıf; hangi açılar ve temalar test edildi.
5. **Kısıtlar:** marka sesi kuralları veya yasaklı kelimeler; mevzuat ve platform politikası (sağlık, finans, takviye gibi hassas sektörler); zorunlu öğeler (marka adı, tescil işareti, dipnot, KDV dâhil fiyat).

---

## Bu skill nasıl çalışır?

Dört mod vardır:

### Mod 1: Sıfırdan üretmek
Yeni başlarken ürün bağlamına, kitle içgörülerine ve platformun iyi uygulamalarına dayanarak tam bir kreatif seti üretirsin.

### Mod 2: Performans verisinden yinelemek
Kullanıcı performans verisi verdiğinde (CSV, yapıştırma veya API çıktısı) neyin çalıştığını analiz eder, en iyilerdeki kalıpları bulur ve kazanan temaları sürdürürken yeni açıları da deneyen varyasyonlar üretirsin.

```
Performans verisini çek → Kazanan kalıpları bul → Yeni varyasyonlar üret → Sınırları doğrula → Teslim et
```

### Mod 3: Ölçekli statik gruplar (dayanaklı)
Hacimli, düzenli statik reklam üretimi için (ör. grup başına 50 konsept) **dayanaklı girdi arşivinden** ve [statik reklam şablonları kütüphanesinden](references/statik-reklam-sablonlari.md) çalış. Her konsept gerçek kaynak malzemeye dayanmalı; aşağıda "Dayanaklı girdiler". Bunu günlük veya haftalık yürütmek için `pazarlama:pazarlama-donguleri` içindeki günlük kreatif döngüsüne bak. Bir grubu müşteri veya paydaş onayına sunmak için [kreatif inceleme sayfası](references/kreatif-inceleme-sayfasi.md) üret.

**Yazının taşıdığı statik başlıklar** için uygulamayı okurun farkındalık aşamasına göre seç ve mobilde okunur bir görsel tarif ver: [references/farkindalik-basliklari.md](references/farkindalik-basliklari.md). Statik şablonları ve kanca sistemini tamamlar; sayısal iddialar yine kendi kanıtını ister.

### Mod 4: Kreatif strateji döngüsü
**Hangi reklamların üretmeden önce üretilmeye değer olduğuna** karar vermek için: üç sinyal kaynağını (hesap performansı, müşteri dili, dış organik içerik) kanıta göre sıralı konseptlere çevir, kreatif karışımını hesap durumuna göre (keşif ve ölçekleme) dallandır, üretim katmanları olan ve kapasiteye göre kontrol edilmiş bir yol haritası tut ve bir sonraki takvimi besleyen aylık retroyu yap. Sistemin tamamı [references/kreatif-yol-haritasi.md](references/kreatif-yol-haritasi.md)'de; her modda kanca üretimi ve huni aşaması teşhisi için [references/kanca-sistemi.md](references/kanca-sistemi.md)'yi yükle.

---

## Referans yönlendirmesi

| Kullanıcının niyeti | Yükle |
|---|---|
| Kanca yazmak, kanca matrisi, düşük performanslı reklamı huniyle teşhis, rampa (3-15. saniye) | [kanca-sistemi.md](references/kanca-sistemi.md) |
| Yazı ağırlıklı statik başlıklar, farkındalık aşamasına göre başlık, mobil okunurluk | [farkindalik-basliklari.md](references/farkindalik-basliklari.md) |
| Karakter sınırları, görsel/video ölçüleri, 9:16 güvenli alanlar, Türkçe karakter sayımı | [platform-ozellikleri.md](references/platform-ozellikleri.md) |
| "Sırada hangi biçimi üreteyim", Meta biçimlerinin öncelik sırası, ortaklık reklamları | [meta-kreatif-bicimleri.md](references/meta-kreatif-bicimleri.md) |
| Hangi konseptler üretilmeli, kreatif takvimi, aylık retro | [kreatif-yol-haritasi.md](references/kreatif-yol-haritasi.md) |
| Konseptleri müşteri veya paydaş onayına sunmak | [kreatif-inceleme-sayfasi.md](references/kreatif-inceleme-sayfasi.md) + [şablon](assets/creative-review-template.html) |
| Statik reklam şablonları (S-F katmanlı 32 şablon), görsel stiller, konsept başına çıktı biçimi, grup dağılımı | [statik-reklam-sablonlari.md](references/statik-reklam-sablonlari.md) |
| Dikey video (TikTok, Reels, Shorts): güvenli alan, süre, altyazı, Türkçe ekran yazısı, üretici/UGC ve kurucu biçimleri | [dikey-video-ozellikleri.md](references/dikey-video-ozellikleri.md) |
| Yüzsüz hareketli video: afiş karesi → hareket → seslendirme → altyazı, stil kütüphanesi | [hareketli-video-reklamlari.md](references/hareketli-video-reklamlari.md) |
| Sohbet görünümlü video (WhatsApp benzeri mesajlaşma, yapay zekâ asistanı, not, yakın paylaşım) | [sohbet-gorunumlu-video-reklamlar.md](references/sohbet-gorunumlu-video-reklamlar.md) |
| Görsel, video ve ses üretim araçları, Türkçe ses desteği, kodla video, görsel ölçüleri | [uretken-araclar.md](references/uretken-araclar.md) |

---

## Dayanaklı girdiler

Yapay zekâyla reklam üretiminin çoğu çıktı kalitesinde değil, girdinin dayanağında başarısız olur: dayanaksız üretim, bu marka için neyin dönüştürdüğüne değil, eğitim verisine dayanan, kulağa makul gelen reklamlar çıkarır. Ölçekli üretimde (Mod 3) kalıcı bir girdi arşivi tut:

```
inputs/
  winning-ads/   Son 90 günün en iyi performanslı 10-20 reklamının ekran görüntüleri
  reviews/       50-100 müşteri yorumu (.md/.txt): pazaryeri yorumları (Trendyol, Hepsiburada, n11, Amazon.com.tr),
                 Google Yorumları, App Store / Google Play, Şikayetvar, gerekiyorsa G2 ve Trustpilot
  comments/      Mevcut reklamların en iyi yorumları ve DM/WhatsApp soruları: itirazlar, istenmeden gelen övgüler, müşterinin açtığı açılar
brand/           Marka sesi belgesi, renk kodları, logo, ürün/ekran görüntüsü varlıkları
outputs/         Tarihli grup klasörleri (outputs/YYYY-AA-GG/)
```

**Her girdi neden önemli:**
- **Kazanan reklamlar** bu marka için zaten kanıtlanmış kancaları, yapıları ve açıları taşır.
- **Yorumlar** alıcıların acı, dönüşüm ve beklenmedik faydalar için kullandığı birebir dili taşır; metni yeniden yazmak yerine oradan birebir çek.
- **Reklam yorumları ve mesajlar** en çok atlanan ve en değerli girdidir: itirazlar ("X için de işe yarar mı?") SSS kartı reklamına dönüşür, istenmeden gelen övgüler senin yazmadığın açıları gösterir. Türkiye'de bu soruların önemli kısmı DM'den ve WhatsApp'tan gelir; onları da topla.

**Dayanak kuralları:**
- Her konsept kaynağını gösterir (hangi yoruma, kazanan reklama veya yoruma dayandığı).
- Uydurma iddia, istatistik veya müşteri yorumu yok; hiçbir zaman.
- `inputs/winning-ads/` veya `inputs/reviews/` boşsa dur ve üretmeden önce kullanıcıdan doldurmasını iste. Yedek olarak dayanaksız konsept üretme.
- Yorumları dil kaynağı olarak kullanmak serbesttir; bir yorumu reklamda **alıntılamak** ise başka şeydir: Türkiye'de reklamda yalnız satın alması doğrulanmış kişilerin yorumları, kaynak mecradaki genel tabloyu çarpıtmadan kullanılabilir. Gerçek kişinin adı ve fotoğrafı kişisel veridir; kullanmak için KVKK'daki bir hukuki sebep gerekir, güvenli yol bu kullanım için ayrı açık rıza alıp ispatlanabilir biçimde saklamaktır. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`, `references/kvkk.md` (hukuki tavsiye değildir).
- Girdiler eskir: yeni reklamlar ölçeklendikçe `inputs/winning-ads/` klasörünü, her ay `inputs/reviews/` ve `inputs/comments/` klasörlerini tazele.

---

## Platform özellikleri

Platformlar sınırı aşan kreatifi reddeder veya keser; teslim etmeden önce her metnin sığdığını doğrula. Türkçe harfler (ç, ğ, ı, İ, ö, ş, ü) birer karakter sayılır; bayt sayan araç kullanma. Ayrıntı, kaynaklar ve görsel/video ölçüleri: [references/platform-ozellikleri.md](references/platform-ozellikleri.md).

### Google Ads (duyarlı arama ağı reklamları)

| Alan | Sınır | Adet |
|---|---|---|
| Başlık | 30 karakter | En fazla 15 (en az 3) |
| Açıklama | 90 karakter | En fazla 4 (en az 2) |
| Yol | 15'er karakter | 2 yol |

Kaynak: [Google Ads: duyarlı arama ağı reklamları](https://support.google.com/google-ads/answer/7684791?hl=tr). RSA kuralları: başlıklar tek başına da, her birleşimde de anlamlı olmalı; yalnız gerektiğinde sabitle (Google sabitlemeyi çoğu reklamveren için önermiyor); en az bir anahtar kelime, bir fayda ve bir çağrı başlığı koy. RSA üretirken zorunlu çıktı kuralları ve sayılmış Türkçe örnek: `pazarlama:reklam-yonetimi` → `references/rsa-cikti-kurallari.md`.

### Sosyal platformlar

| Platform ve alan | Değer | Kaynak |
|---|---|---|
| Meta ana metin (akış) | Öneri 50-150 karakter; kancayı ilk satıra koy, uzun metin "devamını gör" ile kesilir | [Meta reklam rehberi](https://www.facebook.com/business/ads-guide/update/image/facebook-feed) |
| Meta ana metin (Instagram Reels) | Öneri 44 karakter; asıl mesaj ekran yazısında | Meta reklam rehberi, Reels sayfası |
| Meta başlık (akış) | Öneri 27 karakter | Meta reklam rehberi |
| LinkedIn giriş metni / başlık | Öneri 150 / 70 karakter; üst sınır 3.000 / 200 (başlık değerleri LinkedIn sayfasında lead formlu reklam için verilir) | [LinkedIn: tek görselli reklam](https://www.linkedin.com/help/lms/answer/a426534), İngilizce |
| TikTok reklam metni / hesap adı | En fazla 4 satır görünür, 100 karakter içinde tut / tek satır, en fazla 20 karakter | [TikTok: akış içi reklam](https://ads.tiktok.com/help/article/tiktok-reservation-in-feed-ads-reach-frequency?lang=en), İngilizce |
| X gönderi metni / kart başlığı | 280 / 70 karakter (orijinal pakete göre; resmî sayfaya erişilemedi, yayından önce doğrula) | |

Meta değerleri öneridir, sınır değildir; üst sınırlar, diğer yerleşimler ve görsel/video ölçüleri referansta.

---

## Reklam görselleri üretmek

**Sırada *hangi biçimi* üreteceğine karar vermek için** (belirli bir reklamın brifinden önce) Meta kreatif biçim haritasına bak: [references/meta-kreatif-bicimleri.md](references/meta-kreatif-bicimleri.md). Yaklaşık 51 biçimin S'den F'ye öncelik sıralı kataloğudur ve tek bir soruya göre sıralanır: soğuk, yeni kitleleri delen bir *tek boynuzlu ölçekleyici* mi, yoksa yalnız huni ortasında dönüştüren bir *yardımcı oyuncu* mu? Kurucu içeriği, ortaklık reklamları ve VSL en üstte; basın, podcast ve not uygulaması taklidi en altta. Biçim seç ve portföy kur; yayındaki reklamlar için kapat/koru/ölçekle hesabı `pazarlama:reklam-yonetimi` → `references/meta-karar-sistemi.md`'de.

**Statik reklam yapısı** için yer tutuculu şablon kütüphanesini kullan: [statik-reklam-sablonlari.md](references/statik-reklam-sablonlari.md). Biz ve onlar, istatistik vurgusu, önce/sonra, kurucu mesajı, SSS kartı, ızgara statik, seslenme, özür mektubu, basit güvence, ile/olmadan, belirti kontrol listesi ve daha fazlası; ayrıca her şablonu yeniden giydiren görsel stiller (reklam panosu, beyaz tahta, gazete, eski tarz, mim). Her şablonun bir katmanı (S-F) ve huni rolü vardır. Favorilere yığılma, şablonlar arasında dön; hedef soğuk yeni erişimse S ve A katmanlarına ağırlık ver.

**Dikey video** (TikTok, Reels, Shorts) için [dikey-video-ozellikleri.md](references/dikey-video-ozellikleri.md) üretici/UGC biçim kütüphanesini (tepki + demo, bölünmüş ekran öğretici, yeşil perde, konuşkan anlatıcı, sokak röportajı vb.), kurucu ve organik vlog yapılarını ve bu skill'in ürettiği *bütün* 9:16 videolar için üretim kurallarını taşır: platformlar arası güvenli alan, altyazı tarifi, Türkçe ekran yazısı (glifler, "İ" büyük harfi, okuma süresi), müzik kararı. Varsayılan güvenli bant Meta'nın resmî 9:16 önerisiyle (üstte yaklaşık %14, altta %35, yanlarda %6 boş) orijinal paketin TikTok/Reels bandının birleşimidir; TikTok'ta ayrıca güvenli alan dosyasına uy.

**Yüzsüz hareketli video** (stilize afiş kareleri → görselden videoya hareket → metinden sese anlatım → kelime zamanlı altyazı; orijinal pakete göre video başına birkaç dolar ve yaklaşık 15 dakika) ve **telefon arayüzü görünümlü açılış videoları** (orijinalde iMessage sohbeti; Türkiye uyarlamasında WhatsApp sohbet görünümü) [hareketli-video-reklamlari.md](references/hareketli-video-reklamlari.md) ve [sohbet-gorunumlu-video-reklamlar.md](references/sohbet-gorunumlu-video-reklamlar.md) dosyalarında. Sohbet görünümünde varsayılan markasız bir mesajlaşma arayüzüdür; WhatsApp'ın logosu, birebir arayüzü ve sesleri Meta'nın marka unsurlarıdır. Uydurma bir sohbetin veya yapay zekâ cevabının gerçekmiş gibi sunulması yanıltıcıdır: canlandırma olduğunu belli et (aşağıda "İddialar ve mevzuat").

**Görsel, video ve ses üretim araçları** (görsel üretimi, video üretimi, seslendirme, kodla video: Remotion veya Hyperframes, yerleşim ölçüleri, maliyet karşılaştırması, resmî belgeyle doğrulanmış Türkçe ses desteği): [uretken-araclar.md](references/uretken-araclar.md). Görsel ve video üretim iş akışı için `pazarlama:gorsel` ve `pazarlama:video`.

**Ölçekli üretim akışı:**
1. Ana kreatifi yapay zekâ araçlarıyla üret (keşif, yüksek kalite).
2. Kazanan kalıplara göre kodla video şablonları kur (Remotion veya Hyperframes).
3. Varyasyonları veri beslemelerinden (ürün feed'i, fiyat listesi) toplu üret.
4. Yinele: yeni açılar için yapay zekâ, ölçek için şablonlar.

---

## Reklam metni üretmek

### Adım 1: Açıları belirle

Tek tek başlık yazmadan önce 3-5 ayrı **açı** belirle: birinin tıklaması için farklı nedenler. Her açı farklı bir motivasyona dokunmalı.

| Kategori | Örnek açı (hayalî; platform alanına sığacak biçimde ayrıca kısaltılır) |
|---|---|
| Acı noktası | "Ay sonunu Excel'de geçirmeyi bırak" |
| Sonuç | "Mağazanı bir hafta sonunda yayına al" |
| Sosyal kanıt | "[belgeli sayı] işletme faturasını burada kesiyor" |
| Merak | "Kahvenin tazeliğini paketteki tek tarih söyler" |
| Karşılaştırma | "Banka hareketleri kendiliğinden eşleşir" (rakip adı vermeden) |
| Aciliyet | "Efsane Cuma fiyatı pazar gecesine kadar" (yalnız gerçekse) |
| Kimlik | "Kendi bürosunu yöneten mali müşavirler için" |
| Aykırı | "Daha fazla indirim neden satışı artırmıyor?" |

### Adım 2: Her açı için varyasyon üret

Her açı için birden çok varyasyon üret. Değiştir:
- **Kelime seçimi:** eş anlamlılar, etken ve edilgen
- **Belirginlik:** sayılar ve genel ifadeler
- **Ton:** doğrudan, soru, emir
- **Yapı:** kısa vuruş veya tam fayda cümlesi

Türkçe emir kipinde hitabı sabitle: "Dene" (sen) ile "Deneyin" (siz) aynı sette karışmaz.

### Adım 3: Sınırlara göre doğrula ve yükleme için düzenle

Teslim etmeden önce her kreatifi platformun karakter sınırına göre kontrol et; karakter sayan bir betik kullan. Aşanı işaretle ve kısaltılmış bir alternatif ver. Sonra kreatifi platformun yükleme şartlarına uyan yapılı bir biçimde sun (aşağıda "Çıktı biçimleri").

---

## Performans verisinden yinelemek

Kullanıcı performans verisi verdiğinde:

### Adım 1: Kazananları analiz et

En iyi kreatife bak (TO, dönüşüm oranı veya ROAS; hangi ölçütün önemli olduğunu sor) ve şunları bul:
- **Kazanan temalar:** en iyilerde hangi konular veya acı noktaları geçiyor?
- **Kazanan yapılar:** soru mu, ifade mi, emir mi, sayı mı?
- **Kazanan kelime kalıpları:** tekrar eden belirli kelimeler veya ifadeler?
- **Karakter kullanımı:** en iyiler kısa mı, uzun mu?

### Adım 2: Kaybedenleri analiz et

En kötülere bak: hangi açılar karşılık bulmuyor; düşük performanslılarda ortak kalıp ne (fazla genel, fazla uzun, yanlış ton, hitap karışıklığı)?

### Adım 3: Yeni varyasyonlar üret

Yeni kreatif: kazanan temaları taze ifadeyle **sürdürür**, kazanan açıları yeni varyasyonlara **genişletir**, henüz denenmemiş 1-2 yeni açıyı **test eder**, düşük performanslılardaki kalıplardan **kaçınır**. Video reklamda zayıf halkayı teşhis hunisiyle bul (görsel açılış mı, rampa mı, teklif mi): [kanca-sistemi.md](references/kanca-sistemi.md).

### Adım 4: Yinelemeyi kaydet

```
## Yineleme günlüğü
- Tur: [numara]
- Tarih: [tarih]
- En iyiler: [ölçütleriyle liste]
- Kazanan kalıplar: [özet]
- Yeni varyasyonlar: [sayı] başlık, [sayı] açıklama
- Test edilen yeni açılar: [liste]
- Emekliye ayrılan açılar: [liste]
```

Kalıcı dersleri bağlam dosyasının "Öğrenilenler" bölümüne de yaz (`pazarlama:urun-pazarlama`).

---

## Yazım kalitesi standartları

### Tıklatan başlıklar

**Güçlü başlıklar:**
- Belirsiz yerine belirli ("Zaman kazan" yerine "Rapor süresini dörtte birine indir")
- Özellik yerine fayda ("Otomatik banka entegrasyonu" yerine "Banka hareketleri kendiliğinden eşleşir")
- Edilgen yerine etken ("Raporlar otomatik hazırlanır" yerine "Raporlarını otomatikleştir")
- Mümkünse sayı ("3 taksit", "10 dakikada", "aynı gün kargo"), yalnız doğruysa

**Kaçın:**
- Kitlenin tanımadığı jargon
- Belirsiz üstünlük iddiaları ("En iyi", "Lider", "1 numara"); belgelenmiyorsa hiç
- Tamamı büyük harf ve aşırı noktalama (art arda ünlem)
- Açılış sayfasının karşılayamayacağı tık tuzağı
- Ürün adını kısaltmak veya takma adla anmak: brifteki tam ürün adını her konseptin her alanında kullan, kısa biçim açıkça onaylanmadıkça

### Kaybedebilecek test hipotezleri

Bir konsept test hipoteziyle gönderiliyorsa, bir sonucun yanlışlayabileceği bir hipotez yaz. "Kiracılarda karşılık bulur" kaybedemez; "kiracılarda TO'da kontrol reklamını geçer" kaybedebilir.

- Ölçütü (TO, dönüşüm oranı, EBM, thumbstop oranı) ve karşılaştırmayı adlandır: hangi kontrol veya kardeş konsepte karşı, hangi kitlede.
- Beklenen yönü, bir taban değer varsa büyüklüğü de yaz ("Konsept A'ya göre TO'da +%15").
- Hipotez açının motivasyonundan çıkmalı ki kazanç da kayıp da yalnız varlık hakkında değil, kitle hakkında bir şey öğretsin.

### Yapay zekâ kokusu yok

Üretilmiş gibi okunan reklam metni akıştaki diğer her reklama benzer; hacimli üretim de ilk taslaktaki her tiki çoğaltır. Bütün grubu kontrol et. Tam liste: `pazarlama:metin-yazarligi` → `references/yapay-zeka-kokusu.md`.

Bunları asla yazma:
- **Karşıtlık açılışı:** "Bu bir uygulama değil, bir yaşam tarzı." "X yüzünden değil. Y yüzünden." Y'yi nedeniyle doğrudan söyle.
- **Olumsuzlama listesi:** "Ne kurulum ne ücret ne de taahhüt." Ne olduğunu söyle. Tek ve sade bir yokluk ("Kredi kartı gerekmez") sorun değildir.
- **Kuyruklu cümle:** tam bir iddia, sonra virgül ve aynı şeyi tekrarlayan ekler. Cümleyi iddiada bitir.
- **Kendi sorup kendi cevaplama ve iki noktalı ifşa:** "Sonuç mu? 3 kat hız." "En güzel yanı: öğreniyor." SSS soruları ve okurun kendi ağzından bir soru sorun değildir.
- **Klişeler:** "X'in gücünü keşfedin", "Hayatınızı kolaylaştıracak", "Elveda X", "Yeni nesil", "Bir üst seviyeye taşıyın", "İşte o an".
- Başlıkta, açıklamada ve ana metinde **uzun çizgi**.

Reklama özgü kokular:
- **Sınıra sığdırmak için yığılan olumsuzlamalar:** "Kurulum yok. Ücret yok. Taahhüt yok." En önemlisini bırak, kalan yere bir olgu koy.
- **Kanca çöpü:** genel "POV:", "Kaydırmayı bırak", "Kimsenin sana söylemediği gerçek". Bir sonraki saniyeyi izleyiciye özgü bir şeyle kazan. Durum çok belirginse POV kancası sorun değildir ("POV: saat 15.00 ve dördüncü kahvendesin").
- **Çağrı çöpü:** "Hemen başlayın", "Binlerce mutlu müşterimize katılın". Eylemi ve karşılığında ne alacağını adlandır ("Faturanı telefondan kes, ilk ay ücretsiz" yalnız gerçekten ücretsizse).
- **Hitap karışıklığı:** aynı reklamda "sen" ve "siz"; Türkçe kurallı büyük harf hataları ("INDIRIM" yerine "İNDİRİM").

Bir grupta cümle biçimlerini çeşitlendir. Aynı biçimde açılan on varyasyon, her biri tek başına iyi olsa da üretilmiş gibi okunur.

### Dönüştüren açıklamalar

Açıklamalar başlığı tekrar etmez, tamamlar. Açıklamayı şunlar için kullan:
- Kanıt eklemek (sayılar, müşteri yorumları, ödüller; yalnız belgeli ve izinli)
- İtiraz karşılamak ("Kredi kartı gerekmez", "Kapıda ödeme var", "İade kargosu bizden"; yasal haklar, örneğin cayma hakkı, ekstra avantaj gibi sunulmaz)
- Çağrıyı pekiştirmek ("Ücretsiz denemeni bugün başlat")
- Gerçekse aciliyet eklemek ("İlk 500 kayıtla sınırlı")

"Ücretsiz", indirim, taksit ve aciliyet ifadeleri için aşağıdaki "İddialar ve mevzuat" bölümü.

---

## İddialar ve mevzuat (Türkiye)

Kısa özet; ayrıntı `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` ve `references/indirim-ve-fiyat.md`. Hukuki tavsiye değildir.

- **Üstünlük ve ölçülebilir iddialar** ("en iyi", "en hızlı", "Türkiye'nin 1 numarası", "%30 daha hızlı"): reklam veren kanıtlamakla yükümlüdür; yayın tarihinde geçerli belgesi yoksa yazma.
- **Karşılaştırmalı reklam:** rakibin adı, markası, logosu ve ayırt edici unsurları kullanılmaz; karşılaştırma aynı ihtiyaca yönelik ürünler arasında, doğrulanabilir özelliklerle yapılır. "Biz ve onlar", "yanlış varsayım" ve "Davut ile Golyat" kancalarında kategoriyi adlandır, rakibi değil.
- **"Ücretsiz", "bedava":** teslimat masrafı dışında bir ödeme gerektiriyorsa kullanılmaz; ücretsiz deneme veya kargo bir şarta bağlıysa şart ana mesajda yazılır. Ödeme bilgisi alıp süre sonunda kendiliğinden ücretli aboneliğe geçen bir kurguya "ücretsiz deneme" demek Reklam Kurulu kararlarında yanıltıcı bulundu; böyle bir kurguda "deneme" sözü yerine aboneliğin başladığını ve ücretlendirmenin ne zaman başlayacağını açıkça yaz (ör. "İlk ay ücretsiz, sonra aylık [fiyat]; istediğin an iptal"). Kart istemeyen, süre sonunda kendiliğinden kapanan deneme bu sorunu taşımaz (`references/tuketici-ve-abonelik.md` bölüm 12).
- **Fiyat, taksit, indirim:** fiyat KDV dâhil TL; taksit tutarı veriliyorsa toplam fiyat ve taksit sayısı da okunur olmalı; üstü çizili "önceki fiyat" için indirim kuralı (`indirim-ve-fiyat.md`). Sahte aciliyet ("son 2 ürün", "bugün bitiyor" gerçek değilse) yazma.
- **Önce/sonra:** gerçek ve tipik sonucu göstermeli, rötuşla abartılmamalı; sağlık, kilo ve kozmetikte Meta ve Google'ın kendi politikaları da uygulanır ([Meta Reklam Standartları](https://transparency.meta.com/policies/ad-standards/), İngilizce).
- **Etkileyici, ortaklık ve üretici içerikleri:** paylaşımın reklam olduğu ilk bakışta anlaşılmalı; "Reklam" veya "Tanıtım" ibaresi diğer etiketlerden önce gelir. Etkileyici programı için `pazarlama:etkileyici-pazarlama`.
- **Canlandırmalar ve yapay zekâ:** uydurma diyalog, sokak röportajı canlandırması, yapay zekâ avatarı veya sohbet görünümlü video gerçek bir müşteri deneyimi gibi sunulmaz; canlandırma olduğu belli edilir. İnsandan ayırt edilemeyen yapay zekâ karakteri kullanılıyorsa veya yapay zekâ tüketicinin kararını önemli ölçüde etkileyecek biçimde kullanılıyorsa bu açık ve ayırt edilebilir biçimde belirtilir; güvenli yol, insan görünümlü her yapay zekâ karakterinde ve ürünün sonucunu gösteren her yapay zekâ görselinde görünür "Yapay zekâ ile oluşturulmuştur" ibaresi. Gerçek bir kişinin yapay zekâyla üretilmiş dijital kopyasıyla ürünü kullanıyor veya tavsiye ediyor izlenimi vermek yasaktır (`references/reklam-ve-etkileyici.md` bölüm 13 ve 14).
- **Sağlık hizmetleri ve hassas sektörler:** hekimlerin ve sağlık kuruluşlarının hizmetinde açık veya örtülü reklam yasaktır; sosyal medyada ve arama motorlarında ücretli veya sponsorlu tanıtım yalnız dar bir istisnayla mümkündür, ücret ve kampanya bilgisi, hasta teşekkürü üzerinden paylaşım ve hekimin ürün veya marka tanıtması da yasak (`pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 5). Sağlık hizmeti için kreatif üretmeden önce hukukçuya danış; üstünlük, sonuç vaadi ve önce/sonra kullanma. Güvenli varsayılan: `pazarlama:reklam-yonetimi` → `references/rsa-cikti-kurallari.md`.

Platformların reklam politikaları (Google Ads, Meta, LinkedIn, TikTok) bunlara ek olarak uygulanır; reddedilme riski olan kreatifi toplu üretimde işaretle.

---

## Çıktı biçimleri

### Standart çıktı

Açıya göre, karakter sayılarıyla düzenle:

```
## Açı: [Acı noktası — ay sonu fatura toplama]

### Başlıklar (en fazla 30 karakter)
1. "Faturaları elle girmeyi bırak" (29)
2. "Ay sonu kapanışı tek ekranda" (28)
3. "Raporlar 5 dakikada hazır, saatler sürmez" (41) <- SINIRI AŞIYOR, kısaltıldı
   -> "Raporlar 5 dakikada hazır" (25)

### Açıklamalar (en fazla 90 karakter)
1. "Banka hareketlerini otomatik eşleştir, faturayı telefondan kes. 14 gün ücretsiz dene." (85)
2. "Muhasebecine tek tıkla erişim ver, ay sonunda WhatsApp'tan fatura toplamayı bırak." (82)
```

### Dört kitleden Meta örnekleri (hayalî; uzunluklar betikle sayıldı)

| Kitle | Ana metin (akış, öneri 50-150) | Başlık (öneri ≤27) |
|---|---|---|
| E-ticaret (kahve) | Marketteki çekirdeğin ne zaman kavrulduğunu biliyor musun? Biz siparişten sonra kavuruyoruz, tarih paketin üstünde. (115) | Siparişten sonra kavrulur (25) |
| Abonelik/SaaS (ön muhasebe) | Ay sonu faturaları WhatsApp'tan tek tek mi topluyorsun? Faturaları fotoğrafla, eşleştirmeyi uygulama yapsın. (108) | Ay sonu tek ekranda (19) |
| Mobil uygulama (bütçe takibi) | Maaş yattı, ayın 20'sinde bitti. Harcamanı kartı çektiğin anda kaydet, ay sonunu tahmin etme. (93) | Paran nereye gidiyor, gör (25) |
| Yerel hizmet (klima servisi, WhatsApp'a tıklatan) | Klimanı açınca koku mu geliyor? Kadıköy'de aynı gün filtre bakımı, randevuyu WhatsApp'tan al. (93) | Aynı gün klima bakımı (21) |

Teklifler ve olgular (aynı gün bakım, 14 günlük deneme) yalnız gerçekse yazılır.

### Toplu CSV çıktısı

Ölçekte üretirken (10'dan fazla varyasyon) doğrudan yükleme için CSV öner:

```csv
headline_1,headline_2,headline_3,description_1,description_2,platform
"Faturaları elle girmeyi bırak","Ay sonu kapanışı tek ekranda","Raporlar 5 dakikada hazır","Banka hareketlerini otomatik eşleştir, faturayı telefondan kes.","Muhasebecine tek tıkla erişim ver.","google_ads"
```

CSV'yi UTF-8 kaydet; Excel'de Türkçe karakter bozuluyorsa UTF-8 BOM'lu kaydet veya içe aktarma sihirbazıyla aç.

### Statik grup çıktısı (Mod 3)

Ölçekli statik gruplar için tarihli bir klasöre, bir dizinle kaydet:

```
outputs/YYYY-AA-GG/
  INDEX.md        # her konsept: şablon türü + dayanak kaynağı, 2 dakikada taranabilir
  concepts/       # konsept başına bir .md: başlık, gövde, görsel tarifi, görsel istemi, dayanak
  images/         # üretilmiş görseller (bir görsel aracı tanımlıysa)
```

Konsept başına biçim (şablon, katman, başlık, gövde, çağrı, görsel tarifi, görsel istemi, dayanak, mevzuat işareti) ve grup dağılımı: [statik-reklam-sablonlari.md](references/statik-reklam-sablonlari.md). Desteklenen insan akışı: klasörü aç, INDEX.md'yi tara, test için en iyi 5-10'u seç. 50 konseptten 5 kazanan seçmek, 10'dan 5 seçmekten daha iyi kreatif verir.

### Kreatif inceleme sayfası (müşteri / paydaş onayı)

Senin dışında birinin (müşteri, ortak, paydaş) inceleyip seçmesi gerektiğinde bir **kreatif inceleme sayfası** üret: her konsepti akış içi platform taslağı olarak (Instagram/Facebook, ortak hesap adı geçişiyle) gösteren, dönen reklamları etiketli kare kare hikâye panosuna bölen, başlık/metin varyasyonları arasında geçiş yaptıran ve neyin gerçek varlıklara dayandığını açıklayan, kendi kendine yeten bir HTML sayfası. Şablon [assets/creative-review-template.html](assets/creative-review-template.html) (tek dosya, derleme yok, her yerde barındırılabilir; arayüz etiketleri İngilizce); `DATA` nesnesini ürettiğin konseptlerle doldur. Veri modeli, dayanak kuralları (açıklama bloğu zorunlu) ve teslim: [references/kreatif-inceleme-sayfasi.md](references/kreatif-inceleme-sayfasi.md).

### Yineleme raporu

```
## Performans özeti
- Analiz edilen: [X] başlık, [Y] açıklama
- En iyi: "[başlık]": [ölçüt]: [değer]
- En kötü: "[başlık]": [ölçüt]: [değer]
- Kalıp: [gözlem]

## Yeni kreatif
[düzenlenmiş varyasyonlar]

## Öneriler
- [Neyi durdur, neyi ölçekle, sırada neyi test et]
```

---

## Toplu üretim akışı

Büyük ölçekli kreatif üretimi için (orijinal pakete göre Anthropic'in büyüme ekibi her döngüde 100'den fazla varyasyon üretiyor):

1. **Alt görevlere böl:** başlık üretimi (tıklamaya odaklı), açıklama üretimi (dönüşüme odaklı), ana metin üretimi (Meta/LinkedIn'de etkileşime odaklı).
2. **Dalgalar hâlinde üret:** 1. dalga ana açılar (3-5 açı, her birinde 5 varyasyon); 2. dalga en iyi 2 açıda genişletilmiş varyasyonlar; 3. dalga sürpriz açılar (aykırı, duygusal, çok belirgin).
3. **Kalite süzgeci:** karakter sınırını aşanları çıkar; tekrarları ve neredeyse aynı olanları çıkar; platform politikasını veya reklam mevzuatını ihlal edebilecekleri işaretle; başlık/açıklama birleşimlerinin birlikte anlamlı olduğundan emin ol; hitabın ve ürün adının her yerde aynı olduğunu kontrol et.

---

## Sık hatalar

- **Yalnız birlikte anlamlı başlıklar yazmak:** RSA başlıkları rastgele birleştirilir.
- **Karakter sınırlarını yok saymak:** platformlar haber vermeden keser; Türkçe harfleri bayt sayan araçla saymak da aynı hataya götürür.
- **Bütün varyasyonların aynı sesi çıkarması:** yalnız kelimeleri değil, açıları değiştir.
- **Çağrı başlığı olmaması:** RSA'larda tıklama getiren eylem odaklı başlıklar gerekir; en az 2-3 tane koy.
- **Genel açıklamalar:** "Çözümümüz hakkında daha fazla bilgi alın" yuvayı boşa harcar.
- **Veri olmadan yinelemek:** önseziler ölçütlerden daha az güvenilirdir.
- **Dayanaksız üretmek:** dayanaksız konseptler akıştaki diğer her reklam gibi okunur; önce skill'i kazanan reklamlar, yorumlar ve reklam yorumlarıyla besle.
- **Yorum girdisini atlamak:** reklam yorumları ve DM'ler müşterinin kendi açtığı itirazları ve açıları taşır; bunlar genelde en iyi dönüştürenlerdir.
- **Aynı anda çok şeyi test etmek:** her test döngüsünde tek değişken değiştir.
- **Kreatifi erken emekliye ayırmak:** orijinal pakete göre yargılamadan önce en az 1.000 gösterim bekle; hesap düzeyindeki eşikler için `pazarlama:reklam-yonetimi`.
- **Hitabı karıştırmak:** aynı sette "sen" ve "siz".

---

## Araçlar

Performans verisi çekmek ve kampanya yönetmek için orijinal paketin [araç listesi](https://github.com/coreyhaines31/marketingskills/blob/main/tools/REGISTRY.md) (İngilizce). Türkiye'de kullanılan reklam ve analitik servisleri: `tools/TURKIYE.md`.

| Platform | Performans verisi | Kampanya yönetimi | Kılavuz (İngilizce) |
|----------|:---:|:---:|-------|
| **Google Ads** | `google-ads campaigns list`, `google-ads reports get` | `google-ads campaigns create` | [google-ads.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/google-ads.md) |
| **Meta Ads** | `meta-ads insights get` | `meta-ads campaigns list` | [meta-ads.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/meta-ads.md) |
| **LinkedIn Ads** | `linkedin-ads analytics get` | `linkedin-ads campaigns list` | [linkedin-ads.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/linkedin-ads.md) |
| **TikTok Ads** | `tiktok-ads reports get` | `tiktok-ads campaigns list` | [tiktok-ads.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/tiktok-ads.md) |

### Akış: veriyi çek, analiz et, üret

```bash
# 1. Son reklam performansını çek
node tools/clis/google-ads.js reports get --type ad_performance --date-range last_30_days

# 2-5. Çıktıyı analiz et (en iyi/en kötü), kazanan kalıpları bu skill'e ver,
#      yeni varyasyonlar üret, onaydan sonra platforma yükle
```

**Her platform için 1. adımı kurmak engelse** üç yol var (orijinal pakete göre): orijinal paketin reklam platformu CLI'ları (kurulum: [tools/SETUP.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/SETUP.md)), [Supermetrics](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/supermetrics.md) veya [Coupler](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/coupler.md) gibi bir raporlama bağlayıcısı ya da birkaç reklam hesabına tek bağlantı veren [Composio](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/composio.md), [Cogny](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/cogny.md) veya [Magister](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/magister.md) gibi bir MCP ağ geçidi (hepsi İngilizce). Magister'ı orijinal paketin geliştiricisi yapıyor; adını anarsan bunu söyle.

---

## İlgili skill'ler

- **`pazarlama:reklam-yonetimi`**: kampanya stratejisi, hedefleme, bütçe ve optimizasyon; RSA çıktı kuralları; Meta karar sistemi
- **`pazarlama:pazarlama-donguleri`**: statik grup üretimini düzenli bir takvimde yürütmek (günlük kreatif döngüsü)
- **`pazarlama:musteri-arastirmasi`**: dayanaklı girdi arşivi için yorumları ve reklam yorumlarını kazmak
- **`pazarlama:metin-yazarligi`**: reklam trafiğinin indiği açılış sayfası metni; Türkçe yapay zekâ kokusu listesi
- **`pazarlama:metin-duzeltme`**: reklam metnini yayından önce Türkçe yazım ve üslup yönünden cilalamak
- **`pazarlama:teklif-tasarimi`**: reklamda öne çıkacak teklif (taksit, ücretsiz kargo, garanti, kampanya)
- **`pazarlama:ab-testi`**: kreatif testlerini istatistiksel titizlikle kurmak
- **`pazarlama:pazarlama-psikolojisi`**: yüksek performanslı kreatifin arkasındaki psikolojik ilkeler
- **`pazarlama:gorsel`** ve **`pazarlama:video`**: reklam görseli ve videosu üretimi
- **`pazarlama:sosyal-medya`**: organik içerik, sosyal dinleme, dönen gönderi çerçeveleri
- **`pazarlama:etkileyici-pazarlama`**: ortaklık reklamları için üretici programı
- **`pazarlama:donusum-optimizasyonu`**: reklamın vaadini sürdüren açılış sayfası
- **`pazarlama:sms-ve-whatsapp`**: WhatsApp'a tıklatan reklamdan sonraki mesajlaşma
- **`pazarlama:pazarlama-mevzuati`**: reklam, karşılaştırma, etkileyici, indirim ve KVKK kuralları
- **`pazarlama:urun-pazarlama`**: bağlam dosyası (Marka sesi, Müşteri dili, Kanıtlar, Öğrenilenler)

**[designskills](https://github.com/zstvns/design-skills) kütüphanesi kuruluysa** (İngilizce) görsel işi ona devret: statik reklamları markanın görsel sistemiyle yerleştirmek için `collateral-design`, reklam görsellerinde markaya uygun imgeler için `art-direction`.

## Uyarlama notları

Evrensel bölümler (başlamadan önce, dört mod, dayanaklı girdiler, platform özellikleri, görsel üretimi, metin üretimi, yineleme, yazım standartları, test hipotezleri, yapay zekâ kokusu, çıktı biçimleri, inceleme sayfası, toplu üretim, sık hatalar, araçlar, ilgili skill'ler) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` (Öğrenilenler, Marka sesi/Hitap, Müşteri dili, Kanıtlar, Ücretli reklam, Satış kanalları), marka dosyaları `.agents/marka.md` ve `.agents/tasarim.md` oldu. Türkiye için eklendi: "Referans yönlendirmesi" tablosu, "İddialar ve mevzuat (Türkiye)" (üstünlük, karşılaştırma, "ücretsiz", fiyat/taksit/indirim, önce/sonra, etkileyici etiketi, canlandırma, sağlık; yalnız `pazarlama-mevzuati` referans bağlantılarıyla, madde numarası ve tarih yok), reklamda yorum alıntılamada satın alma doğrulaması, Türk yorum kaynakları (pazaryerleri, Google Yorumları, Şikayetvar, DM ve WhatsApp soruları), Türkçe karakter sayımı ve büyük harf (İ/I) uyarısı, sen/siz tutarlılığı, WhatsApp'a tıklatan reklam metni, dört kitleden sayılmış Türkçe Meta örnekleri, CSV için UTF-8 notu. Değiştirilenler: platform sınırları resmî sayfalara göre güncellendi (Meta başlık önerisi 40 yerine 27, ana metin 50-150 ve Reels 44, LinkedIn giriş metni üst sınırı 600 yerine 3.000, TikTok metni "80 öneri/100 üst sınır" yerine TikTok'un 100 karakter önerisi ve 4 satır kuralı, hesap adı 40 yerine 20); X sınırları resmî sayfaya erişilemediği için "orijinal pakete göre" işaretlendi; açı, başlık, açıklama ve çıktı örnekleri Türkçe ve hayalî işletmelerle yeniden yazıldı (ABD'ye özgü örnekler çıkarıldı); İngilizce yapay zekâ kokusu listesi `metin-yazarligi` Türkçe listesine bağlandı; "1.000 gösterim" eşiği ve "100'den fazla varyasyon" bilgisi "orijinal pakete göre" işaretlendi. Referans adları: `hook-system` → `kanca-sistemi`, `awareness-headlines` → `farkindalik-basliklari`, `platform-specs` → `platform-ozellikleri`, `meta-creative-formats` → `meta-kreatif-bicimleri`, `creative-roadmap` → `kreatif-yol-haritasi`, `creative-review-page` → `kreatif-inceleme-sayfasi`, `static-ad-templates` → `statik-reklam-sablonlari`, `short-form-video-specs` → `dikey-video-ozellikleri`, `motion-video-ads` → `hareketli-video-reklamlari`, `imessage-video-ads` → `sohbet-gorunumlu-video-reklamlar`, `generative-tools` → `uretken-araclar`; `assets/creative-review-template.html` değiştirilmeden kopyalandı (arayüz etiketleri ve örnek verisi İngilizce). Bu dosyalarda: kanca örnekleri ve dört kitleden matris satırları Türkçeleştirildi, dolar örnekleri TL'siz göreli ifadelere çevrildi, rakip adı veren "yanlış varsayım" örneği Türkiye'deki karşılaştırmalı reklam kuralına göre kategori adıyla yeniden yazıldı; Andromeda'nın "persona tabanlı" olduğu iddiası Meta'nın resmî tanımından ayrılıp uygulayıcı görüşü olarak işaretlendi, ortaklık reklamları Meta'nın geliştirici belgesine bağlandı; otorite reklamlarına sağlık meslek mensubu, basın reklamlarına medya logosu, müşteri yorumu statiklerine satın alma doğrulaması notu eklendi; PMax, Meta yerleşimleri (9:16 güvenli alan dâhil), LinkedIn tek görsel ve dönen reklam ve TikTok akış içi değerleri resmî sayfalarla doğrulandı, doğrulanamayanlar (Meta üst sınırları ve anında form, LinkedIn mesaj ve metin reklamı, duyarlı görüntülü reklam, X) "orijinal pakete göre" işaretlendi; pazaryeri içi reklamlar için not eklendi; yol haritasına Türkiye kampanya takvimi ve Meta Reklam Kütüphanesi'nin Türkiye'deki sınırı eklendi; inceleme sayfası veri modeli hayalî bir Türk markasıyla yeniden yazıldı, İngilizce arayüz ve KVKK notu eklendi. İkinci bölümde eklenen referanslarda: statik şablonların örnekleri hayalî Türk işletmeleriyle yeniden yazıldı, "rakip seslenmesi" şablonu karşılaştırmalı reklam kuralı gereği "kategori seslenmesi"ne, "basit garanti" "basit güvence"ye çevrildi (yasal hakları avantaj gibi sunmama notuyla), yorum kartına satın alma doğrulaması ve mecra arayüzünü kopyalamama, mim stillerine kullanım hakkı notu eklendi, "yayında görüldü" gözlemleri "orijinal pakete göre" işaretlendi; dikey videoda güvenli bant Meta'nın resmî önerisiyle orijinalin uygulayıcı bandı birleştirilerek yeniden hesaplandı, YouTube Shorts ve TikTok süreleri resmî sayfalardan eklendi, Türkçe ekran yazısı bölümü (glifler, `lang="tr"` ile büyük harf, uzun kelimeler, okuma süresi, otomatik altyazı) ve üretici biçimlerine Türkiye notları (etiket, rakip adı, sağlık meslek mensubu, görüntü izni) eklendi; iMessage videoları WhatsApp benzeri ama markasız mesajlaşma görünümüne uyarlandı (iMessage'ın Türkiye'de az yaygın olduğu oransız nitel gözlem, marka ve ses hakları için temkinli not, Apple ses dosyası bağlantıları çıkarıldı, WhatsApp'a tıklatan reklam eşleştirmesi ve not uygulaması biçimiyle F katmanı gerilimi notu eklendi); üretken araçlarda model, sürüm ve fiyatlar "orijinal pakete göre (2026-11-19)" işaretlendi, dolar tutarları kaldırılıp büyüklük mertebesine çevrildi, Türkçe ses desteği yalnız resmî sayfalarla doğrulanan araçlar için yazıldı (ElevenLabs, OpenAI, Cartesia, Gemini, Google Cloud TTS, Amazon Polly), görsel ölçüleri tablosu doğrulanmış değerlerle değiştirildi. `evals/` taşınmadı.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — ad-creative v2.13.5 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
