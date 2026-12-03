# AEO ve GEO İçerik Kalıpları

Yanıt motorlarında ve yapay zekâ cevaplarında kaynak gösterilmeye uygun, yeniden kullanılabilir içerik blokları. Örnekler Türkçe yazılmıştır; içlerindeki marka, sayı, alıntı ve kaynaklar **yalnız biçimi göstermek içindir**, gerçek bilgi değildir. Yayımlamadan önce gerçek ve tarihli kaynaklarla değiştir.

---

## İçindekiler
- Yanıt motoru optimizasyonu (AEO) kalıpları (tanım, adım adım, karşılaştırma tablosu, artı/eksi, SSS, liste)
- Üretken motor optimizasyonu (GEO) kalıpları (istatistik, uzman alıntısı, otoriteli iddia, tek başına cevap, kanıt sandviçi)
- Bilgi ailesi dağıtım matrisi
- Alana özgü GEO taktikleri (teknoloji, sağlık, finans, hukuk, iş ve pazarlama)
- Sesli arama ve Türkçe soru biçimleri

## Yanıt motoru optimizasyonu (AEO) kalıpları

Bu kalıplar içeriğin öne çıkan snippet'lerde, AI Overviews'ta, sesli asistan cevaplarında ve cevap kutularında görünmesine yardım eder. Başlıkları kullanıcının soruyu yazdığı biçimde kur; karaktersiz yazımı (ör. "kapida odeme nedir") sayfaya koyma, yalnız istem testlerinde kullan (`pazarlama:seo-denetimi` → `references/turkce-seo.md`).

### Tanım bloğu

"[X] nedir?" soruları için.

```markdown
## [Terim] nedir?

[Terim], [tek cümlelik kısa tanım]. [Temel özellikleri anlatan 1-2 cümle]. [Neden önemli olduğu veya nasıl kullanıldığına dair kısa bağlam].
```

**Örnek (e-ticaret):**
```markdown
## Kapıda ödeme nedir?

Kapıda ödeme, siparişin bedelinin ürün teslim edilirken kargo görevlisine nakit veya kartla ödendiği ödeme yöntemidir. Satıcı, ödemeyi kargo firması aracılığıyla teslimattan sonra tahsil eder. Kartla internetten ödeme yapmak istemeyen müşteriler için güven sağlar; satıcı açısından ise ek hizmet bedeli ve teslim alınmayan sipariş riski taşır.
```

### Adım adım bloğu

"[X] nasıl yapılır?" soruları için. Liste snippet'lerine uygundur.

```markdown
## [Eylem/Hedef] nasıl yapılır?

[Süreci özetleyen 1 cümle]

1. **[Adım adı]:** [1-2 cümlelik net eylem]
2. **[Adım adı]:** [1-2 cümlelik net eylem]
3. **[Adım adı]:** [1-2 cümlelik net eylem]
4. **[Adım adı]:** [1-2 cümlelik net eylem]

[İsteğe bağlı: beklenen sonuç veya süre notu]
```

**Örnek (mobil uygulama):**
```markdown
## Uygulamada abonelik nasıl iptal edilir?

Aboneliği uygulamanın içinden değil, satın aldığın uygulama mağazasının abonelik ayarlarından iptal edersin.

1. **Mağaza ayarlarını aç:** iPhone'da Ayarlar'da adına dokun, Android'de Google Play'de profil simgesine dokun.
2. **Abonelikler bölümüne gir:** Etkin aboneliklerin listesi açılır.
3. **Uygulamayı seç:** Listeden [Uygulama Adı]'nı bul.
4. **İptal et:** "Aboneliği iptal et" düğmesine dokun ve onayla.

İptalden sonra ödediğin dönemin sonuna kadar özellikleri kullanmaya devam edersin.
```

(Menü adları mağaza güncellemeleriyle değişir; yayımlamadan önce güncel ekranlarla kontrol et. Abonelik iptali kuralları için `pazarlama:pazarlama-mevzuati` → `references/tuketici-ve-abonelik.md`, hukuki tavsiye değildir.)

### Karşılaştırma tablosu bloğu

"[X] mi [Y] mi?" soruları için. Tablo snippet'lerine uygundur.

```markdown
## [A seçeneği] mi [B seçeneği] mi? [Kısa açıklama]

| Özellik | [A seçeneği] | [B seçeneği] |
|---|---|---|
| [Ölçüt 1] | [Değer/Açıklama] | [Değer/Açıklama] |
| [Ölçüt 2] | [Değer/Açıklama] | [Değer/Açıklama] |
| [Ölçüt 3] | [Değer/Açıklama] | [Değer/Açıklama] |
| Kimin için | [Kullanım durumu] | [Kullanım durumu] |

**Kısacası:** [Farklı ihtiyaçlara göre 1-2 cümlelik öneri]
```

**Türkiye'deki kitle için:** Kendi sitende ürününü öne çıkaran karşılaştırma ticari reklamdır; tabloda rakibin adı, markası, logosu, ticaret unvanı ve diğer ayırt edici unsurları yer almaz. Sütunları rakip markalarına değil **seçenek türlerine** göre kur ("masaüstü programlar", "bulut tabanlı abonelikler"); "Seçenek A/B" yalnız okur rakibi tanıyamıyorsa. Yalnız isim ve logoyu gizlemek yetmez: tanınabilir bir tarif, renk veya benzersiz bir fiyat da rakibi ele verir. Özellikler aynı ihtiyaca yönelik, doğrulanabilir ve tipik olmalı; fiyat TL ve vergiler dâhil, tarihli; ölçülebilir üstünlük iddiası bağımsız kuruluş belgesi ister; rakip kötülenmez (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` bölüm 4; hukuki tavsiye değildir). Ayrıntılı örnek: [turkiye-karsilastirma-stratejisi.md](turkiye-karsilastirma-stratejisi.md).

**Örnek (kurgusal; değerler gerçek bilgi değildir):**
```markdown
## Kendi e-ticaret siten mi, pazaryeri mağazası mı?

| Ölçüt | Pazaryeri mağazası | Hazır e-ticaret altyapısıyla kendi siten |
|---|---|---|
| Başlangıç maliyeti | Düşük; mağaza açılışı çoğunlukla ücretsiz | Aylık altyapı ücreti, alan adı, tasarım |
| Satış başına maliyet | Kategoriye göre komisyon | Ödeme kuruluşu komisyonu |
| Müşteri verisi ve yeniden pazarlama | Sınırlı | Sende |
| Trafik | Pazaryerinin kendi trafiği | Kendin getirirsin (SEO, reklam) |
| Kimin için | Yeni başlayan, hızlı satış isteyen satıcı | Markasını ve müşteri ilişkisini kurmak isteyen satıcı |

**Kısacası:** İlk satışları hızla görmek için pazaryeri, marka ve müşteri verisi için kendi site; çoğu satıcı ikisini birlikte yürütür.
```

Rakip adlı tablo ("[Marka] vs [Rakip]") yalnız yurt dışı kitleye yazılan sayfalar için düşünülür; o ülkenin kuralları geçerlidir ve hukukçu onayı gerekir.

### Artı/eksi bloğu

Değerlendirme soruları için: "[X] alınır mı?", "[X] mantıklı mı?", "[X] güvenilir mi?"

```markdown
## [Konu]: artıları ve eksileri

[Değerlendirmenin bağlamını veren 1 cümle]

### Artıları

- **[Fayda]:** [Somut açıklama]
- **[Fayda]:** [Somut açıklama]

### Eksileri

- **[Sakınca]:** [Somut açıklama]
- **[Sakınca]:** [Somut açıklama]

**Sonuç:** [Öneri içeren, dengeli 1-2 cümle]
```

### SSS bloğu

Birçok sık sorusu olan konu sayfaları için.

```markdown
## Sık sorulan sorular

### [Kullanıcının yazdığı biçimde soru]?

[İlk cümlede doğrudan cevap]. [2-3 cümlelik destekleyici bağlam].

### [Kullanıcının yazdığı biçimde soru]?

[İlk cümlede doğrudan cevap]. [2-3 cümlelik destekleyici bağlam].
```

**SSS soruları için ipuçları:**
- Doğal soru biçimi kullan ("Siparişimi nasıl iade ederim?" gibi; "İade işlemi nasıl gerçekleştirilir?" gibi resmî kalıplar değil)
- Soru kelimeleri ve ekleri: ne, nasıl, neden, ne zaman, nerede, kim, hangi, ne kadar, -mı/-mi
- Google'daki "Diğer kullanıcılar şunları da sordu" kutusundaki soruları, site içi arama kayıtlarını, müşteri hizmetleri ve WhatsApp sorularını kaynak al
- Cevapları 50-100 kelimede tut
- Google SSS zengin sonucunu artık göstermiyor; SSS bölümünün değeri okur ve alıntılanabilirlik içindir, işaretleme için `pazarlama:yapisal-veri`

### Liste bloğu

"En iyi [X]", "[sayı] [X] önerisi", "[X] için [sayı] yol" soruları için.

**Kendini öven listeler için uyarı:** Kendi "en iyi [kategori]" rehberinde kendini birinci sıraya koymak, sayfanın kaynak gösterilmesini markanın tavsiye edilmesinden çok daha güvenilir biçimde sağlar; yeni markalarda yapay zekâ cevapları rehberdeki rakip adlarını alıp onları önerebilir. Bunları ölçekli üretmeden önce [kaynak-ve-tavsiye.md](kaynak-ve-tavsiye.md) dosyasını oku. ChatGPT'de liste biçiminin gerilemesi için [bicim-oynakligi.md](bicim-oynakligi.md).

**Türkiye'deki kitle için:** Kendi sitende kendi ürününü içeren bir "en iyi X" listesi ticari reklamdır ve rakip adı geçemez. Liste öğeleri markalar değil, **seçim ölçütleri, yöntemler veya seçenek türleri** olur ("Ön muhasebe programı seçerken 8 ölçüt", "Kargo maliyetini düşürmenin 5 yolu"). E-ticaret satıcısının kendi sattığı farklı markaların ürünlerini karşılaştırması ayrı bir durumdur: `pazarlama:karsilastirma-sayfalari` (kitleye göre notlar). Sıralama veya puan veriyorsan ölçütü sayfada açıkla; ücretli yerleşim varsa "Reklam" ibaresi gerekir (`pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` bölüm 3 ve 10; hukuki tavsiye değildir). Listeyi kategori seçim rehberine dönüştürme tablosu: [turkiye-karsilastirma-stratejisi.md](turkiye-karsilastirma-stratejisi.md).

```markdown
## [Amaç] için [sayı] [öğe] önerisi

[Bağlamı ve seçim ölçütlerini veren 1-2 cümle]

### 1. [Öğe adı]

[Neden listede olduğu; 2-3 cümle, somut faydalarla]

### 2. [Öğe adı]

[Neden listede olduğu; 2-3 cümle, somut faydalarla]
```

---

## Üretken motor optimizasyonu (GEO) kalıpları

Bu kalıplar ChatGPT, Claude, Perplexity ve Gemini gibi asistanlarda kaynak gösterilmeye yöneliktir. Örnekler yalnız biçimi gösterir: içlerindeki sayılar, alıntılar ve kaynaklar kaynak gösterilebilir bilgi değildir.

### Princeton GEO çalışması

Princeton GEO çalışması (Aggarwal ve ark., KDD 2024; GEO-bench) dokuz optimizasyon yöntemini karşılaştırdı. Aşağıdaki oranlar orijinal paketin makalenin Tablo 1'inden türettiği, iyileştirilmemiş temel çizgiye göre görünürlük artışlarıdır. Çalışma İngilizce sorgularla yapıldı; Türkçede aynı etki doğrulanmadı.

| Yöntem | Görünürlük etkisi | Nasıl uygulanır |
|---|:---:|---|
| **Alıntı ekle** | +%41 | Adı ve ünvanı belli uzman alıntısı |
| **İstatistik ekle** | +%31 | Kaynaklı, belirli sayılar |
| **Akıcılık** | +%28 | Okunabilirlik ve akış |
| **Kaynak göster** | +%27 | Bağlantılı, otoriteli kaynaklar |
| **Alan terimleri** | +%18 | Alana özgü terimler |
| **Kolay anlaşılırlık** | +%14 | Karmaşık kavramı sadeleştirme |
| **Otoriteli ton** | +%10 | Gösterilmiş uzmanlıkla yazma |
| **Kelime çeşitliliği** | +%6 | Daha zengin kelime dağarcığı |
| ~~Anahtar kelime doldurma~~ | **-%8** | **Görünürlüğü düşürür** |

Orijinal pakete göre en iyi bileşim akıcılık ile istatistiğin birlikte kullanılması. Sıra da önemli: aynı çalışmada kaynak göstermek beşinci sıradaki bir sitenin görünürlüğünü yaklaşık %115 artırırken en üst sıradaki sitelerinkini yaklaşık %30 düşürdü.

### İstatistik bloğu

Orijinal paketin aktardığına göre Princeton GEO çalışmasında (KDD 2024) istatistik eklemek görünürlüğü yaklaşık %31 artırdı (İngilizce sorgular). Her zaman kaynak ver.

```markdown
[İddia]. [Kaynak/Kurum]'un [tarih] verisine göre [sayı ve dönem içeren istatistik]. [Bunun neden önemli olduğu].
```

**Örnek (gerçek veri değildir):**
```markdown
Küçük işletmelerde e-faturaya geçiş hızlanıyor. [Kurum]'un [AAAA] raporuna göre [sayı] işletme son bir yılda e-faturaya geçti. Bu, muhasebe yazılımı seçerken e-fatura entegrasyonunu ilk ölçütlerden biri yapıyor.
```

Türkiye verisi için TÜİK, BDDK, BTK, Ticaret Bakanlığı gibi resmî kaynaklara ve sektör derneklerinin raporlarına bağlantı ver; tarihini yaz.

### Uzman alıntısı bloğu

Adı belli uzman atfı güvenilirlik ekler ve kaynak gösterilme olasılığını artırır.

```markdown
"[Uzmanın doğrudan sözü]," diyor [Uzman adı], [Kurum]'da [Ünvan]. [1 cümlelik bağlam veya yorum].
```

**Örnek (gerçek alıntı değildir):**
```markdown
"Müşterilerin çoğu kargo ücretini ödeme adımında ilk kez görünce sepeti bırakıyor," diyor [Ad Soyad], [Mağaza Adı]'nda e-ticaret müdürü. Bu yüzden kargo bilgisini ürün sayfasında göstermek terk oranını düşürebilir.
```

Alıntı gerçek bir kişiden, izniyle ve söylediği biçimde alınmalı; uydurma veya izinsiz alıntı kullanma.

### Otoriteli iddia bloğu

İddiaları kaynağıyla birlikte, kolay alıntılanacak biçimde kur.

```markdown
[Konu] [net, belirli iddia]. [Kaynak], [destekleyen kanıtı] [doğruluyor/bildiriyor/buldu]. Bu, [sonuç veya eylem] anlamına geliyor.
```

**Örnek:**
```markdown
Google'ın yapay zekâ özelliklerinde görünmek için özel bir işaretleme gerekmez. Google'ın Search Central belgeleri, AI Overviews ve AI Mode için ek teknik şart olmadığını, sayfanın dizinde ve snippet ile gösterilmeye uygun olmasının yeterli olduğunu söylüyor. Bu, emeğin önce temel SEO'ya ve içeriğin kalitesine gitmesi gerektiği anlamına geliyor.
```

### Tek başına cevap bloğu

Yapay zekânın doğrudan çekebileceği, bağlamsız anlaşılan cümleler.

```markdown
**[Konu/Soru]:** [Ek bağlam olmadan anlaşılan eksiksiz cevap; 2-3 cümlede belirli ayrıntı, sayı veya örnek.]
```

**Örnek (gerçek veri değildir):**
```markdown
**Ücretsiz kargo eşiği nasıl belirlenir:** Ücretsiz kargo eşiği genellikle ortalama sepet tutarının biraz üstüne konur ki müşteri eşiği geçmek için bir ürün daha eklesin. [Mağaza Adı], eşiği ortalama sepetin yaklaşık %20 üstüne koyduğunda ortalama sepet tutarının [oran] arttığını gördü. Eşiği değiştirmeden önce kargo maliyetini ve marjı birlikte hesapla.
```

### Kanıt sandviçi bloğu

İddiayı kanıtla sararak en yüksek güvenilirliği sağla.

```markdown
[Açılış iddiası].

Bunu destekleyen kanıtlar:
- [Kaynaklı veri 1]
- [Kaynaklı veri 2]
- [Kaynaklı veri 3]

[Kanıtı uygulanabilir bir sonuca bağlayan kapanış cümlesi].
```

---

## Bilgi ailesi dağıtım matrisi

Motorlar cevap vermeden önce istemi birkaç arka plan aramasına dönüştürür; istem tavsiye istese bile bu aramalar çoğu zaman düz bilgi sorgularıdır. Orijinal paketin aktardığına göre Profound'un 10.000 istemi 14 gün izlediği çalışmada ChatGPT, Perplexity ve Copilot cevap başına kabaca 1,4-2 arama yaptı; ama tekrarlanan çalıştırmalarda ChatGPT'nin arama sorgularının %91'i, Perplexity'nin %14'ü, Copilot'un %47'si benzersizdi (Profound, Nisan 2026; gözlemsel, satıcı araştırması). Birebir sorgu metinleri tekrarlanmaz; içeriği altlarındaki sabit **bilgi ailelerine** göre planla.

1. **Bir istem ailesi seç:** kitlesi, satın alma aşaması, motoru, pazarı ve dili ile.
2. **Dağıtım sorgularını listele.** Varsa gözlenmiş sorguları kullan (ChatGPT'nin arka plan sorgularını çıkarma yöntemi: [bicim-oynakligi.md](bicim-oynakligi.md)). Yoksa çıkarım yap ve her çıkarımı varsayım diye işaretle. Türkçe istemlerde motorun arka planda İngilizce sorgu da yapıp yapmadığına bak.
3. **İşi bilgi ailelerine böl:** varlıklar ve kategori terimleri, bilgi alt soruları, karşılaştırma ölçütleri, kısıtlar (fiyat, uyumluluk, konum, güncellik) ve bunları kesinleştiren kanıtlar (standartlar, tanımlar, yorumlar, birincil veri).
4. **Matrisi doldur**, her bilgi ailesi için bir satır:

| Bilgi ailesi | Gözlenmiş mi, çıkarım mı | Alıcının ihtiyacı | Bugünkü en iyi kaynak | Rakip kaynağı | Bizim sahip sayfamız | Açık |
|---|---|---|---|---|---|---|
| 10 kullanıcılık fiyat | Gözlenmiş | 10 kullanıcıda aylık maliyet, yıllık indirim, KDV dâhil mi | Üçüncü taraf inceleme (geçen yılın fiyatları) | Rakibin fiyat sayfası | /fiyatlar | Kullanıcı başı fiyat metinde yazmıyor |
| e-Fatura entegrasyonu | Çıkarım | Hangi entegratörlerle çalıştığı | Yok | Rakibin entegrasyon sayfası | /entegrasyonlar | Sayfada yalnız logolar var, metin yok |
| Kargo ve iade süresi (e-ticaret) | Gözlenmiş | Kaç günde kargoya verildiği, iade koşulları | Pazaryeri mağaza sayfası | Rakibin SSS sayfası | /kargo-ve-iade | Süre yalnız görselde yazıyor |

5. **Her bilginin tek bir sahip sayfası olsun.** Yeni sayfa açmadan önce mevcut sayfayı iyileştir veya birleştir; yeni sayfayı yalnız gerçek bir bilgi açığı varsa aç. Güçlü bir sayfa birkaç bilgi ailesini cevaplayabilir. Her dağıtım sorgusu için kapı sayfası (doorway page) kurma.
6. **Tekrarlanan çalıştırmalarda ve motorlarda yeniden test et.** Her seferinde farklı getirme yolu bekle; bilgi ailesinin senin sayfandan cevaplanıp cevaplanmadığına göre değerlendir.

Güvenmeden önce doğrulanacak motor eğilimleri (orijinal pakete göre): ChatGPT kelime dağarcığında ve komşu sorularda geniş dolaşır; Perplexity istemin kendi terimlerine yakın kalır; Copilot istemleri kısa, arama tarzı sorgulara sıkıştırır.

*Profound'un MIT lisanslı ai-retrieval-fanout-mapper skill'inden ve Nisan 2026 çalışmasından uyarlanmıştır (yeniden ifade edilip düzenlenerek, atıfla).*

---

## Alana özgü GEO taktikleri

Farklı içerik alanları farklı otorite işaretlerinden yararlanır.

### Teknoloji içeriği
- Teknik doğruluğa ve doğru terimlere önem ver
- Yazılım ve araçlarda sürüm numarası ve tarih yaz
- Resmî belgelere bağlantı ver
- Gerekirse kod örneği ekle

### Sağlık içeriği
- Hakemli çalışmalara yayın bilgileriyle atıf yap
- Uzman ünvanlarını yaz (Dr., Uzm. Dr., Dyt., Fzt. vb.)
- Çalışmanın sınırlarını ve bağlamını belirt
- "Son inceleme" tarihi ekle
- Sağlık Bakanlığı ve TİTCK gibi resmî kaynaklara bağlantı ver; sağlık beyanlı reklam kuralları sıkıdır, `pazarlama:pazarlama-mevzuati` → `references/reklam-ve-etkileyici.md` (hukuki tavsiye değildir)

### Finans içeriği
- SPK, BDDK, TCMB gibi düzenleyici kurumlara başvur
- Belirli sayıları dönemiyle yaz
- Bilginin eğitim amaçlı olduğunu, yatırım tavsiyesi olmadığını belirt
- Tanınmış finans kurumlarına atıf yap

### Hukuk içeriği
- Kanun ve yönetmeliklere adıyla atıf yap (mevzuat.gov.tr, Resmî Gazete)
- Hangi ülke hukukundan söz ettiğini açıkça yaz
- Hukuki tavsiye olmadığını belirt
- Bir uzmana danışılması gereken durumları söyle

### İş ve pazarlama içeriği
- Ölçülebilir sonuçlu vaka çalışmaları ekle
- Sektör araştırmalarına ve raporlarına başvur
- Yüzde değişimleri dönemiyle yaz
- Alanında tanınmış uzmanlardan, izinli ve doğru alıntı yap

---

## Sesli arama ve Türkçe soru biçimleri

Sesli sorgular ve sohbet istemleri konuşma diliyle, soru biçiminde yazılır.

### Türkçe soru biçimleri
- "... nedir?"
- "... nasıl yapılır?" / "Nasıl ... yaparım?"
- "... nerede bulunur?" / "En yakın ... nerede?"
- "Neden ...?"
- "Ne zaman ...?"
- "... kimdir?"
- "Hangi ... daha iyi?" / "... mı ... mı?"
- "... ne kadar?"
- "... güvenilir mi?"

### Sesli aramaya uygun cevap yapısı
- Doğrudan cevapla başla (ideali 30 kelimenin altında)
- Doğal, konuşma diliyle yaz
- Uzman kitle hedeflemiyorsan jargondan kaçın
- Uygunsa yerel bağlam ekle (şehir, ilçe, çalışma saatleri)
- Tek bir sesli cevap olarak okunabilecek biçimde kur
