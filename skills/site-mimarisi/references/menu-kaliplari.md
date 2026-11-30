# Menü Kalıpları

Farklı site türleri ve bağlamlar için ayrıntılı menü (navigasyon) kalıpları. Menü adları Türkçe yazıldı; adlandırma kuralları için SKILL.md → "Türkçe menü adlandırma".

---

## Üst menü

### Basit üst menü (4-6 öğe)

Uygun olduğu yer: küçük işletmeler, basit SaaS, portfolyo, uygulama tanıtım sitesi.

```
[Logo]   Özellikler   Fiyatlar   Blog   Hakkımızda   [CTA Düğmesi]
```

Kurallar:
- Logo her zaman ana sayfaya bağlanır
- CTA düğmesi en sağda ve görsel olarak ayrışır (dolu düğme, zıt renk)
- Öğeler önceliğe göre sıralanır (en çok ziyaret edilen önce)
- Bulunulan sayfa görsel olarak işaretlenir (alt çizgi, kalın yazı, renk)

### Mega menülü üst menü

Uygun olduğu yer: çok özellikli SaaS, kategorisi çok e-ticaret, büyük içerik siteleri.

```
[Logo]   Ürün ▾   Çözümler ▾   Kaynaklar ▾   Fiyatlar   Yardım   [CTA]
```

"Ürün" üzerine gelinince veya tıklanınca:

```
┌──────────────────────────────────────────────────────┐
│  Özellikler          Platform        Entegrasyonlar  │
│  ───────────         ─────────       ──────────────  │
│  e-Fatura            Güvenlik        Trendyol        │
│  Stok takibi         API             Hepsiburada     │
│  Raporlar            KVKK uyumu      iyzico          │
│  Cari hesap                          Kargo firmaları │
│                                                      │
│  [Tüm özellikleri gör →]                             │
└──────────────────────────────────────────────────────┘
```

E-ticarette aynı kalıp kategoriyle kurulur:

```
┌──────────────────────────────────────────────────────┐
│  Ayakkabı            Giyim           Aksesuar        │
│  ─────────           ──────          ────────        │
│  Spor Ayakkabı       Elbise          Çanta           │
│  Bot                 Pantolon        Kemer           │
│  Sandalet            Tişört          Şapka           │
│  [Tümünü gör]        [Tümünü gör]    [Tümünü gör]    │
│                                                      │
│  [Kampanya görseli: Yeni Sezon]                      │
└──────────────────────────────────────────────────────┘
```

Mega menü kuralları:
- En fazla 2-4 sütun
- Öğeleri mantıklı grupla (özellik alanı, kullanım alanı, kitle veya ürün türü)
- Altta bir "Tümünü gör" bağlantısı koy
- Mega menünün içine açılır menü yerleştirme
- Ad tek başına açık değilse öğenin altına kısa açıklama yaz
- Mega menüdeki bağlantılar düz HTML `<a href>` bağlantısı olsun; yalnız JavaScript ile oluşan bağlantıları arama motoru izleyemeyebilir

### Bölünmüş menü

Uygun olduğu yer: hem tanıtım hem ürün menüsü olan uygulamalar.

```
[Logo]   Özellikler   Fiyatlar   Blog        [Giriş Yap]   [Ücretsiz Dene]
├── Tanıtım menüsü (solda) ──────┘          └── Hesap menüsü (sağda) ─────┤
```

Sağ taraf giriş ve kayıt işlemlerini, sol taraf sayfa gezinmesini taşır.

---

## Alt bilgi (footer)

### Sütunlu alt bilgi (standart)

Uygun olduğu yer: çoğu site. Bağlantıları 3-5 konulu sütuna ayır.

```
┌────────────────────────────────────────────────────────────────┐
│                                                                │
│  Ürün            Kaynaklar         Kurumsal       Yasal        │
│  ─────           ──────────        ─────────      ─────        │
│  Özellikler      Blog              Hakkımızda     KVKK Aydın-  │
│  Fiyatlar        Rehberler         Kariyer        latma Metni  │
│  Entegrasyonlar  Şablonlar         İletişim       Çerez        │
│  Yenilikler      Müşteri hikâyeleri Basın         Politikası   │
│  Güvenlik        Webinarlar        İş ortakları   Kullanım     │
│                                                   Koşulları    │
│                                                                │
│  [Logo]  © 2026 Şirket Ünvanı                                  │
│  Sosyal: [Instagram] [LinkedIn] [YouTube] [X]                  │
│  [Çerez tercihleri]                                            │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

### E-ticaret alt bilgisi

```
┌────────────────────────────────────────────────────────────────┐
│  Yardım              Kurumsal        Yasal                     │
│  SSS                 Hakkımızda      KVKK Aydınlatma Metni     │
│  Kargo ve Teslimat   İletişim        Çerez Politikası          │
│  İade ve Değişim     Kariyer         Mesafeli Satış Sözleşmesi │
│  Sipariş Takibi      Mağazalarımız   Ön Bilgilendirme Formu    │
│                                      Üyelik Sözleşmesi         │
│                                                                │
│  Müşteri hizmetleri: [telefon]  [WhatsApp]                     │
│  Ödeme: [kart logoları] [taksit] [havale/EFT] [kapıda ödeme]   │
│  [Logo]  © 2026 Şirket Ünvanı  ·  [Çerez tercihleri]           │
└────────────────────────────────────────────────────────────────┘
```

Hangi yasal sayfanın gerektiği ve nereden bağlantı alacağı: SKILL.md → "Türkiye'de yasal sayfalar". İletişim ve satıcı bilgilerinin ana sayfadan doğrudan ulaşılabilir olması gerekir: `pazarlama:pazarlama-mevzuati` → `references/pazaryeri-ve-vergi.md` (hukuki tavsiye değildir).

### Sade alt bilgi

Uygun olduğu yer: basit siteler, açılış sayfaları.

```
┌────────────────────────────────────────────────────────────────┐
│  [Logo]                                                        │
│  © 2026 Şirket  ·  KVKK  ·  Çerezler  ·  İletişim              │
└────────────────────────────────────────────────────────────────┘
```

Açılış sayfasında form varsa aydınlatma metni bağlantısı alt bilgide değil, formun hemen yanında olmalı.

### Genişletilmiş alt bilgi

Uygun olduğu yer: alt bilgiyi SEO için kullanan siteler (karşılaştırma sayfaları, hizmet bölgeleri, kaynak bağlantıları).

```
┌────────────────────────────────────────────────────────────────┐
│  Ürün        Kaynaklar    Karşılaştırma      Kimler için       │
│  Özellikler  Blog         Rakip A ile        Kafeler için      │
│  Fiyatlar    Rehberler    Rakip B ile        Butikler için     │
│  API         Şablonlar    Rakip C ile        Ajanslar için     │
│                                                                │
│  Entegrasyonlar           Çok okunanlar                        │
│  Trendyol    iyzico       e-Arşiv fatura nasıl kesilir?        │
│  Hepsiburada PayTR        Stok sayımı rehberi                  │
│                           Şablon: Cari hesap ekstresi          │
│                                                                │
│  [Logo]  © 2026  ·  KVKK  ·  Çerezler  ·  Kullanım Koşulları   │
└────────────────────────────────────────────────────────────────┘
```

Karşılaştırma sayfalarında rakip markasını kullanma ve karşılaştırmalı reklam kuralları için `pazarlama:karsilastirma-sayfalari` (henüz yayımlanmadıysa orijinal paketteki `competitors`) ve `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (hukuki tavsiye değildir).

---

## Kenar menüsü

### Dokümantasyon kenar menüsü

Açılıp kapanan bölümleri olan kalıcı sol menü.

```
Başlangıç
  ├── Kurulum
  ├── Hızlı başlangıç
  └── Yapılandırma

Kılavuzlar
  ├── Kimlik doğrulama
  ├── Veri modelleri
  └── Yayına alma

API başvurusu
  ├── REST API
  │   ├── Kullanıcılar
  │   ├── Projeler
  │   └── Webhook'lar
  └── GraphQL

Örnekler
  ├── Next.js
  ├── Laravel
  └── Python

Sürüm notları
```

Kurallar:
- Bulunulan sayfa vurgulanır
- Bölümler açılıp kapanır (etkin bölüm varsayılan olarak açık)
- Menünün üstünde arama
- İçerik alanının altında "Önceki / Sonraki" gezinmesi
- Kaydırırken sabit kalır

### Blog kategori kenar menüsü

```
Kategoriler
  ├── SEO (24)
  ├── E-ticaret (18)
  ├── İçerik (15)
  ├── Reklam (12)
  └── Analitik (9)

Çok okunanlar
  ├── Kategori sayfası SEO rehberi
  ├── Açılış sayfası hazırlama
  └── GA4 kurulumu

Bülten
  └── [E-posta kayıt formu + aydınlatma metni bağlantısı]
```

---

## İçerik haritası (breadcrumb)

### Standart biçim

```
Ana sayfa > Özellikler > Stok takibi
Ana sayfa > Blog > SEO > Anahtar kelime araştırması nasıl yapılır?
Ana sayfa > Kadın > Ayakkabı > Spor Ayakkabı
```

Kurallar:
- Ayraç: `>` veya `/` (tutarlı ol)
- Bulunulan sayfa dışındaki her parça bağlantıdır
- Bulunulan sayfa düz metindir (bağlantı değil)
- Sayfa başlığı H1 olarak zaten görünüyorsa bulunulan sayfayı içerik haritasına koymayabilirsin
- E-ticarette ürün birden çok kategorideyse içerik haritası tek bir ana kategoriyi (ürünün canonical yolunu) gösterir

### Yapısal veriyle

```html
<nav aria-label="İçerik haritası">
  <ol itemscope itemtype="https://schema.org/BreadcrumbList">
    <li itemprop="itemListElement" itemscope itemtype="https://schema.org/ListItem">
      <a itemprop="item" href="/"><span itemprop="name">Ana sayfa</span></a>
      <meta itemprop="position" content="1" />
    </li>
    <li itemprop="itemListElement" itemscope itemtype="https://schema.org/ListItem">
      <a itemprop="item" href="/ozellikler"><span itemprop="name">Özellikler</span></a>
      <meta itemprop="position" content="2" />
    </li>
    <li itemprop="itemListElement" itemscope itemtype="https://schema.org/ListItem">
      <span itemprop="name">Stok takibi</span>
      <meta itemprop="position" content="3" />
    </li>
  </ol>
</nav>
```

Ya da JSON-LD kullan (önerilen):

```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    { "@type": "ListItem", "position": 1, "name": "Ana sayfa", "item": "https://example.com/" },
    { "@type": "ListItem", "position": 2, "name": "Özellikler", "item": "https://example.com/ozellikler" },
    { "@type": "ListItem", "position": 3, "name": "Stok takibi" }
  ]
}
```

Google'ın içerik haritası şartları ve güncel gösterim durumu için `pazarlama:yapisal-veri`.

---

## Mobil menü

Kendi analitiğinde cihaz dağılımına bak; trafik mobil ağırlıklıysa (e-ticaret ve içerik sitelerinde sık görülür) menüyü önce mobil için tasarla.

### Hamburger menü

Mobilde standart. Bütün menü öğeleri bir menü simgesine katlanır.

Kurallar:
- Hamburger simgesi (üç çizgi) sağ veya sol üstte
- Tam ekran veya yandan kayan panel
- CTA düğmesi menüyü açmadan görünür (sabit üst bar)
- Arama mobil menüden ve e-ticarette doğrudan üst bardan erişilebilir
- İç içe öğeler için akordeon kalıbı
- Türkçe menü adları uzun olabilir; dar ekranda satır kırılmasını ve kesilmeyi test et

### Alt sekme çubuğu

Uygun olduğu yer: web uygulamaları, PWA'lar, mobil öncelikli ürünler, mobil e-ticaret.

```
┌──────────────────────────────────────────┐
│                                          │
│            [Sayfa içeriği]               │
│                                          │
├──────────────────────────────────────────┤
│  Ana sayfa  Kategoriler  Sepetim  Hesabım│
│  [ikon]     [ikon]       [ikon]   [ikon] │
└──────────────────────────────────────────┘
```

Kurallar:
- En fazla 3-5 öğe
- Simge + yazı (yalnız simge değil)
- Etkin durum açıkça belirtilir
- En önemli eylem ortada

---

## Kaçınılacak kalıplar

### Yapılmaması gerekenler

- **Çok fazla üst menü öğesi** (8+): karar vermeyi zorlaştırır, küçük ekranlarda menü okunmaz olur
- **İç içe açılır menüler:** açılır menünün içinde açılır menünün içinde açılır menü
- **Gizemli simgeler:** yazısız simgeler; ziyaretçi ne anlama geldiğini bilmez
- **Masaüstünde gizlenmiş birincil menü:** önemli sayfaları masaüstünde hamburger menüye gömmek
- **Sayfadan sayfaya değişen menü:** menü sitenin her yerinde aynı olmalı (uygulama ile tanıtım sitesi hariç)
- **Mobilin düşünülmemesi:** mobile uyarlanamayan masaüstü menüsü
- **Site haritası çöplüğüne dönmüş alt bilgi:** düzensiz 50+ bağlantı
- **URL ile uyuşmayan içerik haritası:** içerik haritası "Ürünler > Bot" der ama URL `/magaza/kislik-bot-pro`dur
- **Karışık hitap:** menüde "Hesabını oluştur" ile "Bize ulaşın" yan yana
- **Yasal sayfaların gömülmesi:** aydınlatma metni veya iade koşullarına yalnız site içi aramayla ulaşılabilmesi

### Sık düzeltmeler

| Sorun | Düzeltme |
|---|---|
| Çok fazla menü öğesi | Açılır veya mega menülerde grupla |
| Ziyaretçi sayfaları bulamıyor | Arama ekle, adları müşterinin kelimeleriyle yeniden yaz |
| Menüden yüksek hemen çıkma | Seçenekleri azalt, daha açık adlar kullan |
| SEO sayfalarına bağlantı yok | Alt bilgiye veya kaynak bölümlerine ekle |
| Mobil menü bozuk | Gerçek cihazlarda test et, hamburger kalıbını kullan |
| Karaktersiz aramalarda site içi arama sonuç vermiyor | Arama "canta/çanta", "İ/i/ı" farklarını aynı saymalı (`pazarlama:seo-denetimi` → `references/turkce-seo.md`) |

---

## SEO için menü

Menüdeki iç bağlantılar sayfalara değer aktarır. Aşağıdaki sıralama orijinal paketin değerlendirmesidir, Google belgesi değildir; bilinçli kullan:

- **Üst menü bağlantıları en güçlüleridir:** en önemli sayfalarını buraya koy
- **Alt bilgi bağlantıları** daha az değer taşır ama yine önemlidir: karşılaştırma sayfaları, hizmet bölgeleri, yasal sayfalar için uygun
- **Kenar menüsü bağlantıları** bölüm düzeyinde otoriteye yardım eder: blog kategorileri, doküman bölümleri
- **İçerik haritası** arama motorlarına yapı sinyali verir; yapısal veriyle uygula
- **Yalnız JavaScript ile çalışan menü kullanma:** Google bağlantıları genellikle yalnız `href` özelliği olan `<a>` öğelerinden izleyebilir ([taranabilir bağlantılar](https://developers.google.com/search/docs/crawling-indexing/links-crawlable), İngilizce)
- **Açıklayıcı bağlantı metni kullan:** yalnız "Özellikler" değil, uygun yerde "Stok takibi özellikleri"
