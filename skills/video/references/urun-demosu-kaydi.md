# Ürün Demosu Kaydı

Orijinal pakette @klepfish'in katkısından (PR #345) uyarlandı.

Bir web uygulaması özelliğinin (kayıt, ilk kullanım, bir ayarlar akışı, bir panel etkileşimi) senaryolu, tekrarlanabilir demosunu, uygulamayı başsız (headless) Chromium'da Playwright ile yöneterek kaydetmek. Çıktı; başlık kartı, sahne altyazıları, görünür imleç ve isteğe bağlı metinden sese anlatım içeren bir MP4'tür.

## Bu biçim ne zaman?

| Durum | Biçim |
|-----------|--------|
| Her sürümde yeniden kaydedeceğin özellik akışı | **Senaryolu uygulama içi kayıt** (bu rehber) |
| Kişiliğin önemli olduğu anlatımlı tur | Canlı ekran kaydı (Loom, Screen Studio, Tella) |
| Hareketli tasarımlı ana sayfa veya lansman videosu | Ekran yakalamaları üzerine kodla video (Hyperframes/Remotion) |
| Arayüz kaçışlı konuşan kafa açıklaması | Yapay zekâ avatarı + ekran kaydı |
| Tek bir müşteri adayına özel satış demosu | Canlı kayıt veya etkileşimli bir demo aracı |

Senaryolu kayıt şu durumlarda kendini öder:
- Arayüz sık değişiyor ve videoyu dakikalar içinde yeniden üretmen gerekiyor
- Piksel piksel aynı kayıtlar istiyorsun (aynı veri, aynı tempo, fare titremesi yok)
- Demo lansmandan önce yerel veya test (staging) derlemesinde çalışmalı
- Birkaç akışın aynı markalı görünüme ihtiyacı var

İnsanın on dakikada kaydedeceği tek seferlik bir video için atla.

## Başvuru uygulaması

Katkıcının çalışan betikleri (bir kayıt şablonu ve bir anlatıcı) orijinal deponun geçmişinde sabit bir commit'te duruyor (İngilizce):

https://github.com/coreyhaines31/marketingskills/tree/37cb655f4017ccec2680f9fa5f3c13e6eed36a7d/skills/feature-demo/scripts

Node 18+, Playwright ve ffmpeg gerektirir. Kopyalayıp uyarlayacağın bir başvuru uygulaması olarak gör. Aşağıdaki iş akışı onlar olmadan da yeniden kurabileceğin biçimde yazıldı.

## Kayıttan önce

Topla:
1. **Kitle ve ürün:** müşteri adayları, mevcut müşteriler, geliştiriciler veya iç test ekibi. Bu, altyazı tonunu (adaylar için az jargon, geliştiriciler için uygulama ayrıntısı) ve tempoyu belirler.
2. **Giriş adresi ve sahne listesi:** her sahne için bir satır. Sahne listesi aynı zamanda altyazı metnidir; her satırı ekranda görmek istediğin altyazı olarak yaz.
3. **Oturum durumu:** demo giriş yapılmış olarak mı başlıyor? Hayalî verili bir kullanıcı ve programatik giriş ya da enjekte edilmiş çerezler planla.
4. **Anlatım:** varsayılan olarak sessiz ve altyazılı. Dış sesi yalnız istenirse ekle.
5. **Marka:** uygulama adı, sahte adres çubuğu için demo alan adı, başlık kartı arka plan ve vurgu renkleri, isteğe bağlı SVG logo. İşletme bilgisi dosyası varsa (`.agents/urun-pazarlama.md`) bunları oradan al.
6. **Dil ve hitap:** arayüz ve altyazılar Türkçe mi? Altyazılarda "sen" mi "siz" mi (Marka sesi → Hitap)? Arayüz dili ile altyazı dili aynı olsun.

## Kayıt iş akışı

### 1. Uygulamayı yerelde ayağa kaldır

Uygulamayı sabit bir adreste çalıştır (ör. `http://127.0.0.1:8000`). Kaydedici yalnız HTTP ve başsız Chromium'da çizilen bir sayfa istediği için her teknoloji yığını olur. Önce gerçek bir tarayıcıda aç ve akışı bir kez tıklayarak geç. İlk çalıştırmadan önce aşağıdaki tuzaklar bölümünü oku.

### 2. Araçları kur

```bash
npx playwright install chromium --with-deps
which ffmpeg || brew install ffmpeg   # veya apt-get install ffmpeg
```

### 3. Tarayıcı bağlamını kur

Şunlarla bir bağlam (context) oluştur:
- `viewport` ve `recordVideo.size` aynı boyutta (1280×800 iyi bir varsayılan)
- `bypassCSP: true`, enjekte edilen katmanlar engellenmesin diye
- Kendinden imzalı sertifikayla sunuyorsan `ignoreHTTPSErrors: true`
- Her sayfa yüklemesinde katmanı (altyazı çubuğu, adım rozeti, sahte imleç) enjekte eden bir `addInitScript`
- Türkçe arayüz için `locale: "tr-TR"` ve bir `timezoneId` ver ki tarih ve sayı biçimleri (ör. "1.250,90 TL") kayıttan kayda değişmesin

Bağlam başladığında `Date.now()` değerini kaydet. Her altyazı bu andan itibaren kaymasını (offset) kaydeder; anlatımın sonradan hizalanmasını sağlayan budur.

### 4. Akışı adımlar olarak yaz

Her sahneyi şu işleri yapan bir `step(label, caption, fn, { mode })` yardımcısına sar:
1. Altyazıyı altyazı çubuğunda göster ve `{ step, text, offsetMs }` değerini bir zamanlama dizisine yaz
2. Anlatım süresi kadar bekle (bkz. adım modları)
3. `fn` içindeki Playwright eylemlerini çalıştır
4. Hata olursa, inceleme için etiket adıyla bir ekran görüntüsü kaydet

Yönergeler:
- **50-80 karakterlik altyazılar** iyi okunur ve beklemeleri kısa tutar (orijinal pakete göre; Türkçe kelimeler uzun olduğundan üst sınıra yakın kal ve cümleyi kısalt)
- **"ADIM N / TOPLAM" rozeti göster** ki izleyici demonun ne kadar süreceğini bilsin
- Demo sabit bir hesap kullanıyorsa **en başta arka uç durumunu sıfırla** (bkz. tuzaklar)
- Sabit beklemeler yerine **açık beklemeler** kullan (`waitForURL`, `getByRole(...).waitFor()`). Türkçe arayüzde rol ve ad seçicileri Türkçe etiketlerle yazılır (`getByRole("button", { name: "Kaydol" })`)

### 5. İmleci görünür yap

Playwright DOM olaylarını görünür bir işaretçi olmadan tetikler; izleyici neye tıklandığını göremez. Sahte bir imleç öğesi enjekte et, tıklama ve doldurmaları yardımcılara sar:
- `clickWithCursor(locator)` hedefi görünür alana kaydırır, imleci ortasına götürür (~500 ms), tıklama dalgası oynatır, sonra tıklar
- `fillWithCursor(locator, value)` aynısını yapar, sonra yazar

Hedefleri altyazı çubuğunun üstünde tut ki çubuk tıklanan öğeyi asla kapatmasın.

### 6. Başlık kartı ve tarayıcı çerçevesi ekle

- **Başlık kartı:** marka arka planında, vurgu alt çizgili, logolu (veya yazıyla yazılmış marka adlı) tam kare bir PNG üret. Videonun başında tut. Aynı zamanda önizleme küçük resmi olur.
- **Tarayıcı çerçevesi:** `demoDomain + path` gösteren bir sekme şeridi ve adres çubuğunu ayrı bir PNG olarak üret, ffmpeg ile kaydın üstüne yığ. Böylece gerçek localhost adresi videoda görünmez.

### 7. Dışa aktar

Zamanlama dizisini `.webm` dosyasının yanına bir JSON dosyası olarak yaz. Altyazılı ve çerçeveli sessiz bir sürüm için:

```bash
ffmpeg -y -i recording.webm -i browser-frame.png \
  -filter_complex "[1:v][0:v]vstack=inputs=2" \
  -c:v libx264 -crf 23 out.mp4
```

Baştaki boş ilk çizim karelerini kes (ilk altyazının kaymasından yaklaşık 150 ms önce başla). Hedef platformun en-boy oranında dışa aktar.

Altyazılar kayda katman olarak gömülü olduğu için ayrıca bir SRT/VTT dosyası istiyorsan zamanlama dizisinden üret (UTF-8 kaydet). Gömülü ve ayrı altyazı farkı: [turkce-ses-ve-altyazi.md](turkce-ses-ve-altyazi.md).

## Adım modları

Her adım, anlatımın eylemine göre ne zaman oynayacağını seçer. Sesi ve görüntüyü hizalı tutan budur.

| Mod | Sıra | Ne için |
|------|-------|---------|
| **before** (varsayılan) | Altyazı ve anlatım biter, sonra eylem çalışır | Geçişler: yeni bir sayfaya götüren tıklama |
| **during** | Anlatım ve eylem paralel çalışır; ikisi de bitmeli | Yerinde görünen eylemler: form doldurma, sürükleme, menü açma |
| **after** | Eylem çalışır, sonra altyazı ve anlatım | Eylemin az önce ürettiği bir durumu anlatmak (nadir) |

**Neden varsayılan before?** Sayfa değiştiren bir tıklama erken tetiklenirse anlatıcı eski sayfayı anlatmaya devam ederken izleyici yeni sayfadadır. Bütün video bir sahne geriden okunur.

**Mod seçimi:**

| Sahne | Mod |
|-------|------|
| Bir düğmeye tıkla, sayfa değişsin | `before` |
| Form doldur veya alana yaz | `during` |
| Atla veya kapat, sonra sayfa değişsin | `before` |
| Sayfa değiştirmeden üzerine gel veya menü aç | `during` |
| Son bir duruma var (panel, başarı ekranı) | `during` |
| Anlatmak istediğin bir pencere (modal) açan tıklama | `before` |

Anlatım klipleri genelde 3-7 saniye sürer, eylemler 1,5-2 saniye. Her adımda tek sabit mod kullanırsan uzun bir demoda ikisi birbirinden kayar.

## Yerel uygulama tuzakları

### `Secure; SameSite=None` çerezleri HTTP'de reddedilir

Tarayıcılar localhost olmayan bir adreste (ör. yerel ağ IP'si veya özel bir geliştirme alan adı) düz HTTP üzerinden `Secure` çerezleri kaydetmez; oturum tutmaz ve her gezinme girişe döner. `http://localhost` genelde güvenli sayılır ve sorun çıkarmaz. Aksi hâlde ya kayıt çalışması için `Secure` bayrağını kaldır (`SameSite=None` `Secure` gerektirdiği için aynı anda `SameSite=Lax`'e geç; çoğu zaman bir ortam bayrağıyla), ya da kendinden imzalı sertifikayla HTTPS sun ve `ignoreHTTPSErrors: true` kullan.

### Katı CSP katmanı engeller

`unsafe-inline` içermeyen bir `style-src 'self'` politikası altyazı çubuğundaki ve imleçteki satır içi stilleri engeller. Bağlamda `bypassCSP: true` tut.

### Açılışta çöken SPA boş video üretir

Açılış sırasında hata fırlatan eksik bir ortam değişkeni (boş anahtar verilmiş bir gerçek zamanlı istemci veya analitik kurucusu) sayfayı boş bırakır ve kaydedici bunu şikâyet etmeden kaydeder. Önce sayfanın gerçek bir tarayıcıda çizildiğini doğrula. Baştan kesmek bozuk bir sayfayı kurtaramaz.

### Durum çalıştırmalar arasında birikir

Sabit bir hesapla yeniden çalıştırmalar geride fazladan satırlar bırakır; bunlar yazı seçicilerini belirsizleştirir (yeni pencere seçeneği ile kalıntı bir kart ikisi de eşleşir). Betiğin başına, yalnız demonun dokunduğu satırları temizleyen bir sıfırlama ekle; kendi yığınının aracıyla (`rails runner`, `php artisan tinker`, tek satırlık SQL, bir yönetici API çağrısı). Kabuğa çıkarken `spawnSync`'in dizi biçimini kullan ki kabuk değişkenleri genişletmesin. Her çalıştırmada rastgele yeni bir e-postayla kaydolan demolar bunu atlayabilir (`@example.com` alan adını kullan).

### Canlı ortamı gösteren ortam değişkenleri

Bazı ajan oturumları canlı (production) veritabanı için `DB_HOST` veya `DB_PASSWORD` dışa aktarır. Kabuk ortamını miras alan her sıfırlama veya veri doldurma komutu canlı ortama gider. Alt süreçlere `process.env`'i aktarmak yerine yerel veritabanı adresiyle açık bir ortam ver. Canlı veritabanındaki gerçek müşteri verisinin videoya girmesi ayrıca kişisel veri sorunudur: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` (hukuki tavsiye değildir).

### Yalnız kayıt için yapılan ayarları geri al

Kayıt için değiştirilen çerez bayraklarını ve ortam geçersiz kılmalarını commit etmeden önce geri al; fark (diff) yalnız kaydedici betiğini içersin.

## İsteğe bağlı anlatım

Anlatım, altyazıları senaryo olarak yeniden kullanır.

1. **Her altyazı için bir klip üret:** bir metinden sese sağlayıcısıyla. Orijinal paketin tarafsız seçenekleri ElevenLabs (etkileyici sesler, geniş ses kitaplığı) ve OpenAI'ın metinden sese API'si (basit, ucuz); ikisinin de Türkçe desteği resmî belgeleriyle doğrulandı, bkz. `pazarlama:reklam-kreatifi` → `references/uretken-araclar.md`. Klipleri adıma göre önbelleğe al ki yeniden kayıtlar API'yi atlasın.
2. **Gerçek klip sürelerini adım beklemesi olarak kullan.** Her klibi `ffprobe` ile ölç ve `before`/`during` zamanlamasına ver. Metinden ses yoksa orijinal paket saniyede yaklaşık 12 karakter tahmin etmeyi öneriyor; Türkçe için bunu yalnız başlangıç tahmini say ve ilk ölçümden sonra düzelt.
3. **Başlık kartını anlat:** aynı sesle tek cümlelik bir girişle.
4. **ffmpeg ile birleştir:** her klibi altyazı kaymasına göre geciktir (`adelay`), bir öncekiyle çakışacak klibi ileri it, `amix` ile karıştır ve ses görüntüden uzun sürerse videonun sonunu uzat (`tpad=stop_mode=clone`).

**Türkçe anlatımda:** altyazıda rakam kalabilir ama sese giden metinde sayıları, para birimini ve kısaltmaları okunduğu gibi yaz ("1.250 TL" → "bin iki yüz elli lira"). Ayrıntı: [turkce-ses-ve-altyazi.md](turkce-ses-ve-altyazi.md).

**API anahtarları:** Metinden sese anahtarı bir ortam değişkeninde (ör. `ELEVENLABS_API_KEY`) veya bir gizli bilgi yöneticisinde durur ve betik onu çalışma anında okur. Kullanıcıdan anahtarı asla sohbete yapıştırmasını isteme; depoya veya commit edilen bir `.env` dosyasına asla yazma. Anahtar tanımlı değilse kullanıcıya kendi kabuğunda hangi değişkeni tanımlaması gerektiğini söyle, bu arada sessiz kayda dön. Kullanıcı yine de sohbete bir anahtar yapıştırırsa onu kullanma: sohbet kayıtları gizli bilgiler için güvenli bir yer olmadığı için anahtarı yenilemesini (rotate) söyle.

## Teslim kontrol listesi

- [ ] Kayıttan önce sayfa gerçek bir tarayıcıda doğru çiziliyor
- [ ] Oturum gezinmeler boyunca kalıyor (çerez kontrolü)
- [ ] Her adım doğru modu kullanıyor
- [ ] İmleç her tıklama ve doldurmada görünüyor
- [ ] Altyazılar okunuyor ve etkin öğeyi asla kapatmıyor
- [ ] Türkçe karakterler (ğ, ş, ı, İ) altyazıda ve başlık kartında doğru
- [ ] Sahte adres çubuğu herkese açık alan adını gösteriyor
- [ ] Ekranda gerçek müşteri verisi, bildirim veya mesaj yok
- [ ] Başlık kartı küçük resim olarak işe yarıyor
- [ ] Yalnız kayıt için yapılan ayarlar geri alındı
- [ ] MP4, ne gösterdiğini anlatan tek satırlık bir özetle teslim edildi
