# Eğitim: Çözümleme Rehberi

Bu rehberi eğitim teknolojisi ürünleri, çevrim içi kurslar ve dönemli (kohort) programlar, yoğun meslek programları (bootcamp), kurslar, okullar ve üniversiteler için yükle. Eğitim, uzun döngülü, mevsimsel kayıt dönemleri olan, kaygısı yüksek ve sonuç iddiaları sıkı kurallara bağlı bir satın almadır; bu yüzden huni bilgilendirme toplantılarından, danışmanlardan, ödeme kolaylıklarından ve sonuç kanıtından geçer.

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

- Ana çağrı olarak "Hemen başvur", "Bilgi iste", "Tanıtım toplantısına katıl" veya "Yeni dönem başlıyor".
- Başlangıç tarihi, ücret ve ödeme seçenekleri olan program sayfaları; form arkasında müfredat veya ders planı indirme.
- Sayfa kaynağında veya alt alan adlarında (`apply.`, `basvuru.`, `learn.`, `courses.`) kayıt CRM'i ve başvuru araçları; `teardown.mjs stack` ve `teardown.mjs subdomains` ile görünür.
- Kurs sayfalarının arkasında kurs platformları (Teachable, Thinkific, Kajabi, Podia, Maven); sayfa betiklerinde veya `teardown.mjs dns` çıktısında `learn.` ve `academy.` gibi alt alan adlarının CNAME hedeflerinde görünür.
- Okul ve üniversitelerde `.edu.tr` alan adları, akreditasyon ve izin beyanları, sonuç veya tercih bilgisi sayfaları.
- `teardown.mjs detect <alan-adı>` bunları birlikte eğitim olarak işaretler (İngilizce kalıplar; Türkçe sitede elle doğrula).

## Burada büyümeyi ne sürükler

- **Kayıt dönemleri mevsimseldir.** Kayıtlar her dönem başlangıcından önce sıçrar; trafik eğrisi testere dişi biçimindedir. Ayı ayla değil, dönemi dönemle karşılaştır.
- **Dönüşüm adımı bilgilendirme toplantısıdır.** Web seminerleri, açık günler ve danışman görüşmeleri başvuranların çoğunu harekete geçirir. Ne sıklıkla yapıldıklarını ve sonunda ne teklif edildiğini say.
- **Ödeme kolaylığı fiyatın kilidini açar.** Taksitler, işveren desteği, burslar ve erken kayıt indirimleri çoğu zaman büyümeyle reklamdan daha çok örtüşür.
- **Ürün, sonucun kendisidir.** İşe yerleşme raporları, maaş iddiaları ve öğrenci hikâyeleri pazarlamayı taşır; bunlar sıkı kurallara bağlıdır.
- **İş ortaklıkları talep getirir.** İşveren, üniversite ve platform ortaklıkları (kurs pazaryerleri, istihdam programları) bütün bir dönemi doldurabilir.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Zaman içinde dönem başlangıç tarihleri | Program ve takvim sayfalarının Wayback kayıtları, elle okunur (`history` yalnız fiyat izler) | Ne sıklıkla dönem açtıkları ve bu sıklığın nasıl arttığı; her yeni dönem `hamleler.csv`'de bir hamle olur |
| Ücret ve ödeme seçenekleri geçmişi | Ücret sayfasının Wayback kayıtları (`teardown.mjs history <url>` TL fiyatı okumaz, elle aç) ve ödeme seçeneği sayfaları | Fiyat değişiklikleri ve taksit, burs veya işveren desteğinin ne zaman eklendiği |
| ★ Sonuç raporları | Yayımlanmış işe yerleşme veya sonuç raporları ve arşiv sürümleri | Ne iddia ettikleri, nasıl ölçtükleri ve yöntemin değişip değişmediği |
| Bilgilendirme toplantısı ve web semineri sıklığı | Etkinlik ve kayıt sayfaları ve arşivleri | Ana dönüşüm etkinliğini ne sıklıkla yaptıkları |
| Burs ve indirim kampanyaları | `teardown.mjs hero` ile ana sayfa afiş arşivleri ve burs sayfaları | Her döneme bağlı, son tarihli kampanyalar |
| Yeni programlar ve alanlar | Yeni program yolları için `teardown.mjs sitemap-growth <alan-adı>` | Yeni konulara ne zaman açıldıkları; ilk görünüş bir hamledir |
| İşveren ve üniversite ortakları | İş ortağı sayfaları ve basın bültenleri, tarihli | İş ortaklığından gelen kayıt kanalları |
| Kurs pazaryeri varlığı | Kurs pazaryerleri ve öğrenme platformlarındaki listeler | Üçüncü taraf pazaryerlerinin onlara öğrenci gönderip göndermediği |
| Ücretli reklamlar | `teardown.mjs sc-ads` ve reklam kütüphaneleri, kayıt son tarihlerine göre süzülmüş | Mevsimsel harcama düzeni ve hangi sonuçlarla öne çıktıkları |
| ★ Öğrenci yorumları ve topluluk | Kurs ve bootcamp yorum siteleri, Reddit, Ekşi Sözlük başlıkları, mezun grupları | Gerçek sonuçlar, şikâyetler ve tavsiyeyi ne sürüklediği |
| Ücretsiz içerik ve lead magnet'ler | Ücretsiz kurslar, mini kurslar, meydan okumalar ve müfredat indirmeleri | Kayıt hunisinin tepesi |
| Üniversiteler için kamu verisi | Türkiye'de YÖK'ün Yükseköğretim Program Atlası ([YÖK Atlas](https://yokatlas.yok.gov.tr)); ABD'de College Scorecard ve IPEDS (yalnız ABD) | Programlara ilişkin yıllar içindeki resmî veriler; hangi alanların bulunduğunu sitede kontrol et |
| ★ Özel kurumların resmî bilgileri | İlgili kamu kurumunun izinli kurum sorguları (kurumun türüne göre değişir; varsa); ABD'de eyalet düzenleyicilerinin performans belgeleri (yalnız ABD) | İzin durumu ve resmî bilgiler; pazarlama iddialarıyla karşılaştırmak için |

## İçeriden bakmak

- **Bilgi iste ve bir tanıtım toplantısına katıl:** onayla, kullanıcının gerçek adıyla. E-posta, SMS ve WhatsApp dizisini gün gün, danışmanın ne kadar hızlı döndüğünü, sorduğu soruları ve toplantının sonundaki teklifi kaydet.
- **Başvuruyu başlat:** yalnız kullanıcı onaylarsa ve göndermeden önce dur. Adımları, yazılı ödev veya sınavı ve varsa başvuru ücretini not et.
- **Ücretsiz kurslar veya denemeler:** Tamamla ve ücretli programa giden ek satış yolunu kaydet.
- **Sınırlar:** Katılmayacağın danışman görüşmesini ayarlama, sahte kimlikle başvuru gönderme; kabul ekipleri ve küçük kurs üreticileri gerçek zaman kaybeder. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Sonuç ve kazanç iddiaları:** "Mezunlarımızın yüzde X'i işe girdi", "maaşını ikiye katla" gibi iddialar kanıt ister; rakibin sonuç dilini kendi yöntemin ve belgen olmadan kopyalama: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`.
- **İzin, akreditasyon ve korunan ünvanlar:** "Üniversite", "diploma", "onaylı sertifika" gibi ifadeler ve izin gerektiren kurum türleri ayrı kurallara bağlı olabilir. Her türlü eğitim-öğretim faaliyeti Millî Eğitim Bakanlığı iznine bağlıdır; özel öğretim kurumlarında yanıltıcı reklam ve reklamda öğrenci resmi kullanmak yaptırıma bağlıdır; ticaret unvanı resmî kurum izlenimi yaratamaz (`pazarlama:pazarlama-mevzuati` → `references/sektorel-kisitlar.md` bölüm 15). "Üniversite" kelimesine özgü bir yasak bulunamadı ama yükseköğretim kurumu izlenimi veren ad önerme. Hedefin kullandığı ünvanı veya onay ifadesini kendin kullanmadan önce yetkili kurumdan teyit et. Açık sorular: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Düzenlenmiş sektörlerde reklam".
- **Ödeme kolaylıkları:** Taksit ve kredi içeren teklifler finansal ürün kurallarına dokunabilir; abonelik veya dönemli ödemelerde `references/tuketici-ve-abonelik.md`. Kredi tarafı için [finans.md](finans.md).
- **Öğrenci verisi ve referanslar:** Öğrenci bilgisi kişisel veridir; adıyla veya fotoğrafıyla referans kullanımı ayrı izin ister (`references/kvkk.md`). Çocuklara yönelik profillemeye dayalı hedefli reklam kısıtlıdır (`references/reklam-ve-etkileyici.md`).
- **İndirim ve son tarih:** "Erken kayıt" ve "son gün" kampanyalarının tarihleri gerçek olmalı: `references/indirim-ve-fiyat.md`.
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

| Taktik | Hangi skill'le |
|---|---|
| Ana dönüşüm adımı olarak düzenli tanıtım toplantısı veya canlı atölye | `pazarlama:etkinlikler` |
| Ücretli programa götüren ücretsiz mini kurs veya meydan okuma | `pazarlama:lead-miknatisi` |
| Son tarihli ve burslu, döneme bağlı lansman | `pazarlama:lansman`, `pazarlama:teklif-tasarimi` |
| Yöntemi açık ve dürüst bir sonuçlar sayfası | `pazarlama:metin-yazarligi`, `pazarlama:urun-pazarlama` |
| Gerçek müfredattan kurulan meslek veya beceri başına program sayfaları | `pazarlama:programatik-seo` |
| E-posta, SMS ve WhatsApp ile danışman takip dizisi | `pazarlama:eposta-akislari`, `pazarlama:sms-ve-whatsapp` |
| Mezun tavsiye programı | `pazarlama:tavsiye-programi` |

## Sorulacak ölçütler

- **Adaydan başvurana oran:** başvuru başlatan talepler.
- **Başvurandan kayda oran:** ücretli kayda dönen başvurular.
- **Tanıtım toplantısına katılım ve dönüşüm:** kaydolanlardan katılanlar ve katılanlardan başvuranlar.
- **Kayıt başına maliyet:** kayıtlı öğrenci başına pazarlama harcaması.
- **Tamamlama oranı:** programı bitiren kayıtlı öğrenciler.
- **Sonuç oranı:** yayımlanan yönteme göre vaat edilen sonuca ulaşan mezunlar.
- **Dönem doluluk oranı:** dönem başına dolu kontenjan.

## Türkiye notu

- **Takvim:** Türkiye'de eğitim talebi sınav ve okul takvimine bağlıdır: üniversite sınavı ve tercih dönemi, eylül okul açılışı, yarıyıl tatili ve yaz dönemi. Trafik eğrisini bu dönemlerle hizalamadan hamleye pay verme (bkz. [../zaman-cizelgesi-analizi.md](../zaman-cizelgesi-analizi.md)).
- **Nereye bakılır:** Üniversite programları için YÖK Atlas; özel kurumların izin durumu için kurum türüne göre yetkili kamu kurumunun sitesi; yorum ve şikâyet için Şikayetvar, Ekşi Sözlük ve kurs pazaryerlerindeki yorumlar; iş ilanı sitelerinde eğitmen ve danışman alımları (kapasite sinyali).
- **Tipik kanallar:** YouTube'da ders ve tanıtım içerikleri, Instagram, Google araması, WhatsApp ile danışman takibi, taksitli ödeme seçenekleri.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD kuralları (kazanç ve işe yerleşme iddiaları, özel okul düzenlemeleri, öğrenci kredisi ve gelir paylaşım anlaşmaları, öğrenci kayıtlarının gizliliği, işe alım komisyonu yasağı) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/education.md) (İngilizce) ve o ülkedeki bir hukukçu.
