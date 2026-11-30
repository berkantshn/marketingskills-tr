# Title Etiketleri

Hem sıralama hem tıklama için title yazmak ve denetlemek. Title, kontrol edebildiğin en güçlü sayfa içi alaka sinyalidir ve arama yapanın okuduğu ilk şeydir; bu yüzden iki işi vardır: sorguyla eşleşmek ve diğer dokuz sonuca karşı tıklamayı kazanmak.

## Sonuç sayfasından başla

Yazmadan önce sayfanın hedef sorgusunu Türkiye'den, Türkçe arayüzle ara. Zaten sıralanan title'lar üç şey söyler:
- **Google'ın ödüllendirdiği biçim:** liste, rehber, araç, ürün sayfası, karşılaştırma, kategori.
- **Arama yapanın görmeyi beklediği kelimeler:** "fiyatları", "modelleri", "en iyi", "ücretsiz", "şablon", "nasıl", "nedir", "vs", yıl, sayı.
- **Boşluk:** Her title'ın vaat ettiği ve hiçbirinin yapmadığı şey.

Biçime uy, beklenen kelimeleri kullan, boşlukta farklılaş. Her sonucun ürün kategorisi olduğu bir sorguda "nasıl yapılır" title'ı ne kadar iyi yazılırsa yazılsın kaybeder.

## Varsayılan yapı

```text
[Ana sorgu] + [bu sonucu tıklamaya değer kılan şey] + [marka, işe yarıyorsa]
```

- **Önce sorgu.** İlk birkaç kelimede olsun; hem sıralama hem okurun göz taraması orada başlar.
- **Sonra tıklama nedeni:** bir sayı, somut bir sonuç, kapsam ("Shopify mağazaları için", "küçük işletmeler için"), güncellik, ticari bilgi ("ücretsiz kargo", "taksit seçenekleriyle"), biçim ("ücretsiz şablon").
- **Marka en sonda** ve yalnız yer hak ediyorsa. Bilinen bir marka tıklama getirir; bilinmeyen marka çoğunlukla kesilme riski getirir.
- **Uzunluk:** Google title için karakter sınırı koymuyor; sonuçlarda cihaz genişliğine göre keser ([title bağlantıları](https://developers.google.com/search/docs/appearance/title-link), İngilizce). Kesme piksel genişliğine göre olduğu için önemli kelimeleri ilk ~50 karaktere koy. Türkçe ekler kelimeleri uzatır ("kadın çantası modelleri ve fiyatları"); dolgu kelimeyi at.

## Sayfa türüne göre kalıp

Önce sayfa türünü seç, sonra kalıbı. Sonuç sayfası öyle göstermiyorsa iki kalıbı bir title'da karıştırma.

| Sayfa türü | Ne zaman | Kalıp |
|-----------|------|---------|
| Kategori (e-ticaret) | "[ürün grubu]", "[ürün] modelleri", "[ürün] fiyatları" | `[Ürün Grubu] Modelleri ve Fiyatları \| [Marka]` |
| Ürün (e-ticaret) | Marka + model, ürün kodu | `[Marka] [Model] [Ürün Adı] [Ana Özellik] \| [Mağaza]` |
| Ürün / özellik (SaaS) | Satılan şey için ticari sorgu | `[Kategori] Yazılımı: [Kitle] İçin \| [Marka]` |
| Fiyat sayfası | "[marka] fiyat", "[kategori] ücreti" | `[Marka] Fiyatları: Paketler ve Ücretler` |
| Karşılaştırma | "X mi Y mi", "X vs Y" | `[A] mı [B] mi? [Belirleyici fark]` |
| Alternatifler | "[rakip] alternatifleri" | `[Rakip] Alternatifi [N] Uygulama ([Yıl])` |
| Liste | "en iyi [şeyler]" | `[Kitle] İçin En İyi [N] [Şey] ([Yıl])` |
| Nasıl yapılır | Görev sorgusu | `[Görev] Nasıl Yapılır?` veya `[Engel] Olmadan [Görev]` |
| Tanım | "[terim] nedir" | `[Terim] Nedir? [Kısa cevap]` |
| Rehber | Geniş konu | `[Konu]: [Kitle] İçin Adım Adım Rehber` |
| Şablon / araç | "[şey] şablonu", "[şey] hesaplama" | `Ücretsiz [Şey] [Şablonu/Hesaplayıcısı] ([Biçim])` |
| Sorun giderme | Hata veya sorun sorgusu | `[Sorun] Nasıl Çözülür?` veya `[Hata]: Ne Demek, Nasıl Düzelir?` |
| Uygulama tanıtımı | "[iş] uygulaması" | `[İş] Uygulaması: [Somut fayda] \| [Uygulama Adı]` |
| Yerel hizmet | "[il/ilçe] [hizmet]" | `[İlçe] [Hizmet] \| [İşletme Adı]` (yalnız o bölgede gerçekten hizmet veriliyorsa) |

"Ücretsiz", yıl veya sayıyı yalnız sayfa bunu karşılıyorsa kullan. 2024'ten beri güncellenmemiş sayfada "2026" title'ı, içeriğin bozduğu bir sözdür; Google da yıl gibi güncelliğini yitirmiş title'ları değiştirebiliyor (aynı belge).

## Seti tutarlı tut

- **Title, H1, URL slug'ı ve meta description** aynı konuyu anlatmalı. Aynı kelimeler olmak zorunda değil, ama title'dan sayfaya geçen okur yanlış yere geldiğini düşünmemeli.
- **Her title benzersiz.** Yinelenen title'lar alakayı böler ve genellikle bir şablonun her yere aynı metni yazdığını gösterir (altyapı şablonlarını kontrol et).
- **Title'ın dili sayfanın diliyle aynı.** Google, sayfanın ana dili ve yazı sistemiyle uyuşan bir title göstermeye çalışır; Türkçe sayfada İngilizce title değiştirilebilir (aynı belge).
- **Slug'ı yıl veya sayı peşinde değiştirme.** Title'ı değiştir; URL'yi ve aldığı bağlantıları olduğu gibi bırak.
- **Büyük harf:** Marka kılavuzu başka bir şey demiyorsa cümle düzeni veya her kelimenin ilk harfi büyük kullanılabilir; ama sitede tek biçim olsun. Tamamen büyük harfli title'dan kaçın; kullanılacaksa Türkçe büyük harf kuralıyla ("İNDİRİM", "INDIRIM" değil).

## Google title'ı değiştirir

Google, sonuçlarda title etiketi yerine kendi seçtiği metni gösterebilir. Bunun için sayfanın ana görsel başlığını, H1 gibi başlıkları, `og:title`'ı, sayfadaki belirgin metni, sayfaya gelen bağlantıların metnini ve `WebSite` yapısal verisini kullanabilir ([title bağlantıları](https://developers.google.com/search/docs/appearance/title-link), İngilizce). Belgedeki başlıca nedenler:
- **Yarım title:** Title'ın bir kısmı eksik (ör. yalnız "| Mağaza Adı").
- **Eskimiş title:** Her yıl tekrarlanan içerikte title'daki yıl güncellenmemiş.
- **Yanlış title:** Title sayfanın gerçekte ne anlattığını yansıtmıyor.
- **Mikro kalıp metin:** Bir grup sayfada aynı kalıp metin tekrar ediyor (ör. tüm ilçe sayfalarında aynı title).
- **Net ana başlık yok:** Birden çok büyük başlık var, hangisinin ana başlık olduğu anlaşılmıyor.
- **Dil veya yazı sistemi uyuşmazlığı:** Title'ın dili sayfanın ana içeriğinden farklı.
- **Site adı tekrarı:** Sonuçta zaten gösterilen site adı title'da tekrar ediyorsa çıkarılabilir.

Ayrıca anahtar kelime yığını ve tekrarlanan kalıp metin ("| Marka | Marka Blog | Ana Sayfa") ile "Ana Sayfa", "Ürünler", "Başlıksız" gibi genel title'lar sık değiştirilir.

Search Console'da veya canlı aramada yazdığından farklı bir title görüyorsan bunu sinyal say: title'ı sıkılaştır ve H1 ile hizala.

## Düşük tıklama oranını düzeltmek

İlk beşte olup aynı konumdaki diğer sayfalarına göre tıklama oranı belirgin biçimde düşük olan sayfanın sorunu içerik değil, title veya meta description'dır. Çevresindeki sonuçlarla karşılaştır ve şunun için yeniden yaz:
- Konuyu değil, somut sonucu veya cevabı söyle
- Arama yapanın elediği niteliği ekle (kitle, platform, fiyat, biçim, teslim)
- Anlam katmadan uzunluk katan kelimeleri at ("Nihai", "Kapsamlı Rehber", "Her Şey")

Her seferinde tek sayfayı değiştir ve başlangıç tıklama oranını kaydet ki kazanç neye bağlı anlaşılsın. Değerlendirmeden önce 3-4 hafta bekle. Search Console verisini karşılaştırırken veri anormallikleri sayfasını kontrol et (bkz. [ilk-sayfaya-tasima.md](ilk-sayfaya-tasima.md)).

## Sık düzeltmeler

| Sorun | Önce | Sonra |
|---------|--------|-------|
| Hiçbir şey söylemiyor | `Ana Sayfa` | `Serbest Çalışanlar İçin Ön Muhasebe Programı \| Örnek` |
| Şişkin | `E-posta Teslim Edilebilirliği Hakkında Bilmeniz Gereken Her Şeyi Anlatan Nihai ve Kapsamlı Rehber` | `E-posta Teslim Edilebilirliği: Gelen Kutusuna Düşmek İçin 12 Ayar` |
| Yanlış sayfa türü | `Sizinle Birlikte Büyüyen Paketler` | `Örnek Fiyatları: Paketler ve Ücretler` |
| Bilinmeyen markada önce marka | `Örnek \| Ajanslar İçin Proje Yönetimi` | `Ajanslar İçin Proje Yönetimi \| Örnek` |
| Sayfanın bozduğu söz | `Ücretsiz CRM Şablonları` (tek şablon var, o da ücretli) | `Küçük Ekipler İçin CRM Şablonu (Google E-Tablolar)` |
| Kategori sayfası belirsiz | `Çantalar` | `Kadın Çanta Modelleri ve Fiyatları \| Örnek Mağaza` |
| Karaktersiz yazım doldurma | `Kadın Çanta - Kadin Canta - Bayan Çanta` | `Kadın Çanta Modelleri: Deri, Sırt ve Omuz Çantası` |
| Tüm ilçelerde aynı kalıp | `Klima Servisi \| Örnek` (her ilçe sayfasında) | `Kadıköy Klima Servisi: Aynı Gün Bakım \| Örnek` (yalnız gerçekten hizmet verilen ilçe ve gerçek koşulla) |

## Toplu denetim

Tarama dışa aktarımından (URL, title, H1, uzunluk, dizine eklenebilirlik) ve varsa sayfa başına Search Console sorgularından çalış. Değişiklikleri sahibinin satır satır onaylayabileceği bir tablo olarak ver:

```markdown
| Sayfa | Mevcut title | Önerilen title | Neden |
|------|---------------|----------------|--------|
| /fiyatlar | Sizinle Birlikte Büyüyen Paketler | Örnek Fiyatları: Paketler ve Ücretler | "örnek fiyat" sorgusuyla eşleşir |
```

Yalnız en önemli sayfalar (en çok gelir getirenler, ilk beşte olup tıklama oranı zayıf olanlar) için 2-3 seçenek ver. Uzun kuyruk için sayfa başına tek öneri, incelemeyi hızlı tutar. Altyapı title'ı şablonla üretiyorsa önce şablonu düzelt; tek tek sayfa düzeltmesi şablon sorununu çözmez.
