# Dinleme Kaynakları: Şablon

Bu dosya, kullanıcının projesinde **`.agents/dinleme-kaynaklari.md`** olarak oluşturulur ve köşeli parantezler doldurulur. Claude [dinleme akışını](dinleme.md) çalıştırırken onu okur; `pazarlama:musteri-arastirmasi` ve `pazarlama:reklam-kreatifi` de başlangıç kaynağı olarak kullanır.

Kullanmadığın bölümleri sil. Kısa ve güncel tut: eskimiş kaynak, hiç kaynak olmamasından kötüdür.

**Kişisel veri notu:** Hedef hesaplar listesine yalnız herkese açık profesyonel veya marka hesaplarını yaz; sıradan müşterileri, şikâyet sahiplerini veya yorum yazanları buraya isimle ekleme. Bu dosya bir izleme listesi değil, kaynak listesidir. Herkese açık veri yalnız kişinin onu paylaşma amacıyla bağlantılı ve sınırlı kullanılabilir; kişi bazlı izleme ve toplamanın sınırları hâlâ teyit gerektiriyor: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` bölüm 12 ve `references/teyit-gerekenler.md` ("Herkese açık paylaşım, yorum ve şikâyetleri toplamak"; hukuki tavsiye değildir).

---

## Neyi dinliyoruz

**Marka / ürün:** [Ürün adı]
**Kategori:** [ör. "ön muhasebe uygulaması", "doğal cilt bakımı", "dil öğrenme uygulaması"]
**Amaç:** [ör. "rakip X'ten geçmek isteyenleri bulmak", "50-200 çalışanlı B2B şirket kurucularıyla etkileşim", "ürün yorumlarındaki şikâyetleri haftalık takip"]
**Dil:** [Türkçe / İngilizce / ikisi]

## Hedef kitle (puanlama için)

[Puanlama ölçütündeki](dinleme.md#puanlama-ölçütü) hedef kitle uyumunu değerlendirmek için. `.agents/urun-pazarlama.md` → **Hedef kitle** ve **Personalar** bölümleri varsa buraya yalnız özetini yaz.

- **Rol veya profil:** [ör. "kurucu, pazarlama müdürü, e-ticaret satıcısı" / "25-40 yaş, ilk kez ev kuran"]
- **Şirket aşaması / büyüklüğü:** [ör. "10-200 çalışanlı KOBİ", "pazaryerinde satış yapan küçük marka"]
- **Sektör:** [ör. "B2B SaaS", "kozmetik", "eğitim"]
- **Uyum sinyalleri:** [ör. "büyüme hakkında yazıyor, reklam veriyor, yakın zamanda yatırım aldı" / "çocuklu aile, evden çalışıyor"]

---

## Hedef hesaplar

İlgili olduğunda bu hesapların **her** gönderisiyle etkileşime gir. Listeyi en çok 20-50 hesapta tut.

### LinkedIn (tarayıcıyla)
- [Ad] — `linkedin.com/in/handle`
- [Ad] — `linkedin.com/company/handle`

### X (tarayıcıyla)
- [@handle]
- Hedef hesap listesi: `x.com/i/lists/LIST_ID`

### Instagram ve TikTok (elle)
- [@handle]: [neden takip ediliyor]

### Reddit
- u/[kullanıcı adı]

### Bluesky (global)
- [handle.bsky.social]

### Bloglar ve bültenler (RSS)
- [Ad] — `https://example.com/feed/`
- [Ad] — `https://example.substack.com/feed`

### YouTube kanalları (RSS)
- [Ad] — kanal kimliği `UCxxxxxxxx`

---

## Türkiye kaynakları

Kullanım koşullarına uyarak çoğunlukla elle veya site aramasıyla okunur ([dinleme.md](dinleme.md) → Türkiye kaynakları).

### Ekşi Sözlük başlıkları
- [Marka başlığı] — `https://eksisozluk.com/...`
- [Rakip başlığı]
- [Kategori başlığı, ör. "[kategori] tavsiyeleri"]

### Şikayetvar
- Kendi marka sayfamız — `https://www.sikayetvar.com/...`
- [Rakip 1] sayfası
- [Rakip 2] sayfası

### Forumlar
- [Forum adı] — [alt forum veya başlık adresi] (ör. DonanımHaber, Technopat Sosyal, kategorinin hobi veya meslek forumu)

### Reddit Türkçe toplulukları
- r/Turkey
- r/[konuya özel Türkçe alt topluluk]

### Google Haritalar (yerel işletme)
- Kendi işletme profilimiz: [adres veya profil bağlantısı]
- Bölgedeki rakipler: [işletme adı], [işletme adı]

### Uygulama mağazaları
- Uygulamamız: [App Store bağlantısı], [Google Play bağlantısı] (Türkiye vitrini)
- Rakip uygulamalar: [ad + bağlantı]

### Pazaryerleri
- Kendi ürün sayfalarımız: [bağlantılar]
- Kategorideki rakip ürünler: [bağlantılar]

---

## Anahtar kelimeler (niyet sinyalleri)

Tüm kaynaklarda ara. Türkçe kelimeleri **hem karakterli hem karaktersiz** yaz ("şikayet" / "sikayet", "kullanan var mı" / "kullanan var mi"); kurallar `pazarlama:seo-denetimi` → `references/turkce-seo.md`.

### Yüksek niyet (alışveriş veya geçiş)
- `"[rakip] alternatifi"`, `"[rakip] yerine"`, `"[rakip] gibi"`
- `"[kategori] önerisi"`, `"önerebileceğiniz [kategori]"`
- `"[rakip]'ten geçtim"`, `"[rakip] iptal"`
- `"[ürün] alınır mı"`, `"[ürün] değer mi"`, `"kullanan var mı"`
- İngilizce kitle için: `"alternative to [rakip]"`, `"switching from [rakip]"`

### Problem sinyalleri (acı)
- `"[kategori] çok [pahalı/zor/karışık]"`
- `"[problem] nasıl çözülür"`
- `"[sıkıntı] bıktım"`

### Marka anılmaları
- `"[marka]"`
- `"[markanın yaygın yanlış yazımı]"`, `"[karaktersiz yazımı]"`
- `"[alan adı]"`

### Rakip anılmaları (geçiş dilini izle)
- `"[rakip 1]"`
- `"[rakip 2]"`

---

## Alt topluluklar (Reddit)

Günlük döngüde Reddit tarifleriyle çekilir ([dinleme.md](dinleme.md) → Global kaynaklar).

- r/Turkey
- r/[nişin, ör. "marketing", "ecommerce"]
- r/[komşu topluluk]

---

## Kayıtlı aramalar (elle veya tarayıcıyla)

Claude'un taramak için açacağı adresler.

### LinkedIn Sales Navigator
- [Arama adı] — `https://www.linkedin.com/sales/search/people?...`

### LinkedIn
- Hashtag gönderileri — `https://www.linkedin.com/feed/hashtag/konu/`

### X gelişmiş arama
- [Arama adı] — `https://x.com/search?q=...&f=live`

### Google site aramaları
- `site:sikayetvar.com "[marka veya kategori]"`
- `site:eksisozluk.com "[marka veya problem]"`
- `site:donanimhaber.com "[ürün]" "kullanan var mı"`

---

## Etkileşime girme

Sonradan pişman olmamak için.

- Kötü niyetli laf sokmasıyla bilinen hesaplar: [@handle], [@handle]
- Ekran görüntüsü alıp tartışma çıkaracak markalar veya rakipler: [liste]
- Kaçınılacak konular: [siyaset, din, yas ve afet gündemi, kurucunun kişisel görüşleri vb.]

---

## Claude için notlar

- "Bugünün en iyi 10'u" istendiğinde [dinleme.md](dinleme.md#günlük-önceliklendirme-döngüsü) içindeki biçimde çıktı ver.
- LinkedIn ve X için kullanıcının giriş yaptığı kalıcı tarayıcı oturumunu kullan (varsa).
- Reddit, HN, Bluesky ve RSS için [dinleme.md](dinleme.md) içindeki curl tariflerini kullan; Türkiye kaynaklarını elle veya site aramasıyla oku.
- Varsayılan geriye bakış: 24 saat. Kullanıcı değiştirebilir.
- Paylaşmadan önce her zaman sor: taslak üret, kullanıcı onaylayıp kendisi paylaşır.
- Kayıtta kullanıcı adı ve profil bilgisi tutma; gönderi bağlantısı, puan ve kısa özet yeterli.
