# JSON-LD Örnekleri

Sık kullanılan türler için Türkiye'ye uyarlanmış, geçerli JSON-LD örnekleri. Tüm işletme adları, adresler, telefonlar, barkodlar ve tutarlar uydurmadır; `example.com` yerine kendi adresini, yer tutucu değerler yerine kendi verini yaz. TL tutarları yalnız biçimi gösterir (Kasım 2026 itibarıyla örnek değerler).

Fiyat biçimi hatırlatması: sayfada "1.299,90 TL" yazar, işaretlemede `"price": 1299.90` ve `"priceCurrency": "TRY"` yazılır. Binlik ayırıcı, virgül, "TL" veya "₺" işaretlemeye girmez.

## İçindekiler
- Organization (kurum; iade ve kargo politikasıyla)
- WebSite (site adı)
- Article / BlogPosting
- Product (satıcı listeleme; üstü çizili fiyat, kargo, iade)
- SoftwareApplication (SaaS ve mobil uygulama)
- FAQPage
- HowTo
- BreadcrumbList
- LocalBusiness
- Event
- Birden çok tür (`@graph`)
- Uygulama örneği (Next.js)

## Organization

Ana sayfa veya "Hakkımızda" sayfası için. Google'a göre zorunlu özellik yok. Bu örnekte iade ve kargo politikası kurum düzeyinde verildi; Google, politika tüm ürünlerde aynıysa bunu öneriyor ([iade politikası](https://developers.google.com/search/docs/appearance/structured-data/return-policy) ve [kargo politikası](https://developers.google.com/search/docs/appearance/structured-data/shipping-policy) belgeleri, İngilizce).

- Telefon numarası yer tutucudur; kendi numaranı `+90` ile, başındaki sıfırı atarak yaz.
- İade süresi (`merchantReturnDays`) senin kendi iade politikandır; yasal cayma hakkının altında olamaz ve iade kargo masrafının kime ait olduğu da kurallara bağlıdır: `pazarlama:pazarlama-mevzuati` (bkz. `references/tuketici-ve-abonelik.md`). Hukuki tavsiye değildir.
- Kargo örneği "750 TL ve üzeri siparişte ücretsiz kargo" eşiğini iki koşulla anlatır: eşiğin altı ücretli, eşik ve üstü `0`.

```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "@id": "https://example.com/#organization",
  "name": "Örnek Mağaza",
  "legalName": "Örnek Mağaza Ticaret Limited Şirketi",
  "url": "https://example.com/",
  "logo": "https://example.com/logo.png",
  "sameAs": [
    "https://www.instagram.com/ornekmagaza",
    "https://www.youtube.com/@ornekmagaza",
    "https://www.linkedin.com/company/ornekmagaza"
  ],
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "Örnek Mah. Deneme Sok. No: 1/2",
    "addressLocality": "Kadıköy",
    "addressRegion": "İstanbul",
    "postalCode": "34710",
    "addressCountry": "TR"
  },
  "contactPoint": {
    "@type": "ContactPoint",
    "telephone": "+90-216-000-00-00",
    "contactType": "customer service",
    "availableLanguage": "Turkish"
  },
  "hasMerchantReturnPolicy": {
    "@type": "MerchantReturnPolicy",
    "applicableCountry": "TR",
    "returnPolicyCountry": "TR",
    "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
    "merchantReturnDays": 30,
    "returnMethod": "https://schema.org/ReturnByMail",
    "returnFees": "https://schema.org/FreeReturn"
  },
  "hasShippingService": {
    "@type": "ShippingService",
    "name": "Standart kargo",
    "handlingTime": {
      "@type": "ServicePeriod",
      "duration": {
        "@type": "QuantitativeValue",
        "minValue": 0,
        "maxValue": 1,
        "unitCode": "DAY"
      }
    },
    "shippingConditions": [
      {
        "@type": "ShippingConditions",
        "shippingDestination": { "@type": "DefinedRegion", "addressCountry": "TR" },
        "orderValue": { "@type": "MonetaryAmount", "minValue": 0, "maxValue": 749.99, "currency": "TRY" },
        "shippingRate": { "@type": "MonetaryAmount", "value": 89.90, "currency": "TRY" },
        "transitTime": {
          "@type": "ServicePeriod",
          "duration": { "@type": "QuantitativeValue", "minValue": 1, "maxValue": 3, "unitCode": "DAY" }
        }
      },
      {
        "@type": "ShippingConditions",
        "shippingDestination": { "@type": "DefinedRegion", "addressCountry": "TR" },
        "orderValue": { "@type": "MonetaryAmount", "minValue": 750, "currency": "TRY" },
        "shippingRate": { "@type": "MonetaryAmount", "value": 0, "currency": "TRY" },
        "transitTime": {
          "@type": "ServicePeriod",
          "duration": { "@type": "QuantitativeValue", "minValue": 1, "maxValue": 3, "unitCode": "DAY" }
        }
      }
    ]
  }
}
```

---

## WebSite (site adı)

Ana sayfada site adını bildirmek için. Google site bağlantıları arama kutusunu Kasım 2024'te kaldırdı; `SearchAction` eklemek onu geri getirmez. `WebSite` işaretlemesini site adı için tut ([duyuru](https://developers.google.com/search/blog/2024/10/sitelinks-search-box), İngilizce).

```json
{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "name": "Örnek Mağaza",
  "alternateName": "Örnek",
  "url": "https://example.com/",
  "inLanguage": "tr-TR"
}
```

---

## Article / BlogPosting

Blog yazısı ve haber için. Tarihler ISO 8601 ve Türkiye saatiyle (`+03:00`).

```json
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "Kışlık Mont Seçerken Dikkat Edilecek 7 Nokta",
  "image": "https://example.com/blog/kislik-mont-secimi.jpg",
  "datePublished": "2026-11-15T09:00:00+03:00",
  "dateModified": "2026-11-20T14:30:00+03:00",
  "inLanguage": "tr-TR",
  "author": {
    "@type": "Person",
    "name": "Örnek Yazar",
    "url": "https://example.com/yazarlar/ornek-yazar"
  },
  "publisher": {
    "@type": "Organization",
    "name": "Örnek Mağaza",
    "logo": {
      "@type": "ImageObject",
      "url": "https://example.com/logo.png"
    }
  },
  "description": "Dolgu türü, su geçirmezlik ve beden seçimiyle kışlık mont rehberi.",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://example.com/blog/kislik-mont-secimi"
  }
}
```

---

## Product (satıcı listeleme)

Ürünü doğrudan satan sayfa için ([satıcı listeleme belgesi](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing), İngilizce). Bu örnekte:

- Sayfada "~~1.599,90 TL~~ 1.299,90 TL" yazar. Güncel fiyat `price`, eski fiyat `priceSpecification` içinde `StrikethroughPrice` ile verilir; güncel fiyata `priceType` yazılmaz.
- Eski fiyat, indirim öncesi fiyat kuralına uymalı; fiyatlar KDV dâhil olmalı: `pazarlama:pazarlama-mevzuati` (bkz. `references/indirim-ve-fiyat.md`). Hukuki tavsiye değildir.
- `gtin13` yer tutucudur; ürünün gerçek barkodunu yalnız rakamla yaz.
- `aggregateRating` yalnız bu sayfada görünen ve ürünü satın alanlardan toplanan yorumlara dayanmalı: `pazarlama:pazarlama-mevzuati` (bkz. `references/reklam-ve-etkileyici.md`). Hukuki tavsiye değildir.
- Kurum düzeyinde iade ve kargo politikası verdiysen (yukarıdaki Organization örneği) `shippingDetails` ve `hasMerchantReturnPolicy` ürün düzeyinde gerekmez; ürün düzeyindeki bilgi kurum düzeyindekinin önüne geçer.

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Örnek Marka Su Geçirmez Kışlık Mont",
  "image": [
    "https://example.com/urunler/kislik-mont-1.jpg",
    "https://example.com/urunler/kislik-mont-2.jpg"
  ],
  "description": "Kapüşonlu, su geçirmez, elyaf dolgulu kadın kışlık mont.",
  "sku": "MONT-001-SIYAH-M",
  "gtin13": "8690000000005",
  "brand": {
    "@type": "Brand",
    "name": "Örnek Marka"
  },
  "offers": {
    "@type": "Offer",
    "url": "https://example.com/urun/su-gecirmez-kislik-mont",
    "price": 1299.90,
    "priceCurrency": "TRY",
    "priceSpecification": {
      "@type": "UnitPriceSpecification",
      "priceType": "https://schema.org/StrikethroughPrice",
      "price": 1599.90,
      "priceCurrency": "TRY"
    },
    "availability": "https://schema.org/InStock",
    "itemCondition": "https://schema.org/NewCondition",
    "shippingDetails": {
      "@type": "OfferShippingDetails",
      "shippingRate": {
        "@type": "MonetaryAmount",
        "value": 0,
        "currency": "TRY"
      },
      "shippingDestination": {
        "@type": "DefinedRegion",
        "addressCountry": "TR"
      },
      "deliveryTime": {
        "@type": "ShippingDeliveryTime",
        "handlingTime": {
          "@type": "QuantitativeValue",
          "minValue": 0,
          "maxValue": 1,
          "unitCode": "DAY"
        },
        "transitTime": {
          "@type": "QuantitativeValue",
          "minValue": 1,
          "maxValue": 3,
          "unitCode": "DAY"
        }
      }
    },
    "hasMerchantReturnPolicy": {
      "@type": "MerchantReturnPolicy",
      "applicableCountry": "TR",
      "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
      "merchantReturnDays": 30,
      "returnMethod": "https://schema.org/ReturnByMail",
      "returnFees": "https://schema.org/FreeReturn"
    }
  },
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": 4.8,
    "reviewCount": 127
  }
}
```

---

## SoftwareApplication

SaaS ve mobil uygulama tanıtım sayfası için ([yazılım uygulaması belgesi](https://developers.google.com/search/docs/appearance/structured-data/software-app), İngilizce). Google bu görünüm için `name`, `offers.price` ve puan ya da yorum istiyor. Ücretsiz uygulamada `price` değeri `0` olur.

SaaS örneği (ücretli plan, aylık KDV dâhil fiyat):

```json
{
  "@context": "https://schema.org",
  "@type": "SoftwareApplication",
  "name": "Örnek Ön Muhasebe",
  "applicationCategory": "BusinessApplication",
  "operatingSystem": "Web",
  "inLanguage": "tr-TR",
  "offers": {
    "@type": "Offer",
    "price": 499.00,
    "priceCurrency": "TRY"
  },
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": 4.6,
    "ratingCount": 1250
  }
}
```

Mobil uygulama örneği (ücretsiz indirme). Puan, bu sayfada görünen ve kullanıcılardan toplanan değerlendirmelerden gelmeli; App Store veya Google Play puanını kendi sayfanda işaretleme.

```json
{
  "@context": "https://schema.org",
  "@type": "MobileApplication",
  "name": "Örnek Fit",
  "applicationCategory": "HealthApplication",
  "operatingSystem": "iOS, Android",
  "offers": {
    "@type": "Offer",
    "price": 0,
    "priceCurrency": "TRY"
  },
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": 4.5,
    "ratingCount": 860
  }
}
```

---

## FAQPage

Sayfada görünen sıkça sorulan sorular için, işaretlemeye ihtiyaç duyan bir tüketici varsa. Google SSS zengin sonuçlarını Mayıs 2026'da kaldırdı; bu örnek Google'da açılır soru-cevap görünümü sağlamaz. Sözlük geçerliliği için Schema.org Doğrulayıcı'yı kullan; zengin sonuç testinin bunu algılamaması hata değildir ([belge güncellemeleri](https://developers.google.com/search/updates), İngilizce).

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "inLanguage": "tr-TR",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Siparişim ne zaman kargoya verilir?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Hafta içi saat 14.00'e kadar verilen siparişler aynı gün kargoya teslim edilir."
      }
    },
    {
      "@type": "Question",
      "name": "İade nasıl yapılır?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Hesabım > Siparişlerim sayfasından iade talebi oluşturup size verilen kodla ürünü anlaşmalı kargoya ücretsiz teslim edebilirsiniz."
      }
    }
  ]
}
```

---

## HowTo

Adım adım rehber içerik için, işaretlemeye ihtiyaç duyan bir tüketici varsa. Google HowTo zengin sonuçlarını Eylül 2023'te kaldırdı; bu örnek o görünümü geri getirmez ([duyuru](https://developers.google.com/search/blog/2023/08/howto-faq-changes), İngilizce).

```json
{
  "@context": "https://schema.org",
  "@type": "HowTo",
  "name": "Mont Bedeninizi Nasıl Ölçersiniz?",
  "inLanguage": "tr-TR",
  "totalTime": "PT5M",
  "step": [
    {
      "@type": "HowToStep",
      "name": "Göğüs çevresini ölçün",
      "text": "Mezurayı göğsün en geniş yerinden, yere paralel tutarak geçirin.",
      "url": "https://example.com/beden-rehberi#adim-1"
    },
    {
      "@type": "HowToStep",
      "name": "Kol boyunu ölçün",
      "text": "Omuz başından bileğe kadar, kol hafif bükülüyken ölçün.",
      "url": "https://example.com/beden-rehberi#adim-2"
    },
    {
      "@type": "HowToStep",
      "name": "Beden tablosuyla karşılaştırın",
      "text": "Ölçülerinizi ürün sayfasındaki beden tablosuyla karşılaştırın.",
      "url": "https://example.com/beden-rehberi#adim-3"
    }
  ]
}
```

---

## BreadcrumbList

İçerik haritası (breadcrumb) olan her sayfa için ([içerik haritası belgesi](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb), İngilizce). `name` sayfadaki Türkçe başlıktır, `item` sitedeki gerçek adrestir (Türkçe karaktersiz slug kullanıyorsan aynen öyle). Son öğede `item` yazılmayabilir.

```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Ana Sayfa",
      "item": "https://example.com/"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "Kadın Giyim",
      "item": "https://example.com/kadin-giyim"
    },
    {
      "@type": "ListItem",
      "position": 3,
      "name": "Kışlık Mont",
      "item": "https://example.com/kadin-giyim/kislik-mont"
    }
  ]
}
```

---

## LocalBusiness

Mağaza, şube veya yerel hizmet sayfası için ([yerel işletme belgesi](https://developers.google.com/search/docs/appearance/structured-data/local-business), İngilizce). Türkiye adresi: `addressLocality` ilçe, `addressRegion` il. Telefon ülke ve alan koduyla, koordinatlar en az 5 ondalık basamakla yazılır. Gün adları schema.org'un İngilizce değerleridir.

```json
{
  "@context": "https://schema.org",
  "@type": "Bakery",
  "@id": "https://example.com/subeler/kadikoy#isletme",
  "name": "Örnek Fırın Kadıköy",
  "image": "https://example.com/subeler/kadikoy.jpg",
  "url": "https://example.com/subeler/kadikoy",
  "telephone": "+90-216-000-00-00",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "Örnek Mah. Deneme Sok. No: 1/2",
    "addressLocality": "Kadıköy",
    "addressRegion": "İstanbul",
    "postalCode": "34710",
    "addressCountry": "TR"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": 40.99000,
    "longitude": 29.02500
  },
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
      "opens": "07:00",
      "closes": "20:00"
    },
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": "Sunday",
      "opens": "08:00",
      "closes": "14:00"
    }
  ],
  "priceRange": "₺₺"
}
```

---

## Event

Etkinlik ve webinar sayfası için. Türkiye saati `+03:00`. Ücretli etkinlikte bilet fiyatı KDV dâhil ve `TRY`.

```json
{
  "@context": "https://schema.org",
  "@type": "Event",
  "name": "E-Ticarette Kampanya Planlama Webinarı",
  "startDate": "2027-03-12T10:00:00+03:00",
  "endDate": "2027-03-12T12:00:00+03:00",
  "eventAttendanceMode": "https://schema.org/OnlineEventAttendanceMode",
  "eventStatus": "https://schema.org/EventScheduled",
  "inLanguage": "tr-TR",
  "location": {
    "@type": "VirtualLocation",
    "url": "https://example.com/webinar/kampanya-planlama"
  },
  "image": "https://example.com/webinar/kampanya-planlama.jpg",
  "description": "Bayram, Efsane Cuma ve yılbaşı kampanyalarını önceden planlamak için uygulamalı webinar.",
  "offers": {
    "@type": "Offer",
    "url": "https://example.com/webinar/kampanya-planlama/bilet",
    "price": 250.00,
    "priceCurrency": "TRY",
    "availability": "https://schema.org/InStock",
    "validFrom": "2027-01-15T00:00:00+03:00"
  },
  "organizer": {
    "@type": "Organization",
    "name": "Örnek Mağaza",
    "url": "https://example.com/"
  }
}
```

---

## Birden çok tür (`@graph`)

Bir sayfada birden çok türü birleştirmek için. `@id` ile türler birbirine bağlanır; aynı kurumu her türde yeniden yazmak gerekmez.

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://example.com/#organization",
      "name": "Örnek Mağaza",
      "url": "https://example.com/",
      "logo": "https://example.com/logo.png"
    },
    {
      "@type": "WebSite",
      "@id": "https://example.com/#website",
      "url": "https://example.com/",
      "name": "Örnek Mağaza",
      "inLanguage": "tr-TR",
      "publisher": {
        "@id": "https://example.com/#organization"
      }
    },
    {
      "@type": "BreadcrumbList",
      "itemListElement": [
        {
          "@type": "ListItem",
          "position": 1,
          "name": "Ana Sayfa",
          "item": "https://example.com/"
        },
        {
          "@type": "ListItem",
          "position": 2,
          "name": "Hakkımızda"
        }
      ]
    }
  ]
}
```

---

## Uygulama örneği (Next.js)

```jsx
export default function ProductPage({ product }) {
  const schema = {
    "@context": "https://schema.org",
    "@type": "Product",
    name: product.name,
    // ... diğer özellikler (fiyat sayı olarak: product.price, para birimi "TRY")
  };

  return (
    <>
      <Head>
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{ __html: JSON.stringify(schema).replace(/</g, '\\u003c') }}
        />
      </Head>
      {/* Sayfa içeriği */}
    </>
  );
}
```

JSON-LD ham HTML olarak eklendiğinde, JSON kaçışı tek başına yeterli değildir. Tarayıcı `<script>` içeriğini JSON olarak değil düz metin olarak okur ve ilk `</script>` dizisini gördüğü yerde elemanı kapatır; ürün adında ya da kullanıcı yorumunda `</script>` geçerse geri kalan metin sayfaya HTML olarak düşer ve araya kod sokulabilir (HTML enjeksiyonu). Bu yüzden `</script>` JSON-LD içinde ham hâliyle hiç bulunmamalı. Yukarıdaki örnekteki gibi serileştirilmiş JSON'daki her `<` karakterini `\u003c` dizisiyle değiştir (JavaScript kaynağında `'\\u003c'` yazılır, çıktıya `\u003c` olarak geçer). JSON ayrıştırıcısı `\u003c` dizisini yeniden `<` karakterine çevirir; ürün metni aynen geri gelir ama HTML ayrıştırıcısı artık `</script>` görmez. Bunu kaynak veriden karakter silerek değil, HTML'e gömme noktasında yap. Ayrıntı: [Next.js JSON-LD rehberi](https://nextjs.org/docs/app/guides/json-ld) (İngilizce).

Fiyatı veritabanından alırken Türkçe biçimli metni (`"1.299,90"`) işaretlemeye koyma; sayısal alanı (`1299.90`) kullan. Sayfada gösterirken Türkçe biçime çevirmek ayrı bir iştir (ör. `Intl.NumberFormat("tr-TR", { style: "currency", currency: "TRY" })`).
