# Reklam İçin Performansa Göre Ödenen Üretici Programları

Üreticilerin senin ücretli reklam hesapların için reklam videosu çektiği ve bu reklamların performansına göre ödeme aldığı bir program. Hacimli UGC programından ([ugc-uretici-programi.md](ugc-uretici-programi.md)) farkı: orada üreticiler markayla bağlantılı hesaplardan organik paylaşım yapar; burada her video bir reklam adayıdır ve üreticinin kitlesinin büyüklüğü önemli değildir.

**Kaynak vaka (global örnek).** Wispr Flow'un içerik ve performans pazarlaması yöneticileri programlarını Ekim 2026'da herkese açık anlattı. Ayda 500-700 üretici reklamı yayınlıyorlar ve Meta hesaplarını dokuz ayda yaklaşık 100 reklamdan 3.500'ün üzerine çıkardılar. Dört ayda 5 aktif üreticiden 50'ye çıktılar; en iyi üreticilerinin bazılarının yaklaşık bin takipçisi var. Aşağıdaki rakamlar onlarındır; ölçüt değil, tek bir programın ayarları olarak oku.

## Model nasıl çalışır

1. Bir üretici programına katılır ve brife göre video çeker.
2. Videoları reklam olarak yayınlarsın (Meta, TikTok, AppLovin vb.).
3. Üretici sonuçtan pay alır: videolarının arkasındaki **reklam harcamasının bir yüzdesi** (SaaS ve uzun satış döngüleri) veya **gelirin bir yüzdesi** (satın almanın temiz atfedildiği e-ticaret).

Marka, hiç harcama almayan kreatif için peşin ödeme yapmaz; kullanım hakkı ve üretici hesabından reklam izni her üretici için ayrı ayrı değil, program koşullarında bir kez netleşir. Üreticiler çok sayıda ve birbirinden farklı video çekmeye isteklidir, çünkü videoları harcama için herkesin videolarıyla yarışır.

Wispr Flow bunu Tribe üzerinde yürütüyor ve bunu anlatan videonun sponsorlu olmadığını söylüyor. Model platforma bağlı değildir: bir üretici pazar yeri üzerinden veya doğrudan sözleşmeler ve kendi harcama raporlarınla yürütebilirsin. Gereken şey, üreticinin güvenebileceği video bazında harcama veya gelir raporudur. Türkiye'de bu platformların kapsamını ve ödeme altyapısını kendi resmî sayfalarından kontrol et.

## Oranı belirlemek

Wispr Flow **reklam harcamasının %7'sini** ödüyor. Kendi oranını edinme maliyetinden (CAC: bir müşteri kazanmanın toplam maliyeti) kur: komisyon medya harcamasının üstüne binen bir maliyettir.

> Aşağıdaki TL tutarları kurgusaldır; hesabın nasıl yapıldığını gösterir.

- %7'de, harcamadan gelen 1.000 TL'lik bir CAC 1.070 TL olur. Oran çok yüksekse ölçeklendikçe marjını yer; çok düşükse iyi üreticiler daha çok ödeyen markalara gider.
- Oranı üreticinin kazanabileceği tutarla sına: %7'de bir üreticinin ayda 10.000 TL kazanması için videolarının arkasında ayda yaklaşık 142.857 TL harcama olması gerekir. Başlangıçta neredeyse kimse buraya ulaşmaz; aşağıdaki taban bu yüzden vardır.

Geri ödeme süresi ve CAC hesabı için `pazarlama:reklam-yonetimi` → `references/geri-odeme-suresi.md`.

## Güvenceli asgari tutar (Wispr'ın deyişiyle "akıllı avans")

Bir üreticinin **video kotasını tutturursa** kazandığı aylık asgari tutar. Komisyonlar asgari tutarın altında kalırsa farkı tamamlarsın; komisyonlar onu geçince üretici yalnız komisyonu alır.

| Ay | Kota tuttu mu? | Komisyon | Asgari tutar | Ödenen |
|---|---|---|---|---|
| 1 | Evet, 25 video | 5.000 TL | 10.000 TL | 5.000 TL tamamlama + 5.000 TL komisyon = 10.000 TL |
| 2 | Evet | 30.000 TL | 10.000 TL | 30.000 TL komisyon, tamamlama yok |
| Herhangi | Hayır | 4.000 TL | 10.000 TL | Yalnız 4.000 TL komisyon |

(Kurgusal tutarlar; yapı kaynak programdaki gibidir.)

Asgari tutar iki iş görür: henüz bir geçmişin, yorumun veya bir platformda ödeme kaydın yokken iyi üreticileri çekmeni sağlar ve üreticiye onun üzerine bahis oynadığını söyler. Hedef, üreticinin zamanla asgari tutarın üstüne çıkmasıdır.

Kişilere yapılan bu ödemelerin belgesi ve vergisi, komisyon ile asgari tutarın aynı belgeyle ödenip ödenemeyeceği için mali müşavirine danış ([sozlesme-ve-odeme.md](sozlesme-ve-odeme.md)).

## Üretici bulma: küçük ve bilinçli

Sık görülen hata, ürünü umursamayan yüzlerce üreticiyi almak. Binlerce neredeyse aynı "kameraya konuşan kafa" videosu çıkar ve Meta çok benzer bulduğu reklamları kümeleyip dağıtımını sınırlar (`pazarlama:reklam-yonetimi` → `references/meta-andromeda-rehberi.md`). Çeşitlilik olmadan hacim bir şey kazandırmaz.

- **4-5 üreticiyle başla**, reklam kütüphanendeki boşlukları dolduracak şekilde seç: denemediğin bir biçim, ulaşmadığın bir alıcı, hitap etmediğin bir bölge veya lehçe.
- **Başta platform dışından bul.** Bir üretici pazar yerindeki yeni markanın yorumu ve ödeme geçmişi yoktur; iyi üreticiler onu atlar. Wispr Flow, pazar yerindeki yaklaşık 7.000 başvurudan yalnız 5-7 üreticiyi kabul ettiğini söylüyor.
- **Güvenilir kanal Instagram'da anahtar kelime araması.** "UGC", "UGC creator", "UGC içerik üreticisi", "teknoloji", "SaaS" gibi terimlerle ara; ihtiyacın olan kalite ve biçimdeki üreticileri bul; sonra aynı tarzda başkalarını bulmak için onların takip ettiklerini, takipçilerini ve yorumcularını tara. Birkaç güne yayarak 100-200 kişisel DM gönder. Kişisel veri ve toplu ileti notu için SKILL.md, **Ulaşma**.
- **Önce hayranları al.** Ürünü zaten kullanan bir üreticiye ürünü anlatmana gerek yoktur. Reklam kreatifinde kitle büyüklüğü bir kalite sinyali değildir.
- **Akranlar için tavsiye primi öde.** Wispr Flow, bir üretici kendi seviyesinde veya üstünde birini getirdiğinde sabit bir prim ödüyor ve yeni başlayanları istemediğini açıkça söylüyor. İyi üreticiler başka iyi üreticileri tanır.

## Aşamalı büyü, sonra sınırla

5 → 10 → 20 → 40 diye büyü. 40-60 aktif üreticide büyümeyi durdur ve yalnız bir boşluğu dolduran veya kalite çıtasını yükselten kişileri ekle. Daha hızlı büyümek, iyi üreticileri tutan koçluğu ve topluluğu bozar.

Üreticiler programları karşılaştırır. Kurgusal örnek: 20 üreticiye toplam 1.000.000 TL ödemiş bir program (kişi başı 50.000 TL), 1.000 üreticiye toplam 2.000.000 TL ödemiş bir programdan (kişi başı 2.000 TL) üretici gözünde 25 kat daha çok fırsat gibi görünür.

## Satış ekibi gibi yönet

Üreticilere ne koyarsan onu alırsın. Üreticileri birbirinin yerine geçebilir sayan programlar en iyilerini kaybeder ve yeniden üretici bulmaya sıkışır.

- **Koçluk.** Wispr Flow'da görüşme yapan ve düzenli yoklayan üretici koçları var; içerik yöneticisi strateji soruları için takvim bağlantısını paylaşıyor.
- **Medya satın alıcıyla haftalık görüşme.** Hesapta ne çalışıyor, hedeflenecek yeni alıcılar, denenecek deneyler. Reklam hesabındaki dersler sonraki videoları çekenlere böyle ulaşır.
- **Üreticilerin değer verdiği primler ve ödüller:** para, kamera ekipmanı, mikrofon.
- **Yüz yüze zaman:** program oturduktan sonra en iyi üreticiler için (Wispr Flow en iyi altı üreticisi için bir haftalık bir buluşma deniyor).

## Brif

Üreticilere senaryo verme. Dört şey ver:

1. Konuştukları **tek kişi** (bir emlak danışmanı, bir yazılımcı, bir öğrenci).
2. O kişinin içinde bulunduğu **durum**.
3. **Vaat**: bu videonun savunduğu tek ürün gerçeği.
4. Hepsini bağlayan **tek bir kanıt**.

Tek sorun, tek kişi, tek yol. Beş kitleye beş değer önerisi taşımaya çalışan 15 saniyelik bir reklam hiçbirini taşımaz. Her videoya net bir görev ver; ör. "telefonda ücretsiz dikte varken neden para ödeyeyim? sorusunu cevaplayan iş akışını göster". Bu itirazları yorumlardan, Ekşi Sözlük ve forumlardan, destek taleplerinden ve kendi reklam yorumlarından çıkar (`pazarlama:musteri-arastirmasi`); brifleri ve testleri düzenleyen konsept, açı ve farkındalık aşaması matrisi için `pazarlama:reklam-kreatifi`. Genel brif şablonu: [brif-sablonu.md](brif-sablonu.md).

## Üreticileri kopyalama koşu bandından uzak tut

Fikri tükenen üreticiler sıralamanın tepesindeki videoyu kopyalar. Meta kopyaları orijinalle gruplar; kopyalar sıyrılamaz, orijinalin erişimi de zarar görür. Üreticilere açıkça söyle: tepedekiler oraya bir biçimi tekrarlayarak değil, yeni biçimler deneyerek geldi. Yeni kitlelerin kapısını yeni konseptler açar.

## Mevzuat

- Üretici reklamları ücretli tanıtımdır. Platformun ortaklık veya "Sponsorlu" etiketlemesine ek olarak, üreticinin kendisi olarak göründüğü veya hesabından yayınlanan içerikte "Reklam" veya "Tanıtım" ibaresi kuralları geçerlidir (SKILL.md, **Reklam etiketi ve mevzuat**; `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`; hukuki tavsiye değildir). Marka hesabından yayınlanan ve zaten reklam olarak işaretlenen içerikte etiketin nasıl uygulanacağını hukukçuna sor.
- Kullanım hakkını, üretici hesabından reklam iznini, komisyon temelini, harcamanın üreticilere nasıl raporlanacağını, asgari tutarı ve kotayı ilk videodan önce yazıya dök ([sozlesme-ve-odeme.md](sozlesme-ve-odeme.md)).
- Kişisel deneyim iddiası için üretici ürünü gerçekten kullanmış olmalı; sonuç iddialarının ispatı da her reklamdaki gibi reklam verendedir.

*Kaynak: Wispr Flow'un herkese açık anlatımı (Ekim 2026), orijinal pakete göre. Türkiye uyarlamasında dolar tutarları kurgusal TL'ye çevrildi.*
