# Oyun Planı Şablonu

Analizin ana teslimatı: `buyume-analizleri/<rakip-kisa-ad>/oyun-plani.md`. Hızlı mod aynı bölümleri kısaltarak kullanır: beş taktik, yalnız ana bulgular, içerik bölümü yok.

Rakamları yazarken: Türkçe biçim (binlik ayırıcı nokta, ondalık virgül), para TL ve tarihli ("Kasım 2026 itibarıyla"); sağlayıcının kendi para biriminde verdiği değerleri (ör. trafik değeri, veri maliyeti) TL'ye çevirme, birimiyle olduğu gibi yaz.

---

```markdown
# [Hedef]: Nasıl Büyüdü, [Ay Yıl] - [Ay Yıl]

[Kullanıcının şirketi] için, [tarih]. Herkese açık kanıtlardan hazırlandı; [Hedef] ile hiçbir bağımız yok.
Etiketler: Gözlem (bağlantılı kanıt), Çıkarım (kanıttan akıl yürütme), Bulunamadı.

## Kısaca

- **Eğri:** [aylık ~X → ~Y ziyaret, sağlayıcı, çekim tarihi]. Kırılma: [ay(lar)].
- **Büyümeyle örtüşen:** [en iyi 1-3 küme, her biri tek satır, ivme farkıyla]
- **Senin için en büyük açık:** [tek satır]
- **Bu hafta başla:** [1 numaralı taktik, tek satır]

## Karne

| Ölçüt | Değer | Kaynak ve tarih |
|---|---|---|
| Aylık ziyaret (eğriyle aynı sağlayıcı) | | |
| Arama trafiğinde marka payı | | |
| En büyük sayfa ailesinin marka dışı trafikteki payı | | |
| Yapay zekâ kaynak gösterilmesi veya görünürlük payı | | |
| Yönlendiren alan adları (araç veriyorsa değişimiyle) | | |
| Pazaryeri değerlendirme sayısı ve mağaza puanı (varsa) | | |
| KAP'taki son çeyreklik gelir (halka açıksa) | | |
| Şimdiye kadarki veri maliyeti | | |

Araç bağlı değilse `yok` yaz. Rakam uydurma.

## Eğri ve hamleler

[Eğrinin grafiği veya aydan aya tablosu, her hamle kendi ayına iğnelenmiş]

| Tarih | Kanal | Hamle | Erişim | İvme farkı (ziyaret / marka) | Etiket |
|---|---|---|---|---|---|

## Huni

| Aşama | [Hedef] ne yapıyor | Etiket + bağlantı |
|---|---|---|
| Edinme | [arama aileleri, yapay zekâ cevapları, ücretli ağlar, sosyal medya, halkla ilişkiler, pazaryerleri] | |
| Aktivasyon | [kayıt yöntemi, ilk eylem, ilk sonuca kadar süre] | |
| Gelir | [paketler, TL fiyatlar, KDV, taksit, deneme kuralı, fiyat değişiklikleri ve tarihleri] | |
| Tavsiye | [rozetler, paylaşılan çıktılar, davetler, ortaklık programı] | |
| Elde tutma sinyalleri | [yaşam döngüsü araçları, sürüm notu sıklığı] | |
| İşe alım | [büyütülen kanallar] | |

## Sayfa aileleri

| Aile | Sayfalar nasıl üretiliyor | Pay | En iyi adres | Kırılmadan önce mi sonra mı |
|---|---|---|---|---|
| [ör. /sablonlar/*] | [tek tek yazılmış veya bir veri setinden tek şablonla doldurulmuş] | [marka dışı trafikteki veya sıralanan anahtar kelimelerdeki payı] | | [kırılmadan önce veya sonra] |

Marka dışı trafiği en çok taşıyan üç ailenin en iyi sayfasını aç ve her birinin nasıl kurulduğunu söyle. SEO aracı bağlı değilse aileleri `site`'tan listele ve payları `yok` diye işaretle.

## En güçlü bağlantılar

| Sayfa türü | Ne olduğu | Yönlendiren alan adları | Örnek adresler |
|---|---|---|---|
| [araç, rapor, şablon ailesi veya tek bir alıntılanan sayfa] | | [en güçlü yönlendiren alan adlarından kaçının ona işaret ettiği] | |

Yalnız sürekli güçlü bağlantı çeken ana sayfa dışı türleri listele. Geri bağlantı kaynağı bağlı değilse bu bölümü `yok` diye işaretle ve sayı uydurma.

## Ürünün içinden

| Adım | Gördüğümüz | Ekran görüntüsü |
|---|---|---|
| Kayıt | | `iceriden/ekranlar/01-...png` |
| İlk sonuç | [dakika, adım] | |
| İletiler | [30 günde n e-posta ve SMS; gün gün örüntü] | `iceriden/epostalar.csv` |
| Yükseltme duvarı | | |
| İptal akışı | [elde tutma teklifleri] | |
| Satış | [randevu aracı, cevap süresi, takip sıklığı] | |
| Sohbet yoklaması | ["bizden farkınız ne?" sorusuna cevapları, birebir] | |

## Ekibin söyledikleri

| Söylendiği tarih | Rol | İddia (beyan) | Yaklaşık ne zaman | Veriyle örtüşüyor mu? | Bağlantı |
|---|---|---|---|---|---|

## Gizli sinyaller

- **Altyapı:** [e-posta araçları, doğrulamalar, tarihleriyle yeni alt alan adları]
- **Konumlandırma kaymaları:** [aya göre başlık değişiklikleri]
- **Sayfa yayılışı:** [site haritası büyümesi ve ailelerin ilk görülme tarihleri]
- **Resmî kayıtlar:** [Ticaret Sicili Gazetesi ilanları, KAP bildirimleri, marka başvuruları; tarihleriyle]
- **Ücretli tanıtım:** [sponsorluklar, ortaklıklar, kuponlar, pazaryeri kampanyaları, etkinlikler]
- **Sayaçlar:** [yorum sıçramaları, Şikayetvar aylık şikâyet sayısı, pazaryeri ve entegrasyon listeleri, topluluk büyüklüğü]

## İçerik

### [Kanal]
- **Örneklem:** [n gönderi, tarih aralığı]
- **Kazananların ortak yanı:** [sayılmış özellikler, üst ve alt üçte bir]
- **Marka üslubu:** [hex değerli renkler, yazı tipi, şablonlar]
- **Formüller:** [her biri gerçek bir örnekle doldurulabilir şablonlar]
- **Görsel karşılaştırma sayfası:** [bağlantı]

## Senin açığın

| Huni aşaması | [Hedef] | Sen | Açık |
|---|---|---|---|

[Kıyasın tahmine karşı tahmin mi olduğunu, yoksa kendi verini mi kullandığını not et.]

## Zayıf oldukları yer

| Tema | Sayı ve pay | İlk görüldüğü ay | Örtüştüğü hamle | Kaynaklar | Senin cevabın |
|---|---|---|---|---|---|

## Aktarılamayacaklar

- **Marka araması:** [trafikteki veya en iyi anahtar kelimelerdeki payı, kaynak, tarih]. Taktik değil.
- **Birikmiş bağlantılar veya yaş:** [yönlendiren alan adları ve aracın verdiği yaş veya eğilim]. Taktik değil.
- **Sende olmayan diğer avantajlar:** [kitle, yatırım, kurucunun ünü, özel dağıtım, pazaryerindeki uzun mağaza geçmişi].

Bunlar taktik listesine girmez. Başka nedenlerle yine işe yaramayacak belirli taktikler Atlanacak taktikler altına gider.

## Taktikler

### 1. [Taktiğin adı]
- **Kanıt:** [Gözlem/Çıkarım, bağlantılar; kırılmadan önce mi sonra mı; ivme farkı]
- **Açığın:** [açık tablosundan]
- **Yürüten:** [skill] · **Sürdüren:** [döngü veya "tek seferlik"]
- **Emek:** [bir gün / bir hafta / bir çeyrek] · **İlk sonuç:** [süre] · **İzle:** [ölçüt] · **Deneme maliyeti:** [TL]
- **Mevzuat kontrolü:** [gerekiyorsa `pazarlama:pazarlama-mevzuati` içindeki ilgili dosya; hukuki tavsiye değildir]
- **İstem:**
  > `pazarlama:[skill]` skill'ini kullan. [Tek cümlede kanıt.] [Kullanıcının somut sürümü.] [İçerik taktiğinde formül veya marka üslubu.] [Ölçüt ve ne zaman kontrol edileceği.]

## Atlanacak taktikler

- **[Taktik]:** [neden: zayıf kanıt veya sende olmayan bir şeye dayanıyordu]

## 14 günlük başlangıç

| Gün | Yap | Skill |
|---|---|---|
| 1 | | |
| 14 | [ölçütü] kontrol et | |

## Yöntem notları

- **Kaynaklar ve çekim tarihleri:**
- **Engellenen veya bulunamayan:**
- **Okunamayan görseller:**
- **Açılan hesaplar ve alınan demolar:** [tarihleriyle, kimin adına]
- **Kullanım koşulları nedeniyle atlanan adımlar:**
- **Kullanılmayan komutlar:** [ör. `filings`, `cfpb`, `fdic` yalnız ABD şirketlerinde çalıştığı için; yerine kullanılan Türkiye kaynakları]
- **Sektör rehberi:** [kullanılan rehber, ör. `sektorler/e-ticaret-dtc.md`, veya "kullanılmadı"]
- **Çıkarım iddiaları:**
- **Veri maliyeti:** [toplam ve aşama başına, sağlayıcının para biriminde]
```

---

## İzleme raporu şablonu

`buyume-analizleri/<rakip-kisa-ad>/izleme-<YYYY-AA>.md`:

```markdown
# [Hedef]: Yeni Hamleler, [Ay Yıl]

[Önceki tarih] tarihli günlükle karşılaştırıldı.

| Tarih | Kanal | Hamle | Etiket + bağlantı | Bir taktiği değiştiriyor mu? | Devredilecek |
|---|---|---|---|---|---|

[Veya: "Bu ay yeni hamle yok."]
```

## Zayıf ve güçlü taktikler

| Zayıf | Güçlü |
|---|---|
| "LinkedIn'de daha çok paylaş" | "`pazarlama:sosyal-medya` skill'ini kullan: her pazartesi haftalık kayıt sayını tek rakamlı bir kart olarak paylaş; [Hedef]'in en iyi 8 LinkedIn gönderisinin 6'sının arkasındaki biçim bu" |
| "SEO yap" | "`pazarlama:programatik-seo` skill'ini kullan: `/sablonlar/[kullanim-alani]` sayfaları kur; [Hedef]'in marka dışı trafiğinin ~%41'inin arkasındaki aile bu" |
| "Viral ol" | "`pazarlama:tavsiye-programi` skill'ini kullan: ücretsiz plan çıktılarına kaldırılabilir bir '[Ürün] ile yapıldı' bağlantısı ekle; bağlantı aynı şablonu açan bir kayıt sayfasına gitsin" |
| "Trendyol'da büyü" | "`pazarlama:pazaryeri-listeleme` skill'ini kullan: [Hedef]'in değerlendirme sayısının en hızlı arttığı üç ürün kartındaki başlık ve görsel kalıbını kendi ilk 10 ürününe uygula; değerlendirme ve dönüşümü 30 gün izle" |
