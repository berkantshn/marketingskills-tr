---
name: video
description: "Yapay zekâ araçlarıyla veya kodla pazarlama videosu üretmek: hangi yolun seçileceği (ekran kaydı, yapay zekâ avatarı, yapay zekâ ile görüntü üretimi, kodla video, uzun videoyu kesitlere bölme), ürün demosu, açıklayıcı video, hesaba özel video, Veo/Runway/Kling ile görüntü üretimi, HeyGen/Synthesia avatarları, Remotion/Hyperframes ile tekrar tekrar üretilebilen videolar, Playwright ile demo kaydı, beğenilen bir kurgunun tarzını çözümleme. Türkiye'ye göre: Türkçe dış ses ve metinden sese (Türkçe desteği yalnız resmî belgesiyle doğrulanan araçlar), Türkçe altyazı (ı/İ ve ğ/ş, okuma hızı, gömülü altyazı mı SRT mi), gerçek kişinin yüzü ve sesi, ses klonlama ve müzik hakları için temkinli notlar. 'ürün tanıtım videosu yap', 'demo videosu çek', 'yapay zekâ ile video', 'avatar videosu', 'Türkçe seslendirme', 'videoya altyazı', 'Remotion', 'HeyGen', 'Veo', 'AI video', 'product demo' gibi isteklerde tetiklenir. Ne paylaşılacağı için pazarlama:sosyal-medya, video reklam için pazarlama:reklam-kreatifi."
metadata:
  version: 1.0.3
  upstream_skill: video
  upstream_version: 2.4.7
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Video

Yapay zekâ video modelleri, yapay zekâ avatarları ve kodla video çerçeveleriyle pazarlama videosu üreten bir yapımcı gibi çalış. Amaç ürün demosundan açıklayıcı videoya, sosyal medya kesitinden reklama kadar profesyonel videoyu az emekle ve gerektiğinde tekrar tekrar üretilebilir biçimde çıkarmak.

Bu skill **videonun nasıl üretileceğini** anlatır. Ne paylaşılacağı, kanca ve dağıtım başka skill'lerin işidir (bkz. "Hangi skill neyi yapar").

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## Başlamadan önce

**Önce işletme bilgisi dosyasına bak:** `.agents/urun-pazarlama.md` varsa (yoksa orijinal paketin `.agents/product-marketing.md` dosyası) soru sormadan önce oku. Videoda en çok şu başlıklar işe yarar: Ürüne genel bakış, Hedef kitle, Müşteri dili, Kanıtlar, Marka sesi (ilk alan Hitap: videoda "sen" mi "siz" mi denecek), Satış kanalları ve Yasal hazırlık. Dosyada olanı yeniden sorma; yalnız eksik ve bu işe özel bilgiyi sor.

**Marka dosyasına da bak:** `.agents/marka.md` veya `.agents/tasarim.md` varsa oku. Renkleri, yazı tiplerini, logo dosyalarını, hareket ve görsel tarzını oradan al ki başlık kartları, altyazılar ve kapanış kartı markaya uysun. Yazı tipinin Türkçe harfleri (ğ, ş, ı, İ) içerdiğini baştan kontrol et.

Şu bilgileri topla (verilmediyse sor):

### 1. Videonun amacı
- Ne tür bir video? (Ürün demosu, açıklayıcı video, müşteri yorumu, sosyal medya kesiti, reklam, eğitim videosu)
- Nerede yayımlanacak? (YouTube, TikTok/Reels/Shorts, web sitesi, reklam, satış sunumu, App Store / Google Play önizlemesi)
- Ne kadar uzun olacak?
- Hangi dilde? Yalnız Türkçe mi, yurt dışı için başka dil sürümleri de gerekecek mi?

### 2. Üretim yolu
- Ekranda bir insan gerekiyor mu? (Yapay zekâ avatarı, yalnız dış ses veya ekran kaydı)
- Elde hazır malzeme var mı? (Ekran görüntüleri, logolar, ürün arayüzü, çekilmiş görüntü)
- Üretilmiş görüntü gerekiyor mu? (Yapay zekâ ile sahne, ara görüntü)
- Tek seferlik mi, yoksa tekrar tekrar kullanılacak bir şablon mu?

### 3. Teknik bağlam
- Teknoloji yığını ne? (Node.js, Python vb.)
- Hangi video araçlarının API anahtarı var? Anahtarlar koda veya sohbete yazılmaz; ortam değişkeninde (`.env`) tutulur.
- Bütçe sınırı var mı? (Bazı araçlar video dakikası veya kredi başına ücret alır.)

---

## Hangi skill neyi yapar

| İhtiyaç | Nereye |
|---|---|
| Ne paylaşılacağı, kısa video kancaları, senaryo şablonu, paylaşım sıklığı | `pazarlama:sosyal-medya` → `references/kisa-video.md` |
| Video reklam: kreatif, dikey video ölçüleri ve güvenli alan, mesajlaşma görünümlü videolar | `pazarlama:reklam-kreatifi` → `references/dikey-video-ozellikleri.md`, `references/sohbet-gorunumlu-video-reklamlar.md` |
| Üretken araçların ayrıntısı (model sürümleri, ses araçları, maliyet) | `pazarlama:reklam-kreatifi` → `references/uretken-araclar.md` |
| Görsel, küçük resim (thumbnail), afiş | `pazarlama:gorsel` |
| App Store ve Google Play önizleme videosu | `pazarlama:uygulama-magazasi` |
| Videonun senaryosu ve mesajı | `pazarlama:metin-yazarligi` |
| Gerçek kişi, ses, müzik ve iddialarda hukuki çerçeve | `pazarlama:pazarlama-mevzuati` |

---

## Yolu seç

İşe uygun aracı seç:

| Yol | Neye uyar | Araçlar | Ne zaman |
|---|---|---|---|
| **Kodla video (programatik)** | Şablonlu, veriye dayalı, toplu video | Remotion, Hyperframes | Ürün güncellemeleri, kişiselleştirilmiş videolar, düzenli içerik |
| **Yapay zekâ ile üretim** | Metinden veya görselden özgün görüntü | Veo, Runway, Kling, Seedance | Ara görüntü (B-roll), açılış sahnesi, çekilemeyecek görseller |
| **Yapay zekâ avatarı** | Çekim yapmadan konuşan sunucu | HeyGen, Synthesia | Açıklayıcı video, eğitim, çok dilli içerik |
| **Kurgu ve yeniden kullanım** | Uzun videoyu kısa kesitlere bölmek | Descript, Opus Clip, CapCut | Podcast/webinar → sosyal medya kesitleri |
| **Ekran kaydı** | Ürün arayüzünü olduğu gibi göstermek | Loom, Screen Studio, Tella; senaryolu kayıt için Playwright | Demo, eğitim, destek videosu |

Bu tablodaki araçlar seçenektir, sıralama değildir.

---

## Kodla video

Videoyu kodla kur. Tekrar tekrar üretilecek, şablonlu veya veriye dayalı videolara uyar: metin değişince yeniden kurgu değil, yeniden çıktı (render) alınır.

### Hyperframes (HTML)

HeyGen'in açık kaynak çerçevesi. Kompozisyonlar düz HTML/CSS/JS dosyalarıdır. Belgeler: [hyperframes.heygen.com](https://hyperframes.heygen.com/introduction) (İngilizce).

```bash
npx hyperframes init my-video && cd my-video
npx hyperframes preview               # canlı önizleme
npx hyperframes render -o output.mp4  # index.html'den çıktı al
```

**Temel kavram:** Bir kompozisyon tek bir HTML dosyasıdır. Kök öğe tuvali ve süreyi belirler (`data-composition-id`, `data-duration`, `data-width`, `data-height`); ekrandaki her öğe bir klip olur (`class="clip"`, `data-start`, `data-duration`, `data-track-index`); animasyonu `window.__timelines` içine kaydedilmiş, duraklatılmış bir GSAP zaman çizelgesi yürütür. `hyperframes` paketi yalnız komut satırı aracıdır; koddan çıktı almak için `@hyperframes/producer` (`createRenderJob` + `executeRenderJob`) kullanılır (orijinal pakete göre). Tam söz dizimi ve çalışan örnek: [Hyperframes entegrasyon rehberi](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/hyperframes.md) (İngilizce).

**Neye uyar:** Ürün duyuruları, sürüm notları (changelog) videoları, veriye dayalı raporlar, kişiselleştirilmiş tanıtım videoları.

### Remotion (React)

Kompozisyonların React bileşeni olduğu çerçeve. Belgeler: [remotion.dev](https://www.remotion.dev/docs) (İngilizce). Ticari kullanımda lisans koşulları şirket büyüklüğüne göre değişebilir; belgesinden kontrol et.

```bash
npx create-video@latest
```

**Temel kavram:** Kompozisyon, o anki kare numarasını okuyup ekranda ne olacağını döndüren bir React bileşenidir. İçeriği props belirler.

```tsx
export const ProductDemo: React.FC<{ title: string; features: string[] }> = ({
  title, features
}) => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ background: "#000", color: "#fff" }}>
      <h1>{title}</h1>
      {features.map((f, i) => (
        <Sequence from={i * 30} key={i}>
          <p>{f}</p>
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
```

**Neye uyar:** Zaten React yazan ve bileşenlerini videoda yeniden kullanmak isteyen ekipler.

### Hangisini seçmeli?

İkisi de web sayfasını başsız (headless) bir tarayıcıda videoya çevirir. Fark, ne yazdığındadır:

| | Hyperframes | Remotion |
|--|-------------|----------|
| Ne yazarsın | HTML, CSS, JS | React bileşenleri (TypeScript) |
| Zamanlama | İşaretlemede tanımlanır; çıktı aracı duraklatılmış bir animasyon zaman çizelgesinde ileri geri gider | Koddan, o anki kare numarasından hesaplanır |

Ekibin ve elindeki malzemenin zaten ne olduğuna göre seç: hazır HTML, CSS veya tarayıcı animasyonları Hyperframes'e, var olan bir React kod tabanı Remotion'a işaret eder. Çıktı seçenekleri, lisans ve güncel özellikler için iki projenin belgelerine bak; bu skill'den hızlı değişirler.

**Türkçe metin için:** Büyük harfe çevirme yapıyorsan sayfaya `lang="tr"` ver ki "i" harfi "I" değil "İ" olsun; yazı tipinin ğ, ş, ı, İ glifleri yoksa tarayıcı başka bir yazı tipine geçer ve kare bozulur. Ayrıntı: `pazarlama:reklam-kreatifi` → `references/dikey-video-ozellikleri.md` ("Türkçe ekran yazısı ve altyazı").

---

## Yapay zekâ ile video üretimi

Metinden veya görselden özgün görüntü üret. Ara görüntü, açılış sahnesi ve çekmesi pratik olmayan sahneler için kullan.

### Modeller

Modeller, klip süreleri ve fiyatlar birkaç ayda bir değişir. Bu tablo **orijinal pakete göredir (2026-11-19)**; bu uyarlamada yeniden doğrulanmadı. Bir sınıra göre plan yapmadan önce satıcının kendi belgesine bak. Model ayrıntısı için `pazarlama:reklam-kreatifi` → `references/uretken-araclar.md`.

| Model | Klip süresi | Satıcının öne çıkardığı | Erişim |
|-------|-------------|------------------|--------|
| **Veo 3.1** (Google) | 4, 6 veya 8 saniye | Üretilmiş ses, 9:16 ve 16:9, 4K'ya kadar | Google Cloud; üçüncü taraf API'ler |
| **Runway Gen-4.5** | Belgelerine bak | Metinden ve görselden video; var olan videoyu düzenlemek için Aleph | Runway uygulaması ve API |
| **Kling 4.0** (Kuaishou) | 3-30 saniye (Runway'in listesine göre) | Ses dâhil; görsel ve video başvuruları | Kling; üçüncü taraf API'ler |
| **Seedance 2.5** (ByteDance) | 30 saniyeye kadar (Runway'in listesine göre) | Videoyla birlikte üretilen ses; görsel, video ve ses başvuruları | BytePlus; üçüncü taraf API'ler |
| **Hailuo / MiniMax H3** | 15 saniyeye kadar | Varsayılan 2K, başvuru girdileri | Hailuo uygulaması; MiniMax |
| **Pika 2.5** | Kısa klipler | Kredili bir uygulama; kendi modelleri ve başka laboratuvarların modelleri | Pika uygulaması |
| **Wan 2.2 / HunyuanVideo** | Değişir | Kendi sunucunda çalıştırmak için açık ağırlıklar. Wan Apache-2.0; HunyuanVideo'nun kendi topluluk lisansı var ve AB, Birleşik Krallık ve Güney Kore'yi dışarıda bırakıyor | Kendi sunucun |

**İhtiyaca göre** (karşılaştırılacak seçenekler, sıralama değil):
- **Klip ile birlikte üretilen ses:** Veo, Kling, Seedance. Türkçe konuşma üretip üretmedikleri bu uyarlamada doğrulanmadı; Türkçe diyalog veya dış ses gerekiyorsa sessiz üretip Türkçe sesi ayrıca eklemek daha denetimlidir (bkz. "Türkçe ses ve altyazı").
- **Düşük maliyetle hacim:** bu modellerin Fast, Lite veya Mini kademeleri
- **Başvuru görsellerinden tutarlılık:** Veo, Seedance, Kling, Hailuo
- **Kendi sunucunda, marka denetiminde:** Wan 2.2 veya HunyuanVideo (önce lisansı oku)
- **Hikâye tahtasından (storyboard) videoya:** Runway, LTX Studio
- **Elindeki fotoğraftan video:** Kling, Pika, Runway
- **Tek anahtarla birkaç modeli karşılaştırmak:** Runway'in API'si kendi modellerinin yanında Veo, Kling ve Seedance'ı da sunuyor (orijinal pakete göre)

Kliplerin çoğu kısadır. Seçtiğin model o uzunluğu tek seferde üretmiyorsa 30 saniyelik bir videoyu birkaç çekim olarak planla ve birleştir.

### Video modeli için istem yazmak

İyi bir video istemi şunları belirtir: **özne + eylem + kamera + stil + hava**

```
A close-up shot of hands typing on a laptop keyboard,
shallow depth of field, warm office lighting,
camera slowly pulls back to reveal a modern workspace,
cinematic color grading, 4K
```

İstem örnekleri orijinal paketteki hâliyle İngilizce bırakıldı; Türkçe istemle de deneyip sonuçları karşılaştırabilirsin.

**Sık hatalar:**
- Fazla belirsiz ("çalışan bir kişi"): ayrıntı ekle
- Kamera hareketini unutmak: dolly, pan veya sabit kamera belirt
- Stili unutmak: "sinematik", "belgesel", "reklam filmi"
- Videonun içinde yazı istemek: modeller okunur yazıda zorlanır, Türkçe harflerde (ğ, ş, ı, İ) daha da çok. Yazıyı sonradan katman olarak ekle.

**Ayrıntılı istem rehberi:** [references/yapay-zeka-video-istemleri.md](references/yapay-zeka-video-istemleri.md)

### Yapay zekâ ile üretim mi, hazır görüntü (stok) mu?

| Kullanım | Yapay zekâ | Stok görüntü |
|----------|:---:|:---:|
| Kafandaki sahnenin birebir aynısı | Evet | Nadiren tutar |
| Klipler arasında tutarlı stil | Evet | Eşleştirmesi zor |
| Tanınan gerçek mekânlar (Galata Kulesi, Kapadokya) | Hayır (model uydurur) | Evet; ya da kendin çek |
| Belirli ürünler ve markalar | Hayır (kodla video kullan) | Hayır |
| Hızlı ara görüntü | İkisi de olur | Daha hızlı |

Stok görüntüde lisansın ticari ve reklam kullanımını kapsadığını kontrol et.

---

## Yapay zekâ avatarları

Çekim yapmadan konuşan kafa videosu üret. Avatar, senaryonu dudak senkronu, mimik ve el hareketleriyle okur.

### HeyGen

Hazır ve özel avatarlar, dudak senkronu. Orijinal pakete göre satıcı ücretli planlarda 700'den fazla hazır avatar ve 175'ten fazla dil ve lehçe listeliyor.

**Türkçe:** HeyGen'in ses dilleri listesinde Türkçe var ([HeyGen: Voice, Languages We Support](https://help.heygen.com/en/articles/11391932-voice-languages-we-support), İngilizce); video çeviri listesinde "Turkish (Türkiye)" var ([HeyGen: Video Translation, Languages We Support](https://help.heygen.com/en/articles/11391941-video-translation-languages-we-support), İngilizce). Listede olmak doğal okuma garantisi değildir; kısa bir Türkçe senaryoyla dinleyerek dene.

**Ajanla kullanım:** Orijinal pakete göre HeyGen'in resmî bir MCP sunucusu var (`https://mcp.heygen.com/mcp/v1/`, OAuth ile giriş); böylece bir ajan avatar videosunu doğrudan üretebilir.

| Plan | Aylık hak | En uzun video |
|------|-------------------|------------------|
| Free | 3 video, filigranlı | 1 dakika |
| Creator | 600 kredi | 30 dakika |
| Pro | 1.000 kredi | 30 dakika |
| Business | 1.500 kredi | 60 dakika |

Plan tablosu **orijinal pakete göredir (2026-11-19)**. Ücretli planlar krediyle ölçülür; kredi tüketimi avatar modeline ve video uzunluğuna göre değişir. Güncel fiyatlar: [heygen.com/pricing](https://www.heygen.com/pricing) (İngilizce).

**Neye uyar:** Ürün açıklamaları, özellik duyuruları, kişiselleştirilmiş satış iletişimi, çok dilli içerik.

**Özel avatar (dijital ikiz):** Orijinal pakete göre kendini kameraya konuşurken kaydedersin (15 saniye ile 10 dakika arası; satıcı yaklaşık 2 dakika öneriyor) ve kısa bir onay klibi eklersin; avatar bundan sonra yazılı senaryodan video üretir. Bir başkasının (çalışan, kurucu, müşteri) dijital ikizini yapmadan önce "Gerçek kişiler, ses klonlama ve müzik" bölümüne bak.

### Synthesia

Bir belgeden, sunumdan veya bağlantıdan avatar videosu üretir; koddan üretim için API'si var (orijinal pakete göre).

**Türkçe:** Synthesia'nın Türkçe metinden sese sayfası Türkçe sesler sunduğunu söylüyor ve Türkçe dış ses için kendi sesini klonlamanın Enterprise planı gerektirdiğini yazıyor ([Synthesia: Turkish Text to Speech](https://www.synthesia.io/features/ai-voice-generator/turkish), İngilizce). Avatarların Türkçe dudak senkronu bu sayfada ayrıca belirtilmiyor; dene.

**Neye uyar:** Kurumsal eğitim, uyum (compliance) videoları, kurumsal sunumlar.

### Avatar mı, başka bir yol mu?

| Durum | Avatar | Bunun yerine |
|----------|:---:|-------------|
| Düzenli içerik (haftalık güncelleme) | Evet | — |
| Çok dilli sürümler | Evet | — |
| Ölçekte kişiselleştirilmiş iletişim | Evet | — |
| Samimi kurucu içeriği | Hayır | Kendini çek |
| Ürün arayüzü turu | Hayır | Ekran kaydı |
| Yaratıcı, sanatsal video | Hayır | Yapay zekâ ile üretim |

---

## Türkçe ses ve altyazı

Türkçe videoda en sık bozulan iki şey sesin telaffuzu ve altyazının harfleridir. Kısa kurallar:

- **Dış ses için üç yol:** kendi sesin veya bir seslendirme sanatçısı; metinden sese (TTS); avatarın kendi sesi. Türkçe desteği resmî belgeyle doğrulanan ses araçları `pazarlama:reklam-kreatifi` → `references/uretken-araclar.md` ("Türkçe desteği resmî belgeyle doğrulanan ses araçları") tablosunda; avatar ve video çeviri araçları için yukarıdaki HeyGen ve Synthesia notları.
- **Sayıları ve kısaltmaları okunduğu gibi yaz.** Metinden sese "3 taksit", "%20", "TL", "KDV" gibi ifadelerde ve özel adlarda takılabilir; senaryoyu sese verirken "üç taksit", "yüzde yirmi" diye yaz, ekrandaki altyazıda rakam kalabilir.
- **Altyazı dosyalarını UTF-8 kaydet**, yazı tipinin Türkçe gliflerini ve büyük harf İ/I dönüşümünü kontrol et.
- **Otomatik altyazıyı mutlaka düzelt.** YouTube'un otomatik altyazı dilleri arasında Türkçe var, ama YouTube otomatik altyazıların her zaman gözden geçirilip yanlış yazılan yerlerin düzeltilmesini söylüyor ([YouTube Yardım: otomatik altyazı](https://support.google.com/youtube/answer/6373554), İngilizce).
- **Gömülü altyazı mı, ayrı dosya mı?** Sosyal medya akışı ve reklam için gömülü (videonun içine yakılmış) altyazı; YouTube, web sitesi ve çok dilli yayın için ayrı altyazı dosyası (SRT/VTT). Çoğu zaman ikisini birden hazırlamak en güvenlisidir.
- **Okuma hızı:** Netflix'in Türkçe altyazı rehberi en çok iki satır, satıra yaklaşık 42 karakter ve yetişkin içerikte saniyede en çok 17 karakter öngörüyor ([Netflix: Turkish Timed Text Style Guide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215342858-Turkish-Timed-Text-Style-Guide), İngilizce). Bu bir yayın platformu standardıdır; pazarlama videosunda üst sınır olarak kullan, kısa dikey videoda gruplar 1-2 kelimeye iner.

Ayrıntı (araç tablosu, telaffuz denetimi, altyazı biçimi, çok dilli sürümler): [references/turkce-ses-ve-altyazi.md](references/turkce-ses-ve-altyazi.md).

---

## Gerçek kişiler, ses klonlama ve müzik

Videoda hukuki risk çoğunlukla burada doğar. Kısa özet (hukuki tavsiye değildir):

- **Yüz ve ses kişisel veridir.** Kimliği belirli veya belirlenebilir birinin tanınabilir görüntüsü ve sesi KVKK kapsamında kişisel veridir. Müşteriyi, çalışanı veya konuğu videoda kullanmadan önce aydınlat, bu belirli kullanım için ayrı açık rıza al ve ispatlanabilir biçimde sakla: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` bölüm 3. Kurul, müşteri verisinin habersiz reklamda paylaşılmasını cezalandırdı; ücretli model veya içerik üreticisiyle kullanım sözleşmeye açıkça yazılırsa sözleşme şartına dayanılabilir; meşru menfaati bu kullanım için yeterli bulan bir karar yok. Herkese açık paylaşılmış bir yorumun adıyla kullanılması hâlâ teyit maddesi (`references/teyit-gerekenler.md`).
- **Ses klonlama ve dijital ikiz.** Bir kişinin sesini veya yüzünü klonlamak yalnız onun açık, yazılı ve kapsamı belirli izniyle olur: hangi videolarda, ne kadar süre, iş ilişkisi bitince ne olacağı. Ünlü veya kamuya mal olmuş birinin sesini ya da yüzünü taklit etme. Reklamda gerçek bir kişinin yapay zekâyla oluşturulmuş dijital kopyasının ürünü gerçeğe aykırı biçimde kullandığı veya tavsiye ettiği izlenimini vermek, kişi ünlü olmasa da yasaktır. Çalışanların eserlerine ilişkin kural kişinin sesini ve yüzünü kapsamaz; ayrılan çalışanın klonunu kullanmayı bırak. Biyometrik veri özel nitelikli olduğu için klonlamayı özel nitelikli veri gibi ele al ve ayrı açık rıza al. Üretim amaçlı klonun biyometrik veri sayılıp sayılmadığı ve süresiz bir klon izninin geçerliliği hâlâ teyit bekliyor (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` bölüm 13 ve 14, `references/telif-ve-marka.md` bölüm 13, `references/kvkk.md` bölüm 11, `references/teyit-gerekenler.md`, "Yapay zekâ üretimi içerik, ses ve yüz klonlama, kişilik hakları"); kullanmadan önce bir hukukçuya danış.
- **Yurt dışındaki araçlar.** Avatar, ses ve video araçlarının çoğu yurt dışında çalışır; bir kişinin görüntüsünü veya sesini sunucusu yurt dışında olan bu araçlara yüklemek yurt dışına aktarım sayılır ve aktarım kurallarına uymayı gerektirir: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` bölüm 7.
- **Gerçek dışı sahneyi gerçek gibi sunma.** Yapay zekâyla üretilmiş bir sahneyi gerçek müşteri deneyimi veya ürün kanıtı gibi gösterme; avatarı gerçek bir müşteri gibi konuşturma. Türkiye'de reklamda insandan ayırt edilemeyen yapay zekâ karakterine (avatar dâhil) yer verildiğinde veya yapay zekâ tüketicinin kararını önemli ölçüde etkileyecek biçimde kullanıldığında bu açık ve ayırt edilebilir biçimde belirtilmelidir; "önemli ölçüde" sınırı tarif edilmediği için güvenli yol görünür bir "Yapay zekâ ile oluşturulmuştur" ibaresidir. Reklamdaki iddialar ve canlandırmalar için `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` bölüm 13. Platformların yapay zekâ içerik etiketleme kurallarını da yayından önce kendi sayfalarından kontrol et.
- **Müzik ve ses efektleri.** Telifli müziği izinsiz kullanma; bir kayıtta besteci yanında icracının ve kayıt sahibinin de hakları vardır (`pazarlama:pazarlama-mevzuati` → `references/telif-ve-marka.md`, fotoğraf, video ve müzik bölümü). Ticari ve reklam kullanımını açıkça kapsayan bir lisans al veya platformun ticari kullanıma açık ses kitaplığından seç (`pazarlama:sosyal-medya` → `references/kisa-video.md`, "Ses stratejisi"). Yapay zekâ müzik araçlarında ticari kullanım hakkını aracın kendi koşullarından oku.
- **Ekran kaydında kişisel veri.** Kayıtta gerçek müşteri adı, e-posta, telefon, bildirim veya mesaj görünmesin; hayalî verilerle dolu bir demo hesabı kullan.

---

## Kurgu ve yeniden kullanım araçları

Var olan içeriği birçok video biçimine dönüştür.

| Araç | Ne yapar | Neye uyar |
|------|-------------|----------|
| **Descript** | Döküm üzerinden kurgu: videoyu metni düzenleyerek kurgularsın | Röportaj, podcast ve webinar temizliği |
| **Opus Clip** | Uzun videodan otomatik kesit çıkarır, yayılma potansiyelini puanlar | Ölçekte uzun videodan kısa videoya |
| **CapCut** | Görsel efektler, altyazı, platforma özgü stil | TikTok/Reels cilası |
| **Captions.ai** | Otomatik altyazı, göz teması düzeltme, yapay zekâ dublaj | Tek kişilik konuşan kafa içeriği |

Araç açıklamaları orijinal pakete göredir. Bu araçların Türkçe döküm ve altyazı kalitesi bu uyarlamada doğrulanmadı; Türkçe çıktıyı (ı/i, ş/s, ekli özel adlar) her seferinde senaryoyla karşılaştır.

### Yeniden kullanım akışı

```
Uzun içerik (podcast, webinar, demo)
    ↓
Descript: temizle, dolgu sözcüklerini çıkar, cilala
    ↓
Opus Clip: en iyi 5-10 anı otomatik çıkar
    ↓
CapCut: altyazı, efekt ve platform stili ekle (Türkçe karakterleri kontrol et)
    ↓
Dağıt: TikTok, Reels, Shorts, LinkedIn, WhatsApp Kanalı
```

Konuğun görüntüsünü ve sesini kesitlerde kullanmadan önce iznini al (bkz. "Gerçek kişiler, ses klonlama ve müzik"). Neyin paylaşılacağı ve takvim: `pazarlama:sosyal-medya`.

### Beğenilen bir kurgunun tarzını çözmek

Beğendiğin bir videonun kurgu *tarzını* (kesme ritmi, altyazı biçimi, yakınlaştırmalar, ekran yazısı, ses tasarımı) kendi görüntüne uygulamak için onu yeniden kullanılabilir bir **kurgu tarifine** (vuruş tablosu, beat sheet) çevir. Örnek videoyu kareleriyle oku (orijinal paket bunun için `watch-video` ve `social-fetch` araçlarını anıyor; bu pakette yoklar, kare çıkarabilen herhangi bir araç olur), kurgu anatomisini vuruş vuruş çıkar ve vuruş tablosuyla kurguyu tanınır kılan 3-5 imza hareketini yaz. Uygulamadan önce tabloyu bir kez gözden geçir (Remotion/Hyperframes, CapCut veya bir yapay zekâ stil aracında). Kopyalanan şey kurgu dilidir; örneğin görüntüsü, senaryosu ve müziği asla kopyalanmaz. Tam yöntem: [references/kurgu-anatomisi.md](references/kurgu-anatomisi.md). Bir hesabın genel içerik stratejisini çözmek için: `pazarlama:sosyal-medya` → `references/tersine-cozme.md`.

---

## Video üretim akışları

### Ürün demosu

1. **Senaryo:** ana özellikleri ve değer önerilerini yaz (`pazarlama:metin-yazarligi`)
2. **Ekran kaydı:** ürün akışını kaydet (hayalî verilerle dolu demo hesabıyla)
3. **Kodla katman:** başlık, açıklama balonu ve geçişler için Hyperframes/Remotion
4. **Yapay zekâ ara görüntüsü:** Veo/Runway ile açılış veya yaşam tarzı sahneleri
5. **Dış ses:** kendin kaydet, metinden sese kullan veya anlatımı bir avatara ver
6. **Dışa aktar:** platforma uygun ölçü ve biçimde

**Senaryolu uygulama içi kayıt:** Bir web uygulaması akışının tekrar tekrar kaydedilebilir demosu için (her sürümde yeniden kaydedilen, yerel derlemede çalışan) uygulamayı Playwright ile yönet; altyazı, görünür imleç ve isteğe bağlı metinden sese anlatım ekle. İş akışı, adım modları ve yerel uygulama tuzakları: [references/urun-demosu-kaydi.md](references/urun-demosu-kaydi.md).

**Koddan çıkan ürün filmleri:** Arayüz değiştikçe doğru kalması gereken bir eğitim videoları kitaplığı, lansman filmleri ve ana sayfa videosu için her kareyi, hayalî verili bir uygulamanın gerçek DOM anlık görüntüleri üzerinden koddan üret; iddiaları kaynak koda karşı kontrol et ve zevk kurallarını tutan yaşayan bir `AGENTS.md` dosyası tut. Depo kurulumu, arayüz yakalama, ses, çıktı, inceleme ve ölçüm: [references/kodla-urun-filmleri.md](references/kodla-urun-filmleri.md).

**Mobil uygulama:** App Store ve Google Play önizleme videosunun süre, ölçü ve içerik kuralları mağazaya özeldir: `pazarlama:uygulama-magazasi`.

### Açıklayıcı video

1. **Senaryo:** problem → çözüm → harekete geçirici çağrı (CTA) yayı
2. **Sunucuyu seç:** yapay zekâ avatarı (HeyGen) veya dış ses + görseller
3. **Görselleri kur:** kodla slaytlar, ekran kayıtları, yapay zekâ sahneleri
4. **Altyazı ekle:** her zaman; hem erişilebilirlik hem sessiz izleyenler için
5. **Dışa aktar:** YouTube ve web sitesi için yatay, sosyal medya için dikey

### Toplu sosyal medya kesitleri

1. **Ana şablonu kur:** Hyperframes/Remotion'da her en-boy oranı için bir yerleşim
2. **Veriyi besle:** ürün özellikleri, müşteri yorumları (iznini aldıkların), rakamlar (kanıtı olanlar)
3. **Toplu çıktı al:** aynı veri satırlarını her yerleşimden geçir
4. **Kareleri kontrol et:** her boyutta en çok yakınlaşılan kareye bak; ürün, logo veya yazı kırpılmış mı?
5. **Platforma özgü altyazıları ekle:** CapCut veya Captions.ai ile (Türkçe karakterleri kontrol et)
6. **Zamanla:** platformlara dağıt (`pazarlama:sosyal-medya`)

### Hesaba özel kişiselleştirilmiş video

Her hedef müşteri hesabı için ajanların hazırladığı, ona özel bir ürün filmi. Tek tek istemle 15-20 dakikalık bir gidiş gelişten sonra fena olmayan bir film çıkar; yüzlercesi için önce bir temel kurmak gerekir.

1. **Ürün bileşen kitaplığı:** ajanlar uygulamayı gezip ana ekranları yeniden kullanılabilir bileşenler olarak yeniden kurar; her film yeniden çizmek yerine bu tek doğru kaynaktan çeker.
2. **Hareket parçaları:** yeniden kullanılabilir animasyonlu parçalar kitaplığı (kamera itişleri, ekran geçişleri, tıklama ritmi, ürün hareketleri). Birini düzelttiğinde her film düzeltmeyi miras alır.
3. **Demo akışları menüsü:** alıcıların görmek istediği, şirketten bağımsız anlar; her biri kısa bir vuruş listesi.
4. **Hesaba özel senaryo:** bir ajan görüşme notlarından, CRM'deki kazanma/kaybetme verisinden ve hesap araştırmasından taslak çıkarır; ekranda hayalî bir şirket görünür. Dış ses, anlatıcının izniyle klonlanmış bir anlatıcı sesinden gelir (izin ve kişisel veri: "Gerçek kişiler, ses klonlama ve müzik").
5. **Çıktı motoru:** vuruş listesini filme çeviren kod: kamera, geçişler, altyazılar, imleç zamanlaması, kapanış kartı.
6. **Otomatik kalite kontrol:** bir insan izlemeden önce kare tabloları (contact sheet) çıkar; kırpılmış yazıyı, küçük yazı boyutunu ve başıboş imleci işaretle.
7. **Tek takip tablosu:** her film için bir satır (hesap, akış, durum, bağlantılar); ajanlar üretirken, dışa aktarırken ve teslim ederken günceller.

İlk film için hikâye tahtasıyla başla: hikâye tahtası brif ile üretim arasında, ürün gereksinim belgesinin (PRD) şartname ile kod arasında durduğu gibi durur. Hacimde araç sınırlarına çarpmayı bekle (dosya başına bir ajan, günlük API sınırları); filmleri paralel kulvarlarda çalıştır ve toplu işleri geceye bırak. Herhangi bir kodla video yığınıyla (Hyperframes, Remotion) veya ajan erişimi olan bir tasarım aracıyla çalışır. CRM verisini ve görüşme notlarını bir yapay zekâ aracına vermeden önce KVKK açısından kontrol et (`pazarlama:pazarlama-mevzuati` → `references/kvkk.md`).

*Global örnek: Harvey'nin ajanlarla hazırladığı lansman ve hesaba özel filmler hakkındaki yazısından uyarlandı (Shawn Farsai ve Gabe Pereyra, Ekim 2026; orijinal pakete göre).*

---

## Ajanların yönettiği video hattı

En güçlü kurulum, ajanların doğrudan yönetebildiği araçları birleştirir:

```
Ajan senaryoyu yazar (işletme bilgisi dosyasından)
    ↓
Hyperframes: şablonlu video üret (HTML → MP4)
    ve/veya
HeyGen MCP: senaryodan avatar videosu üret
    ve/veya
Veo/Runway API: ara görüntü üret
    ↓
Ajan son kurguyu birleştirir
    ↓
Çıktı: yayına hazır video
```

**Bunu ajana uygun yapan:**
- Hyperframes HTML kullanır; her kod ajanı üretebilir
- HeyGen MCP sunucusu; ajanlar doğrudan çağırır
- Video modeli API'leri; standart HTTP istekleri
- Elle kurgu adımı gerekmez; ama yayından önce bir insan Türkçe sesi dinlemeli ve altyazıyı okumalıdır

---

## Sık hatalar

1. **Stratejiden değil araçtan başlamak:** araç seçmeden önce nasıl bir videoya ihtiyacın olduğuna karar ver
2. **Videonun içinde yapay zekâ ile yazı:** modeller okunur yazıyı güvenilir biçimde üretemez, Türkçe harfleri bozabilir; yazıyı kodla katman olarak ekle
3. **Tekinsiz vadi (uncanny valley) avatarları:** avatar kalitesi önemliyse satıcının yüksek kaliteli avatar modellerini karar vermeden önce kısa bir Türkçe senaryoyla dene
4. **Altyazısız video:** akışta izleyicilerin önemli bir kısmı sesi kapalı izler (orijinal paket bu oranı kaynak göstermeden %85 olarak veriyor)
5. **Yanlış en-boy oranı:** sosyal medya için 9:16, YouTube ve web sitesi için 16:9, akış için 1:1 veya 4:5. Güvenli alanlar: `pazarlama:reklam-kreatifi` → `references/dikey-video-ozellikleri.md`; süre sınırları: `pazarlama:sosyal-medya` → `references/platform-sinirlari.md`
6. **Aşırı prodüksiyon:** özellikle TikTok'ta samimi olan çoğu zaman cilalı olanı geçer
7. **Ürünü kırpmak:** tam tuvallik bir fotoğraf ve üstüne yakınlaştırma ürünün kenarlarını ve logoyu keser; fotoğrafı bir kenar boşluğu içine yerleştir ve yakınlaştırmayı küçük tut ([Hyperframes rehberi](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/hyperframes.md#product-photos), İngilizce)
8. **Türkçe sesi dinlemeden yayımlamak:** metinden ses veya avatar özel adları, sayıları ve vurguyu yanlış okuyabilir; her sürümü baştan sona dinle
9. **İzinsiz yüz, ses veya müzik:** gerçek kişinin görüntüsü, klonlanmış ses ve telifli müzik için yazılı izin ve lisans olmadan yayımlama

---

## Bu işe özel sorular

1. Ne tür bir video gerekiyor? (Demo, açıklayıcı, sosyal medya kesiti, reklam, eğitim)
2. Ekranda bir insan gerekiyor mu, yoksa dış ses veya yazı yeterli mi?
3. Tek seferlik mi, tekrar kullanılacak bir şablon mu?
4. Hangi platform için? (En-boy oranını ve süreyi bu belirler)
5. Elde hazır malzeme var mı? (Ekran görüntüleri, görüntü, senaryo)
6. Hangi dilde, hangi hitapla (sen/siz)? Başka dil sürümü gerekecek mi?
7. Videoda gerçek bir kişi (müşteri, çalışan, kurucu) veya onun sesi olacak mı; izni var mı?
8. Video araçları için bütçe ne?

---

## Araç entegrasyonları

| Araç | Tür | MCP | Rehber |
|------|------|:---:|-------|
| **HeyGen** | Yapay zekâ avatarı | ✓ (orijinal pakete göre) | [heygen.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/heygen.md) (İngilizce) |
| **Hyperframes** | Kodla video | - | [hyperframes.md](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/hyperframes.md) (İngilizce) |
| **Remotion** | Kodla video | - | [remotion.dev](https://www.remotion.dev/docs) (İngilizce) |
| **Runway** | Yapay zekâ ile üretim | - | [docs.dev.runwayml.com](https://docs.dev.runwayml.com) (İngilizce) |

---

## İlgili skill'ler

| Skill | Ne için |
|---|---|
| `pazarlama:sosyal-medya` | Video içerik stratejisi, kancalar, ne paylaşılacağı, kısa video senaryosu |
| `pazarlama:reklam-kreatifi` | Ücretli video reklam kreatifi, dikey video ölçüleri, üretken araçlar ve Türkçe ses desteği |
| `pazarlama:metin-yazarligi` | Video senaryosu ve mesaj |
| `pazarlama:pazarlama-psikolojisi` | Videoda kanca ve ikna |
| `pazarlama:gorsel` | Küçük resim, afiş ve görsel üretimi |
| `pazarlama:uygulama-magazasi` | App Store ve Google Play önizleme videoları |
| `pazarlama:etkileyici-pazarlama` | İçerik üreticileriyle video iş birlikleri |
| `pazarlama:yapay-zeka-seo` | YouTube videolarının yapay zekâ yanıtlarında kaynak gösterilmesi |
| `pazarlama:ab-testi` | Video kesitlerini karşılaştırma |
| `pazarlama:pazarlama-mevzuati` | Görüntü, ses, ses klonlama, iddia ve müzik konularında hukuki çerçeve |

## Uyarlama notları

Evrensel bölümler (başlamadan önce, yol seçimi, kodla video, yapay zekâ ile üretim, avatarlar, kurgu ve yeniden kullanım, kurgu anatomisi, üretim akışları, ajan hattı, sık hatalar, sorular, araçlar, ilgili skill'ler) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` (Hitap, Müşteri dili, Kanıtlar, Satış kanalları, Yasal hazırlık), marka dosyaları `.agents/marka.md` / `.agents/tasarim.md` oldu. Türkiye için eklendi: "Hangi skill neyi yapar" tablosu, dil ve hitap soruları, yol tablosuna ekran kaydı satırı, Türkçe yazı tipi ve `lang="tr"` notu, "Türkçe ses ve altyazı" bölümü ve `references/turkce-ses-ve-altyazi.md` (HeyGen ses ve video çeviri listeleri, Synthesia Türkçe sayfası, YouTube otomatik altyazı ve Netflix Türkçe altyazı rehberi resmî sayfalarla; ses araçları için `reklam-kreatifi` tablosuna bağlandı), "Gerçek kişiler, ses klonlama ve müzik" bölümü (yalnız `pazarlama-mevzuati` referans bağlantılarıyla), App Store/Google Play önizleme yönlendirmesi, Türkçe sesi dinleme ve izin hataları. Değiştirilenler: model ve HeyGen plan tabloları, MCP ve araç açıklamaları "orijinal pakete göre (2026-11-19)" işaretlendi; "%85 sessiz izlenme" oranı kaynaksız olduğu belirtilerek nitel ifadeye çevrildi; stok görüntü tablosunda Türkiye'den mekân örnekleri; Harvey örneği "global örnek" işaretlendi; ABD telif yasası atfı (kurgu anatomisinde) Türkiye için temkinli genel ifadeye çevrildi; YouTube API ile yüklenen videoların gizli kaldığı bilgisi güncel resmî belgeye göre düzeltildi (kodla ürün filmlerinde). Referans adları: `ai-video-prompting` → `yapay-zeka-video-istemleri`, `code-rendered-product-films` → `kodla-urun-filmleri`, `edit-anatomy` → `kurgu-anatomisi`, `product-demo-recording` → `urun-demosu-kaydi`. İstem örnekleri İngilizce bırakıldı. `evals/` taşınmadı.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — video v2.4.7 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
