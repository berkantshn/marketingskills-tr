# Liste Kiti

Dizinlerin, yorum sitelerinin, kayıtların ve awesome listelerinin çoğu aynı 20-25 bilgiyi farklı uzunluk sınırlarıyla ister. Kiti ilk kayıttan önce bir kez doldur, sonra hep buradan kopyala. Böylece bilgiler bütün listelerde tutarlı kalır (her yerde aynı ad, adres, fiyat ve kategori); bu hem moderatörlerin hem yapay zekâ motorlarının listeleri tek bir ürünle eşleştirmesine yardım eder.

Kit, bilgileri ve her uzunlukta metnin temel sürümünü tutar. Kural 3 yine geçerlidir: her katmandan önce giriş cümlesini ve vurguyu [konumlandirma-varyasyonlari.md](konumlandirma-varyasyonlari.md) ile uyarla. Bilgiler aynı kalır, çerçeve değişir.

Kiti `listing-kit.json` (veya `.md`) olarak depoya veya ortak bir klasöre kaydet ki sonraki kayıtlar, yeniden lansmanlar ve ekip arkadaşları aynı kaynağı kullansın. Kitte şifre, API anahtarı veya kişisel telefon tutma.

---

## Sormadan önce topla

Önce mevcut olandan doldur, kullanıcıya yalnız eksikleri sor:

- Depodaki `package.json`, `README.md` ve eklenti veya kayıt manifestoları
- Ana sayfanın `<title>` etiketi, meta açıklaması ve Open Graph etiketleri
- Fiyat, gizlilik/aydınlatma, kullanım koşulları ve iletişim sayfaları
- Deponun public veya assets klasöründeki logo, favicon ve ekran görüntüsü dosyaları
- Varsa `.agents/urun-pazarlama.md` (yoksa `.agents/product-marketing.md`): kitle, rakipler ve konumlandırma

Kaynaklar arasında uyuşmayan bir şey görürsen (iki farklı slogan, fiyat sayfasında eski bir fiyat) kullanmadan önce hangisinin güncel olduğunu sor.

---

## Şablon

Anahtar adları, araçlarla ve orijinal paketle uyumlu kalsın diye İngilizcedir. Türk listeleri için Türkçe metinleri `copy_tr` altında tut.

```json
{
  "product": {
    "name": "",
    "url": "https://",
    "pricing_url": "",
    "privacy_url": "",
    "terms_url": "",
    "contact_url": "",
    "listing_email": "",
    "launch_date": "",
    "company_name_public": "",
    "github_repo": ""
  },
  "copy": {
    "tagline_40": "",
    "tagline_60": "",
    "summary_100": "",
    "summary_160": "",
    "description_500": "",
    "description_150_words": "",
    "awesome_list_line": "- [Name](https://url) - Plain one-line description.",
    "key_features": [],
    "founder_story": ""
  },
  "copy_tr": {
    "slogan_60": "",
    "ozet_160": "",
    "aciklama_500": "",
    "aciklama_120_kelime": "",
    "yerel_uyum": []
  },
  "taxonomy": {
    "primary_category": "",
    "secondary_categories": [],
    "tags": [],
    "alternatives_to": [],
    "audience": "",
    "platforms": []
  },
  "pricing": {
    "model": "free | freemium | free trial | paid | open source",
    "starting_price": "",
    "free_tier": "",
    "checked_on": ""
  },
  "assets": {
    "logo_svg": "",
    "logo_square_1024": "",
    "logo_square_512": "",
    "favicon": "",
    "og_image_1200x630": "",
    "screenshots_1920x1080": [],
    "screenshots_1280x800": [],
    "demo_video_url": ""
  },
  "agent": {
    "mcp_endpoint": "",
    "mcp_registry_name": "",
    "package": "",
    "install_command": "",
    "llms_txt": ""
  }
}
```

### Alan notları

| Alan | Sınır | Notlar |
|---|---|---|
| `tagline_40` | 40 karakter | Lansman siteleri ve rozet bileşenleri. Slogan değil, ne yaptığını söyle |
| `tagline_60` | 60 karakter | Product Hunt tarzı slogan ve başlık alanları. Arama niyeti eşleşsin diye kategoriyi adlandır |
| `summary_100` | 100 karakter | Kısa açıklama alanları ve resmî MCP Registry `server.json` açıklaması (sınırı 100 karakter; bkz. [ajan-kayit-dosyalari.md](ajan-kayit-dosyalari.md)) |
| `summary_160` | 160 karakter | Meta açıklaması uzunluğundaki alanlar. Kimin için, ne girer, ne çıkar |
| `description_500` | ~500 karakter | Alt veya üst sınırı 500 civarında olan alanlar. Bazı formlar alt sınırın altındaki metni reddeder; yapıştırmadan önce kontrol et |
| `description_150_words` | ~150 kelime | Uzun açıklamalar. Buradan başla ve katmana göre uyarla |
| `awesome_list_line` | Tek satır | Her listenin biçimine birebir uy. Abartılı kelime yok, takip parametresi yok |
| `alternatives_to` | 3-5 ad | AlternativeTo, SaaSHub ve "alternatif" alanları için. Yalnız alıcının gerçekten karşılaştıracağı ürünler |
| `listing_email` | — | Ürün alan adında bir rol adresi (`merhaba@`, `basin@`), kişisel gelen kutusu değil. Bkz. SKILL.md → iletişim hijyeni |
| `company_name_public` | — | Marka adı; dizin tüzel kişiliği istemedikçe holding veya şahıs şirketi unvanı değil. Türk listeleri bazen ticaret unvanını ister; o zaman resmî unvanı yaz |
| `pricing.checked_on` | — | Fiyatın son doğrulandığı tarih. Yeni partiden önce yeniden kontrol et |
| `copy_tr.yerel_uyum` | — | Türk alıcının sorduğu maddeler: Türkçe destek, TL ve KDV dâhil fiyat, e-fatura/e-arşiv, yerel ödeme, verinin tutulduğu yer |

`_40`, `_60`, `_100` ve `_160` alanlarında kelimeyi değil karakteri say. Form sınırları kesindir; kesilmiş bir slogan yayındaki listede özensiz görünür. Türkçe karakterler (ç, ğ, ı, ö, ş, ü) bazı formlarda iki karakter sayılabilir; formun sayacına bak.

### Metni yazarken

- Sade, olgusal cümleler. Moderatörler ve awesome listesi bakıcıları reklam gibi okunan metni reddeder.
- Abartılı kelimeleri ("devrim niteliğinde", "kusursuz", "oyunun kurallarını değiştiren", "gücünü keşfedin"), ünlem ve emojiyi atla. Türkçe metinde yapay zekâ kokusu: `pazarlama:metin-yazarligi` → `references/yapay-zeka-kokusu.md`.
- Somut girdileri, çıktıları, entegrasyonları ve sınırları adlandır. "Trendyol sipariş dökümünü aylık kâr raporuna çevirir", "güçlü analitik"ten iyidir.
- Yalnız arkasında durabileceğin iddiaları yaz. Kullanıcı sayısı, puan veya "1 numara" ifadesini güncel ve kaynaklı değilse listeye koyma. Türkiye'de reklamdaki iddiaların kanıtlanabilir olması gerekir (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`; hukuki tavsiye değildir).

### Görsel boyutları

İlk partiden önce bunları dışa aktar ve sabit adreslerde barındır:

| Varlık | Boyut | Kullanan |
|---|---|---|
| Kare logo | 1024×1024 ve 512×512 PNG, ayrıca SVG | Dizinlerin çoğu; bazıları şeffaf arka plan ister |
| Küçük simge | 48-64 px PNG veya WebP, ayrıca favicon | Dizin kartları, kayıtlar |
| Sosyal görsel | 1200×630 | Bağlantı önizlemeleri, bazı lansman siteleri |
| Ekran görüntüleri | 1920×1080 ve 1280×800 | Yorum siteleri, lansman siteleri; bazıları dosya boyutunu sınırlar, sıkıştırılmış kopya tut |
| Demo videosu | 60-90 saniye | Product Hunt, yorum siteleri |

Görsel üretimi: `pazarlama:gorsel`.

---

## Kayıt günlüğü

Atlananlar ve retler dâhil her deneme için tek bir günlük tut; her dizine başlamadan önce bak ki hiçbir yere iki kez başvurulmasın. `submission-tracker-template.csv` işe yarar ([submission-tracker-template.csv](submission-tracker-template.csv)) veya aynı alanları JSON olarak tut:

```json
{
  "directory": "AlternativeTo",
  "submit_url": "https://alternativeto.net/manage-item/",
  "tier": 2,
  "status": "submitted | live | rejected | skipped_paid_only | skipped_not_a_fit | needs_human",
  "listing_or_pr_url": "",
  "submitted_on": "2026-11-11",
  "link_check": "unqualified link observed | nofollow | sponsored | ugc | missing | unverified",
  "notes": ""
}
```

Durum değerleri: `submitted` (gönderildi), `live` (yayında), `rejected` (reddedildi), `skipped_paid_only` (yalnız ücretli, atlandı), `skipped_not_a_fit` (uymuyor, atlandı), `needs_human` (insan gerekli). Bağlantı kontrolü değerleri: niteliksiz bağlantı gözlendi, `nofollow`, `sponsored`, `ugc`, yok, doğrulanamadı.

Ajanın durduğu her şey için `needs_human` kullan: CAPTCHA, giriş, ödeme, hukuki bir sözleşme veya belirsiz bir kategori.

---

Orijinal pakete göre tek kit yaklaşımı ve ana skill'deki ajan kayıt kuralları [Ilias Ism'in directory-submissions skill'inden](https://github.com/Illyism/seo-skills) esinlenmiştir; buradaki içerik bağımsız yazılmıştır.
