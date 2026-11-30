# Pazaryerleri: Çözümleme Rehberi

Bu rehberi iki veya çok taraflı pazaryerleri ve gig (iş başı çalışma) platformları için yükle: ürün pazaryerleri, hizmet pazaryerleri, ilan siteleri, konaklama ve kiralama platformları, kurye ve sürücü platformları. Bir pazaryerinin birbirini besleyen iki hunisi vardır; bu yüzden soru hiçbir zaman yalnız "kullanıcıları nasıl buldular" değil, "hangi tarafı önce, nerede satın aldılar ve iki tarafı nasıl dengede tuttular" sorusudur.

**Kapsam:** Bu rehber bir pazaryeri *işletmesini* çözümlemek içindir. Hedef bir pazaryerinde *satan* bir markaysa [e-ticaret-dtc.md](e-ticaret-dtc.md) rehberini yükle; Türkiye pazaryerlerinde ürün kartı, komisyon ve marj, Buybox ve mağaza puanı işleri için `pazarlama:pazaryeri-listeleme` skill'ine geç. Yerel hizmet pazaryerlerinde [yerel-hizmetler.md](yerel-hizmetler.md) rehberini de yükle.

★ işaretli sinyaller bu sektörde en çok bilgi veren kanıtlardır (orijinal paketin işaretlemesi).

## İçindekiler
- Nasıl tanınır
- Burada büyümeyi ne sürükler
- Toplanacak sinyaller
- İçeriden bakmak
- Kopyalamayı sınırlayan kurallar
- Genellikle aktarılabilen taktikler
- Sorulacak ölçütler
- Türkiye notu

---

## Nasıl tanınır

- Ana sayfada iki kayıt yolu: "Hizmet al" ve "Hizmet ver", "Kirala" ve "Evini kiraya ver", "Satın al" ve "Mağaza aç", "İş ver" ve "Kazan".
- Arz tarafı için ayrı menü veya alt alan adları (`satici.`, `partner.`, `uzman.`, `kurye.`, `seller.`). `teardown.mjs subdomains <alan-adı>` her tarafın ne zaman kendi sitesine kavuştuğunu tarihler.
- İlan, il veya kategori başına adres aileleri (`/istanbul/temizlik`, `/ilan/12345`, `/kategori/...`). `teardown.mjs site <alan-adı>` bunları sayar.
- Arz tarafı için fiyat sayfaları (komisyon, ilan ücreti, teklif kredisi) ve talep tarafı için fiyat sayfası olmaması.
- Alt satıcı hesabı ve hakediş dağıtımı için platformlara yönelik ödeme altyapıları (ör. iyzico, PayTR veya Stripe Connect; hangi ürünü kullandıklarını satıcı kayıt sayfalarından, hakediş ve ödeme SSS'lerinden oku).
- `teardown.mjs detect <alan-adı>` bunları birlikte pazaryeri olarak İngilizce kalıplarla işaretler; Türkçe sitede elle belirle.

## Burada büyümeyi ne sürükler

- **Bir taraf darboğazdır.** Genelde başta arz, sonra talep. Hangi tarafı satın aldıklarını ve bunun ne zaman değiştiğini bul; harcama deseni o noktada ters döner.
- **Büyüme yerel veya kategori bazındadır.** Bir pazaryeri il il veya kategori kategori açılır ve her açılışın kendi kırılma noktası vardır. Eğriyi yalnız toplamda değil, pazar başına oku.
- **Arz, SEO'yu yaratır.** Her ilan, profil veya yorum sayfası bir açılış sayfasıdır. Pek çok pazaryeri talebin çoğunu arz tarafının onlar için yazdığı sayfalardan alır.
- **Likidite ürünün kendisidir.** Eşleşmesiz arama sonuçları, boş takvimler ve yavaş yanıtlar dönüşümü öldürür. Eşleşme oranını yükselten hamleler (anında rezervasyon, yanıt süresi garantisi, destekler) çoğu zaman büyümeyle pazarlamadan daha çok örtüşür.
- **Kesinti oranı (take rate) her şeyi şekillendirir.** Bir tarafta yükselen kesinti oranı veya yeni ücretler çoğu zaman büyümenin yavaşladığını veya güç dengesinin değiştiğini gösterir.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ İl ve kategori açılış tarihleri | Her il veya kategori yolunun ilk görüldüğü tarih için `teardown.mjs sitemap-growth <alan-adı>` | Pazar açılışlarının sırası ve hızı; her ilk görülme `hamleler.csv`'de bir hamle olur |
| Pazar başına ilan sayfası sayısı | İl veya kategori yoluna göre gruplanmış `teardown.mjs site <alan-adı>` | Arzın nerede derin, nerede ince olduğu |
| ★ Arz tarafı reklamları | `teardown.mjs sc-ads` ve reklam kütüphaneleri; "kazan", "ilan ver", "satıcı ol", "uzman olarak katıl" metinlerine göre süz | Arzı kazanmak için ne kadar ödedikleri ve hangi illerde; reklam başlangıç tarihleri hamle olur |
| Talep tarafı reklamları | Aynı kaynaklar, alıcı metnine göre süzülmüş | Arz oluştuktan sonra talebi hangi pazarlara ittikleri |
| Zaman içinde arz kayıt sayfaları | "Satıcı ol / uzman ol" sayfalarının arşiv kayıtları, elle (`history` TL'yi okumaz) | Komisyon, kayıt primleri ve garantilerdeki değişiklikler |
| ★ İş ilanı ve gig sitelerinde arz toplama | İş ilanı sitelerinde ve ilan platformlarında kendi ilanları | İşe alım gibi görünen ücretli arz toplama; tarihli ilanlar hamle olur |
| Her iki tarafta tavsiye programları | Alıcı ve satıcı tavsiye sayfaları, arşiv geçmişiyle | Yayılmak için hangi tarafı sübvanse ettikleri |
| Programatik açılış sayfaları | `/[hizmet]/[il]` gibi adres kalıpları ve dizine eklenmiş sayıları | SEO motoru ve ne hızla ölçeklendiği |
| İlanlardaki yorum hacmi | Bir ilan örneğinde yorumların zaman içindeki sayımı | Pazar başına işlem; kaba bir likidite göstergesi |
| Arz tarafı topluluğu | Satıcı, ev sahibi, kurye veya uzman forumları, Facebook ve WhatsApp grupları, Ekşi Sözlük başlıkları | Arz tarafının memnuniyeti, ücret şikâyetleri, kayıp riski |
| Ücret ve kesinti oranı değişiklikleri | Ücretlerle ilgili yardım merkezi sayfalarının arşiv kayıtları ve basın | İki taraf arasındaki güç kaymaları |
| ★ Boş arama davranışı | Canlı sitede ince bir pazarda bir hizmet ara | Likidite bittiğinde ne gösterdikleri (bekleme listesi, yakın sonuçlar, aday toplama) |
| Garantiler ve güven özellikleri | Sigorta, kimlik ve geçmiş kontrolü, iade garantileri, çıkış tarihleriyle | Dönüşümün önünü açan güven hamleleri |

## İçeriden bakmak

- **Talep tarafı:** Onayla, kullanıcının gerçek kimliğiyle alıcı olarak kaydol. Arama deneyimini, iki-üç pazarda kaç sonuç çıktığını, gerçekten satın alabileceğin bir şey için mesaj attığında arz tarafının yanıt süresini ve takip e-postalarını kaydet. Kullanıcı satın almayı düşünmüyorsa rezervasyon yapma, hizmet alma.
- **Arz tarafı:** Arz kaydını herkese açık sayfalardan ve yardım merkezinden baştan sona oku. Arz kaydına yalnız kullanıcı rakip olarak görünmeyi kabul ediyorsa ve kullanım koşulları izin veriyorsa başla; canlı bir ilan oluşturmadan dur.
- **Sınırlar:** Sahte ilan, sahte talep, sahte rezervasyon yok. Bir pazaryerinde sahte talep gerçek bir hizmet verene zaman, bazen para (teklif kredisi) kaybettirir. Arz tarafındaki kullanıcılara platform içinden mesaj atıp onları çekmeye çalışma; bu platformun koşullarını çiğner ve iletişim verisini kötüye kullanır. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Çalışan mı, bağımsız mı:** Gig platformlarında arz tarafının çalışan mı bağımsız hizmet veren mi sayılacağı iş ve sosyal güvenlik hukukunun konusudur ve ülkeye göre değişir. Bir arz modelini kopyalamak bu riski de taşıyabilir; mevzuat skill'inde işlenmiyor, hukukçuya danış. Açık sorular: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Diğer sektör soruları (düşük öncelik)".
- **İzinler:** Bazı hizmetler ve kiralamalar izin ister; Türkiye'de konutların turizm amaçlı kiralanması izin belgesine bağlıdır ve izinsiz ilanlara aracılık eden platformlara da yaptırım öngörülmüştür ([konaklama-seyahat.md](konaklama-seyahat.md)). Taşınmaz ilanlarında platformların doğrulama yükümlülükleri vardır ([gayrimenkul.md](gayrimenkul.md)).
- **Aracı hizmet sağlayıcı yükümlülükleri:** Türkiye'de pazaryerinin ön bilgilendirme, fiyat gösterimi, indirim ve yorum kurallarında satıcıyla birlikte sorumlulukları vardır; vergi kesintisi gibi yükümlülükler de doğar: `pazarlama:pazarlama-mevzuati` → `references/pazaryeri-ve-vergi.md`, `references/indirim-ve-fiyat.md`.
- **Ücret gösterimi:** Fiyat vergiler dâhil toplam fiyat olarak gösterilir; ücret yapısını toplam fiyatla kopyala: `references/reklam-ve-etkileyici.md` (fiyat bilgisi içeren reklamlar).
- **Yorumlar ve sıralama:** Yeni pazarları sahte yorumla tohumlama; sıralama ve "öne çıkan" sonuçların ölçütleri açıklanmalıdır: `references/reklam-ve-etkileyici.md` (sıralama ve tüketici yorumları bölümleri).
- **Platform kullanım koşulları:** Rakip pazaryerinin ilanlarını kazımak veya kullanıcılarına mesajlaşma üzerinden ulaşmak genelde koşullarla yasaktır; kişisel veri boyutu için `references/kvkk.md`.
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

| Taktik | Hangi skill'le |
|---|---|
| Her birinde gerçek arz verisi olan hizmet ve il başına programatik sayfalar | `pazarlama:programatik-seo` |
| En ince pazarlarda arz tarafı tavsiye primi | `pazarlama:tavsiye-programi` |
| İl başına açılış dizisi: önce arz, sonra yerel talep | `pazarlama:lansman` (henüz yayımlanmadıysa orijinal paketteki `launch`) |
| Boş arama sonuçlarında aday toplama veya bekleme listesi | `pazarlama:acilir-pencereler`, `pazarlama:donusum-optimizasyonu` |
| Alıcının ana riskini kaldıran bir garanti | `pazarlama:teklif-tasarimi` |
| Kazancı öne çıkaran arz toplama reklamları (kazanç iddiaları kanıtlanabilir olmalı) | `pazarlama:reklam-yonetimi`, `pazarlama:reklam-kreatifi` |
| Elde tutma ve ağızdan ağıza yayılma için arz tarafı topluluğu | `pazarlama:topluluk-pazarlama` (henüz yayımlanmadıysa orijinal paketteki `community-marketing`) |
| Hedefin bir pazaryerinde satıcı olarak nasıl öne çıktığını kendi mağazana uygulamak | `pazarlama:pazaryeri-listeleme` |

## Sorulacak ölçütler

- **Likidite:** eşleşme veya işlemle biten arama ya da talep payı.
- **İlk eşleşmeye kadar süre:** yeni bir alıcının yanıt veya rezervasyon için ne kadar beklediği.
- **Arz kullanımı:** bir dönemde işlem yapan listelenmiş arz payı.
- **Kesinti oranı:** platform gelirinin brüt işlem hacmine oranı.
- **Pazar başına brüt işlem hacmi (GMV):** il veya kategoriye göre.
- **Her tarafta tekrar oranı:** geri gelen alıcılar, aktif kalan satıcılar.
- **Arz ve talep edinme maliyeti:** her taraf için ayrı ölçülen edinme maliyeti.

## Türkiye notu

- **Nereye bakılır:** Pazaryerlerinin satıcı ve iş ortağı sayfaları, satıcı forumları ve grupları, Şikayetvar'da hem alıcı hem satıcı şikâyetleri, Ekşi Sözlük başlıkları, uygulama mağazası sıraları (`--country tr`), Ticaret Sicili Gazetesi ve yatırım haberleri (`pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md`).
- **Türkiye'deki pazaryeri türleri:** Ürün pazaryerleri (ör. Trendyol, Hepsiburada, n11, Amazon.com.tr, Çiçeksepeti, Pazarama), hizmet ve serbest çalışma pazaryerleri (ör. Armut, Bionluk), ilan siteleri (ör. sahibinden.com), yemek ve market teslimat platformları. Bu adlar yalnız "nereye bakılır" örneğidir; büyüme hikâyeleri hakkında doğrulanmamış iddia yazma.
- **Satıcı tarafı ekonomisi:** Komisyon, kargo ve hizmet bedeli, kampanyaya katılım şartları ve hakediş vadeleri arz tarafının memnuniyetini belirler; bunların değişim tarihleri güçlü hamle sinyalidir. Satıcı tarafının marj hesabının nasıl yapılacağı için `pazarlama:pazaryeri-listeleme`.
- **Dönemler:** Efsane Cuma / Black Friday, 11.11, yılbaşı ve pazaryerlerinin kendi kampanya haftaları talep eğrisini oynatır (bkz. [../zaman-cizelgesi-analizi.md](../zaman-cizelgesi-analizi.md)).
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD ve AB kuralları (çalışan sınıflandırması, kısa dönem kiralama izinleri, gizli ücret kuralı ve toplam fiyat, sahte yorum kuralı, AB Dijital Hizmetler Yasası) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/marketplaces.md) (İngilizce) ve o ülkedeki bir hukukçu.
