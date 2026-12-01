# Döngü Orkestrasyonu ve Devreye Alma

Döngüler birbirinden bağımsız betikler değildir; birleşerek bir pazarlama işletim sistemi oluşturur. Bu dosya, döngülerin birbirine nasıl bağlandığını ve hepsini birden kurmamak için hangi sırayla devreye alınacağını anlatır. Döngü adları `SKILL.md`'deki "Döngü adları" tablosundadır.

## Sistem görünümü

Döngüler dört katmanda toplanır. Veri aşağı akar, öğrenilenler yukarı geri döner.

```
ALGILAMA       analitik anormallik · takip doğrulama · haftalık pazarlama gözden geçirme
                  │  (neyin değiştiğini bul; önce rakamlara güven)
                  ▼
TEŞHİS         aşama aşama izleyiciler: ilk kullanım kayıp, kayıp sinyali,
               sıralama düşüşü izleme, açılış sayfası gerileme, reklam yorgunluğu, …
                  │  (ne yapılacağını bul)
                  ▼
EYLEM          onaya sunulan taslaklar, dürtmeler, erişim, bütçe hareketleri
                  │  (çoğu insan kontrol noktasından geçer)
                  ▼
ÖĞRENME        deney kuyruğu · kampanya sonrası değerlendirme · müşterinin sesi
                  │  (neyin işe yaradığını yakala)
                  └──────────────► ALGILAMA ve TEŞHİS'i besler
```

Bağlantı noktaları:

- **Haftalık pazarlama gözden geçirme yönlendiricidir.** Üst düzey ölçütleri okur ve dikkat çeken her hareketi onun sahibi olan döngüye gönderir. Bütün tabloyu gören tek döngüdür.
- **Takip doğrulama ve analitik anormallik temeldir.** Diğer bütün döngüler analitikten okur. Takip bozuksa sonraki her döngü yanlış veriye göre davranır. Bunlar önce gelir (`pazarlama:analitik`, `pazarlama:donusum-takibi`).
- **Deney kuyruğu toplama noktasıdır.** Birçok döngünün (kayıt hunisi sızıntısı, fiyat sayfası deneyi, ilk kullanım kayıp, müşterinin sesi) ürettiği hipotezler burada birleşir, sonra `pazarlama:ab-testi`'ne devredilir. Her döngünün kendi testini yürütmesine izin verme.
- **Müşterinin sesi bir kaynaktır.** Topladığı müşteri dili; reklam yorgunluğu, yaşam döngüsü e-postası, açılış sayfası ve fiyat döngülerinin metnini besler. Türkiye'de kaynaklar arasında Şikayetvar, pazaryeri yorumları ve soruları, uygulama mağazası yorumları ve destek kayıtları vardır; kişi verisi değil, müşterinin ifadesi toplanır (KVKK için [dongu-korkuluklari.md](dongu-korkuluklari.md)).
- **Kampanya sonrası değerlendirme döngüyü kapatır.** Öğrenilenleri sonraki çeyreğin hipotezlerine ve plan girdilerine dönüşür; kalıcı olanlar `.agents/urun-pazarlama.md` dosyasındaki **Öğrenilenler** tablosu için önerilir ve taslak hazırlayan her skill onları okur (`pazarlama:urun-pazarlama`).

Çift sahipliği önle: iki döngü aynı sinyale göre davranabiliyorsa biri eylemin sahibi olur, diğeri yalnız işaretler. Örnek: risk altındaki bir hesap genişleme ve üst satış döngüsüne değil, kayıp sinyali döngüsüne aittir; ayrılmak üzere olan bir hesaba üst satış yapılmaz.

## Devreye alma yolu (bu sırayla)

Bir döngüyü ancak öncekiler çalışıyor ve işe yarıyorsa ekle. Her aşama öncekinin sağlam olduğunu varsayar.

**0. aşama: Temel (veriye güven, tabloyu gör).**
Takip doğrulama, haftalık pazarlama gözden geçirme.
Güvenilmeyen veriyle veya hunin tamamını görmeden hiçbir döngü sorumlu biçimde çalışmaz. Pazarlık konusu değildir ve ilk gelir. Türkiye'de çerez onayı ve Consent Mode kurulumu da bu aşamanın parçasıdır (`pazarlama:analitik`).

**1. aşama: Sızıntıları tıka (en yüksek getiri, mevcut geliri korur).**
Başarısız ödeme kurtarma, kayıp sinyali, yaşam döngüsü e-postası yenileme.
Elindeki müşteriyi korumak yenisini kazanmaktan ucuzdur. Orijinal pakete göre başarısız ödeme kurtarma tek başına çoğu zaman bütün sistemin maliyetini karşılar. Türkiye'de sık görülen ret nedenleri (limit yetersizliği, internet alışverişine kapalı kart, 3D Secure doğrulaması) ve ödeme altyapısına göre seçenekler `pazarlama:abone-kaybi` → `references/basarisiz-odeme-kurtarma.md`'de.
Abonelik satmayan e-ticaret işletmesinde bu aşamaya başarısız ödeme kurtarma yerine terk edilen sepet ve tekrar satın alma akışları girer (yaşam döngüsü e-postası yenileme döngüsü içinde, yalnız İYS onaylı alıcılarla; terk edilen sepet iletisinin türü teyit listesindedir, bkz. [dongu-korkuluklari.md](dongu-korkuluklari.md)).

**2. aşama: Gelen trafiği dönüştür (su eklemeden önce kovayı onar).**
İlk kullanım kayıp, kayıt hunisi sızıntısı, deneme dönüşüm.
Delik bir huniye daha çok trafik göndermek israftır. Sırada aktivasyon ve dönüşümü sağlamlaştırmak var.

**3. aşama: Üst huniyi büyüt (şimdi edinmeyi ölçekle).**
Anahtar kelime açığı, içerik yeniden kullanma, reklam yorgunluğu, sosyal dinleme, analitik anormallik.
Kova sağlamlaşınca talep yaratmayı ve güvenlik ağı görevi gören anormallik izleyicisini aç.

**4. aşama: Gelir elde etmeyi iyileştir.**
Fiyat sayfası deney, ödeme duvarı iyileştirme, PQL ve yükseltme niyeti, genişleme ve üst satış.
Hacim sağlıklı olunca kullanıcı başına geliri ayarla; yalnız dönüşüme değil gelirin kalitesine bakarak.

**5. aşama: Birikim ve savunuculuk.**
Tavsiye dürtme, yorum ve kullanıcı içeriği toplama, yorum sitesi yönetimi, başarı hikâyesi bulma, iş ortağı hattı, marka anılma ve itibar, deney kuyruğu, kampanya sonrası değerlendirme.
Volan (flywheel): mutlu müşteriler ve kazanılmış medya edinmeyi besler; öğrenme döngüleri de her şeyin üst üste birikmesini sağlar.

Katalogdaki ([dongu-katalogu.md](dongu-katalogu.md), [dongu-katalogu-musteri-ve-isletim.md](dongu-katalogu-musteri-ve-isletim.md)) diğer döngüler (içerik eskimesi, ilk sayfaya taşıma, yapay zekâ cevabı kontrol, yapay zekâ doğruluk denetimi, iddia kayması, sinyal tarama, cevap sınıflandırma, gönderim alan adı sağlığı, dizi değerlendirme, cevaplardan genişleme, iç bağlantı, programatik SEO kalite, içerik takvimi doldurma, haftalık reklam kontrolü, arama terimi madenciliği, yeniden hedefleme temizliği, açılış sayfası gerileme, topluluk etkileşim, rakip izleme, büyüme hamlesi izleme, geri bağlantı adayı bulma, dizin kayıt, özellik benimseme, lead toplama varlığı, e-posta teslim edilebilirliği, ajan varsayılanı kontrol, nişteki aykırı içerik, biçim bulma, üretici keşif, gündem yakalama, günlük kreatif, aylık kreatif değerlendirme, yeniden etkileşim, lansman tepki) her kanal öncelik kazandıkça işlevine uyan aşamaya yerleşir.

**Üç kitle için kısa yol:**

| Kitle | 0. aşamadan sonra ilk üç döngü |
|---|---|
| E-ticaret (kendi site, pazaryeri) | Yaşam döngüsü e-postası yenileme (sepet ve tekrar satın alma), haftalık reklam kontrolü, yorum sitesi yönetimi (pazaryeri ve Google yorumları) |
| SaaS veya abonelik | Başarısız ödeme kurtarma, kayıp sinyali, ilk kullanım kayıp |
| Mobil uygulama | İlk kullanım kayıp, ödeme duvarı iyileştirme, yorum sitesi yönetimi (uygulama mağazası yorumları) |

## Devreye alma kuralları

- **Birer birer.** Bir döngünün işe yaradığını kanıtla (biri çıktısına göre bir şey yapıyor, döngü kendi ölçütünü oynatıyor), sonra diğerini ekle.
- **Büyümeden önce temel.** Sağlam takip ve elde tutma olmadan edinme döngüleri kurmak delik kovaya su dökmektir.
- **Toplamı sınırla.** Çıktısını gözden geçirebileceğinden fazla döngü çalıştırıyorsan gösteriş döngülerin var demektir. Kimsenin bir şey yapmadığı döngüleri emekliye ayır.
- **Her çeyrek yeniden denetle.** Eşikleri yeniden ayarla (enflasyonla kayan TL eşikleri dâhil), ölü döngüleri kapat, düzenli olarak eyleme yol açanları öne çıkar.

Birkaç döngünün tek bir kanal operatöründe birleştiği çalışılmış örnekler için [seo-operatoru.md](seo-operatoru.md) ve [giden-erisim-operatoru.md](giden-erisim-operatoru.md).
