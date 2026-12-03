# Google RSA Çıktı Kuralları

Kullanıcı Google Ads için RSA (Responsive Search Ad; Google'ın Türkçe arayüzünde "duyarlı arama ağı reklamı") istediğinde çıktı bu platform sınırlarına ve yapı şartlarına **uymak zorundadır**. Bunları ihlal eden hiçbir RSA'yı çıktı olarak verme.

## Karakter sınırları (Google'ın resmî belgelerine göre)

| Alan | Sınır | Kaynak |
|---|---|---|
| Başlık | En az 3, en fazla **15** adet; her biri en fazla **30 karakter** | [Google Ads: duyarlı arama ağı reklamları hakkında](https://support.google.com/google-ads/answer/7684791?hl=tr) |
| Açıklama | En az 2, en fazla **4** adet; her biri en fazla **90 karakter** | Aynı sayfa |
| Yol (path) | 2 alan; her biri en fazla **15 karakter** | Aynı sayfa |
| Reklam grubu başına RSA | En fazla **3 etkin** RSA | [Google Ads: hesap sınırları](https://support.google.com/google-ads/answer/6372658), İngilizce |
| Site bağlantısı metni | En fazla **25 karakter** | [Google Ads: site bağlantısı öğeleri](https://support.google.com/google-ads/answer/2375416?hl=tr) |
| Site bağlantısı açıklama satırları | İsteğe bağlı; kullanılırsa **iki satır birlikte**, her biri en fazla **35 karakter** | [Google Ads API: SitelinkAsset](https://developers.google.com/google-ads/api/reference/rpc/v25/SitelinkAsset), İngilizce |
| Açıklama metni (callout) | En fazla **25 karakter** | [Google Ads: açıklama metni öğeleri](https://support.google.com/google-ads/answer/6079510?hl=tr) |
| Ek açıklamalı snippet (structured snippet) değeri | 3-10 değer, her biri en fazla **25 karakter**; başlık Google'ın sabit listesinden ("Türler", "Markalar", "Hizmet kataloğu" vb.) | [Google Ads API: StructuredSnippetAsset](https://developers.google.com/google-ads/api/reference/rpc/v25/StructuredSnippetAsset), İngilizce; [Google Ads: ek açıklamalı snippet öğeleri](https://support.google.com/google-ads/answer/6280012?hl=tr) |

Sınırlar Google'ın 2026-11-30'da kontrol edilen sayfalarından alındı; Google bunları değiştirebilir, şüphede güncel sayfaya bak.

### Türkçe karakterler nasıl sayılır?

Google'ın RSA sayfasına göre yalnız **çift genişlikli dillerde (Korece, Japonca, Çince)** her karakter 2 sayılır; metin reklamları sayfası da sınırların bütün dillerde aynı olduğunu söyler ([Google Ads: metin reklamları hakkında](https://support.google.com/google-ads/answer/1704389), İngilizce). Türkçe çift genişlikli bir dil değildir; bu yüzden **ç, ğ, ı, İ, ö, ş, ü birer karakter sayılır** ve boşluklar, noktalama, rakamlar ve `%` işareti de sayıya dâhildir. Google Türkçe için ayrıca bir istisna yazmıyor; bu sonuç, belgede yalnız çift genişlikli dillerin ayrı sayılmasından çıkıyor. Kesin kontrol: Google Ads arayüzündeki karakter sayacı.

Sayarken iki tuzak:
- **Bayt sayan araçlar:** UTF-8'de Türkçe harfler 2 bayttır. Bayt sayan bir araç veya betik "kavrulmuş" kelimesini 10 sayar; Google 9 sayar. Karakter sayan bir işlev kullan (elektronik tabloda `LEN`/`UZUNLUK`, Python'da `len()`).
- **Ayrışık harfler:** Bazı kopyala-yapıştırlarda "İ" veya "ş" iki parçalı (harf + birleşen işaret) gelebilir. Saymadan önce metni NFC biçimine çevir (Python: `unicodedata.normalize("NFC", metin)`); Python'da `"İ".lower()` de iki karakterli bir sonuç verir, büyük/küçük harf dönüşümünü saymadan önce yapma.

## Diğer zorunlu kurallar

- **Başlıklar:** her RSA'da tam **15** başlık; her birini `1. ... (NN)` biçiminde, karakter sayısıyla yaz ki okur doğrulayabilsin.
- **Açıklamalar:** her RSA'da tam **4** açıklama, aynı biçimde sayılı.
- **Son URL:** var ve `https`.
- **Sabitleme (pinning):** sabitlenen konumları açıkça yaz. Kullanıcı istemedikçe varsayılan sabitlemesizdir; Google da sabitlemeyi çoğu reklamveren için önermiyor ve reklam gücünü etkileyebileceğini söylüyor (yukarıdaki RSA sayfası).
- **Reklam grubu sınırı:** kullanıcı 3'ten fazla RSA isterse onları reklam gruplarına dağıt.

## Zorunlu yan çıktılar (her RSA isteğinde)

1. **Reklam grubu yapısı**, `Reklam grubu yapısı:` etiketiyle: her reklam grubunun teması, hedef anahtar kelimeleri (eşleme türleriyle) ve hangi RSA'nın ona bağlı olduğu.
2. **Negatif anahtar kelime listesi**, `Negatif anahtar kelimeler:` etiketiyle: en az **8** giriş, kampanya düzeyi ve reklam grubu düzeyi ayrı. Negatifler yakın varyasyonları kapsamadığı için gereken yerde Türkçe ekli ve karaktersiz yazımları ayrı giriş olarak ekle ("iş ilanı" ve "is ilani"); ayrıntı [google-arama-rehberi.md](google-arama-rehberi.md). Canlı bir hesap için öneriyorsan negatifler arama terimleri raporuna dayanmalı ([denetim-korkuluklari.md](denetim-korkuluklari.md)); rapor yoksa bunları "yayın öncesi başlangıç listesi" diye etiketle.
3. **Site bağlantıları** (en az 4), **açıklama metinleri** (en az 4, her biri 25 karakteri geçmez), uygunsa **ek açıklamalı snippet'ler**.

## İddia ve sektör kuralları

- **Üstünlük ve karşılaştırma iddiaları:** "en iyi", "en ucuz", "1 numara", "Türkiye'nin lideri" gibi ifadeleri ve rakiple karşılaştırmayı yalnız belgelenebiliyorsa kullan; karşılaştırmalı reklamda rakibin adına ve markasına yer verme. Ayrıntı: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`. Hukuki tavsiye değildir.
- **İndirim ve "önceki fiyat":** `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`. Sahte aciliyet ("son 2 ürün" doğru değilse) yazma.
- **Sağlık hizmetleri (hekim, diş hekimi, klinik, estetik):** Türkiye'de sağlık hizmet sunumunda açık veya örtülü reklam yasaktır; hekimler ve sağlık kuruluşları arama motorlarında ve sosyal medyada ücretli, sponsorlu veya öne çıkarmaya yönelik kayıt yapamaz (yeni açılan kuruluş için kısa süreli bir istisna dışında) ve tanıtımda ücret, indirim, kampanya bilgisine yer verilemez; kurala aykırı tanıtımı yapanla paylaşan aynı derecede sorumludur (`pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 5). Bağlam dosyası bir sağlık işletmesini gösteriyorsa önce bu yasağı söyle; arama reklamını ancak işletme istisna kapsamındaysa ve hukukçu onayladıysa yaz, o durumda da güvenli varsayılanı uygula: başlık, açıklama, site bağlantısı ve açıklama metinlerinde üstünlük ("en iyi", "1 numara", "uzman kadromuzla lider"), sonuç vaadi ("garantili", "kesin çözüm", "%100", "acısız", "kalıcı sonuç"), önce-sonra iddiası ve başka hekim veya kliniklerle karşılaştırma kullanma. Nötr çerçeve kullan: "muayene", "randevu al", "değerlendirme", "bilgi al", "ikinci görüş". Kullanıcı bölge belirttiyse ilçe/il adını ekle ("Kadıköy", "Karşıyaka"). Yayından önce bir hukukçuya veya meslek kuruluşuna danışmasını söyle ve Google'ın sağlık politikasını kontrol et. Hukuki tavsiye değildir.
- **Dil:** metin Türkçe ise hitap (sen/siz) bağlam dosyasındaki "Marka sesi"nden alınır ve tüm RSA'larda aynı kalır.

## Çıktı sırası (zorunlu; uzun çıktı kesilirse en önemlisi kaybolmasın)

1. **Reklam grubu yapısı** (kısa)
2. **Negatif anahtar kelimeler** (en az 8, ZORUNLU; RSA'lardan ÖNCE yaz ki çıktı uzarsa düşmesin)
3. **Site bağlantıları** (en az 4)
4. **Açıklama metinleri** (en az 4)
5. **RSA1, RSA2, RSA3** (en büyük bölüm, en sonda; kesilirse zararı en az)

## Çıktı şablonu (zorunlu biçim)

```
Reklam grubu yapısı:
- RG1 [tema]: anahtar kelimeler (eşleme türleri) → RSA1, RSA2
- RG2 [tema]: ...

Negatif anahtar kelimeler:
  Kampanya düzeyi:
    - <kelime>
    - <kelime>
    (burada en az 4)
  Reklam grubu düzeyi:
    - RG1: <kelime>, <kelime>
    - RG2: <kelime>, <kelime>
    (burada en az 4 daha; TOPLAM en az 8)

Site bağlantıları (en az 4):
  - <metin (≤25)> | <açıklama 1 (≤35)> | <açıklama 2 (≤35)> | URL

Açıklama metinleri (en az 4, her biri ≤25):
  - <açıklama metni>

RSA1 [reklam grubu adı]
  Son URL: https://...
  Yol 1: ...   Yol 2: ...
  Başlıklar (15, her biri ≤30):
    1. <başlık> (NN)
    ...
    15. <başlık> (NN)
  Açıklamalar (4, her biri ≤90):
    1. <açıklama> (NN)
    ...
    4. <açıklama> (NN)
  Sabitleme: B1=yok; B2=yok; ...   (veya açık sabitlemeler)

RSA2 ...
RSA3 ...
```

## Örnek: kahve çekirdeği satan bir e-ticaret sitesi (RSA1)

Hayalî bir işletme; teklifler (taksit, havale indirimi, aynı gün kargo) yalnız gerçekten sunuluyorsa yazılır. Parantezdeki sayılar Google'ın saydığı karakter sayısıdır (Türkçe harfler 1); bu dosyadaki tüm örnekler yayımlanmadan önce betikle sayıldı.

```
Reklam grubu yapısı:
- RG1 Kahve çekirdeği: [kahve çekirdeği] tam, "taze kahve çekirdeği" sıralı → RSA1
- RG2 Filtre kahve: [filtre kahve] tam, "öğütülmüş filtre kahve" sıralı → RSA2
- RG3 Tadım seti ve abonelik: [kahve aboneliği] tam, "kahve tadım seti" sıralı → RSA3

Negatif anahtar kelimeler:
  Kampanya düzeyi:
    - nasıl yapılır
    - nasil yapilir
    - iş ilanı
    - is ilani
    - kahve makinesi
    - kapsül
  Reklam grubu düzeyi:
    - RG1: öğütülmüş, türk kahvesi
    - RG2: çekirdek, değirmen

Site bağlantıları:
  - Tadım seti (10) | 4 kökenden küçük paketler (25) | Hangisini seveceğini dene (25) | https://www.example.com/tadim-seti
  - Kahve aboneliği (15) | Her ay taze kavrulmuş paket (27) | İstediğin ay durdurabilirsin (28) | https://www.example.com/abonelik
  - Demleme rehberi (15) | Filtre, espresso ve French press (32) | Ölçüler ve öğütme ayarı (23) | https://www.example.com/demleme
  - Kargo ve teslimat (17) | 15.00'e kadar aynı gün kargo (28) | Kargo ücreti ve süreleri (24) | https://www.example.com/kargo

Açıklama metinleri:
  - Siparişten sonra kavrulur (25)
  - Peşin fiyatına 3 taksit (23)
  - Havalede %5 indirim (19)
  - Kavrum tarihi pakette (21)

Ek açıklamalı snippet (Türler):
  - Filtre kahve, Espresso, Tadım seti, Abonelik

RSA1 Kahve çekirdeği
  Son URL: https://www.example.com/kahve-cekirdegi
  Yol 1: kahve (5)   Yol 2: cekirdek (8)
  Başlıklar (15, her biri ≤30):
    1. Taze kavrulmuş kahve çekirdeği (30)
    2. Siparişten sonra kavruyoruz (27)
    3. Filtre ve espresso çekirdeği (28)
    4. Peşin fiyatına 3 taksit (23)
    5. Kavrum tarihi paketin üstünde (29)
    6. İstersen öğütüp gönderiyoruz (28)
    7. Tek kökenli kahve çeşitleri (27)
    8. 15.00'e kadar aynı gün kargo (28)
    9. Havale ile %5 indirim (21)
    10. 250 g ve 1 kg paketler (22)
    11. Demleme rehberi paketin içinde (30)
    12. Ayda bir paket, abonelikle (26)
    13. İzmir atölyemizde kavruluyor (28)
    14. Kahve çekirdeği siparişi ver (28)
    15. Tadım setiyle 4 kökeni dene (27)
  Açıklamalar (4, her biri ≤90):
    1. Çekirdekleri siparişten sonra kavurup 48 saat içinde kargoya veriyoruz. (71)
    2. Filtre, espresso veya French press için öğütme seç ya da çekirdek olarak al. (76)
    3. Peşin fiyatına 3 taksit, havalede %5 indirim. 15.00'e kadar sipariş aynı gün kargoda. (85)
    4. Hangi kahveyi seveceğini bilmiyorsan 4 kökenden küçük paketli tadım setiyle başla. (82)
  Sabitleme: hepsi sabitlemesiz
```

## Göndermeden önce öz denetim

Çıktıyı göndermeden önce bu listeyi uygula:

- [ ] Her RSA'da tam 15 başlık, tam 4 açıklama var.
- [ ] Her başlık ≤30, her açıklama ≤90, her yol ≤15 karakter; sayılar yazılı ve Türkçe harfler birer karakter sayıldı.
- [ ] Site bağlantısı metni ≤25, açıklama satırları ≤35 ve ikisi birlikte; açıklama metinleri ≤25.
- [ ] Negatif anahtar kelime listesi etiketli ve en az 8 giriş; ek ve karaktersiz yazım gereken yerde ayrı.
- [ ] Reklam grubu yapısı etiketli; reklam grubu başına en fazla 3 RSA.
- [ ] Üstünlük, karşılaştırma, indirim ve aciliyet iddiaları kanıtlı; sağlık işletmesiyse yasaklı ifadeler yok ve bölge adı gereken yerde var.
- [ ] Hitap tutarlı; uzun çizgi, art arda ünlem ve `pazarlama:metin-yazarligi` → `references/yapay-zeka-kokusu.md` listesindeki kalıplar yok.

Herhangi biri başarısızsa göndermeden önce yeniden yaz. Yarım RSA gönderme.
