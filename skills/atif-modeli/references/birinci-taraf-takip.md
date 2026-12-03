# Birinci Taraf Atıf: Kendi Atfını Kurma Rehberi

Siteyi veya uygulamayı sen kontrol ediyorsan atfı kendin nasıl ölçüp birleştireceğin. Bu, kurulum yoludur (B ayağı). Orijinal pakete göre gerçek üretim kurulumlarından damıtılmıştır ve araçtan bağımsız tutulmuştur: **çalışılmış örnek PostHog + SavvyCal'dır** (global örnek), ama kalıp `identify()`/birleştirme sunan her ürün analitiği aracına (Segment, Amplitude, GA4 user-id) ve meta veri aktarımı + webhook sunan her üçüncü taraf dönüşüm alanına (Calendly, Cal.com, barındırılan ödeme sayfaları, Typeform) uyar.

Temel yöntem (dönüşümlerin anonim gezinme geçmişine bağlanması için `identify()` boşluğunu kapatmak), orijinal pakete göre **Tessa Kriesel'in PostHog atıf yaklaşımından uyarlanmıştır**. Bu yöntemi ölçekte çalıştıran üretim iyileştirmelerinin birçoğu da onundur ve yerinde belirtilmiştir: modelleme yolunu besleyen tam temas yolu kaydı (4. adım), kaynak/güven/dayanak ve ücretli-ücretsiz ayrımıyla CRM'e son adım (5. adım), hesap düzeyinde toplama ve "birleştirme doğrulanana kadar sıfıra yakın bekle; kampanya penceresi yedeği ve geriye dönük doldurma" dönemi (Alt alan adları arası birleştirme).

**Türkiye notu, önce oku:** Anonim kimlik ve gezinme geçmişi kişisel veri sayılabilir. Analitik çerezlerde KVKK Çerez Rehberi bağlayıcı olmayan bir esneklik tanıyor, Kişisel Verileri Koruma Kurulu kararları ise kesinlikle gerekli olmayan çerezlerde önceden açık rıza istiyor; güvenli yol analitiği de onaydan sonra çalıştırmak. Ziyaretçi analitik onayı vermediyse anonim kimlik hiç oluşmayabilir; onu onaysız oluşturmak için bir yol arama. Yurt dışındaki bir analitik aracına veri göndermek ayrıca yurt dışına aktarımdır ve kendi dayanağını ister. Kısa özet: `pazarlama:pazarlama-mevzuati` → `references/kvkk.md` bölüm 6 ve 7; çerez dışı teknolojiler (piksel, yerel depolama) için `references/teyit-gerekenler.md` ("Reklam pikselleri ve benzeri teknolojiler", "Deney ve ürün analitiği araçlarının çerez kategorisi"; hukuki tavsiye değildir). Onay bandı ve Consent Mode kurulumu: `pazarlama:analitik`.

## Tek fikir

Birinci taraf atıf, **anonim gezinmeyi** **sonraki dönüşüme** bağlar:

```
anonim ziyaretçi           dönüşümde identify()             kırılım
────────────────           ────────────────────             ───────
distinct_id = anon_uuid    identify(kullanici_id)           dönüşüm olayı
$initial_utm_source=...  → anonim geçmişi kişiyle     →     $initial_utm_source'a göre
$initial_referrer=...      birleştirir                      = "müşteriler nereden geliyor"
```

Aşağıdaki her şey bu birleştirmeye hizmet eder. `identify()` hiç çalışmıyorsa her müşteri hiçlikten çıkmış gibi görünür; **boşluk** budur.

## 0. adım: Kurmadan önce denetle

En pahalı hata, zaten çalışan atfı yeniden kurmaktır. Birçok SaaS uygulaması kayıtta zaten `identify()` çağırıyor ve kişi profillerinde ilk temas bilgisini taşıyor. **Önce canlı veriye bak:**

- Kişi profillerinde `$initial_utm_source` / `$initial_referring_domain` var mı?
- Bir dönüşüm olayı (`signed_up`, `converted_to_paid`) kanala göre **temiz** kırılıyor mu, yoksa her şey "Doğrudan" mı?
- Kimlik **e-postayla** mı yoksa iç **kullanıcı kimliğiyle (UUID)** mi tutuluyor? (Bu, aşağıdaki her korumayı değiştirir.)
- Alt alan adları arası birleştirme çalışıyor mu (pazarlama sitesi → app.alanadin.com)?
- Kartla ödemede 3D Secure dönüşü veya ödeme sayfası (iyzico, PayTR, banka alan adları) kaynak olarak görünüyor mu? Görünüyorsa ilk iş istenmeyen yönlendirmeler listesidir (aşağıda "İlk temas veri kalitesi").

Yalnız **gerçekten bağlanmamış** belirli dönüşümleri kur. Orijinal paketteki gerçek bir denetimde self-servis huni uçtan uca zaten çözülmüştü; **tek** boşluk üçüncü taraf bir alanda yapılan randevuydu. Çalışana dokunma.

## 1. adım: Her gerçek dönüşümde tanımla

Her dönüşüm anında sabit bir kimlikle `identify()` çağır ve kişi özelliklerini ayarla:

```js
// distinct_id olarak kullanmadan önce normalleştir: analitik araçları dizeleri birebir
// eşleştirir, yoksa "Ali@example.com" ve "ali@example.com" iki ayrı kişiye bölünür.
export function identifyUser(email) {
  const normalized = email.trim().toLowerCase();
  window.posthog?.identify(normalized, { email: normalized });
}
```

PostHog'da `person_profiles` ayarının varsayılanı `identified_only`'dir ([PostHog JS yapılandırması](https://posthog.com/docs/libraries/js/config), İngilizce); bu ayarla kişi profili bu anda oluşur ve ilk temas özellikleri işlenir. `identify()` anonim kişiyi tanımlanan kişiyle birleştirir, sonra iki kimlikten biriyle aranınca girişten önceki ve sonraki tüm olay geçmişi görünür; çıkışta `reset()` çağrılmalıdır ([PostHog identify](https://posthog.com/docs/product-analytics/identify), İngilizce). Form gönderimi, kayıt, ilk satın alma: anonim ziyaretçinin kim olduğunu öğrendiğin her anda çağır.

**E-posta mı, kullanıcı kimliği mi?** Örnekteki e-posta kimliği orijinal paketin kurulumudur. Mümkünse veritabanındaki iç kullanıcı kimliğini (UUID) kullan, e-postayı ayrı bir kişi özelliği olarak tut: üçüncü taraf adreslere ve kayıtlara e-posta sızma riskini azaltır, KVKK'daki ölçülülük ilkesine de daha uygundur. GA4'ün User-ID özelliğinde bu bir tercih değil kuraldır: kullanıcı kimliği, üçüncü bir tarafın kişinin kimliğini belirlemesine yarayacak bilgi içermemelidir ([GA4 User-ID](https://support.google.com/analytics/answer/9213390), İngilizce).

## 2. adım: Sahibi olmadığın alandaki dönüşümleri birleştir

Dönüşüm üçüncü taraf bir alanda tamamlanıyorsa (randevu aracı, barındırılan ödeme sayfası) orada analitiğini çalıştıramazsın. Anonim kimliği aracın **meta veri aktarımıyla** taşı, sonra **webhook**'ta geri birleştir.

**Türk ödeme altyapılarında önce daha basit yola bak:** iyzico veya PayTR ile ödeme alırken sipariş kaydı ödeme başlamadan **senin sunucunda** oluşur ve ödeme sonucu sunucuna bildirim olarak gelir (PayTR'de `merchant_oid`, iyzico'da `conversationId` gibi alanlarla; ayrıntı ve resmî belgeler: `pazarlama:donusum-takibi` → `references/donusum-anlari.md`). Bu durumda anonim kimliği ve ilk temas UTM'lerini ödeme sağlayıcısına göndermene gerek yoktur: ödeme başlarken kendi sipariş kaydına yaz, ödeme bildirimi gelince sunucudan birleştirme ve satın alma olayını gönder. Veri üçüncü tarafa hiç çıkmaz. Aşağıdaki meta veri yöntemi, dönüşüm kaydının senin sunucunda başlamadığı durumlar içindir (randevu araçları, form araçları).

### 2a. Yakalama aşamasında bağlantı süsleyici

Belge düzeyinde tek bir dinleyici, tıklama anında giden her randevu bağlantısını yeniden yazar; her düğmeyi tek tek düzenlemek gerekmez. Normal tıklama, klavyeyle etkinleştirme ve orta tıklamayı (`auxclick`) kapsar:

```js
// Her SavvyCal etkinleştirmesinde anonim meta veriyi yenile; bayat kimlikleri temizle.
function decorate(e) {
  const anchor = e.target?.closest?.("a[href]");
  if (!(anchor instanceof HTMLAnchorElement)) return;

  let url;
  try { url = new URL(anchor.href); } catch { return; }
  const host = url.hostname;
  if (host !== "savvycal.com" && !host.endsWith(".savvycal.com")) return;

  const distinctId = getPostHogDistinctId();   // yalnız anonim; korumaya bak
  if (distinctId) {
    url.searchParams.set("metadata[ph_distinct_id]", distinctId);
  } else {
    // Aynı bağlantı identify() veya reset() öncesinde süslenmiş olabilir.
    url.searchParams.delete("metadata[ph_distinct_id]");
  }
  anchor.href = url.toString();
}
document.addEventListener("click", decorate, true);    // yakalama aşaması
document.addEventListener("auxclick", decorate, true);
```

Koruma mevcut kimliği reddettiğinde erken çıkış (`return`) yapmak, bağlantıya daha önce eklenmiş meta veriyi yerinde bırakır. Bunun yerine yalnız o parametreyi sil; randevu yolunu, diğer parametreleri ve `#` sonrasını koru. Bir kimlik değişikliğinden sonra hem `click` hem `auxclick` için kontrol et.

**Satır içi gömülü takvim** için (ör. gömülü takvimli bir `/demo` sayfası) aynı kimliği gömme kodunun meta veri ayarında geçir; ilk ziyarette kimlik için kısa süre (~2 saniye) yokla ama takvimin görüntülenmesini asla engelleme.

### 2b. Anonim kimliği güvenle oku

SDK yüklenmeden önce çağrılar kuyruğa alınır, bu yüzden `get_distinct_id()` erken çağrıda tanımsız döner; aracın kendi çerezine geri dön:

```js
export function getPostHogDistinctId() {
  if (typeof window === "undefined") return null;

  // Yüklenmiş SDK'yı tercih et.
  try {
    if (window.posthog?.__loaded) {
      const id = window.posthog.get_distinct_id();
      if (id) return isAnonymousDistinctId(id) ? id : null;
    }
  } catch {}

  // SDK yüklenmeden önce PostHog'un çerezine geri dön.
  try {
    const prefix = `ph_${POSTHOG_API_KEY}_posthog=`;
    const cookie = document.cookie.split(/;\s*/).find(c => c.startsWith(prefix));
    if (!cookie) return null;
    const parsed = JSON.parse(decodeURIComponent(cookie.slice(prefix.length)));
    return typeof parsed.distinct_id === "string" && isAnonymousDistinctId(parsed.distinct_id)
      ? parsed.distinct_id : null;
  } catch { return null; }
}
```

(`POSTHOG_API_KEY` burada tarayıcıya zaten giden proje anahtarıdır, gizli anahtar değildir; sunucu tarafı gizli anahtarları ve webhook sırlarını `.env`'de tut.)

### 2c. Webhook'ta birleştir

Üçüncü taraf araç meta veriyi `booking.created` (veya `checkout.completed`) webhook'unda geri gönderir. Analitik alım uç noktana bir kimlik birleştirme ve bir dönüşüm olayı gönder:

```js
// Randevu e-postasını uygulamanın yaptığı gibi normalleştir (1. adım); yoksa aynı
// kullanıcının randevu kişisi uygulama tarafındaki kimliğinden ayrılır.
const userId = email.trim().toLowerCase();

const events = [];
if (anonId) {
  events.push({
    event: "$identify",
    distinct_id: userId,                                  // bilinen kişi
    properties: { $anon_distinct_id: anonId, $set: { email: userId, name } },  // yolculuğu birleştir
  });
}
events.push({
  event: "discovery_call_booked",
  distinct_id: userId,
  properties: { booking_id, journey_linked: Boolean(anonId) },  // yedek yol oranını izle
});

// Randevunun iş açısından kritik işlerinden sonra çalıştır; analitik onu bozmamalı.
try {
  const response = await fetch(`${POSTHOG_HOST}/batch/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ api_key: POSTHOG_API_KEY, batch: events }),
    signal: AbortSignal.timeout(3000),
  });
  // fetch HTTP hatalarında da çözülür; çözülen söz, kabul edildi demek değildir.
  if (!response.ok) {
    console.warn("Analytics ingestion rejected", { booking_id, status: response.status });
  }
} catch {
  // Zaman aşımı ve ağ hataları ölümcül olmasın. Yükü veya e-postayı asla kaydetme.
  console.warn("Analytics ingestion unavailable", { booking_id });
}
```

Hiçbir kimlik ulaşmadıysa (bağlantı süsleyiciyi atladı; ör. otomatik üretilen bir e-posta veya PDF içindeki randevu bağlantısı) `journey_linked: false` ile **yalnız e-posta kaydına** dön. Dönüşümü yine alırsın; yalnız o kişinin yolculuğunu alamazsın.

**İlk temasın korunması (PostHog ayrıntısı, orijinal pakete göre):** `$anon_distinct_id` birleştirmesi anonim kişinin **olay** geçmişini taşır; ama `person_profiles: 'identified_only'` ile anonim ziyaretçinin hiç kişi profili olmamış olabilir, bu yüzden `$initial_*` ilk temas özelliklerinin birleşen kişiye ulaşması garanti değildir. İki sağlam çözüm: ziyaretçi üçüncü taraf alana gitmeden **önce** tarayıcıda `posthog.createPersonProfile()` çağırmak (böylece profil ve `$initial_*` birleşmeye hazır olur) **veya** ilk temas değerlerini tarayıcıda yakalayıp aynı meta veri aktarımıyla geçirmek, sonra webhook'ta `$set_once` ile yeniden yazmak (`$set_once` var olan bir değerin üzerine asla yazmaz, bu yüzden güvenlidir). Bunlardan biri yoksa randevu yolculuğun **olaylarına** bağlanır ama kişide `$initial_utm_source` boş kalabilir; gerçek bir randevuda doğrula ([posthog-js#1524](https://github.com/PostHog/posthog-js/issues/1524), İngilizce).

## 3. adım: Korumalar (atlama)

### Anonimlik koruması: şüphede gönderme

Yalnız **anonim** kimliği taşı. `identify()` sonrasında mevcut `distinct_id` kullanıcının e-postası veya UUID'si olur; bunu üçüncü taraf bir adrese sızdırmak veya webhook'ta onunla birleştirmek ilgisiz kişileri tek profilde toplar ve kişisel veri sızdırır.

**Kimlik modeline uyan korumayı seç; ikisi birbirinin yerine geçmez.** Aşağıdaki `@` kontrolü **yalnız** uygulaman e-postayla tanımlıyorsa güvenlidir; UUID ile tanımlayan bir uygulamaya kopyalama.

```js
// YALNIZ E-POSTA KİMLİKLİ uygulamalar. Yalnız taşınması güvenli kimliklerde true döner:
// e-posta biçimli değerleri (tanımlanmış bir e-posta) reddet ve uzunluğu sınırla.
export function isAnonymousDistinctId(id) {
  return id.length > 0 && id.length <= 100 && !id.includes("@");
}
```

**Uygulama e-postayla değil UUID ile tanımlıyorsa** `@` kontrolü işe yaramaz: tanımlanmış bir UUID bu kontrolden geçer ve sızar. Bunun yerine mevcut `distinct_id`'nin hâlâ `device_id`'ye eşit olduğunu test et (`identify()` çağrısı `distinct_id`'yi değiştirir ama `device_id`'yi bırakır) ve `device_id` okunamıyorsa **gönderme**:

```js
// UUID kimlikli sürüm: yalnız distinct_id hâlâ device_id'ye eşitse anonimdir.
function isAnonymous(posthog) {
  const did = posthog.get_distinct_id?.();
  const dev = posthog.get_property?.("$device_id");
  if (!did || !dev) return false;   // belirsiz → tanımlanmış say, hiçbir şey gönderme
  return did === dev;
}
```

Tek satırda kural: **kimlik belirsizse hiçbir şey gönderme.** Eksik bir yolculuk bir veri boşluğudur; yanlış bir birleştirme veri bozulmasıdır.

### İlk temas veri kalitesi: en ucuz büyük kazanç

Yönlendirmeler gerçek ilk temasın üzerine yazar, "Doğrudan" ve "Yönlendirme" (referral) payını şişirir ve gerçek edinimi gizler. Şunları yönlendiren ve kanal sınıflandırmasından çıkar (çoğu zaman analitik aracında bir **ayar** değişikliğidir, kod değil):

- **Giriş ve ödeme yönlendirmeleri:** `accounts.google.com`, `login.microsoftonline.com`, `login.live.com`; ödeme altyapılarının ve bankaların 3D Secure alan adları (iyzico, PayTR, Param vb. ve kartın bankası; hangi alan adlarının göründüğünü kendi raporundan bul), barındırılan ödeme sayfaları.
- **Kendi alan adın ve alt alan adların:** `alanadin.com`, `app.alanadin.com`, `auth.alanadin.com`.
- **Geliştirme ve iç trafik:** `localhost`, `127.0.0.1`, test hesapları.

GA4'te bu ayarın adı "istenmeyen yönlendirmeleri listele"dir; belge üçüncü taraf ödeme işlemcisinden siteye dönüşü örnek olarak verir, ayar veri akışı başına en fazla 50 koşul alır ve değişiklikten önce o alan adına atanmış oturumlar öyle kalır ([GA4 istenmeyen yönlendirmeler](https://support.google.com/analytics/answer/10327750), İngilizce; adımlar: `pazarlama:analitik` → `references/ga4-kurulumu.md`).

Bu, rehberdeki **emeğe göre en çok güven kazandıran** düzeltmedir: yazılım dağıtımı gerekmez, doğruluk hemen artar. İlk bunu yap.

### Alt alan adları arası birleştirme

Pazarlama sitesinden alt alan adındaki uygulamaya geçişte ikisi **tek analitik projesini** ve **alt alan adları arası çerezi** paylaşmalıdır. PostHog'da `cross_subdomain_cookie` varsayılan olarak açıktır ve çerezi üst alan adına yazar ([PostHog JS yapılandırması](https://posthog.com/docs/libraries/js/config), İngilizce). Yolculuğun geçişten sağ çıktığını doğrula; yoksa her kayıt uygulamada başlamış gibi görünür.

**Birleştirme canlıda doğrulanana kadar sıfıra yakın rakamlar bekle, paniğe kapılma.** (Orijinal pakette Tessa Kriesel'in üretim notu.) Alt alan adları arası birleştirme canlıda doğrulanmadan önce birinci taraf atıf **neredeyse hiçbir şey** okumaz: yolculuklar geçişte kopar ve her şey doğrudan görünür. Birleştirmenin gerçekten devreye girdiği hafta ~0'dan gerçek rakamlara sıçrar. O dönemi iki şeyle atlatırsın:

- **Kampanya penceresi yedeği:** Bağlı yolculuğu olmayan bir kayda, kayıt penceresinde yayında olan kampanyayı veya kanalı ata; ama **yalnız tarih + açılış sayfası + aktif UTM'ler onu tek bir kaynağa indiriyorsa**. Çakışan kampanyalar, sürekli yayındaki reklamlar, e-posta gönderimleri, marka/doğrudan talep veya ortak açılış sayfası varsa pencere nedeni ayıramaz; bunları "bilinmiyor" / düşük güven olarak işaretle, o sırada yayında olan şeye yanlış kredi verme. Dar kullanılırsa birleştirme otururken gerçek bir sinyaldir ve boş bırakmaktan iyidir; kaba kullanılırsa sahte atıf üretir.
- **Yalnız gerçekten kaynağı eksik olan eski kayıtları geriye dönük doldur.** Birleştirmeden önceki kayıtların birçoğunda doğrulanmış veya beyana dayalı atıf zaten vardır; **daha güvenilir bir kaynağın üzerine asla tahminle yazma.** Yalnız boşları doldur (kampanya penceresi veya beyan), öyle etiketle ve tahminle doldurulmuş geçmişi doğrulanmış eğilimlerden görsel olarak ayrı tut; yoksa devreye alma günündeki uçurumu gerçek bir değişim sanırsın.

Bu yedek yolla atfedilmiş dönüşümleri daha düşük güvenli bir `kaynak_dayanagi` ile işaretle (5. adım); böylece bir tahmini doğrulanmış yolculukla asla karıştırmazsın.

### Webhook'u sağlamlaştır

- Sağlayıcının **imzasını** doğrula (`SAVVYCAL_WEBHOOK_SECRET` vb.; sır değeri `.env`'de durur, koda yazılmaz).
- Taşınan kimliği birleştirmeden önce **doğrula** (dize, ≤100 karakter, `@` yok).
- Analitik çağrısını iş açısından kritik her işten **sonra**, zaman aşımıyla sınırlı ve hata durumunda **ölümcül olmayan** biçimde çalıştır. 2c'deki gibi HTTP durumunu kontrol et, zaman aşımı ve ağ hatalarını yakala. Teslimat garantisi gerekiyorsa analitiği tekrar güvenli (idempotent) ayrı bir kuyruğa al; randevuyu başarısız sayma veya yeniden oynatma.
- **Randevu kimliğini kaydet, e-postayı asla kaydetme.**

## 4. adım: Raporla

- **Ayar kontrolü:** Birçok araç varsayılan olarak **son temas** kullanır (orijinal pakete göre PostHog'un Marketing Analytics ekranı da öyle). Birinci taraf atıf ilk teması ister: içgörüleri açıkça `$initial_*` üzerine kur veya varsayılanı değiştir.
- **Asıl içgörü:** dönüşüm olayının `$initial_utm_source` / `$initial_referring_domain`'e göre kırılımı: "her kayıt veya randevu nereden geliyor".
- **Kanal → gelir:** dönüşüm olayını kanala göre kır, gelir veya aylık yinelenen gelir (MRR) kişi özellikleriyle birleştir. Not: bazı araçlar gelir özelliklerini olay **alınırken** hesaplar, bu yüzden geçmiş olaylar 0 okuyabilir; güncel MRR için kişiler tablosunu kullan veya pakete göre katmanla.
- **Kendi kapsamanı izle:** `journey_linked: false` oranı kaç dönüşümün birleştirmeyi atladığını söyler. Devreye aldıktan sonra izle.
- **Yalnız `$initial_*`'ı değil, tam temas yolunu sakla.** (Orijinal pakette Tessa Kriesel'in iyileştirmesi.) İlk temas tek başına dönüşümleri **ilk** kanala göre kırmanı sağlar ama yorumlama yolundaki çok temaslı modelleri (SKILL.md "Atıf modelleri": pozisyona dayalı, doğrusal, zamanla azalma) çalıştıramaz. Kişi başına **sıralı temas dizisini** de saklarsan (her temas için kanal + zaman damgası; ör. bir olaylar tablosu sorgusu veya kişide bir `touch_path` dizisi) kurulum yolu yorumlama yolunu **besler**: aynı yolculuğu yalnız okumak yerine kendi verinde altı farklı biçimde puanlayabilirsin. A ve B ayaklarını buluşturan budur: hemen başlamak için ilk teması, modellemek için tam yolu yakala.

## 5. adım: Son adım, atfı CRM'e yaz

(Bu adımın tamamı orijinal pakette Tessa Kriesel'in üretim iyileştirmesidir; birinci taraf atfı bir panodan işleyen bir sinyale çeviren şeydir.)

Analitik aracında duran bir kanal kırılımı bir **rapordur**. Satış ve müşteri yaşam döngüsü ekiplerinin gerçekten harekete geçtiği şey **CRM'deki kayda, hesap başına yazılmış atıftır**. Dışarı eşitle:

- **Bir `kaynak` alanı, yanında `kaynak_guveni` ve `kaynak_dayanagi`.** Çıplak bir kanal yazma; kanalı **ve nasıl bildiğini** yaz. `dayanak` **kanıt türüdür**: `yolculuk_bagli` (doğrulanmış birleştirme), `kod_bagli` (kanala özel kupon, WhatsApp hazır mesaj kodu, kanala özel telefon numarası; Türkiye uyarlamasında eklendi, bkz. [turkiye-kanallari.md](turkiye-kanallari.md)), `beyan` (anket veya görüşme) veya `kampanya_penceresi` (yukarıdaki tahmin yedeği). `güven` yalnız dayanaktan değil **kanıtın kalitesinden** hesaplanır: temiz UTM'li bir yolculuk_bagli temas yüksek, aynı temas kirli veya eksik UTM'le daha düşük; **belirgin** bir beyan yüksek olabilir, belirsiz bir beyan düşük. Satış ekibi yüksek güvenli bir kaynağa düşük güvenli bir tahminden çok farklı davranır; iki alanı birlikte ver, yoksa ikisine de güvenmezler.
- **Ortam (medium) bilgisinden ücretli-ücretsiz ayrımı.** Uygulamada en çok kullanılan kesit: bir teması yalnız açıkça ücretli ortamlardan (`cpc`, `ppc`, `paid-social`, `display`, `paid`) **ücretli** say; kalanını kaba bir "organik" yerine küçük ve ayarlanabilir bir sınıflandırmaya ayır: `sahip_olunan` (e-posta, anlık bildirim, SMS, WhatsApp; sponsorlu bir bülten ise **ücretlidir**), `kazanilmis` (organik arama ve sosyal, yönlendirme; bir ortaklık veya satış ortaklığı yönlendirmesi ücretliye daha yakındır), `dogrudan` (ortam yok; organik değil, bilinmiyor), `bilinmiyor`. Bir temsilcinin veya otomatik akışın ihtiyaç duyduğu hızlı soru aslında **ücretli mi değil mi**dir (bu hesap edinim parası harcattı mı); o sınırı doğru çiz, ince kovaları ayarlanabilir tut.
- **Yalnız kişiye değil, hesaba topla** (B2B): aşağıdaki hesap toplama notuna ve [is-turune-gore.md](is-turune-gore.md) dosyasına bak.
- **Kaydı gelir operasyonlarına devret.** Kaynak/güven/dayanak ve ücretli-ücretsiz bilgisi hesapta olduktan sonra satış hattı ve yaşam döngüsünün onları nasıl **kullandığı** (yönlendirme, lead puanlama, besleme akışı dallanması, gelir atfı raporu) `pazarlama:gelir-operasyonlari`'nın işidir. Bu rehberin işi kayda güvenilir, etiketli bir kaynak koymaktır.

**Hesap toplama (B2B).** Bir şirket, iş **ve** kişisel e-postalarla kaydolan birkaç kişidir; kişi düzeyinde atıf hikâyeyi kayıtlara dağıtır. Her kişinin kaynağını **hesaba** topla ve hesap düzeyinde atfet; sinyalin tüm satın alma ekibiyle çalışan bir satışçıya yararlı olması için orada olması gerekir. E-posta alan adına göre eşle, **ama ücretsiz e-posta alan adlarını çıkar** (`gmail.com`, `hotmail.com`, `outlook.com`, `yandex.com`, `icloud.com` …): bunlar bir şirketi tanımlamaz, alan adı eşlemesi ilgisiz kişileri tek sahte hesapta toplar. Kişisel e-postayla kaydolanlar için zenginleştirmeye, CRM'in kişi→hesap bağlantısına veya elle eşlemeye dön.

## Doğrulama listesi

- Bir randevu düğmesine tıkla → adreste `metadata[<kimlik_parametresi>]=<anonim-uuid>` görünür.
- Konsolda: `posthog.identify('test@example.com')` → tekrar tıkla → parametre **görünmemeli** (koruma çalışıyor). Sonra `posthog.reset()`.
- Elle bir webhook `/batch/` yükü gönder → `{"status":"Ok"}` beklenir, kişi birleşmiş görünür.
- Devreye aldıktan sonra: ilk gerçek webhook kaydında `journey_linked: true` görünür.
- İlk temasın alt alan adları arasında korunduğunu doğrula: pazarlama sitesinde başla, uygulamada kaydol, kişinin özgün `$initial_utm_source` değerini taşıdığını kontrol et.
- Türk ödeme akışında: test siparişinde kaynak olarak ödeme sayfası veya banka alan adı görünmüyor; ödeme bildirimi geldiğinde sunucudan giden satın alma olayı sipariş kaydındaki ilk temas bilgisini taşıyor.

## Başka araçlara uyarlama

| Parça | PostHog (çalışılmış örnek) | Genelleştirme |
|---|---|---|
| Anonim kimlik | `distinct_id` / `$device_id` | Segment `anonymousId`, Amplitude `deviceId`, GA4 client_id |
| Birleştirme çağrısı | `$identify` + `$anon_distinct_id` | Segment `identify` (bilinen `userId`, aynı `anonymousId`) + gerektiğinde `alias`; Amplitude'da hâlâ anonim `deviceId`'yi taşıyan oturumda `setUserId` (birleştirme deviceId↔userId'dir; Amplitude'un Identify API'si yalnız kullanıcı **özelliklerini** ayarlar, birleştirmez); GA4'te aynı `client_id` üzerinde `user_id` (kişisel veri içermeyen bir kimlikle) |
| Alım | `/batch/` | Segment HTTP API, Amplitude HTTP v2, GA4 Measurement Protocol |
| Üçüncü taraf aktarım | SavvyCal `metadata[...]` | **Calendly:** yalnız beş standart UTM parametresi (`utm_source`/`medium`/`campaign`/`content`/`term`) ve `salesforce_uuid`; özel parametre desteklenmez ([Calendly yardım](https://calendly.com/help/how-to-source-track-your-calendly-embed-with-utm-parameters), İngilizce). Anonim kimliği serbest bir `metadata[]` parametresine değil, desteklenen bir UTM'ye (ör. `utm_term`) koy. Cal.com meta verisi orijinal pakete göre. Barındırılan ödeme sayfaları: Stripe'ta `client_reference_id`/metadata (yurt dışı satış; Türkiye'de iyzico ve PayTR için yukarıdaki sunucu tarafı sipariş kaydı yolu) |
| İlk temas özellikleri | `$initial_*` | Segment/Amplitude ilk temas özellikleri, GA4 first_user_* boyutları |

Şekil hiç değişmez: **anonim kimliği al → sınırın öbür yanına taşı → karşı tarafta birleştir → dönüşümü ilk temasa göre kır.** Sipariş kaydı senin sunucunda başlıyorsa daha da basit: **kimliği kendi kaydına yaz → ödeme bildirimi gelince sunucuda birleştir.**
