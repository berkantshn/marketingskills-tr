# Site Türü Şablonları

Sık görülen site türleri için ASCII ağaç, URL haritası ve menü önerisiyle tam sayfa hiyerarşisi şablonları. URL'ler Türkçe slug kuralıyla yazıldı (harf çevirisi, küçük harf, tire); ayrıntı `pazarlama:seo-denetimi` → `references/turkce-seo.md`. Yasal sayfaların hangisinin gerektiği işletmeye göre değişir; SKILL.md'deki "Türkiye'de yasal sayfalar" bölümüne bak.

---

## SaaS / abonelik pazarlama sitesi

Örnek: küçük işletmelere ön muhasebe ve e-Fatura yazılımı.

### Sayfa hiyerarşisi

```
Ana sayfa (/)
├── Özellikler (/ozellikler)
│   ├── e-Fatura ve e-Arşiv (/ozellikler/e-fatura)
│   ├── Stok takibi (/ozellikler/stok-takibi)
│   └── Raporlar (/ozellikler/raporlar)
├── Fiyatlar (/fiyatlar)
├── Müşteriler (/musteriler)
│   ├── Müşteri hikâyesi 1 (/musteriler/firma-adi)
│   └── Müşteri hikâyesi 2 (/musteriler/firma-adi-2)
├── Kaynaklar (/kaynaklar)
│   ├── Blog (/blog)
│   │   └── [Yazılar] (/blog/yazi-slug)
│   ├── Şablonlar (/kaynaklar/sablonlar)
│   │   └── [Şablon] (/kaynaklar/sablonlar/sablon-slug)
│   └── Rehberler (/kaynaklar/rehberler)
│       └── [Rehber] (/kaynaklar/rehberler/rehber-slug)
├── Entegrasyonlar (/entegrasyonlar)
│   └── [Entegrasyon] (/entegrasyonlar/entegrasyon-adi)
├── Yardım (/yardim)
│   ├── Başlangıç (/yardim/baslangic)
│   ├── Kılavuzlar (/yardim/kilavuzlar)
│   └── API başvurusu (/yardim/api)
├── Hakkımızda (/hakkimizda)
│   └── Kariyer (/hakkimizda/kariyer)
├── İletişim (/iletisim)
├── Karşılaştırma (/karsilastirma)
│   └── [Rakip] (/karsilastirma/rakip-adi)
├── KVKK Aydınlatma Metni (/kvkk-aydinlatma-metni)
├── Çerez Politikası (/cerez-politikasi)
├── Kullanım Koşulları (/kullanim-kosullari)
└── Abonelik Sözleşmesi (/abonelik-sozlesmesi)
```

### URL haritası

| Sayfa | URL | Menüdeki yeri | Öncelik |
|---|---|---|---|
| Ana sayfa | `/` | Üst menü (logo) | Kritik |
| Özellikler | `/ozellikler` | Üst menü | Yüksek |
| Özellik sayfaları | `/ozellikler/{slug}` | Üst menü açılır | Orta |
| Fiyatlar | `/fiyatlar` | Üst menü | Kritik |
| Müşteriler | `/musteriler` | Üst menü | Orta |
| Müşteri hikâyeleri | `/musteriler/{slug}` | Müşteriler açılır | Orta |
| Blog | `/blog` | Üst menü (Kaynaklar) | Yüksek |
| Blog yazıları | `/blog/{slug}` | — | Orta |
| Entegrasyonlar | `/entegrasyonlar` | Üst menü | Orta |
| Yardım | `/yardim` | Üst menü | Orta |
| Karşılaştırma | `/karsilastirma/{slug}` | Alt bilgi | Yüksek (SEO) |
| Hakkımızda | `/hakkimizda` | Alt bilgi | Düşük |
| Yasal sayfalar | `/kvkk-aydinlatma-metni` vb. | Alt bilgi (Yasal) + kayıt ve ödeme adımı | Zorunlu |
| Deneme CTA | `/kayit` veya `/fiyatlar` | Üst menü (CTA düğmesi) | Kritik |

### Menü

**Üst menü (6 öğe + CTA):** Özellikler | Fiyatlar | Müşteriler | Kaynaklar | Entegrasyonlar | Yardım | [Ücretsiz Dene]

**Alt bilgi sütunları:**
- Ürün: Özellikler, Fiyatlar, Entegrasyonlar, Yenilikler, Güvenlik
- Kaynaklar: Blog, Şablonlar, Rehberler, Müşteri hikâyeleri
- Kurumsal: Hakkımızda, Kariyer, İletişim, Basın
- Yasal: KVKK Aydınlatma Metni, Çerez Politikası, Kullanım Koşulları, Abonelik Sözleşmesi

Abonelik iptal yolu hesap ayarlarında kolay bulunur olmalı; kurallar için `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md` (hukuki tavsiye değildir).

---

## Mobil uygulama tanıtım sitesi

Örnek: abonelikli bir dil öğrenme uygulaması. Sitenin ana işi mağazaya yönlendirmek, mağaza kaydının istediği sayfaları (gizlilik politikası, destek) barındırmak ve arama trafiği toplamaktır.

### Sayfa hiyerarşisi

```
Ana sayfa (/)
├── Özellikler (/ozellikler)
├── Fiyatlar (/fiyatlar)
├── Blog (/blog)
│   └── [Yazılar] (/blog/yazi-slug)
├── Sıkça Sorulan Sorular (/sss)
├── Destek (/destek)
├── Hakkımızda (/hakkimizda)
├── Gizlilik Politikası (/gizlilik-politikasi)
├── KVKK Aydınlatma Metni (/kvkk-aydinlatma-metni)
├── Çerez Politikası (/cerez-politikasi)
└── Kullanım Koşulları (/kullanim-kosullari)
```

### Menü

**Üst menü (4 öğe + CTA):** Özellikler | Fiyatlar | Blog | SSS | [Uygulamayı İndir]

Mobilde "Uygulamayı İndir" düğmesi ziyaretçinin cihazına göre doğru mağazaya gitmeli; masaüstünde iki mağaza rozeti yan yana. Gizlilik politikası ve destek sayfalarının URL'si kalıcı olmalı, çünkü mağaza kayıtları bu adreslere bağlanır (`pazarlama:uygulama-magazasi`).

---

## İçerik / blog sitesi

### Sayfa hiyerarşisi

```
Ana sayfa (/)
├── Blog (/blog)
│   ├── [Kategori: Konu A] (/blog/kategori/konu-a)
│   ├── [Kategori: Konu B] (/blog/kategori/konu-b)
│   ├── [Kategori: Konu C] (/blog/kategori/konu-c)
│   └── [Yazılar] (/blog/yazi-slug)
├── Bülten (/bulten)
├── Kaynaklar (/kaynaklar)
│   ├── Rehberler (/kaynaklar/rehberler)
│   │   └── [Rehber] (/kaynaklar/rehberler/rehber-slug)
│   └── Araçlar (/kaynaklar/araclar)
│       └── [Araç] (/kaynaklar/araclar/arac-slug)
├── Hakkımızda (/hakkimizda)
├── İletişim (/iletisim)
├── KVKK Aydınlatma Metni (/kvkk-aydinlatma-metni)
└── Çerez Politikası (/cerez-politikasi)
```

### URL haritası

| Sayfa | URL | Menüdeki yeri | Öncelik |
|---|---|---|---|
| Ana sayfa | `/` | Üst menü (logo) | Kritik |
| Blog ana sayfası | `/blog` | Üst menü | Yüksek |
| Kategoriler | `/blog/kategori/{slug}` | Üst menü açılır | Orta |
| Yazılar | `/blog/{slug}` | — | Orta |
| Bülten | `/bulten` | Üst menü (CTA) | Yüksek |
| Rehberler | `/kaynaklar/rehberler` | Üst menü | Orta |
| Hakkımızda | `/hakkimizda` | Üst menü | Düşük |

### Menü

**Üst menü (4 öğe + CTA):** Blog | Kaynaklar | Hakkımızda | İletişim | [Bültene Katıl]

**Kenar menüsü** (blogda): Kategoriler, Çok okunanlar, bülten kayıt formu. Bülten formunda aydınlatma metni bağlantısı ve ticari ileti onayı ayrı olmalı: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` ve `references/iys-ticari-ileti.md` (hukuki tavsiye değildir).

---

## E-ticaret

Örnek: giyim ve ayakkabı mağazası. Kategori ağacını müşterinin arama kalıbına göre kur (SKILL.md → "E-ticarette kategori ve ürün URL'leri"). Hazır altyapıda URL kalıbı altyapıya bağlıdır; aşağıdaki kalıp bir hedeftir, altyapının ürettiği adresle karşılaştır ([altyapi-ve-tasima.md](altyapi-ve-tasima.md)).

### Sayfa hiyerarşisi

```
Ana sayfa (/)
├── Kadın (/kadin)
│   ├── Ayakkabı (/kadin/ayakkabi)
│   │   ├── Spor Ayakkabı (/kadin/ayakkabi/spor-ayakkabi)
│   │   └── Bot (/kadin/ayakkabi/bot)
│   └── Giyim (/kadin/giyim)
├── Erkek (/erkek)
│   └── ...
├── Çocuk (/cocuk)
│   └── ...
├── [Ürün] (/urun-slug)
├── Yeni Gelenler (/yeni-gelenler)
├── Çok Satanlar (/cok-satanlar)
├── Kampanyalar (/kampanyalar)
│   └── [Kampanya] (/kampanyalar/efsane-cuma)
├── Markalar (/markalar)
│   └── [Marka] (/marka/marka-adi)
├── Blog (/blog)
│   └── [Yazılar] (/blog/yazi-slug)
├── Hakkımızda (/hakkimizda)
├── Yardım (/yardim)
│   ├── Sıkça Sorulan Sorular (/yardim/sss)
│   ├── Kargo ve Teslimat (/yardim/kargo-ve-teslimat)
│   ├── İade ve Değişim (/iade-ve-degisim)
│   └── Sipariş Takibi (/siparis-takibi)
├── İletişim (/iletisim)
├── Sepet (/sepet)
├── Hesabım (/hesabim)
├── KVKK Aydınlatma Metni (/kvkk-aydinlatma-metni)
├── Çerez Politikası (/cerez-politikasi)
├── Mesafeli Satış Sözleşmesi (/mesafeli-satis-sozlesmesi)
├── Ön Bilgilendirme Formu (/on-bilgilendirme-formu)
└── Üyelik Sözleşmesi (/uyelik-sozlesmesi)
```

### URL haritası

| Sayfa | URL | Menüdeki yeri | Öncelik |
|---|---|---|---|
| Ana sayfa | `/` | Üst menü (logo) | Kritik |
| Ana kategoriler | `/{kategori}` | Üst menü (mega menü) | Kritik |
| Alt kategoriler | `/{kategori}/{alt-kategori}` | Mega menü | Yüksek |
| Ürünler | `/{urun-slug}` | — | Yüksek |
| Kampanyalar | `/kampanyalar/{slug}` | Üst menü (vurgulu) | Yüksek |
| Yeni Gelenler, Çok Satanlar | `/yeni-gelenler`, `/cok-satanlar` | Üst menü | Orta |
| Markalar | `/marka/{slug}` | Mega menü veya alt bilgi | Orta |
| Sepet | `/sepet` | Üst menü (simge + sayı) | Kritik |
| Hesabım | `/hesabim` | Üst menü (simge) | Orta |
| İletişim | `/iletisim` | Alt bilgi + ana sayfadan doğrudan | Zorunlu |
| İade ve Değişim | `/iade-ve-degisim` | Alt bilgi + ürün sayfası | Yüksek |
| Mesafeli satış ve ön bilgilendirme | `/mesafeli-satis-sozlesmesi`, `/on-bilgilendirme-formu` | Alt bilgi + ödeme adımı (siparişe özel hâli) | Zorunlu |

### Menü

**Üst menü (5 öğe + arama, sepet, hesap):** Kadın (mega menü) | Erkek (mega menü) | Çocuk | Yeni Gelenler | Kampanyalar | [Arama] [Hesabım] [Sepetim]

**Mega menü:** Alt kategori sütunları, sütun altında "Tümünü gör" bağlantısı, öne çıkan kampanya görseli.

**Üst şerit (isteğe bağlı):** Ücretsiz kargo eşiği, taksit veya kampanya duyurusu; tek satır ve kapatılabilir.

**Alt bilgi:** Yardım (SSS, Kargo ve Teslimat, İade ve Değişim, Sipariş Takibi), Kurumsal (Hakkımızda, İletişim, Kariyer), Yasal (KVKK Aydınlatma Metni, Çerez Politikası, Mesafeli Satış Sözleşmesi, Ön Bilgilendirme Formu, Üyelik Sözleşmesi), ödeme yöntemleri, müşteri hizmetleri ve WhatsApp, çerez tercihleri bağlantısı.

---

## Dokümantasyon / yardım merkezi

### Sayfa hiyerarşisi

```
Doküman ana sayfası (/dokuman)
├── Başlangıç (/dokuman/baslangic)
│   ├── Kurulum (/dokuman/baslangic/kurulum)
│   ├── Hızlı başlangıç (/dokuman/baslangic/hizli-baslangic)
│   └── Yapılandırma (/dokuman/baslangic/yapilandirma)
├── Kılavuzlar (/dokuman/kilavuzlar)
│   ├── Kılavuz A (/dokuman/kilavuzlar/kilavuz-a)
│   └── Kılavuz B (/dokuman/kilavuzlar/kilavuz-b)
├── API başvurusu (/dokuman/api)
│   ├── Kimlik doğrulama (/dokuman/api/kimlik-dogrulama)
│   ├── Uç noktalar (/dokuman/api/uc-noktalar)
│   └── Webhook'lar (/dokuman/api/webhooklar)
├── Örnekler (/dokuman/ornekler)
│   └── [Örnek] (/dokuman/ornekler/ornek-slug)
├── Sürüm notları (/dokuman/surum-notlari)
└── SSS (/dokuman/sss)
```

### URL haritası

| Sayfa | URL | Menüdeki yeri | Öncelik |
|---|---|---|---|
| Doküman ana sayfası | `/dokuman` | Üst menü | Yüksek |
| Başlangıç | `/dokuman/baslangic` | Kenar menüsü (üstte) | Kritik |
| Kılavuzlar | `/dokuman/kilavuzlar` | Kenar menüsü | Yüksek |
| API başvurusu | `/dokuman/api` | Kenar menüsü | Yüksek |
| Sürüm notları | `/dokuman/surum-notlari` | Kenar menüsü (altta) | Düşük |

### Menü

**Üst menü:** Doküman | API | Blog | Topluluk | GitHub | [Panele Git]

**Kenar menüsü** (kalıcı, solda): Başlangıç, Kılavuzlar, API başvurusu, Örnekler, Sürüm notları; açılıp kapanan alt bölümlerle.

**Sayfa içi:** Her doküman sayfasının altında Önceki / Sonraki gezinmesi.

Yazılımcı kitlesi API ve kod terimlerini İngilizce arar; başlıkta Türkçe kullan, terimin İngilizcesini metinde bir kez geçir ("uç nokta (endpoint)").

---

## Karma SaaS + içerik

### Sayfa hiyerarşisi

```
Ana sayfa (/)
├── Ürün (/urun)
│   ├── Özellik A (/urun/ozellik-a)
│   ├── Özellik B (/urun/ozellik-b)
│   └── Özellik C (/urun/ozellik-c)
├── Çözümler (/cozumler)
│   ├── Kullanım alanına göre (/cozumler/kullanim-alani-slug)
│   └── Sektöre göre (/cozumler/sektor-slug)
├── Fiyatlar (/fiyatlar)
├── Blog (/blog)
│   ├── [Kategori] (/blog/kategori/slug)
│   └── [Yazılar] (/blog/yazi-slug)
├── Kaynaklar (/kaynaklar)
│   ├── Rehberler (/kaynaklar/rehberler)
│   ├── Şablonlar (/kaynaklar/sablonlar)
│   ├── Webinarlar (/kaynaklar/webinarlar)
│   └── Müşteri hikâyeleri (/kaynaklar/musteri-hikayeleri)
├── Yardım (/yardim)
│   ├── Başlangıç (/yardim/baslangic)
│   └── API (/yardim/api)
├── Entegrasyonlar (/entegrasyonlar)
│   └── [Entegrasyon] (/entegrasyonlar/slug)
├── Karşılaştırma (/karsilastirma)
│   └── [Rakip] (/karsilastirma/rakip-slug)
├── Hakkımızda (/hakkimizda)
│   └── Kariyer (/hakkimizda/kariyer)
├── İletişim (/iletisim)
├── KVKK Aydınlatma Metni (/kvkk-aydinlatma-metni)
├── Çerez Politikası (/cerez-politikasi)
└── Kullanım Koşulları (/kullanim-kosullari)
```

### Menü

**Üst menü (7 öğe + CTA):** Ürün | Çözümler | Fiyatlar | Kaynaklar | Blog | Yardım | Entegrasyonlar | [Ücretsiz Dene]

Ürün (özellik listesi), Çözümler (kullanım alanları + sektörler) ve Kaynaklar (blog, rehberler, şablonlar, webinarlar, müşteri hikâyeleri) için mega menü kullan. Türkçe menü adları uzun olduğu için yedi öğe dar ekranlarda sığmayabilir; sığmıyorsa Blog'u Kaynaklar'ın altına al.

---

## Küçük işletme / yerel hizmet

Örnek: bir şehirde hizmet veren klima servisi veya diş kliniği.

### Sayfa hiyerarşisi

```
Ana sayfa (/)
├── Hizmetler (/hizmetler)
│   ├── Hizmet A (/hizmetler/hizmet-a)
│   ├── Hizmet B (/hizmetler/hizmet-b)
│   └── Hizmet C (/hizmetler/hizmet-c)
├── Hizmet Bölgelerimiz (/hizmet-bolgeleri)
│   └── [Yalnız gerçekten fark olan bölgeler] (/hizmet-bolgeleri/il/ilce)
├── Hakkımızda (/hakkimizda)
├── Müşteri Yorumları (/yorumlar)
├── Blog (/blog)
│   └── [Yazılar] (/blog/yazi-slug)
├── İletişim (/iletisim)
├── KVKK Aydınlatma Metni (/kvkk-aydinlatma-metni)
└── Çerez Politikası (/cerez-politikasi)
```

### URL haritası

| Sayfa | URL | Menüdeki yeri | Öncelik |
|---|---|---|---|
| Ana sayfa | `/` | Üst menü (logo) | Kritik |
| Hizmetler | `/hizmetler` | Üst menü | Yüksek |
| Hizmet sayfaları | `/hizmetler/{slug}` | Üst menü açılır | Yüksek |
| Hizmet bölgeleri | `/hizmet-bolgeleri` | Üst menü veya alt bilgi | Orta |
| Hakkımızda | `/hakkimizda` | Üst menü | Orta |
| Müşteri yorumları | `/yorumlar` | Üst menü | Orta |
| Blog | `/blog` | Üst menü | Düşük |
| İletişim | `/iletisim` | Üst menü (CTA) | Yüksek |

### Menü

**Üst menü (4-5 öğe + CTA):** Hizmetler | Hizmet Bölgelerimiz | Hakkımızda | Yorumlar | [Hemen Ara] veya [WhatsApp'tan Yaz]

Basit tut. Küçük işletme siteleri yatay olmalı (en fazla 1-2 düzey); her sayfaya üst menüden ulaşılabilmeli. Mobilde telefon ve WhatsApp düğmesi her zaman görünür olsun. İl ve ilçe sayfalarını açmadan önce SKILL.md → "İl ve ilçe sayfaları" bölümünü oku; yorum gösterme kuralları için `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (hukuki tavsiye değildir).
