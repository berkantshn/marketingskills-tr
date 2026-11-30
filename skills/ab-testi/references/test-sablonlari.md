# A/B Testi Şablonları

Deneyleri planlamak, belgelemek ve analiz etmek için şablonlar.

## İçindekiler
- Test planı şablonu
- Sonuç belgeleme şablonu
- Test arşivi kaydı şablonu
- Kısa test özeti şablonu
- Paydaş bilgilendirme şablonu
- Deney önceliklendirme puan kartı
- Hipotez bankası şablonu

## Test planı şablonu

```markdown
# A/B Testi: [Ad]

## Genel bakış
- **Sorumlu**: [Ad]
- **Test kimliği**: [Test aracındaki kimlik]
- **Sayfa/Özellik**: [Neyin test edildiği]
- **Planlanan tarihler**: [Başlangıç] - [Bitiş]
- **Takvim kontrolü**: [Test süresince kampanya, bayram, fiyat değişikliği var mı?]

## Hipotez

[Gözlem/veri] nedeniyle,
[değişikliğin]
[hedef kitlede]
[beklenen sonuca] yol açacağını düşünüyoruz.
Bunu [metrik] ile anlayacağız.

## Test tasarımı

| Öğe | Ayrıntı |
|---------|---------|
| Test türü | A/B / A/B/n / Çok değişkenli |
| Süre | X hafta |
| Örneklem | Kol başına X |
| Trafik dağılımı | 50/50 |
| Araç | [Araç adı] |
| Uygulama | İstemci tarafı / Sunucu tarafı |
| Ölçüm kapsamı | Tüm ziyaretçiler / Yalnız çerez onayı verenler (onay oranı: %X) |

## Varyantlar

### Kontrol (A)
[Ekran görüntüsü]
- Mevcut deneyim
- [Mevcut durumla ilgili önemli ayrıntılar]

### Varyant (B)
[Ekran görüntüsü veya taslak]
- [Belirli değişiklik 1]
- [Belirli değişiklik 2]
- Gerekçe: [Neden kazanacağını düşünüyoruz]

## Metrikler

### Birincil
- **Metrik**: [metrik adı]
- **Tanım**: [nasıl hesaplandığı]
- **Mevcut değer**: [%X]
- **En küçük saptanabilir etki (MDE)**: [%X]

### İkincil
- [Metrik 1]: [ne anlatıyor]
- [Metrik 2]: [ne anlatıyor]
- [Metrik 3]: [ne anlatıyor]

### Korkuluklar
- [Kötüleşmemesi gereken metrik; ör. ortalama sipariş tutarı]
- [Başka bir güvenlik metriği; ör. iade oranı, kapıda ödemede teslim alınmayan sipariş oranı]

## Segment analizi planı
- Mobil ve masaüstü
- Yeni ve geri dönen ziyaretçi
- Trafik kaynağı
- [Diğer ilgili segmentler]

## Başarı ölçütleri
- Kazanan: [Birincil metrik %95 güvenle X% iyileşir]
- Kaybeden: [Birincil metrik anlamlı biçimde düşer]
- Belirsiz: [Anlamlı sonuç çıkmazsa ne yapacağız]

## Yayın öncesi kontrol listesi
- [ ] Hipotez yazıldı ve gözden geçirildi
- [ ] Birincil metrik tanımlandı ve ölçülebiliyor
- [ ] Örneklem büyüklüğü hesaplandı
- [ ] Test süresi tahmin edildi (onay veren trafiğe göre)
- [ ] Varyantlar doğru uygulandı
- [ ] Ölçüm tüm varyantlarda doğrulandı
- [ ] Tüm varyantlar mobilde ve masaüstünde kontrol edildi
- [ ] Çerez bandı tüm varyantlarda aynı davranıyor
- [ ] Paydaşlar bilgilendirildi
- [ ] Analiz tarihi takvime işlendi
```

---

## Sonuç belgeleme şablonu

```markdown
# A/B Testi Sonuçları: [Ad]

## Özet
| Öğe | Değer |
|---------|-------|
| Test kimliği | [Kimlik] |
| Tarihler | [Başlangıç] - [Bitiş] |
| Süre | X gün |
| Sonuç | Kazanan / Kaybeden / Belirsiz |
| Karar | [Ne yapıyoruz] |

## Hipotez (hatırlatma)
[Test planından kopyala]

## Sonuçlar

### Örneklem
| Kol | Hedef | Gerçekleşen | Hedefin %'si |
|---------|--------|--------|-------------|
| Kontrol | X | Y | %Z |
| Varyant | X | Y | %Z |

**Dağılım kontrolü**: Kollara düşen kişi sayısı plana uygun mu? (örneklem oranı uyumsuzluğu testi: p = X)

### Birincil metrik: [Metrik adı]
| Kol | Değer | %95 GA | Kontrole göre |
|---------|-------|--------|-------------|
| Kontrol | %X | [%X, %Y] | — |
| Varyant | %X | [%X, %Y] | +%X |

**Farkın %95 güven aralığı**: [alt, üst] puan
**İstatistiksel anlamlılık**: p = X,XX (α = 0,05'e göre anlamlı / anlamlı değil)
**Pratik anlam**: [Bu artış iş için anlamlı mı?]

### İkincil metrikler

| Metrik | Kontrol | Varyant | Değişim | Anlamlı mı? |
|--------|---------|---------|--------|--------------|
| [Metrik 1] | X | Y | +%Z | Evet/Hayır |
| [Metrik 2] | X | Y | +%Z | Evet/Hayır |

### Korkuluk metrikleri

| Metrik | Kontrol | Varyant | Değişim | Endişe var mı? |
|--------|---------|---------|--------|----------|
| [Metrik 1] | X | Y | +%Z | Evet/Hayır |

### Segment analizi

**Mobil ve masaüstü**
| Segment | Kontrol | Varyant | Artış |
|---------|---------|---------|------|
| Mobil | %X | %Y | +%Z |
| Masaüstü | %X | %Y | +%Z |

**Yeni ve geri dönen**
| Segment | Kontrol | Varyant | Artış |
|---------|---------|---------|------|
| Yeni | %X | %Y | +%Z |
| Geri dönen | %X | %Y | +%Z |

## Yorum

### Ne oldu?
[Sonuçların sade bir dille açıklaması]

### Neden olduğunu düşünüyoruz?
[Analiz ve gerekçe]

### Çekinceler
[Sınırlamalar, dış etkenler (kampanya, bayram, reklam bütçesi değişikliği), çerez onayı kapsamı veya endişeler]

## Karar

**Kazanan**: [Kontrol / Varyant]

**Eylem**: [Varyantı uygula / Kontrolü koru / Yeniden test et]

**Zaman çizelgesi**: [Değişikliklerin ne zaman uygulanacağı]

## Öğrenilenler

### Ne öğrendik
- [Ana içgörü 1]
- [Ana içgörü 2]

### Sırada ne test edilecek
- [Takip testi fikri 1]
- [Takip testi fikri 2]

### Etki
- **Öngörülen artış**: [Y metriğinde %X iyileşme]
- **İş etkisi**: [Gelir, dönüşüm vb.]
```

(GA: güven aralığı.)

---

## Test arşivi kaydı şablonu

Tüm testleri tek yerde izlemek için (örnek satırlar kurgusaldır):

```markdown
| Test no | Ad | Sayfa | Tarihler | Birincil metrik | Sonuç | Artış | Bağlantı |
|---------|------|------|-------|----------------|--------|------|------|
| 001 | Taksit satırı fiyat altında | Ürün sayfası | 06.01-03.02 | Sepete ekleme | Kazanan | +%12 | [Bağlantı] |
| 002 | Paket tablosu düzeni | Fiyat sayfası | 10.02-03.03 | Paket seçimi | Kaybeden | −%5 | [Bağlantı] |
| 003 | Misafir ödeme | Ödeme sayfası | 05.03-02.04 | Ödemeyi tamamlama | Belirsiz | +%2 | [Bağlantı] |
```

Belirsiz sonuçlarda artışın yanına güven aralığını da yaz; tek başına "+%2" yanıltıcıdır.

---

## Kısa test özeti şablonu

Tam belge gerektirmeyen basit testler için:

```markdown
## [Test adı]

**Ne**: [Tek cümlelik açıklama]
**Neden**: [Tek cümlelik hipotez]
**Metrik**: [Birincil metrik]
**Süre**: [X hafta]
**Sonuç**: [Bekleniyor / Kazanan / Kaybeden / Belirsiz]
**Öğrenilen**: [Ana çıkarım]
```

---

## Paydaş bilgilendirme şablonu

```markdown
## A/B Testi Durumu: [Ad]

**Durum**: Sürüyor / Tamamlandı
**Kalan gün**: X (veya tamamlandı)
**Mevcut örneklem**: Hedefin %X'i

### Ön gözlemler
[Ne görüyoruz; henüz karar vermeden. Erken rakamlar değişebilir, testi bunlara göre durdurmuyoruz.]

### Sonraki adımlar
[Bundan sonra ne olacak]

### Zaman çizelgesi
- [Tarih]: Analiz tamamlanır
- [Tarih]: Karar ve öneri
- [Tarih]: Uygulama (kazanan varsa)
```

---

## Deney önceliklendirme puan kartı

Hangi testlerin yapılacağına karar vermek için:

| Etken | Ağırlık | Test A | Test B | Test C |
|--------|--------|--------|--------|--------|
| Olası etki | %30 | | | |
| Hipoteze güven | %25 | | | |
| Uygulama kolaylığı | %20 | | | |
| Yanılırsak risk | %15 | | | |
| Stratejiye uygunluk | %10 | | | |
| **Toplam** | | | | |

Puanlama: 1-5 (5 = en iyi). Toplam = her puan × ağırlık toplamı. "Uygulama kolaylığı"na, testin trafiğinle makul sürede bitip bitmeyeceğini de kat.

---

## Hipotez bankası şablonu

Test fikirlerini toplamak için (örnek satırlar kurgusaldır):

```markdown
| No | Sayfa/Alan | Gözlem | Hipotez | Olası etki | Durum |
|----|-----------|-------------|------------|------------------|--------|
| H1 | Ana sayfa | Kaydırma derinliği düşük | Daha kısa üst bölüm kaydırmayı artırır | Yüksek | Test ediliyor |
| H2 | Fiyat sayfası | Kullanıcılar paketleri karşılaştırıyor | Karşılaştırma tablosu karar vermeyi kolaylaştırır | Orta | Bekliyor |
| H3 | Kayıt | E-posta adımında terk | Telefonla kayıt seçeneği tamamlamayı artırır | Orta | Bekliyor |
| H4 | Ödeme | Mobilde kapıda ödeme seçeneği görünmüyor | Ödeme yöntemlerini açık liste olarak göstermek tamamlamayı artırır | Orta | Bekliyor |
```
