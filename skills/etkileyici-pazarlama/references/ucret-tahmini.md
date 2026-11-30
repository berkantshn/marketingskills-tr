# Ücret Tahmini: TL Rakamı Uydurmadan Pazarlık Aralığı Kurmak

Bu dosyayı, bir üreticinin teklifinin makul olup olmadığına karar vermek veya üretici fiyat söylemeden önce kendi tavanını belirlemek için yükle.

**Neden tablo yok:** Türkiye'de etkileyici ücretleri için güvenilir, güncel ve herkese açık bir kaynak yok; ücretler niş, platform, şehir ve döneme göre çok değişiyor ve enflasyon nedeniyle TL rakamları hızla eskiyor. Orijinal paketteki ABD dolar aralıkları Türkiye'ye çevrilemez. Bu yüzden burada **fiyat değil yöntem** var: üreticinin kendi verisini ve senin kendi reklam maliyetlerini kullanarak üç tavan hesaplarsın.

> **Aşağıdaki bütün sayılar kurgusaldır.** Hesabın nasıl yapıldığını göstermek içindir; piyasa fiyatı, ortalama veya öneri değildir. Kendi rakamlarınla yeniden hesapla.

## Girdiler

| Girdi | Nereden | Kurgusal örnek |
|---|---|---|
| Sponsorlu içeriklerin medyan görüntülenmesi | Üreticinin son 5-10 sponsorlu içeriği veya istatistik ekranı ([uretici-denetimi.md](uretici-denetimi.md)) | 30.000 |
| Takipçi | Profil | 25.000 |
| Sponsorlu içerikte etkileşim oranı (takipçiye göre) | Hesapla | %3 |
| Kendi reklamlarında bin gösterim maliyeti (CPM) | Reklam panelin; aynı platform, benzer hedefleme, son 30-90 gün | 120 TL |
| Kendi reklamlarında etkileşim başı maliyet | Reklam panelin | 4 TL |
| Görüntülenmeden siteye/koda geçiş oranı | Bu üreticinin geçmiş sonuçları; yoksa kendi benzer kanalların | %0,5 |
| Ziyaretten satın almaya dönüşüm | Analitik (`pazarlama:analitik`) | %4 |
| Kabul edilebilir edinme maliyeti (CPA) | Marjın ve müşteri değerin (`pazarlama:fiyatlandirma`, `pazarlama:reklam-yonetimi` → `references/geri-odeme-suresi.md`) | 400 TL |

## Yöntem 1: CPM tavanı (bilinirlik hedefi)

Soru: "Aynı görüntülenmeyi kendi reklamımla kaça alırdım?"

- Tavan = medyan sponsorlu görüntülenme × kendi CPM'in ÷ 1.000
- Kurgusal: 30.000 × 120 ÷ 1.000 = **3.600 TL**

Bu bir başlangıç noktasıdır. Üretici içeriği reklamdan daha çok güven taşıyabilir (tavanı yukarı çeker) veya kitlenle daha az örtüşebilir (aşağı çeker). Bu ayarı kitle uyumu puanına göre sen yaparsın; burada çarpan önerilmez.

**Üretim değerini ayrı ekle.** Video senin reklamlarında da kullanılacaksa, benzer bir videoyu kendin ürettirsen ne öderdin? Kurgusal: 2.000 TL → 3.600 + 2.000 = **5.600 TL**. Bu kalem yalnız kullanım hakkı alıyorsan anlamlıdır.

## Yöntem 2: Etkileşim değeri (topluluk ve güven hedefi)

- Beklenen etkileşim = takipçi × sponsorlu içerikte etkileşim oranı
- Değer = beklenen etkileşim × kendi etkileşim başı maliyetin
- Kurgusal: 25.000 × %3 = 750 etkileşim; 750 × 4 TL = **3.000 TL**

Etkileşimin hepsi eşit değildir: ürünle ilgili soru soran bir yorum, emoji yorumdan değerlidir. Yöntemi, yorumların içeriğine baktıktan sonra kullan.

## Yöntem 3: Satış tavanı (dönüşüm hedefi)

- Ziyaret = görüntülenme × geçiş oranı
- Satış = ziyaret × dönüşüm oranı
- Tavan = satış × kabul edilebilir edinme maliyeti
- Kurgusal: 30.000 × %0,5 = 150 ziyaret; 150 × %4 = 6 satış; 6 × 400 TL = **2.400 TL**

Bu tavan yalnız doğrudan ölçülen satışı sayar. Satın alma sonrası anket ve marka araması üzerinden gelen dolaylı etkiyi eklemek istiyorsan `pazarlama:atif-modeli`'ndeki yöntemle bir katsayı belirle ve bunu açıkça not et.

## Üç tavanı birlikte okumak

| Hedef | Esas alınacak tavan | Kurgusal sonuç |
|---|---|---|
| Bilinirlik | CPM tavanı (+ üretim değeri) | 3.600 TL (5.600 TL) |
| Topluluk ve güven | Etkileşim değeri | 3.000 TL |
| Satış | Satış tavanı | 2.400 TL |

Tavanlar birbirinden çok farklıysa, hedefini netleştir. Satış istiyorsan bilinirlik tavanına göre ödeme yapma.

## Karma teklif kurmak

Satış hedefinde sabit ücreti satış tavanının altında tut ve kazancı komisyonla paylaş:

- Kurgusal: sabit 1.500 TL + satış başı 150 TL komisyon
- 6 satışta: 1.500 + 6 × 150 = **2.400 TL** (satış tavanına eşit)
- 12 satışta: 1.500 + 12 × 150 = **3.300 TL** (sen 12 satış almış olursun; satış başı maliyetin 275 TL'ye düşer)

Komisyonun takibi ve hakedişi için kişiye özel kod ve link: `pazarlama:tavsiye-programi`.

## Teklif tavanın çok üstündeyse

Kurgusal: üretici 9.000 TL istiyor; CPM tavanın 3.600 TL. Teklif tavanın 2,5 katı. Satış hedefinde başa baş için 9.000 ÷ 400 = 22,5, yani yaklaşık 23 satış gerekir; geçmiş verisi 6 satışa işaret ediyor.

Seçenekler:

1. **Pazarlık:** hesabını göster. "Sponsorlu içeriklerinin medyan görüntülenmesi ve kendi reklam maliyetimize göre bütçemiz şu aralıkta" demek, keyfi bir indirim isteğinden daha iyi karşılanır.
2. **Teslimatı değiştir:** tek Reels yerine hikâye + Reels paketi, kullanım hakkı süresini kısaltmak veya kaldırmak, münhasırlığı daraltmak.
3. **Karmaya çevir:** daha düşük sabit + komisyon.
4. **Deneme:** önce tek bir içerikle ölç, sonraki paketin fiyatını sonuca bağla.
5. **Vazgeç:** aynı bütçeyle iki-üç mikro üretici genelde daha iyi bir portföy kurar.

## Fiyatı etkileyen kalemler (ayrı fiyatlandır)

- **Kullanım hakkı:** içeriği reklamda kullanma süresi ve platformları. Süre uzadıkça değeri artar.
- **Münhasırlık:** rakiplerle çalışmama süresi ve kategori genişliği.
- **Ham görüntü ve kurgu dosyaları:** kendi kurgunu yapacaksan.
- **Onay ve düzeltme turları:** birden fazla tur ek iş demektir.
- **Yayında kalma süresi ve sabitleme:** özellikle Telegram ve hikâyelerde.
- **Acele teslim** ve **özel çekim mekânı**.

Kişilere yapılan ödemenin belge ve vergi tarafı toplam maliyeti değiştirebilir; teklifi değerlendirirken mali müşavirine sor ([sozlesme-ve-odeme.md](sozlesme-ve-odeme.md)).

## Kontrol

Bu dosyadaki kurgusal hesaplar bir betikle yeniden hesaplanmıştır (CPM tavanı, etkileşim değeri, satış tavanı, karma teklif, teklif/tavan oranı, başa baş satış sayısı). Kendi rakamlarınla hesaplarken de birimleri (TL, yüzde, bin gösterim) karıştırmadığını kontrol et.
