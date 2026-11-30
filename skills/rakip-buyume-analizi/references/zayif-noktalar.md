# Zayıf Oldukları Yer

İşe yarayanı kopyalamak analizin yarısıdır. Öteki yarısı hedefin nerede kaybettiğini bulmaktır: müşterilerinin neden şikâyet ettiği, neyi yapmayı bıraktığı ve hangi alıcıları görmezden geldiği. Bu boşluklar, kullanıcının hedefi harcamada geçmeden kazanabileceği yerlerdir.

## İçindekiler
- Zayıflık kaynakları
- Şikâyetleri kazmak
- Örüntüyü okumak
- Zayıf noktaları taktiklere çevirmek
- Zayıf noktaları kullanma kuralları

---

## Zayıflık kaynakları

| Zayıflık | Nerede bulunur | Komut veya araç |
|---|---|---|
| **Müşterilerin nefret ettiği** | 1-2 yıldızlı uygulama mağazası yorumları (Türkiye vitrini) | `teardown.mjs reviews "<uygulama>" --domain <alan-adı> --country tr` |
| | Pazaryeri ürün ve mağaza yorumları, Google Play, Google Haritalar; global B2B'de G2, Capterra, Trustpilot | Kullanım koşullarına uyarak `date,rating,title,text` biçiminde dışa aktar, sonra `reviews --from dosya.csv` |
| | Şikayetvar marka sayfası | Puan yoktur, `reviews --from` kullanılamaz: şikâyetleri tarih ve konuya göre tabloya dök, sayımı kodla yap |
| | Ekşi Sözlük, forumlar, Reddit Türkçe toplulukları; global için Reddit ve Hacker News | `site:eksisozluk.com "<şirket>"`, `site:reddit.com "<şirket>" (pahalı OR yavaş OR geçtim OR alternatif)`; okuma kuralları `pazarlama:musteri-arastirmasi` → `references/kaynak-rehberleri.md` |
| | Düzenlenmiş sektörler | ABD'de `cfpb` (yalnız ABD şirketleri); Türkiye'de Şikayetvar ve kurumların kamuya açıkladığı kararlar, ancak kaynağı resmî ise ve tarihiyle |
| **Neden ayrılıyorlar** | "X'ten Y'ye geçtim" ve "X alternatifi" gönderileri, taşıma rehberleri, rakiplerin veri aktarma araçları | `"<şirket> alternatifi"`, `"<şirket> yerine"`, `"<şirket>'den geçtim"`, `"<şirket> iptal"` aramaları; Türkçe karaktersiz yazımları da ara |
| **Desteğin koptuğu yer** | 3. aşama: bir destek sorusuna cevap süresi, sohbet botunun çıkmaz sokakları, iptal akışının süresi; Şikayetvar'da markanın cevap verip vermediği | İçeriden bakma, onayla |
| **Fiyat acısı** | `history` ile zamlar (TL fiyatlarda arşivi elle aç), yorumlarda fiyat şikâyetleri, kaldırılan paketler | `teardown.mjs history <adres>/fiyatlar` |
| **Bıraktıkları aramalar** | Küçülen veya kaybolan sayfa aileleri, sıralaması düşen anahtar kelimeler | `sitemap-growth`; SEO aracında alan adının kaybettiği anahtar kelimeler (konum Türkiye) |
| **Çekildikleri veya görmezden geldikleri pazarlar** | Site haritasından çıkan diller, ilanı veya sayfası olmayan ülkeler ya da şehirler, açılış sayfası olmayan segmentler, kapattıkları pazaryeri mağazaları | `site`, `sitemap-growth`, `jobs` |
| **Yavaşlayan ürün** | Sıklığı düşen sürüm notları, payı küçülen mühendislik işe alımı | Aya göre sürüm notları; işleve göre ilanlar, arşivlenmiş kariyer sayfasıyla karşılaştırmalı |
| **Zayıf yapay zekâ cevapları** | Hiç anılmadıkları, kullanıcıdan sonra anıldıkları veya yanlış anlatıldıkları sorular | 2. aşamadaki istem izleme aracı |
| **Mutsuz iş ortakları** | Düşük puanlı entegrasyon listeleri, listeyi kaldıran iş ortakları | Entegrasyon pazaryerleri (Zapier, Shopify, Slack, HubSpot, Salesforce; Türkiye'de e-ticaret altyapılarının entegrasyon sayfaları) |

## Şikâyetleri kazmak

1. En az iki kaynaktan, en yeniden başlayarak yorum çek ve her birinin kapsadığı tarih aralığını not et.
2. Puanlı her kaynakta `reviews` çalıştır. `by_month` düşük puanlı yorum payının artıp artmadığını gösterir. `complaint_terms` 1-2 yıldızlı yorumlarda 4-5 yıldızlılardan daha sık geçen kelimeleri listeler, ama Türkçe metinde güvenilmez (Türkçe harfler kelimeleri böler, durdurma listesi İngilizce); Türkçe yorumlarda bu alanı kullanma.
3. `recent_low` yorumlarını ve Şikayetvar şikâyetlerini baştan sona oku. Kendi kelimelerinle temalara ayır: fiyat, eksik özellik, güncelleme sonrası hatalar, destek, faturalama, kargo ve teslimat, iade ve iptal, ilk kullanım, performans.
4. Her tema için sayıyı, düşük puanlı yorumlar içindeki payını, ilk göründüğü ayı ve bağlantılı iki kısa alıntıyı kaydet (yazanın adı veya kullanıcı adı olmadan).
5. Şikâyetlerdeki bir artışın tarihli bir hamleyle (`history`'den bir fiyat değişikliği, `hero`'dan bir yeniden tasarım, sürüm notlarında büyük bir sürüm, bir kargo firması değişikliği) örtüşüp örtüşmediğine bak. Sıçramayı `hamleler.csv`'ye `kind: review-spike` olarak ekle.

Bir temanın sayılması için birden fazla aydan en az beş düşük puanlı yorum veya şikâyet gerekir. Tek bir gürültülü başlık bir anekdottur.

## Örüntüyü okumak

- **Yakın tarihli bir değişikliğe yönelik şikâyetler** (yeniden tasarım, zam, kaldırılan ücretsiz plan) en kullanışlı olanlardır: memnun olmayan müşteriler hâlâ ayrılıp ayrılmamaya karar veriyor.
- **Hiç değişmeyen şikâyetler** (üç yıldır yavaş destek) yapısaldır. Hedef bunları düzeltmemeye karar vermiştir; bu da onları kalıcı bir açı yapar.
- **Büyümeyle gelen şikâyetler** (kesintiler, destek bekleme süreleri, kampanya dönemlerinde geciken kargo) hedefin kazandığını gösterebilir. Zayıflık demeden önce trafik eğrisinin yanında oku.
- **Düşük puanlı yorumlardaki övgü** ("ürünü seviyorum ama fiyat iki katına çıktı") neye saldırılmayacağını gösterir.
- **Kimin şikâyet ettiği** kaç kişinin ettiğinden önemlidir: kullanıcının hizmet verdiği segmentten gelen şikâyetler diğerlerinden ağır basar.
- **Şikayetvar'ın doğası:** yalnız şikâyet toplar; müşterisi çok olan markanın şikâyeti de çoktur. Şikâyet sayısını rakipler arası kalite sıralaması gibi sunma.

## Zayıf noktaları taktiklere çevirmek

| Zayıf nokta | Taktik | Skill |
|---|---|---|
| Kullanıcının çözdüğü bir şikâyet teması | Şikâyet eden segment için belirli farkı anlatan "X alternatifi" sayfası | `pazarlama:karsilastirma-sayfalari` |
| Zam sonrası fiyat acısı | Onların paket düzeyine bir geçiş teklifi veya taşıma desteği | `pazarlama:teklif-tasarimi`, `pazarlama:fiyatlandirma` |
| Eksik bir özellik yüzünden ayrılan müşteriler | O özellikle açılan konumlandırma | `pazarlama:urun-pazarlama`, `pazarlama:metin-yazarligi` |
| "[markaları] alternatifi" ve "[markaları] [sorun]" aramaları | Bu sorgularda arama reklamları ve karşılaştırma sayfaları, marka kurallarına uyarak | `pazarlama:reklam-yonetimi`, `pazarlama:karsilastirma-sayfalari` |
| Destek veya ilk kullanım şikâyetleri | Hunide ilk kullanım ve destek vaatleri, ardından yorumlarda kanıtı | `pazarlama:ilk-kullanim`, `pazarlama:donusum-optimizasyonu` |
| Kargo, iade veya pazaryeri mağaza şikâyetleri | Kargo süresi ve iade kolaylığını öne çıkaran ürün kartı ve mağaza düzeni | `pazarlama:pazaryeri-listeleme` |
| Bıraktıkları arama aileleri | Arama talebi hâlâ varsa bıraktıkları sayfa ailesini kur | `pazarlama:programatik-seo`, `pazarlama:icerik-stratejisi` |
| Çekildikleri pazarlar | O pazar veya şehir için yerelleştirilmiş sayfalar veya kampanyalar | `pazarlama:site-mimarisi`, `pazarlama:lansman` (henüz yayımlanmadıysa orijinal paketteki `launch`) |
| Onlar hakkında zayıf veya yanlış yapay zekâ cevapları | O sorulara kullanıcının kanıtıyla cevap veren içerik | `pazarlama:yapay-zeka-seo` |
| Hedefin cevaplayamadığı satış itirazları | Kullanıcının satış ekibi için bir rakip kartı (battle card) | `pazarlama:satis-destegi` (henüz yayımlanmadıysa orijinal paketteki `sales-enablement`) |
| Yorumlarından müşteri sesi | Şikâyet edenlerin kendi kelimelerini kullanan görüşme ve anket soruları | `pazarlama:musteri-arastirmasi` |

## Zayıf noktaları kullanma kuralları

- **Şirkete değil boşluğa saldır.** Kullanıcının neyi daha iyi yaptığını kanıtıyla yaz. Onların müşterilerinin şikâyetlerini kullanıcının kendi bulgusuymuş gibi yayımlama; tüketici yorumlarının reklamda kullanımı kuralları `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`.
- **Her karşılaştırmalı iddia doğru, güncel ve kanıtlanabilir olmalı.** Türkiye'de karşılaştırmalı reklam ancak sıkı koşullarla yapılabilir: rakibin adına, markasına, logosuna, ticaret unvanına, işletme adına ve diğer ayırt edici unsurlarına yer verilmez (kendi sitendeki tanıtım sayfaları dâhil) ve iddiaların bağımsız kaynaklarla kanıtlanması beklenir. Ayrıntı ve kaynak: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`. Her iddiayı tarihle ve kaynağıyla sakla; rakip adı geçen içerik yalnız yurt dışı pazarlar içindir ve orada da o ülkenin hukukçusuna danışılır. Hukuki tavsiye değildir.
- **Markalar:** rakibin marka adına arama reklamı vermek, o marka e-ticaret alan adının ana unsuruysa yasak olabilir: `pazarlama:pazarlama-mevzuati` → `references/pazaryeri-ve-vergi.md`. Her reklam platformunun marka politikasına da ayrıca bak.
- **Kişisel veri yok:** yorumları yazanın adı veya kullanıcı adı olmadan alıntıla, bir şikâyete dayanarak yorumu yazanla asla iletişime geçme (bkz. `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`).
- **İftira yok:** şikâyet temalarını "şu tarih aralığında en sık şikâyet konusu şu" diye ölçülü yaz; "dolandırıcı", "batıyor" gibi hükümler kurma.
- **Yayımlamadan önce yeniden kontrol et.** Geçen yılın bir zayıflığı düzeltilmiş olabilir. Bir sayfa veya reklam yayına girmeden önce `reviews`'ı yeniden çalıştır, Şikayetvar'a ve fiyata yeniden bak.
