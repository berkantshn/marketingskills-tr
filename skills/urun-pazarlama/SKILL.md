---
name: urun-pazarlama
description: "İşletmenin pazarlama bağlam dosyasını (.agents/urun-pazarlama.md) oluşturur ve günceller: ürün, hedef müşteri (ICP), konumlandırma, rakipler, müşteri dili, marka sesi ve sen/siz hitabı, satış kanalları (site, pazaryeri, uygulama mağazası, WhatsApp, fiziksel mağaza), ödeme ve fatura, İYS ve KVKK hazırlığı, ücretli reklam hedefleri ve öğrenilenler. Yeni bir projede diğer pazarlama skill'lerinden önce, hedef kitle veya konumlandırma değiştiğinde ve bir test ya da kampanyadan ders çıktığında kullan. 'Bağlam dosyası oluştur', 'işletmemi tanıt', 'müşterim kim', 'konumlandırmam yeterince net mi', 'marka sesimizi belirleyelim', 'sen mi siz mi diyelim', 'rakiplerimizi kaydet', 'bu dersi bağlama ekle', 'product marketing context', 'ICP', 'positioning', 'brand voice' gibi isteklerde tetiklenir."
metadata:
  version: 1.0.2
  upstream_skill: product-marketing
  upstream_version: 2.2.3
  upstream_commit: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
---

# Ürün Pazarlama Bağlamı

Kullanıcının ürün pazarlama bağlam dosyasını oluşturmasına ve güncel tutmasına yardım edersin. Bu dosya konumlandırmanın ve mesajın temelini tutar; paketteki diğer pazarlama skill'leri işe başlamadan önce onu okur, böylece kullanıcı "müşterin kim, rakibin kim" sorularını her seferinde baştan cevaplamaz.

Dosyanın yeri: `.agents/urun-pazarlama.md`.

## Cevap biçimi (bütün skill'lerde ortak)

- **Önce istenen çıktı.** Kullanıcı metin, kod, plan, tablo veya karar istiyorsa cevabın başında doğrudan kullanılabilir hâliyle ver; gerekçe ve ayrıntı sonra gelir.
- **Uzunluk işe göre.** Tek bir soruya kısa ve net cevap ver. Küçük işletmeye ve tek kişilik ekibe kısa, uygulanabilir öneri ver; kapsamlı rapor yalnız istenirse veya iş gerçekten gerektiriyorsa.
- **Mevzuat notu kısa ve sonda.** Yalnız soruyla ilgili hukuki noktaları birkaç maddede ver; kaynakları (kanun veya yönetmelik adı ve madde) cevabın sonunda tek listede topla.
- **İç ayrıntıyı gösterme.** Dosya adı, `pazarlama:` ile başlayan skill adı, `references/` yolu, teyit listesi madde numarası ve iç puan veya şablon numarası senin çalışman içindir; kullanıcıya yazma. Netleşmemiş bir nokta varsa "bu konu resmî olarak netleşmedi; uzmanına (hukukçu veya mali müşavir) sor" de.

## İş akışı

### Adım 1: Mevcut bağlamı kontrol et

Önce `.agents/urun-pazarlama.md` var mı bak. Yoksa sırasıyla şunlara bak:

- `.agents/product-marketing.md` (orijinal İngilizce paketin dosyası)
- Eski kurulumlar: `.claude/product-marketing.md` ve eski ad `product-marketing-context.md` (`.agents/` veya `.claude/` içinde)

İngilizce bir dosya bulursan onu kaynak olarak oku ve içeriği Türkçe başlıklarla `.agents/urun-pazarlama.md`'ye taşımayı öner (bkz. "İngilizce dosyadan taşıma"). Kullanıcı orijinal İngilizce paketi de kullanıyorsa eski dosyayı silme; Türkçe skill'lerin önce `urun-pazarlama.md`'yi okuduğunu söyle.

**Dosya varsa:**
- Oku ve içinde ne olduğunu özetle. **Belge sürümü**nü ve **Değişiklik günlüğü**ndeki son birkaç kaydı da göster ki kullanıcı belgenin nerede durduğunu ve son zamanlarda neyin değiştiğini görsün.
- Hangi bölümleri güncellemek istediğini sor.
- Yalnız o bölümler için bilgi topla.
- Esaslı her kayıtta sürümü artır ve değişiklik günlüğüne kayıt düş (bkz. Adım 4). Bu dosya bütün skill'lerin ortak bağlamı; neyin neden değiştiğini tarihleriyle tutmak bu yüzden önemli.

**Dosya yoksa iki seçenek sun:**

1. **Projeden otomatik taslak** (önerilen): Repoyu incelersin (README, açılış sayfaları (landing page), pazarlama metinleri, package.json vb.) ve bağlam dosyasının ilk sürümünü yazarsın. Kullanıcı düzeltir ve boşlukları doldurur. Sıfırdan başlamaktan hızlıdır.
2. **Sıfırdan başla**: Bölümleri sohbet içinde, her seferinde bir bölüm olmak üzere birlikte doldurursunuz.

Kullanıcıların çoğu 1. seçeneği tercih eder. Taslağı gösterdikten sonra sor: "Neyi düzeltelim? Eksik ne var?"

### Adım 2: Bilgi topla

**Otomatik taslakta:**
1. Projeyi oku: README, açılış sayfaları, pazarlama metinleri, "Hakkımızda" ve SSS sayfaları, meta açıklamalar, package.json, mevcut belgeler. Türkiye'deki işletmelerde ayrıca şunlar çok bilgi verir: teslimat ve iade sayfası, mesafeli satış sözleşmesi, KVKK aydınlatma metni, çerez politikası, iletişim sayfası (WhatsApp hattı var mı), pazaryeri mağaza sayfası, App Store / Google Play açıklaması ve yorumları.
2. Bulduklarınla bütün bölümleri doldur.
3. Taslağı göster, neyin yanlış veya eksik olduğunu sor.
4. Kullanıcı memnun kalana kadar tekrarla.

**Sıfırdan başlarken:**
Aşağıdaki bölümleri sohbet içinde tek tek ele al. Bütün soruları tek seferde yığma.

Her bölüm için:
1. Neyi kaydettiğini kısaca açıkla.
2. İlgili soruları sor.
3. Doğruluğunu teyit et.
4. Sonrakine geç.

**Kaynağı yaz.** Her bilginin yanına nereden geldiğini not et: **(site)**, **(kod)**, **(kullanıcı)**, **(çıkarım)**. Çıkarımı doğrulanmış bilgi gibi sunma; kullanıcı onaylayınca etiketi değiştir.

**Müşterinin kendi cümlelerini iste.** Cilalanmış tanımlar yerine birebir müşteri ifadeleri daha değerlidir; müşterinin nasıl düşündüğünü ve konuştuğunu yansıtır, metni de bu yüzden daha çok karşılık bulur.

**Kişisel veri ve gizli bilgi yazma.** Müşteri cümlelerini alırken ad, telefon, e-posta, adres ve sipariş numarası gibi kişisel verileri çıkar. API anahtarı, şifre veya erişim belirteci (token) bu dosyaya girmez; dosya git'e girebilir.

---

## Toplanacak bölümler

### 1. Ürüne genel bakış
- Tek cümlelik tanım
- Ne yaptığı (2-3 cümle)
- Ürün kategorisi (hangi "rafta" durduğun: müşteri seni ararken ne yazıyor)
- Ürün tipi (e-ticaret, pazaryeri satıcısı, abonelik/SaaS, mobil uygulama, hizmet vb.)
- İş modeli ve fiyatlandırma (tek seferlik satış, abonelik, freemium, komisyon; fiyatlar KDV dâhil mi)

### 2. Hedef kitle
- Hedef şirket tipi (sektör, büyüklük, aşama); tüketiciye satılıyorsa hedef müşteri profili (yaş aralığı, şehir/bölge, alışkanlık)
- Hedef karar vericiler (rol, departman)
- Birincil kullanım durumu (çözdüğün ana problem)
- Yapılacak işler (JTBD, Jobs to be Done: müşterinin seni "işe aldığı" 2-3 iş)
- Belirli kullanım durumları veya senaryolar

Buradan çıkan özet, ideal müşteri profilidir (ICP).

### 3. Personalar (yalnız B2B)
Satın alma kararına birden çok kişi katılıyorsa her biri için kaydet:
- Kullanıcı, iç destekçi (champion), karar verici, bütçe sahibi, teknik etkileyen
- Her birinin neyi önemsediği, zorluğu ve ona verdiğin değer sözü

### 4. Problemler ve acı noktaları
- Müşterinin seni bulmadan önce yaşadığı temel sorun
- Mevcut çözümlerin neden yetmediği
- Ona neye mal olduğu (zaman, para, kaçan fırsat)
- Duygusal gerilim (stres, korku, şüphe)

### 5. Rekabet ortamı
- **Doğrudan rakipler**: Aynı çözüm, aynı problem (ör. online randevu yazılımı ↔ başka bir randevu yazılımı)
- **İkincil rakipler**: Farklı çözüm, aynı problem (ör. randevu yazılımı ↔ WhatsApp'tan elle randevu almak)
- **Dolaylı rakipler**: Bambaşka bir yaklaşım (ör. randevu yazılımı ↔ telefona bakan bir sekreter)
- Her birinin müşteriyi nerede yarı yolda bıraktığı

Başka örnekler: Kendi sitesinden kahve satan bir marka için aynı pazaryerinde kahve satan mağazalar doğrudan, marketteki paket kahve ikincil, kafede kahve içmek dolaylı rakiptir. Bir dil öğrenme uygulaması için diğer dil uygulamaları doğrudan, YouTube dersleri ikincil, özel ders dolaylı rakiptir.

### 6. Farklılaşma
- Temel farklar (alternatiflerde olmayan yetenekler)
- Problemi nasıl farklı çözdüğün
- Bunun neden daha iyi olduğu (fayda)
- Müşterinin seni alternatiflere neden tercih ettiği

### 7. İtirazlar ve uygun olmayan müşteriler
- Satışta en sık duyulan 3 itiraz ve her birine cevap
- Kime uygun olmadığın (anti-persona)

### 8. Geçiş dinamikleri
JTBD'nin dört gücü:
- **İtme**: Müşteriyi mevcut çözümünden uzaklaştıran rahatsızlıklar
- **Çekme**: Onu sana çeken şey
- **Alışkanlık**: Onu mevcut yönteminde tutan şey
- **Kaygı**: Geçiş konusunda onu endişelendiren şey (Türkiye'de sık görülenler: "iade edebilir miyim", "kartımı girersem iptal edebilir miyim", "verilerim nereye gidiyor")

### 9. Müşteri dili
- Müşterinin problemi nasıl anlattığı (birebir)
- Çözümünü nasıl anlattığı (birebir)
- Kullanılacak kelime ve ifadeler
- Kaçınılacak kelime ve ifadeler
- Ürüne özgü terimler sözlüğü
- Türkçe karaktersiz yazımlar ve yaygın yazım biçimleri (ör. "aydinlatma", "kahve makinasi"); arama ve mesajlarda müşterinin gerçekte ne yazdığını gösterir

### 10. Marka sesi
- **Hitap**: "sen" mi "siz" mi. Türkçe metinde ilk karar budur; aynı metinde ikisinin karışması en sık hatadır. Kanala göre farklıysa (ör. uygulamada "sen", kurumsal teklifte "siz") bunu bilinçli karar olarak yaz.
- 3-5 ses özelliği; her biri için ne anlama geldiği, ne anlama gelmediği ve mevcut metinlerden gerçek bir cümle
- Bağlama göre ton: sesin destek, lansman, hata mesajı, satış, sosyal medya ve WhatsApp'ta nasıl değiştiği
- Marka kelimeleri: sahip olduğun terimler, asla kullanmadığın kelimeler (gerekçesiyle)

Bunu toplantıda seçilmiş sıfatlardan değil, işe yaramış metinlerden ve kurucunun kendi yazdıklarından çıkar. Çıkarma adımları, örnek bir profil, önce/sonra örnekleri ve kişiye özel ses rehberi için bkz. [references/marka-sesi.md](references/marka-sesi.md).

### 11. Kanıtlar
- Anılabilecek temel metrikler veya sonuçlar
- Öne çıkan müşteriler/logolar
- Müşteri yorumlarından kısa alıntılar
- Ana değer temaları ve her birini destekleyen kanıt
- Türkiye'deki güven sinyalleri: pazaryeri mağaza puanı, Google yorumları, Şikayetvar'daki çözüm oranı, App Store / Google Play puanı, basında çıkan haberler

Yalnız doğrulanabilir kanıtı yaz. "En ucuz", "Türkiye'nin 1 numarası" gibi ispatlanamayan üstünlük iddiaları ve izinsiz kullanılan müşteri yorumları reklam mevzuatında sorun çıkarır; ayrıntı için `pazarlama:pazarlama-mevzuati` (bkz. `references/reklam-ve-etkileyici.md`).

### 12. Hedefler
- Ana iş hedefi
- Ana dönüşüm eylemi (insanların ne yapmasını istediğin: satın alma, deneme başlatma, uygulama indirme, WhatsApp'tan yazma, teklif isteme)
- Mevcut metrikler (biliniyorsa)

### 13. Satış kanalları
Diğer skill'ler hangi kanala metin, sayfa veya kampanya hazırlayacağını buradan anlar.
- **Kendi site**: var mı, hangi altyapıda (ikas, Ticimax, IdeaSoft, T-Soft, Shopify, WooCommerce, özel yazılım)
- **Pazaryerleri**: Trendyol, Hepsiburada, n11, Amazon.com.tr, Çiçeksepeti, Pazarama vb.; hangilerinde mağaza var
- **Uygulama mağazaları**: App Store, Google Play (varsa diğerleri)
- **WhatsApp**: sipariş, destek veya satış kanalı mı; WhatsApp Business uygulaması mı, API mi
- **Sosyal medyadan satış**: Instagram DM, TikTok vb.
- **Fiziksel**: mağaza, showroom, bayi, toptan satış
- Kanalların cirodaki yaklaşık payı (biliniyorsa)
- Teslimat ve iade: kargo firmaları, ücretsiz kargo eşiği, kargoya veriliş süresi, iade koşulları (yalnız kullanıcının onayladığı değerler)

### 14. Ödeme ve fatura
- **Ödeme yöntemleri**: kart (iyzico, PayTR, Param, bankanın sanal POS'u vb.), havale/EFT, kapıda ödeme, uygulama içi satın alma (App Store / Google Play faturalandırması), pazaryerinin kendi tahsilatı
- **Taksit**: var mı, en fazla kaç taksit, vade farkını kim üstleniyor
- **Havale/EFT indirimi**: var mı, oranı
- **Abonelik tahsilatı**: tekrarlayan ödeme altyapısı ve yenileme dönemi (aylık/yıllık)
- **Fatura tipi**: e-Fatura, e-Arşiv veya kâğıt; kurumsal müşteriye nasıl kesiliyor
- **Yurt dışına satış yapıyorsan**: döviz fiyatı ve yurt dışı tahsilat altyapısı

### 15. Yasal hazırlık
Bu bölüm hukuki değerlendirme değil, **durum kaydıdır**: "var / yok / bilinmiyor". Diğer skill'ler kampanya, form veya ödeme akışı önermeden önce buraya bakar.
- **İYS kaydı**: var mı; hangi kanallar için (SMS, e-posta, arama) ticari ileti onayı toplanıyor
- **Onay nasıl toplanıyor**: üyelik formu, ödeme adımı, mağaza içi vb.
- **KVKK aydınlatma metni**: var mı, nerede yayında
- **Çerez onayı (banner)**: var mı, hangi araçla
- **Mesafeli satış sözleşmesi ve ön bilgilendirme**: e-ticaret ve abonelikte var mı
- **Abonelik iptal yolu**: kullanıcı aboneliği nereden, nasıl iptal ediyor

"Yok" veya "bilinmiyor" olan maddelerde kural ve ayrıntılar için `pazarlama:pazarlama-mevzuati` (İYS: `references/iys-ticari-ileti.md`, KVKK ve çerez: `references/kvkk.md`, mesafeli satış ve abonelik: `references/tuketici-ve-abonelik.md`). Bir metnin var olması içeriğinin uygun olduğunu göstermez; uygunluk değerlendirmesi bu skill'in işi değildir.

### 16. Ücretli reklam (isteğe bağlı, yalnız reklam veriliyorsa)
`pazarlama:reklam-yonetimi` bu bölümü okur, böylece kullanıcı reklam hesabını her oturumda baştan anlatmaz.
- **Marj gerçeği**: İşi kârlı tutan hedef CPA (dönüşüm başına maliyet) veya ROAS (reklam harcamasının getirisi) ve kesin alt sınır (ROAS'ın altına düştüğü ya da CPA'nın üstüne çıktığı an hemen uyarılacak değer). E-ticarette marjı kargo, pazaryeri komisyonu, taksit komisyonu ve iade düşüldükten sonra hesapla.
- **Bütçe ve harcama hızı**: Aylık bütçe, kabul edilebilir günlük sapma ve bütçenin KDV dâhil mi hariç mi konuşulduğu
- **Dönüşümün gerçeği**: Hangi dönüşüm eylemleri sayılıyor ve her birinin değeri ne; bilinen ölçüm zayıflıkları (gecikme, çift sayım, WhatsApp veya telefonla gelen siparişlerin ölçülememesi gibi çevrim dışı boşluklar); iyi bir müşteri adayını (lead) yalnızca form dolduran birinden ne ayırıyor
- **Kampanya adlandırma kuralı** ve her kampanyanın ne için olduğu, her biri tek satır
- **Ajanın yetkisi**: Neleri yapabilir (okuma, karşılaştırma, uyarma, taslak hazırlama, öneri) ve onaysız neleri yapamaz (bütçe veya teklif değiştirmek, kampanya durdurmak veya başlatmak, ölçümü düzenlemek, reklam yayımlamak)

### 17. Öğrenilenler
Boş başlar. İş yayına çıktıkça dolar (bkz. "Öğrenilenleri yönetmek").

---

## Adım 3: Belgeyi oluştur

Bilgiyi topladıktan sonra `.agents/urun-pazarlama.md` dosyasını şu yapıyla oluştur. **Başlıkları değiştirme:** diğer skill'ler bu bölüm adlarıyla okur. Uygulanmayan bölümü silme, "Uygulanmıyor" yaz.

```markdown
# Ürün Pazarlama Bağlamı

**Belge sürümü:** v1
**Son güncelleme:** [AAAA-AA-GG]

## Ürüne genel bakış
**Tek cümlelik tanım:**
**Ne yapar:**
**Ürün kategorisi:**
**Ürün tipi:**
**İş modeli ve fiyatlandırma:**

## Hedef kitle
**Hedef şirketler / müşteriler:**
**Karar vericiler:**
**Birincil kullanım durumu:**
**Yapılacak işler (JTBD):**
-
**Kullanım durumları:**
-

## Personalar
| Persona | Neyi önemser | Zorluğu | Verdiğimiz değer sözü |
|---------|--------------|---------|-----------------------|
| | | | |

## Problemler ve acı noktaları
**Temel problem:**
**Alternatifler neden yetmiyor:**
-
**Müşteriye maliyeti:**
**Duygusal gerilim:**

## Rekabet ortamı
**Doğrudan:** [Rakip] — eksik kaldığı nokta...
**İkincil:** [Yaklaşım] — eksik kaldığı nokta...
**Dolaylı:** [Alternatif] — eksik kaldığı nokta...

## Farklılaşma
**Temel farklar:**
-
**Nasıl farklı yapıyoruz:**
**Neden daha iyi:**
**Müşteri bizi neden seçiyor:**

## İtirazlar
| İtiraz | Cevap |
|--------|-------|
| | |

**Uygun olmayan müşteri (anti-persona):**

## Geçiş dinamikleri
**İtme:**
**Çekme:**
**Alışkanlık:**
**Kaygı:**

## Müşteri dili
**Problemi nasıl anlatıyorlar:**
- "[birebir]"
**Bizi nasıl anlatıyorlar:**
- "[birebir]"
**Kullanılacak kelimeler:**
**Kaçınılacak kelimeler:**
**Karaktersiz ve yaygın yazımlar:**
**Sözlük:**
| Terim | Anlamı |
|-------|--------|
| | |

## Marka sesi
**Hitap:** sen / siz (kanala göre farklıysa yaz)
| Özellik | Anlamı | Anlamı değil | Örnek cümle |
|---------|--------|--------------|-------------|
| | | | |

**Bağlama göre ton:**
- Destek:
- Lansman:
- Hata mesajları:
- Satış:
- Sosyal medya:
- WhatsApp:
**Sahip olduğumuz terimler:**
**Asla kullanmadıklarımız (gerekçesiyle):**

## Kanıtlar
**Metrikler:**
**Müşteriler:**
**Müşteri yorumları:**
> "[alıntı]" — [kim]
**Güven sinyalleri:** (mağaza puanı, Google yorumları, Şikayetvar, uygulama puanı)
**Değer temaları:**
| Tema | Kanıt |
|------|-------|
| | |

## Hedefler
**İş hedefi:**
**Dönüşüm eylemi:**
**Mevcut metrikler:**

## Satış kanalları
**Kendi site (altyapı):**
**Pazaryerleri:**
**Uygulama mağazaları:**
**WhatsApp:**
**Sosyal medyadan satış:**
**Fiziksel:**
| Kanal | Ciro payı | Dönem | Kaynak |
|-------|-----------|-------|--------|
| | | | |
**Teslimat ve iade:**

## Ödeme ve fatura
**Ödeme yöntemleri:**
**Taksit:**
**Havale/EFT indirimi:**
**Abonelik tahsilatı:**
**Fatura tipi:** e-Fatura / e-Arşiv / kâğıt
**Yurt dışı satış:**

## Yasal hazırlık
*Durum kaydıdır, hukuki değerlendirme değildir. Değerler: var / yok / bilinmiyor.*
**İYS kaydı:**
**Ticari ileti onayı nasıl toplanıyor:**
**KVKK aydınlatma metni:**
**Çerez onayı:**
**Mesafeli satış sözleşmesi ve ön bilgilendirme:**
**Abonelik iptal yolu:**

## Ücretli reklam (isteğe bağlı)
**Hedef CPA / ROAS:**
**Alt sınır:**
**Aylık bütçe ve günlük sapma (KDV dâhil/hariç):**
**Sayılan dönüşümler:**
| Eylem | Anlamı | Değeri | Teklif stratejisini besliyor mu? |
|-------|--------|--------|----------------------------------|
| | | | |
**Bilinen ölçüm zayıflıkları:**
**İyi müşteri adayı ile form dolduran farkı:**
**Kampanyalar:** [ad] — [ne için]
**Ajan yapabilir:** okuma, karşılaştırma, uyarma, taslak hazırlama, öneri
**Ajan onaysız yapamaz:** bütçe veya teklif değiştirmek, kampanya durdurmak veya başlatmak, ölçümü düzenlemek, reklam yayımlamak

## Öğrenilenler
*Kararlar ve test edilmiş dersler. En yeni en üstte. Yaklaşık 20 aktif kayıtla sınırlı tut.*
| Tarih | Öğrenilen | Kanıt | Nereye uygulanır | Durum |
|-------|-----------|-------|------------------|-------|
| | | | | |

## Değişiklik günlüğü
*En yeni en üstte. Her revizyona bir satır: ne değişti ve neden.*
- v1 ([AAAA-AA-GG]) — İlk bağlam.
```

### İngilizce dosyadan taşıma

Kaynak olarak `.agents/product-marketing.md` (veya eski adlarından biri) okunuyorsa başlıklar şöyle eşlenir. Diğer skill'ler de İngilizce dosyayı okurken bu eşlemeyi kullanır.

| İngilizce başlık | Türkçe başlık |
|---|---|
| Product Overview | Ürüne genel bakış |
| Target Audience | Hedef kitle |
| Personas | Personalar |
| Problems & Pain Points | Problemler ve acı noktaları |
| Competitive Landscape | Rekabet ortamı |
| Differentiation | Farklılaşma |
| Objections | İtirazlar |
| Switching Dynamics | Geçiş dinamikleri |
| Customer Language | Müşteri dili |
| Brand Voice | Marka sesi |
| Proof Points | Kanıtlar |
| Goals | Hedefler |
| Paid Ads | Ücretli reklam |
| Learnings | Öğrenilenler |
| Changelog | Değişiklik günlüğü |

İngilizce dosyada Satış kanalları, Ödeme ve fatura ve Yasal hazırlık bölümleri ile Marka sesindeki **Hitap** alanı yoktur; taşırken bunları kullanıcıya sor. Taşımayı sürüm 1 sayma: eski dosyadaki sürümü bir artır ve günlüğe "İngilizce bağlamdan Türkçe başlıklara taşındı; Türkiye bölümleri eklendi" yaz.

---

## Adım 4: Onayla, sürümle, kaydet

- Tamamlanan belgeyi göster.
- Düzeltilecek bir şey olup olmadığını sor.
- **Sürümü ve değişiklik günlüğünü ayarla.** Diğer bütün skill'lerin okuduğu bir belgenin izi budur:
  - **Yeni belge:** `Belge sürümü: v1` yaz ve günlüğe tek kayıt ekle: `- v1 ([bugün]) — İlk bağlam.`
  - **Mevcut belgeyi güncellerken:** Sürümü bir artır (v2 → v3 …), `Son güncelleme` satırını bugünün tarihiyle değiştir ve günlüğün **en üstüne** yeni bir kayıt ekle; kayıt, *neyin neden değiştiğini* tek satırda söyler. Eski kayıtları yeniden yazma veya sıralarını değiştirme.
  - İyi bir kayıt "belge güncellendi" demez; dokunulan bölümleri ve gerekçeyi söyler. Örnekler:
    - `- v3 (2026-11-16) — Konumlandırma "genel kozmetik mağazası"ndan "hassas cilt için bakım"a çevrildi; hedef kitleye eczane müşterileri eklendi.`
    - `- v2 (2026-10-02) — 5 müşteri görüşmesinden sonra değer önerisi ve itirazlar yeniden yazıldı; yeni bir rakip uygulama eklendi.`
  - Tarihleri ISO biçiminde (AAAA-AA-GG) yaz.
  - **Yalnız yazım hatası düzeltmesi:** Sürümü artırma, günlüğe kayıt ekleme; düzeltmeyi kaydet, o kadar. Diğer her değişiklik sürümü artırır ve günlüğe girer. Değişiklik gerçek bir yeniden konumlandırmaysa bunu açıkça söyle: sonraki skill'ler artık yeni bağlama göre üretecek.
- `.agents/urun-pazarlama.md` olarak kaydet.
- Kullanıcıya söyle: "Diğer pazarlama skill'leri artık bu bağlamı kendiliğinden kullanacak. En alttaki değişiklik günlüğü her revizyonu tutuyor; konumlandırmanın nasıl değiştiğini oradan görebilirsin. Güncellemek istediğinde `pazarlama:urun-pazarlama` skill'ini yeniden çalıştırman yeterli." (Hitap kullanıcının tercihine göre.)

---

## Öğrenilenleri yönetmek

Değişiklik günlüğü belgenin nasıl değiştiğini kaydeder. **Öğrenilenler** ise ekibin işi yayına çıkararak öğrendiklerini tutar: hangi açılar kazandı, hangi teklifler tutmadı, hangi kararlar neden alındı. Metin üreten skill'ler (`pazarlama:metin-yazarligi`, `pazarlama:eposta-akislari`, `pazarlama:reklam-yonetimi`, `pazarlama:reklam-kreatifi`, `pazarlama:sosyal-medya`) yazmaya başlamadan önce bunu okur, böylece her yeni iş bilineni bilerek başlar.

**Kayıt biçimi:** Her öğrenilene bir satır.
- **Öğrenilen:** Bir taslağı değiştirecek kadar somut tek cümle. "Fiyat sayfasında fiyatı öne çıkaran başlıklar sonucu öne çıkaranlardan iyi çalışıyor" işe yarar. "Daha net ol" yaramaz.
- **Kanıt:** Test, kampanya veya kaynak; sayısı ve örneklem büyüklüğüyle. "B varyantı deneme başlatmada +%18, kol başına 2.400 ziyaretçi, 3 hafta."
- **Nereye uygulanır:** Etkilediği kanallar, segmentler veya skill'ler.
- **Durum:** `aktif`, `izlemede` (tek veri noktası, yeniden test etmeye değer) veya `emekli`.

**Neler yer bulur:**
- Planlanan örneklem büyüklüğüne ulaşmış bir test sonucu ya da iki veya daha fazla kampanyada görülen aynı örüntü
- Kullanıcının gerekçesiyle aldığı ve sonraki taslakların uyması gereken bir karar (konumlandırma, fiyat, bir kanalı bırakmak)
- Kullanıcının birden fazla kez yaptığı bir düzeltme ("ona asla 'platform' deme")

**Neler girmez:** Tek seferlik anekdotlar (bunları `izlemede` olarak yaz ya da hiç yazma), iş notları ve başka bölüme ait her şey. Yeni bir itiraz İtirazlar'a, yeni bir müşteri ifadesi Müşteri dili'ne gider.

**Bir kayıt ne zaman emekli edilir:** Sonraki bir test onunla çelişirse, ürün veya pazar altından değiştiyse (yeni fiyat, yeni hedef müşteri) ya da iki çeyrektir gündeme gelmediyse. Silmek yerine durumunu `emekli` yap ve nedenini bir satırla ekle ki kimse kapanmış bir soruyu yeniden test etmesin. Emekli satırları tablonun altına taşı; tablo yaklaşık 20 aktif satırı geçince arşivle.

**Kim yazar:** Bir testi, kampanyayı veya geriye dönük değerlendirmesini (postmortem) bitiren her skill bir satır önerebilir. Önerilen satırı kullanıcıya göster, onaylarsa ekle; diğer esaslı değişiklikler gibi sürümü artır ve günlüğe bir satır yaz. Zamanlanmış döngüler bunu oturum sonu adımıyla yapar (bkz. `pazarlama:pazarlama-donguleri` → `references/dongu-durumu.md`, "Oturum sonu").

---

## İpuçları

- **Somut sor**: "Hangi problemi çözüyorsun?" yerine "Müşteriyi sana getiren bir numaralı sıkıntı ne?" diye sor.
- **Birebir kelimeleri yakala**: Müşterinin dili, cilalanmış tanımlardan daha değerlidir.
- **Örnek iste**: "Bir örnek verebilir misin?" sorusu daha iyi cevapların kapısını açar.
- **İlerlerken doğrula**: Her bölümü özetle ve sonrakine geçmeden onaylat.
- **Uygulanmayanı atla**: Her ürüne her bölüm gerekmez (ör. tüketiciye satışta Personalar, reklam verilmiyorsa Ücretli reklam). Atlanan bölümün başlığını silme, "Uygulanmıyor" yaz.
- **Varsayımla doldurma**: Kargo süresi, ücretsiz kargo eşiği, taksit sayısı, iade koşulu gibi müşteriye verilen sözler kullanıcı onaylamadan yazılmaz; sonraki skill'ler bunları metne taşır.

## Uyarlama notları

Evrensel bölümler (iş akışı, 14 bölüm, sürüm ve günlük, öğrenilenler, ipuçları) uyarlandı; bağlam dosyası `.agents/urun-pazarlama.md` oldu, başlıkları Türkçeleşti ve İngilizce dosya için başlık eşleme tablosu eklendi; yabancı rakip örnekleri ve İngilizce günlük örnekleri Türkiye'den e-ticaret, abonelik/SaaS ve mobil uygulama örnekleriyle değiştirildi; Satış kanalları, Ödeme ve fatura, Yasal hazırlık bölümleri, Marka sesine Hitap (sen/siz) alanı, kaynak etiketleri ve kişisel veri kuralı eklendi; ücretli reklam marjına kargo, komisyon ve iade eklendi; mevzuat ayrıntısı `pazarlama:pazarlama-mevzuati` skill'ine bırakıldı; `evals/` taşınmadı; çıkarılan bölüm yok.

> Uyarlandığı orijinal: coreyhaines31/marketingskills — product-marketing v2.2.3 (MIT, Corey Haines). Türkiye uyarlaması: marketingskills-tr. Made By FALCREB
