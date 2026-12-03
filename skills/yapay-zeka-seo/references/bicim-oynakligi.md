# Biçim Oynaklığı: Yapay Zekâ Hangi İçerik Biçimlerini Kaynak Gösteriyor ve Bu Ne Kadar Hızlı Değişiyor

Kaynak *oynaklığı* (orijinal pakete göre Reddit'in bir gecede neredeyse silinmesi, Gemini'nin şirketlerin kendi sitelerini tercih etmesi) [ajan-hazirligi.md](ajan-hazirligi.md) dosyasında anlatılıyor. Bu dosya ikinci oynaklık eksenini anlatır: kaynak gösterilen *biçim*, yani yapay zekâ motorlarının hangi sayfa türlerini getirip kaynak gösterdiği ve Ağustos 2026'da yoğun istismar edilen biçimlerin geriletildiğine dair kanıt.

Yapay zekâ görünürlüğü için karşılaştırma sayfası, liste veya "en iyi X" içeriği önermeden önce bunu oku. Orijinal paketin aktardığına göre tavsiye ChatGPT 5.6 ile belirgin biçimde değişti. Aşağıdaki veriler İngilizce sorgulara dayanır; Türkçe sorgularda aynı kaymanın olup olmadığını kendi izleme verinle kontrol et. Türkiye'deki kitle için bu biçimler kendi sitende rakip adı geçmeden kurulur (anonim karşılaştırma, kategori seçim rehberi): [turkiye-karsilastirma-stratejisi.md](turkiye-karsilastirma-stratejisi.md).

## ChatGPT 5.6 biçim kayması (Ağustos 2026)

Orijinal paketin aktardığı veri: Peec AI (Tomek Rudzki'nin paylaşımı, Lily Ray aracılığıyla, Ağustos 2026), ChatGPT'nin 5.6 öncesi ve sonrası getirme davranışını karşılaştırıyor.

**Dağıtım sorguları:** ChatGPT'nin arka plan aramalarında payı en çok düşen ekler:

- "vs"
- "comparison"
- "top"
- "best"
- "reviews"

Aynı dönemde `site:` aramalarında ve **"official"** (resmî) gibi eklerde sıçrama.

**Sayfa türüne göre kaynak gösterilme:** ChatGPT kaynaklarının toplam içindeki payı:

| Sayfa türü | 5.6 öncesi | 5.6 sonrası | Değişim |
|---|---:|---:|---:|
| Listeler ("En iyi 10 X", "8 Y önerisi") | %15,77 | %7,80 | **-%50,5** |
| Karşılaştırma sayfaları ("X mi Y mi", alternatifler) | %9,08 | %6,17 | **-%32,1** |

Yorum (Lily Ray'in; dağıtım verisiyle de uyumlu): Bunlar şirketlerin önceki 18 ayda GEO için ölçekli ürettiği iki biçimdi ve ChatGPT getirmeyi bu spam'i azaltacak biçimde ayarladı. `site:` ve "resmî" sıçraması da aynı yönü gösteriyor: **birincil kaynaklara ve şirketlerin kendi alan adlarına doğru, toplayıcı biçimlerden uzağa**.

## Ne değişir, ne değişmez

**Bu "karşılaştırma sayfası yapmayı bırak" demek DEĞİL.** Karşılaştırma ve "en iyi" içeriği hâlâ:

- İnsan alıcıyı dönüştürür (asıl işi)
- Google AI Overviews'ta kaynak gösterilir (ChatGPT'nin getirmesini değil, temel sıralamayı izler)
- Aynı gerilemenin bildirilmediği Gemini ve Perplexity'yi besler
- Kendi sitende gerçek orta-huni sorularını cevaplar

**Şu anlama GELİR:**

1. **Ölçekli liste ve karşılaştırma üretimini "yapay zekâda kaynak gösteriliyor" diye gerekçelendirmeyi bırak.** En büyük yapay zekâ cevap yüzeyi olan ChatGPT'de bu gerekçe tek sürümde gücünün yarısını kaybetti.
2. **"Resmî" ve birincil kaynak kayması kendi sayfalarının lehine.** Ürün sayfaları, dokümantasyon, fiyat sayfaları, özgün araştırma (yalnız senin yayımlayabileceğin sayfalar) yükselen kaynak sınıfı. Bu, Gemini bulgusunu (orijinal pakete göre işletmelerin kendi siteleri kaynakların yaklaşık %60'ı) güçlendiriyor.
3. **Biçim stratejisi artık motora göre.** Biçim seçmeden önce kategorinde hangi motorların önemli olduğunu kontrol et:

| Biçim | ChatGPT (5.6 sonrası) | Google AIO | Gemini | Perplexity |
|---|---|---|---|---|
| Listeler / en iyiler | Geriletildi | Sıralamaya bağlı | Sorun bildirilmedi | Sorun bildirilmedi |
| Karşılaştırma / "mi" sayfaları | Geriletildi | Sıralamaya bağlı | Sorun bildirilmedi | Sorun bildirilmedi |
| Özgün araştırma ve veri | Güçlü | Güçlü | Güçlü | Güçlü |
| Ürün, dokümantasyon, fiyat (kendi, "resmî") | **Yükseliyor** | Güçlü | **Baskın** | Güçlü |
| Nasıl yapılır / rehberler | Sabit | Güçlü | Sorun bildirilmedi | Güçlü |

*(Tablo uyarısı: Gerileme yalnız ChatGPT'de ölçüldü. Gemini ve Perplexity için "sorun bildirilmedi", kararlılığın ölçüldüğü anlamına gelmez. Her motor kendi 5.6 benzeri kaymasını yapabilir.)*

4. **Yukarıdaki her rakamı tarihli bir fotoğraf say.** Kaynak oynaklığındaki ilke burada da geçerli: bunlar hareket eden bir sistemin Ağustos 2026 ölçümleri. Bütçe bağlamadan önce kendi izleme verinle doğrula.

**Türkiye için not:** Türkçe "en iyi X" sorularında çoğu zaman haber sitelerinin, teknoloji bloglarının ve pazaryerlerinin listeleri çıkar. Bu sayfaların Türkçe cevaplarda hâlâ kaynak gösterilip gösterilmediğini kendi istem testinde izle; İngilizce veriden Türkçe için sonuç çıkarma. Bu listeler bağımsız yayıncılarındır; onlarda kazanılmış yer almak serbesttir, ücretli veya komisyonlu yerleşim "Reklam" ibaresi ister. Kendi sitendeki karşılığın rakip adı geçmeyen kategori rehberi ve birincil bilgi sayfalarıdır; yukarıdaki "resmî" ve birincil kaynak kayması tam bu yolu destekler. E-ticarette karşılığı, ürün ve kategori sayfalarının (fiyat, stok, kargo, iade bilgisiyle) "resmî kaynak" olarak güçlendirilmesidir.

## LinkedIn bir kaynak yüzeyi olarak

Orijinal paketin aktardığına göre LinkedIn profesyonel sorgularda en çok kaynak gösterilen alan adlarından biri; ama yüzey karışımı 2026'da kaydı ve motora göre değişiyor: ChatGPT makalelerden akış gönderilerine geçti, Perplexity ve Copilot hâlâ makale ve şirket sayfalarını gösteriyor, Gemini LinkedIn'i neredeyse hiç göstermiyor. Bir gönderinin ilk kelimeleri hâlâ URL'sine dönüşüyor; hedef ifadeyi başa koy.

Düzeltme (orijinal pakete göre): LinkedIn'in rehberi makalelerin kaynak gösterilmelerin ~%60'ını, gönderilerin ~%40'ını aldığını söylemiyor; makale, bülten ve gönderilerin *toplamda* %60'ını oluşturduğunu söylüyor. Üçüncü taraf ayrımlar makaleleri genel olarak öne koyuyor (kabaca %60-70'e %25-35), ama artık ChatGPT'de değil.

Motor bazında ayrıntı, tarayıcı erişimi, `noindex` öz kontrolü ve gönderileri kaynak gösterilebilir yapan şeyler [linkedin-kaynak-gosterilme.md](linkedin-kaynak-gosterilme.md) dosyasında. Türkiye'de LinkedIn ağırlıkla B2B için önemlidir; tüketici markalarında önceliği kendi testine göre belirle.

## Kendin yap teşhisi: ChatGPT'nin gerçek dağıtım sorgularını çıkar

Nişinde ChatGPT'nin gerçekte ne aradığını görmek için araç gerekmez (orijinal pakete göre Ağustos 2026'da herkese açık dolaşan yöntem; ChatGPT'nin arayüzü değiştikçe adımlar değişebilir):

1. Kategorin için önemli bir soruyu ChatGPT'de (arama açık) çalıştır.
2. Tarayıcıda Geliştirici Araçları → Ağ (Network) sekmesini aç, sohbeti yenile (adresteki `/c/` sonrası kimlik).
3. Sohbet cevap yükünü bul ve içinde `queries` ara.
4. ChatGPT'nin arka planda yaptığı aramaları birebir görürsün.

**Ne için kullan:** Sorgu test listeni tahmin yerine *gerçek* dağıtım davranışından kurmak; kategorinin dağıtımlarının hâlâ "en iyi / karşılaştırma" eklerini mi kullandığını yoksa `site:` / "resmî" kalıplarına mı kaydığını görmek; içeriğinin kapsamadığı alt konuları bulmak. Türkçe istemlerde arka plan sorgularının Türkçe mi, İngilizce mi, karışık mı olduğuna da bak: İngilizce arka plan sorgusu, Türkçe kaynak açığının bir işareti olabilir.

**Sonra alan adlarından geriye doğru çalış.** Dağıtım, kategorin için üçüncü taraf kaynaklarda (Gartner, G2, Capterra; Türkiye'de Şikayetvar, pazaryerleri, haber siteleri) `site:` araması yapıyorsa o profiller öncelik listendir; çoğu zaman kendi sitende yeni sayfa açmaktan önce gelir (konumlandırma ve ortak söylem için [konumlandirma-ve-ortak-soylem.md](konumlandirma-ve-ortak-soylem.md)).

**Ne için kullanma:** Her dağıtım sorgusu için otomatik yazı üretip toplu yayımlamak. Bu, 5.6'nın gerilettiği ve Google'ın ölçekli içerik kötüye kullanımı politikasının adını koyduğu kalıbın ta kendisi. Teşhis kapsam planlaması içindir, içerik spam'i için değil.

## Ölçüm disiplini: Yapay zekâ cevapları belirlenimci değildir

Tek bir ChatGPT cevabı ölçüm değil anekdottur; aynı istem her çalıştırmada farklı kaynak döndürür. (Orijinal pakete göre bu istatistiksel disiplin çerçevesini Initial Commit'in AEO denetim skill'i, Josh Pigford, Ağustos 2026, yaygınlaştırdı; uygulama kendi başına geçerlidir.)

Denetler veya izlerken:

- **İstemleri anahtar kelime gibi izle.** "En iyi X'i arıyorum", "en iyi X hangisi" ve "bana en iyi X'i bul" çoğunlukla aynı markaları döndürür. Türkçede ekli ve karaktersiz varyantlar da buna dâhildir ("en iyi kosu ayakkabisi", "koşu ayakkabısı önerir misin"). Yazım varyantlarını niyet başına tek çekirdek isteme topla, bütçeyi tekrar çalıştırmalara harca.
- **Her soruyu motor başına 3-5 kez çalıştır**, her seferinde yeni oturumda.
- **Anılma ve kaynak gösterilme *oranını* izle** ("5 denemenin 3'ünde kaynak"); tek çalıştırmadan evet/hayır çıkarma.
- **Her rakamla birlikte örneklem büyüklüğünü raporla** ("%40 anılma oranı, n=5"); ileride ne kadar güveneceğini bilirsin.
- **Çalıştırmaları değil oranları zaman içinde karşılaştır.** 4/5'ten 3/5'e düşüş gürültüdür; bir ay boyunca süren 4/5'ten 0/5'e düşüş işarettir.
- *Neden* kaynak gösterilmediğini teşhis etmeden önce nedenleri bir denetimin yapması gerektiği gibi ayır: **teknik** (taranamıyor veya ayrıştırılamıyor; ajan hazırlığı için [ajan-hazirligi.md](ajan-hazirligi.md)), **anlama** (yapay zekâ seni yanlış veya belirsiz anlatıyor; [cevap-dogrulugu.md](cevap-dogrulugu.md)) veya **güven** (anlaşılıyor ama seçilmiyor; [kaynak-ve-tavsiye.md](kaynak-ve-tavsiye.md)).

---

*Kaynaklar (orijinal paketin aktardığına göre, hepsi etiketli ve tarihli): Peec AI'ın 5.6 öncesi/sonrası kaynak verisi, Tomek Rudzki ve Lily Ray aracılığıyla (Ağustos 2026); LinkedIn'in AEO rehberi rakamları, Chris Long aracılığıyla (Eylül 2026, platformun bildirdiği); dağıtım sorgusu çıkarma yöntemi, herkese açık dolaşan biçimiyle (Ağustos 2026); ölçüm disiplini çerçevesi, Initial Commit'in AEO denetim skill'i (Josh Pigford, Ağustos 2026). Hepsi oynak bir sistemin fotoğrafları; kendi izleme verinle doğrula.*
