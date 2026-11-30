# Yapay Zekâ Aramasının Etkisini Yönlendirme Tıklamasının Ötesinde Ölçmek

Yapay zekâ cevapları, hiçbir bağlantıya tıklamayan alıcıları da etkiler. Bir tavsiyeyi okurlar, birkaç gün sonra markanı arar veya adresini yazarlar. Yönlendirme raporları bunun çoğunu kaçırır; "yapay zekâ bize neredeyse hiç trafik göndermiyor" cümlesi çoğu zaman bir ölçüm açığıdır, etki başka kanallarda durur.

Orijinal paketin aktardığına göre Profound, iki milyondan fazla yapay zekâ sohbetini sonraki tarama davranışıyla eşleştirdi (Profound, Temmuz 2026; gözlemsel, yalnız ABD, satın almayı değil site ziyaretini ölçtü). Aşağıdaki kurulumu iki bulgu şekillendirir:

- Bir yapay zekâ asistanı bir markayı tanıttıktan sonraki ziyaretlerin yalnız **%42'si** ilk 24 saatte geldi. Aynı oturumla sınırlı bir pencere etkinin çoğunu kaçırır.
- Bu ziyaretlerin **%97'sinden fazlası**, ChatGPT bağlantılarını tıklamayı kolaylaştırdıktan sonra bile hiçbir yapay zekâ yönlendirme parametresi taşımadı.

SimilarWeb'in yolculuk verisi de aynı yönü gösteriyor: tavsiye sonrası ziyaretlerin yaklaşık %9'u görünür yapay zekâ yönlendirmesi olarak geldi ([kaynak-ve-tavsiye.md](kaynak-ve-tavsiye.md)). Profound yapay zekâ görünürlük takibi satıyor; rakamlarını satıcı araştırması say ve iki çalışmanın artışını da tek bir marka için tahmin olarak sunma. İkisi de ABD verisidir; Türkiye için doğrulanmış oran yok.

## Dört katman

Her katmanı ayrı raporla. Artan görünürlük, artan geliri kanıtlamaz.

| Katman | Neyi yakalar | Nereden gelir |
|---|---|---|
| **Görünürlük** | Anılmalar, tavsiyeler, öne çıkma, çerçeve, kaynak gösterilmeler | İstem takibi (istem portföyü için [istem-portfoyu.md](istem-portfoyu.md)) |
| **Anlık davranış** | Yapay zekâ yönlendirmeli oturumlar, giriş sayfaları, etkileşimli oturumlar | Analitik; yapay zekâ yönlendirenleri tek kanalda toplanmış (`pazarlama:analitik`) |
| **Gecikmeli davranış** | Marka araması, doğrudan ziyaret, geri dönen ziyaret, oturumlar arası dönüşüm | Search Console'da marka sorguları, analitik, CRM |
| **İş sonucu** | Kayıt, potansiyel müşteri (lead), nitelikli satış fırsatı, sipariş, gelir, elde tutma | CRM, sipariş ve fatura sistemi, uygulama mağazası panelleri |

## Kurulum

1. **Kararı adlandır.** "AEO içeriğine bütçe ayırmaya devam etmeli miyiz?" sorusu, "Fiyat sayfasını düzeltmek bir şey değiştirdi mi?" sorusundan farklı bir tasarım ister.
2. **Görünürlüğü tanımla:** motor, istem grubu, pazar, dil ve tarihe göre; böylece neyin ne zaman değiştiğini bilirsin.
3. **Yönlendirme yakalamasını düzelt.** Bilinen yapay zekâ yönlendirenlerini (chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com, claude.ai vb.) tek kanalda topla. GA4'ün varsayılan kanal grubunda artık bir "AI Assistant" kanalı var; özel kanal grubu kullanıyorsan aynı mantığı oraya ekle (`pazarlama:analitik`). Giriş sayfasını, yönlendireni ve sorgu parametrelerini koru. Eksik sayacağını bil. Çerez onayı vermeyen ziyaretçiler analitikte hiç görünmeyebilir; bu da ayrı bir eksik sayım kaynağıdır.
4. **Gecikmeli pencereler ekle.** Bilinen bir görünürlük değişikliğinden sonraki 1 saat, 24 saat ve 7 günlük pencerelerde marka aramasını ve görünür sayfalara doğrudan ziyaretleri ölç. Search Console'da marka sorgularını hem Türkçe karakterli hem karaktersiz yazımıyla filtrele (ör. "şekerci" ve "sekerci").
5. **İnsanlara sor.** "Bizi nereden duydunuz?" alanına "ChatGPT / yapay zekâ asistanı" seçeneği ve "Ne sormuştunuz?" ek sorusu, ayrıca etiketlenmiş satış görüşmesi ve WhatsApp yazışma notları analitiğin göremediği yolculukları yakalar. Mobil uygulamada aynı soruyu ilk açılış veya kayıt adımında sorabilirsin.
6. **Sonuçlara bağla:** CRM'de, aynı dönüşümü katmanlar arasında iki kez saymadan. E-ticarette satın almayı ödeme onayından sonra say (`pazarlama:donusum-takibi`).

## Değerlendirme tasarımları

Karşılayabildiğin en güçlü tasarımı seç ve hangisini kullandığını söyle.

| Tasarım | Ne zaman | Güven |
|---|---|---|
| **Kontrol grubu (holdout)** | Benzer sayfaları, ürünleri veya pazarları dokunmadan bırakabiliyorsan | En yüksek |
| **Eşleştirilmiş karşılaştırma** | Benzer sayfa veya pazarlar var ama rastgele atama yapamıyorsan | Orta |
| **Kesintili zaman serisi** | Tek ve net bir müdahale tarihi ve uzun, kararlı bir öncesi varsa | Orta |
| **Sabit grupta öncesi/sonrası** | Daha iyisi mümkün değilse | Düşük; karıştırıcı etkenler kolayca bastırır |
| **Görünürlük paneli veya artımsallık çalışması** | Bir satıcı paneline bütçe varsa | Panelin yöntemine göre değişir |

Sonuçları okumadan önce karıştırıcı etkenleri listele: kampanyalar, lansmanlar, basın, mevsimsellik (Türkiye'de bayramlar, Efsane Cuma, 11.11, okul dönemi), fiyat değişiklikleri, kur ve enflasyon etkisi, model veya getirme güncellemeleri.

## Raporlama dili

Elindekinin üç şeyden hangisi olduğunu söyle: **gözlem** ("değişiklikten sonra marka araması %18 arttı"), **ilişki** ("yapay zekâda daha çok anılan sayfalar daha çok doğrudan ziyaret aldı") veya **nedensel sonuç** ("kontrol sayfaları kıpırdamadı, müdahale edilen sayfalar arttı"). AEO raporlarının çoğu yalnız ilk ikisini destekler; bunu açıkça yaz.

Panel ve beyana dayalı veride kişisel verileri koru: küçük grupları birleştirerek raporla, onay ve saklama kurallarına uy. KVKK aydınlatma ve açık rıza kuralları için `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` (hukuki tavsiye değildir). Farklı kanalların payını uzlaştırmak için `pazarlama:atif-modeli` (henüz yayımlanmadıysa orijinal paketteki `attribution`).

---

*Kaynak: Dört katman modeli, atıf pencereleri ve değerlendirme tasarımları, Profound'un MIT lisanslı ai-search-attribution-planner skill'inden ve "AI mention effect" çalışmasından (Temmuz 2026) uyarlanmıştır (yeniden ifade edilip düzenlenerek, atıfla).*
