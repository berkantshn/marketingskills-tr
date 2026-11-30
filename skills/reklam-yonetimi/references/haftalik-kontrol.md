# Haftalık Kontrol: Bir Kararla Biten Hesap İncelemesi

Tekrarlanan bir hesap kontrolü ancak birinin uygulayabileceği bir kararla biterse işe yarar. Kararsız bir metrik listesi rapor tiyatrosudur: herkes okur, hiçbir şey değişmez, işaret ettiği sorun para yakmaya devam eder.

Bu kontrolü her hesapta haftalık, etkin testi, yeni yayını veya yüksek günlük harcaması olan hesaplarda günlük çalıştır. Girdiler çekildikten sonra yaklaşık 15 dakika sürer. Neyin kanıt sayılacağını belirleyen [denetim-korkuluklari.md](denetim-korkuluklari.md) ile birlikte kullan.

## Girdiler

Her seferinde aynı girdileri, aynı karşılaştırma penceresi için çek (bu dönem ve önceki karşılaştırılabilir dönem; günlük kontrolde bugün ve son 7 gün). Aynı metrikleri **son 6-8 dönem** için de çek (haftalık kontrolde haftalar, günlük kontrolde haftanın aynı günleri). Bu aralık hesabın normal dalgalanmasıdır; aşağıdaki BEKLE kararı ona dayanır:

- Kampanya bazında harcama, bütçe ve harcama hızı
- Gösterim, tıklama, TBM, tıklama oranı, BGBM ve bütçe ile sıralama nedeniyle kaybedilen gösterim payı
- Dönüşümler, dönüşüm oranı, EBM veya ROAS ve dönüşüm değeri; her biri atıf penceresi adıyla
- Hesap lead topluyorsa CRM'den lead kalitesi veya sonraki sonuç; e-ticarette iade ve iptal oranı; WhatsApp'tan satış yapılıyorsa satışa dönen sohbet sayısı
- En çok harcayan reklamlar için sıklık ve tıklama oranı eğilimi
- Analitikten cihaza göre açılış sayfası dönüşüm oranı
- Dönem içindeki değişiklik geçmişi (kim neyi, ne zaman değiştirdi)

Bir girdi yoksa onu **EKSİK** diye işaretle ve devam et. Tahmin etme.

## Kontrol, sırasıyla

Yukarıdan aşağı çalış. Sıra önemlidir: listede yukarıdaki bir sorun aşağıdaki belirtileri açıklar; o yüzden sonuçlarının peşine düşmek yerine ilk gerçek nedende dur.

| # | Soru | Neye bakılır | Hareket ettiyse tipik neden |
|---|---|---|---|
| 1 | **Harcama değişti mi?** | Bütçeye göre harcama hızı, dolan günlük sınırlar, teslim sınırları, bütçe nedeniyle kaybedilen gösterim payı | Bütçe değişikliği, sınıra ulaşıldı, kampanya sınırlı, ödeme sorunu (kartın limiti, kur farkı) |
| 2 | **Trafik değişti mi?** | Tıklamalar, TBM, tıklama oranı, BGBM, yeni arama terimleri veya yerleşimler | Açık artırma baskısı, yeni bir rakip, eşleme türü kayması, bir yerleşimde sıçrama, kampanya dönemi (Efsane Cuma, bayram öncesi) |
| 3 | **Dönüşümler değişti mi?** | Dönüşüm oranı, EBM veya ROAS, dönüşüm değeri, lead kalitesi | Teklif değişikliği, mevsimsellik, lead kalitesinde düşüş, son günlerde atıf gecikmesi, stok tükenmesi |
| 4 | **Kreatif yoruldu mu?** | Sıklık, reklamın kendi tepesine göre tıklama oranı, harcamanın birkaç eskiyen reklamda yoğunlaşması | Kitle doygunluğu, dönüşümde yeni konsept yok |
| 5 | **Açılış sayfası bozuldu mu?** | Sayfa hızı, form veya ödeme hataları, mobil ve masaüstü dönüşüm oranı farkı | Bir yayın, bozuk form, render'ı engelleyen takip script'i, ödeme sayfasında 3D Secure hatası |
| 6 | **Takip bozuldu mu?** | Dönüşüm sayılarının analitik ve CRM/sipariş paneliyle karşılaştırması, olay eşleşme kalitesi, onay oranı, çevrimdışı aktarımlar | Etiket kaldırıldı, çift tetikleme, çerez bandı değişikliği, ödeme bildirimi (callback) çalışmıyor, aktarım işi başarısız |

Her hareketi değişiklik geçmişiyle karşılaştır. Bir bütçe düzenlemesinden, teklif stratejisi değişiminden veya yeni reklam yayınından sonraki gün hareket eden bir metrik büyük olasılıkla onun yüzünden hareket etti.

Dönüşüm gecikmesi olan her hesapta son günler dönüşümleri eksik sayar. Son birkaç günü eksik oku ve tek başlarına bir eğilim ilan etme. Havale/EFT ve kapıda ödemede satın alma tahsilatta sayılıyorsa gecikme daha uzundur.

**Bir dönemi bir dönemle karşılaştırmak eğilim değildir.** Geçen haftaya göre kötü görünen bir hafta çoğu zaman geçen haftanın olağandışı iyi olmasıdır. Bir performans metriği için BEKLE dışında bir karar vermeden önce bu dönemin son 6-8 döneme göre nerede durduğuna bak: aralığın içi normal dalgalanmadır; dışı ya da aynı yönde hareket eden üç veya daha fazla dönem, DÜZELT, TEST veya ARAŞTIR'a değer bir harekettir. Harcama, takip ve bozuk sayfa sorunları istisnadır: bunlar eğilim değil olgudur ve bir taban gerektirmez. Bir hedefe göre ölçülen açık durdurma eşikleri de öyledir, örneğin [meta-karar-sistemi.md](meta-karar-sistemi.md)'deki 1,5 × TCPL'nin üstündeki nitelikli lead başı maliyet: metrik kendi 6-8 dönemlik aralığında olsa bile hedefe göre tetiklenir, çünkü sürekli kötü bir reklam kendine göre normaldir. Meta karar sistemindeki kreatif yorgunluğu bantları (sıklık, maliyet ve tıklama oranı, kendi pencerelerine göre) ve kayan erişim korkuluğu da aynı nedenle muaftır: zaten tek dönem üzerinden değil haftalar üzerinden ölçerler.

Türkiye'de iki ek tuzak: TL maliyetler enflasyonla kendiliğinden artar (EBM'yi dönüşüm oranı ve ROAS'la birlikte oku), kampanya ve bayram haftaları da 6-8 dönemlik aralığı bozar (böyle bir haftayı tabana katma ya da geçen yılın aynı dönemine bak).

## Karar

Her kontrol hesap için **tam olarak bir** kararla biter (isteğe bağlı olarak hareket eden her kampanya için bir tane daha):

| Karar | Anlamı | Ne zaman |
|---|---|---|
| **BEKLE** | Hiçbir şeyi değiştirme; 24 saat sonra veya bir sonraki planlı kontrolde tekrar bak | Hareket son 6-8 dönemin aralığında (normal dalgalanma) ve üç dönemlik bir seri veya muaf bir eşik değil, örneklem çok küçük, kampanya öğrenmede ya da neden gecikme |
| **DÜZELT** | Bilinen, adı konmuş, çözümü bilinen bir sorun | Bozuk form, kazanan bir kampanyada sınırlanmış bütçe, onaylanmamış reklam, tetiklenmeyi bırakmış bir takip etiketi |
| **TEST** | Cevabı için para harcamaya değer bir hipotez | Denenecek yeni bir konseptle kreatif yorgunluğu, yeterli hacimle teklif stratejisi değişikliği, açılış sayfası varyantı |
| **ARAŞTIR** | Veriye henüz güvenilemez; performans hakkında karar mümkün değil | Dönüşümler platform, analitik ve CRM/sipariş paneli arasında uyuşmuyor; sayılar iş gerekçesi olmadan sıçradı; bir kaynak EKSİK |

Karar kuralları:

- **ARAŞTIR her şeyi yener.** Takip şüpheliyse, çözülene kadar hiçbir performans kararı geçerli değildir.
- **DÜZELT sorunu ve çözümü adlandırır.** "Performans düştü" bir DÜZELT değildir.
- **TEST hipotezi, metriği ve durdurma kuralını adlandırır.** Durdurma kuralı olmayan bir test, kimsenin seçmediği kalıcı bir değişikliğe dönüşür. Test tasarımı: `pazarlama:ab-testi` (henüz yayımlanmadıysa orijinal paketteki `ab-testing`).
- **BEKLE de gerekçe ister.** Neden beklediğini ve kararı neyin değiştireceğini söyle.
- **Hiçbir karar parayı kendi başına hareket ettirmez.** Bütçe, teklif, durum ve takip değişiklikleri onay için bir insana taslak olarak gider (mevcut durum → değişiklik → beklenen etki → geri alma).

Her karar üç kısa listeyle biter: **olgular** (veride olan), **hipotezler** (çıkarım) ve **eksik veri** (kararı neyin değiştireceği).

## Cuma özeti

Haftayı bir paydaşın bir dakikada okuyabileceği bir özetle kapat.

1. **Hedefe göre sonuçlar.** Hesap veya program başına bir satır; hedef EBM, ROAS veya satış/lead hedefine göre yeşil, sarı veya kırmızı.
2. **Ne hareket etti ve neden.** En çok hareket eden iki-üç kalem; her biri olası nedeni ve güven düzeyiyle (yüksek, orta, düşük).
3. **Gelecek haftanın kararları.** Her biri BEKLE, DÜZELT, TEST veya ARAŞTIR olarak etiketli, neden olduğuna dair tek satırla.

Kimsenin üzerinde işlem yapmayacağı metrikleri çıkar. Özette bir sayı varsa bir sonucu, bir nedeni veya bir kararı desteklemelidir. Bir sonucu sınırlayan her eksik veriyi adlandır ve parayı hareket ettiren her değişikliğin onay beklediğini açıkça belirt.

## Alışkanlığa dönüştürmek

Herhangi bir kısmını otomatikleştirmeden önce kontrolü iki hafta elle çalıştır. Elle yapılan turlar hangi girdilerin zor elde edildiğini ve hangi kararları tekrar tekrar verdiğini gösterir; otomasyonun ele alması gereken de budur. Zamanladığında, turlar arasında durum taşıyan tekrarlı kontroller için `pazarlama:pazarlama-donguleri` (henüz yayımlanmadıysa orijinal paketteki `marketing-loops`).

---

*Çerçevenin kaynağı: sıralı kontrol, dört kararlı yapı ve paydaş özeti orijinal pakete göre Marek Dąbrowski'nin "The Paid Ads Operator's Guide to Claude" (Adlume, 2026-07-16) çalışmasından yeniden ifade edilip bu skill'in korkuluklarına uyarlanmıştır.*
