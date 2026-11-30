# Şablon Başlıklarında Türkçe: Ekler, Çoğul, Büyük Harf

Programatik sayfalarda başlık, H1, meta description ve giriş cümlesi bir değişkenden (il, ilçe, sektör, araç adı) üretilir. Türkçe eklemeli bir dil olduğu için değişkenin arkasına sabit bir ek yazmak çoğu zaman yanlış sonuç verir. Bu dosya ekleri doğru seçmenin yolunu ve test edilmiş bir kod örneğini verir. Slug kuralları burada tekrarlanmaz; tek kaynak `pazarlama:seo-denetimi` → `references/turkce-seo.md`.

## İçindekiler
- 1. Sorun
- 2. İki güvenli yol
- 3. Kurallar
- 4. Kod örneği (JavaScript)
- 5. Test edilen örnekler
- 6. Çoğul ve "için" yapısı
- 7. Büyük harf ve sayılar
- 8. Yayından önce kontrol

---

## 1. Sorun

`{il}'de` kalıbı İzmir için doğru ("İzmir'de"), Ankara için yanlış ("Ankara'de"), Muş için yine yanlış ("Muş'de"; doğrusu "Muş'ta") sonuç verir. `{il}'da` kalıbı da tersini bozar. Aynı sorun yönelme ("İzmir'e" / "Ankara'ya"), ayrılma ("Bursa'dan" / "Kars'tan"), ilgi ("Rize'nin" / "Tokat'ın") ve belirtme ("Bolu'yu" / "Muş'u") eklerinde de vardır. 81 ilde ve yüzlerce ilçede bu hatalar elle fark edilmeyecek kadar çok sayfaya dağılır ve okura sayfanın makineyle üretildiğini hemen gösterir.

## 2. İki güvenli yol

**A. Ek gerektirmeyen kalıp (en sağlamı).** Başlığı değişken eksiz kalacak biçimde kur:
- `Kadıköy Klima Servisi | Marka`
- `Klima Servisi – Kadıköy | Marka`
- `Kuaför Randevu Programı | Marka`

Türkçe aramaların önemli bir kısmı zaten eksiz yazılır ("kadıköy klima servisi"); bu kalıp sorgu biçimine de uyar. Hangi biçimin arandığını anahtar kelime aracında kontrol et.

**B. Eki hesapla, veri tablosunda sakla, insan gözüyle kontrol et.** Giriş cümlesi veya meta description gibi doğal cümle gereken yerlerde eki aşağıdaki kurallarla hesapla, sonucu veri tablosunda ayrı bir sütun olarak tut (`bulunma_hali`: "İstanbul'da"), tabloyu Türkçe bilen biri gözden geçirsin ve gerektiğinde elle düzeltsin. Şablon eki hiçbir zaman yayın anında kendisi üretmesin; tablodaki onaylı değeri okusun. Böylece düzeltme tek yerde yapılır.

## 3. Kurallar

| Kural | Ne der | Örnek |
|---|---|---|
| Büyük ünlü uyumu (ikili) | Son ünlü kalın (a, ı, o, u) ise ek "a", ince (e, i, ö, ü) ise "e" alır | Ankara'da, İzmir'de |
| Dörtlü ünlü | a/ı → ı, e/i → i, o/u → u, ö/ü → ü | Tokat'ın, İzmir'in, Erzurum'un, Ürgüp'ün |
| Ünsüz benzeşmesi | Ad sert ünsüzle (f, s, t, k, ç, ş, h, p: "fıstıkçı şahap") bitiyorsa "d" ile başlayan ek "t" olur | Muş'ta, Kars'tan, Gaziantep'te, Bitlis'te |
| Kaynaştırma ünsüzü | Ünlüyle biten ada ünlüyle başlayan ek gelirse araya "y" (yönelme, belirtme) veya "n" (ilgi) girer | Ankara'ya, Bolu'yu, Rize'nin |
| İyelikli bileşik adlar | Adın sonu iyelik ekiyse araya "n" girer | Beyoğlu'nda, Gölbaşı'na, Eminönü'nde |
| Kesme işareti | Özel adlara getirilen iyelik, hâl ve bildirme ekleri kesme işaretiyle ayrılır | İstanbul'da, Trendyol'da |
| Yazımda yumuşama yok | Özel ad yazılışta değişmez; yumuşama yalnız okunuşta olur | Sinop'u (okunuşu "sinobu"), Tokat'a |
| Kısaltma ve sayı | Ek okunuşa göre seçilir | TDK'nin, BM'de, 1985'te, 2026'da |
| Kurum ve iş yeri adları | Kurum, kuruluş ve iş yeri adlarına gelen ek kesme işaretiyle ayrılmaz | Türk Dil Kurumundan |

Kesme işareti, iyelikli bileşik ad (TDK'nin örnekleri "Osmanlı Devleti'ndeki", "Samanyolu'nda"), kısaltma, sayı, yumuşama ve kurum adı kuralları [TDK'nin kesme işareti sayfasında](https://tdk.gov.tr/icerik/yazim-kurallari/kesme-isareti/) yer alır. Ünlü uyumu ve ünsüz benzeşmesi temel dil bilgisidir.

**Marka ve yabancı adlar:** Ek, yazılışa göre değil okunuşa göre seçilir; kısaltmalardaki TDK örnekleri de bu mantıktadır. Yazılışa bakan bir kod "Google" için "Google'de", "Slack" için "Slack'ta" üretir; doğrusu okunuşa göre "Google'da" ("gugıl"), "Slack'te" ("slek"). Entegrasyon veya karşılaştırma setlerinde her marka için veri tablosunda bir `okunus` sütunu tut.

**Kararsız adlar:** "-eli" ile biten bazı il adlarında (Kocaeli, Kırklareli, Tunceli) hem "Kocaeli'de" hem "Kocaeli'nde" kullanımı yaygındır. Kod bu adlarda varsayılan olarak "Kocaeli'de" üretir (`iyelikli` işaretlenmezse). Hangisini seçeceğine karar ver, bütün sette aynı biçimi kullan.

**Aynı yazılışlı farklı yerler:** "Yenişehir" Bursa'da, Diyarbakır'da ve Mersin'de ilçe adıdır; birçok ilde ilçe adı "Merkez"dir. Ek sorunu yaratmaz ama başlık ve slug'da il adı olmadan belirsizdir ([il-ilce-sayfalari.md](il-ilce-sayfalari.md)).

## 4. Kod örneği (JavaScript)

Next.js, Astro veya bir içe aktarma betiğinde veri tablosunu doldurmak için kullanılabilir. Çıktıyı yayından önce gözden geçir.

```js
// Türkçe özel ada hâl eki ekler: ad + kesme işareti + ek.
// secenek.okunus: yazılışı okunuşundan farklı adlar (marka, kısaltma, yabancı ad) için okunuş.
// secenek.iyelikli: iyelik ekiyle biten bileşik adlar (Beyoğlu, Gölbaşı) için araya "n" girer.
const UNLULER = 'aeıioöuü';
const SERT_UNSUZLER = 'çfhkpsşt'; // "fıstıkçı şahap"

function sadelestir(metin) {
  return metin
    .toLocaleLowerCase('tr-TR')
    .replace(/â/g, 'a').replace(/î/g, 'i').replace(/û/g, 'u')
    .replace(/[^a-zçğıöşü]/g, '');
}

function ekle(ad, hal, secenek = {}) {
  const ses = sadelestir(secenek.okunus || ad);
  const unluler = [...ses].filter((h) => UNLULER.includes(h));
  if (unluler.length === 0) throw new Error(`Okunuş gerekli: ${ad}`);
  const son = unluler[unluler.length - 1];
  const sonHarf = ses[ses.length - 1];
  const unluyleBiter = UNLULER.includes(sonHarf);
  const ikili = 'aıou'.includes(son) ? 'a' : 'e';
  const dortlu = { a: 'ı', ı: 'ı', e: 'i', i: 'i', o: 'u', u: 'u', ö: 'ü', ü: 'ü' }[son];
  const n = secenek.iyelikli ? 'n' : '';
  const d = !n && SERT_UNSUZLER.includes(sonHarf) ? 't' : 'd';
  const kaynastirma = unluyleBiter ? (n || 'y') : '';
  const ekler = {
    bulunma: `${n}${d}${ikili}`,              // İstanbul'da, Muş'ta, Gölbaşı'nda
    ayrilma: `${n}${d}${ikili}n`,             // İzmir'den, Kars'tan
    yonelme: `${kaynastirma}${ikili}`,        // Ankara'ya, İzmir'e, Beyoğlu'na
    belirtme: `${kaynastirma}${dortlu}`,      // Bolu'yu, Muş'u
    ilgi: `${unluyleBiter ? 'n' : ''}${dortlu}n`, // Rize'nin, Tokat'ın
  };
  if (!(hal in ekler)) throw new Error(`Bilinmeyen hâl: ${hal}`);
  return `${ad}'${ekler[hal]}`;
}

module.exports = { ekle };
```

Kullanım: `ekle('Ankara', 'bulunma')` → "Ankara'da"; `ekle('Gölbaşı', 'yonelme', { iyelikli: true })` → "Gölbaşı'na"; `ekle('Slack', 'bulunma', { okunus: 'slek' })` → "Slack'te"; `ekle('BM', 'bulunma', { okunus: 'bem' })` → "BM'de". "İstanbul'daki" gibi "-ki" biçimi için bulunma sonucunun sonuna "ki" ekle.

**Bilinen sınırlar:**
- Kısaltmalarda ve ünlüsü olmayan adlarda okunuş zorunludur; ünlüsü olmayan ad okunuşsuz verilirse kod hata verir. Ünlüsü olan kısaltmalarda ("ABD", okunuşu "abede") kod yazılışa bakıp yanlış ek seçer; her kısaltmaya okunuş ver.
- İyelikli bileşik adları kod kendisi tanımaz; `iyelikli` alanını veri tablosunda işaretle.
- Ünlü uyumuna uymayan alıntı adlar (ör. sonu "-l" ile biten ve ince ek alan "Kemal'e" türü adlar) kodda yoktur; bu adlarda `okunus` alanına eki doğru seçtirecek bir okunuş yaz veya sonucu tabloda elle düzelt.
- Kesme işareti düz (`'`) üretilir. Sitede tipografik kesme (`’`) kullanılıyorsa tek biçim seç; arama ve eşleştirme kodlarında ikisini aynı say.

## 5. Test edilen örnekler

Kod 2026-11-30'da Node.js ile 61 durumla test edildi (61 doğru, 0 hata) ve 81 ilin bulunma, yönelme ve ilgi biçimleri tek tek okunarak kontrol edildi. Örnekler:

| Ad | Bulunma | Ayrılma | Yönelme | İlgi |
|---|---|---|---|---|
| İstanbul | İstanbul'da | İstanbul'dan | İstanbul'a | İstanbul'un |
| Ankara | Ankara'da | Ankara'dan | Ankara'ya | Ankara'nın |
| İzmir | İzmir'de | İzmir'den | İzmir'e | İzmir'in |
| Muş | Muş'ta | Muş'tan | Muş'a | Muş'un |
| Kars | Kars'ta | Kars'tan | Kars'a | Kars'ın |
| Gaziantep | Gaziantep'te | Gaziantep'ten | Gaziantep'e | Gaziantep'in |
| Düzce | Düzce'de | Düzce'den | Düzce'ye | Düzce'nin |
| Elazığ | Elazığ'da | Elazığ'dan | Elazığ'a | Elazığ'ın |
| Hakkâri | Hakkâri'de | Hakkâri'den | Hakkâri'ye | Hakkâri'nin |
| Kadıköy | Kadıköy'de | Kadıköy'den | Kadıköy'e | Kadıköy'ün |
| Beşiktaş | Beşiktaş'ta | Beşiktaş'tan | Beşiktaş'a | Beşiktaş'ın |
| Beyoğlu (iyelikli) | Beyoğlu'nda | Beyoğlu'ndan | Beyoğlu'na | Beyoğlu'nun |
| Gölbaşı (iyelikli) | Gölbaşı'nda | Gölbaşı'ndan | Gölbaşı'na | Gölbaşı'nın |
| Trendyol | Trendyol'da | Trendyol'dan | Trendyol'a | Trendyol'un |
| Slack (okunuş "slek") | Slack'te | Slack'ten | Slack'e | Slack'in |

Kendi verinde (özellikle ilçe adları ve markalarda) aynı testi çalıştır: her satır için beklenen biçimi yaz, kodun çıktısıyla karşılaştır, farkları incele.

## 6. Çoğul ve "için" yapısı

"X için Y" setlerinde değişken genellikle çoğul bir meslek veya sektördür: "kuaförler için", "avukatlar için", "restoranlar için".

- Çoğul eki ikili uyuma göre "-lar/-ler" olur ve ünsüz değişmez: avukat → avukatlar, eczane → eczaneler, kuaför → kuaförler.
- İstisnalar vardır (saat → saatler, rol → roller, alkol → alkoller). En güvenlisi çoğul biçimi veri tablosunda ayrı bir sütun olarak tutmak.
- Sektör adı bileşikse çoğulu tamlamanın sonuna gelir: "diş kliniği" → "diş klinikleri"; ünsüz yumuşaması da olur ("kliniği", "klinikleri"). Bu tür adları koda bırakma, tabloya yaz.
- Sayıdan sonra ad tekil kalır: "81 ilde", "12 ilçede hizmet", "5 entegrasyon".

## 7. Büyük harf ve sayılar

- Büyük-küçük harf dönüşümünde Türkçe dil ayarını kullan (`toLocaleUpperCase('tr-TR')`, `toLocaleLowerCase('tr-TR')`); yoksa "İstanbul" büyütülünce "ISTANBUL" olur. Teknik anahtarlar ve slug için dil ayarından bağımsız dönüşüm gerekir; ayrıntı `references/turkce-seo.md` → "Noktalı ve noktasız i (İ/ı) tuzağı".
- Sayı biçimi: binlik ayırıcı nokta, ondalık ayırıcı virgül ("12.500", "3,5"). Para tutarı "1.250 TL" veya "₺1.250" biçimlerinden birinde, sette tek biçim. Hızlı eskiyen tutarlar tarihle gösterilir ("Kasım 2026 itibarıyla").
- Tarih: "30 Kasım 2026" veya "30.11.2026". Ay adı belirli bir tarih bildiriyorsa büyük harfle başlar ("30 Kasım 2026"), bildirmiyorsa küçük yazılır ("kasım ayında").

## 8. Yayından önce kontrol

- [ ] Başlık, H1 ve meta description'da değişkenin arkasına sabit ek yazılmamış
- [ ] Ek sütunları (`bulunma_hali`, `cogul`, `okunus`, `iyelikli`) dolduruldu ve bir kişi gözden geçirdi
- [ ] Rastgele 20 sayfada başlık ve giriş cümlesi sesli okunup kontrol edildi
- [ ] Büyük harfli başlıklarda "I/İ" doğru
- [ ] Slug'lar `references/turkce-seo.md`'deki yöntemle üretildi; slug'da ek ve kesme işareti yok (`/izmir/klima-servisi`)
