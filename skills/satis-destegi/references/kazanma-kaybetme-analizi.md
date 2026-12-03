# Kazanma-Kaybetme Analizi

Satış sonuçlarını, neden ve kime karşı kazandığın ve kaybettiğinle ilgili kanıta çevirmek.

## Kaynaklar ve yanlılıkları

| Kaynak | Neye yarar | Düzeltilmesi gereken yanlılık |
|--------|------------|-------------------------------|
| CRM'deki kayıp nedenleri | Hacim, zaman içindeki eğilimler | Temsilci girer, çoğu zaman kapanışta; "fiyat", "zamanlama" ve "karar çıkmadı"ya kayar. Ürün eksikliğini nadiren adlandırır. |
| CRM'deki kazanma notları | Hangi segmentleri ve rakipleri yendiğin | İnce. Temsilciler neden kazandıklarını nadiren yazar. |
| Görüşme notları ve kayıtları | Alıcının satış sırasındaki kendi sözleri | Neyin söylendiğini gösterir, neyin karar verdirdiğini değil. Son aşama görüşmeleri keşiften daha önemlidir. |
| Alıcı görüşmeleri (kazanılan ve kaybedilen) | Gerçek karar ve kararı kimin verdiği | Küçük örneklem. Kaybedilen alıcılar nazik davranır; ayrıntı iste. |
| Ayrılan müşteri notları | Satıştan sonra ortaya çıkan eksikler | Rakibe geçmedikçe rakibe kayıp değildir. Ayrı tut. |

Kaynaklar çeliştiğinde temsilcinin özeti yerine alıcının sözlerini esas al. CRM'deki "fiyat" görüşmede çoğu zaman "o fiyata yeterince değer görmedik"e dönüşür. Türkiye'de "fiyat" kaydının arkasında vade, taksit veya ödeme şekli de çıkabilir; görüşmede ayrıca sor.

## Kodlama şeması

Her satışı bir **ana neden**, isteğe bağlı ikincil nedenler, destekleyen bir alıntı veya not ve kaynakla kodla.

| Kod | Ne zaman |
|-----|----------|
| Ürün uyumu | Eksik veya zayıf bir yetenek kararı belirledi. Yeteneğin adını yaz. |
| Fiyat / değer | Toplam maliyet veya algılanan değer kararı belirledi. Mutlak bütçe mi, fiyata göre değer mi, not et. |
| Ödeme şartları | Vade, taksit, ödeme şekli veya kur kaygısı kararı belirledi. Tutar değil şart. |
| Kurulum / değere ulaşma süresi | Kurulum emeği, süresi veya hizmet ihtiyacı kararı belirledi. |
| Güven / risk | Güvenlik, veri yeri ve KVKK, referanslar, şirket büyüklüğü veya tedarikçi riski kararı belirledi. |
| İlişki / süreç | Mevcut tedarikçiyle ilişki, destekçinin ayrılması, satın alma süreci veya daha iyi yürütülen bir satış süreci. |
| Zamanlama / karar çıkmadı | Alıcı kimseden almadı. Rekabette kayıp değildir. |

Kurallar:
- **Satış başına tek ana neden**, böylece sayılar satış sayısına eşit olur.
- **Kaynaksız neden yok.** Bir satışın yalnız CRM'de tek kelimelik nedeni varsa kodla ama düşük güvenli diye işaretle.
- **Kazanan rakibin adını yaz**, ya da "karar çıkmadı" veya "kendileri geliştirdi". Bir kez anıldı diye rakibi tahmin etme.

## Görüşme soruları

Karardan 2-4 hafta sonra sor. Mümkünse satışı yürüten temsilci dışında biri yapsın. Görüşme daveti tanıtım içermesin; görüşmeyi kaydedeceksen başta söyle ve onay al. Kayıt anonsu tek başına aydınlatma sayılmaz, tam aydınlatma metnine yönlendir; ispat amacı taşımayan araştırma kayıtları için ayrıca açık rıza almak güvenli yoldur, hukuki sebepleri hâlâ açık (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md` bölüm 15; `references/teyit-gerekenler.md`, "Görüşme ve çağrı kayıtları"); davet ve aydınlatma için `pazarlama:musteri-arastirmasi` → `references/gorusme-ve-anketler.md`. Hukuki tavsiye değildir.

- Değerlendirme nasıl başladı, anlatır mısınız? Ne tetikledi?
- Başka kimlere baktınız, kısa liste nasıl oluştu?
- Sonunda en önemli 2-3 ölçüt hangileriydi?
- Nerede öne çıktık? Nerede geride kaldık?
- Kararın döndüğü bir an oldu mu? Ne oldu?
- Tek bir şeyi farklı yapsaydık sonuç değişir miydi?
- Fiyat dışında ödeme şartları (vade, taksit, ödeme şekli) karara etki etti mi?

Kaybedilen satışlarda "fiyat"ın ötesine geç: "O fiyattan bizi seçmeniz için neyi görmeniz gerekirdi?" "Fiyatımız aynı olsaydı bizi seçer miydiniz?" diye sorma; nazik alıcılar evet der.

## Sonuçları okumak

- **Saymadan önce ayır:** rakibe, segmente, satış büyüklüğüne ve kaybedilen aşamaya göre.
- **Küçük örneklemde yüzde değil sayı ver.** "9'da 6" okura ne kadar güveneceğini söyler. "%67" bunu saklar.
- **Bir dilimde yaklaşık 5 satışın altı izlenecek bir işarettir.** Henüz rakip kartına bulgu olarak koyma.
- **Rekabetteki kayıpları "karar çıkmadı"dan ayır.** Hareketsizliğe kaybetmek, rakibe kaybetmekten farklı çözümler ister.
- **Kazanılanlara da bak.** Bir rakibe karşı kazanma nedenlerin, temsilcilerin o rakibe karşı öne çıkarması gerekenlerdir.

## Rapor biçimi

1. **Kapsam:** tarih aralığı, satış sayısı (kazanılan / kaybedilen / karar çıkmayan), kullanılan kaynaklar
2. **Ana bulgular:** 3-5 tane, her biri bir sayı, bir alıntı ve geçerli olduğu segmentle
3. **Rakibe göre:** bilinen yerlerde kazanma oranı, en sık kazanma nedenleri, en sık kaybetme nedenleri
4. **Güven notları:** hangi bulguların ince veya tek taraflı veriye dayandığı
5. **Eylemler:** rakip kartı güncellemeleri, yeni veya revize itiraz cevapları, keşif soruları, ürün eksikleri

Rapor iç belgedir; rakip adları ve alıcı alıntıları içerir. Alıntılarda alıcının adını yazma; şirketi ve rolü yeterli. Raporu müşteriye giden materyale dönüştürmeden önce reklam sınırına bak (`SKILL.md` → "Türkiye'de müşteriye giden materyal").

## Diğer materyalleri beslemek

| Bulgu | Gittiği yer |
|-------|-------------|
| Bir rakibi neden yeniyoruz | Rakip kartı, "Kazandığımız yer ve kimin için" |
| Bir rakibe neden kaybediyoruz | Rakip kartı, "Ne zaman çekilmeli" veya "Güçlü oldukları yer" |
| Tekrar eden itiraz | İtiraz kütüphanesi, işe yarayan cevapla |
| Tekrar eden ödeme şartı kaybı | Oyun kitabındaki ödeme seçenekleri ve yetki sınırları; fiyat yapısı için `pazarlama:fiyatlandirma` |
| Satışları belirleyen ölçütler | Keşif soruları |
| Tekrar eden eksik yetenek | Ürün ekibine, satış sayısı ve kaybedilen gelirle |
