# Fiyat Araştırması Yöntemleri

## İçindekiler
- Van Westendorp fiyat duyarlılığı ölçeği (dört soru, analiz, anket ipuçları, örnek çıktı)
- MaxDiff analizi (nasıl işler, örnek anket sorusu, sonuçları yorumlamak, paketlemede kullanmak)
- Ödeme isteği anketleri
- Kullanım-değer ilişkisi analizi
- Türkiye'de fiyat araştırması yaparken

## Van Westendorp fiyat duyarlılığı ölçeği

Van Westendorp anketi, ürünün kabul edilebilir fiyat aralığını bulur.

### Dört soru

Her katılımcıya sor:
1. "[Ürün] hangi fiyatta o kadar pahalı olur ki almayı hiç düşünmezsiniz?" (Çok pahalı)
2. "[Ürün] hangi fiyatta o kadar ucuz olur ki kalitesinden şüphe edersiniz?" (Çok ucuz)
3. "[Ürün] hangi fiyatta pahalılaşmaya başlar ama yine de düşünebilirsiniz?" (Pahalı / yüksek taraf)
4. "[Ürün] hangi fiyatta kelepir, parasına göre çok iyi bir alım olur?" (Ucuz / iyi değer)

Hitabı bağlam dosyasındaki **Marka sesi** → **Hitap** kararına göre ayarla (yukarıdaki sorular "siz" ile yazıldı).

### Nasıl analiz edilir

1. Cevapları tek bir para birimi, tek bir faturalama dönemi ve tek bir ürün tanımıyla doğrula. Eksik, sayı olmayan veya eşik sırası tutarsız (`çok ucuz ≤ ucuz ≤ pahalı ≤ çok pahalı`) cevapları işaretle; cevapları sessizce değiştirmek yerine dışarıda bıraktıklarını belgele.
2. Yatay eksene aday fiyatı, dikey eksene katılımcı payını koy. İki "ucuz" eğrisi fiyat yükseldikçe düşer; iki "pahalı" eğrisi yükselir. Her aday fiyat `p` için şunu kullan:

   | Eğri | Çizilecek pay | Yön |
   |------|---------------|-----|
   | Çok ucuz | Çok ucuz eşiği `p`'ye eşit veya üstünde olan katılımcılar | Azalan |
   | Ucuz / iyi değer | Ucuz eşiği `p`'ye eşit veya üstünde olan katılımcılar | Azalan |
   | Pahalı | Pahalı eşiği `p`'ye eşit veya altında olan katılımcılar | Artan |
   | Çok pahalı | Çok pahalı eşiği `p`'ye eşit veya altında olan katılımcılar | Artan |

   Eşitlik durumları için tutarlı bir uç nokta kuralı kullan ve kaydet. Dört sorunun hepsine artan bir birikimli dağılım uygulama: Bu, ucuz eğrilerinin anlamını tersine çevirir. [Sawtooth'un örneği](https://sawtoothsoftware.com/resources/blog/posts/van-westendorp-pricing-sensitivity-meter) (İngilizce), çok ucuz payının fiyat arttıkça düştüğünü gösterir.
3. Kesişimleri bul:
   - **Marjinal Ucuzluk Noktası (PMC):** "Çok ucuz" ile "Pahalı"nın kesiştiği yer
   - **Marjinal Pahalılık Noktası (PME):** "Çok pahalı" ile "Ucuz"un kesiştiği yer
   - **Optimal Fiyat Noktası (OPP):** "Çok ucuz" ile "Çok pahalı"nın kesiştiği yer
   - **Kayıtsızlık Fiyat Noktası (IDP):** "Pahalı" ile "Ucuz"un kesiştiği yer

**Kabul edilebilir fiyat aralığı:** PMC'den PME'ye
**Test edilecek aday fiyatlar:** OPP ve IDP bir kısa liste oluşturmaya yardım eder; ekonomik açıdan en iyi bölgeyi belirlemez.

Dört soru satın alma olasılığını değil, fiyat algısını ölçer. Talep tahmini yapmadan önce ek satın alma niyeti araştırması (varsayımları belirtilmiş Newton-Miller-Smith uzantısı gibi), bir seçim çalışması veya gerçek fiyat testleri kullan (Türkiye'de ziyaretçiyi çerez, konum veya üyelik geçmişi gibi kişisel verilere göre farklı fiyata atayan test kişiselleştirilmiş fiyat kuralına girer ve gösterilen fiyat gerçekten uygulanmalıdır; tamamen rastgele atamanın durumu açık soru: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` bölüm 8; hukuki tavsiye değildir). Gelir, marj ve elde tutmayı karşılaştır; daha yüksek kabul edilebilir fiyat, talebin değişmeyeceğini garanti etmez. Bkz. [Sawtooth'un yöntem ve sınırları açıklaması](https://sawtoothsoftware.com/resources/blog/posts/van-westendorp-pricing-sensitivity-meter) (İngilizce).

### Anket ipuçları
- Güvenilir veri için 100-300 katılımcı gerekir
- Personaya göre segmentle (ödeme istekleri farklıdır)
- Gerçekçi ürün tanımları kullan
- Satın alma niyeti sorularını eklemeyi düşün

### Örnek çıktı

Rakamlar varsayımsaldır (Kasım 2026 itibarıyla bir KOBİ aracı için uydurulmuş örnek), gerçek bir pazar verisi değildir.

```
Fiyat Duyarlılığı Analizi Sonuçları (aylık, KDV dâhil, TL):
─────────────────────────────────────────────────────────
Marjinal Ucuzluk Noktası:    600 TL/ay
Optimal Fiyat Noktası:       1.000 TL/ay
Kayıtsızlık Fiyat Noktası:   1.200 TL/ay
Marjinal Pahalılık Noktası:  1.600 TL/ay

Test edilecek aday fiyatlar: 1.000 ve 1.200 TL/ay
Mevcut fiyat: 800 TL/ay
Fiyat değişimi: +%25 ve +%50
Talep, dönüşüm ve churn etkisi: bu dört soruyla ölçülmedi
Sonraki adım: yayına almadan önce satın alma davranışını ve birim ekonomisini doğrula
```

---

## MaxDiff analizi (en iyi-en kötü ölçekleme)

MaxDiff, müşterinin hangi özelliklere en çok değer verdiğini bulur ve paketleme kararlarına yön verir.

### Nasıl işler

1. Pakete koyabileceğin 8-15 özelliği listele
2. Katılımcılara her seferinde 4-5 özellikten oluşan gruplar göster
3. Sor: "En önemlisi hangisi? En önemsizi hangisi?"
4. Bütün özellikler karşılaştırılana kadar farklı gruplarla tekrarla
5. İstatistiksel analiz önem puanlarını çıkarır

### Örnek anket sorusu

```
Sizin için EN önemli özellik hangisi?
Sizin için EN önemsiz özellik hangisi?

□ Sınırsız proje
□ Kendi logonla kullanım
□ Öncelikli destek
□ API erişimi
□ Gelişmiş raporlar
```

E-ticaret yazılımı için örnek özellikler: pazaryeri entegrasyonu, e-Fatura/e-Arşiv entegrasyonu, kargo entegrasyonu, çoklu depo. Mobil uygulama için: reklamsız kullanım, çevrim dışı erişim, sınırsız kayıt, aile paylaşımı.

### Sonuçları yorumlamak

Özellikler fayda (utility) puanına göre sıralanır:
- Yüksek fayda = Olmazsa olmaz (temel pakete koy)
- Orta fayda = Ayırt edici (paketleri ayırmak için kullan)
- Düşük fayda = Olsa iyi olur (premium pakete koy veya çıkar)

### MaxDiff'i paketlemede kullanmak

| Fayda puanı | Paketleme kararı |
|-------------|------------------|
| İlk %20 | Bütün paketlere koy (olmazsa olmaz) |
| %20-50 | Paketleri ayırmak için kullan |
| %50-80 | Yalnız üst paketlerde |
| Son %20 | Çıkarmayı veya ücretli eklenti yapmayı düşün |

---

## Ödeme isteği anketleri

**Doğrudan yöntem (basit ama yanlı):**
"[Ürün] için ne kadar ödersiniz?"

**Daha iyisi, Gabor-Granger yöntemi:**
"[Ürünü] [X TL]'ye alır mıydınız?" (Evet/Hayır)
Talep eğrisi çıkarmak için fiyatı katılımcılar arasında değiştir.

**Daha da iyisi, conjoint analizi:**
Farklı fiyatlarda ürün paketleri göster
Katılımcılar tercih ettiklerini seçer
İstatistiksel analiz her özellik için fiyat duyarlılığını ortaya çıkarır

---

## Kullanım-değer ilişkisi analizi

### 1. Kullanım verisini ölç
Müşterilerin ürünü nasıl kullandığını izle:
- Özellik kullanım sıklığı
- Hacim ölçütleri (kullanıcı, kayıt, API çağrısı, sipariş)
- Sonuç ölçütleri (yaratılan gelir, kazanılan zaman)

### 2. Müşteri başarısıyla ilişkilendir
- Hangi kullanım örüntüleri elde tutmayı öngörüyor?
- Hangi kullanım örüntüleri paket yükseltmeyi öngörüyor?
- En çok kimler ödüyor ve neden?

### 3. Değer eşiklerini bul
- Müşteri hangi kullanım düzeyinde "olayı kavrıyor"?
- Hangi kullanım düzeyinde paket yükseltiyor?
- Fiyat hangi kullanım düzeyinde artmalı?

### Örnek analiz

```
Kullanım-Değer İlişkisi Analizi:
─────────────────────────────────
Segment: Yıllık geliri en üst %20'lik dilimdeki müşteriler
Ortalama aylık aktif kullanıcı: 15
Ortalama proje: 8
Ortalama entegrasyon: 4

Segment: Ayrılan müşteriler
Ortalama aylık aktif kullanıcı: 3
Ortalama proje: 2
Ortalama entegrasyon: 0

İçgörü: Değer, ekip içinde yaygınlaşma (kullanıcı sayısı)
        ve kullanım derinliğiyle (entegrasyon) ilişkili

Öneri: Kullanıcı başına fiyatla, entegrasyonları üst paketlere kilitle
```

---

## Türkiye'de fiyat araştırması yaparken

- **Para birimi ve vergi**: Anketi TL ile yap ve fiyatın KDV dâhil mi hariç mi olduğunu her soruda sabitle. Tüketiciye KDV dâhil, kurumsal alıcıya KDV hariç sormak daha doğal gelir; ikisini aynı ankette karıştırma.
- **Aylık mı yıllık mı**: Faturalama dönemini sabitle. Türk kullanıcı aylık tutarı daha kolay değerlendirir; yıllık fiyatı ayrıca sor.
- **Taksit algısı**: Yüksek tutarlı üründe "peşin" ve "taksitli" fiyat algısı farklıdır; gerekirse ayrı bir soru ekle.
- **Enflasyon**: TL cinsinden sonuçlar birkaç ay içinde eskir. Sonuçları anket tarihiyle kaydet ve bir sonraki kararda ya anketi yenile ya da sonuçları bir referansa oranla (ör. bilinen bir rakip fiyatının katı) sakla.
- **Döviz kıyası**: Katılımcıların bir kısmı fiyatı yabancı araçların dolar fiyatıyla kıyaslar. Bu kıyası soruda tetikleme ama "Hangi alternatifleri kullandınız?" sorusuyla ayrıca öğren.
- **Kişisel veri**: Anket kişisel veri topluyorsa (e-posta, telefon) aydınlatma ve rıza kuralları için `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`. Kişisel veri gerekmiyorsa toplama.
