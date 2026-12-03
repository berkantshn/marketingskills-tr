# Perakende ve Çok Kanallı Satış: Çözümleme Rehberi

Bu rehberi hedef fiziksel mağazalar üzerinden satıyorsa yükle; yalnız mağazayla veya mağazayla birlikte internetten: zincir mağazalar, çok kanallı perakendeciler, indirim marketleri, franchise perakende. Burada büyüme doğru mağazaları açmaktan, onları doldurmaktan ve sadakat ile yerel arama üzerinden çevrim içi ve mağaza içi davranışı birbirine bağlamaktan gelir.

Çoğunlukla internetten satan bir marka için [e-ticaret-dtc.md](e-ticaret-dtc.md), büyümesi franchise satışına dayanıyorsa [franchise.md](franchise.md), ambalajlı tüketim ürünü üreticisi için [hizli-tuketim-gida-icecek.md](hizli-tuketim-gida-icecek.md) rehberini de yükle.

★ işaretli sinyaller bu sektörde en çok bilgi veren kanıtlardır (orijinal paketin işaretlemesi).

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

- Çok sayıda mağazası ve mağaza başına sayfası olan bir mağaza bulucu (`/magazalar/<il>`, `/magaza/<il>/<ilce>`).
- Ürün sayfalarında "İnternetten al, mağazadan teslim al", mağaza stok sorgulama veya "mağazanda stokta".
- Sitede bağlantısı verilen bir sadakat programı ve mobil uygulama.
- Mağaza müdürü, bölge müdürü ve emlak veya yer seçimi rolleri için iş ilanları.
- Franchise için `/franchise` veya "Bayimiz olun" sayfası.
- `teardown.mjs detect <alan-adı>` mağaza bulucuları ve lokasyon sayfa ailelerini İngilizce kalıplarla işaretler; Türkçe sitede elle belirle.

## Burada büyümeyi ne sürükler

- **Mağaza açılışları:** Yeni lokasyonlar ana büyüme kaldıracıdır; bu yüzden zaman içindeki mağaza sayısı büyüme eğrisinin kendisidir. Hız, bölgeler ve formatlar (küçük format, outlet, AVM ve cadde mağazası) önemlidir.
- **Benzer mağaza satışları:** Mevcut mağazalardaki büyüme trafikten ve sepet büyüklüğünden gelir; bunları kampanyalar, ürün çeşidi ve sadakat sürükler.
- **Yerel arama:** Alışverişçiler "yakınımdaki" diye arar. Mağaza sayfaları, Google İşletme Profilleri ve yerel stok bilgisi ziyareti kimin alacağını belirler.
- **Sadakat ve uygulama:** Sadakat verisi kişiselleştirilmiş teklifleri ve tekrar ziyareti besler. Uygulama yüklemeleri ve sadakat kayıtları anahtar hamlelerdir.
- **Franchise:** Büyüme franchise satışı olabilir; o zaman franchise alıcı hunisi ikinci bir pazarlama motorudur.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Zaman içinde mağaza sayısı | Mağaza bulucu ve arşiv kayıtları; lokasyon sayfalarında `teardown.mjs sitemap-growth <alan-adı>`; halka açık perakendecilerde KAP faaliyet raporlarındaki mağaza sayıları | Açılış hızı ve bölgeler. Her açılış grubu `hamleler.csv`'de bir hamle olur |
| ★ İş ilanlarında mağaza açılışları | Yeni mağaza personeli için ilanlar, ile göre, tarihli | Duyurulmadan önceki açılışlar |
| Lokasyon sayfası kalitesi | Mağaza sayfalarından örnek: çalışma saatleri, stok, etkinlikler, yapısal veri | Yerel SEO motoru (bkz. `pazarlama:yapisal-veri`) |
| Google İşletme Profilleri | Lokasyon başına yorum sayıları, puanlar ve yanıt oranı; resmî Google Places API ile veya elle | Mağazaya göre yerel itibar; Haritalar kazıyıcısı asla kullanma |
| Haftalık katalog ve aktüel sıklığı | Katalog, aktüel veya kampanya sayfası ve arşivi | Kampanya takvimi ve indirim derinliği; kampanyalar hamle olur |
| Sadakat programı | Sadakat sayfası ve arşiv sürümleri | Ödül yapısı ve ne zaman değiştiği |
| Uygulama mağazası sırası ve yorumları | App Store ve Google Play sayfaları (bkz. `pazarlama:uygulama-magazasi`) | Uygulamayı ne kadar ittikleri ve nasıl karşılandığı |
| Yerel stok reklamları | "Mağazada" etiketli Google Alışveriş sonuçları | Mağazadan teslimi aramayla itip itmedikleri |
| ★ Mağaza kapanışları | Bulucu kayıtları, faaliyet raporları; ABD'de franchise bilgilendirme belgesinin ilgili tabloları (yalnız ABD) | Kapanışlar net mağaza sayısının arkasına saklanır; brüt açılış ve kapanışlar gerçek hızı gösterir |
| ★ Perakende medya ağı | Markalara yönelik "medya" veya "bizimle reklam ver" sayfası | Kampanyaları finanse eden bir perakende medya işi yürütüp yürütmedikleri |
| Etkinlikler ve mağaza içi deneyimler | Mağaza etkinlik sayfaları ve sosyal medya gönderileri | Fiyat dışındaki trafik kaynakları |
| ★ Franchise bilgileri | Franchise sayfası ve yayımlanmış franchise koşulları; ABD'de eyalet franchise veritabanlarındaki bilgilendirme belgeleri (yalnız ABD) | Birim sayıları, açılış ve kapanışlar, ücretler; ABD'de yıllar geriye giden gerçek rakamlar ([franchise.md](franchise.md)) |
| Emlak ve genişleme haberleri | Basın, yeni kiralamalarla ilgili yerel haberler, AVM açılış duyuruları, emlak iş ilanları | Bir sonraki hedef bölge |

## İçeriden bakmak

Onayla, kullanıcının gerçek kimliğiyle:
- **Sadakat kaydı:** Ayrılmış gelen kutusuyla katıl. Karşılama teklifini, puan kurallarını ve e-posta ve bildirim sıklığını kaydet.
- **Uygulama:** Yükle; ilk kullanımın, izin isteklerinin (konum, bildirim) ve ilk teklifin ekran görüntüsünü al.
- **İnternetten al, mağazadan teslim al:** Bütçe içinde akışı ve teslim alma deneyimini dene.
- **Mağaza ziyareti:** Kullanıcı veya ekibi bizzat ziyaret ederse, yalnız mağaza kuralları izin veriyorsa herkese açık teşhirlerin fotoğrafını çek. Tabelaları, karekodları ve kasadaki sadakat çağrılarını not et.
- Personelin veya müşterilerin fotoğrafını çekme, personeli yanlış bir gerekçeyle sorguya çekme. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Fiyat ve kampanyalar:** "Eski fiyat" ve indirim iddiaları kurallara bağlıdır; indirimden önceki fiyat, indirimin başlangıç ve bitiş tarihleri ve her satış kanalının kendi fiyatı ayrı ayrı değerlendirilir. Rakibin iddialarını kopyalamadan önce: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md`.
- **Sadakat ve veri:** Sadakat programları ve koşullu indirimler için özel kurallar vardır (`references/indirim-ve-fiyat.md`, sadakat programları); sadakat verisi kişisel veridir, programı aydınlatma ve gerekli rızalarla kopyala (`references/kvkk.md`).
- **SMS ve uygulama bildirimi:** Tanıtım SMS'i ve e-postası İYS onayı ister. Yalnız uygulama bildirimi gönderilen alıcıların bugünkü uygulamada İYS'ye bildirilmesi gerekmiyor, ama tanıtım bildiriminin önceden onay isteyip istemediği hâlâ açık; güvenli yol uygulamada ayrı ve işaretsiz bir tanıtım bildirimi tercihi: `references/iys-ticari-ileti.md` bölüm 3, `references/teyit-gerekenler.md`.
- **Çekiliş ve hediye kampanyaları:** Kazananı kurayla belirlenen "alışveriş yapana çekiliş" kurguları kural olarak Milli Piyango İdaresi iznine tabidir; nakit, altın veya döviz ödül verilemez. "En çok alışveriş yapan kazanır" türü kurgular da izne ve çekilişe tabi olma riski taşır: `references/cekilis-ve-kampanya.md` bölüm 4, 5 ve 10.
- **Franchise satışı:** Franchise tanıtımı ve kazanç iddiaları için [franchise.md](franchise.md) ve hukukçu.
- **Erişilebilirlik:** Orijinal pakete göre ABD'de perakende siteleri ve uygulamaları erişilebilirlik davalarıyla karşılaşır. Türkiye'de de bir Cumhurbaşkanlığı Genelgesi'yle web siteleri ve mobil uygulamaların erişilebilirlik kontrol listesine ve WCAG'e uygun hâle getirilmesi istendi; elektronik ticaret yapan hizmet sağlayıcılar da kapsamda ve kendilerine tanınan bir geçiş süresi var (`pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 17). Siteyi WCAG'e göre kur; yaptırımı ve uygulama usulü hâlâ açık, hukukçuya danış.
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

| Taktik | Hangi skill'le |
|---|---|
| Mağaza ve lokasyon sayfa ailesi | `pazarlama:programatik-seo`, `pazarlama:yapisal-veri` |
| Lokasyon başına yerel yorum programı | `pazarlama:tavsiye-programi` |
| Sadakat programı ve e-posta akışları | `pazarlama:eposta-akislari`, `pazarlama:teklif-tasarimi` |
| Uygulama yükleme ve ilk kullanım atağı | `pazarlama:uygulama-magazasi`, `pazarlama:ilk-kullanim` |
| Kampanya ve etkinlik takvimi | `pazarlama:pazarlama-plani`, `pazarlama:etkinlikler` |
| Her mağaza için açılış lansmanları | `pazarlama:lansman`, `pazarlama:halkla-iliskiler` |
| Uyumlu onayla SMS teklifleri | `pazarlama:sms-ve-whatsapp` |
| Pazaryeri mağazasını mağaza zincirinin yanında yönetmek | `pazarlama:pazaryeri-listeleme` |

## Sorulacak ölçütler

- **Benzer mağaza satış büyümesi:** bir yıldan uzun süredir açık mağazalardaki satış büyümesi.
- **Mağaza trafiği ve dönüşüm:** mağaza başına ziyaret ve satın alan ziyaret payı.
- **Ortalama sepet:** işlem başına harcama.
- **Sadakat nüfuzu:** satışların sadakat üyelerinden gelen payı.
- **Çevrim içinden mağazaya pay:** mağazadan teslim alınan çevrim içi siparişler ve çevrim içinin getirdiği mağaza ziyaretleri.
- **Yeni mağaza olgunlaşması:** yeni bir mağazanın hedef satışa ulaşması için geçen ay.
- **Yerel arama eylemleri:** mağaza başına İşletme Profili'nden gelen arama, yol tarifi ve ziyaret.

## Türkiye notu

- **Nereye bakılır:** Halka açık perakendeciler için KAP faaliyet raporları ve özel durum açıklamaları (mağaza sayısını ve satış alanını önce burada ara), Ticaret Sicili Gazetesi, mağaza bulucuların arşiv kayıtları, AVM açılış duyuruları, iş ilanı siteleri, Şikayetvar, Google yorumları, pazaryeri mağaza sayfaları (`pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md`).
- **Aktüel ve katalog:** Bazı zincirler, özellikle indirim marketleri, haftalık katalog ve "aktüel ürün" kampanyalarıyla trafik çeker; katalog arşivi kampanya takviminin en iyi kaynağıdır. İndirim iddialarını kopyalarken `references/indirim-ve-fiyat.md`'ye bak.
- **Ödeme ve teklif:** Kredi kartına taksit, kart programlarıyla ortak kampanyalar ve puan, havale/EFT ve kapıda ödeme (çevrim içi siparişte) teklifin parçasıdır; ödeme adımında kaydet.
- **Dönemler:** Efsane Cuma / Black Friday, 11.11, yılbaşı, Anneler ve Babalar Günü, Sevgililer Günü, okul açılışı ve bayramlar mağaza ve çevrim içi trafiği belirler; bir sıçramayı bu dönemlerden ayırmadan hamleye bağlama (bkz. [../zaman-cizelgesi-analizi.md](../zaman-cizelgesi-analizi.md)).
- **Tipik kanallar:** Sadakat uygulaması, SMS ve WhatsApp kampanyaları (onaylı listeyle), Instagram, katalog ve aktüel duyuruları, açık hava, pazaryeri mağazaları.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD kuralları (referans fiyat yönergesi, eyalet gizlilik yasaları ve sadakat bildirimleri, SMS onayı, franchise kuralı, erişilebilirlik davaları) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/retail.md) (İngilizce) ve o ülkedeki bir hukukçu.
