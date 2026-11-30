# Büyüme Deneyi Programı

Tek tek testleri sürekli işleyen bir deney programına dönüştürmek için döngü, hipotez kaynakları, ICE önceliklendirmesi, deney hızı, deney el kitabı ve toplantı ritmi. Test tasarımı ve örneklem için ana `SKILL.md`'ye ve [orneklem-rehberi.md](orneklem-rehberi.md)'ye bak.

Tek tek testler değerlidir; sürekli bir deney programı ise birikerek büyür. Düşük trafikli işletmelerde program ayda bir-iki büyük testle veya nitel araştırma ve önce/sonra karşılaştırmalarıyla da işler.

## Deney döngüsü

```
1. Hipotez üret (veri, araştırma, rakipler, müşteri geri bildirimi)
2. ICE puanıyla önceliklendir
3. Testi tasarla ve yürüt
4. Sonuçları istatistiksel titizlikle analiz et
5. Kazananları deney el kitabına taşı
6. Öğrenilenlerden yeni hipotezler üret
→ Tekrarla
```

## Hipotez kaynakları

Deney listeni birden çok kaynaktan besle:

| Kaynak | Neye bakılır |
|--------|-----------------|
| Analitik | Terk noktaları, düşük dönüşen sayfalar, zayıf segmentler |
| Müşteri araştırması | Acı noktaları, kafa karışıklığı, karşılanmayan beklentiler |
| Rakip analizi | Rakiplerin kullandığı özellik, mesaj veya kullanıcı deneyimi kalıpları |
| Destek talepleri ve WhatsApp soruları | Dönüşüm akışlarıyla ilgili tekrar eden sorular ve şikâyetler |
| Şikâyet siteleri ve pazaryeri yorumları | Kargo, iade, ödeme ve güvenle ilgili tekrar eden itirazlar |
| Isı haritaları ve oturum kayıtları | Kullanıcıların duraksadığı, öfkeyle tıkladığı veya bıraktığı yerler |
| Geçmiş deneyler | "Anlamlı kaybeden" testler çoğu zaman yeni açılar gösterir |

Yorumları ve şikâyetleri sistematik okumak için `pazarlama:musteri-arastirmasi`; sayfa türüne göre hazır hipotezler için `pazarlama:donusum-optimizasyonu`.

## ICE önceliklendirmesi

Her hipotezi üç boyutta 1-10 arasında puanla:

| Boyut | Soru |
|-----------|----------|
| **Etki (Impact)** | İşe yararsa birincil metriği ne kadar oynatır? |
| **Güven (Confidence)** | İşe yarayacağından ne kadar eminiz? (Veriye göre, sezgiye göre değil.) |
| **Kolaylık (Ease)** | Ne kadar hızlı ve ucuza yayına alıp ölçebiliriz? |

**ICE puanı** = (Etki + Güven + Kolaylık) / 3

Örnek: Etki 8, Güven 6, Kolaylık 4 → (8 + 6 + 4) / 3 = 6.

En yüksek puanlı deneyleri önce yürüt. Puanları ayda bir, koşullar değiştikçe yeniden ver. Düşük trafikte "Kolaylık" puanına, testin makul sürede bitip bitmeyeceğini de kat. Ağırlıklı bir puan kartı için [test-sablonlari.md](test-sablonlari.md) → Deney önceliklendirme puan kartı.

## Deney hızı

Deney hızını büyümenin öncü göstergesi olarak izle. Aşağıdaki hedefler orijinal pakete göredir, yüksek trafikli ekipler içindir ve kaynak verilmemiştir:

| Metrik | Hedef |
|--------|--------|
| Ayda başlatılan deney | Çoğu ekip için 4-8 |
| Kazanma oranı | Olgun programlarda %20-30 yaygındır (sürekli daha yüksek oran, hipotezlerin fazla temkinli olduğunu gösterebilir) |
| Ortalama test süresi | 2-4 hafta |
| Bekleyen hipotez sayısı | 20+ |
| Birikimli artış | Tüm kazananlardan gelen bileşik kazanç |

Günde birkaç yüz ziyaretçisi olan bir sitede ayda 4-8 test gerçekçi değildir; hız yerine her testin yeterli güçte olmasını hedefle.

## Deney el kitabı

Bir test kazandığında yalnız uygulamakla kalma, kalıbı belgele:

```
## [Deney adı]
**Tarih**: [tarih]
**Hipotez**: [hipotez]
**Örneklem**: [kol başına n]
**Sonuç**: [kazanan/kaybeden/belirsiz] — [birincil metrik] %[X] değişti (%95 GA: [aralık], p=[değer])
**Korkuluklar**: [korkuluk metrikleri ve sonuçları]
**Segment farkları**: [cihaz, segment veya kohorta göre dikkat çeken farklar]
**Neden işe yaradı/yaramadı**: [analiz]
**Kalıp**: [tekrar kullanılabilir içgörü; ör. "taksit tutarını fiyatın altında göstermek mobilde sepete eklemeyi artırıyor"]
**Uygulanabileceği yerler**: [bu kalıbın işe yarayabileceği diğer sayfalar/akışlar]
**Durum**: [uygulandı / beklemede / takip testi gerekiyor]
```

(GA: güven aralığı.) Zamanla el kitabın, kendi ürününe ve kitlene özgü kanıtlanmış büyüme kalıplarının kütüphanesine dönüşür. Kalıcı öğrenimleri işletme bilgisi dosyasının **Öğrenilenler** bölümüne de ekle.

## Deney ritmi

**Haftalık (30 dk):** Çalışan deneylerde teknik sorunları ve korkuluk metriklerini gözden geçir. Kazananı erken ilan etme; korkulukları anlamlı biçimde kötüleşen testleri ise durdur.

**İki haftada bir:** Biten deneyleri kapat. Sonuçları analiz et, el kitabını güncelle, listeden sıradaki deneyi başlat.

**Aylık (1 saat):** Deney hızını, kazanma oranını, birikimli artışı gözden geçir. Hipotez listesini doldur. ICE ile yeniden önceliklendir.

**Üç ayda bir:** El kitabını denetle. Hangi kalıplar yaygın uygulandı? Hangi kazanan kalıplar henüz yaygınlaştırılmadı? Huninin hangi bölümleri az test edildi?
