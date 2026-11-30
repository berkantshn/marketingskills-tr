# Kâr Amacı Gütmeyen Kuruluşlar: Çözümleme Rehberi

Bu rehberi dernekler, vakıflar, savunuculuk grupları ve üyelikle çalışan kâr amacı gütmeyen kuruluşlar için yükle. Bu kuruluşlar müşteriyle değil bağışçıyla büyür. Orijinal pakete göre ABD'deki kuruluşlar mali tablolarını her yıl yayımladığı için çözümleme, bağış hamlelerini gerçek gelirle yan yana koyabilir; Türkiye'de bu veri daha dağınıktır (Türkiye notuna bak).

★ işaretli sinyaller bu sektörde en çok bilgi veren kanıtlardır (orijinal paketin işaretlemesi).

> **Türkiye'de izne bağlı alan (yardım toplama).** Yardım Toplama Kanunu'na göre kişiler ve kuruluşlar yetkili makamdan (vali veya kaymakam) izin almadan yardım toplayamaz; kamu yararına çalışan dernek, kurum ve vakıflardan hangilerinin izin almadan yardım toplayabileceği Cumhurbaşkanınca belirlenir. İzinsiz yardım toplamanın internet üzerinden yapıldığı tespit edilirse içeriğin çıkarılması ve erişimin engellenmesi yolu da öngörülmüştür ([mevzuat.gov.tr](https://www.mevzuat.gov.tr), Yardım Toplama Kanunu). Bir rakibin bağış kampanyasını, kitle fonlamasını veya bağış karşılığı ödül kurgusunu kopyalamadan önce kuruluşun izin durumunu kontrol et; `pazarlama:pazarlama-mevzuati` skill'inde bu konu ayrıca işlenmediği için bir hukukçuya danış. Bu rehber kesin hüküm vermez; hukuki tavsiye değildir.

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

- "Bağış yap", "Düzenli bağış", "Kampanya başlat" ve "Bağış yöntemleri" sayfaları; çoğu zaman `bagis.` veya `destek.` alt alan adında
- Bağış sayfasında bağış altyapıları: `teardown.mjs stack` orijinal paketin imza listesindeki (ABD'de yaygın) platformları yakalar; Türkiye'de bağışlar çoğu zaman sanal POS ve ödeme kuruluşları üzerinden alınır, bağış sayfasının kaynağına elle bak
- Alt bilgide dernek veya vakıf kütük bilgisi, "kamu yararına dernek" veya "vergi muafiyeti tanınmış vakıf" ifadesi, banka hesap ve IBAN bilgileri (orijinal paket ABD'deki 501(c)(3) ve vergi indirimi ifadelerini sayar)
- Bağışçının kendi kampanya sayfasını açtığı kişiden kişiye bağış sayfaları (`/kampanya`, bir ana kampanya altındaki kişisel sayfalar)
- SMS ile bağış kısa numaraları ve kurban, zekât, fitre gibi dönemsel bağış sayfaları
- `teardown.mjs detect <alan-adı>` İngilizce bağış dilini işaretler; Türkçe sitede elle belirle

## Burada büyümeyi ne sürükler

- **Düzenli bağışçılar temeldir.** Düzenli bağış, tek seferlik bağıştan daha istikrarlı ve değerlidir; bu yüzden düzenli bağış isteği ve yeri önemlidir.
- **Kampanya anları sıçrama yaratır.** Ramazan ve Kurban Bayramı dönemi, yıl sonu, afetler, eşleştirme kampanyaları ve yıl dönümleri tek seferlik gelirin çoğunu yaratır.
- **Kişiden kişiye bağış destekçiyi bağış toplayıcıya çevirir.** Etkinlikler, koşular, meydan okumalar ve doğum günü kampanyaları kuruluşun doğrudan ulaşamadığı ağlara ulaşır.
- **Büyük bağışlar ve hibeler birçok bütçeye hâkimdir.** Görünür pazarlama gelirin küçük bir kısmı olabilir. Pazarlamaya pay vermeden önce mali tablolara bak.
- **Ücretsiz reklam kredileri hesabı değiştirir.** Orijinal pakete göre Google Ad Grants uygun kuruluşlara kurallara bağlı aylık ücretsiz arama reklamı kredisi verir; programın Türkiye'de sunulup sunulmadığını ve koşullarını Google'ın güncel resmî sayfasından kontrol et.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Yıllara göre gelir | Kuruluşun yayımladığı faaliyet raporları, mali tablolar ve bağımsız denetim raporları; ABD'de IRS Form 990 ve ProPublica Nonprofit Explorer (yalnız ABD) | Bağış, program geliri ve giderler; yayımlanıyorsa tahmin değil gerçek rakamlar |
| ★ Gelir karması | Faaliyet raporundaki gelir tablosu ve açıklamalar | Ne kadarının bağışlardan, kamu hibelerinden, etkinliklerden, proje ve hizmetlerden geldiği |
| ★ Etkinlik ve kampanya sonuçları | Kuruluşun duyurduğu kampanya sonuçları, basın açıklamaları; ABD'de Form 990 Ek G (yalnız ABD) | Her kampanyanın veya etkinliğin ne topladığı (beyan olarak etiketle) |
| ★ Kampanya takvimi | Ana sayfanın ve bağış sayfasının Wayback kayıtları; `teardown.mjs hero <alan-adı>` | Ramazan, kurban, yıl sonu, afet ve eşleştirme kampanyaları, tarihli. Her biri `hamleler.csv`'de bir hamle olur |
| Bağış sayfası ve varsayılan tutarlar | Bağış sayfasının arşiv kayıtları, elle (`history` TL'yi okumaz) | Önerilen tutarlarda, düzenli bağış varsayılanında ve istekte değişiklikler |
| Bağış altyapısı değişiklikleri | `teardown.mjs stack <alan-adı>` ve bağış sayfasının kaynağı | Altyapıyı ne zaman değiştirdikleri; dönüşümü çoğu zaman değiştirir |
| Kişiden kişiye programlar | Kampanya sayfaları, etkinlik sayfaları, koşu ve meydan okuma siteleri | Destekçi öncülüğündeki kampanyalar ve erişimleri |
| Kurumsal bağış ve eşleştirme | Şirket iş birliği sayfaları, çalışan bağış programları | Kurumsal katkıyı yakalayıp yakalamadıkları |
| Bağış kanalları | Kart, havale/EFT, SMS ile bağış, düzenli talimat, kripto veya hisse ile bağış sayfaları | Büyük ve planlı bağışları çevrim içi mi kovaladıkları |
| Masraf karşılama ve anma bağışı | Bağış formu | Bağışçıdan masrafı karşılamasını isteyip istemedikleri, anma ve hediye bağışı sunup sunmadıkları |
| Ücretsiz arama reklamı kullanımı | Davaları ve konularıyla ilgili aramalarda arama reklamları | Ücretsiz veya ücretli arama reklamı kullanıp kullanmadıkları ve hangi konularda |
| E-posta ve SMS bağış çağrıları | Kullanıcının gerçek kimliğiyle abone ol; çağrıları kaydet | Çağrı sıklığı, konu satırları ve aciliyet çerçevesi |
| Güven sinyalleri | Bağımsız denetim raporları, şeffaflık sayfaları, derecelendirme ve sertifikalar; ABD'de Charity Navigator ve Candid (yalnız ABD) | Bağışçıların gördüğü güven sinyalleri ve değişimleri |
| Kurumsal ortaklar | Ortak sayfaları ve sosyal sorumluluk kampanyaları | Sponsorluk ve "her satıştan bağış" gelir kaynakları |
| İşe alım | Kariyer sayfaları | Kaynak geliştirme (bağış toplama) kadrosu, dijital roller, büyük bağış sorumluları |

## İçeriden bakmak

- Bağışı yalnız kullanıcının açık onayı ve bütçesiyle, gerçek kimliğiyle yap. Sonra teşekkür dizisini, makbuzu ve bir sonraki isteği kaydet.
- Bağış çağrılarının sıklığını kaydetmek için e-posta ve SMS'e abone ol; özellikle Ramazan, kurban dönemi ve yıl sonunda.
- Kişiden kişiye bağış sayfasını yalnız kullanıcı gerçekten bağış toplayacaksa aç. Sahte kampanya oluşturma. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Yardım toplama izni:** Yukarıdaki uyarıya bak. Kuruluşun statüsüne ve kampanyanın biçimine göre izin gerekip gerekmediğini bir hukukçuyla kontrol etmeden ulusal bir bağış kampanyası kurma.
- **Bağış makbuzu ve vergi indirimi:** Bağışın vergi matrahından indirilebilmesi kuruluşun statüsüne ve vergi mevzuatına bağlıdır; "bağışınız vergiden düşülür" iddiasını kopyalamadan önce mali müşavire danış.
- **Ücretsiz reklam programı kuralları:** Orijinal pakete göre Google Ad Grants uygunluk, hesap yapısı ve kalite şartları koyar; ücretli arama yapısını o hesaba kopyalamak bu şartları bozabilir.
- **"Her satıştan bağış" kampanyaları:** Bir işletmenin satışın bağışa gideceğini tanıttığı kampanyalarda iddia doğru ve kanıtlanabilir olmalı: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`. Çekiliş veya eşya piyangosuyla yardım toplama kurgularında `references/cekilis-ve-kampanya.md`.
- **E-posta, SMS ve bağışçı verisi:** Tanıtım ve bağış çağrısı iletilerinin onay kuralları kâr amacı gütmeyen kuruluşlar için nasıl uygulanır, mevzuat skill'inde ayrıca işlenmiyor; güvenli yol onaylı ve İYS'ye kayıtlı listeye göndermektir: `references/iys-ticari-ileti.md`. Bağışçı verisi kişisel veridir; bazı bağışlar (ör. dini veya siyasi bağlam) özel nitelikli veri sayılabilir: `references/kvkk.md`.
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

| Taktik | Hangi skill'le |
|---|---|
| Bağış sayfasında varsayılan olarak düzenli bağış isteği | `pazarlama:donusum-optimizasyonu`, `pazarlama:teklif-tasarimi` |
| Ramazan, kurban ve yıl sonu kampanya dizisi | `pazarlama:eposta-akislari`, `pazarlama:lansman` (henüz yayımlanmadıysa orijinal paketteki `launch`) |
| Etkinlikler ve doğum günleri için kişiden kişiye bağış | `pazarlama:tavsiye-programi`, `pazarlama:etkinlikler` (henüz yayımlanmadıysa orijinal paketteki `events`) |
| Son tarihli eşleştirme kampanyaları | `pazarlama:teklif-tasarimi` |
| Dava ve konu aramalarında sıralanan içerik | `pazarlama:icerik-stratejisi`, `pazarlama:seo-denetimi` |
| Bağışçı teşekkürü ve elde tutma dizileri | `pazarlama:eposta-akislari`, `pazarlama:abone-kaybi` |

## Sorulacak ölçütler

- **Bağışçı tutma oranı:** geçen yılın bağışçılarından yeniden bağış yapanların payı
- **Düzenli bağışçılar** ve aylık düzenli bağış geliri
- **Ortalama bağış** ve bağışçı başına bağış sayısı
- **Bağış sayfası dönüşüm oranı**
- **Bir lira toplamanın maliyeti:** bağış toplama giderlerinin bağışlara oranı
- **Kişiden kişiye erişim:** kampanya açan destekçi başına bağışçı

## Türkiye notu

- **Kayıt ve mali bilgiler:** Derneklerin kayıt bilgileri için İçişleri Bakanlığı'nın sivil toplumla ilişkiler birimine, vakıflar için Vakıflar Genel Müdürlüğü'ne bak; hangi bilgilerin ve mali tabloların herkese açık olduğu bu çalışmada tek tek doğrulanmadı. Birçok büyük kuruluş faaliyet raporlarını ve bağımsız denetim raporlarını kendi sitesinde yayımlar; yayımlanan rakamları "beyan" olarak etiketle.
- **Dönemler:** Ramazan (zekât ve fitre), Kurban Bayramı (kurban bağışı) ve afet dönemleri Türkiye'de bağış eğrisini belirler; bu dönemler her yıl kayar. Bir sıçramayı bu dönemlerden ayırmadan hamleye bağlama (bkz. [../zaman-cizelgesi-analizi.md](../zaman-cizelgesi-analizi.md)).
- **Kanallar:** SMS ile bağış kısa numaraları, banka uygulamalarındaki bağış menüleri, sosyal medya kampanyaları, ünlü ve içerik üreticisi destekleri (reklam veya iş birliği niteliği varsa etiketiyle), televizyon kampanyaları, kurumsal sosyal sorumluluk iş birlikleri.
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD kuralları (eyalet bağış toplama kayıtları, vergi kurumu kuralları, Google Ad Grants politikaları, ticari ortak girişim yasaları, e-posta ve SMS onayı) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/nonprofit.md) (İngilizce) ve o ülkedeki bir hukukçu.
