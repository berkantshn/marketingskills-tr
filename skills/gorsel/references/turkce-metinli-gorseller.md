# Türkçe Metinli Görseller, Alt Metin ve Dosya Adı

SKILL.md'deki "Türkçe yazılı görseller" bölümünün ayrıntısı. Görsel üretim araçlarının Türkçe desteğine dair resmî belgeler SKILL.md'deki "Türkçe desteği" tablosunda (kontrol: 2026-11-30); burada tekrar edilmedi.

---

## 1. Neden bozulur?

Görsel modelleri yazıyı harf harf yazmaz, harf şekillerini "çizer". Eğitim verisinde az görülen harfler daha sık bozulur. Türkçede en sık görülen sorunlar:

| Sorun | Örnek |
|---|---|
| Harf düşmesi veya başka harfe dönmesi | "Kış İndirimi" → "Kis Indirimi", "Kış Indırımı" |
| Noktalı/noktasız i karışması | "İNDİRİM" → "INDIRIM"; "ılık" → "ilik" |
| Çengel ve kuyrukların kaybolması | "Ş" → "S", "ç" → "c", "ğ" → "g" |
| Harf eklenmesi veya tekrar | "Ücretsiz kargo" → "Ücrestsiz karrgo" |
| Uydurma kelime | Uzun cümlede anlamsız harf dizileri |

Resmî belgelerin hiçbiri Türkçe yazının doğru çıkacağını söylemiyor; Ideogram'ın belgesi aksanlı harflerin yanlış çıkabileceğini açıkça yazıyor. Bu yüzden varsayılan yol katmandır.

---

## 2. Varsayılan akış: yazısız üret, yazıyı katman olarak ekle

1. **İstemde yer aç:** "no text, no letters, no logos, empty space on the left third for a headline".
2. **Görseli üret ve seç.** Yazı istemediğin hâlde modelin koyduğu sahte harfleri, tabelaları veya logoları düzenleme (inpainting) ile veya tasarım aracında temizle.
3. **Türkçe başlığı ekle:** Canva, Figma veya kodla (HTML/CSS, Satori/Vercel OG, Remotion).
4. **Kontrol et:** deneme cümlesi, büyük harf, okunurluk (aşağıda).

**Ne zaman modele yazdırılabilir?** Kısa İngilizce bir kelime, marka adı veya Türkçe karakter içermeyen bir kelime (ör. "KAMPANYA") gerekiyorsa ve yazı tasarımın parçasıysa (neon tabela, ambalaj üstü yazı) denenebilir. Yine de her harfi kontrol et ve reklamda kullanmadan önce bir kişiye okut.

---

## 3. Yazı tipi seçimi

- Yazı tipinin şu harfleri içerdiğini kontrol et: **ç Ç ğ Ğ ı İ ö Ö ş Ş ü Ü**. ç, ö ve ü Unicode'un Latin-1 Ek bloğunda; ğ, Ğ, ı, İ, ş ve Ş ise Latin Genişletilmiş-A bloğunda yer alır. Yalnız temel Latin harflerini içeren yazı tiplerinde ğ, ı, İ ve ş eksik çıkar.
- **Deneme cümlesi** (Türkçenin bütün harflerini içerir):
  - Küçük: "Pijamalı hasta yağız şoföre çabucak güvendi."
  - Büyük: "PİJAMALI HASTA YAĞIZ ŞOFÖRE ÇABUCAK GÜVENDİ."
- Eksik harf, tarayıcıda veya tasarım aracında başka bir yazı tipiyle çizilir: satırda kalınlığı veya şekli farklı tek bir harf görürsün. Bunu küçük boyutta fark etmek zordur; denemeyi büyük puntoyla yap.
- Ekran yazı tiplerinde (display) "İ" noktasının büyük harf yüksekliğinde sıkışıp sıkışmadığına, "ğ" kuyruğunun alt satıra değip değmediğine bak.
- Marka dosyasında (`.agents/marka.md` veya `.agents/tasarim.md`) yazı tipi tanımlıysa önce o yazı tipinin Türkçe harflerini test et; eksikse aynı tarzda Türkçe harfleri olan bir yedek yazı tipi belirle ve dosyaya yaz.

---

## 4. Büyük-küçük harf

Türkçede iki ayrı i vardır: **i ↔ İ** ve **ı ↔ I**. İngilizce kuralla büyütülen "indirim" "INDIRIM" olur; doğrusu "İNDİRİM".

- **Tasarım aracında:** başlığı elle büyük harfle yazmak, aracın "büyük harf" düğmesine güvenmekten daha güvenlidir; düğmeyi kullandıysan sonucu oku.
- **JavaScript'te:** `toUpperCase()` değil `toLocaleUpperCase('tr-TR')` kullan. MDN'deki örnekte `"istanbul".toLocaleUpperCase("TR")` sonucu "İSTANBUL", İngilizce dil ayarıyla "ISTANBUL" ([MDN: toLocaleUpperCase](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/toLocaleUpperCase), İngilizce).
- **CSS'te:** `text-transform: uppercase` dile duyarlıdır ve dil `lang` özelliğinden okunur; Türkçe kural için öğede veya sayfada `lang="tr"` olmalı. MDN, dile özgü büyük-küçük harf desteğinin tarayıcıya göre değiştiğini de not ediyor ([MDN: text-transform](https://developer.mozilla.org/en-US/docs/Web/CSS/text-transform), İngilizce). Satori veya başka bir görsel üreticide CSS büyütmesine güvenme; metni kodda dil ayarlı büyüt.
- URL, slug ve teknik anahtarlardaki İ/ı tuzağı: `pazarlama:seo-denetimi` → `references/turkce-seo.md` ("Noktalı ve noktasız i").

---

## 5. Kodla Türkçe yazı katmanı (OG görseli örneği)

Vercel OG / Satori ile Türkçe başlıklı OG görseli üretirken yazı tipini açıkça yükle. Vercel'in belgesine göre yalnız `ttf`, `otf` ve `woff` desteklenir ve paket sınırı 500 KB'tır ([Vercel: OG Image Generation](https://vercel.com/docs/og-image-generation), İngilizce).

```tsx
// app/api/og/route.tsx — Next.js App Router örneği
import { ImageResponse } from 'next/og';
import { readFile } from 'node:fs/promises';
import { join } from 'node:path';

export async function GET(request: Request) {
  const { searchParams } = new URL(request.url);
  const baslik = searchParams.get('baslik') ?? 'Kış İndirimi Başladı';
  // Türkçe harfleri içeren yazı tipi dosyası projede durur
  const yaziTipi = await readFile(join(process.cwd(), 'assets/yazi-tipi-bold.ttf'));

  return new ImageResponse(
    (
      <div style={{ display: 'flex', width: '100%', height: '100%', alignItems: 'center',
                    padding: '60px', background: '#0f172a', color: 'white',
                    fontSize: 72, fontFamily: 'Marka' }}>
        {/* Büyük harf gerekiyorsa dil ayarlı dönüştür */}
        {baslik.toLocaleUpperCase('tr-TR')}
      </div>
    ),
    { width: 1200, height: 630, fonts: [{ name: 'Marka', data: yaziTipi, weight: 700 }] },
  );
}
```

Bu örnek yapıyı gösterir; kendi projendeki dosya yollarını ve güncel API'yi Vercel belgesinden kontrol et. Test için başlığa "İ, ı, Ğ, Ş" içeren bir cümle ver ("Pijamalı hasta yağız şoföre çabucak güvendi").

---

## 6. Görselde fiyat, sayı ve tarih

- **Fiyat:** "1.299,90 TL" veya "₺1.299,90" (binlik ayırıcı nokta, ondalık ayırıcı virgül). Bir görselde ikisini karıştırma.
- **Yüzde:** Türkçede yüzde işareti sayıdan önce gelir: "%30 indirim".
- **Tarih:** "14 Şubat" veya "14.02.2027"; ABD biçimi (02/14) kullanma.
- **Saat:** "23.59" veya "23:59".
- Görselde indirim, üstü çizili fiyat veya kampanya süresi varsa indirimli satış kuralları görsel için de geçerlidir: `pazarlama:pazarlama-mevzuati` → `references/indirim-ve-fiyat.md` (hukuki tavsiye değildir).
- Enflasyon nedeniyle fiyatlı görseller çabuk eskir; kampanya bittiğinde veya fiyat değiştiğinde görseli de güncelle ya da fiyatı görsele değil sayfaya yaz.

---

## 7. Türkçe alt metin

Alt metin, görseli göremeyen kişiye (ekran okuyucu kullanan) ve arama motoruna görselde ne olduğunu anlatır. Kurallar:

- Görselde ne olduğunu doğal Türkçeyle, kısa bir cümleyle anlat; "görsel", "resim", "fotoğraf" diye başlama.
- Ürünün ayırt edici özelliğini (renk, malzeme, model) yaz; anahtar kelimeyi doğal geçiyorsa kullan, doldurma.
- Karaktersiz yazım ("kirmizi canta") ekleme; Türkçe harflerle doğru yaz. Gerekçe: `pazarlama:seo-denetimi` → `references/turkce-seo.md`.
- Görselde okunması gereken bir yazı varsa (ör. kampanya bannerı) o yazıyı alt metne de koy.
- Yalnız süs olan görsellerde boş alt metin (`alt=""`) ver ki ekran okuyucu atlasın.

| Görsel | Zayıf alt metin | İyi alt metin |
|---|---|---|
| E-ticaret ürün görseli | "çanta çanta kadın çanta ucuz çanta" | "Kırmızı hakiki deri omuz çantası, altın rengi tokalı, önden görünüm" |
| Kampanya bannerı | "banner" | "Kış İndirimi: seçili montlarda %30 indirim, 15 Ocak'a kadar" |
| SaaS ürün ekran görüntüsü | "ekran görüntüsü" | "Fatura listesi ekranı: ödenmemiş üç fatura kırmızıyla işaretli" |
| Mobil uygulama görseli | "uygulama" | "Telefonda açık antrenman uygulaması, günlük adım hedefi yüzde 80 dolu" |
| Blog kapak görseli | "blog görseli" | "Masada dizüstü bilgisayar ve not defteri, ekranda satış grafiği" |
| Ekip fotoğrafı | "biz" | "Destek ekibinden dört kişi ofiste toplantı masası başında" (kişilerin izni alınmış olmalı) |
| Süs amaçlı desen | "arka plan" | `alt=""` |

`og:image:alt` için de aynı kural geçerlidir: altyazı değil, görselin tarifi ([ogp.me](https://ogp.me/), İngilizce).

---

## 8. Dosya adı

- Harf çevirili, küçük harf, tireyle ayrılmış: `kis-indirimi-mont-banner.webp`, `kirmizi-deri-omuz-cantasi-on.webp`.
- `IMG_4821.jpg`, `Ekran Resmi 2026-11-30.png`, `görsel_final_son.png` gibi adlar kullanma: boşluk, Türkçe karakter ve anlamsız sayı içerir.
- Harf çevirisi tablosu ve kurallar tek kaynakta: `pazarlama:seo-denetimi` → `references/turkce-seo.md` ("URL ve slug").

---

## 9. Yayından önce kontrol listesi

- [ ] Görseldeki her Türkçe harf doğru (ğ, ş, ı, İ, ç, ö, ü); büyük harflerde "İ" noktalı
- [ ] Yazı tipi deneme cümlesinden geçti; satırda farklı yazı tipiyle çizilmiş harf yok
- [ ] Yapay zekânın kendiliğinden koyduğu sahte yazı, tabela veya logo temizlendi
- [ ] Fiyat, yüzde ve tarih Türkçe biçimde; indirim varsa mevzuat bağlantısına bakıldı
- [ ] Hitap marka dosyasıyla aynı ("sen" mi "siz" mi)
- [ ] Yazı mobilde, gerçek görüntülenme boyutunda okunuyor
- [ ] Alt metin Türkçe ve görseli anlatıyor; dosya adı harf çevirili ve tireli
- [ ] Görselde tanınabilir kişi varsa izni kayıtlı; ekran görüntüsünde gerçek müşteri verisi yok
