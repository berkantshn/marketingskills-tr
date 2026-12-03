# İstem Portföyü Tasarımı

Hangi istemleri (prompt) izlediğin, yapay zekâ görünürlük rakamlarının ne anlama geldiğini belirler. Sözlük sorularıyla doldurulmuş bir portföy, her kısa listeyi kaybederken görünürlüğünü sağlıklı gösterir. Bu dosya istemleri nasıl seçeceğini, gruplayacağını, sürümleyeceğini ve ne sıklıkla çalıştıracağını anlatır; tek istemlerin kaçırdığı çok turlu satın alma sohbetleri dâhil.

Türkçe istemlerin yazımı SKILL.md'deki "Türkçe soru kalıpları" bölümüyle ve `pazarlama:seo-denetimi` → `references/turkce-seo.md` (karaktersiz aramalar) ile uyumludur.

## Ölçüm sorusuyla başla

Tek bir istem seçmeden önce rakamların hangi kararı yönlendireceğini yaz. "Türkiye'deki orta ölçekli e-ticaret işletmelerinin [kategori] kısa listesinde miyiz?" sorusu, "Dokümanları yeniden yazmamız ChatGPT'nin API istek sınırlarımızı anlatışını düzeltti mi?" sorusundan farklı bir portföy ister.

## Gerçek talepten kur

Alıcıların gerçekten yazdığı kelimeleri kullan. Tercih sırasıyla:

1. Alıcıların doğrudan söylediği istemler ("Bizi nereden duydunuz?" alanının ardından "Yapay zekâya ne sordunuz?" sorusu, satış görüşmesi notları, WhatsApp ve canlı destek konuşmaları)
2. Varsa bir takip aracının istem talebi verisi
3. Müşteri araştırması, destek talepleri, Şikayetvar başlıkları, Ekşi Sözlük ve forum başlıkları, pazaryeri soru-cevapları, satış itirazları
4. Search Console'daki arama terimlerin, bir asistana sorulacak biçimde yeniden yazılmış hâlde

Anahtar kelime listesini mekanik olarak soruya çevirme. "ön muhasebe programı küçük işletme" ile "3 kişilik bir tasarım ajansıyız, faturaları hep Excel'de tutuyoruz, hangi ön muhasebe programına geçelim?" farklı kaynaklar getirir. İngilizce istem listesini kelime kelime çevirme de; kategori adları ve karar ölçütleri farklıdır (ör. "invoicing software" değil "e-fatura programı").

## Niyet ailelerini kapsa

| Aile | Türkçe örnek biçim (karaktersiz varyantla) |
|---|---|
| Kategori keşfi | "[iş] için hangi programlar kullanılıyor?", "eticaret sitesi kurmak icin hangi altyapi" |
| Problem ve çözüm araştırması | "[problem] nasıl önlenir?", "sepeti terk eden müşteriler nasıl geri kazanılır" |
| Karşılaştırma ve alternatifler | "[sen] mi [rakip] mi?", "[rakip] yerine ne kullanılır", "[rakip] alternatifi" |
| Tavsiye ve "en iyisi" | "[segment veya koşul] için en iyi [kategori] hangisi?", "kucuk isletme icin en iyi e fatura programi" |
| Güven, risk ve doğrulama | "[sen] güvenilir mi?", "[sen] şikayet", "[sen] KVKK'ya uygun mu?", "[sen] dolandırıcı mı" |
| Fiyat, stok, uyumluluk, sınırlar | "[sen] fiyat", "[sen] ne kadar", "[sen] taksit var mı", "[sen] Trendyol entegrasyonu var mı", "[sen] iyzico ile calisiyor mu" |
| Kurulum ve sorun giderme | "[sen] [altyapı] ile nasıl kurulur?", "[sen] faturası neden kesilmiyor" |
| Yerel, alışveriş veya düzenlemeye tabi | Yalnız işletmeye uyuyorsa: "Kadıköy'de açık eczane", "Ankara'da aynı gün teslim çiçek", "e-Arşiv fatura zorunlu mu" |

Aileleri iş değerine göre ağırlıklandır. Bir tanım sorusundaki kaynak gösterilme nadiren bir şey satar; SKILL.md'deki denetim adımındaki gelir süzgecine bak.

**Rakip adı iç izlemede serbesttir.** İstem portföyü yayımlanmaz; "[sen] mi [rakip] mi", "[rakip] alternatifi" gibi istemler rakip adlarıyla kurulur, çalıştırılır ve raporlanır. Kısıt yayımlanan içerikle ilgilidir: bu istemlerde kaybettiğin bir konuyu düzeltirken Türkiye'deki kitleye yayımlanan içerikte rakip adı geçmez; düzeltme kategori rehberi, kendi fiyat ve özellik sayfaların ve üçüncü taraf kaynaklarla yapılır ([turkiye-karsilastirma-stratejisi.md](turkiye-karsilastirma-stratejisi.md)).

**Türkçe varyant kuralları** (gerçek kullanımdan):
- **Karaktersiz yazım:** Her önemli çekirdek istemin bir karaktersiz varyantını ekle ("güvenilir mi" → "guvenilir mi", "şikayet" → "sikayet"). Sayfaya karaktersiz yazım koyma; bu yalnız istem testi içindir.
- **Ekli biçimler aynı niyettir:** "kargo takip", "kargom nerede", "kargomu takip etmek istiyorum" tek bir çekirdek istemdir. Hepsini ayrı ayrı izleme; ifade duyarlılığını ölçmek istiyorsan varyant olarak ekle.
- **Konuşma dili ve koşullar:** Sohbette insanlar bütçe, şehir, ölçek ve kısıt ekler: "aylık 1.000 TL altı", "tek kişilik dükkan", "İzmir'de". Bunları birkaç istem varyantına koy (tutarları tarihli tut; enflasyonla eskir).
- **Sen/siz:** Kullanıcılar asistana çoğunlukla "sen" diye yazar ("hangisini önerirsin?"); istemleri de öyle yaz.
- **Yerleşik İngilizce terimler:** Türk pazarlamacının ve geliştiricinin İngilizce kullandığı terimleri ("CRM", "churn", "landing page") Türkçeleştirme; o kitle öyle soruyor.

## Üç grup

| Grup | Amaç | Kurallar |
|---|---|---|
| **Kararlı çekirdek** | Eğilim ölçümü | Nadiren ve yalnız sürümleme yoluyla değişir. Raporladığın küme budur. |
| **Keşif** | Yeni talep, yeni segmentler, yeni rakipler | Serbestçe döner. Değerli olduğunu kanıtlayan istemleri çekirdeğe taşı. |
| **Teşhis kontrolleri** | Ölçümün kayıp kaymadığını söyleyen, sonucu bilinen istemler | Her zaman görünmen gereken (marka adın) ve asla görünmemen gereken (ilgisiz bir kategori) istemleri ekle. Bunlar oynarsa değişen araç veya motordur; senin çalışmanla ilgisi yoktur. |

Motorları, pazarları, dilleri ve personaları ayrı yapılandırmalar olarak tut. Türkiye'den Türkçe bir ChatGPT çalıştırması ile Almanya'dan Türkçe bir Gemini çalıştırması iki farklı ölçümdür; Türkçe ve İngilizce istemler de öyle. Bkz. [cok-dilli-ve-alisveris.md](cok-dilli-ve-alisveris.md).

İfade varyantlarını yalnız ifade duyarlılığını ölçmen gerekiyorsa ekle. Aksi hâlde aynı niyetin varyantlarını tek bir çekirdek istemde topla. İstisna: karaktersiz varyantı çekirdeğin en önemli birkaç isteminde sürekli tut, çünkü Türkçede yaygındır ve farklı kaynak getirebilir.

## Ne sıklıkla çalıştırılır

Portföyün büyüklüğüne göre iki düzen:

- **Geniş portföy (yüzlerce istem):** Günde bir kez genellikle yeterlidir. Orijinal paketin aktardığına göre Profound'un yedi platformda iki hafta boyunca 753 istemi karşılaştırdığı çalışmada, günde bir kezlik görünürlük tahminleri her istemi günde on kez çalıştırmaya göre yaklaşık iki yüzde puanı içinde kaldı (Profound, Temmuz 2026). Ek çalıştırmalar görünürlükten çok kaynak gösterilme payına yardım etti ve günden güne platform kaymasını gideremedi. Portföyün bileşimi sıklıktan daha önemliydi.
- **Küçük küme (kendin yaptığın bir denetimin 10-20 istemi), kısa deneyler veya kaynak payı hassasiyeti:** Her istemi birkaç kez (platform başına 3-5) çalıştır ve oranı örnek büyüklüğüyle raporla; SKILL.md'deki izleme bölümünün anlattığı gibi. Az istemle, istem başına tek çalıştırma çoğunlukla gürültüdür.

Profound yapay zekâ görünürlük takibi satıyor; bu rakamları tek bir düzenekten gelen satıcı araştırması say. Diğer takip araçları arasında Ahrefs Brand Radar, Semrush, Peec AI, Otterly ve ZipTie var; rakamlarını karşılaştırmadan önce her birinin neyi örneklediğine ve Türkçe istemleri ve Türkiye konumunu destekleyip desteklemediğine bak.

## Portföyü sürümle

- Portföye bir sürüm numarası ver ve her eklemeyi, çıkarmayı ve ağırlık değişikliğini tarih ve gerekçeyle kaydet.
- Belirgin biçimde farklı portföyler kullanmış iki dönemi asla karşılaştırma. İki dönemin ortak istemleri üzerinden yeniden hesapla.
- Bir deney sürerken çekirdeği dondur.

## Sonuçları konuya göre oku, yeni üretmeden önce düzelt

Portföyü istem istem değil, satın alma konusuna göre puanla. "En iyi e-fatura programı", "e-arşiv fatura kesen program" ve "küçük işletme için fatura programı" tek bir konudur. Her konu için, o konunun istemleri ve çalıştırmaları boyunca senin ve her rakibin kaç kez göründüğünü say: bir rakip 25 çalıştırmanın 18'inde, sen 4'ünde görünüyorsan başlanacak yer orasıdır; ikinizin de bir kez göründüğü tek bir istem değil.

Kaybettiğin konular için:

1. **Rakipler kazandığında motorun gösterdiği kaynakları aç.** Sayfayı, alan adını, sayfa türünü ve hangi rakibi andığını kaydet. 20-30 istemden sonra aynı sayfalar ve alan adları tekrar eder (Türkçe istemlerde çoğu zaman pazaryeri listeleri, Şikayetvar, haber siteleri ve karşılaştırma blogları).
2. **Kazanması gereken bir sayfan zaten var mı kontrol et.** Varsa, yenisini yazmadan önce neden çıkmadığını bul (yanlış niyet, eskimiş, cevap gömülü, kazanan sayfadaki kanıt veya karşılaştırma eksik). Aynı konuda iki zayıf sayfa, düzeltilmiş tek sayfadan kötüdür.
3. **Bir şeyi yeniden yazmadan önce teknik katmanı ele** (dizine alma, tarayıcı erişimi, iç bağlantılar; bkz. [ajan-hazirligi.md](ajan-hazirligi.md)).
4. **Düzeltmeye karar ver:** yeni bir sayfa, daha iyi bir mevcut sayfa, güncellenmiş bilgiler veya üçüncü taraf kaynaklar (yer almadığın karşılaştırma sayfaları ve tartışmalar; kazanılmış yer serbest, ücretli yerleşim "Reklam" ibaresi ister). Kazanan sayfa rakip adlı bir karşılaştırmaysa Türkiye'deki kitle için kendi karşılığın anonim karşılaştırma veya kategori rehberidir.
5. **Değişiklikler tarandıktan sonra aynı portföyü yeniden çalıştır**, aynı istemler ve motorlarla; konu bazında karşılaştır.

*Konu açığı yöntemi, orijinal paketin aktardığına göre Jam'in yapay zekâ araması denetiminden (Ekim 2026) uyarlandı.*

## Çok turlu satın alma yolculukları

Alıcılar tek istemde durmaz. Orijinal paketin aktardığına göre ChatGPT'de ticari sohbetlerin tek turda bitme olasılığı bilgi amaçlı sohbetlerden düşüktü ve ticari niyet bir yılda örneklenen sohbetlerin %13,9'undan %19,2'sine çıktı (Profound, Ağustos 2026; örneklenmiş ve modellenmiş tahminler). Profound'un daha önceki araştırması web kaynaklarının bir araştırma sohbetinin ilk turlarında yoğunlaştığını buldu (Profound, 2025'in son çeyreği verisi). Yani açılış istemi hangi kaynakların çekileceğini, sonraki turlar ise kısa listede kimin kalacağını belirler.

Yolculuğu aşamalara göre çıkar, sonra her biri için bir açılış istemi ve iki-üç gerçekçi devam sorusu yaz:

| Aşama | Tipik devam sorusu |
|---|---|
| İhtiyacı tanımlama | "Bir [kategori] seçerken nelere bakmalıyım?" |
| Kısa liste kurma | "Bunlardan hangileri [kısıt] için uygun?" (ör. "e-fatura entegrasyonu olanlar") |
| Karşılaştırma | "[A] ile [B] [ölçüt] açısından nasıl farklı?" |
| Doğrulama | "[A] kullananlar en çok neden şikayet ediyor?" |
| Riski giderme | "[Mevcut araç]'tan verilerimi kaybetmeden geçebilir miyim?" |
| Seçim | "Bizim gibi bir ekip için hangisini seçerdin?" |

**Örnek yolculuk (kurgusal, mobil uygulama):** Açılış: "çocuğum için ingilizce öğrenme uygulaması önerir misin, 7 yaşında". Devam: "hangisinin reklamı yok?" → "aylık ücreti en uygun hangisi, yıllık alınca indirim var mı?" → "çocuk verileri konusunda güvenilir mi?" → "sen olsan hangisini seçerdin?"

Sohbeti tek oturumda yürüt ve her turda anılıp anılmadığını, tavsiye edilip edilmediğini, kaynak gösterilip gösterilmediğini veya listeden düşüp düşmediğini, ayrıca anılmanın çevresindeki çerçeveyi kaydet. Kısa listeden düştüğün tur, düzeltilecek içerik veya kanıt açığıdır. Anılmayı, kısa listede yer almayı, çerçeveyi ve kaynak gösterilmeleri ayrı ayrı izle; bkz. [kaynak-ve-tavsiye.md](kaynak-ve-tavsiye.md) içindeki görünürlük merdiveni.

Önce yapay zekâ satın alma sohbetlerinin kategori için önemli olup olmadığına karar ver. Orijinal pakete göre Profound aynı çalışmada ticari niyet payının sektörler arasında yaklaşık on kat değiştiğini buldu. Bu çalışmalar İngilizce ağırlıklıdır; Türkçe sohbetlerde ticari niyet payı için doğrulanmış veri yok.

---

*Yöntem kökeni (orijinal paketin aktardığına göre): grup tasarımı, sıklık düzenleri ve yolculuk haritası, Profound'un MIT lisanslı ai-prompt-portfolio-builder ve commercial-ai-journey-mapper skill'lerinden ve dayandıkları çalışmalardan (Temmuz ve Ağustos 2026) atıfla uyarlanmıştır (yeniden ifade edilip düzenlenerek).*
