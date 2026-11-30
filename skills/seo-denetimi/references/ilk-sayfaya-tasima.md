# Sayfaları İlk Sayfaya Taşımak

Denetim neyin bozuk olduğunu bulur. Bu referans bir sonraki adımı anlatır: zaten sıralanan sayfaları ilk sayfaya taşımak ve yeni sayfaları güçlü başlayacak biçimde yayımlamak. İkisi de bir sorguyu sıfırdan kazanmaktan ucuzdur, çünkü Google sitenin bu konuyla ilgili olduğuna zaten karar vermiştir.

## Adayları bul

Search Console'dan son 28 günün sorgu + sayfa çiftlerini çek (ani sıçramaları elemek için önceki dönemle karşılaştır). Türkiye'ye satış yapıyorsan ülke = Türkiye filtresini ekle:

| Grup | Filtre | Düzeltme türü |
|--------|--------|----------|
| **Vuruş mesafesi** | Ortalama konum 8-20, gösterim siteye uygun bir eşiğin üstünde (çoğu zaman aylık 100+) | İçerik ve bağlantı |
| **Zayıf tıklama oranı** | Konum 1-5, tıklama oranı benzer konumdaki diğer sayfaların belirgin altında | Title ve meta description |
| **Zirveye yakın** | Gelir getiren bir sorguda konum 4-7 | İçerik, bağlantı ve öne çıkan snippet biçimi |

**Veri uyarısı:** Google'ın [veri anormallikleri sayfasına](https://support.google.com/webmasters/answer/6211453?hl=tr) göre bir kayıt hatası nedeniyle Search Console 13 Mayıs 2025 ile 27 Nisan 2026 arasındaki gösterimleri doğru raporlayamadı; gösterim, tıklama oranı ve ortalama konum etkilendi, tıklamalar etkilenmedi. 27 Nisan 2026'yı aşan karşılaştırmalarda gösterim, oran veya konumu karşılaştırma: tıklamaları karşılaştır ya da iki dönemi de bu tarihin aynı tarafında tut. Yeni karşılaştırmalardan önce sayfayı yeniden kontrol et; başka anormallikler eklenmiş olabilir.

İş değerine göre önceliklendir: deneme kaydı veya sipariş getiren 11. sıradaki bir sorgu, üç kat gösterimli 9. sıradaki bir sözlük terimini yener.

Bir sayfaya dokunmadan önce **yamyamlaşmayı** (cannibalization) kontrol et: sitenin iki sayfası aynı sorgu için sıralanıyorsa konumlar genellikle ikisi arasında gidip gelir ve hiçbiri yükselmez. Tek bir sahip seç, diğerinin işe yarayan kısımlarını ona taşı ve 301 ver. Türkçe e-ticarette sık örnek: "kadın çanta" kategorisi ile "kadın çanta modelleri" blog yazısının aynı sorguda yarışması.

## İlk üçle karşılaştırarak teşhis et

Senin üstündeki üç sonucu aç ve her biri için kazanmasının somut nedenini yaz. Genellikle şunlardan biridir:

- **Niyet uyumu.** Onlar arama yapanın sorduğu soruyu yanıtlıyor; senin sayfan komşu bir soruyu. Fiyat sorgusuna özellik sayfasıyla cevap veren kaybeder; "modelleri" sorgusuna tek ürün sayfasıyla cevap veren de.
- **Eksik bölüm.** Atladığın bir alt soruyu ele alıyorlar. "Kullanıcılar şunları da sordu" kutusu ve üst sonuçların ara başlıkları, arama yapanın neyi beklediğini gösterir.
- **Güncellik.** Bilgileri, ekran görüntüleri, fiyatları veya yılları güncel; seninki değil.
- **Biçim.** Sorgunun istediği tablo, adımlar, hesaplayıcı veya ürün ızgarası onlarda var.
- **Bağlantılar.** Hem kendi sitelerinin içinden hem dışarıdan daha çok ve daha güçlü sayfadan bağlantı alıyorlar.

Bir neden adlandıramıyorsan tahminle yeniden yazma. Açık büyük olasılıkla sayfa içinde değil otoritededir; çözüm içerik değil bağlantıdır (`pazarlama:baglanti-kazanma`, henüz yayımlanmadıysa orijinal paketteki `link-building`).

## Açığı kapatan en küçük değişikliği yap

- **Sorguyu ilk iki cümlede yanıtla**, sonra genişlet. Yapay zekâ özetlerinin ve asistanların en çok alıntıladığı kısım da genellikle burasıdır.
- **Eksik bölümü ekle**, tüm sayfayı yeniden yazma. Zaten sıralanan sayfanın korunmaya değer sinyalleri vardır.
- **Sorguyu title'a ve H1'e koy**, doğal okunuyorsa. Title zaten hizalıysa dokunma.
- **Sayfaya iç bağlantı ekle**: en güçlü ilgili sayfalarından, hedefi anlatan bağlantı metniyle. Çoğu zaman en büyük tek kaldıraç ve en çok ihmal edilen.
- **Eskiyeni yenile:** bilgiler, ekran görüntüleri, fiyatlar, yıl, kırık bağlantılar.
- **Yalnız zayıf tıklama oranında** title ve meta description'ı değiştir, başka hiçbir şeyi değil; sonuç neye bağlı anlaşılsın. Kalıplar: [title-etiketleri.md](title-etiketleri.md).

Başlangıç konumunu, gösterimleri ve tıklama oranını kaydet; sayfayı yeniden değerlendirmeden veya değiştirmeden önce 3-4 hafta bekle. Sıralamaların düzenlemeden sonra oturması zaman alır; üst üste yapılan değişiklikler neyin işe yaradığını anlamayı imkânsızlaştırır. Bu sürede bir Google çekirdek güncellemesi başladıysa ([Arama Durum Paneli](https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history), İngilizce) sonucu not düşerek değerlendir.

İki tur hiçbir şeyi kıpırdatmadıysa düzenlemeyi bırak. Sayfayı büyük olasılıkla niyet uyuşmazlığı (Google başka türde bir sayfa istiyor) veya otorite sınırlıyor; daha fazla sayfa içi çalışma ikisini de çözmez.

## Yeni sayfa yayımlamak

Yeni sayfa bulunmak için gereken her şeyle yayına girmeli ki aylarca yetim kalmasın:

- [ ] Alakalı en az üç mevcut sayfadan, anlatıcı bağlantı metniyle iç bağlantı
- [ ] Hedef sorguya uyan benzersiz title ve meta description
- [ ] Title ile hizalı tek bir H1
- [ ] Kendini gösteren canonical
- [ ] XML site haritasına eklendi
- [ ] Sayfa türü destekliyorsa yapısal veri (`pazarlama:yapisal-veri`)
- [ ] Ana içerik yalnız JavaScript çalıştıktan sonra değil, sunucudan gelen HTML'de var
- [ ] Dizine eklenebilir: unutulmuş `noindex` yok, robots.txt'de engelli değil
- [ ] Slug sitenin Türkçe karakter kuralına uygun ([turkce-seo.md](turkce-seo.md))
- [ ] Doğru dönüşüm yoluna bağlı (`pazarlama:donusum-optimizasyonu`)

Yayına girdikten sonra Search Console'da dizine eklemeyi bir kez iste. Tekrar istemek hiçbir şeyi hızlandırmaz. Sayfa birkaç hafta sonra hâlâ dizinde değilse yeniden göndermek yerine denetimdeki "Dizine ekleme" bölümündeki nedenleri kontrol et.

## Düzenli çalıştır

Bu iş akışı haftalık tekrarlanırsa daha çok kazandırır: aynı sayfaya bekleme süresi dolmadan dokunmama, kayıt tutma ve iki turdan sonra durma kuralıyla. Durumlu, haftalık bir döngü olarak kurmak için `pazarlama:pazarlama-donguleri` (henüz yayımlanmadıysa orijinal paketteki `marketing-loops`; oradaki vuruş mesafesi döngüsü ve SEO tarifi).
