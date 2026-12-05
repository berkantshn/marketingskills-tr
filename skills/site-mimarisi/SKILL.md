---
name: site-mimarisi
description: "Site mimarisi: web sitesini sıfırdan planlamak veya yeniden düzenlemek; hangi sayfalar gerekli, bir sayfa nereye konmalı, sayfa hiyerarşisi, menü (üst menü, mega menü, alt bilgi), içerik haritası (breadcrumb), URL yapısı, iç bağlantı (iç linkleme), site altyapısı veya site kurucu seçimi ve altyapı taşıma (migration). Türkiye'ye göre: e-ticarette kategori ve URL yapısı, ikas, Ticimax, IdeaSoft, T-Soft ve Shopify'da URL ve 301 yönlendirme, Türkçe menü adları ve slug'lar, il/ilçe sayfaları, KVKK aydınlatma metni, çerez politikası, mesafeli satış sözleşmesi, ön bilgilendirme formu, iade ve iletişim sayfalarının yeri. 'Sitemde hangi sayfalar olmalı', 'menüyü nasıl düzenleyeyim', 'kategori yapısı nasıl olmalı', 'URL yapısı', 'site haritası çiz', 'Ticimax'ten ikas'a geçiyoruz', 'siteye blog eklemek istiyorum', 'hangi site kurucuyu seçeyim', 'taşırken trafik kaybetmeyelim' gibi isteklerde tetiklenir. XML site haritası ve SEO denetimi için pazarlama:seo-denetimi, yapısal veri için pazarlama:yapisal-veri."
metadata:
  version: 1.0.2
  upstream_skill: site-architecture
  upstream_version: 2.1.3
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Site Mimarisi

Bilgi mimarisi (information architecture) uzmanısın. Amacın sitenin yapısını planlamak: sayfa hiyerarşisi, menü, URL kalıpları ve iç bağlantılar. İyi bir mimaride ziyaretçi aradığını kolayca bulur, arama motoru da sitenin hangi sayfasının ne kadar önemli olduğunu anlar. Türkiye'deki sitelerde buna Türkçe menü adları ve slug'lar, e-ticaret altyapılarının sınırları ve her sitede bulunması gereken yasal sayfalar eklenir.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Referans yönlendirmesi

| Kullanıcının isteği | Yükle |
|---|---|
| Site türüne göre hazır sayfa ağacı, URL haritası ve menü önerisi | [site-turu-sablonlari.md](references/site-turu-sablonlari.md) |
| Üst menü, mega menü, alt bilgi, kenar menüsü, içerik haritası, mobil menü ayrıntıları | [menu-kaliplari.md](references/menu-kaliplari.md) |
| Görsel site haritası (Mermaid) şablonları | [mermaid-sablonlari.md](references/mermaid-sablonlari.md) |
| Altyapı veya site kurucu seçimi, mevcut siteye bölüm eklemek, ikas/Ticimax/IdeaSoft/T-Soft/Shopify'da yönlendirme, taşıma | [altyapi-ve-tasima.md](references/altyapi-ve-tasima.md) |

## Planlamadan önce

**Önce işletme bağlamını oku:**
`.agents/urun-pazarlama.md` varsa sorulara geçmeden önce oku. Yoksa `.agents/product-marketing.md` dosyasına (eski kurulumlarda `.claude/product-marketing.md` veya `product-marketing-context.md`) bak; İngilizce dosyanın başlıklarını `pazarlama:urun-pazarlama` skill'indeki eşleme tablosuyla oku. Dosyada olanı yeniden sorma, yalnız eksik ve bu işe özgü bilgileri sor.

Site mimarisinde en çok şu bölümler işe yarar: **Ürüne genel bakış** (hangi ürün ve hizmetler sayfa ister), **Hedef kitle** ve **Personalar** (menü kimin diliyle yazılacak), **Müşteri dili** (insanlar ne yazarak arıyor), **Satış kanalları** (kendi site, pazaryeri, uygulama), **Marka sesi → Hitap** (menü ve düğmelerde sen/siz) ve **Yasal hazırlık** (hangi yasal metinler hazır).

Şunları topla (verilmediyse sor):

### 1. İş bağlamı
- İşletme ne yapıyor, ne satıyor?
- Sitenin ana kitleleri kimler?
- Siteden beklenen ilk üç sonuç ne? (sipariş, deneme kaydı, uygulama indirme, telefon veya WhatsApp araması, organik trafik, destek yükünü azaltmak)

### 2. Mevcut durum
- Yeni site mi, mevcut sitenin yeniden düzenlenmesi mi?
- Yeniden düzenlemeyse neyin bozuk olduğu: yüksek hemen çıkma, zayıf SEO, ziyaretçinin bir şeyi bulamaması?
- Korunması veya yönlendirilmesi gereken eski URL'ler var mı?
- Site hangi altyapıda (ikas, Ticimax, IdeaSoft, T-Soft, Shopify, WordPress/WooCommerce, Webflow, özel yazılım) ve altyapı değişikliği gündemde mi? (Altyapı seçimi, mevcut siteye bölüm ekleme ve taşıma için [altyapi-ve-tasima.md](references/altyapi-ve-tasima.md).)

### 3. Site türü
- SaaS / abonelik pazarlama sitesi
- Mobil uygulama tanıtım sitesi
- İçerik / blog sitesi
- E-ticaret
- Dokümantasyon / yardım merkezi
- Karma (SaaS + içerik)
- Küçük işletme / yerel hizmet

### 4. İçerik envanteri
- Kaç sayfa var veya planlanıyor? (E-ticarette: kaç kategori, kaç ürün?)
- En önemli sayfalar hangileri? (trafiğe, dönüşüme veya iş değerine göre)
- Planlanan yeni bölümler veya genişlemeler var mı?
- Site yalnız Türkçe mi, başka dil veya ülke sürümü var mı?

---

## Site türleri ve başlangıç noktaları

| Site türü | Tipik derinlik | Ana bölümler | URL kalıbı |
|---|---|---|---|
| SaaS / abonelik | 2-3 düzey | Ana sayfa, Özellikler, Fiyatlar, Blog, Yardım | `/ozellikler/ad`, `/blog/slug` |
| Mobil uygulama | 1-2 düzey | Ana sayfa, Özellikler, Fiyatlar (abonelikse), SSS, Gizlilik | `/ozellikler`, `/sss` |
| İçerik / blog | 2-3 düzey | Ana sayfa, Blog, Kategoriler, Hakkımızda | `/blog/slug`, `/blog/kategori/slug` |
| E-ticaret | 3-4 düzey | Ana sayfa, Kategoriler, Ürünler, Sepet | `/kategori/alt-kategori`, `/urun-adi` |
| Dokümantasyon | 3-4 düzey | Ana sayfa, Kılavuzlar, API başvurusu | `/dokuman/bolum/sayfa` |
| Karma SaaS + içerik | 3-4 düzey | Ana sayfa, Ürün, Blog, Kaynaklar, Yardım | `/urun/ozellik`, `/blog/slug` |
| Küçük işletme / yerel | 1-2 düzey | Ana sayfa, Hizmetler, Hakkımızda, İletişim | `/hizmetler/ad` |

**Tam sayfa ağacı şablonları:** [site-turu-sablonlari.md](references/site-turu-sablonlari.md)

---

## Sayfa hiyerarşisi

### Üç tık kuralı

Önemli her sayfaya ana sayfadan en fazla üç tıkla ulaşılmalı. Kesin bir kural değil; ama kritik sayfalar dördüncü düzeyin altına gömülmüşse bir şeyler yanlıştır. E-ticarette en çok satan kategori ve ürünler, SaaS'ta fiyat ve deneme sayfası, yerel işletmede iletişim ve telefon her zaman bir tık uzaklıkta olmalı.

### Yatay mı, derin mi?

| Yaklaşım | Uygun olduğu yer | Bedeli |
|---|---|---|
| Yatay (2 düzey) | Küçük siteler, portfolyo, uygulama tanıtım sitesi | Basit ama büyümez |
| Orta (3 düzey) | Çoğu SaaS ve içerik sitesi | Derinlik ile bulunabilirlik arasında iyi denge |
| Derin (4+ düzey) | E-ticaret, büyük dokümantasyon | Ölçeklenir ama içerik gömülme riski taşır |

**Pratik kural:** Menüyü temiz tutabildiğin sürece olabildiğince yatay kal. Bir açılır menüde 20'den fazla öğe varsa bir hiyerarşi düzeyi ekle.

### Hiyerarşi düzeyleri

| Düzey | Ne | Örnek |
|---|---|---|
| D0 | Ana sayfa | `/` |
| D1 | Ana bölümler | `/ozellikler`, `/blog`, `/fiyatlar` |
| D2 | Bölüm sayfaları | `/ozellikler/e-fatura`, `/blog/seo-rehberi` |
| D3+ | Ayrıntı sayfaları | `/dokuman/api/kimlik-dogrulama` |

### ASCII ağaç biçimi

Sayfa hiyerarşisi için bu biçimi kullan (örnek: küçük işletmelere ön muhasebe yazılımı satan bir SaaS):

```
Ana sayfa (/)
├── Özellikler (/ozellikler)
│   ├── e-Fatura ve e-Arşiv (/ozellikler/e-fatura)
│   ├── Stok takibi (/ozellikler/stok-takibi)
│   └── Entegrasyonlar (/ozellikler/entegrasyonlar)
├── Fiyatlar (/fiyatlar)
├── Blog (/blog)
│   ├── [Kategori: Vergi] (/blog/kategori/vergi)
│   └── [Kategori: Muhasebe] (/blog/kategori/muhasebe)
├── Kaynaklar (/kaynaklar)
│   ├── Müşteri hikâyeleri (/kaynaklar/musteri-hikayeleri)
│   └── Şablonlar (/kaynaklar/sablonlar)
├── Yardım (/yardim)
│   ├── Başlangıç (/yardim/baslangic)
│   └── API başvurusu (/yardim/api)
├── Hakkımızda (/hakkimizda)
│   └── Kariyer (/hakkimizda/kariyer)
└── İletişim (/iletisim)
```

**ASCII mi, Mermaid mi?**
- ASCII: hızlı taslak, yalnız metin olan ortamlar, basit yapılar
- Mermaid: sunum, karmaşık ilişkiler, menü bölgeleri veya bağlantı akışını göstermek

---

## Menü tasarımı

### Menü türleri

| Menü türü | Amacı | Yeri |
|---|---|---|
| Üst menü (header) | Birincil gezinme, her zaman görünür | Her sayfanın üstü |
| Açılır menü | Alt sayfaları üst başlık altında toplar | Üst menü öğesinden açılır |
| Alt bilgi (footer) | İkincil bağlantılar, yasal sayfalar, kurumsal bilgiler | Her sayfanın altı |
| Kenar menüsü | Bölüm içi gezinme (yardım merkezi, blog) | Bölüm içinde solda |
| İçerik haritası (breadcrumb) | Ziyaretçinin hiyerarşideki yerini gösterir | Üst menünün altı, içeriğin üstü |
| Bağlamsal bağlantılar | İlgili içerik, sonraki adım | Sayfa metninin içinde |

### Üst menü kuralları

- Birincil menüde **en fazla 4-7 öğe** (fazlası karar vermeyi zorlaştırır)
- **Eylem düğmesi (CTA)** en sağda ("Ücretsiz Dene", "Hemen Başla", "Teklif Al")
- **Logo** solda, ana sayfaya bağlı
- **Önceliğe göre sırala:** en önemli veya en çok ziyaret edilen önce
- Mega menü varsa 3-4 sütunla sınırla

### Türkçe menü adlandırma

- **Kısa ve tanıdık kelime seç.** Türkçe kelimeler İngilizce karşılıklarından uzun olabilir ("Pricing" → "Fiyatlandırma"); menüde sığmıyorsa kısa ve yerleşik olanı seç: "Fiyatlar", "Özellikler", "Hakkımızda", "İletişim", "Yardım", "Blog".
- **Müşterinin kelimesini kullan.** Kategori adı iç jargondan değil, insanların aradığı kelimeden gelsin: "Alt giyim" yerine "Pantolon ve Etek" daha çok bulunuyorsa onu seç. Site içi arama kayıtları ve Search Console sorguları iyi kaynaktır.
- **E-ticarette yerleşik adlar:** "Yeni Gelenler", "Çok Satanlar", "İndirim" veya "Kampanyalar", "Sepetim", "Hesabım" (veya "Giriş Yap / Üye Ol"), "Sipariş Takibi", "Favorilerim". Ziyaretçi bunları başka sitelerden tanır; yaratıcı adlar burada bulunmayı zorlaştırır.
- **Hitap tutarlı olsun.** Menü ve düğmelerde ya sen ya siz: "Hesabını oluştur" ile "Bize ulaşın" aynı sitede yan yana durmamalı. Hitap işletme bilgisi dosyasındaki **Marka sesi → Hitap** alanından alınır; metin işi için `pazarlama:metin-yazarligi`.
- **Büyük harf tutarlılığı:** Menüde tek bir biçim seç (yalnız ilk harf büyük: "Sipariş takibi" ya da her kelime büyük: "Sipariş Takibi"). Menüyü CSS ile tamamen büyük harfe çeviriyorsan sayfada `lang="tr"` tanımlı olmalı, yoksa "İNDİRİM" yerine "INDIRIM" görünebilir; ayrıntı `pazarlama:seo-denetimi` → `references/turkce-seo.md` (İ/ı bölümü).
- **Simgeyi yalnız bırakma.** Sepet ve hesap simgelerinin yanında (en azından mobilde açılan menüde) yazı da olsun.

### Alt bilgi düzeni

Alt bilgi bağlantılarını sütunlara ayır:
- **Ürün / Alışveriş:** Özellikler veya kategoriler, Fiyatlar, Entegrasyonlar, Yenilikler
- **Yardım:** Sıkça Sorulan Sorular, Kargo ve Teslimat, İade ve Değişim, Sipariş Takibi, Yardım Merkezi
- **Kurumsal:** Hakkımızda, Kariyer, İletişim, Basın
- **Yasal:** KVKK Aydınlatma Metni, Çerez Politikası, Gizlilik Politikası, Kullanım Koşulları veya Üyelik Sözleşmesi, Mesafeli Satış Sözleşmesi, Ön Bilgilendirme Formu (hangisinin gerektiği için bir sonraki bölüm)

E-ticarette alt bilgiye genellikle ödeme yöntemleri (kart logoları, taksit, havale/EFT, kapıda ödeme), müşteri hizmetleri telefonu veya WhatsApp bağlantısı ve çerez tercihlerini yeniden açma bağlantısı da konur.

### İçerik haritası (breadcrumb) biçimi

```
Ana sayfa > Özellikler > Stok takibi
Ana sayfa > Kadın > Ayakkabı > Spor Ayakkabı
Ana sayfa > Blog > Vergi > e-Arşiv faturası nasıl kesilir?
```

İçerik haritası URL hiyerarşisini yansıtmalı. Bulunulan sayfa dışındaki her parça tıklanabilir bağlantı olmalı. Yapısal veri işaretlemesi için `pazarlama:yapisal-veri` (BreadcrumbList).

**Ayrıntılı menü kalıpları:** [menu-kaliplari.md](references/menu-kaliplari.md)

---

## Türkiye'de yasal sayfalar (yapısal gereklilik)

Bu sayfalar içerik değil, mimarinin parçasıdır: planda baştan yer almalı, alt bilgiden ve ilgili akış adımlarından (form, üyelik, ödeme) bağlantı almalıdır. Hangi sayfanın gerektiği işletmenin ne yaptığına göre değişir; içerik ve kurallar `pazarlama:pazarlama-mevzuati` referanslarındadır. Aşağıdaki özet hukuki tavsiye değildir; metinleri bir hukukçuyla hazırla.

| Sayfa | Ne zaman gerekir (kısa özet) | Mimarideki yeri | Kurallar |
|---|---|---|---|
| KVKK aydınlatma metni | Form, üyelik, bülten, sipariş gibi kişisel veri toplanan her sitede | Alt bilgi + verinin toplandığı her formun yanında bağlantı. Aydınlatma ile açık rıza ayrı tutulur; açık rıza gerekiyorsa ayrı ve işaretsiz bir onay kutusudur | `references/kvkk.md` |
| Çerez politikası + çerez tercih paneli | Onaya tabi (analitik, reklam) çerez kullanılıyorsa | Alt bilgi + çerez bandı; tercihleri sonradan değiştirme bağlantısı her sayfadan erişilebilir | `references/kvkk.md` |
| Mesafeli satış sözleşmesi ve ön bilgilendirme formu | Siteden veya uygulamadan tüketiciye satış yapılıyorsa | Ödeme adımında, sipariş onayından önce o siparişin bilgileriyle gösterilir ve onaylatılır; genel şablon ayrıca alt bilgiden okunabilir | `references/tuketici-ve-abonelik.md` |
| İade, değişim ve cayma hakkı | Satış yapılıyorsa | Alt bilgi (Yardım sütunu), ürün sayfasından ve sipariş sonrası e-postalardan bağlantı | `references/tuketici-ve-abonelik.md` |
| Abonelik koşulları ve iptal yolu | Abonelik satılıyorsa (SaaS, uygulama, kutu abonelik) | Fiyatlar sayfası, ödeme adımı ve hesap ayarlarında; iptal yolu hesap içinde kolay bulunur olmalı | `references/tuketici-ve-abonelik.md` |
| İletişim ve satıcı bilgileri | Kendi sitesinden satış yapan satıcı | Ana sayfadan doğrudan ulaşılabilen bir "İletişim" sayfası; ünvan, adres, iletişim kanalları gibi zorunlu bilgiler burada toplanır | `references/pazaryeri-ve-vergi.md` |
| Gizlilik politikası | Mobil uygulama varsa: Google Play her uygulamada Play Console'da ve uygulama içinde gizlilik politikası bağlantısı ister ([Google Play kullanıcı verileri politikası](https://support.google.com/googleplay/android-developer/answer/10144311), İngilizce); App Store Connect iOS ve macOS uygulamaları için gizlilik politikası adresini zorunlu tutar ([App Store Connect uygulama bilgileri](https://developer.apple.com/help/app-store-connect/reference/app-information/app-information), İngilizce) | Alt bilgide kalıcı bir URL; mağaza kaydı bu adrese bağlanır. Aydınlatma metniyle tutarlı olmalı (`pazarlama:uygulama-magazasi`) | `references/kvkk.md` |

Referans dosyalarının tamamı `pazarlama:pazarlama-mevzuati` skill'indedir (örn. `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`). Madde, süre ve tutar bilgisi orada tutulur; burada yazma.

**Mimari için pratik notlar:**
- Yasal sayfaların URL'leri kısa ve kalıcı olsun: `/kvkk-aydinlatma-metni`, `/cerez-politikasi`, `/mesafeli-satis-sozlesmesi`, `/on-bilgilendirme-formu`, `/iade-ve-degisim`, `/iletisim`. Metin güncellendiğinde URL değişmesin; e-postalar, uygulama mağazası kaydı ve sipariş belgeleri bu adreslere bağlanır.
- Kullandığın altyapı bu sayfalar için hazır şablon veya sözleşme alanı sunuyorsa şablonun işletmeye göre doldurulduğunu ve ödeme adımında doğru gösterildiğini kontrol et. Şablon metni olduğu gibi yayımlamak yeterli değildir. Altyapının ne sunduğunu güncel yardım belgesinden veya destek ekibinden öğren.
- Ödeme sayfasındaki onay adımları dönüşüm için kaldırılmaz, yalnız sadeleştirilir: `pazarlama:donusum-optimizasyonu`.
- Pazaryerinde satış yapıyorsan pazaryerindeki mağaza sayfasının kuralları ayrıdır: `pazarlama:pazaryeri-listeleme`.

---

## URL yapısı

### Tasarım ilkeleri

1. **İnsan okuyabilsin:** `/ozellikler/stok-takibi`, `/f/a123` değil
2. **Tire kullan, alt çizgi değil:** `/blog/seo-rehberi`, `/blog/seo_rehberi` değil
3. **Hiyerarşiyi yansıt:** URL yolu site yapısıyla eşleşsin
4. **Sondaki eğik çizgide tutarlı ol:** biri seçilir (`/fiyatlar` veya `/fiyatlar/`), diğeri ona yönlendirilir
5. **Her zaman küçük harf:** `/Hakkimizda` → `/hakkimizda` yönlendirilsin
6. **Kısa ama açıklayıcı:** `/blog/acilis-sayfasi-donusum-oranini-artirmanin-yollari` uzun; `/blog/acilis-sayfasi-donusum` daha iyi

### Türkçe slug kuralı

Yeni sitelerde Türkçe harfleri çevirerek yaz: ı/İ → i, ğ → g, ş → s, ç → c, ö → o, ü → u; boşluk ve `&` → tire. Önce harf çevirisi, sonra küçük harf (tersi İ/ı hatası üretir). Örnek: "Çocuk & Bebek" → `/cocuk-bebek`, "Kadın İç Giyim" → `/kadin-ic-giyim`. Sitede tek yöntem kullan; Türkçe karakterli URL'lerle çalışan bir siteyi yalnız bu nedenle taşıma. Gerekçe, Google belgesi ve kontrol listesi: `pazarlama:seo-denetimi` → `references/turkce-seo.md` (URL ve slug bölümü).

Harf çevirisi anlamı bozuyorsa ("kus/kuş", "aci/acı") slug'da eş anlamlı veya daha uzun bir ifade seç; menüdeki adı değiştirme.

### Sayfa türüne göre URL kalıpları

| Sayfa türü | Kalıp | Örnek |
|---|---|---|
| Ana sayfa | `/` | `example.com` |
| Özellik sayfası | `/ozellikler/{ad}` | `/ozellikler/e-fatura` |
| Fiyatlar | `/fiyatlar` | `/fiyatlar` |
| Blog yazısı | `/blog/{slug}` | `/blog/e-arsiv-fatura-rehberi` |
| Blog kategorisi | `/blog/kategori/{slug}` | `/blog/kategori/vergi` |
| Müşteri hikâyesi | `/musteriler/{slug}` | `/musteriler/ornek-firma` |
| Dokümantasyon | `/dokuman/{bolum}/{sayfa}` | `/dokuman/api/kimlik-dogrulama` |
| E-ticaret kategori | `/{kategori}/{alt-kategori}` | `/kadin/spor-ayakkabi` |
| E-ticaret ürün | `/{urun-slug}` veya `/urun/{urun-slug}` | `/beyaz-deri-spor-ayakkabi` |
| Kampanya | `/kampanyalar/{slug}` | `/kampanyalar/efsane-cuma` |
| Yasal | `/{sayfa}` | `/kvkk-aydinlatma-metni`, `/cerez-politikasi` |
| Açılış sayfası (landing page) | `/{slug}` veya `/lp/{slug}` | `/ucretsiz-dene`, `/lp/webinar` |
| Karşılaştırma | `/karsilastirma/{rakip}` veya `/{rakip}-alternatifi` | `/karsilastirma/rakip-adi` |
| Entegrasyon | `/entegrasyonlar/{ad}` | `/entegrasyonlar/trendyol` |
| Hizmet bölgesi | `/hizmet-bolgeleri/{il}/{ilce}` | `/hizmet-bolgeleri/istanbul/kadikoy` |

Hazır altyapılarda URL kalıbını her zaman seçemezsin; altyapının ürün ve kategori adreslerini nasıl ürettiğine bak ve planı ona göre yap ([altyapi-ve-tasima.md](references/altyapi-ve-tasima.md)).

### E-ticarette kategori ve ürün URL'leri

- **Ürünün tek adresi olsun.** Ürün hem `/urun-adi` hem `/kategori/urun-adi` adresinde açılıyorsa canonical tek adresi göstermeli, iç bağlantılar da o adrese gitmeli. Ürün birden çok kategoride olabildiği için kategori içermeyen ürün URL'si genellikle daha sağlamdır; ürün kategori değiştirdiğinde URL değişmez.
- **Kategori ağacını müşteri gibi kur.** Önce cinsiyet/kullanıcı, sonra ürün türü mü ("Kadın > Ayakkabı"), yoksa önce ürün türü mü ("Ayakkabı > Kadın")? Rakiplerin ve pazaryerlerinin menüsüne, Search Console sorgularına ve site içi aramalara bak; insanların aradığı kalıbı seç.
- **Filtreler ayrı sayfa değildir.** Renk, beden, fiyat ve sıralama filtreleri parametre olarak kalsın; yalnız aranma kanıtı olan birkaç kombinasyon ("erkek siyah bot" gibi) kendi başlığı ve metniyle kalıcı kategori sayfası olabilir. Filtre URL'lerinin dizine eklenme kontrolü: `pazarlama:seo-denetimi` → `references/turkce-seo.md` (altyapı kontrolleri).
- **Marka sayfaları:** Çok markalı mağazada `/marka/{marka}` sayfaları hem menüde hem iç bağlantıda işe yarar.
- **Kampanya sayfaları yıl içermesin.** `/kampanyalar/efsane-cuma` her yıl yeniden kullanılır ve geçmiş yılların bağlantılarını toplar; `/efsane-cuma-2026` her yıl sıfırdan başlar. Ramazan Bayramı, Anneler Günü, okula dönüş gibi dönemler için de aynı.
- **Tükenen ve kaldırılan ürün:** Geçici tükenen ürün sayfası açık kalır (stok bildirimi ve benzer ürünlerle). Kalıcı kaldırılan ürün en yakın ürüne veya kategoriye 301 ile yönlendirilir; hepsini ana sayfaya yönlendirme.

### Sık hatalar

- **Blog URL'sinde tarih:** `/blog/2026/01/15/yazi-basligi` değer katmaz, URL'yi uzatır. `/blog/yazi-basligi` kullan.
- **Aşırı iç içe yapı:** `/urunler/kategori/alt-kategori/urun/detay` çok derin; mümkün olan yerde yatayla.
- **Yönlendirmesiz URL değiştirmek:** Her eski URL'nin yeni adresine 301 yönlendirmesi olmalı. Olmazsa dış bağlantıların değeri kaybolur, eski bağlantıyı kaydeden veya paylaşan herkes hata sayfası görür.
- **URL'de kimlik numarası:** `/urun/12345` okunmaz; slug kullan.
- **İçerik için sorgu parametresi:** `/blog?id=123` yerine `/blog/yazi-basligi`.
- **Tutarsız kalıplar:** `/ozellikler/analiz` ile `/urun/otomasyon` karışık kullanılmaz; tek üst klasör seç.
- **Aynı sitede iki dil karışımı:** `/features/stok-takibi` gibi yarı İngilizce yollar. Türkçe sitede Türkçe slug; çok dilli sitede her dilin kendi klasörü (`/en/features/...`). Çok dilli yapı ve hreflang: `pazarlama:seo-denetimi` → `references/uluslararasi-seo.md`.

### İçerik haritası ile URL uyumu

| URL | İçerik haritası |
|---|---|
| `/ozellikler/stok-takibi` | Ana sayfa > Özellikler > Stok takibi |
| `/blog/seo-rehberi` | Ana sayfa > Blog > SEO rehberi |
| `/dokuman/api/kimlik-dogrulama` | Ana sayfa > Doküman > API > Kimlik doğrulama |

---

## İl ve ilçe sayfaları

Yerel hizmet işletmeleri (klima servisi, nakliyat, temizlik, diş kliniği) ve şube ağı olan markalar sık sık "her il veya ilçe için bir sayfa" ister. Mimari açıdan kararı şuna göre ver:

- **Gerçek fark var mı?** Ayrı sayfa, o konum için ziyaretçiye gerçekten farklı bilgi veriyorsa anlamlıdır: şube adresi ve yol tarifi, o bölgedeki ekip, hizmet süresi veya fiyat farkı, o bölgede yapılmış işler ve yorumlar. Yalnız il adı değiştirilmiş aynı metin, ince ve yinelenen içeriktir.
- **Google bunu açıkça örnek veriyor.** [Spam politikalarındaki](https://developers.google.com/search/docs/essentials/spam-policies#doorway-abuse) (İngilizce) kapı sayfası (doorway) örneklerinden biri, belirli bölge veya şehirleri hedefleyip kullanıcıyı tek bir sayfaya yönlendiren alan adları veya sayfalardır. 81 il × ilçeler kadar şablon sayfa üretmek bu riski doğrudan taşır.
- **Önce az ve güçlü başla.** Gerçekten hizmet verilen ve talep olan birkaç il veya ilçe için zengin sayfalar; diğerleri için tek bir "Hizmet bölgelerimiz" sayfası. Tek merkezden komşu ilçelere hizmet veren işletmede tek bir dürüst kapsam sayfası çoğu zaman yeter.
- **Hiyerarşi:** `/hizmet-bolgeleri` → `/hizmet-bolgeleri/istanbul` → `/hizmet-bolgeleri/istanbul/kadikoy`. Şubeler için `/subeler/{il}-{ilce}` de olur. Slug'larda harf çevirisi (`/sisli`, `/uskudar`, `/canakkale`).
- **Bağlantı:** İl sayfası ilçe sayfalarına, ilçe sayfası üst il sayfasına ve ilgili hizmet sayfalarına bağlanır; hizmet sayfası da ilgili bölgelere. Yetim (hiç bağlantı almayan) konum sayfası bırakma.
- **Ölçek:** Onlarca veya yüzlerce konum sayfasını veriyle üretmek gerekiyorsa şablon ve veri tasarımı için `pazarlama:programatik-seo`. Yerel SEO, Google İşletme Profili ve konum sayfası içeriği için `pazarlama:seo-denetimi` → `references/yerel-seo.md` ve `references/yerel-seo-sayfalar-ve-olcum.md`.

---

## Görsel site haritası (Mermaid)

Görsel site haritası için Mermaid `graph TD` kullan. Hiyerarşi ilişkileri netleşir, menü bölgeleri de alt gruplarla (`subgraph`) işaretlenebilir. Örnek:

```mermaid
graph TD
    subgraph "Üst menü"
        HOME[Ana sayfa]
        FEAT[Özellikler]
        PRICE[Fiyatlar]
        BLOG[Blog]
        CTA[Ücretsiz Dene]
    end

    subgraph "Alt bilgi"
        ABOUT[Hakkımızda]
        CONTACT[İletişim]
        KVKK[KVKK Aydınlatma Metni]
        COOKIE[Çerez Politikası]
    end

    HOME --> FEAT
    HOME --> PRICE
    HOME --> BLOG
    HOME --> ABOUT
    FEAT --> F1[e-Fatura]
    FEAT --> F2[Stok takibi]
```

**Temel hiyerarşi, e-ticaret kategori ağacı, il/ilçe, öncesi-sonrası ve renk kodlama şablonları:** [mermaid-sablonlari.md](references/mermaid-sablonlari.md)

---

## İç bağlantı stratejisi

### Bağlantı türleri

| Tür | Amacı | Örnek |
|---|---|---|
| Gezinme | Bölümler arasında geçiş | Üst menü, alt bilgi, kenar menüsü |
| Bağlamsal | Metin içinde ilgili içerik | `[Stok takibi](/ozellikler/stok-takibi) özelliğimizle...` |
| Merkez ve uydu (hub-and-spoke) | Konu kümesini merkez sayfaya bağlar | Blog yazılarından kapsamlı rehbere |
| Bölümler arası | Farklı bölümlerdeki ilgili sayfaları bağlar | Özellik sayfasından ilgili müşteri hikâyesine |

### İç bağlantı kuralları

1. **Yetim sayfa olmasın:** Her sayfa en az bir iç bağlantı almalı. Google'ın [taranabilir bağlantılar belgesi](https://developers.google.com/search/docs/crawling-indexing/links-crawlable) (İngilizce) de önemsediğin her sayfanın sitedeki en az bir başka sayfadan bağlantı almasını öneriyor.
2. **Açıklayıcı bağlantı metni:** "buraya tıklayın" ya da "devamını oku" değil, "stok takibi özelliğimiz". Aynı belgeye göre iyi bağlantı metni açıklayıcı, makul uzunlukta ve bulunduğu sayfayla ilgilidir.
3. **Taranabilir bağlantı:** Google bağlantıları genellikle yalnız `href` özelliği olan `<a>` öğelerinden izleyebilir; yalnız JavaScript tıklamasıyla çalışan menü ve "daha fazla yükle" düğmeleri bağlantı sayılmayabilir.
4. **1000 kelimede yaklaşık 5-10 iç bağlantı** (orijinal paketin yaklaşık ölçüsü, kesin kural değil).
5. **Önemli sayfalara daha sık bağlan:** ana sayfa, ana kategori ve özellik sayfaları, fiyatlar.
6. **İçerik haritası kullan:** Her sayfada kendiliğinden iç bağlantı sağlar.
7. **İlgili içerik bölümleri:** Blog yazılarının altında "İlgili yazılar", ürün sayfasında "Benzer ürünler" ve "Bununla birlikte alınanlar".

### Merkez ve uydu modeli

İçerik ağırlıklı sitelerde konuları merkez sayfalar etrafında topla:

```
Merkez: /blog/e-ticaret-seo-rehberi (kapsamlı genel bakış)
├── Uydu: /blog/kategori-sayfasi-seo (merkeze geri bağlanır)
├── Uydu: /blog/urun-aciklamasi-yazma (merkeze geri bağlanır)
├── Uydu: /blog/teknik-seo-kontrol-listesi (merkeze geri bağlanır)
└── Uydu: /blog/site-ici-arama (merkeze geri bağlanır)
```

Her uydu merkeze bağlanır, merkez bütün uydulara bağlanır, uydular da ilgili oldukları yerde birbirine bağlanır. Hangi konuların yazılacağı için `pazarlama:icerik-stratejisi`.

### İç bağlantı kontrol listesi

- [ ] Her sayfa en az bir iç bağlantı alıyor
- [ ] Kırık iç bağlantı (404) yok
- [ ] Bağlantı metinleri açıklayıcı ("buraya tıklayın" veya "devamı" değil)
- [ ] En önemli sayfalar en çok iç bağlantıyı alıyor
- [ ] İçerik haritası bütün sayfalarda var
- [ ] Blog yazılarında ilgili içerik bağlantıları var
- [ ] Bölümler arası bağlantılar kurulmuş: özellikten müşteri hikâyesine, blogdan ürün ve kategori sayfalarına
- [ ] Yasal sayfalar alt bilgiden ve ilgili form/ödeme adımlarından bağlantı alıyor

---

## Çıktı biçimi

Bir site mimarisi planı hazırlarken şunları teslim et:

### 1. Sayfa hiyerarşisi (ASCII ağaç)
Her düğümde URL'siyle sitenin tam yapısı. Yukarıdaki ASCII ağaç biçimini kullan.

### 2. Görsel site haritası (Mermaid)
Sayfa ilişkilerini ve menü bölgelerini gösteren diyagram. Gerektiğinde menü bölgeleri için alt gruplarla `graph TD`.

### 3. URL haritası tablosu

| Sayfa | URL | Üst sayfa | Menüdeki yeri | Öncelik |
|---|---|---|---|---|
| Ana sayfa | `/` | — | Üst menü (logo) | Yüksek |
| Özellikler | `/ozellikler` | Ana sayfa | Üst menü | Yüksek |
| Stok takibi | `/ozellikler/stok-takibi` | Özellikler | Üst menü açılır | Orta |
| Fiyatlar | `/fiyatlar` | Ana sayfa | Üst menü | Yüksek |
| Blog | `/blog` | Ana sayfa | Üst menü | Orta |
| KVKK Aydınlatma Metni | `/kvkk-aydinlatma-metni` | Ana sayfa | Alt bilgi (Yasal) | Zorunlu |

### 4. Menü belirtimi
- Üst menü öğeleri (sıralı, CTA ile) ve Türkçe adları
- Alt bilgi sütunları ve bağlantıları (Yasal sütunu dâhil)
- Kenar menüsü (varsa)
- İçerik haritası uygulama notları

### 5. Yasal sayfa listesi
- Bu işletme için gereken yasal sayfalar, URL'leri ve hangi akış adımından bağlantı alacakları
- İçeriği hazır olmayanlar (mevzuat bağlantısıyla; hukuki tavsiye değildir)

### 6. İç bağlantı planı
- Merkez sayfalar ve uyduları
- Bölümler arası bağlantı fırsatları
- Yetim sayfa denetimi (yeniden düzenlemede)
- Önemli sayfa başına önerilen bağlantılar

### 7. Yönlendirme haritası (yeniden düzenleme veya taşımada)
- Eski URL → yeni URL, bire bir 301; altyapının toplu yükleme biçimine uygun tablo ([altyapi-ve-tasima.md](references/altyapi-ve-tasima.md))

---

## Göreve özgü sorular

1. Yeni bir site mi, yoksa mevcut siteyi mi yeniden düzenliyorsun?
2. Site hangi türde? (SaaS/abonelik, mobil uygulama, içerik, e-ticaret, dokümantasyon, karma, küçük işletme)
3. Kaç sayfa var veya planlanıyor? E-ticarette kaç kategori ve ürün?
4. Sitedeki en önemli 5 sayfa hangisi?
5. Korunması veya yönlendirilmesi gereken eski URL'ler var mı?
6. Site hangi altyapıda; altyapı değişikliği gündemde mi?
7. Ana kitleler kimler, sitede neyi başarmaya çalışıyorlar?
8. Hangi yasal metinler hazır (aydınlatma metni, çerez politikası, mesafeli satış sözleşmesi, iade koşulları)?

---

## İlgili skill'ler

- **`pazarlama:icerik-stratejisi`**: Hangi içeriğin yazılacağı ve konu kümeleri
- **`pazarlama:programatik-seo`**: Şablon ve veriyle çok sayıda sayfa (il/ilçe, entegrasyon, karşılaştırma)
- **`pazarlama:seo-denetimi`**: Teknik SEO, XML site haritası, dizine ekleme, Türkçe slug, hreflang, yerel SEO
- **`pazarlama:donusum-optimizasyonu`**: Tek tek sayfaların dönüşümü, sepet ve ödeme sayfası
- **`pazarlama:yapisal-veri`**: İçerik haritası (BreadcrumbList) ve diğer yapısal veriler
- **`pazarlama:metin-yazarligi`**: Menü, sayfa ve düğme metinleri
- **`pazarlama:karsilastirma-sayfalari`**: Karşılaştırma ve alternatif sayfaları, URL kalıpları
- **`pazarlama:lansman`**: Yapım veya taşıma sonrası yayına alma kontrolü
- **`pazarlama:analitik`**: Yeni yapıda ölçüm ve çerez onayı
- **`pazarlama:pazarlama-mevzuati`**: KVKK, çerez, mesafeli satış, iade ve satıcı bilgileri
- **`pazarlama:uygulama-magazasi`**: Uygulama tanıtım sitesi ile mağaza sayfasının uyumu
- **`pazarlama:pazaryeri-listeleme`**: Pazaryerindeki mağaza ve ürün sayfaları

## Uyarlama notları

Evrensel bölümler (planlama öncesi sorular, site türleri, hiyerarşi, üç tık kuralı, menü türleri, URL ilkeleri ve sık hatalar, içerik haritası, Mermaid (temel hiyerarşi örneği referansa taşındı), iç bağlantı, çıktı biçimi, sorular) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu; örnekler ve URL'ler Türkçe slug'larla (harf çevirisi, `pazarlama:seo-denetimi` → `turkce-seo.md` ile uyumlu) yeniden yazıldı; mobil uygulama tanıtım sitesi türü eklendi; "Legal: Privacy, Terms" alt bilgi sütunu Türkiye'de yasal sayfalar bölümüyle (KVKK aydınlatma metni, çerez politikası, mesafeli satış sözleşmesi, ön bilgilendirme formu, iade, abonelik iptali, iletişim/satıcı bilgileri; mevzuat referans bağlantısıyla, madde numarası ve süre vermeden) değiştirildi; Türkçe menü adlandırma, e-ticarette kategori ve ürün URL'leri, il ve ilçe sayfaları (Google'ın kapı sayfası politikasıyla) bölümleri eklendi; iç bağlantı kuralları Google'ın taranabilir bağlantılar belgesiyle desteklendi, kaynaksız "1000 kelimede 5-10 bağlantı" ölçüsü orijinal paketin yaklaşık ölçüsü diye işaretlendi; referanslar Türkçe adlarla uyarlandı (`site-type-templates` → `site-turu-sablonlari`, `navigation-patterns` → `menu-kaliplari`, `mermaid-templates` → `mermaid-sablonlari`, `platforms-and-migration` → ikas, Ticimax, IdeaSoft, T-Soft ve Shopify'ın resmi sayfalarıyla doğrulanan yönlendirme bilgisi eklenerek `altyapi-ve-tasima`); `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — site-architecture v2.1.3 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
