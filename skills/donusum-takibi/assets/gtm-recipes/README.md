# GTM tarifleri

Araç ve hedef başına içe aktarılmaya hazır tek bir dosya üreten, içe aktarılabilir Google Tag Manager kapsayıcıları; elle etiket kurmak gerekmez (26 algılayıcı x 6 hedef).

## 2 katman

**`detect/` (26 tarif, olduğu gibi içe aktarılmaya hazır).** Her biri, bir aracın dönüşüm anını (form gönderildi, toplantı randevusu alındı) algılayıp standart bir dataLayer olayı gönderen bir dinleyici etiketi, bu olaya bağlı bir özel olay tetikleyicisi ve form veya randevu kimliği için dataLayer değişkenleri içerir. Olay adları `../snippets/README.md` ve `event-map.json` içinde listelidir.

**`send/` (6 şablon, içe aktarmadan önce değerlerin doldurulması gerekir).** Her biri, dönüşümü asıl kaydeden ve yer tutucu bir tetikleyiciye bağlı etiketi içerir:

- `send/google-ads.json`: bir Google Ads dönüşüm etiketi artı bir Conversion Linker etiketi. Değiştirilecek yer tutucular: `__GOOGLE_ADS_CONVERSION_ID__` (yalnız rakamlar, AW- önekini at), `__GOOGLE_ADS_CONVERSION_LABEL__`, `__DETECTION_EVENT__`, `__RECIPE_LABEL__`. Dönüşüm değeri veya para birimi göndermez; Google Ads dönüşüm işleminin varsayılan değerini kullanır. Değere dayalı teklif için (Dönüşüm değerini en üst düzeye çıkar, hedef ROAS) içe aktardıktan sonra etiketi aç ve **Conversion Value** ile **Currency Code** alanlarını doldur (`1500` ve `TRY` gibi sabit bir değer ya da bir dataLayer değişkeni) veya içe aktarmadan önce etiketin `parameter` listesine `{ "type": "TEMPLATE", "key": "conversionValue", "value": "1500" }` ve `{ "type": "TEMPLATE", "key": "currencyCode", "value": "TRY" }` ekle. Para birimi "TL" veya "₺" değil, ISO 4217 kodu `TRY` olmalı.
- `send/ga4.json`: bir GA4 olay etiketi. Değiştirilecek yer tutucular: `__GA4_MEASUREMENT_ID__`, `__GA4_EVENT_NAME__` (kullanıcının bir adlandırma düzeni yoksa `generate_lead`; varsa `pazarlama:analitik` ölçüm planındaki ad), `__DETECTION_EVENT__`, `__RECIPE_LABEL__`. Sitede zaten bir GA4 etiketinin çalıştığını varsayar. Bu şablon yalnız dönüşüm olayını gönderir, bu yüzden sayfa görüntülemelerini çift sayamaz.

## Birleşik tarif üretmek (tercih edilen yol)

`../../scripts/build_recipe.py`, bir detect tarifini ve bir send şablonunu kullanıcının kimlikleri yerleştirilmiş TEK bir içe aktarılabilir dosyada birleştirir:

```bash
python3 ../../scripts/build_recipe.py --tool gravity-forms --send google-ads \
    --conversion-id 123456789 --conversion-label AbCdEfGhIj -o import-me.json
```

Bu depoyu kullanan bir yapay zekâ ajanıysan: önce kullanıcının kimliklerini topla (her kimliğin her platformun arayüzünde nerede durduğunu `../../references/` altındaki kurulum referansları gösterir), betiği çalıştır ve kullanıcıya tek çıktı dosyasını şu içe aktarma talimatıyla ver: Google Tag Manager'da Yönetici'ye, sonra Kapsayıcıyı İçe Aktar'a git, dosyayı seç, mevcut çalışma alanını seç ve BİRLEŞTİR'i (MERGE) seç. Sonra test için Önizleme, ardından Yayımla.

Python yok mu? Birleştirmeyi elle yap: detect tarifini olduğu gibi içe aktar, sonra send şablonunu aç, her `__TOKEN__` yer tutucusunu değiştir, tetikleyicisinin `arg1` değerini aracın olay adı yap ve aynı çalışma alanına BİRLEŞTİR ile içe aktar.

## İçe aktardıktan sonra

1. GTM'de **Önizle**, bir test kaydı gönder ve özel olayın tetiklendiğini, dönüşüm etiketinin de onunla tetiklendiğini doğrula. Çerez bandı reddedildi varsayılanıyla başlıyorsa testten önce bantta kabul et.
2. Çalışma alanını **Yayımla**. Yayımlanmamış bir çalışma alanındaki etiketler hiçbir şey kaydetmez.
3. Kapsayıcıda zaten bir Conversion Linker etiketi varsa tarifin eklediği yinelenen etiketi sil.
4. Aynı algılayıcılar, bu skill'in uyarladığı ConversionKit araç setinde farklı adlarla da bulunur. Yalnız tek bir kaynaktan kur; ikisini birden çalıştıran bir site dönüşümleri iki kez sayabilir.

## Onay ve gizlilik

`send/` içindeki her etiket, GTM'nin **Ek onay kontrolleri** (Additional consent checks) ayarı "Etiketin tetiklenmesi için ek onay gerekir" olarak gelir (JSON'da `consentStatus: NEEDED`):

| Etiket | Gereken onay türleri |
|---|---|
| Google Ads Conversion | `ad_storage` |
| Conversion Linker | `ad_storage` |
| GA4 Event | `analytics_storage` |
| Meta, TikTok, LinkedIn, Microsoft temel etiketleri ve dönüşüm etiketleri | `ad_storage` |

Google Ads dönüşüm etiketi `ad_user_data` veya `ad_personalization` istemez, çünkü bir dönüşümü ölçmek reklam kişiselleştirmesi değildir; reklam çerezlerini kabul edip kişiselleştirilmiş reklamı reddeden bir ziyaretçi yine sayılmalıdır ve Google'ın etiketi bu iki tür için kendi kontrollerini uygular.

Algılama dinleyicilerinin kendisi `NOT_SET` kalır: yalnız bir dataLayer olayı gönderirler ve çerez yazmazlar.

**Onay kurulumu varken ve yokken ne olur.** Bu kontroller, bir onay yönetim platformunun (CMP) Google Consent Mode üzerinden, normalde Consent Initialization tetikleyicisindeki bir etiketle ayarladığı onay durumunu okur. Google'ın onay API'si kimsenin ayarlamadığı bir onay türünü verilmiş (granted) sayar; güncel gtm.js de aynı davranır (orijinal pakete göre Ekim 2026'da kontrol edildi). Yani hiç onay kurulumu olmayan bir sitede bu etiketler tetiklenir; bir bandın reddedildi varsayılanı ayarladığı yerde ise ziyaretçi kabul edene kadar bekletilir. Bekletilen bir etiket onaydan önce olmuş bir dönüşümü sonradan tekrar oynatmaz.

**Türkiye için:** hiç onay kurulumu olmayan bir sitede bu tariflerin etiketleri onaysız tetiklenir. Reklam çerezleri ve piksellerinin önceden açık rıza istediği temkinli varsayımla, tarifi içe aktarmadan önce çerez bandını ve Consent Mode varsayılanlarını kur (`pazarlama:analitik` → `references/gtm-kurulumu.md`, "Onay yönetimi"; yasal çerçeve `pazarlama:pazarlama-mevzuati` → `references/kvkk.md`, hukuki tavsiye değildir). Gereken onay türlerini asla kaldırıp etiketi zorla tetikleme.

Temel pikseller Tüm Sayfalar'da tetiklenir. Ziyaretçi sayfa yüklendikten sonra onay verirse temel piksel kendiliğinden yeniden denemez. Temel etiketlere CMP'nin onay güncelleme dataLayer olayı (ör. `cookie_consent_update`) üzerinde ikinci bir tetikleyici ekle ki onay gelir gelmez yüklensinler.

**Değiştirmek için:** GTM'de etiketi aç, sonra Gelişmiş Ayarlar, sonra Onay Ayarları'na git ve "Ek onay gerekmez" seç veya listelenen türleri düzenle. İçe aktarmadan önce değiştirmek için JSON'da etiketin `consentSettings` alanını düzenle: `{"consentStatus": "NOT_NEEDED"}` ya da `consentType` listesi `{"type": "TEMPLATE", "value": "<onay türü>"}` öğelerinden oluşan `NEEDED`. Google'ın kendi etiketlerinde (Google Ads, Conversion Linker, GA4) yerleşik onay kontrolleri de vardır; Consent Mode'u gelişmiş modda (onaydan önce çerezsiz sinyaller) çalıştıran bir site bu üçünü "Ek onay gerekmez" yapıp işi Consent Mode'a bırakabilir. Gelişmiş modu Türkiye'de seçmeden önce `pazarlama:analitik` içindeki Consent Mode bölümüne bak.

## Tarayıcı tarafı tariflerin yapamadıkları

Bu tarifler dönüşümleri ziyaretçinin tarayıcısından tetikler. Reklam engelleyiciler (kullanıcıların azımsanmayacak bir kısmı), Safari'nin çerez sınırları ve onay retleri gerçek dönüşümlerin bir kısmını sessizce düşürür; iframe'e yerleştirilmiş araçların ve çok platforma gönderimin de yapısal sınırları vardır. E-ticarette satın alma için bu tarifler uygun değildir: satın almayı ödeme kuruluşunun onayından say (`../../references/donusum-anlari.md`, 4. bölüm). Tarayıcı tarafının sunucu tarafı seçeneklerle dürüst karşılaştırması için `../../references/sunucu-tarafi.md` dosyasını oku.

---

*Bu skill'deki algılama kodları ve GTM tarifleri, açık kaynak [ConversionKit conversion-tracking araç setinden](https://github.com/ConversionKit/conversion-tracking) (MIT, İngilizce) uyarlanmıştır; araç setinin bakımını, orijinal deponun Doğrulanmış İş Ortağı (Verified Partner) olan Converly'nin ◆ arkasındaki ekip yapar. O ekip bunları aynı MIT lisansıyla, tarafsız adlandırmayla orijinal pakete katkı olarak vermiştir.*
