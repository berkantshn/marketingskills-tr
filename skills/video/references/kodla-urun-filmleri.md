# Koddan Çıkan Ürün Filmleri

Bir ürün videosu kitaplığını (ana sayfa açılış videosu, lansman filmleri, uygulama ve yardım belgeleri için özellik anlatımları) tamamen kodla üretmek: üretimi ajanlar yapar, bir insan zevk geri bildirimi verir. Ekran kaydı yok, video kurgu programı yok.

*Global örnek: Elie Steinbock'un, Inbox Zero'nun ana sayfa videosunu, lansman filmlerini ve yaklaşık 15 anlatım videosunu nasıl ürettiğini anlattığı yazıdan uyarlandı (Ekim 2026). Orijinal pakete göre her birinin API maliyeti 1 doların çok altında kaldı.*

## Bu biçim ne zaman?

| İhtiyaç | Kullan |
|---|---|
| Arayüz değiştikçe doğru kalması gereken bir anlatım videoları kitaplığı | Bu yöntem |
| Her sürümde yeniden çalıştırılan, bir akışın tekrarlanabilir kaydı | [urun-demosu-kaydi.md](urun-demosu-kaydi.md) (Playwright canlı uygulamayı yönetir) |
| Kişiliğin öne çıktığı, anlatımlı demo | Canlı ekran kaydı |
| Hacimde hesaba özel filmler | SKILL.md'deki "Hesaba özel kişiselleştirilmiş video" akışı (aynı temeller) |

Baştaki maliyet settir (yakalanmış arayüz, motor, brifler). Üçüncü veya dördüncü videodan itibaren kendini öder.

## Temel fikir: her kare zamanın bir fonksiyonudur

Her video, her karesi `t` değişkeninin saf (pure) bir fonksiyonu olan bir HTML/CSS/JS sayfasıdır. Başsız Chrome her karenin ekran görüntüsünü alır, ffmpeg bunları videoya kodlar.

- **Metin değişikliği yeniden kurgu değil, yeniden çıktıdır.**
- **Kareler paralel üretilir**, çünkü kareler arasında hiçbir şey taşınmaz.
- **Çıktı saflığı zorunludur:** `Date.now()` yok, tohumsuz (seed) rastgelelik yok, kareler arasında taşınan durum yok. İşçiler zaman çizelgesinin ortasından başlar.
- Sahneleri `visibility:hidden` ile değil `display:none` ile gizle (görünür alt öğeler gizli üst öğeden sızar).
- Kamera hareketleri, imleç yolları, yazma ve vurgular; `t`'den yay (spring) ve yumuşatma (easing) ile hesaplanan CSS dönüşümleridir.
- Tarayıcıda `?t=17` parametresiyle 17. saniyeye atlayarak önizle.

Küçük bir motor (birkaç yüz satır) yeter; kendin yazmak istemezsen Hyperframes ve Remotion aynı modeli kullanır.

## Ayrı ve gizli bir video deposu kur

Videoları üründen ayrı, kendi gizli (private) depolarında tut.

```
AGENTS.md     # önce okunur: hat, zevk kuralları, yapılmış hatalar
README.md     # katalog: her video, dalı, süresi, durumu, nerede kullanıldığı
BRIEF.md      # ürün gerçekleri, hayalî kadro, set API'si, kapanış kartı ve zevk kuralları
engine.js     # renderAt(t), sahneler, yumuşatma, kelime kelime altyazı
render.mjs    # paralel Playwright kare üretici → ffmpeg
mix.sh        # ses + müzik miksajı
kit/app/      # DOM anlık görüntüsü olarak yakalanmış gerçek uygulama ekranları
kit/          # katmanlar (altyazı, açıklama balonu, imleç, bildirim), kapanış kartı, üçüncü taraf arayüz maketleri
music/        # ortak müzik altlıkları
```

- **Her video için bir dal (branch) ve bir git worktree.** `main` yalnız ortak şeyleri (set, brifler, araçlar) tutar. Video sırasında bulunan set düzeltmelerini ayrı commit et ki `main`'e cherry-pick edilebilsin.
- Her videonun web kodlamasını, kapak görselini (poster), `.vtt` altyazılarını ve bir `VARIANT.md` dosyasını (senaryo, zamanlamalar, bölümler, iddia kontrolleri, belge ile arayüz arasındaki farklar) commit et. Ana kopyaları (master) ve ara dosyaları git'e alma.
- **`AGENTS.md`'yi canlı tut.** Her inceleyici notu ve her ajan hatası tek satırlık bir kurala dönüşür. Onuncu videonun ilk seferde doğru çıkmasını sağlayan budur.

## Gerçek arayüzü yakala

1. Uygulamayı yerelde, **hayalî verilerle doldurulmuş (seeded) bir veritabanında** çalıştır: tutarlı bir kadro (bir ana kullanıcı, 4-5 kişi, hayalî bir şirket) ve gerçekçi sahte kayıtlar. Türkçe arayüz gösterilecekse kadroyu da Türkçe adlarla, `@example.com` e-postalarla ve hayalî telefonlarla kur. Üçüncü taraf API'ler için mümkünse yerel öykünücüler (emulator) kullan.
2. Bir Playwright betiği videoların ihtiyaç duyduğu her ekranı ve durumu gezer, **satır içi CSS'li işlenmiş DOM'u** tek başına çalışan bir HTML anlık görüntüsü olarak, yanında da başvuru için bir PNG olarak kaydeder.
3. Eksik durumlar en yakın anlık görüntüden, DOM gerçek bileşenin kaynak koduna uyacak biçimde düzenlenerek **türetilir**. Asla arayüz uydurma.
4. **Commit etmeden önce her anlık görüntüyü sızıntıya karşı denetle:** gerçek adlar, e-postalar, profil fotoğrafları, API anahtarları ve yakalama makinesinin saat dilimi ve dil ayarı. Bir kez commit edildiyse sızıntı git geçmişindedir. Gerçek müşteri verisi kişisel veridir: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` (hukuki tavsiye değildir).

## Senaryoyu yaz (önce doğruluk)

- Özelliğin yardım sayfasını **ve uygulamanın kaynak kodunu** oku. Ekrandaki her etiket, düğme ve adım ürünle eşleşmeli.
- **Belge ile arayüz çelişirse arayüz kazanır.** Farkı `VARIANT.md`'ye yaz, belgeyi sonra düzelt. Böylece video üretimi düzenli bir belge düzeltmesi ve hata raporu kaynağına dönüşür.
- **İddiaları kodda kontrol et**, yalnız belgede değil ("X özelliği gerçekten Y verisini kullanıyor mu?"). Reklam ve tanıtımdaki iddialar ispatlanabilir olmalı: `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md`.
- **Ürün gerçeklerini** `BRIEF.md`'de tut: desteklenen platformlar, deneme koşulları, neyin erken erişimde olduğu.
- Anlatım videosunun şekli: başta 1-2 saniyelik ürün kazancı, her biri tek altyazılı numaralı adımlar, bir sonuç çekimi, sade bir kapanış kartı.
- Ana sayfa ve lansman açılışları ilk satırda ürünün *ne olduğunu* söylemeli. Birkaç aday yaz, seçimi inceleyiciye bırak ve seçimi kaydet.
- Türkçe videoda hitabı (`.agents/urun-pazarlama.md` → Marka sesi → Hitap) senaryo boyunca sabit tut.

## Başlangıç zevk kuralları

İnceleyicinin kurallarını bunlara ekle:

- **Açılışlar:** hafif ve ürünün kendi diliyle; ürün kazancına yaklaşık 2 saniyede ulaş. Koyu gradyanlar, rozetli sahte uygulama simgeleri veya bulanık karmaşanın üstünde altyazı yok.
- **Tekrar özet yok**, ne sözle ne kapanış montajıyla.
- **Kapanış kartları:** ortalanmış logo, tek satır, sessiz bir adres. Ana sayfa kurguları tek bir CTA taşıyabilir. Noktalarla birleştirilmiş metin yok, yazıyla doldurulmuş düğme yok.
- **Okunurluk:** 1080p'de gövde yazısı ≥ 20 piksel; okunmayan arayüzün geniş çekimi yaklaşık 1 saniyeden uzun değil; kare kenarında kesilmiş kelime yok; altyazılar anlattıkları tıklamadan ≥ 0,4 saniye önce yerine oturmuş olmalı. Türkçe kelimeler eklerle uzar; dar kutularda satır kırılmasını kontrol et.
- **Geçişler:** iki kalabalık arayüz arasında uzun çapraz geçiş yok. Kes, kamerayı it veya kısa bir bulanık geçiş kullan.

## Ses

- **Dış ses:** stil talimatı alabilen bir metinden sese modeli, her biçim için tek ses. Her satır için 2-3 deneme üret; tempo, yanlış telaffuz, tuhaf vurgu ve kesik bitişleri sesi anlayabilen bir modele puanlat, sonra seç. Türkçe destekleyen araçlar ve telaffuz denetimi: [turkce-ses-ve-altyazi.md](turkce-ses-ve-altyazi.md).
- **Müzik:** her biçim için tek ortak altlık. Müzik modelleri istenen uzunluğu dinlemez; vuruş ızgarasını bul (ör. librosa) ve cümle sınırlarında kes veya döngüye al. Müziğin ticari kullanım hakkını kontrol et.
- **Miksaj:** müziği yan zincirle (sidechain) sesin altında kıs, sonra iki geçişte −14 LUFS tümleşik ve −1,2 dBTP gerçek tepe değerine normalleştir.
- **Ajanlar dinleyemez.** Müzik bitişlerini ve döngü noktalarını insan kulağıyla kontrol için işaretle; Türkçe dış sesi de bir insan baştan sona dinlesin.

## Çıktı (render)

- Kareleri N Playwright işçisine böl; her biri sayfayı yükler, `t`'yi ayarlar, ekran görüntüsünü alır. Yüksek kaliteli bir ana kopya (CRF ~12) ve bir web kopyası (CRF ~20) kodla.
- Ekran görüntüsüne zaman aşımı ve yeniden deneme ekle; uzun çıktılarda sorunlu kareler çıkar.
- Bir alt aralığın veya tek bir bölümün çıktısını almayı destekle ki bir düzeltme tam çıktı gerektirmesin.
- **Paylaşılan bir makinede:** ajan başına işçi sayısını sınırla ve yalnız kendi süreçlerini PID ile durdur. Geniş bir `pkill` başka ajanların çıktısını öldürür.

## Kimse görmeden önce incele

- Kareleri 2×2 kare tablolarına (contact sheet) örnekle ve **kendin bak**; altyazılara, kenarlara ve verilere yakınlaş. Asıl inceleme budur.
- Video anlayabilen bir model bütün film boyunca zamanlamayı ve altyazı sırasını kontrol edebilir, ama **çıktısını ipucu say**: video ve ses yargıcı modeller olmayan hatalar bildirir. Her iddiayı karelerle doğrula.
- Kontrol listesi: iddialar kodla uyuşuyor, yalnız hayalî kadro, sızıntı yok, okunurluk kuralları, kapanış kartı, Türkçe karakterler (ğ, ş, ı, İ) doğru.
- İnceleyiciye bitmiş dosyaları `VARIANT.md` fark listesiyle birlikte ver.

## Paralel üretim

Set ve brifler hazır olunca **her video için bir alt ajan** çalıştır: her birinin kendi worktree'si ve dalı, brif, ilgili yardım sayfası ve önce `AGENTS.md`'yi okuma talimatı olsun. Her biri yazar, kurar, çıktı alır, inceler ve dosya yolunu ve bulduğu farkları raporlar. Bir koordinatör set düzeltmelerini `main`'e birleştirir, yükler ve videoları yerlerine koyar.

## Yayımla ve ölç

- **Barındırma:** YouTube gömmesi yerine sade oynatıcılı (öneri göstermeyen) ve otomatik altyazılı bir video barındırma servisi. Her varlık kimliğini depoya kaydet; API anahtarlarını ortam değişkeniyle (`.env`) ver. Yükleme betikleri API hatalarını göstermeli (sessizce yutulan bir plan sınırı, eksik bir video demektir). Servisin videoları ve izleme verisini nerede tuttuğuna bak: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` ("Yurt dışına aktarım").
- **Uygulamada ve belgelerde:** oynatıcıyı tembel yükle (lazy-load) ki açılana kadar sayfaya yük bindirmesin.
- **Ana sayfa videosu:** tıklama, başlatma, ilerleme, tamamlama ve kapatma olaylarını bir `video_id` ile ölç (`pazarlama:analitik`). Ana sayfa videosunu genel kayıt oranı üzerinden A/B testine sokma: yalnız oynat'a basan ziyaretçiler etkilenebilir, test güçsüz kalır. Daha iyi kurguyu yayımla, kurguları `video_id`'ye göre izlenme oranı ve izleyiciden kayda dönüşüm oranıyla karşılaştır. Bkz. `pazarlama:ab-testi`.
- **YouTube:** Orijinal paket, denetlenmemiş projelerden API ile yüklenen videoların gizli kaldığını söylüyordu; YouTube Data API'nin güncel belgesi ise doğrulanmamış API projelerinden yüklenen videoların gizli görünüme kısıtlanmadığını yazıyor ([YouTube Data API: videos.insert](https://developers.google.com/youtube/v3/docs/videos/insert), İngilizce). Hangi yoldan yüklersen yükle, bir ajan Studio'yu veya API'yi otomatikleştiriyorsa zamanlamadan önce her alanı (başlık, açıklama, gizlilik, altyazı dili) geri okusun.

## Atlanacak hatalar

| Hata | Kural |
|---|---|
| İlk kurguda uydurma arayüz | Yalnız gerçek DOM anlık görüntüleri |
| Ürünün yapmadığı bir iddia | İddiaları kodda kontrol et |
| Şirketin kullanmadığı bir slogan | Seçenek sun, inceleyicinin seçimini kaydet |
| Commit edilmiş anlık görüntüye gerçek saat dilimi sızdı | Commit etmeden önce anlık görüntüleri denetle |
| Ajanlar birbirinin çıktısını öldürdü | Süreçleri yalnız kendi PID'inle durdur |
| Yargıç model olmayan hatalar "buldu" | Karelerle doğrula |
| Yükleme betiği bir barındırma hatasını yuttu | Betikler API hatalarını gösterir |
| Türkçe dış seste özel ad yanlış okundu | Her satırı dinle; gerekirse okunuşa göre yaz |
