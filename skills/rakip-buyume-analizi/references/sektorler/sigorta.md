# Sigorta: Çözümleme Rehberi

Bu rehberi hedef sigorta satıyorsa yükle: sigorta şirketleri, sigorta teknolojisi (insurtech) girişimleri, acenteler ve brokerler; trafik ve kasko, konut ve DASK, hayat, sağlık ve tamamlayıcı sağlık, evcil hayvan, seyahat ve ticari branşlarda. Burada büyüme, ücretli arama, karşılaştırma siteleri ve acenteler üzerinden satın alınan bir teklif hunisidir ve hunideki her kelime düzenlemeye tabidir.

Sigortayı daha geniş bir finans ürünü paketinin parçası olarak satan bankalar ve finansal teknoloji şirketleri için [finans.md](finans.md) rehberini de yükle; sağlık sigortası ve sağlık hizmetiyle birlikte satılan ürünlerde [saglik.md](saglik.md) rehberine de bak.

★ işaretli sinyaller bu sektörde en çok bilgi veren kanıtlardır (orijinal paketin işaretlemesi).

> **Türkiye'de düzenlenmiş alan.** Sigortacılık Türkiye'de ayrı bir kanunla düzenlenir ve Sigortacılık ve Özel Emeklilik Düzenleme ve Denetleme Kurumu'nun (SEDDK) denetimindedir. Sigortacılık Kanunu'na göre sigorta acenteliği yapmak isteyenlerin Türkiye Odalar ve Borsalar Birliği'nin (TOBB) tuttuğu levhaya yazılı olması gerekir; sigortalıya yapılacak bilgilendirme ayrıca yönetmelikle düzenlenir ([mevzuat.gov.tr](https://www.mevzuat.gov.tr), Sigortacılık Kanunu). Satış, teklif ve reklam dilini, hediye veya indirim karşılığı poliçe kurgularını, prim iddialarını kopyalamadan önce `pazarlama:pazarlama-mevzuati` skill'ine bak; sigorta ürün kuralları orada ayrıca işlenmediği için bir hukukçuya danış. Bu rehber kesin hüküm vermez; hukuki tavsiye değildir. Açık sorular: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Düzenlenmiş sektörlerde reklam".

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

- Ana çağrı olarak "Teklif al", ana sayfada plaka, T.C. kimlik numarası veya doğum tarihi alanı; `teklif.` veya `sigorta.` gibi alt alan adlarında teklif akışları (`teardown.mjs subdomains <alan-adı>`).
- Alt bilgide izin ve kayıt açıklamaları: acente veya broker levha kaydı, "… Sigorta A.Ş. acentesidir" gibi satırlar. Bir şirketin adının yanında "acentesi" ifadesi, teklif akışının arkasında başka bir sigorta şirketi olduğunu gösterir (orijinal paket ABD'deki eyalet lisans numaralarını ve "underwritten by" ifadesini sayar).
- Acente bulucu sayfaları (`/acenteler/<il>/<ilçe>`), acente ağıyla çalışan şirketlere özgüdür.
- Müşteri adayı ve çağrı takibi betikleri (`teardown.mjs stack <alan-adı>`, `teardown.mjs phones <url>`) ve teklif formunun altında aydınlatma metni ile ticari ileti onayı kutuları.
- `teardown.mjs detect <alan-adı>` İngilizce teklif çağrılarını ve `InsuranceAgency` yapısal veri türünü işaretler; Türkçe sitede sektörü elle belirle.
- **Alt tür:** Tek bir şirket adı ve hasar sayfası sigorta şirketi demektir; "20'den fazla şirketten teklif karşılaştır" acente, broker veya karşılaştırma sitesi demektir; bir bankanın veya perakendecinin ödeme adımında sunulan poliçe gömülü (embedded) dağıtım demektir.

## Burada büyümeyi ne sürükler

- **Teklif hunisi işin kendisidir.** Ziyaretçiden teklif başlatmaya, oradan poliçeye; fiyat erken veya geç gösterilir. Soru sayısındaki ve sırasındaki küçük değişiklikler büyümeyi marka çalışmasından daha çok oynatır.
- **Talebin çoğu satın alınır.** Trafik sigortası, kasko, sağlık ve hayat aramaları pahalı anahtar kelimelerdir. Pek çok şirket karşılaştırma sitelerinden ve müşteri adayı ağlarından tıklama, aday ve çağrı da satın alır.
- **Fiyat ve risk kabulü büyümeyi belirler.** Bir şirket yalnız fiyatı rekabetçi hale geldiği için hızla büyüyebilir, risk iştahını daralttığı için durabilir. Pazarlama harcaması fiyatı izler.
- **Dağıtım karması önemlidir:** doğrudan çevrim içi satış, acente ağı, brokerler, bankasürans, gömülü iş ortakları (araç satışında, kredide, kiralama uygulamasında sunulan sigorta) ve kurum anlaşmaları her biri ayrı bir motordur.
- **Yenileme birikir:** poliçeler çoğunlukla yıllık yenilenir; paketleme (konut + kasko) ve yenileme oranı büyüme kaldıracıdır.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ Prim üretimi ve pazar payı | Türkiye Sigorta, Reasürans ve Emeklilik Şirketleri Birliği'nin (Türkiye Sigorta Birliği) sitesindeki sektör istatistikleri; halka açık şirketlerde KAP finansal raporları. ABD'de eyalet fiyat dosyaları ve SERFF (yalnız ABD) | Şirket ve branş bazında büyüme eğrisi; hangi kırılımların yayımlandığını sitede kontrol et |
| ★ İzin ve kayıt kapsamı | SEDDK'nın sitesindeki kuruluş bilgileri; acenteler için TOBB'un tuttuğu levha kayıtları. ABD'de eyalet sigorta departmanları ve NAIC (yalnız ABD) | Hangi branşlarda faaliyet gösterdikleri, acente ağının büyüklüğü ve tarihleri |
| Finansal tablolar | Şirketin yayımladığı bağımsız denetim raporları ve finansal tablolar, halka açıksa KAP; ABD'de `teardown.mjs filings <şirket>` (yalnız ABD şirketleri) | Branş bazında prim büyümesi, gerçek büyüme eğrisi |
| Ücretli arama varlığı | "[branş] sigortası", "[branş] teklif", "en ucuz kasko" gibi aramalarda arama reklamları | Talebi nerede ve ne kadar satın aldıkları; branş başına reklam metni ve açılış sayfası |
| ★ Karşılaştırma sitelerinde yer | Sigorta karşılaştırma siteleri ve "en iyi [branş] sigortası" listeleri, Wayback kayıtlarıyla | Tıklama ve müşteri adayı satan sitelerde ücretli ve editoryal yer |
| Teklif akışı uzunluğu | Her branşın teklif akışında fiyata kadar soru ve adım sayısı | Risk verisi için ne kadar sürtünmeyi göze aldıkları |
| Gömülü iş birlikleri | İş ortağı sayfaları, basın duyuruları ve ortakların ödeme akışları (bayiler, bankalar, kiralama platformları, e-ticaret siteleri) | Başka şirketlerin müşterileri üzerinden dağıtım; her ortak çıkışı bir hamle olur |
| Acente ağı büyüklüğü | Arşiv kayıtlarından acente bulucu sayılarının zaman içindeki değişimi | Bölgelere göre ağ büyümesi |
| Şikâyet verisi | Şikayetvar marka sayfası (aylık sayım elle); hasar ödemesi ve iptal temaları. ABD'de eyalet şikâyet oranları (yalnız ABD) | Abone kaybından önce gelen hizmet sorunları, branşa göre |
| ★ Dönem takvimi | Kasko ve trafik yenileme dönemleri, sağlık ve DASK kampanyaları etrafında reklam başlangıçları ve açılış sayfaları (orijinal paket ABD'deki Medicare kayıt dönemini anlatır) | Harcamayı nasıl yoğunlaştırdıkları ve çağrı merkezi kapasitesi |
| Televizyon ve podcast reklamları | Gizli sinyaller referansındaki podcast reklamı araması ([../gizli-sinyaller.md](../gizli-sinyaller.md)) ve kullanıcının varsa televizyon reklam takip aracı | Markalı aramayı besleyen marka harcaması |
| İşe alım | Lokasyona göre çağrı merkezi, satış ve acente kanalı ilanları | Bir atak öncesi çağrı merkezi büyütme, tarihli |

## İçeriden bakmak

Onayla, kullanıcının gerçek kimliğiyle:
- **Teklif akışını** poliçe kesmeden fiyat ekranına kadar yürü. Soruları, sıralarını, iletişim bilgisini ne zaman istediklerini ve fiyatın ne zaman göründüğünü kaydet.
- **Sonuçlarını önce bil.** Teklif için girilen plaka, kimlik ve sağlık bilgileri kişisel veridir ve teklif, satış temsilcilerinden arama getirebilir. Başlamadan kullanıcıya söyle ve yalnız kullanıcının kendi doğru bilgilerini gir. Uydurma sürücü, araç, konut veya sağlık bilgisi asla girme: sigorta başvurusunda yanlış bilgi dolandırıcılık sayılabilir.
- **Takibi kaydet:** tekliften sonraki aramalar, SMS ve e-postalar, zamanlamaları ve bir temsilcinin arayıp aramadığı.
- **Karşılaştırma siteleri:** oradaki form kullanıcının bilgilerini birden çok şirkete ve acenteye iletebilir. Önce aydınlatma ve onay metnini oku; yalnız kullanıcının açık onayıyla doldur ve kaç şirketin kullanıcıya ulaştığını not et.
- Asla poliçe kesme, hasar dosyası açma veya acentelerle sahte bir gerekçeyle görüşme. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **İzin ve aracılık:** Acentelik ve brokerlik izin ve kayıt şartına bağlıdır (yukarıdaki uyarı). Bir rakibin "sigorta satan" iş ortağı modelini kopyalamadan önce o ortakların hangi sıfatla satış yaptığını ve izin şartlarını bir hukukçuyla kontrol et.
- **Hediye, indirim ve tavsiye ödülleri:** Poliçe karşılığı hediye, prim indirimi veya tavsiye ödülü kurgularının sigorta mevzuatındaki durumu mevzuat skill'inde işlenmiyor; başka sektörlerde işleyen bir ödül burada sorun yaratabilir. Hukukçu onayı olmadan kurma.
- **Bilgilendirme ve fiyat iddiaları:** "Yüzde X'e varan indirim", "en ucuz kasko" gibi iddialar kanıtlanabilir olmalı ve yanıltmamalıdır: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`; karşılaştırmalı iddialar için aynı dosyanın karşılaştırmalı reklam bölümü.
- **Kişisel veri:** Teklif formundaki kimlik, araç ve sağlık bilgileri kişisel veridir; sağlık bilgisi özel nitelikli veri sayılabilir. Bilgileri birden çok şirkete aktaran karşılaştırma modelini kopyalamadan önce `references/kvkk.md` (aktarım ve açık rıza) ve hukukçu.
- **Arama ve SMS:** Tanıtım amaçlı arama, SMS ve e-posta önceden onay ve İYS kaydı ister; satın alınmış aday listesini değil, uyumlu onay akışını kopyala: `references/iys-ticari-ileti.md`.
- **Platform politikaları:** Orijinal pakete göre Meta sigorta reklamlarını hedeflemeyi sınırlayan özel bir finansal ürünler kategorisinde tutar; ülkeye göre değişir, güncel resmî politika sayfasını kontrol et.
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

Her taktikten önce düzenleme kontrolü ilk adımdır (bkz. [../taktik-yonlendirme.md](../taktik-yonlendirme.md)).

| Taktik | Hangi skill'le |
|---|---|
| Fiyatı daha erken gösteren, daha kısa teklif akışı | `pazarlama:donusum-optimizasyonu`, `pazarlama:kayit-akisi` |
| Gerçek fiyat ve teminat içeriğiyle branş ve il açılış sayfaları | `pazarlama:programatik-seo`, `pazarlama:seo-denetimi` |
| Uyumlu onayla teklif terki takibi | `pazarlama:eposta-akislari`, `pazarlama:sms-ve-whatsapp` |
| İhtiyaç anına zaten sahip olan şirketlerle gömülü iş birlikleri | `pazarlama:ortak-pazarlama` (henüz yayımlanmadıysa orijinal paketteki `co-marketing`) |
| Karşılaştırma ve "en iyi [branş] sigortası" listelerinde yer | `pazarlama:karsilastirma-sayfalari`, `pazarlama:halkla-iliskiler` (henüz yayımlanmadıysa orijinal paketteki `public-relations`) |
| Teklifte ve yenilemede paket teklifi (hukukçu kontrolüyle) | `pazarlama:teklif-tasarimi`, `pazarlama:fiyatlandirma` |
| Teminat tutarı ve maliyet hesaplayıcıları | `pazarlama:ucretsiz-araclar` |

## Sorulacak ölçütler

- **Teklif başlatma ve tamamlama oranı:** teklif başlatan ziyaretçiler ve fiyata ulaşan başlatmalar.
- **Poliçeleşme oranı:** poliçeye dönüşen teklifler.
- **Poliçe başına maliyet:** kanala göre pazarlama harcamasının kesilen poliçe sayısına oranı.
- **Yazılan prim büyümesi:** branş ve bölgeye göre.
- **Yenileme oranı:** vadesinde yenilenen poliçeler.
- **Hane başına poliçe:** paketleme derinliği.
- **Kanala göre hasar/prim oranı:** bir kanalın yalnız hacim değil, kârlı risk getirip getirmediği.

## Türkiye notu

- **Resmî kaynaklar:** Düzenleyici ve denetleyici kurum SEDDK'dır (https://www.seddk.gov.tr); acente kayıtları TOBB'un tuttuğu levhadadır; sigorta şirketlerinin levhası ve sektör istatistikleri için Türkiye Sigorta, Reasürans ve Emeklilik Şirketleri Birliği'nin sitesine bak. Hangi sorgu sayfalarının herkese açık olduğu ve verilerin hangi kırılımda yayımlandığı bu çalışmada tek tek doğrulanmadı.
- **Zorunlu sigortalar:** Trafik sigortası ve DASK gibi zorunlu sigortalarda talep zaten vardır; büyüme kimin teklifi daha hızlı ve ucuz gösterdiğine, yenileme hatırlatmasına ve acente ağına bağlıdır. Fiyatın serbest mi, sınırlı mı belirlendiğini güncel düzenlemeden kontrol et; bir fiyat hamlesini pazarlamaya bağlamadan önce mevzuat değişikliğine bak.
- **Tipik kanallar:** Arama reklamları, karşılaştırma siteleri, bankasürans ve banka uygulamaları, acente ağı, çağrı merkezi, SMS ve WhatsApp ile yenileme hatırlatması (onaylı listeyle), sağlık ve seyahat sigortasında içerik üreticisi tanıtımları (reklam etiketiyle).
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD kuralları (eyalet lisansları ve haksız ticari uygulama yasaları, hediye ve indirim yasakları, Medicare pazarlama kuralları, arama ve SMS onay kuralları, tasarruf iddiaları) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/insurance.md) (İngilizce) ve o ülkedeki bir hukukçu.
