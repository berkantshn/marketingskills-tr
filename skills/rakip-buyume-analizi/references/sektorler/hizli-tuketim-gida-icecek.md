# Hızlı Tüketim, Gıda ve İçecek: Çözümleme Rehberi

Bu rehberi hedef esas olarak perakendeciler üzerinden satılan ambalajlı tüketim ürünleri üretiyorsa yükle: market, bakkal ve zincir mağazalar, kozmetik ve kişisel bakım reyonları, toptan kulüp mağazaları ve bunların çevrim içi sürümleri. Burada büyümenin ilk şartı dağıtımdır: raf alanı kazanmak, satış hızıyla o rafı korumak ve ikisini de ticari harcamalar ve perakende medya ile finanse etmek.

★ işaretli sinyaller bu sektörde en çok bilgi veren kanıtlardır (orijinal paketin işaretlemesi).

> **Türkiye'de düzenlenmiş alan (alkol, tütün, takviye edici gıda, sağlık beyanı).** Alkollü içki, tütün ve nikotin ürünleri, takviye edici gıdalar ve sağlık beyanı taşıyan ürünlerin reklamı, tanıtımı ve satışı Türkiye'de ciddi biçimde kısıtlanmıştır. Bu ürünlerde hedefin taktiklerini "biz de yapalım" diye okuma; `pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` kurallarına bak (ilaç ve sağlık beyanı bölüm 6, takviye edici gıda bölüm 7, alkol bölüm 8, tütün bölüm 9), orada olmayan konuda bir hukukçuya danış. Bu rehber kesin hüküm vermez; hukuki tavsiye değildir.

## İçindekiler
- Nasıl tanınır
- Burada büyümeyi ne sürükler
- Toplanacak sinyaller
- İçeriden bakmak
- Kopyalamayı sınırlayan kurallar
- Genellikle aktarılabilen taktikler
- Sorulacak ölçütler
- Türkiye notu

---

## Nasıl tanınır

- Bir mağaza bulucu veya "Nereden alınır" sayfası (çoğu zaman üçüncü taraf bir bulucu bileşeniyle) ve ana sayfada perakendeci logoları.
- Besin değeri tablosu, içindekiler ve barkod bilgisi olan ama ödeme adımı olmayan ya da çok küçük bir doğrudan satış mağazası bulunan ürün sayfaları.
- Perakendecilerin ve hızlı teslimat uygulamalarının ürün sayfalarına bağlantılar.
- "Kategori yöneticisi", "kilit müşteri yöneticisi", "zincir satış" veya "ticari pazarlama" iş ilanları.
- `teardown.mjs detect <alan-adı>` mağaza bulucuları ve perakendeci bağlantılarını işaretler (İngilizce kalıplar; Türkçe sitede elle doğrula).

## Burada büyümeyi ne sürükler

- **Dağıtım:** Büyüme, marka yeni perakendeciler, bölgeler ve raf yerleşimleri kazandıkça basamak basamak gelir. Önemli olan eğri web trafiği değil, "nereden alınır" sayısıdır.
- **Satış hızı:** Perakendeciler mağaza başına haftada satan ürünü tutar. Kampanyalar, tadım etkinlikleri ve perakende medya, rafın bir sonraki düzenlemeden sağ çıkması için satış hızını artırmaya yarar.
- **Ticari harcamalar:** Perakendecilere ödenen iskontolar, raf giriş ücretleri ve kampanya destekleri çoğu zaman en büyük pazarlama kalemidir. Sık fiyat kampanyaları paranın nereye gittiğini gösterir.
- **Perakende medya:** Perakendecinin sitesi ve uygulaması içindeki reklamlar dijital rafı sürükler.
- **Marka talebi:** Sosyal medya, içerik üreticileri, numune dağıtımı ve halkla ilişkiler, alışverişçinin ürünü mağazada aramasını sağlayan çekimi yaratır. Marka aramaları ve sosyal medyadaki konuşma yeni perakendeci kazanımlarının önünde gider.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Zaman içinde mağaza sayısı | Mağaza bulucu ve arşiv kayıtları | Dağıtım büyümesi; her sıçrama, kaydın tarihiyle bir hamle olur |
| ★ Perakendeci duyuruları | Basın bültenleri, kurucuların LinkedIn ve X paylaşımları ("artık X zincirinin bütün mağazalarında"), sektör basını | Tarihli perakendeci kazanımları, yani gerçek kırılma noktaları. Kurucu iddiaları "beyan" etiketi taşır |
| Sitedeki perakendeci listesi | Ana sayfa logoları ve "nereden alınır" listesi zaman içinde | Hangi kanalları hangi sırayla kazandıkları |
| Perakende medya reklamları | Kategori aramalarında perakendeci siteleri ve hızlı teslimat uygulamalarındaki sponsorlu ürünler | Dijital raf için nerede para ödedikleri |
| ★ Raf düzenlemeleri ve kategori incelemeleri | Sektör basınında perakendecilerin kategori inceleme dönemleri; perakendeci sitelerinde yeni ürün kodlarının görünmesi | Kazanımlar genelde perakendecinin raf düzenleme takvimine denk gelir; dağıtım basamakları bu tarihlerde kümelenir |
| Ürün lansmanları ve yeni çeşitler | Ürün sayfaları ve `teardown.mjs sitemap-growth <alan-adı>` | Perakendecilerin raf düzenlemesi için sık istediği ürün genişlemeleri; tarihli hamleler |
| ★ Perakendeci yorumları ve puanları | Perakendeci ve pazaryeri ürün sayfalarındaki puanlar, zaman içinde | Perakendeci başına satış hızının yaklaşık göstergesi ve numune karşılığı yorum programları |
| Fiyat ve kampanya sıklığı | Perakendeci ürün sayfaları ve kampanya broşürleri, zaman içinde | Ticari harcamanın ne kadarının fiyat kampanyasına gittiği |
| Numune ve tadım | Etkinlik sayfaları, mağaza içi tadım paylaşımları, numune dağıtım platformları | Ödedikleri mağaza içi etkinlikler |
| İçerik üreticisi ve kullanıcı içeriği programları | Sosyal medya, TikTok ve içerik üreticisi bağlantı sayfaları | Perakende satış hızının arkasındaki talep motoru |
| Fuarlar | Gıda ve içecek fuarlarının katılımcı listeleri | Dağıtım için ne zaman ve hangi alıcılara yüklendikleri |
| Doğrudan satış mağazası | Shopify'daysa `teardown.mjs shopify <alan-adı>` | Doğrudan satışın gerçek bir kanal mı, yoksa numune ve veri kaynağı mı olduğu |
| Kategori ve zincir satış alımları | Tarihli iş ilanları | Yeni kanallara veya bölgelere açılma |

## İçeriden bakmak

Onayla, kullanıcının gerçek kimliğiyle:
- **Ürünü bir perakendeciden ve doğrudan satış mağazasından satın al** (bütçe içinde). Ambalajı, ambalaj üstü teklifleri, karekodları ve ek kartları kaydet. Ambalaj üstü karekodlar çoğu zaman sadakat veya veri toplama taktiğini gösterir.
- **E-posta toplama:** Abone ol, karşılama dizisini ve kuponları kaydet.
- **İadeler ve kuponlar:** Markanın perakendeci uygulamalarındaki dijital kuponlarına ve sadakat programı tekliflerine bak.
- Perakendecilerin satın almacılarına veya markanın satış temsilcilerine alıcı gibi davranarak ulaşma; bir mağazanın satış verisini bozmaya yönelik ürün alma veya taşıma. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Gıda etiketleme ve beyanlar:** Türkiye'de besin değeri, içindekiler, alerjen bilgisi ve beslenme ile sağlık beyanları ayrı mevzuatla düzenlenir (gıda kodeksi ve ilgili bakanlık düzenlemeleri). Rakibin etiket veya beyan dilini, güncel kuralları kontrol etmeden kopyalama. Sağlık beyanı kuralları: `pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 7; etiketleme ve beslenme beyanları mevzuat skill'inde ayrıca işlenmiyor, bir uzmana veya hukukçuya danış.
- **Reklam iddiaları:** Lezzet, doğallık ve çevre iddiaları kanıt ister: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`.
- **Alkol, tütün ve takviye edici gıda:** Yukarıdaki uyarıya bak. Platformların reklam politikaları da bu ürünleri ülkeye ve yaşa göre kısıtlar (orijinal pakete göre; güncel politika sayfasını kontrol et).
- **Perakendeci sözleşmeleri:** Raf ve kampanya şartları özel sözleşmelerdir. Sonucu (fiyat, yerleşim) görebilirsin, şartları göremezsin.
- **İçerik üreticisi iş birlikleri:** Ücretli veya hediyeli paylaşımlar reklam etiketi taşır: `references/reklam-ve-etkileyici.md`. Çekilişli kampanyalar için `references/cekilis-ve-kampanya.md`.
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

| Taktik | Hangi skill'le |
|---|---|
| Çekim yaratan içerik üreticisi ve numune programı | `pazarlama:etkileyici-pazarlama`, `pazarlama:etkinlikler` (henüz yayımlanmadıysa orijinal paketteki `events`) |
| Perakendeci lansman duyuruları ve halkla ilişkiler | `pazarlama:halkla-iliskiler` (henüz yayımlanmadıysa orijinal paketteki `public-relations`), `pazarlama:lansman` (henüz yayımlanmadıysa orijinal paketteki `launch`) |
| Arama için mağaza bulucu ve "nereden alınır" sayfaları | `pazarlama:programatik-seo`, `pazarlama:seo-denetimi` |
| Kupon ve tariflerle e-posta toplama | `pazarlama:eposta-akislari`, `pazarlama:lead-miknatisi` |
| Mağaza ziyaretini tetikleyen sosyal içerik biçimleri | `pazarlama:sosyal-medya`, `pazarlama:video` |
| Numune işlevi gören doğrudan satış paketleri ve abonelikler | `pazarlama:teklif-tasarimi`, `pazarlama:fiyatlandirma` |

## Sorulacak ölçütler

- **Dağıtım yaygınlığı:** ürünü kaç mağazanın ve pazarın ne kadarının taşıdığı.
- **Satış hızı:** perakendeciye göre mağaza başına haftalık adet.
- **Ticari harcama oranı:** ticari harcamanın brüt satışlara oranı.
- **Perakende medya getirisi (ROAS):** perakende medya reklamlarından gelen satışın maliyete oranı.
- **Kampanya etkisi:** kampanya süresince taban satışa göre fazladan satılan adet.
- **Tekrar alım oranı:** panel veya sadakat verisinden tekrar alan alıcı payı.
- **Marka araması ve sosyal medyada ses payı:** yeni perakendeci kazanımlarının önünde giden talep sinyalleri.

## Türkiye notu

- **Nereye bakılır:** Ulusal ve bölgesel market zincirlerinin çevrim içi mağazaları, hızlı teslimat uygulamaları ve pazaryerleri dijital rafın kendisidir; ürünün hangi zincirde ve uygulamada listelendiğini tarihli kaydet. Zincirlerin kampanya broşürleri (aktüel ürünler) fiyat kampanyası sıklığını gösterir.
- **Fiyat ve kampanya dönemleri:** Ramazan ve bayramlar, okul açılışı, yılbaşı ve büyük indirim günleri gıda ve içecekte talebi oynatır; enflasyon dönemlerinde fiyat değişikliklerini kampanya ile karıştırma (bkz. [../zaman-cizelgesi-analizi.md](../zaman-cizelgesi-analizi.md)).
- **Şikâyet ve yorum:** Şikayetvar marka sayfası ve pazaryeri yorumları kalite ve dağıtım sorunlarını gösterir; okuma kuralları `pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md`.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD kuralları (gıda etiketleme ve beyanlar, alkol satış ve reklam düzeni, çevre iddiaları) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/cpg-food-beverage.md) (İngilizce) ve o ülkedeki bir hukukçu.
