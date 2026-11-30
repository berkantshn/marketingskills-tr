# Fiyat Modelleri

Ücretlendirmeyi *nasıl* yapılandıracağının sekiz temel yolu. Bu, değer ölçütünden (hangi birim üzerinden ücret aldığın) ve paket yapısından (nasıl paketlediğin) ayrı bir karardır. Gerçek ürünlerin çoğu bunlardan iki veya daha fazlasını **birleştirir**.

## İçindekiler
- 8 fiyat modeli
- Modelleri birleştirmek
- Değer/fiyat oranı
- Düşük fiyat ve elde tutma

---

## 8 fiyat modeli

| Model | Nasıl işler | En uygun olduğu durum | Örnek |
|-------|-------------|-----------------------|-------|
| **Sabit fiyat** | Tek fiyat, tek ürün, herkes aynı tutarı öder | Sade ürün, tek persona, fiyatta sıfır sürtünme istiyorsun | Basecamp |
| **Kullanım bazlı** | Tükettiğin kadar ödersin (ölçülen kullanım) | Değer doğrudan hacimle büyüyor; tüketim değişken ve kolay ölçülüyor | Stripe; Türkiye'de sanal POS komisyonu (iyzico, PayTR), toplu SMS kontörü |
| **Paket bazlı** | Belirli fiyatlarda iyi-daha iyi-en iyi paketler | İhtiyacı ve bütçesi farklı belirgin segmentler var | Kinsta; hazır e-ticaret altyapılarının paketleri |
| **Kullanıcı bazlı** | Koltuk/kullanıcı başına fiyat | Kurumda daha çok kişi kullandıkça değer artıyor (ekip çalışması) | Notion |
| **Özellik bazlı** | Fiyat, açılan yeteneklere göre kapılanır | Net özellik basamakları ödeme isteğiyle eşleşiyor | Intercom |
| **Kredi bazlı** | Bir kredi paketi alırsın, eylemlerde harcarsın | Kullanım düzensiz veya patlamalı; peşin taahhüt ve basit zihinsel hesap istiyorsun | Audible; mobil oyunlarda oyun içi para |
| **Sonuç bazlı** | Teslim edilen sonuç başına ödeme (çözülen talep, tamamlanan iş) | Sonucu ölçüp sana bağlayabiliyorsun ve alıcının asıl istediği o sonuç | Intercom Fin, Zapier |
| **Karma** | Bilinçli karışım (ör. platform ücreti + kullanım veya koltuk + kredi) | Tek model farklı müşterilerden az veya fazla ücret alıyor | Drift |

### Hangisine ne zaman uzanmalı

- **Sabit fiyat**: Yapabiliyorsan önce buna uzan. Satması, anlaşılması ve tahmin etmesi en kolay olandır. Bedeli: en büyük müşterilerinden alabileceğin parayı masada bırakırsın.
- **Kullanım bazlı**: Tüketim değeri izliyorsa en adil modeldir, ama gelir daha az öngörülebilir ve alıcı sürpriz faturadan korkar. Harcama tavanı veya uyarılarla birlikte kullan.
- **Paket bazlı**: Self-servis SaaS'ın varsayılanı. Tek bir sayfanın küçük işletmeden orta ölçeğe kadar herkese hizmet etmesini sağlar.
- **Kullanıcı bazlı**: Yalnız değer gerçekten kişi sayısıyla artıyorsa. Artmıyorsa koltuk fiyatı yaygınlaşmayı cezalandırır (ekipler ödememek için tek hesabı paylaşır; Türkiye'deki küçük işletmelerde çok sık görülür).
- **Özellik bazlı**: Segmentlemede güçlüdür, ama temel değeri sağlayan özelliği kapıya kilitleme; ara sıra kullananı ciddi kullanıcıdan ayıran özellikleri kilitle.
- **Kredi bazlı**: Her eylemin bir maliyeti olan yapay zekâ veya eylem bazlı ürünlere uyar. Krediler fiyatı tek bir birimden ayırır ve peşin ödemeyi doğal hissettirir. TL'de ayrıca kullanışlıdır: kredi paketinin fiyatını güncellerken müşterinin elindeki krediler değer kaybetmez.
- **Sonuç bazlı**: Yapay zekâ ajanları için yükselen model (çözülen talep başına, çalışan otomasyon başına ücret). Alıcı yalnız kazandığında ödediği için güveni en yüksek modeldir, ama ancak sonuç ölçülebilir ve açıkça sana bağlanabiliyorsa uygulanabilir.
- **Karma**: Olgun ürünlerin çoğunun vardığı yer. Öngörülebilirlik için sabit bir platform ücreti, artı yukarı yönlü potansiyel için kullanım veya sonuç bileşeni.

---

## Modelleri birleştirmek

Bunlar birbirini dışlamaz. Yaygın birleşimler:

- **Paket + kullanıcı başı**: Her paketin içinde koltuk sayısı (B2B SaaS'ın çoğu)
- **Platform ücreti + kullanım**: Öngörülebilir taban, değişken üst (Twilio tarzı; Türkiye'de sabit aylık ücret + kontör)
- **Koltuk + kredi**: Kişi başına öde, ağır eylemler için kredi yükle
- **Özellik paketi + sonuç**: Yetenekleri pakete göre aç, üstüne sonuç başına ücret al

Ana modeli değer ölçütünden seç; ikinci bir katmanı yalnız tek model gerçek bir segmenti açıkça yanlış fiyatlıyorsa ekle.

---

## Değer/fiyat oranı

Kabaca **10'a 1 değer/fiyat oranı** hedefle (Ryan Kulp): Müşteri ödediğinin yaklaşık **10 katı değer** algılamalı. Bu pay, satın almayı pazarlık gerektiren değil apaçık bir karar gibi hissettirir ve sen değer ekledikçe fiyatı ileride artırmak için alan bırakır.

10 katı değeri anlatamıyorsan sorun genellikle fiyat noktası değil, teklif veya konumlandırmadır.

---

## Düşük fiyat ve elde tutma

Çok az ücret almak güvenli seçim değildir. **Düşük fiyat elde tutmayı zayıflatır** (Patrick Campbell / ProfitWell verisi; SpyFu'dan Josh Pigford ve Tyler Tringas gibi işletmeciler de aynı şeyi söyler): Düşük fiyatlı müşteriler daha az değil *daha çok* ayrılır, çünkü düşük fiyat düşük değer sinyali verir ve en az bağlı, fiyata en duyarlı alıcıları çeker.

İlgili bir işaret, **indirim isteyen müşteri**: İndirim için pazarlık eden müşteriler, tam fiyat ödeyenlere göre kabaca **2 kat** oranda ayrılır. Anlaşmayı kapatmak için indirim yapmak çoğu zaman zaten gidecek bir müşteri satın almaktır.

**Sonuç:** Emin değilsen daha yüksek fiyatla. Bir fiyatı aşağı çekmek, yukarı çıkarmaktan kolaydır; daha yüksek fiyat da daha uygun ve daha uzun kalan müşterileri seçer. Türkiye'de bunun bir yanı daha var: Düşük bir tabandan başlayan fiyat, her enflasyon güncellemesinde yüzde olarak daha sert görünür.
