# Ajanslar ve B2B Hizmetler: Çözümleme Rehberi

Bu rehberi işletmelere satış yapan pazarlama, tasarım ve yazılım ajansları, BT hizmetleri ve yönetilen hizmet sağlayıcıları (MSP), personel ve işe alım firmaları ile danışmanlık şirketleri için yükle. Hizmet firmaları itibar, tavsiye ve iş ortaklığı ekosistemleriyle büyür; bu yüzden kanıt reklamlardan çok başarı hikâyelerinde, iş ortağı dizinlerinde ve kurucuların herkese açık sesinde durur.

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

- "İşlerimiz", "Başarı hikâyeleri", "Hizmetler", "Sektörler" ve "Görüşme ayarla" sayfaları; fiyat yok ya da yalnız "başlangıç fiyatı" var
- Alt bilgide iş ortağı rozetleri (HubSpot, Shopify, Webflow, Salesforce, Google, Microsoft, AWS iş ortağı kademeleri)
- Ana çağrı butonunda randevu araçları (Calendly, SavvyCal, Chili Piper, HubSpot toplantıları); buton bağlantılarında görünür
- Kapsamı ve fiyatı sabit, ürünleştirilmiş hizmet sayfaları ("30 günde web sitesi", "aylık X TL")
- MSP'lerde hizmet bölgesi sayfaları, destek portalları ve adı geçen uzaktan izleme araçları
- `teardown.mjs detect <alan-adı>` hizmet dilini (işlerimiz, başarı hikâyeleri, müşteriler, iş ortağı rozetleri) işaretler; kalıplar İngilizcedir, Türkçe sitede sektörü elle doğrula

## Burada büyümeyi ne sürükler

- **Firmaların çoğunu tavsiye ve tekrar eden müşteri taşır.** Görünen büyüme çoğu zaman birkaç büyük müşteriden, bir iş ortağı ekosisteminden veya kurucunun kitlesinden gelir.
- **İş ortağı ekosistemleri dağıtım kanalıdır.** Platformların iş ortağı dizinleri müşteri adayı gönderir; üst kademeler daha görünür yer alır.
- **Kurucunun ürettiği içerik satış hattını kurar.** Hızlı büyüyen ajansların çoğunda paylaşım yapan, konuşmacı olan veya bülten çıkaran bir kurucu vardır.
- **Ürünleştirmek huniyi değiştirir.** Kapsamı ve fiyatı sabit teklifler yalnız satış görüşmesiyle değil, bir sayfa ve ödeme adımıyla da satılabilir.
- **Uzmanlaşmak fiyatı yükseltir.** "Her şeyi yaparız"dan tek bir sektöre veya tek bir platforma geçiş çoğu zaman büyümeyle aynı döneme denk gelir.

## Toplanacak sinyaller

| Sinyal | Nerede veya nasıl | Ne gösterir |
|---|---|---|
| ★ İş ortağı kademesi geçmişi | Platformların iş ortağı dizinleri (HubSpot, Shopify, Webflow, Salesforce AppExchange danışmanları) ve Wayback kayıtları | Zaman içinde kademe yükselişleri. Her yükseliş `hamleler.csv`'de bir hamledir |
| ★ Konumlandırma değişimleri | `teardown.mjs hero <alan-adı>` | Genelden bir uzmanlık alanına geçişler, tarihli |
| Başarı hikâyesi sıklığı ve dağılımı | İşler sayfasının Wayback kayıtları; `teardown.mjs sitemap-growth` | Zaman içinde hangi sektörlerden ve hangi büyüklükte müşteri kazandıkları |
| Zaman içinde müşteri logoları | Ana sayfanın Wayback kayıtları | Büyük müşteriye geçiş ve önemli kazanımlar |
| Ürünleştirilmiş teklifler | Hizmet ve fiyat sayfaları; `teardown.mjs history <url>` (TL fiyatı okumaz, arşivi elle aç) | Sabit fiyatlı paketler ve fiyat değişiklikleri |
| Yorum platformları | Clutch, G2 hizmet kategorileri ve iş ortağı dizinlerindeki yorumlar | Yorum hızı ve müşterilerin andığı temalar. Orijinal pakete göre Clutch sıralaması yorum sayısını ve yeniliğini tartar; ani bir yorum artışı çoğu zaman bilinçli bir kampanya ve bir hamledir |
| ★ Serbest çalışan pazaryeri profilleri | Upwork, Contra ve benzeri platformlardaki ajans profilleri | İş sayısı, kazanç rozetleri ve ücretler; bazı ajanslar ilk satış hattını bu platformlardan kurar |
| Beyaz etiket ve tavsiye ortaklıkları | "İş ortaklarımız" sayfaları, başka ajansların iş ortağı listeleri, platformların ortak pazarlama paylaşımları | Başka ajanslardan veya yazılım şirketlerinden gelen ve pazarlama olarak hiç görünmeyen iş |
| Kurucu içeriği | Kurucunun LinkedIn, X, YouTube, podcast ve bülteni | Kitleden gelen satış hattı ve müşteri getiren konular |
| Ödüller ve sıralamalar | İş ortağı ödülleri, sektör sıralamaları, büyüme listeleri | Listelerde beyan edilen gelir büyümesi; "beyan" diye etiketle |
| Dışa dönük satış sinyalleri | Kullanıcıya gelen soğuk e-postalar; `teardown.mjs dns`'te görünen gönderim araçları | Dışa dönük satışın motorun parçası olup olmadığı |
| İşe alım | Kariyer sayfası ve iş ilanı siteleri | Hangi hizmetleri büyüttükleri ve yeni ofisler |
| Tavsiye ve ortaklık programları | İş ortağı veya tavsiye sayfaları | Müşteri ve iş ortağı tavsiyelerine verilen ödüller |
| Konuşmacılık ve etkinlikler | Konferans konuşmacı listeleri, kendi web seminerleri | Düşünce liderliğinin müşteri adayı kaynağı olarak kullanımı |

## İçeriden bakmak

- Keşif görüşmesini yalnız kullanıcının gerçek kimliğiyle ve yalnız kullanıcı karşı tarafın onun bir rakip veya gerçek bir alıcı olduğunu bilmesine razıysa ayarla. Uydurma bir projeyle müşteri adayı gibi davranma.
- Randevu formundaki soruları, ilk yanıt süresini, teklif veya görüşme öncesi gönderilen malzemeyi ve takip iletilerini kaydet.
- Lead magnet'leri indir ve bültenlerine kullanıcının gerçek kimliğiyle abone ol; besleme dizisini kaydet. Genel kurallar: [../urunun-icinden.md](../urunun-icinden.md).

## Kopyalamayı sınırlayan kurallar

- **Müşteri gizliliği:** Başarı hikâyesi müşterinin iznini ister. Rakibin başarı hikâyesi biçimini kendi müşterinin ayrıntılarıyla, onun onayı olmadan kopyalama. Müşteri adı, logosu ve yorumunun reklamda kullanımı için `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` ve `references/teyit-gerekenler.md`.
- **İş ortağı programı kuralları:** Platformların iş ortağı programları rozet ve kademelerin nasıl gösterileceğini belirler; programın güncel kurallarını oku.
- **Referans ve yorum kuralları:** Reklamda kullanılan yorumların, karşılaştırmalı ve kanıtlanabilir iddiaların kuralları hizmet firmaları için de geçerlidir: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`.
- **Personel ve işe alım:** İş ilanlarında ayrımcı ifadelerden kaçın; aday verisi kişisel veridir (`references/kvkk.md`). İşe yerleştirme hizmeti veren firmalar için ayrı izin şartı olabilir; güncel durumu İŞKUR'dan ve bir hukukçudan teyit et. Açık sorular: `pazarlama:pazarlama-mevzuati` → `references/teyit-gerekenler.md`, "Diğer sektör soruları (düşük öncelik)".
- Bunlar özettir, hukuki tavsiye değildir.

## Genellikle aktarılabilen taktikler

| Taktik | Hangi skill'le |
|---|---|
| Tek bir sektöre veya platforma uzmanlaşmış konumlandırma | `pazarlama:urun-pazarlama`, `pazarlama:metin-yazarligi` |
| Kapsamı belli, sabit fiyatlı ürünleştirilmiş teklifler | `pazarlama:teklif-tasarimi`, `pazarlama:fiyatlandirma` |
| Tek kanalda kurucunun ürettiği içerik | `pazarlama:sosyal-medya`, `pazarlama:icerik-stratejisi` |
| İş ortağı dizinlerinde listelenme ve kademe yükseltme | `pazarlama:ortak-pazarlama` (henüz yayımlanmadıysa orijinal paketteki `co-marketing`), `pazarlama:dizin-kayitlari` (henüz yayımlanmadıysa orijinal paketteki `directory-submissions`) |
| Sektöre göre başarı hikâyesi programı | `pazarlama:satis-destegi` (henüz yayımlanmadıysa orijinal paketteki `sales-enablement`) |
| Müşteri ve iş ortağı tavsiye programı | `pazarlama:tavsiye-programi` |
| Tanımlı bir hesap listesine hedefli dışa dönük satış | `pazarlama:musteri-adayi-bulma` (henüz yayımlanmadıysa orijinal paketteki `prospecting`), `pazarlama:soguk-eposta` (henüz yayımlanmadıysa orijinal paketteki `cold-email`) |

## Sorulacak ölçütler

- **Kaynağa göre satış hattı:** tavsiye, iş ortağı, içerik, dışa dönük satış
- **Kazanma oranı** ve satış döngüsü süresi
- **Ortalama sözleşme değeri** ve aylık sabit ücretli (retainer) işlerin gelirdeki payı
- **Müşteriyi elde tutma** ve gelirin en büyük müşterilerde yoğunlaşması
- **Doluluk:** faturalanan saatlerin kullanılabilir saatlere oranı
- **Çalışan başına gelir**

## Türkiye notu

- **Nereye bakılır:** Global iş ortağı dizinleri (Google, Meta, HubSpot, Shopify) Türk ajansları için de geçerlidir. E-ticaret ajanslarında, hedefin çalıştığı altyapının (ör. ikas, Ticimax, IdeaSoft, T-Soft) iş ortağı veya ajans listesi varsa o sayfanın Wayback kayıtlarına bak. Hizmet pazaryerlerindeki ve serbest çalışan platformlarındaki profiller (ör. Bionluk, Armut) küçük ajansların ilk satış hattı olabilir.
- **Ödül listeleri:** Türkiye'deki reklam ve pazarlama ödüllerinin (ör. Kristal Elma, Effie Türkiye) herkese açık kazanan listeleri, ajansın hangi yıl hangi müşteriyle öne çıktığını tarihli gösterir; ödül bir büyüme kanıtı değil, bir hamle adayıdır.
- **Tipik kanallar:** B2B hizmette LinkedIn ve kurucu ağı ağır basar; yerel KOBİ'ye satan ajanslarda Instagram ve WhatsApp ile gelen talepler yaygındır. İş ilanları için Kariyer.net ve LinkedIn; şirket değişiklikleri için Ticaret Sicili Gazetesi (okuma kuralları `pazarlama:rakip-profili` → `references/turkiye-kaynaklari.md`).
- **Yurt dışına satış yapıyorsan:** Orijinal paketteki ABD kuralları (referans yönergeleri, işe alım ilanı ve aday verisi kuralları) için [orijinal rehber](https://github.com/coreyhaines31/marketingskills/blob/main/skills/reverse-engineer-marketing/references/industries/agencies-b2b-services.md) (İngilizce) ve o ülkedeki bir hukukçu.
