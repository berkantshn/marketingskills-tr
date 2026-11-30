# Mermaid Diyagram Şablonları

Görsel site haritası için kopyalanıp kullanılabilecek Mermaid diyagramları. Düğüm adlarını ve bağlantıları kendi sitene göre değiştir. Düğüm kimlikleri (`HOME`, `FEAT` gibi) yalnız ASCII harf içermeli; Türkçe karakterleri köşeli parantez veya tırnak içindeki görünen ada yaz.

---

## Temel hiyerarşi

Yukarıdan aşağıya basit sayfa hiyerarşisi.

```mermaid
graph TD
    HOME["Ana sayfa<br/>/"] --> FEAT["Özellikler<br/>/ozellikler"]
    HOME --> PRICE["Fiyatlar<br/>/fiyatlar"]
    HOME --> BLOG["Blog<br/>/blog"]
    HOME --> ABOUT["Hakkımızda<br/>/hakkimizda"]

    FEAT --> F1["e-Fatura<br/>/ozellikler/e-fatura"]
    FEAT --> F2["Stok takibi<br/>/ozellikler/stok-takibi"]
    FEAT --> F3["Entegrasyonlar<br/>/ozellikler/entegrasyonlar"]

    BLOG --> B1["Yazı: SEO rehberi<br/>/blog/seo-rehberi"]
    BLOG --> B2["Yazı: Dönüşüm ipuçları<br/>/blog/donusum-ipuclari"]
```

---

## Menü bölgeleriyle hiyerarşi

Hangi sayfanın hangi menü alanında göründüğünü alt gruplarla gösterir.

```mermaid
graph TD
    subgraph "Üst menü"
        HOME["Ana sayfa"]
        FEAT["Özellikler"]
        PRICE["Fiyatlar"]
        BLOG["Blog"]
        CTA["Ücretsiz Dene ★"]
    end

    subgraph "Özellik sayfaları"
        F1["e-Fatura"]
        F2["Stok takibi"]
        F3["Entegrasyonlar"]
    end

    subgraph "Alt bilgi"
        ABOUT["Hakkımızda"]
        CAREERS["Kariyer"]
        CONTACT["İletişim"]
        KVKK["KVKK Aydınlatma Metni"]
        COOKIE["Çerez Politikası"]
        TERMS["Kullanım Koşulları"]
    end

    HOME --> FEAT
    HOME --> PRICE
    HOME --> BLOG
    FEAT --> F1
    FEAT --> F2
    FEAT --> F3
    HOME --> ABOUT
    ABOUT --> CAREERS
    HOME --> CONTACT
```

---

## E-ticaret kategori ağacı

Kategori, alt kategori, ürün ve yasal sayfaların ödeme adımıyla bağlantısı.

```mermaid
graph TD
    HOME["Ana sayfa"] --> K1["Kadın<br/>/kadin"]
    HOME --> K2["Erkek<br/>/erkek"]
    HOME --> KAMP["Kampanyalar<br/>/kampanyalar"]

    K1 --> K1A["Ayakkabı<br/>/kadin/ayakkabi"]
    K1A --> K1A1["Spor Ayakkabı<br/>/kadin/ayakkabi/spor-ayakkabi"]
    K1A1 --> P1["Ürün<br/>/beyaz-deri-spor-ayakkabi"]

    P1 --> SEPET["Sepet<br/>/sepet"]
    SEPET --> ODEME["Ödeme adımı"]
    ODEME -.-> OBF["Ön Bilgilendirme Formu"]
    ODEME -.-> MSS["Mesafeli Satış Sözleşmesi"]
    P1 -.-> IADE["İade ve Değişim"]
```

Kesikli çizgiler, sayfanın o adımda bağlantı vermesi gereken yasal metinleri gösterir.

---

## URL etiketli hiyerarşi

Her düğüm sayfa adını ve URL yolunu gösterir.

```mermaid
graph TD
    HOME["Ana sayfa<br/><small>/</small>"] --> PROD["Ürün<br/><small>/urun</small>"]
    HOME --> PRICE["Fiyatlar<br/><small>/fiyatlar</small>"]
    HOME --> BLOG["Blog<br/><small>/blog</small>"]
    HOME --> DOCS["Yardım<br/><small>/yardim</small>"]
    HOME --> ABOUT["Hakkımızda<br/><small>/hakkimizda</small>"]

    PROD --> P1["Raporlar<br/><small>/urun/raporlar</small>"]
    PROD --> P2["Stok takibi<br/><small>/urun/stok-takibi</small>"]

    DOCS --> D1["Başlangıç<br/><small>/yardim/baslangic</small>"]
    DOCS --> D2["API başvurusu<br/><small>/yardim/api</small>"]
```

---

## Merkez ve uydu içerik modeli

Bir merkez sayfanın uydu yazılara, uyduların da birbirine bağlanmasını gösterir.

```mermaid
graph TD
    HUB["E-ticaret SEO rehberi<br/>(Merkez sayfa)"]

    HUB --> S1["Anahtar kelime araştırması"]
    HUB --> S2["Kategori sayfası SEO"]
    HUB --> S3["Teknik SEO"]
    HUB --> S4["Ürün açıklaması yazma"]

    S1 -.-> S2
    S2 -.-> S3
    S3 -.-> S4

    style HUB fill:#f9f,stroke:#333,stroke-width:2px
```

Gösterim:
- Düz çizgiler = birincil merkez-uydu bağlantıları
- Kesikli çizgiler = uydular arası bağlantılar

---

## İç bağlantı akışı

Site bölümlerinin birbirine nasıl bağlandığını gösterir.

```mermaid
graph LR
    subgraph "Tanıtım"
        HOME["Ana sayfa"]
        FEAT["Özellikler"]
        PRICE["Fiyatlar"]
    end

    subgraph "İçerik"
        BLOG["Blog"]
        GUIDE["Rehberler"]
        CASE["Müşteri hikâyeleri"]
    end

    subgraph "Ürün"
        DOCS["Yardım"]
        API["API başvurusu"]
        CHANGE["Sürüm notları"]
    end

    BLOG --> FEAT
    BLOG --> CASE
    CASE --> FEAT
    CASE --> PRICE
    FEAT --> DOCS
    GUIDE --> BLOG
    GUIDE --> DOCS
    HOME --> FEAT
    HOME --> BLOG
    HOME --> CASE
```

---

## İl ve ilçe sayfaları

Yalnız gerçekten fark olan bölgeler için ayrı sayfa; diğerleri tek kapsam sayfasında.

```mermaid
graph TD
    HOME["Ana sayfa"] --> SRV["Hizmetler"]
    HOME --> REG["Hizmet Bölgelerimiz<br/>/hizmet-bolgeleri"]

    REG --> IST["İstanbul<br/>/hizmet-bolgeleri/istanbul"]
    IST --> KAD["Kadıköy (şube)<br/>/hizmet-bolgeleri/istanbul/kadikoy"]
    IST --> USK["Üsküdar (şube)<br/>/hizmet-bolgeleri/istanbul/uskudar"]

    SRV --> S1["Klima montajı"]
    S1 -.-> KAD
    S1 -.-> USK
    KAD -.-> S1
```

---

## Yeniden düzenleme öncesi ve sonrası

Mevcut ve önerilen yapıyı yan yana karşılaştırır.

```mermaid
graph TD
    subgraph "Önce"
        B_HOME["Ana sayfa"] --> B_P1["Sayfa 1"]
        B_HOME --> B_P2["Sayfa 2"]
        B_HOME --> B_P3["Sayfa 3"]
        B_HOME --> B_P4["Sayfa 4"]
        B_HOME --> B_P5["Sayfa 5"]
        B_HOME --> B_P6["Sayfa 6"]
        B_HOME --> B_P7["Sayfa 7"]
        B_HOME --> B_P8["Sayfa 8"]
    end

    subgraph "Sonra"
        A_HOME["Ana sayfa"] --> A_S1["Özellikler"]
        A_HOME --> A_S2["Kaynaklar"]
        A_HOME --> A_S3["Kurumsal"]
        A_S1 --> A_P1["Özellik A"]
        A_S1 --> A_P2["Özellik B"]
        A_S2 --> A_P3["Blog"]
        A_S2 --> A_P4["Rehberler"]
        A_S3 --> A_P5["Hakkımızda"]
        A_S3 --> A_P6["İletişim"]
    end
```

---

## Renk kodlama

Sayfanın durumunu, önceliğini veya türünü renklerle göster.

```mermaid
graph TD
    HOME["Ana sayfa"] --> FEAT["Özellikler"]
    HOME --> PRICE["Fiyatlar"]
    HOME --> BLOG["Blog"]
    HOME --> NEW["Yeni bölüm"]
    HOME --> REMOVE["Kaldırılacak sayfa"]

    FEAT --> F1["Mevcut özellik"]
    FEAT --> F2["Yeni özellik"]

    style HOME fill:#4CAF50,color:#fff
    style PRICE fill:#4CAF50,color:#fff
    style FEAT fill:#4CAF50,color:#fff
    style BLOG fill:#4CAF50,color:#fff
    style F1 fill:#4CAF50,color:#fff
    style NEW fill:#2196F3,color:#fff
    style F2 fill:#2196F3,color:#fff
    style REMOVE fill:#f44336,color:#fff
```

Renk anahtarı:
- **Yeşil** (`#4CAF50`): Mevcut sayfalar (değişiklik yok)
- **Mavi** (`#2196F3`): Oluşturulacak yeni sayfalar
- **Kırmızı** (`#f44336`): Kaldırılacak veya yönlendirilecek sayfalar
- **Sarı** (`#FFC107`): Yeniden düzenlenecek veya taşınacak sayfalar
- **Mor** (`#9C27B0`): Yüksek öncelikli / CTA sayfaları
