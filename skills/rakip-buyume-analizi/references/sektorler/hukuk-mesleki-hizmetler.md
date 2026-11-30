# Hukuk ve Mesleki Hizmetler: Çözümleme Rehberi

Bu rehberi hedef uzmanlığı saat, dosya veya iş başına satıyorsa yükle: avukatlık büroları ve ortaklıkları, mali müşavirlik ve vergi danışmanlığı büroları, yönetim danışmanlığı şirketleri, yatırım danışmanlığı yapan kuruluşlar. Burada büyüme itibar ve başvuru yönetiminden (intake) oluşur. Müşterilerin çoğu tavsiyeyle, rehberlerden ve belirli bir sorun için yapılan aramadan gelir; birkaç büyük dosya bütün yılı belirleyebilir.

Yatırım danışmanlığı ve finansal ürün aracılığı için [finans.md](finans.md) rehberini de yükle.

★ işaretli sinyaller bu sektörde en çok bilgi veren kanıtlardır (orijinal paketin işaretlemesi).

> **Türkiye'de düzenlenmiş alan (avukatlar için reklam yasağı).** Avukatlık Kanunu, avukatların iş elde etmek için reklam sayılabilecek her türlü girişim ve eylemde bulunmasını yasaklar; yasak avukatlık bürolarına ve avukatlık ortaklıklarına da uygulanır, esasları Türkiye Barolar Birliği'nin (TBB) yönetmeliği belirler. Aynı Kanun, ücret veya çıkar karşılığında avukata iş getirmeye aracılık etmeyi ve aracı kullanmayı suç olarak düzenler. TBB Reklam Yasağı Yönetmeliği'ne göre avukatlar internet sitesini sayılı bilgilerle (ad, ünvan, fotoğraf, sicil numaraları, iletişim bilgileri gibi) sınırlı açabilir, sitede "referanslar" adı altında müvekkil bilgisi paylaşamaz, arama motorlarında üst sıralara çıkmaya yönelik anahtar sözcük, kod, alt alan adı gibi yöntemler kullanamaz, çevrim içi mecralarda reklam veremez veya alamaz, kendisiyle ilgili içeriği bedelli ya da bedelsiz öne çıkaramaz; aykırılıkta baro disiplin soruşturması açar ([mevzuat.gov.tr](https://www.mevzuat.gov.tr/anasayfa/MevzuatFihristDetayIframe?MevzuatTur=7&MevzuatNo=8111&MevzuatTertip=5), Türkiye Barolar Birliği Reklam Yasağı Yönetmeliği). Bu yüzden orijinal paketin anlattığı arama reklamı, televizyon ve müşteri adayı satın alma modeli Türkiye'deki avukatlar için kopyalanacak bir model değildir; bunu yapan bir büro kurallara aykırı davranıyor olabilir. Mali müşavirler ve diğer meslekler için meslek kuruluşlarının kendi tanıtım kurallarına bak; yatırım danışmanlığı SPK iznine bağlıdır ([finans.md](finans.md)). Her adımda `pazarlama:pazarlama-mevzuati` skill'ine bak; meslek kuralları orada ayrıca işlenmediği için bir hukukçuya ve ilgili baroya veya meslek odasına danış. Bu rehber kesin hüküm vermez; hukuki tavsiye değildir. Açık sorular: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Düzenlenmiş sektörlerde reklam".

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

- Çalışma alanı sayfaları (`/calisma-alanlari/`, `/hizmetler/<alan>`), avukat veya ortak özgeçmiş sayfaları, "ücretsiz ön görüşme" veya "dosya değerlendirme" çağrıları (Türkiye'deki avukatlık sitelerinde bu tür çağrılar reklam yasağıyla sorun yaratabilir; uyarıya bak).
- Hukuk ve mesleki hizmetlere yönelik başvuru ve sohbet araçları: `teardown.mjs stack <alan-adı>` orijinal paketin imza listesindeki (ABD'de yaygın) araçları yakalar; Türkiye'de yaygın araçlar listede olmayabilir.
- Tüketici hukukuna yönelik sitelerde çağrı takibi: `teardown.mjs phones <url>`.
- Alt bilgide baro ve sicil bilgileri, avukatlık ortaklığı veya mali müşavirlik büro bilgileri (orijinal paket ABD'deki "attorney advertising" ve yatırım danışmanı açıklamalarını sayar).
- Türkiye'de avukatların internet sitesi alan adı için TBB yönetmeliğine bak; yönetmelik alan adının reklam yoluyla iş elde etmeye yönelik içerikte olamayacağını söyler.
- `teardown.mjs detect <alan-adı>` İngilizce kalıplara bakar; Türkçe sitede sektörü elle belirle.

## Burada büyümeyi ne sürükler

- **İki farklı model.** Orijinal pakete göre ABD'de tüketiciye hizmet veren bürolar (kişisel yaralanma, aile, ceza, göç, vergi) talebi satın alır, kurumsal bürolar itibar kurar. Türkiye'de avukatlar için reklam yasağı talep satın alma yolunu büyük ölçüde kapatır; büyüme itibar, tavsiye, uzmanlık yazıları ve akademik ya da mesleki faaliyetler üzerinden yürür (bunların da reklam niteliğine bürünmemesi gerekir). Mali müşavirlik ve danışmanlıkta kurallar mesleğe göre değişir.
- **Dosya değeri bütçeyi belirler.** Tek bir büyük dosya veya kurumsal müşteri yılın gelirini taşıyabilir.
- **Başvuru yönetimi darboğazdır.** Pek çok büro iş kaybını yavaş geri dönüşe borçludur. Hızlı ve düzenli başvuru yönetimi (geri arama, randevu, ilk görüşme) çoğu zaman asıl büyüme hamlesidir; bunu reklama dönüştürmeden yapmak gerekir.
- **Tavsiye ağları kanaldır.** Başka meslek mensupları iş yönlendirir (mali müşavir, avukat, danışman). Türkiye'de avukata çıkar karşılığı iş getirmek suçtur; ödeme veya komisyon içeren yönlendirme modeli kurma.
- **Sıralamalar ve rehberler ağırlık taşır:** Orijinal paket Chambers, Legal 500, Best Lawyers gibi uluslararası sıralamaları sayar. Avukatların bu sıralamaları kendi tanıtımlarında kullanmasının reklam yasağıyla ilişkisi için ilgili baroya ve hukukçuya danış.
- **Sahiplik kuralları kimin ölçekleneceğini belirler.** Orijinal pakete göre ABD'de avukat olmayanların hukuk bürosuna ortaklığı çoğu eyalette yasaktır, bazı eyaletler istisna tanır. TBB yönetmeliği avukatların birden fazla büro edinemeyeceğini ve şube açamayacağını da söyler. Büyümeyi yalnız pazarlamaya bağlamadan önce yapıya bak.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| Çalışma alanı ve lokasyon sayfaları | `teardown.mjs site` ve `sitemap-growth` | Hangi işleri hedefledikleri ve ne zaman genişledikleri; her çıkış `hamleler.csv`'de bir hamle olur |
| ★ Sorun aramalarında ücretli arama | "[alan] avukatı [il]" gibi aramalarda arama reklamları (elle) | Türkiye'deki avukatlar için reklam yasağı nedeniyle bir aykırılık sinyali olabilir; model değil, risk notu olarak kaydet. Mali müşavirlik ve danışmanlıkta harcama yeri |
| Televizyon, radyo, açık hava ve podcast | "Basında biz" sayfaları, podcast reklamı araması, sosyal medya gönderileri | Kitle iletişimini kullanan bürolar; tarihleri hamledir (avukatlar için aynı risk notu) |
| Rehber ve sıralama varlığı | Uluslararası hukuk rehberleri ve sıralamaları; mali müşavir ve danışman rehberleri | Müşterilerin ve yönlendirenlerin nereye baktığı |
| Zaman içinde avukat veya ortak sayısı | Ekip sayfasının Wayback kayıtları | Büyüme, transferler ve yeni ofisler; her işe alım dalgası bir hamledir |
| ★ Dosya sonuçları ve kazanılan davalar sayfaları | Sonuç sayfalarının Wayback kayıtları | Neyi öne çıkardıkları. Türkiye'de avukatların davalarını reklam olabilecek biçimde öne çıkarması TBB yönetmeliğine göre yasaktır; görürsen risk notu yaz |
| Uzmanlık yazıları | Blog, mevzuat güncellemeleri, web seminerleri, konuşmalar, sektör yayınlarındaki makaleler | Kurumsal büroların itibar motoru (Türkiye'de avukatlar için genel ve soyut bilginin iş elde etme amacıyla paylaşılmasına da yönetmelikte sınır var) |
| Yorumlar | Google yorumları elle; rehber yorumları | Yorum hızı ve yanıt üslubu |
| Başvuru ve sohbet araçları | `teardown.mjs stack <alan-adı>` | Mesai dışı başvuru alma ve geri dönüş hızı |
| ★ Danışman kayıtları | Yatırım danışmanlığı için SPK'nın izinli kurum listeleri; ABD'de SEC yatırım danışmanı açıklama kayıtları (yalnız ABD) | Danışmanlık şirketlerinde izin türü ve tarihi |
| Baro ve meslek odası kayıtları | Baroların ve meslek odalarının üye sorgulama sayfaları (varsa; elle); ABD'de mahkeme kayıtları ve eyalet baroları (yalnız ABD) | Kayıt durumu ve büro bilgisi, elle okunur |
| ★ Sahiplik ve şirket kaydı | Ticaret Sicili Gazetesi (danışmanlık ve mali müşavirlik şirketleri için), avukatlık ortaklığı kaydı için ilgili baro; ABD'de eyalet istisna listeleri (yalnız ABD) | Dış sermayeli yapılar, birleşmeler ve tarihleri |
| Müşteri adayı sitesi varlığı | Alanındaki müşteri adayı ve "avukat bul" siteleri, sponsorlu listeler | Aday satın alıp almadıkları; avukatlar için aracılık riski |

## İçeriden bakmak

- **Sahte dosya açma.** Sahte bir görüşme talebi bir avukatın veya danışmanın zamanını alır ve çıkar çatışması kayıtları oluşturabilir. Yalnız kullanıcının gerçek bir ihtiyacı varsa iletişime geç.
- Onayla ve gerçek bir ihtiyaç varsa: başvuru formunu doldur veya ara; dönüşü arama, SMS ve e-postayla zamanla; başvuru sorularını, ücret konuşmasını ve takibi kaydet.
- Gerçek bir ihtiyaç yoksa herkese açık başvuru sayfalarını, sohbet bileşenlerinin açılış mesajlarını ve yayımlanmış ücret sayfalarını kullan.
- Kullanıcının kendisine ait olmayan gerçek bir hukuki veya mali durumun gizli ayrıntılarını asla paylaşma veya isteme. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Avukatlık reklam yasağı:** Yukarıdaki uyarıya bak. Reklam, arama motoru optimizasyonuna yönelik kod ve anahtar sözcükler, ücretli öne çıkarma, müvekkil referansları, dava sonuçlarını öne çıkarma ve iş elde etmeye yönelik paylaşımlar avukatlar için yasaklı veya sınırlı alanlardır. Bir rakip büronun yaptığı, yapılabilir olduğu anlamına gelmez.
- **İş getirme karşılığı ödeme:** Avukata çıkar karşılığı iş getirmeye aracılık etmek ve aracı kullanmak suçtur; müşteri adayı başına ödeme modelini avukatlar için kopyalama.
- **Mali müşavirlik ve vergi:** Mali müşavirlerin tanıtım ve reklam sınırları kendi meslek mevzuatına ve meslek odası kurallarına bağlıdır; bu çalışmada doğrulanmadı. Kopyalamadan önce ilgili odaya ve hukukçuya danış.
- **Yatırım danışmanlığı:** İzin, yorum ve getiri iddiaları SPK düzenlemelerine bağlıdır ([finans.md](finans.md)).
- **Genel reklam kuralları:** Meslek kuralları dışındaki hizmetlerde (ör. danışmanlık) iddialar doğru ve kanıtlanabilir olmalı, müşteri yorumları gerçek olmalı: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`; müşteri adı ve logosu kullanımı için `references/kvkk.md` ve müşteri izni.
- **Platform politikaları:** Orijinal pakete göre Google bazı hukuk reklamı kategorilerini kısıtlar ve finansal hizmet reklamları için birçok ülkede doğrulama ister; güncel resmî politika sayfasını kontrol et.
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

Her taktikten önce düzenleme kontrolü ilk adımdır (bkz. [../taktik-yonlendirme.md](../taktik-yonlendirme.md)). Avukatlar için aşağıdaki satırlardan yalnız meslek kurallarıyla uyumlu olanlar ve ancak baro kurallarına göre kontrol edildikten sonra uygulanabilir; arama ve ücretli tanıtım odaklı satırlar avukatlar için genelde uygun değildir.

| Taktik | Hangi skill'le |
|---|---|
| Belirli sorunlar etrafında kurulmuş çalışma alanı sayfaları (avukatlar dışındaki meslekler için) | `pazarlama:programatik-seo`, `pazarlama:site-mimarisi` |
| Hızlı geri arama, SMS ve randevu takibiyle düzenli başvuru yönetimi | `pazarlama:gelir-operasyonlari` (henüz yayımlanmadıysa orijinal paketteki `revops`), `pazarlama:sms-ve-whatsapp` |
| Rehber ve sıralama başvuruları (avukatlarda baro kurallarına göre) | `pazarlama:dizin-kayitlari` (henüz yayımlanmadıysa orijinal paketteki `directory-submissions`) |
| Uzmanlık programı: mevzuat güncellemeleri, web seminerleri, konuşmalar | `pazarlama:icerik-stratejisi`, `pazarlama:etkinlikler` (henüz yayımlanmadıysa orijinal paketteki `events`), `pazarlama:halkla-iliskiler` (henüz yayımlanmadıysa orijinal paketteki `public-relations`) |
| Diğer meslek mensuplarıyla ilişki (ödemesiz; avukatlar için aracılık yasağına dikkat) | `pazarlama:ortak-pazarlama` (henüz yayımlanmadıysa orijinal paketteki `co-marketing`), `pazarlama:tavsiye-programi` |
| Çağrı takibi ve iş değerine göre atıf | `pazarlama:donusum-takibi`, `pazarlama:atif-modeli` |
| Sık sorulan hukuki ve mali sorular için yapay zekâ yanıtlarında bilgilendirici görünürlük | `pazarlama:yapay-zeka-seo` |

## Sorulacak ölçütler

- **Müşteri başına maliyet:** harcamanın aday sayısına değil, vekâlet veya sözleşme imzalayan müşteriye oranı.
- **Başvuru dönüşümü:** görüşmeye dönüşen başvurular ve sözleşmeye dönüşen görüşmeler.
- **Geri dönüş hızı:** başvurudan ilk temasa kadar geçen dakika.
- **Ortalama ücret veya dosya değeri:** çalışma alanına ve kanala göre.
- **Tavsiye payı:** yönlendirmeyle gelen işin diğer kaynaklara oranı.
- **Kapasite kullanımı ve tahsilat oranı:** kurumsal bürolarda faturalanabilir saat kullanımı ve tahsil edilen ile faturalanan tutar.
- **Yönetilen varlık büyümesi:** danışmanlık şirketlerinde piyasa hareketi dışındaki net yeni varlık.

## Türkiye notu

- **Önce meslek kurallarına bak:** Bir avukatlık bürosunu çözümlerken her gözlemi "uyumlu mu, aykırılık sinyali mi" diye ayır. Aykırı görünen bir taktiği oyun planına "kopyalanabilir" diye yazma; zayıf nokta veya risk olarak kaydet (bkz. [../zayif-noktalar.md](../zayif-noktalar.md)). Kesin değerlendirmeyi ilgili baroya ve hukukçuya bırak.
- **Nereye bakılır:** Google İşletme Profili ve yorumlar, LinkedIn'de büro ve ortak sayfaları (herkese açık içerik), mesleki yayınlardaki makaleler, konferans ve seminer konuşmacı listeleri, Ticaret Sicili Gazetesi (şirketleşmiş danışmanlık ve mali müşavirlik yapıları için; `pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md`).
- **Tipik kanallar:** Tavsiye, kurumsal ilişkiler, mesleki etkinlikler ve yayınlar; mali müşavirlik ve danışmanlıkta ayrıca arama, LinkedIn ve web seminerleri.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD kuralları (avukat reklamı kuralları, yönlendirme ücreti ve ücret paylaşımı yasakları, muhasebe ve vergi uygulayıcısı kuralları, yatırım danışmanı pazarlama kuralı) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/legal-professional-services.md) (İngilizce) ve o ülkedeki bir hukukçu.
