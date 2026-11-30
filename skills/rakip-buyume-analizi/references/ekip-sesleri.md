# Ekip Sesleri

4. aşamanın tamamı: şirketin kurucularının, yöneticilerinin ve çalışanlarının nasıl büyüdükleri hakkında herkese açık söyledikleri. Röportajlar ve konuşmalar çoğu zaman bir analizin elde ettiği en güçlü kanıttır, çünkü insanlar neyin, ne zaman ve neden işe yaradığını açıkça söyler. İş ilanları da sırada ne yapmayı planladıklarını söyler.

## İçindekiler
- Kişileri bulmak
- Ne söylediklerini bulmak
- Sözleri almak
- İddiaları çıkarmak
- Strateji belgesi olarak iş ilanları

---

## Kişileri bulmak

Büyümeyi şekillendiren yöneticilerle başla: kurucular, genel müdür, büyüme, pazarlama, ürün, satış, iş ortaklıkları, topluluk ve geliştirici ilişkileri sorumluları. Kaynaklar:

- Ekip, hakkımızda ve basın sayfaları, blogdaki yazar imzaları
- Şirketi anan X, LinkedIn ve Bluesky biyografileri
- Podcast konuk sayfaları ve konferans konuşmacı listeleri
- Yöneticileri ve ilk çalışanları anan yatırım duyuruları ve basın bültenleri
- LinkedIn şirket sayfaları, elle okunur (bu paket LinkedIn'den veri kazımaz)

Yalnız iş sıfatıyla herkese açık konuşan kişilerle sınırlı kal. Özel hayatlarını profilleme, kimseyle iletişime geçme. Kişinin adını ve rolünü yalnız alıntının kaynağını göstermek için kaydet; iletişim bilgisi, fotoğraf veya iş dışı bilgi toplama (bkz. `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`; hukuki tavsiye değildir).

## Ne söylediklerini bulmak

| Kaynak | Nasıl bulunur |
|---|---|
| Podcast'ler | "[ad] podcast", "[şirket] kurucusu röportaj" aramaları; Spotify ve Apple Podcasts araması; kullanıcının anahtarı varsa podcast arama API'leri (Listen Notes, Podscan) |
| YouTube konuşmaları ve röportajları | "[ad]" ve "[şirket] [etkinlik]" aramaları, izlenmeye göre sıralı |
| Konferans konuşmaları | Etkinlik siteleri, Speaker Deck veya SlideShare'deki sunumlar; Türkiye'de girişim ve pazarlama etkinliklerinin kayıtları |
| Gönderi dizileri | Kişinin en iyi gönderileri ve hesabından "nasıl büyüdük", "dersler", "kullanıcı", "ciro" aramaları |
| Blog yazıları ve bültenler | Kendi blogu ve konuk yazıları, yatırımcı blogları, onunla röportaj yapan büyüme bültenleri |
| Basın röportajları | Girişim ve iş medyası (Webrazzi, Egirisim gibi; adresler `tools/TURKIYE.md` → "Girişim medyası ve dizinleri"). Haberde kimin konuştuğunu (şirket açıklaması mı, muhabirin yorumu mu) ayır |
| Kurucu soru-cevapları | Reddit, Hacker News, Indie Hackers, Product Hunt yapımcı yorumları; Ekşi Sözlük'te şirket hesabından yazılmış girdiler (kullanım koşullarına uyarak) |

## Sözleri almak

- **YouTube, TikTok, X videoları:** [ScrapeCreators](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/scrapecreators.md) (İngilizce) döküm uç noktaları (orijinal pakete göre `/v1/youtube/video/transcript`, `/v1/tiktok/video/transcript`, `/v1/twitter/tweet/transcript`) veya YouTube'un kendi altyazıları. Türkçe otomatik altyazı hatalı olabilir; alıntılayacağın cümleyi videodan doğrula.
- **Podcast'ler:** birçok akış döküm yayımlar (RSS akışında `podcast:transcript` etiketi) ve birçok program bölümleri YouTube'a da yükler. Yoksa sesi indir ve yerelde yazıya dök.
- Her dökümü kaynak bağlantısıyla `buyume-analizleri/<rakip-kisa-ad>/sesler/<tarih>-<rol>-<program>.txt` olarak kaydet.

## İddiaları çıkarmak

Her dökümü oku ve büyümeyle ilgili iddiaları `sesler.csv`'ye çıkar:

`soylendigi_tarih,kisi,rol,kaynak,iddia,konu,anlattigi_donem,alinti,baglanti`

- **Konular:** kanal, taktik, rakam, hata, işe alım, fiyat, konumlandırma, ideal müşteri, sıradaki adım.
- **anlattigi_donem**, anlattıkları şeyin olduğu zamandır ("ilk 1.000 kullanıcımız 2024 başında forumlardan geldi" gibi bir cümlede 2024 başı); çoğu zaman söyledikleri tarihten farklıdır.
- Kelimeleri birebir ve kısa **alıntıla**. Her iddiayı "beyan" diye etiketle: ölçülen değil, söylenendir.
- `anlattigi_donem` dolu her iddia `hamleler.csv`'de de bir satır olur (`kind: reported-claim`, kanıt: Çıkarım, kaynak: beyan).

Sonra şunlara bak:
- **Veriyle örtüşen iddialar** (şablonların SEO'yu sürüklediğini söylüyorlar ve şablon ailesi kırılmadan önce büyümüş): güçlü kanıt.
- **Verinin desteklemediği iddialar:** not et. Kurucular hikâyeyi hatırlar, sırayı her zaman değil.
- **İşe yaramadığını söyledikleri:** doğrudan atlanacak taktiklere gider.
- **Röportajlar arasında tekrar eden ifadeler:** prova edilmiş konumlandırmaları budur.

Bir Türk şirketinin büyüme hikâyesini yalnız bir röportaja veya habere dayanarak doğrulanmış gibi yazma. Beyanı tarihli veriyle karşılaştır; karşılaştıramıyorsan "beyan, doğrulanmadı" diye bırak.

## Strateji belgesi olarak iş ilanları

Güncel ve geçmiş iş ilanlarının yalnız unvanlarını değil tam metnini oku. Şirket herkese açık bir Greenhouse, Lever veya Ashby panosu kullanıyorsa `teardown.mjs jobs <alan-adı> --out buyume-analizleri/<rakip-kisa-ad>/ilanlar.csv` ile başla: işleve göre roller, eleman aranan pazarlama kanalları, anılan araçlar, istenen diller ve "ilk pazarlama çalışanı" ifadesi. Türk şirketlerinde ilanlar çoğu zaman LinkedIn, Kariyer.net gibi iş ilanı sitelerinde ve şirketin kariyer sayfasındadır; bunları tarayıcıda oku ve `ilanlar.csv`'ye elle gir. Geçmiş ilanlar Wayback'tedir (`web.archive.org/web/*/hedef.example/kariyer*`). `ilanlar.csv`'yi her ay kaydetmek İzleme modunun yeni rolleri kimliğe göre yakalamasını sağlar.

Her ilandan çıkarılacaklar:
- **Görev tanımı:** "ürün odaklı büyüme hareketimizi sahiplen", "programatik SEO'yu 10.000 sayfaya ölçekle", "iş ortaklığı programımızı başlat", "ilk dış satış ekibimizi kur", "pazaryeri operasyonlarını yönet". Yazılı hâle gelmiş plan budur.
- **Rakamlar:** ekip büyüklüğü, hedefler, bütçeler ("yıllık X TL reklam bütçesi yönetecek").
- **Anılan araçlar:** ekibin kullandığı altyapı.
- **Kime bağlı:** işlevin nerede durduğu.
- **İlk görülme:** ilanın ilk göründüğü tarih; atağı tarihler.

Her görev tanımını ilan tarihiyle `hamleler.csv`'ye `kind: hire` olarak ekle. İlanı açan kişinin veya işe alım sorumlusunun adını kaydetme; yalnız unvanı yaz. Kullanıcıda [TheirStack](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/theirstack.md) (İngilizce) varsa iş ilanlarını şirkete göre arar (Türk iş ilanı sitelerini kapsayıp kapsamadığı doğrulanmadı).
