# Kreatif İnceleme Sayfası

Üretilen reklam konseptlerini bir müşterinin veya paydaşın **inceleyip seçmesi** için sunan, paylaşılabilir, kendi kendine yeten bir web sayfası: `INDEX.md`'nin görsel yükseltmesi. Markdown çıktıları operatör için kurulur; inceleme sayfası ise harcamayı onaylayacak kişi için. Her konsepti akış içi platform taslağı olarak gösterir, dönen (carousel) reklamları etiketli kare kare bir hikâye panosuna böler, metin varyasyonları arasında geçiş yaptırır ve neyin gerçek varlıklara dayandığını açıklar.

Şablon [assets/creative-review-template.html](../assets/creative-review-template.html) olarak gelir. Tek dosyadır: satır içi CSS ve JS, derleme yok, bağımlılık yok, ağ bağlantısı yok. Yerelde aç, herhangi bir statik barındırmaya koy (Vercel, Netlify, GitHub Pages) veya `.html` dosyasını doğrudan teslim et.

**Şablonun dili:** şablon orijinal paketten değiştirilmeden kopyalandı. Arayüz etiketleri İngilizcedir ("Creative review", "In-feed preview", "Storyboard · tap to jump", "Headline — tap to preview", "Primary text", "Destination", "Live data · real assets", taslak içinde "Sponsored", "Paid partnership with", "likes", "Like / Comment / Share", varsayılan çağrı "Learn more"); içindeki örnek veri de orijinalin İngilizce örnek markasıdır; teslim etmeden önce örnek `DATA`'yı tamamen kendi verinle değiştir, örnek markadan hiçbir metin veya görsel kalmasın. Kendi verini yazdığında konsept adları, başlıklar, metinler, kare etiketleri, çağrı ve dayanak satırı Türkçe görünür; sabit arayüz etiketleri İngilizce kalır. Türk bir müşteriye gönderirken bunu bir cümleyle söyle. Etiketleri Türkçeleştirmek istersen bu, kendi kopyanda yapacağın bilinçli bir kod değişikliğidir; render kodunu değiştirdiğin için aşağıdaki doğrulama adımını eksiksiz yap.

## Ne zaman üretilir?

- **Bir grubu onaya sunarken:** Mod 1 veya Mod 3 üretiminden sonra en iyi konseptleri `INDEX.md` yerine (veya yanında) bir inceleme sayfasında paketle. 50 konseptten 5'ini seçmek *görsel* bir karardır; müşteri karar vermek için markdown okumak zorunda kalmamalı.
- **Ortaklık veya ortak markalı (whitelist) iş birliği önerirken:** kaynak kalıbın kurulduğu biçim. Ortağa reklamın her hesap adı altında tam olarak nasıl görüneceğini, yayın mekaniğini adım adım göster.
- **Aylık takvim incelemesinde** (Mod 4): takvimdeki konseptleri göster ki hesap durumu kararı ve seçim tek bağlantı üzerinden verilsin.

Tek bir başlık değişikliği veya hızlı bir iç kontrol için üretme; markdown çıktısı daha hızlı. Senin dışında bir insanın seçmesi gerektiğinde inceleme sayfasına uzan.

## Nasıl kurulur?

Şablon bütünüyle dosyanın üst kısmındaki bir JSON bloğundan çizilir: `<script type="application/json" id="review-data">`. Bu bloğu ürettiğin konseptlerle doldur; sekmeler, önizlemeler, hikâye panosu, metin paneli kendiliğinden oluşur. Veri bloğunun altındaki render koduna dokunmazsın. Aşağıdaki açıklamalı model okunabilirlik için `//` yorumlarıyla gösterildi; **dosyanın kendisi katı JSON'dur**: yorum yok, sondaki virgül yok (bkz. "Veriyi güvenle doldurmak").

### Veri modeli

Aşağıdaki örnek hayalî bir kahve markasıdır; gerçek bir proje değildir.

```jsonc
{
  project: {
    brand: "Örnek Kahve",            // zorunlu
    agency: "Ornek Ajans",          // isteğe bağlı: ortak marka satırını ve varsayılan hesap adı yedeğini ekler
    date: "2026-11-30",             // isteğe bağlı
    note: "Efsane Cuma öncesi Instagram konseptleri"   // isteğe bağlı, tek satır bağlam
  },
  platforms: ["instagram", "facebook"],   // sunulacak önizlemeler; ilki varsayılan. Desteklenen: instagram, facebook
  concepts: [                              // her konsept stratejik bir AÇIdır (SKILL.md, "Adım 1: Açıları belirle")
    {
      name: "Kavrum Tarihi Kanıtı",        // zorunlu: açının adı
      tagline: "Önce fincan, sonra paketteki tarih",   // konsepti ayıran tek satır
      handles: [                            // isteğe bağlı. 1 kayıt = normal paylaşım; 2 = hesap adı geçişi
        { name: "ornekkahve", partner: "Ücretli ortaklık: ornekuretici", initials: "OK" },
        { name: "ornekuretici", partner: "Ücretli ortaklık: ornekkahve", initials: "OU" }
      ],
      frames: [                             // 1 kare = tekil reklam; çok kare = dönen reklam hikâye panosu
        {
          label: "Kanca",                   // karenin anlatıdaki görevi
          prompt: "Sabah ışığında buharı tüten filtre kahve, paketin üstünde kavrum tarihi",  // görsel tarifi (görsel yoksa yer tutucu olarak gösterilir)
          image: "images/kavrum-01.png",    // isteğe bağlı: yerel yol/dosya adresi veya data URI; yalnız metin konseptlerde çıkar
          headline: "Kahvenin ne zaman kavrulduğunu paketten oku.",  // isteğe bağlı kare bindirmesi
          headlineTheme: "dark"             // isteğe bağlı: "dark" (varsayılan, beyaz yazı) veya "light" (açık görsel üstünde koyu yazı)
        }
        // … kare başına bir nesne
      ],
      headlines: [                          // seçilebilir varyasyonlar; seçilen, önizlemede 1. karenin üstüne biner
        "Kahvenin ne zaman kavrulduğunu paketten oku.",
        "Çekirdeği siparişten sonra kavuruyoruz, tarihi paketin üstünde.",
        "Tazeliği tahmin etme, tarihe bak."
      ],
      primaryText: "Ana metin / gövde metni.",
      likes: "1.240",                       // isteğe bağlı: Instagram beğeni sayısı; çıkarırsan sayı görünmez. Yalnız gerçekse yaz
      destination: { url: "www.example.com/kahve", cta: "Satın al", offer: "Peşin fiyatına 3 taksit" },
      rollout: {                            // isteğe bağlı: reklamın nasıl yayınlanacağı (ortaklık, yayın planı)
        title: "Ortaklık reklamı nasıl yayınlanır",
        steps: ["1. adım", "2. adım", "…"]
      },
      grounding: "Bu konseptte neyin gerçek olduğu: zorunlu açıklama. Aşağıya bak."
    }
    // … 2-4 konsept en verimli aralık; fazlasında sekmeler karar olmaktan çıkar
  ]
}
```

`partner` alanı veridir: Türkçe yazabilirsin. Instagram'daki gerçek görünüme yakın olsun istiyorsan platformun Türkçe arayüzündeki ifadeyi kontrol ederek yaz. `handles` verilmezse şablon İngilizce "Paid partnership with ..." veya "Sponsored" yazar. Ortaklık reklamında yayımlanacak paylaşımın kendisinde "Reklam" veya "Tanıtım" ibaresi gerekir; ayrıntı `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (hukuki tavsiye değildir).

`offer` alanına yazdığın indirim, taksit ve "ücretsiz" ifadeleri yayımlanacak reklamla aynı kurallara tabidir: indirimde önceki fiyat kuralı için `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`, taksitte toplam fiyat ve KDV dâhil TL fiyat için `references/reklam-ve-etkileyici.md`. Onaya giden sayfa, yayına gidecek iddiayı taşır.

### Kare panosu = dönen reklamın anlatı yayı

Bir konseptin `frames` dizisi onun hikâye panosudur. Her kareyi içeriğiyle değil, *yaptığı işle* etiketle: `Kanca`, `Problem`, `Sonuçlar`, `Çağrı`. Bu, dönen reklam çerçeveleriyle aynı anlatı yayı düşüncesidir: kanıt öncelikli bir konsept kelimenin tam anlamıyla Kanca → Problem → Mekanizma → Sonuçlar → Bağlam → Çağrı'dır. Beş yeniden kullanılabilir dönen reklam yayı (değer yığını, problem-kanıt, ipucu listesi, isyan seslenmesi, demo turu) için `pazarlama:sosyal-medya` (henüz yayımlanmadıysa orijinal paketteki `social`) içindeki carousel çerçeveleri referansına bak ve kareleri yazmadan önce açıya uyan yayı seç.

### Görseller ve yer tutucular

Her kare iki biçimden biriyle çizilir:
- **`image` verildi:** gerçek kreatif (Mod 3'teki `images/` klasöründen veya bir data URI) kareyi doldurur.
- **`image` yok:** karenin `label` ve `prompt` alanlarını gösteren biçimli bir yer tutucu çıkar. Metni ve görsel tarifi hazır ama henüz görsele dönüştürülmemiş konseptler için amaçlanan durum budur: inceleme sayfası görseller yokken de işe yarar, doldukça da işe yaramaya devam eder.

Uzak ve protokolden bağımsız (`//` ile başlayan) görsel adresleri, tarayıcının normalleştirdiği yazımlar dâhil engellenir. Yetkili kreatif varlıkları yerel `images/` klasörüne indir ve barındırırken veya paylaşırken yolları göreli tut; barındırılan göreli varlıklar o barındırmadan yüklenmeye devam eder. Bu kısıtlama verilen görsel kaynakları içindir; HTML'de keyfî değişiklikler için bir koruma alanı veya barındırma sunucusu hakkında bir güvence değildir.

İnceleme sayfalarını yer tutucularla rahatça gönder; konsepti anlatırlar. Görseller üretildikçe değiştir.

## Dayanak: açıklama bloğu zorunlu

Her konsept bir `grounding` satırı taşımalı ve bu satır doğru olmalı. Bu, dayanaklı girdiler kuralının müşteriye görünen hâlidir: neyin gerçek olduğunu tam olarak söyle (hangi laboratuvar raporu, hangi müşteri yorumu, hangi ürün fotoğrafı) ve böylece neyin temsilî olduğunu da belli et. Örnek biçim: *"Kavrum tarihleri Örnek Kahve'nin Kasım 2026 üretim kayıtlarından. Görseller markanın kendi ürün fotoğrafları. Beğeni sayısı temsilîdir."*

Uydurma istatistiği, sahte test sonucunu veya stok görseli markanın kendi varlığı gibi asla sunma. Bir konseptin kanıtı henüz gerçek değilse dayanak satırı bunu söyler ("Gösterilen sonuçlar laboratuvar raporu gelene kadar temsilîdir"). Kurguyu olgu gibi aklayan bir inceleme sayfası, hiç olmamasından kötüdür.

Sayfada gerçek müşteri adı, fotoğrafı veya yorumu varsa bunlar kişisel veridir: kullanım izni olmadan koyma ve sayfayı herkese açık bir adreste barındırma; erişimi kısıtlı bir bağlantı kullan. KVKK için `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` (hukuki tavsiye değildir).

## Veriyi güvenle doldurmak

`DATA`, bir `<script type="application/json" id="review-data">` bloğunda durur. Bu blok çalıştırılabilir kod değil, durağan veridir (`JSON.parse` ile okunur); bir değer asla betik olarak çalışamaz. Yazarken iki kural:

- **Yalnız geçerli JSON:** çift tırnaklı anahtarlar ve metinler, yorum yok, sondaki virgül yok. (JSON bozuksa sayfa açık bir hata bandı gösterir; yazım hatası sessizce değil, gürültüyle başarısız olur.)
- **Her metin değerinde `<` karakterini `<` olarak kaçır.** Değerin içinde düz `</script>` geçerse veri bloğunu erken kapatır. JSON'u ajanlar yazdığı için bu kaçışı bütün metin değerlerine mekanik olarak uygula. Değerler render sırasında ayrıca HTML'ye göre kaçırılır; bu derinlemesine savunmadır, ama asıl önemli olan kaynak düzeyindeki kaçıştır, onu yap.

Türkçe karakterler (ç, ğ, ı, İ, ö, ş, ü) JSON'da olduğu gibi yazılabilir; dosya UTF-8 kaydedilmeli.

## Üretmek ve teslim etmek

1. `assets/creative-review-template.html` dosyasını grubun çıktı klasörüne `review.html` olarak kopyala (ör. `outputs/YYYY-AA-GG/review.html`).
2. `DATA` nesnesini gerçek projeyle değiştir: konseptler, kareler, metin, dayanak. Görsele dönüştürdüğün karelerin `image` yollarını doldur (klasör taşınabilir kalsın diye yollar html dosyasına göre göreli olsun).
3. Çizildiğini doğrula: tarayıcıda aç; her konsept sekmesine, iki platform ve hesap adı geçişine ve hikâye panosundaki her kareye tıkla. Türkçe karakterlerin bozulmadan göründüğünü kontrol et.
4. Teslim et: klasörü (html + `images/`) ver veya barındır. Müşteri bağlantısı için `vercel deploy` veya herhangi bir statik barındırma işe yarar; yerel varlıklı tek bir sayfadır.

İnceleme sayfasını markdown çıktılarının yerine değil, yanına koy: `INDEX.md` ve konsept dosyaları operatörün kaydı ve dayanak denetim izi olarak kalır; `review.html` onların üstüne kurulan onay yüzeyidir.

## Sık hatalar

- **Fazla konsept:** 2-4 sekme bir karardır; 10 sekme kimsenin bitirmediği bir menüdür. Sunmadan önce ayıkla.
- **Etiketsiz veya içeriğe göre etiketlenmiş kareler:** neyin göründüğüne göre (`Tablo ekran görüntüsü`) değil, anlatıdaki işe göre (`Kanıt`) etiketle.
- **Eksik veya dürüst olmayan dayanak:** her konsept neyin gerçek olduğunu açıklar; temsilî kanıt temsilî diye etiketlenir.
- **Render kodunu düzenlemek:** her şey veriden çizilir; bir şey görünmüyorsa sorun JS'de değil, bir `DATA` alanındadır.
- **Mutlak görsel yolları:** çıktı klasörü sıkıştırılabilsin, taşınabilsin, olduğu gibi barındırılabilsin diye görsel yollarını göreli tut.
