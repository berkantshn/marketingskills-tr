# Kıyas Verileri ve Uzman Yöntemleri

Bu dosyadaki rakamlar orijinal pakete göredir. Kamuya açık soğuk e-posta kıyaslarının neredeyse hepsi gönderim, veri veya ajans hizmeti satan bir şirketten gelir ve her biri farklı ölçer (kimi otomatik cevapları cevap sayar, kimi saymaz). Çoğu ABD ağırlıklı ve İngilizce gönderimlerdir; Türkiye için yayımlanmış karşılaştırılabilir bir veri bulunamadı. Bunları aralık olarak kullan ve kendini kendi başlangıç değerinle kıyasla.

## Temel ölçütler

| Ölçüt | Ortalama | İyi | Çok iyi | Kaynak (orijinal pakete göre) |
|---|---|---|---|---|
| Cevap oranı | ~%3,4 | %5,5+ (üst çeyrek) | %10+ (üst onda bir) | Instantly, 2025 gönderimleri (2026'da yayımlandı) |
| Cevap oranı (sinyale dayalı, küçük segmentler) | | Statik liste oranının 2-3 katı | | 2025-26 araç veri kümelerinden çıkarım; %15-25 iddiaları doğrulanmamış |
| Cevapların 1. e-postadan gelen payı | ~%58 | | | Instantly 2026 |
| Ayarlanan toplantı | Kişilerin %0,5-1'i | %1-2 | %2,5+ | Reachoutly, Cleverly |
| Geri dönen e-posta | | %2'nin altı | %1'in altı | Posta sağlayıcısı önerileri; bkz. [teslim-edilebilirlik.md](teslim-edilebilirlik.md) |
| Spam şikâyeti | | %0,1'in altı | | Google gönderici yönergeleri (https://support.google.com/a/answer/81126) |

**Açılma oranını kullanma.** Apple Mail Gizlilik Koruması takip edilen e-postaları kendiliğinden "açar", birçok filtre takip pikselini spam sinyali sayar ve orijinal pakete göre büyük bir gönderici veri kümesinde açılma takibi kapatılınca cevap oranı yaklaşık iki katına çıktı. Cevapları, olumlu cevapları ve toplantıları ölç.

## Gerçekçi huni modeli

1.000 kişi → ~34 cevap (%3,4) → ~10-15 olumlu (cevapların %30-45'i) → ~5-8 toplantı → 1-2 müşteri. Statik listede kabaca **toplantı başına 100-200 kişi**; sinyale dayalı segmentlerde çoğu zaman 30-60 (yukarıdaki aralıklardan bir tahmin, ölçülmüş bir kıyas değil).

Türkiye'de B2B segmentler çoğu zaman dardır. Toplantı başına 100-200 kişi gerekiyorsa hedeflediğin pazarın gerçekte kaç şirketten oluştuğunu hesapla; liste bir iki dizide tükeniyorsa hacim değil hedefleme ve teklif üzerinde çalış.

## Performans kaldıraçları (etkiye göre)

Orijinal pakete göre:

1. **Kanca türü:** Zamanlama kancaları ("bu çeyrek", "lansmandan önce") toplantıda sorun kancalarından 3,4 kat iyi
2. **Kişiselleştirme derinliği:** %250'ye kadar daha fazla cevap
3. **Kısalık:** 25-75 İngilizce kelime en iyisi; 75 kelimenin altında %83 daha fazla cevap. Türkçede 50-70 kelimeyi üst sınır say
4. **Hedefleme kesinliği:** Kampanya başına 50 veya daha az kişi = 2,76 kat yüksek cevap oranı
5. **Takip stratejisi:** İlk takip %49 daha fazla cevap ekler
6. **Okunabilirlik:** İngilizcede 3.-5. sınıf okuma düzeyi = %67 daha fazla cevap. Türkçede karşılığı kısa cümle, günlük kelime, bürokratik edilgen yok
7. **Gönderim zamanı:** Perşembe %6,87 cevap oranıyla zirvede (ABD verisi; Türkiye'de kendin test et)

## Düşen etkinlik

Orijinal pakete göre cevap oranları %7-8'den (2020-2022) kabaca %3,5-5,8'e (2024-2025 veri kümeleri) düştü. Nedenler: gelen kutusu doygunluğu (haftada 10'dan fazla soğuk e-posta, alıcıların %20'si hiçbirinin ilgili olmadığını söylüyor), daha sıkı spam önlemleri (Google'ın şikâyet eşiği), yapay zekâ e-posta seli (daha çok hacim, daha az kalite sinyali). Yazım becerisi daha da önemli hâle geliyor; ortalama ile mükemmel arasındaki fark açılıyor.

## Kıdeme göre cevap oranları

Orijinal pakete göre:

- **Giriş düzeyi:** %8 cevap, %50 açılmayla en yüksek etkileşim
- **Üst yönetim:** Etkileşime girdiğinde diğerlerinden %23 daha sık cevap veriyor (%6,4'e karşı %5,2)
- **CTO'lar ve teknoloji yöneticileri:** %7,68 cevap
- **CEO'lar ve kurucular:** %7,63 cevap
- **Satış yöneticileri:** %6,60 (en çok hedeflenen rol, en yüksek doygunluk)

## Sektörlere göre fark

Orijinal pakete göre **en çok cevap verenler:** sivil toplum kuruluşları (%16,5+), hukuk (%10), eğitim teknolojisi (%7,8), kimya (%7,3), üretim (%6,1). **En az cevap verenler:** SaaS (%3,5), finansal hizmetler (%3,4), BT hizmetleri (%3,5).

Hukuk, finans, sağlık gibi düzenlenmiş meslek ve sektörlere satarken alıcının kendi tanıtım kurallarını da göz önünde tut (`pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md`; hukuki tavsiye değildir).

## En sık 15 hata (etkiye göre)

Orijinal pakete göre:

1. **Çok uzun.** E-postaların %70'i 10. sınıf okuma düzeyinin üzerinde. 75 kelimenin altında %83 daha fazla cevap
2. **Kendine odaklı.** "Sektörün lider firmalarından biri olarak..." satış sinyali verir. Ben/biz cümlelerini say
3. **Net değer önerisi yok.** Karar vericilerin %71'i ilgisiz e-postaları görmezden geliyor
4. **Genel şablonlar.** `{ad}` kişiselleştirme değildir; alıcılar hemen fark eder
5. **Özellik yığını.** "İyi satışçılar sorunla açar" (Lavender). Tek kanıt on özellikten iyidir
6. **Sahte kişiselleştirme.** Ayrıntısız "Paylaşımınıza bayıldım!" şeffaftır
7. **Çok erken çok şey istemek.** İlk e-postada 30 dakikalık görüşme = "ilk buluşmada evlenme teklifi"
8. **Baskıcı dil.** "Hemen harekete geçin" yığılması spam işaretlenmesini %67 artırıyor
9. **CTA yok.** Net bir sonraki adım yoksa ivme ölür
10. **"Konuyu hatırlatmak istedim" takipleri.** "Dönüş alamadım" toplantı ayarlamada %12 düşüş getiriyor
11. **Kitleye uymayan ton.** Kurucu, operasyon yöneticisi ve satış yöneticisi aynı tonla yazılmaz
12. **Jargon.** "Sinerji yaratan platformumuzu kaldıraç olarak kullanın" → "Daha çok toplantı ayarlamanıza yardım ediyoruz"
13. **Kanıtsız iddialar.** Kanıtsız "%300 daha fazla lead" şüphe uyandırır; Türkiye'de kanıtlanamayan iddia reklam mevzuatı riski de taşır (`references/reklam-ve-etkileyici.md`)
14. **Şirket başına çok fazla kişi.** 1-2 kişi = %7,8 cevap; 10+ kişi = %3,8
15. **Sahte aciliyet.** Sahte "Ynt:" / "İlt:" ve geri sayım sayaçları güveni yok eder

## Türkiye'de ton ayarı

Türkiye için ölçülmüş bir kıyas yok; aşağıdakiler nitel gözlemlerdir, kendi gönderimlerinle doğrula.

| Etken | Türkiye'de B2B |
|---|---|
| Hitap | Varsayılan "siz"; "Ad + Hanım/Bey" doğal. Girişim ve teknoloji çevrelerinde yalnız ad da kullanılır. Hitabı karıştırma |
| Ton | Kibar ama dolaysız. Aşırı resmî ("Sayın", "arz ederiz", "-mektedir") mesafe yaratır; aşırı laubali ("Selam dostum") güven kaybettirir |
| Uzunluk | Kısa. Telefonda okunacağını varsay |
| Kanıt | Tanınan yerli müşteri adı, pazaryeri veya entegrasyon ortaklığı, somut rakam. Yabancı vaka varsa Türkiye'ye uyarlanabildiğini göster |
| Kanal | İlk temastan sonra karşı taraf çoğu zaman telefona veya WhatsApp'a geçmek ister; geçişi onlar önersin, WhatsApp'tan soğuk yazma |
| Takvim | Bayram tatilleri, arife ve köprü günleri, yılbaşı haftası, yaz izinleri. Diziyi bunlara denk getirme |
| Karar süreci | Küçük ve orta işletmelerde karar çoğu zaman şirket sahibindedir; kurumsal şirketlerde satın alma birimi ve onay zinciri devreye girer. Rolü buna göre seç |

### Yurt dışına gönderiyorsan

Orijinal pakete göre:

| Etken | ABD | Birleşik Krallık | Almanya/DACH | İskandinavya |
|---|---|---|---|---|
| Ton | Dolaysız, rahat | Kibar, profesyonel | Kesin, veriye dayalı | Olgulara dayalı, eşitlikçi |
| Uzunluk | Kısa, net | Daha uzun, içgörüyle | Ayrıntıya önem veren | Kısa ama dolu |
| Kanıt | Sonuç rakamları | Araştırmaya dayalı güvenilirlik | Teknik kesinlik | Ortak değerler |

Kuzey Amerika %4,1, Avrupa %3,1, Asya-Pasifik %2,8 cevap oranı. ABD'de daha kısa ve dolaysız diziler daha iyi çalışıyor; Birleşik Krallık daha çok içgörü ve kişilik istiyor. Yasallık tondan önce gelir: Orijinal pakete göre Almanya ve Avusturya, B2B dâhil reklam e-postası için önceden rıza istiyor. Hedef ülkenin kuralını yerel bir hukukçuyla doğrula ([ticari-ileti-ve-kvkk.md](ticari-ileti-ve-kvkk.md) → "Yurt dışına gönderiyorsan").

## Uzman yöntemleri (global)

Orijinal paketin özetlediği yöntemler; hepsi ABD pazarından, İngilizce kaynaklardan gelir.

| Uzman | Temel yöntem | En uygun |
|---|---|---|
| Alex Berman | 3C: Övgü → Vaka → CTA | Yüksek tutarlı B2B hizmetler, ajanslar |
| Josh Braun | "Ayıyı dürtmek": görünmeyen sorunları ortaya çıkaran tarafsız sorular | Empatiye dayalı danışmanlık satışı |
| Kyle Coleman | Sistemli araştırma + ölçekte yapay zekâ kişiselleştirmesi | Toplu erişim ile derin kişiselleştirme arasında köprü |
| Becc Holland | Psikografik kişiselleştirme, "Premise Buckets" | Kişiselleştirmeyi ilgililikle birleştirmek |
| Will Allred | Veriye dayalı koçluk, Fare Kapanı, Sade Vanilya | Her bağlam; evrensel çerçeveler |
| Justin Michael | 1-3 cümlelik aşırı kısalık, kendi sözlerinden alıntı | Ölçekte yüksek hızlı SDR ekipleri |
| Sam Nelson | Agoge Dizisi: 1. günde üçlü temas (e-posta + LinkedIn + arama) | Çok kanallı, katmanlı kişiselleştirme |

Sam Nelson'ın 1. gündeki üçlü teması Türkiye'de uygulanırken arama da ticari ileti kurallarına tabidir; temas planı için [cok-kanalli-temas-plani.md](cok-kanalli-temas-plani.md).
